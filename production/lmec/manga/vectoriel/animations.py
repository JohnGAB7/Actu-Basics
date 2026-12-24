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

from rendu_manim import ALERTE, BLANC, BLEU, ENCRE, GRIS, OR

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


ANIMATIONS = {f.__name__: f for f in (axe_tronque, double_echelle, surface, puissances_10, somme, ecarts_moyenne,
                                      fraction_grille, histogramme, quantiles_rangs, quantile_cumule,
                                      dispersion, boite_moustaches, mediane_moyenne)}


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
    titre = o.formule(r"(x_i-\bar{x})(y_i-\bar{y})", taille=84).move_to(o.px(xc, y0 + 70))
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
