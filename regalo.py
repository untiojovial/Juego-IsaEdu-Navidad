"""Empaquetado local. La clave nunca se incluye en el repositorio."""
from pathlib import Path
import base64, os, sys, io, zipfile, getpass
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def seal(name, data, path):
    nonce = os.urandom(12)
    path.write_bytes(nonce + cipher.encrypt(nonce, data, name.encode()))

if sys.argv[1:] == ['abrir']:
    key = getpass.getpass('Enlace completo o clave: ').strip().split('#')[-1]
    raw = Path('proyecto.bin').read_bytes()
    plain = AESGCM(base64.urlsafe_b64decode(key+'=')).decrypt(raw[:12],raw[12:],b'source')
    with Path('proyecto.zip').open('xb') as f:
        f.write(plain)
elif sys.argv[1:] == ['guardar']:
    path = Path('.local-key')
    if not path.exists():
        with os.fdopen(os.open(path, os.O_CREAT|os.O_EXCL|os.O_WRONLY, 0o600),'wb') as f:
            f.write(base64.urlsafe_b64encode(os.urandom(32)).rstrip(b'='))
    cipher = AESGCM(base64.urlsafe_b64decode(path.read_bytes()+b'='))
    archive = io.BytesIO()
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
        for folder,name in [(Path('.'),'classic'),(Path('3d'),'mini')]:
            for filename in ['index.html','main.ts','style.css','package.json','package-lock.json','smoke.py','offline.mjs','tsconfig.json','world.ts' if name=='mini' else 'tree.ts']:
                z.write(folder/filename)
            for image in sorted((folder/'public/art').glob('*.jpg')):
                z.write(image)
            z.write(folder/'README.md' if name=='mini' else 'LEEME-juego.md',folder/'README.md')
            seal(name,(folder/'dist/Debajo-de-la-bandera.html').read_bytes(),Path('docs',name+'.bin'))
    seal('source',archive.getvalue(),Path('proyecto.bin'))
else:
    sys.exit('Uso: python regalo.py abrir | guardar')
