# Two cipher letters of the Count of Olivares, Rome, May 1585

[Versión en español](README.es.md)

Archivo General de Simancas, Estado, legajo 1418 (Genoa), **items 81 and 82**:
- **1418,81** ([PARES 3582537](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3582537)): "Copy of a cipher letter", Rome, 10 May 1585. One page in cipher, with no heading and no signature.
- **1418,82** ([PARES 3582744](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3582744)): "Duplicate of a cipher letter for Juan de Idiáquez", Rome, 17 May 1585. Opening and close in clear, about 7 lines in cipher.

**In short.** These are two different letters. Both sit in the folder "Duplicate of the dispatches sent by way of Genoa on 17 May 1585". Items 79, 80 and 83 of the same folder (Olivares to Philip II) were read by Brice Dudout on Cyphersolver (`targets/sfondrati1583/olivares1585`, PR 5546).
- In **82**, Olivares writes to Juan de Idiáquez. He says he gave the Grand Duke the King's letter, and that Idiáquez will see what he wrote to him "by the copy that will come with this". He complains of the trouble of tempering the humour of "both brothers". The one in Rome cannot be trusted, and no one does "such bad offices" as he and his professed friends.
- **81** is very probably that copy (inferred). The cipher note on its back says it is the "copy of the letter the Count of Olivares wrote to the Grand Duke of Tuscany on 10 May 1585" (checked). It is a letter to "Your Serenity" about the papal election, the "good election" just made, and about "the Cardinal". On the King's behalf, Olivares says the Cardinal was not used to gather votes in the conclave, and that this was not for lack of trust. It was because of his rivalry with other cardinals, which would have made some of them distrustful.

Both are read with **Dudout's key, with no value changed or added**. The papers carry no decipherment, and we have found no earlier reading.

## What is checked and what is not

- **Checked.** The counts are made by `analisis/recuento.py`. A word with a doubtful sign or with supplied letters counts as a hole. Text in clear is not counted. Full result: [`resultados/recuento_v2.txt`](resultados/recuento_v2.txt).

  | Item | Cipher words | Sure with the key and the next-letter rule | Sure also with the published code words |
  |:---:|:---:|:---:|:---:|
  | 1418,81 | 198 | 163 (82.3%) | 176 (88.8%) |
  | 1418,82 | 87 | 74 (85.0%) | 77 (88.5%) |
  | Both | 285 | 237 (83.1%) | 253 (88.7%) |

- **Checked, with a control.** Neither letter was used to build the key. The letter model is made from Dudout's readings of letters 79 and 83 and from our reading of Doria. Under it, the output of the key scores:
  - −3.27 bits per letter in 81 and −3.24 in 82;
  - −3.25 in the positive control, letter 80 as read by Dudout.

  Of 200 shuffled tables, the best reaches −3.95 in 81 and −3.91 in 82; none equals the real key. The protocol was written before copying ([`resultados/prueba_control_protocolo.md`](resultados/prueba_control_protocolo.md)). Results: on the copy as first made ([`prueba_control_v1.txt`](resultados/prueba_control_v1.txt)) and after the corrections ([`prueba_control_v2.txt`](resultados/prueba_control_v2.txt)).
- **Revised on the image.** The signs copied as doubtful were looked at again, at 2.2 to 6 times magnification. 28 were decided, always by the shape of the sign and with the reason given: [`transcripcion/decisiones_v2.tsv`](transcripcion/decisiones_v2.tsv). Copy v1 was committed before the key was applied and has not been touched; v2 is made from v1 by `analisis/corregir.py`.
  - Several corrections are of notation, not of reading. In this hand the *u* mark (`@`) looks like a 6, and the *a* mark (`|`) like a 1 joined to the figure before it. So *56, 36, 41, 61* were first copied as numbers. They are `5@` (*ju*), `3@` (*fu*), `4|` (*ha*) and `6|` (*ga*), values already in the key.
- **Inferred.**
  - **him = S.M.** (the King). This is tttzqw's proposal, with no value in the published key, and it fits all ten cases.
  - **som = V.m.** (*vuestra merced*, Idiáquez). This one is ours and fits all three cases in 82.
  - **28 = u**, in *[u]sar* and *hu[uo]*. This one is ours.

  All three count as holes. They will be proposed separately and must be tested on letters not used to propose them.
