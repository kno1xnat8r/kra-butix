/* Tabata Trainer v4.1: Offline-Speicher. Neuer Cache-Name pro Version, alte werden gelöscht. */
const CACHE="tabata-v4.1";
const FILES=["./", "index.html", "manifest.webmanifest", "img2/bicycle_crunches.webp", "img2/breite_ls.webp", "img2/brustdruecken.webp", "img2/burpees.webp", "img2/crossbody_mc.webp", "img2/curl_press.webp", "img2/einbeinige_glute_bridges.webp", "img2/flutter_kicks.webp", "img2/glute_bridges.webp", "img2/high_knees.webp", "img2/hollow_hold.webp", "img2/hollow_rocks.webp", "img2/jump_squats.webp", "img2/jumping_jacks.webp", "img2/jumping_lunges.webp", "img2/kniebeugen.webp", "img2/kreuzheben.webp", "img2/liegestuetze.webp", "img2/mountain_climbers.webp", "img2/plank.webp", "img2/plank_jacks.webp", "img2/pull_aparts.webp", "img2/reverse_lunges.webp", "img2/russian_twists.webp", "img2/seilspringen.webp", "img2/seitheben.webp", "img2/seitl_ausfall.webp", "img2/seitstuetz.webp", "img2/shoulder_taps.webp", "img2/spiderman_ls.webp", "img2/squat_jacks.webp", "img2/squat_pulses.webp", "img2/squat_to_press.webp", "img2/stehendes_rudern.webp", "img2/superman.webp", "img2/trizepsstrecken.webp", "img2/tuck_jumps.webp", "img2/up_downs.webp", "img2/v_ups.webp", "img2/vorgeb_rudern.webp", "img2/wandsitzen.webp", "icons/apple-touch-icon.png", "icons/favicon-32.png", "icons/icon-192.png", "icons/icon-512.png", "icons/icon-maskable-192.png", "icons/icon-maskable-512.png"];
self.addEventListener("install",e=>{ e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES))); });
self.addEventListener("activate",e=>{ e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())); });
self.addEventListener("message",e=>{ if(e.data==="skipWaiting") self.skipWaiting(); });
self.addEventListener("fetch",e=>{
  if(e.request.method!=="GET") return;
  e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request).catch(()=>caches.match("index.html"))));
});
