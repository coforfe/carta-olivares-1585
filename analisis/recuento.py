"""Recuento de palabras cifradas de EST,LEG,1418,81 y 82, con la regla de olivares1585 (Brice Dudout, decode.py, MIT).

Para cada carta lee transcripcion/carta_NN_v1.txt (los signos) y transcripcion/palabras_NN.tsv (lugar, palabra, signos).
Comprueba que las palabras recorren la copia entera y en orden, y clasifica cada una:
  segura    todos sus signos tienen valor K, L o C, los signos dan la palabra y no lleva marca;
  probable  lleva ? o letras suplidas [..], o usa un valor solo propuesto (P);
  no entendida  lleva * (signos claros, palabra sin entender).
Comparación como en olivares1585: u = v, i = j = y, c = z, m = n, letras dobles como una. Una palabra con ! se acepta a mano (motivo en el README).
Dos cifras: (a) seguras sin palabras en código publicadas (sin estado C); (b) seguras con ellas.
Uso: python3 -I analisis/recuento.py . [v2]   -> resultados/recuento_VER.txt y resultados/palabras_NN_VER.tsv
Un signo con ? hace probable la palabra aunque la palabra no lleve marca.
"""
import collections
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
VER = sys.argv[2] if len(sys.argv) > 2 else "v1"
sys.path.insert(0, str(RAIZ / "analisis"))
import aplicar  # noqa: E402

CARTAS = ("81", "82")


def norm(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower().replace("ñ", "nn")) if c.isascii() and c.isalnum())
    return re.sub(r"(.)\1+", r"\1", s.translate(str.maketrans("vjymc", "uiinz")))


def palabras(carta):
    plano = [(n, t) for n, b in aplicar.lineas(RAIZ / f"transcripcion/carta_{carta}_{VER}.txt") for t in b
             if not aplicar.es_claro(t) and "°" not in t]
    out, p = [], 0
    for l in (RAIZ / f"transcripcion/palabras_{carta}.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if not l.strip() or l.startswith("#"):
            continue
        lugar, w, s = l.split("\t")[:3]
        s = s.split()
        if [x[1] for x in plano[p:p + len(s)]] != s or plano[p][0] != lugar:
            sys.exit(f"{carta} {plano[p]}: la copia tiene otros signos: {l}")
        p += len(s)
        d = [aplicar.dec(t) for t in s]
        txt, st = " ".join(x for x, _ in d), set().union(*(y for _, y in d))
        dudoso = any("?" in t for t in s)  # un signo dudoso hace la palabra probable
        encaja = (norm(txt) == norm(w) and w[-1] not in "?*" and "[" not in w) or w[-1] == "!"
        if w[-1] == "*":
            c = "no entendida"
        elif encaja and not st & {"P", "U"} and "?" not in txt and not dudoso:
            c = "segura"
        elif w[-1] == "?" or "[" in w or "P" in st or dudoso:
            c = "probable"
        else:
            sys.exit(f"{carta} {lugar} {w}: la clave da {txt}; necesita una marca")
        out.append([lugar, w, " ".join(s), txt, "segura" if c == "segura" and "C" not in st else "no segura", c])
    if p != len(plano):
        sys.exit(f"{carta}: faltan palabras desde {plano[p]}")
    return len(plano), out


def pct(a, b):
    return f"{a} ({int(1000 * a / b) / 10} %)"


if __name__ == "__main__":
    o = ["Solo palabras cifradas. Porcentajes truncados, no redondeados."]
    for C in CARTAS:
        n, ws = palabras(C)
        (RAIZ / f"resultados/palabras_{C}_{VER}.tsv").write_text(
            "lugar\tpalabra\tsignos\tda_la_clave\tclave_y_regla_de_letra\tcon_palabras_en_codigo_publicadas\n"
            + "".join("\t".join(x) + "\n" for x in ws), encoding="utf-8")
        N, a, b = len(ws), sum(x[4] == "segura" for x in ws), sum(x[5] == "segura" for x in ws)
        c = collections.Counter(x[5] for x in ws)
        o.append(f"1418,{C}: {n} signos, {N} palabras cifradas; seguras con la clave publicada y la regla de la letra siguiente {pct(a, N)}; "
                 f"seguras también con las palabras en código publicadas {pct(b, N)}; probables {c['probable']}, no entendidas {c['no entendida']}")
        o += [f"    {x[5]}: {x[0]} {x[1]} <- {x[2]} = {x[3]}" for x in ws if x[5] != "segura"]
    (RAIZ / f"resultados/recuento_{VER}.txt").write_text("\n".join(o) + "\n", encoding="utf-8")
    print("\n".join(o))
