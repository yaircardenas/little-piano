"""Build beginner two-part carols and SMF type-1 MIDI from inspectable melodies.

No external packages required. Durations and positions use quarter-note beats.
Sources and musical decisions are documented in publicar/midi/REVISION.md.
"""
import json
import re
import struct
import zipfile
from pathlib import Path
from fractions import Fraction

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = not (ROOT/'Little Maestro App FINAL.html').exists()
DATA_DIR = ROOT/('tools/data' if PUBLIC else 'revision-villancicos')
MIDI_DIR = ROOT/('midi' if PUBLIC else 'publicar/midi')
HTML_PATH = ROOT/('index.html' if PUBLIC else 'Little Maestro App FINAL.html')
DURATIONS = {4:'whole', 3:'dotted-half', 2:'half', 1.5:'dotted-quarter',
             1:'quarter', .75:'dotted-eighth', .5:'eighth', .25:'sixteenth'}
BEATS = {v:k for k,v in DURATIONS.items()}
PITCH = dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
NAMES = ['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']

def pitch_name(midi):
    return NAMES[midi % 12] + str(midi // 12 - 1)

def midi_number(name):
    m = re.fullmatch(r'([A-G])([#b]?)(-?\d+)', name)
    return 12*(int(m[3])+1)+PITCH[m[1]]+{'':0,'#':1,'b':-1}[m[2]]

def abc(text, key='C', unit=1, transpose=0, hand='right'):
    """Small strict parser for the monophonic, unfolded ABC used below.

    Accepts pitches, rests, lengths, barlines and slurs only. Rejects unsupported
    notation so an accidental/repeat cannot silently disappear.
    """
    sharps = {'C':'','G':'F','D':'FC','Em':'F','Am':''}[key]
    tokens = re.compile(r'([\^_=]?)([A-Ga-gzx])([,\x27]*)(\d*(?:/\d*)*)')
    pos = 0
    t = Fraction(0)
    notes = []
    accidentals = {}
    while pos < len(text):
        ch = text[pos]
        if ch in ' \n\r\t|()':
            if ch == '|': accidentals.clear()
            pos += 1
            continue
        m = tokens.match(text,pos)
        if not m: raise ValueError(f'Unsupported ABC at {text[pos:pos+30]!r}')
        acc, letter, octaves, length = m.groups()
        if '/' in length:
            numerator, denominator = length.split('/',1)
            factor = Fraction(int(numerator or 1), 2**len(length)) if set(length) == {'/'} else Fraction(int(numerator or 1),int(denominator or 2))
        else: factor = Fraction(int(length or 1))
        dur = factor * Fraction(unit)
        if float(dur) not in DURATIONS: raise ValueError(f'Unsupported duration {dur}')
        if letter not in 'zx':
            octave = (5 if letter.islower() else 4) + octaves.count("'") - octaves.count(',')
            ident = (letter.upper(),octave)
            if acc: accidentals[ident] = {'^':1,'_':-1,'=':0}[acc]
            alter = accidentals.get(ident, int(letter.upper() in sharps))
            midi = 12*(octave+1)+PITCH[letter.upper()]+alter+transpose
            notes.append(dict(note=pitch_name(midi),duration=DURATIONS[float(dur)],hand=hand,t=float(t)))
        t += dur
        pos = m.end()
    return notes, float(t)

# The eight replacements have a complete verse/refrain, not isolated fragments.
# Keys stay near the old versions; the left hand is our own simple bass arrangement.
MELODIES = {
903: dict(key='G', transpose=-7, meter='4/4', bpm=84, pickup=0,
    abc='''d3/2 c/2 B A | G A B G | A/2 B/2 c/2 A/2 B3/2 A/2 | G F G2 |
           d3/2 c/2 B A | G A B G | A/2 B/2 c/2 A/2 B3/2 A/2 | G F G2 |
           A3/2 B/2 c A | B3/2 c/2 d A | B/2 ^c/2 d e/2 f/2 g | f e d2 |
           d3/2 c/2 B A | G A B G | e/2 e/2 e/2 e/2 d3/2 c/2 | B A G2''',
    bass='C C G C C C G C G C C G C C F G:2,C:2'),
904: dict(key='D', transpose=-2, meter='4/4', bpm=88, pickup=0,
    # Mutopia antioch soprano, durations doubled from its 2/4 edition.
    abc='''d2 c3/2 B/2 | A3 G | F2 E2 | D3 A | B3 B | c3 c | d3 d |
           d c B A | A3/2 G/2 A d | d c B A | A3/2 G/2 F F |
           F F F F/2 G/2 | A3 G/2 F/2 | E E E E/2 F/2 | G3 F/2 E/2 |
           D d2 B | A3/2 G/2 F G | F2 E2 | D4''',
    bass='C C G C F G C C C C C C G G G C C G C'),
905: dict(key='G', transpose=0, meter='3/4', bpm=90, pickup=1,
    abc='''D | G G/2 A/2 G/2 F/2 | E E E | A A/2 B/2 A/2 G/2 | F D D |
           B B/2 c/2 B/2 A/2 | G E D/2 D/2 | E A F | G2 D |
           G G G | F2 F | G F E | D2 A | B A G | d D D/2 D/2 |
           E A F | G2''',
    bass='G C A D B E C:2,D:1 G G D A D B E C:2,D:1 G'),
906: dict(key='G', transpose=0, meter='4/4', bpm=88, pickup=0,
    # Keep the tune in G so its low D stays on the treble staff.
    abc='''G G G A | G G D2 | E D E F | G2 G2 |
           G G G A | G G D2 | E D E F | G2 G2 |
           d c B A | B A G2 | E D E F | G2 G2 |
           D D E F | G G A2 | d c B A | G2 c2 | G4''',
    bass='G G C:2,D:2 G G G C:2,D:2 G G G C:2,D:2 G G D G C G'),
907: dict(key='G', transpose=0, meter='3/4', bpm=84, pickup=1,
    # Dotted eighth/sixteenth opening, full AABA form, original pickup.
    abc='''D | G3/4 G/4 G A | B3/4 B/4 B3/2 B/2 | A3/4 B/4 c F | A G3/2 D/2 |
           G3/4 G/4 G A | B3/4 B/4 B3/2 B/2 | A3/4 B/4 c F | A G z/2 d/2 |
           d3/4 B/4 e3/2 d/2 | d3/4 c/4 c3/2 c/2 | c3/4 A/4 d c | c3/4 B/4 B3/2 D/2 |
           G3/4 G/4 G A | B3/4 B/4 B3/2 B/2 | A3/4 B/4 c F | A G''',
    bass='G G D G G G D G G C D G G G D G'),
908: dict(key='Em', transpose=0, meter='4/4', bpm=76, pickup=1,
    abc='''E | G B B B | A c B A | G3 A | B G E G | A F E D | E3 A |
           A E E F | G2 F E | D3 G | A B B B | A c B A | G3 d |
           d3 B | B3 B | A c B A | G3 A | B G E G | A F E D | E3''',
    bass='E C G E A E A E D G C G D B C E E A E'),
909: dict(key='D', transpose=-2, meter='3/4', bpm=80, pickup=1,
    abc='''F/2 E/2 | D3/2 E/2 F/2 G/2 | A2 B/2 c/2 | d c B | A2 B/2 c/2 |
           d c B | A B c | d A G | F2 F/2 E/2 |
           D3/2 E/2 F/2 G/2 | A2 B/2 c/2 | d c B | A2 B/2 c/2 |
           d c B | A B c | d A G | F2 F/2 E/2 |
           D3/2 E/2 F/2 G/2 | A2 d/2 c/2 | B2 B | A2 A |
           d c B | A B c | d A G | F2''',
    bass='C G C C C G G C C G C C C G G C C C F C C G G C'),
910: dict(key='C', transpose=0, meter='3/4', bpm=78, pickup=1, bassOctave=2,
    # MUELLER (Murray, 1887), not Kirkpatrick's different CRADLE SONG tune.
    abc='''G | G3/2 F/2 E | E3/2 D/2 C | C B, A, | G,2 G, |
           G,3/2 A,/2 G, | G, D B, | A, G, C | E2 G |
           G3/2 F/2 E | E3/2 D/2 C | C B, A, | G,2 G, |
           F3/2 E/2 D | E D C | D A, B, | C2''',
    bass='C C F C G G C C C C F C G C F:2,G:1 C'),
}

def bass_line(spec, total):
    bar = int(spec['meter'].split('/')[0])
    t = spec['pickup']
    notes = []
    cells = spec['bass'].split()
    # Leave the pickup unaccompanied. Last bar complements the pickup.
    expected = (total - spec['pickup'] + (bar-1)) // bar
    assert len(cells) == expected, (len(cells),expected)
    for cell in cells:
        for part in cell.split(','):
            name, _, duration = part.partition(':')
            length = min(float(duration or bar), total-t)
            if length > 0:
                notes.append(dict(note=name+str(spec.get('bassOctave',3)),duration=DURATIONS[length],hand='left',t=t))
                t += length
    assert t == total, (t,total)
    return notes

def vlq(n):
    b = [n & 127]
    while n >> 7:
        n >>= 7
        b.insert(0,(n & 127)|128)
    return bytes(b)

def track(events):
    data = bytearray()
    last = 0
    for tick, order, message in sorted(events,key=lambda e:(e[0],e[1])):
        data += vlq(tick-last)+message
        last = tick
    data += b'\x00\xff\x2f\x00'
    return b'MTrk'+struct.pack('>I',len(data))+data

def midi(song):
    tempo = round(60000000/song['bpm']['normal'])
    num,den = map(int,song['timeSig'].split('/'))
    chunks = [track([(0,0,b'\xff\x51\x03'+tempo.to_bytes(3,'big')),
                     (0,1,b'\xff\x58\x04'+bytes([num,den.bit_length()-1,24,8]))])]
    for channel,hand in enumerate(['right','left']):
        name = ('Right Hand' if hand == 'right' else 'Left Hand').encode()
        events = [(0,0,b'\xff\x03'+vlq(len(name))+name),(0,1,bytes([0xC0+channel,0]))]
        for n in song['notes']:
            if n['hand'] != hand: continue
            start = round(n['t']*480)
            end = round((n['t']+BEATS[n['duration']])*480)
            pitch = midi_number(n['note'])
            events.extend([(start,3,bytes([0x90+channel,pitch,80 if channel == 0 else 56])),
                           (end,2,bytes([0x80+channel,pitch,0]))])
        chunks.append(track(events))
    return b'MThd'+struct.pack('>IHHH',6,1,3,480)+b''.join(chunks)

def build():
    originals = json.loads((DATA_DIR/'catalogo-original.json').read_text(encoding='utf-8'))
    (ROOT/'midi').mkdir(exist_ok=True)
    songs = []
    for old in originals:
        song = dict(old)
        if song['id'] in MELODIES:
            spec = MELODIES[song['id']]
            rh,total = abc(spec['abc'],key=spec['key'],transpose=spec['transpose'])
            song['notes'] = rh+bass_line(spec,total)
            song['timeSig'] = spec['meter']
            song['bpm'] = dict(turtle=round(spec['bpm']*.65),normal=spec['bpm'],rabbit=round(spec['bpm']*1.25),rocket=round(spec['bpm']*1.5))
            song['arrangement'] = 'Melodía tradicional completa y bajo sencillo; revisión diciembre 2026'
            if song['id'] == 910:
                song['composer'] = 'James R. Murray (1887) · MUELLER'
        else:
            # Preserve the two accepted arrangements exactly; only add positions.
            for hand in ['right','left']:
                t = 0
                for n in song['notes']:
                    if n['hand'] == hand:
                        n['t'] = t
                        t += BEATS[n['duration']]
        filename = song['title']+'.mid'
        song['midiUrl'] = './midi/'+filename
        data = midi(song)
        (MIDI_DIR/filename).write_bytes(data)
        if not PUBLIC:
            (ROOT/'midi'/filename).write_bytes(data)
            (ROOT/'MIDI Villancicos'/filename).write_bytes(data)
        songs.append(song)
        print(song['id'],len(song['notes']),max(n['t']+BEATS[n['duration']] for n in song['notes']))
    (DATA_DIR/'catalogo-corregido.json').write_text(json.dumps(songs,ensure_ascii=False,indent=2),encoding='utf-8')
    with zipfile.ZipFile(MIDI_DIR/'Villancicos-corregidos.zip','w',zipfile.ZIP_DEFLATED) as z:
        for s in songs: z.write(MIDI_DIR/(s['title']+'.mid'),s['title']+'.mid')
    if not PUBLIC:
        (ROOT/'midi/Villancicos-corregidos.zip').write_bytes((MIDI_DIR/'Villancicos-corregidos.zip').read_bytes())
    html_path = HTML_PATH
    html = html_path.read_text(encoding='utf-8')
    start = re.search(r'  \{\n    ["\x27]?id["\x27]?: 901,',html).start()
    last = re.search(r'    ["\x27]?id["\x27]?: 910,',html[start:]).start()+start
    end = html.index('  /* ---',last)
    blocks = ''
    for song in songs:
        blocks += '  {\n'
        for k,v in song.items():
            if k == 'notes':
                blocks += '    notes: [\n'+''.join('      '+json.dumps(n,ensure_ascii=False)+',\n' for n in v)+'    ],\n'
            else: blocks += '    '+k+': '+json.dumps(v,ensure_ascii=False)+',\n'
        blocks += '  },\n'
    html_path.write_text(html[:start]+blocks+html[end:],encoding='utf-8',newline='\n')
    return songs

if __name__ == '__main__': build()
