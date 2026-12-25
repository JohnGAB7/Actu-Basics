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
def debut_comptage(d):
    """Première valeur : 1 (géométrique), r (binomiale négative), sinon 0 (même règle que le catalogue)."""
    return 1 if d["loi"] == "geometrique" else d["r"] if d["loi"] == "binomiale_negative" else 0


def fin_comptage(d):
    """Dernière valeur possible des lois à support fini, sinon None."""
    if d["loi"] == "binomiale":
        return d["n"]
    if d["loi"] == "hypergeometrique":
        return min(d["n"], d["K"])
    return None


def _loi_pk(d, k):
    loi = d["loi"]
    if loi == "poisson":
        lam = float(d["lambda"])
        return math.exp(-lam) * lam ** k / math.factorial(k)
    if loi == "hypergeometrique":
        N, K, n = d["N"], d["K"], d["n"]
        return math.comb(K, k) * math.comb(N - K, n - k) / math.comb(N, n) if 0 <= n - k <= N - K else 0.0
    p = _proba_val(d["p"])
    if loi == "geometrique":
        return (1 - p) ** (k - 1) * p
    if loi == "binomiale_negative":
        r = d["r"]
        return math.comb(k - 1, r - 1) * p ** r * (1 - p) ** (k - r) if k >= r else 0.0
    return math.comb(d["n"], k) * p ** k * (1 - p) ** (d["n"] - k)


def _loi_nom(d, lg):
    if d["loi"] == "poisson":
        return rf"\mathcal{{P}}({_nb(float(d['lambda']), lg, 'x')})"
    sep = r"\,;\," if lg == "fr" else ","
    if d["loi"] == "hypergeometrique":
        return rf"\mathcal{{H}}({d['N']}{sep}{d['K']}{sep}{d['n']})"
    p = str(d["p"]) if isinstance(d["p"], str) else _nb(float(d["p"]), lg, "P")
    if d["loi"] == "geometrique":
        return rf"\mathcal{{G}}({p})"
    if d["loi"] == "binomiale_negative":
        return rf"\mathcal{{BN}}({d['r']}{sep}{p})"
    return rf"\mathcal{{B}}({d['n']}{sep}{p})"


def _loi_esperance(d, lg):
    if d["loi"] == "poisson":
        v = float(d["lambda"])
        return v, rf"E(X)=\lambda={_nb(v, lg, 'x')}"
    if d["loi"] == "hypergeometrique":
        v = d["n"] * d["K"] / d["N"]
        egal = "=" if abs(round(v, 3) - v) < 1e-9 else r"\approx "
        return v, rf"E(X)=n\times\dfrac{{K}}{{N}}{egal}{_nb(round(v, 3), lg, 'x')}"
    p = _proba_val(d["p"])
    if d["loi"] == "binomiale_negative":
        v = d["r"] / p
        egal = "=" if abs(round(v, 3) - v) < 1e-9 else r"\approx "
        return v, rf"E(X)=\dfrac{{r}}{{p}}{egal}{_nb(round(v, 3), lg, 'x')}"
    if d["loi"] == "geometrique":
        v = 1 / p
        egal = "=" if abs(round(v, 3) - v) < 1e-9 else r"\approx "
        return v, rf"E(X)=\dfrac{{1}}{{p}}{egal}{_nb(round(v, 3), lg, 'x')}"
    v = d["n"] * p
    return v, rf"E(X)=n\times p={_nb(round(v, 4), lg, 'x')}"


