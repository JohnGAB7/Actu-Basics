"""Animations vectorielles des lois du khi-deux, de Student et de Fisher (côté Manim). Mêmes règles et mêmes outils que
animations.py, qui enregistre ces animations à la fin. Densités, aires et quantiles viennent de densites.py."""
from __future__ import annotations

import math
import random

from animations import CLAIR, TRAIT, court, fmt, mots, tex
from densites import densite, moments, quantile_loi, repartition
from rendu_manim import ALERTE, BLANC, BLEU, ENCRE, GRIS, OR

COULEURS = (BLEU, OR, ALERTE, GRIS)
CLAIRS = {**CLAIR, GRIS: "#E4E6E9"}


def _nom(loi, ddl, lg):
    """Écriture de la loi en formule."""
    if loi == "khi2":
        return rf"\chi^2({ddl[0]})"
    if loi == "student":
        return rf"t({ddl[0]})"
    return rf"F({ddl[0]}{';' if lg == 'fr' else ','}{ddl[1]})"


class Densite:
    """Axe horizontal gradué et courbe d'une densité, en pixels ; ce qui dépasse `ymax` n'est pas dessiné."""

    def __init__(self, o, d_axe, ymax, x0, y0, x1, y1):
        self.o, self.ax, self.ymax = o, d_axe, ymax
        self.x0, self.y0, self.x1, self.y1 = x0, y0, x1, y1

    def x(self, v):
        return self.x0 + (v - self.ax["min"]) / (self.ax["max"] - self.ax["min"]) * (self.x1 - self.x0)

    def y(self, f):
        return self.y1 - f / self.ymax * (self.y1 - self.y0)

    def axe(self):
        mn, o = self.o.mn, self.o
        g = mn.VGroup(mn.Line(o.px(self.x0 - 15, self.y1), o.px(self.x1 + 25, self.y1), color=ENCRE, stroke_width=TRAIT))
        for k in range(round((self.ax["max"] - self.ax["min"]) / self.ax["pas"]) + 1):
            v = self.ax["min"] + k * self.ax["pas"]
            g.add(mn.Line(o.px(self.x(v), self.y1), o.px(self.x(v), self.y1 + 14), color=ENCRE, stroke_width=4),
                  o.texte(court(v, o.lg).replace("-", "−"), 34).move_to(o.px(self.x(v), self.y1 + 40)))
        return g

    def _points(self, loi, ddl, a, b, n=200):
        pts = [(v, densite(loi, ddl, v)) for v in (a + (b - a) * (i / n) ** 2 if a >= 0 else a + (b - a) * i / n for i in range(n + 1))]
        return [self.o.px(self.x(v), self.y(f)) for v, f in pts if f <= self.ymax]

    def courbe(self, loi, ddl, couleur=BLEU, epais=9):
        a, b = self.ax["min"], self.ax["max"]
        if loi in ("khi2", "fisher"):
            a = max(a, 1e-4)
        return self.o.mn.VMobject(color=couleur, stroke_width=epais).set_points_as_corners(self._points(loi, ddl, a, b))

    def aire(self, loi, ddl, a, b, couleur):
        pts = self._points(loi, ddl, a, b, 90)
        base = [self.o.px(self.x(b), self.y1), self.o.px(self.x(a), self.y1)]
        return self.o.mn.Polygon(*pts, *base, color=couleur, stroke_width=0, fill_color=couleur, fill_opacity=1)


def _ajuster(o, m, larg):
    return m.scale_to_fit_width(o.lg_px(larg)) if m.width > o.lg_px(larg) else m


