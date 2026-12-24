"""Animations vectorielles (côté Manim). Chaque animation reçoit les outils (o) et les données de la fiche, déjà
traduites, et renvoie la liste de ses étapes : chaque étape est une fonction appelée au moment de la jouer, qui
renvoie une liste d'animations simultanées ou une o.Suite de temps successifs. Les nombres affichés sont calculés
ici à partir des données ; le contrôle des données est fait côté moteur (catalogue.py).

Règles de style (DEC-059, DEC-061, DEC-062) : trait d'encre épais, palette de la charte, police BD pour les mots,
mathtext pour les formules ; on n'anime que ce qui sert la compréhension."""
from __future__ import annotations

import math
from decimal import Decimal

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


# ---------------------------------------------------------------- arbre des choix : principe multiplicatif
def arbre_choix(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    niveaux = d["niveaux"]
    tailles = [len(n["options"]) for n in niveaux]
    nf = math.prod(tailles)
    haut, bas = y0 + 80, y1 - 140
    pas_f = (bas - haut) / nf
    tx = min(32, max(20, pas_f * 0.5))
    colw = (x1 - x0 - 120) / len(niveaux)
    rx, ry = x0 + 50, (haut + bas) / 2
    racine = mn.Dot(o.px(rx, ry), radius=o.lg_px(12), color=ENCRE)
    # noeuds : niveau i, chemin (tuple d'indices) -> (x, y, carte)
    noeuds = {(): (rx, ry, racine)}
    par_niveau = []
    for i, n in enumerate(niveaux):
        sous = math.prod(tailles[i + 1:])
        cx = x0 + 120 + colw * (i + 0.55)
        liste = []
        for chemin in [c for c in noeuds if len(c) == i]:
            for j, opt in enumerate(n["options"]):
                ch = chemin + (j,)
                rang = 0
                for q, v in enumerate(ch):
                    rang = rang * tailles[q] + v
                debut = rang * sous
                cy = haut + pas_f * (debut + sous / 2)
                t = o.texte(str(opt), tx, ENCRE)
                carte = o.carte(t, fond=[BLANC, "#DCEBF7", "#FDEBC8"][i % 3], marge=8, bord=4).move_to(o.px(cx, cy))
                px_, py_, parent = noeuds[chemin]
                depart = parent.get_right() if chemin else racine.get_center()
                ligne = mn.Line(depart, carte.get_left(), color=ENCRE, stroke_width=4)
                noeuds[ch] = (cx, cy, carte)
                liste.append((ligne, carte))
        par_niveau.append(liste)
    entetes = []
    for i, n in enumerate(niveaux):
        cx = x0 + 120 + colw * (i + 0.55)
        e = o.texte(f"{n.get('nom', '')}  ×{tailles[i]}".strip(), 30, ALERTE).move_to(o.px(cx, y0 + 34))
        entetes.append(o.dans_zone(e))
    produits = []
    for i in range(len(niveaux)):
        tex = r"\times ".join(str(t) for t in tailles[:i + 1])
        if i:
            tex += "=" + str(math.prod(tailles[:i + 1]))
        f = o.formule(tex, taille=56).move_to(o.px((x0 + x1) / 2, y1 - 70))
        produits.append(f)
    unite = d.get("unite", mots(lg, "chemins", "paths"))
    total = o.carte(o.formule(r"\times ".join(map(str, tailles)) + "=" + str(nf), taille=60), fond=OR)
    lib = o.texte(f"{nf} {unite}", 40, ENCRE)
    bloc = mn.VGroup(total, lib).arrange(mn.RIGHT, buff=o.lg_px(30)).move_to(o.px((x0 + x1) / 2, y1 - 70))
    o.dans_zone(bloc)
    feuilles = [noeuds[c][2] for c in sorted(c for c in noeuds if len(c) == len(niveaux))]
    etat = {"f": None}

    def e_niveau(i):
        def e():
            temps = [[mn.FadeIn(entetes[i])]] if i else [[mn.GrowFromCenter(racine), mn.FadeIn(entetes[i])]]
            temps.append([mn.LaggedStart(*[mn.AnimationGroup(mn.Create(l), mn.FadeIn(c, shift=mn.RIGHT * 0.15))
                                           for l, c in par_niveau[i]], lag_ratio=min(0.35, 4 / len(par_niveau[i])))])
            nouv = produits[i]
            temps.append([mn.ReplacementTransform(etat["f"], nouv) if etat["f"] is not None else mn.Write(nouv)])
            etat["f"] = nouv
            return o.Suite(temps)
        return e

    def e_total():
        return o.Suite([[mn.LaggedStart(*[mn.Indicate(f, color=OR, scale_factor=1.15) for f in feuilles],
                                        lag_ratio=min(0.3, 3 / len(feuilles)))],
                        [mn.ReplacementTransform(etat["f"], bloc)]])

    return [e_niveau(i) for i in range(len(niveaux))] + [e_total]


# ---------------------------------------------------------------- cases remplies : arrangements puis combinaisons
def cases_choix(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    n, k = d["n"], d["k"]
    objets = [str(x) for x in (d.get("objets") or range(1, n + 1))]
    comb = bool(d.get("combinaisons"))
    cx = (x0 + x1) / 2
    r = min(44, (x1 - x0 - 80) / n / 2 - 8)
    pas = 2 * r + 16
    yj = y0 + 60
    jetons = []
    for i, s in enumerate(objets):
        c = mn.Circle(radius=o.lg_px(r), color=ENCRE, stroke_width=5, fill_color=BLANC, fill_opacity=1)
        t = o.texte(s, min(36, r * 0.9) if len(s) <= 2 else min(26, r * 0.6))
        g = mn.VGroup(c, t).move_to(o.px(cx + (i - (n - 1) / 2) * pas, yj))
        jetons.append(g)
    cote = 120
    ys = yj + (150 if comb else 210)
    ecart = cote + 70
    labels = d.get("cases") or [mots(lg, f"{j + 1}{'re' if j == 0 else 'e'}", ["1st", "2nd", "3rd", "4th"][j]) for j in range(k)]
    cases, noms, comptes = [], [], []
    for j in range(k):
        x = cx + (j - (k - 1) / 2) * ecart
        q = mn.RoundedRectangle(corner_radius=o.lg_px(14), width=o.lg_px(cote), height=o.lg_px(cote), color=ENCRE,
                                stroke_width=TRAIT).move_to(o.px(x, ys))
        cases.append(q)
        noms.append(o.texte(str(labels[j]), 28, GRIS).move_to(o.px(x, ys + cote / 2 + 26)))
        comptes.append(o.texte(str(n - j), 46, ALERTE).move_to(o.px(x, ys - cote / 2 - 34)))
    fois = [o.formule(r"\times", taille=50).move_to(o.px(cx + (j + 0.5 - (k - 1) / 2) * ecart, ys)) for j in range(k - 1)]
    choix = [jetons[i] for i in range(k)]
    a = math.prod(range(n - k + 1, n + 1))
    yp = ys + cote / 2 + 100
    produit = o.formule(r"\times ".join(str(n - j) for j in range(k)) + "=" + fmt(a, lg), taille=60) \
        .move_to(o.px(cx, yp))
    lib_a = o.texte(mots(lg, "listes ordonnées", "ordered lists"), 34, GRIS).next_to(produit, mn.RIGHT, buff=o.lg_px(30))
    bloc_a = o.dans_zone(mn.VGroup(produit, lib_a))

    def e_debut():
        return o.Suite([[mn.LaggedStart(*[mn.GrowFromCenter(j) for j in jetons], lag_ratio=0.1)],
                        [mn.LaggedStart(*[mn.Create(q) for q in cases], lag_ratio=0.2), *[mn.FadeIn(t) for t in noms]]])

    copies = []

    def e_remplir():
        temps = []
        for j in range(k):
            cp = choix[j].copy()
            copies.append(cp)
            temps.append([mn.FadeIn(comptes[j], scale=1.3)] + ([mn.FadeIn(fois[j - 1])] if j else []))
            temps.append([cp.animate.move_to(cases[j]), choix[j].animate.set_opacity(0.25)])
        return o.Suite(temps)

    def e_produit():
        return [mn.Write(bloc_a)]

    etapes = [e_debut, e_remplir, e_produit]
    if comb:
        f = math.factorial(k)
        groupe = objets[:k]
        ordres = list(__import__("itertools").permutations(groupe))
        yo = yp + 110
        cartes = mn.VGroup(*[o.carte(o.texte("".join(p) if all(len(x) == 1 for x in groupe) else " ".join(p), 32),
                                     fond="#DCEBF7", marge=10, bord=4) for p in ordres])
        cartes.arrange(mn.RIGHT, buff=o.lg_px(18)).move_to(o.px(cx, yo))
        if cartes.width > o.lg_px(x1 - x0 - 60):
            cartes.scale_to_fit_width(o.lg_px(x1 - x0 - 60))
        accolade = mn.Brace(cartes, mn.DOWN, color=ALERTE)
        ens = r"\{" + ",".join(rf"\mathrm{{{x}}}" for x in groupe) + r"\}"
        lib_o = o.formule(ens + r"\ :\ " + str(k) + "!=" + str(f), taille=46, couleur=ALERTE)
        txt = o.texte(mots(lg, "ordres, un seul groupe", "orders, one single group"), 30, ALERTE)
        leg = mn.VGroup(lib_o, txt).arrange(mn.RIGHT, buff=o.lg_px(20)).next_to(accolade, mn.DOWN, buff=o.lg_px(10))
        c = a // f
        div = o.carte(o.formule(r"\dfrac{" + fmt(a, lg) + "}{" + str(k) + "!}=" + r"\dfrac{" + fmt(a, lg) + "}{" + str(f)
                                + "}=" + str(c), taille=56), fond=OR)
        lib_c = o.texte(mots(lg, f"{c} groupes", f"{c} groups"), 40)
        bloc_c = mn.VGroup(div, lib_c).arrange(mn.RIGHT, buff=o.lg_px(30))
        bloc_c.move_to(o.px(cx, y1 - 70))
        o.dans_zone(bloc_c)

        def e_ordres():
            return o.Suite([[mn.LaggedStart(*[mn.FadeIn(x, shift=mn.DOWN * 0.15) for x in cartes], lag_ratio=0.2)],
                            [mn.GrowFromCenter(accolade), mn.FadeIn(leg)]])

        def e_division():
            return [mn.FadeIn(bloc_c, scale=1.2)]
        etapes += [e_ordres, e_division]
    return etapes


# ---------------------------------------------------------------- formule de l'union (deux disques)
def _nb(v, lg, prefixe):
    if prefixe == "card" or float(v).is_integer() and v > 1:
        return fmt(v, lg, 0)
    t = f"{v:.4f}".rstrip("0").rstrip(".")
    return t.replace(".", "{,}") if lg == "fr" else t


def venn(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    a, b, c = d["A"], d["B"], d["inter"]
    pre = d.get("prefixe", "P")
    u = a + b - c
    cx, cy = (x0 + x1) / 2, y0 + (y1 - y0) * 0.38
    r = min(190, (y1 - y0) * 0.3)
    dx = r * 0.62
    cadre = mn.RoundedRectangle(corner_radius=o.lg_px(20), width=o.lg_px(2 * dx + 2 * r + 160),
                                height=o.lg_px(2 * r + 150), color=ENCRE, stroke_width=TRAIT).move_to(o.px(cx, cy - 25))
    omega = o.formule(r"\Omega", taille=50).move_to(cadre.get_corner(mn.UL) + mn.RIGHT * o.lg_px(40) + mn.DOWN * o.lg_px(36))
    ca = mn.Circle(radius=o.lg_px(r), color=BLEU, stroke_width=TRAIT, fill_color="#DCEBF7", fill_opacity=1).move_to(o.px(cx - dx, cy))
    cb = mn.Circle(radius=o.lg_px(r), color=OR, stroke_width=TRAIT, fill_color="#FDEBC8", fill_opacity=1).move_to(o.px(cx + dx, cy))
    na = d.get("nom_A", "A")
    nb_ = d.get("nom_B", "B")
    la = o.texte(na, 32, BLEU).move_to(o.px(cx - dx - r * 0.45, cy - r - 45))
    lb = o.texte(nb_, 32, "#B07A10").move_to(o.px(cx + dx + r * 0.45, cy - r - 45))
    va = o.formule(_nb(a - c, lg, pre), taille=48).move_to(o.px(cx - dx - r * 0.5, cy))
    vb = o.formule(_nb(b - c, lg, pre), taille=48).move_to(o.px(cx + dx + r * 0.5, cy))
    vc = o.formule(_nb(c, lg, pre), taille=48, couleur=ENCRE).move_to(o.px(cx, cy)).set_z_index(5)
    lentille = mn.Intersection(ca, cb).set_stroke(ALERTE, width=TRAIT).set_fill("#F7C9A8", opacity=1)
    deux = o.texte(mots(lg, "comptée deux fois !", "counted twice!"), 32, ALERTE).move_to(o.px(cx, cy + r + 20))
    P = "P" if pre == "P" else r"\mathrm{card}"
    ya = y1 - 210
    ta = o.formule(f"{P}(A)={_nb(a, lg, pre)}", taille=50, couleur=BLEU)
    tb = o.formule(f"{P}(B)={_nb(b, lg, pre)}", taille=50, couleur="#B07A10")
    tc = o.formule(rf"{P}(A\cap B)={_nb(c, lg, pre)}", taille=50, couleur=ALERTE)
    ligne1 = mn.VGroup(ta, tb, tc).arrange(mn.RIGHT, buff=o.lg_px(50)).move_to(o.px(cx, ya))
    o.dans_zone(ligne1)
    formule = o.carte(o.formule(rf"{P}(A\cup B)={_nb(a, lg, pre)}+{_nb(b, lg, pre)}-{_nb(c, lg, pre)}={_nb(u, lg, pre)}",
                                taille=58), fond=OR).move_to(o.px(cx, y1 - 80))
    o.dans_zone(formule)
    reunion = mn.Union(ca, cb).set_stroke(ALERTE, width=TRAIT + 4).set_fill(opacity=0)

    def e_a():
        return o.Suite([[mn.Create(cadre), mn.Write(omega)], [mn.DrawBorderThenFill(ca), mn.FadeIn(la)],
                        [mn.FadeIn(ta, shift=mn.UP * 0.2)]])

    def e_b():
        return o.Suite([[mn.DrawBorderThenFill(cb), mn.FadeIn(lb)], [mn.FadeIn(tb, shift=mn.UP * 0.2)]])

    def e_inter():
        return o.Suite([[mn.FadeIn(lentille)], [mn.Write(vc), mn.FadeIn(deux, scale=1.2)], [mn.FadeIn(tc, shift=mn.UP * 0.2)],
                        [mn.Write(va), mn.Write(vb)]])

    def e_union():
        return o.Suite([[mn.FadeOut(deux), mn.Create(reunion)], [mn.FadeIn(formule, scale=1.2)]])

    return [e_a, e_b, e_inter, e_union]


# ---------------------------------------------------------------- paradoxe des anniversaires
def proba_anniversaire(n: int, jours: int = 365) -> float:
    q = 1.0
    for i in range(n):
        q *= (jours - i) / jours
    return 1 - q


def anniversaires(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    nmax = d["n_max"]
    R = Repere(o, x0 + 120, y0 + 60, x1 - 80, y1 - 110)
    X = lambda n: R.x0 + (n - 0) / nmax * (R.x1 - R.x0)
    Y = lambda p: R.y(p, 0, 1)
    axes = R.axes()
    grad = R.graduation(0, 1, 0.25, lg, dec=2)
    pas = 10 if nmax <= 60 else 20
    gx = mn.VGroup()
    for n in range(0, nmax + 1, pas):
        gx.add(mn.Line(o.px(X(n), R.y1), o.px(X(n), R.y1 + 14), color=ENCRE, stroke_width=4))
        gx.add(o.texte(str(n), 30).move_to(o.px(X(n), R.y1 + 40)))
    tn = o.texte(mots(lg, "nombre de personnes n", "number of people n"), 30, GRIS).move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 82))
    o.dans_zone(tn)
    demi = mn.DashedLine(o.px(R.x0, Y(0.5)), o.px(R.x1, Y(0.5)), color=OR, stroke_width=5)
    pts = [o.px(X(n), Y(proba_anniversaire(n))) for n in range(1, nmax + 1)]
    courbe = mn.VMobject(color=ALERTE, stroke_width=TRAIT).set_points_smoothly(pts)
    marques = []
    for n in d["marques"]:
        p = proba_anniversaire(n)
        pt = mn.Dot(o.px(X(n), Y(p)), radius=o.lg_px(12), color=ENCRE)
        v = mn.DashedLine(o.px(X(n), R.y1), o.px(X(n), Y(p)), color=ENCRE, stroke_width=4)
        h = mn.DashedLine(o.px(R.x0, Y(p)), o.px(X(n), Y(p)), color=ENCRE, stroke_width=4)
        txt = f"{p:.3f}".replace(".", "{,}") if lg == "fr" else f"{p:.3f}"
        carte = o.carte(o.formule(rf"n={n}\ :\ P\approx {txt}", taille=46), fond=BLANC, marge=14, bord=4)
        carte.next_to(pt, mn.DR if X(n) < (R.x0 + R.x1) / 2 else mn.DL, buff=o.lg_px(16))
        o.dans_zone(carte)
        marques.append((pt, v, h, carte))

    def e_axes():
        return o.Suite([[mn.Create(axes)], [mn.FadeIn(grad), mn.FadeIn(gx), mn.FadeIn(tn)], [mn.Create(demi)]])

    def e_courbe():
        return [mn.Create(courbe)]

    def e_marque(k):
        pt, v, h, carte = marques[k]
        return lambda: o.Suite([[mn.Create(v), mn.Create(h)], [mn.GrowFromCenter(pt), mn.FadeIn(carte, scale=1.2)]])

    return [e_axes, e_courbe] + [e_marque(k) for k in range(len(marques))]


# ---------------------------------------------------------------- tableau croisé : restreindre l'univers
def tableau_croise(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    e = d["effectifs"]
    li, co = d["lignes"], d["colonnes"]
    i0, j0 = d["condition"], d["cible"]
    tl = [sum(r) for r in e]
    tc = [e[0][j] + e[1][j] for j in range(2)]
    N = sum(tl)
    cw, ch = min(250, (x1 - x0 - 80) / 4), 86
    gx = (x0 + x1) / 2 - 2 * cw
    gy = y0 + 40
    cases, textes = {}, {}
    tot = mots(lg, "Total", "Total")
    contenu = [[""] + [str(c) for c in co] + [tot]]
    for i in range(2):
        contenu.append([str(li[i])] + [fmt(e[i][j], lg) for j in range(2)] + [fmt(tl[i], lg)])
    contenu.append([tot] + [fmt(tc[j], lg) for j in range(2)] + [fmt(N, lg)])
    for r in range(4):
        for c in range(4):
            fond = "#EEF1F5" if (r == 0 or c == 0) else BLANC
            q = mn.Rectangle(width=o.lg_px(cw), height=o.lg_px(ch), color=ENCRE, stroke_width=4, fill_color=fond,
                             fill_opacity=1).move_to(o.px(gx + cw * (c + 0.5), gy + ch * (r + 0.5)))
            t = o.texte(contenu[r][c], 34 if (r and c) else 28, ENCRE)
            if t.width > q.width * 0.92:
                t.scale_to_fit_width(q.width * 0.92)
            t.move_to(q).set_z_index(3)
            cases[(r, c)], textes[(r, c)] = q, t
    tableau = mn.VGroup(*[mn.VGroup(cases[k], textes[k]) for k in sorted(cases)])
    rl = 1 + i0
    autres = [k for k in cases if k[0] not in (0, rl)]
    cadre = mn.SurroundingRectangle(mn.VGroup(*[cases[(rl, c)] for c in range(4)]), color=ALERTE, stroke_width=TRAIT + 2, buff=0.02)
    yb = gy + 4 * ch + 70
    univers = o.texte(mots(lg, f"Nouvel univers : {li[i0]} ({fmt(tl[i0], lg)})", f"New sample space: {li[i0]} ({fmt(tl[i0], lg)})"),
                      36, ALERTE).move_to(o.px((x0 + x1) / 2, yb))
    o.dans_zone(univers)
    a = e[i0][j0]
    cond = o.carte(o.formule(rf"P(\text{{{co[j0]}}}\ |\ \text{{{li[i0]}}})=\dfrac{{{a}}}{{{tl[i0]}}}=" + _nb(a / tl[i0], lg, "P"),
                             taille=54), fond=OR).move_to(o.px((x0 + x1) / 2, yb + 120))
    o.dans_zone(cond)
    pg = tc[j0] / N
    ref_ = o.formule(rf"P(\text{{{co[j0]}}})=\dfrac{{{tc[j0]}}}{{{N}}}=" + _nb(pg, lg, "P"), taille=50).move_to(o.px((x0 + x1) / 2, yb + 250))
    egal = abs(pg - a / tl[i0]) < 1e-9
    verdict = o.texte(mots(lg, "égales : indépendants", "equal: independent") if egal else
                      mots(lg, "différentes : dépendants", "different: dependent"), 38, BLEU if egal else ALERTE)
    bloc_ref = mn.VGroup(ref_, verdict).arrange(mn.RIGHT, buff=o.lg_px(40)).move_to(o.px((x0 + x1) / 2, yb + 250))
    o.dans_zone(bloc_ref)
    cible = cases[(rl, 1 + j0)]

    def e_tableau():
        return o.Suite([[mn.LaggedStart(*[mn.FadeIn(g) for g in tableau], lag_ratio=0.04)]])

    def e_restreindre():
        return o.Suite([[*[cases[k].animate.set_fill(GRIS, opacity=0.35) for k in autres],
                         *[textes[k].animate.set_opacity(0.3) for k in autres]],
                        [mn.Create(cadre)], [mn.FadeIn(univers, shift=mn.UP * 0.2)]])

    def e_cond():
        return o.Suite([[cible.animate.set_fill(OR, opacity=1)], [mn.Indicate(textes[(rl, 3)], color=ALERTE)],
                        [mn.FadeIn(cond, scale=1.2)]])

    def e_comparer():
        col = [cases[(r, 1 + j0)] for r in (1, 2, 3)]
        return o.Suite([[*[textes[k].animate.set_opacity(1) for k in autres],
                         *[cases[k].animate.set_fill("#EEF1F5" if k[1] == 0 else BLANC, opacity=1) for k in autres]],
                        [mn.Create(mn.SurroundingRectangle(mn.VGroup(*col), color=BLEU, stroke_width=TRAIT, buff=0.02))],
                        [mn.FadeIn(bloc_ref, shift=mn.UP * 0.2)]])

    return [e_tableau, e_restreindre, e_cond] + ([e_comparer] if d.get("comparer") else [])


# ---------------------------------------------------------------- arbre pondéré : probabilités totales et Bayes
def arbre_proba(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    groupes, ps, ev = d["groupes"], d["sachant"], str(d["evenement"])
    n = len(groupes)
    haut, bas = y0 + 40, y1 - 200
    pas = (bas - haut) / (2 * n)
    rx, ry = x0 + 60, (haut + bas) / 2
    gx, fx, px_ = x0 + 330, x0 + 640, x0 + 740
    racine = mn.Dot(o.px(rx, ry), radius=o.lg_px(12), color=ENCRE)

    def etiquette(v):
        t = o.formule(_nb(v, lg, "P"), taille=30)
        return o.carte(t, fond=BLANC, marge=4, bord=0)

    def symbole(i):
        g = groupes[i]
        return str(g["symbole"]) if g.get("symbole") else rf"\text{{{g['nom']}}}"

    niv1, niv2, produits, feuilles_ev = [], [], [], []
    for i, g in enumerate(groupes):
        cy = haut + pas * (2 * i + 1)
        carte = o.carte(o.texte(str(g["nom"]), 30, ENCRE), fond="#DCEBF7", marge=8, bord=4).move_to(o.px(gx, cy))
        ligne = mn.Line(racine.get_center(), carte.get_left(), color=ENCRE, stroke_width=4)
        niv1.append((ligne, carte, etiquette(g["p"]).move_to(ligne.get_center())))
        for k, (tex, v) in enumerate(((ev, ps[i]), (rf"\overline{{{ev}}}", 1 - ps[i]))):
            fy = haut + pas * (2 * i + k + 0.5)
            f = o.carte(o.formule(tex, taille=38), fond=BLANC, marge=6, bord=4).move_to(o.px(fx, fy))
            l2 = mn.Line(carte.get_right(), f.get_left(), color=ENCRE, stroke_width=4)
            niv2.append((l2, f, etiquette(v).move_to(l2.get_center())))
            if k == 0:
                feuilles_ev.append(f)
                prod = o.formule(_nb(g["p"], lg, "P") + r"\times " + _nb(ps[i], lg, "P") + "=" +
                                 _nb(g["p"] * ps[i], lg, "P"), taille=42)
                prod.move_to(o.px(px_, fy), aligned_edge=mn.LEFT)
                if prod.get_right()[0] > o.px(x1 - 20, fy)[0]:
                    prod.scale_to_fit_width(o.px(x1 - 20, fy)[0] - o.px(px_, fy)[0]).move_to(o.px(px_, fy), aligned_edge=mn.LEFT)
                produits.append(prod)
    termes = [g["p"] * v for g, v in zip(groupes, ps)]
    total = sum(termes)
    t_tex = rf"P({ev})=" + "+".join(_nb(t, lg, "P") for t in termes) + "=" + _nb(total, lg, "P")
    carte_tot = o.carte(o.formule(t_tex, taille=46), fond=OR, marge=16)
    c = d.get("cible")
    demi = (x1 - x0) / 2 - 40
    if c is None:
        carte_tot.move_to(o.px((x0 + x1) / 2, y1 - 95))
        if carte_tot.width > o.lg_px(x1 - x0 - 40):
            carte_tot.scale_to_fit_width(o.lg_px(x1 - x0 - 40))
    else:
        if carte_tot.width > o.lg_px(demi):
            carte_tot.scale_to_fit_width(o.lg_px(demi))
        carte_tot.move_to(o.px(x0 + 20, y1 - 95), aligned_edge=mn.LEFT)
        q = termes[c] / total
        exact = abs(round(q, 3) - q) < 1e-9
        b_tex = (rf"P({symbole(c)}\,|\,{ev})=\dfrac{{{_nb(termes[c], lg, 'P')}}}{{{_nb(total, lg, 'P')}}}"
                 + ("=" if exact else r"\approx ") + _nb(round(q, 3), lg, "P"))
        carte_bay = o.carte(o.formule(b_tex, taille=46), fond="#DCEBF7", marge=16)
        if carte_bay.width > o.lg_px(demi):
            carte_bay.scale_to_fit_width(o.lg_px(demi))
        carte_bay.move_to(o.px(x1 - 20, y1 - 95), aligned_edge=mn.RIGHT)
    o.dans_zone(carte_tot)

    def e_groupes():
        return o.Suite([[mn.GrowFromCenter(racine)],
                        [mn.LaggedStart(*[mn.AnimationGroup(mn.Create(l), mn.FadeIn(k, shift=mn.RIGHT * 0.15))
                                          for l, k, _ in niv1], lag_ratio=0.3)],
                        [mn.LaggedStart(*[mn.FadeIn(e, scale=1.3) for _, _, e in niv1], lag_ratio=0.2)]])

    def e_sachant():
        return o.Suite([[mn.LaggedStart(*[mn.AnimationGroup(mn.Create(l), mn.FadeIn(k, shift=mn.RIGHT * 0.15))
                                          for l, k, _ in niv2], lag_ratio=0.15)],
                        [mn.LaggedStart(*[mn.FadeIn(e, scale=1.3) for _, _, e in niv2], lag_ratio=0.1)]])

    def e_produits():
        return o.Suite([[*[f[0].animate.set_fill(OR, opacity=1) for f in feuilles_ev]],
                        [mn.LaggedStart(*[mn.Write(p_) for p_ in produits], lag_ratio=0.35)]])

    def e_total():
        return o.Suite([[mn.LaggedStart(*[mn.Indicate(p_, color=ALERTE, scale_factor=1.12) for p_ in produits],
                                        lag_ratio=0.3)],
                        [mn.FadeIn(carte_tot, scale=1.15)]])

    etapes = [e_groupes, e_sachant, e_produits, e_total]
    if c is not None:
        def e_bayes():
            cadre = mn.SurroundingRectangle(mn.VGroup(feuilles_ev[c], produits[c]), color=BLEU, stroke_width=TRAIT,
                                            buff=0.08)
            return o.Suite([[mn.Create(cadre)], [mn.FadeIn(carte_bay, scale=1.15)]])
        etapes.append(e_bayes)
    return etapes


# ---------------------------------------------------------------- loi discrète : bâtons, espérance, équilibre
def _proba_tex(v, lg):
    if isinstance(v, str) and "/" in v:
        a, b = v.split("/", 1)
        return rf"\dfrac{{{a.strip()}}}{{{b.strip()}}}"
    return _nb(float(v), lg, "P")


def _proba_val(v):
    if isinstance(v, str) and "/" in v:
        a, b = v.split("/", 1)
        return int(a) / int(b)
    return float(v)


def loi_discrete(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    xs, ps = list(d["valeurs"]), list(d["probas"])
    q = [_proba_val(v) for v in ps]
    n = len(xs)
    nom = str(d.get("nom", "X"))
    # tableau
    cw, ch = min(150, (x1 - x0 - 230) / n), 84
    tx = (x0 + x1) / 2 - (cw * n + 190) / 2
    cases = mn.VGroup()
    for r, (entete, cellules) in enumerate(((o.formule(rf"x", taille=40), [o.formule(_nb(v, lg, "x"), taille=40) for v in xs]),
                                            (o.formule(rf"P({nom}=x)", taille=34), [o.formule(_proba_tex(v, lg), taille=40) for v in ps]))):
        yy = y0 + 30 + ch * (r + 0.5)
        h = mn.Rectangle(width=o.lg_px(190), height=o.lg_px(ch), color=ENCRE, stroke_width=4, fill_color="#EEF1F5",
                         fill_opacity=1).move_to(o.px(tx + 95, yy))
        entete.move_to(h).set_z_index(3)
        if entete.width > h.width * 0.9:
            entete.scale_to_fit_width(h.width * 0.9)
        cases.add(mn.VGroup(h, entete))
        for j, c in enumerate(cellules):
            b = mn.Rectangle(width=o.lg_px(cw), height=o.lg_px(ch), color=ENCRE, stroke_width=4, fill_color=BLANC,
                             fill_opacity=1).move_to(o.px(tx + 190 + cw * (j + 0.5), yy))
            if c.height > b.height * 0.85:
                c.scale_to_fit_height(b.height * 0.85)
            if c.width > b.width * 0.9:
                c.scale_to_fit_width(b.width * 0.9)
            c.move_to(b).set_z_index(3)
            cases.add(mn.VGroup(b, c))
    # diagramme en bâtons
    gx0, gx1 = x0 + 150, x1 - 80
    gy0, gy1 = y0 + 30 + 2 * ch + 110, y1 - 235
    lo, hi = xs[0], xs[-1]
    marge = (hi - lo) * 0.12 if hi > lo else 1

    def X(v):
        return gx0 + (v - lo + marge) / (hi - lo + 2 * marge) * (gx1 - gx0)
    pmax = max(q)
    haut = pas_joli(pmax, 4) * math.ceil(pmax / pas_joli(pmax, 4))

    def Y(v):
        return gy1 - v / haut * (gy1 - gy0)
    axes = mn.VGroup(mn.Line(o.px(gx0, gy1), o.px(gx1 + 20, gy1), color=ENCRE, stroke_width=TRAIT),
                     mn.Line(o.px(gx0, gy1), o.px(gx0, gy0 - 20), color=ENCRE, stroke_width=TRAIT))
    batons, etiq = mn.VGroup(), mn.VGroup()
    for v, pv, pt in zip(xs, q, ps):
        batons.add(mn.Line(o.px(X(v), gy1), o.px(X(v), Y(pv)), color=BLEU, stroke_width=14))
        t = o.formule(_nb(v, lg, "x"), taille=32).move_to(o.px(X(v), gy1 + 62))
        lab = o.formule(_proba_tex(pt, lg), taille=30).next_to(o.px(X(v), Y(pv)), mn.UP, buff=o.lg_px(8))
        etiq.add(t, lab)
    # espérance
    e = sum(v * pv for v, pv in zip(xs, q))
    termes = r"+".join(rf"{_nb(v, lg, 'x')}\times {_proba_tex(pt, lg)}" for v, pt in zip(xs, ps))
    e_txt = _nb(round(e, 3), lg, "x")
    exact = abs(round(e, 3) - e) < 1e-9
    carte = o.carte(o.formule(rf"E({nom})=" + termes + ("=" if exact else r"\approx ") + e_txt, taille=42), fond=OR, marge=14)
    if carte.width > o.lg_px(x1 - x0 - 40):
        carte.scale_to_fit_width(o.lg_px(x1 - x0 - 40))
    carte.move_to(o.px((x0 + x1) / 2, y1 - 70))
    o.dans_zone(carte)
    # équilibre
    xe = X(e)
    pivot = mn.Triangle(color=ALERTE, fill_color=ALERTE, fill_opacity=1).scale(o.lg_px(22))
    pivot.move_to(o.px(xe, gy1), aligned_edge=mn.UP).shift(mn.DOWN * o.lg_px(4))
    lib = o.formule(rf"E({nom})", taille=34, couleur=ALERTE).move_to(o.px(xe, gy0 - 40))
    repere = mn.DashedLine(o.px(xe, gy1), o.px(xe, gy0 - 10), color=ALERTE, stroke_width=4)

    def e_tableau():
        return o.Suite([[mn.LaggedStart(*[mn.FadeIn(c) for c in cases], lag_ratio=0.06)]])

    def e_batons():
        return o.Suite([[mn.Create(axes)], [mn.LaggedStart(*[mn.Create(b) for b in batons], lag_ratio=0.25)],
                        [mn.FadeIn(etiq)]])

    def e_esperance():
        return o.Suite([[mn.LaggedStart(*[mn.Indicate(b, color=OR) for b in batons], lag_ratio=0.2)],
                        [mn.FadeIn(carte, scale=1.1)]])

    def e_equilibre():
        return o.Suite([[mn.FadeIn(pivot, shift=mn.UP * 0.2), mn.FadeIn(lib)], [mn.Create(repere)]])

    return [e_tableau, e_batons, e_esperance, e_equilibre]


# ---------------------------------------------------------------- schéma de Bernoulli en arbre : loi binomiale
def binomiale_arbre(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    n, k, pt = d["n"], d["k"], d["p"]
    pv = _proba_val(pt)
    if isinstance(pt, str) and "/" in pt:
        a, b = (int(t) for t in pt.split("/", 1))
        p_tex, q_tex = rf"\dfrac{{{a}}}{{{b}}}", rf"\dfrac{{{b - a}}}{{{b}}}"
        pp_tex, qp_tex = rf"\left(\dfrac{{{a}}}{{{b}}}\right)", rf"\left(\dfrac{{{b - a}}}{{{b}}}\right)"
    else:
        p_tex, q_tex = _nb(pv, lg, "P"), _nb(round(1 - pv, 6), lg, "P")
        pp_tex, qp_tex = p_tex, q_tex
    nf = 2 ** n
    haut, bas = y0 + 30, y1 - 250
    pas = (bas - haut) / nf
    colw = (x1 - x0 - 520) / n
    rx, ry = x0 + 40, (haut + bas) / 2
    racine = mn.Dot(o.px(rx, ry), radius=o.lg_px(10), color=ENCRE)
    noeuds = {"": (rx, ry, racine)}
    lignes, cartes = [], []
    tx = min(30, max(18, pas * 0.55))
    for i in range(n):
        cx = x0 + 60 + colw * (i + 1)
        for chemin in [c for c in noeuds if len(c) == i]:
            for lettre in "SE":
                ch = chemin + lettre
                rang = int(ch.replace("S", "0").replace("E", "1"), 2)
                sous = 2 ** (n - i - 1)
                cy = haut + pas * (rang * sous + sous / 2)
                t = o.texte(lettre if lg == "fr" else lettre.replace("E", "F"), tx, ENCRE)
                c = o.carte(t, fond="#DCEBF7" if lettre == "S" else BLANC, marge=5, bord=3).move_to(o.px(cx, cy))
                _, _, parent = noeuds[chemin]
                depart = parent.get_right() if chemin else racine.get_center()
                lignes.append(mn.Line(depart, c.get_left(), color=ENCRE, stroke_width=3))
                cartes.append(c)
                noeuds[ch] = (cx, cy, c)
    feuilles = sorted(c for c in noeuds if len(c) == n)
    bons = [f for f in feuilles if f.count("S") == k]
    xf = x0 + 60 + colw * n + 50
    etiquettes, cadres = {}, []
    for f in feuilles:
        _, cy, _ = noeuds[f]
        t = o.texte(f if lg == "fr" else f.replace("E", "F"), tx, ENCRE if f in bons else GRIS).move_to(o.px(xf, cy), aligned_edge=mn.LEFT)
        etiquettes[f] = t
    for f in bons:
        cadres.append(mn.SurroundingRectangle(etiquettes[f], color=ALERTE, stroke_width=4, buff=0.05))
    comb = math.comb(n, k)
    compte = o.texte(mots(lg, f"{comb} chemin{'s' if comb > 1 else ''} à {k} succès",
                          f"{comb} path{'s' if comb > 1 else ''} with {k} success{'es' if k != 1 else ''}"), 34, ALERTE)
    compte.move_to(o.px((x0 + x1) / 2, y1 - 185))
    o.dans_zone(compte)
    def puiss(base, e):
        return base if e == 1 else base + f"^{{{e}}}"
    facteurs = ([puiss(pp_tex, k)] if k else []) + ([puiss(qp_tex, n - k)] if n - k else [])
    nom_c = bons[0] if lg == "fr" else bons[0].replace("E", "F")
    un_chemin = o.formule(rf"P(\mathrm{{{nom_c}}})=" + r"\times ".join(facteurs), taille=40)
    un_chemin.move_to(o.px((x0 + x1) / 2, y1 - 185))
    o.dans_zone(un_chemin)
    val = comb * pv ** k * (1 - pv) ** (n - k)
    if isinstance(pt, str) and "/" in pt:
        from fractions import Fraction
        fr_ = Fraction(comb) * Fraction(a, b) ** k * Fraction(b - a, b) ** (n - k)
        val_tex = rf"\dfrac{{{fr_.numerator}}}{{{fr_.denominator}}}\approx " + _nb(round(val, 3), lg, "P")
    else:
        val_tex = _nb(round(val, 4), lg, "P")
    formule = o.carte(o.formule(rf"P(X={k})=\binom{{{n}}}{{{k}}}\," + puiss(pp_tex, k) + r"\," + puiss(qp_tex, n - k)
                                + "=" + val_tex, taille=44), fond=OR, marge=14)
    if formule.width > o.lg_px(x1 - x0 - 40):
        formule.scale_to_fit_width(o.lg_px(x1 - x0 - 40))
    formule.move_to(o.px((x0 + x1) / 2, y1 - 62))
    o.dans_zone(formule)
    rappel = mn.VGroup(o.formule(rf"P(S)={p_tex}", taille=38), o.formule(rf"P({mots(lg, 'E', 'F')})={q_tex}", taille=38))
    rappel.arrange(mn.DOWN, buff=o.lg_px(30)).move_to(o.px(x1 - 110, (haut + bas) / 2))
    o.dans_zone(rappel)

    def e_arbre():
        return o.Suite([[mn.GrowFromCenter(racine), mn.FadeIn(rappel)],
                        [mn.LaggedStart(*[mn.AnimationGroup(mn.Create(l), mn.FadeIn(c)) for l, c in zip(lignes, cartes)],
                                        lag_ratio=min(0.2, 6 / len(lignes)))],
                        [mn.LaggedStart(*[mn.FadeIn(etiquettes[f]) for f in feuilles], lag_ratio=0.08)]])

    def e_chemins():
        return o.Suite([[mn.LaggedStart(*[mn.Create(c) for c in cadres], lag_ratio=0.3)], [mn.FadeIn(compte, shift=mn.UP * 0.2)]])

    def e_un():
        return o.Suite([[mn.ReplacementTransform(compte, un_chemin)]])

    def e_formule():
        return o.Suite([[mn.Indicate(un_chemin, color=ALERTE, scale_factor=1.05)], [mn.FadeIn(formule, scale=1.1)]])

    return [e_arbre, e_chemins, e_un, e_formule]



# ---------------------------------------------------------------- lois de comptage : géométrique, Poisson, binomiale
def _loi_pk(d, k):
    loi = d["loi"]
    if loi == "poisson":
        lam = float(d["lambda"])
        return math.exp(-lam) * lam ** k / math.factorial(k)
    p = _proba_val(d["p"])
    if loi == "geometrique":
        return (1 - p) ** (k - 1) * p
    return math.comb(d["n"], k) * p ** k * (1 - p) ** (d["n"] - k)


def _loi_nom(d, lg):
    if d["loi"] == "poisson":
        return rf"\mathcal{{P}}({_nb(float(d['lambda']), lg, 'x')})"
    p = str(d["p"]) if isinstance(d["p"], str) else _nb(float(d["p"]), lg, "P")
    if d["loi"] == "geometrique":
        return rf"\mathcal{{G}}({p})"
    sep = r"\,;\," if lg == "fr" else ","
    return rf"\mathcal{{B}}({d['n']}{sep}{p})"


def _loi_esperance(d, lg):
    if d["loi"] == "poisson":
        v = float(d["lambda"])
        return v, rf"E(X)=\lambda={_nb(v, lg, 'x')}"
    p = _proba_val(d["p"])
    if d["loi"] == "geometrique":
        v = 1 / p
        egal = "=" if abs(round(v, 3) - v) < 1e-9 else r"\approx "
        return v, rf"E(X)=\dfrac{{1}}{{p}}{egal}{_nb(round(v, 3), lg, 'x')}"
    v = d["n"] * p
    return v, rf"E(X)=np={_nb(round(v, 4), lg, 'x')}"


def loi_comptage(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    debut = 1 if d["loi"] == "geometrique" else 0
    ks = list(range(debut, d["jusqu_a"] + 1))
    q = [_loi_pk(d, k) for k in ks]
    comp = d.get("comparer")
    qc = [_loi_pk(comp, k) for k in ks] if comp else []
    ev_type, m = next(iter(d["evenement"].items()))
    dedans = [(k <= m) if ev_type == "max" else (k >= m) if ev_type == "min" else (k == m) for k in ks]

    def arr(v):
        return _nb(round(v, 3), lg, "P")
    # repère
    gx0, gx1 = x0 + 120, x1 - 90
    gy0, gy1 = y0 + 150, y1 - 290
    pas = (gx1 - gx0) / (len(ks) + 0.6)

    def X(k):
        return gx0 + pas * (k - debut + 0.8)
    pmax = max(q + qc)
    haut = pas_joli(pmax, 4) * math.ceil(pmax / pas_joli(pmax, 4) + 0.15)

    def Y(v):
        return gy1 - v / haut * (gy1 - gy0)
    axes = mn.VGroup(mn.Line(o.px(gx0, gy1), o.px(gx1 + 30, gy1), color=ENCRE, stroke_width=TRAIT),
                     mn.Line(o.px(gx0, gy1), o.px(gx0, gy0 - 40), color=ENCRE, stroke_width=TRAIT))
    titre = o.formule(rf"X\sim {_loi_nom(d, lg)}", taille=44).move_to(o.px((x0 + x1) / 2, y0 + 32))
    dec = -pas * 0.16 if comp else 0
    larg = 16 if comp else 22
    batons, etiq, abs_ = mn.VGroup(), mn.VGroup(), mn.VGroup()
    for k, v in zip(ks, q):
        batons.add(mn.Line(o.px(X(k) + dec, gy1), o.px(X(k) + dec, Y(v)), color=BLEU, stroke_width=larg))
        abs_.add(o.formule(str(k), taille=32).move_to(o.px(X(k), gy1 + 40)))
        if not comp:
            lab = o.formule(arr(v), taille=24 if len(ks) > 8 else 28).next_to(o.px(X(k), Y(v)), mn.UP, buff=o.lg_px(8))
            fond = mn.BackgroundRectangle(lab, color=BLANC, fill_opacity=1, buff=o.lg_px(4))
            etiq.add(mn.VGroup(fond, lab).set_z_index(4))
    suite = None
    if d["loi"] != "binomiale":
        suite = o.formule(r"\ldots", taille=40).move_to(o.px(X(ks[-1]) + pas * 0.6, gy1 - 25))
        abs_.add(suite)
    nom_x = o.formule("k", taille=34).move_to(o.px(gx1 + 50, gy1 + 40))
    # événement
    sel = [i for i, x in enumerate(dedans) if x]
    if ev_type == "max":
        nom_ev = rf"P(X\leq {m})"
    elif ev_type == "min":
        nom_ev = rf"P(X\geq {m})"
    else:
        nom_ev = rf"P(X={m})"
    if ev_type == "min" and m > debut:
        bas = [i for i, x in enumerate(dedans) if not x]
        tot = 1 - sum(q[i] for i in bas)
        txt = nom_ev + r"=1-\left(" + "+".join(arr(q[i]) for i in bas) + r"\right)\approx " + arr(tot)
        surl = [batons[i] for i in bas]
    elif ev_type == "min":
        tot, txt, surl = 1.0, nom_ev + "=1", [batons[i] for i in sel]
    else:
        tot = sum(q[i] for i in sel)
        txt = nom_ev + "=" + "+".join(arr(q[i]) for i in sel) + (r"\approx " + arr(tot) if len(sel) > 1 else "")
        surl = [batons[i] for i in sel]
    carte_ev = o.carte(o.formule(txt, taille=40), fond=OR, marge=14)
    if carte_ev.width > o.lg_px(x1 - x0 - 40):
        carte_ev.scale_to_fit_width(o.lg_px(x1 - x0 - 40))
    carte_ev.move_to(o.px((x0 + x1) / 2, y1 - 172))
    o.dans_zone(carte_ev)
    couleur_surl = ALERTE if ev_type == "min" and m > debut else OR
    # espérance
    e, e_tex = _loi_esperance(d, lg)
    carte_e = o.carte(o.formule(e_tex, taille=40), fond=BLANC, marge=14)
    carte_e.move_to(o.px((x0 + x1) / 2, y1 - 50))
    o.dans_zone(carte_e)
    xe = gx0 + pas * (e - debut + 0.8)
    repere = mn.DashedLine(o.px(xe, gy1), o.px(xe, gy0 - 30), color=ALERTE, stroke_width=5)
    lib = o.formule("E(X)", taille=32, couleur=ALERTE).move_to(o.px(xe, gy0 - 58))

    def e_batons():
        t = [[mn.Write(titre), mn.Create(axes)], [mn.FadeIn(abs_), mn.FadeIn(nom_x)],
             [mn.LaggedStart(*[mn.Create(b) for b in batons], lag_ratio=0.2)]]
        if len(etiq):
            t.append([mn.LaggedStart(*[mn.FadeIn(x) for x in etiq], lag_ratio=0.1)])
        return o.Suite(t)

    def e_evenement():
        return o.Suite([[*(b.animate.set_color(couleur_surl) for b in surl)], [mn.FadeIn(carte_ev, scale=1.1)]])

    def e_esperance():
        return o.Suite([[mn.Create(repere), mn.FadeIn(lib)], [mn.FadeIn(carte_e, scale=1.1)]])
    etapes = [e_batons, e_evenement, e_esperance]
    if comp:
        bc = mn.VGroup(*[mn.Line(o.px(X(k) - dec, gy1), o.px(X(k) - dec, Y(v)), color="#E66000", stroke_width=larg)
                         for k, v in zip(ks, qc)])
        leg = mn.VGroup(
            mn.VGroup(mn.Line(mn.ORIGIN, mn.RIGHT * o.lg_px(50), color=BLEU, stroke_width=16),
                      o.formule(_loi_nom(d, lg), taille=34)).arrange(mn.RIGHT, buff=o.lg_px(14)),
            mn.VGroup(mn.Line(mn.ORIGIN, mn.RIGHT * o.lg_px(50), color="#E66000", stroke_width=16),
                      o.formule(_loi_nom(comp, lg), taille=34)).arrange(mn.RIGHT, buff=o.lg_px(14)),
        ).arrange(mn.DOWN, aligned_edge=mn.LEFT, buff=o.lg_px(14))
        leg = o.carte(leg, marge=14).move_to(o.px(gx1 - 230, gy0 + 40))
        o.dans_zone(leg)

        def e_comparer():
            return o.Suite([[mn.FadeOut(carte_ev), mn.FadeOut(carte_e), mn.FadeOut(repere), mn.FadeOut(lib),
                             *(b.animate.set_color(BLEU) for b in surl)],
                            [mn.LaggedStart(*[mn.Create(b) for b in bc], lag_ratio=0.2), mn.FadeIn(leg)]])
        etapes.append(e_comparer)
    return etapes

# ---------------------------------------------------------------- densité : probabilité = aire sous la courbe
def _phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def _densite(d):
    """(f, F, support, espérance) de la loi continue décrite par d."""
    loi = d["loi"]
    if loi == "exponentielle":
        lam = float(d["lambda"])
        return (lambda x: lam * math.exp(-lam * x) if x >= 0 else 0.0,
                lambda x: 1 - math.exp(-lam * x) if x > 0 else 0.0, (0.0, math.inf), 1 / lam)
    if loi == "uniforme":
        a, b = float(d["a"]), float(d["b"])
        return (lambda x: 1 / (b - a) if a <= x <= b else 0.0,
                lambda x: min(max((x - a) / (b - a), 0.0), 1.0), (a, b), (a + b) / 2)
    if loi == "normale":
        mu, sg = float(d["mu"]), float(d["sigma"])
        return (lambda x: math.exp(-(x - mu) ** 2 / (2 * sg * sg)) / (sg * math.sqrt(2 * math.pi)),
                lambda x: 1.0 if x == math.inf else 0.0 if x == -math.inf else _phi((x - mu) / sg),
                (-math.inf, math.inf), mu)
    if loi == "lognormale":
        mu, sg = float(d["mu"]), float(d["sigma"])
        return (lambda x: math.exp(-(math.log(x) - mu) ** 2 / (2 * sg * sg)) / (x * sg * math.sqrt(2 * math.pi))
                if x > 0 else 0.0,
                lambda x: 1.0 if x == math.inf else _phi((math.log(x) - mu) / sg) if x > 0 else 0.0,
                (0.0, math.inf), math.exp(mu + sg * sg / 2))
    if loi == "pareto":
        al, th = float(d["alpha"]), float(d["theta"])
        return (lambda x: al * th ** al / (x + th) ** (al + 1) if x >= 0 else 0.0,
                lambda x: 1.0 if x == math.inf else 1 - (th / (x + th)) ** al if x > 0 else 0.0,
                (0.0, math.inf), th / (al - 1) if al > 1 else math.inf)
    k, m = d["k"], float(d["m"])
    return (lambda x: (k + 1) * x ** k / m ** (k + 1) if 0 <= x <= m else 0.0,
            lambda x: min(max(x / m, 0.0), 1.0) ** (k + 1), (0.0, m), (k + 1) / (k + 2) * m)


def _densite_tex(d, lg):
    from fractions import Fraction
    loi = d["loi"]
    sep = r"\,;\," if lg == "fr" else ","
    if loi == "exponentielle":
        lam = _nb(float(d["lambda"]), lg, "x")
        return rf"f(x)={lam}\,e^{{-{lam}x}}"
    if loi == "uniforme":
        return rf"f(x)=\dfrac{{1}}{{{_nb(float(d['b']) - float(d['a']), lg, 'x')}}}"
    if loi == "normale":
        return rf"X\sim\mathcal{{N}}({_nb(float(d['mu']), lg, 'x')}{sep}{_nb(float(d['sigma']), lg, 'x')}^2)"
    if loi == "lognormale":
        return rf"\ln X\sim\mathcal{{N}}({_nb(float(d['mu']), lg, 'x')}{sep}{_nb(float(d['sigma']), lg, 'x')}^2)"
    if loi == "pareto":
        al, th = _nb(float(d["alpha"]), lg, "x"), _nbm(float(d["theta"]), lg, "card")
        al1 = _nb(float(d["alpha"]) + 1, lg, "x")
        return rf"f(x)=\dfrac{{{al}\times {th}^{{{al}}}}}{{(x+{th})^{{{al1}}}}}"
    k, m = d["k"], d["m"]
    c = Fraction(k + 1) / Fraction(m).limit_denominator(1000) ** (k + 1)
    xk = "" if k == 0 else "x" if k == 1 else f"x^{{{k}}}"
    if c.denominator == 1:
        return rf"f(x)={'' if c == 1 and xk else c.numerator}{xk}"
    num = (xk or "1") if c.numerator == 1 else f"{c.numerator}{xk}"
    return rf"f(x)=\dfrac{{{num}}}{{{c.denominator}}}"


def _nbm(v, lg, prefixe="x"):
    """Nombre pour mathtext, avec un séparateur de milliers qui ne disparaît pas."""
    t = _nb(v, lg, prefixe)
    return t.replace(" ", r"\,") if lg == "fr" else t.replace(",", "{,}")


def densite_aire(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    f, F, (lo, hi), esp = _densite(d)
    u, v = d["intervalle"]
    v = math.inf if v == "inf" else float(v)
    u = -math.inf if u == "-inf" else float(u)
    loi = d["loi"]
    if loi == "normale":
        mu, sg = float(d["mu"]), float(d["sigma"])
        xmin, xmax = mu - 4 * sg, float(d.get("x_max", mu + 4 * sg))
    elif math.isinf(hi):
        bout = u if math.isinf(v) else v
        if loi == "lognormale":
            defaut = max(math.exp(float(d["mu"]) + 2 * float(d["sigma"])), bout * 1.3)
        elif loi == "pareto":
            defaut = max(float(d["theta"]) * 4, bout * 1.3)
        else:
            defaut = max(4 * esp, bout * 1.3)
        xmax = float(d.get("x_max", defaut))
        xmin = 0.0
    else:
        xmax = float(d.get("x_max", hi + (hi - lo) * 0.15))
        xmin = 0.0 if lo >= 0 else lo - (hi - lo) * 0.15
    if loi == "uniforme":
        xmin = min(0.0, lo - (hi - lo) * 0.25)
    a_vis, b_vis = max(lo, xmin), min(hi, xmax)
    echant = [a_vis + (b_vis - a_vis) * i / 200 for i in range(201)]
    fmax = max(f(x) for x in echant if x > 0 or loi not in ("lognormale",))
    ymax = pas_joli(fmax * 1.2, 4) * math.ceil(fmax * 1.2 / pas_joli(fmax * 1.2, 4))
    R = Repere(o, x0 + 130, y0 + 70, x1 - 90, y1 - 250)
    X = lambda x: R.x0 + (x - xmin) / (xmax - xmin) * (R.x1 - R.x0)
    Y = lambda y: R.y(y, 0, ymax)
    axes = R.axes()
    pas_y = pas_joli(ymax, 4)
    dec_y = max(0, -math.floor(math.log10(pas_y))) if pas_y < 1 else 0
    if pas_y < 1 and round(pas_y * 10 ** dec_y) % 1:
        dec_y += 1
    grad_y = R.graduation(0, ymax, pas_y, lg, dec=dec_y + (1 if pas_y in (0.25, 0.025) else 0), taille=28)
    pas_x = pas_joli(xmax - xmin, 6)
    grad_x = mn.VGroup()
    t = math.ceil(xmin / pas_x) * pas_x
    while t <= xmax + 1e-9:
        grad_x.add(mn.Line(o.px(X(t), R.y1), o.px(X(t), R.y1 + 14), color=ENCRE, stroke_width=4))
        grad_x.add(o.formule(_nbm(round(t, 6), lg), taille=30).move_to(o.px(X(t), R.y1 + 42)))
        t += pas_x
    nom_x = o.formule("x", taille=34).move_to(o.px(R.x1 + 55, R.y1 + 42))
    # courbe (par morceaux pour les sauts de l'uniforme)
    n = 160
    def pts(a, b):
        return [o.px(X(a + (b - a) * i / n), Y(f(a + (b - a) * i / n))) for i in range(n + 1)]
    fin = b_vis
    morceaux = [pts(a_vis if loi != "lognormale" else max(a_vis, 1e-9), fin)]
    courbe = mn.VGroup(*[mn.VMobject(color=ALERTE, stroke_width=TRAIT).set_points_as_corners(p) for p in morceaux])
    if xmin < lo:
        courbe.add(mn.Line(o.px(X(xmin), Y(0)), o.px(X(lo), Y(0)), color=ALERTE, stroke_width=TRAIT))
    if d["loi"] == "uniforme" or (d["loi"] == "puissance" and f(hi) > 0):
        courbe.add(mn.DashedLine(o.px(X(hi), Y(f(hi))), o.px(X(hi), Y(0)), color=ALERTE, stroke_width=4))
        if hi < xmax:
            courbe.add(mn.Line(o.px(X(hi), Y(0)), o.px(X(xmax), Y(0)), color=ALERTE, stroke_width=TRAIT))
    if d["loi"] == "uniforme":
        courbe.add(mn.DashedLine(o.px(X(lo), Y(0)), o.px(X(lo), Y(f(lo))), color=ALERTE, stroke_width=4))
    etiq_f = o.carte(o.formule(_densite_tex(d, lg), taille=42), fond=BLANC, marge=12, bord=4)
    etiq_f.move_to(o.px(R.x1 - 170, R.y0 + 30))
    o.dans_zone(etiq_f)

    def aire(a, b, couleur, opa):
        p = pts(a, b)
        return mn.Polygon(o.px(X(a), Y(0)), *p, o.px(X(b), Y(0)), color=couleur, stroke_width=0,
                          fill_color=couleur, fill_opacity=opa)
    tot = aire(a_vis, fin, "#CFE2F3", 1)
    carte_tot = o.carte(o.formule(r"\int f(x)\,dx=1" if lg == "en" else r"\int f(x)\,dx=1", taille=40),
                        fond=BLANC, marge=12, bord=4)
    carte_tot.move_to(o.px(X((a_vis + fin) / 2) + 40, Y(fmax * 0.35)))
    o.dans_zone(carte_tot)
    vv, uu = min(v, xmax), max(u, xmin)
    zone = aire(uu if loi != "lognormale" else max(uu, 1e-9), vv, OR, 0.85)
    val = F(v) - F(u)
    us = "" if math.isinf(u) else _nbm(float(u), lg)
    if math.isinf(u):
        vs = _nbm(float(v), lg)
        txt = rf"P(X\leq {vs})=\int_{{-\infty}}^{{{vs}}}f(x)\,dx"
    elif math.isinf(v):
        txt = rf"P(X\geq {us})=\int_{{{us}}}^{{+\infty}}f(x)\,dx"
    else:
        vs = _nbm(float(v), lg)
        txt = rf"P({us}\leq X\leq {vs})=\int_{{{us}}}^{{{vs}}}f(x)\,dx"
    exact = abs(round(val, 3) - val) < 1e-9
    txt += ("=" if exact else r"\approx ") + _nb(round(val, 3), lg, "P")
    carte_p = o.carte(o.formule(txt, taille=42), fond=OR, marge=14)
    if carte_p.width > o.lg_px(x1 - x0 - 40):
        carte_p.scale_to_fit_width(o.lg_px(x1 - x0 - 40))
    carte_p.move_to(o.px((x0 + x1) / 2, y1 - 150))
    o.dans_zone(carte_p)
    bornes = mn.VGroup()
    if not math.isinf(u):
        bornes.add(mn.DashedLine(o.px(X(u), R.y1), o.px(X(u), Y(f(u))), color=ENCRE, stroke_width=4))
    if not math.isinf(v) and v <= xmax:
        bornes.add(mn.DashedLine(o.px(X(v), R.y1), o.px(X(v), Y(f(v))), color=ENCRE, stroke_width=4))
    # espérance
    nd = 3 if esp < 100 else 0
    e_txt = _nbm(round(esp, nd), lg)
    e_eg = "=" if abs(round(esp, nd) - esp) < 1e-9 else r"\approx "
    carte_e = o.carte(o.formule(rf"E(X)=\int x\,f(x)\,dx{e_eg}{e_txt}", taille=40), fond=BLANC, marge=12)
    carte_e.move_to(o.px((x0 + x1) / 2, y1 - 55))
    o.dans_zone(carte_e)
    pivot = mn.DashedLine(o.px(X(esp), R.y1), o.px(X(esp), Y(f(esp)) - 50), color=ALERTE, stroke_width=5)
    lib = o.formule("E(X)", taille=32, couleur=ALERTE).move_to(o.px(X(esp), Y(f(esp)) - 78))
    lib.set_z_index(4)

    def e_courbe():
        return o.Suite([[mn.Create(axes)], [mn.FadeIn(grad_y), mn.FadeIn(grad_x), mn.FadeIn(nom_x)],
                        [mn.Create(courbe), mn.FadeIn(etiq_f)]])

    def e_total():
        return o.Suite([[mn.FadeIn(tot)], [mn.FadeIn(carte_tot, scale=1.1)]])

    def e_intervalle():
        return o.Suite([[mn.FadeOut(carte_tot), mn.Create(bornes)], [mn.FadeIn(zone)], [mn.FadeIn(carte_p, scale=1.1)]])

    def e_esperance():
        return o.Suite([[mn.Create(pivot), mn.FadeIn(lib)], [mn.FadeIn(carte_e, scale=1.1)]])
    return [e_courbe, e_total, e_intervalle] + ([e_esperance] if d.get("esperance", True) else [])



# ---------------------------------------------------------------- loi jointe d'un couple discret, covariance, somme
def loi_jointe(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    xs, ys, p = d["x"], d["y"], d["p"]
    nx, ny = len(xs), len(ys)
    px = [sum(r) for r in p]
    py = [sum(p[i][j] for i in range(nx)) for j in range(ny)]
    ex = sum(x * q for x, q in zip(xs, px))
    ey = sum(y * q for y, q in zip(ys, py))
    exy = sum(xs[i] * ys[j] * p[i][j] for i in range(nx) for j in range(ny))
    cov = exy - ex * ey
    r4 = lambda v: round(v + 0.0, 4)
    N = lambda v: _nb(r4(v), lg, "x") if abs(v) >= 1e-12 else "0"
    cw = min(220, (x1 - x0 - 60) / (ny + 2))
    ch = 78
    gx = (x0 + x1) / 2 - cw * (ny + 2) / 2
    gy = y0 + 30
    contenu = {(0, 0): r"X\ \backslash\ Y"}
    for j, y in enumerate(ys):
        contenu[(0, 1 + j)] = _nb(y, lg, "x")
    for i, x in enumerate(xs):
        contenu[(1 + i, 0)] = _nb(x, lg, "x")
        for j in range(ny):
            contenu[(1 + i, 1 + j)] = N(p[i][j])
        contenu[(1 + i, ny + 1)] = N(px[i])
    for j in range(ny):
        contenu[(nx + 1, 1 + j)] = N(py[j])
    contenu[(nx + 1, ny + 1)] = "1"
    contenu[(0, ny + 1)] = "P(X=x)"
    contenu[(nx + 1, 0)] = "P(Y=y)"
    cases, textes = {}, {}
    for (r, c), tex in contenu.items():
        fond = "#EEF1F5" if (r == 0 or c == 0) else "#DCEBF7" if (r == nx + 1 or c == ny + 1) else BLANC
        q = mn.Rectangle(width=o.lg_px(cw), height=o.lg_px(ch), color=ENCRE, stroke_width=4, fill_color=fond,
                         fill_opacity=1).move_to(o.px(gx + cw * (c + 0.5), gy + ch * (r + 0.5)))
        t = o.formule(tex, taille=42 if (r and c) else 38)
        if t.width > q.width * 0.9:
            t.scale_to_fit_width(q.width * 0.9)
        t.move_to(q).set_z_index(3)
        cases[(r, c)], textes[(r, c)] = q, t
    coeur = [k for k in cases if k[0] <= nx and k[1] <= ny]
    marges = [k for k in cases if k not in coeur]
    tableau = mn.VGroup(*[mn.VGroup(cases[k], textes[k]) for k in sorted(coeur)])
    entete_d = mn.VGroup(cases[(0, ny + 1)], textes[(0, ny + 1)])
    lab_b = mn.VGroup(cases[(nx + 1, 0)], textes[(nx + 1, 0)])
    # cartes de l'étape 3
    yb = gy + ch * (nx + 2) + 40
    tex_e = (rf"E(X)={N(ex)}\qquad E(Y)={N(ey)}\qquad E(XY)=\sum xy\,p_{{xy}}={N(exy)}")
    carte_e = o.carte(o.formule(tex_e, taille=40), fond=BLANC, marge=12, bord=4)
    carte_e.move_to(o.px((x0 + x1) / 2, yb + 40))
    if carte_e.width > o.lg_px(x1 - x0 - 40):
        carte_e.scale_to_fit_width(o.lg_px(x1 - x0 - 40))
    tex_c = rf"\mathrm{{Cov}}(X,Y)=E(XY)-E(X)E(Y)={N(exy)}-{N(ex)}\times {N(ey)}={N(cov)}"
    carte_c = o.carte(o.formule(tex_c, taille=42), fond=OR, marge=14)
    carte_c.move_to(o.px((x0 + x1) / 2, yb + 140))
    if carte_c.width > o.lg_px(x1 - x0 - 40):
        carte_c.scale_to_fit_width(o.lg_px(x1 - x0 - 40))
    indep = all(abs(p[i][j] - px[i] * py[j]) < 1e-9 for i in range(nx) for j in range(ny))
    if indep:
        verdict = mots(lg, "p(x, y) = P(X = x) P(Y = y) partout : indépendantes",
                       "p(x, y) = P(X = x) P(Y = y) everywhere: independent")
    elif abs(cov) < 1e-12:
        verdict = mots(lg, "Covariance nulle, mais pas indépendantes !", "Zero covariance, but not independent!")
    else:
        verdict = mots(lg, "Covariance non nulle : X et Y sont dépendantes", "Non-zero covariance: X and Y are dependent")
    t_verdict = o.texte(verdict, 32, BLEU if indep else ALERTE).move_to(o.px((x0 + x1) / 2, yb + 225))
    o.dans_zone(t_verdict)
    # étape 4 : loi de S = X + Y
    sommes = sorted({r4(x + y) for x in xs for y in ys})
    couleurs = ["#FDEBC8", "#E3F2D9", "#F8DCDC", "#EADCF5", "#FFF4B8", "#D9F0F0", "#FBDDC2"]
    ps_ = {s: sum(p[i][j] for i in range(nx) for j in range(ny) if r4(xs[i] + ys[j]) == s) for s in sommes}
    lw = min(150, (x1 - x0 - 200) / len(sommes))
    sx = (x0 + x1) / 2 - lw * len(sommes) / 2 + 60
    ligne_s, ligne_p = [], []
    titre_s = o.formule("s", taille=36).move_to(o.px(sx - 70, yb + 60))
    titre_p = o.formule("P(S=s)", taille=32).move_to(o.px(sx - 100, yb + 140))
    for k, s_ in enumerate(sommes):
        c = couleurs[k % len(couleurs)]
        qs = mn.Rectangle(width=o.lg_px(lw), height=o.lg_px(70), color=ENCRE, stroke_width=4, fill_color=c,
                          fill_opacity=1).move_to(o.px(sx + lw * (k + 0.5), yb + 60))
        qp = mn.Rectangle(width=o.lg_px(lw), height=o.lg_px(70), color=ENCRE, stroke_width=4, fill_color=BLANC,
                          fill_opacity=1).move_to(o.px(sx + lw * (k + 0.5), yb + 130))
        ts = o.formule(_nb(s_, lg, "x"), taille=34).move_to(qs).set_z_index(3)
        tp = o.formule(N(ps_[s_]), taille=34)
        if tp.width > qp.width * 0.9:
            tp.scale_to_fit_width(qp.width * 0.9)
        tp.move_to(qp).set_z_index(3)
        ligne_s.append(mn.VGroup(qs, ts))
        ligne_p.append(mn.VGroup(qp, tp))
    titre_p.next_to(ligne_p[0], mn.LEFT, buff=o.lg_px(14))
    titre_s.next_to(ligne_s[0], mn.LEFT, buff=o.lg_px(14))
    es = ex + ey
    carte_s = o.carte(o.formule(rf"E(S)=E(X)+E(Y)={N(es)}", taille=40), fond=OR, marge=12)
    carte_s.move_to(o.px((x0 + x1) / 2, yb + 235))
    o.dans_zone(carte_s)

    def e_tableau():
        return o.Suite([[mn.LaggedStart(*[mn.FadeIn(g) for g in tableau], lag_ratio=0.04)]])

    def e_marges():
        anims = []
        for i in range(nx):
            ligne = mn.VGroup(*[cases[(1 + i, 1 + j)] for j in range(ny)])
            anims.append([mn.Indicate(ligne, color=BLEU, scale_factor=1.03),
                          mn.FadeIn(mn.VGroup(cases[(1 + i, ny + 1)], textes[(1 + i, ny + 1)]), shift=mn.LEFT * 0.2)])
        for j in range(ny):
            col = mn.VGroup(*[cases[(1 + i, 1 + j)] for i in range(nx)])
            anims.append([mn.Indicate(col, color=BLEU, scale_factor=1.03),
                          mn.FadeIn(mn.VGroup(cases[(nx + 1, 1 + j)], textes[(nx + 1, 1 + j)]), shift=mn.UP * 0.2)])
        return o.Suite([[mn.FadeIn(entete_d), mn.FadeIn(lab_b)]] + anims +
                       [[mn.FadeIn(mn.VGroup(cases[(nx + 1, ny + 1)], textes[(nx + 1, ny + 1)]))]])

    def e_cov():
        return o.Suite([[mn.FadeIn(carte_e, shift=mn.UP * 0.2)], [mn.FadeIn(carte_c, scale=1.15)],
                        [mn.FadeIn(t_verdict)]])

    def e_somme():
        etapes = [[mn.FadeOut(carte_e), mn.FadeOut(carte_c), mn.FadeOut(t_verdict)],
                  [mn.FadeIn(titre_s), mn.FadeIn(titre_p)]]
        for k, s_ in enumerate(sommes):
            c = couleurs[k % len(couleurs)]
            cel = [cases[(1 + i, 1 + j)] for i in range(nx) for j in range(ny) if r4(xs[i] + ys[j]) == s_]
            etapes.append([*[q.animate.set_fill(c, opacity=1) for q in cel], mn.FadeIn(ligne_s[k]),
                           mn.FadeIn(ligne_p[k], shift=mn.UP * 0.15)])
        etapes.append([mn.FadeIn(carte_s, scale=1.15)])
        return o.Suite(etapes)

    return [e_tableau, e_marges, e_cov] + ([e_somme] if d.get("somme") else [])


# ---------------------------------------------------------------- théorème central limite : loi de la somme de n copies
def somme_iid(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    if d["loi"] == "de":
        vals, probs = list(range(1, 7)), [1 / 6] * 6
    else:
        vals, probs = list(d["loi"]["valeurs"]), [float(q) for q in d["loi"]["probas"]]
    mu = sum(v * q for v, q in zip(vals, probs))
    var = sum(v * v * q for v, q in zip(vals, probs)) - mu * mu
    base = dict(zip(vals, probs))
    h = 0
    for v in vals:
        h = math.gcd(h, abs(v - vals[0]))
    h = h or 1

    def loi_somme(n):
        dist = {0: 1.0}
        for _ in range(n):
            nouv = {}
            for s_, a in dist.items():
                for v, q in base.items():
                    nouv[s_ + v] = nouv.get(s_ + v, 0) + a * q
            dist = nouv
        return dict(sorted((k, v) for k, v in dist.items() if v > 1e-12))

    gx0, gx1 = x0 + 130, x1 - 70
    gy0, gy1 = y0 + 150, y1 - 210
    etats = []
    for n in d["n"]:
        dist = loi_somme(n)
        ks = list(dist)
        lo, hi = ks[0], ks[-1]
        if len(ks) > 40:                            # on centre sur la masse utile
            m, s_ = n * mu, math.sqrt(n * var)
            lo, hi = max(lo, math.floor(m - 4 * s_)), min(hi, math.ceil(m + 4 * s_))
        larg_u = (gx1 - gx0) / (hi - lo + h)

        def X(x, lo=lo):
            return gx0 + (x - lo + h / 2) * larg_u
        pmax = max(dist.values())
        haut = pas_joli(pmax, 4) * math.ceil(pmax * 1.1 / pas_joli(pmax, 4))

        def Y(v, haut=haut):
            return gy1 - v / haut * (gy1 - gy0)
        axes = mn.VGroup(mn.Line(o.px(gx0, gy1), o.px(gx1 + 20, gy1), color=ENCRE, stroke_width=TRAIT),
                         mn.Line(o.px(gx0, gy1), o.px(gx0, gy0 - 30), color=ENCRE, stroke_width=TRAIT))
        barres = mn.VGroup()
        w = max(larg_u * h * 0.82, 2)
        for k, v in dist.items():
            if lo <= k <= hi:
                barres.add(mn.Rectangle(width=o.lg_px(w), height=max(o.lg_px(gy1 - Y(v)), 0.001), color=ENCRE,
                                        stroke_width=2 if w > 8 else 0, fill_color=BLEU, fill_opacity=0.85)
                           .move_to(o.px(X(k), (gy1 + Y(v)) / 2)))
        pas_x = max(h, pas_joli(hi - lo, 6))
        pas_x = h * max(1, round(pas_x / h))
        grads = mn.VGroup()
        t = math.ceil(lo / pas_x) * pas_x
        while t <= hi:
            grads.add(o.formule(_nb(t, lg, "card") if t > 1 else str(t), taille=34).move_to(o.px(X(t), gy1 + 38)))
            t += pas_x
        pas_y = pas_joli(haut, 4)
        dec = max(0, -math.floor(math.log10(pas_y))) + (1 if round(pas_y / 10 ** math.floor(math.log10(pas_y)), 6) == 2.5 else 0)
        t = pas_y
        while t <= haut + 1e-12:
            grads.add(o.formule(_nb(round(t, dec), lg, "x"), taille=32).move_to(o.px(gx0 - 66, Y(t))))
            t += pas_y
        tex_n = (r"X" if n == 1 else rf"S_{{{n}}}=X_1+\cdots+X_{{{n}}}" if n > 2 else r"S_2=X_1+X_2")
        titre = o.formule(tex_n, taille=50).move_to(o.px((x0 + x1) / 2, y0 + 34))
        cadre_n = o.carte(o.formule(rf"n={n}", taille=40), fond=OR, marge=10).move_to(o.px(x1 - 120, y0 + 34))
        etats.append((mn.VGroup(axes, barres, grads, titre, cadre_n), n, lo, hi, X, Y))
    # courbe normale sur le dernier état
    grp, n, lo, hi, X, Y = etats[-1]
    m, s_ = n * mu, math.sqrt(n * var)
    f = lambda x: h * math.exp(-(x - m) ** 2 / (2 * s_ * s_)) / (s_ * math.sqrt(2 * math.pi))
    pts = [o.px(X(lo - h / 2 + (hi - lo + h) * i / 200), Y(f(lo - h / 2 + (hi - lo + h) * i / 200))) for i in range(201)]
    courbe = mn.VMobject(color=ALERTE, stroke_width=TRAIT + 1).set_points_smoothly(pts).set_z_index(5)
    mus, vs = _nb(round(m, 3), lg, "x"), _nb(round(n * var, 3), lg, "x")
    sep = r"\,;\," if lg == "fr" else ","
    tex = rf"S_{{{n}}}\approx\mathcal{{N}}(n\mu{sep}n\sigma^2)=\mathcal{{N}}({mus}{sep}{vs})"
    carte = o.carte(o.formule(tex, taille=42), fond=BLANC, marge=14, bord=4).move_to(o.px((x0 + x1) / 2, y1 - 80))
    o.dans_zone(carte)

    def montrer(g):
        lag = min(0.05, 1.5 / max(len(g[1]), 1))
        return [[mn.FadeIn(g[2]), mn.FadeIn(g[3]), mn.FadeIn(g[4], scale=1.2)],
                [mn.LaggedStart(*[mn.GrowFromEdge(b, mn.DOWN) for b in g[1]], lag_ratio=lag)]]

    def premier():
        g = etats[0][0]
        return o.Suite([[mn.FadeIn(g[0])]] + montrer(g))

    def suivant(i):
        def e():
            a, g = etats[i - 1][0], etats[i][0]
            return o.Suite([[mn.FadeOut(a[1]), mn.FadeOut(a[2]), mn.FadeOut(a[3]), mn.FadeOut(a[4])],
                            [mn.FadeOut(a[0]), mn.FadeIn(g[0])]] + montrer(g))
        return e

    def normale():
        return o.Suite([[mn.Create(courbe)], [mn.FadeIn(carte, shift=mn.UP * 0.2)]])

    return [premier] + [suivant(i) for i in range(1, len(etats))] + [normale]


# ---------------------------------------------------------------- loi de l'espérance totale (et de la variance totale)
def esperance_totale(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    groupes = d["groupes"]
    nom = str(d.get("nom", "X"))
    n = len(groupes)
    avec_v = bool(d.get("variance"))
    haut, bas = y0 + 40, y1 - (300 if avec_v else 190)
    pas = (bas - haut) / n
    rx, ry = x0 + 70, (haut + bas) / 2
    gx, ex = x0 + 340, x0 + 600
    N = lambda v: _nb(round(v, 4), lg, "x") if abs(v) >= 1e-12 else "0"
    racine = mn.Dot(o.px(rx, ry), radius=o.lg_px(12), color=ENCRE)
    branches, feuilles, produits = [], [], []
    for i, g in enumerate(groupes):
        cy = haut + pas * (i + 0.5)
        carte = o.carte(o.texte(str(g["nom"]), 30, ENCRE), fond="#DCEBF7", marge=8, bord=4).move_to(o.px(gx, cy))
        ligne = mn.Line(racine.get_center(), carte.get_left(), color=ENCRE, stroke_width=4)
        et = o.carte(o.formule(_nb(g["p"], lg, "P"), taille=30), fond=BLANC, marge=4, bord=0).move_to(ligne.get_center())
        branches.append(mn.VGroup(ligne, carte, et))
        tex_e = rf"E({nom}\,|\,\text{{{g['nom']}}})={N(g['esperance'])}"
        if avec_v:
            tex_e += rf"\quad V={N(g['variance'])}"
        f = o.carte(o.formule(tex_e, taille=38), fond=BLANC, marge=8, bord=4)
        f.move_to(o.px(ex, cy), aligned_edge=mn.LEFT)
        l2 = mn.Line(carte.get_right(), f.get_left(), color=ENCRE, stroke_width=4)
        feuilles.append(mn.VGroup(l2, f))
        prod = o.formule(_nb(g["p"], lg, "P") + r"\times " + N(g["esperance"]) + "=" + N(g["p"] * g["esperance"]),
                         taille=42, couleur=ALERTE)
        prod.next_to(f, mn.RIGHT, buff=o.lg_px(24))
        if prod.get_right()[0] > o.px(x1 - 10, cy)[0]:
            prod.scale_to_fit_width(o.px(x1 - 10, cy)[0] - f.get_right()[0] - o.lg_px(24)).next_to(f, mn.RIGHT, buff=o.lg_px(24))
        produits.append(prod)
    e = sum(g["p"] * g["esperance"] for g in groupes)
    t_tex = rf"E({nom})=\sum P(G)\,E({nom}\,|\,G)=" + "+".join(N(g["p"] * g["esperance"]) for g in groupes) + "=" + N(e)
    carte_tot = o.carte(o.formule(t_tex, taille=44), fond=OR, marge=16)
    if carte_tot.width > o.lg_px(x1 - x0 - 40):
        carte_tot.scale_to_fit_width(o.lg_px(x1 - x0 - 40))
    carte_tot.move_to(o.px((x0 + x1) / 2, bas + 90))
    etapes_v = []
    if avec_v:
        ev = sum(g["p"] * g["variance"] for g in groupes)
        ve = sum(g["p"] * g["esperance"] ** 2 for g in groupes) - e * e
        tex_v = (rf"V({nom})=E(V({nom}\,|\,G))+V(E({nom}\,|\,G))={N(ev)}+{N(ve)}={N(ev + ve)}")
        carte_v = o.carte(o.formule(tex_v, taille=42), fond="#DCEBF7", marge=14)
        if carte_v.width > o.lg_px(x1 - x0 - 40):
            carte_v.scale_to_fit_width(o.lg_px(x1 - x0 - 40))
        carte_v.move_to(o.px((x0 + x1) / 2, bas + 205))
        o.dans_zone(carte_v)

        def e_variance():
            return o.Suite([[mn.FadeIn(carte_v, scale=1.15)]])
        etapes_v = [e_variance]
    o.dans_zone(carte_tot)

    def e_groupes():
        return o.Suite([[mn.FadeIn(racine)],
                        [mn.LaggedStart(*[mn.Succession(mn.Create(b[0]), mn.FadeIn(b[1]), mn.FadeIn(b[2]))
                                          for b in branches], lag_ratio=0.3)]])

    def e_feuilles():
        return o.Suite([[mn.LaggedStart(*[mn.Succession(mn.Create(f[0]), mn.FadeIn(f[1], shift=mn.RIGHT * 0.2))
                                          for f in feuilles], lag_ratio=0.35)]])

    def e_produits():
        return o.Suite([[mn.LaggedStart(*[mn.Write(p_) for p_ in produits], lag_ratio=0.35)]])

    def e_total():
        return o.Suite([[mn.LaggedStart(*[mn.Indicate(p_, color=OR, scale_factor=1.12) for p_ in produits],
                                        lag_ratio=0.3)],
                        [mn.FadeIn(carte_tot, scale=1.15)]])

    return [e_groupes, e_feuilles, e_produits, e_total] + etapes_v


# ---------------------------------------------------------------- fonction de répartition et quantile
def repartition(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    f, F, (lo, hi), esp = _densite(d)
    q = float(d["quantile"])
    loi = d["loi"]
    a_, b_ = (lo if not math.isinf(lo) else -1e9), (hi if not math.isinf(hi) else 1e12)
    for _ in range(200):                       # quantile par dichotomie
        m_ = (a_ + b_) / 2
        if F(m_) < q:
            a_ = m_
        else:
            b_ = m_
    xq = (a_ + b_) / 2
    if loi == "normale":
        mu, sg = float(d["mu"]), float(d["sigma"])
        xmin, xmax = mu - 4 * sg, mu + 4 * sg
    elif loi == "uniforme":
        w = hi - lo
        xmin, xmax = min(0.0, lo - 0.25 * w), hi + 0.25 * w
    elif loi == "puissance":
        xmin, xmax = 0.0, hi * 1.2
    elif loi == "lognormale":
        xmin, xmax = 0.0, max(math.exp(float(d["mu"]) + 2 * float(d["sigma"])), xq * 1.3)
    elif loi == "pareto":
        xmin, xmax = 0.0, max(float(d["theta"]) * 4, xq * 1.3)
    else:
        xmin, xmax = 0.0, max(4 * esp, xq * 1.3)
    xmax = float(d.get("x_max", xmax))
    a_vis, b_vis = max(lo, xmin), min(hi, xmax)
    if loi == "lognormale":
        a_vis = max(a_vis, 1e-9)
    gx0, gx1 = x0 + 140, x1 - 80
    X = lambda x: gx0 + (x - xmin) / (xmax - xmin) * (gx1 - gx0)
    # panneau du haut : densité
    hy0, hy1 = y0 + 40, y0 + (y1 - y0) * 0.40
    by0, by1 = y0 + (y1 - y0) * 0.50, y1 - 150
    echant = [a_vis + (b_vis - a_vis) * i / 240 for i in range(241)]
    fmax = max(f(x) for x in echant)
    Yh = lambda v: hy1 - v / (fmax * 1.15) * (hy1 - hy0)
    Yb = lambda v: by1 - v * (by1 - by0)
    axe_h = mn.VGroup(mn.Line(o.px(gx0, hy1), o.px(gx1 + 20, hy1), color=ENCRE, stroke_width=TRAIT),
                      mn.Line(o.px(gx0, hy1), o.px(gx0, hy0 - 10), color=ENCRE, stroke_width=TRAIT))
    axe_b = mn.VGroup(mn.Line(o.px(gx0, by1), o.px(gx1 + 20, by1), color=ENCRE, stroke_width=TRAIT),
                      mn.Line(o.px(gx0, by1), o.px(gx0, by0 - 20), color=ENCRE, stroke_width=TRAIT))
    lab_f = o.formule("f(x)", taille=36).move_to(o.px(gx0 - 70, hy0 + 10))
    lab_F = o.formule(r"F(x)=P(X\leq x)", taille=34).next_to(o.px(gx1, by0 - 48), mn.LEFT, buff=0)
    un = mn.VGroup(mn.DashedLine(o.px(gx0, Yb(1)), o.px(gx1, Yb(1)), color=GRIS, stroke_width=3),
                   o.formule("1", taille=32).move_to(o.px(gx0 - 30, Yb(1))),
                   o.formule("0", taille=32).move_to(o.px(gx0 - 30, by1)))
    pas_x = pas_joli(xmax - xmin, 6)
    grad = mn.VGroup()
    t = math.ceil(xmin / pas_x) * pas_x
    while t <= xmax + 1e-9:
        txt = _nbm(round(t, 6), lg, "card" if abs(t) >= 1000 else "x")
        grad.add(o.formule(txt, taille=28).move_to(o.px(X(t), by1 + 32)))
        t += pas_x
    pts_f = [o.px(X(x), Yh(f(x))) for x in echant]
    courbe_f = mn.VMobject(color=ALERTE, stroke_width=TRAIT).set_points_smoothly(pts_f)
    tranches = mn.VGroup()
    nt = 60
    for i in range(nt):
        u0 = a_vis + (b_vis - a_vis) * i / nt
        u1 = a_vis + (b_vis - a_vis) * (i + 1) / nt
        pts = [o.px(X(u0), hy1)] + [o.px(X(u0 + (u1 - u0) * k / 4), Yh(f(u0 + (u1 - u0) * k / 4))) for k in range(5)] + [o.px(X(u1), hy1)]
        tranches.add(mn.Polygon(*pts, stroke_width=1.5, stroke_color="#CFE2F3", fill_color="#CFE2F3", fill_opacity=1))
    xs_F = [xmin + (xmax - xmin) * i / 240 for i in range(241)]
    courbe_F = mn.VMobject(color=BLEU, stroke_width=TRAIT).set_points_smoothly([o.px(X(x), Yb(F(x))) for x in xs_F])
    # quantile
    zone_q = [x for x in echant if x <= xq]
    poly_q = mn.Polygon(*([o.px(X(a_vis), hy1)] + [o.px(X(x), Yh(f(x))) for x in zone_q] +
                          [o.px(X(xq), Yh(f(xq))), o.px(X(xq), hy1)]),
                        stroke_width=0, fill_color=OR, fill_opacity=0.9)
    h_q = mn.DashedLine(o.px(gx0, Yb(q)), o.px(X(xq), Yb(q)), color=OR, stroke_width=5)
    v_q = mn.DashedLine(o.px(X(xq), Yb(q)), o.px(X(xq), hy1), color=OR, stroke_width=5)
    lab_q = o.formule(_nb(q, lg, "P"), taille=32, couleur="#B07A10").move_to(o.px(gx0 - (90 if q > 0.85 else 44), Yb(q)))
    pt = mn.Dot(o.px(X(xq), Yb(q)), radius=o.lg_px(9), color=ALERTE)
    approx = abs(round(xq, 3) - xq) > 1e-9
    val = _nbm(round(xq, 1) if abs(xq) >= 1000 else round(xq, 3), lg, "card" if abs(xq) >= 1000 else "x")
    carte = o.carte(o.formule(rf"F(x_q)={_nb(q, lg, 'P')}\ \Rightarrow\ x_q" + (r"\approx " if approx else "=") + val,
                              taille=42), fond=OR, marge=14).move_to(o.px((x0 + x1) / 2, y1 - 60))
    o.dans_zone(carte)

    def e_densite():
        return o.Suite([[mn.Create(axe_h), mn.FadeIn(lab_f)], [mn.Create(courbe_f)]])

    def e_repartition():
        return o.Suite([[mn.Create(axe_b), mn.FadeIn(un), mn.FadeIn(grad), mn.FadeIn(lab_F)],
                        [mn.LaggedStart(*[mn.FadeIn(t_) for t_ in tranches], lag_ratio=0.6), mn.Create(courbe_F)]])

    def e_quantile():
        return o.Suite([[mn.FadeIn(lab_q), mn.Create(h_q)], [mn.FadeIn(pt, scale=1.5)],
                        [mn.Create(v_q), mn.FadeIn(poly_q)], [mn.FadeIn(carte, scale=1.15)]])

    return [e_densite, e_repartition, e_quantile]


# ---------------------------------------------------------------- fonction génératrice des moments
def _fgm_loi(d, lg):
    """(M, E(X), E(X²), tex de M(t)) pour une loi usuelle."""
    loi = d["loi"]
    n_ = lambda v: _nbm(v, lg)
    if loi == "bernoulli":
        p = float(d["p"])
        return (lambda t: 1 - p + p * math.exp(t)), p, p, rf"M(t)={n_(round(1 - p, 6))}+{n_(p)}\,e^{{t}}"
    if loi == "binomiale":
        n, p = int(d["n"]), float(d["p"])
        return ((lambda t: (1 - p + p * math.exp(t)) ** n), n * p, n * p * (1 - p) + (n * p) ** 2,
                rf"M(t)=({n_(round(1 - p, 6))}+{n_(p)}\,e^{{t}})^{{{n}}}")
    if loi == "poisson":
        lam = float(d["lambda"])
        return (lambda t: math.exp(lam * (math.exp(t) - 1))), lam, lam + lam ** 2, rf"M(t)=e^{{{n_(lam)}(e^{{t}}-1)}}"
    if loi == "exponentielle":
        lam = float(d["lambda"])
        return ((lambda t: lam / (lam - t)), 1 / lam, 2 / lam ** 2,
                rf"M(t)=\dfrac{{{n_(lam)}}}{{{n_(lam)}-t}}")
    mu, sg = float(d["mu"]), float(d["sigma"])
    return ((lambda t: math.exp(mu * t + sg * sg * t * t / 2)), mu, sg * sg + mu * mu,
            rf"M(t)=e^{{{n_(mu)}t+{n_(round(sg * sg / 2, 6))}t^{{2}}}}")


def fgm(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    M, e1, e2, tex = _fgm_loi(d, lg)
    loi = d["loi"]
    h = float(d.get("t_max", 0.5 * float(d["lambda"]) if loi == "exponentielle" else
                    (min(0.5, 1 / float(d["sigma"])) if loi == "normale" else 0.5)))
    ts = [-h + 2 * h * i / 200 for i in range(201)]
    vals = [M(t) for t in ts]
    ymax = max(vals) * 1.12
    ymin = 0.0
    gx0, gx1 = x0 + 160, x1 - 120
    gy0, gy1 = y0 + 120, y1 - 230
    X = lambda t: gx0 + (t + h) / (2 * h) * (gx1 - gx0)
    Y = lambda v: gy1 - (v - ymin) / (ymax - ymin) * (gy1 - gy0)
    axes = mn.VGroup(mn.Line(o.px(gx0, gy1), o.px(gx1 + 30, gy1), color=ENCRE, stroke_width=TRAIT),
                     mn.Line(o.px(X(0), gy1), o.px(X(0), gy0 - 30), color=ENCRE, stroke_width=TRAIT))
    lab_t = o.formule("t", taille=36).move_to(o.px(gx1 + 50, gy1))
    pas = pas_joli(2 * h, 4)
    grad = mn.VGroup()
    k = math.ceil(-h / pas - 1e-9)
    while k * pas <= h + 1e-9:
        t = k * pas
        grad.add(mn.Line(o.px(X(t), gy1), o.px(X(t), gy1 + 12), color=ENCRE, stroke_width=4))
        grad.add(o.formule(_nbm(round(t, 6), lg), taille=28).move_to(o.px(X(t), gy1 + 36)))
        k += 1
    pas_y = pas_joli(ymax, 4)
    v = pas_y
    while v <= ymax + 1e-9:
        grad.add(mn.Line(o.px(X(0), Y(v)), o.px(X(0) - 12, Y(v)), color=ENCRE, stroke_width=4))
        grad.add(o.formule(_nbm(round(v, 6), lg), taille=28).next_to(o.px(X(0) - 16, Y(v)), mn.LEFT, buff=0.05))
        v += pas_y
    courbe = mn.VMobject(color=BLEU, stroke_width=TRAIT).set_points_smoothly([o.px(X(t), Y(m)) for t, m in zip(ts, vals)])
    titre = o.carte(o.formule(tex, taille=40), marge=12).move_to(o.px(gx0 + 250, y0 + 50))
    o.dans_zone(titre)
    pt = mn.Dot(o.px(X(0), Y(1)), radius=o.lg_px(10), color=ALERTE)
    lab1 = o.formule("M(0)=1", taille=32, couleur=ALERTE).next_to(o.px(X(0), Y(1)), mn.RIGHT + mn.DOWN, buff=0.12)
    # tangente : y = 1 + e1 t, coupée au cadre
    tA, tB = -h, h
    if e1 != 0:
        for borne in (ymin, ymax):
            tb = (borne - 1) / e1
            if -h < tb < h:
                if tb < 0:
                    tA = max(tA, tb)
                else:
                    tB = min(tB, tb)
    tang = mn.Line(o.px(X(tA), Y(1 + e1 * tA)), o.px(X(tB), Y(1 + e1 * tB)), color=OR, stroke_width=TRAIT)
    c1 = o.carte(o.formule(rf"M^{{\prime}}(0)=E(X)={_nbm(round(e1, 4), lg)}", taille=42), fond=OR, marge=12)
    var = e2 - e1 ** 2
    c2 = o.carte(o.formule(rf"M^{{\prime\prime}}(0)=E(X^{{2}})={_nbm(round(e2, 4), lg)}\qquad "
                           rf"V(X)={_nbm(round(e2, 4), lg)}-{_nbm(round(e1, 4), lg)}^{{2}}={_nbm(round(var, 4), lg)}",
                           taille=40), marge=12)
    c1.move_to(o.px((x0 + x1) / 2, y1 - 110))
    c2.move_to(o.px((x0 + x1) / 2, y1 - 40))
    o.dans_zone(c1)
    o.dans_zone(c2)

    def e_courbe():
        return o.Suite([[mn.Create(axes), mn.FadeIn(grad), mn.FadeIn(lab_t)], [mn.FadeIn(titre)],
                        [mn.Create(courbe)], [mn.FadeIn(pt, scale=1.5), mn.FadeIn(lab1)]])

    def e_tangente():
        return o.Suite([[mn.Create(tang)], [mn.FadeIn(c1, scale=1.15)]])

    def e_second():
        return o.Suite([[mn.Indicate(courbe, color=BLEU, scale_factor=1.02)], [mn.FadeIn(c2, scale=1.15)]])

    return [e_courbe, e_tangente, e_second]


def _dbl_integrale(termes, x_bornes, bas, haut, n=2000):
    """Intégrale de f(x, y) = somme c x^px y^py sur {x0 < x < x1, bas(x) < y < haut(x)}, bornes affines
    [pente, ordonnée] ; intégration exacte en y, Simpson en x (bornes coupées si haut < bas)."""
    x0, x1 = x_bornes
    if x1 <= x0:
        return 0.0

    def g(x):
        a, b = bas[0] * x + bas[1], haut[0] * x + haut[1]
        if b <= a:
            return 0.0
        return sum(c * x ** px * (b ** (py + 1) - a ** (py + 1)) / (py + 1) for c, px, py in termes)
    h = (x1 - x0) / n
    s = g(x0) + g(x1) + sum((4 if i % 2 else 2) * g(x0 + i * h) for i in range(1, n))
    return s * h / 3


def _dbl_tex(termes, lg):
    morceaux = []
    for c, px, py in termes:
        m = "" if c == 1 and (px or py) else _nbm(c, lg)
        m += ("x" if px == 1 else f"x^{{{px}}}" if px else "") + ("y" if py == 1 else f"y^{{{py}}}" if py else "")
        morceaux.append(m)
    return "f(x,y)=" + "+".join(morceaux)


def integrale_double(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    termes = d["termes"]
    sup, reg = d["support"], d["region"]
    sx0, sx1 = sup["x"]
    rx0, rx1 = reg.get("x", sup["x"])
    rx0, rx1 = max(rx0, sx0), min(rx1, sx1)
    lin = lambda a, x: a[0] * x + a[1]
    sb = lambda x: lin(sup["bas"], x)
    sh = lambda x: lin(sup["haut"], x)
    rb = lambda x: max(sb(x), lin(reg["bas"], x))
    rh = lambda x: min(sh(x), lin(reg["haut"], x))
    xs = [sx0 + (sx1 - sx0) * i / 200 for i in range(201)]
    ymin = min(0.0, min(sb(x) for x in xs))
    ymax = max(sh(x) for x in xs)
    xmin, xmax = min(0.0, sx0), sx1
    cote = min(y1 - y0 - 200, (x1 - x0) * 0.5)
    ech = cote / max(xmax - xmin, ymax - ymin)
    gx0, gy1 = x0 + 150, y0 + 60 + cote
    X = lambda x: gx0 + (x - xmin) * ech
    Y = lambda y: gy1 - (y - ymin) * ech
    axes = mn.VGroup(mn.Line(o.px(X(xmin), Y(0)), o.px(X(xmax) + 50, Y(0)), color=ENCRE, stroke_width=TRAIT),
                     mn.Line(o.px(X(0), Y(ymin)), o.px(X(0), Y(ymax) - 50), color=ENCRE, stroke_width=TRAIT))
    labs = mn.VGroup(o.formule("x", taille=36).move_to(o.px(X(xmax) + 75, Y(0))),
                     o.formule("y", taille=36).move_to(o.px(X(0), Y(ymax) - 75)))
    grad = mn.VGroup()
    pas = pas_joli(max(xmax - xmin, ymax - ymin), 4)
    k = math.ceil(xmin / pas - 1e-9)
    while k * pas <= xmax + 1e-9:
        if k:
            grad.add(mn.Line(o.px(X(k * pas), Y(0)), o.px(X(k * pas), Y(0) + 12), color=ENCRE, stroke_width=4),
                     o.formule(_nbm(round(k * pas, 6), lg), taille=28).move_to(o.px(X(k * pas), Y(0) + 36)))
        k += 1
    k = math.ceil(ymin / pas - 1e-9)
    while k * pas <= ymax + 1e-9:
        if k:
            grad.add(mn.Line(o.px(X(0), Y(k * pas)), o.px(X(0) - 12, Y(k * pas)), color=ENCRE, stroke_width=4),
                     o.formule(_nbm(round(k * pas, 6), lg), taille=28).next_to(o.px(X(0) - 16, Y(k * pas)), mn.LEFT, buff=0.05))
        k += 1
    grad.add(o.formule("0", taille=28).move_to(o.px(X(0) - 24, Y(0) + 30)))
    poly_sup = mn.Polygon(*([o.px(X(x), Y(sb(x))) for x in xs] + [o.px(X(x), Y(sh(x))) for x in reversed(xs)]),
                          color=BLEU, stroke_width=4, fill_color="#CFE2F3", fill_opacity=0.9)
    f_tex = o.carte(o.formule(_dbl_tex(termes, lg), taille=40), marge=12)
    f_tex.next_to(o.px(X(xmax) + 120, Y(ymax)), mn.RIGHT, buff=0).align_to(o.px(0, Y(ymax)), mn.UP)
    o.dans_zone(f_tex)
    # bandes de la région
    nb = 36
    bandes = mn.VGroup()
    for i in range(nb):
        u0 = rx0 + (rx1 - rx0) * i / nb
        u1 = rx0 + (rx1 - rx0) * (i + 1) / nb
        pts_b = [o.px(X(u), Y(rb(u))) for u in (u0, u1)]
        pts_h = [o.px(X(u), Y(rh(u))) for u in (u1, u0)]
        if rh(u0) - rb(u0) <= 1e-9 and rh(u1) - rb(u1) <= 1e-9:
            continue
        bandes.add(mn.Polygon(*(pts_b + pts_h), stroke_width=1.5, stroke_color=OR, fill_color=OR, fill_opacity=0.85))
    bords = mn.VGroup()
    for cle in ("bas", "haut"):
        a = reg[cle]
        if a != sup[cle]:
            pts = [(x, lin(a, x)) for x in xs if sb(x) - 1e-9 <= lin(a, x) <= sh(x) + 1e-9]
            if len(pts) > 1:
                bords.add(mn.Line(o.px(X(pts[0][0]), Y(pts[0][1])), o.px(X(pts[-1][0]), Y(pts[-1][1])),
                                  color=ALERTE, stroke_width=TRAIT))
    # bande typique
    xm = rx0 + (rx1 - rx0) * 0.45
    w = (rx1 - rx0) / 30
    bande = mn.Rectangle(width=w * ech * o.lg_px(1), height=max(0.01, (rh(xm) - rb(xm)) * ech * o.lg_px(1)),
                         color=ALERTE, stroke_width=5, fill_color=ALERTE, fill_opacity=0.6)
    bande.move_to(o.px(X(xm), Y((rb(xm) + rh(xm)) / 2)))
    fleche_b = mn.Dot(o.px(X(xm), Y(rb(xm))), radius=o.lg_px(8), color=ENCRE)
    fleche_h = mn.Dot(o.px(X(xm), Y(rh(xm))), radius=o.lg_px(8), color=ENCRE)
    termes_t = [tuple(u) for u in termes]

    def gr(x):
        a, b = rb(x), rh(x)
        if b <= a:
            return 0.0
        return sum(c * x ** px * (b ** (py + 1) - a ** (py + 1)) / (py + 1) for c, px, py in termes_t)
    n = 2000
    h = (rx1 - rx0) / n
    P = (gr(rx0) + gr(rx1) + sum((4 if i % 2 else 2) * gr(rx0 + i * h) for i in range(1, n))) * h / 3
    val = _nbm(round(P, 4), lg)
    from fractions import Fraction
    fr_ = Fraction(P).limit_denominator(48)
    exact = abs(float(fr_) - P) < 1e-6 and fr_.denominator > 1
    res = rf"P({d['evenement']})=" + (rf"\dfrac{{{fr_.numerator}}}{{{fr_.denominator}}}\approx {val}" if exact else
                                       ((r"\approx " if abs(round(P, 4) - P) > 1e-9 else "") + val))
    carte = o.carte(o.formule(res, taille=44), fond=OR, marge=14)
    carte.next_to(o.px(X(xmax) + 120, (Y(ymax) + Y(ymin)) / 2 + 60), mn.RIGHT, buff=0)
    o.dans_zone(carte)
    integ = o.formule(r"\iint_{A} f(x,y)\,dy\,dx", taille=44)
    integ.next_to(carte, mn.UP, buff=o.lg_px(30))
    o.dans_zone(integ)

    def e_support():
        return o.Suite([[mn.Create(axes), mn.FadeIn(labs), mn.FadeIn(grad)], [mn.DrawBorderThenFill(poly_sup)],
                        [mn.FadeIn(f_tex)]])

    def e_region():
        return o.Suite([[mn.Create(b) for b in bords] or [mn.Wait()],
                        [mn.LaggedStart(*[mn.FadeIn(b_) for b_ in bandes], lag_ratio=0.5)]])

    def e_bande():
        return o.Suite([[mn.FadeIn(bande), mn.FadeIn(fleche_b), mn.FadeIn(fleche_h)], [mn.FadeIn(integ)],
                        [mn.FadeIn(carte, scale=1.15)]])

    return [e_support, e_region, e_bande]


# ---------------------------------------------------------------- minimum et maximum
def ordre(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    f, F, (lo, hi), esp = _densite(d)
    n = int(d["n"])
    if d["loi"] == "uniforme":
        a, b = lo, hi
        xmin, xmax = a, b
        e_max, e_min = a + (b - a) * n / (n + 1), a + (b - a) / (n + 1)
    else:
        lam = float(d["lambda"])
        xmin, xmax = 0.0, 3.2 * sum(1 / k for k in range(1, n + 1)) / lam
        e_max, e_min = sum(1 / k for k in range(1, n + 1)) / lam, 1 / (n * lam)
    gx0, gx1 = x0 + 140, x1 - 520
    gy0, gy1 = y0 + 80, y1 - 170
    X = lambda x: gx0 + (x - xmin) / (xmax - xmin) * (gx1 - gx0)
    Y = lambda v: gy1 - v * (gy1 - gy0)
    axes = mn.VGroup(mn.Line(o.px(gx0, gy1), o.px(gx1 + 30, gy1), color=ENCRE, stroke_width=TRAIT),
                     mn.Line(o.px(gx0, gy1), o.px(gx0, gy0 - 30), color=ENCRE, stroke_width=TRAIT),
                     mn.DashedLine(o.px(gx0, Y(1)), o.px(gx1, Y(1)), color=GRIS, stroke_width=3))
    grad = mn.VGroup(o.formule("1", taille=30).move_to(o.px(gx0 - 30, Y(1))),
                     o.formule("0", taille=30).move_to(o.px(gx0 - 30, gy1)))
    pas = pas_joli(xmax - xmin, 5)
    t = math.ceil(xmin / pas - 1e-9) * pas
    while t <= xmax + 1e-9:
        grad.add(mn.Line(o.px(X(t), gy1), o.px(X(t), gy1 + 12), color=ENCRE, stroke_width=4))
        grad.add(o.formule(_nbm(round(t, 6), lg), taille=28).move_to(o.px(X(t), gy1 + 36)))
        t += pas
    xs = [xmin + (xmax - xmin) * i / 240 for i in range(241)]
    courbe = lambda g, c: mn.VMobject(color=c, stroke_width=TRAIT).set_points_smoothly([o.px(X(x), Y(g(x))) for x in xs])
    cF = courbe(F, BLEU)
    cmax = courbe(lambda x: F(x) ** n, ALERTE)
    cmin = courbe(lambda x: 1 - (1 - F(x)) ** n, OR)
    lx = gx1 + 70
    carte_F = o.carte(o.formule(r"F(x)", taille=40, couleur=BLEU), marge=10)
    carte_max = o.carte(o.formule(rf"F_{{\max}}(x)=F(x)^{{{n}}}", taille=40, couleur=ALERTE), marge=10)
    carte_min = o.carte(o.formule(rf"F_{{\min}}(x)=1-(1-F(x))^{{{n}}}", taille=40, couleur="#B07A10"), marge=10)
    e1 = o.formule(rf"E(\max)\approx {_nbm(round(e_max, 3), lg)}" if abs(round(e_max, 3) - e_max) > 1e-9 else
                   rf"E(\max)={_nbm(round(e_max, 3), lg)}", taille=36, couleur=ALERTE)
    e2 = o.formule(rf"E(\min)\approx {_nbm(round(e_min, 3), lg)}" if abs(round(e_min, 3) - e_min) > 1e-9 else
                   rf"E(\min)={_nbm(round(e_min, 3), lg)}", taille=36, couleur="#B07A10")
    carte_F.next_to(o.px(lx, gy0 + 20), mn.RIGHT, buff=0)
    carte_max.next_to(o.px(lx, gy0 + 140), mn.RIGHT, buff=0)
    e1.next_to(carte_max, mn.DOWN, buff=o.lg_px(14)).align_to(carte_max, mn.LEFT)
    carte_min.next_to(o.px(lx, gy0 + 330), mn.RIGHT, buff=0)
    e2.next_to(carte_min, mn.DOWN, buff=o.lg_px(14)).align_to(carte_min, mn.LEFT)
    for m in (carte_F, carte_max, e1, carte_min, e2):
        o.dans_zone(m)
    vmax = mn.DashedLine(o.px(X(e_max), gy1), o.px(X(e_max), gy0), color=ALERTE, stroke_width=4)
    vmin = mn.DashedLine(o.px(X(e_min), gy1), o.px(X(e_min), gy0), color=OR, stroke_width=4)

    def e_F():
        return o.Suite([[mn.Create(axes), mn.FadeIn(grad)], [mn.Create(cF), mn.FadeIn(carte_F)]])

    def e_max():
        return o.Suite([[mn.TransformFromCopy(cF, cmax)], [mn.FadeIn(carte_max)], [mn.Create(vmax), mn.FadeIn(e1)]])

    def e_min():
        return o.Suite([[mn.TransformFromCopy(cF, cmin)], [mn.FadeIn(carte_min)], [mn.Create(vmin), mn.FadeIn(e2)]])

    return [e_F, e_max, e_min]


# ---------------------------------------------------------------- paiement de l'assureur
def paiement(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    f, F, (lo, hi), esp = _densite(d)
    S = lambda x: 1 - F(x)
    fr_, u = float(d["franchise"]), d.get("plafond")
    u = float(u) if u is not None else None
    c = float(d.get("coassurance", 1))
    if math.isinf(hi):
        xmax = float(d.get("x_max", max((u or 0) * 1.25, fr_ * 3, 4 * esp if esp else 0)))
    else:
        xmax = float(d.get("x_max", hi * 1.1))
    xmin = 0.0
    gx0, gx1 = x0 + 150, x1 - 90
    X = lambda x: gx0 + (x - xmin) / (xmax - xmin) * (gx1 - gx0)
    hy0, hy1 = y0 + 40, y0 + (y1 - y0) * 0.36
    by0, by1 = y0 + (y1 - y0) * 0.47, y1 - 160
    pay = lambda x: c * max(0.0, min(x, u if u is not None else x) - fr_)
    pmax = pay(xmax)
    Yh = lambda v: hy1 - v / (pmax * 1.15 if pmax > 0 else 1) * (hy1 - hy0)
    Yb = lambda v: by1 - v * (by1 - by0)
    axe = lambda yb, yt: mn.VGroup(mn.Line(o.px(gx0, yb), o.px(gx1 + 20, yb), color=ENCRE, stroke_width=TRAIT),
                                   mn.Line(o.px(gx0, yb), o.px(gx0, yt - 10), color=ENCRE, stroke_width=TRAIT))
    axe_h, axe_b = axe(hy1, hy0), axe(by1, by0)
    grad = mn.VGroup()
    pas = pas_joli(xmax - xmin, 6)
    t = pas
    while t <= xmax + 1e-9:
        grad.add(o.formule(_nbm(round(t, 6), lg, "card" if t >= 1000 else "x"), taille=26).move_to(o.px(X(t), by1 + 30)))
        t += pas
    grad.add(o.formule("1", taille=28).move_to(o.px(gx0 - 28, Yb(1))), o.formule("0", taille=28).move_to(o.px(gx0 - 28, by1)))
    lab_S = o.formule(r"S(x)=P(X>x)", taille=34, couleur=BLEU).next_to(o.px(gx1, by0 - 20), mn.LEFT, buff=0)
    lab_P = o.formule((rf"{_nbm(c, lg)}\times" if c != 1 else "") + (r"\text{paiement}" if lg == "fr" else r"\text{payment}"), taille=34, couleur=ALERTE)
    lab_P.next_to(o.px(gx0 + 20, hy0), mn.RIGHT, buff=0)
    xs = [xmin + (xmax - xmin) * i / 300 for i in range(301)]
    courbe_S = mn.VMobject(color=BLEU, stroke_width=TRAIT).set_points_smoothly([o.px(X(x), Yb(S(x))) for x in xs])
    pts_p = [o.px(X(0), Yh(0)), o.px(X(fr_), Yh(0))]
    if u is not None and u < xmax:
        pts_p += [o.px(X(u), Yh(pay(u))), o.px(X(xmax), Yh(pay(u)))]
    else:
        pts_p += [o.px(X(xmax), Yh(pay(xmax)))]
    courbe_p = mn.VMobject(color=ALERTE, stroke_width=TRAIT).set_points_as_corners(pts_p)
    reperes = mn.VGroup()
    for v, nom in ((fr_, "d"), (u, "u")):
        if v is not None and v < xmax:
            reperes.add(mn.DashedLine(o.px(X(v), hy1), o.px(X(v), by1), color=GRIS, stroke_width=3),
                        o.formule(nom, taille=34, couleur=ALERTE).move_to(o.px(X(v), by1 + 62)))
    b = min(u, xmax) if u is not None else xmax
    zs = [fr_ + (b - fr_) * i / 200 for i in range(201)]
    aire = mn.Polygon(*([o.px(X(fr_), Yb(0))] + [o.px(X(z), Yb(S(z))) for z in zs] + [o.px(X(b), Yb(0))]),
                      stroke_width=0, fill_color=OR, fill_opacity=0.85)
    haut = u if u is not None else (hi if not math.isinf(hi) else None)
    if haut is None:
        n = 4000
        top = fr_ + 60 * (esp if esp else xmax)
    else:
        n, top = 2000, haut
    h = (top - fr_) / n
    E = c * (S(fr_) + S(top) + sum((4 if i % 2 else 2) * S(fr_ + i * h) for i in range(1, n))) * h / 3
    if d["loi"] == "exponentielle" and u is None:
        E = c * math.exp(-float(d["lambda"]) * fr_) / float(d["lambda"])
    pay_mot = "paiement" if lg == "fr" else "payment"
    borne = r"\infty" if u is None else _nbm(u, lg, "card" if u >= 1000 else "x")
    tex = (rf"E(\text{{{pay_mot}}})={_nbm(c, lg)}\int_{{{_nbm(fr_, lg, 'card' if fr_ >= 1000 else 'x')}}}^{{{borne}}}S(x)\,dx"
           if c != 1 else
           rf"E(\text{{{pay_mot}}})=\int_{{{_nbm(fr_, lg, 'card' if fr_ >= 1000 else 'x')}}}^{{{borne}}}S(x)\,dx")
    tex += (r"\approx " if abs(round(E, 2) - E) > 1e-6 else "=") + _nbm(round(E, 2), lg, "x")
    carte = o.carte(o.formule(tex, taille=40), fond=OR, marge=14).move_to(o.px((x0 + x1) / 2, y1 - 55))
    o.dans_zone(carte)

    def e_survie():
        return o.Suite([[mn.Create(axe_b), mn.FadeIn(grad)], [mn.Create(courbe_S), mn.FadeIn(lab_S)]])

    def e_paiement():
        return o.Suite([[mn.Create(axe_h), mn.FadeIn(lab_P)], [mn.FadeIn(reperes)], [mn.Create(courbe_p)]])

    def e_aire():
        return o.Suite([[mn.FadeIn(aire)], [mn.FadeIn(carte, scale=1.15)]])

    return [e_survie, e_paiement, e_aire]


ANIMATIONS = {f.__name__: f for f in (axe_tronque, double_echelle, surface, puissances_10, somme, ecarts_moyenne,
                                      fraction_grille, histogramme, evenements, deux_des, frequence,
                                      arbre_choix, cases_choix, venn, anniversaires,
                                      tableau_croise, arbre_proba, loi_discrete, binomiale_arbre, loi_comptage, densite_aire,
                                      loi_jointe, somme_iid, esperance_totale, repartition, fgm, integrale_double, ordre, paiement)}
