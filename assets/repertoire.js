/* Reversible repertoire choices for this browser. Practice records are untouched. */
const Repertoire = (() => {
  const STORE_KEY = 'littlemaestro_hidden_songs_v1';
  const catalog = SONGS.slice();
  let hidden;
  try {
    const value = JSON.parse(localStorage.getItem(STORE_KEY) || '[]');
    hidden = new Set(Array.isArray(value) ? value.filter(Number.isSafeInteger) : []);
  } catch (_) { hidden = new Set(); }

  function remember(song) {
    if (!catalog.some(s => s.id === song.id)) catalog.push(song);
  }
  function save(next) {
    try { localStorage.setItem(STORE_KEY, JSON.stringify([...next])); }
    catch (_) {
      alert(isES() ? 'No se pudo guardar el cambio en este navegador.' : 'Could not save this change in your browser.');
      return false;
    }
    hidden = next;
    return true;
  }
  function isES() { return typeof _currentLang !== 'undefined' && _currentLang === 'es'; }
  function apply() {
    const available = catalog.filter(s => !hidden.has(s.id));
    SONGS.splice(0, SONGS.length, ...available);
  }
  function hide(id) {
    if (!catalog.some(s => s.id === id)) return false;
    const next = new Set(hidden); next.add(id);
    if (!save(next)) return false;
    apply();
    return true;
  }
  function restore(id) {
    const next = new Set(hidden); next.delete(id);
    if (!save(next)) return false;
    apply();
    return true;
  }
  function removed() { return catalog.filter(s => hidden.has(s.id)); }
  function refresh() {
    if (typeof renderQuestMap === 'function') renderQuestMap();
    if (typeof renderHomeScreen === 'function') renderHomeScreen();
    if (typeof RecitalManager !== 'undefined') RecitalManager.render();
  }
  apply();
  return { hide, restore, removed, remember, refresh };
})();
window.Repertoire = Repertoire;