- **The note on the back of 81** (image 4, turned; copied on 1 January 2027, [`transcripcion/nota_dorso_81_v1.txt`](transcripcion/nota_dorso_81_v1.txt)) is in the same cipher and the key reads all of it: *"Copia de carta que el conde de Oliuares escriuio al gran Duque de Toscana a 10 de mayo 1585"* (copy of the letter the Count of Olivares wrote to the Grand Duke of Tuscany on 10 May 1585). It has 17 cipher words, all read; "10" and "1585" are in clear. Key output: [`resultados/nota_dorso_81_salida_v1.txt`](resultados/nota_dorso_81_salida_v1.txt). This confirms that "Your Serenity" is the Grand Duke of Tuscany. The note is not part of the letter's count.
- **Inferred (people).**
  - The writer of 82 is the Count of Olivares, ambassador in Rome: the signature and the folder say so.
  - "The Cardinal" would be the Grand Duke's brother, Cardinal Ferdinando de' Medici. This follows from 82 ("both brothers", "the one here") and from the note on the back. It has not been checked against other sources.
- **NOT VERIFIED.**
  - No expert has checked the reading.
  - The signs were copied once, by an AI model (Claude), in the PARES viewer. It knew the cipher, so the copy is not blind.
  - The originals in the Rome series, which might carry a decipherment of the time, have not been looked at.

## English translation

Words in brackets are holes in the reading (the reading itself is on the Spanish page and in [`resultados/lectura_v2.md`](resultados/lectura_v2.md)). Text in clear in the original is in italics. The translation follows the reading closely and keeps its gaps.

**1418,81 (copy, Rome, 10 May 1585)**

> By a courier whom [His Majesty] has dispatched to me I have received, for [Your] Serenity, his letter, which will come with this one. And God has done it so well, [that] it has turned out as [His Majesty] wished, both [as to] the speed and as to the [good] election, in which Your Serenity has had so great a part. The Cardinal has [?] understood, and has shown the regard and attention to the service of [His Majesty] that I [expected] of him; and I have written to [His Majesty], and Cardinal Madruzzo has done the same on his part.
>
> [His Majesty] orders me to affirm on his behalf to Your [Serenity] that, in not [making use] of the person of the Cardinal on this occasion to gather the votes in the [conclave], there [was] no lack of [trust], for [His Majesty] has the very greatest trust in the Cardinal; but because the rivalry he has with other [Cardinals] would have made some distrustful, so that for this reason they might not have come in [well], even though, apart from this, they are well disposed to [His Majesty]. As I shall tell the Cardinal on the same occasion, and now [His Majesty] orders me to tell Your [Serenity]. And since of the rest that there is here [you] will have such good informants, I shall say no more than [that]. *[?] Rome, 10 May 1585.*

**1418,82 (duplicate, [Olivares] to Juan de Idiáquez, Rome, 17 May 1585)**

> *Your Grace's letters of 24 and 25 April I [received], and those of His Majesty that you acknowledge in it, to which I reply here; and I send the duplicate of what the courier who left on the 12th carried. And I am still of the same faith, that we have a good Pope.* The letter [of] [His Majesty] for the Grand Duke I [sent] him, as [Your Grace] writes to me by [order] of [His Majesty], and [I wrote him] what [Your Grace] will see by the copy that will come with this one. And I cannot [deny] what [Your Grace] says: great pains are taken to temper the humour of both brothers and to try to show trust in them, since none can be had in the one here, nor is there anyone who does such bad offices, so dissembling is he, as he and those who most profess to be his friends. *May God bring me to a safe harbour out of this gulf, and keep the most illustrious person of Your Grace as I wish. Rome, 17 May 1585. Kissing Your Grace's hands, [signature].*

## The key

It is Philip II's general cipher of 1582 (Cg.12), in the `key.tsv` of `targets/sfondrati1583/olivares1585` (Brice Dudout, commit `2686022`). That file brings together:
- tttzqw's key (`targets/sfondrati1583/key.tsv`);
- Satoshi Tomokiyo's next-letter rule: a single letter stands for the one before it in the alphabet (*e* = d, *o* = n, *a* = z);
- Dudout's additions in `genova1418`;
- the code words of issues 5498 (coforfe) and 5493 (CraigVG).

