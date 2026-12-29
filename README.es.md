# Las cartas de Alonso Sánchez desde Venecia, 1524: un estudio reproducible

[English](README.md) · **Español**

**Parte de la serie [Cartas en clave, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).** Allí están todas las cartas por orden histórico, con [el contexto y los personajes de esta](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md#carta-1524).

> **Estado:**
> - **La clave de 1522 reconstruida por [Cyphersolver](https://github.com/dbourdeau/cyphersolver) lee las dos cartas sin cambios.**
> - **Carta 1 (1 de septiembre de 1524):** no tiene descifrado de la época y no hemos encontrado ninguna lectura anterior. De su cifra se lee con seguridad razonable un tercio, unos 15 renglones de 45; el resto va a trozos.
> - **Carta 2 (6 de mayo de 1524):** conserva el descifrado de la época, y la clave lo reproduce.
> - **Falta** que lo revise una persona experta.

**Ir a:** [Contexto y personajes](#contexto-histórico-y-personajes) · [Qué dicen](#qué-dicen-las-cartas-en-español-y-en-inglés) · [La clave y el sistema](#la-clave-y-el-sistema-de-cifrado) · [Cambios recientes](#cambios-recientes-y-conclusiones) · [Pruebas](#todas-las-pruebas-en-orden) · [Límites](#límites) · [Cómo reproducirlo](#cómo-reproducirlo)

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

<!-- contexto -->
## Contexto histórico y personajes

**Por qué se escribió.** Venecia se había aliado con Carlos V en 1523 para echar a los franceses del ducado de Milán. En la primavera de 1524 el ejército imperial los expulsó de Lombardía. En verano el duque de Borbón, que se había pasado al Emperador, invadió Provenza, y Francisco I preparaba la respuesta.

**Qué preocupaba.** Que Venecia cumpliera lo pactado. En mayo su proveedor, el comisario que acompañaba a sus tropas, no quería pasar de lo que obligaba la alianza; Sánchez consiguió que siguiera adelante «hasta haver enteramente cobrado todas las tierras del estado de Milán», aunque sin entrar en Francia. En septiembre le pidió, de parte del Emperador, que contribuyera con los suizos «para la conservación de Italia». La Señoría contestó que lo había consultado con sus confederados, y no se comprometió. Pocas semanas después Francisco I cruzó los Alpes, y en 1526 Venecia se pasó a su bando.

**Quién es quién**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Portrait_of_Charles_V,_Holy_Roman_Emperor,_seated_(1500%E2%80%931558),_formerly_attributed_to_Titian_(Alte_Pinakothek,_Munich).jpg"><img src="docs/img/retratos/1530_carlos_v.jpg" width="110" alt="Retrato de Carlos V"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Carlos_I_de_Espa%C3%B1a">Carlos V</a></b><br>recibe las cartas</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Ch%C3%A2teau_de_Beauregard_-_Charles_of_Bourbon.jpg"><img src="docs/img/retratos/1524_duque_de_borbon.jpg" width="110" alt="Retrato de Duque de Borbón"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Carlos_III_de_Borb%C3%B3n">Duque de Borbón</a></b><br>pasado al Emperador</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Hans_Bocksberger_(I)_-_Emperor_Ferdinand_I_-_WGA02326.jpg"><img src="docs/img/retratos/1524_fernando_de_austria.jpg" width="110" alt="Retrato de Don Fernando"></a><br><sub><b><a href="https://es.wikipedia.org/wiki/Fernando_I_del_Sacro_Imperio_Romano_Germ%C3%A1nico">Don Fernando</a></b><br>hermano del Emperador</sub></td>
</tr>
</table>

- *Escribe:* **Alonso Sánchez**, embajador de Carlos V en Venecia.
- *Recibe:* **[Carlos V](https://es.wikipedia.org/wiki/Carlos_I_de_Espa%C3%B1a)**, emperador y rey de España.
- *Se menciona a:* la Señoría, el gobierno de Venecia; el **[duque de Borbón](https://es.wikipedia.org/wiki/Carlos_III_de_Borb%C3%B3n)**, condestable de Francia pasado al Emperador; la reina **[Claudia de Francia](https://es.wikipedia.org/wiki/Claudia_de_Francia)**, cuya muerte anunció de luto el embajador francés; el infante **[don Fernando](https://es.wikipedia.org/wiki/Fernando_I_del_Sacro_Imperio_Romano_Germ%C3%A1nico)**, hermano del Emperador, a quien Venecia debía una «restitución»; y «un Balbus, obispo de Gurça», su enviado, probablemente Girolamo Balbi (inferido).

*Cada nombre lleva a su biografía, casi siempre en Wikipedia, y cada retrato, a su original. Los nombres sin enlace son de personas de las que no hemos encontrado una biografía segura.*

<details><summary><b>Retratos: autores, fechas y licencias</b></summary>

Los retratos vienen de [Wikimedia Commons](https://commons.wikimedia.org/), recortados y reducidos. No todos son de la época de la carta. Autor, fecha e identificación son los que da Commons.

- **Carlos V:** atribuido a Tiziano, 1548. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portrait_of_Charles_V,_Holy_Roman_Emperor,_seated_%281500%E2%80%931558%29,_formerly_attributed_to_Titian_%28Alte_Pinakothek,_Munich%29.jpg)
- **Duque de Borbón:** anónimo francés, siglo XVI; castillo de Beauregard. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Ch%C3%A2teau_de_Beauregard_-_Charles_of_Bourbon.jpg)
- **Don Fernando:** Hans Bocksberger el Viejo, siglo XVI. Dominio público. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Hans_Bocksberger_%28I%29_-_Emperor_Ferdinand_I_-_WGA02326.jpg)

</details>

<!-- /contexto -->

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

### La carta 1, copiada otra vez por la forma de cada «g» · 27 de diciembre de 2026

![Dos trozos de la carta 1 ampliados: arriba, «gim», una g lisa, «xof», una g con lazo y otra g lisa delante de «ta»; abajo, «veg», una g lisa y «mod»](docs/img/carta1_formas_g.jpg)

*Carta 1, f. 1r, renglones 6 y 12, ampliados tres veces. Foto: Biblioteca Nacional de España, MSS/20214/42, CC BY 4.0; recortada y montada.*

- **Lo pidió Cyphersolver.** Se han vuelto a copiar las 146 «g» sueltas con las formas de su tabla. Salen 90 con lazo (*r*), 22 lisas de cola recta (*l*), 20 en forma de 9 (*y*), 7 como la g de los códigos y 7 sin decidir. Está en [`resultados/transcripcion_v2_carta1.txt`](resultados/transcripcion_v2_carta1.txt).
- **Las formas casan con el sentido.** Las *l* caen donde ya se leía «ellos» y «les»: «lo que de parte de Vuestra Majestad les pedía, que ellos…». Las *y* caen en conjunciones: «y con esto», «y por».
- **La medida no lo confirma.** Leer cada g por su forma no da un castellano mejor que repartir los mismos valores al azar (p = 0,42). Quien copió las formas conocía ya la lectura. **No es una prueba superada:** hace falta una imagen mayor y otro lector.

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
| — | ¿Mejora la carta 1 al leer cada «g» por su forma? Sin sellar | No se ve | nota −3,096; mediana barajada −3,112; p = 0,42 | — |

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
python3 -I analisis/formas_g_v2.py .
```

## Licencia y créditos

- **Fotos:** Biblioteca Nacional de España, MSS/20214/42, CC BY 4.0.
- **Clave:** Cyphersolver, `targets/sanchez1522`, MIT.
- **Este trabajo:** el código va con licencia MIT ([LICENSE](LICENSE)); textos, figuras y resultados, con CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- **Retratos:** Wikimedia Commons, cada uno con la licencia que se indica en [su apartado](#contexto-histórico-y-personajes).
