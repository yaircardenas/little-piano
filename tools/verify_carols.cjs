const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
process.chdir(require('node:path').resolve(__dirname,'..'));
const { songs } = require('./catalog.cjs');
const prefix = fs.existsSync('index.html') ? '' : 'publicar/';
const html = fs.readFileSync(prefix+'index.html','utf8');
const beats = {whole:4,'dotted-half':3,half:2,'dotted-quarter':1.5,quarter:1,'dotted-eighth':.75,eighth:.5,sixteenth:.25};
for (const match of html.matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)) new vm.Script(match[1]);
new vm.Script(fs.readFileSync(prefix+'assets/repertoire.js','utf8'));
const carols = songs(prefix+'index.html').filter(s => s.world === 14);
const original = JSON.parse(fs.readFileSync(prefix ? 'revision-villancicos/catalogo-original.json' : 'tools/data/catalogo-original.json'));
for (const id of [901,902]) {
  const withoutT = notes => notes.map(({t,...n}) => n);
  assert.deepEqual(JSON.parse(JSON.stringify(withoutT(carols.find(s=>s.id===id).notes))), withoutT(original.find(s=>s.id===id).notes));
}
function moduleSource(name) {
  const a = html.indexOf(`    const ${name} = (() => {`);
  const b = html.indexOf(`window.${name} = ${name};`,a);
  assert.ok(a>=0 && b>a,name);
  return html.slice(a,b)+`window.${name} = ${name};`;
}
function context(initial = {}) {
  const store = new Map(Object.entries(initial));
  const nodes = new Map();
  const doc = {
    getElementById: id => nodes.get(id) || null,
    querySelector: () => null,
    createElement: tag => ({tag,style:{},remove(){ nodes.delete(this.id); }}),
    body:{appendChild(el){nodes.set(el.id,el);}},
  };
  const c = vm.createContext({console,Uint8Array,ArrayBuffer,DataView,TextDecoder,setTimeout,clearTimeout,
    document:doc, requestAnimationFrame: fn => fn(),confirm:()=>true, alert:()=>{},
    localStorage:{getItem:k=>store.get(k)||null,setItem:(k,v)=>store.set(k,v),removeItem:k=>store.delete(k)},
    SONGS:songs(prefix+'index.html'), _currentLang:'es'});
  c.window = c;
  vm.runInContext(moduleSource('MidiImport'),c);
  vm.runInContext(fs.readFileSync(prefix+'assets/repertoire.js','utf8'),c);
  vm.runInContext(moduleSource('RecitalManager'),c);
  return {c,store,nodes};
}
const {c,store,nodes} = context({'student-progress':JSON.stringify({901:{stars:3}})});
for (const s of carols) {
  const path = prefix+s.midiUrl.replace('./','');
  const buf = fs.readFileSync(path);
  const parsed = c.MidiImport.parse(buf.buffer.slice(buf.byteOffset,buf.byteOffset+buf.byteLength));
  assert.equal(parsed.format,1);
  assert.equal(parsed.tpq,480);
  assert.equal(parsed.ntrks,3);
  assert.equal(parsed.noteCount,s.notes.length);
  const analysis = c.MidiImport.analyze(parsed);
  assert.equal(analysis.voices.length,2);
  assert.deepEqual(Array.from(analysis.voices,v=>v.hand).sort(),['left','right']);
  const imported = c.MidiImport.build(parsed,analysis,s.title+'.mid');
  const tuples = notes => JSON.stringify(notes.map(n=>[n.note,n.duration,n.hand,n.t]));
  assert.equal(tuples(imported.notes),tuples(s.notes),s.title+' MIDI round trip');
  assert.equal(imported.timeSig,s.timeSig);
  assert.equal(imported.bpm.normal,s.bpm.normal);
  for (const hand of ['right','left']) {
    const line = s.notes.filter(n=>n.hand===hand);
    for (let i=0;i<line.length;i++) {
      assert.ok(Number.isFinite(line[i].t));
      assert.ok(beats[line[i].duration]>0);
      if(i) assert.ok(line[i].t >= line[i-1].t+beats[line[i-1].duration],s.title+' overlaps');
    }
  }
  const end = hand => Math.max(...s.notes.filter(n=>n.hand===hand).map(n=>n.t+beats[n.duration]));
  assert.equal(end('right'),end('left'));
  console.log('MIDI OK:',s.id,s.title,s.notes.length,'notes');
}
const ids = Array.from(c.SONGS,s=>s.id);
const progress = store.get('student-progress');
assert.equal(c.Repertoire.hide(903),true);
assert.ok(!c.SONGS.some(s=>s.id===903));
assert.equal(store.get('student-progress'),progress);
assert.deepEqual(JSON.parse(store.get('littlemaestro_hidden_songs_v1')),[903]);
const reload = context(Object.fromEntries(store));
assert.ok(!reload.c.SONGS.some(s=>s.id===903));
reload.c.RecitalManager.showPicker();
let picker = reload.nodes.get('recital-picker-overlay').innerHTML;
assert.ok(!picker.includes('id="rs-pick-903"'));
assert.ok(picker.includes('Quitar'));
assert.ok(picker.includes('Quitadas (1)'));
assert.ok(picker.includes('MIDI Navidad'));
reload.c.RecitalManager._toggleRemoved(true);
picker = reload.nodes.get('recital-picker-overlay').innerHTML;
assert.ok(picker.includes('id="rs-pick-903"'));
assert.ok(picker.includes('Restaurar'));
reload.c.RecitalManager._changeRepertoire(903,true);
assert.deepEqual(Array.from(reload.c.SONGS,s=>s.id),ids);
assert.equal(reload.store.get('student-progress'),progress);
reload.c.confirm = () => false;
reload.c.RecitalManager._changeRepertoire(904,false);
assert.ok(reload.c.SONGS.some(s=>s.id===904));
reload.c.confirm = () => true;
reload.c.RecitalManager.showPicker();
reload.c.RecitalManager._changeRepertoire(904,false);
assert.ok(!reload.c.SONGS.some(s=>s.id===904));
assert.equal(reload.store.get('student-progress'),progress);
reload.c.localStorage.setItem = () => {throw new Error('Quota');};
const length = reload.c.SONGS.length;
assert.equal(reload.c.Repertoire.hide(901),false);
assert.equal(reload.c.SONGS.length,length);
// Newly imported songs participate in the same reversible catalog.
const newSong = {id:9900,title:'Test import',isImported:true,world:99,notes:[]};
c.MidiImport.addSong(newSong);
assert.equal(c.Repertoire.hide(9900),true);
assert.ok(!c.SONGS.some(s=>s.id===9900));
assert.equal(c.Repertoire.restore(9900),true);
assert.ok(c.SONGS.some(s=>s.id===9900));
for(const id of Array.from(c.SONGS,s=>s.id)) c.Repertoire.hide(id);
c.RecitalManager.showPicker();
assert.ok(nodes.get('recital-picker-overlay').innerHTML.includes('Tu repertorio está vacío'));
c.RecitalManager._toggleRemoved(true);
assert.ok(nodes.get('recital-picker-overlay').innerHTML.includes('Restaurar'));
assert.equal(store.get('student-progress'),progress);
if(prefix) {
  assert.equal(fs.readFileSync('Little Maestro App FINAL.html','utf8'),html);
  assert.equal(fs.readFileSync('assets/repertoire.js','utf8'),fs.readFileSync(prefix+'assets/repertoire.js','utf8'));
  assert.equal(fs.readFileSync('sw.js','utf8'),fs.readFileSync(prefix+'sw.js','utf8'));
}
console.log('PASS: syntax, 10 MIDI round trips, original first two, hide/cancel/restore, persistence, imports, storage failure, empty repertoire, unchanged progress, synchronized files.');
