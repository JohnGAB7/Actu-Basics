"""Types de page manga pour lire et critiquer un graphique (Parcours statistique, vidéo 5).

    graphique  courbe(s) ou barres sur des axes gradués explicites ; l'axe vertical peut être tronqué (il ne part
               pas de zéro : marque de coupure et entourage du premier repère) ; une seconde série peut avoir sa
               propre échelle à droite (double échelle) ; le tracé se dessine progressivement
    surface    piège de la surface : une valeur multipliée par k dessinée par un carré dont le côté est multiplié
               par k (l'aire est multipliée par k², les petits carrés apparaissent un à un), puis la version juste
               (côté multiplié par la racine de k)

Mêmes conventions que pages.py : textes {fr, en} ou neutres, instants `a: [réplique, fraction]`. Les hauteurs, les
positions et les rapports affichés sont calculés ici à partir des valeurs de la fiche, jamais saisis à la main.
"""
from __future__ import annotations

import math

from PIL import Image, ImageDraw

from . import encre as E
from .pages import G, M, PageInvalide, bulle, carte_formule, centre, clip, ease, ref, tr, vivant
from .pages_donnees import BLANC, _texte, _titre, nombre
from .scene import Case, Element, Plan, L, H

TEINTES = {"bleu": E.BLEU, "or": E.OR, "alerte": E.ALERTE, "gris": E.GRIS, "encre": E.ENCRE}


def _num(v: float, lg: str, decimales: int) -> str:
    return nombre(v, lg, decimales).replace("{,}", ",")


def _etiquette(x, lg: str) -> str:
    return tr(x, lg) if isinstance(x, dict) else str(x)


def graduations(mini: float, maxi: float, pas: float) -> list[float]:
    """Repères de l'axe, de mini à maxi par pas (bornes comprises, sans erreur d'arrondi cumulée)."""
    if pas <= 0 or maxi <= mini:
        raise PageInvalide("graphique : axe invalide (il faut min < max et pas > 0)")
    n = round((maxi - mini) / pas)
    if n > 12 or abs(mini + n * pas - maxi) > 1e-9 * max(1.0, abs(maxi)):
        raise PageInvalide("graphique : (max − min) doit être un multiple du pas, 12 repères au plus")
    return [mini + k * pas for k in range(n + 1)]


def hauteurs_visibles(valeurs: list[float], mini: float) -> list[float]:
    """Ce que l'œil voit sur un axe qui part de `mini` : la partie de chaque barre au-dessus de mini."""
    return [v - mini for v in valeurs]


