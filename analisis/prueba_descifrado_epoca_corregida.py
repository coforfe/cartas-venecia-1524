"""Prueba 2: ¿lee la clave de 1522 (Cyphersolver, sin cambios) la cifra de la carta 2 igual que el descifrado de la época?
  python3 -I analisis/prueba_descifrado_epoca.py . calibrar   -> controles; resultados/prueba2_calibracion.json
  python3 -I analisis/prueba_descifrado_epoca.py . comprobar  -> mide la carta 2; resultados/prueba2_carta2_corregida.json
Medidas (predicción en resultados/prueba2_prediccion.json):
  M3 acuerdo  = fracción de grupos de código con valor en la clave cuyas palabras están todas en el descifrado de la época
                (resultados/descifrado_epoca_carta2.txt, transcrito antes que la cifra);
  M1 cobertura y M2 parejas, como en la prueba 1.
Reutiliza las funciones de analisis/prueba_clave1522.py (norm, clave, quijote_pares, medir) sin cambiarlas."""
import importlib.util, json, random, re, sys
from pathlib import Path
SEED = 20330002
R = Path(sys.argv[1]).resolve()
FASE = sys.argv[2]
spec = importlib.util.spec_from_file_location("p1", R / "analisis/prueba_clave1522.py")
sys.argv = [sys.argv[0], str(R), "importado"]
p1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(p1)


def epoca():
    t = (R / "resultados/descifrado_epoca_carta2.txt").read_text(encoding="utf-8")
    t = " ".join(l for l in t.splitlines() if not l.startswith("#"))
    t = t.replace("V. Md.", "vuestra magestad")
    return {p1.norm(w) for w in re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+", t)} - {""}


def acuerdo(tokens, k, ep):
    base = [t.split("+")[0].rstrip("?") for t in tokens if "." not in t]
    con = [b for b in base if b in k]
    return (sum(all(w in ep for w in k[b]) for b in con) / len(con) if con else 0.0), len(con)


def barajar(tokens, k, ep, rng, veces=200):
    cods, vals = sorted(k), [k[c] for c in sorted(k)]
    out = []
    for _ in range(veces):
        v = vals[:]; rng.shuffle(v)
        out.append(acuerdo(tokens, dict(zip(cods, v)), ep)[0])
    return sorted(out)


def main():
    rng = random.Random(SEED)
    k, ep = p1.clave(), epoca()
    if FASE == "calibrar":
        inv = {}
        for c, p in sorted(k.items()):
            if len(p) == 1:
                inv.setdefault(p[0], c)
        t = (R / "resultados/descifrado_epoca_carta2.txt").read_text(encoding="utf-8")
        t = " ".join(l for l in t.splitlines() if not l.startswith("#"))
        pos = [inv.get(p1.norm(w), "." + ".".join(p1.norm(w))) for w in re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+", t)]
        neg = [rng.choice(sorted(k)) for _ in range(200)]
        b = barajar(pos, k, ep, rng)
        res = {"semilla": SEED, "palabras_epoca": len(ep),
               "positivo": {"acuerdo": acuerdo(pos, k, ep), "barajadas_max": b[-1], "barajadas_mediana": b[100]},
               "negativo_codigos_al_azar": {"acuerdo": acuerdo(neg, k, ep)}}
        (R / "resultados/prueba2_calibracion.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        tok = []
        for ln in (R / "resultados/transcripcion_v1_carta2.txt").read_text(encoding="utf-8").splitlines():
            if ln.startswith("c2."):
                txt = re.sub(r"\[[^]]*\]", " ", re.sub(r"\{[^}]*\}", " ", ln.split(" ", 1)[1]))
                tok += [t for t in txt.split() if t not in ("/",) and not t.startswith("[")]
        pares = p1.quijote_pares()
        m3, n3 = acuerdo(tok, k, ep)
        b3 = barajar(tok, k, ep, rng)
        cob, par, npar = p1.medir(tok, k, pares)
        b2 = p1.barajadas(tok, k, pares, rng)
        res = {"semilla": SEED, "grupos": len(tok), "M3_acuerdo": round(m3, 3), "M3_n": n3,
               "M3_barajadas_max": b3[-1], "M3_barajadas_mediana": b3[100],
               "M1_cobertura": round(cob, 3), "M2_parejas": round(par, 3), "M2_n": npar,
               "M2_barajadas_max": b2[-1], "M2_barajadas_mediana": b2[100],
               "fuera_del_descifrado": sorted({b for b in (t.split("+")[0].rstrip("?") for t in tok if "." not in t)
                                               if b in k and not all(w in ep for w in k[b])})}
        pred = json.loads((R / "resultados/prueba2_prediccion.json").read_text(encoding="utf-8"))
        res["superada"] = m3 >= pred["M3_minimo"] and m3 > b3[-1]
        res["refutada"] = m3 < pred["M3_refuta"] or m3 <= b3[100]
        (R / "resultados/prueba2_carta2_corregida.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
        print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
