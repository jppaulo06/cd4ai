"""Start an isolated demo, exercise the real review API, and capture its UI."""
import argparse
import asyncio
import json
import os
import signal
import socket
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from playwright.async_api import async_playwright, expect

HERE = Path(__file__).resolve().parent
FRONTEND = HERE.parents[1] / 'implementation/frontend'


def assert_port_free(port):
    with socket.socket() as probe:
        probe.bind(('127.0.0.1', port))


async def capture(args, processes):
    backend = f'http://127.0.0.1:{args.backend_port}'
    frontend = f'http://127.0.0.1:{args.frontend_port}'
    async with async_playwright() as playwright:
        request = await playwright.request.new_context()
        for address in (backend + '/demo', frontend):
            for _ in range(100):
                if any(process.poll() is not None for process in processes):
                    raise RuntimeError('A demo server exited; inspect the server logs.')
                try:
                    response = await request.get(address, timeout=1000)
                    if response.ok:
                        break
                except Exception:
                    pass
                await asyncio.sleep(.2)
            else:
                raise RuntimeError(f'Server did not become ready: {address}')
        metadata = await (await request.get(backend + '/demo')).json()
        launch = {'headless': True, 'args': ['--no-sandbox']}
        if args.browser:
            launch['executable_path'] = args.browser
        browser = await playwright.chromium.launch(**launch)
        try:
            context = await browser.new_context(viewport={'width': 1440, 'height': 1080},
                                                device_scale_factor=1, locale='en-US')
            page = await context.new_page()
            errors = []
            page.on('pageerror', lambda error: errors.append(str(error)))
            await page.goto(frontend + '/admin/monitoring')
            await expect(page.get_by_text('Signals by type', exact=True)).to_be_visible()
            await expect(page.get_by_text('Unsupported number', exact=True)).to_be_visible()
            await page.evaluate('document.fonts.ready')
            # Let Vue layout and expansion transitions settle before capturing.
            await page.wait_for_timeout(650)
            await page.screenshot(path=str(args.output / 'divination-monitoring-en.png'), animations='disabled')

            # Use a real six-item stratified sample containing the illustrated
            # defect. Reorder that sampled item first for presentation only.
            for _ in range(30):
                response = await request.get(backend + '/v1/curation/sample?size=6&flagged_share=0.5')
                items = await response.json()
                if any(item['interaction_id'] == metadata['interaction_id'] for item in items):
                    break
            else:
                raise RuntimeError('Illustrated interaction was not sampled.')
            items.sort(key=lambda item: item['interaction_id'] != metadata['interaction_id'])
            await page.evaluate('items => localStorage.setItem("divination:curation-sample", JSON.stringify({items, index: 0, reviewed: 0}))', items)
            await page.goto(frontend + '/admin/curation/sampling')
            await expect(page.get_by_text(metadata['question'], exact=True)).to_be_visible()
            await page.get_by_role('button', name='Retrieved context').click()
            await page.get_by_label('Rationale (optional)').fill(metadata['rationale'])
            await expect(page.get_by_label('Rationale (optional)')).to_have_value(metadata['rationale'])
            await expect(page.get_by_text('Demo reference: Fireball deals 8d6 fire damage at its base level.', exact=True)).to_be_visible()
            await page.evaluate('document.fonts.ready')
            # Let Vue layout and expansion transitions settle before capturing.
            await page.wait_for_timeout(650)
            await page.screenshot(path=str(args.output / 'divination-curation-en.png'), full_page=True, animations='disabled')
            async with page.expect_response(lambda response: response.url.endswith('/v1/curation/reviews') and response.request.method == 'POST') as saved:
                await page.get_by_role('button', name='Confirm defect').click()
            assert (await saved.value).ok
            defects = await (await request.get(backend + '/v1/curation/defects')).json()
            recorded = next(item for item in defects['defects'] if item['interaction_id'] == metadata['interaction_id'])
            assert recorded['rationale'] == metadata['rationale']
            assert recorded['promoted_golden'] is None
            await page.goto(frontend + '/admin/curation/defects')
            await page.get_by_role('button', name=metadata['question']).click()
            await expect(page.get_by_text(metadata['rationale'], exact=True)).to_be_visible()
            await page.evaluate('document.fonts.ready')
            # Let Vue layout and expansion transitions settle before capturing.
            await page.wait_for_timeout(650)
            await page.screenshot(path=str(args.output / 'divination-defects-en.png'), full_page=True, animations='disabled')
            assert not errors, errors
            summary = await (await request.get(backend + '/v1/monitoring/summary')).json()
            receipt = {'captured_at_utc': datetime.now(timezone.utc).isoformat(),
                       'viewport': {'width': 1440, 'height': 1080},
                       'source': 'synthetic', 'review_submitted': True,
                       'evaluation_executed': False, 'dataset_promotion': False,
                       'summary_after_review': summary,
                       'sample_size': len(items),
                       'sample_flagged': sum(bool(item['signals']) for item in items)}
            (args.output / 'capture-receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
            print(json.dumps(receipt, indent=2))
        finally:
            await browser.close()
            await request.dispose()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--browser', help='Optional path to an installed Chromium executable')
    parser.add_argument('--output', type=Path, required=True, help='New directory for unedited PNGs and a capture receipt')
    parser.add_argument('--backend-port', type=int, default=8107)
    parser.add_argument('--frontend-port', type=int, default=4173)
    args = parser.parse_args()
    args.output = args.output.resolve()
    args.output.mkdir(parents=True, exist_ok=False)
    for port in (args.backend_port, args.frontend_port):
        assert_port_free(port)
    processes = []
    with tempfile.TemporaryDirectory(prefix='divination-capture-') as temporary:
        logs = []
        try:
            for name, command, cwd, extra in [
                ('backend', [sys.executable, '-m', 'uvicorn', 'demo_server:app', '--host', '127.0.0.1', '--port', str(args.backend_port)], HERE, {'DEMO_FRONTEND_URL': f'http://127.0.0.1:{args.frontend_port}'}),
                ('frontend', ['npm', 'run', 'dev', '--', '--host', '127.0.0.1', '--port', str(args.frontend_port), '--strictPort'], FRONTEND, {'VITE_BACKEND_URL': f'http://127.0.0.1:{args.backend_port}'}),
            ]:
                log = open(Path(temporary) / f'{name}.log', 'w+')
                logs.append(log)
                processes.append(subprocess.Popen(command, cwd=cwd,
                    env={**os.environ, **extra}, stdout=log, stderr=subprocess.STDOUT,
                    start_new_session=True))
            asyncio.run(capture(args, processes))
        except Exception:
            for log in logs:
                log.seek(0)
                print(log.read(), file=sys.stderr)
            raise
        finally:
            for process in processes:
                if process.poll() is None:
                    os.killpg(process.pid, signal.SIGTERM)
                    try:
                        process.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        os.killpg(process.pid, signal.SIGKILL)
                        process.wait()
            for log in logs:
                log.close()


if __name__ == '__main__':
    main()
