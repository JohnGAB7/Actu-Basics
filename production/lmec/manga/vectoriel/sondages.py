"""Animations vectorielles sur l'erreur standard et la marge d'erreur (côté Manim). Mêmes règles et mêmes outils que
animations.py, qui enregistre ces animations à la fin."""
from __future__ import annotations

import math

from animations import CLAIR, Repere, court, mots, tex
from rendu_manim import ALERTE, BLANC, BLEU, ENCRE, GRIS, OR

Z95 = 1.96


def marge(p, n, z=Z95):
    """Même calcul que catalogue_sondages.marge (ce fichier tourne sans le moteur)."""
    return z * math.sqrt(p * (1 - p) / n)


def _pc(lg):
    """Signe pour cent d'une formule : précédé d'une espace fine en français seulement."""
    return r"\,\%" if lg == "fr" else r"\%"


def _abscisses(o, R, ax, taille=30):
    """Graduation horizontale sous le repère R ; renvoie (x en pixels d'une valeur, dessin)."""
    mn = o.mn
    X = lambda v: R.x0 + (v - ax["min"]) / (ax["max"] - ax["min"]) * (R.x1 - R.x0)   # noqa: E731
    g = mn.VGroup()
    for k in range(round((ax["max"] - ax["min"]) / ax["pas"]) + 1):
        v = ax["min"] + k * ax["pas"]
        g.add(mn.Line(o.px(X(v), R.y1), o.px(X(v), R.y1 + 13), color=ENCRE, stroke_width=4),
              o.texte(court(v, o.lg), taille).move_to(o.px(X(v), R.y1 + 42)))
    return X, g


