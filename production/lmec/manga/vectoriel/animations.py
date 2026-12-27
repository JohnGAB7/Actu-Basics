"""Animations vectorielles (côté Manim). Chaque animation reçoit les outils (o) et les données de la fiche, déjà
traduites, et renvoie la liste de ses étapes : chaque étape est une fonction appelée au moment de la jouer, qui
renvoie une liste d'animations simultanées ou une o.Suite de temps successifs. Les nombres affichés sont calculés
ici à partir des données ; le contrôle des données est fait côté moteur (catalogue.py).

Règles de style (DEC-059, DEC-061, DEC-062) : trait d'encre épais, palette de la charte, police BD pour les mots,
mathtext pour les formules ; on n'anime que ce qui sert la compréhension."""
from __future__ import annotations

import math
from decimal import Decimal
from fractions import Fraction

from rendu_manim import ALERTE, BLANC, BLEU, CASE, ENCRE, GRIS, OR

TRAIT = 6


def fmt(v: float, lg: str, dec: int = 0) -> str:
    s = f"{v:,.{dec}f}"
    if lg == "fr":
        s = s.replace(",", " ").replace(".", ",")
    return s


def pas_joli(etendue: float, n: int = 5) -> float:
    brut = etendue / n
    e = 10 ** math.floor(math.log10(brut))
    for m in (1, 2, 2.5, 5, 10):
        if m * e >= brut:
            return m * e
    return 10 * e


def mots(lg: str, fr: str, en: str) -> str:
    return fr if lg == "fr" else en


# ---------------------------------------------------------------- repère commun (axes en pixels)
class Repere:
    def __init__(self, o, x0, y0, x1, y1):
        self.o, self.x0, self.y0, self.x1, self.y1 = o, x0, y0, x1, y1

    def y(self, v, lo, hi):
        return self.y1 - (v - lo) / (hi - lo) * (self.y1 - self.y0)

    def axes(self, droite: bool = False):
        mn, o = self.o.mn, self.o
        g = mn.VGroup(mn.Line(o.px(self.x0, self.y1), o.px(self.x1 + 30, self.y1), color=ENCRE, stroke_width=TRAIT),
                      mn.Line(o.px(self.x0, self.y1), o.px(self.x0, self.y0 - 30), color=ENCRE, stroke_width=TRAIT))
        if droite:
            g.add(mn.Line(o.px(self.x1, self.y1), o.px(self.x1, self.y0 - 30), color=ENCRE, stroke_width=TRAIT))
        return g

    def graduation(self, lo, hi, pas, lg, cote="gauche", couleur=ENCRE, dec=0, taille=30):
        mn, o = self.o.mn, self.o
        g = mn.VGroup()
        n = round((hi - lo) / pas)
        x = self.x0 if cote == "gauche" else self.x1
        sens = -1 if cote == "gauche" else 1
        for k in range(n + 1):
            v = lo + k * pas
            yy = self.y(v, lo, hi)
            g.add(mn.Line(o.px(x, yy), o.px(x + sens * 14, yy), color=ENCRE, stroke_width=4))
            t = o.texte(fmt(v, lg, dec), taille, couleur)
            t.move_to(o.px(x + sens * 24, yy)).shift(sens * mn.RIGHT * t.width / 2)
            g.add(t)
        return g


def _zigzag(o, x, y):
    mn = o.mn
    pts = [o.px(x, y), o.px(x - 12, y - 8), o.px(x + 12, y - 20), o.px(x - 12, y - 32), o.px(x, y - 40)]
    return mn.VMobject(color=ALERTE, stroke_width=TRAIT).set_points_as_corners(pts)


