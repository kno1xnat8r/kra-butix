"""Baut aus app.src.html drei Ausführungen:
   1. Offline-Datei  -> /home/user/tabata-trainer-v<ver>-offline.html (alles eingebettet)
   2. App (PWA)      -> dist/ (für GitHub Pages: index.html, manifest, sw.js, robots.txt, icons, img2)
   3. Claude-Vorschau-> index.html (Bilder als Dateien)"""
import base64,os,json,re,sys,shutil
d=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(d,'app.src.html'),encoding='utf-8').read()
ver=re.search(r'const APP_VERSION="([^"]+)"',src).group(1)
b64=lambda p,mime:f'data:{mime};base64,'+base64.b64encode(open(os.path.join(d,p),'rb').read()).decode()
for ph,p,m in [('/*FONT_AUDIOWIDE*/','assets/audiowide.woff2','font/woff2'),('/*FONT_ORBITRON*/','assets/orbitron.woff2','font/woff2'),
               ('/*VIDEO_WEBM*/','assets/keepawake.webm','video/webm'),('/*VIDEO_MP4*/','assets/keepawake.mp4','video/mp4')]:
    assert src.count(ph)==1,ph; src=src.replace(ph,b64(p,m))
imgfiles=sorted(os.listdir(os.path.join(d,'img2')))
# Animationen: animationen/<id>.gif -> anim/<id>.mp4 (nur Übungen, die es gibt; nur neu bauen, wenn das GIF neuer ist)
import subprocess
ex_ids=set(re.findall(r'\{id:"([a-z_0-9]+)",name:',src))
os.makedirs(os.path.join(d,'anim'),exist_ok=True)
animfiles=[]
for f in sorted(os.listdir(os.path.join(d,'animationen'))) if os.path.isdir(os.path.join(d,'animationen')) else []:
    if not f.lower().endswith('.gif'): continue
    aid=f[:-4]
    if aid not in ex_ids: print('WARNUNG: unbekannte Übung, übersprungen:',f); continue
    gi=os.path.join(d,'animationen',f); mo=os.path.join(d,'anim',aid+'.mp4')
    if not os.path.exists(mo) or os.path.getmtime(mo)<os.path.getmtime(gi):
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i',gi,'-vf','fps=25,scale=trunc(iw/2)*2:trunc(ih/2)*2:flags=lanczos,format=yuv420p',
                        '-c:v','libx264','-crf','22','-preset','slow','-movflags','+faststart','-an',mo],check=True)
    animfiles.append(aid+'.mp4')
NOINDEX='<meta name="robots" content="noindex, nofollow, noarchive, nosnippet, noimageindex">'
def build(kind):
    s=src.replace('const BUILD="/*BUILD*/";',f'const BUILD="{kind}";')
    assert f'const BUILD="{kind}";' in s
    return s
# 1) Offline-Datei
out_dir=sys.argv[1] if len(sys.argv)>1 else '/home/user'
off=build('offline').replace('<!--BUILD_HEAD-->',NOINDEX)
imgs={f[:-5]:b64('img2/'+f,'image/webp') for f in imgfiles}
off=off.replace('/*IMGS*/{}',json.dumps(imgs))
off=off.replace('/*ANIMS*/{}',json.dumps({f[:-4]:b64('anim/'+f,'video/mp4') for f in animfiles}))
off_path=os.path.join(out_dir,f'tabata-trainer-v{ver}-offline.html'); open(off_path,'w',encoding='utf-8').write(off)
# 2) App (PWA)
dist=os.path.join(d,'dist'); shutil.rmtree(dist,ignore_errors=True); os.makedirs(dist+'/img2'); os.makedirs(dist+'/icons')
head='\n'.join([NOINDEX,
 '<link rel="manifest" href="manifest.webmanifest">',
 '<link rel="icon" type="image/png" sizes="32x32" href="icons/favicon-32.png">',
 '<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">',
 '<meta name="apple-mobile-web-app-capable" content="yes">',
 '<meta name="mobile-web-app-capable" content="yes">',
 '<meta name="apple-mobile-web-app-title" content="Tabata">',
 '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">'])
