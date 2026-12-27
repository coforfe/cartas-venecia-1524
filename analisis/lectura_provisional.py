"""Lectura provisional de la carta 1: aplica la clave de 1522 (sin cambios) a la transcripción v1, renglón a renglón.
Códigos -> palabra de la clave; letras sueltas -> valor aproximado entre corchetes (sin separar aún signos parecidos).
Uso: python3 -I analisis/lectura_provisional.py .   Escribe resultados/lectura_provisional_carta1.txt"""
import re, sys
from pathlib import Path
R = Path(sys.argv[1]).resolve()
k = {}
for ln in (R / "datos/raw/cyphersolver_sanchez1522/key_codes.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    c, v = ln.split("\t", 1)
    k[c.strip().rstrip("?")] = v.split("[")[0].replace("?", "").strip()
# Valores aproximados de las etiquetas de la v1 (notas de Cyphersolver; «g» aún mezcla r, l e y; «z», c y a)
alfa = {"n": "a", "y": "e", "g": "r", "#": "o", "z": "c", "tt": "p", "ao": "p", "m": "v", "qq": "s", "9": "l", "o": "x",
        "P": "f", "cf": "e", "&": "n", "4": "e", "∞": "g", "A": "z", "l": "l", "b": "b", "t": "t", "i": "i", "X": "h", "f": "f"}
out = []
for ln in (R / "resultados/transcripcion_v1_carta1.txt").read_text(encoding="utf-8").splitlines():
    if not ln.strip() or ln.startswith("#"):
        continue
    nom, txt = ln.split(" ", 1)
    pal = []
    for t in txt.split():
        if "." in t:
            pal.append("[" + "".join(alfa.get(s, "?") for s in t.strip(".").split(".")) + "]")
        else:
            base, *suf = t.split("+")
            b = base.rstrip("?")
            v = k.get(b, "«" + b + "»")
            pal.append(v.upper() + "".join("[" + "".join(alfa.get(s, s) for s in x) + "]" for x in suf))
    out.append(f"{nom}  " + " ".join(pal))
(R / "resultados/lectura_provisional_carta1.txt").write_text(
    "# Lectura provisional y mecánica de la cifra de la carta 1 con la clave de 1522 de Cyphersolver, sin cambios.\n"
    "# MAYÚSCULAS = código de la clave; [..] = letras sueltas con valor aproximado (la v1 no separa signos parecidos); «..» = código sin valor.\n"
    + "\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
