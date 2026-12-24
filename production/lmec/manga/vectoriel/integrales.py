"""Animations de la vidéo 7 du Parcours mathématiques (intégrale, primitive, théorème fondamental de l'analyse).

Fonctions polynomiales seulement (`coefs` : [c0, c1, c2…] pour c0 + c1 x + c2 x² + …) : aires et valeurs moyennes sont
calculées exactement avec des fractions, jamais saisies dans la fiche. Chargé par animations.py ; les données sont
contrôlées dans catalogue_integrales.py."""
from __future__ import annotations

from fractions import Fraction

from animations import _Trace, _nb, mots
from rendu_manim import ALERTE, BLEU, ENCRE, GRIS, OR

BLEU_CLAIR, OR_CLAIR, ALERTE_CLAIR = "#BFD6E8", "#FBDF9F", "#F7C4A0"      # teintes opaques (un aplat transparent grise)


def _f(coefs):
    c = [Fraction(str(k)) for k in coefs]
    return lambda x: sum(k * Fraction(str(x)) ** i for i, k in enumerate(c))


def _primitive(coefs):
    """Coefficients de la primitive nulle en 0."""
    return [Fraction(0)] + [Fraction(str(k)) / (i + 1) for i, k in enumerate(coefs)]


def _aire(coefs, a, b) -> Fraction:
    g = _primitive(coefs)
    val = lambda x: sum(k * Fraction(str(x)) ** i for i, k in enumerate(g))      # noqa: E731
    return val(b) - val(a)


def _val(v, lg: str) -> str:
    """Valeur exacte en mathtext : entier, décimal court, sinon fraction."""
    v = Fraction(v)
    if v.denominator in (1, 2, 4, 5, 10):
        return _nb(float(v), lg)
    s = "-" if v < 0 else ""
    return rf"{s}\dfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _dec(v, lg: str, n: int = 3) -> str:
    s = f"{float(v):.{n}f}"
    return s.replace(".", "{,}") if lg == "fr" else s


class _Repere(_Trace):
    """Repère de _Trace pour une fonction quelconque : courbe, surface sous la courbe, rectangles."""

    def trace(self, f, u, v, couleur=BLEU, ep=10, n=240):
        mn = self.o.mn
        pts = [self.p(u + (v - u) * k / n, float(f(u + (v - u) * k / n))) for k in range(n + 1)]
        return mn.VMobject(color=couleur, stroke_width=ep).set_points_as_corners(pts).set_z_index(3)

    def surface(self, f, u, v, couleur=BLEU_CLAIR, n=120):
        """Surface entre la courbe et l'axe des abscisses, de u à v (teinte opaque)."""
        mn = self.o.mn
        xs = [u + (v - u) * k / n for k in range(n + 1)]
        pts = [self.p(u, 0)] + [self.p(x, float(f(x))) for x in xs] + [self.p(v, 0)]
        return mn.Polygon(*pts, stroke_width=0, fill_color=couleur, fill_opacity=1).set_z_index(-2)

    def rectangle(self, u, v, bas, haut, couleur, z=-1, ep=3):
        mn = self.o.mn
        return mn.Polygon(self.p(u, bas), self.p(v, bas), self.p(v, haut), self.p(u, haut), color=ENCRE, stroke_width=ep,
                          fill_color=couleur, fill_opacity=1).set_z_index(z)


def _colonne(o, T, items, x1, marge=70):
    """Formules et textes empilés à droite du repère, réduits à la largeur de la colonne."""
    lim = o.lg_px(x1 - T.x1 - marge - 90)
    for m in items:
        if m.width > lim:
            m.scale_to_fit_width(lim)
    return (T.x1 + marge + 20 + x1) / 2


