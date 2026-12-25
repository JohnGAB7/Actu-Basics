"""Animations vectorielles d'analyse (côté Manim) : développements de Taylor, aire et intégrale, changements de
variables, jacobien. Mêmes règles et mêmes outils que animations.py, qui enregistre ces animations à la fin.
Pas d'aplat à demi transparent (il grise la case) : les surfaces utilisent les teintes claires opaques de CLAIR."""
from __future__ import annotations

import math

from animations import CLAIR, TRAIT, court, fmt, mots, tex
from rendu_manim import ALERTE, BLANC, BLEU, ENCRE, GRIS, OR


class Plan2:
    """Repère gradué à deux axes qui se coupent en (0, 0), en unités mathématiques."""

    def __init__(self, o, ax, ay, x0, y0, x1, y1, egal=False):
        self.o, self.ax, self.ay = o, ax, ay
        if egal:                                       # même échelle sur les deux axes, repère centré dans la zone
            k = min((x1 - x0) / (ax["max"] - ax["min"]), (y1 - y0) / (ay["max"] - ay["min"]))
            l, h = k * (ax["max"] - ax["min"]), k * (ay["max"] - ay["min"])
            x0, y0 = x0 + (x1 - x0 - l) / 2, y0 + (y1 - y0 - h) / 2
            x1, y1 = x0 + l, y0 + h
        self.x0, self.y0, self.x1, self.y1 = x0, y0, x1, y1

    def X(self, v):
        return self.x0 + (v - self.ax["min"]) / (self.ax["max"] - self.ax["min"]) * (self.x1 - self.x0)

    def Y(self, v):
        return self.y1 - (v - self.ay["min"]) / (self.ay["max"] - self.ay["min"]) * (self.y1 - self.y0)

    def p(self, x, y):
        return self.o.px(self.X(x), self.Y(y))

    def axes(self, nom_x="", nom_y="", graduer=True):
        o, mn = self.o, self.o.mn
        g = mn.VGroup()
        ox, oy = self.X(min(max(0, self.ax["min"]), self.ax["max"])), self.Y(min(max(0, self.ay["min"]), self.ay["max"]))
        for a, b in (((self.x0, oy), (self.x1 + 30, oy)), ((ox, self.y1), (ox, self.y0 - 30))):
            g.add(mn.Arrow(o.px(*a), o.px(*b), color=ENCRE, stroke_width=TRAIT, buff=0, tip_length=o.lg_px(20)))
        for axe, vertical in ((self.ax, False), (self.ay, True)):
            for k in range(round((axe["max"] - axe["min"]) / axe["pas"]) + 1) if graduer else ():
                v = axe["min"] + k * axe["pas"]
                if abs(v) < 1e-9:
                    continue
                t = o.texte(signe(v, o.lg), 28)
                if vertical:
                    g.add(mn.Line(o.px(ox - 9, self.Y(v)), o.px(ox + 9, self.Y(v)), color=ENCRE, stroke_width=4),
                          t.move_to(o.px(ox - 34, self.Y(v)), aligned_edge=mn.RIGHT))
                else:
                    g.add(mn.Line(o.px(self.X(v), oy - 9), o.px(self.X(v), oy + 9), color=ENCRE, stroke_width=4),
                          t.move_to(o.px(self.X(v), oy + 34)))
        if nom_x:
            g.add(o.formule(nom_x, taille=52, couleur=BLEU).move_to(o.px(self.x1 + 56, oy)))
        if nom_y:
            g.add(o.formule(nom_y, taille=52, couleur=BLEU).move_to(o.px(ox, self.y0 - 58)))
        return g

    def courbe(self, f, a, b, couleur=BLEU, ep=9, n=160):
        """Courbe de f entre a et b, coupée là où elle sort de l'axe vertical."""
        lo, hi = self.ay["min"], self.ay["max"]
        morceaux, cour = [], []
        for i in range(n + 1):
            x = a + (b - a) * i / n
            y = f(x)
            if lo <= y <= hi:
                cour.append(self.p(x, y))
            elif cour:
                morceaux.append(cour)
                cour = []
        morceaux.append(cour)
        long = max(morceaux, key=len)
        return self.o.mn.VMobject(color=couleur, stroke_width=ep).set_points_as_corners(long)

    def aire(self, f, a, b, fond, n=80, bord=0):
        """Surface entre l'axe horizontal et f, de a à b."""
        pts = [self.p(a, 0)] + [self.p(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)] + [self.p(b, 0)]
        return self.o.mn.Polygon(*pts, color=ENCRE, stroke_width=bord, fill_color=fond, fill_opacity=1)


