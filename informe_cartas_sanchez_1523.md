# Cartas de Alonso Sánchez a Carlos V (BNE MSS/20214/42): informe de trabajo

Estudio histórico y lingüístico de dos cartas del embajador de Carlos V en Venecia. «Cifra», «clave» y «descifrar» se refieren solo a leer estos textos de hace 500 años.

## Estado (2026-12-27)

- **La clave de Sánchez de 1522, reconstruida por Cyphersolver, lee la carta 1 sin cambiar nada** (prueba 1, superada). Esta carta no se usó para hacer la clave.
- Los grupos de código ya dan castellano seguido. Las letras sueltas todavía no, porque la transcripción v1 junta signos parecidos (por ejemplo, la «g» de *r* y la de *l*).
- La carta 1 es del 1 de septiembre de **1524** (fecha del f. 2r y contenido del claro). Texto en claro transcrito; lectura provisional de la cifra hecha.
- Lectura de edición v1 de la cifra: unos quince renglones de 45 seguros; las «g» no se separan a la vista con estas fotos, se decide por el sentido.
- **Carta 2: tiene descifrado de la época y la clave de 1522 lo reproduce** (prueba 2, superada; acuerdo 0,64).
- Falta: mejorar el resto de la carta 1 (una persona experta; las imágenes del PDF ya son las originales de la BNE). Después, avisar a Cyphersolver y a la BNE.

## Las cartas

- **Carta 1.** Venecia, 1 de septiembre. Cuatro imágenes: f. 1r (cuatro renglones en claro y 20 de cifra), f. 1v (25 renglones de cifra y después texto en claro), f. 2r (texto en claro, fecha y firma) y el sobrescrito.
  - **El año es 1524, no 1523.** La fecha del f. 2r dice «setiembre de [mil quinientos] xxiiij» (vista ampliada; la última cifra se lee iiij). El texto en claro lo confirma: la muerte de la reina de Francia (Claudia murió en julio de 1524), «los aparejos que su rey había hecho ya contra el ejército de V. Md. y de monsieur de Borbón» (Borbón entró en Provenza en el verano de 1524) y la «restitución» que se negociaba con Venecia para el infante don Fernando. La nota de archivo «1523» del f. 1r está equivocada; la ficha de la BNE acierta (inferido con fuerza).
- **Carta 2.** Venecia, 6 de mayo de 1524 («a vj de mayo de [mil quinientos] xxiiij»). Cinco imágenes:
  - f. 1r: claro y once renglones de cifra;
  - f. 1v: siete renglones de cifra y claro;
  - f. 2r: final y firma;
  - f. 2r de la hoja aparte: **descifrado de la época**, de otra mano, «Al Rey. De Alonso Sánchez de vj de mayo 1524. A Claro …» (el «B Claro» está vacío);
  - el sobrescrito.

  Las primeras líneas del f. 1r son un calco de la tinta del f. 1v (inferido).

## Lo que dice la carta 1 (lectura provisional, 2026-12-27)

**El texto en claro** (transcrito en `resultados/claro_carta1.txt`):
- Abre así: el embajador en Génova escribe que el emperador, por cartas del 18 de julio, le manda ir a los suizos. El virrey de Nápoles escribe, el 15 de agosto, que Lope de Soria saldrá esa semana para Suiza. «Me pareció», y ahí empieza la cifra.
- **Tras la cifra, en el f. 1v:** el embajador de Francia fue a anunciar a la Señoría, vestido de luto, la muerte de la reina, y habló de los preparativos de su rey contra el ejército imperial y de Borbón.
- **En el f. 2r:**
  - el virrey le ha dado el dinero que Venecia prestó para pagar a los alemanes;
  - Sánchez negocia que se entregue al procurador del infante, a cuenta de la restitución;
  - ha llegado «un Balbus, obispo de Gurça», embajador del infante (Girolamo Balbi, obispo de Gurk desde 1523; identificación inferida), camino de Roma para dar la obediencia al papa.

**La cifra** (`resultados/lectura_provisional_carta1.txt`, aplicación mecánica, sin revisar).
- **Lo que se ve, solo con los códigos:**
  - «los de esta república»;
  - «voluntad para la conservación de Italia», dos veces;
  - «dinero … que si enviar persona»;
  - «por esto como por la razón»;
  - «lo que de parte de V. Md. les pedí: que ellos …»;
  - «que esta negociación se despache bien»;
  - «que son confederados con V. Md.»;
  - «ahun no lo dizen».