# ---------------------------------------------------------------- la cloche se resserre, σ/√n descend
def erreur_standard_n(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    mu, sg, N = d["mu"], d["sigma"], d["tailles"]
    W = x1 - x0
    A = Repere(o, x0 + 60, y0 + 300, x0 + W * 0.50, y1 - 125)
    B = Repere(o, x0 + W * 0.60, y0 + 260, x1 - 60, y1 - 125)
    XA, ga = _abscisses(o, A, d["axe_x"])
    XB, gb = _abscisses(o, B, d["axe_n"])
    es_max = d["axe_es"]["max"]
    gb.add(B.graduation(0, es_max, d["axe_es"]["pas"], lg, dec=1))
    ga.add(o.texte(d.get("nom_x") or mots(lg, "moyenne de l'échantillon", "sample mean"), 32).move_to(o.px((A.x0 + A.x1) / 2, A.y1 + 90)))
    gb.add(o.texte(mots(lg, "taille n de l'échantillon", "sample size n"), 32).move_to(o.px((B.x0 + B.x1) / 2, B.y1 + 90)))
    base = mn.Line(o.px(A.x0, A.y1), o.px(A.x1 + 20, A.y1), color=ENCRE, stroke_width=6)
    # log n : la taille varie régulièrement d'une étape à l'autre
    t = mn.ValueTracker(math.log(N[0]))
    es = lambda n: sg / math.sqrt(n)                                      # noqa: E731
    dmax = 1 / es(N[-1])
    lo, hi = d["axe_x"]["min"], d["axe_x"]["max"]

    def cloche():
        s = es(math.exp(t.get_value()))
        # la hauteur suit la racine de la densité relative, pour que la première cloche reste lisible
        h = math.sqrt((1 / s) / dmax) * (A.y1 - A.y0)
        xs = [lo + i * (hi - lo) / 240 for i in range(241)]
        pts = [o.px(XA(v), A.y1 - h * math.exp(-0.5 * ((v - mu) / s) ** 2)) for v in xs]
        return mn.VMobject(color=BLEU, stroke_width=9, fill_color=CLAIR[BLEU], fill_opacity=1).set_points_as_corners(pts).set_z_index(1)

    def bande():
        s = es(math.exp(t.get_value()))
        y = A.y1 - 26
        return mn.DoubleArrow(o.px(XA(mu - s), y), o.px(XA(mu + s), y), color=ALERTE, stroke_width=9, buff=0,
                              tip_length=o.lg_px(min(26, 0.45 * (XA(mu + s) - XA(mu)))),
                              max_stroke_width_to_length_ratio=100, max_tip_length_to_length_ratio=0.5).set_z_index(4)

    axe_mu = mn.DashedLine(o.px(XA(mu), A.y1), o.px(XA(mu), A.y0 - 20), color=ENCRE, stroke_width=5).set_z_index(3)
    nom_mu = o.formule(rf"\mu={tex(court(mu, lg))}", taille=52).move_to(o.px(XA(mu), A.y0 - 58))
    ns = [N[0] * 0.55 + i * (d["axe_n"]["max"] - N[0] * 0.55) / 300 for i in range(301)]
    ns = [n for n in ns if es(n) <= es_max * 1.02]
    courbe = mn.VMobject(color=GRIS, stroke_width=8).set_points_as_corners([o.px(XB(n), B.y(es(n), 0, es_max)) for n in ns])
    f = o.formule(r"\dfrac{\sigma}{\sqrt{n}}", taille=70, couleur=GRIS).move_to(o.px(B.x0 + (B.x1 - B.x0) * 0.72, B.y(es(N[0]) * 0.62, 0, es_max)))
    boule = lambda: mn.Dot(o.px(XB(math.exp(t.get_value())), B.y(es(math.exp(t.get_value())), 0, es_max)), radius=o.lg_px(18),   # noqa: E731
                           color=ALERTE, stroke_color=ENCRE, stroke_width=4).set_z_index(5)

    def carte(n):
        s = es(n)
        g = o.formule(rf"\dfrac{{{tex(court(sg, lg))}}}{{\sqrt{{{n}}}}}=\dfrac{{{tex(court(sg, lg))}}}{{{tex(court(math.sqrt(n), lg))}}}={tex(court(s, lg))}", taille=62)
        h = mn.VGroup(o.formule(rf"n={n}", taille=62, couleur=ALERTE), g).arrange(mn.RIGHT, buff=o.lg_px(46))
        return o.carte(h, fond=CLAIR[OR], marge=18).move_to(o.px((x0 + x1) / 2, y0 + 105))

    etat = {}

    def e_premiere():
        etat["cloche"], etat["bande"], etat["boule"] = cloche(), bande(), boule()
        etat["carte"] = carte(N[0])
        return o.Suite([[mn.Create(base), mn.FadeIn(ga), mn.Create(axe_mu), mn.FadeIn(nom_mu)], [mn.FadeIn(etat["cloche"])], [mn.FadeIn(etat["bande"])],
                        [mn.Create(B.axes()), mn.FadeIn(gb)], [mn.Create(courbe), mn.FadeIn(f)],
                        [mn.GrowFromCenter(etat["boule"]), mn.FadeIn(etat["carte"], scale=1.1)], 0.5])

    def e_suite(i):
        def etape():
            if i == 1:
                for k, fab in (("cloche", cloche), ("bande", bande), ("boule", boule)):
                    o.scene.remove(etat[k], *etat[k].get_family())
                    etat[k] = mn.always_redraw(fab)
                    o.scene.add(etat[k])
            fixe = mn.Dot(o.px(XB(N[i - 1]), B.y(es(N[i - 1]), 0, es_max)), radius=o.lg_px(13), color=OR, stroke_color=ENCRE, stroke_width=4).set_z_index(4)
            avant, etat["carte"] = etat["carte"], carte(N[i])
            return o.Suite([[mn.FadeIn(fixe), mn.FadeOut(avant)], lambda: [t.animate(rate_func=mn.smooth).set_value(math.log(N[i]))],
                            [mn.FadeIn(etat["carte"], scale=1.1)], 0.8])
        return etape

    return [e_premiere] + [e_suite(i) for i in range(1, len(N))]


# ---------------------------------------------------------------- le même sondage, recommencé
def sondages_repetes(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    p, n, K = d["p"], d["n"], d["oui"]
    R = Repere(o, x0 + 70, y0 + 100, x0 + (x1 - x0) * 0.68, y1 - 125)
    X, g = _abscisses(o, R, d["axe"])
    g.add(o.texte(d.get("nom") or mots(lg, "pourcentage de oui", "percentage of yes"), 32).move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 90)))
    base = mn.Line(o.px(R.x0, R.y1), o.px(R.x1 + 20, R.y1), color=ENCRE, stroke_width=6)
    vrai = mn.Line(o.px(X(100 * p), R.y1), o.px(X(100 * p), R.y0 - 10), color=ENCRE, stroke_width=7).set_z_index(3)
    nom = o.texte(mots(lg, "vraie valeur : ", "true value: ") + court(100 * p, lg) + (" %" if lg == "fr" else "%"), 36).move_to(o.px(X(100 * p), R.y0 - 44))
    pas = (R.y1 - R.y0 - 30) / len(K)
    segs, touche = [], []
    for i, k in enumerate(K):
        q = k / n
        m = marge(q, n)
        ok = abs(q - p) <= m
        touche.append(ok)
        c = BLEU if ok else ALERTE
        y = R.y0 + 20 + (i + 0.5) * pas
        trait = mn.Line(o.px(X(100 * (q - m)), y), o.px(X(100 * (q + m)), y), color=c, stroke_width=9 if ok else 13)
        bouts = [mn.Line(o.px(X(100 * (q + s * m)), y - 9), o.px(X(100 * (q + s * m)), y + 9), color=c, stroke_width=7) for s in (-1, 1)]
        segs.append(mn.VGroup(trait, *bouts, mn.Dot(o.px(X(100 * q), y), radius=o.lg_px(10), color=OR, stroke_color=ENCRE, stroke_width=3)).set_z_index(4))
        segs[-1][-1].set_z_index(6)
    xc = (R.x1 + x1) / 2 + 20
    H = y1 - y0
    larg = o.lg_px(x1 - R.x1 - 70)

    def ajuster(c, y):
        if c.width > larg:
            c.scale_to_fit_width(larg)
        return c.move_to(o.px(xc, y))

    q = K[0] / n
    un = ajuster(o.carte(mn.VGroup(o.texte((d["unite"] + " 1") if d.get("unite") else mots(lg, "sondage 1", "poll 1"), 38),
                                   o.formule(rf"\hat{{p}}={tex(court(100 * q, lg, 1))}{_pc(lg)}", taille=72),
                                   o.formule(rf"\pm\,{tex(court(100 * marge(q, n), lg, 1))}", taille=72)).arrange(mn.DOWN, buff=o.lg_px(20)), fond=BLANC), y0 + H * 0.24)
    nb = sum(touche)
    bilan = ajuster(o.carte(mn.VGroup(o.texte(mots(lg, "touchent la vraie valeur", "hit the true value"), 36, BLEU),
                                      o.formule(rf"\dfrac{{{nb}}}{{{len(K)}}}={tex(court(100 * nb / len(K), lg, 1))}{_pc(lg)}", taille=84)).arrange(mn.DOWN, buff=o.lg_px(22)),
                            fond=CLAIR[OR]), y0 + H * 0.66)

    def e_axe():
        return o.Suite([[mn.Create(base), mn.FadeIn(g)], [mn.Create(vrai), mn.FadeIn(nom)], 0.3])

    def e_un():
        return o.Suite([[mn.GrowFromCenter(segs[0][-1])], [mn.Create(mn.VGroup(*segs[0][:-1]))], [mn.FadeIn(un, scale=1.1)], 0.5])

    def e_autres():
        return [mn.LaggedStart(*[mn.GrowFromCenter(s) for s in segs[1:]], lag_ratio=0.6)]

    def e_bilan():
        rates = [s for s, ok in zip(segs, touche) if not ok]
        return o.Suite([[mn.Indicate(s, color=ALERTE, scale_factor=1.25) for s in rates] or [mn.Indicate(vrai)], [mn.FadeIn(bilan, scale=1.1)], 0.8])

    return [e_axe, e_un, e_autres, e_bilan]


