/* Little Maestro - service worker
 *
 * Goal: once the app has been opened with a connection, it keeps working
 * without one. That matters here because the piano sound and the fonts
 * come from CDNs, so a plain "installed" app would be silent offline.
 *
 * Nothing is pre-listed by path: the HTML file gets renamed from time to
 * time, and a precache list would break the moment it did. Instead every
 * GET is cached the first time it succeeds.
 */

const VERSION = 'v6';   // Free Play: Practice Again keeps the song, read-only score
const CACHE   = 'little-maestro-' + VERSION;

self.addEventListener('install', () => {
  // Take over as soon as possible; there is only ever one page.
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(
      keys.filter(k => k.startsWith('little-maestro-') && k !== CACHE)
          .map(k => caches.delete(k))
    );
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;

  const url = new URL(req.url);
  if (url.protocol !== 'http:' && url.protocol !== 'https:') return;

  const isDocument = req.mode === 'navigate' || req.destination === 'document';

  if (isDocument) {
    // Network first. The app is a single HTML file that keeps being
    // edited, so a fresh copy must always win when the network is there;
    // the cached copy is only the offline fallback.
    event.respondWith((async () => {
      try {
        const fresh = await fetch(req);
        const cache = await caches.open(CACHE);
        cache.put(req, fresh.clone());
        return fresh;
      } catch (err) {
        const cached = await caches.match(req, { ignoreSearch: true });
        if (cached) return cached;
        throw err;
      }
    })());
    return;
  }

  // Everything else - icons, fonts, the soundfont - changes rarely and is
  // worth having instantly: serve from the cache, fill it in on a miss.
  event.respondWith((async () => {
    const cached = await caches.match(req, { ignoreSearch: true });
    if (cached) return cached;
    try {
      const res = await fetch(req);
      // Opaque responses (no-cors) have status 0 but are still worth keeping.
      if (res && (res.ok || res.type === 'opaque')) {
        const cache = await caches.open(CACHE);
        cache.put(req, res.clone());
      }
      return res;
    } catch (err) {
      throw err;
    }
  })());
});
