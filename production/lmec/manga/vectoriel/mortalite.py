"""Animations vectorielles de la mortalité (côté Manim) : courbe des survivants d'une table et probabilité de survie lue
comme un rapport de deux hauteurs, force de mortalité de Makeham, espérance de vie vue comme une somme de barres puis
comme une aire. Mêmes règles et mêmes outils qu'animations.py, qui enregistre ces animations à la fin."""
from __future__ import annotations

import math

from animations import TRAIT, Repere, fmt, mots, pas_joli
from rendu_manim import ALERTE, BLANC, BLEU, ENCRE, GRIS, OR


def _num(v, lg, dec):
    """Nombre écrit dans une formule mathtext (virgule et espace fine en français)."""
    return fmt(v, lg, dec).replace(",", "{,}").replace(" ", r"\,")


def _ajuste(o, m, larg):
    if m.width > o.lg_px(larg):
        m.scale(o.lg_px(larg) / m.width)
    return m


def _graduer_x(o, R, lo, hi, pas, X, lg, taille=24):
    mn = o.mn
    g = mn.VGroup()
    k = 0
    while lo + k * pas <= hi + 1e-9:
        v = lo + k * pas
        g.add(mn.Line(o.px(X(v), R.y1), o.px(X(v), R.y1 + 13), color=ENCRE, stroke_width=4))
        g.add(o.texte(fmt(v, lg, 0), taille).move_to(o.px(X(v), R.y1 + 36)))
        k += 1
    return g


def _makeham_l(d):
    k, s, g, c = (float(d[n]) for n in ("k", "s", "g", "c"))
    return lambda x: k * s ** x * g ** (c ** x)