def signe(v, lg, dec=2):
    s = court(abs(v), lg, dec)
    return s if s == "0" or v > 0 else "−" + s


def num(v, lg, dec):
    """Nombre à `dec` décimales, prêt pour mathtext."""
    return ("-" if v < 0 else "") + tex(fmt(abs(v), lg, dec))


class Colonne:
    """Cartes empilées de haut en bas dans une colonne (centre xc, largeur larg, sommet y0, en pixels)."""

    def __init__(self, o, xc, larg, y0, ecart=26):
        self.o, self.xc, self.larg, self.y0, self.ecart, self.cartes = o, xc, larg, y0, ecart, []

    def poser(self, mob, fond=BLANC):
        o, mn = self.o, self.o.mn
        if mob.width > o.lg_px(self.larg - 44):
            mob.scale_to_fit_width(o.lg_px(self.larg - 44))
        c = o.carte(mob, fond=fond, marge=20)
        haut = self.cartes[-1].get_bottom()[1] - o.lg_px(self.ecart) if self.cartes else o.px(0, self.y0)[1]
        c.move_to(o.px(self.xc, 0)).shift(mn.UP * (haut - c.get_top()[1]))
        self.cartes.append(c)
        return c


# ---------------------------------------------------------------- Taylor
FONCTIONS = {"exp": (math.exp, r"e^x", lambda k: 1 / math.factorial(k), r"e^x", None),
             "ln1p": (math.log1p, r"\ln(1+x)", lambda k: 0.0 if k == 0 else (-1) ** (k + 1) / k, r"\ln(1+x)", -0.98)}


def _polynome_tex(coefs, nom):
    """Écriture exacte du polynôme de Taylor : 1+x+x²/2+… (coefficients de la forme ±1/q)."""
    s = ""
    for k, c in enumerate(coefs):
        if abs(c) < 1e-12:
            continue
        q = round(1 / abs(c))
        var = "" if k == 0 else ("x" if k == 1 else f"x^{k}")
        terme = var if q == 1 and var else (r"\dfrac{%s}{%d}" % (var or "1", q) if q > 1 else "1")
        s += ("-" if c < 0 else ("+" if s else "")) + terme
    return s