def loi_comptage(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    debut = debut_comptage(d)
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
    if fin_comptage(d) is None:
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
    if loi in ("gamma", "beta"):
        if loi == "gamma":
            al, th = float(d["alpha"]), float(d["theta"])
            c = 1 / (math.gamma(al) * th ** al)
            f = lambda x: c * x ** (al - 1) * math.exp(-x / th) if x > 0 else 0.0
            sup, esp, haut = (0.0, math.inf), al * th, al * th + 12 * math.sqrt(al) * th
        else:
            a, b = float(d["a"]), float(d["b"])
            c = math.gamma(a + b) / (math.gamma(a) * math.gamma(b))
            f = lambda x: c * x ** (a - 1) * (1 - x) ** (b - 1) if 0 <= x <= 1 else 0.0
            sup, esp, haut = (0.0, 1.0), a / (a + b), 1.0

        def F(x):                              # Simpson sur [0, min(x, haut)]
            if x <= 0:
                return 0.0
            x = min(x, haut)
            n = 2000
            h = x / n
            s_ = f(0.0) + f(x) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n))
            return min(s_ * h / 3, 1.0)
        return f, F, sup, esp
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
    if loi == "gamma":
        al, th = d["alpha"], _nb(float(d["theta"]), lg, "x")
        a1 = al - 1
        xa = "" if a1 == 0 else "x" if a1 == 1 else f"x^{{{_nb(float(a1), lg, 'x')}}}"
        return (rf"f(x)=\dfrac{{{xa}\,e^{{-x/{th}}}}}{{\Gamma({_nb(float(al), lg, 'x')})\times {th}^{{{_nb(float(al), lg, 'x')}}}}}")
    if loi == "beta":
        a, b = d["a"], d["b"]
        pw = lambda base, e: "" if e == 0 else base if e == 1 else f"{base}^{{{_nb(float(e), lg, 'x')}}}"
        num = (pw("x", a - 1) + (r"\," if a - 1 and b - 1 else "") + pw("(1-x)", b - 1)) or "1"
        N = lambda v: _nb(float(v), lg, "x")
        return (rf"f(x)=\dfrac{{\Gamma({N(a + b)})}}{{\Gamma({N(a)})\times\Gamma({N(b)})}}\,{num}")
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
        elif loi == "gamma":
            defaut = max(esp + 4 * math.sqrt(float(d["alpha"])) * float(d["theta"]), bout * 1.3)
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
    if d["loi"] == "beta" and f(hi) == 0 and hi < xmax:
        courbe.add(mn.Line(o.px(X(hi), Y(0)), o.px(X(xmax), Y(0)), color=ALERTE, stroke_width=TRAIT))
    if d["loi"] == "uniforme" or (d["loi"] in ("puissance", "beta") and f(hi) > 0):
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
    nd_p = 4 if loi in ("gamma", "beta") and abs(round(val, 4) - val) < 1e-9 else 3
    exact = abs(round(val, nd_p) - val) < 1e-9
    txt += ("=" if exact else r"\approx ") + _nb(round(val, nd_p), lg, "P")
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


# ---------------------------------------------------------------- convolution : densité d'une somme
def _conv_loi(z):
    if z["loi"] == "uniforme":
        a, b = float(z["a"]), float(z["b"])
        return (lambda x: 1 / (b - a) if a <= x <= b else 0.0), a, b, b
    lam = float(z["lambda"])
    return (lambda x: lam * math.exp(-lam * x) if x >= 0 else 0.0), 0.0, math.inf, 4.5 / lam


def _conv_fs(fx, fy, lo, hi, s, n=400, ay=0.0, by=math.inf):
    """f_S(s) = intégrale de f_X(x) f_Y(s - x) dx, par Simpson sur l'intersection des supports (x dans [lo, hi]
    et s - x dans [ay, by]), où le produit est régulier."""
    a, b = max(lo, s - by), min(hi, s - ay)
    if b <= a:
        return 0.0
    h = (b - a) / n
    t = fx(a) * fy(s - a) + fx(b) * fy(s - b)
    t += sum((4 if i % 2 else 2) * fx(a + i * h) * fy(s - a - i * h) for i in range(1, n))
    return t * h / 3