# ---------------------------------------------------------------- axe tronqué → axe à zéro
def axe_tronque(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    R = Repere(o, x0 + 190, y0 + 200, x1 - 110, y1 - 120)
    vals, labs = d["valeurs"], d["abscisses"]
    T, Z = d["tronque"], d.get("vers_zero")
    s = mn.ValueTracker(0.0)
    lo = lambda: T["min"] * (1 - s.get_value())                                   # noqa: E731
    hi = lambda: T["max"] + ((Z["max"] if Z else T["max"]) - T["max"]) * s.get_value()   # noqa: E731
    n = len(vals)
    larg = (R.x1 - R.x0) / n
    W = larg * 0.56

    def barre(i):
        h = max(0.0, R.y1 - R.y(vals[i], lo(), hi()))
        cx = R.x0 + larg * (i + 0.5)
        r = mn.Rectangle(width=o.lg_px(W), height=max(o.lg_px(h), 1e-3), color=ENCRE, stroke_width=TRAIT,
                         fill_color=BLEU, fill_opacity=1)
        r.move_to(o.px(cx, R.y1 - h / 2))
        return r

    def etiquette(i):
        h = max(0.0, R.y1 - R.y(vals[i], lo(), hi()))
        return o.texte(fmt(vals[i], lg), 38).move_to(o.px(R.x0 + larg * (i + 0.5), R.y1 - h - 34))

    def graduation():
        a, b = lo(), hi()
        if s.get_value() < 1e-6:
            p = T["pas"]
        elif Z and s.get_value() > 1 - 1e-6:
            p = Z["pas"]
        else:
            p = pas_joli(b - a)
        debut = math.ceil(a / p - 1e-9) * p
        g = mn.VGroup()
        v = debut
        while v <= b + 1e-9:
            yy = R.y(v, a, b)
            g.add(mn.Line(o.px(R.x0, yy), o.px(R.x0 - 14, yy), color=ENCRE, stroke_width=4))
            t = o.texte(fmt(v, lg), 30)
            g.add(t.move_to(o.px(R.x0 - 26, yy)).shift(mn.LEFT * t.width / 2))
            v += p
        return g

    axes = R.axes()
    unite = o.texte(d.get("unite", ""), 28).move_to(o.px(R.x0, R.y0 - 70))
    xlab = mn.VGroup(*[o.texte(str(labs[i]), 34).move_to(o.px(R.x0 + larg * (i + 0.5), R.y1 + 40)) for i in range(n)])
    etat = {}

    def e_axes():
        etat["grad"] = mn.always_redraw(graduation)
        etat["zz"] = _zigzag(o, R.x0, R.y1 - 6)
        return [mn.Create(axes), mn.FadeIn(etat["grad"]), mn.FadeIn(unite), mn.FadeIn(xlab), mn.Create(etat["zz"])]

    def e_barres():
        etat["barres"] = [mn.always_redraw(lambda i=i: barre(i)) for i in range(n)]
        etat["etiq"] = [mn.always_redraw(lambda i=i: etiquette(i)) for i in range(n)]
        return o.Suite([[mn.GrowFromEdge(barre(i), mn.DOWN)] for i in range(n)] +
                       [[mn.FadeIn(mn.VGroup(*etat["barres"])), mn.FadeIn(mn.VGroup(*etat["etiq"]))]])

    def e_rapport():
        hs = [v - T["min"] for v in vals]
        k = hs[-1] / hs[0] if hs[0] else 0
        cercle = mn.Circle(radius=o.lg_px(34), color=ALERTE, stroke_width=TRAIT).move_to(o.px(R.x0 - 50, R.y1))
        acc = []
        for i in (0, n - 1):
            cx = R.x0 + larg * (i + 0.5) + W / 2 + 34
            top = R.y(vals[i], T["min"], T["max"])
            fl = mn.DoubleArrow(o.px(cx, R.y1), o.px(cx, top), color=OR, stroke_width=TRAIT, buff=0,
                                tip_length=o.lg_px(22))
            acc += [fl, o.texte(fmt(hs[i], lg), 34, ALERTE).next_to(fl, mn.RIGHT, buff=o.lg_px(8))]
        fois = o.carte(o.texte(mots(lg, f"à l'œil : {fmt(k, lg, 1 if k % 1 else 0)} fois plus haute",
                                    f"to the eye: {fmt(k, lg, 1 if k % 1 else 0)} times taller"), 40, ALERTE), fond=BLANC)
        fois.move_to(o.px((R.x0 + R.x1) / 2 + 60, y0 + 70))
        etat["rapport"] = mn.VGroup(cercle, *acc, fois)
        return o.Suite([[mn.Create(cercle)], [mn.GrowFromCenter(a) for a in acc[::2]] + [mn.FadeIn(t) for t in acc[1::2]],
                        [mn.FadeIn(fois, scale=1.3)]])

    def e_zero():
        return o.Suite([[mn.FadeOut(etat["rapport"]), mn.FadeOut(etat["zz"])],
                        [s.animate(rate_func=mn.smooth).set_value(1.0)], 0.3])

    def e_vrai():
        top = [R.y(v, 0, Z["max"]) for v in vals]
        evo = (vals[-1] - vals[0]) / vals[0] * 100
        xa = R.x0 + larg * 0.5 + W / 2
        xb = R.x0 + larg * (n - 0.5) + W / 2 + 40
        ligne = mn.DashedLine(o.px(xa, top[0]), o.px(xb, top[0]), color=OR, stroke_width=5)
        fl = mn.DoubleArrow(o.px(xb, top[0]), o.px(xb, top[-1]), color=ALERTE, stroke_width=TRAIT, buff=0,
                            tip_length=o.lg_px(16))
        carte = o.carte(o.texte(mots(lg, f"en réalité : + {fmt(evo, lg, 1)} %", f"in reality: + {fmt(evo, lg, 1)}%"),
                                40, ENCRE), fond=OR)
        carte.move_to(o.px((R.x0 + R.x1) / 2 + 60, y0 + 70))
        return o.Suite([[mn.Create(ligne)], [mn.GrowFromCenter(fl)], [mn.FadeIn(carte, scale=1.3)]])

    etapes = [e_axes, e_barres, e_rapport]
    if Z:
        etapes += [e_zero, e_vrai]
    return etapes


# ---------------------------------------------------------------- double échelle → indice base 100
def double_echelle(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    R = Repere(o, x0 + 200, y0 + 110, x1 - 200, y1 - 120)
    G, D, I = d["gauche"], d["droite"], d.get("indice")
    labs = d["abscisses"]
    n = len(labs)
    xs = [R.x0 + (R.x1 - R.x0) * (i + 0.5) / n for i in range(n)]
    cg, cd = BLEU, ALERTE

    def courbe(vals, lo, hi, couleur):
        pts = [o.px(xs[i], R.y(vals[i], lo, hi)) for i in range(n)]
        ligne = mn.VMobject(color=couleur, stroke_width=TRAIT + 2).set_points_as_corners(pts)
        points = mn.VGroup(*[mn.Dot(p, radius=o.lg_px(11), color=couleur) for p in pts])
        return mn.VGroup(ligne, points)

    axes = R.axes(droite=True)
    xlab = mn.VGroup(*[o.texte(str(labs[i]), 30).move_to(o.px(xs[i], R.y1 + 38)) for i in range(n)])
    gg = R.graduation(G["min"], G["max"], G["pas"], lg, "gauche", cg)
    gd = R.graduation(D["min"], D["max"], D["pas"], lg, "droite", cd)
    lg_nom = o.texte(G.get("nom", ""), 28, cg).move_to(o.px(R.x0 + 10, R.y0 - 58)).align_to(o.px(R.x0 - 60, 0), mn.LEFT)
    ld_nom = o.texte(D.get("nom", ""), 28, cd).move_to(o.px(R.x1, R.y0 - 58)).align_to(o.px(R.x1 + 60, 0), mn.RIGHT)
    cG = courbe(G["valeurs"], G["min"], G["max"], cg)
    cD = courbe(D["valeurs"], D["min"], D["max"], cd)
    etat = {}

    def e_gauche():
        return o.Suite([[mn.Create(axes[:2]), mn.FadeIn(xlab)], [mn.FadeIn(gg), mn.FadeIn(lg_nom)],
                        [mn.Create(cG[0]), mn.LaggedStart(*[mn.GrowFromCenter(p) for p in cG[1]], lag_ratio=0.2)]])

    def e_droite():
        return o.Suite([[mn.Create(axes[2]), mn.FadeIn(gd), mn.FadeIn(ld_nom)],
                        [mn.Create(cD[0]), mn.LaggedStart(*[mn.GrowFromCenter(p) for p in cD[1]], lag_ratio=0.2)]])

    def e_croise():
        pg = [(xs[i], R.y(G["valeurs"][i], G["min"], G["max"])) for i in range(n)]
        pd = [(xs[i], R.y(D["valeurs"][i], D["min"], D["max"])) for i in range(n)]
        croix = None
        for i in range(n - 1):
            a0, a1 = pg[i][1] - pd[i][1], pg[i + 1][1] - pd[i + 1][1]
            if a0 == 0 or a0 * a1 < 0:
                f = a0 / (a0 - a1) if a0 != a1 else 0
                croix = (pg[i][0] + f * (pg[i + 1][0] - pg[i][0]), pg[i][1] + f * (pg[i + 1][1] - pg[i][1]))
                break
        anims = []
        if croix:
            c = mn.Circle(radius=o.lg_px(42), color=OR, stroke_width=TRAIT + 2).move_to(o.px(*croix))
            etat["croix"] = c
            anims = [[mn.Create(c)], [mn.Indicate(c, color=OR, scale_factor=1.25)]]
        return o.Suite(anims + [[mn.Indicate(cG[0], color=cg, scale_factor=1.03)]])

    def e_indice():
        lo, hi, p = I["min"], I["max"], I["pas"]
        ig = [100 * v / G["valeurs"][0] for v in G["valeurs"]]
        idd = [100 * v / D["valeurs"][0] for v in D["valeurs"]]
        nG, nD = courbe(ig, lo, hi, cg), courbe(idd, lo, hi, cd)
        nD[0].set_stroke(width=TRAIT - 1)
        nD[0] = mn.DashedVMobject(nD[0], num_dashes=28).set_color(cd)
        gi = R.graduation(lo, hi, p, lg, "gauche", ENCRE)
        titre = o.carte(mn.VGroup(o.texte(mots(lg, "une seule échelle :", "one scale only:"), 34),
                                  o.texte(mots(lg, "base 100 en ", "base 100 in ") + str(labs[0]), 34))
                        .arrange(mn.DOWN, buff=o.lg_px(10)), fond=BLANC)
        titre.move_to(o.px(R.x0 + 40, R.y0 + 40)).align_to(o.px(R.x0 + 40, 0), mn.LEFT)
        sortants = [mn.FadeOut(gd), mn.FadeOut(axes[2]), mn.FadeOut(gg), mn.FadeOut(lg_nom), mn.FadeOut(ld_nom)]
        if "croix" in etat:
            sortants.append(mn.FadeOut(etat["croix"]))
        return o.Suite([sortants, [mn.FadeIn(gi), mn.FadeIn(titre)],
                        [mn.Transform(cG, nG), mn.Transform(cD, nD)], 0.4])

    def e_conclusion():
        eg = (G["valeurs"][-1] / G["valeurs"][0] - 1) * 100
        ed = (D["valeurs"][-1] / D["valeurs"][0] - 1) * 100
        cg_, cd_ = G.get("court", G.get("nom", "")), D.get("court", D.get("nom", ""))
        sep = " : " if lg == "fr" else ": "
        pc = " %" if lg == "fr" else "%"
        t = o.carte(mn.VGroup(o.texte(f"{cg_}{sep}+ {fmt(eg, lg)}{pc}", 40, cg),
                              o.texte(f"{cd_}{sep}+ {fmt(ed, lg)}{pc}", 40, cd)).arrange(mn.DOWN, buff=o.lg_px(14)),
                    fond=BLANC)
        t.move_to(o.px(R.x1 - 20, R.y1 - 110)).align_to(o.px(R.x1 - 10, 0), mn.RIGHT)
        return [mn.FadeIn(t, scale=1.3)]

    etapes = [e_gauche, e_droite, e_croise]
    if I:
        etapes += [e_indice, e_conclusion]
    return etapes


# ---------------------------------------------------------------- surface trompeuse
def surface(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    v1, v2 = d["valeurs"]
    k = round(v2 / v1)
    unite = d.get("unite", "")
    a = min(150, (y1 - y0 - 220) / k)
    base = y1 - 110
    xa, xb, xc = x0 + 60 + a / 2, x0 + 60 + a + 70 + k * a / 2, x1 - 70 - a * math.sqrt(k) / 2

    def carre(cote, cx, couleur):
        return mn.Square(side_length=o.lg_px(cote), color=ENCRE, stroke_width=TRAIT, fill_color=couleur,
                         fill_opacity=1).move_to(o.px(cx, base - cote / 2))

    def legende(cx, s1, s2, couleur=ENCRE):
        return mn.VGroup(o.texte(s1, 32, couleur), o.texte(s2, 28, couleur)).arrange(mn.DOWN, buff=o.lg_px(8)) \
            .move_to(o.px(cx, base + 55))

    petit = carre(a, xa, BLEU)
    l1 = legende(xa, str(d["etiquettes"][0]), f"{fmt(v1, lg)} {unite}")
    grand = mn.Square(side_length=o.lg_px(k * a), color=ENCRE, stroke_width=TRAIT).move_to(o.px(xb, base - k * a / 2))
    tuiles = mn.VGroup(*[mn.Square(side_length=o.lg_px(a), color=ENCRE, stroke_width=3, fill_color=BLEU, fill_opacity=1)
                         .move_to(o.px(xb - k * a / 2 + a * (j + 0.5), base - a * (i + 0.5)))
                         for i in range(k) for j in range(k)])
    l2 = legende(xb, str(d["etiquettes"][1]), f"{fmt(v2, lg)} {unite}")
    faux = o.carte(o.formule(rf"\mathrm{{c\^ot\'e}}\times {k}\ \Rightarrow\ \mathrm{{aire}}\times {k * k}" if lg == "fr"
                             else rf"\mathrm{{side}}\times {k}\ \Rightarrow\ \mathrm{{area}}\times {k * k}", 58, ALERTE))
    o.dans_zone(faux.move_to(o.px(xb, y0 + 70)))
    juste = carre(a * math.sqrt(k), xc, OR)
    l3 = legende(xc, str(d["etiquettes"][1]), f"{fmt(v2, lg)} {unite}")
    vrai = o.carte(o.formule(rf"\mathrm{{c\^ot\'e}}\times\sqrt{{{k}}}\approx {fmt(math.sqrt(k), lg, 2)}\ \Rightarrow\ \mathrm{{aire}}\times {k}"
                             if lg == "fr" else
                             rf"\mathrm{{side}}\times\sqrt{{{k}}}\approx {fmt(math.sqrt(k), lg, 2)}\ \Rightarrow\ \mathrm{{area}}\times {k}",
                             58, ENCRE), fond=OR)
    o.dans_zone(vrai.move_to(o.px(xc, y0 + 70)))
    barre = mn.VGroup(mn.Line(grand.get_corner(mn.UL), grand.get_corner(mn.DR), color=ALERTE, stroke_width=TRAIT + 2),
                      mn.Line(grand.get_corner(mn.UR), grand.get_corner(mn.DL), color=ALERTE, stroke_width=TRAIT + 2))

    def e1():
        return o.Suite([[mn.GrowFromEdge(petit, mn.DOWN)], [mn.FadeIn(l1)]])

    def e2():
        return o.Suite([[mn.Create(grand), mn.FadeIn(l2)],
                        [mn.LaggedStart(*[mn.TransformFromCopy(petit, t) for t in tuiles], lag_ratio=0.35)],
                        [mn.FadeIn(faux, scale=1.2)]])

    def e3():
        return o.Suite([[mn.FadeOut(faux), mn.Create(barre)],
                        [mn.TransformFromCopy(petit, juste), mn.FadeIn(l3)], [mn.FadeIn(vrai, scale=1.2)]])

    return [e1, e2, e3]


# ---------------------------------------------------------------- puissances de 10 : la virgule qui saute
def puissances_10(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    sep = "," if lg == "fr" else "."
    nombres = [str(x) for x in d["nombres"]]
    lignes_y = [y0 + 150, y0 + 400] if len(nombres) == 2 else [y0 + 230]
    resultats = []

    def decomposer(s):
        ent, _, frac = s.partition(".")
        chiffres = ent + frac
        pos = len(ent)                                   # la virgule est après chiffres[pos - 1]
        premier = next(i for i, c in enumerate(chiffres) if c != "0")
        cible = premier + 1
        e = pos - cible
        mant = Decimal(s) / (Decimal(10) ** e)
        m = format(mant.normalize(), "f")
        if "." in m:
            m = m.rstrip("0").rstrip(".")
        return chiffres, pos, cible, e, m.replace(".", sep)

    def etape(j):
        s = nombres[j]
        chiffres, pos, cible, e, m = decomposer(s)
        y = lignes_y[j]
        pasx = min(78, (x1 - x0 - 520) / max(1, len(chiffres)))
        gx = x0 + 70
        cases = mn.VGroup(*[o.texte(c, 70).move_to(o.px(gx + pasx * (i + 0.5), y)) for i, c in enumerate(chiffres)])
        virg = o.texte(sep, 80, ALERTE)

        def place(p):
            return o.px(gx + pasx * p, y + 22)
        virg.move_to(place(pos))
        compteur_tex = lambda k: rf"\times 10^{{{k}}}"            # noqa: E731
        cpt = o.formule(compteur_tex(0), 64, ALERTE).move_to(o.px(x1 - 200, y))

        def saut(k_suiv, p_dest):
            nouveau = o.formule(compteur_tex(k_suiv), 64, ALERTE).move_to(o.px(x1 - 200, y))
            arc = mn.ArcBetweenPoints(virg.get_center(), place(p_dest), angle=-mn.PI / 2 if p_dest < pos else mn.PI / 2)
            return [mn.MoveAlongPath(virg, arc), mn.Transform(cpt, nouveau)]

        temps = [[mn.FadeIn(cases, lag_ratio=0.05)], [mn.FadeIn(virg), mn.FadeIn(cpt)]]
        sens = -1 if e > 0 else 1
        p = pos
        for k in range(1, abs(e) + 1):
            p += sens
            temps.append(lambda kk=k * (1 if e > 0 else -1), pp=p: saut(kk, pp))
        inutiles = [c for i, c in enumerate(cases) if (i < cible - 1 and chiffres[i] == "0") or
                    (i >= cible and set(chiffres[i:]) <= {"0"})]
        res = o.carte(o.formule(rf"{m.replace(',', '{,}')}\times 10^{{{e}}}", 70), fond=OR)
        res.move_to(o.px(x1 - 230, y + 120))
        resultats.append(res)
        temps.append([*(c.animate.set_color(GRIS).set_opacity(0.45) for c in inutiles)] or [mn.Wait()])
        temps.append([mn.FadeIn(res, scale=1.3)])
        return o.Suite(temps)

    def recap():
        return [mn.Indicate(r, color=OR, scale_factor=1.08) for r in resultats]

    return [lambda j=j: etape(j) for j in range(len(nombres))] + [recap]


# ---------------------------------------------------------------- somme Σ et moyenne
def somme(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    v = d["valeurs"]
    n = len(v)
    nom = d.get("nom", "x")
    T = d.get("taille", 100)
    gauche = x0 + 70
    l1 = mn.VGroup(o.formule(rf"\sum_{{i=1}}^{{{n}}}{nom}_i", taille=T), o.formule("=", taille=T))
    termes = []
    for i in range(n):
        if i:
            termes.append(o.formule("+", taille=T))
        termes.append(o.formule(rf"{nom}_{i + 1}", taille=T))
    l1.add(*termes)
    l1.arrange(mn.RIGHT, buff=o.lg_px(18)).move_to(o.px(0, y0 + 120)).align_to(o.px(gauche, 0), mn.LEFT)
    vals = [o.formule(str(x), couleur=BLEU, taille=T) for x in v]
    l2 = mn.VGroup(o.formule("=", taille=T))
    for i, t in enumerate(vals):
        if i:
            l2.add(o.formule("+", taille=T))
        l2.add(t)
    tot = sum(v)
    l2.add(o.formule("=", taille=T), o.formule(str(tot), taille=T))
    l2.arrange(mn.RIGHT, buff=o.lg_px(18)).move_to(o.px(0, y0 + 300)).align_to(l1[1], mn.LEFT)
    moy = tot / n
    sm = fmt(moy, lg, 0 if moy == int(moy) else 2)
    l3a = o.formule(rf"\bar {nom}=\dfrac{{1}}{{{n}}}\sum_{{i=1}}^{{{n}}}{nom}_i", taille=T)
    l3b = o.formule(rf"=\dfrac{{{tot}}}{{{n}}}={sm.replace(',', '{,}')}", taille=T)
    l3 = mn.VGroup(l3a, l3b).arrange(mn.RIGHT, buff=o.lg_px(24)).move_to(o.px(0, y0 + 480)).align_to(o.px(gauche, 0), mn.LEFT)
    res = o.carte(o.formule(d.get("resultat", rf"\bar {nom}={sm.replace(',', '{,}')}"), 84), fond=OR)
    res.move_to(o.px((x0 + x1) / 2, y1 - 80))
    total_carte = mn.SurroundingRectangle(l2[-1], color=OR, stroke_width=TRAIT, buff=o.lg_px(10))

    def e1():
        return o.Suite([[mn.Write(l1[0])], [mn.FadeIn(l1[1])],
                        [mn.LaggedStart(*[mn.TransformFromCopy(l1[0], t) for t in l1[2:]], lag_ratio=0.25)]])

    def e2():
        xs = [t for t in l1[2:] if t not in [l1[2 + 2 * i + 1] for i in range(n - 1)]][::1]
        xs = [l1[2 + 2 * i] for i in range(n)]
        return o.Suite([[mn.FadeIn(l2[0])],
                        [mn.LaggedStart(*[mn.TransformFromCopy(xs[i], vals[i]) for i in range(n)], lag_ratio=0.3),
                         mn.FadeIn(mn.VGroup(*[l2[2 * i] for i in range(1, n)]))],
                        [mn.FadeIn(l2[-2]), mn.Write(l2[-1])], [mn.Create(total_carte)]])

    def e3():
        return o.Suite([[mn.Write(l3a)], [mn.TransformFromCopy(l2[-1], l3b)]])

    def e4():
        return [mn.FadeIn(res, scale=1.3)]

    return [e1, e2, e3, e4]


# ---------------------------------------------------------------- écarts à la moyenne : la preuve en image
def ecarts_moyenne(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    v = d["valeurs"]
    n = len(v)
    m = sum(v) / n
    nom = d.get("nom", "x")
    lo = min(v) - (max(v) - min(v)) * 0.25
    hi = max(v) + (max(v) - min(v)) * 0.25
    R = Repere(o, x0 + 170, y0 + 120, x0 + (x1 - x0) * 0.62, y1 - 110)
    xs = [R.x0 + (R.x1 - R.x0) * (i + 0.5) / n for i in range(n)]
    Y = lambda val: R.y(val, lo, hi)                                    # noqa: E731
    pts = mn.VGroup(*[mn.Dot(o.px(xs[i], Y(v[i])), radius=o.lg_px(13), color=ENCRE) for i in range(n)])
    vlab = mn.VGroup(*[o.texte(fmt(v[i], lg), 36).move_to(o.px(xs[i], Y(v[i]) - 34 if v[i] >= m else Y(v[i]) + 34))
                       for i in range(n)])
    moy = mn.DashedLine(o.px(R.x0 - 20, Y(m)), o.px(R.x1 + 20, Y(m)), color=OR, stroke_width=TRAIT)
    mlab = o.formule(rf"\bar {nom}={fmt(m, lg, 0 if m == int(m) else 2).replace(',', '{,}')}", couleur=ENCRE, taille=56) \
        .next_to(moy, mn.LEFT, buff=o.lg_px(8))
    segs, segl = [], []
    for i in range(n):
        e = v[i] - m
        if abs(e) < 1e-9:
            continue
        c = BLEU if e > 0 else ALERTE
        s = mn.Line(o.px(xs[i], Y(m)), o.px(xs[i], Y(v[i])), color=c, stroke_width=TRAIT + 6)
        segs.append((s, e))
        lab = ("+" if e > 0 else "−") + fmt(abs(e), lg, 0 if e == int(e) else 2)
        segl.append(o.texte(lab, 38, c).next_to(s, mn.RIGHT, buff=o.lg_px(10)))
    # colonnes empilées : au-dessus contre au-dessous, à droite
    cx_p, cx_n = x0 + (x1 - x0) * 0.73, x0 + (x1 - x0) * 0.90
    unite = (R.y1 - R.y0) / (hi - lo)
    base = (R.y0 + R.y1) / 2 + unite * sum(e for _, e in segs if e > 0) / 2
    cibles = []
    hp = hn = 0.0
    for s, e in segs:
        if e > 0:
            a, b = base - hp * unite, base - (hp + e) * unite
            hp += e
            cx = cx_p
        else:
            a, b = base - hn * unite, base - (hn - e) * unite
            hn -= e
            cx = cx_n
        cibles.append(mn.Line(o.px(cx, a), o.px(cx, b), color=s.get_color(), stroke_width=TRAIT + 14))
    tp = o.texte(mots(lg, "au-dessus", "above"), 28, BLEU).move_to(o.px(cx_p, base + 40))
    tn = o.texte(mots(lg, "au-dessous", "below"), 28, ALERTE).move_to(o.px(cx_n, base + 40))
    egal = o.carte(o.formule(rf"\sum_{{i=1}}^{{{n}}}({nom}_i-\bar {nom})=0", taille=62), fond=OR).move_to(o.px((cx_p + cx_n) / 2, y1 - 95))
    o.dans_zone(egal)
    total_p = o.texte(fmt(hp, lg, 0 if hp == int(hp) else 2), 40, BLEU).move_to(o.px(cx_p, base - hp * unite - 36))
    total_n = o.texte(fmt(hn, lg, 0 if hn == int(hn) else 2), 40, ALERTE).move_to(o.px(cx_n, base - hn * unite - 36))

    def e1():
        return o.Suite([[mn.LaggedStart(*[mn.GrowFromCenter(p) for p in pts], lag_ratio=0.2), mn.FadeIn(vlab)],
                        [mn.Create(moy), mn.FadeIn(mlab)]])

    def e2():
        return [mn.LaggedStart(*[mn.Create(s) for s, _ in segs], lag_ratio=0.25), mn.FadeIn(mn.VGroup(*segl))]

    def e3():
        return o.Suite([[mn.LaggedStart(*[mn.TransformFromCopy(s, c) for (s, _), c in zip(segs, cibles)], lag_ratio=0.3),
                         mn.FadeIn(tp), mn.FadeIn(tn)], [mn.FadeIn(total_p), mn.FadeIn(total_n)]])

    def e4():
        return [mn.FadeIn(egal, scale=1.3)]

    return [e1, e2, e3, e4]


# ---------------------------------------------------------------- fraction en cases
def fraction_grille(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    a, b = d["numerateur"], d["denominateur"]
    g = math.gcd(a, b)
    lignes, cols = b // g, g
    c = min(120, (x1 - x0) * 0.45 / cols, (y1 - y0 - 200) / lignes)
    gx, gy = x0 + (x1 - x0) * 0.27 - c * cols / 2, y0 + 90
    cases = []
    for i in range(lignes):
        for j in range(cols):
            k = i * cols + j
            cases.append(mn.Square(side_length=o.lg_px(c * 0.9), color=ENCRE, stroke_width=4,
                                   fill_color=OR if k < a else BLANC, fill_opacity=1)
                         .move_to(o.px(gx + c * (j + 0.5), gy + c * (i + 0.5))))
    cases = mn.VGroup(*cases)
    groupes = mn.VGroup(*[mn.Rectangle(width=o.lg_px(c * cols + 10), height=o.lg_px(c + 10), color=ALERTE,
                                       stroke_width=TRAIT).move_to(o.px(gx + c * cols / 2, gy + c * (i + 0.5)))
                          for i in range(lignes)])
    compte = o.texte(mots(lg, f"{a} cases sur {b}", f"{a} cells out of {b}"), 36).move_to(o.px(gx + c * cols / 2, gy + c * lignes + 50))
    regroupe = o.texte(mots(lg, f"{lignes} groupes de {g} : {a // g} remplis", f"{lignes} groups of {g}: {a // g} full"), 36, ALERTE) \
        .move_to(compte)
    o.dans_zone(regroupe)
    o.dans_zone(compte)
    fx = x0 + (x1 - x0) * 0.74
    f1 = o.formule(rf"\dfrac{{{a}}}{{{b}}}=\dfrac{{{a}\div {g}}}{{{b}\div {g}}}=\dfrac{{{a // g}}}{{{b // g}}}", 150) \
        .move_to(o.px(fx, y0 + 190))
    dec = a / b
    sdec = fmt(dec, lg, 2 if round(dec, 2) != round(dec, 1) else 1).replace(",", "{,}")
    pct = fmt(dec * 100, lg, 0 if dec * 100 == int(dec * 100) else 1).replace(",", "{,}")
    f2 = o.carte(o.formule(rf"\dfrac{{{a // g}}}{{{b // g}}}={sdec}={pct}\ \%", 120), fond=OR).move_to(o.px(fx, y0 + 430))

    def e1():
        return o.Suite([[mn.LaggedStart(*[mn.GrowFromCenter(q) for q in cases], lag_ratio=0.04)], [mn.FadeIn(compte)]])

    def e2():
        return o.Suite([[mn.LaggedStart(*[mn.Create(r) for r in groupes], lag_ratio=0.3)], [mn.ReplacementTransform(compte, regroupe)]])

    def e3():
        return [mn.Write(f1)]

    def e4():
        return [mn.FadeIn(f2, scale=1.3)]

    return [e1, e2, e3, e4]


# ---------------------------------------------------------------- histogramme
def histogramme(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    b, n = d["bornes"], d["effectifs"]
    k = len(n)
    tete = d.get("colonnes", [mots(lg, "Classe", "Class"), mots(lg, "Effectif", "Count")])
    larg_px = lambda m: m.width / o.u                                    # noqa: E731
    w1 = max(250, larg_px(o.texte(tete[0], 28)) + 30)
    w2 = max(150, larg_px(o.texte(tete[1], 28)) + 30)
    h = min(80, (y1 - y0 - 200) / (k + 1))
    tx, ty = x0 + 30, y0 + 40
    sepc = " ; " if lg == "fr" else ", "
    hdr = mn.Rectangle(width=o.lg_px(w1 + w2), height=o.lg_px(h), fill_color=ENCRE, fill_opacity=1, stroke_width=0) \
        .move_to(o.px(tx + (w1 + w2) / 2, ty + h / 2))
    th = mn.VGroup(o.texte(tete[0], 28, BLANC).move_to(o.px(tx + w1 / 2, ty + h / 2)),
                   o.texte(tete[1], 28, BLANC).move_to(o.px(tx + w1 + w2 / 2, ty + h / 2)))
    lignes, cellules = [], []
    for i in range(k):
        yy = ty + h * (i + 1.5)
        r = mn.Rectangle(width=o.lg_px(w1 + w2), height=o.lg_px(h), color=ENCRE, stroke_width=4).move_to(o.px(tx + (w1 + w2) / 2, yy))
        sp = mn.Line(o.px(tx + w1, yy - h / 2), o.px(tx + w1, yy + h / 2), color=ENCRE, stroke_width=4)
        cl = o.texte(f"[{fmt(b[i], lg)}{sepc}{fmt(b[i + 1], lg)}[", 28).move_to(o.px(tx + w1 / 2, yy))
        ce = o.texte(fmt(n[i], lg), 30).move_to(o.px(tx + w1 + w2 / 2, yy))
        lignes.append(mn.VGroup(r, sp))
        cellules.append((cl, ce))
    total = o.texte(mots(lg, f"Total : {fmt(sum(n), lg)}", f"Total: {fmt(sum(n), lg)}"), 32, ALERTE) \
        .move_to(o.px(tx + (w1 + w2) / 2, ty + h * (k + 1) + 40))
    R = Repere(o, tx + w1 + w2 + 130, y0 + 90, x1 - 60, y1 - 110)
    hi = max(n)
    pas = pas_joli(hi, 3)
    hi_ax = math.ceil(hi / pas) * pas
    X = lambda v: R.x0 + (v - b[0]) / (b[-1] - b[0]) * (R.x1 - R.x0)   # noqa: E731
    Yv = lambda v: R.y(v, 0, hi_ax)                                     # noqa: E731
    gx = mn.VGroup()
    for v in b:
        gx.add(mn.Line(o.px(X(v), R.y1), o.px(X(v), R.y1 + 12), color=ENCRE, stroke_width=4),
               o.texte(fmt(v, lg), 26).move_to(o.px(X(v), R.y1 + 38)))
    gy = R.graduation(0, hi_ax, pas, lg, "gauche")
    unite = o.texte(d.get("unite", ""), 26).move_to(o.px(R.x1 - 40, R.y1 + 80)).align_to(o.px(R.x1 + 20, 0), mn.RIGHT)
    o.dans_zone(unite)
    barres, etiq = [], []
    for i in range(k):
        hgt = R.y1 - Yv(n[i])
        r = mn.Rectangle(width=o.lg_px(X(b[i + 1]) - X(b[i])), height=o.lg_px(hgt), color=ENCRE, stroke_width=TRAIT,
                         fill_color=BLEU, fill_opacity=1).move_to(o.px((X(b[i]) + X(b[i + 1])) / 2, R.y1 - hgt / 2))
        barres.append(r)
        cx = (X(b[i]) + X(b[i + 1])) / 2
        if hgt >= 64:                                                    # dans la barre, en bas
            et = o.texte(fmt(n[i], lg), 30, BLANC).move_to(o.px(cx, R.y1 - 30))
        else:                                                            # au-dessus, du côté libre du polygone
            suivant_plus_haut = i + 1 < k and n[i + 1] > n[i]
            dx = -0.3 if suivant_plus_haut else 0.3
            et = o.texte(fmt(n[i], lg), 30, ENCRE).move_to(o.px(cx + dx * (X(b[i + 1]) - X(b[i])), R.y1 - hgt - 26))
        etiq.append(et.set_z_index(10))
    pts = [o.px((X(b[i]) + X(b[i + 1])) / 2, Yv(n[i])) for i in range(k)]
    poly = mn.VMobject(color=ALERTE, stroke_width=TRAIT + 2).set_points_as_corners(pts).set_z_index(5)
    dots = mn.VGroup(*[mn.Dot(p, radius=o.lg_px(11), color=ALERTE) for p in pts]).set_z_index(6)
    forme = d.get("forme")

    def e_table():
        return o.Suite([[mn.FadeIn(hdr), mn.FadeIn(th)], [mn.LaggedStart(*[mn.Create(x) for x in lignes], lag_ratio=0.15)],
                        [mn.LaggedStart(*[mn.FadeIn(mn.VGroup(a_, b_), shift=mn.RIGHT * 0.15) for a_, b_ in cellules],
                                        lag_ratio=0.15)], [mn.FadeIn(total)]])

    def e_axes():
        return [mn.Create(R.axes()), mn.FadeIn(gx), mn.FadeIn(gy), mn.FadeIn(unite)]

    def e_barres():
        temps = []
        for i in range(k):
            hl = mn.SurroundingRectangle(mn.VGroup(lignes[i], *cellules[i]), color=OR, stroke_width=TRAIT, buff=0.02)
            temps.append(lambda hl=hl, i=i: [mn.Create(hl), mn.GrowFromEdge(barres[i], mn.DOWN),
                                             mn.TransformFromCopy(cellules[i][1], etiq[i])])
            temps.append(lambda hl=hl: [mn.FadeOut(hl)])
        return o.Suite(temps)

    def e_poly():
        temps = [[mn.Create(poly), mn.LaggedStart(*[mn.GrowFromCenter(p) for p in dots], lag_ratio=0.2)]]
        if forme:
            temps.append([mn.FadeIn(o.carte(o.texte(forme, 34), fond=OR).move_to(o.px((R.x0 + R.x1) / 2, R.y0 - 20)), scale=1.2)])
        return o.Suite(temps)

    return [e_table, e_axes, e_barres, e_poly]


# ---------------------------------------------------------------- événements dans un univers
def _ensemble_tex(partie, issues):
    ordre = [x for x in issues if x in partie]
    if not ordre:
        return r"\emptyset"
    return r"\{" + r",\ ".join(rf"\mathrm{{{x}}}" for x in ordre) + r"\}"


def evenements(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    issues = [str(x) for x in d["issues"]]
    A, B = set(map(str, d["A"])), set(map(str, d["B"]))
    ops = d.get("operations", ["contraire_A", "inter", "union"])
    U = set(issues)
    n = len(issues)
    par_ligne = n if n <= 8 else math.ceil(n / 2)
    lignes = math.ceil(n / par_ligne)
    r = min(60, (x1 - x0 - 200) / par_ligne / 2 - 14)
    pas = 2 * r + 34
    bw = max(par_ligne * pas + 120, 600)
    bx0, by0 = (x0 + x1) / 2 - bw / 2, y0 + 30
    bh = lignes * pas + 60
    boite = mn.RoundedRectangle(corner_radius=o.lg_px(24), width=o.lg_px(bw), height=o.lg_px(bh), color=ENCRE,
                                stroke_width=TRAIT).move_to(o.px(bx0 + bw / 2, by0 + bh / 2))
    omega = o.formule(r"\Omega", taille=56).move_to(o.px(bx0 + 34, by0 + 36))
    jetons, cercles, textes = {}, {}, {}
    for k, x in enumerate(issues):
        i, j = divmod(k, par_ligne)
        cx = bx0 + 90 + j * pas + r
        cy = by0 + 30 + i * pas + r
        c = mn.Circle(radius=o.lg_px(r), color=ENCRE, stroke_width=5, fill_color=BLANC, fill_opacity=1).move_to(o.px(cx, cy))
        t = o.texte(x, 40 if len(x) <= 2 else 30).move_to(o.px(cx, cy))
        cercles[x], textes[x] = c, t
        jetons[x] = mn.VGroup(c, t)
    gauche = x0 + 110
    ecart = min(100, (y1 - by0 - bh - 80) / (3 + len(ops)))
    ligne_y = [by0 + bh + 40 + ecart * (k + 0.5) for k in range(3 + len(ops))]

    def ligne(k, tex, legende=None, couleur=ENCRE):
        f = o.formule(tex, taille=min(66, ecart * 0.62), couleur=couleur)
        f.move_to(o.px(gauche, ligne_y[k])).align_to(o.px(gauche, 0), mn.LEFT)
        g = mn.VGroup(f)
        if legende:
            t = o.texte(legende, 38, GRIS)
            t.next_to(f, mn.RIGHT, buff=o.lg_px(40))
            g.add(t)
        return o.dans_zone(g)

    nom_a, nom_b = d.get("nom_A"), d.get("nom_B")
    l_omega = ligne(0, r"\Omega=" + _ensemble_tex(U, issues), mots(lg, f"{n} issues", f"{n} outcomes"))
    l_a = ligne(1, "A=" + _ensemble_tex(A, issues), nom_a, BLEU)
    l_b = ligne(2, "B=" + _ensemble_tex(B, issues), nom_b, OR)
    anneaux = {x: mn.Circle(radius=o.lg_px(r + 11), color=OR, stroke_width=TRAIT + 2).move_to(cercles[x]) for x in issues}

    def e_omega():
        return o.Suite([[mn.Create(boite), mn.Write(omega)],
                        [mn.LaggedStart(*[mn.GrowFromCenter(jetons[x]) for x in issues], lag_ratio=0.12)],
                        [mn.FadeIn(l_omega, shift=mn.RIGHT * 0.2)]])

    def e_a():
        return o.Suite([[mn.LaggedStart(*[mn.AnimationGroup(cercles[x].animate.set_fill(BLEU), textes[x].animate.set_color(BLANC))
                                          for x in issues if x in A], lag_ratio=0.25)],
                        [mn.FadeIn(l_a, shift=mn.RIGHT * 0.2)]])

    def e_b():
        return o.Suite([[mn.LaggedStart(*[mn.Create(anneaux[x]) for x in issues if x in B], lag_ratio=0.25)],
                        [mn.FadeIn(l_b, shift=mn.RIGHT * 0.2)]])

    etat = {"marques": None}
    etapes = [e_omega, e_a, e_b]
    for k, op in enumerate(ops):
        partie, tex, leg = {
            "contraire_A": (U - A, r"\overline{A}=", mots(lg, "pas A", "not A")),
            "contraire_B": (U - B, r"\overline{B}=", mots(lg, "pas B", "not B")),
            "inter": (A & B, r"A\cap B=", mots(lg, "A et B", "A and B")),
            "union": (A | B, r"A\cup B=", mots(lg, "A ou B", "A or B")),
        }[op]
        if op == "inter" and not partie:
            leg = mots(lg, "A et B incompatibles", "A and B are disjoint")
        lf = ligne(3 + k, tex + _ensemble_tex(partie, issues), leg, ALERTE)

        def e_op(partie=partie, lf=lf):
            marques = mn.VGroup(*[mn.Square(side_length=o.lg_px(2 * r + 34), color=ALERTE, stroke_width=TRAIT)
                                  .move_to(cercles[x]) for x in issues if x in partie])
            temps = []
            if etat["marques"] is not None:
                temps.append([mn.FadeOut(etat["marques"])])
            etat["marques"] = marques
            temps.append([mn.LaggedStart(*[mn.Create(m) for m in marques], lag_ratio=0.2)] if len(marques) else [mn.Indicate(boite)])
            temps.append([mn.FadeIn(lf, shift=mn.RIGHT * 0.2)])
            return o.Suite(temps)
        etapes.append(e_op)
    return etapes


# ---------------------------------------------------------------- deux dés : 36 issues équiprobables
def _issues_deux_des(condition):
    (cle, v), = condition.items()
    test = {"somme": lambda i, j: i + j == v, "somme_min": lambda i, j: i + j >= v,
            "somme_max": lambda i, j: i + j <= v, "double": lambda i, j: (i == j) == bool(v)}[cle]
    return [(i, j) for i in range(1, 7) for j in range(1, 7) if test(i, j)]


def _frac_tex(a, b):
    g = math.gcd(a, b)
    s = rf"\dfrac{{{a}}}{{{b}}}"
    if g > 1:
        s += rf"=\dfrac{{{a // g}}}{{{b // g}}}"
    return s


def deux_des(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    ev = _issues_deux_des(d["condition"])
    k = len(ev)
    c = min((y1 - y0 - 120) / 7, (x1 - x0) * 0.56 / 7)
    gx, gy = x0 + 40, y0 + 70
    ent = mn.VGroup()
    for j in range(1, 7):
        ent.add(o.texte(str(j), 36, BLEU).move_to(o.px(gx + c * (j + 0.5), gy + c * 0.5)))
        ent.add(o.texte(str(j), 36, ALERTE).move_to(o.px(gx + c * 0.5, gy + c * (j + 0.5))))
    t1 = o.texte(mots(lg, "dé 1", "die 1"), 28, ALERTE).move_to(o.px(gx + c * 0.5, gy + c * 0.5 - 30))
    t2 = o.texte(mots(lg, "dé 2", "die 2"), 28, BLEU).move_to(o.px(gx + c * 3.5, gy - 30))
    ent.add(t1, t2)
    cases, nombres = {}, {}
    fx0 = gx + 7 * c + 30
    for i in range(1, 7):
        for j in range(1, 7):
            q = mn.Square(side_length=o.lg_px(c * 0.92), color=ENCRE, stroke_width=4, fill_color=BLANC, fill_opacity=1) \
                .move_to(o.px(gx + c * (j + 0.5), gy + c * (i + 0.5)))
            cases[(i, j)] = q
            nombres[(i, j)] = o.texte(str(i + j), 36).move_to(q).set_z_index(3)
    grille = mn.VGroup(*[mn.VGroup(cases[q], nombres[q]) for q in sorted(cases)])
    fx = gx + 7 * c + 30 + (x1 - gx - 7 * c - 30) / 2
    t36 = o.texte(mots(lg, "36 couples (dé 1, dé 2)\néquiprobables", "36 equally likely\npairs (die 1, die 2)"), 34) \
        .move_to(o.px(fx, y0 + 120))
    o.dans_zone(t36)
    nom = d.get("nom", "A")
    tnom = o.texte(nom, 34, ENCRE).move_to(o.px(fx, y0 + 250))
    o.dans_zone(tnom)
    compte = o.texte(mots(lg, f"{k} cas favorables", f"{k} favourable cases"), 36, ALERTE).move_to(o.px(fx, y0 + 330))
    o.dans_zone(compte)
    proba = o.carte(o.formule(r"P(A)=" + _frac_tex(k, 36), taille=64), fond=OR).move_to(o.px(fx, y0 + 470))
    o.dans_zone(proba)
    contraire = o.carte(o.formule(r"P(\overline{A})=1-" + rf"\dfrac{{{k}}}{{36}}=" + _frac_tex(36 - k, 36), taille=56)) \
        .move_to(o.px(fx, y0 + 650))
    o.dans_zone(contraire)

    def e_grille():
        return o.Suite([[mn.FadeIn(ent)], [mn.LaggedStart(*[mn.GrowFromCenter(g) for g in grille], lag_ratio=0.03)],
                        [mn.FadeIn(t36)]])

    def e_cases():
        return o.Suite([[mn.FadeIn(tnom)],
                        [mn.LaggedStart(*[cases[q].animate.set_fill(OR) for q in ev], lag_ratio=0.3)],
                        [mn.FadeIn(compte, scale=1.2)]])

    def e_proba():
        return [mn.FadeIn(proba, scale=1.3)]

    def e_contraire():
        autres = [q for q in sorted(cases) if q not in ev]
        return o.Suite([[mn.LaggedStart(*[cases[q].animate.set_fill(GRIS, opacity=0.45) for q in autres], lag_ratio=0.02)],
                        [mn.FadeIn(contraire, scale=1.2)]])

    return [e_grille, e_cases, e_proba] + ([e_contraire] if d.get("contraire") else [])


# ---------------------------------------------------------------- fréquence qui se stabilise
def frequence(o, d):
    import random
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    p, n = d["p"], d["n"]
    rng = random.Random(d.get("graine", 164))
    tirs = [rng.random() < p for _ in range(n)]
    cumul, f = 0, []
    for t in tirs:
        cumul += t
        f.append(cumul / (len(f) + 1))
    R = Repere(o, x0 + 150, y0 + 170, x1 - 70, y1 - 130)
    lmax = math.log10(n)
    X = lambda k: R.x0 + math.log10(k) / lmax * (R.x1 - R.x0)          # noqa: E731
    Y = lambda v: R.y(v, 0, 1)                                          # noqa: E731
    axes = R.axes()
    gy = R.graduation(0, 1, 0.25, lg, "gauche", dec=2)
    gx = mn.VGroup()
    for e in range(0, int(lmax) + 1):
        v = 10 ** e
        gx.add(mn.Line(o.px(X(v), R.y1), o.px(X(v), R.y1 + 12), color=ENCRE, stroke_width=4),
               o.texte(fmt(v, lg), 28).move_to(o.px(X(v), R.y1 + 40)))
    lx = o.texte(mots(lg, "nombre de lancers (échelle logarithmique)", "number of tosses (log scale)"), 28, GRIS) \
        .move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 88))
    ly = o.texte(mots(lg, "fréquence de pile", "frequency of heads"), 28, GRIS).move_to(o.px(R.x0 + 120, R.y0 - 40))
    sp = fmt(p, lg, 2).replace(",", "{,}")
    droite = mn.DashedLine(o.px(R.x0, Y(p)), o.px(R.x1, Y(p)), color=OR, stroke_width=TRAIT, dash_length=o.lg_px(22))
    lp = o.formule(rf"p={sp}", taille=56, couleur=OR).move_to(o.px(R.x1 - 80, Y(p) + 50))
    face = mots(lg, ("P", "F"), ("H", "T"))
    resultats = [o.texte(face[0] if t else face[1], 40, BLEU if t else ALERTE) for t in tirs[:10]]
    for k, t in enumerate(resultats):
        t.move_to(o.px(R.x0 + 260 + k * 56, y0 + 50))

    def courbe(a, b, pas=1):
        ks = list(range(a, b + 1, pas))
        if ks[-1] != b:
            ks.append(b)
        return mn.VMobject(color=BLEU, stroke_width=TRAIT).set_points_as_corners([o.px(X(k), Y(f[k - 1])) for k in ks])

    c1 = courbe(1, 10)
    c2 = mn.VGroup(courbe(10, 100), courbe(100, n, max(1, n // 400)))
    s10 = fmt(f[9], lg, 1).replace(",", "{,}")
    l10 = o.formule(rf"f_{{10}}={sum(tirs[:10])}/10={s10}", taille=54, couleur=ALERTE).move_to(o.px(X(10) + 60, Y(f[9]) - 80))
    o.dans_zone(l10)
    sn = fmt(f[-1], lg, 3).replace(",", "{,}")
    ln = o.carte(o.formule(rf"f_{{{n}}}={sum(tirs)}/{n}={sn}", taille=54)).move_to(o.px(R.x1 - 230, R.y0 + 30))
    o.dans_zone(ln)
    lecture = o.carte(o.formule(r"f_n=\dfrac{n_A}{n}\ \to\ P(A)", taille=72), fond=OR).move_to(o.px((R.x0 + R.x1) / 2 - 60, R.y1 - 110))
    o.dans_zone(lecture)

    def e_axes():
        return o.Suite([[mn.Create(axes), mn.FadeIn(gx), mn.FadeIn(gy)], [mn.FadeIn(lx), mn.FadeIn(ly)],
                        [mn.Create(droite), mn.FadeIn(lp)]])

    def e_debut():
        return o.Suite([[mn.LaggedStart(*[mn.FadeIn(t, scale=1.4) for t in resultats], lag_ratio=0.3), mn.Create(c1)],
                        [mn.FadeIn(l10)]])

    def e_suite():
        return o.Suite([[mn.Create(c2)], [mn.FadeIn(ln, scale=1.2)]])

    def e_lecture():
        return [mn.FadeIn(lecture, scale=1.3)]

    return [e_axes, e_debut, e_suite, e_lecture]


# ---------------------------------------------------------------- quantiles : rangs, lecture, dispersion, boîte
# Aplats clairs opaques : une couleur à demi transparente grise au passage par la vidéo transparente de Manim.
CLAIR = {OR: "#FBE3B4", BLEU: "#C9DBEA", ALERTE: "#F9CFB5"}


def rang_quantile(p, n):
    """Même règle que catalogue.rang_quantile (ce fichier tourne sans le moteur) ; accord vérifié par les tests."""
    np_ = Fraction(str(p)) * n
    if np_.denominator == 1:
        return int(np_), int(np_) + 1
    k = math.ceil(np_)
    return k, k


def quantile(valeurs, p):
    v = sorted(valeurs)
    i, j = rang_quantile(p, len(v))
    return (v[i - 1] + v[j - 1]) / 2


def court(v, lg, dec=2):
    """Nombre sans zéros inutiles : 8 ; 2,75 ; 12,86."""
    s = f"{v:,.{dec}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(",", " ").replace(".", ",") if lg == "fr" else s


def tex(s):
    return s.replace(",", "{,}").replace(" ", r"\,")


def quantiles_rangs(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    vals, qs = d["valeurs"], d["quantiles"]
    n = len(vals)
    ordre = sorted(range(n), key=lambda i: vals[i])                      # position rangée → position observée
    pas = min(118, (x1 - x0 - 80) / n)
    cote = pas * 0.84
    X = lambda k: (x0 + x1) / 2 + (k - (n - 1) / 2) * pas                 # noqa: E731
    yc = y0 + 185
    cartes = []
    for i in range(n):
        r = mn.RoundedRectangle(corner_radius=o.lg_px(10), width=o.lg_px(cote), height=o.lg_px(cote), color=ENCRE,
                                stroke_width=5, fill_color=BLANC, fill_opacity=1)
        cartes.append(mn.VGroup(r, o.texte(court(vals[i], lg), min(46, cote * 0.5))).move_to(o.px(X(i), yc)))
    titre1 = o.texte(mots(lg, "valeurs observées", "observed values"), 34, GRIS).move_to(o.px((x0 + x1) / 2, y0 + 62))
    titre2 = o.texte(mots(lg, "valeurs rangées", "sorted values"), 34, BLEU).move_to(titre1)
    rangs = [o.formule(rf"x_{{({k + 1})}}", taille=54, couleur=BLEU).move_to(o.px(X(k), yc + cote / 2 + 40)) for k in range(n)]
    H0 = yc + cote / 2 + 225                                              # première ligne de calcul
    hl = min(150, (y1 - 80 - H0) / max(1, len(qs) - 1))
    teintes = [OR, BLEU, ALERTE]

    def e_observees():
        return o.Suite([[mn.FadeIn(titre1)], [mn.LaggedStart(*[mn.GrowFromCenter(c) for c in cartes], lag_ratio=0.12)], 0.6])

    def e_ranger():
        return o.Suite([[mn.ReplacementTransform(titre1, titre2)] +
                        [cartes[i].animate(path_arc=0.7).move_to(o.px(X(k), yc)) for k, i in enumerate(ordre)],
                        [mn.LaggedStart(*[mn.FadeIn(r, shift=mn.UP * 0.1) for r in rangs], lag_ratio=0.12)], 0.6])

    def e_quantile(j):
        q, c = qs[j], teintes[j]
        a, b = rang_quantile(q["ordre"], n)
        v = quantile(vals, q["ordre"])
        va, vb = vals[ordre[a - 1]], vals[ordre[b - 1]]
        produit = Fraction(str(q["ordre"])) * n
        debut = rf"{n}\times {tex(court(q['ordre'], lg, 3))}={tex(court(float(produit), lg, 3))}"
        y = H0 + hl * j
        l1 = o.formule(debut, taille=74)
        if a == b:
            regle = o.texte(mots(lg, f"non entier : rang {a}", f"not whole: rank {a}"), 34, GRIS)
            fin = rf"{q['nom']}=x_{{({a})}}={tex(court(v, lg))}"
        else:
            regle = o.texte(mots(lg, f"entier : rangs {a} et {b}", f"whole: ranks {a} and {b}"), 34, GRIS)
            fin = rf"{q['nom']}=\dfrac{{{tex(court(va, lg))}+{tex(court(vb, lg))}}}{{2}}={tex(court(v, lg))}"
        l2 = o.carte(o.formule(fin, taille=70 if a == b else 56), fond=BLANC, marge=12, bord=7)
        l2[0].set_stroke(c)
        l1.move_to(o.px(x0 + 60, y), aligned_edge=mn.LEFT)
        regle.move_to(o.px(x0 + (x1 - x0) * 0.47, y))
        l2.move_to(o.px(x1 - 50, y), aligned_edge=mn.RIGHT)
        cibles = [cartes[ordre[k - 1]] for k in ({a} if a == b else (a, b))]
        cadre = mn.VGroup(*[mn.RoundedRectangle(corner_radius=o.lg_px(12), width=o.lg_px(cote + 12), height=o.lg_px(cote + 12),
                                                color=c, stroke_width=12).move_to(m) for m in cibles])
        xm = (X(a - 1) + X(b - 1)) / 2
        nom = o.formule(q["nom"], taille=72).move_to(o.px(xm, yc + cote / 2 + 112))
        return o.Suite([[mn.Write(l1)], [mn.FadeIn(regle, shift=mn.RIGHT * 0.15)],
                        [mn.Create(cadre)] + [m[0].animate.set_fill(CLAIR[c], opacity=1) for m in cibles] +
                        [mn.FadeIn(nom, shift=mn.UP * 0.15)], [mn.FadeIn(l2, scale=1.2)], 0.5])

    return [e_observees, e_ranger] + [lambda j=j: e_quantile(j) for j in range(len(qs))]


def quantile_cumule(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    b, n, p = d["bornes"], d["effectifs"], d["ordre"]
    tot = sum(n)
    F = [Fraction(0)]
    for e in n:
        F.append(F[-1] + Fraction(e, tot))
    pf = Fraction(str(p))
    j = next(i for i in range(1, len(F)) if F[i] >= pf)                   # classe du quantile
    q = b[j - 1] + float((pf - F[j - 1]) / (F[j] - F[j - 1])) * (b[j] - b[j - 1])
    R = Repere(o, x0 + 150, y0 + 90, x0 + (x1 - x0) * 0.60, y1 - 120)
    Xv = lambda v: R.x0 + (v - b[0]) / (b[-1] - b[0]) * (R.x1 - R.x0)     # noqa: E731
    Yv = lambda f: R.y(float(f), 0, 1)                                    # noqa: E731
    gx = mn.VGroup()
    for v in b:
        gx.add(mn.Line(o.px(Xv(v), R.y1), o.px(Xv(v), R.y1 + 12), color=ENCRE, stroke_width=4),
               o.texte(fmt(v, lg), 28).move_to(o.px(Xv(v), R.y1 + 38)))
    gy = R.graduation(0, 1, 0.25, lg, dec=2, taille=28)
    unite = o.texte(d.get("unite", ""), 28).move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 84))
    nomy = o.texte(mots(lg, "fréquence cumulée", "cumulative frequency"), 28).move_to(o.px(R.x0 + 30, R.y0 - 46), aligned_edge=mn.LEFT)
    pts = [o.px(Xv(b[i]), Yv(F[i])) for i in range(len(b))]
    seg = [mn.Line(pts[i], pts[i + 1], color=BLEU, stroke_width=9) for i in range(len(n))]
    dots = [mn.Dot(t, radius=o.lg_px(11), color=BLEU).set_z_index(4) for t in pts]
    y = Yv(pf)
    horiz = mn.DashedLine(o.px(R.x0, y), o.px(Xv(q), y), color=ALERTE, stroke_width=7)
    vert = mn.DashedLine(o.px(Xv(q), y), o.px(Xv(q), R.y1), color=ALERTE, stroke_width=7)
    croix = mn.Dot(o.px(Xv(q), y), radius=o.lg_px(15), color=ALERTE).set_z_index(5)
    ptxt = o.carte(o.formule(rf"p={tex(court(p, lg))}", taille=60), fond=BLANC, marge=10, bord=4) \
        .move_to(o.px(Xv(b[j]) + 150, y))
    fond = mn.Polygon(o.px(Xv(b[j - 1]), R.y1), o.px(Xv(b[j]), R.y1), o.px(Xv(b[j]), R.y0), o.px(Xv(b[j - 1]), R.y0),
                      stroke_width=0, fill_color=CLAIR[OR], fill_opacity=1).set_z_index(-1)
    qtxt = o.formule(d["nom"], taille=66, couleur=ALERTE).move_to(o.px(Xv(q) + 48, R.y1 - 44))
    c = lambda v: tex(court(float(v), lg, 3))                             # noqa: E731
    approx = "=" if abs(q - round(q, 2)) < 1e-9 else r"\approx "
    cx = (R.x1 + x1) / 2 + 20
    w = x1 - R.x1 - 60
    l1 = o.formule(rf"\dfrac{{{d['nom']}-{c(b[j - 1])}}}{{{c(b[j])}-{c(b[j - 1])}}}=\dfrac{{{c(p)}-{c(F[j - 1])}}}{{{c(F[j])}-{c(F[j - 1])}}}", taille=76)
    l2 = o.formule(rf"{d['nom']}={c(b[j - 1])}+{c(b[j] - b[j - 1])}\times\dfrac{{{c(pf - F[j - 1])}}}{{{c(F[j] - F[j - 1])}}}", taille=76)
    l3 = o.formule(rf"{d['nom']}{approx}{tex(court(q, lg, d.get('decimales', 1)))}", taille=88)
    for m in (l1, l2):
        if m.width > o.lg_px(w):
            m.scale_to_fit_width(o.lg_px(w))
    l1.move_to(o.px(cx, y0 + 170))
    l2.move_to(o.px(cx, y0 + 350))
    l3 = o.carte(l3, fond=OR).move_to(o.px(cx, y0 + 520))

    def e_polygone():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gx), mn.FadeIn(gy), mn.FadeIn(unite), mn.FadeIn(nomy)], [mn.GrowFromCenter(dots[0])]] +
                       [[mn.Create(seg[i]), mn.GrowFromCenter(dots[i + 1])] for i in range(len(n))])

    def e_hauteur():
        return o.Suite([[mn.Create(horiz), mn.FadeIn(ptxt)], [mn.GrowFromCenter(croix)]])

    def e_descente():
        return o.Suite([[mn.FadeIn(fond)], [mn.Create(vert)], [mn.FadeIn(qtxt, scale=1.4)]])

    def e_calcul():
        return o.Suite([[mn.Write(l1)], 0.8, [mn.Write(l2)], 0.8, [mn.FadeIn(l3, scale=1.3)], 0.6])

    return [e_polygone, e_hauteur, e_descente, e_calcul]


class Axe:
    """Axe horizontal gradué et points empilés (valeurs égales l'une sur l'autre)."""

    def __init__(self, o, ax, x0, x1, y, unite=""):
        self.o, self.lo, self.hi, self.x0, self.x1, self.y = o, ax["min"], ax["max"], x0, x1, y
        mn = o.mn
        self.mob = mn.VGroup(mn.Line(o.px(x0 - 20, y), o.px(x1 + 20, y), color=ENCRE, stroke_width=TRAIT))
        dec = 0 if float(ax["pas"]).is_integer() else 1
        for k in range(round((ax["max"] - ax["min"]) / ax["pas"]) + 1):
            v = ax["min"] + k * ax["pas"]
            self.mob.add(mn.Line(o.px(self.X(v), y), o.px(self.X(v), y + 14), color=ENCRE, stroke_width=4),
                         o.texte(fmt(v, o.lg, dec), 30).move_to(o.px(self.X(v), y + 42)))
        if unite:
            self.mob.add(o.texte(unite, 30).move_to(o.px((x0 + x1) / 2, y + 88)))

    def X(self, v):
        return self.x0 + (v - self.lo) / (self.hi - self.lo) * (self.x1 - self.x0)

    def points(self, vals, y, r=12, couleur=BLEU):
        vus, dots = {}, []
        for v in sorted(vals):
            k = vus[v] = vus.get(v, -1) + 1
            dots.append(self.o.mn.Dot(self.o.px(self.X(v), y - k * 2.2 * r), radius=self.o.lg_px(r), color=couleur,
                                      stroke_color=ENCRE, stroke_width=3))
        return dots


def _crochet(o, xa, xb, y, couleur, h=16):
    """Double flèche horizontale bornée, de xa à xb (px)."""
    mn = o.mn
    return mn.VGroup(mn.Line(o.px(xa, y), o.px(xb, y), color=couleur, stroke_width=9),
                     mn.Line(o.px(xa, y - h), o.px(xa, y + h), color=couleur, stroke_width=9),
                     mn.Line(o.px(xb, y - h), o.px(xb, y + h), color=couleur, stroke_width=9))


def dispersion(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    vals = sorted(d["valeurs"])
    A = Axe(o, d["axe"], x0 + 90, x1 - 90, y0 + (y1 - y0) * 0.50, d.get("unite", ""))
    yp = A.y - 26
    dots = A.points(vals, yp)
    q1, q3 = quantile(vals, 0.25), quantile(vals, 0.75)
    m = mn.ValueTracker(float(vals[-1]))
    ye, yi = y0 + 95, y1 - 90
    etendue = lambda: _crochet(o, A.X(vals[0]), A.X(m.get_value()), ye, ALERTE)   # noqa: E731
    calc_e = lambda mx: rf"{tex(court(mx, lg))}-{tex(court(vals[0], lg))}={tex(court(mx - vals[0], lg))}"   # noqa: E731
    nom_e, nom_i = mots(lg, "étendue", "range"), mots(lg, "écart interquartile", "interquartile range")

    def ligne(nom, calcul, couleur, y):
        g = mn.VGroup(o.texte(nom, 38, couleur), o.formule("=" + calcul, taille=68)).arrange(mn.RIGHT, buff=o.lg_px(16))
        return g.move_to(o.px((x0 + x1) / 2, y))

    le = ligne(nom_e, calc_e(vals[-1]), ALERTE, ye + 58)
    li = ligne(nom_i, rf"Q_3-Q_1={tex(court(q3, lg))}-{tex(court(q1, lg))}={tex(court(q3 - q1, lg))}", BLEU, yi + 44)
    bande = mn.Rectangle(width=o.lg_px(A.X(q3) - A.X(q1)), height=o.lg_px(130), stroke_width=0, fill_color=CLAIR[OR],
                         fill_opacity=1).move_to(o.px((A.X(q1) + A.X(q3)) / 2, A.y - 65)).set_z_index(-1)
    ci = _crochet(o, A.X(q1), A.X(q3), yi - 34, BLEU)
    noms = mn.VGroup(o.formule("Q_1", taille=60).move_to(o.px(A.X(q1) - 42, A.y - 104)),
                     o.formule("Q_3", taille=60).move_to(o.px(A.X(q3) + 42, A.y - 104)))
    etat = {}

    def e_points():
        return o.Suite([[mn.Create(A.mob)], [mn.LaggedStart(*[mn.FadeIn(p, shift=mn.DOWN * 0.5) for p in dots], lag_ratio=0.12)]])

    def e_etendue():
        etat["trait"] = etendue()
        return o.Suite([[mn.Create(etat["trait"])], [mn.FadeIn(le)], 0.5])

    def e_iqr():
        return o.Suite([[mn.FadeIn(bande), mn.FadeIn(noms)], [mn.Create(ci)], [mn.FadeIn(li)], 0.5])

    def e_glisse():
        v = d["glisse"]
        # le trait dessiné laisse la place à un trait qui suit la plus grande valeur
        o.scene.remove(etat["trait"], *etat["trait"])
        etat["e"] = mn.always_redraw(etendue)
        o.scene.add(etat["e"])
        dots[-1].add_updater(lambda p: p.set_fill(ALERTE).move_to(o.px(A.X(m.get_value()), yp)))
        apres = ligne(nom_e, calc_e(v), ALERTE, ye + 58)
        reste = o.carte(o.texte(mots(lg, "ne bouge pas !", "does not move!"), 34), fond=OR, marge=14)
        reste.next_to(ci, mn.RIGHT, buff=o.lg_px(40))
        o.dans_zone(reste)
        haut = mn.UP * o.lg_px(24)
        return o.Suite([0.3, [m.animate(rate_func=mn.smooth).set_value(float(v))],
                        [mn.Succession(mn.FadeOut(le, shift=haut), mn.FadeIn(apres, shift=haut))],
                        0.4, [mn.FadeIn(reste, scale=1.3)], 0.8])

    return [e_points, e_etendue, e_iqr] + ([e_glisse] if "glisse" in d else [])


def _boite(o, A, vals, y, h):
    """Pièces d'une boîte à moustaches (convention de Tukey : 1,5 écart interquartile)."""
    mn = o.mn
    q1, q2, q3 = (quantile(vals, p) for p in (0.25, 0.5, 0.75))
    bas, haut = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)
    dedans = [v for v in vals if bas <= v <= haut]
    ma, mb = min(dedans), max(dedans)
    X = A.X
    b = dict(q1=q1, q2=q2, q3=q3, bas=bas, haut=haut, ma=ma, mb=mb, hors=[v for v in vals if not bas <= v <= haut])
    b["rect"] = mn.Rectangle(width=o.lg_px(X(q3) - X(q1)), height=o.lg_px(h), color=ENCRE, stroke_width=TRAIT, fill_color=OR,
                             fill_opacity=1).move_to(o.px((X(q1) + X(q3)) / 2, y))
    b["med"] = mn.Line(o.px(X(q2), y - h / 2), o.px(X(q2), y + h / 2), color=ALERTE, stroke_width=12)
    b["mous"] = [mn.VGroup(mn.Line(o.px(X(u), y), o.px(X(v), y), color=ENCRE, stroke_width=TRAIT),
                           mn.Line(o.px(X(v), y - h * 0.28), o.px(X(v), y + h * 0.28), color=ENCRE, stroke_width=TRAIT))
                 for u, v in ((q1, ma), (q3, mb))]
    b["atyp"] = [mn.Dot(o.px(X(v), y), radius=o.lg_px(14), color=ALERTE, stroke_color=ENCRE, stroke_width=3) for v in b["hors"]]
    return b


def boite_moustaches(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    S = d["series"]
    if len(S) == 2:
        return _deux_boites(o, d)
    vals = sorted(S[0]["valeurs"])
    A = Axe(o, d["axe"], x0 + 90, x1 - 90, y1 - 130, d.get("unite", ""))
    h = 130
    yb = y0 + (A.y - y0) * 0.46
    B = _boite(o, A, vals, yb, h)
    yp = A.y - 26
    dots = A.points(vals, yp, 11)
    nom = o.texte(S[0]["nom"], 36, BLEU).move_to(o.px((x0 + x1) / 2, y0 + 40))
    X = A.X
    guides = mn.VGroup(*[mn.DashedLine(o.px(X(B[k]), A.y), o.px(X(B[k]), yb + h / 2), color=GRIS, stroke_width=5) for k in ("q1", "q2", "q3")])
    # Q1 et Q3 sous la boîte, médiane au-dessus : les étiquettes ne se touchent jamais
    et = mn.VGroup(o.formule(rf"Q_1={tex(court(B['q1'], lg))}", taille=58).move_to(o.px(X(B["q1"]) - 12, yb + h / 2 + 44), aligned_edge=mn.RIGHT),
                   o.formule(rf"Me={tex(court(B['q2'], lg))}", taille=58, couleur=ALERTE).move_to(o.px(X(B["q2"]), yb - h / 2 - 40)),
                   o.formule(rf"Q_3={tex(court(B['q3'], lg))}", taille=58).move_to(o.px(X(B["q3"]) + 12, yb + h / 2 + 44), aligned_edge=mn.LEFT))
    ecart = B["q3"] - B["q1"]
    lim, ltx = mn.VGroup(), mn.VGroup()
    k15 = tex(court(1.5, lg))
    for v, base, signe, sens in ((B["bas"], B["q1"], "-", mn.LEFT), (B["haut"], B["q3"], "+", mn.RIGHT)):
        t = o.formule(rf"{tex(court(base, lg))}{signe}{k15}\times {tex(court(ecart, lg))}={tex(court(v, lg))}", taille=56, couleur=ALERTE)
        if A.lo <= v <= A.hi:
            lim.add(mn.DashedLine(o.px(X(v), yb - h / 2 - 78), o.px(X(v), A.y), color=ALERTE, stroke_width=6))
            t.move_to(o.px(X(v), yb - h / 2 - 112))
        else:                                                             # limite hors de l'axe : écrite au bord
            t.move_to(o.px(x0 if signe == "-" else x1, yb - h / 2 - 112))
        ltx.add(o.dans_zone(t))

    def e_points():
        return o.Suite([[mn.Create(A.mob), mn.FadeIn(nom)], [mn.LaggedStart(*[mn.FadeIn(p, shift=mn.DOWN * 0.5) for p in dots], lag_ratio=0.12)]])

    def e_boite():
        return o.Suite([[mn.Create(guides[0]), mn.FadeIn(et[0])], [mn.Create(guides[1]), mn.FadeIn(et[1])],
                        [mn.Create(guides[2]), mn.FadeIn(et[2])], [mn.GrowFromCenter(B["rect"])], [mn.Create(B["med"])], 0.4])

    def e_limites():
        return o.Suite([[mn.FadeOut(guides), *[mn.Create(z) for z in lim]], [mn.Write(ltx)], 0.5])

    def e_moustaches():
        temps = [[mn.Create(m) for m in B["mous"]]]
        if B["atyp"]:
            mot = o.carte(o.texte(mots(lg, "valeur atypique", "outlier"), 34), fond=BLANC, marge=12)
            mot.move_to(o.px(X(B["hors"][-1]), yb + 66))
            temps.append([mn.GrowFromCenter(a) for a in B["atyp"]])
            temps.append([mn.FadeIn(o.dans_zone(mot), scale=1.3)])
        return o.Suite(temps + [0.6])

    return [e_points, e_boite, e_limites, e_moustaches]


def _deux_boites(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    S = d["series"]
    A = Axe(o, d["axe"], x0 + 90, x1 - 90, y1 - 130, d.get("unite", ""))
    h = 96
    ys = [y0 + (A.y - y0) * 0.24, y0 + (A.y - y0) * 0.70]
    B = [_boite(o, A, s["valeurs"], y, h) for s, y in zip(S, ys)]
    noms = [o.texte(s["nom"], 36, BLEU).move_to(o.px(x0 + 40, y - h / 2 - 34), aligned_edge=mn.LEFT) for s, y in zip(S, ys)]

    def boite(i):
        b = B[i]
        temps = [[mn.FadeIn(noms[i])], [mn.GrowFromCenter(b["rect"])], [mn.Create(b["med"])], [mn.Create(m) for m in b["mous"]]]
        if b["atyp"]:
            temps.append([mn.GrowFromCenter(a) for a in b["atyp"]])
        return temps

    def e1():
        return o.Suite([[mn.Create(A.mob)]] + boite(0) + [0.4])

    def e2():
        return o.Suite(boite(1) + [0.4])

    def e3():
        temps = []
        for b, y in zip(B, ys):
            t = o.formule(rf"Q_3-Q_1={tex(court(b['q3'], lg))}-{tex(court(b['q1'], lg))}={tex(court(b['q3'] - b['q1'], lg))}", taille=62, couleur=BLEU)
            t.move_to(o.px((A.X(b["q1"]) + A.X(b["q3"])) / 2, y + h / 2 + 76))
            temps += [[mn.Create(_crochet(o, A.X(b["q1"]), A.X(b["q3"]), y + h / 2 + 26, BLEU, 12))], [mn.FadeIn(t)]]
        return o.Suite(temps + [0.6])

    return [e1, e2, e3]


# ---------------------------------------------------------------- portefeuille : de la probabilité à la prime pure
def portefeuille(o, d):
    """n contrats en 100 cases (une case = n/100 contrats), p % des cases sinistrées, coût attendu, puis prime pure
    p × C ; avec `franchise`, chaque sinistre coûte C − d à l'assureur et la prime pure baisse."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    n, pc, C = d["contrats"], d["probabilite"], d["cout"]
    fr_ = d.get("franchise")
    par_case = n // 100
    k = round(pc)                                    # cases sinistrées sur 100
    nb = n * pc / 100                                # sinistres attendus

    def n_(v, dec=0):                                 # nombre en mathtext (espace fine, virgule décimale)
        return fmt(v, lg, dec).replace(",", "{,}").replace(" ", r"\,")

    def m_(v, dec=0):                                 # montant en mathtext
        t = n_(v, dec)
        return (t + r"\ \text{€}") if lg == "fr" else (r"\text{€}" + t)

    def p_(v):
        t = fmt(v / 100, lg, 2 if round(v) == v else 3).replace(",", "{,}")
        return t

    c = min(52, (y1 - y0 - 170) / 10)
    gx, gy = x0 + 50, y0 + 70
    cases = mn.VGroup(*[mn.Square(side_length=o.lg_px(c * 0.86), color=ENCRE, stroke_width=3, fill_color=BLANC,
                                  fill_opacity=1).move_to(o.px(gx + c * (j + 0.5), gy + c * (i + 0.5)))
                        for i in range(10) for j in range(10)])
    # cases sinistrées réparties dans la grille (pas toutes au début), toujours les mêmes
    rouges = []                                      # cases sinistrées dispersées dans la grille, toujours les mêmes
    for i in range(k):
        j = int((i + 0.5) * 10 / k) * 10 + (i * 7 + 3) % 10
        while j in rouges:
            j = (j + 1) % 100
        rouges.append(j)
    legende = o.texte(mots(lg, f"{fmt(n, lg)} contrats · 1 case = {par_case} contrats",
                           f"{fmt(n, lg)} policies · 1 cell = {par_case} policies"), 30)
    legende.move_to(o.px(gx + 5 * c, gy + 10 * c + 40))
    o.dans_zone(legende)
    fx = x0 + 50 + 10 * c + (x1 - (x0 + 50 + 10 * c)) / 2
    l1 = o.formule(rf"n\,p={n_(n)}\times {p_(pc)}={n_(nb)}", taille=64)
    l1.move_to(o.px(fx, y0 + 90))
    t1 = o.texte(mots(lg, "sinistres attendus", "expected claims"), 32, ALERTE).next_to(l1, mn.DOWN, buff=o.lg_px(10))
    cout = C - fr_ if fr_ else C
    l2 = o.formule(rf"{n_(nb)}\times {m_(cout)}={m_(nb * cout)}", taille=64).move_to(o.px(fx, y0 + 250))
    t2 = o.texte(mots(lg, "coût attendu pour l'assureur", "expected cost for the insurer"), 32).next_to(l2, mn.DOWN, buff=o.lg_px(10))
    l3 = o.formule(rf"\dfrac{{{m_(nb * cout)}}}{{{n_(n)}}}={m_(nb * cout / n, 2 if (nb * cout / n) % 1 else 0)}", taille=64)
    l3.move_to(o.px(fx, y0 + 430))
    pp = nb * cout / n
    if fr_:
        res_tex = rf"{p_(pc)}\times({m_(C)}-{m_(fr_)})={m_(pp, 2 if pp % 1 else 0)}"
    else:
        res_tex = rf"p\times C={p_(pc)}\times {m_(C)}={m_(pp, 2 if pp % 1 else 0)}"
    res = o.carte(o.formule(res_tex, taille=60), fond=OR).move_to(o.px(fx, y1 - 70))
    larg = o.lg_px(x1 - (x0 + 50 + 10 * c) - 40)
    for m in (l1, l2, l3, res):
        if m.width > larg:
            m.scale(larg / m.width)
    for m in (l1, l2, l3, t1, t2, res):
        o.dans_zone(m)

    def e_grille():
        return o.Suite([[mn.LaggedStart(*[mn.GrowFromCenter(q) for q in cases], lag_ratio=0.01)], [mn.FadeIn(legende)]])

    def e_sinistres():
        return o.Suite([[mn.LaggedStart(*[cases[i].animate.set_fill(ALERTE) for i in rouges], lag_ratio=0.3)],
                        [mn.Write(l1), mn.FadeIn(t1)]])

    def e_cout():
        return o.Suite([[mn.Write(l2)], [mn.FadeIn(t2)]])

    def e_prime():
        return o.Suite([[mn.Write(l3)], [mn.FadeIn(res, scale=1.3)]])

    return [e_grille, e_sinistres, e_cout, e_prime]


# ---------------------------------------------------------------- croissance : intérêt simple contre intérêt composé
def croissance(o, d):
    """Un capital C placé n années au taux i : barres de l'intérêt simple C(1 + i t), puis de l'intérêt composé
    C(1 + i)^t à côté, année par année ; l'écart final est l'intérêt des intérêts."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    C, pc, n = d["capital"], d["taux"], d["annees"]
    i = pc / 100
    simple = [C * (1 + i * t) for t in range(n + 1)]
    compose = [C * (1 + i) ** t for t in range(n + 1)]

    def n_(v, dec=0):
        return fmt(v, lg, dec).replace(",", "{,}").replace(" ", r"\,")

    def m_(v, dec=0):
        t = n_(v, dec)
        return (t + r"\ \text{€}") if lg == "fr" else (r"\text{€}" + t)

    def dec_(v):
        return 0 if abs(v - round(v)) < 1e-9 else 2

    R = Repere(o, x0 + 150, y0 + 150, x1 - 520, y1 - 90)
    hi = compose[-1]
    pas = pas_joli(hi, 4)
    hi_ax = math.ceil(hi / pas) * pas
    gy = R.graduation(0, hi_ax, pas, lg, "gauche", taille=26)
    largeur = (R.x1 - R.x0) / (n + 1)
    w = largeur * 0.36
    X = lambda t: R.x0 + largeur * (t + 0.5)                                # noqa: E731
    gx = mn.VGroup()
    for t in range(n + 1):
        gx.add(o.texte(str(t), 28).move_to(o.px(X(t), R.y1 + 30)))
    titre_x = o.texte(mots(lg, "années", "years"), 28).move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 66))

    def barre(v, cx, couleur):
        h = R.y1 - R.y(v, 0, hi_ax)
        return mn.Rectangle(width=o.lg_px(w), height=o.lg_px(max(h, 1)), color=ENCRE, stroke_width=4,
                            fill_color=couleur, fill_opacity=1).move_to(o.px(cx, R.y1 - h / 2))

    b_s = [barre(simple[t], X(t) - w / 2 - 3, BLEU) for t in range(n + 1)]
    b_c = [barre(compose[t], X(t) + w / 2 + 3, OR) for t in range(n + 1)]
    f_s = o.formule(r"A(t)=C\,(1+i\,t)", taille=64, couleur=BLEU)
    f_c = o.formule(r"A(t)=C\,(1+i)^{t}", taille=64)
    leg_s = mn.VGroup(mn.Square(side_length=o.lg_px(34), color=ENCRE, stroke_width=4, fill_color=BLEU, fill_opacity=1),
                      o.texte(mots(lg, "intérêt simple", "simple interest"), 30))
    leg_c = mn.VGroup(mn.Square(side_length=o.lg_px(34), color=ENCRE, stroke_width=4, fill_color=OR, fill_opacity=1),
                      o.texte(mots(lg, "intérêt composé", "compound interest"), 30))
    for g in (leg_s, leg_c):
        g.arrange(mn.RIGHT, buff=o.lg_px(14))
    leg_s.move_to(o.px(x0 + 330, y0 + 40))
    leg_c.move_to(o.px(x0 + 330, y0 + 95))
    f_s.next_to(leg_s, mn.RIGHT, buff=o.lg_px(40))
    f_c.next_to(leg_c, mn.RIGHT, buff=o.lg_px(40))
    rx = (R.x1 + 60 + x1) / 2
    ls = o.formule(rf"A({n})={m_(simple[-1], dec_(simple[-1]))}", taille=80, couleur=BLEU)
    lc = o.formule(rf"A({n})={m_(compose[-1], dec_(compose[-1]))}", taille=80)
    ecart = compose[-1] - simple[-1]
    res = o.carte(o.formule(rf"\text{{{mots(lg, 'écart', 'gap')}}}={m_(ecart, dec_(ecart))}", taille=72), fond=OR)
    note = o.texte(mots(lg, "les intérêts des intérêts", "interest on interest"), 30, ALERTE)
    larg = o.lg_px(x1 - R.x1 - 80)
    for m in (ls, lc, res, note):
        if m.width > larg:
            m.scale(larg / m.width)
    ls.move_to(o.px(rx, R.y0 + 60))
    lc.move_to(o.px(rx, R.y0 + 190))
    res.move_to(o.px(rx, R.y0 + 340))
    note.next_to(res, mn.DOWN, buff=o.lg_px(18))
    for m in (ls, lc, res, note, f_s, f_c, leg_s, leg_c):
        o.dans_zone(m)

    def e_axes():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gy), mn.FadeIn(gx), mn.FadeIn(titre_x)]])

    def e_simple():
        return o.Suite([[mn.FadeIn(leg_s), mn.Write(f_s)],
                        [mn.LaggedStart(*[mn.GrowFromEdge(b, mn.DOWN) for b in b_s], lag_ratio=0.3)],
                        [mn.Write(ls)]])

    def e_compose():
        return o.Suite([[mn.FadeIn(leg_c), mn.Write(f_c)],
                        [mn.LaggedStart(*[mn.GrowFromEdge(b, mn.DOWN) for b in b_c], lag_ratio=0.3)],
                        [mn.Write(lc)]])

    def e_ecart():
        haut = mn.SurroundingRectangle(mn.VGroup(b_s[-1], b_c[-1]), color=ALERTE, stroke_width=TRAIT, buff=0.06)
        return o.Suite([[mn.Create(haut)], [mn.FadeIn(res, scale=1.3)], [mn.FadeIn(note)]])

    return [e_axes, e_simple, e_compose, e_ecart]


# ---------------------------------------------------------------- actualisation : ramener des montants futurs à la date 0
def actualisation(o, d):
    """Des montants versés à des dates futures, sur une frise ; chacun est ramené à la date 0 par v^t, v = 1/(1 + i),
    puis on additionne les valeurs actuelles."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    pc, flux = d["taux"], [tuple(f) for f in d["flux"]]
    i = pc / 100
    n = max(t for t, _ in flux)

    def n_(v, dec=0):
        return fmt(v, lg, dec).replace(",", "{,}").replace(" ", r"\,")

    def m_(v, dec=0):
        t = n_(v, dec)
        return (t + r"\ \text{€}") if lg == "fr" else (r"\text{€}" + t)

    def dec_(v):
        return 0 if abs(v - round(v)) < 1e-9 else 2

    fx0, fx1, fy = x0 + 120, x1 - 330, y0 + 250
    X = lambda t: fx0 + (fx1 - fx0) * t / n                                  # noqa: E731
    frise = mn.Arrow(o.px(fx0 - 40, fy), o.px(fx1 + 70, fy), color=ENCRE, stroke_width=TRAIT, buff=0,
                     max_tip_length_to_length_ratio=0.03)
    marques = mn.VGroup()
    for t in range(n + 1):
        marques.add(mn.Line(o.px(X(t), fy - 14), o.px(X(t), fy + 14), color=ENCRE, stroke_width=5),
                    o.texte(str(t), 30).move_to(o.px(X(t), fy + 44)))
    unite = o.texte(mots(lg, "années", "years"), 28).move_to(o.px(fx1 + 100, fy - 40))
    vtex = fmt(1 / (1 + i), lg, 6).replace(",", "{,}")
    fv = o.formule(rf"v=\dfrac{{1}}{{1+i}}=\dfrac{{1}}{{{fmt(1 + i, lg, 2).replace(',', '{,}')}}}={vtex}", taille=56)
    fv.move_to(o.px(x0 + 40, y0 + 45)).align_to(o.px(x0 + 40, 0), mn.LEFT)
    boites, fleches, lignes = [], [], []
    total = 0.0
    for k, (t, m) in enumerate(flux):
        b = o.carte(o.formule(m_(m, dec_(m)), taille=44), fond=BLANC).move_to(o.px(X(t), fy - 70))
        boites.append(b)
        if t > 0:
            arc = mn.CurvedArrow(o.px(X(t), fy + 80), o.px(X(0) + 6, fy + 80), angle=-math.pi / 3, color=ALERTE,
                                 stroke_width=TRAIT - 1)
            et = o.formule(rf"\times v^{{{t}}}", taille=52, couleur=ALERTE)
            et.move_to(o.px((X(t) + X(0)) / 2, fy + 80 + (X(t) - X(0)) * 0.134 + 34))
        else:                                                         # date 0 : facteur 1, rien à actualiser
            arc = mn.Circle(radius=o.lg_px(26), color=ALERTE, stroke_width=TRAIT - 1).move_to(o.px(X(0), fy))
            et = o.formule(r"\times 1", taille=44, couleur=ALERTE).move_to(o.px(X(0), fy + 90))
        fleches.append((arc, et))
        va = m / (1 + i) ** t
        total += va
        terme = rf"{m_(m, dec_(m))}\times {vtex}^{{{t}}}" if t > 0 else m_(m, dec_(m))
        lg_ = o.formule(rf"{terme}={m_(va, 2)}", taille=52)
        lignes.append(lg_)
    base_y = fy + 80 + (X(n) - X(0)) * 0.134 + 100
    pas_l = min(70, (y1 - 110 - base_y) / max(1, len(lignes)))
    for k, l_ in enumerate(lignes):
        l_.move_to(o.px((x0 + x1) / 2, base_y + pas_l * k))
    res = o.carte(o.formule(rf"{mots(lg, 'VA', 'PV')}={m_(total, 2)}", taille=60), fond=OR)
    res.move_to(o.px((x0 + x1) / 2, min(y1 - 50, base_y + pas_l * len(lignes) + 40)))
    larg = o.lg_px(x1 - x0 - 60)
    for m in (*lignes, res, fv):
        if m.width > larg:
            m.scale(larg / m.width)
    for m in (*lignes, res, fv, *boites, unite):
        o.dans_zone(m)

    def e_frise():
        return o.Suite([[mn.Create(frise), mn.FadeIn(marques), mn.FadeIn(unite)],
                        [mn.LaggedStart(*[mn.FadeIn(b, shift=mn.DOWN * 0.2) for b in boites], lag_ratio=0.3)]])

    def e_v():
        return [mn.Write(fv)]

    def e_flux():
        temps = []
        for (arc, et), l_ in zip(fleches, lignes):
            temps.append(lambda arc=arc, et=et: [mn.Create(arc), mn.FadeIn(et)])
            temps.append(lambda l_=l_: [mn.Write(l_)])
        return o.Suite(temps)

    def e_total():
        return [mn.FadeIn(res, scale=1.3)]

    return [e_frise, e_v, e_flux, e_total]


# ---------------------------------------------------------------- fractionnement : capitaliser m fois par an
def fractionnement(o, d):
    """Un même taux nominal annuel, capitalisé m fois par an : escalier du facteur (1 + i^(m)/m)^k sur un an pour
    chaque m, taux effectif obtenu, puis la limite continue e^(i^(m)) en pointillé."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    pc, freqs = d["taux"], list(d["frequences"])
    r = pc / 100

    def pct(v):
        return fmt(100 * v, lg, 4).replace(",", "{,}") + r"\ \%"

    R = Repere(o, x0 + 170, y0 + 110, x1 - 640, y1 - 100)
    pas = pas_joli(math.exp(r) - 1, 4)
    hi = 1 + math.ceil((math.exp(r) - 1) / pas) * pas
    dec = max(0, -int(math.floor(math.log10(pas))))
    gy = R.graduation(1, hi, pas, lg, "gauche", dec=dec, taille=26)
    X = lambda t: R.x0 + (R.x1 - R.x0) * t                                    # noqa: E731
    Y = lambda v: R.y(v, 1, hi)                                               # noqa: E731
    gx = mn.VGroup()
    for k in range(5):
        gx.add(mn.Line(o.px(X(k / 4), R.y1), o.px(X(k / 4), R.y1 + 12), color=ENCRE, stroke_width=4),
               o.texte(str(3 * k), 26).move_to(o.px(X(k / 4), R.y1 + 34)))
    unite = o.texte(mots(lg, "mois", "months"), 26).move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 70))
    nom_y = o.texte(mots(lg, "facteur", "factor"), 26).move_to(o.px(R.x0 + 10, R.y0 - 50))
    couleurs = [BLEU, OR, ENCRE, GRIS]
    escaliers, lignes = [], []
    for k, m in enumerate(freqs):
        j = r / m
        pts = [o.px(X(0), Y(1))]
        for q in range(1, m + 1):
            pts.append(o.px(X(q / m), Y((1 + j) ** (q - 1))))
            pts.append(o.px(X(q / m), Y((1 + j) ** q)))
        esc = mn.VMobject(color=couleurs[k % 4], stroke_width=TRAIT - 1).set_points_as_corners(pts)
        escaliers.append(esc)
        eff = (1 + j) ** m - 1
        lignes.append(o.formule(rf"m={m}:\ {pct(eff)}", taille=60, couleur=couleurs[k % 4]))
    courbe = mn.DashedVMobject(mn.VMobject(color=ALERTE, stroke_width=TRAIT - 1).set_points_smoothly(
        [o.px(X(t / 40), Y(math.exp(r * t / 40))) for t in range(41)]), num_dashes=28)
    lim = o.carte(o.formule(rf"\text{{{mots(lg, 'continu', 'continuous')}}}:\ {pct(math.exp(r) - 1)}", taille=60,
                            couleur=ALERTE), fond=BLANC)
    titre = o.formule(rf"i^{{(m)}}={fmt(pc, lg, 0 if pc == int(pc) else 1).replace(',', '{,}')}\ \%\quad 1+i=\left(1+\dfrac{{i^{{(m)}}}}{{m}}\right)^{{m}}", taille=50)
    rx0 = R.x1 + 90
    larg = o.lg_px(x1 - rx0 - 30)
    titre.move_to(o.px((x0 + x1) / 2, y0 + 45))
    if titre.width > o.lg_px(x1 - x0 - 60):
        titre.scale(o.lg_px(x1 - x0 - 60) / titre.width)
    pas_l = min(90, (y1 - 60 - (R.y0 + 40)) / (len(lignes) + 1))
    for k, l_ in enumerate([*lignes, lim]):
        if l_.width > larg:
            l_.scale(larg / l_.width)
        l_.move_to(o.px(rx0, R.y0 + 40 + pas_l * k + (30 if l_ is lim else 0))).align_to(o.px(rx0, 0), mn.LEFT)
    for m_ in (*lignes, lim, titre, nom_y):
        o.dans_zone(m_)

    def e_axes():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gy), mn.FadeIn(gx), mn.FadeIn(unite), mn.FadeIn(nom_y)],
                        [mn.Write(titre)]])

    def etape(esc, l_):
        return lambda: o.Suite([[mn.Create(esc)], [mn.Write(l_)]])

    def e_continu():
        return o.Suite([[mn.Create(courbe)], [mn.FadeIn(lim, scale=1.3)]])

    return [e_axes, *[etape(e, l_) for e, l_ in zip(escaliers, lignes)], e_continu]


