# Dos cartas en cifra del conde de Olivares, Roma, mayo de 1585

[English version](README.md)

Archivo General de Simancas, Estado, legajo 1418 (Génova), **piezas 81 y 82**:
- **1418,81** ([PARES 3582537](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3582537)): «Copia de carta cifrada», Roma, 10 de mayo de 1585. Una cara en cifra, sin encabezamiento ni firma.
- **1418,82** ([PARES 3582744](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3582744)): «Duplicado de carta cifrada para Juan de Idiáquez», Roma, 17 de mayo de 1585. Principio y final en claro, y unos 7 renglones en cifra.

**En pocas palabras.** Son dos cartas distintas. Las dos están en la carpetilla «Duplicado de los despachos que se enviaron por la vía de Génova a 17 de mayo de 1585», junto a las piezas 79, 80 y 83 (Olivares a Felipe II), que leyó Brice Dudout en Cyphersolver (`targets/sfondrati1583/olivares1585`, PR 5546).
- En la **82**, Olivares escribe a Juan de Idiáquez. Dice que dio al gran Duque la carta del rey y que Idiáquez verá lo que le escribió «por la copia que será con ésta». Se queja del trabajo que da templar el humor de «ambos hermanos». Del que está en Roma no se puede fiar, y nadie hace «tan malos officios» como él y sus supuestos amigos.
- La **81** es, con mucha probabilidad, esa copia (inferido). La nota en cifra de su dorso dice que es la «copia de carta que el conde de Oliuares escriuio al gran Duque de Toscana a 10 de mayo 1585» (comprobado). Es una carta a «Vuestra Serenidad» sobre la elección del papa, la «buena electión» que acaba de salir, y sobre «el Cardenal». Olivares dice de parte del rey que no se usó al Cardenal para juntar los votos en el cónclave, y que no fue por falta de confianza. Fue por la rivalidad que tiene con otros cardenales, que habría hecho desconfiar a algunos.

Las dos se leen con **la clave de Dudout, sin cambiar ni añadir ningún valor**. No llevan descifrado en el papel, y no hemos encontrado ninguna lectura anterior.

## Qué está comprobado y qué no

- **Comprobado.** Las cuentas las hace `analisis/recuento.py`. Una palabra con un signo dudoso o con letras suplidas cuenta como hueco. El texto en claro no cuenta. Resultado completo: [`resultados/recuento_v2.txt`](resultados/recuento_v2.txt).

  | Pieza | Palabras cifradas | Seguras con la clave y la regla de la letra siguiente | Seguras también con las palabras en código publicadas |
  |:---:|:---:|:---:|:---:|
  | 1418,81 | 198 | 163 (82,3 %) | 176 (88,8 %) |
  | 1418,82 | 87 | 74 (85,0 %) | 77 (88,5 %) |
  | Las dos | 285 | 237 (83,1 %) | 253 (88,7 %) |

- **Comprobado, con control.** Ninguna de las dos cartas se usó para hacer la clave. El modelo de letras está hecho con las lecturas de Dudout de las cartas 79 y 83 y con nuestra lectura de Doria. Con él, la salida de la clave puntúa:
  - −3,27 bits por letra en la 81 y −3,24 en la 82;
  - −3,25 en el control positivo, la carta 80 leída por Dudout.

  De 200 tablas barajadas, la mejor llega a −3,95 en la 81 y a −3,91 en la 82; ninguna iguala a la clave real. El protocolo se escribió antes de copiar ([`resultados/prueba_control_protocolo.md`](resultados/prueba_control_protocolo.md)). Resultados: con la copia tal cual ([`prueba_control_v1.txt`](resultados/prueba_control_v1.txt)) y con las correcciones ([`prueba_control_v2.txt`](resultados/prueba_control_v2.txt)).
- **Revisado en la imagen.** Los signos copiados como dudosos se miraron otra vez con 2,2 a 6 aumentos. Se decidieron 28, siempre por la forma del signo y con el motivo al lado: [`transcripcion/decisiones_v2.tsv`](transcripcion/decisiones_v2.tsv). La copia v1 se guardó en git antes de aplicar la clave y no se ha tocado; la v2 sale de la v1 con `analisis/corregir.py`.
  - Varias correcciones son de notación, no de lectura. En esta mano la marca de *u* (`@`) parece un 6, y la de *a* (`|`) un 1 unido a la cifra anterior. Por eso *56, 36, 41, 61* se copiaron al principio como números, y son `5@` (*ju*), `3@` (*fu*), `4|` (*ha*) y `6|` (*ga*), valores que ya están en la clave.
- **Inferido.**
  - **him = S.M.** (el rey). Es la propuesta de tttzqw, sin valor en la clave publicada, y encaja en los diez casos.
  - **som = V.m.** (vuestra merced, Idiáquez). Es nuestro y encaja en los tres casos de la 82.
  - **28 = u**, en *[u]sar* y *hu[uo]*. Es nuestro.

  Las tres cuentan como huecos. Se propondrán aparte y habrá que probarlas en cartas que no se usaron para proponerlas.
