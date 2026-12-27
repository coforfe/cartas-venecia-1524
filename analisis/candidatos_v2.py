"""Ayuda para la transcripción v2 de la carta 1 (edición, no prueba): para cada grupo de letras sueltas de la v1, prueba
los valores posibles de los signos que la v1 no separa y se queda con las lecturas que son palabras del Quijote
(o, si el grupo va pegado a un código, con las que forman palabra con él). Signos ambiguos:
  g -> r | l | y     z -> c | a     4 -> e | n
Los demás, con los valores de analisis/lectura_provisional_v2.py. El resultado es una propuesta que hay que mirar
en la foto; no decide nada por sí sola.
Uso: python3 -I analisis/candidatos_v2.py .   Escribe resultados/candidatos_v2_carta1.txt"""
import itertools, re, sys, unicodedata
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]).resolve()
def norm(w):
    w = unicodedata.normalize("NFD", w.lower()); w = "".join(c for c in w if not unicodedata.combining(c))
    return re.sub(r"[^a-zñ]", "", w).replace("ç", "z")
q = (R / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8")
q = q[q.find("En un lugar de la Mancha"):]
voc = Counter(norm(w) for w in q.split()); voc = Counter({w: n for w, n in voc.items() if w})
fijo = {"n": "a", "y": "e", "#": "o", "tt": "p", "ao": "p", "m": "v", "qq": "s", "9": "l", "o": "c", "P": "f", "cf": "e",
        "&": "n", "∞": "g", "A": "z", "l": "l", "b": "b", "t": "t", "i": "i", "X": "h", "f": "f"}
amb = {"g": ["r", "l", "y"], "z": ["c", "a"], "4": ["e", "n"]}
def piezas(s):
    out, i = [], 0
    while i < len(s):
        if s[i] == "n" and i + 1 < len(s) and s[i + 1] == "#":
            i += 2 + (i + 2 < len(s) and s[i + 2] == "#"); out.append(["i"]); continue
        if s[i] == "9" and i + 1 < len(s) and s[i + 1] == "g":
            out.append(["c"]); i += 1; continue
        out.append(amb.get(s[i], [fijo.get(s[i], "?")])); i += 1
    return out
def variantes(s):
    return ["".join(p) for p in itertools.product(*piezas(s))]
def mejor(vs):
    ok = sorted({v for v in vs if voc.get(v.replace("v", "u").replace("u", "u"), 0) or voc.get(v, 0)}, key=lambda v: -voc.get(v, 0))
    return ok
lin = []
for ln in (R / "resultados/transcripcion_v1_carta1.txt").read_text(encoding="utf-8").splitlines():
    if not ln.startswith("c1."):
        continue
    nom, txt = ln.split(" ", 1)
    for t in txt.split():
        if "." in t and any(c in t.split(".") for c in amb):
            s = t.strip(".").split(".")
            vs = variantes(s)
            ok = mejor(vs)
            lin.append(f"{nom}\t{t}\t{'|'.join(ok[:4]) if ok else '-'}\t({len(vs)} variantes)")
txt = "# Candidatos para los signos no separados (g, z, 4) en cada grupo de letras sueltas de la v1. Propuesta; hay que mirar la foto.\n" + "\n".join(lin) + "\n"
(R / "resultados/candidatos_v2_carta1.txt").write_text(txt, encoding="utf-8")
print(txt)
