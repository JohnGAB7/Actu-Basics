"""Animations vectorielles des valeurs actuelles d'assurance vie (côté Manim) : le capital différé vu sur un groupe
d'assurés, les paiements possibles d'une assurance décès (probabilités, actualisation, somme) et la sensibilité d'une
vie entière au taux technique. Mêmes règles et mêmes outils qu'animations.py, qui enregistre ces animations à la fin."""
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


def _euros(v, lg, dec=0):
    t = _num(v, lg, dec)
    return (t + r"\ \text{€}") if lg == "fr" else (r"\text{€}" + t)


def capital_differe(o, d):
    """Capital différé sur un groupe : `assures` personnes d'âge `age` (100 points, chacun pour assures ÷ 100
    personnes) ; une part 1 − `survie` meurt avant `age` + `duree` (points gris) ; les survivants touchent chacun
    `montant` € à la date `duree` ; l'assureur place aujourd'hui la somme actualisée au taux `taux` (%) ; par assuré,
    on retrouve v^n × nPx. Étapes : groupe ; survivants ; actualisation ; par assuré."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    N, p, n, a = int(d["assures"]), float(d["survie"]), int(d["duree"]), int(d["age"])
    i = float(d["taux"]) / 100
    C = float(d.get("montant", 1))
    v_n = (1 + i) ** -n
    vivants = round(100 * p)
    surv = N * p
    besoin = surv * C
    place = besoin * v_n
    E = v_n * p
    # grille de 10 × 10 points, à gauche
    gx0, gy0, pas = x0 + 90, y0 + 120, 62
    points = []
    for r in range(10):
        for c in range(10):
            points.append(mn.Dot(o.px(gx0 + c * pas, gy0 + r * pas), radius=o.lg_px(20), color=BLEU))
    morts = points[vivants:]
    t_groupe = o.texte(mots(lg, f"{fmt(N, lg, 0)} assurés de {a} ans", f"{fmt(N, lg, 0)} policyholders aged {a}"), 34)
    t_groupe.move_to(o.px(gx0 + 4.5 * pas, y0 + 50))
    t_point = o.texte(mots(lg, f"1 point = {fmt(N // 100, lg, 0)} personnes", f"1 dot = {fmt(N // 100, lg, 0)} people"),
                      26, GRIS)
    t_point.move_to(o.px(gx0 + 4.5 * pas, gy0 + 9 * pas + 60))
    t_vivants = o.texte(mots(lg, f"{fmt(round(surv), lg, 0)} en vie à {a + n} ans",
                             f"{fmt(round(surv), lg, 0)} alive at {a + n}"), 34, BLEU)
    t_vivants.move_to(t_point.get_center() + mn.DOWN * o.lg_px(52))
    # frise à droite : aujourd'hui (0) et la date n
    fx0, fx1, fy = x0 + 820, x1 - 120, y0 + 330
    frise = mn.Arrow(o.px(fx0 - 30, fy), o.px(fx1 + 60, fy), color=ENCRE, stroke_width=TRAIT, buff=0,
                     max_tip_length_to_length_ratio=0.04)
    marques = mn.VGroup()
    for t, xx in ((0, fx0), (n, fx1)):
        marques.add(mn.Line(o.px(xx, fy - 14), o.px(xx, fy + 14), color=ENCRE, stroke_width=5),
                    o.texte(str(t), 30).move_to(o.px(xx, fy + 44)))
    marques.add(o.texte(mots(lg, "années", "years"), 26, GRIS).move_to(o.px((fx0 + fx1) / 2, fy + 44)))
    lr = 520
    b_n = _ajuste(o, o.carte(o.formule(rf"{_num(round(surv), lg, 0)}\times {_euros(C, lg, 0 if C == int(C) else 2)}",
                                       taille=48), fond=BLANC), lr)
    b_n.move_to(o.px(fx1, fy - 90))
    p_tex = o.formule(rf"{{}}_{{{n}}}p_{{{a}}}={_num(p, lg, 4)}", taille=46, couleur=BLEU)
    p_tex.move_to(o.px(fx1, fy - 175))
    import math
    arc = mn.CurvedArrow(o.px(fx1, fy + 80), o.px(fx0 + 6, fy + 80), angle=-math.pi / 3, color=ALERTE,
                         stroke_width=TRAIT - 1)
    et = o.formule(rf"\times v^{{{n}}}=\times {_num(v_n, lg, 4)}", taille=48, couleur=ALERTE)
    et.move_to(o.px((fx0 + fx1) / 2, fy + 80 + (fx1 - fx0) * 0.134 + 40))
    b_0 = _ajuste(o, o.carte(o.formule(r"\approx " + _euros(place, lg, 0), taille=54), fond=OR), lr)
    b_0.move_to(o.px(fx0 + 20, fy - 90))
    carte = o.carte(mn.VGroup(
        o.texte(mots(lg, "par assuré", "per policyholder"), 30, ENCRE),
        o.formule(rf"{{}}_{{{n}}}E_{{{a}}}=v^{{{n}}}\times{{}}_{{{n}}}p_{{{a}}}={_num(v_n, lg, 4)}\times{_num(p, lg, 4)}"
                  rf"={_num(E, lg, 4)}", taille=50)).arrange(mn.DOWN, buff=o.lg_px(8)), fond=OR)
    _ajuste(o, carte, x1 - fx0 + 40)
    carte.move_to(o.px((fx0 + x1) / 2 - 20, y1 - 110))
    for m in (t_groupe, t_point, t_vivants, b_n, p_tex, et, b_0, carte):
        o.dans_zone(m)

    def e_groupe():
        return o.Suite([[mn.Write(t_groupe)], [mn.LaggedStart(*[mn.FadeIn(pt, scale=1.6) for pt in points],
                                                               lag_ratio=0.02)], [mn.FadeIn(t_point)]])

    def e_survivants():
        return o.Suite([[mn.Create(frise), mn.FadeIn(marques)],
                        [mn.LaggedStart(*[pt.animate.set_color(GRIS).scale(0.6) for pt in morts], lag_ratio=0.05)],
                        [mn.Write(t_vivants), mn.Write(p_tex)], [mn.FadeIn(b_n, shift=mn.DOWN * 0.3)]])

    def e_actualisation():
        return o.Suite([[mn.Create(arc)], [mn.Write(et)], [mn.FadeIn(b_0, scale=1.2)]])

    def e_par_assure():
        return o.Suite([[mn.FadeIn(carte, scale=1.1)], 0.6])

    return [e_groupe, e_survivants, e_actualisation, e_par_assure]


def flux_deces(o, d):
    """Paiements possibles d'une assurance décès de capital 1 sur une petite table `l` (survivants aux âges `age`,
    `age` + 1, …) au taux `taux` (%) et pour `duree` années : à chaque date k + 1, une barre de hauteur k|q = d ÷ l
    (probabilité de payer à cette date) ; chaque barre est actualisée par v^(k+1) ; la somme donne la temporaire (ou la
    vie entière si la durée va jusqu'au bout de la table). Avec `mixte`, une barre de survie au terme est ajoutée et
    actualisée : capital différé, puis mixte. Étapes : frise ; probabilités ; actualisation ; somme (; mixte)."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    l = [float(v) for v in d["l"]]
    a = int(d.get("age", 0))
    i = float(d["taux"]) / 100
    n = int(d.get("duree", len(l) - 1))
    mixte = bool(d.get("mixte", False))
    v = 1 / (1 + i)
    q = [(l[k] - l[k + 1]) / l[0] for k in range(n)]
    c = [v ** (k + 1) * q[k] for k in range(n)]
    A = sum(c)
    pn = l[n] / l[0]
    En = v ** n * pn
    hi = max(q + ([pn] if mixte else [])) * 1.25
    W = x1 - x0
    xg = x0 + 0.55 * W
    R = Repere(o, x0 + 100, y0 + 150, xg - 40, y1 - 120)
    larg = (R.x1 - R.x0) / (n + 0.6)

    def X(t):
        return R.x0 + larg * (t + 0.1)

    def Y(val):
        return R.y(val, 0, hi)

    s_lx = r"\quad ".join(rf"l_{{{a + k}}}={_num(l[k], lg, 0)}" for k in range(len(l)))
    e_table = _ajuste(o, o.formule(s_lx, taille=44), W - 60)
    e_table.move_to(o.px((x0 + x1) / 2, y0 + 40))
    e_v = o.formule(rf"v=\dfrac{{1}}{{{_num(1 + i, lg, 2)}}}", taille=46)
    e_v.move_to(o.px(R.x0 + 90, R.y0 - 10))
    axe = mn.Arrow(o.px(R.x0 - 20, R.y1), o.px(R.x1 + 40, R.y1), color=ENCRE, stroke_width=TRAIT, buff=0,
                   max_tip_length_to_length_ratio=0.04)
    marques = mn.VGroup()
    for t in range(n + 1):
        marques.add(mn.Line(o.px(X(t), R.y1 - 12), o.px(X(t), R.y1 + 12), color=ENCRE, stroke_width=5),
                    o.texte(str(t), 30).move_to(o.px(X(t), R.y1 + 40)))
    marques.add(o.texte(mots(lg, "date du paiement (années)", "payment date (years)"), 26, GRIS)
                .move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 82)))
    bw = larg * 0.5
    barres, eq, barres_v, ev = [], [], [], []
    for k in range(n):
        h = R.y1 - Y(q[k])
        b = mn.Rectangle(width=o.lg_px(bw), height=o.lg_px(max(h, 1)), color=BLEU, stroke_width=4, fill_color=BLEU,
                         fill_opacity=0.25).move_to(o.px(X(k + 1), R.y1 - h / 2))
        barres.append(b)
        eq.append(o.formule(_num(q[k], lg, 2), taille=40, couleur=BLEU).move_to(o.px(X(k + 1), R.y1 - h - 30)))
        hv = R.y1 - Y(c[k])
        bv = mn.Rectangle(width=o.lg_px(bw * 0.7), height=o.lg_px(max(hv, 1)), color=ENCRE, stroke_width=3,
                          fill_color=OR, fill_opacity=1).move_to(o.px(X(k + 1), R.y1 - hv / 2))
        barres_v.append(bv)
        ev.append(o.formule(rf"\times v^{{{k + 1}}}", taille=36, couleur=ALERTE)
                  .move_to(o.px(X(k + 1), R.y1 - h - 72)))
    xc = xg + (x1 - xg) / 2
    lr = x1 - xg - 30
    nom = (rf"A^{{1}}_{{{a}:\overline{{{n}}}|}}" if n < len(l) - 1 else rf"A_{{{a}}}")
    lignes = []
    for k in range(n):
        lignes.append(_ajuste(o, o.formule(rf"v^{{{k + 1}}}\times{_num(q[k], lg, 2)}={_num(c[k], lg, 5)}", taille=48),
                              lr))
    pas = min(70, (0.6 * (y1 - y0)) / max(n + 1, 1))
    for k, m in enumerate(lignes):
        m.move_to(o.px(xc, y0 + 140 + k * pas))
    somme = _ajuste(o, o.carte(o.formule(rf"{nom}\approx{_num(A, lg, 4)}", taille=60), fond=OR), lr)
    somme.move_to(o.px(xc, y0 + 140 + n * pas + 30))
    extra = []
    if mixte:
        h = R.y1 - Y(pn)
        bs = mn.Rectangle(width=o.lg_px(bw), height=o.lg_px(max(h, 1)), color=ENCRE, stroke_width=4,
                          fill_color=GRIS, fill_opacity=0.25).move_to(o.px(X(n) + bw * 1.05, R.y1 - h / 2))
        es = o.texte(mots(lg, "en vie", "alive"), 28, ENCRE).move_to(o.px(X(n) + bw * 1.05, R.y1 - h - 60))
        eps = o.formule(_num(pn, lg, 2), taille=40).move_to(o.px(X(n) + bw * 1.05, R.y1 - h - 26))
        hv = R.y1 - Y(En)
        bsv = mn.Rectangle(width=o.lg_px(bw * 0.7), height=o.lg_px(max(hv, 1)), color=ENCRE, stroke_width=3,
                           fill_color=OR, fill_opacity=1).move_to(o.px(X(n) + bw * 1.05, R.y1 - hv / 2))
        fE = _ajuste(o, o.formule(rf"{{}}_{{{n}}}E_{{{a}}}=v^{{{n}}}\times{_num(pn, lg, 2)}={_num(En, lg, 5)}",
                                  taille=48), lr)
        carte_m = _ajuste(o, o.carte(o.formule(rf"A_{{{a}:\overline{{{n}}}|}}={_num(A, lg, 5)}+{_num(En, lg, 5)}"
                                               rf"\approx{_num(A + En, lg, 4)}", taille=54), fond=OR), lr)
        fE.move_to(somme.get_center() + mn.DOWN * o.lg_px(110))
        carte_m.move_to(fE.get_center() + mn.DOWN * o.lg_px(110))
        extra = [bs, es, eps, bsv, fE, carte_m]
    for m in (e_table, e_v, somme, *lignes, *eq, *ev, *extra[1:3], *extra[4:]):
        o.dans_zone(m)

    def e_frise():
        return o.Suite([[mn.Write(e_table)], [mn.Create(axe), mn.FadeIn(marques)], [mn.Write(e_v)]])

    def e_probas():
        return o.Suite([[mn.LaggedStart(*[mn.AnimationGroup(mn.GrowFromEdge(b, mn.DOWN), mn.FadeIn(t))
                                          for b, t in zip(barres, eq)], lag_ratio=0.5)]])

    def e_actualisation():
        return o.Suite([[mn.LaggedStart(*[mn.AnimationGroup(mn.FadeIn(e), mn.GrowFromEdge(b, mn.DOWN))
                                          for e, b in zip(ev, barres_v)], lag_ratio=0.5)],
                        [mn.LaggedStart(*[mn.Write(m) for m in lignes], lag_ratio=0.4)]])

    def e_somme():
        return o.Suite([[mn.FadeIn(somme, scale=1.15)], 0.5])

    etapes = [e_frise, e_probas, e_actualisation, e_somme]
    if mixte:
        bs, es, eps, bsv, fE, carte_m = extra

        def e_mixte():
            return o.Suite([[mn.GrowFromEdge(bs, mn.DOWN), mn.FadeIn(es), mn.FadeIn(eps)],
                            [mn.GrowFromEdge(bsv, mn.DOWN), mn.Write(fE)], [mn.FadeIn(carte_m, scale=1.15)], 0.5])
        etapes.append(e_mixte)
    return etapes


