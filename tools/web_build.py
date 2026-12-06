# Construit le site PWA de Kazemori (pour GitHub Pages + TWA) dans ../web à partir de v10/sylvaria-v10.html
import os, shutil, json, re, hashlib
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__)); sp = os.path.dirname(here)
out = os.path.join(sp, 'web')
if os.path.isdir(out): shutil.rmtree(out)
os.makedirs(out)
game = open(os.path.join(sp, 'v10', 'sylvaria-v10.html')).read()
tag = re.search(r"BUILD_TAG = '([^']+)'", game).group(1)
head = ('<!doctype html><html lang="fr"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
        '<meta name="theme-color" content="#0d0b09"><meta name="mobile-web-app-capable" content="yes">'
        '<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icons/icon-192.png">'
        '<link rel="apple-touch-icon" href="icons/icon-192.png">')
sw = ("<script>if('serviceWorker' in navigator){addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));}</script>")
open(os.path.join(out, 'index.html'), 'w').write(head + game + sw + '</body></html>')
for d in ('music', 'sfx'): shutil.copytree(os.path.join(sp, 'zt', d), os.path.join(out, d))
os.makedirs(os.path.join(out, 'icons'))
src = Image.open(os.path.join(sp, 'icon', 'icon1024.png')).convert('RGB')
for s in (192, 512): src.resize((s, s), Image.LANCZOS).save(os.path.join(out, 'icons', f'icon-{s}.png'))
# icône « maskable » : le dessin dans la zone sûre (80 %) sur fond nuit
m = Image.new('RGB', (512, 512), (13, 11, 9)); m.paste(src.resize((410, 410), Image.LANCZOS), (51, 51)); m.save(os.path.join(out, 'icons', 'maskable-512.png'))
man = {"name": "Kazemori", "short_name": "Kazemori", "description": "Roguelike deckbuilder : quatre Gardiens animaux contre la Rouille.",
       "lang": "fr", "start_url": "./", "scope": "./", "display": "fullscreen", "orientation": "landscape",
       "background_color": "#0d0b09", "theme_color": "#0d0b09",
       "icons": [{"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
                 {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
                 {"src": "icons/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}
json.dump(man, open(os.path.join(out, 'manifest.webmanifest'), 'w'), ensure_ascii=False, indent=1)
media = sorted('./' + os.path.relpath(os.path.join(r, f), out).replace(os.sep, '/') for d in ('music', 'sfx') for r, _, fs in os.walk(os.path.join(out, d)) for f in fs)
ver = tag + '-' + hashlib.md5(open(os.path.join(out, 'index.html'), 'rb').read()).hexdigest()[:8]
swjs = open(os.path.join(here, 'sw_template.js')).read().replace('__VER__', ver).replace('__MEDIA__', json.dumps(media))
open(os.path.join(out, 'sw.js'), 'w').write(swjs)
open(os.path.join(out, '.nojekyll'), 'w').write('')
print('web', ver, len(media), 'médias')