- **El tema probable** (inferido): Sánchez cuenta a Carlos V cómo pidió a Venecia que, como confederada, contribuyera con dinero o enviara persona a los suizos para la defensa de Italia, y qué le respondieron.
- **Un aviso:** el código `gim`, que la clave de 1522 da como «suyos», aquí es casi seguro **«suyços»** (los suizos), como en el claro. Es un caso claro de que la misma etiqueta puede valer otra cosa en una carta posterior.
- **Lo que falta para leerla seguida.** La v1 junta en «g» tres signos de la mano de Sánchez:
  - la g con lazo a la derecha, *r*;
  - la g de rabo recto, *l*: «el·l·os» = *ellos*, «l·es pedí»;
  - probablemente la conjunción *y*.

  Y en «z» junta *c* y *a*. Hay que mirarlos uno a uno, ampliados, en una transcripción v2.

**Lectura v2, aún parcial (2026-12-27).** Mirando los renglones ampliados a tres veces (`datos/derivados/franjas3/`) se han fijado cuatro signos más. Se apoyan en palabras que salen enteras: con·se·r·v·[a]·c·i·o·n (c1.19), negocia·c·i·o·n (c1.34-35), es·c·r·i·vi a V. Md. (c1.39, c1.44).
- La *a* con dos trazos oblicuos vale *i*. En la v1 está como «n.#.#».
- La «d» con lazo vale *c*. En la v1, «o».
- El supuesto código «ma» seguido de trazos no es un código: es *m* + *i*, «vi».
- El «9» delante de *r* vale *c*.

Script `analisis/lectura_provisional_v2.py`; resultado en `resultados/lectura_provisional_v2_carta1.txt`.

Con esto, el final de la cifra (c1.31-c1.45) se deja leer a trozos. Es una lectura provisional, no una edición: lo que va entre corchetes es dudoso o está suplido por el sentido. «[y/l]» marca la «g» que aún no se ha separado.

> … que otro [y] que así por esto como por la razón es que … me havía dicho no po[día] … enbiar persona que [l]es … no po[dían] de[xar] … lo que de parte de V. Md. [l]es pedí: que ellos … que esta negociación se despache bien, y que se … que son confederados con V. Md. … lo que pi[dieron] …
> ahun no lo dizen; y con esto no allí … porque no … proveí allí … sino que lo escrivir[ía] … a V. Md. …
> … en que si enbiar[a] persona fue … con[tri]buir en la co[s]… de lo que … suyços … escriví a V. Md. … por … que no quer[r]ían con[tri]buir en la co[s]…

- **Lo que parece decir** (inferido): Sánchez pidió a la Señoría, de parte del emperador y como confederada, que enviara persona a los suizos y contribuyera. Le respondieron con reservas, y él escribe que no querrían contribuir.
- **Lo que falta:** separar en cada renglón las tres «g» y las dos «z» mirando el signo. Las imágenes del PDF (unos 1.000 píxeles por página) limitan lo que se puede asegurar.

**Lectura de edición v1 (2026-12-27)** (`resultados/lectura_edicion_v1_carta1.txt`; ayuda en `analisis/candidatos_v2.py` → `resultados/candidatos_v2_carta1.txt`).
- **Comprobado:** ampliadas a cinco veces, todas las «g» parecen el mismo signo, una g con un lazo encima hacia la derecha. A esta resolución no se pueden separar a la vista. La transcripción v2 «signo a signo» que se buscaba no es posible con estas fotos.
- **Decisión de edición** (inferido): el valor de cada «g» se fija por el sentido.
  - *r* casi siempre: embaxado·r·es, conse·r·vación, ·r·azones, ·r·espondido.
  - *l* en el·l·os y en l·es pedía.
  - *y*, conjunción, cuando va sola: «y con esto».
  - La «z» vale *a* donde se ha podido comprobar: devi·a, havi·a acordado, confede·r·a·dos, pedi·a.
- **Lo que se lee con seguridad razonable:** unos quince renglones de 45. Ejemplos:
  - «ellos si se devía enbiar o no»;
  - «lo havía acordado y deliberado con los otros príncipes sus confederados»;
  - «por conservación de Italia»;
  - «a lo que de parte de V. Md. les pedía, que ellos … que esta negociación se despache bien y que … son confederados con V. Md.»;
  - «ahun no lo dizen, y con esto»;
  - «escriví a V. Md.»;
  - «no querrían contribuir».
