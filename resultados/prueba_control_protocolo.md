# Prueba de control: escrita antes de copiar las cartas (1-1-2027)

**Qué se prueba.** Si la cifra general de Felipe II de 1582 (Cg.12), tal como está publicada, sin ningún cambio, da castellano en dos cartas del Archivo General de Simancas: EST,LEG,1418,81 (copia, Roma, 10-5-1585) y EST,LEG,1418,82 (Olivares a Juan de Idiáquez, Roma, 17-5-1585).

**La clave.** `targets/sfondrati1583/olivares1585/key.tsv` de Cyphersolver (Brice Dudout, commit 2686022 del 31-12-2026), que reúne con su fuente la clave de tttzqw, la regla de la letra siguiente (Satoshi Tomokiyo) y las palabras en código publicadas. Dudout la cerró con las cartas 79, 80 y 83 del mismo legajo, del mismo autor y de la misma semana, y con las 46 y 145; ninguna es la 81 ni la 82. Para esa clave, las dos cartas son texto que no se usó para obtenerla.

**Límite, dicho antes.** Quien copia conoce la cifra: la usó en la carta de Doria de 1585 (aviso 5498). La copia no es ciega. La prueba mide cuánto mejor es la clave real que una tabla al azar con los mismos valores.

**Cómo.**
1. Copia a mano de los signos en el visor de PARES, renglón a renglón, con «?» en el signo dudoso. Notación de `targets/genova1418/SIGNS.md`, la misma de Dudout. La copia se guarda y se hace commit antes de aplicarle la clave.
2. Modelo de letras del castellano de la época: trigramas de letras (suavizado add-one) sacados de textos que no son estas cartas: las lecturas de Dudout de las cartas 79 y 83 (`reading_79.md`, `reading_83.md`) y nuestra lectura de la carta de Doria de 21-12-1585 (`coforfe/carta-doria-1585`, `resultados/lectura_v2.txt`).
3. Se aplica la clave a la copia y se mide la media de log2 de la probabilidad de cada letra de la salida. Los signos sin valor y las palabras en código sin valor no aportan letras.
4. **Control negativo:** 200 tablas barajadas (semilla 1585). Los valores se reparten al azar dentro de cada clase de la clave: consonantes de base, letras de la regla de la letra siguiente, signos sueltos, sílabas y palabras en código. Las vocales (marcas a la derecha) y las letras finales (marcas encima y debajo) no se tocan.
5. **Control positivo:** la clave real sobre la copia de Dudout de la carta 80 (`transcription_80.txt`), que no entra en el modelo.

**Qué contaría como éxito.** Para cada carta, la clave real puntúa por encima de las 200 tablas barajadas y cerca del control positivo.

**Qué la refutaría.** Que alguna tabla barajada puntúe igual o más que la real, o que la real quede lejos del control positivo. Entonces la clave no sería la de esa carta, o la copia estaría mal. La 82 tiene pocos signos (unos 100): si la prueba no decide, se dice.

**Recuento.** Solo las palabras de la parte cifrada, enteras. Se dan dos cifras, con la regla de `olivares1585`: (a) palabras seguras con la clave publicada y la regla de la letra siguiente; (b) seguras también con las palabras en código publicadas antes. Las palabras con un valor solo propuesto (estado P), con letras suplidas o con un signo dudoso son probables y cuentan como hueco. Si no se llega a un porcentaje alto, también es un resultado y se dice.
