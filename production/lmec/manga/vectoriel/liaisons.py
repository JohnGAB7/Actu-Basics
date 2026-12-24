"""Animations vectorielles sur les liaisons entre deux variables (côté Manim) : corrélation ou causalité, droite des
moindres carrés. Mêmes règles et mêmes outils que animations.py, qui enregistre ces animations à la fin."""
from __future__ import annotations

import math

from animations import CLAIR, TRAIT, Repere, court, mots, tex
from rendu_manim import ALERTE, BLANC, BLEU, ENCRE, GRIS, OR


def droite(x, y):
    """Même calcul que catalogue_liaisons.droite (ce fichier tourne sans le moteur)."""
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    a = sum((u - mx) * (v - my) for u, v in zip(x, y)) / sum((u - mx) ** 2 for u in x)
    return a, my - a * mx


def correlation(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    c = sum((u - mx) * (v - my) for u, v in zip(x, y))
    r = c / math.sqrt(sum((u - mx) ** 2 for u in x) * sum((v - my) ** 2 for v in y))
    return 0.0 if abs(r) < 1e-12 else r


def signe(v, lg, dec=2):
    """Terme constant avec son signe : « +4 » ou « -100 »."""
    return ("-" if v < 0 else "+") + tex(court(abs(v), lg, dec))


class Nuage:
    """Repère gradué à deux axes et points d'un nuage."""

    def __init__(self, o, d, x0, y0, x1, y1):
        self.o, self.ax, self.ay = o, d["axe_x"], d["axe_y"]
        self.R = Repere(o, x0, y0, x1, y1)
        mn, lg = o.mn, o.lg
        ax, ay = self.ax, self.ay
        g = mn.VGroup()
        for k in range(round((ax["max"] - ax["min"]) / ax["pas"]) + 1):
            v = ax["min"] + k * ax["pas"]
            g.add(mn.Line(o.px(self.X(v), y1), o.px(self.X(v), y1 + 13), color=ENCRE, stroke_width=4),
                  o.texte(court(v, lg), 30).move_to(o.px(self.X(v), y1 + 40)))
        g.add(self.R.graduation(ay["min"], ay["max"], ay["pas"], lg, taille=30))
        g.add(o.texte(d.get("nom_x", ""), 32).move_to(o.px((x0 + x1) / 2, y1 + 86)))
        g.add(o.texte(d.get("nom_y", ""), 32).move_to(o.px(x0 - 60, y0 - 58), aligned_edge=mn.LEFT))
        self.grad, self.axes = g, self.R.axes()

    def X(self, v):
        return self.R.x0 + (v - self.ax["min"]) / (self.ax["max"] - self.ax["min"]) * (self.R.x1 - self.R.x0)

    def Y(self, v):
        return self.R.y(v, self.ay["min"], self.ay["max"])

    def pt(self, x, y):
        return self.o.px(self.X(x), self.Y(y))

    def points(self, x, y, couleur=BLEU, r=15):
        return [self.o.mn.Dot(self.pt(u, v), radius=self.o.lg_px(r), color=couleur, stroke_color=ENCRE, stroke_width=4)
                .set_z_index(5) for u, v in zip(x, y)]

    def bornes(self, a, b):
        """Abscisses entre lesquelles la droite y = ax + b reste dans le repère."""
        lo, hi = self.ax["min"], self.ax["max"]
        if abs(a) > 1e-12:
            u, v = sorted(((self.ay["min"] - b) / a, (self.ay["max"] - b) / a))
            lo, hi = max(lo, u), min(hi, v)
        return lo, hi

    def ligne(self, a, b, lo=None, hi=None, couleur=ALERTE, ep=9, pointille=False):
        u, v = self.bornes(a, b)
        u, v = max(u, lo if lo is not None else u), min(v, hi if hi is not None else v)
        cls = self.o.mn.DashedLine if pointille else self.o.mn.Line
        return cls(self.pt(u, a * u + b), self.pt(v, a * v + b), color=couleur, stroke_width=ep)


def _tomber(mn, dots):
    return mn.LaggedStart(*[mn.FadeIn(p, shift=mn.DOWN * 0.4) for p in dots], lag_ratio=0.15)


# ---------------------------------------------------------------- cause commune
def schema_causal(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    cx = (x0 + x1) / 2
    dx = (x1 - x0) * 0.29
    yb, yh = y0 + (y1 - y0) * 0.70, y0 + (y1 - y0) * 0.19

    def noeud(txt, x, y, fond):
        t = o.texte(txt, 44)
        r = mn.RoundedRectangle(corner_radius=o.lg_px(28), width=t.width + o.lg_px(70), height=max(o.lg_px(120), t.height + o.lg_px(56)),
                                color=ENCRE, stroke_width=8, fill_color=fond, fill_opacity=1)
        return mn.VGroup(r, t).move_to(o.px(x, y)).set_z_index(3)

    nx, ny = noeud(d["x"], cx - dx, yb, CLAIR[BLEU]), noeud(d["y"], cx + dx, yb, CLAIR[BLEU])
    nz = noeud(d["z"], cx, yh, OR)
    lien = mn.DashedVMobject(mn.ArcBetweenPoints(nx.get_bottom(), ny.get_bottom(), angle=0.55, color=GRIS, stroke_width=8), num_dashes=34)
    asso = o.texte(d.get("lien") or mots(lg, "corrélation", "correlation"), 36, GRIS)
    asso.next_to(lien, mn.DOWN, buff=o.lg_px(14))
    o.dans_zone(asso)
    fleche = lambda a, b, c: mn.Arrow(a, b, color=c, stroke_width=13, buff=o.lg_px(16), tip_length=o.lg_px(38),   # noqa: E731
                                      max_stroke_width_to_length_ratio=50, max_tip_length_to_length_ratio=0.5)
    direct = fleche(nx.get_right(), ny.get_left(), BLEU)
    doute = o.texte(mots(lg, "cause ?", "cause?"), 40, BLEU).next_to(direct, mn.UP, buff=o.lg_px(12))
    m = direct.get_center()
    c = o.lg_px(44)
    croix = mn.VGroup(mn.Line(m + [-c, -c, 0], m + [c, c, 0], color=ALERTE, stroke_width=18),
                      mn.Line(m + [-c, c, 0], m + [c, -c, 0], color=ALERTE, stroke_width=18)).set_z_index(4)
    f1, f2 = (fleche(nz.get_bottom() + s * mn.RIGHT * nz.width * 0.28, n.get_top(), ALERTE) for s, n in ((-1, nx), (1, ny)))
    et = o.texte(mots(lg, "cause commune", "common cause"), 38, ALERTE).next_to(nz, mn.RIGHT, buff=o.lg_px(30))

    def e_lien():
        return o.Suite([[mn.GrowFromCenter(nx)], [mn.GrowFromCenter(ny)], [mn.Create(lien)], [mn.FadeIn(asso)], 0.4])

    def e_direct():
        return o.Suite([[mn.GrowArrow(direct), mn.FadeIn(doute)], 0.8])

    def e_commune():
        return o.Suite([[mn.FadeIn(nz, scale=1.3), mn.FadeIn(et)], [mn.GrowArrow(f1)], [mn.GrowArrow(f2)], 0.5])

    def e_conclusion():
        return o.Suite([[mn.Create(croix[0])], [mn.Create(croix[1])],
                        [mn.FadeOut(doute), mn.Indicate(nz, color=OR, scale_factor=1.1)], 0.6])

    return [e_lien, e_direct, e_commune, e_conclusion]


# ---------------------------------------------------------------- nuage coloré par un troisième facteur
def facteur_confusion(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    G = d["groupes"]
    N = Nuage(o, d, x0 + 130, y0 + 110, x0 + (x1 - x0) * 0.62, y1 - 125)
    teintes = [BLEU, ALERTE]
    dots = [N.points(g["x"], g["y"], GRIS, 17) for g in G]
    tous = [p for k in zip(*dots) for p in k] if len(dots[0]) == len(dots[1]) else dots[0] + dots[1]
    X, Y = sum((g["x"] for g in G), []), sum((g["y"] for g in G), [])
    cx = (N.R.x1 + x1) / 2 + 20
    r_tex = lambda v: rf"r{'=' if abs(v - round(v, 2)) < 1e-9 else chr(92) + 'approx '}{tex(court(v, lg))}"   # noqa: E731

    def carte(titre, r, couleur, y, fond=BLANC):
        g = mn.VGroup(o.texte(titre, 38, couleur), o.formule(r_tex(r), taille=92)).arrange(mn.DOWN, buff=o.lg_px(16))
        c = o.carte(g, fond=fond)
        c[0].set_stroke(couleur)
        if c.width > o.lg_px(x1 - N.R.x1 - 80):
            c.scale_to_fit_width(o.lg_px(x1 - N.R.x1 - 80))
        return c.move_to(o.px(cx, y))

    a, b = droite(X, Y)
    axe = N.ligne(a, b, min(X), max(X), GRIS, 8, True)
    H = y1 - y0
    globale = carte(d.get("tous") or mots(lg, "tous les points", "all points"), correlation(X, Y), ENCRE, y0 + H * 0.17)
    parts = [carte(g["nom"], correlation(g["x"], g["y"]), c, y0 + H * f) for g, c, f in zip(G, teintes, (0.49, 0.81))]

    def bulle_groupe(g, c):
        xs, ys = [N.X(v) for v in g["x"]], [N.Y(v) for v in g["y"]]
        return mn.Ellipse(width=o.lg_px(max(xs) - min(xs) + 130), height=o.lg_px(max(ys) - min(ys) + 130), color=c, stroke_width=8,
                          fill_color=CLAIR[c], fill_opacity=1).move_to(o.px((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)).set_z_index(-1)

    zones = [bulle_groupe(g, c) for g, c in zip(G, teintes)]
    plats = [mn.DashedLine(N.pt(min(g["x"]), sum(g["y"]) / len(g["y"])), N.pt(max(g["x"]), sum(g["y"]) / len(g["y"])), color=c, stroke_width=7)
             for g, c in zip(G, teintes)]

    def e_points():
        return o.Suite([[mn.Create(N.axes), mn.FadeIn(N.grad)], [_tomber(mn, tous)], 0.3])

    def e_globale():
        return o.Suite([[mn.Create(axe)], [mn.FadeIn(globale, scale=1.2)], 0.6])

    def e_couleurs():
        temps = [[mn.FadeOut(axe)]]
        for z, ds, c in zip(zones, dots, teintes):
            temps.append([mn.FadeIn(z)] + [p.animate.set_fill(c) for p in ds])
        return o.Suite(temps + [0.4])

    def e_groupes():
        return o.Suite([[mn.Create(plats[0])], [mn.FadeIn(parts[0], scale=1.2)], [mn.Create(plats[1])], [mn.FadeIn(parts[1], scale=1.2)], 0.6])

    return [e_points, e_globale, e_couleurs, e_groupes]


# ---------------------------------------------------------------- droite qui pivote, somme des carrés, parabole
def moindres_carres(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    x, y, P = d["x"], d["y"], d["axe_pente"]
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    best, b0 = droite(x, y)
    S = lambda a: sum((v - my - a * (u - mx)) ** 2 for u, v in zip(x, y))   # noqa: E731
    N = Nuage(o, d, x0 + 130, y0 + 110, x0 + (x1 - x0) * 0.56, y1 - 125)
    dots = N.points(x, y)
    moyen = mn.Star(n=5, outer_radius=o.lg_px(26), color=ENCRE, fill_color=OR, fill_opacity=1, stroke_width=4).move_to(N.pt(mx, my)).set_z_index(6)
    nom_m = o.texte(mots(lg, "point moyen", "mean point"), 32).next_to(moyen, mn.DOWN + mn.RIGHT, buff=o.lg_px(6)).set_z_index(6)
    a = mn.ValueTracker(float(d["essai"]))

    def trait():
        k = a.get_value()
        return N.ligne(k, my - k * mx).set_z_index(3)

    def residus():
        k = a.get_value()
        return mn.VGroup(*[mn.Line(N.pt(u, v), N.pt(u, my + k * (u - mx)), color=ENCRE, stroke_width=7) for u, v in zip(x, y)]).set_z_index(4)

    def carres():
        k, g = a.get_value(), mn.VGroup()
        for u, v in zip(x, y):
            yp = N.Y(my + k * (u - mx))
            c = abs(yp - N.Y(v))
            sens = -1 if u == max(x) else 1                                # le dernier carré s'ouvre vers la gauche
            g.add(mn.Square(side_length=max(o.lg_px(c), 1e-3), color=OR, stroke_width=4, fill_color=CLAIR[OR], fill_opacity=1)
                  .move_to(o.px(N.X(u) + sens * c / 2, (yp + N.Y(v)) / 2)))
        return g.set_z_index(1)

    # panneau de droite : la somme des carrés en fonction de la pente
    Q = Repere(o, x0 + (x1 - x0) * 0.66, y0 + 230, x1 - 60, y1 - 125)
    pentes = [P["min"] + i * (P["max"] - P["min"]) / 60 for i in range(61)]
    haut = max(S(P["min"]), S(P["max"])) * 1.05
    qx = lambda k: Q.x0 + (k - P["min"]) / (P["max"] - P["min"]) * (Q.x1 - Q.x0)   # noqa: E731
    qp = lambda k: o.px(qx(k), Q.y(S(k), 0, haut))                        # noqa: E731
    gq = mn.VGroup()
    for i in range(round((P["max"] - P["min"]) / P["pas"]) + 1):
        v = P["min"] + i * P["pas"]
        gq.add(mn.Line(o.px(qx(v), Q.y1), o.px(qx(v), Q.y1 + 13), color=ENCRE, stroke_width=4),
               o.texte(court(v, lg), 30).move_to(o.px(qx(v), Q.y1 + 40)))
    gq.add(o.texte(mots(lg, "pente a", "slope a"), 32).move_to(o.px((Q.x0 + Q.x1) / 2, Q.y1 + 86)))
    boule = lambda: mn.Dot(qp(a.get_value()), radius=o.lg_px(17), color=ALERTE, stroke_color=ENCRE, stroke_width=4).set_z_index(6)   # noqa: E731
    xc, yc = (Q.x0 + Q.x1) / 2, y0 + 78

    def compteur():
        t = o.texte(mots(lg, "somme des carrés : ", "sum of squares: ") + court(S(a.get_value()), lg, 0), 38, ENCRE)
        return o.dans_zone(o.carte(t, fond=CLAIR[OR]).move_to(o.px(xc, yc)))

    etat = {}
    noms = ("trait", "residus", "carres", "boule", "compteur")
    fab = dict(zip(noms, (trait, residus, carres, boule, compteur)))

    def e_points():
        return o.Suite([[mn.Create(N.axes), mn.FadeIn(N.grad)], [_tomber(mn, dots)], [mn.FadeIn(moyen, scale=2), mn.FadeIn(nom_m)], 0.3])

    def e_essai():
        etat["trait"], etat["residus"] = trait(), residus()
        return o.Suite([[mn.FadeOut(nom_m), mn.Create(etat["trait"])],
                        [mn.LaggedStart(*[mn.Create(r) for r in etat["residus"]], lag_ratio=0.2)], 0.5])

    def e_carres():
        etat["carres"], etat["compteur"], etat["boule"] = carres(), compteur(), boule()
        return o.Suite([[mn.LaggedStart(*[mn.FadeIn(c, scale=0.3) for c in etat["carres"]], lag_ratio=0.2)], [mn.FadeIn(etat["compteur"], scale=1.2)],
                        [mn.Create(Q.axes()), mn.FadeIn(gq)], [mn.GrowFromCenter(etat["boule"])], 0.4])

    def e_pivot():
        for k in noms:                                                     # les pièces fixes laissent la place aux pièces qui suivent la pente
            o.scene.remove(etat[k], *etat[k])
            etat[k] = mn.always_redraw(fab[k])
            o.scene.add(etat[k])
        autre = 2 * best - d["essai"]

        def courbe():
            k = max(a.get_value(), d["essai"]) if autre > d["essai"] else min(a.get_value(), d["essai"])
            lo, hi = sorted((d["essai"], k))
            lo, hi = min(lo, etat.get("lo", lo)), max(hi, etat.get("hi", hi))
            etat["lo"], etat["hi"] = lo, hi
            pts = [qp(p) for p in [lo] + [p for p in pentes if lo < p < hi] + [hi]]
            return mn.VMobject(color=BLEU, stroke_width=9).set_points_as_corners(pts if len(pts) > 1 else pts * 2).set_z_index(2)

        etat["courbe"] = mn.always_redraw(courbe)
        o.scene.add(etat["courbe"])
        # construites au moment de jouer : deux « a.animate » créés d'avance partageraient la même cible
        vers = lambda v: lambda: [a.animate(rate_func=mn.smooth).set_value(float(v))]   # noqa: E731
        return o.Suite([vers(autre), 0.15, vers(best), 0.25])

    def e_meilleure():
        bas = mn.DashedLine(qp(best), o.px(qx(best), Q.y1), color=ALERTE, stroke_width=7)
        eq = o.carte(o.formule(rf"\hat{{y}}={tex(court(best, lg))}x{signe(b0, lg)}", taille=84), fond=OR)
        eq.move_to(o.px(xc, Q.y0 + 95))
        return o.Suite([[mn.Create(bas)], [mn.FadeIn(eq, scale=1.3)], [mn.Indicate(moyen, color=OR, scale_factor=1.6)], 0.5])

    return [e_points, e_essai, e_carres, e_pivot, e_meilleure]


# ---------------------------------------------------------------- prédire, puis sortir des données
def droite_prediction(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    x, y = d["x"], d["y"]
    a, b = droite(x, y)
    N = Nuage(o, d, x0 + 130, y0 + 110, x0 + (x1 - x0) * 0.62, y1 - 125)
    dots = N.points(x, y)
    trait = N.ligne(a, b, min(x), max(x)).set_z_index(3)
    xc = (N.R.x1 + x1) / 2 + 20
    eq = o.carte(o.formule(rf"\hat{{y}}={tex(court(a, lg))}x{signe(b, lg)}", taille=84), fond=OR).move_to(o.px(xc, y0 + 100))
    sol = N.Y(max(N.ay["min"], 0))
    zero = mn.VGroup() if N.ay["min"] >= 0 else mn.VGroup(mn.Line(o.px(N.R.x0, sol), o.px(N.R.x1, sol), color=GRIS, stroke_width=4))

    def lecture(v, couleur, yc, titre):
        p = a * v + b
        guide = mn.VGroup(mn.DashedLine(o.px(N.X(v), N.R.y1), N.pt(v, p), color=couleur, stroke_width=7),
                          mn.DashedLine(N.pt(v, p), o.px(N.R.x0, N.Y(p)), color=couleur, stroke_width=7))
        rond = mn.Dot(N.pt(v, p), radius=o.lg_px(17), color=couleur, stroke_color=ENCRE, stroke_width=4).set_z_index(6)
        f = o.formule(rf"\hat{{y}}={tex(court(a, lg))}\times {tex(court(v, lg))}{signe(b, lg)}={tex(court(p, lg))}", taille=66)
        g = mn.VGroup(o.texte(titre, 38, couleur), f).arrange(mn.DOWN, buff=o.lg_px(18))
        c = o.carte(g, fond=BLANC)
        c[0].set_stroke(couleur)
        if c.width > o.lg_px(x1 - N.R.x1 - 60):
            c.scale_to_fit_width(o.lg_px(x1 - N.R.x1 - 60))
        return guide, rond, c.move_to(o.px(xc, yc))

    H = y1 - y0

    def e_droite():
        return o.Suite([[mn.Create(N.axes), mn.FadeIn(N.grad), mn.FadeIn(zero)], [_tomber(mn, dots)], [mn.Create(trait)], [mn.FadeIn(eq, scale=1.2)], 0.3])

    def e_predire():
        g, r, c = lecture(d["predire"], BLEU, y0 + H * 0.45, mots(lg, "prédiction", "prediction"))
        return o.Suite([[mn.Create(g[0])], [mn.GrowFromCenter(r)], [mn.Create(g[1])], [mn.FadeIn(c, scale=1.2)], 0.5])

    def e_extrapoler():
        v = d["extrapoler"]
        lo, hi = N.X(min(x)), N.X(max(x))
        bande = mn.Rectangle(width=o.lg_px(hi - lo), height=o.lg_px(N.R.y1 - N.R.y0), stroke_width=0, fill_color=CLAIR[BLEU], fill_opacity=1)
        bande.move_to(o.px((lo + hi) / 2, (N.R.y0 + N.R.y1) / 2)).set_z_index(-2)
        mot = o.texte(mots(lg, "zone des données", "range of the data"), 30, BLEU).move_to(o.px((lo + hi) / 2, N.R.y0 - 14))
        suite = N.ligne(a, b, min(v, min(x)), max(v, max(x)), ALERTE, 7, True).set_z_index(2)
        g, r, c = lecture(v, ALERTE, y0 + H * 0.78, mots(lg, "hors des données !", "outside the data!"))
        return o.Suite([[mn.FadeIn(bande), mn.FadeIn(mot)], [mn.Create(suite)], [mn.GrowFromCenter(r), mn.Create(g)], [mn.FadeIn(c, scale=1.2)], 0.6])

    return [e_droite, e_predire] + ([e_extrapoler] if "extrapoler" in d else [])


LIAISONS = {f.__name__: f for f in (schema_causal, facteur_confusion, moindres_carres, droite_prediction)}
