# Las cartas de Alonso Sánchez desde Venecia, 1524: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1530-1687](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).**

> **Estado:**
> - **La clave de 1522 reconstruida por [Cyphersolver](https://github.com/dbourdeau/cyphersolver) lee las dos cartas sin cambios.**
> - **Carta 1 (1 de septiembre de 1524):** no tiene descifrado de la época y no hemos encontrado ninguna lectura anterior. De su cifra se lee con seguridad razonable un tercio, unos 15 renglones de 45; el resto va a trozos.
> - **Carta 2 (6 de mayo de 1524):** conserva el descifrado de la época, y la clave lo reproduce.
> - **Falta** que lo revise una persona experta.

**Ir a:** [Qué dicen](#qué-dicen-las-cartas-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

## Resumen ejecutivo

*Última actualización: 27 de diciembre de 2026.*

Alonso Sánchez era el embajador de Carlos V en Venecia. Las dos cartas al emperador que se estudian aquí se conservan en la Biblioteca Nacional de España, MSS/20214/42. Están en parte en cifra.

Este es un estudio histórico y lingüístico. «Cifra», «clave» y «descifrar» se refieren solo a estos textos del siglo XVI.

![El folio 1r de la carta 1: cuatro renglones en claro, «Haviendo me escrito el embaxador de V. Md. que esta en Genova…», y debajo renglones de grupos de letras como «ho», «xig», «pac»](docs/img/carta1_f1r.jpg)

*Carta 1, f. 1r. Arriba, el texto en claro; debajo empieza la cifra. Foto: Biblioteca Nacional de España, MSS/20214/42, CC BY 4.0; recortada.*

### Lo que sabemos

- **La clave es de Cyphersolver, no nuestra.** La reconstruyeron a partir de otra carta de Sánchez, de 1522, y de la reconstrucción de Tomokiyo (2025). Aquí solo se ha probado en estas dos cartas, que no se usaron para hacerla.
- **Carta 1 (prueba 1).** Antes de copiar la cifra sellamos lo que tenía que salir:
  - la clave da valor al 95 % de los grupos de código (hacía falta el 60 %);
  - el 63 % de las parejas de palabras seguidas aparece en el *Quijote*; la mejor de 200 claves barajadas llega al 28 %.
- **Carta 2 (prueba 2).** El 64 % de los grupos de código dicen lo mismo que el descifrado de la época. Hacía falta el 60 %, y la mejor clave barajada se queda en el 36 %.
- **La carta 1 es de 1524, no de 1523.** Lo dice la fecha escrita, «setiembre de [mil quinientos] xxiiij», y lo confirma el contenido: la muerte de la reina Claudia de Francia (julio de 1524) y la campaña de Borbón. La nota de archivo «1523» está equivocada.

### Lo que no sabemos

- **Dos tercios de la cifra de la carta 1.** A esta resolución, la misma «g» parece valer *r*, *l* o *y*, y su valor se ha decidido por el sentido.
- **Cuánto falla la transcripción.** La hizo un solo lector, un modelo de Claude, que conocía la clave. En la carta 2 había visto ya el descifrado de la época.

## Qué dicen las cartas, en español y en inglés

### Carta 1 · Venecia, 1 de septiembre de 1524

- **El claro de antes** cuenta que el emperador, por cartas del 18 de julio, mandaba ir a los suizos. El virrey de Nápoles avisó de que Lope de Soria salía para Suiza.
- **La cifra** (inferido) cuenta la gestión de Sánchez ante la Señoría:
  - si Venecia debía enviar también persona a los suizos;
  - la respuesta, que lo habían consultado con los otros príncipes confederados;
  - lo que él les pidió en nombre del emperador «para la conservación de Italia»;
  - y que no se decidían a contribuir.
- **El claro de después:**
  - el embajador francés anunció de luto la muerte de la reina de Francia;
  - Venecia prestó dinero para pagar a los alemanes;
  - llegó «un Balbus, obispo de Gurça», enviado del infante don Fernando.

Trozos de la cifra que se leen con seguridad razonable:

> «ellos si se devía enbiar o no» · «lo havía acordado y deliberado con los otros príncipes sus confederados» · «voluntad para la conservación de Italia» · «a lo que de parte de V. Md. les pedía, que ellos … que esta negociación se despache bien … que son confederados con V. Md.» · «ahun no lo dizen, y con esto» · «escriví a V. Md.» · «no querrían contribuir»

*In English.* Letter 1 is dated Venice, 1 September 1524. The cipher (inferred) reports Sánchez's dealings with the Signoria:
- whether Venice should also send someone to the Swiss;
- the answer, that they had consulted the other confederate princes;
- what he asked of them in the Emperor's name «for the preservation of Italy»;
- and that they would not commit to contributing.

About a third of the cipher reads with reasonable confidence; the rest is fragmentary.

### Carta 2 · Venecia, 6 de mayo de 1524

El descifrado de la época, en una hoja aparte, de otra mano y encabezado «A Claro», dice:
- el proveedor veneciano ponía dificultades para avanzar con el ejército imperial;
- Venecia contestó que ya estaba de acuerdo con el virrey y que avanzaría «juntamente con el felicíssimo exército de V. Md.», aunque sin entrar en Francia;
- y que no volverían «hasta haver enteramente cobrado todas las tierras del estado de Milán».

La lectura con la clave de 1522 sigue a ese descifrado casi palabra por palabra.

*In English.* Letter 2, Venice, 6 May 1524, keeps its period decipherment:
- the Venetian *provveditore* was reluctant to advance with the imperial army;
- Venice agreed he would proceed jointly with it, though not into France;
- and that they would not turn back until the whole State of Milan was recovered.

The 1522 key, unchanged, reproduces that decipherment.

<!-- clave -->
## La clave y el sistema de cifrado

**Origen.** La clave es la de Cyphersolver, [`targets/sanchez1522`](https://github.com/dbourdeau/cyphersolver), con licencia MIT. Se usa sin cambios, en la versión del commit 55ad7a9.

**El sistema** es un nomenclátor:
- **Grupos de tres letras latinas** (consonante, vocal, consonante) o de dos, que valen por una palabra o una sílaba. Están en orden alfabético. Sirven también como sílabas dentro de una palabra: «con·se·r·v·a·cion».
- **Un alfabeto de signos sueltos** para deletrear lo demás.
- **Signos nulos** al principio de algunos tramos.

**Los grupos más frecuentes en estas dos cartas** (valor de Cyphersolver):

| Grupo | Valor | Grupo | Valor | Grupo | Valor |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ho | que | xig | de | vuc | do |
| xa | con | pac | lo | gad | se |
| vog | en | ta | es | nuf | no |
| rug | la | veg | el | mod | os |
| vu | di | suf | ha(s) | lu | por |
| vil | enbia | ped | mas | geg | si |
| vum | esta | dom | vuestra | pud | magestad |

**Signos sueltos** (comprobados aquí):

| Signo | Valor |
|:---|:---:|
| *n* | a |
| ɣ (como un 4 con gancho) | e |
| # | o |
| *a* con dos trazos oblicuos | i |
| «d» con lazo | c |
| *m* | v |
| *q* cruzada | s |
| *tt* | p |
| & | n |
| ∞ | g |

**Las «g».** Una misma g con un lazo arriba vale *r*, *l* o *y*: a esta resolución no se distinguen.

**Una diferencia con 1522:** aquí `gim` vale «suyços» (los suizos), no «suyos».
<!-- /clave -->

## Cambios recientes y conclusiones

### La clave de 1522 reproduce el descifrado de la época de la carta 2 · 27 de diciembre de 2026

![Arriba, tres renglones de la cifra de la carta 2 tras «Por cartas del duque de Milán a su embaxador aquí supe»; debajo, separado por una raya roja, el descifrado de la época: «Por cartas del duque de Milán a su embaxador aquí supe que el proveedor de los desta república hazían alguna dificultad…»](docs/img/carta2_cifra_y_claro.jpg)

*Arriba, la cifra de la carta 2 (f. 1r); debajo, el principio del descifrado de la época (hoja aparte). Fotos: Biblioteca Nacional de España, MSS/20214/42, CC BY 4.0; recortadas y montadas.*

- **Las dos cartas se leen con la misma clave de 1522, sin cambios.**
- **La carta 2 es la prueba más fuerte.** Su descifrado de la época confirma la clave en una carta de 1524, y eso da peso a la lectura parcial de la carta 1, que no tiene descifrado.
- **La fecha de la carta 1 era 1523 en el archivo:** es de 1524.

## Todas las pruebas, en orden

| Prueba | Pregunta | Resultado | Medida | Umbral |
|:---:|:---|:---:|:---:|:---:|
| 1 | ¿Lee la clave de 1522 la carta 1? | Superada | parejas 0,63; cobertura 0,95 | parejas > mejor barajada (0,28); cobertura ≥ 0,60 |
| 2 | ¿Reproduce el descifrado de la época de la carta 2? | Superada | acuerdo 0,64 | ≥ 0,60 y > mejor barajada (0,36) |

Detalle, predicciones selladas y límites de cada prueba en [`informe_cartas_sanchez_1523.md`](informe_cartas_sanchez_1523.md).

## Límites

- **Un solo lector.** La transcripción la hizo un solo lector, un modelo de Claude, sobre las imágenes del PDF de la BNE, de unos 1.000 píxeles por página.
- **Lo leído por el sentido.** En la carta 1, el valor de cada «g» y algunas palabras están puestos por el sentido. Va marcado en [`resultados/lectura_edicion_v1_carta1.txt`](resultados/lectura_edicion_v1_carta1.txt).
- **Un fallo en la prueba 2.** El script sellado dejaba pasar unas trece palabras en claro. Repetida sin ellas, la medida pasa de 0,634 a 0,640, y la conclusión no cambia.
- **Búsqueda de lecturas anteriores.** No hemos encontrado ninguna de la carta 1, sin agotar la búsqueda. El *Calendar of State Papers, Spain*, de 1524 no se ha mirado.

## Cómo reproducirlo

Los programas solo leen las transcripciones de estas cartas y el texto del *Quijote*. Las fotos y la clave no van en el repositorio: se descargan de la BNE y de Cyphersolver, como explica [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).

```bash
python3 -I analisis/prueba_clave1522.py . comprobar
python3 -I analisis/prueba_descifrado_epoca_corregida.py . comprobar
python3 -I analisis/lectura_provisional_v2.py .
```

## Créditos y licencia

- **Fotos:** Biblioteca Nacional de España, MSS/20214/42, CC BY 4.0.
- **Clave:** Cyphersolver, `targets/sanchez1522`, MIT.
- **Este trabajo:** el código va con licencia MIT ([LICENSE](LICENSE)); textos, figuras y resultados, con CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