def rectangles_integrale(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    a, b, ns = d["a"], d["b"], d["n"]
    f = _f(d["coefs"])
    T = _Repere(o, d, x0 + 130, y0 + 90, x0 + (x1 - x0) * 0.54, y1 - 80)
    axes, grad = T.axes()
    courbe = T.trace(f, a, b)
    fond = T.surface(f, a, b)
    exact = _aire(d["coefs"], a, b)

    def sommes(n):
        h = Fraction(str(b - a)) / n
        v = [f(Fraction(str(a)) + h * k) for k in range(n + 1)]
        bas = [min(p, q) for p, q in zip(v, v[1:])]
        haut = [max(p, q) for p, q in zip(v, v[1:])]
        return h, bas, haut

    def rects(n):
        h, bas, haut = sommes(n)
        ep = 3 if n <= 16 else 1
        g1, g2 = mn.VGroup(), mn.VGroup()
        for k in range(n):
            u, v = float(a + k * h), float(a + (k + 1) * h)
            if bas[k]:
                g1.add(T.rectangle(u, v, 0, float(bas[k]), BLEU_CLAIR, ep=ep))
            g2.add(T.rectangle(u, v, float(bas[k]), float(haut[k]), OR, ep=ep))
        return g1, g2

    cxd = (T.x1 + 60 + x1) / 2
    xs = [cxd - 250, cxd - 20, cxd + 240]
    pas = 92
    ytab = y0 + 190
    tete = mn.VGroup(*[o.texte(t, 36, c).move_to(o.px(x, ytab)) for t, x, c in zip(
        (mots(lg, "tranches", "slices"), mots(lg, "par-dessous", "from below"), mots(lg, "par-dessus", "from above")),
        xs, (ENCRE, BLEU, ALERTE))])
    trait = mn.Line(o.px(xs[0] - 90, ytab + 38), o.px(xs[2] + 110, ytab + 38), color=ENCRE, stroke_width=4)
    lignes = []
    for i, n in enumerate(ns):
        h, bas, haut = sommes(n)
        yl = ytab + pas * (i + 1)
        lignes.append(mn.VGroup(o.formule(str(n), taille=60).move_to(o.px(xs[0], yl)),
                                o.formule(_dec(sum(bas) * h, lg), taille=60, couleur=BLEU).move_to(o.px(xs[1], yl)),
                                o.formule(_dec(sum(haut) * h, lg), taille=60, couleur=ALERTE).move_to(o.px(xs[2], yl))))
    titre = o.formule(d["tex"], taille=66).move_to(o.px(cxd, y0 + 95))
    appr = "" if exact.denominator in (1, 2, 4, 5, 10) else rf"\approx {_dec(exact, lg)}"
    fin = o.carte(o.formule(rf"\int_{{{_nb(a, lg)}}}^{{{_nb(b, lg)}}}{d['nom']}\,dx={_val(exact, lg)}{appr}", taille=76), fond=OR)
    _colonne(o, T, [titre, fin], x1)
    fin.move_to(o.px(cxd, min(y1 - 100, ytab + pas * (len(ns) + 1) + 70)))
    etat = {}

    def e1():
        return o.Suite([[mn.Create(axes), mn.FadeIn(grad)], [mn.Create(courbe), mn.Write(titre)], [mn.FadeIn(fond)], 0.5])

    def etape(i):
        g1, g2 = rects(ns[i])
        avant = etat.get("r")
        etat["r"] = (g1, g2)
        if avant is None:
            return o.Suite([[mn.FadeOut(fond), mn.LaggedStartMap(mn.FadeIn, g1, lag_ratio=0.2), mn.FadeIn(tete), mn.Create(trait)],
                            [mn.LaggedStartMap(mn.FadeIn, g2, lag_ratio=0.2)], [mn.Write(lignes[i])], 0.6])
        return o.Suite([[mn.FadeOut(avant[0]), mn.FadeOut(avant[1]), mn.FadeIn(g1), mn.FadeIn(g2)], [mn.Write(lignes[i])], 0.6])

    def e_fin():
        g1, g2 = etat["r"]
        lisse = T.surface(f, a, b)
        return o.Suite([[mn.FadeOut(g1), mn.FadeOut(g2), mn.FadeIn(lisse)], [mn.FadeIn(fin, scale=1.2)], 0.8])
    return [e1] + [lambda i=i: etape(i) for i in range(len(ns))] + [e_fin]


def aire_signee(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    a, b, c = d["a"], d["b"], d["zero"]
    f = _f(d["coefs"])
    T = _Repere(o, d, x0 + 130, y0 + 90, x0 + (x1 - x0) * 0.60, y1 - 60)
    axes, grad = T.axes(d.get("nom_x", ""), d.get("nom_y", ""))
    courbe = T.trace(f, a, b)
    parts, cartes = [], []
    for u, v in ((a, c), (c, b)):
        s = _aire(d["coefs"], u, v)
        pos = s > 0
        g = T.surface(f, u, v, BLEU_CLAIR if pos else ALERTE_CLAIR)
        xm = u + (v - u) * (1 / 3 if u == a else 2 / 3)
        etiq = o.formule(("+" if pos else "-") + _val(abs(s), lg), taille=74, couleur=BLEU if pos else ALERTE)
        etiq.move_to(T.p(xm, float(f(xm)) * 0.42)).set_z_index(5)
        parts.append((g, etiq))
        txt = mots(lg, "Au-dessus de l'axe : compté en plus", "Above the axis: counted as plus") if pos else \
            mots(lg, "Au-dessous de l'axe : compté en moins", "Below the axis: counted as minus")
        cartes.append(mn.VGroup(o.texte(txt, 34, BLEU if pos else ALERTE),
                                o.formule(rf"\int_{{{_nb(u, lg)}}}^{{{_nb(v, lg)}}}f(x)\,dx={_val(s, lg)}", taille=66))
                      .arrange(mn.DOWN, buff=o.lg_px(20)))
    t = _aire(d["coefs"], a, b)
    s1, s2 = _aire(d["coefs"], a, c), _aire(d["coefs"], c, b)
    titre = o.formule(d["tex"], taille=66)
    fin = o.carte(o.formule(rf"\int_{{{_nb(a, lg)}}}^{{{_nb(b, lg)}}}f(x)\,dx={_val(s1, lg)}{'-' if s2 < 0 else '+'}{_val(abs(s2), lg)}"
                            rf"={_val(t, lg)}", taille=72), fond=OR)
    cxd = _colonne(o, T, [titre, *cartes, fin], x1, 60)
    for i, m in enumerate((titre, cartes[0], cartes[1], fin)):
        m.move_to(o.px(cxd, y0 + (y1 - y0) * (0.12, 0.34, 0.60, 0.85)[i]))

    def partie(i):
        g, etiq = parts[i]
        return o.Suite([[mn.FadeIn(g)], [mn.FadeIn(etiq, scale=1.4), mn.FadeIn(cartes[i])], 0.8])
    return [lambda: o.Suite([[mn.Create(axes), mn.FadeIn(grad)], [mn.Create(courbe), mn.Write(titre)], 0.4]),
            lambda: partie(0), lambda: partie(1), lambda: o.Suite([[mn.FadeIn(fin, scale=1.2)], 0.8])]


def famille_primitives(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    g = [Fraction(str(c)) for c in _primitive(d["coefs"])]
    F = lambda x: float(sum(k * Fraction(str(x)) ** i for i, k in enumerate(g)))      # noqa: E731
    f = _f(d["coefs"])
    T = _Repere(o, d, x0 + 110, y0 + 80, x0 + (x1 - x0) * 0.56, y1 - 60)
    axes, grad = T.axes()
    cs, xt = d["constantes"], d["x_tangente"]
    ymax, ymin = d["y"]["max"], d["y"]["min"]

    def bornes(c):
        """Plus grand intervalle du repère, autour de 0, où F + c reste dans le cadre."""
        n = 400
        xs = [d["x"]["min"] + (d["x"]["max"] - d["x"]["min"]) * k / n for k in range(n + 1)]
        ok = [x for x in xs if ymin <= F(x) + c <= ymax]
        return ok[0], ok[-1]

    def courbe(c, couleur=BLEU, ep=9):
        u, v = bornes(c)
        return T.trace(lambda x: F(x) + c, u, v, couleur, ep)
    couleurs = [BLEU, OR, ALERTE, ENCRE]
    courbes = [courbe(c, couleurs[i % 4]) for i, c in enumerate(cs)]
    noms = []
    for i, c in enumerate(cs):
        t = o.formule("C=" + _nb(c, lg), taille=48, couleur=ENCRE)
        noms.append(t.move_to(T.p(0, F(0) + c) + o.lg_px(1) * (mn.RIGHT * 95 + mn.DOWN * 34)).set_z_index(5))
    pente = float(f(xt))

    def tangente(c, demi=0.8):
        y = F(xt) + c
        k = demi / (1 + pente ** 2 * ((T.y1 - T.y0) / (ymax - ymin) / ((T.x1 - T.x0) / (d["x"]["max"] - d["x"]["min"]))) ** 2) ** 0.5
        return mn.Line(T.p(xt - k, y - k * pente), T.p(xt + k, y + k * pente), color=ENCRE, stroke_width=7).set_z_index(4)
    tangentes = [mn.VGroup(tangente(c), T.point(xt, F(xt) + c, r=11)) for c in cs]
    vert = mn.DashedLine(T.p(xt, ymin), T.p(xt, ymax), color=GRIS, stroke_width=5).set_z_index(-1)
    k0 = d["condition"]                                   # F(0) = condition choisit une seule courbe
    choisie = cs.index(k0)
    l1 = o.formule(d["tex"], taille=66)
    l2 = o.formule(d["tex_primitives"], taille=72)
    l3 = mn.VGroup(o.texte(mots(lg, f"En x = {xt} : même pente partout", f"At x = {xt}: same slope everywhere"), 36),
                   o.formule(rf"F'({_nb(xt, lg)})=f({_nb(xt, lg)})={_nb(pente, lg)}", taille=62)).arrange(mn.DOWN, buff=o.lg_px(16))
    l4 = o.carte(mn.VGroup(o.texte(mots(lg, "Une condition choisit la constante", "One condition selects the constant"), 34),
                           o.formule(rf"F(0)={_nb(k0, lg)}\ \Rightarrow\ C={_nb(k0, lg)}", taille=66)).arrange(mn.DOWN, buff=o.lg_px(16)),
                 fond=OR)
    cxd = _colonne(o, T, [l1, l2, l3, l4], x1)
    for i, m in enumerate((l1, l2, l3, l4)):
        m.move_to(o.px(cxd, y0 + (y1 - y0) * (0.12, 0.30, 0.53, 0.81)[i]))

    def e1():
        return o.Suite([[mn.Create(axes), mn.FadeIn(grad)], [mn.Create(courbes[0]), mn.Write(l1)], [mn.FadeIn(noms[0])], 0.4])

    def e2():
        s = []
        for i in range(1, len(cs)):
            depart = courbes[0].copy()
            s.append([mn.Transform(depart, courbes[i]), mn.FadeIn(noms[i])])
            courbes[i] = depart
        return o.Suite(s + [[mn.Write(l2)], 0.5])

    def e3():
        return o.Suite([[mn.Create(vert)], [mn.Create(t) for t in tangentes], [mn.FadeIn(l3)], 0.6])

    def e4():
        autres = [courbes[i].animate.set_stroke(GRIS, 4) for i in range(len(cs)) if i != choisie]
        return o.Suite([autres + [mn.FadeOut(vert), *[mn.FadeOut(t) for t in tangentes]],
                        [mn.GrowFromCenter(T.point(0, F(0) + k0)), mn.FadeIn(l4, scale=1.15)], 0.8])
    return [e1, e2, e3, e4]


def aire_accumulee(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    a, b, xt, z = d["a"], d["b"], d["x_tangente"], d["zero"]
    f, coefs = _f(d["coefs"]), d["coefs"]
    A = lambda x: float(_aire(coefs, a, x))                                            # noqa: E731
    xm = x0 + (x1 - x0) * 0.56
    ymi = y0 + (y1 - y0) * 0.52
    H = _Repere(o, d, x0 + 120, y0 + 60, xm, ymi - 62)
    B = _Repere(o, {"x": d["x"], "y": d["y_aire"]}, x0 + 120, ymi + 62, xm, y1 - 62)
    ah, gh = H.axes()
    ab, gb = B.axes()
    ch = H.trace(f, a, b)
    x = mn.ValueTracker(float(a) + 1e-3)

    def surf():
        v = x.get_value()
        g = mn.VGroup(H.surface(f, a, min(v, z)))
        if v > z + 1e-3:
            g.add(H.surface(f, z, v, ALERTE_CLAIR))
        return g
    aire = mn.always_redraw(surf)
    trace = mn.always_redraw(lambda: B.trace(A, a, x.get_value(), ALERTE, 10, 120))
    guide = mn.always_redraw(lambda: mn.DashedLine(H.p(x.get_value(), d["y"]["max"]), B.p(x.get_value(), d["y_aire"]["min"]),
                                                   color=GRIS, stroke_width=4).set_z_index(-1))
    point = mn.always_redraw(lambda: B.point(x.get_value(), A(x.get_value()), ENCRE, 13))
    nh = o.formule("f(x)", taille=50, couleur=BLEU).move_to(o.px(xm - 40, y0 + 62))
    nb = o.formule("A(x)", taille=50, couleur=ALERTE).move_to(o.px(xm - 40, ymi + 62))
    l1 = mn.VGroup(o.formule(d["tex"], taille=60),
                   o.formule(rf"A(x)=\int_{{{_nb(a, lg)}}}^{{x}}f(t)\,dt", taille=66)).arrange(mn.DOWN, buff=o.lg_px(24))
    hauteur = float(f(xt))
    l2 = mn.VGroup(o.texte(mots(lg, f"En x = {xt}", f"At x = {xt}"), 36),
                   o.texte(mots(lg, f"hauteur de f : {hauteur:g}", f"height of f: {hauteur:g}"), 36, BLEU),
                   o.texte(mots(lg, f"pente de A : {hauteur:g}", f"slope of A: {hauteur:g}"), 36, ALERTE)).arrange(mn.DOWN, buff=o.lg_px(14))
    l3 = mn.VGroup(o.texte(mots(lg, "f positive : A monte", "f positive: A goes up"), 36, BLEU),
                   o.texte(mots(lg, "f nulle : A est au sommet", "f zero: A is at its top"), 36),
                   o.texte(mots(lg, "f négative : A descend", "f negative: A goes down"), 36, ALERTE)).arrange(mn.DOWN, buff=o.lg_px(14))
    l4 = o.carte(o.formule("A'(x)=f(x)", taille=86), fond=OR)
    cxd = _colonne(o, H, [l1, l2, l3, l4], x1)
    for i, m in enumerate((l1, l2, l3, l4)):
        m.move_to(o.px(cxd, y0 + (y1 - y0) * (0.15, 0.40, 0.64, 0.87)[i]))
    e = 0.62
    tg = mn.Line(B.p(xt - e, A(xt) - e * hauteur), B.p(xt + e, A(xt) + e * hauteur), color=ENCRE, stroke_width=8).set_z_index(6)
    bar = mn.DoubleArrow(H.p(xt, 0), H.p(xt, hauteur), color=ENCRE, stroke_width=7, buff=0, tip_length=o.lg_px(20)).set_z_index(6)

    def e1():
        return o.Suite([[mn.Create(ah), mn.FadeIn(gh)], [mn.Create(ch), mn.FadeIn(nh)], [mn.Create(ab), mn.FadeIn(gb), mn.FadeIn(nb)],
                        [mn.Write(l1)], 0.3])

    def e2():
        o.scene.add(aire, guide, trace, point)
        return o.Suite([[x.animate(rate_func=mn.smooth).set_value(float(xt))], [x.animate(run_time=1).set_value(float(xt))]])

    def e3():
        return o.Suite([[mn.GrowFromCenter(bar)], [mn.Create(tg)], [mn.FadeIn(l2)], 0.8])

    def e4():
        lent = lambda v: [x.animate(rate_func=mn.smooth).set_value(float(v))]          # noqa: E731
        return o.Suite([[mn.FadeOut(bar), mn.FadeOut(tg), mn.FadeIn(l3[0])], lent(z), [mn.FadeIn(l3[1])], lent(b), [mn.FadeIn(l3[2])], 0.3])

    def e5():
        return o.Suite([[mn.FadeIn(l4, scale=1.25)], 0.8])
    return [e1, e2, e3, e4, e5]


def valeur_moyenne(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    a, b = d["a"], d["b"]
    f = _f(d["coefs"])
    T = _Repere(o, d, x0 + 160, y0 + 110, x0 + (x1 - x0) * 0.58, y1 - 70)
    axes, grad = T.axes(d.get("nom_x", ""), d.get("nom_y", ""))
    aire = _aire(d["coefs"], a, b)
    m = aire / Fraction(str(b - a))
    courbe = T.trace(f, a, b)
    s0 = T.surface(f, a, b)
    n = 121                                              # même nombre de sommets : la surface se déforme en rectangle
    xs = [a + (b - a) * k / (n - 1) for k in range(n)]
    s1 = mn.Polygon(T.p(a, 0), *[T.p(x, float(m)) for x in xs], T.p(b, 0), stroke_width=0, fill_color=OR_CLAIR,
                    fill_opacity=1).set_z_index(-2)
    ligne = mn.Line(T.p(a, float(m)), T.p(b, float(m)), color=ALERTE, stroke_width=9).set_z_index(4)
    var = d.get("variable", "x")
    l1 = o.formule(d["tex"], taille=66)
    l2 = o.formule(rf"\int_{{{_nb(a, lg)}}}^{{{_nb(b, lg)}}}f({var})\,d{var}={_val(aire, lg)}", taille=70)
    l3 = mn.VGroup(o.texte(mots(lg, "Même aire, hauteur constante", "Same area, constant height"), 36),
                   o.formule(rf"m\times({_nb(b, lg)}-{_nb(a, lg)})={_val(aire, lg)}", taille=66)).arrange(mn.DOWN, buff=o.lg_px(18))
    unite = d.get("unite")
    l4 = mn.VGroup(o.formule(rf"m=\dfrac{{{_val(aire, lg)}}}{{{_nb(b - a, lg)}}}={_val(m, lg)}", taille=84))
    if unite:
        l4.add(o.texte(unite, 38))
    l4.arrange(mn.DOWN, buff=o.lg_px(16))
    l4 = o.carte(l4, fond=OR)
    cxd = _colonne(o, T, [l1, l2, l3, l4], x1, 60)
    for i, q in enumerate((l1, l2, l3, l4)):
        q.move_to(o.px(cxd, y0 + (y1 - y0) * (0.12, 0.33, 0.55, 0.82)[i]))

    def e3():
        return o.Suite([[mn.Transform(s0, s1)], [mn.Create(ligne)], [mn.FadeIn(l3)], 0.6])
    return [lambda: o.Suite([[mn.Create(axes), mn.FadeIn(grad)], [mn.Create(courbe), mn.Write(l1)], 0.4]),
            lambda: o.Suite([[mn.FadeIn(s0)], [mn.Write(l2)], 0.6]), e3,
            lambda: o.Suite([[mn.FadeIn(l4, scale=1.2)], 0.8])]


INTEGRALES = {f.__name__: f for f in (rectangles_integrale, aire_signee, famille_primitives, aire_accumulee, valeur_moyenne)}
