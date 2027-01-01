"""Aplica la cifra Cg.12, tal como la publica olivares1585/key.tsv (Brice Dudout, Cyphersolver), a una copia de signos.

La lógica de dec() sigue la de targets/sfondrati1583/olivares1585/decode.py (Brice Dudout, licencia MIT), reescrita aquí.
Uso: python3 -I analisis/aplicar.py . transcripcion/carta_81_v1.txt
Solo lee archivos locales. Escribe en pantalla, renglón a renglón: lugar, signos y lo que da la clave
(<claro> tal cual; - = signo anulado; ? = signo sin valor; [[...]] = signos de cierre, no cuentan).
"""
import re
import sys
from pathlib import Path

RAIZ = Path(sys.argv[1]) if __name__ == "__main__" and len(sys.argv) > 1 else Path(".")
SIGNO = re.compile(r"(\d+|[A-Za-zΔ{]+?)([|e+.@]?)([*:'^,;=]*)")


def leer_clave(ruta):
    filas = [l.split("\t") for l in ruta.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    return {k: {r[1]: (r[2], r[4]) for r in filas if r[0] == k}
            for k in ("base", "letter", "mark", "coda", "alone", "syllable", "word")}


CLAVE = leer_clave(RAIZ / "datos/ajenos/olivares1585/key.tsv")
# Corrección de lectura (1-1-2027, aviso #5948 de Cyphersolver): el 9 suelto vale c, su valor base, no p
# (electión, respecto), como en la carta de Doria de 1585 (aviso #5944). CLAVE queda tal como la publica Dudout
# (la usa la prueba de control); la lectura y el recuento usan CLAVE_LECTURA.
CLAVE_LECTURA = {k: dict(v) for k, v in CLAVE.items()}
del CLAVE_LECTURA["alone"]["9"]


def dec(t, clave=None):
    """Valor de un signo ('' = anulado, '?' = sin valor) y los estados (K, L, C, P) de las entradas que usa."""
    clave = clave or CLAVE_LECTURA
    t = t.replace("?", "")
    if "°" in t:
        return "", set()
    if t.endswith("~"):
        return t[:-1], {"K"}
    s = t.replace("J", "j")
    for k in (s, s.rstrip("^,':")):
        if k in clave["word"]:
            v, st = clave["word"][k]
            return v + ("s" if "^" in s[len(k):] else ""), {st}
    m = SIGNO.fullmatch(t)
    if not m or "=" in m[3]:
        return "?", set()
    b, marca, finales = m.groups()
    if b + marca in clave["syllable"]:
        v, st = clave["syllable"][b + marca]
        st = {st}
    elif not marca and b in clave["alone"]:
        v, st = clave["alone"][b]
        st = {st}
    elif b in clave["base"] or b in clave["letter"]:
        v, st = clave["base"][b] if b in clave["base"] else clave["letter"][b]
        st = {st}
        if marca:
            v += clave["mark"][marca][0]
    else:
        return "?", set()
    if "*" in finales and v[0] in "lrsfn":
        v = v[0] + v
    for c in finales:
        if c != "*":
            v += clave["coda"][c][0]
            st.add(clave["coda"][c][1])
    return v, st


def lineas(ruta):
    """[(lugar, [signo o <claro> o [[cierre]]])]"""
    out = []
    for l in Path(ruta).read_text(encoding="utf-8").splitlines():
        if l.strip() and not l.startswith("#"):
            n, b = l.split(None, 1)
            out.append((n, re.findall(r"\[\[.*?\]\]|<[^>]*>|\S+", b)))
    return out


def es_claro(t):
    return t[0] == "<" or t[:2] == "[["


def salida(trozos, clave=None):
    partes = []
    for t in trozos:
        if t[0] == "<":
            partes.append(t)
        elif t[:2] == "[[":
            partes.append("[[" + " ".join(dec(x, clave)[0] or "-" for x in t[2:-2].split()) + "]]")
        else:
            partes.append(dec(t, clave)[0] or "-")
    return " ".join(partes)


if __name__ == "__main__":
    for n, b in lineas(RAIZ / sys.argv[2]):
        print(n + "\t" + salida(b))
