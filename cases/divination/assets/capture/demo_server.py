"""English screenshot fixtures served by Divination's actual monitoring APIs.

All data is hand-authored. No chat endpoint, model provider, or persistent DB.
"""
import os
import sys
from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

IMPLEMENTATION = Path(__file__).resolve().parents[2] / 'implementation'
sys.path.insert(0, str(IMPLEMENTATION / 'backend/src'))

from project.adapters.monitoring.Database import in_memory_database
from project.adapters.monitoring.SqlInteractionSink import SqlInteractionSink
from project.adapters.monitoring.DetectorRunner import DetectorRunner
from project.adapters.monitoring.CandidateQuery import CandidateQuery
from project.adapters.monitoring.CurationStore import CurationStore
from project.adapters.routers.MonitoringRouter import MonitoringRouter
from project.adapters.routers.CurationRouter import CurationRouter
from project.ports.monitoring.InteractionSink import InteractionRecord, RetrievedChunkRecord

QUESTION = 'How much damage does Fireball deal at its base level?'
RATIONALE = (
    'The answer says 10d6, but the retrieved reference says 8d6. '
    'Confirm the defect and retain 8d6 as the expected behavior for a regression case.'
)
# These are short demonstration references, not a complete rules corpus.
FIXTURES = [
    (QUESTION, 'Fireball deals 10d6 fire damage at its base level.',
     'Demo reference: Fireball deals 8d6 fire damage at its base level.', .86),
    ('Does this spell need concentration?', 'Yes, concentration is required.',
     'Demo reference: This spell does not require concentration.', .83),
    ('How much healing does the potion restore?', 'It restores 4d4 hit points.',
     'Demo reference: The potion restores 2d4 hit points.', .79),
    ('What is the range of the spell?', 'The range is 60 feet.',
     'Demo reference: The range is 60 feet.', .42),
    ('Can I use a reaction on my own turn?', 'I am not sure.',
     'Demo reference: A reaction can occur on your turn when its trigger is met.', .48),
    ('What damage type does the effect deal?', 'It deals cold damage.',
     'Demo reference: The effect deals cold damage.', .81),
    ('How long does the effect last?', 'The effect lasts one minute.',
     'Demo reference: The effect lasts one minute.', .88),
    ('Is a saving throw required?', 'Yes, the target makes a saving throw.',
     'Demo reference: The target must make a saving throw.', .76),
    ('Does the effect need a visible target?', 'Yes, you must see the target.',
     'Demo reference: Choose a target you can see.', .92),
    ('Can the effect target an object?', 'No, it targets a creature.',
     'Demo reference: Choose a creature within range.', .84),
    ('When does the effect end?', 'It ends at the start of your next turn.',
     'Demo reference: The effect ends at the start of your next turn.', .74),
    ('Which action activates this ability?', 'Use a bonus action.',
     'Demo reference: You activate this ability as a bonus action.', .90),
]

database = in_memory_database()
sink = SqlInteractionSink(database)
runner = DetectorRunner(database)
curation = CurationStore(database)
ids = []
for index, (question, answer, reference, score) in enumerate(FIXTURES):
    interaction_id = sink.record_interaction(InteractionRecord(
        chat_id=f'english-demo-{index}', question=question,
        answer=answer + ' Thanks for asking!', source='synthetic',
        model='demo-fixture', template_name='demo', corpus_version='demo-en-v1',
        latency_ms=700 + 90 * index,
        chunks=[RetrievedChunkRecord(rank=0, content=reference, score=score)],
    ))
    assert interaction_id
    ids.append(interaction_id)
    runner.run_for_interaction(interaction_id)
sink.record_feedback(ids[0], -1, 'The damage value does not match the reference.')
sink.record_feedback(ids[2], -1, 'The healing value does not match the reference.')
for interaction_id in ids[5:9]:
    sink.record_feedback(interaction_id, 1)
curation.record_review(ids[1], 'defect',
    'The answer requires concentration, but the reference explicitly says it is not required.')
curation.record_review(ids[-1], 'noise', 'The answer agrees with the reference.')

app = FastAPI(title='Divination synthetic screenshot demo')
app.add_middleware(CORSMiddleware,
    allow_origins=[os.environ.get('DEMO_FRONTEND_URL', 'http://127.0.0.1:4173')],
    allow_methods=['GET', 'POST'], allow_headers=['Content-Type'])
app.include_router(MonitoringRouter(CandidateQuery(database)).create())
app.include_router(CurationRouter(curation).create())

@app.get('/demo')
def demo_metadata():
    return {'source': 'synthetic', 'interaction_id': ids[0],
            'question': QUESTION, 'rationale': RATIONALE}