def sensibilite_taux(o, d):
    """Vie entière A_x selon le taux technique, sur une table de Makeham l(x) = k × s^x × g^(c^x) : la limite 1 quand
    le taux tend vers 0 ; la courbe décroissante de 0 à `tmax` % ; les points aux taux `taux` (%) ; la hausse relative
    de la prime quand on passe du plus grand taux au plus petit. Étapes : axes ; courbe ; points ; carte."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    k_, s_, g_, c_ = (float(d[n]) for n in ("k", "s", "g", "c"))
    om, a = int(d["omega"]), int(d["age"])
    tmax = float(d.get("tmax", 6))
    taux = sorted(float(t) for t in d["taux"])
    l = [k_ * s_ ** x * g_ ** (c_ ** x) for x in range(om + 1)]

    def Ax(pc):
        v = 1 / (1 + pc / 100)
        return sum(v ** (k + 1) * (l[a + k] - l[a + k + 1]) / l[a] for k in range(om - a))

    W = x1 - x0
    xg = x0 + 0.6 * W
    R = Repere(o, x0 + 140, y0 + 70, xg - 30, y1 - 110)
    lo = 0.4 if Ax(tmax) > 0.45 else 0.0

    def X(pc):
        return R.x0 + pc / tmax * (R.x1 - R.x0)

    def Y(val):
        return R.y(val, lo, 1.05)

    gx = mn.VGroup()
    for t in range(int(tmax) + 1):
        gx.add(mn.Line(o.px(X(t), R.y1), o.px(X(t), R.y1 + 13), color=ENCRE, stroke_width=4))
        gx.add(o.texte(f"{t} %", 24).move_to(o.px(X(t), R.y1 + 36)))
    gx.add(o.texte(mots(lg, "taux technique i", "valuation rate i"), 26, GRIS)
           .move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 80)))
    gy = R.graduation(lo, 1.0, 0.2 if lo == 0 else 0.1, lg, dec=1, taille=24)
    un = mn.DashedLine(o.px(R.x0, Y(1)), o.px(R.x1, Y(1)), color=GRIS, stroke_width=4)
    e_un = o.texte(mots(lg, "i = 0 : on paie 1, seule la date compte", "i = 0: we pay 1, only the date matters"),
                   26, GRIS)
    e_un.move_to(o.px(R.x0 + 20, Y(1) - 30)).shift(mn.RIGHT * e_un.width / 2)
    pts = [tmax * j / 60 for j in range(61)]
    courbe = mn.VMobject(color=BLEU, stroke_width=TRAIT).set_points_as_corners([o.px(X(t), Y(Ax(t))) for t in pts])
    e_A = o.formule(rf"A_{{{a}}}", taille=64, couleur=BLEU)
    e_A.move_to(o.px(X(tmax * 0.75), Y(Ax(tmax * 0.75)) - 60))
    xc = xg + (x1 - xg) / 2
    lr = x1 - xg - 30
    pts_t, lect, f_t = [], [], []
    for j, t in enumerate(taux):
        val = Ax(t)
        pts_t.append(mn.Dot(o.px(X(t), Y(val)), radius=o.lg_px(11), color=ALERTE))
        lect.append(mn.DashedLine(o.px(X(t), R.y1), o.px(X(t), Y(val)), color=ALERTE, stroke_width=3))
        f_t.append(_ajuste(o, o.formule(rf"i={_num(t, lg, 1)}\ \%:\ A_{{{a}}}={_num(val, lg, 4)}", taille=58,
                                        couleur=ALERTE), lr))
    for j, m in enumerate(f_t):
        m.move_to(o.px(xc, y0 + (0.18 + 0.15 * j) * (y1 - y0)))
    hausse = Ax(taux[0]) / Ax(taux[-1]) - 1
    carte = o.carte(mn.VGroup(
        o.formule(rf"\dfrac{{{_num(Ax(taux[0]), lg, 4)}}}{{{_num(Ax(taux[-1]), lg, 4)}}}-1"
                  rf"=+{_num(100 * hausse, lg, 0)}\ \%", taille=60),
        o.texte(mots(lg, "de prime quand le taux baisse", "more premium when the rate falls"), 30, ENCRE))
        .arrange(mn.DOWN, buff=o.lg_px(8)), fond=OR)
    _ajuste(o, carte, lr)
    carte.move_to(o.px(xc, y0 + 0.68 * (y1 - y0)))
    for m in (e_un, e_A, carte, *f_t):
        o.dans_zone(m)

    def e_axes():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gx), mn.FadeIn(gy)], [mn.Create(un), mn.FadeIn(e_un)]])

    def e_courbe():
        return o.Suite([[mn.Create(courbe), mn.Write(e_A)]])

    def e_points():
        return o.Suite([[*(mn.Create(m) for m in lect), *(mn.FadeIn(m, scale=1.4) for m in pts_t)],
                        [mn.LaggedStart(*[mn.Write(m) for m in f_t], lag_ratio=0.5)]])

    def e_carte():
        return o.Suite([[mn.FadeIn(carte, scale=1.15)], 0.6])

    return [e_axes, e_courbe, e_points, e_carte]


def rente_barres(o, d):
    """Rente viagère due de 1 par an sur une petite table `l` (survivants aux âges `age`, `age` + 1, …) au taux `taux`
    (%) : à chaque date k, une barre de hauteur k p (probabilité d'être en vie pour toucher le paiement) ; leur somme à
    taux nul vaut 1 + e ; chaque barre est actualisée par v^k (capital différé kE) ; la somme donne la rente due ä.
    Avec `differe` (n), les barres des dates n et plus changent de couleur : rente temporaire de n paiements, et rente
    différée nE × ä(x + n). Étapes : frise ; survies ; actualisation ; somme (; découpage)."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    l = [float(v) for v in d["l"]]
    a = int(d.get("age", 0))
    i = float(d["taux"]) / 100
    m = next((k for k, v in enumerate(l) if v <= 0), len(l))      # nombre de dates de paiement
    nd = d.get("differe")
    v = 1 / (1 + i)
    p = [l[k] / l[0] for k in range(m)]
    c = [v ** k * p[k] for k in range(m)]
    ad = sum(c)
    W = x1 - x0
    xg = x0 + 0.55 * W
    R = Repere(o, x0 + 100, y0 + 150, xg - 40, y1 - 120)
    larg = (R.x1 - R.x0) / (m + 0.4)

    def X(t):
        return R.x0 + larg * (t + 0.6)

    def Y(val):
        return R.y(val, 0, 1.3)

    s_lx = r"\quad ".join(rf"l_{{{a + k}}}={_num(l[k], lg, 0)}" for k in range(len(l)))
    e_table = _ajuste(o, o.formule(s_lx, taille=44), W - 60)
    e_table.move_to(o.px((x0 + x1) / 2, y0 + 40))
    e_v = o.formule(rf"v=\dfrac{{1}}{{{_num(1 + i, lg, 2)}}}", taille=46)
    e_v.move_to(o.px(R.x1 - 90, R.y0 - 10))
    axe = mn.Arrow(o.px(R.x0 - 20, R.y1), o.px(R.x1 + 40, R.y1), color=ENCRE, stroke_width=TRAIT, buff=0,
                   max_tip_length_to_length_ratio=0.04)
    marques = mn.VGroup()
    for t in range(m):
        marques.add(mn.Line(o.px(X(t), R.y1 - 12), o.px(X(t), R.y1 + 12), color=ENCRE, stroke_width=5),
                    o.texte(str(t), 30).move_to(o.px(X(t), R.y1 + 40)))
    marques.add(o.texte(mots(lg, "date du paiement (années)", "payment date (years)"), 26, GRIS)
                .move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 82)))
    bw = larg * 0.55
    barres, ep, barres_v, ev = [], [], [], []
    for k in range(m):
        h = R.y1 - Y(p[k])
        barres.append(mn.Rectangle(width=o.lg_px(bw), height=o.lg_px(max(h, 1)), color=BLEU, stroke_width=4,
                                   fill_color=BLEU, fill_opacity=0.25).move_to(o.px(X(k), R.y1 - h / 2)))
        ep.append(o.formule(_num(p[k], lg, 2), taille=40, couleur=BLEU).move_to(o.px(X(k), R.y1 - h - 30)))
        hv = R.y1 - Y(c[k])
        barres_v.append(mn.Rectangle(width=o.lg_px(bw * 0.7), height=o.lg_px(max(hv, 1)), color=ENCRE,
                                     stroke_width=3, fill_color=OR, fill_opacity=1)
                        .move_to(o.px(X(k), R.y1 - hv / 2)))
        ev.append(o.formule(rf"\times v^{{{k}}}", taille=36, couleur=ALERTE).move_to(o.px(X(k), R.y1 - h - 72)))
    xc = xg + (x1 - xg) / 2
    lr = x1 - xg - 30
    somme0 = _ajuste(o, o.formule(rf"i=0:\ {'+'.join(_num(x, lg, 2) for x in p)}={_num(sum(p), lg, 2)}=1+e_{{{a}}}",
                                  taille=44, couleur=BLEU), lr)
    somme0.move_to(o.px(xc, y0 + 120))
    lignes = [_ajuste(o, o.formule(rf"v^{{{k}}}\times{_num(p[k], lg, 2)}={_num(c[k], lg, 5)}", taille=46), lr)
              for k in range(m)]
    pas = min(66, (0.5 * (y1 - y0)) / max(m, 1))
    for k, li in enumerate(lignes):
        li.move_to(o.px(xc, y0 + 200 + k * pas))
    nom = rf"\ddot{{a}}_{{{a}}}"
    somme = _ajuste(o, o.carte(o.formule(rf"{nom}\approx{_num(ad, lg, 4)}", taille=60), fond=OR), lr)
    somme.move_to(o.px(xc, y0 + 200 + m * pas + 30))
    extra = []
    if nd is not None:
        temp = sum(c[:nd])
        En = c[nd]
        ad_n = sum(v ** k * l[nd + k] / l[nd] for k in range(m - nd))
        coul = [mn.AnimationGroup(barres_v[k].animate.set_fill(GRIS, 1)) for k in range(nd, m)]
        crochet = mn.Brace(mn.VGroup(*barres_v[nd:]), direction=mn.UP, color=ALERTE)
        crochet.next_to(mn.VGroup(*ep[nd:]), mn.UP, buff=o.lg_px(50))
        e_cro = o.texte(mots(lg, "rente différée", "deferred annuity"), 28, ALERTE)
        e_cro.next_to(crochet, mn.UP, buff=o.lg_px(6))
        f1 = _ajuste(o, o.formule(rf"\ddot{{a}}_{{{a}:\overline{{{nd}}}|}}={_num(temp, lg, 4)}", taille=48), lr)
        f2 = _ajuste(o, o.formule(rf"{{}}_{{{nd}|}}\ddot{{a}}_{{{a}}}={_num(En, lg, 4)}\times{_num(ad_n, lg, 4)}"
                                  rf"={_num(En * ad_n, lg, 4)}", taille=48, couleur=ALERTE), lr)
        f1.move_to(somme.get_center() + mn.DOWN * o.lg_px(105))
        f2.move_to(f1.get_center() + mn.DOWN * o.lg_px(75))
        extra = [coul, crochet, e_cro, f1, f2]
    for mob in (e_table, e_v, somme0, somme, *lignes, *ep, *ev, *extra[1:]):
        o.dans_zone(mob)

    def e_frise():
        return o.Suite([[mn.Write(e_table)], [mn.Create(axe), mn.FadeIn(marques)], [mn.Write(e_v)]])

    def e_survies():
        return o.Suite([[mn.LaggedStart(*[mn.AnimationGroup(mn.GrowFromEdge(b, mn.DOWN), mn.FadeIn(t))
                                          for b, t in zip(barres, ep)], lag_ratio=0.5)], [mn.Write(somme0)]])

    def e_actualisation():
        return o.Suite([[mn.LaggedStart(*[mn.AnimationGroup(mn.FadeIn(e), mn.GrowFromEdge(b, mn.DOWN))
                                          for e, b in zip(ev, barres_v)], lag_ratio=0.5)],
                        [mn.LaggedStart(*[mn.Write(li) for li in lignes], lag_ratio=0.4)]])

    def e_somme():
        return o.Suite([[mn.FadeIn(somme, scale=1.15)], 0.5])

    etapes = [e_frise, e_survies, e_actualisation, e_somme]
    if nd is not None:
        coul, crochet, e_cro, f1, f2 = extra

        def e_decoupage():
            return o.Suite([[*coul, mn.GrowFromCenter(crochet), mn.FadeIn(e_cro)], [mn.Write(f1), mn.Write(f2)], 1.0])
        etapes.append(e_decoupage)
    return etapes


