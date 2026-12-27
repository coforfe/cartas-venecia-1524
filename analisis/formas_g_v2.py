"""Copia por formas (2026-12-27, petición de Cyphersolver en el issue 4437). Lee la carta 1 con la transcripción v2, donde cada «g» suelta
lleva su forma (gl = r, ql = l, g9 = y, gq = q, g? = r por defecto), y lo demás como en analisis/lectura_provisional_v2.py.
Prueba (sin predicción sellada): ¿mejora el castellano al dar a cada g el valor de su forma?
  nota = log-prob. media por letra de las letras sueltas, con trigramas del Quijote;
  v1 = todas las g = r (como en la lectura provisional v2);
  control = 200 repartos al azar de los mismos valores (r, l, y, q) entre las mismas g (p = fracción con nota >= la de las formas).
Escribe resultados/lectura_formas_v2_carta1.txt y resultados/formas_g_v2.json.  Uso: python3 -I analisis/formas_g_v2.py ."""
import json, math, random, re, sys, unicodedata
from collections import Counter
from pathlib import Path
R = Path(sys.argv[1]).resolve(); SEED = 20300001
k = {}
for ln in (R / "datos/raw/cyphersolver_sanchez1522/key_codes.tsv").read_text(encoding="utf-8").splitlines()[1:]:
    c, v = ln.split("\t", 1); k[c.strip().rstrip("?")] = v.split("[")[0].replace("?", "").strip()
alfa = {"n": "a", "y": "e", "#": "o", "z": "(c|a)", "tt": "p", "ao": "p", "m": "v", "qq": "s", "9": "l", "o": "c",
        "P": "f", "cf": "e", "&": "n", "4": "e", "∞": "g", "A": "z", "l": "l", "b": "b", "t": "t", "i": "i", "X": "h", "f": "f"}
FORMA = {"gl": "r", "ql": "l", "g9": "y", "gq": "q", "g?": "r"}


def deletrear(s, gval):
    out, i = [], 0
    while i < len(s):
        if s[i] == "n" and i + 1 < len(s) and s[i + 1] == "#":
            i += 2 + (i + 2 < len(s) and s[i + 2] == "#"); out.append("i"); continue
        if s[i] == "9" and i + 1 < len(s) and s[i + 1] in FORMA:
            out.append("c"); i += 1; continue
        out.append(gval(s[i]) if s[i] in FORMA else alfa.get(s[i], "?")); i += 1
    return "".join(out)


def leer(gval):
    lineas, sueltas = [], []
    for ln in (R / "resultados/transcripcion_v2_carta1.txt").read_text(encoding="utf-8").splitlines():
        if not ln.startswith("c1."): continue
        nom, txt = ln.split(" ", 1); toks, pal, j = txt.split(), [], 0
        while j < len(toks):
            t = toks[j]
            if t == "ma" and j + 1 < len(toks) and toks[j + 1].startswith(".#"):
                s = toks[j + 1].strip(".").split(".")
                while s and s[0] == "#": s = s[1:]
                w = "vi" + deletrear(s, gval); pal.append(w); sueltas.append(w); j += 2; continue
            if "." in t:
                w = deletrear(t.strip(".").split("."), gval); pal.append(w); sueltas.append(w)
            else:
                base, *suf = t.split("+"); b = base.rstrip("?")
                pal.append(k.get(b, "«" + b + "»").upper() + "".join(gval(x) if x in FORMA else alfa.get(x, x) for x in suf))
            j += 1
        lineas.append(f"{nom}  " + " ".join(pal))
    return lineas, sueltas


def norm(t):
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z]", "", t.replace("v", "u").replace("j", "i").replace("y", "i"))


q = norm((R / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8")[5000:])
tri, bi = Counter(q[i:i+3] for i in range(len(q)-2)), Counter(q[i:i+2] for i in range(len(q)-1))
def nota(ws):
    s = n = 0
    for w in ws:
        w = norm(re.sub(r"\(c\|a\)", "c", w))
        for i in range(2, len(w)): s += math.log((tri[w[i-2:i+1]] + 0.1) / (bi[w[i-2:i]] + 2.6)); n += 1
    return s / n
lin, su = leer(lambda f: FORMA[f])
_, su1 = leer(lambda f: "r")
orden = []  # valores de las formas en el orden en que se leen, para barajarlos
_, _ = leer(lambda f: orden.append(FORMA[f]) or FORMA[f])
rng = random.Random(SEED); bar = []
for _ in range(200):
    v = orden[:]; rng.shuffle(v); it = iter(v); bar.append(nota(leer(lambda f: next(it))[1]))
bar.sort(); real = nota(su)
res = {"semilla": SEED, "g_sueltas": len(orden), "formas": dict(sorted(Counter(orden).items())),
       "nota_formas": round(real, 4), "nota_todas_r": round(nota(su1), 4),
       "barajadas_mediana": round(bar[100], 4), "barajadas_max": round(bar[-1], 4), "p": round(sum(b >= real for b in bar) / 200, 3)}
(R / "resultados/formas_g_v2.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
(R / "resultados/lectura_formas_v2_carta1.txt").write_text("# Lectura mecánica con la transcripción v2 (g por formas: gl=r, ql=l, g9=y, gq=q). Ver analisis/formas_g_v2.py.\n" + "\n".join(lin) + "\n", encoding="utf-8")
print(json.dumps(res, ensure_ascii=False, indent=1))