- **El sentido general** (inferido): Sánchez cuenta a Carlos V su gestión ante la Señoría:
  - si Venecia debía enviar persona a los suizos;
  - la respuesta de que lo habían consultado con los otros príncipes confederados;
  - lo que él les pidió en nombre del emperador «para la conservación de Italia»;
  - que no se decidían a contribuir.

  Cuadra con el claro que precede: las cartas del 18 de julio y la misión de Lope de Soria a Suiza.
- **El resto, unos 30 renglones, está a trozos.** Mejorarlo exige mejores imágenes o una persona que conozca esta mano. La BNE da unos 1.000 px por página; el visor podría tener más, pero sería otra descarga y necesita permiso.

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

### Prueba 2 · La clave de 1522 frente al descifrado de la época de la carta 2 (2026-12-27)

- **Scripts:** `analisis/prueba_descifrado_epoca.py` (sellado); repetición corregida en `analisis/prueba_descifrado_epoca_corregida.py`.
- **Semilla:** 20330002.
- **Orden:**
  1. descifrado de la época transcrito (`resultados/descifrado_epoca_carta2.txt`);
  2. predicción sellada (commit 58337d5);
  3. cifra transcrita y fijada (c9ba612);
  4. medida.
- **Resultados:** `resultados/prueba2_calibracion.json`, `resultados/prueba2_carta2.json` y `resultados/prueba2_carta2_corregida.json`.
- **Predicción sellada:** `resultados/prueba2_prediccion.json`.

**Antes de mirar.**
- **La medida (M3):** fracción de grupos de código con valor en la clave cuyas palabras están todas en el descifrado de la época.
- **Superada** si M3 ≥ 0,60 y supera a las 200 claves barajadas. **Refutada** si M3 < 0,40 o si no pasa de su mediana.
- **Calibración:**

  | Control | Acuerdo M3 | Mejor barajada | Mediana barajadas |
  |:---|:---:|:---:|:---:|
  | Positivo: el descifrado de la época, cifrado con la clave | 1,00 | 0,56 | 0,11 |
  | Negativo: códigos al azar | 0,10 | — | — |

- **Sesgo posible:** el lector había visto el descifrado antes de copiar la cifra. Por eso solo se miden grupos de código.

**Resultado: superada.**

| Medida | Sellado | Corregido | Umbral |
|:---|:---:|:---:|:---:|
| M3, acuerdo con el descifrado de la época | 0,634 | 0,640 | 0,60 y > mejor barajada (0,36) |
| M1, cobertura de la clave | 0,944 | 0,962 | 0,60 |
| M2, parejas de palabras del *Quijote* | 0,638 | 0,638 | > mejor barajada (0,34) |

- **La corrección.** El script sellado no quitaba bien las palabras en claro escritas entre corchetes. Se colaron unas trece y una de ellas («con») contaba como código. La repetición las quita y la conclusión no cambia.
- **La lectura mecánica** (`resultados/lectura_provisional_v2_carta2.txt`) sigue casi palabra por palabra al descifrado de la época:
  > que el proveedor de los de esta república haz[ían] algun[a dificultad en] proceder … con el exército pareciendo … era fuera de lo que son obligados; fui con los de esta república sobre ello, me dixeron que … el proveedor era con[cordado] … que por beneficio de la empresa … que procediesse juntamente … verdad es que haviendo[le] alguno señalado de entrar en Francia … pero que uno … alojamiento … hasta ver que harían los enemigos … y demás desto que no se bolviessen hasta haver enteramente cobrado … del estado de Milán.

**Valores nuevos o confirmados** (inferido; confirmados por el descifrado de la época):
- `suf` = «has(ta)»;
- `ho` = «que»;
- `nuf` = «no»;
- el signo «4» vale *n* en ha·r·i·a·n y en mie·n·to, como el t4 de las notas de Cyphersolver;
- el par «∂b ∂n» que abre algunos tramos parece nulo.

**Límite.**
- Un solo lector, que conocía la clave y el descifrado.
- La carta 2 ya estaba leída en su época, así que no aporta texto nuevo. Aporta otra cosa: es la prueba más fuerte de que la clave de 1522 vale también para las cartas de 1524. Eso da peso a la lectura de la carta 1, que no tiene descifrado.
