"""Aplica transcripcion/decisiones_v2.tsv a las copias v1 y escribe las v2. Las v1 no se tocan.

Cada decisión dice qué signo había en la v1; si no coincide, se para.
Uso: python3 -I analisis/corregir.py .
"""
import sys
from pathlib import Path

RAIZ = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
T = RAIZ / "transcripcion"
dec = [l.split("\t") for l in (T / "decisiones_v2.tsv").read_text(encoding="utf-8").splitlines()[1:]
       if l.strip() and not l.startswith("#")]
dec = [d for d in dec if d[0] != "carta"]
for carta in ("81", "82"):
    lineas = (T / f"carta_{carta}_v1.txt").read_text(encoding="utf-8").splitlines()
    cambios = 0
    for c, lugar, n, antes, despues, _ in dec:
        if c != carta:
            continue
        i = next(k for k, l in enumerate(lineas) if l.startswith(lugar + "\t"))
        lug, signos = lineas[i].split("\t", 1)
        s = signos.split(" ")
        if s[int(n) - 1] != antes:
            sys.exit(f"{carta} {lugar} {n}: la v1 tiene {s[int(n) - 1]}, no {antes}")
        s[int(n) - 1] = despues
        lineas[i] = lug + "\t" + " ".join(s)
        cambios += 1
    cab = [f"# Versión 2: la v1 con las {cambios} correcciones de decisiones_v2.tsv (1-1-2027)."]
    (T / f"carta_{carta}_v2.txt").write_text("\n".join(cab + lineas) + "\n", encoding="utf-8")
    print(carta, cambios, "cambios")