# ---------------------------------------------------------------- graphique (courbes ou barres)
def page_graphique(d: dict, lg: str) -> Plan:
    """Graphique sur axes gradués. Champs : abscisses [étiquettes] ; series [{valeurs, couleur, nom, axe
    (gauche|droite), a}] (1 ou 2 séries) ; axes {gauche: {min, max, pas, decimales, unite}, droite: {…}} ;
    facultatifs : forme (courbe|barres, défaut courbe), titre, sous_titre, signaler_axe [réplique, fraction]
    (entoure le premier repère quand l'axe ne part pas de zéro), valeurs_visibles (écrit chaque valeur),
    cartouche + a_cartouche, bulle + a_bulle, perso. Par défaut la série i se trace pendant la réplique i."""
    p = Plan(tr(d["voix"], lg))
    haut = _titre(p, d, lg)
    A = (M, haut, 1440, H - M)
    B = (1440 + G, haut, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0)), Case(B, (-1, 0.2), trame=True)]
    xs_lab = d["abscisses"]
    series = d["series"]
    if not 1 <= len(series) <= 2:
        raise PageInvalide("graphique : une ou deux séries")
    forme = d.get("forme", "courbe")
    if forme not in ("courbe", "barres"):
        raise PageInvalide("graphique : forme = courbe ou barres")
    for s in series:
        if len(s["valeurs"]) != len(xs_lab):
            raise PageInvalide("graphique : chaque série a autant de valeurs que d'abscisses")
    axes = d["axes"]
    droite = any(s.get("axe") == "droite" for s in series)
    if droite and "droite" not in axes:
        raise PageInvalide("graphique : série sur l'axe de droite sans axe droit")
    n = len(xs_lab)
    gx0 = A[0] + 190
    gx1 = A[2] - (190 if droite else 70)
    gy1 = A[3] - (200 if d.get("cartouche") else 120)        # bas du tracé
    gy0 = A[1] + 110                                           # haut du tracé
    pas_x = (gx1 - gx0) / n

    def y_de(v: float, ax: dict) -> float:
        return gy1 - (v - ax["min"]) / (ax["max"] - ax["min"]) * (gy1 - gy0)

    # axes et repères
    for cote in ("gauche", "droite") if droite else ("gauche",):
        ax = axes[cote]
        reps = graduations(float(ax["min"]), float(ax["max"]), float(ax["pas"]))
        coul = TEINTES.get(next((s.get("couleur", "bleu") for s in series if s.get("axe", "gauche") == cote), "encre"),
                           E.ENCRE) if droite else E.ENCRE
        x_axe = gx0 if cote == "gauche" else gx1
        trait = Image.new("RGBA", (8, int(gy1 - gy0 + 20)), coul + (255,))
        p.elements.append(Element(trait, (x_axe, (gy0 + gy1) / 2), (0, 0.0), "balayage", 0.4))
        for k, v in enumerate(reps):
            lab = _texte(_num(v, lg, int(ax.get("decimales", 0))), 34, coul)
            lx = x_axe - 24 - lab.width / 2 if cote == "gauche" else x_axe + 24 + lab.width / 2
            p.elements.append(Element(lab, (lx, y_de(v, ax)), (0, 0.05), "fondu", 0.3))
            tic = Image.new("RGBA", (18, 4), coul + (255,))
            p.elements.append(Element(tic, (x_axe + (-9 if cote == "gauche" else 9), y_de(v, ax)), (0, 0.05), "fondu", 0.3))
            if cote == "gauche" and 0 < k:
                grille = Image.new("RGBA", (int(gx1 - gx0), 2), E.GRIS + (110,))
                p.elements.append(Element(grille, ((gx0 + gx1) / 2, y_de(v, ax)), (0, 0.05), "fondu", 0.3))
        if ax.get("unite"):
            u = _texte(tr(ax["unite"], lg), 30, coul)
            p.elements.append(Element(u, (x_axe + (u.width / 2 - 20 if cote == "gauche" else -u.width / 2 + 20), gy0 - 60),
                                      (0, 0.0), "fondu"))
        if cote == "gauche" and float(ax["min"]) != 0:
            # marque de coupure : l'axe ne part pas de zéro
            z = Image.new("RGBA", (60, 44), (0, 0, 0, 0))
            dz = ImageDraw.Draw(z)
            dz.rectangle([0, 10, 59, 34], fill=E.CASE + (255,))
            dz.line([(4, 30), (24, 12), (36, 32), (56, 14)], fill=E.ENCRE + (255,), width=6)
            p.elements.append(Element(z, (x_axe, gy1 - 30), (0, 0.1), "pop", 0.3))
            if d.get("signaler_axe"):
                lab0 = _num(float(ax["min"]), lg, int(ax.get("decimales", 0)))
                anneau = Image.new("RGBA", (40 * len(lab0) + 90, 90), (0, 0, 0, 0))
                ImageDraw.Draw(anneau).ellipse([4, 4, anneau.width - 5, 85], outline=E.ALERTE + (255,), width=8)
                p.elements.append(Element(anneau, (x_axe - 24 - _texte(lab0, 34).width / 2, gy1),
                                          ref(d["signaler_axe"], (0, 0.5)), "tampon", 0.25, son="tampon"))
    base = Image.new("RGBA", (int(gx1 - gx0 + 10), 8), E.ENCRE + (255,))
    p.elements.append(Element(base, ((gx0 + gx1) / 2, gy1), (0, 0.0), "balayage", 0.4))
    for i, lab in enumerate(xs_lab):
        et = _texte(_etiquette(lab, lg), 34)
        p.elements.append(Element(et, (gx0 + pas_x * (i + 0.5), gy1 + 40), (0, 0.05), "fondu", 0.3))

    # séries
    for j, s in enumerate(series):
        ax = axes[s.get("axe", "gauche")]
        coul = TEINTES.get(s.get("couleur", "bleu" if j == 0 else "alerte"), E.BLEU)
        vals = [float(v) for v in s["valeurs"]]
        t = ref(s.get("a"), (min(j, len(p.repliques) - 1), 0.1))
        if forme == "barres":
            larg = int(pas_x * (0.62 if len(series) == 1 else 0.36))
            for i, v in enumerate(vals):
                h = max(4, int(gy1 - y_de(v, ax)))
                plein = Image.new("RGBA", (larg, h), (0, 0, 0, 0))
                ImageDraw.Draw(plein).rectangle([0, 0, larg - 1, h - 1], fill=coul + (255,), outline=E.ENCRE + (255,), width=6)
                cache: dict = {}

                def pousse(u: float, plein=plein, cache=cache) -> Image.Image:
                    k = round(min(1.0, ease(u / 0.6)) * 20)
                    if k not in cache:
                        im = Image.new("RGBA", plein.size, (0, 0, 0, 0))
                        hh = max(1, round(plein.height * k / 20))
                        im.alpha_composite(plein.crop((0, 0, plein.width, hh)), (0, plein.height - hh))
                        cache[k] = im
                    return cache[k]

                dx = 0 if len(series) == 1 else (j - 0.5) * larg * 1.1
                cx = gx0 + pas_x * (i + 0.5) + dx
                ti = (t[0], min(0.95, t[1] + i * 0.5 / n))
                p.elements.append(Element(pousse, (cx, gy1 - h / 2), ti, "aucun", 0.0, son="tic"))
                if d.get("valeurs_visibles", True):
                    val = _texte(_num(v, lg, int(s.get("decimales", ax.get("decimales", 0)))), 38, E.ENCRE, "titre")
                    p.elements.append(Element(val, (cx, gy1 - h - 30), (ti[0], ti[1] + 0.06), "pop", 0.25))
        else:
            pts = [(gx0 + pas_x * (i + 0.5), y_de(v, ax)) for i, v in enumerate(vals)]
            x_min, y_min = min(q[0] for q in pts) - 20, min(q[1] for q in pts) - 20
            w = int(max(q[0] for q in pts) - x_min + 40)
            h = int(max(q[1] for q in pts) - y_min + 40)
            trace = Image.new("RGBA", (w * E.SS, h * E.SS), (0, 0, 0, 0))
            dt = ImageDraw.Draw(trace)
            loc = [((x - x_min) * E.SS, (y - y_min) * E.SS) for x, y in pts]
            dt.line(loc, fill=coul + (255,), width=12 * E.SS, joint="curve")
            for x, y in loc:
                r = 14 * E.SS
                dt.ellipse([x - r, y - r, x + r, y + r], fill=coul + (255,), outline=E.ENCRE + (255,), width=5 * E.SS)
            trace = E.reduire(trace)
            p.elements.append(Element(trace, (x_min + w / 2, y_min + h / 2), t, "balayage", 1.2, son="tic"))
            if d.get("valeurs_visibles", False):
                for i, (x, y) in enumerate(pts):
                    val = _texte(_num(vals[i], lg, int(s.get("decimales", ax.get("decimales", 0)))), 32, coul, "titre")
                    p.elements.append(Element(val, (x, y - 42), (t[0], min(0.95, t[1] + 0.2 + i * 0.6 / n)), "pop", 0.2))
        if s.get("nom"):
            leg = E.cartouche(tr(s["nom"], lg), 32, 520, fond=BLANC)
            lx = gx0 + 40 + leg.width / 2 if j == 0 else gx1 - 40 - leg.width / 2
            p.elements.append(Element(leg, (lx, A[1] + 50), (t[0], t[1]), "glisse", 0.3))
    if d.get("cartouche"):
        p.elements.append(Element(E.cartouche(tr(d["cartouche"], lg), 42, 1250), ((A[0] + A[2]) / 2, A[3] - 60),
                                  ref(d.get("a_cartouche"), (len(p.repliques) - 1, 0.5)), "glisse"))
    p.elements.append(Element(vivant(d.get("perso", "lina-reflechie"), 300), (centre(B)[0], B[3] - 165), (-1, 0.3),
                              "glisse", clip=clip(B)))
    if d.get("bulle"):
        p.elements.append(Element(bulle(tr(d["bulle"], lg), 44, 300, queue=(0.5, 1.15)), (centre(B)[0], B[1] + 200),
                                  ref(d.get("a_bulle"), (len(p.repliques) - 1, 0.4)), "pop", son="pop"))
    return p