# ---------------------------------------------------------------- perpétuité : une somme infinie qui converge
def perpetuite(o, d):
    """Un montant C versé chaque année pour toujours (croissant au taux g s'il est donné) : barres des sommes
    actualisées cumulées année après année, qui s'approchent de la limite C/(i - g) sans la dépasser."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    C, pc, N = d["montant"], d["taux"], d["annees"]
    gc = d.get("croissance", 0)
    i, g = pc / 100, gc / 100
    lim = C / (i - g)
    cumul, t = [], 0.0
    for k in range(1, N + 1):
        t += C * (1 + g) ** (k - 1) / (1 + i) ** k
        cumul.append(t)

    def n_(v, dec=0):
        return fmt(v, lg, dec).replace(",", "{,}").replace(" ", r"\,")

    def m_(v, dec=0):
        t_ = n_(v, dec)
        return (t_ + r"\ \text{€}") if lg == "fr" else (r"\text{€}" + t_)

    R = Repere(o, x0 + 190, y0 + 80, x1 - 700, y1 - 100)
    pas = pas_joli(lim, 4)
    hi = math.ceil(lim * 1.02 / pas) * pas
    gy = R.graduation(0, hi, pas, lg, "gauche", taille=26)
    larg = (R.x1 - R.x0) / N
    X = lambda k: R.x0 + larg * (k - 0.5)                                     # noqa: E731
    gx = mn.VGroup()
    for k in sorted({1, N // 2, N}):
        gx.add(o.texte(str(k), 26).move_to(o.px(X(k), R.y1 + 30)))
    unite = o.texte(mots(lg, "années", "years"), 26).move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 66))
    barres = []
    for k, v in enumerate(cumul, start=1):
        h = R.y1 - R.y(v, 0, hi)
        barres.append(mn.Rectangle(width=o.lg_px(max(larg * 0.78, 3)), height=o.lg_px(max(h, 1)), color=ENCRE,
                                   stroke_width=2 if N > 25 else 4, fill_color=OR, fill_opacity=1)
                      .move_to(o.px(X(k), R.y1 - h / 2)))
    ligne = mn.DashedLine(o.px(R.x0, R.y(lim, 0, hi)), o.px(R.x1 + 20, R.y(lim, 0, hi)), color=ALERTE,
                          stroke_width=TRAIT - 1, dash_length=0.12)
    C_, i_ = n_(C, 0 if C == int(C) else 2), fmt(i, lg, 4).rstrip("0").replace(",", "{,}").replace(".", ".")
    if g:
        g_ = fmt(g, lg, 4).rstrip("0").replace(",", "{,}")
        f = o.formule(rf"VA=\dfrac{{C}}{{i-g}}=\dfrac{{{C_}}}{{{i_}-{g_}}}" if lg == "fr" else
                      rf"PV=\dfrac{{C}}{{i-g}}=\dfrac{{{C_}}}{{{i_}-{g_}}}", taille=66)
    else:
        f = o.formule(rf"VA=\dfrac{{C}}{{i}}=\dfrac{{{C_}}}{{{i_}}}" if lg == "fr" else
                      rf"PV=\dfrac{{C}}{{i}}=\dfrac{{{C_}}}{{{i_}}}", taille=66)
    res = o.carte(o.formule(rf"{mots(lg, 'VA', 'PV')}={m_(lim)}", taille=64), fond=OR)
    note = o.formule(rf"{N}\ \text{{{mots(lg, 'ans', 'years')}}}:\ {m_(cumul[-1])}", taille=60, couleur=BLEU)
    rx = (R.x1 + 60 + x1) / 2
    lw = o.lg_px(x1 - R.x1 - 70)
    for m in (f, res, note):
        if m.width > lw:
            m.scale(lw / m.width)
    note.move_to(o.px(rx, R.y0 + 60))
    f.move_to(o.px(rx, R.y0 + 220))
    res.move_to(o.px(rx, R.y0 + 380))
    for m in (f, res, note):
        o.dans_zone(m)

    def e_axes():
        return [mn.Create(R.axes()), mn.FadeIn(gy), mn.FadeIn(gx), mn.FadeIn(unite)]

    def e_barres():
        return o.Suite([[mn.LaggedStart(*[mn.GrowFromEdge(b, mn.DOWN) for b in barres], lag_ratio=0.15)],
                        [mn.Write(note)]])

    def e_limite():
        return o.Suite([[mn.Create(ligne)], [mn.Write(f)], [mn.FadeIn(res, scale=1.3)]])

    return [e_axes, e_barres, e_limite]


# ---------------------------------------------------------------- amortissement : intérêts et capital dans chaque échéance
def amortissement(o, d):
    """Un prêt L remboursé par n échéances constantes P : chaque barre (hauteur P) se partage entre les intérêts
    i B(k-1), qui diminuent, et le capital remboursé P - I(k), qui augmente ; total des intérêts n P - L."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    L, pc, n = d["capital"], d["taux"], d["annees"]
    i = pc / 100
    P = L * i / (1 - (1 + i) ** -n)
    inter, cap, B = [], [], L
    for _ in range(n):
        I = i * B
        inter.append(I)
        cap.append(P - I)
        B -= P - I

    def n_(v, dec=0):
        return fmt(v, lg, dec).replace(",", "{,}").replace(" ", r"\,")

    def m_(v, dec=2):
        t = n_(v, dec)
        return (t + r"\ \text{€}") if lg == "fr" else (r"\text{€}" + t)

    R = Repere(o, x0 + 180, y0 + 90, x1 - 660, y1 - 100)
    pas = pas_joli(P, 4)
    hi = math.ceil(P * 1.08 / pas) * pas
    gy = R.graduation(0, hi, pas, lg, "gauche", taille=26)
    largeur = (R.x1 - R.x0) / n
    w = largeur * 0.62
    X = lambda k: R.x0 + largeur * (k + 0.5)                                  # noqa: E731
    gx = mn.VGroup(*[o.texte(str(k + 1), 28).move_to(o.px(X(k), R.y1 + 30)) for k in range(n)])
    unite = o.texte(mots(lg, "échéance", "payment"), 26).move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 66))

    def rect(v_bas, v_haut, cx, couleur):
        yb, yh = R.y(v_bas, 0, hi), R.y(v_haut, 0, hi)
        return mn.Rectangle(width=o.lg_px(w), height=o.lg_px(max(yb - yh, 1)), color=ENCRE, stroke_width=4,
                            fill_color=couleur, fill_opacity=1).move_to(o.px(cx, (yb + yh) / 2))

    b_cap = [rect(0, cap[k], X(k), BLEU) for k in range(n)]
    b_int = [rect(cap[k], P, X(k), ALERTE) for k in range(n)]
    ligneP = mn.DashedLine(o.px(R.x0, R.y(P, 0, hi)), o.px(R.x1 + 20, R.y(P, 0, hi)), color=ENCRE,
                           stroke_width=TRAIT - 2, dash_length=0.12)
    fP = o.formule(rf"P={m_(P)}", taille=72)
    leg_i = mn.VGroup(mn.Square(side_length=o.lg_px(34), color=ENCRE, stroke_width=4, fill_color=ALERTE, fill_opacity=1),
                      o.texte(mots(lg, "intérêts", "interest"), 32))
    leg_c = mn.VGroup(mn.Square(side_length=o.lg_px(34), color=ENCRE, stroke_width=4, fill_color=BLEU, fill_opacity=1),
                      o.texte(mots(lg, "capital remboursé", "principal repaid"), 32))
    for g_ in (leg_i, leg_c):
        g_.arrange(mn.RIGHT, buff=o.lg_px(14))
    tot = n * P - L
    res = o.carte(o.formule(rf"{n}P-L={m_(tot)}", taille=64), fond=OR)
    note = o.texte(mots(lg, "intérêts payés en tout", "total interest paid"), 30, ALERTE)
    rx = (R.x1 + 70 + x1) / 2
    lw = o.lg_px(x1 - R.x1 - 90)
    for m in (fP, res):
        if m.width > lw:
            m.scale(lw / m.width)
    fP.move_to(o.px(rx, R.y0 + 40))
    leg_i.move_to(o.px(rx, R.y0 + 170)).align_to(o.px(R.x1 + 90, 0), mn.LEFT)
    leg_c.move_to(o.px(rx, R.y0 + 230)).align_to(o.px(R.x1 + 90, 0), mn.LEFT)
    res.move_to(o.px(rx, R.y0 + 360))
    note.next_to(res, mn.DOWN, buff=o.lg_px(16))
    for m in (fP, res, leg_i, leg_c, note):
        o.dans_zone(m)

    def e_axes():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gy), mn.FadeIn(gx), mn.FadeIn(unite)],
                        [mn.Write(fP), mn.Create(ligneP)]])

    def e_interets():
        return o.Suite([[mn.FadeIn(leg_i)],
                        [mn.LaggedStart(*[mn.GrowFromEdge(b, mn.UP) for b in b_int], lag_ratio=0.3)]])

    def e_capital():
        return o.Suite([[mn.FadeIn(leg_c)],
                        [mn.LaggedStart(*[mn.GrowFromEdge(b, mn.DOWN) for b in b_cap], lag_ratio=0.3)]])

    def e_total():
        return o.Suite([[mn.FadeIn(res, scale=1.3)], [mn.FadeIn(note)]])

    return [e_axes, e_interets, e_capital, e_total]