def table_survie(o, d):
    """Courbe des survivants l(x) d'une table de Makeham écrite l(x) = k × s^x × g^(c^x), de 0 à `omega` ; deux
    hauteurs l(x) et l(x + t) aux âges `age` et `age` + `duree` ; leur rapport, la probabilité de survie ; l'écart des
    deux hauteurs, les décès, et la probabilité de décès. Étapes : courbe ; deux âges ; survie ; décès."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    l = _makeham_l(d)
    om, a, t = int(d["omega"]), int(d["age"]), int(d["duree"])
    la, lb = l(a), l(a + t)
    p = lb / la
    W = x1 - x0
    xg = x0 + 0.6 * W
    R = Repere(o, x0 + 120, y0 + 70, xg - 30, y1 - 110)
    l0 = l(0)

    def X(v):
        return R.x0 + v / om * (R.x1 - R.x0)

    def Y(v):
        return R.y(v, 0, l0 * 1.05)

    pas_x = 20 if om > 80 else 10
    gx = _graduer_x(o, R, 0, pas_x * (om // pas_x), pas_x, X, lg)
    gx.add(o.texte(mots(lg, "âge x", "age x"), 26, GRIS).move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 80)))
    gy = mn.VGroup()
    for v in (0, 250000, 500000, 750000, 1000000):
        if v <= l0 * 1.05:
            yy = Y(v)
            gy.add(mn.Line(o.px(R.x0, yy), o.px(R.x0 - 14, yy), color=ENCRE, stroke_width=4))
            tt = o.texte(fmt(v / 1000, lg, 0), 24)
            tt.move_to(o.px(R.x0 - 26, yy)).shift(mn.LEFT * tt.width / 2)
            gy.add(tt)
    gy.add(o.texte(mots(lg, "survivants (milliers)", "survivors (thousands)"), 24, GRIS)
           .move_to(o.px(R.x0 + 150, R.y0 - 40)))
    pts = [om * i / 200 for i in range(201)]
    courbe = mn.VMobject(color=BLEU, stroke_width=TRAIT).set_points_as_corners([o.px(X(v), Y(l(v))) for v in pts])
    e_l = o.formule(r"l_{x}", taille=64, couleur=BLEU)
    e_l.move_to(o.px(X(om * 0.2), Y(l(om * 0.2)) - 40))
    ba = mn.Line(o.px(X(a), R.y1), o.px(X(a), Y(la)), color=ENCRE, stroke_width=TRAIT + 2)
    bb = mn.Line(o.px(X(a + t), R.y1), o.px(X(a + t), Y(lb)), color=OR, stroke_width=TRAIT + 2)
    ta = o.formule(rf"l_{{{a}}}={_num(la, lg, 0)}", taille=48)
    ta.next_to(mn.Dot(o.px(X(a), Y(la))), mn.UP + mn.LEFT, buff=o.lg_px(8))
    tb = o.formule(rf"l_{{{a + t}}}={_num(lb, lg, 0)}", taille=48, couleur=OR)
    tb.next_to(mn.Dot(o.px(X(a + t), Y(lb))), mn.UP + mn.RIGHT, buff=o.lg_px(8))
    pa = mn.Dot(o.px(X(a), Y(la)), radius=o.lg_px(9), color=ENCRE)
    pb = mn.Dot(o.px(X(a + t), Y(lb)), radius=o.lg_px(9), color=OR)
    morts = mn.Line(o.px(X(a + t), Y(lb)), o.px(X(a + t), Y(la)), color=ALERTE, stroke_width=TRAIT + 4)
    repere = mn.DashedLine(o.px(X(a), Y(la)), o.px(X(a + t), Y(la)), color=GRIS, stroke_width=3)
    xc = xg + (x1 - xg) / 2
    lr = x1 - xg - 30
    f1 = _ajuste(o, o.formule(rf"{{}}_{{{t}}}p_{{{a}}}=\dfrac{{l_{{{a + t}}}}}{{l_{{{a}}}}}", taille=84), lr)
    f2 = _ajuste(o, o.formule(rf"=\dfrac{{{_num(lb, lg, 0)}}}{{{_num(la, lg, 0)}}}={_num(p, lg, 4)}", taille=66,
                              couleur=OR), lr)
    f3 = _ajuste(o, o.formule(rf"{{}}_{{{t}}}q_{{{a}}}=1-{_num(p, lg, 4)}={_num(1 - p, lg, 4)}", taille=66,
                              couleur=ALERTE), lr)
    morts_n = round(la) - round(lb)
    f4 = _ajuste(o, o.texte(mots(lg, f"{fmt(morts_n, lg, 0)} décès entre {a} et {a + t} ans",
                                 f"{fmt(morts_n, lg, 0)} deaths between {a} and {a + t}"), 36, ALERTE), lr)
    for m, fr_ in ((f1, 0.2), (f2, 0.4), (f3, 0.62), (f4, 0.76)):
        m.move_to(o.px(xc, y0 + fr_ * (y1 - y0)))
    for m in (f1, f2, f3, f4, e_l, ta, tb):
        o.dans_zone(m)

    def e_courbe():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gx), mn.FadeIn(gy)], [mn.Create(courbe), mn.Write(e_l)]])

    def e_ages():
        return o.Suite([[mn.Create(ba), mn.FadeIn(pa), mn.Write(ta)], [mn.Create(bb), mn.FadeIn(pb), mn.Write(tb)]])

    def e_survie():
        return o.Suite([[mn.Write(f1)], [mn.Write(f2)], [mn.Indicate(bb, color=OR)]])

    def e_deces():
        return o.Suite([[mn.Create(repere), mn.Create(morts)], [mn.Write(f3)], [mn.FadeIn(f4)], 0.5])

    return [e_courbe, e_ages, e_survie, e_deces]


def force_mortalite(o, d):
    """Force de mortalité de Makeham μ(x) = A + B × c^x entre `xmin` et `xmax` : la courbe ; la constante A en
    pointillé (mortalité qui ne dépend pas de l'âge) ; la partie liée à l'âge qui double tous les ln 2 ÷ ln c ans,
    flèches à l'appui ; les lectures aux âges `ages`. Étapes : courbe ; constante ; doublement ; lectures."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    A, B, c = float(d["A"]), float(d["B"]), float(d["c"])
    xa, xb = int(d.get("xmin", 20)), int(d["xmax"])
    ages = [int(v) for v in d["ages"]]

    def mu(v):
        return A + B * c ** v

    hi = mu(xb) * 1.08
    pas = pas_joli(hi, 4)
    hi = pas * math.ceil(hi / pas)
    W = x1 - x0
    xg = x0 + 0.6 * W
    R = Repere(o, x0 + 120, y0 + 70, xg - 30, y1 - 110)

    def X(v):
        return R.x0 + (v - xa) / (xb - xa) * (R.x1 - R.x0)

    def Y(v):
        return R.y(v, 0, hi)

    gx = _graduer_x(o, R, xa, xb, 10, X, lg)
    gx.add(o.texte(mots(lg, "âge x", "age x"), 26, GRIS).move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 80)))
    dec = max(0, -int(math.floor(math.log10(pas))))
    gy = R.graduation(0, hi, pas, lg, dec=dec, taille=24)
    pts = [xa + (xb - xa) * i / 160 for i in range(161)]
    courbe = mn.VMobject(color=BLEU, stroke_width=TRAIT).set_points_as_corners([o.px(X(v), Y(mu(v))) for v in pts])
    e_mu = o.formule(r"\mu_{x}=A+B\times c^{x}", taille=60, couleur=BLEU)
    e_mu.move_to(o.px(X(xa + 0.3 * (xb - xa)), Y(hi * 0.55)))
    cst = mn.DashedLine(o.px(X(xa), Y(A)), o.px(X(xb), Y(A)), color=GRIS, stroke_width=5)
    e_a = o.texte(mots(lg, "A : accidents, à tout âge", "A: accidents, at any age"), 30, GRIS)
    e_a.move_to(o.px(X(xa) + 30, Y(A) - 70)).shift(mn.RIGHT * e_a.width / 2)
    dbl = math.log(2) / math.log(c)
    # trois doublements successifs de la partie B × c^x, qui finissent à xmax
    fl = mn.VGroup()
    v = xb - 3 * dbl
    for _ in range(3):
        a0, a1 = v, v + dbl
        fl.add(mn.Line(o.px(X(a0), Y(mu(a0))), o.px(X(a1), Y(mu(a0))), color=OR, stroke_width=4))
        fl.add(mn.Arrow(o.px(X(a1), Y(mu(a0))), o.px(X(a1), Y(mu(a1))), color=OR, stroke_width=5, buff=0,
                        max_tip_length_to_length_ratio=0.25))
        fl.add(o.formule(r"\times 2", taille=44, couleur=OR).move_to(o.px(X(a1) + 30, (Y(mu(a0)) + Y(mu(a1))) / 2)))
        v = a1
    xc = xg + (x1 - xg) / 2
    lr = x1 - xg - 30
    f1 = _ajuste(o, o.formule(rf"A={_num(A, lg, 5)}\qquad c={_num(c, lg, 4)}", taille=60), lr)
    f2 = _ajuste(o, o.formule(rf"\dfrac{{\ln 2}}{{\ln c}}={_num(dbl, lg, 1)}\ \text{{{mots(lg, 'ans', 'years')}}}",
                              taille=72, couleur=OR), lr)
    lect, pts_l, f_l = [], [], []
    for i, ag in enumerate(ages):
        m = mu(ag)
        pts_l.append(mn.Dot(o.px(X(ag), Y(m)), radius=o.lg_px(10), color=ALERTE))
        lect.append(mn.DashedLine(o.px(X(ag), R.y1), o.px(X(ag), Y(m)), color=ALERTE, stroke_width=3))
        f_l.append(_ajuste(o, o.formule(rf"\mu_{{{ag}}}={_num(m, lg, 4)}", taille=66, couleur=ALERTE), lr))
    for m, fr_ in ((f1, 0.14), (f2, 0.32)):
        m.move_to(o.px(xc, y0 + fr_ * (y1 - y0)))
    for i, m in enumerate(f_l):
        m.move_to(o.px(xc, y0 + (0.54 + 0.14 * i) * (y1 - y0)))
    for m in (f1, f2, e_mu, e_a, *f_l):
        o.dans_zone(m)

    def e_courbe():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gx), mn.FadeIn(gy)], [mn.Create(courbe), mn.Write(e_mu)]])

    def e_constante():
        return o.Suite([[mn.Create(cst), mn.FadeIn(e_a)], [mn.Write(f1)]])

    def e_doublement():
        return o.Suite([[mn.LaggedStart(*[mn.Create(m) if not isinstance(m, type(fl[2])) else mn.FadeIn(m)
                                          for m in fl], lag_ratio=0.3)], [mn.Write(f2)]])

    def e_lectures():
        return o.Suite([[*(mn.Create(m) for m in lect), *(mn.FadeIn(m, scale=1.4) for m in pts_l)],
                        [mn.LaggedStart(*[mn.Write(m) for m in f_l], lag_ratio=0.5)], 0.5])

    return [e_courbe, e_constante, e_doublement, e_lectures]


