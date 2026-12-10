// Opening the app: show the saved copy at once and fetch the newest copy in the background (the page notices a new build and updates).
// Everything else: network first, saved copy when offline.
const CACHE = 'dhamma-quiz-v121';
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(['./', 'index.html', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png'])).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
const pageKey = url => { const u = new URL(url); u.search = ''; u.hash = ''; return u.href; };
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  if (e.request.mode === 'navigate') {
    e.respondWith(caches.match(pageKey(e.request.url)).then(saved => {
      const net = fetch(e.request).then(r => { if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(pageKey(e.request.url), copy)).catch(() => {}); } return r; });
      if (saved) { e.waitUntil(net.catch(() => {})); return saved; }
      return net.catch(() => caches.match('./'));
    }));
    return;
  }
  if (new URL(e.request.url).search) return;   // update checks (?v=…) go straight to the network, nothing saved
  e.respondWith(
    fetch(e.request).then(r => {
      const copy = r.clone();
      caches.open(CACHE).then(c => c.put(e.request, copy)).catch(() => {});
      return r;
    }).catch(() => caches.match(e.request).then(m => m || caches.match('./')))
  );
});