def balance_duration(o, d):
    """Duration de Macaulay vue comme un point d'équilibre : flux `flux` ([date, montant]) sur une frise, barres grises
    des montants, puis barres dorées de leurs valeurs actuelles au taux `taux` (%) ; le pivot part du milieu des dates
    et glisse jusqu'à la date moyenne pondérée par les valeurs actuelles, D = somme t × VA ÷ P. Avec `choc` (points),
    le taux monte : les barres dorées rapetissent, les plus lointaines davantage, et le pivot recule. Étapes : frise et
    flux ; actualisation et poids ; équilibre (; choc)."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    fl = [(int(t), float(c)) for t, c in d["flux"]]
    i = float(d["taux"]) / 100
    choc = d.get("choc")

    def vals(taux):
        va = [c / (1 + taux) ** t for t, c in fl]
        P = sum(va)
        return va, P, sum(t * v for (t, _), v in zip(fl, va)) / P

    va, P, D = vals(i)
    T = fl[-1][0]
    W = x1 - x0
    xg = x0 + 0.56 * W
    R = Repere(o, x0 + 90, y0 + 150, xg - 40, y1 - 260)
    cmax = max(c for _, c in fl)

    def X(t):
        return R.x0 + (R.x1 - R.x0) * t / (T + 0.6)

    def H(val):
        return (R.y1 - R.y0) * val / cmax

    axe = mn.Arrow(o.px(R.x0 - 20, R.y1), o.px(R.x1 + 40, R.y1), color=ENCRE, stroke_width=TRAIT, buff=0,
                   max_tip_length_to_length_ratio=0.04)
    marques = mn.VGroup()
    pas_m = 1 if T <= 12 else 5
    for t in range(0, T + 1, pas_m):
        marques.add(mn.Line(o.px(X(t), R.y1 - 12), o.px(X(t), R.y1 + 12), color=ENCRE, stroke_width=5),
                    o.texte(str(t), 30).move_to(o.px(X(t), R.y1 + 40)))
    marques.add(o.texte(mots(lg, "date (années)", "time (years)"), 26, GRIS)
                .move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 82)))
    bw = min(70, (R.x1 - R.x0) / (T + 1) * 0.6)
    gris, e_c, dores, e_va = [], [], [], []
    for (t, c), v in zip(fl, va):
        h = H(c)
        gris.append(mn.Rectangle(width=o.lg_px(bw), height=o.lg_px(max(h, 2)), color=GRIS, stroke_width=4,
                                 fill_color=GRIS, fill_opacity=0.15).move_to(o.px(X(t), R.y1 - h / 2)))
        e_c.append(o.formule(_num(c, lg, 0), taille=34, couleur=GRIS).move_to(o.px(X(t), R.y1 - h - 28)))
        hv = H(v)
        dores.append(mn.Rectangle(width=o.lg_px(bw * 0.7), height=o.lg_px(max(hv, 2)), color=ENCRE, stroke_width=3,
                                  fill_color=OR, fill_opacity=1).move_to(o.px(X(t), R.y1 - hv / 2)))
        e_va.append(o.formule(_num(v, lg, 2), taille=32, couleur=ALERTE)
                    .move_to(o.px(X(t), R.y1 - max(hv, H(c)) - (64 if abs(hv - H(c)) < 60 else 28))))

    def pivot(t):
        tri = mn.Triangle(color=ALERTE, fill_color=ALERTE, fill_opacity=1, stroke_width=3).scale(o.lg_px(26))
        tri.move_to(o.px(X(t), R.y1 + 140))
        return tri

    milieu = sum(t for t, _ in fl) / len(fl)
    piv = pivot(milieu)
    xc = xg + (x1 - xg) / 2
    lr = x1 - xg - 30
    e_tx = o.formule(rf"i={_num(100 * i, lg, 2 if (100 * i) % 1 else 0)}\ \%" if lg == "fr" else
                     rf"i={_num(100 * i, lg, 2 if (100 * i) % 1 else 0)}\%", taille=46)
    e_tx.move_to(o.px(xc, y0 + 60))
    pas = min(64, (0.42 * (y1 - y0)) / max(len(fl), 1))
    lignes = [_ajuste(o, o.formule(rf"{t}\times{_num(v, lg, 2)}={_num(t * v, lg, 2)}", taille=42), lr)
              for (t, _), v in zip(fl, va)]
    for k, li in enumerate(lignes):
        li.move_to(o.px(xc, y0 + 140 + k * pas))
    ybas = y0 + 140 + len(fl) * pas
    e_P = _ajuste(o, o.formule(rf"P={_num(P, lg, 2)}", taille=46, couleur=ALERTE), lr)
    e_P.move_to(o.px(xc, ybas + 10))
    carte = _ajuste(o, o.carte(o.formule(rf"D_{{Mac}}=\dfrac{{{_num(D * P, lg, 2)}}}{{{_num(P, lg, 2)}}}"
                                         rf"={_num(D, lg, 4)}", taille=50), fond=OR), lr)
    carte.move_to(o.px(xc, ybas + 120))
    e_piv = o.texte(mots(lg, "point d'équilibre", "balance point"), 28, ALERTE).move_to(o.px(X(D), R.y1 + 195))
    extra = []
    if choc is not None:
        i2 = i + float(choc) / 100
        va2, P2, D2 = vals(i2)
        neuves = [mn.Rectangle(width=o.lg_px(bw * 0.7), height=o.lg_px(max(H(v), 2)), color=ENCRE, stroke_width=3,
                               fill_color=OR, fill_opacity=1).move_to(o.px(X(t), R.y1 - H(v) / 2))
                  for (t, _), v in zip(fl, va2)]
        pct = 100 * i2
        s_tx = _num(pct, lg, 2 if pct % 1 else 0)
        f2 = _ajuste(o, o.formule(rf"i={s_tx}\ \%:\ D_{{Mac}}={_num(D2, lg, 4)}" if lg == "fr" else
                                  rf"i={s_tx}\%:\ D_{{Mac}}={_num(D2, lg, 4)}", taille=46, couleur=BLEU), lr)
        f2.move_to(carte.get_center() + mn.DOWN * o.lg_px(110))
        extra = [neuves, f2, X(D2)]
    for mob in (e_tx, e_P, carte, e_piv, *lignes, *e_c, *e_va, *extra[1:2]):
        o.dans_zone(mob)

    def e_frise():
        return o.Suite([[mn.Create(axe), mn.FadeIn(marques)],
                        [mn.LaggedStart(*[mn.AnimationGroup(mn.GrowFromEdge(b, mn.DOWN), mn.FadeIn(t))
                                          for b, t in zip(gris, e_c)], lag_ratio=0.4)], [mn.Write(e_tx)]])

    def e_actualisation():
        return o.Suite([[mn.LaggedStart(*[mn.AnimationGroup(mn.GrowFromEdge(b, mn.DOWN), mn.FadeIn(t))
                                          for b, t in zip(dores, e_va)], lag_ratio=0.5)],
                        [mn.LaggedStart(*[mn.Write(li) for li in lignes], lag_ratio=0.4)], [mn.Write(e_P)]])

    def e_equilibre():
        return o.Suite([[mn.FadeIn(piv, shift=mn.UP * 0.3)], 0.4,
                        [piv.animate.move_to(o.px(X(D), R.y1 + 140))], [mn.FadeIn(e_piv), mn.FadeIn(carte, scale=1.1)]])

    etapes = [e_frise, e_actualisation, e_equilibre]
    if choc is not None:
        neuves, f2, xd2 = extra

        def e_choc():
            return o.Suite([[mn.FadeOut(mn.VGroup(*e_va))],
                            [*[mn.Transform(a, b) for a, b in zip(dores, neuves)]],
                            [piv.animate.move_to(o.px(xd2, R.y1 + 140)), e_piv.animate.move_to(o.px(xd2, R.y1 + 195))],
                            [mn.Write(f2)], 0.8])
        etapes.append(e_choc)
    return etapes


def approx_convexite(o, d):
    """Prix d'une suite de flux `flux` selon le taux, autour de `taux` (%) : la courbe exacte, la tangente (duration
    seule, ordre 1) et la parabole qui ajoute la convexité (ordre 2) ; aux taux `taux` ± `choc` (points), les trois
    valeurs côte à côte : la tangente reste sous la courbe, la parabole la serre de près. Étapes : courbe et point ;
    tangente ; parabole ; écarts au choc."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    fl = [(int(t), float(c)) for t, c in d["flux"]]
    i0 = float(d["taux"]) / 100
    h = float(d["choc"]) / 100

    def prix(y):
        return sum(c * (1 + y) ** -t for t, c in fl)

    P0 = prix(i0)
    P1 = -sum(t * c * (1 + i0) ** (-t - 1) for t, c in fl)
    P2 = sum(t * (t + 1) * c * (1 + i0) ** (-t - 2) for t, c in fl)
    Dm, Cx = -P1 / P0, P2 / P0

    def tang(y):
        return P0 + P1 * (y - i0)

    def para(y):
        return tang(y) + 0.5 * P2 * (y - i0) ** 2

    ya, yb = max(0.001, i0 - 1.6 * h), i0 + 1.6 * h
    vals = [prix(ya), prix(yb), tang(ya), tang(yb), para(ya), para(yb)]
    pas = pas_joli(max(vals) - min(vals), 4)
    lo, hi = math.floor(min(vals) / pas) * pas, math.ceil(max(vals) / pas) * pas
    R = Repere(o, x0 + 190, y0 + 70, x1 - 680, y1 - 120)

    def X(y):
        return R.x0 + (R.x1 - R.x0) * (y - ya) / (yb - ya)

    def Y(v):
        return R.y(v, lo, hi)

    def pct(y):
        v = 100 * y
        t = fmt(v, lg, 0 if abs(v - round(v)) < 1e-9 else 1)
        return f"{t} %" if lg == "fr" else f"{t}%"

    gy = R.graduation(lo, hi, pas, lg, "gauche", taille=28)
    gx = mn.VGroup(*[o.texte(pct(y), 28).move_to(o.px(X(y), R.y1 + 32)) for y in (i0 - h, i0, i0 + h)])
    unite = o.texte(mots(lg, "taux i", "rate i"), 30).move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 76))

    def trace(f, coul, larg=TRAIT):
        return mn.VMobject(color=coul, stroke_width=larg).set_points_smoothly(
            [o.px(X(ya + (yb - ya) * k / 60), Y(f(ya + (yb - ya) * k / 60))) for k in range(61)])

    courbe = trace(prix, BLEU)
    tg = mn.Line(o.px(X(ya), Y(tang(ya))), o.px(X(yb), Y(tang(yb))), color=ALERTE, stroke_width=TRAIT - 2)
    pb = mn.DashedVMobject(trace(para, OR, TRAIT - 1), num_dashes=40)
    pt0 = mn.Dot(o.px(X(i0), Y(P0)), radius=o.lg_px(11), color=ENCRE)
    rx0 = R.x1 + 90
    lw = o.lg_px(x1 - rx0 - 20)

    def place(m, k):
        if m.width > lw:
            m.scale(lw / m.width)
        m.move_to(o.px(rx0, R.y0 + 40 + 120 * k)).align_to(o.px(rx0, 0), mn.LEFT)
        o.dans_zone(m)
        return m

    s_i0 = pct(i0).replace("%", "\\%").replace(" ", "\\ ")
    e_P = place(o.formule(rf"P({s_i0})={_num(P0, lg, 2)}", taille=50), 0)
    l_tg = place(mn.VGroup(o.texte(mots(lg, "duration seule", "duration only"), 32, ALERTE),
                           o.formule(rf"{_num(tang(i0 + h) - P0, lg, 2)}", taille=46, couleur=ALERTE))
                 .arrange(mn.DOWN, aligned_edge=mn.LEFT, buff=0.1), 1.4)
    l_pb = place(mn.VGroup(o.texte(mots(lg, "+ convexité", "+ convexity"), 32, OR),
                           o.formule(rf"{_num(para(i0 + h) - P0, lg, 2)}", taille=46, couleur=ENCRE))
                 .arrange(mn.DOWN, aligned_edge=mn.LEFT, buff=0.1), 2.35)
    l_ex = place(mn.VGroup(o.texte(mots(lg, "exact", "exact"), 32, BLEU),
                           o.formule(rf"{_num(prix(i0 + h) - P0, lg, 2)}", taille=46, couleur=BLEU))
                 .arrange(mn.DOWN, aligned_edge=mn.LEFT, buff=0.1), 3.3)
    e_ch = place(o.texte(mots(lg, f"variation pour {pct(i0 + h)}", f"change at {pct(i0 + h)}"), 30, GRIS), 0.62)
    e_cx = place(o.formule(rf"D_{{mod}}={_num(round(Dm * (1 + i0), 4) / (1 + i0), lg, 4)}\quad C={_num(Cx, lg, 2)}", taille=40, couleur=GRIS), 4.15)
    verts, dots = [], []
    for y in (i0 - h, i0 + h):
        verts.append(mn.DashedLine(o.px(X(y), R.y1), o.px(X(y), Y(max(prix(y), para(y), tang(y))) - 30), color=GRIS,
                                   stroke_width=3, dash_length=0.1))
        dots += [mn.Dot(o.px(X(y), Y(prix(y))), radius=o.lg_px(10), color=BLEU),
                 mn.Dot(o.px(X(y), Y(tang(y))), radius=o.lg_px(10), color=ALERTE),
                 mn.Dot(o.px(X(y), Y(para(y))), radius=o.lg_px(8), color=OR)]

    def e_courbe():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(gy), mn.FadeIn(gx), mn.FadeIn(unite)], [mn.Create(courbe)],
                        [mn.FadeIn(pt0, scale=1.6), mn.Write(e_P)]])

    def e_tangente():
        return o.Suite([[mn.Create(tg)], [mn.FadeIn(e_ch), mn.Write(l_tg)]])

    def e_parabole():
        return o.Suite([[mn.Create(pb)], [mn.Write(l_pb), mn.FadeIn(e_cx)]])

    def e_ecarts():
        return o.Suite([[*[mn.Create(v) for v in verts]], [mn.LaggedStart(*[mn.FadeIn(p, scale=1.5) for p in dots],
                                                                          lag_ratio=0.2)], [mn.Write(l_ex)], 0.8])

    return [e_courbe, e_tangente, e_parabole, e_ecarts]