def esperance_aire(o, d):
    """Espérance de vie d'une petite table `l` (survivants aux âges `age`, `age` + 1, …, dernier nombre nul) :
    les probabilités de survie k p x en points ; une barre de largeur un an par k ≥ 1, dont les aires s'additionnent
    en e(x) ; la ligne brisée de l'hypothèse de décès uniformes (UDD), dont l'aire vaut l'espérance complète, avec les
    triangles d'un demi-an en plus ; la carte e̊(x) = e(x) + 1/2. Étapes : survie ; barres ; aire ; carte."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    l = [float(v) for v in d["l"]]
    a = int(d.get("age", 0))
    n = len(l) - 1
    p = [v / l[0] for v in l]
    e = sum(p[1:])
    W = x1 - x0
    xg = x0 + 0.58 * W
    R = Repere(o, x0 + 110, y0 + 70, xg - 30, y1 - 110)

    def X(k):
        return R.x0 + k / n * (R.x1 - R.x0)

    def Y(v):
        return R.y(v, 0, 1.1)

    gx = mn.VGroup()
    for k in range(n + 1):
        gx.add(mn.Line(o.px(X(k), R.y1), o.px(X(k), R.y1 + 13), color=ENCRE, stroke_width=4))
        gx.add(o.texte(str(k), 26).move_to(o.px(X(k), R.y1 + 36)))
    gx.add(o.texte(mots(lg, f"années après {a} ans" if a else "années de vie", f"years after age {a}" if a else "years of life"), 26, GRIS)
           .move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 80)))
    gy = R.graduation(0, 1, 0.25, lg, dec=2, taille=24)
    pts = [mn.Dot(o.px(X(k), Y(p[k])), radius=o.lg_px(10), color=ENCRE) for k in range(n + 1)]
    tp = [o.formule(_num(p[k], lg, 2 if p[k] * 100 % 10 else 1), taille=44) for k in range(n + 1)]
    for k, m in enumerate(tp):
        m.move_to(o.px(X(k) + 44, Y(p[k]) - 38))
    e_p = o.formule(rf"{{}}_{{k}}p_{{{a}}}=l_{{{a}+k}}\div l_{{{a}}}", taille=58)
    barres = []
    for k in range(1, n + 1):
        h = R.y1 - Y(p[k])
        if h < 1:
            continue
        r = mn.Rectangle(width=o.lg_px(X(k) - X(k - 1)), height=o.lg_px(h), color=BLEU, stroke_width=4,
                         fill_color=BLEU, fill_opacity=0.35)
        r.move_to(o.px((X(k - 1) + X(k)) / 2, R.y1 - h / 2))
        barres.append(r)
    brisee = mn.VMobject(color=ALERTE, stroke_width=TRAIT).set_points_as_corners([o.px(X(k), Y(p[k])) for k in range(n + 1)])
    tri = []
    for k in range(1, n + 1):
        if p[k - 1] - p[k] < 1e-9:
            continue
        tri.append(mn.Polygon(o.px(X(k - 1), Y(p[k - 1])), o.px(X(k), Y(p[k])), o.px(X(k - 1), Y(p[k])),
                              color=ALERTE, stroke_width=2, fill_color=OR, fill_opacity=0.7))
    xc = xg + (x1 - xg) / 2
    lr = x1 - xg - 30
    e_p.move_to(o.px(xc, y0 + 0.12 * (y1 - y0)))
    somme = "+".join(_num(v, lg, 2 if v * 100 % 10 else 1) for v in p[1:] if v > 0)
    f1 = _ajuste(o, o.formule(rf"e_{{{a}}}={somme}={_num(e, lg, 2)}", taille=64, couleur=BLEU), lr)
    f2 = _ajuste(o, o.formule(r"\mathrm{UDD}:\ \frac{1}{2}\times\sum(\text{" + mots(lg, "décès", "deaths")
                              + r"})=\frac{1}{2}", taille=60, couleur=ALERTE), lr)
    carte = o.carte(mn.VGroup(
        o.formule(rf"\mathring{{e}}_{{{a}}}=e_{{{a}}}+\frac{{1}}{{2}}={_num(e + 0.5, lg, 2)}", taille=70),
        o.texte(mots(lg, "aire sous la ligne brisée", "area under the broken line"), 32, ENCRE)).arrange(mn.DOWN, buff=o.lg_px(8)),
        fond=OR)
    _ajuste(o, carte, lr)
    for m, fr_ in ((f1, 0.32), (f2, 0.5), (carte, 0.74)):
        m.move_to(o.px(xc, y0 + fr_ * (y1 - y0)))
    for m in (e_p, f1, f2, carte, *tp):
        o.dans_zone(m)

    def e_survie():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gx), mn.FadeIn(gy)], [mn.Write(e_p)],
                        [mn.LaggedStart(*[mn.AnimationGroup(mn.FadeIn(pts[k], scale=1.4), mn.FadeIn(tp[k]))
                                          for k in range(n + 1)], lag_ratio=0.3)]])

    def e_barres():
        return o.Suite([[mn.LaggedStart(*[mn.GrowFromEdge(b, mn.DOWN) for b in barres], lag_ratio=0.4)], [mn.Write(f1)]])

    def e_aire():
        return o.Suite([[mn.Create(brisee)], [mn.LaggedStart(*[mn.FadeIn(t) for t in tri], lag_ratio=0.3)], [mn.Write(f2)]])

    def e_carte():
        return o.Suite([[mn.FadeIn(carte, scale=1.15)], 0.6])

    return [e_survie, e_barres, e_aire, e_carte]


MORTALITE = {f.__name__: f for f in (table_survie, force_mortalite, esperance_aire)}
