"""Contrôle des données de l'animation `loi_jointe` (lois_jointes.py), sans Manim : PageInvalide si les données
sont incohérentes, sinon le nombre d'étapes. Tout est recalculé exactement par jointes_calcul."""
from __future__ import annotations

from fractions import Fraction as F

from ..pages import PageInvalide
from . import jointes_calcul as J
from .catalogue import _exiger


def loi_jointe(d: dict) -> int:
    """Support d'un couple (X, Y) inégalité par inégalité, points tests, marginale de X tracée par une tranche,
    contrôle de la masse, événement et sa probabilité, puis l'autre ordre d'intégration. Étapes : support ;
    points (si `points`) ; marginale ; contrôle ; événement (si `evenement`) ; autre ordre (si `deux_ordres`, vrai par
    défaut avec un événement)."""
    n = "vecto loi_jointe"
    _exiger(d, "densite", "support")
    try:
        p = J.polynome(str(d["densite"]))
        S = J.inegalites(str(d["support"]))
        pts = J.polygone(S)
        ev = J.inegalites(str(d["evenement"])) if d.get("evenement") else []
        pe = J.polygone(S + ev) if ev else []
    except ValueError as e:
        raise PageInvalide(f"{n} : {e}") from None
    if len(pts) < 3 or J.aire_polygone(pts) == 0:
        raise PageInvalide(f"{n} : support vide ou plat")
    if len(S) > 5:
        raise PageInvalide(f"{n} : au plus 5 inégalités dans le support")
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    if max(max(xs) - min(xs), max(ys) - min(ys)) > 12:
        raise PageInvalide(f"{n} : support trop étendu pour être lisible (12 unités au plus)")
    # densité positive sur le support (sommets et grille intérieure)
    for k in range(21):
        for j in range(21):
            x = min(xs) + (max(xs) - min(xs)) * F(k, 20)
            y = min(ys) + (max(ys) - min(ys)) * F(j, 20)
            if all(a * x + b * y <= c for a, b, c, _ in S) and J.evaluer(p, x, y) < -1e-12:
                raise PageInvalide(f"{n} : la densité est négative en ({float(x):g} ; {float(y):g})")
    m = J.masse(p, S, pts, "x")
    if m != 1:
        raise PageInvalide(f"{n} : la densité n'intègre pas à 1 sur le support (masse {m})")
    if len(J.morceaux(S, pts, "x")) > 2:
        raise PageInvalide(f"{n} : support à plus de deux morceaux en tranches verticales, illisible")
    for q in d.get("points") or []:
        if not (isinstance(q, (list, tuple)) and len(q) == 2 and all(isinstance(v, (int, float)) for v in q)):
            raise PageInvalide(f"{n} : points = [[x, y], …]")
    if len(d.get("points") or []) > 3:
        raise PageInvalide(f"{n} : au plus 3 points tests")
    if ev:
        if len(pe) < 3 or J.aire_polygone(pe) == 0:
            raise PageInvalide(f"{n} : l'événement ne rencontre pas le support")
        if J.masse(p, S + ev, pe, "x") != J.masse(p, S + ev, pe, "y"):
            raise PageInvalide(f"{n} : les deux ordres d'intégration ne donnent pas la même probabilité")
        if max(len(J.morceaux(S + ev, pe, s)) for s in "xy") > 2:
            raise PageInvalide(f"{n} : événement à plus de deux morceaux dans un ordre, illisible")
    deux = d.get("deux_ordres", bool(ev))
    return 3 + bool(d.get("points")) + bool(ev) + bool(deux)


LOIS_JOINTES = {"loi_jointe": loi_jointe}
