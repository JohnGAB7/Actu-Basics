"""Animations vectorielles des tests d'adéquation (côté Manim) : effectifs observés et attendus du khi-deux, écart de
Kolmogorov-Smirnov entre deux fonctions de répartition, QQ-plot d'une exponentielle. Mêmes règles et mêmes outils
qu'animations.py, qui enregistre ces animations à la fin."""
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


def khi2_effectifs(o, d):
    """Test du khi-deux : par classe, la barre de l'effectif observé O (gris) puis celle de l'effectif attendu E
    (contour bleu) ; à droite, chaque contribution (O − E)² ÷ E s'écrit, puis leur somme ; carte de décision face au
    seuil (quantile 0,95 du khi-deux à `ddl` degrés de liberté). Étapes : observés ; attendus ; contributions ; décision."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    cl = [str(c[lg]) if isinstance(c, dict) else str(c) for c in d["classes"]]
    obs, att = [float(v) for v in d["observes"]], [float(v) for v in d["attendus"]]
    contrib = [(a - b) ** 2 / b for a, b in zip(obs, att)]
    chi2, seuil, ddl = sum(contrib), float(d["seuil"]), int(d["ddl"])
    k = len(cl)
    W = x1 - x0
    xg = x0 + 0.5 * W
    R = Repere(o, x0 + 90, y0 + 90, xg - 30, y1 - 110)
    hi = max(max(obs), max(att)) * 1.12
    pas = pas_joli(hi, 4)
    larg = (R.x1 - R.x0) / k

    def Y(v):
        return R.y(v, 0, hi)

    gy = R.graduation(0, pas * math.floor(hi / pas), pas, lg, taille=26)
    gx = mn.VGroup(*[o.texte(c, 30).move_to(o.px(R.x0 + (i + 0.5) * larg, R.y1 + 36)) for i, c in enumerate(cl)])
    nom_x = o.texte(mots(lg, d.get("nom", "classe"), d.get("nom_en", d.get("nom", "class"))), 28, GRIS)
    nom_x.move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 82))
    lb = larg * 0.36
    b_o, b_e, t_o, t_e = [], [], [], []
    for i in range(k):
        xc = R.x0 + (i + 0.5) * larg
        for v, liste, txt, dx, style in ((obs[i], b_o, t_o, -lb / 2 - 4, "o"), (att[i], b_e, t_e, lb / 2 + 4, "e")):
            h = max(R.y1 - Y(v), 3)
            r = (mn.Rectangle(width=o.lg_px(lb), height=o.lg_px(h), color=ENCRE, stroke_width=3, fill_color=GRIS,
                              fill_opacity=0.45) if style == "o" else
                 mn.Rectangle(width=o.lg_px(lb), height=o.lg_px(h), color=BLEU, stroke_width=6, fill_opacity=0))
            r.move_to(o.px(xc + dx, R.y1 - h / 2))
            liste.append(r)
            dec = 0 if v == round(v) else 2
            t = o.texte(fmt(v, lg, dec), 24, ENCRE if style == "o" else BLEU)
            t.move_to(o.px(xc + dx, R.y1 - h - 22))
            txt.append(t)
    leg = mn.VGroup(o.texte(mots(lg, "observé O", "observed O"), 28, ENCRE),
                    o.texte(mots(lg, "attendu E", "expected E"), 28, BLEU)).arrange(mn.RIGHT, buff=o.lg_px(40))
    leg.move_to(o.px((R.x0 + R.x1) / 2, y0 + 30))

    xc = xg + (x1 - xg) / 2
    lr = x1 - xg - 30
    lignes = []
    for i in range(k):
        f = o.formule(rf"({_num(obs[i], lg, 0 if obs[i] == round(obs[i]) else 2)}-{_num(att[i], lg, 2)})^{{2}}\div "
                      rf"{_num(att[i], lg, 2)}={_num(contrib[i], lg, 3)}", taille=50)
        lignes.append(_ajuste(o, f, lr))
    bloc = mn.VGroup(*lignes).arrange(mn.DOWN, buff=o.lg_px(24), aligned_edge=mn.LEFT)
    _ajuste(o, bloc, lr)
    if bloc.height > o.lg_px(0.5 * (y1 - y0)):
        bloc.scale(o.lg_px(0.5 * (y1 - y0)) / bloc.height)
    bloc.move_to(o.px(xc, y0 + 0.3 * (y1 - y0)))
    somme = _ajuste(o, o.formule(rf"\chi^{{2}}=\sum(O-E)^{{2}}\div E={_num(chi2, lg, 2)}", taille=60, couleur=OR), lr)
    somme.next_to(bloc, mn.DOWN, buff=o.lg_px(26))
    rejet = chi2 > seuil
    signe = ">" if rejet else r"\leq"
    verdict = mots(lg, "on rejette la loi" if rejet else "on ne rejette pas la loi",
                   "the distribution is rejected" if rejet else "the distribution is not rejected")
    carte = o.carte(mn.VGroup(
        o.formule(rf"{_num(chi2, lg, 2)}\ {signe}\ {_num(seuil, lg, 3)}=\chi^{{2}}_{{{ddl};\,{'0{,}95' if lg == 'fr' else '0.95'}}}",
                  taille=52),
        o.texte(verdict, 34, ALERTE if rejet else BLEU)).arrange(mn.DOWN, buff=o.lg_px(10)), fond=OR if rejet else BLANC)
    _ajuste(o, carte, lr)
    carte.move_to(o.px(xc, y1 - 0.12 * (y1 - y0)))
    for m in (bloc, somme, carte, leg):
        o.dans_zone(m)

    def e_obs():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gy), mn.FadeIn(gx), mn.FadeIn(nom_x), mn.FadeIn(leg[0])],
                        [mn.LaggedStart(*[mn.GrowFromEdge(b, mn.DOWN) for b in b_o], lag_ratio=0.2),
                         mn.LaggedStart(*[mn.FadeIn(t) for t in t_o], lag_ratio=0.2)]])

    def e_att():
        return o.Suite([[mn.FadeIn(leg[1])], [mn.LaggedStart(*[mn.Create(b) for b in b_e], lag_ratio=0.25),
                                              mn.LaggedStart(*[mn.FadeIn(t) for t in t_e], lag_ratio=0.25)]])

    def e_contrib():
        return o.Suite([[mn.Write(f)] for f in lignes] + [[mn.Write(somme)]])

    def e_decision():
        return o.Suite([[mn.FadeIn(carte, scale=1.15)], 0.6])

    return [e_obs, e_att, e_contrib, e_decision]


def _cumul_exp(t, theta):
    return 1 - math.exp(-t / theta)


def ecart_ks(o, d):
    """Kolmogorov-Smirnov face à une exponentielle de moyenne `theta` : courbe F(x) ; escalier de la fonction de
    répartition empirique Fn (une marche de 1/n à chaque montant) ; le plus grand écart vertical D s'allume ; carte D
    face au `seuil`. Étapes : courbe ; escalier ; écart ; décision."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    v = sorted(float(x) for x in d["valeurs"])
    n, th = len(v), float(d["theta"])
    xm = float(d.get("xmax", pas_joli(max(v) * 1.15, 5) * 5))
    seuil = float(d["seuil"])
    W = x1 - x0
    xg = x0 + 0.6 * W
    R = Repere(o, x0 + 90, y0 + 70, xg - 30, y1 - 110)

    def X(t):
        return R.x0 + t / xm * (R.x1 - R.x0)

    def Y(p):
        return R.y(p, 0, 1)

    # plus grand écart : avant (Fn = i/n) ou après (Fn = (i+1)/n) chaque marche
    D, ou = 0.0, (v[0], 0.0, _cumul_exp(v[0], th))
    for i, t in enumerate(v):
        F = _cumul_exp(t, th)
        for fn in (i / n, (i + 1) / n):
            if abs(fn - F) > D + 1e-12:
                D, ou = abs(fn - F), (t, fn, F)
    pas = pas_joli(xm, 4)
    gx = mn.VGroup()
    kk = 0
    while kk * pas <= xm + 1e-9:
        gx.add(mn.Line(o.px(X(kk * pas), R.y1), o.px(X(kk * pas), R.y1 + 13), color=ENCRE, stroke_width=4))
        gx.add(o.texte(fmt(kk * pas, lg, 0), 24).move_to(o.px(X(kk * pas), R.y1 + 36)))
        kk += 1
    gx.add(o.texte(mots(lg, d.get("nom", "montant (€)"), d.get("nom_en", "amount (€)")), 26, GRIS)
           .move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 80)))
    gy = R.graduation(0, 1, 0.25, lg, dec=2, taille=24)
    pts = [xm * i / 160 for i in range(161)]
    courbe = mn.VMobject(color=BLEU, stroke_width=TRAIT).set_points_as_corners([o.px(X(t), Y(_cumul_exp(t, th))) for t in pts])
    e_f = o.formule(rf"F(x)=1-e^{{-x/{_num(th, lg, 0)}}}", taille=40, couleur=BLEU)
    e_f.move_to(o.px(X(xm * 0.72), Y(0.62))).shift(mn.RIGHT * e_f.width / 4)
    marches = []
    prec = 0.0
    for i, t in enumerate(v):
        marches.append(mn.Line(o.px(X(prec), Y(i / n)), o.px(X(t), Y(i / n)), color=ENCRE, stroke_width=TRAIT))
        marches.append(mn.DashedLine(o.px(X(t), Y(i / n)), o.px(X(t), Y((i + 1) / n)), color=ENCRE, stroke_width=3))
        prec = t
    marches.append(mn.Line(o.px(X(prec), Y(1)), o.px(X(xm), Y(1)), color=ENCRE, stroke_width=TRAIT))
    e_n = o.formule(r"F_{n}(x)", taille=40)
    e_n.move_to(o.px(X(v[-1]) + 60, Y(1) - 34))
    t, fn, F = ou
    ecart = mn.Line(o.px(X(t), Y(fn)), o.px(X(t), Y(F)), color=ALERTE, stroke_width=TRAIT + 4)
    e_d = o.formule(rf"D={_num(D, lg, 3)}", taille=42, couleur=ALERTE)
    e_d.next_to(ecart, mn.RIGHT, buff=o.lg_px(14))
    xc = xg + (x1 - xg) / 2
    lr = x1 - xg - 30
    f1 = _ajuste(o, o.formule(r"D=\max_{x}\,|F_{n}(x)-F(x)|", taille=46), lr)
    f2 = _ajuste(o, o.formule(rf"F({_num(t, lg, 0)})=1-e^{{-{_num(t, lg, 0)}/{_num(th, lg, 0)}}}={_num(F, lg, 4)}",
                              taille=38, couleur=BLEU), lr)
    f3 = _ajuste(o, o.formule(rf"F_{{n}}={_num(fn, lg, 1)}\qquad D={_num(D, lg, 4)}", taille=42, couleur=ALERTE), lr)
    rejet = D > seuil
    carte = o.carte(mn.VGroup(
        o.formule(rf"{_num(D, lg, 3)}\ {'>' if rejet else r'\leq'}\ {_num(seuil, lg, 3)}", taille=44),
        o.texte(mots(lg, "on rejette la loi" if rejet else "on ne rejette pas la loi",
                     "the distribution is rejected" if rejet else "the distribution is not rejected"), 28,
                ALERTE if rejet else BLEU),
        o.texte(mots(lg, f"seuil à 5 % pour n = {n}", f"5% threshold for n = {n}"), 24, GRIS)).arrange(mn.DOWN, buff=o.lg_px(8)),
        fond=OR if rejet else BLANC)
    _ajuste(o, carte, lr)
    for m, fr_ in ((f1, 0.12), (f2, 0.32), (f3, 0.48), (carte, 0.75)):
        m.move_to(o.px(xc, y0 + fr_ * (y1 - y0)))
    for m in (f1, f2, f3, carte, e_f, e_n, e_d):
        o.dans_zone(m)

    def e_courbe():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gx), mn.FadeIn(gy)], [mn.Create(courbe), mn.Write(e_f)],
                        [mn.Write(f1)]])

    def e_escalier():
        return o.Suite([[mn.LaggedStart(*[mn.Create(m) for m in marches], lag_ratio=0.25), mn.FadeIn(e_n)]])

    def e_ecart():
        return o.Suite([[mn.Create(ecart), mn.Indicate(ecart, color=ALERTE)], [mn.Write(e_d)], [mn.Write(f2)], [mn.Write(f3)]])

    def e_decision():
        return o.Suite([[mn.FadeIn(carte, scale=1.15)], 0.6])

    return [e_courbe, e_escalier, e_ecart, e_decision]


