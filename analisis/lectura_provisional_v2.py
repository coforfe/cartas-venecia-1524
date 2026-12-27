"""Lectura provisional v2 de la carta 1: la misma transcripción v1, con los valores de signo revisados el 2026-12-27
mirando los renglones ampliados a 3x (datos/derivados/franjas3/):
  - «a» con dos trazos oblicuos (en la v1 «n.#.#» o «n.#») = i   [ai de sign_table_forms.tsv]
  - «d» con lazo (en la v1 «o») = c                              [e9]
  - «ma» seguido de trazos (en la v1 «ma .#...») no es el código ma, sino m + ai = vi
  - «9» delante de g = c (es-cri-vi)
  - «z» = c o a (dos signos parecidos; la de rabo cruzado es a): se deja c|a
Comprobado en: con-se-r-v-[a]-c-i-o-n (c1.19), negocia-c-i-o-n (c1.34-35), es-c-r-i-vi a V. Md. (c1.39, c1.44).
Uso: python3 -I analisis/lectura_provisional_v2.py .   Escribe resultados/lectura_provisional_v2_carta1.txt"""
import sys
from pathlib import Path
R = Path(sys.argv[1]).resolve()
k = {}
for ln in (R / "datos/raw/cyphersolver_sanchez1522/key_codes.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    c, v = ln.split("\t", 1)
    k[c.strip().rstrip("?")] = v.split("[")[0].replace("?", "").strip()
alfa = {"n": "a", "y": "e", "g": "r", "#": "o", "z": "(c|a)", "tt": "p", "ao": "p", "m": "v", "qq": "s", "9": "l", "o": "c",
        "P": "f", "cf": "e", "&": "n", "4": "e", "∞": "g", "A": "z", "l": "l", "b": "b", "t": "t", "i": "i", "X": "h", "f": "f"}


def deletrear(s):
    out, i = [], 0
    while i < len(s):
        if s[i] == "n" and i + 1 < len(s) and s[i + 1] == "#":
            i += 2 + (i + 2 < len(s) and s[i + 2] == "#")
            out.append("i")
            continue
        if s[i] == "9" and i + 1 < len(s) and s[i + 1] == "g":
            out.append("c"); i += 1; continue
        out.append(alfa.get(s[i], "?")); i += 1
    return "".join(out)


lineas = []
for ln in (R / "resultados/transcripcion_v1_carta1.txt").read_text(encoding="utf-8").splitlines():
    if not ln.startswith("c1."):
        continue
    nom, txt = ln.split(" ", 1)
    toks, pal, j = txt.split(), [], 0
    while j < len(toks):
        t = toks[j]
        if t == "ma" and j + 1 < len(toks) and toks[j + 1].startswith(".#"):
            s = toks[j + 1].strip(".").split(".")
            while s and s[0] == "#":
                s = s[1:]
            pal.append("vi" + deletrear(s)); j += 2; continue
        if "." in t:
            pal.append(deletrear(t.strip(".").split(".")))
        else:
            base, *suf = t.split("+")
            b = base.rstrip("?")
            pal.append(k.get(b, "«" + b + "»").upper() + "".join(alfa.get(x, x) for x in suf))
        j += 1
    lineas.append(f"{nom}  " + " ".join(pal))
(R / "resultados/lectura_provisional_v2_carta1.txt").write_text(
    "# Lectura provisional v2 (mecánica) de la cifra de la carta 1: clave de 1522 sin cambios + valores de signo revisados (ver el script).\n"
    "# MAYÚSCULAS = código; minúsculas = letras sueltas; (c|a) = signo no separado aún; «..» = código sin valor.\n"
    + "\n".join(lineas) + "\n", encoding="utf-8")
print("\n".join(lineas))
