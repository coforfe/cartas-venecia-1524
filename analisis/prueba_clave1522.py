"""Prueba 1: ¿lee la clave de Alonso Sánchez de 1522 (Cyphersolver, targets/sanchez1522) la carta 1 de MSS/20214/42?

Uso:
  python3 -I analisis/prueba_clave1522.py . calibrar   -> controles; escribe resultados/prueba1_calibracion.json
  python3 -I analisis/prueba_clave1522.py . comprobar  -> mide la carta 1; escribe resultados/prueba1_carta1.json

La clave se hizo con cartas de Sánchez de la Real Academia de la Historia; esta carta de la BNE no se usó para hacerla.
Notación de la transcripción (resultados/transcripcion_v1_carta1.txt), un renglón por línea «c1.N signos...»:
  - grupo de código: tal como se ve, en letras latinas (`xig`, `vog`, `ho`); con letras añadidas, `pac+s`;
  - letras sueltas del alfabeto de sustitución: unidas por puntos (`n.y.g`), o `.n` si es una sola;
  - `?` detrás de un grupo dudoso; `[…]` ilegible; `{claro: …}` palabras en claro.
Medidas (fijadas antes de transcribir; ver resultados/prueba1_prediccion.json):
  M1 cobertura = grupos con forma de código que están en la clave / todos los grupos con forma de código;
  M2 parejas   = de los pares de grupos de código seguidos y ambos con valor, fracción cuyas dos palabras
                 aparecen seguidas en el Quijote (ortografía normalizada); se compara con 200 claves barajadas
                 (los mismos valores repartidos al azar entre los mismos grupos).
"""
import json, random, re, sys, unicodedata
from pathlib import Path

SEED = 20330001
R = Path(sys.argv[1]).resolve()
FASE = sys.argv[2]
CODIGO = re.compile(r"^[zyxvtsrpnmlhgfdcb][aeiou][bcdfghlmno]?$")


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    w = re.sub(r"[^a-zñç]", "", w)
    w = w.replace("ç", "z").replace("v", "u").replace("j", "i").replace("y", "i").replace("h", "")
    w = re.sub(r"(.)\1", r"\1", w)
    return w


