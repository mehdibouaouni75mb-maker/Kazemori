// Service worker de Kazemori : la page passe d'abord par le réseau (mise à jour immédiate), puis le cache si hors ligne.
const VER = 'v199-dbcf3846', CORE = 'kz-core-' + VER, MEDIA = 'kz-media-v2';
const CORE_FILES = ['./', './index.html', './game.html', './manifest.webmanifest', './icons/icon-192.png', './icons/icon-512.png'];
const MEDIA_FILES = ["./music/accueil.mp3", "./music/boss1.mp3", "./music/boss2.mp3", "./music/boss3.mp3", "./music/camp.mp3", "./music/combat.mp3", "./music/defaite.mp3", "./music/elite.mp3", "./music/fin.mp3", "./music/marchand.mp3", "./music/mystere.mp3", "./sfx/melange.mp3"];
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(CORE).then(c => c.addAll(CORE_FILES)).then(() => caches.open(MEDIA)).then(c => Promise.all(MEDIA_FILES.map(u => c.match(u).then(h => h || c.add(u).catch(() => {})))))); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => (k.startsWith('kz-core-') && k !== CORE) || (k.startsWith('kz-media-') && k !== MEDIA)).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const r = e.request; if (r.method !== 'GET') return;
  const u = new URL(r.url);
  if (r.mode === 'navigate' || (u.origin === location.origin && /\/(index|game)\.html$/.test(u.pathname))) {
    const key = u.pathname.endsWith('game.html') ? './game.html' : './index.html';
    e.respondWith(fetch(r).then(res => { const cp = res.clone(); caches.open(CORE).then(c => c.put(key, cp)); return res; }).catch(() => caches.match(key)));
    return;
  }
  // médias, icônes, polices : cache d'abord, puis réseau (et on garde une copie)
  e.respondWith(caches.match(r).then(h => h || fetch(r).then(res => { if (res.ok || res.type === 'opaque') { const cp = res.clone(); caches.open(MEDIA).then(c => c.put(r, cp)); } return res; })));
});
