"""Recoge en datos/raw el PDF recién descargado del visor de la BNE (carta N de MSS/20214/42) y lo comprueba.
Uso: python3 -I analisis/recoger.py . N   (espera hasta 9 min a un PDF nuevo en ~/Downloads)"""
import sys, time, hashlib, shutil
from pathlib import Path
import pymupdf
R, n = Path(sys.argv[1]).resolve(), int(sys.argv[2])
dst = R / f"datos/raw/bne_mss20214_42_carta{n}.pdf"
assert not dst.exists(), "ya existe: no se sobrescribe"
t0 = time.time(); fin = t0 + 540; c = []
while time.time() < fin:
    c = sorted(p for p in Path.home().glob("Downloads/*.pdf") if p.stat().st_mtime > t0 - 5)
    if c and all(a.stat().st_size == (time.sleep(1) or a.stat().st_size) for a in c): break
    time.sleep(1)
assert len(c) == 1, f"hay {len(c)} archivos nuevos: {c}"
h = hashlib.sha256(c[0].read_bytes()).hexdigest()
for v in R.glob("datos/raw/*.pdf"):
    assert hashlib.sha256(v.read_bytes()).hexdigest() != h, f"repetido: igual que {v.name}"
nombre = c[0].name
shutil.copy2(c[0], dst); assert hashlib.sha256(dst.read_bytes()).hexdigest() == h
c[0].unlink()  # la copia de Descargas la acaba de crear esta misma descarga
d = pymupdf.open(dst)
(R / "datos/derivados").mkdir(parents=True, exist_ok=True)
for i, pg in enumerate(d):
    for im in pg.get_images(full=True)[:1]:
        x = d.extract_image(im[0])
        (R / f"datos/derivados/carta{n}_p{i+1}.{x['ext']}").write_bytes(x["image"])
        print(f"  p{i+1}", x["width"], "x", x["height"], x["ext"])
print(n, nombre, dst.stat().st_size, "páginas", len(d), time.strftime("%H:%M"), h)
