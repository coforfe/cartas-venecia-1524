# Procedencia de los datos

Los originales están en `datos/raw/`, en solo lectura, y no van a git. Las imágenes extraídas de los PDF, sin retocar, están en `datos/derivados/`.

## Biblioteca Nacional de España, MSS/20214/42

- Ficha: https://bnedigital.bne.es/bd/es/card?id=52881994-c924-4a79-a162-13990366c265. «[Cartas (2) del embajador en Venecia Alonso Sánchez al emperador Carlos V]», 2 docs. (5 h.).
- Derechos: dominio público, CC BY 4.0. Atribución: «Biblioteca Nacional de España, MSS/20214/42».
- Descargados el 2026-12-27 con permiso de la persona usuaria, con el botón «Descargar» del visor («PDF de este volumen»), y recogidos con `analisis/recoger.py`.

| Archivo | Visor | Páginas | Tamaño (bytes) | SHA-256 |
|:---|:---|:---:|:---:|:---|
| `bne_mss20214_42_carta1.pdf` | `viewer?id=1ba2b823-02b2-458e-9e75-2434f3f0f1be` | 4 | 1.125.080 | `b15c07b55e83982b893f184fe06c9b96c04dfe8d1afe9ab0c8ea5ba3c476f2a0` |
| `bne_mss20214_42_carta2.pdf` | `viewer?id=411dcd4f-1fdd-41af-b7f4-3a171c6cae81` | 5 | 1.457.233 | `ec9aa195521059ad6d9460e884da7a0f61263ff3a452cea640248c9cb2096745` |

Imágenes (anchura × altura, JPEG): carta 1: p1 1027×1446, p2 1987×1437, p3 1005×1443, p4 1146×1638 (carta de color). Carta 2: p1 1050×1485, p2 2006×1485, p3 2010×1491, p4 1501×1053, p5 1146×1638 (carta de color).

## Cyphersolver, clave de Alonso Sánchez de 1522

- Repositorio https://github.com/dbourdeau/cyphersolver, carpeta `targets/sanchez1522`, commit `55ad7a9c7ca729a8692b984f15b185a85b8b790c`. Licencia MIT. Es trabajo de los colaboradores de Cyphersolver, a partir de cartas de Sánchez de la Real Academia de la Historia; no es nuestro.
- Descargados el 2026-12-27 con permiso de la persona usuaria, con `gh api`, en `datos/raw/cyphersolver_sanchez1522/`. Solo se leen; sus programas no se descargan ni se ejecutan.

| Archivo | Tamaño (bytes) | SHA-256 |
|:---|:---:|:---|
| `key_codes.tsv` | 8.681 | `faf3c02009ed7d50e111320a4d124b80c2b5e82aa960796b8c519e0130ec36eb` |
| `sign_table_forms.tsv` | 1.021 | `22f05c07dc8a4450cb8c037fc07cc929af5d69b922461eaa03d2ce78c8b3d41c` |
| `NOTES.md` | 106.102 | `f0a9d70b8c563a802a9bd7c753e0251128631a21d88c84b081c95594b736caaf` |

## Textos de referencia (copiados del proyecto CartaRoma1573 el 2026-12-27)

No van al repositorio (`datos/` es lista blanca); se obtienen así:

| Archivo | Origen | Derechos | SHA-256 |
|:---|:---|:---:|:---|
| `datos/referencia/pg2000_es_quijote.txt` | Proyecto Gutenberg, libro 2000 (*Don Quijote*), texto plano UTF-8 | Dominio público | 8a3738c6… |
| `datos/referencia/control_guzman_1572_entrelineas.txt` | Descifrado de la época entre líneas de la carta de Guzmán de Silva, BNE Mss/783, f. 259r-v, transcrito en el proyecto de la carta de Roma de 1573 | CC BY 4.0 | f7c7c0ee… |