def convolution(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    fx, ax, bx, vx = _conv_loi(d["x"])
    fy, ay, by, vy = _conv_loi(d["y"])
    s_lo, s_hi = ax + ay, vx + vy
    ss = [float(v) for v in d["s"]]
    xmin, xmax = min(0.0, ax, ay), s_hi * 1.02
    smin, smax = min(0.0, s_lo), s_hi * 1.02
    fs = lambda v: _conv_fs(fx, fy, ax, bx, v, ay=ay, by=by)            # noqa: E731
    gril = [s_lo + (s_hi - s_lo) * i / 160 for i in range(161)]
    fs_vals = [fs(v) for v in gril]
    xs_top = [xmin + (xmax - xmin) * i / 300 for i in range(301)]
    ymax_t = max(max(fx(x) for x in xs_top), max(fy(x) for x in xs_top)) * 1.25
    ymax_b = max(fs_vals) * 1.3
    mid = y0 + (y1 - y0) * 0.50
    Rt = Repere(o, x0 + 110, y0 + 40, x1 - 120, mid - 50)
    Rb = Repere(o, x0 + 110, mid + 40, x1 - 120, y1 - 50)
    Xt = lambda x: Rt.x0 + (x - xmin) / (xmax - xmin) * (Rt.x1 - Rt.x0)        # noqa: E731
    Yt = lambda v: Rt.y(v, 0, ymax_t)                                         # noqa: E731
    Xb = lambda v: Rb.x0 + (v - smin) / (smax - smin) * (Rb.x1 - Rb.x0)       # noqa: E731
    Yb = lambda v: Rb.y(v, 0, ymax_b)                                         # noqa: E731

    def grad(R, X, lo, hi, nom):
        g = mn.VGroup()
        p = pas_joli(hi - lo, 6)
        t = math.ceil(lo / p - 1e-9) * p
        while t <= hi + 1e-9:
            g.add(mn.Line(o.px(X(t), R.y1), o.px(X(t), R.y1 + 12), color=ENCRE, stroke_width=4))
            g.add(o.formule(_nbm(round(t, 6), lg), taille=28).move_to(o.px(X(t), R.y1 + 36)))
            t += p
        g.add(o.formule(nom, taille=32).move_to(o.px(R.x1 + 50, R.y1 + 36)))
        return g

    def courbe(f, xs, X, Y, couleur, larg=TRAIT):
        return mn.VMobject(color=couleur, stroke_width=larg).set_points_as_corners([o.px(X(x), Y(f(x))) for x in xs])

    axes = mn.VGroup(Rt.axes(), Rb.axes(), grad(Rt, Xt, xmin, xmax, "x"), grad(Rb, Xb, smin, smax, "s"))
    cx = courbe(fx, xs_top, Xt, Yt, BLEU)
    cy = courbe(fy, xs_top, Xt, Yt, "#2E8B57")
    lx = o.formule("f_X", taille=38, couleur=BLEU).move_to(o.px(Rt.x1 - 160, Rt.y0 + 10))
    ly = o.formule("f_Y", taille=38, couleur="#2E8B57").move_to(o.px(Rt.x1 - 60, Rt.y0 + 10))
    lb = o.formule("f_S", taille=38, couleur=ALERTE).move_to(o.px(Rb.x0 + 60, Rb.y0 + 6))
    st = mn.ValueTracker(ss[0])

    def miroir():
        v = st.get_value()
        return courbe(lambda x: fy(v - x), xs_top, Xt, Yt, ALERTE)

    def produit():
        v = st.get_value()
        pts = [o.px(Xt(x), Yt(fx(x) * fy(v - x))) for x in xs_top]
        return mn.Polygon(o.px(Xt(xmin), Yt(0)), *pts, o.px(Xt(xmax), Yt(0)), stroke_width=0,
                          fill_color=OR, fill_opacity=0.85)

    def repere_s():
        v = st.get_value()
        return mn.VGroup(mn.DashedLine(o.px(Xt(v), Rt.y1), o.px(Xt(v), Rt.y0), color=ALERTE, stroke_width=3),
                         o.formule("s", taille=30, couleur=ALERTE).move_to(o.px(Xt(v), Rt.y1 + 62)))

    def trace():
        v = st.get_value()
        pts = [o.px(Xb(u), Yb(w)) for u, w in zip(gril, fs_vals) if u <= v] + [o.px(Xb(v), Yb(fs(v)))]
        if len(pts) < 2:
            pts = pts * 2
        return mn.VMobject(color=ALERTE, stroke_width=TRAIT).set_points_as_corners(pts)

    def point():
        v = st.get_value()
        return mn.Dot(o.px(Xb(v), Yb(fs(v))), radius=o.lg_px(11), color=ALERTE)

    v0 = ss[0]
    val0 = fs(v0)
    eg = "=" if abs(round(val0, 3) - val0) < 1e-9 else r"\approx "
    s0 = _nbm(v0, lg)
    carte0 = o.carte(o.formule(rf"f_S({s0})=\int f_X(x)\times f_Y({s0}-x)\,dx{eg}{_nbm(round(val0, 3), lg)}",
                               taille=38), fond=OR, marge=12)
    carte0.move_to(o.px((Rb.x0 + Rb.x1) / 2 + 200, Rb.y0 + 40))
    o.dans_zone(carte0)
    etat = {}

    def e_lois():
        return o.Suite([[mn.Create(axes)], [mn.Create(cx), mn.FadeIn(lx)], [mn.Create(cy), mn.FadeIn(ly)]])

    def e_miroir():
        etat["m"] = mn.always_redraw(miroir)
        etat["p"] = mn.always_redraw(produit)
        etat["r"] = mn.always_redraw(repere_s)
        etat["t"] = mn.always_redraw(trace)
        etat["d"] = mn.always_redraw(point)
        autres = [[st.animate.set_value(v)] for v in ss[1:]]
        return o.Suite([[mn.FadeIn(etat["r"]), cy.animate.set_stroke(opacity=0.25), mn.FadeIn(etat["m"])],
                        [mn.FadeIn(etat["p"])], [mn.FadeIn(lb), mn.FadeIn(etat["d"]), mn.FadeIn(carte0, scale=1.1)]]
                       + autres)

    def e_balayage():
        etat["t"] = mn.always_redraw(trace)
        return o.Suite([[mn.FadeOut(carte0), st.animate.set_value(s_lo)], [mn.FadeIn(etat["t"])],
                        [st.animate(rate_func=mn.linear).set_value(s_hi)], 0.2])

    etapes = [e_lois, e_miroir, e_balayage]
    if d.get("formule"):
        cf = o.carte(o.formule(d["formule"], taille=42), fond=BLANC, marge=14)
        cf.move_to(o.px((Rb.x0 + Rb.x1) / 2 + 180, Rb.y0 + 40))
        o.dans_zone(cf)

        def e_formule():
            return [mn.FadeIn(cf, scale=1.1)]
        etapes.append(e_formule)
    return etapes


# ---------------------------------------------------------------- taux de panne, taux cumulé et survie
def _tp_h(tx, t):
    if tx["type"] == "constante":
        return float(tx["lambda"])
    if tx["type"] == "lineaire":
        return tx["a"] + tx["b"] * t
    if tx["type"] == "weibull":
        return tx["tau"] * t ** (tx["tau"] - 1) / tx["theta"] ** tx["tau"]
    for fin, v in zip(tx["bornes"], tx["valeurs"]):
        if t < fin:
            return float(v)
    return float(tx["valeurs"][-1])


def _tp_H(tx, t):
    """Même calcul que catalogue.taux_cumule (forme exacte)."""
    if tx["type"] == "constante":
        return tx["lambda"] * t
    if tx["type"] == "lineaire":
        return tx["a"] * t + tx["b"] * t * t / 2
    if tx["type"] == "weibull":
        return (t / tx["theta"]) ** tx["tau"]
    tot, deb = 0.0, 0.0
    for fin, v in zip(list(tx["bornes"]) + [math.inf], tx["valeurs"]):
        if t <= deb:
            break
        tot += v * (min(t, fin) - deb)
        deb = fin
    return tot


def _tp_val(v, lg, nd=4):
    r = round(v, nd)
    return ("=" if abs(r - v) < 1e-9 else r"\approx "), _nbm(r, lg)


def taux_panne(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    tx = d["taux"]
    ts = [float(v) for v in d["t"]]
    if "t_max" in d:
        tmax = float(d["t_max"])
    else:
        lo_, hi_ = 0.0, max(ts) * 1.2
        while _tp_H(tx, hi_) < 3.5 and hi_ < 1e6:
            hi_ *= 1.5
        for _ in range(60):
            mi = (lo_ + hi_) / 2
            lo_, hi_ = (mi, hi_) if _tp_H(tx, mi) < 3.5 else (lo_, mi)
        tmax = max(hi_, max(ts) * 1.2)
    paliers = tx["type"] == "paliers"
    ns = 300
    grille = [tmax * i / ns for i in range(ns + 1)]
    if paliers:
        for b in tx["bornes"]:
            if b < tmax:
                grille += [b - 1e-9, b]
        grille.sort()
    hs = [_tp_h(tx, t) for t in grille]
    hmax = max(hs) * 1.3
    mid = y0 + (y1 - y0) * 0.50
    Rt = Repere(o, x0 + 120, y0 + 40, x1 - 130, mid - 50)
    Rb = Repere(o, x0 + 120, mid + 40, x1 - 130, y1 - 50)
    X = lambda R, t: R.x0 + t / tmax * (R.x1 - R.x0)          # noqa: E731
    Yt = lambda v: Rt.y(v, 0, 1.15)                           # noqa: E731
    Yb = lambda v: Rb.y(v, 0, hmax)                           # noqa: E731

    def grad_x(R):
        g = mn.VGroup()
        p = pas_joli(tmax, 6)
        t = 0.0
        while t <= tmax + 1e-9:
            g.add(mn.Line(o.px(X(R, t), R.y1), o.px(X(R, t), R.y1 + 12), color=ENCRE, stroke_width=4))
            g.add(o.formule(_nbm(round(t, 6), lg), taille=28).move_to(o.px(X(R, t), R.y1 + 36)))
            t += p
        g.add(o.formule("t", taille=32).move_to(o.px(R.x1 + 50, R.y1 + 36)))
        return g

    def grad_y(R, Y, vmax, nom):
        g = mn.VGroup()
        p = pas_joli(vmax, 4)
        v = p
        while v <= vmax + 1e-9:
            g.add(mn.Line(o.px(R.x0 - 12, Y(v)), o.px(R.x0, Y(v)), color=ENCRE, stroke_width=4))
            g.add(o.formule(_nbm(round(v, 6), lg), taille=26).move_to(o.px(R.x0 - 60, Y(v))))
            v += p
        g.add(o.formule(nom, taille=36).move_to(o.px(R.x0 + 70, R.y0 + 4)))
        return g

    axes = mn.VGroup(Rt.axes(), Rb.axes(), grad_x(Rt), grad_x(Rb), grad_y(Rt, Yt, 1.0, "S(t)"),
                     grad_y(Rb, Yb, max(hs) * 1.1, "h(t)"))
    ch = mn.VMobject(color=BLEU, stroke_width=TRAIT).set_points_as_corners(
        [o.px(X(Rb, t), Yb(v)) for t, v in zip(grille, hs)])
    ut = mn.ValueTracker(0.0)

    def aire(a, b, couleur):
        pts = [o.px(X(Rb, t), Yb(v)) for t, v in zip(grille, hs) if a <= t <= b]
        if b > a:
            pts = [o.px(X(Rb, a), Yb(_tp_h(tx, a)))] + pts + [o.px(X(Rb, b), Yb(_tp_h(tx, min(b, tmax) - 1e-12)))]
        else:
            pts = [o.px(X(Rb, a), Yb(0))] * 2
        return mn.Polygon(o.px(X(Rb, a), Yb(0)), *pts, o.px(X(Rb, b), Yb(0)), stroke_width=0, fill_color=couleur,
                          fill_opacity=0.85)

    def aire_cumul():
        return aire(0.0, ut.get_value(), OR)

    def survie():
        u = ut.get_value()
        pts = [o.px(X(Rt, t), Yt(math.exp(-_tp_H(tx, t)))) for t in grille if t <= u] + \
              [o.px(X(Rt, u), Yt(math.exp(-_tp_H(tx, u))))]
        if len(pts) < 2:
            pts = pts * 2
        return mn.VMobject(color=ALERTE, stroke_width=TRAIT).set_points_as_corners(pts)

    def curseur():
        u = ut.get_value()
        return mn.VGroup(mn.DashedLine(o.px(X(Rb, u), Rb.y1), o.px(X(Rt, u), Rt.y0 + 20), color=GRIS, stroke_width=3),
                         mn.Dot(o.px(X(Rt, u), Yt(math.exp(-_tp_H(tx, u)))), radius=o.lg_px(10), color=ALERTE))

    t1 = ts[0]
    H1 = _tp_H(tx, t1)
    S1 = math.exp(-H1)
    st1 = _nbm(t1, lg)
    eg, vH = _tp_val(H1, lg)
    cH = o.carte(o.formule(rf"H({st1})=\int_0^{{{st1}}}h(t)\,dt{eg}{vH}", taille=38), fond=OR, marge=12)
    cH.move_to(o.px((Rb.x0 + Rb.x1) / 2 + 220, Rb.y0 + 30))
    o.dans_zone(cH)
    eg2, vS = _tp_val(S1, lg)
    cS = o.carte(o.formule(rf"S({st1})=e^{{-H({st1})}}{eg2}{vS}", taille=38), fond=BLANC, marge=12)
    cS.move_to(o.px((Rt.x0 + Rt.x1) / 2 + 240, Rt.y0 + 30))
    o.dans_zone(cS)
    etat = {}

    def e_taux():
        return o.Suite([[mn.Create(axes)], [mn.Create(ch)]])

    def e_cumul():
        etat["a"] = mn.always_redraw(aire_cumul)
        etat["c"] = mn.always_redraw(curseur)
        etat["s"] = mn.always_redraw(survie)
        return o.Suite([[mn.FadeIn(etat["a"]), mn.FadeIn(etat["c"]), mn.FadeIn(etat["s"])],
                        [ut.animate(rate_func=mn.linear).set_value(t1)], [mn.FadeIn(cH, scale=1.1)]])

    def e_survie():
        etat["s"].clear_updaters()
        reste = mn.VMobject(color=ALERTE, stroke_width=TRAIT).set_points_as_corners(
            [o.px(X(Rt, t), Yt(math.exp(-_tp_H(tx, t)))) for t in grille if t >= t1])
        return o.Suite([[mn.FadeIn(cS, scale=1.1)], [mn.Create(reste)]])

    etapes = [e_taux, e_cumul, e_survie]
    if len(ts) == 2:
        t2 = ts[1]
        dH = _tp_H(tx, t2) - H1
        st2 = _nbm(t2, lg)
        eg3, vC = _tp_val(math.exp(-dH), lg)
        cc = o.carte(o.formule(rf"P(T>{st2}\,|\,T>{st1})=e^{{-\int_{{{st1}}}^{{{st2}}}h(t)\,dt}}{eg3}{vC}",
                               taille=38), fond=OR, marge=12)
        cc.move_to(o.px((Rb.x0 + Rb.x1) / 2 + 200, Rb.y0 + 30))
        o.dans_zone(cc)
        S2 = math.exp(-_tp_H(tx, t2))

        def e_cond():
            a2 = aire(t1, t2, ALERTE)
            m = mn.VGroup(*[mn.DashedLine(o.px(X(Rt, t), Rt.y1), o.px(X(Rt, t), Yt(v)), color=ALERTE, stroke_width=3)
                            for t, v in ((t1, S1), (t2, S2))])
            return o.Suite([[mn.FadeOut(cH), mn.FadeOut(etat["a"]), mn.FadeOut(etat["c"])],
                            [mn.FadeIn(a2), mn.Create(m)], [mn.FadeIn(cc, scale=1.1)]])
        etapes.append(e_cond)
    return etapes


ANIMATIONS = {f.__name__: f for f in (axe_tronque, double_echelle, surface, puissances_10, somme, ecarts_moyenne,
                                       fraction_grille, histogramme, evenements, deux_des, frequence, arbre_choix,
                                       cases_choix, venn, anniversaires, tableau_croise, arbre_proba, loi_discrete,
                                       binomiale_arbre, loi_comptage, densite_aire, loi_jointe, somme_iid,
                                       esperance_totale, repartition, fgm, integrale_double, ordre, paiement,
                                       portefeuille, croissance, actualisation, fractionnement, perpetuite,
                                       amortissement, prix_rendement, arbre_bayes, binomiale_poisson,
                                       mediane_moyenne, densite_survie, grands_nombres, convolution,
                                       taux_panne)}
