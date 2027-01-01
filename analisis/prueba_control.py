"""Prueba de control de la cifra Cg.12 publicada (olivares1585/key.tsv) en EST,LEG,1418,81 y 82.

Protocolo escrito antes de copiar: resultados/prueba_control_protocolo.md.
Modelo: trigramas de letras (add-one) de las lecturas de Dudout de las cartas 79 y 83 y de nuestra lectura de Doria, 21-12-1585.
Puntuación: media de log2 P(letra | dos anteriores) sobre la salida de la clave. Control negativo: 200 tablas barajadas
por clase (semilla 1585). Control positivo: la clave real sobre la copia de Dudout de la carta 80, fuera del modelo.
Uso: python3 -I analisis/prueba_control.py .  -> resultados/prueba_control_v1.txt
"""
import math
import random
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

RAIZ = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
sys.path.insert(0, str(RAIZ / "analisis"))
import aplicar  # noqa: E402

AJ = RAIZ / "datos/ajenos"
VER = sys.argv[2] if len(sys.argv) > 2 else "v1"
CARTAS = {"1418,81": f"carta_81_{VER}.txt", "1418,82": f"carta_82_{VER}.txt"}


def letras(txt):
    txt = unicodedata.normalize("NFD", txt.lower())
    txt = "".join(c for c in txt if c.isalpha() and not unicodedata.combining(c))
    return txt.replace("v", "u").replace("j", "i")


def lectura_dudout(nombre):
    t = (AJ / "olivares1585" / nombre).read_text(encoding="utf-8").split("\n## ", 1)[1].split("\n", 1)[1]
    return letras(t.replace("[?", " ").replace("**", " "))


def lectura_doria():
    t = (AJ / "doria1585/lectura_v2.txt").read_text(encoding="utf-8")
    t = re.sub(r"^\S+\s", "", t, flags=re.M)
    t = re.sub(r"\(\w+\)", "", t)
    return letras(t)


entreno = lectura_dudout("reading_79.md") + lectura_dudout("reading_83.md") + lectura_doria()
ALFA = sorted(set(entreno))
tri = Counter(entreno[i:i + 3] for i in range(len(entreno) - 2))
bi = Counter(entreno[i:i + 2] for i in range(len(entreno) - 1))


def puntua(txt):
    txt = "".join(c for c in txt if c in ALFA)
    if len(txt) < 3:
        return float("nan")
    s = sum(math.log2((tri[txt[i - 2:i + 1]] + 1) / (bi[txt[i - 2:i]] + len(ALFA))) for i in range(2, len(txt)))
    return s / (len(txt) - 2)


def texto_cifrado(ruta, clave):
    vals = [aplicar.dec(t, clave)[0] for _, b in aplicar.lineas(ruta) for t in b if not aplicar.es_claro(t)]
    return letras("".join(v for v in vals if v != "?"))


CLASES = ("base", "letter", "alone", "syllable", "word")
rng = random.Random(1585)
barajadas = []
for _ in range(200):
    t = {k: dict(v) for k, v in aplicar.CLAVE.items()}
    for k in CLASES:
        signos = list(t[k])
        vals = [t[k][s] for s in signos]
        rng.shuffle(vals)
        t[k] = dict(zip(signos, vals))
    barajadas.append(t)

pos = texto_cifrado(AJ / "olivares1585/transcription_80.txt", aplicar.CLAVE)
out = ["Prueba de control de la cifra Cg.12 publicada (olivares1585/key.tsv, Brice Dudout, commit 2686022) en EST,LEG,1418,81 y 82.",
       f"Modelo de trigramas: {len(entreno)} letras (lecturas de Dudout de 79 y 83 + nuestra lectura de Doria, 21-12-1585); alfabeto {len(ALFA)}.",
       "Clases barajadas: " + ", ".join(f"{k} {len(aplicar.CLAVE[k])}" for k in CLASES) + "; vocales y letras finales fijas.",
       f"Control positivo, clave real sobre la copia de Dudout de la carta 80 (fuera del modelo): {len(pos)} letras, {puntua(pos):.3f} bits por letra",
       ""]
for nombre, f in CARTAS.items():
    ruta = RAIZ / "transcripcion" / f
    real_txt = texto_cifrado(ruta, aplicar.CLAVE)
    real = puntua(real_txt)
    ctrl = sorted(puntua(texto_cifrado(ruta, t)) for t in barajadas)
    n = sum(c >= real for c in ctrl)
    out.append(f"{nombre}: {len(real_txt)} letras de salida; clave real {real:.3f}; 200 barajadas: mediana {ctrl[100]:.3f}, "
               f"máxima {ctrl[-1]:.3f}; barajadas con puntuación igual o mayor que la real: {n}")
(RAIZ / "resultados" / f"prueba_control_{VER}.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