def surplus_redington(o, d):
    """Immunisation : en haut, la valeur des actifs `actifs` (or) et celle du passif `passifs` (bleu) selon le taux,
    autour de `taux` (%), qui se touchent au taux initial ; en bas, le surplus S(i) = actifs − passif, nul et de pente
    nulle au taux initial, positif de part et d'autre (minimum) ; aux taux `taux` ± `ecart` (points), les surplus
    chiffrés. Étapes : actif et passif ; surplus ; minimum et valeurs."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    fa = [(int(t), float(c)) for t, c in d["actifs"]]
    fp = [(int(t), float(c)) for t, c in d["passifs"]]
    i0 = float(d["taux"]) / 100
    h = float(d["ecart"]) / 100

    def va(fl, y):
        return sum(c * (1 + y) ** -t for t, c in fl)

    def S(y):
        return va(fa, y) - va(fp, y)

    ya, yb = max(0.001, i0 - h), i0 + h
    xs = [ya + (yb - ya) * k / 60 for k in range(61)]
    hautv = [va(fa, y) for y in xs] + [va(fp, y) for y in xs]
    pas = pas_joli(max(hautv) - min(hautv), 4)
    lo, hi = math.floor(min(hautv) / pas) * pas, math.ceil(max(hautv) / pas) * pas
    ym = y0 + 0.52 * (y1 - y0)
    Rh = Repere(o, x0 + 190, y0 + 60, x1 - 640, ym - 40)
    Rb = Repere(o, x0 + 190, ym + 60, x1 - 640, y1 - 110)
    smax = max(S(y) for y in xs)
    pas_s = pas_joli(smax, 3)
    hs = math.ceil(smax / pas_s) * pas_s

    def X(y, R):
        return R.x0 + (R.x1 - R.x0) * (y - ya) / (yb - ya)

    def trace(f, R, lo_, hi_, coul):
        return mn.VMobject(color=coul, stroke_width=TRAIT).set_points_smoothly(
            [o.px(X(y, R), R.y(f(y), lo_, hi_)) for y in xs])

    def pct(y):
        v = 100 * y
        t = fmt(v, lg, 0 if abs(v - round(v)) < 1e-9 else 1)
        return f"{t} %" if lg == "fr" else f"{t}%"

    gh = Rh.graduation(lo, hi, pas, lg, "gauche", taille=26)
    gb = Rb.graduation(0, hs, pas_s, lg, "gauche", taille=26)
    gx = mn.VGroup(*[o.texte(pct(y), 28).move_to(o.px(X(y, Rb), Rb.y1 + 30)) for y in (ya, i0, yb)])
    unite = o.texte(mots(lg, "taux i", "rate i"), 28).move_to(o.px((Rb.x0 + Rb.x1) / 2, Rb.y1 + 70))
    cA = trace(lambda y: va(fa, y), Rh, lo, hi, OR)
    cL = trace(lambda y: va(fp, y), Rh, lo, hi, BLEU)
    tA = o.texte(mots(lg, "actifs", "assets"), 30, OR).move_to(o.px(X(i0, Rh) + 60, Rh.y(va(fa, i0), lo, hi) - 50))
    tL = o.texte(mots(lg, "passif", "liability"), 30, BLEU).move_to(o.px(X(i0, Rh) - 60, Rh.y(va(fp, i0), lo, hi) + 50))
    cS = trace(S, Rb, 0, hs, ALERTE)
    tS = o.formule(r"S(i)=A(i)-L(i)", taille=36, couleur=ALERTE).move_to(o.px((Rb.x0 + Rb.x1) / 2, Rb.y0 + 10))
    pt = mn.Dot(o.px(X(i0, Rb), Rb.y(S(i0), 0, hs)), radius=o.lg_px(11), color=ENCRE)
    tg = mn.Line(o.px(X(i0, Rb) - 160, Rb.y(0, 0, hs)), o.px(X(i0, Rb) + 160, Rb.y(0, 0, hs)), color=ENCRE,
                 stroke_width=TRAIT - 2)
    rx0 = Rh.x1 + 90
    lw = o.lg_px(x1 - rx0 - 20)

    def place(m, yy):
        if m.width > lw:
            m.scale(lw / m.width)
        m.move_to(o.px(rx0, yy)).align_to(o.px(rx0, 0), mn.LEFT)
        o.dans_zone(m)
        return m

    e_c = place(o.formule(rf"A={_num(va(fa, i0), lg, 2)}=L", taille=44), Rh.y0 + 60)
    e_0 = place(o.formule(r"S=0\qquad S^{\prime}=0", taille=44), Rb.y0 + 40)

    def s_pct(y):
        v = 100 * y
        return _num(v, lg, 0 if abs(v - round(v)) < 1e-9 else 1) + r"\%"

    e_v = [place(o.formule(rf"S({s_pct(y)})={_num(S(y), lg, 2)}", taille=40, couleur=ALERTE), Rb.y0 + 130 + 80 * k)
           for k, y in enumerate((ya, yb))]
    e_m = place(o.texte(mots(lg, "minimum : S positif autour", "minimum: S positive around"), 32, ENCRE), Rb.y0 + 300)

    def e_actif_passif():
        return o.Suite([[mn.Create(Rh.axes()), mn.FadeIn(gh), mn.FadeIn(gx), mn.FadeIn(unite)],
                        [mn.Create(cL), mn.FadeIn(tL)], [mn.Create(cA), mn.FadeIn(tA)], [mn.Write(e_c)]])

    def e_surplus():
        return o.Suite([[mn.Create(Rb.axes()), mn.FadeIn(gb), mn.FadeIn(tS)], [mn.Create(cS)]])

    def e_minimum():
        return o.Suite([[mn.FadeIn(pt, scale=1.6), mn.Create(tg)], [mn.Write(e_0)],
                        [mn.LaggedStart(*[mn.Write(e) for e in e_v], lag_ratio=0.5)], [mn.FadeIn(e_m)], 0.8])

    return [e_actif_passif, e_surplus, e_minimum]


def swap_jambes(o, d):
    """Swap de taux : taux spot `spots` (%, années 1 à n) en points gris ; taux à terme f(t) d'une année sur l'autre en
    barres bleues ; taux du swap R, moyenne des f(t) pondérée par les facteurs d'actualisation, en ligne dorée ;
    écarts f(t) − R reçus par le payeur du taux fixe (rouge s'ils sont négatifs). Étapes : spots ; taux à terme ;
    taux du swap ; écarts."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    sp = [float(x) / 100 for x in d["spots"]]
    n = len(sp)
    v = [(1 + s) ** -(t + 1) for t, s in enumerate(sp)]
    f = [sp[0]] + [(1 + sp[t]) ** (t + 1) / (1 + sp[t - 1]) ** t - 1 for t in range(1, n)]
    R = (1 - v[-1]) / sum(v)
    hi_v = max(f + sp) * 100
    pas = pas_joli(hi_v, 4)
    hi = math.ceil(hi_v * 1.15 / pas) * pas
    W = x1 - x0
    xg = x0 + 0.6 * W
    Rp = Repere(o, x0 + 150, y0 + 90, xg - 40, y1 - 130)

    def X(t):
        return Rp.x0 + (Rp.x1 - Rp.x0) * (t - 0.4) / (n + 0.2)

    def Y(val):
        return Rp.y(100 * val, 0, hi)

    def p100(val, dec=2):
        t = _num(100 * val, lg, dec)
        return t + r"\ \%" if lg == "fr" else t + r"\%"

    gy = Rp.graduation(0, hi, pas, lg, "gauche", taille=28)
    gx = mn.VGroup(*[o.texte(str(t + 1), 30).move_to(o.px(X(t + 1), Rp.y1 + 34)) for t in range(n)])
    unite = o.texte(mots(lg, "année", "year"), 28, GRIS).move_to(o.px((Rp.x0 + Rp.x1) / 2, Rp.y1 + 76))
    pts = [mn.Dot(o.px(X(t + 1), Y(s)), radius=o.lg_px(10), color=GRIS) for t, s in enumerate(sp)]
    ligne_sp = mn.VMobject(color=GRIS, stroke_width=3).set_points_as_corners([p.get_center() for p in pts])
    t_sp = o.texte(mots(lg, "taux spot", "spot rates"), 28, GRIS).next_to(pts[-1], mn.DOWN, buff=0.25)
    bw = (Rp.x1 - Rp.x0) / (n + 0.2) * 0.5
    barres, e_f = [], []
    for t, ft in enumerate(f):
        h = Rp.y1 - Y(ft)
        barres.append(mn.Rectangle(width=o.lg_px(bw), height=o.lg_px(max(h, 2)), color=BLEU, stroke_width=4,
                                   fill_color=BLEU, fill_opacity=0.25).move_to(o.px(X(t + 1), Rp.y1 - h / 2)))
        e_f.append(o.formule(p100(ft), taille=32, couleur=BLEU).move_to(o.px(X(t + 1), Y(ft) - 30)))
    lR = mn.DashedLine(o.px(Rp.x0, Y(R)), o.px(Rp.x1 + 20, Y(R)), color=OR, stroke_width=TRAIT, dash_length=0.15)
    ecarts = []
    for t, ft in enumerate(f):
        ya, yb = sorted((Y(ft), Y(R)))
        coul = ALERTE if ft < R else OR
        ecarts.append(mn.Rectangle(width=o.lg_px(bw * 0.5), height=o.lg_px(max(yb - ya, 2)), color=coul,
                                   stroke_width=3, fill_color=coul, fill_opacity=0.8)
                      .move_to(o.px(X(t + 1) + bw * 0.62, (ya + yb) / 2)))
    xc = xg + (x1 - xg) / 2
    lr = x1 - xg - 30

    def bloc(m, yy):
        m = _ajuste(o, m, lr)
        m.move_to(o.px(xc, yy))
        o.dans_zone(m)
        return m

    e_v = bloc(o.formule(r"\sum v_{t}=" + _num(sum(v), lg, 6), taille=42), y0 + 110)
    e_fl = bloc(o.formule(r"\sum f_{t}\times v_{t}=1-v_{n}=" + _num(1 - v[-1], lg, 6), taille=42, couleur=BLEU),
                y0 + 200)
    carte = bloc(o.carte(o.formule(r"R=\dfrac{1-v_{n}}{\sum v_{t}}=" + p100(R, 4), taille=50), fond=OR), y0 + 330)
    e_net = bloc(o.texte(mots(lg, "payeur du fixe : reçoit f(t) − R", "fixed payer: receives f(t) − R"), 30, ENCRE),
                 y0 + 470)
    e_sig = bloc(o.texte(mots(lg, "valeur actuelle des écarts : 0", "present value of the gaps: 0"), 30, ALERTE),
                 y0 + 540)

    def e_spots():
        return o.Suite([[mn.Create(Rp.axes()), mn.FadeIn(gy), mn.FadeIn(gx), mn.FadeIn(unite)],
                        [mn.LaggedStart(*[mn.FadeIn(p, scale=1.5) for p in pts], lag_ratio=0.3)],
                        [mn.Create(ligne_sp), mn.FadeIn(t_sp)], [mn.Write(e_v)]])

    def e_terme():
        return o.Suite([[mn.LaggedStart(*[mn.AnimationGroup(mn.GrowFromEdge(b, mn.DOWN), mn.FadeIn(e))
                                          for b, e in zip(barres, e_f)], lag_ratio=0.5)], [mn.Write(e_fl)]])

    def e_swap():
        return o.Suite([[mn.Create(lR)], [mn.FadeIn(carte, scale=1.1)]])

    def e_ecarts():
        return o.Suite([[mn.LaggedStart(*[mn.GrowFromCenter(e) for e in ecarts], lag_ratio=0.4)],
                        [mn.FadeIn(e_net)], [mn.FadeIn(e_sig)], 0.8])

    return [e_spots, e_terme, e_swap, e_ecarts]


COMPOSANTES = (("reel", GRIS, "taux réel", "real rate"), ("inflation", BLEU, "inflation", "inflation"),
               ("defaut", ALERTE, "risque de défaut", "default risk"), ("liquidite", OR, "liquidité", "liquidity"),
               ("terme", ENCRE, "prime d'échéance", "term premium"))


def composantes_taux(o, d):
    """Ce qui fait un taux : pour 1 à 4 titres `titres` ({nom: texte ou {fr, en}, reel, inflation, defaut, liquidite,
    terme}, en points de %), une barre empilée qui se construit composante par composante (taux réel gris, inflation
    bleue, défaut rouge, liquidité or, prime d'échéance encre) ; chaque tranche est chiffrée et la légende s'écrit à
    droite ; à la dernière étape, le taux total s'affiche au-dessus de chaque barre. Une étape par composante présente."""
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    tit = d["titres"]
    k = len(tit)
    comps = [c for c in COMPOSANTES if any(float(t.get(c[0], 0)) > 0 for t in tit)]
    tot = [sum(float(t.get(c[0], 0)) for c in comps) for t in tit]
    pas = pas_joli(max(tot), 4)
    hi = math.ceil(max(tot) * 1.2 / pas) * pas
    W = x1 - x0
    xg = x0 + 0.62 * W
    Rp = Repere(o, x0 + 150, y0 + 70, xg - 30, y1 - 120)
    larg = (Rp.x1 - Rp.x0) / k

    def p100(val, dec=2):
        t = _num(val, lg, dec)
        return t + r"\ \%" if lg == "fr" else t + r"\%"

    def Y(val):
        return Rp.y(val, 0, hi)

    gy = Rp.graduation(0, hi, pas, lg, "gauche", taille=28)
    noms = [str(t["nom"][lg]) if isinstance(t["nom"], dict) else str(t["nom"]) for t in tit]
    gx = mn.VGroup(*[_ajuste(o, o.texte(nm, 30), larg - 20).move_to(o.px(Rp.x0 + larg * (j + 0.5), Rp.y1 + 40))
                     for j, nm in enumerate(noms)])
    bw = min(larg * 0.55, 230)
    tranches, chiffres = [], []
    bas = [0.0] * k
    for cle, coul, _, _ in comps:
        rangee, ch = [], []
        for j, t in enumerate(tit):
            val = float(t.get(cle, 0))
            if val <= 0:
                continue
            ya, yb = Y(bas[j] + val), Y(bas[j])
            xc = Rp.x0 + larg * (j + 0.5)
            r = mn.Rectangle(width=o.lg_px(bw), height=o.lg_px(max(yb - ya, 2)), color=coul, stroke_width=4,
                             fill_color=coul, fill_opacity=0.55 if coul != ENCRE else 0.25)
            r.move_to(o.px(xc, (ya + yb) / 2))
            rangee.append(r)
            e = o.formule(p100(val), taille=30 if yb - ya > 44 else 24, couleur=ENCRE)
            if yb - ya > 44:
                e.move_to(o.px(xc, (ya + yb) / 2))
            else:
                e.move_to(o.px(xc + bw / 2 + 12, (ya + yb) / 2)).shift(mn.RIGHT * e.width / 2)
            ch.append(e)
            bas[j] += val
        tranches.append(rangee)
        chiffres.append(ch)
    totaux = [o.carte(o.formule(p100(tt), taille=38), fond=OR).move_to(o.px(Rp.x0 + larg * (j + 0.5), Y(tt) - 60))
              for j, tt in enumerate(tot)]
    for c in totaux:
        o.dans_zone(c)
    xc = xg + 30
    legende = []
    for n_, (cle, coul, fr, en) in enumerate(comps):
        carre = mn.Square(side_length=o.lg_px(38), color=coul, stroke_width=4, fill_color=coul,
                          fill_opacity=0.55 if coul != ENCRE else 0.25).move_to(o.px(xc + 19, y0 + 130 + 90 * n_))
        lib = o.texte(mots(lg, fr, en), 32, ENCRE).next_to(carre, mn.RIGHT, buff=0.2)
        g = mn.VGroup(carre, lib)
        _ajuste(o, g, x1 - xc - 10)
        g.move_to(o.px(xc, y0 + 130 + 90 * n_)).align_to(o.px(xc, 0), mn.LEFT)
        legende.append(g)
    e_tot = o.texte(mots(lg, "taux du titre : la somme", "yield of the security: the sum"), 30, OR)
    _ajuste(o, e_tot, x1 - xc - 10)
    e_tot.move_to(o.px(xc, y0 + 130 + 90 * len(comps) + 20)).align_to(o.px(xc, 0), mn.LEFT)

    def etape(n_):
        def f():
            anim = []
            if n_ == 0:
                anim.append([mn.Create(Rp.axes()), mn.FadeIn(gy), mn.FadeIn(gx)])
            anim.append([mn.FadeIn(legende[n_], shift=mn.RIGHT * 0.3)])
            anim.append([mn.LaggedStart(*[mn.GrowFromEdge(r, mn.DOWN) for r in tranches[n_]], lag_ratio=0.3)])
            anim.append([mn.LaggedStart(*[mn.FadeIn(e) for e in chiffres[n_]], lag_ratio=0.3)])
            if n_ == len(comps) - 1:
                anim.append([mn.LaggedStart(*[mn.FadeIn(c, scale=1.2) for c in totaux], lag_ratio=0.3),
                             mn.Write(e_tot)])
            anim.append(0.8)
            return o.Suite(anim)
        return f

    return [etape(n_) for n_ in range(len(comps))]


ASSURANCES = {f.__name__: f for f in (capital_differe, flux_deces, sensibilite_taux, rente_barres,
                                        balance_duration, approx_convexite, surplus_redington, swap_jambes,
                                        composantes_taux)}