- **La nota del dorso de la 81** (imagen 4, girada; copiada el 1-1-2027, [`transcripcion/nota_dorso_81_v1.txt`](transcripcion/nota_dorso_81_v1.txt)) va en la misma cifra y se lee entera con la clave: *«Copia de carta que el conde de Oliuares escriuio al gran Duque de Toscana a 10 de mayo 1585»*. Son 17 palabras en cifra, todas leídas; «10» y «1585» van en claro. Salida de la clave: [`resultados/nota_dorso_81_salida_v1.txt`](resultados/nota_dorso_81_salida_v1.txt). Así queda comprobado que «Vuestra Serenidad» es el gran duque de Toscana. Esta nota no entra en el recuento de la carta.
- **Inferido (personas).**
  - El autor de la 82 es el conde de Olivares, embajador en Roma: lo dicen la firma y la carpetilla.
  - «El Cardenal» sería el hermano del gran duque, el cardenal Fernando de Médici. Se deduce de la 82 («ambos hermanos», «el de aquí») y de la nota del dorso. No está comprobado en otras fuentes.
- **NO VERIFICADO.**
  - Ningún experto ha revisado la lectura.
  - Los signos los copió una vez un modelo de IA (Claude), en el visor de PARES. Conocía la cifra, así que la copia no es ciega.
  - No se han mirado los originales de la serie de Roma, que podrían llevar un descifrado de la época.

## Lectura

La lectura entera, con sus notas, está en [`resultados/lectura_v2.md`](resultados/lectura_v2.md). Entre corchetes van las palabras que no cuentan como leídas; en cursiva, el texto en claro.

**1418,81 (copia, Roma, 10 de mayo de 1585)**

> Con un correo que me a despachado [S.M.] e rrescibido para Serenidad la carta suya, que será con ésta; y Dios lo a hecho también de a subcedido como [S.M.] lo deseaua, assí [quanto] a la breuedad como a la [buena] electión, en que a sido tanta parte como Vuestra Serenidad. Ha [¿?] entendido el Cardenal, y a tenido el respecto y cuenta con el seruicio de [S.M.] que yo dél [esperaua]; y a [S.M.] e escripto, y lo mismo a hecho el Cardenal Madruzzo por su parte.
>
> Mándame [S.M.] afirme de su parte a Vuestra [Serenidad] que en el no [usar] de la persona del Cardenal en esta ocasión para juntar los botos en el [conclaue] no [huuo] ninguna falta de [confianza], porque [S.M.] la tiene grandíssima del Cardenal, sino porque la emulación que tiene con otros [Cardenales], que hiziera diffidente a algunos, que por este respecto pudiera ser no acudir [bien]; no obstante que, fuera desto, sean aficionados a [S.M.]. Como en la misma ocasión diré al Cardenal, y agora me manda [S.M.] lo diga a Vuestra [Serenidad]; y por [de] de lo demás que aquí ay terná tan buenos autores, no diré más de [que]. *[¿Y.o?] Roma 10 Mayo 1585.*

**1418,82 (duplicado, [Olivares] a Juan de Idiáquez, Roma, 17 de mayo de 1585)**

> *Las cartas de V.m. de 24 y 25 de Abril re[cibí], y las que en ella acusa de su M.d, a que respondo aquí; y embío el dupp.do de lo que llevó el correo que partió a 12. Y siempre estoy con la misma fee de que tenemos buen Papa.* La carta [de] [S.M.] para el gran Duque le [embié] conforme a lo que [V.m.] me escriue por [mandado] de [S.M.], y que escriuí lo que [V.m.] uerá por la copia que será con ésta. Y no puedo [negar] lo que [V.m.] dize, que se passa gran trauajo en templar el humor de ambos hermanos y procurar mostrar confianza dellos, no pudiéndose tener ninguna del de aquí, ni hauiendo quien haga tan malos officios, por lo dissimulado, como él y los que más profesan ser sus amigos. *Dios me saque a buen puerto deste golfo, y g[uarde] la muy Ill.e persona de V.m. como desseo. Roma 17 Mayo 1585. B.L.M. de V.m. [firma].*

## La clave

Es la cifra general de Felipe II de 1582 (Cg.12), en el `key.tsv` de `targets/sfondrati1583/olivares1585` (Brice Dudout, commit `2686022`). Ese archivo reúne:
- la clave de tttzqw (`targets/sfondrati1583/key.tsv`);
- la regla de la letra siguiente de Satoshi Tomokiyo: una letra suelta vale la anterior del alfabeto (*e* = d, *o* = n, *a* = z);
- los añadidos de Dudout en `genova1418`;
- las palabras en código de los avisos 5498 (coforfe) y 5493 (CraigVG).

Cada signo es un número o una letra con la vocal a su derecha (`|` a, `e`, `+` i, `.` o, `@` u). Encima puede llevar `'` n, `^` s, `:` l o `*` consonante doble; debajo, `,` r o `;` m. La notación es la de `targets/genova1418/SIGNS.md`.