def clave():
    k = {}
    for ln in (R / "datos/raw/cyphersolver_sanchez1522/key_codes.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        cod, val = ln.split("\t", 1)
        cod = cod.strip().rstrip("?")
        val = val.split("[")[0].replace("?", "").replace("(", "").replace(")", "").strip()
        pal = [norm(p) for p in val.split()]
        pal = [p for p in pal if p]
        if cod and pal:
            k[cod] = pal
    return k


def quijote_pares():
    t = (R / "datos/referencia/pg2000_es_quijote.txt").read_text(encoding="utf-8")
    t = t[t.find("En un lugar de la Mancha"):]
    w = [norm(x) for x in re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+", t)]
    w = [x for x in w if x]
    return set(zip(w, w[1:]))


def medir(tokens, k, pares):
    """tokens: lista de grupos (cadenas) en orden. Devuelve cobertura, parejas y nº de pares."""
    base = [t.split("+")[0].rstrip("?") if "." not in t else None for t in tokens]
    cod = [b for b in base if b and CODIGO.match(b)]
    cob = sum(b in k for b in cod) / len(cod) if cod else 0.0
    n = ok = 0
    for a, b in zip(base, base[1:]):
        if a in k and b in k:
            n += 1
            ok += (k[a][-1], k[b][0]) in pares
    return cob, (ok / n if n else 0.0), n


def barajadas(tokens, k, pares, rng, veces=200):
    cods, vals = sorted(k), [k[c] for c in sorted(k)]
    out = []
    for _ in range(veces):
        v = vals[:]
        rng.shuffle(v)
        out.append(medir(tokens, dict(zip(cods, v)), pares)[1])
    return sorted(out)


def cifrar_control(k):
    """Control positivo: el descifrado de la época de la carta de Guzmán de Silva (1572), cifrado con esta clave:
    palabra con código propio -> el código; las demás -> letras sueltas."""
    inv = {}
    for c, p in sorted(k.items()):
        if len(p) == 1:
            inv.setdefault(p[0], c)
    txt = (R / "datos/referencia/control_guzman_1572_entrelineas.txt").read_text(encoding="utf-8")
    txt = " ".join(l.split(" ", 1)[1] for l in txt.splitlines() if l and not l.startswith("#"))
    txt = re.sub(r"\(([^)]*)\)", r"\1", txt)
    out = []
    for w in re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+", txt):
        n = norm(w)
        out.append(inv.get(n, "." + ".".join(n)))
    return out


def main():
    k = clave()
    pares = quijote_pares()
    rng = random.Random(SEED)
    if FASE == "calibrar":
        pos = cifrar_control(k)
        cob, par, n = medir(pos, k, pares)
        bar = barajadas(pos, k, pares, rng)
        slots = [a + b + c for a in "zyxvtsrpnmlhgfdcb" for b in "aeiou" for c in "bcdfghlmn"] + \
                [a + b for a in "zyxvtsrpnmlhgfdcb" for b in "aeiou"]
        neg = [rng.choice(slots) for _ in range(600)]
        cobn, parn, nn = medir(neg, k, pares)
        barn = barajadas(neg, k, pares, rng)
        res = {"codigos_en_clave": len(k), "huecos_posibles": len(slots),
               "positivo_guzman1572": {"grupos": len(pos), "cobertura": round(cob, 3), "parejas": round(par, 3),
                                       "pares": n, "barajadas_max": round(bar[-1], 3),
                                       "barajadas_mediana": round(bar[len(bar) // 2], 3)},
               "negativo_azar": {"grupos": len(neg), "cobertura": round(cobn, 3), "parejas": round(parn, 3),
                                 "pares": nn, "barajadas_max": round(barn[-1], 3),
                                 "barajadas_mediana": round(barn[len(barn) // 2], 3)}}
        (R / "resultados/prueba1_calibracion.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
        print(json.dumps(res, ensure_ascii=False, indent=1))
    elif FASE == "comprobar":
        pred = json.loads((R / "resultados/prueba1_prediccion.json").read_text(encoding="utf-8"))
        toks = []
        for ln in (R / "resultados/transcripcion_v1_carta1.txt").read_text(encoding="utf-8").splitlines():
            if not ln.strip() or ln.startswith("#"):
                continue
            ln = re.sub(r"\{[^}]*\}", " ", ln.split(" ", 1)[1] if " " in ln else "")
            toks += [t for t in ln.split() if t not in ("[…]", "/")]
        cob, par, n = medir(toks, k, pares)
        bar = barajadas(toks, k, pares, rng)
        base = [t.split("+")[0].rstrip("?") for t in toks if "." not in t]
        sin = sorted({b for b in base if CODIGO.match(b) and b not in k})
        dec = " ".join("/".join(k[t.split("+")[0].rstrip("?")]) if "." not in t and t.split("+")[0].rstrip("?") in k
                       else t for t in toks)
        p1 = cob >= pred["M1_umbral"]
        p2 = par > bar[-1]
        res = {"grupos": len(toks), "cobertura": round(cob, 3), "parejas": round(par, 3), "pares": n,
               "barajadas_max": round(bar[-1], 3), "barajadas_mediana": round(bar[len(bar) // 2], 3),
               "M1_supera": p1, "M2_supera": p2,
               "refutada": cob < pred["M1_refuta"] or par <= bar[len(bar) // 2],
               "superada": p1 and p2, "codigos_sin_valor": sin, "aplicacion_mecanica": dec}
        (R / "resultados/prueba1_carta1.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
        print(json.dumps({x: y for x, y in res.items() if x != "aplicacion_mecanica"}, ensure_ascii=False, indent=1))


main()