# ---------------------------------------------------------------- prix_rendement : le prix d'une obligation selon le rendement
def prix_rendement(o, d):
    """Obligation de nominal F, coupon q (pour cent du nominal), n ans : courbe du prix P(y), décroissante et convexe ;
    points aux rendements donnés (prime au-dessus du pair, décote en dessous) ; tangente (duration) au premier."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    F, q, n, ys = d["nominal"], d["coupon"] / 100, d["annees"], [r / 100 for r in d["rendements"]]
    c = F * q

    def prix(y):
        return sum(c / (1 + y) ** t for t in range(1, n + 1)) + F / (1 + y) ** n

    def m_(v):
        t = fmt(v, lg, 2).replace(",", "{,}").replace(" ", r"\,")
        return (t + r"\ \text{€}") if lg == "fr" else (r"\text{€}" + t)

    ya, yb = max(0.0, min(ys) - 0.02), max(ys) + 0.02
    pa, pb = prix(yb), prix(ya)
    pas = pas_joli(pb - pa, 4)
    lo, hi = math.floor(pa / pas) * pas, math.ceil(pb / pas) * pas
    R = Repere(o, x0 + 190, y0 + 70, x1 - 660, y1 - 120)
    X = lambda y: R.x0 + (R.x1 - R.x0) * (y - ya) / (yb - ya)              # noqa: E731
    Y = lambda v: R.y(v, lo, hi)                                             # noqa: E731
    gy = R.graduation(lo, hi, pas, lg, "gauche", taille=30)
    gx = mn.VGroup()
    k0, k1 = math.ceil(ya * 100 - 1e-9), math.floor(yb * 100 + 1e-9)
    for k in range(k0, k1 + 1):
        gx.add(o.texte(f"{k} %" if lg == "fr" else f"{k}%", 30).move_to(o.px(X(k / 100), R.y1 + 32)))
    unite = o.texte(mots(lg, "rendement y", "yield y"), 32).move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 76))
    courbe = mn.VMobject(color=BLEU, stroke_width=TRAIT).set_points_smoothly(
        [o.px(X(ya + (yb - ya) * k / 60), Y(prix(ya + (yb - ya) * k / 60))) for k in range(61)])
    pair = mn.DashedLine(o.px(R.x0, Y(F)), o.px(R.x1 + 20, Y(F)), color=GRIS, stroke_width=TRAIT - 2, dash_length=0.12)
    pair_t = o.texte(mots(lg, "pair", "par"), 32, GRIS).move_to(o.px(R.x1 - 40, Y(F) - 28))
    points, lignes = [], []
    for y in ys:
        P = prix(y)
        col = OR if P > F + 0.005 else (ALERTE if P < F - 0.005 else ENCRE)
        points.append(mn.Dot(o.px(X(y), Y(P)), radius=o.lg_px(11), color=col))
        etat = mots(lg, "prime", "premium") if P > F + 0.005 else (mots(lg, "décote", "discount") if P < F - 0.005
                                                                   else mots(lg, "pair", "par"))
        pc = fmt(100 * y, lg, 0 if abs(100 * y - round(100 * y)) < 1e-9 else 1).replace(",", "{,}")
        lignes.append(mn.VGroup(o.formule(rf"P({pc}\%)={m_(P)}", taille=60, couleur=ENCRE),
                                o.texte(etat, 40, col)).arrange(mn.DOWN, aligned_edge=mn.LEFT, buff=0.12))
    y0_, P0 = ys[0], prix(ys[0])
    dP = -sum(t * c / (1 + y0_) ** (t + 1) for t in range(1, n + 1)) - n * F / (1 + y0_) ** (n + 1)
    tg = mn.Line(o.px(X(ya), Y(P0 + dP * (ya - y0_))), o.px(X(yb), Y(P0 + dP * (yb - y0_))), color=ALERTE,
                 stroke_width=TRAIT - 2)
    tg_t = o.texte(mots(lg, "tangente : la duration", "tangent: the duration"), 38, ALERTE)
    rx0 = R.x1 + 100
    lw = o.lg_px(x1 - rx0 - 20)
    pas_l = 165
    for k, l_ in enumerate(lignes):
        if l_.width > lw:
            l_.scale(lw / l_.width)
        l_.move_to(o.px(rx0, R.y0 + 60 + pas_l * k)).align_to(o.px(rx0, 0), mn.LEFT)
    tg_t.move_to(o.px(rx0, R.y0 + 30 + pas_l * len(lignes))).align_to(o.px(rx0, 0), mn.LEFT)
    for m in (*lignes, tg_t, pair_t):
        o.dans_zone(m)

    def e_axes():
        return [mn.Create(R.axes()), mn.FadeIn(gy), mn.FadeIn(gx), mn.FadeIn(unite)]

    def e_courbe():
        return o.Suite([[mn.Create(courbe)], [mn.Create(pair), mn.FadeIn(pair_t)]])

    def e_points():
        temps = []
        for pt, l_ in zip(points, lignes):
            temps.append(lambda pt=pt, l_=l_: [mn.FadeIn(pt, scale=1.6), mn.Write(l_)])
        return o.Suite(temps)

    def e_tangente():
        return o.Suite([[mn.Create(tg)], [mn.FadeIn(tg_t)]])

    return [e_axes, e_courbe, e_points, e_tangente]


# ---------------------------------------------------------------- arbre de probabilités et formule de Bayes
def arbre_bayes(o, d):
    """Classes de risque (2 ou 3) : branches des poids a priori, puis branches de l'événement (taux par classe et
    complément) ; produits sur les feuilles de l'événement, probabilité totale, puis Bayes pour la classe `cible`."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    cl = d["classes"]
    ev = d["evenement"]
    cible = d.get("cible", 0)
    k = len(cl)
    pw = [c["poids"] / 100 for c in cl]
    tx = [c["taux"] / 100 for c in cl]
    jo = [a * b for a, b in zip(pw, tx)]
    tot = sum(jo)
    post = jo[cible] / tot

    def p_(v, mini=2):                                 # probabilité en décimal, zéros inutiles retirés
        for dec in range(mini, 5):
            if abs(round(v, dec) - v) < 1e-9:
                break
        return fmt(v, lg, dec).replace(",", "{,}")

    W, H = x1 - x0, y1 - y0
    xr, x1n, x2n = x0 + 50, x0 + 0.16 * W, x0 + 0.34 * W
    ym = y0 + H / 2
    pas = (H - 60) / (2 * k)
    yf = [y0 + 30 + pas * (j + 0.5) for j in range(2 * k)]       # feuilles
    yc = [(yf[2 * i] + yf[2 * i + 1]) / 2 for i in range(k)]     # classes
    t_ev = ev
    t_non = mots(lg, "pas de ", "no ") + ev

    racine = mn.Dot(o.px(xr, ym), radius=o.lg_px(12), color=ENCRE)
    b1, l1, n1 = [], [], []
    for i in range(k):
        b1.append(mn.Line(o.px(xr, ym), o.px(x1n, yc[i]), color=ENCRE, stroke_width=TRAIT - 1))
        lab = o.formule(p_(pw[i]), taille=42, couleur=BLEU)
        sg = 1 if yc[i] > ym + 1 else -1
        lab.move_to(o.px((xr + x1n) / 2 - 26, (ym + yc[i]) / 2 + sg * 30))
        l1.append(lab)
        n1.append(o.carte(o.texte(cl[i]["nom"], 34), marge=12, bord=4).move_to(o.px(x1n + 70, yc[i])))
    b2, l2, n2 = [], [], []
    for i in range(k):
        xa = x1n + 70 + n1[i].width / o.u / 2
        for s_, (v, nom) in enumerate(((tx[i], t_ev), (1 - tx[i], t_non))):
            yy = yf[2 * i + s_]
            col = ALERTE if s_ == 0 else GRIS
            b2.append(mn.Line(o.px(xa, yc[i]), o.px(x2n, yy), color=col, stroke_width=TRAIT - 2))
            lab = o.formule(p_(v), taille=36, couleur=col)
            sg = 1 if yy > yc[i] else -1
            lab.move_to(o.px((xa + x2n) / 2 - 22, (yc[i] + yy) / 2 + sg * 26))
            l2.append(lab)
            n2.append(o.texte(nom, 28, col).move_to(o.px(x2n + 20, yy)).align_to(o.px(x2n + 20, 0), mn.LEFT))
    prods = []
    xp = x2n + 30 + max(m.width for m in n2) / o.u
    for i in range(k):
        f = o.formule(rf"{p_(pw[i])}\times {p_(tx[i])}={p_(jo[i])}", taille=36, couleur=ALERTE)
        f.move_to(o.px(xp + 20, yf[2 * i])).align_to(o.px(xp + 20, 0), mn.LEFT)
        prods.append(f)
    xd = xp + 40 + max(m.width for m in prods) / o.u
    somme = "+".join(p_(j) for j in jo)
    e_tot = o.formule(rf"P(S)={somme}={p_(tot)}", taille=52)
    e_tot_t = o.texte(mots(lg, "probabilités totales", "total probability"), 32, ENCRE)
    bayes = o.formule(rf"P(\mathrm{{{cl[cible]['court']}}}\mid S)=\dfrac{{{p_(jo[cible])}}}{{{p_(tot)}}}={p_(post, 4)}",
                      taille=54)
    pc = fmt(100 * post, lg, 2)
    bayes_t = o.texte((pc + " %") if lg == "fr" else (pc + "%"), 40, ENCRE)
    carte = o.carte(mn.VGroup(bayes, bayes_t).arrange(mn.DOWN, buff=o.lg_px(14)), fond=OR)
    larg = o.lg_px(x1 - xd - 20)
    for m in (e_tot, carte):
        if m.width > larg:
            m.scale(larg / m.width)
    e_tot.move_to(o.px(xd + (x1 - xd) / 2, y0 + 0.30 * H))
    e_tot_t.next_to(e_tot, mn.DOWN, buff=o.lg_px(12))
    carte.move_to(o.px(xd + (x1 - xd) / 2, y0 + 0.68 * H))
    for m in (*prods, e_tot, e_tot_t, carte, *n2):
        o.dans_zone(m)

    def e_poids():
        return o.Suite([[mn.FadeIn(racine, scale=1.5)], [mn.Create(b) for b in b1] + [mn.FadeIn(n) for n in n1],
                        [mn.Write(l_) for l_ in l1]])

    def e_taux():
        return o.Suite([[mn.Create(b) for b in b2], [mn.FadeIn(n) for n in n2] + [mn.Write(l_) for l_ in l2]])

    def e_produits():
        return o.Suite([[mn.Write(f)] for f in prods] + [[mn.Write(e_tot), mn.FadeIn(e_tot_t)]])

    def e_bayes():
        halo = mn.SurroundingRectangle(prods[cible], color=OR, stroke_width=TRAIT, buff=o.lg_px(8))
        return o.Suite([[mn.Create(halo)], [mn.FadeIn(carte, scale=1.1)]])

    return [e_poids, e_taux, e_produits, e_bayes]


def binomiale_poisson(o, d):
    """Nombre de sinistres d'un portefeuille : barres de la binomiale (n, p), puis de la Poisson de même moyenne
    lambda = n p, côte à côte pour k = 0 … kmax ; enfin comparaison de P(0 sinistre) et P(au moins 1)."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    n, p = int(d["n"]), d["p"] / 100
    km = int(d.get("kmax", 5))
    lam = n * p
    bi = [math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(km + 1)]
    po = [math.exp(-lam) * lam ** k / math.factorial(k) for k in range(km + 1)]

    def d4(v):
        return fmt(v, lg, 4).replace(",", "{,}")

    W = x1 - x0
    xg = x0 + 0.60 * W                                   # séparation graphique / colonne de droite
    R = Repere(o, x0 + 110, y0 + 110, xg - 40, y1 - 130)
    hi = max(bi + po)
    pas = pas_joli(hi, 4)
    hi_ax = math.ceil(hi / pas) * pas
    slot = (R.x1 - R.x0) / (km + 1)
    bw = slot * 0.36
    cx = [R.x0 + slot * (k + 0.5) for k in range(km + 1)]
    gx = mn.VGroup()
    for k in range(km + 1):
        gx.add(o.texte(str(k), 30).move_to(o.px(cx[k], R.y1 + 34)))
    gx.add(o.texte(mots(lg, "nombre de sinistres k", "number of claims k"), 28, GRIS)
           .move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 80)))
    dec = 2 if pas < 0.1 else 1
    gy = R.graduation(0, hi_ax, pas, lg, "gauche", dec=dec, taille=26)

    def barres(vals, dx, coul):
        g = []
        for k, v in enumerate(vals):
            h = max(2.0, R.y1 - R.y(v, 0, hi_ax))
            g.append(mn.Rectangle(width=o.lg_px(bw), height=o.lg_px(h), color=ENCRE, stroke_width=4,
                                  fill_color=coul, fill_opacity=1).move_to(o.px(cx[k] + dx, R.y1 - h / 2)))
        return g
    bb, bp = barres(bi, -bw / 2, BLEU), barres(po, bw / 2, OR)
    leg_b = o.formule(rf"\mathrm{{Bin}}({n};\,{fmt(p, lg, 2).replace(',', '{,}')})" if lg == "fr"
                      else rf"\mathrm{{Bin}}({n},\,{fmt(p, lg, 2)})", taille=34, couleur=BLEU)
    leg_p = o.formule(rf"\mathrm{{Poisson}}(\lambda={fmt(lam, lg, 2 if lam % 1 else 0).replace(',', '{,}')})",
                      taille=34, couleur=ALERTE)
    leg_b.move_to(o.px(R.x1 - 10, R.y0 - 50)).align_to(o.px(R.x1, 0), mn.RIGHT)
    leg_p.next_to(leg_b, mn.DOWN, buff=o.lg_px(10)).align_to(leg_b, mn.RIGHT)

    xc = xg + (x1 - xg) / 2
    larg = o.lg_px(x1 - xg - 30)

    def ajuste(m):
        if m.width > larg:
            m.scale(larg / m.width)
        return m
    fb = ajuste(o.formule(rf"P(X=k)=\binom{{{n}}}{{k}}\,{d4(p).rstrip('0').rstrip(',{}')}^{{k}}\,"
                          rf"{d4(1 - p).rstrip('0').rstrip(',{}')}^{{{n}-k}}", taille=48, couleur=BLEU))
    fp = ajuste(o.formule(rf"P(N=k)=e^{{-{fmt(lam, lg, 2 if lam % 1 else 0).replace(',', '{,}')}}}\,"
                          rf"\dfrac{{{fmt(lam, lg, 2 if lam % 1 else 0).replace(',', '{,}')}^{{k}}}}{{k!}}",
                          taille=48, couleur=ALERTE))
    tb = ajuste(o.formule(rf"P(X=0)={d4(bi[0])}\quad P(X=1)={d4(bi[1])}", taille=40, couleur=BLEU))
    tp = ajuste(o.formule(rf"P(N=0)={d4(po[0])}\quad P(N=1)={d4(po[1])}", taille=40, couleur=ALERTE))
    cb = ajuste(o.formule(rf"P(X\geq 1)=1-{d4(bi[0])}={d4(1 - bi[0])}", taille=44, couleur=BLEU))
    cp = ajuste(o.formule(rf"P(N\geq 1)=1-{d4(po[0])}={d4(1 - po[0])}", taille=44, couleur=ALERTE))
    ecart = abs(bi[0] - po[0])
    ce = o.texte(mots(lg, f"écart : {fmt(100 * ecart, lg, 2)} point" + ("s" if ecart >= 0.02 else ""),
                      f"gap: {fmt(100 * ecart, lg, 2)} percentage points"), 32, ENCRE)
    carte = o.carte(mn.VGroup(cb, cp, ce).arrange(mn.DOWN, buff=o.lg_px(14)), fond=OR)
    ajuste(carte)
    fb.move_to(o.px(xc, y0 + 0.10 * (y1 - y0)))
    tb.next_to(fb, mn.DOWN, buff=o.lg_px(16))
    fp.move_to(o.px(xc, y0 + 0.40 * (y1 - y0)))
    tp.next_to(fp, mn.DOWN, buff=o.lg_px(16))
    carte.move_to(o.px(xc, y0 + 0.78 * (y1 - y0)))
    for m in (fb, tb, fp, tp, carte, leg_b, leg_p):
        o.dans_zone(m)

    def e_axes():
        return [mn.Create(R.axes()), mn.FadeIn(gx), mn.FadeIn(gy)]

    def e_binomiale():
        return o.Suite([[mn.Write(fb), mn.FadeIn(leg_b)],
                        [mn.LaggedStart(*[mn.GrowFromEdge(b, mn.DOWN) for b in bb], lag_ratio=0.2)],
                        [mn.Write(tb)]])

    def e_poisson():
        return o.Suite([[mn.Write(fp), mn.FadeIn(leg_p)],
                        [mn.LaggedStart(*[mn.GrowFromEdge(b, mn.DOWN) for b in bp], lag_ratio=0.2)],
                        [mn.Write(tp)]])

    def e_comparer():
        halo = mn.SurroundingRectangle(mn.VGroup(bb[0], bp[0]), color=ALERTE, stroke_width=TRAIT, buff=o.lg_px(8))
        return o.Suite([[mn.Create(halo)], [mn.FadeIn(carte, scale=1.1)]])

    return [e_axes, e_binomiale, e_poisson, e_comparer]


# ---------------------------------------------------------------- densité, survie et queue : exponentielle contre Pareto
def densite_survie(o, d):
    """Montant d'un sinistre : densité exponentielle de moyenne theta, aire à droite d'un seuil = probabilité de le
    dépasser ; avec `pareto` (theta, alpha), densité de Pareto (Lomax) superposée et sa queue ; enfin une carte qui
    compare les deux lois loin dans la queue (`seuil_queue`), ou, sans Pareto, le quantile au `niveau` donné."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    th = float(d["moyenne"])
    s = float(d["seuil"])
    par = d.get("pareto")
    niv = float(d.get("niveau", 99)) / 100
    qv = -th * math.log(1 - niv)
    xm = float(d.get("xmax", 4 * th if par else max(4 * th, 1.15 * qv)))

    def f_exp(x):
        return math.exp(-x / th) / th

    def S_exp(x):
        return math.exp(-x / th)
    if par:
        tp, al = float(par["theta"]), float(par["alpha"])

        def f_par(x):
            return al * tp ** al / (tp + x) ** (al + 1)

        def S_par(x):
            return (tp / (tp + x)) ** al

    def num(v, dec):
        return fmt(v, lg, dec).replace(",", "{,}").replace(" ", r"\,")

    W = x1 - x0
    xg = x0 + 0.58 * W
    R = Repere(o, x0 + 70, y0 + 120, xg - 50, y1 - 130)
    hi = max(f_exp(0), f_par(0) if par else 0) * 1.12

    def X(v):
        return R.x0 + v / xm * (R.x1 - R.x0)

    def Y(v):
        return R.y(v, 0, hi)

    pas = pas_joli(xm, 4)
    gx = mn.VGroup()
    k = 0
    while k * pas <= xm + 1e-9:
        v = k * pas
        gx.add(mn.Line(o.px(X(v), R.y1), o.px(X(v), R.y1 + 14), color=ENCRE, stroke_width=4))
        gx.add(o.texte(fmt(v, lg, 0), 26).move_to(o.px(X(v), R.y1 + 38)))
        k += 1
    gx.add(o.texte(mots(lg, "montant x (€)", "amount x (€)"), 28, GRIS).move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 84)))
    gy = o.texte(mots(lg, "densité f(x)", "density f(x)"), 28, GRIS).move_to(o.px(R.x0 + 110, R.y0 - 40))

    def courbe(fn, coul):
        pts = [o.px(X(xm * i / 160), Y(fn(xm * i / 160))) for i in range(161)]
        return mn.VMobject(color=coul, stroke_width=TRAIT).set_points_as_corners(pts)

    def aire(fn, coul):
        n = 80
        pts = [o.px(X(s), R.y1)] + [o.px(X(s + (xm - s) * i / n), Y(fn(s + (xm - s) * i / n))) for i in range(n + 1)]
        pts.append(o.px(X(xm), R.y1))
        return mn.Polygon(*pts, color=coul, stroke_width=0, fill_color=coul, fill_opacity=0.6)

    ce = courbe(f_exp, BLEU)
    ae = aire(f_exp, BLEU)
    ligne_s = mn.DashedLine(o.px(X(s), R.y1), o.px(X(s), R.y0 + 20), color=ENCRE, stroke_width=4)
    et_s = o.texte(mots(lg, f"seuil {fmt(s, lg, 0)} €", f"threshold €{fmt(s, lg, 0)}"), 28, ENCRE)
    et_s.move_to(o.px(X(s), R.y0)).shift(mn.RIGHT * et_s.width / 2)

    xc = xg + (x1 - xg) / 2
    larg = o.lg_px(x1 - xg - 30)

    def ajuste(m):
        if m.width > larg:
            m.scale(larg / m.width)
        return m
    t_th = num(th, 0)
    fe = ajuste(o.formule(rf"f(x)=\dfrac{{1}}{{{t_th}}}\,e^{{-x/{t_th}}}", taille=46, couleur=BLEU))
    ve = ajuste(o.formule(rf"P(X>{num(s, 0)})=e^{{-{num(s, 0)}/{t_th}}}={num(S_exp(s), 4)}", taille=40, couleur=BLEU))
    fe.move_to(o.px(xc, y0 + 0.10 * (y1 - y0)))
    ve.next_to(fe, mn.DOWN, buff=o.lg_px(18))
    objets = [fe, ve, et_s]
    if par:
        cp = courbe(f_par, ALERTE)
        ap = aire(f_par, ALERTE)
        t_tp = num(tp, 0)
        fp = ajuste(o.formule(rf"S(x)=\left(\dfrac{{{t_tp}}}{{{t_tp}+x}}\right)^{{{num(al, 0 if al % 1 == 0 else 1)}}}",
                              taille=46, couleur=ALERTE))
        vp = ajuste(o.formule(rf"P(X>{num(s, 0)})={num(S_par(s), 4)}", taille=40, couleur=ALERTE))
        fp.move_to(o.px(xc, y0 + 0.40 * (y1 - y0)))
        vp.next_to(fp, mn.DOWN, buff=o.lg_px(18))
        q = float(d.get("seuil_queue", 10 * th))
        ratio = S_par(q) / S_exp(q)
        c0 = o.texte(mots(lg, f"Au-delà de {fmt(q, lg, 0)} € :", f"Above €{fmt(q, lg, 0)}:"), 32, ENCRE)
        c1 = o.formule(rf"\mathrm{{Exp}}\,:\ {num(100 * S_exp(q), 4)}\,\%", taille=46, couleur=BLEU)
        c2 = o.formule(rf"\mathrm{{Pareto}}\,:\ {num(100 * S_par(q), 2)}\,\%", taille=46, couleur=ALERTE)
        c3 = o.texte(mots(lg, f"environ {fmt(ratio, lg, 0)} fois plus fréquent !",
                          f"about {fmt(ratio, lg, 0)} times more frequent!"), 32, ENCRE)
        carte = ajuste(o.carte(mn.VGroup(c0, c1, c2, c3).arrange(mn.DOWN, buff=o.lg_px(14)), fond=OR))
        objets += [fp, vp]
    else:
        c1 = o.formule(rf"q_{{{num(niv, 2)}}}=-{t_th}\,\ln({num(1 - niv, 2)})", taille=40, couleur=BLEU)
        c2 = o.formule(rf"q_{{{num(niv, 2)}}}={num(qv, 2)}", taille=44, couleur=ENCRE)
        carte = ajuste(o.carte(mn.VGroup(c1, c2).arrange(mn.DOWN, buff=o.lg_px(14)), fond=OR))
        ligne_q = mn.DashedLine(o.px(X(min(qv, xm)), R.y1), o.px(X(min(qv, xm)), R.y0 + 90), color=ALERTE,
                                stroke_width=4)
        et_q = o.formule(rf"q_{{{num(niv, 2)}}}", taille=40, couleur=ALERTE).move_to(o.px(X(min(qv, xm)), R.y0 + 60))
    carte.move_to(o.px(xc, y0 + 0.78 * (y1 - y0)))
    for m in objets + [carte]:
        o.dans_zone(m)

    def e_axes():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gx), mn.FadeIn(gy)], [mn.Write(fe), mn.Create(ce)]])

    def e_aire():
        return o.Suite([[mn.Create(ligne_s), mn.FadeIn(et_s)], [mn.FadeIn(ae)], [mn.Write(ve)]])

    def e_pareto():
        return o.Suite([[mn.Write(fp), mn.Create(cp)], [mn.FadeIn(ap)], [mn.Write(vp)]])

    def e_carte():
        return o.Suite([[mn.FadeIn(carte, scale=1.1)]])

    def e_quantile():
        return o.Suite([[mn.Create(ligne_q), mn.FadeIn(et_q)], [mn.FadeIn(carte, scale=1.1)]])

    return [e_axes, e_aire, e_pareto, e_carte] if par else [e_axes, e_aire, e_quantile]


# ---------------------------------------------------------------- médiane et moyenne : le milieu et le point d'équilibre
def _dec(v: float) -> int:
    for k in (0, 1, 2):
        if abs(v - round(v, k)) < 1e-9:
            return k
    return 2