# ---------------------------------------------------------------- un résultat, sa marge, un seuil
def marge_sondage(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    p, N, seuil = d["p"], d["tailles"], d["seuil"]
    R = Repere(o, x0 + 90, y0 + 120, x0 + (x1 - x0) * 0.66, y1 - 125)
    X, g = _abscisses(o, R, d["axe"])
    g.add(o.texte(d.get("nom") or mots(lg, "pourcentage", "percentage"), 32).move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 90)))
    base = mn.Line(o.px(R.x0, R.y1), o.px(R.x1 + 20, R.y1), color=ENCRE, stroke_width=6)
    pc = " %" if lg == "fr" else "%"
    ligne = mn.Line(o.px(X(seuil), R.y1), o.px(X(seuil), R.y0 - 10), color=ALERTE, stroke_width=9).set_z_index(3)
    nom_s = o.texte(court(seuil, lg) + pc, 42, ALERTE).move_to(o.px(X(seuil), R.y0 - 48))
    est = mn.DashedLine(o.px(X(100 * p), R.y1), o.px(X(100 * p), R.y0 - 10), color=BLEU, stroke_width=6)
    nom_e = o.formule(rf"\hat{{p}}={tex(court(100 * p, lg, 1))}{_pc(lg)}", taille=56, couleur=BLEU).move_to(o.px(X(100 * p), R.y0 - 48))
    if X(100 * p) - X(seuil) < 190:                                      # noms trop proches : chacun de son côté
        nom_s.move_to(o.px(X(seuil) - 70, R.y0 - 48))
        nom_e.move_to(o.px(X(100 * p) + 90, R.y0 - 48))
    xc = (R.x1 + x1) / 2 + 20
    larg = o.lg_px(x1 - R.x1 - 70)
    pas = (R.y1 - R.y0) / len(N)

    def e_axe():
        return o.Suite([[mn.Create(base), mn.FadeIn(g)], [mn.Create(ligne), mn.FadeIn(nom_s)], [mn.Create(est), mn.FadeIn(nom_e)], 0.3])

    def e_taille(i):
        def etape():
            n = N[i]
            m = marge(p, n)
            a, b = 100 * (p - m), 100 * (p + m)
            dedans = a <= seuil <= b
            c = ALERTE if dedans else BLEU
            y = R.y0 + (i + 0.56) * pas
            barre = mn.Rectangle(width=o.lg_px(X(b) - X(a)), height=o.lg_px(54), color=ENCRE, stroke_width=6, fill_color=CLAIR[c],
                                 fill_opacity=1).move_to(o.px((X(a) + X(b)) / 2, y)).set_z_index(1)
            pt = mn.Dot(o.px(X(100 * p), y), radius=o.lg_px(17), color=OR, stroke_color=ENCRE, stroke_width=4).set_z_index(5)
            bornes = mn.VGroup(o.texte(court(a, lg, 1), 36).move_to(o.px(X(a), y - 58)), o.texte(court(b, lg, 1), 36).move_to(o.px(X(b), y - 58))).set_z_index(5)
            fond = mn.VGroup(*[mn.Rectangle(width=t.width + o.lg_px(16), height=t.height + o.lg_px(12), stroke_width=0, fill_color="#FFFDF8", fill_opacity=1)
                               .move_to(t) for t in bornes]).set_z_index(4)
            titre = mn.VGroup(o.formule(rf"n={tex(court(n, lg, 0))}", taille=58), o.formule(rf"\pm\,{tex(court(100 * m, lg, 1))}", taille=58, couleur=c)).arrange(mn.RIGHT, buff=o.lg_px(40))
            mot = o.texte((mots(lg, "contient ", "contains ") if dedans else mots(lg, "ne contient pas ", "does not contain ")) + court(seuil, lg) + pc, 36, c)
            verdict = o.texte(mots(lg, "on ne peut pas trancher", "no conclusion") if dedans else mots(lg, "on peut trancher", "we can conclude"), 36)
            carte = o.carte(mn.VGroup(titre, mot, verdict).arrange(mn.DOWN, buff=o.lg_px(18)), fond=BLANC)
            if carte.width > larg:
                carte.scale_to_fit_width(larg)
            carte.move_to(o.px(xc, y))
            return o.Suite([[mn.GrowFromCenter(pt)], [mn.GrowFromCenter(barre)], [mn.FadeIn(fond), mn.FadeIn(bornes)], [mn.FadeIn(carte, scale=1.1)], 0.8])
        return etape

    return [e_axe] + [e_taille(i) for i in range(len(N))]


