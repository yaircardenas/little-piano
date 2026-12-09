"""Check musical source transcription independently of MIDI serialization."""
import json
import re
from pathlib import Path
from build_carols import abc, MELODIES, BEATS

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT/('tools/data' if (ROOT/'index.html').exists() else 'revision-villancicos')
songs = {s['id']:s for s in json.loads((DATA/'catalogo-corregido.json').read_text(encoding='utf-8'))}

def tuples(notes):
    return [(n['note'],n['duration'],n['t']) for n in notes]

def check(id, text, **kwargs):
    notes,_ = abc(text,**kwargs)
    assert tuples(notes) == tuples([n for n in songs[id]['notes'] if n['hand']=='right']), id
    print('SOURCE OK:',id,songs[id]['title'])

ly = (DATA/'antioch.ly').read_text(encoding='utf-8')
line = next(l[1:] for l in ly.splitlines() if l.startswith('%d4c3B1'))
check(904,line,key='D',unit=.5,transpose=-2)

source = (DATA/'fuentes-openhymnal.abc').read_text(encoding='utf-8')
for title,id,voice,key,transpose in [
    ('O Come O Come Emmanuel',908,'S1V1','G',0),
    ('The First Noel',909,'S1V1','D',-2),
    ('Away In A Manger',910,'S1','F',-5),
]:
    section = next(c for c in source.split('\nX:') if 'T: '+title+'\n' in c)
    text = ' '.join(l.split(']',1)[1] for l in section.splitlines() if l.startswith('[V: '+voice+']'))
    text = re.sub(r'\[Q:[^]]*\]|![^!]*!','',text)
    text = text.replace('.','').replace(']','') if id != 910 else text
    if id == 910:
        # Source upper staff has two-note chords. Read only its melody (top).
        def top(m):
            notes = re.findall(r'([A-Ga-g][,\x27]*)(\d*(?:/\d*)*)',m[1])
            return notes[-1][0]+notes[-1][1]
        text = re.sub(r'\[([^]]+)\]',top,text).replace(']','')
        # F major to C major, written explicitly so the small parser stays strict.
        text = re.sub(r'B', '_B', text)
        key='C'
    text = text.replace('-','')
    check(id,text,key=key,transpose=transpose)

# Every unfolded bar adds up to its time signature, including the complementary
# pickup and final bar. This catches missing/extra beats before MIDI export.
for id,spec in MELODIES.items():
    bars = spec['abc'].split('|')
    lengths = [abc(b,key=spec['key'])[1] for b in bars]
    beats = int(spec['meter'].split('/')[0])
    if spec['pickup']:
        assert lengths[0] == spec['pickup'], (id,lengths[0])
        assert lengths[-1]+spec['pickup'] == beats, (id,lengths[-1])
        lengths = lengths[1:-1]
    assert all(n == beats for n in lengths), (id,lengths)
print('PASS: four source melodies match note-for-note; eight replacements have complete measures and correct pickups.')