def mediane_moyenne(o, d):
    """Valeurs rangées (rangs), médiane trouvée en barrant les extrêmes deux à deux, moyenne comme point d'équilibre
    d'une balance ; puis, si `aberrante` est donnée, la plus grande valeur s'envole : la moyenne glisse, la médiane
    ne bouge pas."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    v = sorted(d["valeurs"])
    n = len(v)
    ab = d.get("aberrante")
    unite = d.get("unite", "")
    nom = d.get("nom", "x")
    num = lambda x: fmt(x, lg, _dec(x))                                     # noqa: E731
    tex = lambda x: num(x).replace(",", "{,}").replace(" ", r"\ ")          # noqa: E731
    med = (v[(n - 1) // 2] + v[n // 2]) / 2
    moy = sum(v) / n
    # -- rangée des valeurs rangées, avec leur rang
    w = min(150, (x1 - x0 - 80) / n)
    cy = y0 + 110
    cxs = [x0 + 40 + w * (i + 0.5) + ((x1 - x0 - 80) - n * w) / 2 for i in range(n)]
    cartes, rangs = [], []
    for i in range(n):
        c = mn.RoundedRectangle(corner_radius=o.lg_px(12), width=o.lg_px(w - 16), height=o.lg_px(84), color=ENCRE,
                                stroke_width=5, fill_color=BLANC, fill_opacity=1).move_to(o.px(cxs[i], cy))
        t = o.texte(num(v[i]), 34).move_to(c)
        if t.width > c.width * 0.86:
            t.scale_to_fit_width(c.width * 0.86)
        cartes.append(mn.VGroup(c, t))
        rangs.append(o.texte(str(i + 1), 24, GRIS).move_to(o.px(cxs[i], cy - 74)))
    # -- axe horizontal (balance)
    hi = max(v[-1], ab or v[-1])
    lo = v[0]
    marge = (hi - lo) * 0.08 or 1
    ax0, ax1 = x0 + 90, x1 - 90
    ay = y0 + (y1 - y0) * 0.62
    X = lambda val: ax0 + (val - (lo - marge)) / ((hi + marge) - (lo - marge)) * (ax1 - ax0)   # noqa: E731
    axe = mn.Line(o.px(ax0, ay), o.px(ax1, ay), color=ENCRE, stroke_width=TRAIT + 4)
    pas = pas_joli(hi - lo + 2 * marge, 6)
    gx = mn.VGroup()
    k0 = math.ceil((lo - marge) / pas)
    while k0 * pas <= hi + marge:
        val = k0 * pas
        gx.add(mn.Line(o.px(X(val), ay), o.px(X(val), ay + 14), color=ENCRE, stroke_width=4),
               o.texte(num(round(val, 6)), 24, GRIS).move_to(o.px(X(val), ay + 58)))
        k0 += 1
    ut = o.texte(unite, 24, GRIS).move_to(o.px(ax1, ay + 96))
    o.dans_zone(ut)
    pts, places = [], []
    def hauteur(xp):
        k = sum(1 for q in places if abs(q - xp) < 36)
        places.append(xp)
        return ay - 26 - 40 * k
    for i in range(n):
        pts.append(mn.Dot(o.px(X(v[i]), hauteur(X(v[i]))), radius=o.lg_px(17), color=BLEU).set_z_index(4))
    # -- médiane
    barres = []
    for i in range(n // 2 if n % 2 else n // 2 - 1):
        for j in (i, n - 1 - i):
            barres.append(mn.Line(cartes[j].get_corner(mn.DL), cartes[j].get_corner(mn.UR), color=ALERTE, stroke_width=TRAIT))
    milieu = [cartes[(n - 1) // 2]] if n % 2 else [cartes[n // 2 - 1], cartes[n // 2]]
    cadre = mn.SurroundingRectangle(mn.VGroup(*milieu), color=OR, stroke_width=TRAIT + 2, buff=o.lg_px(8))
    me_lig = mn.DashedLine(o.px(X(med), ay - 170), o.px(X(med), ay + 4), color=ALERTE, stroke_width=TRAIT)
    me_txt = o.formule(rf"Me={tex(med)}", couleur=ALERTE, taille=50).next_to(me_lig, mn.UP, buff=o.lg_px(8))
    o.dans_zone(me_txt)
    if n % 2 == 0:
        calc = o.formule(rf"Me=\dfrac{{{tex(v[n // 2 - 1])}+{tex(v[n // 2])}}}{{2}}={tex(med)}", couleur=ALERTE, taille=52)
    else:
        calc = o.formule(rf"Me=x_{{({(n + 1) // 2})}}={tex(med)}", couleur=ALERTE, taille=52)
    calc.move_to(o.px((x0 + x1) / 2, cy + 105))
    o.dans_zone(calc)
    # -- moyenne : pivot de la balance
    def pivot(val):
        return mn.Triangle(color=ENCRE, stroke_width=5, fill_color=BLEU, fill_opacity=1).scale(o.lg_px(24)) \
            .move_to(o.px(X(val), ay + 22)).set_z_index(3)
    piv = pivot(moy)
    mo_txt = o.formule(rf"\bar {nom}={tex(round(moy, 2))}", couleur=BLEU, taille=50).next_to(piv, mn.DOWN, buff=o.lg_px(52))
    o.dans_zone(mo_txt)

    def e1():
        return o.Suite([[mn.LaggedStart(*[mn.FadeIn(c, shift=mn.DOWN * 0.2) for c in cartes], lag_ratio=0.15),
                         mn.FadeIn(mn.VGroup(*rangs))],
                        [mn.Create(axe), mn.FadeIn(gx), mn.FadeIn(ut)],
                        [mn.LaggedStart(*[mn.TransformFromCopy(cartes[i][1], pts[i]) for i in range(n)], lag_ratio=0.12)]])

    def e2():
        temps = [[mn.Create(barres[2 * i]), mn.Create(barres[2 * i + 1])] for i in range(len(barres) // 2)]
        temps += [[mn.Create(cadre)], [mn.Write(calc)], [mn.Create(me_lig), mn.FadeIn(me_txt)]]
        return o.Suite(temps)

    def e3():
        return o.Suite([[mn.FadeIn(piv, shift=mn.UP * 0.3)], [mn.Write(mo_txt)]])

    if ab is None:
        res = o.carte(o.formule(rf"Me={tex(med)}\qquad \bar {nom}={tex(round(moy, 2))}", taille=60), fond=OR)
        res.move_to(o.px((x0 + x1) / 2, y1 - 60))
        o.dans_zone(res)

        def e4():
            return [mn.FadeIn(res, scale=1.2)]
        return [e1, e2, e3, e4]

    v2 = v[:-1] + [ab]
    moy2 = sum(v2) / n
    piv2 = pivot(moy2)
    mo2 = o.formule(rf"\bar {nom}={tex(round(moy2, 2))}", couleur=BLEU, taille=50).next_to(piv2, mn.DOWN, buff=o.lg_px(52))
    o.dans_zone(mo2)
    t_ab = o.texte(num(ab), 34, ALERTE).move_to(cartes[-1][1])
    if t_ab.width > cartes[-1][0].width * 0.86:
        t_ab.scale_to_fit_width(cartes[-1][0].width * 0.86)
    places.pop()
    p2 = mn.Dot(o.px(X(ab), hauteur(X(ab))), radius=o.lg_px(17), color=ALERTE).set_z_index(4)
    fleche = mn.Arrow(o.px(X(moy), ay + 190), o.px(X(moy2), ay + 190), color=BLEU, stroke_width=TRAIT, buff=0)
    note = o.carte(o.texte(mots(lg, "Me ne bouge pas", "Me does not move"), 32, ALERTE), fond=BLANC)
    note.next_to(me_txt, mn.RIGHT, buff=o.lg_px(24))
    o.dans_zone(note)

    def e4():
        return o.Suite([[mn.Transform(cartes[-1][1], t_ab), mn.Transform(pts[-1], p2)],
                        [mn.Transform(piv, piv2), mn.Transform(mo_txt, mo2), mn.GrowArrow(fleche)],
                        [mn.Indicate(me_txt, color=ALERTE), mn.FadeIn(note)]])

    return [e1, e2, e3, e4]


# ---------------------------------------------------------------- loi des grands nombres : la moyenne se stabilise
def grands_nombres(o, d):
    """Portefeuille de n contrats, chacun sinistré avec la probabilité p (en %) pour un coût c : coût moyen par contrat
    observé quand on ajoute les contrats un à un (abscisse logarithmique), qui se rapproche de p c ; puis l'entonnoir
    p c ± 2 sigma / racine de n et une carte des écarts-types de la moyenne."""
    import random
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    p, c, n = d["probabilite"] / 100, float(d["cout"]), int(d["n"])
    mu = p * c
    sig = c * math.sqrt(p * (1 - p))
    rng = random.Random(int(d.get("graine", 7)))
    cum, moy = 0.0, []
    for k in range(1, n + 1):
        cum += c if rng.random() < p else 0.0
        moy.append(cum / k)
    ymax = 4 * mu
    W = x1 - x0
    xg = x0 + 0.66 * W
    R = Repere(o, x0 + 150, y0 + 110, xg - 30, y1 - 130)
    L = math.log10(n)

    def X(k):
        return R.x0 + math.log10(k) / L * (R.x1 - R.x0)

    def Y(v):
        return R.y(min(max(v, 0), ymax), 0, ymax)

    gx = mn.VGroup()
    for e in range(int(L) + 1):
        k = 10 ** e
        gx.add(mn.Line(o.px(X(k), R.y1), o.px(X(k), R.y1 + 14), color=ENCRE, stroke_width=4))
        gx.add(o.texte(fmt(k, lg, 0), 26).move_to(o.px(X(k), R.y1 + 38)))
    gx.add(o.texte(mots(lg, "nombre de contrats n", "number of policies n"), 28, GRIS)
           .move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 84)))
    gy = R.graduation(0, ymax, pas_joli(ymax, 4), lg, "gauche", taille=26)
    ety = o.texte(mots(lg, "coût moyen par contrat (€)", "average cost per policy (€)"), 28, GRIS)
    ety.move_to(o.px(R.x0 + 200, R.y0 - 50))
    ligne_mu = mn.DashedLine(o.px(R.x0, Y(mu)), o.px(R.x1, Y(mu)), color=OR, stroke_width=TRAIT)
    et_mu = o.formule(rf"p\,c={fmt(mu, lg, 0)}", taille=40, couleur=OR).move_to(o.px(X(max(2, round(n ** 0.12))), Y(mu) - 34))
    idx = sorted({min(n, max(1, round(10 ** (L * i / 400)))) for i in range(401)})
    chemin = mn.VMobject(color=BLEU, stroke_width=5).set_points_as_corners([o.px(X(k), Y(moy[k - 1])) for k in idx])
    k0 = max(2, math.ceil((2 * sig / mu) ** 2), math.ceil((2 * sig / (ymax - mu)) ** 2))
    ks = sorted({round(10 ** (math.log10(k0) + (L - math.log10(k0)) * i / 120)) for i in range(121)})
    haut = mn.VMobject(color=ALERTE, stroke_width=4).set_points_as_corners(
        [o.px(X(k), Y(mu + 2 * sig / math.sqrt(k))) for k in ks])
    bas = mn.VMobject(color=ALERTE, stroke_width=4).set_points_as_corners(
        [o.px(X(k), Y(mu - 2 * sig / math.sqrt(k))) for k in ks])
    et_f = o.formule(r"p\,c\pm 2\,\dfrac{\sigma}{\sqrt{n}}", taille=36, couleur=ALERTE)
    et_f.next_to(haut.get_start(), mn.UP, buff=o.lg_px(10))

    xc = xg + (x1 - xg) / 2
    larg = o.lg_px(x1 - xg - 30)
    lignes = [o.formule(rf"\sigma={fmt(sig, lg, 2).replace(',', '{,}').replace(' ', r'\,')}", taille=40, couleur=ENCRE)]
    for e in range(2, int(L) + 1):
        k = 10 ** e
        lignes.append(o.formule(rf"n={fmt(k, lg, 0).replace(',', '{,}').replace(' ', r'\,')}:\ \dfrac{{\sigma}}{{\sqrt{{n}}}}="
                                rf"{fmt(sig / math.sqrt(k), lg, 2).replace(',', '{,}').replace(' ', r'\,')}",
                                taille=38, couleur=ALERTE))
    carte = o.carte(mn.VGroup(*lignes).arrange(mn.DOWN, buff=o.lg_px(16)), fond=BLANC)
    if carte.width > larg:
        carte.scale(larg / carte.width)
    carte.move_to(o.px(xc, (y0 + y1) / 2))
    o.dans_zone(carte)
    o.dans_zone(et_mu)

    def e_axes():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gx), mn.FadeIn(gy), mn.FadeIn(ety)],
                        [mn.Create(ligne_mu), mn.Write(et_mu)]])

    def e_chemin():
        return [mn.Create(chemin, run_time=4)]

    def e_entonnoir():
        return o.Suite([[mn.Create(haut), mn.Create(bas)], [mn.Write(et_f)]])

    def e_carte():
        return [mn.FadeIn(carte, scale=1.1)]

    return [e_axes, e_chemin, e_entonnoir, e_carte]


# ---------------------------------------------------------------- charge totale : Poisson composé et loi normale
def charge_totale(o, d):
    """Charge totale S = X1 + … + XN d'un portefeuille (N de Poisson de moyenne `frequence`, sévérité exponentielle
    de moyenne `exponentielle` ou discrète `valeurs` / `probabilites`) : histogramme de `simulations` années simulées,
    espérance et écart-type, courbe normale de même moyenne et de même variance, aire au-delà du `seuil`."""
    import random
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    lam = float(d["frequence"])
    if "exponentielle" in d:
        th = float(d["exponentielle"])
        ex, ex2 = th, 2 * th * th
        tirage = lambda r: r.expovariate(1 / th)                                   # noqa: E731
    else:
        vals, prs = [float(v) for v in d["valeurs"]], [float(q) for q in d["probabilites"]]
        ex = sum(v * q for v, q in zip(vals, prs))
        ex2 = sum(v * v * q for v, q in zip(vals, prs))
        tirage = lambda r: r.choices(vals, prs)[0]                                  # noqa: E731
    es, sd = lam * ex, math.sqrt(lam * ex2)
    s = float(d["seuil"])
    rng = random.Random(int(d.get("graine", 5)))
    nsim = int(d.get("simulations", 4000))
    sims = []
    for _ in range(nsim):
        n, temps = 0, rng.expovariate(lam)
        while temps < 1:
            n += 1
            temps += rng.expovariate(lam)
        sims.append(sum(tirage(rng) for _ in range(n)))
    lo, hi = max(0.0, es - 4 * sd), es + 4 * sd
    nb = 32
    largeur = (hi - lo) / nb
    comptes = [0] * nb
    for v in sims:
        k = int((v - lo) / largeur)
        if 0 <= k < nb:
            comptes[k] += 1
    dens = [c / (nsim * largeur) for c in comptes]
    phi = lambda x: math.exp(-0.5 * ((x - es) / sd) ** 2) / (sd * math.sqrt(2 * math.pi))   # noqa: E731
    ymax = max(max(dens), phi(es)) * 1.15
    W = x1 - x0
    xg = x0 + 0.64 * W
    R = Repere(o, x0 + 70, y0 + 90, xg - 30, y1 - 130)

    def X(v):
        return R.x0 + (v - lo) / (hi - lo) * (R.x1 - R.x0)

    def Y(v):
        return R.y(min(v, ymax), 0, ymax)

    num = lambda x, k=0: fmt(x, lg, k).replace(",", "{,}").replace(" ", r"\,")          # noqa: E731
    barres = mn.VGroup()
    for k, h in enumerate(dens):
        if h <= 0:
            continue
        a, b = X(lo + k * largeur), X(lo + (k + 1) * largeur)
        r = mn.Rectangle(width=o.lg_px(b - a), height=max(o.lg_px(R.y1 - Y(h)), 1e-3), color=ENCRE, stroke_width=2,
                         fill_color=BLEU, fill_opacity=0.55)
        r.move_to(o.px((a + b) / 2, (R.y1 + Y(h)) / 2))
        barres.add(r)
    pas = pas_joli(hi - lo, 4)
    gx = mn.VGroup()
    v = math.ceil(lo / pas) * pas
    while v <= hi:
        gx.add(mn.Line(o.px(X(v), R.y1), o.px(X(v), R.y1 + 14), color=ENCRE, stroke_width=4))
        gx.add(o.texte(fmt(v, lg, 0), 24).move_to(o.px(X(v), R.y1 + 36)))
        v += pas
    gx.add(o.texte(mots(lg, f"charge totale S (€), {fmt(nsim, lg, 0)} années simulées",
                        f"aggregate loss S (€), {fmt(nsim, lg, 0)} simulated years"), 26, GRIS)
           .move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 80)))
    ligne_e = mn.DashedLine(o.px(X(es), R.y1), o.px(X(es), R.y0), color=OR, stroke_width=TRAIT)
    et_e = o.formule(rf"E[S]={num(es)}", taille=42, couleur=OR).move_to(o.px(X(es), R.y0 - 28))
    fleche = mn.DoubleArrow(o.px(X(es) + 6, R.y0 + 150), o.px(X(es + sd), R.y0 + 150), color=ENCRE, stroke_width=4, buff=0,
                            tip_length=o.lg_px(18))
    et_sd = o.formule(rf"\sigma_S={num(sd)}", taille=38, couleur=ENCRE)
    et_sd.move_to(o.px(X(es + sd) + 20, R.y0 + 110)).shift(mn.RIGHT * et_sd.width / 2)
    pts = [o.px(X(lo + (hi - lo) * i / 160), Y(phi(lo + (hi - lo) * i / 160))) for i in range(161)]
    cloche = mn.VMobject(color=ALERTE, stroke_width=TRAIT).set_points_as_corners(pts)
    xs_ = min(max(s, lo), hi)
    aire = mn.Polygon(*([o.px(X(xs_), R.y1)] + [o.px(X(xs_ + (hi - xs_) * i / 80), Y(phi(xs_ + (hi - xs_) * i / 80)))
                                               for i in range(81)] + [o.px(X(hi), R.y1)]),
                      color=ALERTE, stroke_width=0, fill_color=ALERTE, fill_opacity=0.6)
    ligne_s = mn.DashedLine(o.px(X(xs_), R.y1), o.px(X(xs_), R.y0 + 250), color=ENCRE, stroke_width=4)
    et_s = o.formule(num(s), taille=36, couleur=ENCRE).move_to(o.px(X(xs_), R.y0 + 225))
    z = (s - es) / sd
    p_norm = 0.5 * math.erfc(z / math.sqrt(2))
    p_sim = sum(v > s for v in sims) / nsim
    xc = xg + (x1 - xg) / 2
    larg = o.lg_px(x1 - xg - 30)

    def ajuste(m):
        if m.width > larg:
            m.scale(larg / m.width)
        return m
    l1 = o.formule(rf"z=\dfrac{{{num(s)}-{num(es)}}}{{{num(sd)}}}={num(z, 2)}", taille=46, couleur=ENCRE)
    l2 = o.formule(rf"P(S>{num(s)})\approx {num(100 * p_norm, 2)}\,\%", taille=48, couleur=ALERTE)
    l3 = o.texte(mots(lg, f"simulation : {fmt(100 * p_sim, lg, 1)} %", f"simulation: {fmt(100 * p_sim, lg, 1)}%"), 30, BLEU)
    carte = ajuste(o.carte(mn.VGroup(l1, l2, l3).arrange(mn.DOWN, buff=o.lg_px(16)), fond=BLANC))
    carte.move_to(o.px(xc, (y0 + y1) / 2))
    leg = o.texte(mots(lg, "loi normale de même moyenne et variance", "normal curve, same mean and variance"), 26, ALERTE)
    ajuste(leg).move_to(o.px(xc, y0 + 60))
    for m in (carte, leg, et_e):
        o.dans_zone(m)

    def e_hist():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gx)],
                        [mn.LaggedStart(*[mn.GrowFromEdge(b, mn.DOWN) for b in barres], lag_ratio=0.06, run_time=3)]])

    def e_moments():
        return o.Suite([[mn.Create(ligne_e), mn.Write(et_e)], [mn.GrowFromCenter(fleche), mn.Write(et_sd)]])

    def e_cloche():
        return o.Suite([[mn.Create(cloche, run_time=2.5)], [mn.FadeIn(leg)]])

    def e_queue():
        return o.Suite([[mn.Create(ligne_s), mn.Write(et_s), mn.FadeIn(aire)], [mn.FadeIn(carte, scale=1.1)]])

    return [e_hist, e_moments, e_cloche, e_queue]



# ---------------------------------------------------------------- franchise et plafond : aires sous la courbe de survie
def franchise_plafond(o, d):
    """Montant exponentiel de moyenne theta : l'aire sous la courbe de survie S vaut E[X] (vidéo 10). Une franchise d
    la coupe en deux : à gauche E[min(X, d)], gardé par l'assuré ; à droite E[(X − d)+], payé par l'assureur. Avec un
    `plafond` u, l'aire au-delà de u n'est plus payée. Carte finale : paiement moyen, taux d'élimination et, avec
    `frequence` (nombre moyen de sinistres), prime pure."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    th = float(d["moyenne"])
    fr_ = float(d["franchise"])
    u = float(d["plafond"]) if d.get("plafond") is not None else None
    freq = d.get("frequence")
    xm = float(d.get("xmax", max(4 * th, 1.15 * u) if u else 4 * th))

    def S(x):
        return math.exp(-x / th)

    def num(v, dec):
        return fmt(v, lg, dec).replace(",", "{,}").replace(" ", r"\,")

    W = x1 - x0
    xg = x0 + 0.46 * W
    R = Repere(o, x0 + 70, y0 + 120, xg - 40, y1 - 130)

    def X(v):
        return R.x0 + v / xm * (R.x1 - R.x0)

    def Y(v):
        return R.y(v, 0, 1.12)

    pas = pas_joli(xm, 4)
    gx = mn.VGroup()
    k = 0
    while k * pas <= xm + 1e-9:
        v = k * pas
        gx.add(mn.Line(o.px(X(v), R.y1), o.px(X(v), R.y1 + 14), color=ENCRE, stroke_width=4))
        gx.add(o.texte(fmt(v, lg, 0), 26).move_to(o.px(X(v), R.y1 + 38)))
        k += 1
    gx.add(o.texte(mots(lg, "montant x (€)", "amount x (€)"), 28, GRIS).move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 84)))
    gx.add(mn.Line(o.px(R.x0 - 14, Y(1)), o.px(R.x0, Y(1)), color=ENCRE, stroke_width=4))
    gx.add(o.texte("1", 26).move_to(o.px(R.x0 - 34, Y(1))))
    gy = o.texte(mots(lg, "survie S(x) = P(X > x)", "survival S(x) = P(X > x)"), 28, GRIS)
    gy.move_to(o.px(R.x0, R.y0 - 40)).shift(mn.RIGHT * gy.width / 2)

    courbe = mn.VMobject(color=ENCRE, stroke_width=TRAIT).set_points_as_corners(
        [o.px(X(xm * i / 160), Y(S(xm * i / 160))) for i in range(161)])

    def aire(a, b, coul, opa=0.6):
        n = 60
        pts = [o.px(X(a), R.y1)] + [o.px(X(a + (b - a) * i / n), Y(S(a + (b - a) * i / n))) for i in range(n + 1)]
        pts.append(o.px(X(b), R.y1))
        return mn.Polygon(*pts, color=coul, stroke_width=0, fill_color=coul, fill_opacity=opa)

    def ligne(v, coul):
        return mn.DashedLine(o.px(X(v), R.y1), o.px(X(v), R.y0 + 30), color=coul, stroke_width=4)

    xc = xg + (x1 - xg) / 2
    larg = o.lg_px(x1 - xg - 30)

    def ajuste(m):
        if m.width > larg:
            m.scale(larg / m.width)
        return m

    t_th = num(th, 0)
    t_d = num(fr_, 0)
    a_tot = aire(0, xm, GRIS, 0.35)
    f_s = ajuste(o.formule(rf"S(x)=e^{{-x/{t_th}}}", taille=46))
    f_e = ajuste(o.formule(rf"\text{{{mots(lg, 'aire', 'area')}}}=E[X]={t_th}", taille=42))
    f_s.move_to(o.px(xc, y0 + 0.08 * (y1 - y0)))
    f_e.next_to(f_s, mn.DOWN, buff=o.lg_px(16))

    a_ass = aire(0, fr_, OR)
    a_pay = aire(fr_, u if u else xm, BLEU)
    l_d = ligne(fr_, ENCRE)
    e_d = o.texte(mots(lg, f"franchise {fmt(fr_, lg, 0)} €", f"deductible €{fmt(fr_, lg, 0)}"), 28, ENCRE)
    e_d.move_to(o.px(X(fr_), Y(1.04))).shift(mn.RIGHT * (e_d.width / 2 + o.lg_px(12)))
    m_d = S(fr_)
    t_r = num(fr_ / th, _dec(fr_ / th) if _dec(fr_ / th) < 2 else 4)
    g_pay = ajuste(o.formule(rf"E[(X-{t_d})_{{+}}]={t_th}\times e^{{-{t_r}}}={num(th * m_d, 2)}",
                             taille=44, couleur=BLEU))
    g_ass = ajuste(o.formule(rf"E[\min(X,{t_d})]={t_th}-{num(th * m_d, 2)}={num(th * (1 - m_d), 2)}",
                             taille=44, couleur="#B7791F"))
    g_pay.move_to(o.px(xc, y0 + 0.30 * (y1 - y0)))
    g_ass.next_to(g_pay, mn.DOWN, buff=o.lg_px(18))
    objets = [f_s, f_e, g_ass, g_pay, e_d, gy]

    paiement = th * m_d
    if u:
        t_u = num(u, 0)
        a_cou = aire(u, xm, ALERTE, 0.25)
        l_u = ligne(u, ALERTE)
        e_u = o.texte(mots(lg, f"plafond {fmt(u, lg, 0)} €", f"limit €{fmt(u, lg, 0)}"), 28, ALERTE)
        e_u.move_to(o.px(X(u), Y(0.45))).shift(mn.LEFT * (e_u.width / 2 + o.lg_px(12)))
        paiement = th * (m_d - S(u))
        t_ru = num(u / th, _dec(u / th) if _dec(u / th) < 2 else 4)
        g_u = ajuste(o.formule(rf"E[\text{{{mots(lg, 'paiement', 'payment')}}}]={num(th * m_d, 2)}-{t_th}\times e^{{-{t_ru}}}"
                               rf"={num(paiement, 2)}", taille=44, couleur=BLEU))
        g_u.next_to(g_ass, mn.DOWN, buff=o.lg_px(18))
        objets += [g_u, e_u]

    lignes_c = [o.formule(rf"\mathrm{{LER}}=\dfrac{{E[\min(X,{t_d})]}}{{E[X]}}={num(100 * (1 - m_d), 2)}\,\%",
                          taille=44, couleur=ENCRE)]
    if freq is not None:
        fq = float(freq)
        t_f = num(fq, _dec(fq))
        lignes_c.append(o.formule(rf"\pi={t_f}\times {num(paiement, 2)}={num(fq * paiement, 2)}\ \text{{€}}",
                                  taille=44, couleur=ENCRE))
    carte = ajuste(o.carte(mn.VGroup(*lignes_c).arrange(mn.DOWN, buff=o.lg_px(14)), fond=OR))
    carte.move_to(o.px(xc, y0 + 0.80 * (y1 - y0)))
    for m in objets + [carte]:
        o.dans_zone(m)

    def e_axes():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gx), mn.FadeIn(gy)], [mn.Write(f_s), mn.Create(courbe)],
                        [mn.FadeIn(a_tot), mn.Write(f_e)]])

    def e_franchise():
        return o.Suite([[mn.Create(l_d), mn.FadeIn(e_d)], [mn.FadeOut(a_tot), mn.FadeIn(a_pay)], [mn.Write(g_pay)],
                        [mn.FadeIn(a_ass)], [mn.Write(g_ass)]])

    def e_plafond():
        return o.Suite([[mn.Create(l_u), mn.FadeIn(e_u)], [mn.FadeIn(a_cou)], [mn.Write(g_u)]])

    def e_carte():
        return o.Suite([[mn.FadeIn(carte, scale=1.1)]])

    return [e_axes, e_franchise, e_plafond, e_carte] if u else [e_axes, e_franchise, e_carte]


def ajustement_moments(o, d):
    """Méthode des moments sur un échantillon de montants (`valeurs`) : histogramme en densité et montants posés sur
    l'axe ; moyenne et variance (division par n) ; exponentielle de même moyenne (theta = moyenne) ; loi gamma dont
    la moyenne et la variance égalent celles de l'échantillon (theta = variance / moyenne, alpha = moyenne² /
    variance) ; carte de contrôle alpha × theta = moyenne et alpha × theta² = variance."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    v = [float(x) for x in d["valeurs"]]
    n = len(v)
    xb = sum(v) / n
    s2 = sum((x - xb) ** 2 for x in v) / n
    th, al = s2 / xb, xb * xb / s2
    larg_c = float(d.get("classe", pas_joli(max(v), 5)))
    xm = float(d.get("xmax", math.ceil(max(v) * 1.15 / larg_c) * larg_c))
    nb = int(round(xm / larg_c))
    eff = [sum(1 for x in v if k * larg_c <= x < (k + 1) * larg_c) for k in range(nb)]
    dens = [e / (n * larg_c) for e in eff]

    def f_exp(x):
        return math.exp(-x / xb) / xb

    def f_gam(x):
        if x <= 0:
            return 0.0 if al > 1 else f_exp(0)
        return math.exp((al - 1) * math.log(x) - x / th - math.lgamma(al) - al * math.log(th))

    pts_x = [xm * i / 200 for i in range(201)]
    hi = max(max(dens), max(f_exp(x) for x in pts_x), max(f_gam(x) for x in pts_x[1:])) * 1.15

    def num(val, dec):
        return fmt(val, lg, dec).replace(",", "{,}").replace(" ", r"\,")

    W = x1 - x0
    xg = x0 + 0.52 * W
    R = Repere(o, x0 + 60, y0 + 110, xg - 40, y1 - 130)

    def X(val):
        return R.x0 + val / xm * (R.x1 - R.x0)

    def Y(val):
        return R.y(min(val, hi), 0, hi)

    gx = mn.VGroup()
    pas = pas_joli(xm, 4)
    k = 0
    while k * pas <= xm + 1e-9:
        gx.add(mn.Line(o.px(X(k * pas), R.y1), o.px(X(k * pas), R.y1 + 14), color=ENCRE, stroke_width=4))
        gx.add(o.texte(fmt(k * pas, lg, 0), 26).move_to(o.px(X(k * pas), R.y1 + 38)))
        k += 1
    gx.add(o.texte(mots(lg, "montant d'un sinistre (€)", "claim amount (€)"), 28, GRIS)
           .move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 84)))
    gy = o.texte(mots(lg, "densité", "density"), 28, GRIS)
    gy.move_to(o.px(R.x0, R.y0 - 40)).shift(mn.RIGHT * gy.width / 2)
    barres = []
    for k, dv in enumerate(dens):
        if eff[k] == 0:
            continue
        h = R.y1 - Y(dv)
        barres.append(mn.Rectangle(width=o.lg_px(X(larg_c) - X(0)), height=o.lg_px(h), color=ENCRE, stroke_width=3,
                                   fill_color=GRIS, fill_opacity=0.35)
                      .move_to(o.px(X((k + 0.5) * larg_c), R.y1 - h / 2)))
    points = mn.VGroup(*[mn.Dot(o.px(X(x), R.y1 - 10), radius=o.lg_px(9), color=ENCRE) for x in v])
    l_moy = mn.DashedLine(o.px(X(xb), R.y1), o.px(X(xb), R.y0 + 20), color=OR, stroke_width=5)
    c_exp = mn.VMobject(color=ALERTE, stroke_width=TRAIT).set_points_as_corners(
        [o.px(X(x), Y(f_exp(x))) for x in pts_x])
    c_gam = mn.VMobject(color=BLEU, stroke_width=TRAIT + 2).set_points_as_corners(
        [o.px(X(x), Y(f_gam(x))) for x in pts_x])

    xc = xg + (x1 - xg) / 2
    larg = o.lg_px(x1 - xg - 30)

    def ajuste(m):
        if m.width > larg:
            m.scale(larg / m.width)
        return m

    def place(m, frac):
        m.move_to(o.px(xc, y0 + frac * (y1 - y0)))
        return m

    t_xb, t_s2 = num(xb, 2 if xb != round(xb) else 0), num(s2, 2 if s2 != round(s2) else 0)
    f_n = place(ajuste(o.formule(rf"n={n}\qquad \bar{{x}}={t_xb}", taille=54)), 0.06)
    f_s = place(ajuste(o.formule(rf"\hat{{\sigma}}^{{2}}=\frac{{1}}{{n}}\sum (x_i-\bar{{x}})^{{2}}={t_s2}",
                                 taille=52)), 0.17)
    f_e = place(ajuste(o.formule(rf"\text{{{mots(lg, 'exponentielle', 'exponential')}}}:\ \hat{{\theta}}=\bar{{x}}={t_xb}",
                                 taille=52, couleur=ALERTE)), 0.28)
    f_e2 = place(ajuste(o.formule(rf"\text{{{mots(lg, 'écart-type', 'std. dev.')}}}\ {t_xb}\neq\hat{{\sigma}}={num(math.sqrt(s2), 2)}",
                                  taille=46, couleur=ALERTE)), 0.37)
    f_t = place(ajuste(o.formule(rf"\hat{{\theta}}=\dfrac{{\hat{{\sigma}}^{{2}}}}{{\bar{{x}}}}={num(th, 2)}", taille=54,
                                 couleur=BLEU)), 0.505)
    f_a = place(ajuste(o.formule(rf"\hat{{\alpha}}=\dfrac{{\bar{{x}}^{{2}}}}{{\hat{{\sigma}}^{{2}}}}={num(al, 4)}", taille=54,
                                 couleur=BLEU)), 0.675)
    carte = ajuste(o.carte(mn.VGroup(
        o.formule(rf"\hat{{\alpha}}\times\hat{{\theta}}={num(al * th, 2 if xb != round(xb) else 0)}=\bar{{x}}", taille=48),
        o.formule(rf"\hat{{\alpha}}\times\hat{{\theta}}^{{2}}={num(al * th * th, 2 if s2 != round(s2) else 0)}=\hat{{\sigma}}^{{2}}",
                  taille=48)).arrange(mn.DOWN, buff=o.lg_px(12)), fond=OR))
    place(carte, 0.875)
    e_l = o.texte(mots(lg, "loi gamma", "gamma distribution"), 30, BLEU)
    e_x = o.texte(mots(lg, "exponentielle", "exponential"), 30, ALERTE)
    e_l.move_to(o.px(X(min(xm * 0.62, (al - 1) * th + 1.6 * th * math.sqrt(al))), Y(f_gam((al - 1) * th)) - 10))
    e_x.move_to(o.px(X(xm * 0.55), Y(f_exp(xm * 0.55)) - 95)).shift(mn.RIGHT * e_x.width / 2)
    for m in (f_n, f_s, f_e, f_e2, f_t, f_a, carte, e_l, e_x, gy):
        o.dans_zone(m)

    def e_donnees():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gx), mn.FadeIn(gy)],
                        [mn.LaggedStart(*[mn.FadeIn(p, scale=1.6) for p in points], lag_ratio=0.12)],
                        [mn.LaggedStart(*[mn.GrowFromEdge(b, mn.DOWN) for b in barres], lag_ratio=0.15)],
                        [mn.Create(l_moy), mn.Write(f_n)], [mn.Write(f_s)]])

    def e_expo():
        return o.Suite([[mn.Create(c_exp), mn.FadeIn(e_x)], [mn.Write(f_e)], [mn.Write(f_e2)]])

    def e_gamma():
        return o.Suite([[mn.Write(f_t)], [mn.Write(f_a)], [mn.Create(c_gam), mn.FadeIn(e_l)]])

    def e_carte():
        return o.Suite([[mn.FadeIn(carte, scale=1.1)]])

    return [e_donnees, e_expo, e_gamma, e_carte]



def vraisemblance(o, d):
    """Maximum de vraisemblance d'une exponentielle sur un échantillon `valeurs` : courbe de la log-vraisemblance
    l(theta) = −n × ln theta − (somme des x) / theta ; trois tangentes (pente positive, nulle au sommet, négative) ;
    sommet en theta = moyenne ; carte theta chapeau et l(theta chapeau). Avec `comparer` (facteur entier), la courbe
    d'un échantillon `comparer` fois plus grand (même moyenne), ramenée à zéro au sommet, montre un sommet plus pointu."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    v = [float(x) for x in d["valeurs"]]
    n, sx = len(v), sum(v)
    xb = sx / n
    a, b = float(d.get("theta_min", 0.35 * xb)), float(d.get("theta_max", 3.2 * xb))
    k = int(d.get("comparer", 0) or 0)

    def ell(t, m=1):
        return -m * n * math.log(t) - m * sx / t

    def rel(t, m):
        return ell(t, m) - ell(xb, m)

    ts = [a + (b - a) * i / 200 for i in range(201)]
    top = ell(xb)
    bas = min(ell(a), ell(b))
    pas_y = pas_joli(top - bas, 4)
    lo = math.floor(bas / pas_y) * pas_y
    hi = math.ceil((top + 0.08 * (top - bas)) / pas_y) * pas_y

    def num(val, dec):
        return fmt(val, lg, dec).replace(",", "{,}").replace(" ", r"\,")

    W = x1 - x0
    xg = x0 + 0.56 * W
    R = Repere(o, x0 + 120, y0 + 110, xg - 30, y1 - 130)

    def X(t):
        return R.x0 + (t - a) / (b - a) * (R.x1 - R.x0)

    def Y(val):
        return R.y(val, lo, hi)

    gx = mn.VGroup()
    pas = pas_joli(b - a, 4)
    t = math.ceil(a / pas) * pas
    while t <= b + 1e-9:
        gx.add(mn.Line(o.px(X(t), R.y1), o.px(X(t), R.y1 + 14), color=ENCRE, stroke_width=4))
        gx.add(o.texte(fmt(t, lg, 0), 26).move_to(o.px(X(t), R.y1 + 38)))
        t += pas
    gx.add(o.texte(mots(lg, "paramètre θ (€)", "parameter θ (€)"), 28, GRIS)
           .move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 84)))
    gy = R.graduation(lo, hi, pas_y, lg, "gauche", taille=26)
    ey = o.texte(mots(lg, "log-vraisemblance ℓ(θ)", "log-likelihood ℓ(θ)"), 28, GRIS)
    ey.move_to(o.px(R.x0, R.y0 - 40)).shift(mn.RIGHT * ey.width / 2)
    courbe = mn.VMobject(color=BLEU, stroke_width=TRAIT + 2).set_points_as_corners([o.px(X(t), Y(ell(t))) for t in ts])

    def tangente(t0, coul):
        pente = -n / t0 + sx / t0 ** 2
        dt = 0.28 * (b - a)
        p0 = (t0 - dt / 2, ell(t0) - pente * dt / 2)
        p1 = (t0 + dt / 2, ell(t0) + pente * dt / 2)
        return mn.VGroup(mn.Line(o.px(X(p0[0]), Y(p0[1])), o.px(X(p1[0]), Y(p1[1])), color=coul, stroke_width=6),
                         mn.Dot(o.px(X(t0), Y(ell(t0))), radius=o.lg_px(11), color=coul))

    t_g, t_d = a + 0.12 * (b - a), xb + 0.55 * (b - xb)
    tg, tm, td = tangente(t_g, OR), tangente(xb, ALERTE), tangente(t_d, ENCRE)
    l_m = mn.DashedLine(o.px(X(xb), R.y1), o.px(X(xb), Y(top)), color=ALERTE, stroke_width=4)

    xc = xg + (x1 - xg) / 2
    larg = o.lg_px(x1 - xg - 30)

    def ajuste(m):
        if m.width > larg:
            m.scale(larg / m.width)
        return m

    def place(m, frac):
        m.move_to(o.px(xc, y0 + frac * (y1 - y0)))
        return m

    t_n, t_s, t_xb = str(n), num(sx, 0), num(xb, 2 if xb != round(xb) else 0)
    f_l = place(ajuste(o.formule(rf"\ell(\theta)=-{t_n}\times\ln\theta-\dfrac{{{t_s}}}{{\theta}}", taille=52)), 0.08)
    f_d = place(ajuste(o.formule(rf"\ell'(\theta)=-\dfrac{{{t_n}}}{{\theta}}+\dfrac{{{t_s}}}{{\theta^{{2}}}}", taille=52)), 0.25)
    f_p = place(ajuste(o.formule(mots(lg, r"\text{pente }>0\ \nearrow\qquad \text{pente }<0\ \searrow",
                                      r"\text{slope }>0\ \nearrow\qquad \text{slope }<0\ \searrow"), taille=44)), 0.41)
    f_z = place(ajuste(o.formule(rf"\ell'(\hat{{\theta}})=0\ \Rightarrow\ \hat{{\theta}}=\dfrac{{{t_s}}}{{{t_n}}}=\bar{{x}}",
                                 taille=52, couleur=ALERTE)), 0.56)
    carte = place(ajuste(o.carte(mn.VGroup(
        o.formule(rf"\hat{{\theta}}={t_xb}\ \text{{€}}", taille=50),
        o.formule(rf"\ell(\hat{{\theta}})={num(top, 2)}", taille=46)).arrange(mn.DOWN, buff=o.lg_px(12)), fond=OR)), 0.82)
    objets = [f_l, f_d, f_p, f_z, carte, ey]
    if k > 1:
        ts2 = [t for t in ts]
        c2 = mn.VMobject(color=ENCRE, stroke_width=TRAIT).set_points_as_corners(
            [o.px(X(t), Y(top + max(rel(t, k), lo - top))) for t in ts2])
        e2 = o.texte(mots(lg, f"n = {n * k} : plus pointu", f"n = {n * k}: sharper"), 28, ENCRE)
        e2.move_to(o.px(X(a + 0.52 * (b - a)), Y(lo + 0.22 * (hi - lo)))).shift(mn.RIGHT * e2.width / 2)
        objets.append(e2)
    for m in objets:
        o.dans_zone(m)

    def e_courbe():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gx), mn.FadeIn(gy), mn.FadeIn(ey)], [mn.Write(f_l)],
                        [mn.Create(courbe)]])

    def e_pentes():
        return o.Suite([[mn.Write(f_d)], [mn.Create(tg)], [mn.Create(td)], [mn.Write(f_p)]])

    def e_sommet():
        return o.Suite([[mn.Create(tm), mn.Create(l_m)], [mn.Write(f_z)], [mn.FadeIn(carte, scale=1.1)]])

    etapes = [e_courbe, e_pentes, e_sommet]
    if k > 1:
        def e_compare():
            return o.Suite([[mn.Create(c2), mn.FadeIn(e2)]])
        etapes.append(e_compare)
    return etapes


ANIMATIONS = {f.__name__: f for f in (axe_tronque, double_echelle, surface, puissances_10, somme, ecarts_moyenne,
                                      fraction_grille, histogramme, portefeuille, croissance, actualisation,
                                      fractionnement, perpetuite, amortissement, prix_rendement, arbre_bayes,
                                      binomiale_poisson, densite_survie, quantiles_rangs, quantile_cumule,
                                      dispersion, boite_moustaches, mediane_moyenne, grands_nombres, charge_totale,
                                      franchise_plafond, ajustement_moments, vraisemblance)}


# ---------------------------------------------------------------- valeurs atypiques et comparaison de groupes (vidéo 10)
def moyenne(v):
    return sum(v) / len(v)


def ecart_type(v):
    """Écart-type d'une série complète (division par n), notation de la vidéo 9."""
    m = moyenne(v)
    return math.sqrt(sum((x - m) ** 2 for x in v) / len(v))


def _essaim(o, A, vals, y, r):
    """Points posés sur l'axe et empilés dès qu'ils se toucheraient (valeurs proches bien visibles)."""
    poses, dots = [], []
    for v in sorted(vals):
        x, k = A.X(v), 0
        while any(j == k and abs(x - u) < 2.1 * r for u, j in poses):
            k += 1
        poses.append((x, k))
        dots.append(o.mn.Dot(o.px(x, y - k * 2.1 * r), radius=o.lg_px(r), color=BLEU, stroke_color=ENCRE, stroke_width=2))
    return dots


def masquage(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    vals, n = sorted(d["valeurs"]), len(d["valeurs"]) + 1
    A = Axe(o, d["axe"], x0 + 90, x1 - 90, y1 - 130, d.get("unite", ""))
    X, yp = A.X, A.y - 24
    dots = _essaim(o, A, vals, yp, 9)
    m = mn.ValueTracker(float(d["depart"]))
    v = m.get_value
    serie = lambda: vals + [v()]                                          # noqa: E731
    mobile = mn.Dot(o.px(X(v()), yp), radius=o.lg_px(17), color=ALERTE, stroke_color=ENCRE, stroke_width=3).set_z_index(4)
    mobile.add_updater(lambda p: p.move_to(o.px(X(v()), yp)))
    q1, q3 = quantile(serie(), 0.25), quantile(serie(), 0.75)
    bas, haut = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)
    h_l, h_z = A.y - 185, A.y - 330                                       # hauteurs des deux règles
    # règle des limites : une bande fixe, étiquetée à droite
    bande = mn.Rectangle(width=o.lg_px(X(haut) - X(bas)), height=o.lg_px(A.y - h_l + 24), stroke_width=0, fill_color=CLAIR[OR],
                         fill_opacity=1).move_to(o.px((X(bas) + X(haut)) / 2, (A.y + h_l - 24) / 2)).set_z_index(-2)
    trait_l = _crochet(o, X(bas), X(haut), h_l, ENCRE)
    nom_l = o.texte(mots(lg, f"limites fixes : {court(bas, lg)} et {court(haut, lg)}", f"fixed fences: {court(bas, lg)} and {court(haut, lg)}"), 36)
    nom_l.move_to(o.px(X(haut) + 36, h_l), aligned_edge=mn.LEFT)
    # fond opaque : les repères bleus passent derrière l'étiquette
    nom_l = mn.VGroup(mn.Rectangle(width=nom_l.width + o.lg_px(20), height=nom_l.height + o.lg_px(16), stroke_width=0,
                                   fill_color=CASE, fill_opacity=1).move_to(nom_l), nom_l).set_z_index(3)

    def regle_z():
        s = serie()
        a, b = moyenne(s), moyenne(s) + 3 * ecart_type(s)
        g = _crochet(o, X(a), X(b), h_z, BLEU)
        g.add(mn.DashedLine(o.px(X(b), h_z), o.px(X(b), A.y), color=BLEU, stroke_width=6))
        g.add(mn.Line(o.px(X(a), h_z), o.px(X(a), A.y), color=BLEU, stroke_width=5))
        return g

    def noms_z():
        s = serie()
        a, b = moyenne(s), moyenne(s) + 3 * ecart_type(s)
        t1 = o.texte(mots(lg, "moyenne", "mean"), 32, BLEU).move_to(o.px(X(a), h_z - 42))
        t2 = o.texte(mots(lg, "moyenne + 3 écarts-types", "mean + 3 standard deviations"), 32, BLEU).move_to(o.px(X(b), h_z - 42))
        o.dans_zone(t2)
        if t2.get_left()[0] < t1.get_right()[0] + o.lg_px(24):            # trop proches : la moyenne s'écrit plus haut
            t1.shift(mn.UP * o.lg_px(44))
        return mn.VGroup(t1, t2)

    def compteur():
        s = serie()
        z = (v() - moyenne(s)) / ecart_type(s)
        # tronqué, jamais arrondi à 3 : le plafond n'est pas atteint
        zt = f"{math.floor(z * 1000) / 1000:.3f}".replace(".", "," if lg == "fr" else ".")
        g = mn.VGroup(o.texte(f"x = {fmt(round(v(), 0), lg)}", 44, ALERTE), o.texte(f"score z = {zt}" if lg == "fr" else f"z-score = {zt}", 44, BLEU))
        g.arrange(mn.RIGHT, buff=o.lg_px(70))
        return g.move_to(o.px((x0 + x1) / 2, y0 + 60))

    etat = {}

    def e_points():
        return o.Suite([[mn.Create(A.mob)], [mn.LaggedStart(*[mn.FadeIn(p, shift=mn.DOWN * 0.5) for p in dots], lag_ratio=0.12)],
                        [mn.GrowFromCenter(mobile)], [mn.FadeIn(bande), mn.Create(trait_l), mn.FadeIn(nom_l)], 0.4])

    def e_regle():
        etat["f"] = [regle_z(), noms_z(), compteur()]

        def vivre():
            o.scene.remove(*etat["f"])
            etat["v"] = [mn.always_redraw(f) for f in (regle_z, noms_z, compteur)]
            o.scene.add(*etat["v"])
            return []
        return o.Suite([[mn.Create(etat["f"][0])], [mn.FadeIn(etat["f"][1])], [mn.FadeIn(etat["f"][2])], vivre])

    def e_glisse():
        return o.Suite([[m.animate(rate_func=mn.smooth).set_value(float(d["arrivee"]))], 0.15])

    def e_plafond():
        k = math.isqrt(n - 1)
        val = f"={k}" if k * k == n - 1 else rf"\approx {tex(court(math.sqrt(n - 1), lg))}"
        c = o.carte(o.formule(rf"z\leq\sqrt{{n-1}}=\sqrt{{{n - 1}}}{val}", taille=84), fond=OR)
        c.move_to(o.px((x0 + x1) / 2, (y0 + 60 + h_z) / 2 + 10))
        return o.Suite([[mn.FadeIn(c, scale=1.3)], 1.0])

    return [e_points, e_regle, e_glisse, e_plafond]


