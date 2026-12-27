/* Chat PC — service worker
   Cacheia apenas o shell do app. NUNCA toca em chamada de API: o
   servidor OpenCode (local em 127.0.0.1:4096 ou atras de um tunel
   https) passa sempre direto pela rede.

   Regra simples: so entra em cache o que for da MESMA origem da
   pagina e nao tiver /api/ no caminho. Qualquer outra origem,
   tunel inclusive, o service worker nem olha.

   v4: as tres bibliotecas sairam do CDN e vivem em vendor/. Entraram
   no SHELL para que o app funcione offline ja na primeira instalacao,
   e nao so depois que uma visita online as tenha cacheado de passagem.

   v4 tambem muda a estrategia da PAGINA (so dela) para rede-primeiro:
   antes, trocar o index.html exigia Ctrl+Shift+R, porque o
   stale-while-revalidate devolvia a copia velha e so atualizava na
   abertura seguinte. Agora, com rede, voce ve a versao nova na hora;
   sem rede, cai no cache como antes. */
const CACHE = 'chatpc-v4';
const SHELL = [
  './',
  './index.html',
  './manifest.json',
  './vendor/marked.min.js',
  './vendor/purify.min.js',
  './vendor/highlight.min.js'
];

self.addEventListener('install', e => {
  e.waitUntil(
    caches.open(CACHE)
      .then(c => c.addAll(SHELL).catch(() => {}))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;

  let url;
  try { url = new URL(req.url); } catch (_) { return; }

  // Outra origem (tunel, fontes, qualquer coisa): deixa o browser resolver.
  if (url.origin !== self.location.origin) return;

  // Mesma origem, mas e API: nunca cacheia.
  if (/\/api\//.test(url.pathname)) return;

  // A pagina em si: rede primeiro, cache so como rede de seguranca.
  if (req.mode === 'navigate') {
    e.respondWith(
      fetch(req).then(res => {
        if (res && res.ok) {
          const copy = res.clone();
          caches.open(CACHE).then(c => c.put(req, copy)).catch(() => {});
        }
        return res;
      }).catch(() => caches.match(req).then(hit => hit || caches.match('./index.html')))
    );
    return;
  }

  // Resto do shell (vendor/, manifest, icones): stale-while-revalidate.
  e.respondWith(
    caches.match(req).then(hit => {
      const net = fetch(req).then(res => {
        if (res && res.ok) {
          const copy = res.clone();
          caches.open(CACHE).then(c => c.put(req, copy)).catch(() => {});
        }
        return res;
      }).catch(() => hit);
      return hit || net;
    })
  );
});
