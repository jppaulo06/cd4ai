# Reproduce the English screenshots

These scripts run the actual Divination admin frontend and monitoring/review
APIs with an isolated in-memory database. All interaction content is synthetic.
They exercise a review submission, not the chat/RAG system or evaluation suites.

## Implementation

The captures use Divination base commit
`44e61946d70b729ec939dc42ccf4c1bba697d11b` plus
[admin-english.patch](admin-english.patch). The patch records the English labels,
chart explanations, review actions, error messages, and related test updates.
It preserves backend identifiers used for filtering. The chat interface and stored
interaction content keep their original language.

When reproducing from the unmodified base commit, apply the patch from the
`cases/divination/implementation/` directory:

```sh
git apply --check ../assets/capture/admin-english.patch
git apply ../assets/capture/admin-english.patch
```

Skip that step if the checkout already includes these English admin changes.

## Capture

From the CD4AI repository root, install the frontend dependencies:

```sh
npm --prefix cases/divination/implementation/frontend ci
```

Create a temporary Python environment and install the capture dependencies:

```sh
python3 -m venv /tmp/divination-capture-venv
/tmp/divination-capture-venv/bin/pip install -r cases/divination/assets/capture/requirements.txt
/tmp/divination-capture-venv/bin/python -m playwright install chromium
```

Choose a new output directory and run:

```sh
/tmp/divination-capture-venv/bin/python cases/divination/assets/capture/capture.py \
  --output /tmp/divination-english-screenshots
```

An existing Chromium executable can be supplied with `--browser /path/to/chrome`.
The script starts the backend on `127.0.0.1:8107` and frontend on
`127.0.0.1:4173`; override these with `--backend-port` and `--frontend-port` if
needed. Existing listeners and output directories are not overwritten. Servers
are stopped on completion or failure.

The outputs are three unedited PNGs and a JSON receipt. The script verifies that
the submitted rationale appears in the real defects API and that no dataset
promotion occurred. Sampling is real and may return different companion items;
the illustrated interaction is deliberately presented first. UUIDs and timestamps
vary between runs. The fixture definition is in [demo_server.py](demo_server.py).

The [saved receipt](capture-receipt.json) belongs to the screenshots linked from
[the figure index](../README.md). The CD4AI annotated composition is generated
separately; its [prompt](../divination-cd4ai-annotated-en.prompt.txt) is retained.