def correction_valeur(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    autres = sorted(d["valeurs"])
    A = Axe(o, d["axe"], x0 + 90, x1 - 90, y1 - 130, d.get("unite", ""))
    X, yp = A.X, A.y - 24
    dots = _essaim(o, A, autres, yp, 9)
    m = mn.ValueTracker(float(d["fausse"]))
    v = m.get_value
    voisins = [dots[i] for i, w in enumerate(autres) if abs(X(w) - X(d["juste"])) < 27]    # elle se pose sur la pile
    haut_pile = max([(yp - (o.d["hauteur"] / 2 - p.get_center()[1] / o.u)) + 27 for p in voisins], default=0.0)
    part = lambda: (v() - d["fausse"]) / (d["juste"] - d["fausse"])       # noqa: E731
    mobile = mn.Dot(o.px(X(v()), yp), radius=o.lg_px(17), color=ALERTE, stroke_color=ENCRE, stroke_width=3).set_z_index(4)
    mobile.add_updater(lambda p: p.move_to(o.px(X(v()), yp - max(0.0, part() - 0.9) * 10 * haut_pile)))
    etiq = o.texte(fmt(d["fausse"], lg), 38, ALERTE).move_to(o.px(X(d["fausse"]), yp - 50))
    ym, yd, h = y0 + (A.y - y0) * 0.22, y0 + (A.y - y0) * 0.52, 78

    def barre(f, nom, y, couleur):
        def dessin():
            r = f(autres + [v()])
            b = mn.Rectangle(width=o.lg_px(X(r) - X(0)), height=o.lg_px(h), color=ENCRE, stroke_width=TRAIT, fill_color=couleur,
                             fill_opacity=1).move_to(o.px((X(0) + X(r)) / 2, y))
            t = o.texte(f"{nom} : {fmt(round(r, 0), lg)}" if lg == "fr" else f"{nom}: {fmt(round(r, 0), lg)}", 42)
            return mn.VGroup(b, t.move_to(o.px(X(r) + 30, y), aligned_edge=mn.LEFT))
        return dessin

    b_moy = barre(moyenne, mots(lg, "moyenne", "mean"), ym, BLEU)
    b_med = barre(lambda s: quantile(s, 0.5), mots(lg, "médiane", "median"), yd, OR)
    etat = {}

    def e_points():
        return o.Suite([[mn.Create(A.mob)], [mn.LaggedStart(*[mn.FadeIn(p, shift=mn.DOWN * 0.5) for p in dots], lag_ratio=0.12)],
                        [mn.GrowFromCenter(mobile), mn.FadeIn(etiq)], 0.4])

    def e_barres():
        etat["f"] = [b_moy(), b_med()]

        def vivre():
            o.scene.remove(*etat["f"])
            o.scene.add(*[mn.always_redraw(f) for f in (b_moy, b_med)])
            return []
        return o.Suite([[mn.GrowFromEdge(etat["f"][0], mn.LEFT)], [mn.GrowFromEdge(etat["f"][1], mn.LEFT)], vivre])

    def e_corrige():
        return o.Suite([[mn.FadeOut(etiq)], [m.animate(rate_func=mn.smooth).set_value(float(d["juste"]))],
                        [mn.ScaleInPlace(mobile, 1.0)]])

    def e_bilan():
        av, ap = autres + [d["fausse"]], autres + [d["juste"]]
        lignes = []
        for f, y in ((moyenne, ym), (lambda s: quantile(s, 0.5), yd)):
            a, b = f(av), f(ap)
            s = rf"{tex(fmt(a, lg))}\ \rightarrow\ {tex(fmt(b, lg))}"
            c = o.carte(o.formule(s, taille=78), fond=OR if abs(a - b) > 1e-9 else BLANC)
            lignes.append(c.move_to(o.px(x1 - 330, y)))
        return o.Suite([[mn.FadeIn(lignes[0], scale=1.3)], [mn.FadeIn(lignes[1], scale=1.3)], 0.6])

    return [e_points, e_barres, e_corrige, e_bilan]


def boites_groupes(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    S, k = d["series"], len(d["series"])
    droite = x1 - 400                                                     # colonne des nombres comparés
    A = Axe(o, d["axe"], x0 + 90, droite, y1 - 130, d.get("unite", ""))
    pas = (A.y - 20 - y0) / k
    h = min(96, pas * 0.42)
    ys = [y0 + pas * (i + 0.5) + 22 for i in range(k)]
    B = [_boite(o, A, s["valeurs"], y, h) for s, y in zip(S, ys)]
    noms = [o.texte(s["nom"], 36, BLEU).move_to(o.px(x0 + 40, y - h / 2 - 30), aligned_edge=mn.LEFT) for s, y in zip(S, ys)]

    def e_boite(i):
        b = B[i]
        temps = [[mn.FadeIn(noms[i])], [mn.GrowFromCenter(b["rect"])], [mn.Create(b["med"])], [mn.Create(t) for t in b["mous"]]]
        if b["atyp"]:
            temps.append([mn.GrowFromCenter(a) for a in b["atyp"]])
        return o.Suite(([[mn.Create(A.mob)]] if i == 0 else []) + temps + [0.4])

    def losange(x, y, r=17):
        return mn.Polygon(*[o.px(x + a * r, y + b * r) for a, b in ((0, -1), (1, 0), (0, 1), (-1, 0))], color=ENCRE, stroke_width=5,
                          fill_color=BLANC, fill_opacity=1).set_z_index(6)

    def e_moyennes():
        ms = [moyenne(s["valeurs"]) for s in S]
        pieces = [[mn.GrowFromCenter(losange(A.X(m), y))] for m, y in zip(ms, ys)]
        leg = mn.VGroup(losange(0, 0), o.texte(mots(lg, "moyenne", "mean"), 34)).arrange(mn.RIGHT, buff=o.lg_px(14))
        leg.move_to(o.px((droite + x1) / 2 + 10, A.y + 42))
        return o.Suite([[mn.FadeIn(leg)]] + pieces + [0.5])

    def e_compare():
        temps = []
        for b, y in zip(B, ys):
            t1 = o.formule(rf"Me={tex(court(b['q2'], lg))}", taille=62, couleur=ALERTE)
            t2 = o.formule(rf"{mots(lg, 'EI', 'IQR')}={tex(court(b['q3'] - b['q1'], lg))}", taille=62, couleur=BLEU)
            g = mn.VGroup(t1, t2).arrange(mn.RIGHT, buff=o.lg_px(34))
            if g.width > o.lg_px(x1 - droite - 90):
                g.scale_to_fit_width(o.lg_px(x1 - droite - 90))
            temps.append([mn.FadeIn(g.move_to(o.px((droite + x1) / 2 + 20, y)), shift=mn.RIGHT * 0.2)])
        return o.Suite(temps + [0.6])

    return [lambda i=i: e_boite(i) for i in range(k)] + ([e_moyennes] if d.get("moyennes") else []) + [e_compare]


ANIMATIONS.update({f.__name__: f for f in (masquage, correction_valeur, boites_groupes)})

from liaisons import LIAISONS  # noqa: E402  (corrélation ou causalité, moindres carrés : fichier à part)

ANIMATIONS.update(LIAISONS)


# ---------------------------------------------------------------- nuages de points et corrélation (vidéo 13)
def correlation(points):
    """Même calcul que catalogue.correlation (ce fichier tourne sans le moteur) ; accord vérifié par les tests."""
    n = len(points)
    mx, my = sum(p[0] for p in points) / n, sum(p[1] for p in points) / n
    sxy = sum((x - mx) * (y - my) for x, y in points)
    return sxy / math.sqrt(sum((x - mx) ** 2 for x, _ in points) * sum((y - my) ** 2 for _, y in points))


def signe(v, lg, dec=2):
    """Nombre avec un vrai signe moins, sans zéros inutiles ni « −0 »."""
    s = court(abs(v), lg, dec)
    return s if s == "0" or v > 0 else "−" + s


class Nuage:
    """Repère à deux axes gradués, en pixels, et points d'un nuage."""

    def __init__(self, o, d, x0, y0, x1, y1):
        self.o, self.ax, self.ay = o, d["axe_x"], d["axe_y"]
        self.x0, self.y0, self.x1, self.y1 = x0, y0, x1, y1
        mn = o.mn
        R = Repere(o, x0, y0, x1, y1)
        self.axes = R.axes()
        self.grad = mn.VGroup()
        for ax, vertical in ((self.ax, False), (self.ay, True)):
            dec = 0 if float(ax["pas"]).is_integer() else 1
            for k in range(round((ax["max"] - ax["min"]) / ax["pas"]) + 1):
                v = ax["min"] + k * ax["pas"]
                t = o.texte(fmt(v, o.lg, dec), 30)
                if vertical:
                    self.grad.add(mn.Line(o.px(x0 - 14, self.Y(v)), o.px(x0, self.Y(v)), color=ENCRE, stroke_width=4),
                                  t.move_to(o.px(x0 - 24, self.Y(v)), aligned_edge=mn.RIGHT))
                else:
                    self.grad.add(mn.Line(o.px(self.X(v), y1), o.px(self.X(v), y1 + 14), color=ENCRE, stroke_width=4),
                                  t.move_to(o.px(self.X(v), y1 + 38)))
        self.noms = mn.VGroup(o.texte(d["nom_x"], 32, BLEU).move_to(o.px((x0 + x1) / 2, y1 + 84)),
                              o.texte(d["nom_y"], 32, BLEU).move_to(o.px(x0 - 60, y0 - 58), aligned_edge=mn.LEFT))

    def X(self, v):
        return self.x0 + (v - self.ax["min"]) / (self.ax["max"] - self.ax["min"]) * (self.x1 - self.x0)

    def Y(self, v):
        return self.y1 - (v - self.ay["min"]) / (self.ay["max"] - self.ay["min"]) * (self.y1 - self.y0)

    def p(self, x, y):
        return self.o.px(self.X(x), self.Y(y))

    def point(self, x, y, couleur=BLEU, r=15):
        return self.o.mn.Dot(self.p(x, y), radius=self.o.lg_px(r), color=couleur, stroke_color=ENCRE,
                             stroke_width=4).set_z_index(5)

    def tracer(self):
        mn = self.o.mn
        return [mn.Create(self.axes), mn.FadeIn(self.grad), mn.FadeIn(self.noms)]

    def moyen(self, points):
        """Lignes en pointillés x = x̄ et y = ȳ, losange du point moyen et son nom."""
        o, mn = self.o, self.o.mn
        mx, my = sum(p[0] for p in points) / len(points), sum(p[1] for p in points) / len(points)
        v = mn.DashedLine(o.px(self.X(mx), self.y1), o.px(self.X(mx), self.y0), color=ALERTE, stroke_width=6)
        h = mn.DashedLine(o.px(self.x0, self.Y(my)), o.px(self.x1, self.Y(my)), color=ALERTE, stroke_width=6)
        g = mn.Square(side_length=o.lg_px(28), color=ENCRE, stroke_width=5, fill_color=ALERTE, fill_opacity=1) \
            .rotate(math.pi / 4).move_to(self.p(mx, my)).set_z_index(6)
        return mx, my, v, h, g


def _zone_nuage(o, part=1.0):
    x0, y0, x1, y1 = o.zone
    return x0 + 150, y0 + 110, x0 + (x1 - x0) * part - 60, y1 - 125


def nuage_points(o, d):
    mn, lg = o.mn, o.lg
    pts = d["points"]
    x0, y0, x1, y1 = o.zone
    N = Nuage(o, d, *_zone_nuage(o, 0.70 if (d.get("moyen") or "sens" in d or d.get("r")) else 1.0))
    ordre = sorted(range(len(pts)), key=lambda i: pts[i][0])
    dots = [N.point(*p) for p in pts]
    xd = N.x1 + 40                                                        # colonne de droite : cartes de lecture
    larg = x1 - 24 - xd
    cartes = []

    def poser(mob, fond):
        """Carte dans la colonne de droite, sous les précédentes."""
        if mob.width > o.lg_px(larg - 40):
            mob.scale_to_fit_width(o.lg_px(larg - 40))
        c = o.carte(mob, fond=fond, marge=20)
        haut = (cartes[-1].get_bottom()[1] - o.lg_px(34)) if cartes else o.px(0, y0 + 60)[1]
        c.move_to(o.px(xd + larg / 2, 0)).shift(mn.UP * (haut - c.get_top()[1]))
        cartes.append(c)
        return c

    def e_axes():
        return N.tracer()

    def e_points():
        temps = []
        if "repere" in d:
            i = d["repere"]
            ordre.remove(i)
            x, y = pts[i]
            gx = mn.DashedLine(o.px(N.X(x), N.y1), N.p(x, y), color=GRIS, stroke_width=6)
            gy = mn.DashedLine(o.px(N.x0, N.Y(y)), N.p(x, y), color=GRIS, stroke_width=6)
            nom = o.carte(o.texte(f"({signe(x, lg)} ; {signe(y, lg)})" if lg == "fr" else f"({signe(x, lg)}, {signe(y, lg)})", 34),
                          fond=BLANC, marge=10, bord=4).move_to(N.p(x, y) + mn.RIGHT * o.lg_px(110) + mn.DOWN * o.lg_px(48))
            nom.set_z_index(7)
            temps += [[mn.Create(gx)], [mn.Create(gy)], [mn.GrowFromCenter(dots[i]), mn.FadeIn(nom)], 1.0,
                      [mn.FadeOut(gx), mn.FadeOut(gy), mn.FadeOut(nom)]]
        return o.Suite(temps + [[mn.LaggedStart(*[mn.GrowFromCenter(dots[i]) for i in ordre], lag_ratio=0.25)],
                                [mn.Wait()]])

    def e_moyen():
        mx, my, v, h, g = N.moyen(pts)
        G = o.formule(r"G", taille=70, couleur=ALERTE).move_to(N.p(mx, my) + mn.RIGHT * o.lg_px(36) + mn.DOWN * o.lg_px(42)).set_z_index(6)
        sep = r"\,;\," if lg == "fr" else r",\,"
        carte = poser(mn.VGroup(o.formule(rf"\bar{{x}}={tex(court(mx, lg))}", taille=72), o.formule(rf"\bar{{y}}={tex(court(my, lg))}", taille=72),
                                o.formule(rf"G({tex(court(mx, lg))}{sep}{tex(court(my, lg))})", taille=80, couleur=ALERTE))
                      .arrange(mn.DOWN, buff=o.lg_px(22)), BLANC)
        return o.Suite([[mn.Create(v), mn.FadeIn(carte[0]), mn.FadeIn(carte[1][0])], [mn.Create(h), mn.FadeIn(carte[1][1])],
                        [mn.GrowFromCenter(g), mn.FadeIn(G), mn.FadeIn(carte[1][2])], 0.5])

    def e_sens():
        if d["sens"]["forme"] == "courbe":
            c = mn.VMobject(color=OR, stroke_width=12).set_points_smoothly([N.p(*pts[i]) for i in sorted(range(len(pts)), key=lambda i: pts[i][0])])
        else:                                                             # ellipse dans l'axe principal du nuage, en pixels
            P = [(N.X(x), N.Y(y)) for x, y in pts]
            mx, my = sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P)
            a = sum((p[0] - mx) ** 2 for p in P)
            b = sum((p[1] - my) ** 2 for p in P)
            ab = sum((p[0] - mx) * (p[1] - my) for p in P)
            t = 0.5 * math.atan2(2 * ab, a - b)
            u = [(p[0] - mx) * math.cos(t) + (p[1] - my) * math.sin(t) for p in P]
            w = [-(p[0] - mx) * math.sin(t) + (p[1] - my) * math.cos(t) for p in P]
            U, W = max(map(abs, u)) + 46, max(map(abs, w)) + 30
            k = max(math.hypot(i / U, j / W) for i, j in zip(u, w))       # tous les points à l'intérieur
            U, W = U * max(1, k * 1.04), W * max(1, k * 1.04)
            c = mn.Ellipse(width=o.lg_px(2 * U), height=o.lg_px(2 * W), color=OR, stroke_width=12).rotate(-t).move_to(o.px(mx, my))
        lignes = d["sens"]["texte"].split("\n")
        carte = poser(mn.VGroup(*[o.texte(s, 38) for s in lignes]).arrange(mn.DOWN, buff=o.lg_px(14)), OR)
        return o.Suite([[mn.Create(c.set_z_index(3))], [mn.FadeIn(carte, scale=1.2)], 0.5])

    def e_r():
        r = correlation(pts)
        egal = "=" if abs(r - round(r, 2)) < 1e-9 else r"\approx "
        nb = tex(court(abs(round(r, 2)), lg))
        carte = poser(o.formule(rf"r{egal}{'-' if round(r, 2) < 0 else ''}{nb}", taille=92, couleur=ALERTE), BLANC)
        return o.Suite([[mn.FadeIn(carte, scale=1.3)], 1.0])

    return [e_axes, e_points] + ([e_moyen] if d.get("moyen") else []) + ([e_sens] if "sens" in d else []) + ([e_r] if d.get("r") else [])


def covariance_rectangles(o, d):
    mn, lg = o.mn, o.lg
    pts = sorted(d["points"])
    x0, y0, x1, y1 = o.zone
    N = Nuage(o, d, *_zone_nuage(o, 0.62))
    n = len(pts)
    dots = [N.point(*p) for p in pts]
    mx, my, v, h, g = N.moyen(pts)
    G = o.formule("G", taille=66, couleur=ALERTE).move_to(N.p(mx, my) + mn.RIGHT * o.lg_px(34) + mn.DOWN * o.lg_px(40)).set_z_index(6)
    P = [(x - mx) * (y - my) for x, y in pts]
    rects = []
    for (x, y), a in zip(pts, P):
        w, ht = abs(N.X(x) - N.X(mx)), abs(N.Y(y) - N.Y(my))
        c = BLEU if a > 0 else ALERTE
        if a == 0:                                                        # rectangle plat : un simple trait
            rects.append(mn.Line(N.p(x, y), N.p(mx, my), color=GRIS, stroke_width=14).set_z_index(3))
            continue
        q = mn.Rectangle(width=o.lg_px(w), height=o.lg_px(ht), color=c, stroke_width=7, fill_color=CLAIR[c], fill_opacity=1)
        rects.append(q.move_to((N.p(x, y) + N.p(mx, my)) / 2).set_z_index(1 - w * ht / 1e7))   # petits rectangles devant
    quart = [((N.x0 + N.X(mx)) / 2, (N.Y(my) + N.y1) / 2, 1), ((N.X(mx) + N.x1) / 2, (N.y0 + N.Y(my)) / 2, 1),
             ((N.x0 + N.X(mx)) / 2, (N.y0 + N.Y(my)) / 2, -1), ((N.X(mx) + N.x1) / 2, (N.Y(my) + N.y1) / 2, -1)]
    signes = [o.formule("+" if s > 0 else "-", taille=190, couleur=BLEU if s > 0 else ALERTE).move_to(o.px(a, b)) for a, b, s in quart]
    xc = (N.x1 + 30 + x1) / 2
    titre = o.formule(r"(x_i-\bar{x})\times(y_i-\bar{y})", taille=84).move_to(o.px(xc, y0 + 70))
    pas = min(80, (y1 - y0 - 420) / n)
    par = lambda z: tex(court(z, lg)) if z >= 0 else rf"(-{tex(court(-z, lg))})"   # noqa: E731
    lignes = []
    for i, ((x, y), a) in enumerate(zip(pts, P)):
        c = GRIS if a == 0 else BLEU if a > 0 else ALERTE
        lignes.append(o.formule(rf"{par(x - mx)}\times {par(y - my)}={'-' if a < 0 else ''}{tex(court(abs(a), lg))}", taille=74, couleur=ENCRE if a == 0 else c)
                      .move_to(o.px(xc, y0 + 160 + pas * i)))
    S = sum(P)
    neg = lambda z: ("-" if z < 0 else "") + tex(court(abs(z), lg))       # noqa: E731
    yt = y0 + 160 + pas * n + 10
    trait = mn.Line(o.px(xc - 210, yt - 34), o.px(xc + 210, yt - 34), color=ENCRE, stroke_width=5)
    somme_ = o.formule(rf"\mathrm{{{mots(lg, 'somme', 'sum')}}}={neg(S)}", taille=74).move_to(o.px(xc, yt + 18))
    final = o.carte(o.formule(rf"\mathrm{{cov}}(x,y)=\dfrac{{{neg(S)}}}{{{n}}}={neg(S / n)}", taille=72), fond=OR, marge=16)
    final.move_to(o.px(xc, min(yt + 140, y1 - 80)))

    def e_points():
        return o.Suite([N.tracer(), [mn.LaggedStart(*[mn.GrowFromCenter(q) for q in dots], lag_ratio=0.25)],
                        [mn.Create(v), mn.Create(h)], [mn.GrowFromCenter(g), mn.FadeIn(G)]])

    def e_quartiers():
        return o.Suite([[mn.FadeIn(signes[0], scale=1.5), mn.FadeIn(signes[1], scale=1.5)], 0.6,
                        [mn.FadeIn(signes[2], scale=1.5), mn.FadeIn(signes[3], scale=1.5)], 0.6])

    def e_rectangles():
        temps = [[mn.FadeOut(mn.VGroup(*signes)), mn.FadeOut(G), mn.FadeIn(titre)]]
        for q, lig, pt in zip(rects, lignes, dots):
            temps.append([mn.GrowFromPoint(q, pt.get_center()), mn.Write(lig)])
        return o.Suite(temps + [0.4])

    def e_somme():
        return o.Suite([[mn.Create(trait), mn.FadeIn(somme_)], 0.4, [mn.FadeIn(final, scale=1.25)], 0.6])

    return [e_points, e_quartiers, e_rectangles, e_somme]


def _paire_orthogonale(n=26, graine=13):
    """Deux listes centrées, réduites et non corrélées : r·x + √(1 − r²)·e a exactement la corrélation r avec x."""
    import random
    al = random.Random(graine)
    x = [-1.75 + 3.5 * i / (n - 1) + al.uniform(-0.12, 0.12) for i in range(n)]
    e = [max(-1.9, min(1.9, al.gauss(0, 1))) for _ in range(n)]
    red = lambda u: [(a - sum(u) / n) / math.sqrt(sum((b - sum(u) / n) ** 2 for b in u) / n) for a in u]   # noqa: E731
    x, e = red(x), red(e)
    c = sum(a * b for a, b in zip(x, e)) / n
    return x, red([b - c * a for a, b in zip(x, e)])


def correlation_curseur(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    vals = d["valeurs"]
    X, Eps = _paire_orthogonale()
    cote = min(y1 - y0 - 190, (x1 - x0) * 0.52)
    larg_n = min(1.5 * cote, (x1 - x0) * 0.56)                            # cadre plus large que haut
    cx, cy = x0 + 100 + larg_n / 2, y0 + 40 + cote / 2
    r = mn.ValueTracker(float(vals[0]))
    ech, echx = cote / 2 / 2.45, larg_n / 2 / 2.0
    cadre = mn.VGroup(mn.Line(o.px(cx - larg_n / 2, cy + cote / 2), o.px(cx + larg_n / 2, cy + cote / 2), color=ENCRE, stroke_width=TRAIT),
                      mn.Line(o.px(cx - larg_n / 2, cy + cote / 2), o.px(cx - larg_n / 2, cy - cote / 2), color=ENCRE, stroke_width=TRAIT),
                      o.formule("x", taille=66).move_to(o.px(cx + larg_n / 2 + 30, cy + cote / 2)),
                      o.formule("y", taille=66).move_to(o.px(cx - larg_n / 2 - 34, cy - cote / 2 + 16)))

    def place(i):
        v = r.get_value()
        y = v * X[i] + math.sqrt(max(0.0, 1 - v * v)) * Eps[i]
        return o.px(cx + X[i] * echx, cy - y * ech)

    dots = [mn.Dot(place(i), radius=o.lg_px(13), color=BLEU, stroke_color=ENCRE, stroke_width=3) for i in range(len(X))]
    # curseur de −1 à 1 sous le nuage
    gx0, gx1, gy = x0 + 130, x1 - 130, y1 - 72
    C = lambda v: gx0 + (v + 1) / 2 * (gx1 - gx0)                         # noqa: E731
    regle = mn.VGroup(mn.Line(o.px(gx0, gy), o.px(gx1, gy), color=ENCRE, stroke_width=TRAIT))
    for v in (-1, -0.5, 0, 0.5, 1):
        regle.add(mn.Line(o.px(C(v), gy - 12), o.px(C(v), gy + 12), color=ENCRE, stroke_width=5),
                  o.texte(signe(v, lg), 32).move_to(o.px(C(v), gy + 42)))
    bouton = mn.always_redraw(lambda: mn.Dot(o.px(C(r.get_value()), gy), radius=o.lg_px(22), color=OR, stroke_color=ENCRE, stroke_width=5).set_z_index(5))
    xd = (cx + larg_n / 2 + 60 + x1) / 2
    larg = x1 - (cx + larg_n / 2 + 90)

    def nombre():
        v = r.get_value()
        s = f"{abs(v):.2f}".replace(".", "," if lg == "fr" else ".")
        return o.texte(("r = −" if v < -0.004 else "r = ") + s, 88, ALERTE).move_to(o.px(xd, y0 + 130))

    val = mn.always_redraw(nombre)
    cartes = []
    for t in d["textes"]:
        m = mn.VGroup(*[o.texte(s, 42) for s in t.split("\n")]).arrange(mn.DOWN, buff=o.lg_px(14))
        if m.width > o.lg_px(larg - 60):
            m.scale_to_fit_width(o.lg_px(larg - 60))
        cartes.append(o.carte(m, fond=BLANC, marge=24).move_to(o.px(xd, y0 + 330)))

    def e_depart():
        return o.Suite([[mn.Create(cadre), mn.Create(regle)], [mn.LaggedStart(*[mn.GrowFromCenter(q) for q in dots], lag_ratio=0.05)],
                        [mn.FadeIn(bouton), mn.FadeIn(val)], [mn.FadeIn(cartes[0], scale=1.2)], 0.4])

    def e_vers(k):
        if k == 1:
            for i, q in enumerate(dots):
                q.add_updater(lambda m, i=i: m.move_to(place(i)))
        return o.Suite([[mn.FadeOut(cartes[k - 1])], [r.animate(rate_func=mn.smooth).set_value(float(vals[k]))], 0.2] +
                       [[mn.FadeIn(cartes[k], scale=1.2)], 0.4])

    return [e_depart] + [lambda k=k: e_vers(k) for k in range(1, len(vals))]


def point_isole(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    pts, (vx, vy) = d["points"], d["vers"]
    N = Nuage(o, d, *_zone_nuage(o, 0.72))
    dots = [N.point(*p) for p in pts]
    ax, ay = pts[-1]
    t = mn.ValueTracker(0.0)
    pos = lambda: (ax + (vx - ax) * t.get_value(), ay + (vy - ay) * t.get_value())   # noqa: E731
    xd = (N.x1 + 40 + x1) / 2
    cadre = mn.RoundedRectangle(corner_radius=o.lg_px(16), width=o.lg_px(x1 - N.x1 - 70), height=o.lg_px(140), color=ENCRE, stroke_width=6,
                                fill_color=BLANC, fill_opacity=1).move_to(o.px(xd, y0 + 160))

    def nombre():
        r = correlation(pts[:-1] + [pos()])
        s = f"{abs(r):.2f}".replace(".", "," if lg == "fr" else ".")
        return o.texte(("r = −" if r < -0.004 else "r = ") + s, 70, ALERTE).move_to(cadre)

    val = mn.always_redraw(nombre)

    def e_points():
        return o.Suite([N.tracer(), [mn.LaggedStart(*[mn.GrowFromCenter(q) for q in dots], lag_ratio=0.25)]])

    def e_r():
        return o.Suite([[mn.FadeIn(cadre), mn.FadeIn(val)], 1.0])

    def e_glisse():
        dots[-1].add_updater(lambda m: m.move_to(N.p(*pos())))
        return o.Suite([[dots[-1].animate.set_fill(ALERTE)], [t.animate(rate_func=mn.smooth).set_value(1.0)], 0.6])

    return [e_points, e_r, e_glisse]


ANIMATIONS.update({f.__name__: f for f in (nuage_points, covariance_rectangles, correlation_curseur, point_isole)})

from exploration import EXPLORATION  # noqa: E402  (nettoyer un tableau, comparer deux groupes à x égal : fichier à part)

ANIMATIONS.update(EXPLORATION)


# ---------------------------------------------------------------- variance, écart-type, score z
def moyenne_ecart(vals):
    """Moyenne et écart-type d'une série complète (division par n), comme catalogue.moyenne_ecart."""
    m = sum(vals) / len(vals)
    return m, math.sqrt(sum((v - m) ** 2 for v in vals) / len(vals))


def egal(v, dec=2):
    """« = » si la valeur affichée est exacte, « ≈ » sinon."""
    return "=" if abs(v - round(v, dec)) < 1e-9 else r"\approx "


def signe_plus(v, lg):
    return ("+" if v > 0 else "") + tex(court(v, lg))


def carres_ecarts(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    vals = d["valeurs"]
    n = len(vals)
    m, s = moyenne_ecart(vals)
    ec = [v - m for v in vals]
    haut, bas = max(0, max(ec)), max(0, -min(ec))
    xg = x0 + 60
    large = (x1 - x0) * 0.62
    jeu = 58                                                              # espace entre deux carrés
    u = min((y1 - y0 - 230) / (haut + bas), (large - n * jeu) / max(1e-9, sum(abs(e) for e in ec)))
    ym = y0 + 110 + haut * u
    xs, x = [], xg + 70
    for e in ec:
        xs.append(x)
        x += abs(e) * u + jeu
    xd = x + 10
    ligne = mn.Line(o.px(xg - 20, ym), o.px(xd, ym), color=ENCRE, stroke_width=TRAIT)
    lm = o.formule(rf"\bar{{x}}={tex(court(m, lg))}", taille=60).move_to(o.px(xd + 14, ym), aligned_edge=mn.LEFT)
    Y = lambda e: ym - e * u                                              # noqa: E731
    dots = [mn.Dot(o.px(a, Y(e)), radius=o.lg_px(14), color=BLEU, stroke_color=ENCRE, stroke_width=3).set_z_index(4) for a, e in zip(xs, ec)]
    noms = [o.texte(court(v, lg), 34).move_to(o.px(a, Y(e) - 38 if e >= 0 else Y(e) + 38)) for v, a, e in zip(vals, xs, ec)]
    traits = [mn.Line(o.px(a, ym), o.px(a, Y(e)), color=ALERTE, stroke_width=10).set_z_index(3) for a, e in zip(xs, ec)]
    let = [o.formule(signe_plus(e, lg), taille=56, couleur=ALERTE).move_to(o.px(a - 12, (ym + Y(e)) / 2 if e else ym + 34), aligned_edge=mn.RIGHT)
           for a, e in zip(xs, ec)]
    carres, aires = [], []
    for a, e in zip(xs, ec):
        c = abs(e) * u
        r = mn.Rectangle(width=o.lg_px(max(c, 1)), height=o.lg_px(max(c, 1)), color=ENCRE, stroke_width=5, fill_color=CLAIR[OR],
                         fill_opacity=1).move_to(o.px(a + c / 2, (ym + Y(e)) / 2))
        carres.append(r)
        t = o.formule(tex(court(e * e, lg)), taille=min(84, max(50, c * 0.5)))
        aires.append(t.move_to(r) if e else t.move_to(o.px(a + 26, ym + 34)))
    cx = (xd + 150 + x1) / 2
    w = x1 - xd - 190
    somme = "+".join(tex(court(e * e, lg)) for e in ec)
    tot = sum(e * e for e in ec)
    l1 = o.formule(rf"\dfrac{{{somme}}}{{{n}}}=\dfrac{{{tex(court(tot, lg))}}}{{{n}}}", taille=80)
    if l1.width > o.lg_px(w):
        l1.scale_to_fit_width(o.lg_px(w))
    l1.move_to(o.px(cx, y0 + 110))
    l2 = o.carte(o.formule(rf"\sigma^2{egal(s * s)}{tex(court(s * s, lg))}", taille=84), fond=BLANC, marge=16).move_to(o.px(cx, y0 + 250))
    c = s * u
    moyen = mn.Rectangle(width=o.lg_px(c), height=o.lg_px(c), color=ENCRE, stroke_width=TRAIT, fill_color=OR, fill_opacity=1)
    moyen.move_to(o.px(cx, y0 + 345 + c / 2))
    legende = o.texte(mots(lg, "carré\nmoyen", "mean\nsquare"), 32, GRIS)
    if c >= 130:                                                          # dans le carré s'il est assez grand
        legende.set_color(ENCRE).move_to(moyen).set_z_index(6)
    else:
        legende.next_to(moyen, mn.LEFT, buff=o.lg_px(14))
    cote = mn.Line(moyen.get_corner(mn.DL), moyen.get_corner(mn.DR), color=ALERTE, stroke_width=16).set_z_index(5)
    unite = d.get("unite", "")
    fin = rf"\sigma=\sqrt{{{tex(court(s * s, lg))}}}{egal(s)}{tex(court(s, lg))}" + (rf"\ \mathrm{{{unite}}}" if unite else "")
    l3 = o.carte(o.formule(fin, taille=88), fond=OR, marge=18)
    libre = 2 * (x1 - 24 - cx)                                            # la carte reste entière dans la case
    if l3.width > o.lg_px(libre):
        l3.scale_to_fit_width(o.lg_px(libre))
    l3.move_to(o.px(cx, y0 + 345 + c + 100))

    def e_points():
        return o.Suite([[mn.Create(ligne), mn.FadeIn(lm)], [mn.LaggedStart(*[mn.FadeIn(mn.VGroup(p, t), shift=mn.DOWN * 0.3) for p, t in zip(dots, noms)], lag_ratio=0.2)], 0.5])

    def e_ecarts():
        return o.Suite([[mn.LaggedStart(*[mn.Create(t) for t in traits], lag_ratio=0.25)],
                        [mn.LaggedStart(*[mn.FadeIn(t) for t in let], lag_ratio=0.25)], 0.4])

    def e_carres():
        return o.Suite([[mn.LaggedStart(*[mn.GrowFromPoint(r, t.get_center()) for r, t in zip(carres, traits)], lag_ratio=0.25)],
                        [mn.LaggedStart(*[mn.FadeIn(t, scale=1.3) for t in aires], lag_ratio=0.25)], 0.4])

    def e_moyenne():
        return o.Suite([[mn.Write(l1)], [mn.TransformFromCopy(mn.VGroup(*carres), moyen), mn.FadeIn(legende)], [mn.FadeIn(l2, scale=1.2)], 0.4])

    def e_racine():
        return o.Suite([[mn.Create(cote)], [mn.FadeIn(l3, scale=1.3)], 0.6])

    return [e_points, e_ecarts, e_carres, e_moyenne, e_racine]


def _bande(o, A, m, s, y, h):
    """Bande [moyenne − écart-type ; moyenne + écart-type] et trait de la moyenne, à la hauteur y (bas de la bande)."""
    mn = o.mn
    r = mn.Rectangle(width=o.lg_px(A.X(m + s) - A.X(m - s)), height=o.lg_px(h), stroke_width=0, fill_color=CLAIR[OR], fill_opacity=1)
    r.move_to(o.px(A.X(m), y - h / 2)).set_z_index(-1)
    return r, mn.Line(o.px(A.X(m), y), o.px(A.X(m), y - h), color=ALERTE, stroke_width=8)


def bandes_ecart_type(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    S = d["series"]
    A = Axe(o, d["axe"], x0 + 90, x1 - 90, y1 - 120, d.get("unite", ""))
    h = 110
    pas = (A.y - y0) / len(S)
    ys = [y0 + pas * i + pas * 0.62 for i in range(len(S))]
    noms, pts, sols, bandes, fleches, calc = [], [], [], [], [], []
    for ser, y in zip(S, ys):
        m, s = moyenne_ecart(ser["valeurs"])
        noms.append(o.texte(ser["nom"], 38, BLEU).move_to(o.px(x0 + 50, y - h - 26), aligned_edge=mn.LEFT))
        sols.append(mn.Line(o.px(A.x0, y), o.px(A.x1, y), color=GRIS, stroke_width=4))
        pts.append(A.points(ser["valeurs"], y - 18, 14))
        r, t = _bande(o, A, m, s, y, h)
        bandes.append((r, t))
        fleches.append(mn.VGroup(_crochet(o, A.X(m - s), A.X(m), y + 26, BLEU, 11), _crochet(o, A.X(m), A.X(m + s), y + 26, BLEU, 11)))
        f = o.formule(rf"\bar{{x}}={tex(court(m, lg))}\quad\sigma{egal(s)}{tex(court(s, lg))}", taille=68)
        calc.append(f.move_to(o.px(A.X(m), y + 70)))

    def e_points():
        temps = [[mn.Create(A.mob)]]
        for i in range(len(S)):
            temps += [[mn.FadeIn(noms[i]), mn.Create(sols[i])], [mn.LaggedStart(*[mn.FadeIn(p, shift=mn.DOWN * 0.4) for p in pts[i]], lag_ratio=0.15)]]
        return o.Suite(temps + [0.3])

    def e_bande(i):
        return o.Suite([[mn.Create(bandes[i][1])], [mn.GrowFromCenter(bandes[i][0]), mn.Create(fleches[i])], [mn.FadeIn(calc[i])], 0.5])

    return [e_points] + [lambda i=i: e_bande(i) for i in range(len(S))]


def changement_unite(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    v, b, a = d["valeurs"], d["plus"], d["fois"]
    A = Axe(o, d["axe"], x0 + 250, x1 - 400, y1 - 120, d.get("unite", ""))
    h = 96
    pas = (A.y - y0) / 3
    ys = [y0 + pas * (i + 0.80) for i in range(3)]
    series = [v, [x + b for x in v], [a * x for x in v]]
    noms = ["x", rf"x+{tex(court(b, lg))}", rf"{tex(court(a, lg))}\,x"]
    R = []
    for vals, nom, y in zip(series, noms, ys):
        m, s = moyenne_ecart(vals)
        r, t = _bande(o, A, m, s, y, h)
        R.append(dict(nom=o.formule(nom, taille=80).move_to(o.px(x0 + 125, y - h / 2)),
                      sol=mn.Line(o.px(A.x0, y), o.px(A.x1, y), color=GRIS, stroke_width=4), pts=A.points(vals, y - 18, 13),
                      bande=r, trait=t,
                      calc=mn.VGroup(o.formule(rf"\bar{{x}}={tex(court(m, lg))}".replace("x", "x" if y == ys[0] else "y"), taille=62),
                                     o.formule(rf"\sigma{egal(s)}{tex(court(s, lg))}", taille=72, couleur=ALERTE)).arrange(mn.DOWN, buff=o.lg_px(14))
                      .move_to(o.px(x1 - 190, y - h / 2))))

    def e_base():
        r = R[0]
        return o.Suite([[mn.Create(A.mob), mn.FadeIn(r["nom"]), mn.Create(r["sol"])], [mn.LaggedStart(*[mn.FadeIn(p, shift=mn.DOWN * 0.4) for p in r["pts"]], lag_ratio=0.15)],
                        [mn.GrowFromCenter(r["bande"]), mn.Create(r["trait"])], [mn.FadeIn(r["calc"])], 0.4])

    def e_copie(i):
        r, q = R[i], R[0]
        return o.Suite([[mn.FadeIn(r["nom"]), mn.Create(r["sol"])], [mn.TransformFromCopy(p, z) for p, z in zip(q["pts"], r["pts"])],
                        [mn.TransformFromCopy(q["bande"], r["bande"]), mn.Create(r["trait"])], [mn.FadeIn(r["calc"], scale=1.2)], 0.4])

    return [e_base, lambda: e_copie(1), lambda: e_copie(2)]


def echantillons_n1(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    pop = d["population"]
    k = len(pop)
    m, s = moyenne_ecart(pop)
    var = s * s
    tirages = [(a, b) for a in pop for b in pop]
    dev = [((a - b) ** 2) / 2 for a, b in tirages]                        # somme des carrés des écarts, deux valeurs
    lt = (x1 - x0) * 0.56
    cw, ch = (lt - 60) / k, (y1 - y0 - 190) / k
    pcartes = mn.VGroup(*[o.carte(o.formule(tex(court(v, lg)), taille=70), fond=CLAIR[BLEU], marge=16, bord=5) for v in pop]).arrange(mn.RIGHT, buff=o.lg_px(24))
    titre = o.texte(mots(lg, "population :", "population:"), 36, BLEU)
    ptxt = o.formule(rf"\sigma^2={tex(court(var, lg))}", taille=80)
    tete = mn.VGroup(titre, pcartes, ptxt).arrange(mn.RIGHT, buff=o.lg_px(34)).move_to(o.px(x0 + 50, y0 + 80), aligned_edge=mn.LEFT)
    cases, val_n, val_n1 = [], [], []
    for i, ((a, b), q) in enumerate(zip(tirages, dev)):
        cx, cy = x0 + 40 + cw * (i % k + 0.5), y0 + 165 + ch * (i // k + 0.5)
        r = mn.RoundedRectangle(corner_radius=o.lg_px(12), width=o.lg_px(cw - 18), height=o.lg_px(ch - 16), color=ENCRE, stroke_width=5,
                                fill_color=BLANC, fill_opacity=1).move_to(o.px(cx, cy))
        cases.append(mn.VGroup(r, o.formule(rf"{tex(court(a, lg))}\ ;\ {tex(court(b, lg))}", taille=62).move_to(o.px(cx, cy - ch * 0.20))))
        val_n.append(o.formule(tex(court(q / 2, lg)), taille=72, couleur=BLEU).move_to(o.px(cx, cy + ch * 0.17)))
        val_n1.append(o.formule(tex(court(q, lg)), taille=72, couleur=ALERTE).move_to(o.px(cx, cy + ch * 0.17)))
    cxd = (x0 + lt + 40 + x1) / 2
    N = len(tirages)

    def bloc(div, moy, couleur, juste, y):
        t = o.formule(rf"\text{{{mots(lg, 'diviser par', 'divide by')}}}\ {div}", taille=66, couleur=couleur)
        f = o.formule(rf"\text{{{mots(lg, 'moyenne', 'mean')}}}=\dfrac{{{tex(court(moy * N, lg))}}}{{{N}}}={tex(court(moy, lg))}", taille=70)
        v = o.carte(o.texte(mots(lg, "trop petit !", "too small!") if not juste else mots(lg, "juste !", "correct!"), 40), fond=OR if juste else CLAIR[ALERTE], marge=14)
        return mn.VGroup(t, f, v).arrange(mn.DOWN, buff=o.lg_px(22)).move_to(o.px(cxd, y))

    b1 = bloc("n=2", sum(dev) / 2 / N, BLEU, False, y0 + (y1 - y0) * 0.28)
    b2 = bloc("n-1=1", sum(dev) / N, ALERTE, True, y0 + (y1 - y0) * 0.74)

    def e_pop():
        return o.Suite([[mn.FadeIn(titre)], [mn.LaggedStart(*[mn.GrowFromCenter(c) for c in pcartes], lag_ratio=0.3)], [mn.Write(ptxt)], 0.4])

    def e_tirages():
        return o.Suite([[mn.LaggedStart(*[mn.FadeIn(c, scale=0.8) for c in cases], lag_ratio=0.2)], 0.3])

    def e_n():
        return o.Suite([[mn.LaggedStart(*[mn.FadeIn(t) for t in val_n], lag_ratio=0.2)], [mn.FadeIn(b1[0])], [mn.Write(b1[1])], [mn.FadeIn(b1[2], scale=1.3)], 0.4])

    def e_n1():
        return o.Suite([[mn.LaggedStart(*[mn.ReplacementTransform(p, q) for p, q in zip(val_n, val_n1)], lag_ratio=0.2)], [mn.FadeIn(b2[0])], [mn.Write(b2[1])],
                        [mn.FadeIn(b2[2], scale=1.3)], 0.6])

    return [e_pop, e_tirages, e_n, e_n1]


def score_z(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    S = d["series"]
    X0, X1 = x0 + 110, x1 - 640
    X = lambda z: X0 + (z + 3) / 6 * (X1 - X0)                            # noqa: E731
    pas = (y1 - y0) / len(S)
    B = []
    for i, ser in enumerate(S):
        m, s, v = ser["moyenne"], ser["ecart"], ser["valeur"]
        z = (v - m) / s
        y = y0 + pas * (i + 0.66)
        axe = mn.VGroup(mn.Line(o.px(X0 - 30, y), o.px(X1 + 30, y), color=ENCRE, stroke_width=TRAIT),
                        *[mn.Line(o.px(X(k), y - 10), o.px(X(k), y + 14), color=ENCRE, stroke_width=5) for k in range(-3, 4)])
        reels = [o.texte(court(m + k * s, lg), 32).move_to(o.px(X(k), y + 46)) for k in range(-3, 4)]
        zs = [o.formule(str(k), taille=62, couleur=BLEU).move_to(o.px(X(k), y + 48)) for k in range(-3, 4)]
        nom = o.texte(ser["nom"], 38, BLEU).move_to(o.px(x0 + 50, y - pas * 0.50), aligned_edge=mn.LEFT)
        centre = mn.Line(o.px(X(0), y), o.px(X(0), y - 62), color=GRIS, stroke_width=6)
        cm = o.formule(rf"\bar{{x}}", taille=60, couleur=GRIS).move_to(o.px(X(0), y - 88))
        pt = mn.Dot(o.px(X(z), y), radius=o.lg_px(17), color=ALERTE, stroke_color=ENCRE, stroke_width=4).set_z_index(5)
        et = o.carte(o.texte(ser["etiquette"], 34), fond=BLANC, marge=10, bord=4).move_to(o.px(X(z), y - 66))
        bras = mn.Line(o.px(X(0), y), o.px(X(z), y), color=ALERTE, stroke_width=14).set_z_index(3)
        gauche = tex(court(v, lg)), tex(court(m, lg)), tex(court(s, lg))
        f = o.formule(rf"z=\dfrac{{{gauche[0]}-{gauche[1]}}}{{{gauche[2]}}}{egal(z)}{tex(court(z, lg))}", taille=84)
        f = o.carte(f, fond=OR if d.get("gagnant") == i else BLANC, marge=20).move_to(o.px((X1 + 40 + x1) / 2, y - 20))
        if f.width > o.lg_px(x1 - X1 - 70):
            f.scale_to_fit_width(o.lg_px(x1 - X1 - 70))
        B.append(dict(axe=axe, reels=reels, zs=zs, nom=nom, centre=centre, cm=cm, pt=pt, et=et, bras=bras, f=f))

    def e_axe(i):
        b = B[i]
        return o.Suite([[mn.FadeIn(b["nom"]), mn.Create(b["axe"])], [mn.LaggedStart(*[mn.FadeIn(t) for t in b["reels"]], lag_ratio=0.1)],
                        [mn.Create(b["centre"]), mn.FadeIn(b["cm"])], [mn.GrowFromCenter(b["pt"]), mn.FadeIn(b["et"], shift=mn.DOWN * 0.3)], 0.3])

    def e_z(i):
        b = B[i]
        return o.Suite([[mn.ReplacementTransform(p, q) for p, q in zip(b["reels"], b["zs"])], [mn.Create(b["bras"])], [mn.FadeIn(b["f"], scale=1.2)], 0.5])

    return [lambda i=i: e_axe(i) for i in range(len(S))] + [lambda i=i: e_z(i) for i in range(len(S))]


ANIMATIONS.update({f.__name__: f for f in (carres_ecarts, bandes_ecart_type, changement_unite, echantillons_n1,
                                           score_z)})


# ---------------------------------------------------------------- tableaux croisés et paradoxe de Simpson
CLAIR_BLEU, CLAIR_OR = "#C9DBEA", "#FBE3B4"        # aplats clairs opaques (un aplat transparent griserait)


def _pct(x, lg):
    """Pourcentage (x entre 0 et 1), une décimale au plus : « 24 % » en français, « 24% » en anglais."""
    v = round(100 * x, 1)
    s = fmt(v, lg, 0 if v == int(v) else 1)
    return s + ("\u00a0%" if lg == "fr" else "%")


def mosaique(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    pan = d["panneaux"]
    k = len(pan)
    larg = min(760, (x1 - x0 - 120 * (k + 1)) / k)
    haut, bas = y0 + 130, y1 - 125
    fonds, etiquettes, pleins, taux, niveaux, resultats, fusion = [], [], [], [], [], [], []
    for j, p in enumerate(pan):
        cx = x0 + (x1 - x0) * (2 * j + 1) / (2 * k)
        g = cx - larg / 2
        n, f = p["effectifs"], p["favorables"]
        total = sum(n)
        etiquettes.append(o.texte(p["nom"], 46).move_to(o.px(cx, y0 + 52)))
        x = g
        for i in range(2):
            w, t = larg * n[i] / total, f[i] / n[i]
            clair, vif = ((CLAIR_BLEU, BLEU), (CLAIR_OR, OR))[i]
            h = (bas - haut) * t
            fonds.append(mn.Rectangle(width=o.lg_px(w), height=o.lg_px(bas - haut), color=ENCRE, stroke_width=TRAIT,
                                      fill_color=clair, fill_opacity=1).move_to(o.px(x + w / 2, (haut + bas) / 2)))
            pleins.append(mn.Rectangle(width=o.lg_px(w), height=o.lg_px(h), color=ENCRE, stroke_width=TRAIT,
                                       fill_color=vif, fill_opacity=1).move_to(o.px(x + w / 2, bas - h / 2)))
            etiquettes.append(mn.VGroup(o.texte(d["groupes"][i], 30), o.texte(_pct(n[i] / total, lg), 32))
                              .arrange(mn.DOWN, buff=o.lg_px(8)).move_to(o.px(x + w / 2, bas + 58)))
            et = o.texte(_pct(t, lg), 42)
            if et.width > o.lg_px(w * 0.8):                              # colonne étroite : rester dans sa largeur
                et.scale_to_fit_width(o.lg_px(w * 0.8))
            taux.append(et.move_to(o.px(x + w / 2, bas - h - 30)))
            x += w
        tt = sum(f) / total
        h = (bas - haut) * tt
        niveaux.append(mn.Rectangle(width=o.lg_px(larg), height=o.lg_px(h), color=ENCRE, stroke_width=TRAIT,
                                    fill_color=ALERTE, fill_opacity=1).move_to(o.px(cx, bas - h / 2)))
        fusion.append((2 * j, 2 * j + 1, j))
        resultats.append(o.carte(o.texte("Total" + ("\u00a0: " if lg == "fr" else ": ") + _pct(tt, lg), 44), marge=16)
                         .move_to(o.px(cx, bas - h / 2)))

    def e_largeurs():
        return [mn.LaggedStart(*[mn.FadeIn(r) for r in fonds], lag_ratio=0.2),
                mn.LaggedStart(*[mn.FadeIn(e) for e in etiquettes], lag_ratio=0.15)]

    def e_taux():
        return o.Suite([[mn.GrowFromEdge(pleins[i], mn.DOWN), mn.FadeIn(taux[i])] for i in range(2 * k)])

    def e_niveau():
        # les deux aires se fondent en une seule, de même aire : sa hauteur est la moyenne pondérée
        return o.Suite([[mn.FadeOut(t) for t in taux]
                        + [mn.ReplacementTransform(mn.VGroup(pleins[a], pleins[b]), mn.VGroup(niveaux[j]))
                           for a, b, j in fusion],
                        [mn.FadeIn(r, scale=1.2) for r in resultats], 1.0])

    return [e_largeurs, e_taux, e_niveau]


def simpson_droites(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    lo, hi, pas = d["axe"]["min"], d["axe"]["max"], d["axe"]["pas"]
    R = Repere(o, x0 + 190, y0 + 90, x1 - 420, y1 - 140)
    X = lambda q: R.x0 + q * (R.x1 - R.x0)                               # noqa: E731
    Y = lambda t: R.y(100 * t, lo, hi)                                   # noqa: E731
    axes = mn.VGroup(R.axes(), R.graduation(lo, hi, pas, lg))
    for q in (0, 0.2, 0.4, 0.6, 0.8, 1):
        axes.add(mn.Line(o.px(X(q), R.y1), o.px(X(q), R.y1 + 12), color=ENCRE, stroke_width=4),
                 o.texte(_pct(q, lg), 28).move_to(o.px(X(q), R.y1 + 38)))
    axes.add(o.texte(d["groupes"][1], 32).move_to(o.px((X(0) + X(1)) / 2, R.y1 + 92)))
    axes.add(o.texte(mots(lg, "taux total (%)", "overall rate (%)"), 32).move_to(o.px(R.x0 + 60, y0 + 34)))
    series, q0 = [], d["part_commune"]
    for s, c in zip(d["series"], (BLEU, ALERTE)):
        n, f = s["effectifs"], s["favorables"]
        a, b = f[0] / n[0], f[1] / n[1]
        series.append({"c": c, "a": a, "b": b, "part": n[1] / sum(n), "nom": s["nom"]})
    seg = [mn.Line(o.px(X(0), Y(s["a"])), o.px(X(1), Y(s["b"])), color=s["c"], stroke_width=TRAIT + 3) for s in series]
    noms = [o.texte(s["nom"], 38, s["c"]).next_to(o.px(X(1), Y(s["b"])), mn.RIGHT, buff=o.lg_px(24)) for s in series]
    T = lambda s, q: s["a"] + q * (s["b"] - s["a"])                      # noqa: E731
    cotes = [mn.UP, mn.DOWN]                                             # étiquette au-dessus de l'une, sous l'autre

    def marque(i, q):
        s = series[i]
        p = o.px(X(q), Y(T(s, q)))
        pied = mn.DashedLine(p, o.px(X(q), R.y1), color=s["c"], stroke_width=4)
        point = mn.Dot(p, radius=o.lg_px(17), color=s["c"]).set_stroke(ENCRE, 5)
        et = o.carte(o.texte(_pct(T(s, q), lg), 38), marge=10, bord=4).next_to(point, cotes[i], buff=o.lg_px(16))
        return pied, point, et

    reels = [marque(i, s["part"]) for i, s in enumerate(series)]
    communs = [marque(i, q0) for i in range(2)]

    def e_axes():
        return o.Suite([[mn.Create(axes)], [mn.Create(seg[0]), mn.FadeIn(noms[0])], [mn.Create(seg[1]), mn.FadeIn(noms[1])]])

    def e_reels():
        return o.Suite([[mn.Create(m[0]), mn.FadeIn(m[1], scale=1.5), mn.FadeIn(m[2])] for m in reels])

    def e_communs():
        return o.Suite([[mn.ReplacementTransform(a, b) for r, c in zip(reels, communs) for a, b in zip(r, c)], 0.6])

    return [e_axes, e_reels, e_communs]


ANIMATIONS.update({f.__name__: f for f in (mosaique, simpson_droites)})


# ================================================================ outils de calcul 2 (vidéo 12 du Parcours statistique)
class Plan2D:
    """Repère à deux axes gradués. Les axes se croisent en zéro s'il est visible, sinon au bord."""

    def __init__(self, o, ax, ay, x0, y0, x1, y1, nom_x="", nom_y="", grille=True, taille=28):
        self.o, self.ax, self.ay = o, ax, ay
        self.x0, self.y0, self.x1, self.y1 = x0, y0, x1, y1
        mn, lg = o.mn, o.lg
        zx, zy = max(ax["min"], min(0, ax["max"])), max(ay["min"], min(0, ay["max"]))
        self.oy, self.ox = self.Y(zy), self.X(zx)                         # ordonnée (px) de l'axe x, abscisse de l'axe y
        self.grille, self.axes = mn.VGroup(), mn.VGroup()
        self.gx, self.gy = mn.VGroup(), mn.VGroup()
        dec = lambda a: 0 if float(a["pas"]).is_integer() else 1          # noqa: E731
        for k in range(round((ax["max"] - ax["min"]) / ax["pas"]) + 1):
            v = ax["min"] + k * ax["pas"]
            if grille:
                self.grille.add(mn.Line(o.px(self.X(v), y0), o.px(self.X(v), y1), color="#DADFE5", stroke_width=2))
            self.gx.add(mn.Line(o.px(self.X(v), self.oy), o.px(self.X(v), self.oy + 12), color=ENCRE, stroke_width=4))
            if not (zx == v and self.oy < y1 - 1):                        # le zéro central n'est écrit qu'une fois
                self.gx.add(o.texte(fmt(v, lg, dec(ax)), taille).move_to(o.px(self.X(v), self.oy + 38)))
        for k in range(round((ay["max"] - ay["min"]) / ay["pas"]) + 1):
            v = ay["min"] + k * ay["pas"]
            if grille:
                self.grille.add(mn.Line(o.px(x0, self.Y(v)), o.px(x1, self.Y(v)), color="#DADFE5", stroke_width=2))
            self.gy.add(mn.Line(o.px(self.ox - 12, self.Y(v)), o.px(self.ox, self.Y(v)), color=ENCRE, stroke_width=4))
            self.gy.add(o.texte(fmt(v, lg, dec(ay)), taille).move_to(o.px(self.ox - 22, self.Y(v)), aligned_edge=mn.RIGHT))
        self.grille.set_z_index(-2)
        self.axes.add(mn.Arrow(o.px(x0, self.oy), o.px(x1 + 45, self.oy), color=ENCRE, stroke_width=TRAIT, buff=0, tip_length=o.lg_px(20)),
                      mn.Arrow(o.px(self.ox, y1), o.px(self.ox, y0 - 45), color=ENCRE, stroke_width=TRAIT, buff=0, tip_length=o.lg_px(20)))
        self.noms = mn.VGroup()
        if nom_x:
            self.noms.add(o.texte(nom_x, 30).move_to(o.px((x0 + x1) / 2, self.oy + 84 if self.oy > y1 - 1 else y1 + 40)))
        if nom_y:
            self.noms.add(o.texte(nom_y, 30).move_to(o.px(self.ox + 26, y0 - 36), aligned_edge=mn.LEFT))

    def X(self, v):
        return self.x0 + (v - self.ax["min"]) / (self.ax["max"] - self.ax["min"]) * (self.x1 - self.x0)

    def Y(self, v):
        return self.y1 - (v - self.ay["min"]) / (self.ay["max"] - self.ay["min"]) * (self.y1 - self.y0)

    def p(self, x, y):
        return self.o.px(self.X(x), self.Y(y))

    def point(self, x, y, couleur, r=14):
        return self.o.mn.Dot(self.p(x, y), radius=self.o.lg_px(r), color=couleur, stroke_color=ENCRE, stroke_width=3).set_z_index(4)

    def apparaitre(self):
        mn = self.o.mn
        return [mn.FadeIn(self.grille), mn.Create(self.axes), mn.FadeIn(self.gx), mn.FadeIn(self.gy), mn.FadeIn(self.noms)]

    def segment(self, a, b):
        """Extrémités visibles de la droite y = ax + b, coupée au cadre du repère."""
        xs = [self.ax["min"], self.ax["max"]]
        if a:
            xs += [(self.ay["min"] - b) / a, (self.ay["max"] - b) / a]
        eps = 1e-9
        ok = sorted(x for x in xs if self.ax["min"] - eps <= x <= self.ax["max"] + eps
                    and self.ay["min"] - eps <= a * x + b <= self.ay["max"] + eps)
        return ok[0], ok[-1]


def _signe(v, lg, dec=2):
    """« + 200 » ou « - 3 » pour la fin d'une équation (mathtext)."""
    return ("-" if v < 0 else "+") + tex(court(abs(v), lg, dec))


def _equation(a, b, lg):
    ca = "" if a == 1 else "-" if a == -1 else tex(court(a, lg))
    return rf"y={ca}\,x" + (_signe(b, lg) if b else "")


def droite_repere(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    (xa, ya), (xb, yb) = d["points"]
    a, b = (yb - ya) / (xb - xa), ya - (yb - ya) / (xb - xa) * xa
    P = Plan2D(o, d["x"], d["y"], x0 + 170, y0 + 95, x0 + (x1 - x0) * 0.60, y1 - 125, d.get("nom_x", ""), d.get("nom_y", ""))
    sep = " ; " if lg == "fr" else ", "

    def point(x, y, nom, cote):
        g = mn.VGroup(mn.DashedLine(o.px(P.X(x), P.oy), P.p(x, y), color=GRIS, stroke_width=5),
                      mn.DashedLine(o.px(P.ox, P.Y(y)), P.p(x, y), color=GRIS, stroke_width=5))
        t = o.texte(f"{nom} ({court(x, lg)}{sep}{court(y, lg)})", 34, BLEU)
        t.move_to(o.px(P.X(x) + cote * 18, P.Y(y) - 40), aligned_edge=mn.RIGHT if cote < 0 else mn.LEFT)
        manque = (P.ox + 26 - t.get_left()[0] / o.u - o.d["largeur"] / 2)   # place perdue contre l'axe y (px)
        if manque > 0:                                                    # décalé à droite, et relevé au-dessus de la droite
            t.shift(mn.RIGHT * o.lg_px(manque) + mn.UP * o.lg_px(max(0, a) * manque * (P.Y(0) - P.Y(1)) / (P.X(1) - P.X(0)) + 6))
        return g, P.point(x, y, BLEU), t

    A, B = point(xa, ya, "A", -1), point(xb, yb, "B", -1)
    s0, s1 = P.segment(a, b)
    droite = mn.Line(P.p(s0, a * s0 + b), P.p(s1, a * s1 + b), color=OR, stroke_width=10).set_z_index(2)
    coin = (xb, ya)
    dx = mn.Line(P.p(xa, ya), P.p(*coin), color=ALERTE, stroke_width=9).set_z_index(3)
    dy = mn.Line(P.p(*coin), P.p(xb, yb), color=ALERTE, stroke_width=9).set_z_index(3)
    bas = 1 if yb > ya else -1
    tdx = o.texte("+ " + court(xb - xa, lg), 38, ALERTE).move_to(o.px((P.X(xa) + P.X(xb)) / 2, P.Y(ya) + 34 * bas))
    tdy = o.texte(("+ " if yb > ya else "− ") + court(abs(yb - ya), lg), 38, ALERTE) \
        .move_to(o.px(P.X(xb) + 18, (P.Y(ya) + P.Y(yb)) / 2), aligned_edge=mn.LEFT)
    cx = (P.x1 + 60 + x1) / 2
    w = o.lg_px(x1 - P.x1 - 130)
    c = lambda v: tex(court(v, lg))                                       # noqa: E731
    par = lambda v: rf"({c(v)})" if v < 0 else c(v)                       # noqa: E731
    f1 = o.formule(rf"a=\dfrac{{y_B-y_A}}{{x_B-x_A}}", taille=84)
    f2 = o.formule(rf"a=\dfrac{{{c(yb)}-{par(ya)}}}{{{c(xb)}-{par(xa)}}}=\dfrac{{{c(yb - ya)}}}{{{c(xb - xa)}}}={c(a)}", taille=76)
    f3 = o.formule(rf"b={c(b)}", taille=90, couleur=BLEU)
    f4 = o.formule(_equation(a, b, lg), taille=100)
    for m in (f1, f2, f3, f4):
        if m.width > w:
            m.scale_to_fit_width(w)
    h = y1 - y0
    for m, k in ((f1, 0.16), (f2, 0.38), (f3, 0.58)):
        m.move_to(o.px(cx, y0 + h * k))
    f4 = o.carte(f4, fond=OR).move_to(o.px(cx, y0 + h * 0.79))
    pb = P.point(0, b, ALERTE, 17)

    def e_premier():
        return o.Suite([P.apparaitre(), [mn.Create(A[0])], [mn.GrowFromCenter(A[1]), mn.FadeIn(A[2])], 0.5])

    def e_droite():
        return o.Suite([[mn.Create(B[0])], [mn.GrowFromCenter(B[1]), mn.FadeIn(B[2])], [mn.Create(droite)], 0.5])

    def e_pente():
        return o.Suite([[mn.FadeOut(A[0]), mn.FadeOut(B[0]), mn.Write(f1)], [mn.Create(dx), mn.FadeIn(tdx)],
                        [mn.Create(dy), mn.FadeIn(tdy)], [mn.Write(f2)], 0.6])

    def e_ordonnee():
        return o.Suite([[mn.GrowFromCenter(pb), mn.Flash(pb, color=ALERTE, flash_radius=o.lg_px(45))], [mn.Write(f3)],
                        [mn.FadeIn(f4, scale=1.3)], 0.6])

    return [e_premier, e_droite, e_pente, e_ordonnee]


def droites_pentes(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    b, pentes = d["b"], d["pentes"]
    P = Plan2D(o, d["x"], d["y"], x0 + 90, y0 + 80, x0 + (x1 - x0) * 0.58, y1 - 75)
    a = mn.ValueTracker(float(pentes[0]))

    def tracer():
        s0, s1 = P.segment(a.get_value(), b)
        return mn.Line(P.p(s0, a.get_value() * s0 + b), P.p(s1, a.get_value() * s1 + b), color=OR, stroke_width=11).set_z_index(2)

    pb = P.point(0, b, BLEU, 16)
    nb = o.formule(rf"b={tex(court(b, lg))}", taille=66, couleur=BLEU).move_to(o.px(P.X(-1.7), P.Y(b + 0.8)))
    h = (y1 - y0) / len(pentes)
    cx = (P.x1 + 60 + x1) / 2
    etat = {}

    def marche(m):
        """Un pas vers la droite, puis a vers le haut ou vers le bas."""
        u = P.p(1, b)
        t = o.texte("+ 1", 34, ENCRE).move_to(o.px((P.X(0) + P.X(1)) / 2, P.Y(b) + (32 if m >= 0 else -32)))
        g = mn.VGroup(mn.Line(P.p(0, b), u, color=ENCRE, stroke_width=8), t)
        if m:
            g.add(mn.Arrow(u, P.p(1, b + m), color=ALERTE, stroke_width=9, buff=0, tip_length=o.lg_px(20)),
                  o.texte(("+ " if m > 0 else "− ") + court(abs(m), lg), 38, ALERTE)
                  .move_to(o.px(P.X(1) + 18, (P.Y(b) + P.Y(b + m)) / 2), aligned_edge=mn.LEFT))
        return g.set_z_index(3)

    def carte(k):
        m = pentes[k]
        sens = mots(lg, "la droite monte", "the line goes up") if m > 0 else \
            mots(lg, "la droite descend", "the line goes down") if m < 0 else mots(lg, "droite horizontale", "horizontal line")
        g = mn.VGroup(o.formule(rf"a={tex(court(m, lg))}", taille=84), o.texte(sens, 36, ENCRE)).arrange(mn.DOWN, buff=o.lg_px(18))
        return o.carte(g, marge=24).move_to(o.px(cx, y0 + h * (k + 0.5)))

    def etape(k):
        if k == 0:
            etat["m"] = marche(pentes[0])
            l0 = tracer()

            def suivre():
                o.scene.remove(l0)
                etat["l"] = mn.always_redraw(tracer)
                o.scene.add(etat["l"])
                return [mn.FadeIn(carte(0), scale=1.2)]
            return o.Suite([P.apparaitre(), [mn.GrowFromCenter(pb), mn.FadeIn(nb)], [mn.Create(l0)], [mn.Create(etat["m"])], suivre, 0.5])
        avant, etat["m"] = etat["m"], marche(pentes[k])
        return o.Suite([[mn.FadeOut(avant)], [a.animate(rate_func=mn.smooth).set_value(float(pentes[k]))],
                        [mn.Create(etat["m"])], [mn.FadeIn(carte(k), scale=1.2)], 0.5])

    return [lambda k=k: etape(k) for k in range(len(pentes))]


def croissances_comparees(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    L_, G_, N = d["lineaire"], d["geometrique"], d["n"]
    vl = [L_["u0"] + L_["r"] * k for k in range(N + 1)]
    vg = [G_["u0"] * G_["q"] ** k for k in range(N + 1)]
    ax = {"min": 0, "max": N, "pas": 1}
    P = Plan2D(o, ax, d["y"], x0 + 170, y0 + 95, x0 + (x1 - x0) * 0.58, y1 - 125, d.get("nom_x", ""), d.get("nom_y", ""))
    # tableau des valeurs, rempli au même rythme que les points
    tx0, tx1 = P.x1 + 90, x1 - 40
    larg = [(tx1 - tx0) * f for f in (0.22, 0.39, 0.39)]
    cxs = [tx0 + larg[0] / 2, tx0 + larg[0] + larg[1] / 2, tx1 - larg[2] / 2]
    hl = min(72, (y1 - y0 - 100) / (N + 2.2))
    ty = y0 + 50
    tete = mn.VGroup(mn.Rectangle(width=o.lg_px(tx1 - tx0), height=o.lg_px(hl), stroke_width=0, fill_color=ENCRE, fill_opacity=1)
                     .move_to(o.px((tx0 + tx1) / 2, ty + hl / 2)))
    for t, cx in zip((d.get("indice", "n"), L_["nom"], G_["nom"]), cxs):
        m = o.texte("h" + t, 28, BLANC)                                    # « h » témoin : même ligne de base pour tous
        m.shift(mn.UP * (o.px(0, ty + hl / 2)[1] - m[0].get_center()[1]))
        mot = m[1:]
        tete.add(mot.shift(mn.RIGHT * (o.px(cx, 0)[0] - mot.get_center()[0])))
    cell = lambda t, j, k, c: o.texte(t, 34, c).move_to(o.px(cxs[j], ty + hl * (k + 1.5)))   # noqa: E731
    cn = [cell(str(k), 0, k, ENCRE) for k in range(N + 1)]
    cl = [cell(fmt(vl[k], lg), 1, k, BLEU) for k in range(N + 1)]
    cg = [cell(fmt(vg[k], lg), 2, k, ALERTE) for k in range(N + 1)]
    pl = [P.point(k, vl[k], BLEU, 12) for k in range(N + 1)]
    pg = [P.point(k, vg[k], ALERTE, 12) for k in range(N + 1)]
    dl = mn.Line(P.p(0, vl[0]), P.p(N, vl[N]), color=BLEU, stroke_width=7).set_z_index(1)
    cgeo = mn.VMobject(color=ALERTE, stroke_width=7).set_points_smoothly([P.p(t * N / 60, G_["u0"] * G_["q"] ** (t * N / 60)) for t in range(61)]).set_z_index(1)
    passe = next((k for k in range(N + 1) if vg[k] > vl[k]), None)

    def e_lineaire():
        return o.Suite([P.apparaitre() + [mn.FadeIn(tete)] + [mn.FadeIn(c) for c in cn]] +
                       [[mn.GrowFromCenter(pl[k]), mn.FadeIn(cl[k])] for k in range(N + 1)] + [[mn.Create(dl)], 0.4])

    def e_geometrique():
        return o.Suite([[mn.GrowFromCenter(pg[k]), mn.FadeIn(cg[k])] for k in range(N + 1)] + [[mn.Create(cgeo)], 0.4])

    def e_depasse():
        rang = mn.Rectangle(width=o.lg_px(tx1 - tx0), height=o.lg_px(hl * 0.94), color=ENCRE, stroke_width=5, fill_color=CLAIR[OR],
                            fill_opacity=1).move_to(o.px((tx0 + tx1) / 2, ty + hl * (passe + 1.5))).set_z_index(-1)
        cercle = mn.Circle(radius=o.lg_px(38), color=OR, stroke_width=11).move_to(pg[passe]).set_z_index(5)
        vert = mn.DashedLine(o.px(P.X(passe), P.oy), P.p(passe, vg[passe]), color=GRIS, stroke_width=5)
        return o.Suite([[mn.Create(vert)], [mn.Create(cercle)], [mn.FadeIn(rang)], [mn.Indicate(cg[passe], color=ALERTE, scale_factor=1.3)], 0.8])

    return [e_lineaire, e_geometrique, e_depasse]


def somme_geometrique(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    q, n = d["q"], d["n"]
    t = [q ** k for k in range(n + 2)]
    s = sum(t[:-1])
    gauche, pas = x0 + 300, min(230, (x1 - x0 - 380) / (n + 1.6))
    X = lambda k: gauche + pas * (k + 0.5)                                # noqa: E731
    ys, yq = y0 + 90, y0 + 225
    T = 92
    nom = lambda s_, y, c=ENCRE: o.formule(s_, taille=T, couleur=c).move_to(o.px(gauche - 20, y), aligned_edge=mn.RIGHT)   # noqa: E731
    l1 = [o.formule(tex(court(v, lg)), taille=T, couleur=BLEU).move_to(o.px(X(k), ys)) for k, v in enumerate(t[:-1])]
    l2 = [o.formule(tex(court(v, lg)), taille=T, couleur=ALERTE).move_to(o.px(X(k + 1), yq)) for k, v in enumerate(t[1:])]
    plus = lambda ks, y: mn.VGroup(*[o.formule("+", taille=T * 0.8).move_to(o.px(X(k) + pas / 2, y)) for k in ks])          # noqa: E731
    p1, p2 = plus(range(n), ys), plus(range(1, n + 1), yq)
    n1, n2 = nom("S=", ys), nom(rf"{q}\,S=", yq)
    trait = mn.Line(o.px(x0 + 60, yq + 72), o.px(x1 - 60, yq + 72), color=ENCRE, stroke_width=TRAIT)
    yr = yq + 200                                                          # la fraction reste loin du trait et de la carte
    diff = o.formule(rf"{q}\,S-S={tex(court(t[-1], lg))}-1", taille=T)
    fin = o.formule(rf"\Rightarrow\ S=\dfrac{{{tex(court(t[-1] - 1, lg))}}}{{{q - 1}}}={tex(court(s, lg))}", taille=T)
    mn.VGroup(diff, fin).arrange(mn.RIGHT, buff=o.lg_px(50)).move_to(o.px((x0 + x1) / 2, yr))
    gen = o.carte(o.formule(r"1+q+q^2+\cdots+q^n=\dfrac{q^{\,n+1}-1}{q-1}\qquad (q\neq 1)", taille=80), fond=OR) \
        .move_to(o.px((x0 + x1) / 2, (yr + 120 + y1) / 2))
    barres = mn.VGroup()
    for k in range(1, n + 1):
        for y in (ys, yq):
            barres.add(mn.Line(o.px(X(k) - 50, y + 34), o.px(X(k) + 50, y - 34), color=ENCRE, stroke_width=8).set_z_index(3))

    def e_somme():
        return o.Suite([[mn.FadeIn(n1)], [mn.LaggedStart(*[mn.FadeIn(m, shift=mn.UP * 0.2) for m in l1], lag_ratio=0.4), mn.FadeIn(p1)], 0.5])

    def e_multiplie():
        return o.Suite([[mn.FadeIn(n2)], [mn.LaggedStart(*[mn.TransformFromCopy(a, b) for a, b in zip(l1, l2)], lag_ratio=0.3)],
                        [mn.FadeIn(p2)], 0.5])

    def e_annule():
        return o.Suite([[mn.LaggedStart(*[mn.Create(b) for b in barres], lag_ratio=0.12)],
                        [m.animate.set_color("#B4BBC5") for m in l1[1:] + l2[:-1]], [mn.Create(trait)], [mn.Write(diff)], 0.5])

    def e_resultat():
        return o.Suite([[mn.Write(fin)], 0.5, [mn.FadeIn(gen)], 0.7])

    return [e_somme, e_multiplie, e_annule, e_resultat]


def factorielle(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    ob = d["objets"]
    n = len(ob)
    teinte = dict(zip(ob, (OR, BLEU, ALERTE)))
    ordres = [(a, b, c) for a in ob for b in ob if b != a for c in ob if c not in (a, b)]
    haut, bas = y0 + 95, y1 - 40
    hl = (bas - haut) / len(ordres)
    yf = lambda k: haut + hl * (k + 0.5)                                  # noqa: E731
    w = x1 - x0
    col = [x0 + 70, x0 + w * 0.17, x0 + w * 0.33, x0 + w * 0.49]
    xl = x0 + w * 0.645
    cote = min(84, hl * 0.78)

    def carte(s, x, y):
        r = mn.RoundedRectangle(corner_radius=o.lg_px(10), width=o.lg_px(cote), height=o.lg_px(cote), color=ENCRE, stroke_width=5,
                                fill_color=teinte[s], fill_opacity=1)
        return mn.VGroup(r, o.texte(s, 42, ENCRE if teinte[s] == OR else BLANC)).move_to(o.px(x, y)).set_z_index(2)

    ligne = lambda xa, ya, xb, yb: mn.Line(o.px(xa, ya), o.px(xb, yb), color=ENCRE, stroke_width=5)   # noqa: E731
    racine = mn.Dot(o.px(col[0], (haut + bas) / 2), radius=o.lg_px(14), color=ENCRE)
    niv1 = [(carte(ob[i], col[1], (yf(2 * i) + yf(2 * i + 1)) / 2), ligne(col[0], (haut + bas) / 2, col[1], (yf(2 * i) + yf(2 * i + 1)) / 2))
            for i in range(n)]
    niv2 = [(carte(p[1], col[2], yf(k)), ligne(col[1], (yf(k - k % 2) + yf(k - k % 2 + 1)) / 2, col[2], yf(k))) for k, p in enumerate(ordres)]
    niv3 = [(carte(p[2], col[3], yf(k)), ligne(col[2], yf(k), col[3], yf(k))) for k, p in enumerate(ordres)]
    listes = [o.texte(" ".join(p), 44).move_to(o.px(xl, yf(k))) for k, p in enumerate(ordres)]
    choix = [3, 2, 1]
    tetes = [o.texte(mots(lg, f"{c} choix", f"{c} choice{'s' if c > 1 else ''}"), 34, ALERTE).move_to(o.px(col[i + 1], y0 + 48)) for i, c in enumerate(choix)]
    cx = x0 + w * 0.85
    f1 = o.formule(r"3\times 2\times 1=6", taille=88).move_to(o.px(cx, y0 + (y1 - y0) * 0.30))
    f2 = o.carte(o.formule(r"3\,!=6", taille=110), fond=OR).move_to(o.px(cx, y0 + (y1 - y0) * 0.58))

    def niveau(niv, t):
        return o.Suite([[mn.FadeIn(t)], [mn.LaggedStart(*[mn.Create(l_) for _, l_ in niv], lag_ratio=0.15)],
                        [mn.LaggedStart(*[mn.GrowFromCenter(c) for c, _ in niv], lag_ratio=0.15)], 0.4])

    def e1():
        return o.Suite([[mn.GrowFromCenter(racine)]] + list(niveau(niv1, tetes[0])))

    def e3():
        return o.Suite(list(niveau(niv3, tetes[2])) + [[mn.LaggedStart(*[mn.FadeIn(t, shift=mn.RIGHT * 0.2) for t in listes], lag_ratio=0.2)], 0.4])

    def e4():
        return o.Suite([[mn.Write(f1)], [mn.FadeIn(f2, scale=1.3)], 0.6])

    return [e1, lambda: niveau(niv2, tetes[1]), e3, e4]


def nombre_e(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    ns = d["parts"]
    vals = [(1 + 1 / k) ** k for k in ns]
    R = Repere(o, x0 + 150, y0 + 130, x0 + (x1 - x0) * 0.62, y1 - 120)
    hi = 3.0
    larg = (R.x1 - R.x0) / len(ns)
    X = lambda i: R.x0 + larg * (i + 0.5)                                 # noqa: E731
    Y = lambda v: R.y(v, 0, hi)                                           # noqa: E731
    barres = [mn.Rectangle(width=o.lg_px(larg * 0.6), height=o.lg_px(R.y1 - Y(v)), color=ENCRE, stroke_width=TRAIT, fill_color=BLEU, fill_opacity=1)
              .move_to(o.px(X(i), (R.y1 + Y(v)) / 2)) for i, v in enumerate(vals)]
    etq = [o.texte(court(v, lg, 3), 34, BLANC).move_to(o.px(X(i), Y(v) + 44)) for i, v in enumerate(vals)]
    xl = [o.formule(rf"n={k}", taille=54).move_to(o.px(X(i), R.y1 + 42)) for i, k in enumerate(ns)]
    ye = Y(math.e)
    trait = mn.DashedLine(o.px(R.x0 - 10, ye), o.px(R.x1 + 30, ye), color=ALERTE, stroke_width=9).set_z_index(4)
    ne = o.formule("e", taille=100, couleur=ALERTE).move_to(o.px(R.x1 + 62, ye - 4))
    cx = (R.x1 + 90 + x1) / 2
    w = o.lg_px(x1 - R.x1 - 130)
    H = y1 - y0
    f1 = o.formule(r"\left(1+\dfrac{1}{n}\right)^{n}", taille=110).move_to(o.px(cx, y0 + H * 0.22))
    un = o.formule(rf"\left(1+\dfrac{{1}}{{1}}\right)^{{1}}=2", taille=84)
    de = o.formule(rf"\left(1+\dfrac{{1}}{{2}}\right)^{{2}}={tex(court(1.5, lg))}^2={tex(court(2.25, lg))}", taille=84)
    f3 = o.carte(o.formule(rf"e\approx {tex(court(math.e, lg, 3))}", taille=110), fond=OR).move_to(o.px(cx, y0 + H * 0.78))
    for m in (un, de):
        if m.width > w:
            m.scale_to_fit_width(w)
        m.move_to(o.px(cx, y0 + H * 0.50))

    def barre(i):
        return [mn.GrowFromEdge(barres[i], mn.DOWN), mn.FadeIn(etq[i]), mn.FadeIn(xl[i])]

    def e1():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(R.graduation(0, 3, 1, lg))], [mn.Write(f1)], barre(0) + [mn.Write(un)], 0.4])

    def e2():
        return o.Suite([[mn.FadeOut(un)], barre(1) + [mn.Write(de)], 0.6])

    def e3():
        return o.Suite([barre(i) for i in range(2, len(ns))] + [0.4])

    def e4():
        return o.Suite([[mn.Create(trait)], [mn.FadeIn(ne, scale=1.4)], [mn.FadeIn(f3, scale=1.2)], 0.6])

    return [e1, e2, e3, e4]


def exp_ln(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    haut, bas = y0 + 80, y1 - 55
    u = (bas - haut) / 8                                                  # même unité sur les deux axes : la symétrie se voit
    gx = x0 + 60
    P = Plan2D(o, {"min": -3, "max": 6, "pas": 1}, {"min": -2, "max": 6, "pas": 1}, gx, haut, gx + 9 * u, bas, taille=24)
    N = 80
    xs = [-3 + (math.log(6) + 3) * k / N for k in range(N + 1)]
    ce = mn.VMobject(color=ALERTE, stroke_width=10).set_points_smoothly([P.p(x, math.exp(x)) for x in xs]).set_z_index(2)
    xl = [x for x in xs if x >= -2]
    cl = mn.VMobject(color=BLEU, stroke_width=10).set_points_smoothly([P.p(math.exp(x), x) for x in xl]).set_z_index(2)
    diag = mn.DashedLine(P.p(-2, -2), P.p(6, 6), color=GRIS, stroke_width=6)
    nd = o.formule("y=x", taille=56, couleur=GRIS).move_to(o.px(P.X(5.45), P.Y(4.45)))
    ne = o.formule("y=e^x", taille=74, couleur=ALERTE).move_to(o.px(P.X(1.95), P.Y(5.45)), aligned_edge=mn.LEFT)
    nl = o.formule(r"y=\ln x", taille=74, couleur=BLEU).move_to(o.px(P.X(4.9), P.Y(0.75)))
    pe = [P.point(0, 1, ALERTE), P.point(1, math.e, ALERTE)]
    pl = [P.point(1, 0, BLEU), P.point(math.e, 1, BLEU)]
    liens = [mn.DashedLine(a.get_center(), b.get_center(), color=ENCRE, stroke_width=4) for a, b in zip(pe, pl)]
    cx = (P.x1 + 60 + x1) / 2
    H = y1 - y0
    paire = lambda a, b, y: mn.VGroup(o.formule(a, taille=84, couleur=ALERTE), o.formule(r"\Leftrightarrow", taille=70),   # noqa: E731
                                      o.formule(b, taille=84, couleur=BLEU)).arrange(mn.RIGHT, buff=o.lg_px(26)).move_to(o.px(cx, y))
    f = [paire("e^0=1", r"\ln 1=0", y0 + H * 0.20), paire("e^1=e", r"\ln e=1", y0 + H * 0.40)]
    fin = o.carte(o.formule(r"e^x=a\ \Leftrightarrow\ x=\ln a", taille=88), fond=OR).move_to(o.px(cx, y0 + H * 0.66))
    cond = o.formule(r"(a>0)", taille=66).move_to(o.px(cx, y0 + H * 0.84))

    def e_exp():
        return o.Suite([P.apparaitre(), [mn.Create(ce)], [mn.FadeIn(ne)], [mn.GrowFromCenter(pe[0]), mn.FadeIn(f[0][0])],
                        [mn.GrowFromCenter(pe[1]), mn.FadeIn(f[1][0])], 0.4])

    def e_miroir():
        return o.Suite([[mn.Create(diag), mn.FadeIn(nd)], [mn.TransformFromCopy(ce, cl)], [mn.FadeIn(nl)], 0.4])

    def e_points():
        return o.Suite([[mn.Create(liens[0]), mn.TransformFromCopy(pe[0], pl[0])], [mn.FadeIn(f[0][1:])],
                        [mn.Create(liens[1]), mn.TransformFromCopy(pe[1], pl[1])], [mn.FadeIn(f[1][1:])], 0.4])

    def e_regle():
        return o.Suite([[mn.FadeIn(fin, scale=1.2)], [mn.FadeIn(cond)], 0.7])

    return [e_exp, e_miroir, e_points, e_regle]


def echelle_log(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    u0, q, N = d["u0"], d["q"], d["n"]
    v = [u0 * q ** k for k in range(N + 1)]
    L10 = d["decades"]
    P = Plan2D(o, {"min": 0, "max": N, "pas": 1}, d["y"], x0 + 170, y0 + 95, x0 + (x1 - x0) * 0.60, y1 - 125, d.get("nom_x", ""), d.get("nom_y", ""))
    Ylog = lambda w: P.y1 - math.log10(w) / L10 * (P.y1 - P.y0)           # noqa: E731
    pts = [P.point(k, v[k], ALERTE, 14) for k in range(N + 1)]
    lab = [o.texte(fmt(v[k], lg), 30, ALERTE).move_to(o.px(P.X(k) - 16, P.Y(v[k]) - 34), aligned_edge=mn.RIGHT) for k in range(N + 1)]
    lin = mn.VMobject(color=ALERTE, stroke_width=6).set_points_smoothly([P.p(t * N / 60, u0 * q ** (t * N / 60)) for t in range(61)]).set_z_index(1)
    gl = mn.VGroup()
    glog = mn.VGroup()
    for k in range(L10 + 1):
        y = Ylog(10 ** k)
        glog.add(mn.Line(o.px(P.x0, y), o.px(P.x1, y), color="#DADFE5", stroke_width=3).set_z_index(-2))
        gl.add(mn.Line(o.px(P.ox - 12, y), o.px(P.ox, y), color=ENCRE, stroke_width=4),
               o.texte(fmt(10 ** k, lg), 28).move_to(o.px(P.ox - 22, y), aligned_edge=mn.RIGHT))
    droite = mn.Line(o.px(P.X(0), Ylog(v[0])), o.px(P.X(N), Ylog(v[N])), color=ALERTE, stroke_width=8).set_z_index(1)
    vertic = mn.VGroup(*[mn.Line(o.px(P.X(k), P.y0), o.px(P.X(k), P.y1), color="#DADFE5", stroke_width=2).set_z_index(-2) for k in range(N + 1)])
    cx = (P.x1 + 60 + x1) / 2
    w = o.lg_px(x1 - P.x1 - 120)
    H = y1 - y0
    ok = lambda m, y: (m.scale_to_fit_width(w) if m.width > w else m).move_to(o.px(cx, y))   # noqa: E731
    c = lambda z: tex(court(z, lg, 3))                                    # noqa: E731
    f1 = ok(o.formule(rf"u_n={c(u0)}\times {c(q)}^{{\,n}}", taille=96), y0 + H * 0.16)
    f2 = ok(o.formule(r"\log_{10}(10)=1\qquad \log_{10}(100)=2", taille=70), y0 + H * 0.38)
    f3 = ok(o.formule(rf"\log_{{10}}u_n=n\times\log_{{10}}{c(q)}+\log_{{10}}{c(u0)}", taille=80), y0 + H * 0.58)
    f4 = ok(o.carte(o.formule(rf"a=\log_{{10}}{c(q)}\approx {c(math.log10(q))}", taille=84), fond=OR), y0 + H * 0.79)
    ecrase = mn.Ellipse(width=o.lg_px(P.X(2.6) - P.X(-0.3)), height=o.lg_px(105), color=OR, stroke_width=9) \
        .move_to(o.px(P.X(1.1), P.Y(v[1]) - 12)).set_z_index(5)

    def e_lineaire():
        return o.Suite([P.apparaitre(), [mn.Write(f1)], [mn.LaggedStart(*[mn.GrowFromCenter(p) for p in pts], lag_ratio=0.25)],
                        [mn.Create(lin), mn.FadeIn(mn.VGroup(*lab[3:]))], 0.3])

    def e_ecrase():
        return o.Suite([[mn.Create(ecrase)], [mn.Indicate(ecrase, color=OR, scale_factor=1.12)], 0.8])

    def e_log():
        noms = [lab[k].animate.move_to(o.px(P.X(k) - 14, Ylog(v[k]) - 36), aligned_edge=mn.RIGHT) for k in range(3, N + 1)]
        neufs = [mn.FadeIn(lab[k].move_to(o.px(P.X(k) + 20, Ylog(v[k]) + 26), aligned_edge=mn.LEFT)) for k in range(3)]
        return o.Suite([[mn.FadeOut(ecrase), mn.FadeOut(P.gy), mn.FadeOut(P.grille)], [mn.FadeIn(gl), mn.FadeIn(glog), mn.FadeIn(vertic), mn.Write(f2)],
                        [p.animate.move_to(o.px(P.X(k), Ylog(v[k]))) for k, p in enumerate(pts)] + [mn.Transform(lin, droite)] + noms,
                        neufs, 0.4])

    def e_pente():
        return o.Suite([[mn.Write(f3)], 0.6, [mn.FadeIn(f4, scale=1.2)], 0.6])

    return [e_lineaire, e_ecrase, e_log, e_pente]


ANIMATIONS.update({f.__name__: f for f in (droite_repere, droites_pentes, croissances_comparees, somme_geometrique,
                                           factorielle, nombre_e, exp_ln, echelle_log)})

from temps import TEMPS  # noqa: E402  (évolutions, indices, moyennes mobiles : fichier à part)

ANIMATIONS.update(TEMPS)

from echantillonnage import ECHANTILLONNAGE  # noqa: E402  (distribution d'échantillonnage : fichier à part)

ANIMATIONS.update(ECHANTILLONNAGE)


# ---------------------------------------------------------------- Parcours mathématiques 1 (second degré)
def _nb(v: float, lg: str) -> str:
    """Nombre court en mathtext : signe moins, virgule décimale, milliers séparés."""
    s = f"{v:,.2f}".rstrip("0").rstrip(".")
    return s.replace(",", r"\,").replace(".", "{,}") if lg == "fr" else s.replace(",", "{,}")


class _Trace:
    """Repère avec axes placés en 0 (ou au bord), graduations et courbe d'un trinôme coupée au cadre."""

    def __init__(self, o, d, x0, y0, x1, y1):
        self.o, self.ax, self.ay = o, d["x"], d["y"]
        self.x0, self.y0, self.x1, self.y1 = x0, y0, x1, y1
        self.oy = self.Y(min(max(0, self.ay["min"]), self.ay["max"]))
        self.ox = self.X(min(max(0, self.ax["min"]), self.ax["max"]))

    def X(self, v):
        return self.x0 + (v - self.ax["min"]) / (self.ax["max"] - self.ax["min"]) * (self.x1 - self.x0)

    def Y(self, v):
        return self.y1 - (v - self.ay["min"]) / (self.ay["max"] - self.ay["min"]) * (self.y1 - self.y0)

    def p(self, x, y):
        return self.o.px(self.X(x), self.Y(y))

    def _etiquette(self, v):
        """Nombre d'un axe sur un petit fond de case : il reste lisible quand la courbe passe dessous."""
        mn, o = self.o.mn, self.o
        t = o.formule(_nb(v, o.lg), taille=44)
        fond = mn.Rectangle(width=t.width + o.lg_px(8), height=t.height + o.lg_px(8), stroke_width=0, fill_color=CASE,
                            fill_opacity=1).move_to(t)
        return mn.VGroup(fond, t).set_z_index(4)

    def axes(self, nom_x="", nom_y=""):
        mn, o = self.o.mn, self.o
        g = mn.VGroup()
        fl = dict(color=ENCRE, stroke_width=TRAIT, buff=0, tip_length=o.lg_px(20))
        for k in range(round((self.ax["max"] - self.ax["min"]) / self.ax["pas"]) + 1):
            v = self.ax["min"] + k * self.ax["pas"]
            if abs(v) > 1e-9 or self.oy > self.y1 - 2:
                g.add(mn.Line(o.px(self.X(v), self.oy - 8), o.px(self.X(v), self.oy + 8), color=ENCRE, stroke_width=4))
                g.add(self._etiquette(v).move_to(o.px(self.X(v), self.oy + 36)))
        for k in range(round((self.ay["max"] - self.ay["min"]) / self.ay["pas"]) + 1):
            v = self.ay["min"] + k * self.ay["pas"]
            if abs(v) > 1e-9:
                g.add(mn.Line(o.px(self.ox - 8, self.Y(v)), o.px(self.ox + 8, self.Y(v)), color=ENCRE, stroke_width=4))
                g.add(self._etiquette(v).move_to(o.px(self.ox - 14, self.Y(v)), aligned_edge=mn.RIGHT))
        if nom_x:
            g.add(o.texte(nom_x, 32).move_to(o.px(self.x1 + 40, self.oy - 40), aligned_edge=mn.RIGHT))
        if nom_y:
            g.add(o.texte(nom_y, 32).move_to(o.px(self.ox + 24, self.y0 - 34), aligned_edge=mn.LEFT))
        axes = mn.VGroup(mn.Arrow(o.px(self.x0 - 10, self.oy), o.px(self.x1 + 40, self.oy), **fl),
                         mn.Arrow(o.px(self.ox, self.y1 + 10), o.px(self.ox, self.y0 - 40), **fl))
        return axes, g

    def courbe(self, a, b, c, u=None, v=None, couleur=BLEU, ep=10):
        """Trinôme entre u et v (tout le repère par défaut), sans sortir du cadre en hauteur."""
        mn = self.o.mn
        u, v = self.ax["min"] if u is None else u, self.ax["max"] if v is None else v
        f = lambda x: a * x * x + b * x + c                               # noqa: E731
        eps = 1e-6 * (self.ay["max"] - self.ay["min"])
        xs = [u + (v - u) * k / 400 for k in range(401)]
        pts = [self.p(x, f(x)) for x in xs if self.ay["min"] - eps <= f(x) <= self.ay["max"] + eps]
        return mn.VMobject(color=couleur, stroke_width=ep).set_points_as_corners(pts)

    def point(self, x, y, couleur=ALERTE, r=15):
        o = self.o
        return o.mn.Dot(self.p(x, y), radius=o.lg_px(r), color=couleur, stroke_color=ENCRE, stroke_width=3).set_z_index(5)


def carre_complete(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    p, k = d["p"], d["k"]
    m, somme_ = p // 2, k + (p // 2) ** 2
    r = math.isqrt(somme_)
    cx, cm = 400, 180                                   # côtés dessinés de x et de p/2, en pixels
    gx, gy = x0 + 130, y0 + 130

    def bloc(px, py, w, h, couleur, tex_, taille=64):
        q = mn.Rectangle(width=o.lg_px(w), height=o.lg_px(h), color=ENCRE, stroke_width=TRAIT, fill_color=couleur,
                         fill_opacity=0.75).move_to(o.px(px + w / 2, py + h / 2))
        return mn.VGroup(q, o.formule(tex_, taille=taille).move_to(q))

    def cote(tex_, px, py, couleur=ENCRE):
        return o.formule(tex_, taille=54, couleur=couleur).move_to(o.px(px, py))

    carre = bloc(gx, gy, cx, cx, BLEU, "x^2", 84)
    rect = bloc(gx + cx + 70, gy, 2 * cm, cx, OR, rf"{p}\,x", 84)
    demi1 = bloc(gx + cx + 70, gy, cm, cx, OR, rf"{m}\,x")
    demi2 = bloc(gx + cx + 70 + cm, gy, cm, cx, OR, rf"{m}\,x")
    bas = bloc(gx, gy + cx, cx, cm, OR, rf"{m}\,x")
    coin = mn.DashedVMobject(mn.Rectangle(width=o.lg_px(cm), height=o.lg_px(cm), color=ALERTE, stroke_width=8)
                             .move_to(o.px(gx + cx + cm / 2, gy + cx + cm / 2)), num_dashes=28)
    plein = bloc(gx + cx, gy + cx, cm, cm, ALERTE, str(m * m), 72)
    c1 = mn.VGroup(cote("x", gx + cx / 2, gy - 38), cote("x", gx - 38, gy + cx / 2))
    c2 = cote(str(p), gx + cx + 70 + cm, gy - 38)
    c3 = mn.VGroup(cote(str(m), gx + cx + cm / 2, gy - 38), cote(str(m), gx - 38, gy + cx + cm / 2))
    ex = (gx + cx + 70 + 2 * cm + 70 + x1) / 2
    larg = o.lg_px(x1 - (gx + cx + 70 + 2 * cm + 70) - 50)
    eqs = [o.formule(t, taille=76) for t in (
        rf"x^2+{p}\,x={k}", rf"x^2+{p}\,x+{m * m}={k}+{m * m}", rf"(x+{m})^2={somme_}",
        rf"x+{m}={r}\quad\mathrm{{{mots(lg, 'ou', 'or')}}}\quad x+{m}=-{r}")]
    eqs.append(o.formule(rf"x={r - m}\quad\mathrm{{{mots(lg, 'ou', 'or')}}}\quad x={-r - m}", taille=84))
    k_ = min([1.0] + [larg / e.width for e in eqs])
    for i, e in enumerate(eqs):
        e.scale(k_).move_to(o.px(ex, y0 + (y1 - y0) * (0.13 + 0.185 * i)))
    fin = o.carte(eqs[4], fond=OR)

    def e1():
        return o.Suite([[mn.FadeIn(carre, scale=0.8), mn.FadeIn(c1)], [mn.FadeIn(rect, shift=mn.LEFT * 0.3), mn.FadeIn(c2)],
                        [mn.Write(eqs[0])], 0.6])

    def e2():
        def couper():
            o.scene.remove(rect)
            o.scene.add(demi1, demi2)
            return [mn.FadeOut(c2), demi2.animate.shift(mn.RIGHT * o.lg_px(24))]
        return o.Suite([couper, [demi1.animate.shift(mn.LEFT * o.lg_px(70))],
                        [mn.Transform(demi2[0], bas[0]), mn.Transform(demi2[1], bas[1])], [mn.FadeIn(c3)], 0.5])

    def e3():
        return o.Suite([[mn.Create(coin)], [mn.FadeIn(plein, scale=0.5)], [mn.Write(eqs[1])], 0.5])

    def e4():
        return o.Suite([[mn.Write(eqs[2])], [mn.Write(eqs[3])], [mn.FadeIn(fin, scale=1.2)], 0.5])
    return [e1, e2, e3, e4]


def paraboles_discriminant(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    a, b, cs = d["a"], d["b"], d["c"]
    T = _Trace(o, d, x0 + 110, y0 + 80, x0 + (x1 - x0) * 0.56, y1 - 60)
    axes, grad = T.axes()
    c = mn.ValueTracker(float(cs[0]))
    h = (y1 - y0) / 3
    cxd = (T.x1 + 70 + x1) / 2

    def racines(v):
        dl = b * b - 4 * a * v
        if dl < -1e-9:
            return []
        return sorted({round((-b + e * math.sqrt(max(0, dl))) / (2 * a), 6) for e in (-1, 1)})

    def carte(i):
        v = cs[i]
        dl, r = b * b - 4 * a * v, racines(v)
        bs, vs = (rf"({_nb(b, lg)})^2" if b < 0 else rf"{_nb(b, lg)}^2"), _nb(v, lg)
        coef = _nb(4 * a, lg)
        l1 = o.formule(rf"\Delta={bs}-{coef}\times {vs}={_nb(dl, lg)}", taille=60)
        txt = [mots(lg, "Delta positif : deux solutions", "Positive: two solutions"),
               mots(lg, "Delta nul : une solution", "Zero: one solution"),
               mots(lg, "Delta négatif : aucune solution réelle", "Negative: no real solution")][i]
        g = mn.VGroup(l1, o.texte(txt, 36, (BLEU, ENCRE, ALERTE)[i]))
        if r:
            g.add(o.formule(r"\quad ".join(rf"x_{j + 1}={_nb(q, lg)}" if len(r) > 1 else rf"x={_nb(q, lg)}"
                                           for j, q in enumerate(r)), taille=56))
        g.arrange(mn.DOWN, buff=o.lg_px(16))
        lim = o.lg_px(x1 - T.x1 - 170)
        if g.width > lim:
            g.scale_to_fit_width(lim)
        return o.carte(g, marge=20).move_to(o.px(cxd, y0 + h * (i + 0.5)))

    etat = {}

    def etape(i):
        pts = mn.VGroup(*[T.point(q, 0) for q in racines(cs[i])])
        if i == 0:
            etat["pts"] = pts
            c0 = T.courbe(a, b, cs[0])

            def suivre():
                o.scene.remove(c0)
                o.scene.add(mn.always_redraw(lambda: T.courbe(a, b, c.get_value())))
                return [mn.GrowFromCenter(pts)]
            return o.Suite([[mn.Create(axes), mn.FadeIn(grad)], [mn.Create(c0)], suivre, [mn.FadeIn(carte(0), scale=1.15)], 0.6])
        avant, etat["pts"] = etat["pts"], pts
        glisse = [mn.FadeOut(avant), c.animate(rate_func=mn.smooth).set_value(float(cs[i]))]
        return o.Suite([glisse] + ([[mn.GrowFromCenter(pts)]] if len(pts) else []) + [[mn.FadeIn(carte(i), scale=1.15)], 0.6])
    return [lambda i=i: etape(i) for i in range(3)]


def parabole_signe(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    a, b, c, s = d["a"], d["b"], d["c"], d.get("seuil", 0)
    T = _Trace(o, d, x0 + 170, y0 + 100, x0 + (x1 - x0) * 0.62, y1 - 100)
    axes, grad = T.axes(d.get("nom_x", ""), d.get("nom_y", ""))
    dl = math.sqrt(b * b - 4 * a * (c - s))
    u, v = sorted((-b + e * dl) / (2 * a) for e in (-1, 1))
    dedans = (a > 0) == (d["sens"] == "<=")            # les solutions sont entre les deux racines
    bouts = [(u, v)] if dedans else [(T.ax["min"], u), (v, T.ax["max"])]
    courbe = T.courbe(a, b, c)
    ligne = mn.DashedLine(T.p(T.ax["min"], s), T.p(T.ax["max"], s), color=ENCRE, stroke_width=6)
    pts = mn.VGroup(T.point(u, s), T.point(v, s))
    bons = [T.courbe(a, b, c, *q, couleur=OR, ep=17).set_z_index(2) for q in bouts]
    descentes = [mn.DashedLine(T.p(q, s), o.px(T.X(q), T.oy), color=ALERTE, stroke_width=5) for q in (u, v)] if s else []
    sur_axe = [mn.Line(o.px(T.X(p_), T.oy), o.px(T.X(q), T.oy), color=ALERTE, stroke_width=16).set_z_index(3) for p_, q in bouts]
    op = r"\geq" if d["sens"] == ">=" else r"\leq"
    ou, sep = mots(lg, "ou", "or"), mots(lg, r"\,;\,", r",\,")

    def terme(k, t, premier=False):
        if not k:
            return ""
        n = _nb(abs(k), lg) if abs(k) != 1 or not t else ""
        return ("-" if k < 0 else "" if premier else "+") + n + (r"\," + t if n and t else t)
    tri = terme(a, "x^2", True) + terme(b, "x") + terme(c, "")
    f1 = o.formule(rf"{tri}{op} {_nb(s, lg)}", taille=70)
    f2 = o.formule(rf"x_1={_nb(u, lg)}\qquad x_2={_nb(v, lg)}", taille=66)
    f3 = o.formule(rf"{_nb(u, lg)}\leq x\leq {_nb(v, lg)}" if dedans else
                   rf"x\leq {_nb(u, lg)}\quad\mathrm{{{ou}}}\quad x\geq {_nb(v, lg)}", taille=72)
    f4 = o.formule(rf"S=[{_nb(u, lg)}{sep}{_nb(v, lg)}]" if dedans else
                   (rf"S=]-\infty{sep}{_nb(u, lg)}]\cup[{_nb(v, lg)}{sep}+\infty[" if lg == "fr" else
                    rf"S=(-\infty{sep}{_nb(u, lg)}]\cup[{_nb(v, lg)}{sep}\infty)"), taille=76)
    cxd, lim = (T.x1 + 70 + x1) / 2, o.lg_px(x1 - T.x1 - 150)
    for i, f in enumerate((f1, f2, f3, f4)):
        if f.width > lim:
            f.scale_to_fit_width(lim)
        f.move_to(o.px(cxd, y0 + (y1 - y0) * (0.16 + 0.22 * i)))
    f4 = o.carte(f4, fond=OR)

    def e1():
        return o.Suite([[mn.Create(axes), mn.FadeIn(grad)], [mn.Create(courbe)], [mn.Write(f1)], 0.4])

    def e2():
        return o.Suite(([[mn.Create(ligne)]] if s else []) + [[mn.GrowFromCenter(pts)], [mn.Write(f2)], 0.5])

    def e3():
        return o.Suite([[mn.Create(q) for q in bons]] + ([[mn.Create(q) for q in descentes]] if s else []) +
                       [[mn.Create(q) for q in sur_axe], [mn.Write(f3)], 0.5])

    def e4():
        return o.Suite([[mn.FadeIn(f4, scale=1.25)], 0.8])
    return [e1, e2, e3, e4]


ANIMATIONS.update({f.__name__: f for f in (carre_complete, paraboles_discriminant, parabole_signe)})

from sondages import SONDAGES  # noqa: E402  (erreur standard et marge d'erreur : fichier à part)

ANIMATIONS.update(SONDAGES)

from lois_echantillon import LOIS  # noqa: E402  (lois du khi-deux, de Student et de Fisher : fichier à part)

ANIMATIONS.update(LOIS)

from derivees import DERIVEES  # noqa: E402  (dérivée, Parcours mathématiques 5 : fichier à part)

ANIMATIONS.update(DERIVEES)

from sondage import SONDAGE  # noqa: E402  (plans de sondage : fichier à part)

ANIMATIONS.update(SONDAGE)

from integrales import INTEGRALES  # noqa: E402  (Parcours mathématiques 7 : fichier à part)

ANIMATIONS.update(INTEGRALES)

from analyse import ANALYSE  # noqa: E402  (Taylor, intégrales, changements de variables, jacobien : fichier à part)

ANIMATIONS.update(ANALYSE)

from non_reponse import NON_REPONSE  # noqa: E402  (non-réponse, calage, grappes, poids de réplication : fichier à part)

ANIMATIONS.update(NON_REPONSE)

from adequation import ADEQUATION  # noqa: E402  (tests d'adéquation : fichier à part)

ANIMATIONS.update(ADEQUATION)

from mortalite import MORTALITE  # noqa: E402  (mortalité : fichier à part)

ANIMATIONS.update(MORTALITE)

from assurances import ASSURANCES  # noqa: E402  (assurances vie : fichier à part)

ANIMATIONS.update(ASSURANCES)

from lois_jointes import LOIS_JOINTES  # noqa: E402  (loi jointe, DEC-133 et DEC-134 : fichier à part)

ANIMATIONS.update(LOIS_JOINTES)

# Parcours probabilités, vidéo 1
ANIMATIONS.update({f.__name__: f for f in (evenements, deux_des, frequence)})
