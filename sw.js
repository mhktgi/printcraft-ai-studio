const CACHE='printcraft-pwa-universal-v6';
const ASSETS=['./','./index.html','./style.css','./artwork.svg','./ui.js','./studio.js','./app.js','./engine.js','./image-tools.js','./worker.js','./pwa.js','./manifest.webmanifest','./icon-192.png','./icon-512.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(ASSETS))));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k.startsWith('printcraft-pwa-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||!e.request.url.startsWith(self.registration.scope))return;e.respondWith(fetch(e.request).then(r=>{if(r.ok){const copy=r.clone();e.waitUntil(caches.open(CACHE).then(c=>c.put(e.request,copy)));}return r;}).catch(async()=>{const r=await caches.match(e.request);return r||(e.request.mode==='navigate'?await caches.match('./index.html'):Response.error());}));});
