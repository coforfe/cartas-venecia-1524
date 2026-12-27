# Cartas de Alonso Sánchez a Carlos V (BNE MSS/20214/42): informe de trabajo

Estudio histórico y lingüístico de dos cartas del embajador de Carlos V en Venecia. «Cifra», «clave» y «descifrar» se refieren solo a leer estos textos de hace 500 años.

## Estado (2026-12-27)

- **La clave de Sánchez de 1522, reconstruida por Cyphersolver, lee la carta 1 sin cambiar nada** (prueba 1, superada). Esta carta no se usó para hacer la clave.
- Los grupos de código ya dan castellano seguido. Las letras sueltas todavía no, porque la transcripción v1 junta signos parecidos (por ejemplo, la «g» de *r* y la de *l*).
- Falta: una segunda pasada que separe esos signos; la lectura seguida; la carta 2 (6 de mayo de 1524); fijar el año de la carta 1.

## Las cartas

- **Carta 1.** Venecia, 1 de septiembre. Cuatro imágenes: f. 1r (cuatro renglones en claro y 20 de cifra), f. 1v (25 renglones de cifra y después texto en claro), f. 2r (texto en claro, fecha y firma) y el sobrescrito.
  - **El año, en duda.** La nota de archivo del f. 1r dice «1523» y la ficha de la BNE, 1524. El texto en claro del f. 1v habla de la muerte de la reina de Francia y del duque de Borbón. La reina Claudia murió en julio de 1524, lo que apuntaría a 1524 (inferido). La fecha escrita al final no se ha mirado aún a tamaño completo.
- **Carta 2.** Venecia, 6 de mayo de 1524, cinco imágenes. Sin mirar.

## Pruebas

### Prueba 1 · La clave de 1522 en la carta 1 (2026-12-27)

- **Scripts:** `analisis/prueba_clave1522.py` (fases `calibrar` y `comprobar`).
- **Semilla:** 20330001.
- **Orden:** predicción sellada (commit e87b633) → transcripción fijada (147b5af) → medida.
- **Resultados:** `resultados/prueba1_calibracion.json`, `resultados/prueba1_carta1.json`.
- **Predicción sellada:** `resultados/prueba1_prediccion.json`.

**Antes de mirar.**
- **La clave:** la de Cyphersolver (`key_codes.tsv`, 215 códigos), sin cambiar nada. Se hizo con cartas de Sánchez de 1522-1523 de la Real Academia de la Historia.
- **M1, cobertura:** qué parte de los grupos con forma de código tiene valor en la clave. Se pedía 0,60. Por debajo de 0,40, refutada. Al azar sale 0,23.
- **M2, parejas:** de los pares de códigos seguidos, qué fracción da dos palabras que aparecen seguidas en el *Quijote*. Debía superar a la mejor de 200 claves barajadas. Igual o por debajo de su mediana, refutada.
- **Control positivo:** el descifrado de 1572 de Guzmán de Silva, cifrado con esta clave. Da 0,87, y la mejor barajada, 0,45.
- **Control negativo:** grupos al azar. Da 0,03, y la mejor barajada, 0,23.

**Resultado.**

| Medida | Carta 1 | Hacía falta | Mejor barajada |
|:---|:---:|:---:|:---:|
| M1 cobertura | 0,954 | 0,60 | — |
| M2 parejas | 0,629 (167 pares) | más que la mejor barajada | 0,275 |

**Superada.**
- **Lo que se lee.** Con solo los códigos salen trozos como «lo de esta república», «de parte de vuestra magestad … pedí que ellos», «para la conservación de Italia», «dinero» y «persona». Esto es inferido: son lecturas mecánicas sin revisar.
- **Códigos que la clave no tiene** (12): `lio`, `lo`, `mo`, `nig`, `nof`, `ric`, `sag`, `vef`, `xim`, `yeb`, `yo`, `zuo`. Algunos pueden ser errores de lectura.

**Límite.**
- Un solo lector, que conocía las etiquetas de la clave al copiar. Eso puede inflar M1; M2 se apoya menos en ello, porque compara la clave verdadera con claves barajadas sobre la misma transcripción.
- Las imágenes del PDF son pequeñas: unos 1.000 píxeles de ancho por página.
- Las letras sueltas se copiaron con etiquetas aproximadas y no cuentan en las medidas.
