const fs = require('node:fs');
const vm = require('node:vm');
function songs(path = fs.existsSync('index.html') ? 'index.html' : 'Little Maestro App FINAL.html') {
  const html = fs.readFileSync(path, 'utf8');
  const start = html.indexOf('const SONGS = [');
  const end = html.indexOf('\n];', start) + 3;
  return vm.runInNewContext(html.slice(start, end) + '\nSONGS;');
}
module.exports = { songs };
if (require.main === module) {
  const carols = songs().filter(s => s.world === 14);
  const beats = {whole:4,'dotted-half':3,half:2,'dotted-quarter':1.5,quarter:1,eighth:0.5,sixteenth:0.25};
  for (const s of carols) {
    const duration = hand => s.notes.filter(n => n.hand === hand).reduce((a,n) => a + beats[n.duration],0);
    console.log(s.id, s.title, 'RH:', duration('right'), 'LH:', duration('left'));
  }
}