def taylor_approche(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    f, f_tex, coef, nom, borne = FONCTIONS[d["fonction"]]
    droite = x0 + (x1 - x0) * 0.60
    P = Plan2(o, d["axe_x"], d["axe_y"], x0 + 90, y0 + 90, droite - 60, y1 - 60)
    a, b = d["axe_x"]["min"], d["axe_x"]["max"]
    C = Colonne(o, (droite + 30 + x1) / 2, x1 - droite - 70, y0 + 30, 14)
    vraie = P.courbe(f, max(a, borne) if borne is not None else a, b, ENCRE, 13)
    teintes = [OR, ALERTE, BLEU]
    xv = d["x"]
    etat = {"poly": None}

    def poly(n):
        return lambda x: sum(coef(k) * x ** k for k in range(n + 1))

    def e_courbe():
        zero = mn.Dot(P.p(0, f(0)), radius=o.lg_px(14), color=ENCRE).set_z_index(6)
        return o.Suite([[mn.Create(P.axes("x", "y"))], [mn.Create(vraie.set_z_index(3))],
                        [mn.GrowFromCenter(zero), mn.FadeIn(C.poser(o.formule(rf"f(x)={f_tex}", taille=58)))]])

    def e_ordre(i):
        n, coul = d["ordres"][i], teintes[i]
        c = P.courbe(poly(n), a, b, coul, 10).set_z_index(4)
        mob = o.formule(rf"T_{n}(x)={_polynome_tex([coef(k) for k in range(n + 1)], nom)}", taille=54, couleur=ENCRE)
        carte = C.poser(mob, fond=CLAIR[coul])
        if etat["poly"] is None:
            anims = [mn.Create(c)]
        else:                                          # l'ancien polynôme reste en gris, le nouveau s'en détache
            ancien = etat["poly"]
            anims = [mn.TransformFromCopy(ancien, c), ancien.animate.set_stroke(width=5)]
        etat["poly"] = c
        return o.Suite([[mn.FadeIn(carte, shift=mn.LEFT * 0.3)], anims, 0.6])

    def e_valeurs():
        n = d["ordres"][-1]
        v, t = f(xv), poly(n)(xv)
        lignes = [mn.DashedLine(P.p(xv, 0), P.p(xv, max(min(max(v, t), P.ay["max"]), 0.001)), color=GRIS, stroke_width=6)]
        pts = [mn.Dot(P.p(xv, y), radius=o.lg_px(15), color=c, stroke_color=ENCRE, stroke_width=4).set_z_index(7)
               for y, c in ((v, BLANC), (t, teintes[len(d["ordres"]) - 1])) if P.ay["min"] <= y <= P.ay["max"]]
        dec = d.get("decimales", 3)
        r1 = o.formule(rf"T_{n}({num(xv, lg, d.get('dec_x', 1)) if xv % 1 else int(xv)})"
                       rf"{'=' if abs(round(t, dec) - t) < 1e-9 else chr(92) + 'approx '}{num(t, lg, dec) if t % 1 else int(t)}",
                       taille=54, couleur=ALERTE if d.get("loin") else ENCRE)
        r2 = o.formule(rf"f({num(xv, lg, d.get('dec_x', 1)) if xv % 1 else int(xv)})\approx {num(v, lg, dec)}", taille=54)
        carte = C.poser(mn.VGroup(r1, r2).arrange(mn.DOWN, buff=o.lg_px(20), aligned_edge=mn.LEFT), fond=BLANC if d.get("loin") else OR)
        return o.Suite([[mn.Create(l) for l in lignes], [mn.GrowFromCenter(p) for p in pts], [mn.FadeIn(carte, scale=1.2)], 0.8])

    return [e_courbe] + [lambda i=i: e_ordre(i) for i in range(len(d["ordres"]))] + [e_valeurs]


# ---------------------------------------------------------------- intégrale : rectangles
def aire_rectangles(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    b, ns = d["b"], d["n"]
    droite = x0 + (x1 - x0) * 0.62
    hy = b * b
    P = Plan2(o, {"min": 0, "max": b, "pas": 1}, {"min": 0, "max": hy, "pas": max(1, round(hy / 3))},
              x0 + 110, y0 + 110, droite - 90, y1 - 80)
    C = Colonne(o, (droite + 30 + x1) / 2, x1 - droite - 70, y0 + 50)
    f = lambda x: x * x                                                    # noqa: E731
    courbe = P.courbe(f, 0, b, ENCRE, 12).set_z_index(5)
    etat = {}

    def rects(n):
        h = b / n
        return mn.VGroup(*[mn.Polygon(P.p(i * h, 0), P.p((i + 1) * h, 0), P.p((i + 1) * h, f((i + 1) * h)), P.p(i * h, f((i + 1) * h)),
                                      color=ENCRE, stroke_width=max(1.5, 5 - n / 10), fill_color=CLAIR[BLEU], fill_opacity=1)
                           for i in range(n)]).set_z_index(1)

    def e_axes():
        t = o.formule(r"y=x^2", taille=70).move_to(P.p(b * 0.36, hy * 0.72))
        return o.Suite([[mn.Create(P.axes("x", "y"))], [mn.Create(courbe), mn.FadeIn(t)]])

    def e_n(n):
        s = sum(f((i + 1) * b / n) * b / n for i in range(n))
        r = rects(n)
        carte = C.poser(o.formule(rf"n={n}\ :\ {tex(court(s, lg, 3))}" if lg == "fr" else rf"n={n}:\ {tex(court(s, lg, 3))}", taille=76))
        if "r" not in etat:
            anims = [mn.LaggedStart(*[mn.GrowFromEdge(q, mn.DOWN) for q in r], lag_ratio=0.4)]
        else:
            anims = [mn.FadeOut(etat["r"]), mn.FadeIn(r)]
        etat["r"] = r
        return o.Suite([anims, [mn.FadeIn(carte, shift=mn.LEFT * 0.3)], 0.4])

    def e_exact():
        aire = P.aire(f, 0, b, CLAIR[OR]).set_z_index(2)
        carte = C.poser(o.formule(rf"\int_0^{b}x^2\,dx=\dfrac{{{b}^3}}{{3}}={tex(court(b ** 3 / 3, lg))}", taille=84), fond=OR)
        return o.Suite([[mn.FadeIn(aire), mn.FadeOut(etat["r"])], [mn.FadeIn(carte, scale=1.2)], 0.8])

    return [e_axes] + [lambda n=n: e_n(n) for n in ns] + [e_exact]


# ---------------------------------------------------------------- changement de variable : aires égales
def aire_substitution(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    b, n = float(d["b"]), d["bandes"]
    B = b * b
    f, g = (lambda x: x * math.exp(-x * x)), (lambda u: 0.5 * math.exp(-u))   # noqa: E731
    m = (x0 + x1) / 2
    haut, bas = y0 + 205, y1 - 235
    G = Plan2(o, {"min": 0, "max": b, "pas": 1}, {"min": 0, "max": 0.5, "pas": 0.5}, x0 + 100, haut, m - 110, bas)
    D = Plan2(o, {"min": 0, "max": B, "pas": 1}, {"min": 0, "max": 0.5, "pas": 0.5}, m + 90, haut, x1 - 100, bas)
    xs = [b * i / n for i in range(n + 1)]
    k = n // 2                                                             # bande suivie
    bg = [G.aire(f, xs[i], xs[i + 1], CLAIR[OR] if i == k else CLAIR[BLEU], 14, 4) for i in range(n)]
    bd = [D.aire(g, xs[i] ** 2, xs[i + 1] ** 2, CLAIR[OR] if i == k else CLAIR[BLEU], 14, 4) for i in range(n)]
    cg, cd = G.courbe(f, 0, b, ENCRE, 9).set_z_index(4), D.courbe(g, 0, B, ENCRE, 9).set_z_index(4)
    tg = o.formule(r"x\times e^{-x^2}", taille=80).move_to(o.px((G.x0 + G.x1) / 2, y0 + 84))
    td = o.formule(r"\dfrac{1}{2}\times e^{-u}", taille=80).move_to(o.px((D.x0 + D.x1) / 2, y0 + 84))
    aire = 0.5 * (1 - math.exp(-B))

    def e_x():
        return o.Suite([[mn.Create(G.axes("x")), mn.FadeIn(tg)], [mn.Create(cg)],
                        [mn.LaggedStart(*[mn.FadeIn(q) for q in bg], lag_ratio=0.3)]])

    def e_bande():
        fl = mn.Arrow(o.px(m - 78, (haut + bas) / 2), o.px(m + 58, (haut + bas) / 2), color=ALERTE, stroke_width=10, buff=0)
        t = o.formule(r"u=x^2", taille=64, couleur=ALERTE).next_to(fl, mn.UP, buff=o.lg_px(14))
        return o.Suite([[mn.Create(D.axes("u")), mn.FadeIn(td), mn.GrowArrow(fl), mn.FadeIn(t)], [mn.Create(cd)],
                        [mn.TransformFromCopy(bg[k], bd[k])], 0.6])

    def e_u():
        return o.Suite([[mn.LaggedStart(*[mn.TransformFromCopy(bg[i], bd[i]) for i in range(n) if i != k], lag_ratio=0.35)], 0.4])

    def e_egal():
        c = [o.carte(o.formule(s, taille=62), fond=OR).move_to(o.px((R.x0 + R.x1) / 2, y1 - 88)) for R, s in
             ((G, rf"\int_0^{int(b) if b % 1 == 0 else tex(court(b, lg))}x\times e^{{-x^2}}dx\approx {num(aire, lg, 4)}"),
              (D, rf"\int_0^{int(B) if B % 1 == 0 else tex(court(B, lg))}\frac{{1}}{{2}}\,e^{{-u}}du\approx {num(aire, lg, 4)}"))]
        eg = o.formule("=", taille=110, couleur=ALERTE).move_to(o.px(m - 10, y1 - 88))
        return o.Suite([[mn.FadeIn(c[0], scale=1.2)], [mn.FadeIn(c[1], scale=1.2), mn.FadeIn(eg)], 0.8])

    return [e_x, e_bande, e_u, e_egal]


# ---------------------------------------------------------------- intégrale double : tranches d'un triangle
def domaine_tranches(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    c = d["c"]
    droite = x0 + (x1 - x0) * 0.52
    axe = {"min": 0, "max": c, "pas": 1}
    P = Plan2(o, axe, axe, x0 + 100, y0 + 90, droite - 60, y1 - 70, egal=True)
    C = Colonne(o, (droite + 30 + x1) / 2, x1 - droite - 80, y0 + 40, 30)
    tri = mn.Polygon(P.p(0, 0), P.p(c, 0), P.p(c, c), color=ENCRE, stroke_width=8, fill_color=CLAIR[BLEU], fill_opacity=1)
    t = mn.ValueTracker(0.62 * c)
    w = 0.05 * c

    def bande(sens, couleur=OR):
        def dessin():
            v = min(max(t.get_value(), w), c - w)
            if sens == "x":
                pts = [(v - w, 0), (v + w, 0), (v + w, v + w), (v - w, v - w)]
            else:
                pts = [(v - w, v - w), (c, v - w), (c, v + w), (v + w, v + w)]
            return mn.Polygon(*[P.p(*q) for q in pts], color=ENCRE, stroke_width=5, fill_color=couleur, fill_opacity=1).set_z_index(4)
        return dessin

    etat = {}

    def borne(tex_, x, y, dx=0, dy=0):
        return o.carte(o.formule(tex_, taille=54, couleur=ALERTE), fond=BLANC, marge=8, bord=4).move_to(o.px(P.X(x) + dx, P.Y(y) + dy)).set_z_index(8)

    def e_domaine():
        nom = o.formule("D", taille=90).move_to(P.p(0.72 * c, 0.30 * c)).set_z_index(2)
        etat["nom"] = nom
        return o.Suite([[mn.Create(P.axes("x", "y"))], [mn.Create(tri)],
                        [mn.FadeIn(nom), mn.FadeIn(C.poser(o.formule(rf"D:\ 0\leq y\leq x\leq {c}", taille=78)))]])

    def e_verticale():
        v = t.get_value()
        b0 = bande("x")()
        etat["b"] = b0
        etat["l"] = mn.VGroup(borne("y=0", v, 0, 0, -36), borne("y=x", v, v, -80, -26))
        return o.Suite([[mn.FadeOut(etat["nom"]), mn.GrowFromEdge(b0, mn.DOWN)], [mn.FadeIn(etat["l"][0])], [mn.FadeIn(etat["l"][1])]])

    def e_balaye():
        def vivre():
            o.scene.remove(etat["b"])
            etat["b"] = mn.always_redraw(bande("x"))
            o.scene.add(etat["b"])
            return []
        carte = C.poser(o.formule(rf"\int_0^{c}\left(\int_0^{{x}} f\,dy\right)dx", taille=86), fond=CLAIR[OR])
        return o.Suite([[mn.FadeOut(etat["l"])], vivre, [t.animate(rate_func=mn.linear).set_value(0.0)],
                        [t.animate(rate_func=mn.smooth).set_value(float(c))], [mn.FadeIn(carte, shift=mn.LEFT * 0.3)]])

    def e_horizontale():
        def vivre():
            o.scene.remove(etat["b"])
            t.set_value(0.38 * c)
            etat["b"] = mn.always_redraw(bande("y", ALERTE))
            o.scene.add(etat["b"])
            return []
        v = 0.38 * c
        l = mn.VGroup(borne("x=y", v, v, -84, 0), borne(f"x={c}", c, v, -30, 0))
        carte = C.poser(o.formule(rf"\int_0^{c}\left(\int_y^{{{c}}} f\,dx\right)dy", taille=86), fond=CLAIR[ALERTE])
        return o.Suite([vivre, [mn.FadeIn(l)], 1.0, [mn.FadeIn(carte, shift=mn.LEFT * 0.3)],
                        [mn.FadeOut(l), t.animate(rate_func=mn.linear).set_value(0.0)],
                        [t.animate(rate_func=mn.smooth).set_value(float(c))]])

    return [e_domaine, e_verticale, e_balaye, e_horizontale]


# ---------------------------------------------------------------- jacobien : une grille déformée
def jacobien_grille(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    (a, b), (c, e) = d["matrice"]
    det = a * e - b * c
    droite = x0 + (x1 - x0) * 0.60
    P = Plan2(o, d["axe_x"], d["axe_y"], x0 + 90, y0 + 90, droite - 60, y1 - 50, egal=True)
    C = Colonne(o, (droite + 30 + x1) / 2, x1 - droite - 70, y0 + 50, 34)
    s = mn.ValueTracker(0.0)
    ax, ay = d["axe_x"], d["axe_y"]

    def T(u, v):
        k = s.get_value()
        return P.p(u + k * (a * u + b * v - u), v + k * (c * u + e * v - v))

    def grille():
        g = mn.VGroup()
        for i in range(-3, 4):
            for q in (((i, -3), (i, 3)), ((-3, i), (3, i))):
                g.add(mn.Line(T(*q[0]), T(*q[1]), color="#A9C3DA", stroke_width=4))
        cadre = mn.Rectangle(width=o.lg_px(P.x1 - P.x0 + 24), height=o.lg_px(P.y1 - P.y0 + 24)).move_to(o.px((P.x0 + P.x1) / 2, (P.y0 + P.y1) / 2))
        gx, hx, gy, hy = cadre.get_left()[0], cadre.get_right()[0], cadre.get_bottom()[1], cadre.get_top()[1]
        garde = mn.VGroup()
        for l in g:                                    # chaque droite de la grille est coupée au bord du repère
            (px, py, _), (qx, qy, _) = l.get_start(), l.get_end()
            t0, t1 = 0.0, 1.0
            for p, q, lo, hi in ((px, qx, gx, hx), (py, qy, gy, hy)):
                if abs(q - p) < 1e-9:
                    if not lo <= p <= hi:
                        t1 = -1
                    continue
                r0, r1 = sorted(((lo - p) / (q - p), (hi - p) / (q - p)))
                t0, t1 = max(t0, r0), min(t1, r1)
            if t1 > t0:
                garde.add(mn.Line([px + t0 * (qx - px), py + t0 * (qy - py), 0], [px + t1 * (qx - px), py + t1 * (qy - py), 0],
                                  color="#A9C3DA", stroke_width=4))
        return garde.set_z_index(-2)

    def case():
        return mn.Polygon(T(0, 0), T(1, 0), T(1, 1), T(0, 1), color=ENCRE, stroke_width=8, fill_color=CLAIR[OR], fill_opacity=1).set_z_index(-1)

    etat = {}

    def lin(p, q):
        def terme(k, v):
            return "" if k == 0 else ("+" if k > 0 else "-") + ("" if abs(k) == 1 else tex(court(abs(k), lg))) + v
        return (terme(p, "u") + terme(q, "v")).lstrip("+")

    def e_grille():
        etat["f"] = [grille(), case()]

        def vivre():
            o.scene.remove(*etat["f"])
            etat["v"] = [mn.always_redraw(grille), mn.always_redraw(case)]
            o.scene.add(*etat["v"])
            return []
        return o.Suite([[mn.Create(etat["f"][0]), mn.Create(P.axes())], [mn.FadeIn(etat["f"][1], scale=1.4)],
                        [mn.FadeIn(C.poser(o.texte(mots(lg, "carré unité : aire 1", "unit square: area 1"), 42), fond=CLAIR[OR]))], vivre])

    def e_deforme():
        carte = C.poser(mn.VGroup(o.formule(rf"x={lin(a, b)}", taille=78), o.formule(rf"y={lin(c, e)}", taille=78))
                        .arrange(mn.DOWN, buff=o.lg_px(18), aligned_edge=mn.LEFT))
        return o.Suite([[mn.FadeIn(carte)], [s.animate(rate_func=mn.smooth).set_value(1.0)], [mn.Wait()]])

    def e_aire():
        fl = [mn.Arrow(P.p(0, 0), P.p(*q), color=k, stroke_width=11, buff=0, tip_length=o.lg_px(26)).set_z_index(5)
              for q, k in (((a, c), ALERTE), ((b, e), BLEU))]
        t = o.texte(mots(lg, f"aire {court(abs(det), lg)}", f"area {court(abs(det), lg)}"), 38).move_to(P.p((a + b) / 2, (c + e) / 2)).set_z_index(6)
        return o.Suite([[mn.GrowArrow(fl[0])], [mn.GrowArrow(fl[1])], [mn.FadeIn(t, scale=1.4)]])

    def e_det():
        p = lambda v: rf"({num(v, lg, 0)})" if v < 0 else tex(court(v, lg))  # noqa: E731
        carte = C.poser(mn.VGroup(o.formule(rf"J={p(a)}\times {p(e)}-{p(b)}\times {p(c)}={num(det, lg, 0) if det % 1 == 0 else num(det, lg, 2)}", taille=72),
                                  o.formule(rf"|J|={tex(court(abs(det), lg))}", taille=90)).arrange(mn.DOWN, buff=o.lg_px(26)), fond=OR)
        return o.Suite([[mn.FadeIn(carte, scale=1.2)], 1.0])

    return [e_grille, e_deforme, e_aire, e_det]


# ---------------------------------------------------------------- coordonnées polaires : r dr dθ
def cases_polaires(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    R, nt = d["rayon"], 6                                                  # quart de plan, 6 secteurs
    haut, bas = y0 + 150, y1 - 110
    cote = bas - haut
    gx = x0 + 170                                                          # plan (r, θ), à gauche
    kx, ky = cote / R, cote / nt
    px = x1 - 210 - cote                                                   # plan (x, y), à droite
    ox, oy = px, bas
    u = cote / R

    def pol(r, th):
        return o.px(ox + u * r * math.cos(th), oy - u * r * math.sin(th))

    def rect(i, j, fond, ep=4):
        return mn.Polygon(*[o.px(gx + kx * a, bas - ky * b) for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))],
                          color=ENCRE, stroke_width=ep, fill_color=fond, fill_opacity=1)

    def arc(i, j, fond, ep=4):
        a, b = (math.pi / 2) * j / nt, (math.pi / 2) * (j + 1) / nt
        pts = [pol(i + 1, a + (b - a) * k / 12) for k in range(13)] + ([pol(i, b - (b - a) * k / 12) for k in range(13)] if i else [pol(0, 0)])
        return mn.Polygon(*pts, color=ENCRE, stroke_width=ep, fill_color=fond, fill_opacity=1,
                          joint_type=mn.LineJointType.ROUND)            # sans pointe à l'origine

    j0, i1, i2 = 2, 0, R - 1

    def teinte(i, j):
        return CLAIR[OR] if (i, j) == (i1, j0) else CLAIR[ALERTE] if (i, j) == (i2, j0) else BLANC
    cases = [(i, j) for i in range(R) for j in range(nt)]
    G = {q: rect(*q, BLANC) for q in cases}
    A = {q: arc(*q, BLANC) for q in cases}

    def e_plan():
        t1 = o.formule(r"r", taille=66, couleur=BLEU).move_to(o.px(gx + cote + 34, bas))
        t2 = o.formule(r"\theta", taille=66, couleur=BLEU).move_to(o.px(gx, haut - 40))
        lab = mn.VGroup(*[o.texte(str(k), 30).move_to(o.px(gx + kx * k, bas + 32)) for k in range(R + 1)],
                        o.formule(r"\dfrac{\pi}{2}", taille=52).move_to(o.px(gx - 40, haut + 6)))
        return o.Suite([[mn.LaggedStart(*[mn.FadeIn(G[q]) for q in cases], lag_ratio=0.15)], [mn.FadeIn(t1), mn.FadeIn(t2), mn.FadeIn(lab)]])

    def e_courbe():
        fl = mn.Arrow(o.px(gx + cote + 80, (haut + bas) / 2), o.px(px - 70, (haut + bas) / 2), color=ALERTE, stroke_width=10, buff=0)
        t = mn.VGroup(o.formule(r"x=r\times\cos\theta", taille=62, couleur=ALERTE), o.formule(r"y=r\times\sin\theta", taille=62, couleur=ALERTE)) \
            .arrange(mn.DOWN, buff=o.lg_px(12)).next_to(fl, mn.UP, buff=o.lg_px(20))
        if t.width > fl.width * 1.05:
            t.scale_to_fit_width(fl.width * 1.05).next_to(fl, mn.UP, buff=o.lg_px(20))
        lab = mn.VGroup(*[o.texte(str(k), 30).move_to(o.px(ox + u * k, oy + 32)) for k in range(R + 1)],
                        o.formule("x", taille=60, couleur=BLEU).move_to(o.px(ox + cote + 34, oy)),
                        o.formule("y", taille=60, couleur=BLEU).move_to(o.px(ox, haut - 36)))
        return o.Suite([[mn.GrowArrow(fl), mn.FadeIn(t)], [mn.LaggedStart(*[mn.TransformFromCopy(G[q], A[q]) for q in cases], lag_ratio=0.08)],
                        [mn.FadeIn(lab)]])

    def e_deux():
        t = []
        for q in ((i1, j0), (i2, j0)):
            for H in (G, A):
                t.append(H[q].animate.set_fill(teinte(*q)).set_stroke(width=8).set_z_index(3))
        return o.Suite([t[:2], t[2:], 0.5])

    def e_cotes():
        a, b = (math.pi / 2) * j0 / nt, (math.pi / 2) * (j0 + 1) / nt
        seg = mn.Line(pol(i2, a), pol(i2 + 1, a), color=BLEU, stroke_width=14).set_z_index(6)
        ar = mn.VMobject(color=ALERTE, stroke_width=14).set_points_as_corners([pol(i2 + 1, a + (b - a) * k / 16) for k in range(17)]).set_z_index(6)
        t1 = o.formule(r"dr", taille=60, couleur=BLEU).move_to(pol(i2 + 0.72, a - 0.13)).set_z_index(7)
        t2 = o.formule(r"r\times d\theta", taille=64, couleur=ALERTE).move_to(pol(i2 + 1.6, (a + b) / 2)).set_z_index(7)
        carte = o.carte(o.formule(r"dx\,dy=r\times dr\,d\theta", taille=72), fond=OR).move_to(o.px((gx + cote + px) / 2 - 95, y0 + 76)).set_z_index(9)
        fond1 = mn.Rectangle(width=t1.width + o.lg_px(8), height=t1.height + o.lg_px(6), stroke_width=0, fill_color=BLANC, fill_opacity=1).move_to(t1).set_z_index(6)
        return o.Suite([[mn.Create(seg), mn.FadeIn(fond1), mn.FadeIn(t1)], [mn.Create(ar), mn.FadeIn(t2)], [mn.FadeIn(carte, scale=1.2)], 0.6])

    return [e_plan, e_courbe, e_deux, e_cotes]


# ---------------------------------------------------------------- la cloche et racine de 2π
def cloche_aire(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    droite = x0 + (x1 - x0) * 0.64
    P = Plan2(o, {"min": -4, "max": 4, "pas": 1}, {"min": 0, "max": 1, "pas": 0.5}, x0 + 60, y0 + 110, droite - 70, y1 - 80)
    C = Colonne(o, (droite + 30 + x1) / 2, x1 - droite - 70, y0 + 60, 34)
    f = lambda x: math.exp(-x * x / 2)                                     # noqa: E731
    t, k = mn.ValueTracker(0.02), mn.ValueTracker(1.0)
    rac = math.sqrt(2 * math.pi)
    etat = {}

    def courbe():
        return P.courbe(lambda x: f(x) * k.get_value(), -4, 4, ENCRE, 11).set_z_index(4)

    def aire():
        L = t.get_value()
        return P.aire(lambda x: f(x) * k.get_value(), -L, L, CLAIR[OR], 90).set_z_index(1)

    def valeur():
        L = t.get_value()
        return rac * math.erf(L / math.sqrt(2)) * k.get_value()

    def compteur():
        s = fmt(valeur(), lg, 3)
        return o.carte(o.texte(mots(lg, f"aire : {s}", f"area: {s}"), 52), fond=CLAIR[OR]).move_to(etat["place"])

    def e_courbe():
        etat["c"] = courbe()
        nom = C.poser(o.formule(r"y=e^{-x^2/2}", taille=84))
        etat["axes"] = P.axes("x", "y")
        return o.Suite([[mn.Create(etat["axes"])], [mn.Create(etat["c"]), mn.FadeIn(nom)], 0.3])

    def e_aire():
        place = C.poser(o.texte(mots(lg, "aire : 0,000", "area: 0.000"), 52))
        etat["place"] = place.get_center()

        def vivre():
            etat["v"] = [mn.always_redraw(aire), mn.always_redraw(compteur)]
            o.scene.add(*etat["v"])
            return []
        return o.Suite([vivre, [t.animate(rate_func=mn.smooth).set_value(4.0)] , 0.3])

    def e_exact():
        carte = C.poser(o.formule(r"\sqrt{2\pi}\approx " + num(rac, lg, 4), taille=78), fond=OR)
        return o.Suite([[mn.FadeIn(carte, scale=1.2)], 0.8])

    def e_divise():
        def vivre():
            o.scene.remove(etat["c"])
            o.scene.add(mn.always_redraw(courbe))
            return []
        carte = C.poser(o.formule(r"\varphi(x)=\dfrac{1}{\sqrt{2\pi}}\times e^{-x^2/2}", taille=80), fond=OR)
        return o.Suite([vivre, [k.animate(rate_func=mn.smooth).set_value(1 / rac)], [mn.FadeIn(carte, scale=1.2)], 0.6])

    return [e_courbe, e_aire, e_exact, e_divise]


ANALYSE = {f.__name__: f for f in (taylor_approche, aire_rectangles, aire_substitution, domaine_tranches, jacobien_grille,
                                   cases_polaires, cloche_aire)}