# ---------------------------------------------------------------- p(1 − p) est au plus 1/4
def variance_proportion(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    R = Repere(o, x0 + 150, y0 + 100, x0 + (x1 - x0) * 0.62, y1 - 125)
    haut = 0.3
    X, g = _abscisses(o, R, {"min": 0, "max": 1, "pas": 0.1})
    g.add(R.graduation(0, haut, 0.05, lg, dec=2))
    g.add(o.formule("p", taille=52).move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 90)))
    pt = lambda p: o.px(X(p), R.y(p * (1 - p), 0, haut))                  # noqa: E731
    courbe = mn.VMobject(color=BLEU, stroke_width=10).set_points_as_corners([pt(i / 200) for i in range(201)])
    nom = o.formule(r"p\times(1-p)", taille=62, couleur=BLEU).move_to(o.px(X(0.72), R.y(0.1, 0, haut)))
    xc = (R.x1 + x1) / 2 + 20
    larg = o.lg_px(x1 - R.x1 - 60)
    H = y1 - y0

    def ligne(p, c):
        guide = mn.VGroup(mn.DashedLine(o.px(X(p), R.y1), pt(p), color=c, stroke_width=6),
                          mn.DashedLine(pt(p), o.px(R.x0, R.y(p * (1 - p), 0, haut)), color=c, stroke_width=6))
        rond = mn.Dot(pt(p), radius=o.lg_px(17), color=c, stroke_color=ENCRE, stroke_width=4).set_z_index(5)
        f = o.formule(rf"{tex(court(p, lg))}\times {tex(court(1 - p, lg))}={tex(court(p * (1 - p), lg, 4))}", taille=58)
        c_ = o.carte(f, fond=BLANC, marge=18)
        if c_.width > larg:
            c_.scale_to_fit_width(larg)
        return guide, rond, c_

    def e_courbe():
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(g)], [mn.Create(courbe)], [mn.FadeIn(nom)], 0.3])

    def e_lectures():
        temps = []
        for i, p in enumerate(d["lectures"]):
            gd, r, c = ligne(p, GRIS)
            c.move_to(o.px(xc, y0 + H * (0.13 + 0.17 * i)))
            temps += [[mn.Create(gd), mn.GrowFromCenter(r)], [mn.FadeIn(c, scale=1.1)]]
        return o.Suite(temps + [0.4])

    def e_sommet():
        gd, r, _ = ligne(0.5, ALERTE)
        c = o.carte(o.formule(r"p\times(1-p)\leq\dfrac{1}{4}", taille=84), fond=OR)
        if c.width > larg:
            c.scale_to_fit_width(larg)
        c.move_to(o.px(xc, y0 + H * 0.76))
        return o.Suite([[mn.Create(gd), mn.GrowFromCenter(r)], [mn.FadeIn(c, scale=1.2)], 0.8])

    return [e_courbe, e_lectures, e_sommet]


SONDAGES = {f.__name__: f for f in (erreur_standard_n, sondages_repetes, marge_sondage, variance_proportion)}