def carres_normales(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    zs = d["valeurs"]
    u = 150                                                              # pixels par unité, axe et carrés
    xc = x0 + 40 + 3 * u + 30
    D = Densite(o, {"min": -3, "max": 3, "pas": 1}, 0.42, xc - 3 * u, y0 + 40, xc + 3 * u, y0 + 300)
    nom = o.formule(r"Z\sim N(0\,;1)" if lg == "fr" else r"Z\sim N(0,1)", taille=62, couleur=BLEU)
    nom.move_to(o.px(xc - 2.1 * u, y0 + 90))
    points, etiq, carres, cibles, legendes = [], [], [], [], []
    larg = sum(abs(z) * u for z in zs) + 60 * (len(zs) - 1)
    cx = xc + 60 - larg / 2 if larg < 2 * (xc + 60 - x0 - 30) else x0 + 30
    bas = y1 - 40
    for i, z in enumerate(zs):
        c = COULEURS[i]
        points.append(mn.Dot(o.px(D.x(z), D.y1), radius=o.lg_px(17), color=c, stroke_color=ENCRE, stroke_width=4).set_z_index(6))
        etiq.append(o.formule(rf"Z_{i + 1}={tex(court(z, lg))}", taille=46, couleur=ENCRE).move_to(o.px(D.x(z), D.y1 - 52)).set_z_index(7))
        cote = abs(z) * u
        carres.append(mn.Square(side_length=o.lg_px(cote), color=ENCRE, stroke_width=TRAIT, fill_color=CLAIRS[c], fill_opacity=1)
                      .move_to(o.px(D.x(z) - math.copysign(cote / 2, z), D.y1 + cote / 2)))
        cibles.append(o.px(cx + cote / 2, bas - cote / 2))
        legendes.append((cx + cote / 2, bas - cote / 2, cote, z * z))
        cx += cote + 60
    ordre = sorted(range(len(zs)), key=lambda i: zs[i])                  # deux valeurs proches : on écarte leurs étiquettes
    for i, j in zip(ordre, ordre[1:]):
        manque = etiq[i].get_right()[0] + o.lg_px(34) - etiq[j].get_left()[0]
        if manque > 0:
            etiq[i].shift(mn.LEFT * manque / 2)
            etiq[j].shift(mn.RIGHT * manque / 2)
    fonds = [mn.RoundedRectangle(corner_radius=o.lg_px(8), width=e.width + o.lg_px(14), height=e.height + o.lg_px(12), color=BLANC,
                                 stroke_width=0, fill_color=BLANC, fill_opacity=1).move_to(e).set_z_index(6) for e in etiq]
    xd = (xc + 3 * u + 60 + x1) / 2
    ld = x1 - (xc + 3 * u + 60) - 50

    def e_courbe():
        return o.Suite([[mn.Create(D.axe())], [mn.Create(D.courbe("normale", []))], [mn.Write(nom)]])

    def e_points():
        return o.Suite([[mn.GrowFromCenter(p), mn.FadeIn(f), mn.FadeIn(e)] for p, f, e in zip(points, fonds, etiq)] + [0.5])

    def e_carres():
        temps = []
        for i, r in enumerate(carres):
            x, y, cote, a = legendes[i]
            t = o.formule(tex(court(a, lg)), taille=56 if cote > 130 else 44).move_to(o.px(x, y)).set_z_index(5)
            temps += [[mn.GrowFromPoint(r, o.px(D.x(zs[i]), D.y1))], [r.animate.move_to(cibles[i])], [mn.FadeIn(t)]]
        return o.Suite(temps)

    def e_somme():
        s = sum(z * z for z in zs)
        g = _ajuster(o, mn.VGroup(
            o.formule("X=" + "+".join(rf"Z_{i + 1}^2" for i in range(len(zs))), taille=80),
            o.formule("X=" + "+".join(tex(court(z * z, lg)) for z in zs), taille=74),
            o.formule(rf"X={tex(court(s, lg))}", taille=100, couleur=ALERTE)).arrange(mn.DOWN, buff=o.lg_px(44)), ld)
        carte = o.carte(g, marge=34).move_to(o.px(xd, y0 + 270))
        loi = o.carte(o.formule(rf"X\sim\chi^2({len(zs)})", taille=100), fond=OR).move_to(o.px(xd, y0 + 640))
        return o.Suite([[mn.FadeIn(carte[0]), mn.Write(g[0])], [mn.Write(g[1])], [mn.FadeIn(g[2], scale=1.3)], [mn.FadeIn(loi, scale=1.2)], 0.4])

    return [e_courbe, e_points, e_carres, e_somme]


def tirages(loi, ddl, n, graine):
    """n valeurs de la loi, fabriquées à partir de tirages normaux centrés réduits (sa définition)."""
    al = random.Random(graine)
    khi = lambda k: sum(al.gauss(0, 1) ** 2 for _ in range(k))            # noqa: E731
    if loi == "khi2":
        return [khi(ddl[0]) for _ in range(n)]
    if loi == "student":
        return [al.gauss(0, 1) / math.sqrt(khi(ddl[0]) / ddl[0]) for _ in range(n)]
    return [(khi(ddl[0]) / ddl[0]) / (khi(ddl[1]) / ddl[1]) for _ in range(n)]


FABRIQUE = {"khi2": lambda k: rf"X=Z_1^2+\cdots+Z_{{{k[0]}}}^2", "student": lambda k: rf"T=\dfrac{{Z}}{{\sqrt{{U/{k[0]}}}}}",
            "fisher": lambda k: rf"F=\dfrac{{U/{k[0]}}}{{V/{k[1]}}}"}


def simulation_loi(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    loi, ddl, ax = d["loi"], d["ddl"], d["axe"]
    vals = tirages(loi, ddl, d["n"], d["graine"])
    nb = int(d.get("classes", 30))
    pas = (ax["max"] - ax["min"]) / nb
    fmax = max(densite(loi, ddl, ax["min"] + pas * (i + 0.5)) for i in range(nb))
    D = Densite(o, ax, fmax * 1.28, x0 + 60, y0 + 40, x0 + 1240, y1 - 100)
    premiers = 50

    def hauteurs(m):
        c = [0] * nb
        for v in vals[:m]:
            i = math.floor((v - ax["min"]) / pas)
            if 0 <= i < nb:
                c[i] += 1
        return [x / (m * pas) for x in c]

    t = mn.ValueTracker(0.0)                                              # log10 du nombre de tirages

    def barres():
        m = max(1, min(d["n"], round(10 ** t.get_value())))
        g = mn.VGroup()
        for i, h in enumerate(hauteurs(m)):
            h = min(h, D.ymax)
            if h > 0:
                g.add(mn.Rectangle(width=o.lg_px(D.x(pas) - D.x(0)), height=o.lg_px(D.y1 - D.y(h)), color=ENCRE, stroke_width=2,
                                   fill_color=CLAIR[BLEU], fill_opacity=1)
                      .move_to(o.px(D.x(ax["min"] + pas * (i + 0.5)), (D.y1 + D.y(h)) / 2)))
        return g

    xd, ld = (x0 + 1290 + x1) / 2, x1 - x0 - 1290 - 50
    compteur = mn.always_redraw(lambda: mn.VGroup(
        o.texte(fmt(max(1, min(d["n"], round(10 ** t.get_value()))), lg), 80, BLEU), o.texte(mots(lg, "tirages", "draws"), 44))
        .arrange(mn.DOWN, buff=o.lg_px(10)).move_to(o.px(xd, y0 + 400)))
    hist = mn.always_redraw(barres)

    def e_axes():
        f = o.carte(_ajuster(o, o.formule(FABRIQUE[loi](ddl), taille=70), ld - 60)).move_to(o.px(xd, y0 + 150))
        return o.Suite([[mn.Create(D.axe())], [mn.FadeIn(f)]])

    def e_premiers():
        o.scene.add(hist)
        return o.Suite([[mn.FadeIn(compteur)], [t.animate(rate_func=mn.linear).set_value(math.log10(premiers))], 0.4])

    def e_tous():
        return o.Suite([[t.animate(rate_func=mn.linear).set_value(math.log10(d["n"]))], 0.2])

    def e_densite():
        n = o.carte(_ajuster(o, o.formule(_nom(loi, ddl, lg), taille=96), ld - 60), fond=OR).move_to(o.px(xd, y0 + 640))
        return o.Suite([[mn.Create(D.courbe(loi, ddl, ALERTE, 11).set_z_index(5))], [mn.FadeIn(n, scale=1.2)], 0.4])

    return [e_axes, e_premiers, e_tous, e_densite]


def famille_lois(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    loi, ks, montrer = d["loi"], d["ddl"], d.get("montrer", "moments")
    D = Densite(o, d["axe"], d["ymax"], x0 + 60, y0 + 40, x0 + 1230, y1 - 100)
    t = mn.ValueTracker(0.0)

    def ddl():
        i = min(len(ks) - 2, int(t.get_value()))
        f = t.get_value() - i
        return [a + (b - a) * f for a, b in zip(ks[i], ks[i + 1])]

    xd, ld = (x0 + 1280 + x1) / 2, x1 - x0 - 1280 - 50
    seuil = None if montrer == "moments" else float(montrer)
    courbe = mn.always_redraw(lambda: D.courbe(loi, ddl(), BLEU, 11).set_z_index(5))
    queue = mn.always_redraw(lambda: mn.VGroup(D.aire(loi, ddl(), seuil, d["axe"]["max"], OR), D.aire(loi, ddl(), d["axe"]["min"], -seuil, OR))
                             if seuil else mn.VGroup())
    lib = {"khi2": mots(lg, "espérance", "mean"), "fisher": mots(lg, "espérance", "mean")}.get(loi, "")
    repere = None
    if seuil is None and loi != "student":
        etiq = o.texte(lib, 38, ALERTE)

        def repere_():
            m = moments(loi, ddl())[0]
            if m is None or m > d["axe"]["max"]:
                return mn.VGroup()
            p = o.px(D.x(m), D.y1)
            return mn.VGroup(mn.DashedLine(p, o.px(D.x(m), D.y0 + 60), color=ALERTE, stroke_width=7),
                             etiq.copy().move_to(o.px(D.x(m) + 16, D.y0 + 76)).shift(mn.RIGHT * etiq.width / 2))
        repere = mn.always_redraw(repere_)
    c = lambda v, dec=2: tex(court(v, lg, dec))                           # noqa: E731
    etat = {}

    def panneau(k):
        g = mn.VGroup(o.formule(_nom(loi, k, lg), taille=96, couleur=BLEU))
        if seuil is not None:
            p = 2 * (1 - repartition(loi, k, seuil))
            g.add(o.formule(rf"P(|T|>{c(seuil)})", taille=62), o.formule(rf"\approx {c(100 * p, 1)}\ \%", taille=92, couleur=ALERTE))
        else:
            e, v = moments(loi, k)
            lettre = {"khi2": "X", "student": "T", "fisher": "F"}[loi]
            g.add(o.formule(rf"E({lettre})={c(e)}", taille=70) if e is not None else o.texte(mots(lg, "pas d'espérance", "no mean"), 38))
            g.add(o.formule(rf"V({lettre})={c(v)}", taille=70) if v is not None else o.texte(mots(lg, "pas de variance", "no variance"), 38))
        g.arrange(mn.DOWN, buff=o.lg_px(38))
        return o.carte(_ajuster(o, g, ld - 70), marge=34).move_to(o.px(xd, (y0 + y1) / 2 - 60))

    def e_premiere():
        etat["p"] = panneau(ks[0])
        temps = [[mn.Create(D.axe())]]
        if loi == "student":
            n = D.courbe("normale", [], GRIS, 7).set_z_index(3)
            leg = mn.VGroup(mn.Line(mn.ORIGIN, mn.RIGHT * o.lg_px(70), color=GRIS, stroke_width=7), o.texte(mots(lg, "loi normale", "normal"), 38, GRIS)) \
                .arrange(mn.RIGHT, buff=o.lg_px(16)).move_to(o.px(D.x0 + 200, D.y0 + 30))
            temps.append([mn.Create(n), mn.FadeIn(leg)])
        base = D.courbe(loi, ks[0], BLEU, 11).set_z_index(5)
        temps.append([mn.Create(base)])
        o.scene.bring_to_front(base)
        return o.Suite(temps + [lambda: _poser() or [mn.FadeOut(base, run_time=0.01), mn.FadeIn(etat["p"])]])

    def _poser():
        if seuil:
            o.scene.add(queue)
        if repere is not None:
            o.scene.add(repere)
        o.scene.add(courbe)

    def e_suivante(i):
        def f():
            neuf = panneau(ks[i])
            ancien, etat["p"] = etat["p"], neuf
            return o.Suite([[mn.FadeOut(ancien), t.animate(rate_func=mn.smooth).set_value(float(i))], [mn.FadeIn(neuf)], 0.6])
        return f

    return [e_premiere] + [e_suivante(i) for i in range(1, len(ks))]


def lecture_quantile(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    loi, ddl, p, ax = d["loi"], d["ddl"], d["ordre"], d["axe"]
    fisher, dec = loi == "fisher", int(d.get("decimales", 3))
    q = quantile_loi(loi, ddl, p)
    fmax = max(densite(loi, ddl, ax["min"] + (ax["max"] - ax["min"]) * i / 300) for i in range(1, 301))
    D = Densite(o, ax, fmax * 1.35, x0 + 60, y0 + 70, x0 + 1000, y1 - 110)
    c = lambda v: tex(fmt(v, lg, dec))                                    # noqa: E731

    # table : en-tête (ordres ou k1), lignes (k ou k2)
    lignes, cols = d["lignes"], d["colonnes"]
    tx0, tx1 = x0 + 1070, x1 - 25
    lw = (tx1 - tx0) / (len(cols) + 1)
    h = min(92, 480 / (len(lignes) + 1))
    ty = y0 + 90
    case = lambda r, k: (tx0 + lw * (k + 0.5), ty + h * (r + 0.5))        # noqa: E731
    table, cellules = mn.VGroup(), {}

    def cellule(r, k, contenu, fond=BLANC, couleur=ENCRE):
        x, y = case(r, k)
        f = mn.Rectangle(width=o.lg_px(lw), height=o.lg_px(h), color=ENCRE, stroke_width=4, fill_color=fond, fill_opacity=1).move_to(o.px(x, y))
        cellules[(r, k)] = f
        contenu = contenu if hasattr(contenu, "move_to") else o.texte(contenu, 38, couleur)
        table.add(mn.VGroup(f, _ajuster(o, contenu, lw - 16).move_to(o.px(x, y)).set_color(couleur).set_z_index(3)))

    coin = o.formule(r"k_2\,\backslash\,k_1" if fisher else r"k\,\backslash\,p", taille=66, couleur=BLANC)
    cellule(0, 0, coin, ENCRE, BLANC)
    for j, v in enumerate(cols):
        cellule(0, j + 1, str(v) if fisher else court(v, lg, 3), ENCRE, BLANC)
    for i, l in enumerate(lignes):
        cellule(i + 1, 0, str(l), "#E4E6E9")
        for j, v in enumerate(cols):
            w = quantile_loi(loi, [v, l], p) if fisher else quantile_loi(loi, [l], v)
            cellule(i + 1, j + 1, fmt(w, lg, dec))
    il, jc = lignes.index(ddl[-1]) + 1, cols.index(ddl[0] if fisher else p) + 1
    titre = o.texte(mots(lg, f"Table, ordre {court(p, lg, 3)}", f"Table, order {court(p, lg, 3)}") if fisher
                    else mots(lg, "Table des quantiles", "Quantile table"), 40).move_to(o.px((tx0 + tx1) / 2, ty - 42))

    nom = o.formule(_nom(loi, ddl, lg), taille=78, couleur=BLEU)
    nom.move_to(o.px(D.x1 - 40, D.y0 + 10)).shift(mn.LEFT * nom.width / 2)
    droite = 1 - p
    symbole = {"khi2": rf"\chi^2_{{{tex(court(p, lg, 3))}}}({ddl[0]})", "student": rf"t_{{{tex(court(p, lg, 3))}}}({ddl[0]})",
               "fisher": rf"F_{{{tex(court(p, lg, 3))}}}({ddl[0]}{';' if lg == 'fr' else ','}{ddl[-1]})"}[loi]
    bas_table = ty + h * (len(lignes) + 1)
    egal = o.carte(_ajuster(o, o.formule(rf"{symbole}={c(q)}", taille=74), tx1 - tx0 - 60), fond=OR, marge=20)
    egal.move_to(o.px((tx0 + tx1) / 2, bas_table + 45)).shift(mn.DOWN * egal.height / 2)

    def pourcent(x, y, v):
        return o.formule(rf"{tex(court(100 * v, lg))}\ \%", taille=62, couleur=ALERTE).move_to(o.px(x, y)).set_z_index(8)

    def e_courbe():
        return o.Suite([[mn.Create(D.axe())], [mn.Create(D.courbe(loi, ddl, BLEU, 11).set_z_index(5))], [mn.FadeIn(nom)]])

    def e_table():
        allume = [cellules[(il, k)] for k in range(1, len(cols) + 1) if k != jc] + [cellules[(r, jc)] for r in range(1, len(lignes) + 1) if r != il]
        return o.Suite([[mn.FadeIn(titre), mn.LaggedStart(*[mn.FadeIn(g) for g in table], lag_ratio=0.08)],
                        [f.animate.set_fill(CLAIR[BLEU]) for f in allume], [cellules[(il, jc)].animate.set_fill(OR)],
                        [mn.FadeIn(egal, scale=1.2)], 0.4])

    def e_aire():
        a = mn.VGroup(D.aire(loi, ddl, q, ax["max"], OR))
        traits = mn.VGroup(mn.Line(o.px(D.x(q), D.y1), o.px(D.x(q), D.y0 + 150), color=ENCRE, stroke_width=7))
        xq = (D.x(q) + D.x1) / 2
        part = [pourcent(xq + 10, D.y1 - 150, droite)]
        bornes = mn.VGroup(o.formule(c(q), taille=52).move_to(o.px(D.x(q), D.y0 + 115)))
        if d.get("bilateral"):
            a.add(D.aire(loi, ddl, ax["min"], -q, OR))
            traits.add(mn.Line(o.px(D.x(-q), D.y1), o.px(D.x(-q), D.y0 + 150), color=ENCRE, stroke_width=7))
            bornes.add(o.formule("-" + c(q), taille=52).move_to(o.px(D.x(-q), D.y0 + 115)))
            part.append(pourcent((D.x(-q) + D.x0) / 2 - 10, D.y1 - 150, droite))
        return o.Suite([[mn.Create(traits), mn.FadeIn(bornes)], [mn.FadeIn(a)], [mn.FadeIn(mn.VGroup(*part), scale=1.3)], 0.5])

    def e_observe():
        v = d["observe"]["valeur"]
        pt = mn.Dot(o.px(D.x(v), D.y1), radius=o.lg_px(20), color=ALERTE, stroke_color=ENCRE, stroke_width=5).set_z_index(9)
        t = o.carte(o.formule(rf"{d['observe']['nom']}={tex(court(v, lg, 3))}", taille=56, couleur=ALERTE), marge=14).set_z_index(9)
        t.move_to(o.px(D.x(v), D.y1 - 250))
        if abs(v - q) / (ax["max"] - ax["min"]) < 0.12:                  # l'étiquette ne mord pas sur le trait du quantile
            t.shift((mn.LEFT if v < q else mn.RIGHT) * (t.width / 2 + o.lg_px(14 - abs(D.x(q) - D.x(v)))))
        o.dans_zone(t)
        f = mn.Arrow(t.get_bottom(), pt.get_top(), color=ALERTE, stroke_width=9, buff=o.lg_px(8), max_tip_length_to_length_ratio=0.25).set_z_index(9)
        return o.Suite([[mn.FadeIn(t)], [mn.GrowArrow(f), mn.GrowFromCenter(pt)], 0.8])

    return [e_courbe, e_table, e_aire] + ([e_observe] if "observe" in d else [])


def degres_liberte(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    es = d["ecarts"]
    n = len(es)
    pas = min(290, (x1 - x0 - 120) / n)
    cote = pas - 60
    xs = [(x0 + x1) / 2 + (i - (n - 1) / 2) * pas for i in range(n)]
    yc = y0 + 230
    signe = lambda v: ("+" if v > 0 else "−" if v < 0 else "") + str(abs(v))   # noqa: E731
    cases = [mn.RoundedRectangle(corner_radius=o.lg_px(18), width=o.lg_px(cote), height=o.lg_px(cote), color=ENCRE, stroke_width=TRAIT,
                                 fill_color=BLANC, fill_opacity=1).move_to(o.px(x, yc)) for x in xs]
    noms = [o.formule(rf"x_{i + 1}-\bar{{x}}", taille=60).move_to(o.px(x, yc - cote / 2 - 45)) for i, x in enumerate(xs)]
    doutes = [o.texte("?", 100, GRIS).move_to(o.px(x, yc)) for x in xs]
    y2 = yc + cote / 2 + 110

    def e_cases():
        somme = o.formule(rf"(x_1-\bar{{x}})+\cdots+(x_{n}-\bar{{x}})=0", taille=70).move_to(o.px((x0 + x1) / 2, y2))
        o.somme_ = somme
        return o.Suite([[mn.LaggedStart(*[mn.FadeIn(mn.VGroup(c, t, q)) for c, t, q in zip(cases, noms, doutes)], lag_ratio=0.3)],
                        [mn.Write(somme)], 0.3])

    def e_libres():
        temps = []
        for i in range(n - 1):
            v = o.texte(signe(es[i]), 96, BLEU).move_to(o.px(xs[i], yc))
            temps.append([mn.FadeOut(doutes[i], shift=mn.UP * 0.3), mn.FadeIn(v, shift=mn.UP * 0.3), cases[i].animate.set_fill(CLAIR[BLEU])])
        libre = o.texte(mots(lg, "libres", "free"), 50, BLEU).move_to(o.px((xs[0] + xs[-2]) / 2, yc + cote / 2 + 40))
        return o.Suite(temps + [[mn.FadeIn(libre)]])

    def e_impose():
        s = sum(es[:-1])
        calcul = o.formule(rf"{s}+(x_{n}-\bar{{x}})=0\ \Rightarrow\ x_{n}-\bar{{x}}={es[-1]}", taille=70, couleur=ENCRE).move_to(o.somme_)
        v = o.texte(signe(es[-1]), 96, ALERTE).move_to(o.px(xs[-1], yc))
        t = o.texte(mots(lg, "imposé", "forced"), 50, ALERTE).move_to(o.px(xs[-1], yc + cote / 2 + 40))
        return o.Suite([[mn.FadeOut(o.somme_), mn.FadeIn(calcul)], 0.5,
                        [mn.FadeOut(doutes[-1], shift=mn.UP * 0.3), mn.FadeIn(v, shift=mn.UP * 0.3), cases[-1].animate.set_fill(CLAIR[ALERTE]), mn.FadeIn(t)], 0.3])

    def e_bilan():
        g = o.texte(mots(lg, f"n − 1 = {n} − 1 = {n - 1} degrés de liberté", f"n − 1 = {n} − 1 = {n - 1} degrees of freedom"), 62)
        return o.Suite([[mn.FadeIn(o.carte(g, fond=OR, marge=34).move_to(o.px((x0 + x1) / 2, (y2 + 60 + y1) / 2)), scale=1.2)], 0.8])

    return [e_cases, e_libres, e_impose, e_bilan]


def arbre_lois(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    W, H_ = x1 - x0, y1 - y0
    v = ";" if lg == "fr" else ","

    def boite(titre, f, x, y, couleur, t=62):
        g = mn.VGroup(o.texte(titre, 40, couleur), o.formule(f, taille=t)).arrange(mn.DOWN, buff=o.lg_px(20))
        return o.carte(_ajuster(o, g, 520), marge=26).move_to(o.px(x0 + x * W, y0 + y * H_))

    N = boite(mots(lg, "Normale", "Normal"), rf"Z\sim N(0{v}\,1)", 0.12, 0.5, ENCRE)
    K = boite(mots(lg, "Khi-deux", "Chi-square"), r"\chi^2(k)=Z_1^2+\cdots+Z_k^2", 0.47, 0.2, BLEU)
    T = boite("Student", r"t(k)=\dfrac{Z}{\sqrt{\chi^2(k)/k}}", 0.47, 0.77, ALERTE)
    F = boite("Fisher", rf"F(k_1{v}k_2)=\dfrac{{\chi^2(k_1)/k_1}}{{\chi^2(k_2)/k_2}}", 0.845, 0.2, ENCRE)
    L = o.carte(_ajuster(o, o.formule(rf"T^2\sim F(1{v}\,k)", taille=80), 500), fond=OR, marge=30).move_to(o.px(x0 + 0.845 * W, y0 + 0.77 * H_))

    def fleche(a, b, couleur=ENCRE):
        return mn.Arrow(a, b, color=couleur, stroke_width=10, buff=o.lg_px(12), max_tip_length_to_length_ratio=0.2)

    def e_z():
        return o.Suite([[mn.FadeIn(N, scale=1.2)], 0.6])

    def e_k():
        return o.Suite([[mn.GrowArrow(fleche(N.get_corner(mn.UR) + mn.LEFT * 0.3, K.get_left()))], [mn.FadeIn(K)], 0.6])

    def e_t():
        return o.Suite([[mn.GrowArrow(fleche(N.get_corner(mn.DR) + mn.LEFT * 0.3, T.get_left())), mn.GrowArrow(fleche(K.get_bottom(), T.get_top()))],
                        [mn.FadeIn(T)], 0.6])

    def e_f():
        return o.Suite([[mn.GrowArrow(fleche(K.get_right(), F.get_left()))], [mn.FadeIn(F)], 0.6])

    def e_lien():
        return o.Suite([[mn.GrowArrow(fleche(T.get_right(), L.get_left())), mn.GrowArrow(fleche(F.get_bottom(), L.get_top()))], [mn.FadeIn(L, scale=1.2)], 0.6])

    return [e_z, e_k, e_t, e_f, e_lien]


LOIS = {f.__name__: f for f in (carres_normales, simulation_loi, famille_lois, lecture_quantile, degres_liberte, arbre_lois)}
