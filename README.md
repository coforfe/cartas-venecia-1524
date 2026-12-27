# The letters of Alonso Sánchez from Venice, 1524: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1524-1687](https://github.com/coforfe/cartas-cifradas/blob/main/README.md).** It lists all the letters in historical order, with [the context and people of this one](https://github.com/coforfe/cartas-cifradas#carta-1524).

> **Status:**
> - **The 1522 key reconstructed by [Cyphersolver](https://github.com/dbourdeau/cyphersolver) reads both letters unchanged.**
> - **Letter 1 (1 September 1524):** it has no period decipherment, and we have found no earlier reading. About a third of its cipher, some 15 lines out of 45, reads with reasonable confidence; the rest is fragmentary.
> - **Letter 2 (6 May 1524):** it keeps its period decipherment, and the key reproduces it.
> - **Still needed:** a review by an expert.

**Go to:** [Context and people](#historical-context-and-people) · [What they say](#what-the-letters-say-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-the-tests-in-order) · [Limits](#limits) · [How to reproduce it](#how-to-reproduce-it)

## Executive summary

*Last updated: 27 December 2026.*

Alonso Sánchez was Charles V's ambassador in Venice. The two letters to the Emperor studied here are kept in the Biblioteca Nacional de España, MSS/20214/42. They are partly in cipher.

This is a historical and linguistic study. "Cipher", "key" and "decipher" refer only to these 16th-century texts.

![Folio 1r of letter 1: four lines in clear, "Haviendo me escrito el embaxador de V. Md. que esta en Genova…", and below them lines of letter groups such as "ho", "xig", "pac"](docs/img/carta1_f1r.jpg)

*Letter 1, f. 1r. The clear text is at the top; the cipher starts below it. Photo: Biblioteca Nacional de España, MSS/20214/42, CC BY 4.0; cropped.*

### What we know

- **The key is Cyphersolver's, not ours.** They reconstructed it from another letter by Sánchez, of 1522, and from Tomokiyo's reconstruction (2025). Here it has only been tested on these two letters, which were not used to build it.
- **Letter 1 (test 1).** Before copying the cipher we sealed what had to come out:
  - the key gives a value to 95% of the code groups (60% was needed);
  - 63% of the pairs of adjacent words also occur in *Don Quixote*; the best of 200 shuffled keys reaches 28%.
- **Letter 2 (test 2).** 64% of the code groups say the same as the period decipherment. 60% was needed, and the best shuffled key stays at 36%.
- **Letter 1 dates from 1524, not 1523.** The written date says "setiembre de [mil quinientos] xxiiij", and the content confirms it: the death of Queen Claude of France (July 1524) and Bourbon's campaign. The archival note "1523" is wrong.

### What we do not know

- **Two thirds of the cipher of letter 1.** At this resolution the same "g" seems to stand for *r*, *l* or *y*, and its value was decided from the sense.
- **How many errors the transcription has.** It was made by a single reader, a Claude model, who knew the key. For letter 2 the reader had already seen the period decipherment.

<!-- contexto -->
## Historical context and people

**Why it was written.** Venice had allied with Charles V in 1523 to drive the French out of the Duchy of Milan. In the spring of 1524 the imperial army expelled them from Lombardy. In the summer the Duke of Bourbon, who had gone over to the Emperor, invaded Provence, and Francis I was preparing his answer.

**What was worrying them.** That Venice should keep its side of the bargain. In May its *provveditore*, the commissioner who went with its troops, would not go beyond what the alliance required; Sánchez got him to go on “until the whole State of Milan had been recovered”, though not into France. In September he asked the Signoria, on the Emperor's behalf, to contribute with the Swiss “for the preservation of Italy”. It answered that it had consulted its confederates, and did not commit. A few weeks later Francis I crossed the Alps, and in 1526 Venice changed sides.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Portrait_of_Charles_V,_Holy_Roman_Emperor,_seated_(1500%E2%80%931558),_formerly_attributed_to_Titian_(Alte_Pinakothek,_Munich).jpg"><img src="docs/img/retratos/1530_carlos_v.jpg" width="110" alt="Portrait of Charles V"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Charles_V,_Holy_Roman_Emperor">Charles V</a></b><br>recipient</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Ch%C3%A2teau_de_Beauregard_-_Charles_of_Bourbon.jpg"><img src="docs/img/retratos/1524_duque_de_borbon.jpg" width="110" alt="Portrait of Duke of Bourbon"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Charles_III,_Duke_of_Bourbon">Duke of Bourbon</a></b><br>gone over to the Emperor</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Hans_Bocksberger_(I)_-_Emperor_Ferdinand_I_-_WGA02326.jpg"><img src="docs/img/retratos/1524_fernando_de_austria.jpg" width="110" alt="Portrait of Ferdinand of Austria"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Ferdinand_I,_Holy_Roman_Emperor">Ferdinand of Austria</a></b><br>the Emperor's brother</sub></td>
</tr>
</table>

- *Writer:* **Alonso Sánchez**, Charles V's ambassador in Venice.
- *Recipient:* **[Charles V](https://en.wikipedia.org/wiki/Charles_V,_Holy_Roman_Emperor)**, Emperor and King of Spain.
- *Mentioned:* the Signoria, the government of Venice; the **[Duke of Bourbon](https://en.wikipedia.org/wiki/Charles_III,_Duke_of_Bourbon)**, Constable of France gone over to the Emperor; Queen **[Claude of France](https://en.wikipedia.org/wiki/Claude_of_France)**, whose death the French ambassador announced in mourning; the Infante **[Ferdinand](https://en.wikipedia.org/wiki/Ferdinand_I,_Holy_Roman_Emperor)**, the Emperor's brother, to whom Venice owed a “restitution”; and “un Balbus, obispo de Gurça”, his envoy, probably Girolamo Balbi (inferred).

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Charles V:** attributed to Titian, 1548. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portrait_of_Charles_V,_Holy_Roman_Emperor,_seated_%281500%E2%80%931558%29,_formerly_attributed_to_Titian_%28Alte_Pinakothek,_Munich%29.jpg)
- **Duke of Bourbon:** anonymous French painter, 16th century; Château de Beauregard. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Ch%C3%A2teau_de_Beauregard_-_Charles_of_Bourbon.jpg)
- **Ferdinand of Austria:** Hans Bocksberger the Elder, 16th century. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Hans_Bocksberger_%28I%29_-_Emperor_Ferdinand_I_-_WGA02326.jpg)

</details>

<!-- /contexto -->

## What the letters say, in Spanish and English

### Letter 1 · Venice, 1 September 1524

- **The clear text before the cipher** says that the Emperor, by letters of 18 July, ordered someone to go to the Swiss. The viceroy of Naples sent word that Lope de Soria was leaving for Switzerland.
- **The cipher** (inferred) reports Sánchez's dealings with the Signoria:
  - whether Venice should also send someone to the Swiss;
  - the answer, that they had consulted the other confederate princes;
  - what he asked of them in the Emperor's name "for the preservation of Italy";
  - and that they would not commit to contributing.
- **The clear text after it:**
  - the French ambassador, in mourning, announced the death of the Queen of France;
  - Venice lent money to pay the German troops;
  - "un Balbus, obispo de Gurça" arrived, sent by the Infante Ferdinand.

Passages of the cipher that read with reasonable confidence:

> «ellos si se devía enbiar o no» · «lo havía acordado y deliberado con los otros príncipes sus confederados» · «voluntad para la conservación de Italia» · «a lo que de parte de V. Md. les pedía, que ellos … que esta negociación se despache bien … que son confederados con V. Md.» · «ahun no lo dizen, y con esto» · «escriví a V. Md.» · «no querrían contribuir»

*En español.* La carta 1 está fechada en Venecia el 1 de septiembre de 1524. La cifra (inferido) cuenta la gestión de Sánchez ante la Señoría:
- si Venecia debía enviar también persona a los suizos;
- la respuesta, que lo habían consultado con los otros príncipes confederados;
- lo que él les pidió en nombre del emperador «para la conservación de Italia»;
- y que no se decidían a contribuir.

Un tercio de la cifra se lee con seguridad razonable; el resto va a trozos.

### Letter 2 · Venice, 6 May 1524

The period decipherment, on a separate leaf in another hand and headed "A Claro", says:
- the Venetian *provveditore* was reluctant to advance with the imperial army;
- Venice answered that he now agreed with the viceroy and would proceed "jointly with the most fortunate army of Your Majesty", though not into France;
- and that they would not turn back "until the whole State of Milan had been recovered".

The reading with the 1522 key follows that decipherment almost word for word.

*En español.* La carta 2, Venecia, 6 de mayo de 1524, conserva su descifrado de la época:
- el proveedor veneciano ponía dificultades para avanzar con el ejército imperial;
- Venecia aceptó que avanzara junto a él, sin entrar en Francia;
- y que no volverían hasta recobrar todo el estado de Milán.

La clave de 1522, sin cambios, reproduce ese descifrado.

<!-- clave -->
## The key and the cipher system

**Source.** The key is Cyphersolver's, [`targets/sanchez1522`](https://github.com/dbourdeau/cyphersolver), under the MIT licence. It is used unchanged, at commit 55ad7a9.

**The system** is a nomenclator:
- **Groups of three Latin letters** (consonant, vowel, consonant) or of two, standing for a word or a syllable. They are in alphabetical order. They also serve as syllables inside a word: «con·se·r·v·a·cion».
- **An alphabet of single signs** to spell out everything else.
- **Null signs** at the start of some passages.

**The most frequent groups in these two letters** (Cyphersolver's values):

| Group | Value | Group | Value | Group | Value |
|:---:|:---:|:---:|:---:|:---:|:---:|
| ho | que | xig | de | vuc | do |
| xa | con | pac | lo | gad | se |
| vog | en | ta | es | nuf | no |
| rug | la | veg | el | mod | os |
| vu | di | suf | ha(s) | lu | por |
| vil | enbia | ped | mas | geg | si |
| vum | esta | dom | vuestra | pud | magestad |

**Single signs** (checked here):

| Sign | Value |
|:---|:---:|
| *n* | a |
| ɣ (like a hooked 4) | e |
| # | o |
| *a* with two oblique strokes | i |
| looped "d" | c |
| *m* | v |
| crossed *q* | s |
| *tt* | p |
| & | n |
| ∞ | g |

**The "g" signs.** The same g with a loop on top stands for *r*, *l* or *y*: at this resolution they cannot be told apart.

**One difference from 1522:** here `gim` stands for «suyços» (the Swiss), not «suyos».
<!-- /clave -->

## Recent changes and conclusions

### Letter 1, copied again by the form of each "g" · 27 December 2026

![Two pieces of letter 1, enlarged: above, "gim", a plain g, "xof", a looped g and another plain g before "ta"; below, "veg", a plain g and "mod"](docs/img/carta1_formas_g.jpg)

*Letter 1, f. 1r, lines 6 and 12, enlarged three times. Image: Biblioteca Nacional de España, MSS/20214/42, CC BY 4.0; cropped and combined.*

- **Cyphersolver asked for it.** The 146 standalone "g" signs were copied again with the forms of its table. They come out as 90 looped (*r*), 22 plain with a straight tail (*l*), 20 shaped like a 9 (*y*), 7 like the g of the codes and 7 undecided. It is in [`resultados/transcripcion_v2_carta1.txt`](resultados/transcripcion_v2_carta1.txt).
- **The forms agree with the sense.** The *l* forms fall where "ellos" and "les" were already read: "lo que de parte de Vuestra Majestad les pedía, que ellos…". The *y* forms fall on conjunctions: "y con esto", "y por".
- **The measure does not confirm it.** Reading each g by its form gives no better Spanish than sharing the same values out at random (p = 0.42). The copyist already knew the reading. **It is not a passed test:** a larger image and another reader are needed.

### The 1522 key reproduces the period decipherment of letter 2 · 27 December 2026

![At the top, three lines of the cipher of letter 2 after "Por cartas del duque de Milán a su embaxador aquí supe"; below, after a red line, the period decipherment: "Por cartas del duque de Milán a su embaxador aquí supe que el proveedor de los desta república hazían alguna dificultad…"](docs/img/carta2_cifra_y_claro.jpg)

*Top: the cipher of letter 2 (f. 1r). Bottom: the start of the period decipherment (separate leaf). Photos: Biblioteca Nacional de España, MSS/20214/42, CC BY 4.0; cropped and combined.*

- **Both letters read with the same 1522 key, unchanged.**
- **Letter 2 is the strongest test.** Its period decipherment confirms the key on a letter of 1524, which gives weight to the partial reading of letter 1, which has no decipherment.
- **The archive dated letter 1 to 1523:** it is from 1524.

## All the tests, in order

| Test | Question | Result | Measure | Threshold |
|:---:|:---|:---:|:---:|:---:|
| 1 | Does the 1522 key read letter 1? | Passed | pairs 0.63; coverage 0.95 | pairs > best shuffled (0.28); coverage ≥ 0.60 |
| 2 | Does it reproduce the period decipherment of letter 2? | Passed | agreement 0.64 | ≥ 0.60 and > best shuffled (0.36) |
| — | Does letter 1 improve when each "g" is read by its form? Not sealed | Not seen | score −3.096; shuffled median −3.112; p = 0.42 | — |

Details, sealed predictions and limits of each test are in [`informe_cartas_sanchez_1523.md`](informe_cartas_sanchez_1523.md) (in Spanish).

## Limits

- **A single reader.** The transcription was made by a single reader, a Claude model, from the images in the BNE PDF, about 1,000 pixels per page.
- **Values set from the sense.** In letter 1, the value of each "g" and some words were set from the sense. They are marked in [`resultados/lectura_edicion_v1_carta1.txt`](resultados/lectura_edicion_v1_carta1.txt).
- **A flaw in test 2.** The sealed script let through about thirteen words in clear. Rerun without them, the measure goes from 0.634 to 0.640, and the conclusion does not change.
- **Search for earlier readings.** We have found none for letter 1, without exhausting the search. The *Calendar of State Papers, Spain* for 1524 has not been checked.

## How to reproduce it

The programs only read the transcriptions of these letters and the text of *Don Quixote*. The photos and the key are not in the repository: they are downloaded from the BNE and from Cyphersolver, as [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) explains.

```bash
python3 -I analisis/prueba_clave1522.py . comprobar
python3 -I analisis/prueba_descifrado_epoca_corregida.py . comprobar
python3 -I analisis/lectura_provisional_v2.py .
python3 -I analisis/formas_g_v2.py .
```

## Licence and credits

- **Photos:** Biblioteca Nacional de España, MSS/20214/42, CC BY 4.0.
- **Key:** Cyphersolver, `targets/sanchez1522`, MIT.
- **This work:** the code is under the MIT licence ([LICENSE](LICENSE)); texts, figures and results under CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