`analisis/aplicar.py` copia la regla de `decode.py` de Dudout y da lo mismo que ella en los 2.795 signos de sus copias de las cartas 79, 80 y 83. Hay una excepción, desde el 1-1-2027: para leer, el 9 suelto vale *c*, su valor base (*electión*, *respecto*), y no *p*, como pidió Cyphersolver en el [aviso #5948](https://github.com/dbourdeau/cyphersolver/issues/5948) y como ya se leyó en la carta de Doria de 1585 (aviso #5944). Son tres palabras y el recuento no cambia. La prueba de control sigue usando la clave tal como la publica Dudout.

## Cómo se hizo

1. Búsqueda en Cyphersolver (código, avisos y PR) y en PARES. Nadie tenía estas cartas. En Cyphersolver solo salen en el catálogo 753 («none opened on the images») y en `genova1418/NOTES.md` («not tried»). PARES no tiene ningún «Descifrado» en la serie de Génova. Detalle en [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md).
2. Protocolo de la prueba de control, escrito antes de copiar (commit `ff27afb`).
3. Copia a mano en el visor de PARES: [`transcripcion/carta_81_v1.txt`](transcripcion/carta_81_v1.txt) y [`carta_82_v1.txt`](transcripcion/carta_82_v1.txt). Se guardó en git antes de aplicar la clave (commit `71707cc`).
4. Salida literal de la clave: [`resultados/salida_literal_81_v1.txt`](resultados/salida_literal_81_v1.txt) y la de la 82, y las mismas para la v2.
5. Revisión de los signos dudosos en la imagen y copia v2 ([`decisiones_v2.tsv`](transcripcion/decisiones_v2.tsv), `analisis/corregir.py`).
6. Prueba de control (`analisis/prueba_control.py . v2`). Lista de palabras ([`transcripcion/palabras_81.tsv`](transcripcion/palabras_81.tsv), [`palabras_82.tsv`](transcripcion/palabras_82.tsv)) y recuento (`analisis/recuento.py . v2`), con el resultado palabra por palabra en `resultados/palabras_NN_v2.tsv`.

Los programas se ejecutan con `python3 -I analisis/<programa>.py .`. Necesitan la carpeta `targets/sfondrati1583/olivares1585` de Cyphersolver (commit `2686022`) copiada en `datos/ajenos/olivares1585/`; no se incluye aquí.

## Lo que queda abierto

- **Los originales de Roma.** Dudout ya apuntó que los originales de estos duplicados pueden llevar un descifrado de la época. PARES no los describe pieza a pieza.
- **Los grupos *him*, *som* y el signo 28.** Se proponen aparte. Hay que probarlos en otras cartas de Olivares de 1585. No conocemos ningún pasaje de la época que muestre *him* o *som* con su valor. Lo buscamos el 1-1-2027 en Cyphersolver y en nuestras copias. *him* solo sale como palabra abierta en una carta de 1583 (#2077). En la cifra Cp.30, otra cifra general, hay grupos parecidos (*hom*, *ham*, *sem*), pero eso no prueba nada en la Cg.12. Las notas de `sfondrati1583` citan dos descifrados de la época que podrían fijarlos (BYU Vault MSS 518, f. 4; DECODE R9318); no los hemos visto.
- **Una segunda copia ciega**, hecha por otra persona, diría cuántos signos dudosos quedan.

## Contexto

En abril de 1585 murió Gregorio XIII, y el 24 de ese mes el cónclave eligió a Sixto V. El conde de Olivares era embajador de Felipe II en Roma. Francisco I de Médici era gran duque de Toscana, y su hermano Fernando, cardenal en Roma; los dos hermanos se llevaban mal. Esto es historia general y no se ha comprobado aquí con otras fuentes.

## Créditos

- Documentos: Archivo General de Simancas, Estado, legajo 1418, piezas 81 y 82, en PARES (Ministerio de Cultura; «Libre reproducción»). Las imágenes se vieron en el visor de PARES y no se reproducen aquí.
- Clave Cg.12: **tttzqw** (`targets/sfondrati1583`), **Brice Dudout** (`genova1418` y `olivares1585`, PR 5546), **Satoshi Tomokiyo** (regla de la letra siguiente, Cryptiana), **CraigVG** (aviso 5493) y coforfe (aviso 5498), en [Cyphersolver](https://github.com/dbourdeau/cyphersolver).
- Trabajo de coforfe con ayuda de Claude (Anthropic). Enviado a Cyphersolver: [aviso #5948](https://github.com/dbourdeau/cyphersolver/issues/5948).
- Licencia: código, MIT ([LICENSE](LICENSE)); textos, transcripciones y tablas, CC BY 4.0 ([LICENSE-CC-BY-4.0.md](LICENSE-CC-BY-4.0.md)).
- Otras cartas de la serie: [cartas-cifradas](https://github.com/coforfe/cartas-cifradas).
