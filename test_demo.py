import os
os.environ["BOOK_OLLAMA"]="1"
import json
from pathlib import Path
from unittest.mock import patch
from io import BytesIO
from streamlit.testing.v1 import AppTest

def fake(req,**kw):
    data=json.loads(req.data)
    if 'input' in data:
        result={'embeddings':[[int('seaside' in t),1] for t in data['input']]}
    else:
        fake.count+=1
        result={'response':"I'm hoping the tags match my wish." if fake.count==1 else 'A coastal setting fits your wish.'}
    return BytesIO(json.dumps(result).encode())

def run(app):
    app.text_area[0].set_value('seaside second chances longing')
    app.button[0].click().run()
    assert not app.exception and len(set(app.session_state['order']))==41
    picks=app.session_state['order'][:3]
    assert 5 in picks
    for pos in picks:
        title=json.loads(Path('books.json').read_text())[pos]['title']
        assert title not in str([m.value for m in app.markdown])
    app.button[0].click().run()
    assert app.session_state['choice']==picks[0]
    app.button[0].click().run()
    assert not app.exception
    if 'Semantic' in app.session_state['mode']:
        assert 'coastal' in app.session_state['note']
    else: assert len(app.info)>0
    next(b for b in app.button if 'Back' in b.label).click().run()
    next(b for b in app.button if 'more' in b.label).click().run()
    assert app.session_state['offset']==3
    next(b for b in app.button if 'Start over' in b.label).click().run()
    assert len(app.text_area)==1 and not app.exception

with patch('urllib.request.urlopen',side_effect=OSError):
    run(AppTest.from_file('app.py').run())
fake.count=0
with patch('urllib.request.urlopen',side_effect=fake):
    run(AppTest.from_file('app.py').run())
assert fake.count==2
print('Both modes and retry passed')

with patch('urllib.request.urlopen',side_effect=OSError):
    app=AppTest.from_file('app.py').run()
    app.radio[0].set_value('How I feel').run()
    app.text_area[0].set_value('I lost my job and feel behind everyone else')
    app.button[0].click().run()
    print('Mood picks', app.session_state['order'][:3])
    assert {37,38} & set(app.session_state['order'][:3])
    app=AppTest.from_file('app.py').run()
    app.checkbox[0].check().run()
    app.text_area[0].set_value('young adult dystopia science fiction')
    app.button[0].click().run()
    assert app.session_state['order'][0]>=41
    app.button[0].click().run()
    assert not app.exception
    print('Expanded catalog passed')

for backend in (OSError, fake):
    with patch('urllib.request.urlopen',side_effect=backend):
        app=AppTest.from_file('app.py').run()
        app.text_area[0].set_value('I want a psychological thriller with an unreliable narrator and unexpected twists.')
        app.button[0].click().run()
        catalog=json.loads(Path('books.json').read_text())+json.loads(Path('shelves.json').read_text())
        result=[catalog[i] for i in app.session_state['order']]
        assert all('psychological thriller' in b['labels'] for b in result)
        assert {b['title'] for b in result[:3]}=={'Gone Girl','The Girl on the Train','Before I Go to Sleep'}
        app.button[0].click().run()
        assert not app.exception and any(b.label=='Why this book?' for b in app.button)
        print([b['title'] for b in result[:3]])

for backend in (OSError,fake):
    for query,expected in [
        ('I want a slow-burn romance with enemies-to-lovers tension.',{'The Hating Game','Under Locke','The Wall of Winnipeg and Me'}),
        ('I want something genuinely terrifying and supernatural.',None)]:
        with patch('urllib.request.urlopen',side_effect=backend):
            app=AppTest.from_file('app.py').run()
            app.text_area[0].set_value(query)
            app.button[0].click().run()
            assert not app.exception
            top=[catalog[i] for i in app.session_state['order'][:3]]
            print([r['title'] for r in top])
            assert len(top)==3
            if expected:
                assert {r['title'] for r in top}==expected
            else:
                assert all('horror' in r['labels'] and {'supernatural','paranormal'} & set(r['labels']) for r in top)
            assert not any('Reader shelves include' in x.value for x in app.markdown)
            app.button[0].click().run()
            assert any(x.label=='Why this book?' for x in app.button)

os.environ.pop("BOOK_OLLAMA")
with patch('urllib.request.urlopen',side_effect=AssertionError('Unexpected external API call')):
    app=AppTest.from_file('app.py').run()
    app.text_area[0].set_value('seaside second chances longing')
    app.button[0].click().run()
    assert not app.exception and 5 in app.session_state['order'][:3]
    app.button[0].click().run()
    app.button[0].click().run()
    assert app.session_state['show_note']
    print('No-key cloud flow passed')