def qq_plot(o, d):
    """QQ-plot face à une exponentielle de moyenne `theta` : chaque montant trié x(i) face au quantile du modèle
    q = −theta × ln(1 − (i − 0,5)/n) ; si la loi colle, les points suivent la diagonale. Le plus petit et le plus grand
    point s'allument avec leurs deux valeurs. Étapes : axes et diagonale ; points ; extrêmes."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    v = sorted(float(x) for x in d["valeurs"])
    n, th = len(v), float(d["theta"])
    q = [-th * math.log(1 - (i + 0.5) / n) for i in range(n)]
    hi = float(d.get("max", pas_joli(max(max(v), max(q)) * 1.1, 4) * 4))
    W, H = x1 - x0, y1 - y0
    cote = min(0.62 * W, H - 190)
    R = Repere(o, x0 + 110, y0 + 60, x0 + 110 + cote, y0 + 60 + cote)

    def X(t):
        return R.x0 + t / hi * (R.x1 - R.x0)

    def Y(t):
        return R.y(t, 0, hi)

    pas = pas_joli(hi, 4)
    gx = mn.VGroup()
    kk = 0
    while kk * pas <= hi + 1e-9:
        gx.add(mn.Line(o.px(X(kk * pas), R.y1), o.px(X(kk * pas), R.y1 + 13), color=ENCRE, stroke_width=4))
        gx.add(o.texte(fmt(kk * pas, lg, 0), 24).move_to(o.px(X(kk * pas), R.y1 + 36)))
        kk += 1
    gx.add(o.texte(mots(lg, "quantile du modèle (€)", "model quantile (€)"), 26, BLEU)
           .move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 80)))
    gy = R.graduation(0, pas * math.floor(hi / pas), pas, lg, taille=24)
    ny = o.texte(mots(lg, "montant observé (€)", "observed amount (€)"), 26, GRIS)
    ny.move_to(o.px(R.x0, R.y0 - 34)).shift(mn.RIGHT * ny.width / 2)
    diag = mn.DashedLine(o.px(X(0), Y(0)), o.px(X(hi), Y(hi)), color=OR, stroke_width=5)
    pts = [mn.Dot(o.px(X(a), Y(b)), radius=o.lg_px(11), color=ENCRE) for a, b in zip(q, v)]
    xc = R.x1 + (x1 - R.x1) / 2 + 20
    lr = x1 - R.x1 - 50
    f1 = _ajuste(o, o.formule(r"q_{i}=-\theta\times\ln\left(1-\dfrac{i-0{,}5}{n}\right)" if lg == "fr" else
                              r"q_{i}=-\theta\times\ln\left(1-\dfrac{i-0.5}{n}\right)", taille=38), lr)
    f1.move_to(o.px(xc, y0 + 0.12 * H))
    lab = []
    for j, col in ((0, ALERTE), (n - 1, ALERTE)):
        f = _ajuste(o, o.formule(rf"q={_num(q[j], lg, 0)}\quad x={_num(v[j], lg, 0)}", taille=38, couleur=col), lr)
        lab.append(f)
    lab[0].move_to(o.px(xc, y0 + 0.42 * H))
    lab[1].move_to(o.px(xc, y0 + 0.6 * H))
    t0 = o.texte(mots(lg, "le plus petit", "the smallest"), 26, GRIS).next_to(lab[0], mn.UP, buff=o.lg_px(8))
    t1 = o.texte(mots(lg, "le plus grand", "the largest"), 26, GRIS).next_to(lab[1], mn.UP, buff=o.lg_px(8))
    anneaux = [mn.Circle(radius=o.lg_px(26), color=ALERTE, stroke_width=5).move_to(pts[j]) for j in (0, n - 1)]
    for m in (f1, *lab, t0, t1, ny):
        o.dans_zone(m)

    def e_axes():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gx), mn.FadeIn(gy), mn.FadeIn(ny)], [mn.Create(diag), mn.Write(f1)]])

    def e_points():
        return o.Suite([[mn.LaggedStart(*[mn.FadeIn(p, scale=1.8) for p in pts], lag_ratio=0.2)]])

    def e_extremes():
        return o.Suite([[mn.Create(anneaux[0]), mn.FadeIn(t0), mn.Write(lab[0])],
                        [mn.Create(anneaux[1]), mn.FadeIn(t1), mn.Write(lab[1])], 0.5])

    return [e_axes, e_points, e_extremes]


ADEQUATION = {f.__name__: f for f in (khi2_effectifs, ecart_ks, qq_plot)}