Each sign is a number or a letter with its vowel to the right (`|` a, `e`, `+` i, `.` o, `@` u). Above it may carry `'` n, `^` s, `:` l or `*` double consonant; below, `,` r or `;` m. The notation is that of `targets/genova1418/SIGNS.md`.

`analisis/aplicar.py` copies the rule of Dudout's `decode.py` and gives the same result on the 2,795 signs of his copies of letters 79, 80 and 83. There is one exception, since 1 January 2027. For the reading, sign 9 alone is *c*, its base value (*electión*, *respecto*), not *p*. Cyphersolver asked for this in [issue #5948](https://github.com/dbourdeau/cyphersolver/issues/5948), and it is how we read Doria's letter of 1585 (issue #5944). It affects three words, and the count does not change. The control test still uses the key as Dudout publishes it.

## How it was done

1. Cyphersolver (code, issues and PRs) and PARES were searched. Nobody had these letters. On Cyphersolver they appear only in catalogue 753 ("none opened on the images") and in `genova1418/NOTES.md` ("not tried"). PARES has no "Descifrado" in the Genoa series. Details in [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).
2. The protocol of the control test was written before copying (commit `ff27afb`).
3. Hand copy in the PARES viewer: [`transcripcion/carta_81_v1.txt`](transcripcion/carta_81_v1.txt) and [`carta_82_v1.txt`](transcripcion/carta_82_v1.txt), committed before the key was applied (commit `71707cc`).
4. Literal output of the key: [`resultados/salida_literal_81_v1.txt`](resultados/salida_literal_81_v1.txt) and that of 82, and the same for v2.
5. Doubtful signs re-checked on the image, and copy v2 made ([`decisiones_v2.tsv`](transcripcion/decisiones_v2.tsv), `analisis/corregir.py`).
6. Control test (`analisis/prueba_control.py . v2`). Word lists ([`transcripcion/palabras_81.tsv`](transcripcion/palabras_81.tsv), [`palabras_82.tsv`](transcripcion/palabras_82.tsv)) and count (`analisis/recuento.py . v2`), with the word-by-word result in `resultados/palabras_NN_v2.tsv`.

The scripts run with `python3 -I analisis/<script>.py .`. They need Cyphersolver's `targets/sfondrati1583/olivares1585` folder (commit `2686022`) copied to `datos/ajenos/olivares1585/`; it is not included here.

## What remains open

- **The Rome originals.** Dudout already noted that the originals of these duplicates may carry a decipherment of the time. PARES does not describe them item by item.
- **The groups *him*, *som* and sign 28.** They are proposed separately. They need testing on other Olivares letters of 1585. We know of no passage of the time that shows *him* or *som* with its value. We searched Cyphersolver and our own copies on 1 January 2027. *him* appears only as an open word in a letter of 1583 (#2077). Cp.30, another general cipher, has similar groups (*hom*, *ham*, *sem*), but that proves nothing in Cg.12. The `sfondrati1583` notes name two decipherments of the time that could fix them (BYU Vault MSS 518, f. 4; DECODE R9318); we have not seen them.
- **A second, blind copy** by another person would show how many doubtful signs remain.

## Context

Gregory XIII died in April 1585, and on the 24th of that month the conclave elected Sixtus V. The Count of Olivares was Philip II's ambassador in Rome. Francesco I de' Medici was Grand Duke of Tuscany, and his brother Ferdinando a cardinal in Rome; the two brothers were on bad terms. This is general history and has not been checked here against other sources.

## Credits

- Documents: Archivo General de Simancas, Estado, legajo 1418, items 81 and 82, on PARES (Spanish Ministry of Culture; "free reproduction"). The images were seen in the PARES viewer; they are not reproduced here.
- Cg.12 key: **tttzqw** (`targets/sfondrati1583`), **Brice Dudout** (`genova1418` and `olivares1585`, PR 5546), **Satoshi Tomokiyo** (next-letter rule, Cryptiana), **CraigVG** (issue 5493) and coforfe (issue 5498), on [Cyphersolver](https://github.com/dbourdeau/cyphersolver).
- Work by coforfe with help from Claude (Anthropic). Sent to Cyphersolver: [issue #5948](https://github.com/dbourdeau/cyphersolver/issues/5948).
- Licence: code, MIT ([LICENSE](LICENSE)); texts, transcriptions and tables, CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Other letters in the series: [cartas-cifradas](https://github.com/coforfe/cartas-cifradas).
