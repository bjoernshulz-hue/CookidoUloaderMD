"""Kodiert die Bilder aus ../bilder/NN-name.jpg als PNG-Datentraeger nach serve/img/NN.png.
Die Cookidoo-Seite laedt sie per <img crossOrigin> vom lokalen Server (cors_server.py) und dekodiert die Bytes
(siehe js/upload-images.js). Aufruf im Ordner scripts/: python3 -I make_image_pngs.py"""
import sys,glob,os
sys.path.insert(0,'.')
from gen import png
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
os.makedirs('serve/img',exist_ok=True)
for f in sorted(glob.glob(BASE+'bilder/*.jpg')):
    open(f'serve/img/{os.path.basename(f)[:2]}.png','wb').write(png(open(f,'rb').read()))
print(len(os.listdir('serve/img')),'Dateien')