# ---------------------------------------------------------------- surface trompeuse
def cote_juste(rapport: float) -> float:
    """Côté qui multiplie l'aire par `rapport` : la racine carrée du rapport."""
    return math.sqrt(rapport)


def _carre(cote_px: int, coul, subdivisions: int = 1) -> Image.Image:
    im = Image.new("RGBA", (cote_px, cote_px), (0, 0, 0, 0))
    dc = ImageDraw.Draw(im)
    dc.rectangle([0, 0, cote_px - 1, cote_px - 1], fill=coul + (255,), outline=E.ENCRE + (255,), width=7)
    for k in range(1, subdivisions):
        x = round(k * cote_px / subdivisions)
        dc.line([(x, 0), (x, cote_px)], fill=E.ENCRE + (255,), width=4)
        dc.line([(0, x), (cote_px, x)], fill=E.ENCRE + (255,), width=4)
    return im


def page_surface(d: dict, lg: str) -> Plan:
    """Piège de la surface. Champs : valeurs [v1, v2] (v2 = k × v1, k entier de 2 à 4) ; etiquettes [e1, e2] ;
    facultatifs : titre, sous_titre, unite, decimales, cartouche + a_cartouche, perso.
    Répliques : 0 le petit carré (v1) ; 1 le carré trompeur, côté × k, ses k² petits carrés apparaissent un à un ;
    2 la version juste, côté × √k, aire × k. Le rapport k, k² et √k sont calculés ici."""
    p = Plan(tr(d["voix"], lg))
    if len(p.repliques) < 3:
        raise PageInvalide("surface : trois répliques (petit carré, carré trompeur, version juste)")
    v1, v2 = (float(v) for v in d["valeurs"])
    k = v2 / v1
    if abs(k - round(k)) > 1e-9 or not 2 <= round(k) <= 4:
        raise PageInvalide("surface : v2 doit valoir 2, 3 ou 4 fois v1")
    k = int(round(k))
    haut = _titre(p, d, lg)
    bas = H - M - (150 if d.get("cartouche") else 0)
    A = (M, haut, 1240, bas)
    B = (1240 + G, haut, L - M, bas)
    p.cases = [Case(A, (-1, 0.0)), Case(B, (2, 0.0))]
    e1, e2 = (_etiquette(e, lg) for e in d["etiquettes"])
    dec = int(d.get("decimales", 0))
    unite = (" " + tr(d["unite"], lg)) if d.get("unite") else ""
    u = int(min(190, (A[3] - A[1] - 260) / k, (A[2] - A[0] - 340) / (k + 1)))   # côté du petit carré
    y_sol = A[3] - 140

    def legende(etiquette: str, valeur: float) -> Image.Image:
        haut_ = _texte(etiquette, 34, E.GRIS)
        bas_ = _texte(f"{_num(valeur, lg, dec)}{unite}", 38, E.ENCRE, "titre")
        im = Image.new("RGBA", (max(haut_.width, bas_.width), haut_.height + bas_.height + 4), (0, 0, 0, 0))
        im.alpha_composite(haut_, ((im.width - haut_.width) // 2, 0))
        im.alpha_composite(bas_, ((im.width - bas_.width) // 2, haut_.height + 4))
        return im

    # petit carré
    x1 = A[0] + 110 + u / 2
    p.elements.append(Element(_carre(u, E.BLEU), (x1, y_sol - u / 2), (0, 0.2), "pop", 0.3, son="pop"))
    p.elements.append(Element(legende(e1, v1), (x1, y_sol + 70), (0, 0.3), "fondu"))
    # grand carré trompeur : k × k petits carrés
    gx = x1 + u / 2 + 170
    for i in range(k):
        for j in range(k):
            n = i * k + j
            p.elements.append(Element(_carre(u, E.ALERTE if n else E.BLEU), (gx + u * (j + 0.5), y_sol - u * (i + 0.5)),
                                      (1, 0.15 + 0.6 * n / (k * k)), "pop", 0.2, son="tic"))
    p.elements.append(Element(legende(e2, v2), (gx + k * u / 2, y_sol + 70), (1, 0.1), "fondu"))
    lib = {"fr": rf"\text{{valeur}}\times {k},\ \text{{côté}}\times {k}\ \Rightarrow\ \text{{aire}}\times {k * k}",
           "en": rf"\text{{value}}\times {k},\ \text{{side}}\times {k}\ \Rightarrow\ \text{{area}}\times {k * k}"}[lg]
    p.elements.append(Element(carte_formule(lib, 1040, 130, 56), ((A[0] + A[2]) / 2, A[1] + 100), (1, 0.8), "balayage", 0.6))
    # version juste (échelle réduite pour tenir dans la case)
    s = cote_juste(k)
    u2 = int(min(u, (B[2] - B[0] - 120) / (1 + s)))
    cj = int(round(u2 * s))
    xa = B[0] + 40 + u2 / 2
    xb = B[2] - 40 - cj / 2
    p.elements.append(Element(_carre(u2, E.BLEU), (xa, y_sol - u2 / 2), (2, 0.1), "pop", 0.3))
    p.elements.append(Element(_carre(cj, E.OR), (xb, y_sol - cj / 2), (2, 0.3), "pop", 0.3, son="tadam"))
    p.elements.append(Element(legende(e1, v1), (xa, y_sol + 70), (2, 0.1), "fondu"))
    p.elements.append(Element(legende(e2, v2), (xb, y_sol + 70), (2, 0.3), "fondu"))
    racine = _num(s, lg, 2).replace(",", "{,}")
    juste = {"fr": rf"\text{{côté}}\times\sqrt{{{k}}}\approx {racine}", "en": rf"\text{{side}}\times\sqrt{{{k}}}\approx {racine}"}[lg]
    p.elements.append(Element(carte_formule(juste, 560, 130, 52, surligne=True), ((B[0] + B[2]) / 2, B[1] + 100), (2, 0.5),
                              "balayage", 0.6))
    if d.get("cartouche"):
        p.elements.append(Element(E.cartouche(tr(d["cartouche"], lg), 46, L - 2 * M - 120), (L / 2, H - M - 70),
                                  ref(d.get("a_cartouche"), (len(p.repliques) - 1, 0.6)), "glisse"))
    p.elements.append(Element(vivant(d.get("perso", "cubo-montre"), 300), (A[2] - 170, A[3] - 170), (0, 0.4), "glisse",
                              clip=clip(A)))
    return p


TYPES_GRAPHIQUES = {"graphique": page_graphique, "surface": page_surface}