app=build('app').replace('<!--BUILD_HEAD-->',head).replace('/*ANIMS*/{}',json.dumps({f[:-4]:'anim/'+f for f in animfiles}))
open(dist+'/index.html','w',encoding='utf-8').write(app)
for f in imgfiles: shutil.copy(os.path.join(d,'img2',f),dist+'/img2/'+f)
os.makedirs(dist+'/anim',exist_ok=True)
for f in animfiles: shutil.copy(os.path.join(d,'anim',f),dist+'/anim/'+f)
icons=sorted(os.listdir(os.path.join(d,'pwa/icons')))
for f in icons: shutil.copy(os.path.join(d,'pwa/icons',f),dist+'/icons/'+f)
manifest={"name":"Tabata Trainer","short_name":"Tabata","description":"Tabata-Timer mit Übungsdatenbank",
 "id":"./","start_url":"./","scope":"./","display":"standalone","orientation":"any",
 "background_color":"#12062b","theme_color":"#12062b","lang":"de",
 "icons":[{"src":"icons/icon-192.png","sizes":"192x192","type":"image/png","purpose":"any"},
          {"src":"icons/icon-512.png","sizes":"512x512","type":"image/png","purpose":"any"},
          {"src":"icons/icon-maskable-192.png","sizes":"192x192","type":"image/png","purpose":"maskable"},
          {"src":"icons/icon-maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]}
open(dist+'/manifest.webmanifest','w',encoding='utf-8').write(json.dumps(manifest,ensure_ascii=False,indent=1))
precache=['./','index.html','manifest.webmanifest']+['img2/'+f for f in imgfiles]+['anim/'+f for f in animfiles]+['icons/'+f for f in icons]
sw=f'''/* Tabata Trainer v{ver}: Offline-Speicher. Neuer Cache-Name pro Version, alte werden gelöscht. */
const CACHE="tabata-v{ver}";
const FILES={json.dumps(precache)};
self.addEventListener("install",e=>{{ e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES))); }});
self.addEventListener("activate",e=>{{ e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())); }});
self.addEventListener("message",e=>{{ if(e.data==="skipWaiting") self.skipWaiting(); }});
self.addEventListener("fetch",e=>{{
  if(e.request.method!=="GET") return;
  e.respondWith(caches.match(e.request,{{ignoreSearch:true}}).then(r=>r||fetch(e.request).catch(()=>caches.match("index.html"))));
}});
'''
open(dist+'/sw.js','w',encoding='utf-8').write(sw)
open(dist+'/robots.txt','w').write('User-agent: *\nDisallow: /\n')
open(dist+'/.nojekyll','w').write('')
# 3) Claude-Vorschau
a=build('vorschau').replace('<!--BUILD_HEAD-->\n','').replace('/*ANIMS*/{}',json.dumps({f[:-4]:'anim/'+f for f in animfiles}))
head_=re.search(r'<!doctype html>.*?<title>',a,re.S).group(0)
a=a.replace(head_,'<title>',1).replace('<title>Tabata Trainer</title>','<title>Tabata Trainer</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n<meta name="claude:search" content="Vorschau eines Tabata-Intervalltrainers als Web-App mit Übungsdatenbank, eigenen Sessions aus Blöcken und Musik pro Block. Dunkles Neon-Design in Violett und Türkis. Ähnlich einem HIIT-Timer oder Workout-Planer.">',1)
a=a.replace('</style>\n</head>\n<body>','</style>',1).replace('</script>\n</body>\n</html>','</script>',1)
assert '<head>' not in a and '<body>' not in a
open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(a)
print('Animationen:',len(animfiles),animfiles)
print(ver,'| offline:',off_path,os.path.getsize(off_path)//1024,'KB | dist:',sum(len(fs) for _,_,fs in os.walk(dist)),'Dateien')
