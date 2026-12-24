"""Animations sur la dérivée (Parcours mathématiques 5), chargées par animations.py ; données : catalogue_derivees.py."""
from __future__ import annotations

from animations import CLAIR, TRAIT, _nb, _Trace, mots
from rendu_manim import ALERTE, BLEU, ENCRE, GRIS, OR


def valeur(coefs, x):
    return sum(c * x ** k for k, c in enumerate(coefs))


def pente(coefs, x):
    return sum(k * c * x ** (k - 1) for k, c in enumerate(coefs) if k)


class _Repere(_Trace):
    """Repère de animations._Trace, pour une fonction quelconque et ses droites, coupées au cadre."""

    def graphe(self, f, u=None, v=None, couleur=BLEU, ep=10):
        u, v = self.ax["min"] if u is None else u, self.ax["max"] if v is None else v
        eps = 1e-6 * (self.ay["max"] - self.ay["min"])
        xs = [u + (v - u) * k / 300 for k in range(301)]
        pts = [self.p(x, f(x)) for x in xs if self.ay["min"] - eps <= f(x) <= self.ay["max"] + eps]
        return self.o.mn.VMobject(color=couleur, stroke_width=ep).set_points_as_corners(pts if len(pts) > 1 else pts * 2)

    def droite(self, a, fa, m, couleur=OR, ep=9, demi=None):
        """Droite de pente m passant par (a, fa) ; `demi` : demi-largeur en abscisse (tout le cadre sinon)."""
        u, v = self.ax["min"], self.ax["max"]
        if demi:
            u, v = max(u, a - demi), min(v, a + demi)
        if abs(m) > 1e-12:
            p, q = sorted((a + (self.ay["min"] - fa) / m, a + (self.ay["max"] - fa) / m))
            u, v = max(u, p), min(v, q)
        return self.o.mn.Line(self.p(u, fa + m * (u - a)), self.p(v, fa + m * (v - a)), color=couleur, stroke_width=ep)


def _limiter(mob, largeur):
    return mob.scale_to_fit_width(largeur) if mob.width > largeur else mob


def secante_tangente(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    c, a, hs, v = d["coefs"], d["a"], d["pas"], d.get("variable", "x")
    nom = d.get("nom", "f")
    f = lambda x: valeur(c, x)                                             # noqa: E731
    T = _Repere(o, d, x0 + 130, y0 + 100, x0 + (x1 - x0) * 0.60, y1 - 80)
    axes, grad = T.axes(d.get("nom_x", ""), d.get("nom_y", ""))
    courbe = T.graphe(f)
    A = T.point(a, f(a), ENCRE)
    h = mn.ValueTracker(float(hs[0]))
    taux = lambda k: (f(a + k) - f(a)) / k                                 # noqa: E731
    corde = lambda: T.droite(a, f(a), taux(h.get_value()), ALERTE, 8)      # noqa: E731
    M = lambda: T.point(a + h.get_value(), f(a + h.get_value()), ALERTE)   # noqa: E731
    lat, bout = f(a), a + hs[0]
    horiz = mn.DashedLine(T.p(a, lat), T.p(bout, lat), color=GRIS, stroke_width=6)
    vert = mn.DashedLine(T.p(bout, lat), T.p(bout, f(bout)), color=GRIS, stroke_width=6)
    eh = o.formule(rf"h={_nb(hs[0], lg)}", taille=48).move_to(o.px((T.X(a) + T.X(bout)) / 2, T.Y(lat) + 38))
    ecart = o.formule(_nb(f(bout) - lat, lg), taille=48).move_to(o.px(T.X(bout) + 50, (T.Y(lat) + T.Y(f(bout))) / 2))
    # tableau des pentes, à droite
    cx = (T.x1 + 70 + x1) / 2
    col = (cx - 185, cx + 85)
    lh = (y1 - y0 - 300) / (len(hs) + 1)
    yl = lambda i: y0 + 70 + lh * i                                        # noqa: E731
    tete = mn.VGroup(o.formule("h", taille=62).move_to(o.px(col[0], yl(0))),
                     _limiter(o.texte(mots(lg, "pente de la corde", "slope of the chord"), 36), o.lg_px(300)).move_to(o.px(col[1], yl(0))),
                     mn.Line(o.px(col[0] - 90, yl(0) + 42), o.px(col[1] + 180, yl(0) + 42), color=ENCRE, stroke_width=TRAIT))
    rangs = [mn.VGroup(o.formule(_nb(k, lg), taille=62).move_to(o.px(col[0], yl(i + 1))),
                       o.formule(_nb(taux(k), lg), taille=62, couleur=ALERTE).move_to(o.px(col[1], yl(i + 1))))
             for i, k in enumerate(hs)]
    fin = o.carte(_limiter(o.formule(rf"{nom}′({_nb(a, lg)})=\lim_{{h\to 0}}\,\dfrac{{{nom}({_nb(a, lg)}+h)-{nom}({_nb(a, lg)})}}{{h}}={_nb(pente(c, a), lg)}",
                                     taille=64), o.lg_px(x1 - T.x1 - 130)), fond=OR, marge=20).move_to(o.px(cx, y1 - 110))
    tangente = T.droite(a, f(a), pente(c, a), OR, 13)
    vifs = {}

    def e1():
        return o.Suite([[mn.Create(axes), mn.FadeIn(grad)], [mn.Create(courbe)], [mn.GrowFromCenter(A)], 0.4])

    def e2():
        p, q = corde(), M()

        def animer():
            o.scene.remove(p, q)
            vifs["c"], vifs["m"] = mn.always_redraw(corde), mn.always_redraw(M)
            o.scene.add(vifs["c"], vifs["m"])
            return [mn.FadeIn(tete), mn.FadeIn(rangs[0], shift=mn.UP * 0.2)]
        return o.Suite([[mn.GrowFromCenter(q)], [mn.Create(p)], [mn.Create(horiz), mn.FadeIn(eh)],
                        [mn.Create(vert), mn.FadeIn(ecart)], animer, 0.6])

    def e3():
        suite = [[mn.FadeOut(mn.VGroup(horiz, vert, eh, ecart))]]
        for i, k in enumerate(hs[1:], 1):
            suite += [lambda k=k: [h.animate(rate_func=mn.smooth).set_value(float(k))], [mn.FadeIn(rangs[i], shift=mn.UP * 0.2)]]
        return o.Suite(suite + [0.4])

    def e4():
        def poser():
            o.scene.remove(vifs["c"], vifs["m"])
            return [mn.Create(tangente)]
        return o.Suite([poser, [mn.FadeIn(fin, scale=1.15)], 1.2])
    return [e1, e2, e3, e4]


def pente_courbe(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    c, r = d["coefs"], d["arrets"]
    f, g = (lambda x: valeur(c, x)), (lambda x: pente(c, x))
    milieu = (x0 + x1) / 2
    T = _Repere(o, d, x0 + 90, y0 + 130, milieu - 90, y1 - 170)
    S = _Repere(o, dict(d, y=d["y_pente"]), milieu + 100, y0 + 130, x1 - 90, y1 - 170)
    ax1, g1 = T.axes()
    ax2, g2 = S.axes()
    t1 = o.texte(mots(lg, "la courbe et sa tangente", "the curve and its tangent"), 40, BLEU).move_to(o.px((T.x0 + T.x1) / 2, y0 + 40))
    t2 = o.texte(mots(lg, "la pente de la tangente", "the slope of the tangent"), 40, ALERTE).move_to(o.px((S.x0 + S.x1) / 2, y0 + 40))
    x = mn.ValueTracker(float(r[0]))
    demi = (d["x"]["max"] - d["x"]["min"]) * 0.22
    tan = lambda: T.droite(x.get_value(), f(x.get_value()), g(x.get_value()), OR, 11, demi)      # noqa: E731
    P = lambda: T.point(x.get_value(), f(x.get_value()), ENCRE)                                  # noqa: E731
    Q = lambda: S.point(x.get_value(), g(x.get_value()), ALERTE)                                 # noqa: E731
    trace = lambda: S.graphe(g, r[0], max(x.get_value(), r[0] + 1e-3), ALERTE)                   # noqa: E731
    courbe = T.graphe(f)

    def note(i):
        return o.formule(rf"x={_nb(r[i], lg)}\ :\ \mathrm{{{mots(lg, 'pente', 'slope')}}}\ {_nb(g(r[i]), lg)}" if lg == "fr" else
                         rf"x={_nb(r[i], lg)}\mathrm{{:\ slope}}\ {_nb(g(r[i]), lg)}", taille=58
                         ).move_to(o.px(x0 + (x1 - x0) * (0.17 + 0.33 * i), y1 - 70))

    def e1():
        p, q, s = tan(), P(), Q()

        def animer():
            o.scene.remove(p, q, s)
            o.scene.add(mn.always_redraw(tan), mn.always_redraw(trace), mn.always_redraw(P), mn.always_redraw(Q))
            return [mn.FadeIn(notes[0])]
        return o.Suite([[mn.Create(ax1), mn.FadeIn(g1), mn.FadeIn(t1)], [mn.Create(courbe)], [mn.GrowFromCenter(q), mn.Create(p)],
                        [mn.Create(ax2), mn.FadeIn(g2), mn.FadeIn(t2)], [mn.GrowFromCenter(s)], animer, 0.5])
    notes = [note(i) for i in range(3)]

    def glisser(i):
        return o.Suite([lambda: [x.animate(rate_func=mn.smooth).set_value(float(r[i]))], lambda: [mn.FadeIn(notes[i])], 0.4])

    def e4():
        fin = o.carte(o.formule(d["derivee"], taille=80), fond=OR).move_to(o.px((S.x0 + S.x1) / 2, y1 - 72))
        return o.Suite([[mn.FadeOut(mn.VGroup(*notes))], [mn.FadeIn(fin, scale=1.15)], 0.8])
    return [e1, lambda: glisser(1), lambda: glisser(2), e4]


def aire_produit(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    U, V, DU, DV = 480, 390, 220, 170                    # côtés dessinés, en pixels
    gx, by = x0 + 160, y1 - 130                           # coin bas gauche du rectangle
    k = mn.ValueTracker(1.0)

    def rect(px, py, w, h, couleur):
        """Rectangle de coin bas gauche (px, py)."""
        return mn.Rectangle(width=o.lg_px(w), height=o.lg_px(h), color=ENCRE, stroke_width=TRAIT, fill_color=couleur,
                            fill_opacity=1).move_to(o.px(px + w / 2, py - h / 2))
    base = rect(gx, by, U, V, CLAIR[BLEU])
    uv = o.formule(r"u\times v", taille=96).move_to(base)
    lu = o.formule("u", taille=66).move_to(o.px(gx + U / 2, by + 50))
    lv = o.formule("v", taille=66).move_to(o.px(gx - 48, by - V / 2))
    droite = lambda: rect(gx + U, by, DU * k.get_value(), V, CLAIR[OR])                          # noqa: E731
    haut = lambda: rect(gx, by - V, U, DV * k.get_value(), CLAIR[OR])                            # noqa: E731
    coin = lambda: rect(gx + U, by - V, DU * k.get_value(), DV * k.get_value(), CLAIR[ALERTE])   # noqa: E731
    ldu = lambda: o.formule(r"\Delta u", taille=50).move_to(o.px(gx + U + DU * k.get_value() / 2 + 6, by + 50))   # noqa: E731
    ldv = lambda: o.formule(r"\Delta v", taille=50).move_to(o.px(gx - 62, by - V - DV * k.get_value() / 2))       # noqa: E731
    m1 = o.formule(r"\Delta u\times v", taille=54).move_to(o.px(gx + U + DU / 2, by - V / 2))
    m2 = o.formule(r"u\times\Delta v", taille=64).move_to(o.px(gx + U / 2, by - V - DV / 2))
    m3 = o.formule(r"\Delta u\times\Delta v", taille=46).move_to(o.px(gx + U + DU / 2, by - V - DV / 2))
    ex0 = gx + U + DU + 70
    ex, larg = (ex0 + x1) / 2, o.lg_px(x1 - ex0 - 50)
    eqs = [o.formule(t, taille=66) for t in (
        r"\Delta(u\times v)=\Delta u\times v+u\times\Delta v+\Delta u\times\Delta v",
        r"\dfrac{\Delta(u\times v)}{h}=\dfrac{\Delta u}{h}\times v+u\times\dfrac{\Delta v}{h}+\dfrac{\Delta u}{h}\times\Delta v",
        r"(u\times v)′=u′\times v+u\times v′")]
    for e, y in zip(eqs, (0.16, 0.44, 0.8)):
        _limiter(e, larg).move_to(o.px(ex, y0 + (y1 - y0) * y))
    zero = o.texte(mots(lg, "le coin tend vers 0", "the corner tends to 0"), 42, ALERTE).move_to(o.px(ex, y0 + (y1 - y0) * 0.6))
    fin = o.carte(eqs[2].scale(1.25), fond=OR)
    fixes = {}

    def e1():
        return o.Suite([[mn.Create(base)], [mn.FadeIn(lu), mn.FadeIn(lv)], [mn.Write(uv)], 0.5])

    def e2():
        k.set_value(0.02)
        vifs = [mn.always_redraw(z) for z in (droite, haut, coin)]
        fixes["v"] = vifs

        def pousser():
            o.scene.add(*vifs)
            return [k.animate(rate_func=mn.smooth).set_value(1.0)]

        def nommer():
            fixes["l"] = [mn.always_redraw(ldu), mn.always_redraw(ldv)]
            return [mn.FadeIn(ldu()), mn.FadeIn(ldv())]
        return o.Suite([pousser, nommer, 0.6])

    def e3():
        return o.Suite([[mn.Write(m1)], [mn.Write(m2)], [mn.Write(m3)], [mn.Write(eqs[0])], 0.5])

    def e4():
        def nettoyer():
            for m in list(o.scene.mobjects):              # étiquettes figées de l'étape 2 : remplacées par les vives
                if m not in (base, uv, lu, lv, m1, m2, m3, eqs[0], k) and m not in fixes["v"]:
                    o.scene.remove(m)
            o.scene.add(*fixes["l"])
            return [mn.Write(eqs[1])]
        return o.Suite([nettoyer, [mn.FadeOut(mn.VGroup(m1, m2, m3))],
                        lambda: [k.animate(rate_func=mn.smooth).set_value(0.12)],
                        [mn.FadeIn(zero)], [mn.FadeIn(fin, scale=1.15)], 0.8])
    return [e1, e2, e3, e4]


def chaine_facteurs(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    f1, f2 = d["facteurs"]
    dx = d["pas"]
    larg_max = x1 - x0 - 700
    base = larg_max / (f1 * f2)                           # longueur dessinée de dx, en pixels
    gx = x0 + 420
    ys = [y0 + (y1 - y0) * t for t in (0.13, 0.43, 0.73)]
    couleurs = (BLEU, OR, ALERTE)
    barres, axes, ecarts, noms = [], [], [], []
    for i, (k, y) in enumerate(zip((1, f1, f1 * f2), ys)):
        axes.append(mn.Arrow(o.px(gx - 40, y + 32), o.px(x1 - 60, y + 32), color=ENCRE, stroke_width=TRAIT, buff=0,
                             tip_length=o.lg_px(20)))
        noms.append(_limiter(o.formule(d["etiquettes"][i], taille=68), o.lg_px(330)).move_to(o.px(x0 + 200, y)))
        barres.append(mn.Rectangle(width=o.lg_px(base * k), height=o.lg_px(58), color=ENCRE, stroke_width=TRAIT,
                                   fill_color=couleurs[i], fill_opacity=1).move_to(o.px(gx + base * k / 2, y)))
        signe = "" if i == 0 else r"\approx " if i == 2 else ""
        ecarts.append(o.formule(signe + _nb(dx * k, lg), taille=58).next_to(barres[-1], mn.RIGHT, buff=o.lg_px(24)))
    fl = [_limiter(o.formule(rf"\times\,{_nb(k, lg)}\qquad {n}", taille=58), o.lg_px(700)).move_to(
        o.px(gx + 330, (ys[i] + ys[i + 1]) / 2 + 16)) for i, (k, n) in enumerate(zip((f1, f2), d["noms"]))]
    fin = o.carte(o.formule(rf"{_nb(f1, lg)}\times {_nb(f2, lg)}={_nb(f1 * f2, lg)}\qquad (f\circ g)′(x)=f\/′(g(x))\times g′(x)", taille=62),
                  fond=OR, marge=18).move_to(o.px((x0 + x1) / 2, y1 - 62))

    def etape(i):
        if i == 0:
            return o.Suite([[mn.FadeIn(noms[0]), mn.Create(axes[0])], [mn.GrowFromEdge(barres[0], mn.LEFT)], [mn.Write(ecarts[0])], 0.4])
        copie = barres[i - 1].copy()
        return o.Suite([[mn.FadeIn(noms[i]), mn.Create(axes[i])], [mn.Write(fl[i - 1])],
                        [mn.ReplacementTransform(copie, barres[i])], [mn.Write(ecarts[i])], 0.4])
    return [lambda: etape(0), lambda: etape(1), lambda: etape(2),
            lambda: o.Suite([[mn.Indicate(f, color=ALERTE) for f in fl], [mn.FadeIn(fin, scale=1.12)], 0.8])]


def approximation_tangente(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    C, n, i0 = d["capital"], d["annees"], d["taux"]
    P = lambda t: C * (1 + t / 100) ** -n                                  # noqa: E731  (t en pour cent)
    m = -n * C * (1 + i0 / 100) ** (-n - 1)                                # pente par unité de taux
    tan = lambda t: P(i0) + m * (t - i0) / 100                             # noqa: E731
    T = _Repere(o, d, x0 + 170, y0 + 100, x0 + (x1 - x0) * 0.58, y1 - 80)
    axes, grad = T.axes(d.get("nom_x", ""), d.get("nom_y", ""))
    courbe = T.graphe(P)
    A = T.point(i0, P(i0), ENCRE)
    droite = T.droite(i0, P(i0), m / 100, OR, 9)
    cx, lim = (T.x1 + 60 + x1) / 2, o.lg_px(x1 - T.x1 - 130)

    def eu(v, dec=2):
        s = f"{abs(v):,.{dec}f}"
        s = s.replace(",", r"\,").replace(".", "{,}") if lg == "fr" else s.replace(",", "{,}")
        return ("-" if v < 0 else "") + s
    pc = r"\,\%" if lg == "fr" else r"\%"

    def carte(t, fond):
        lignes = mn.VGroup(o.formule(rf"i={_nb(t, lg)}{pc}", taille=52),
                           o.formule(rf"\mathrm{{{mots(lg, 'tangente', 'tangent')}}}\quad {eu(tan(t))}", taille=50),
                           o.formule(rf"\mathrm{{{mots(lg, 'prix', 'exact')}\ {mots(lg, 'exact', 'price')}}}\quad {eu(P(t))}", taille=50),
                           o.formule(rf"\mathrm{{{mots(lg, 'erreur', 'error')}}}\quad {eu(P(t) - tan(t))}", taille=50, couleur=ALERTE))
        return o.carte(_limiter(lignes.arrange(mn.DOWN, buff=o.lg_px(12)), lim), fond=fond, marge=16)
    haut = o.carte(_limiter(mn.VGroup(o.formule(rf"P({_nb(i0, lg)}{pc})={eu(P(i0))}", taille=58),
                                      o.formule(rf"P′({_nb(i0, lg)}{pc})={eu(m)}", taille=58)).arrange(mn.DOWN, buff=o.lg_px(16)), lim),
                   marge=20).move_to(o.px(cx, y0 + (y1 - y0) * 0.13))
    tp, tg = i0 + d["petit"], i0 + d["grand"]
    c1, c2 = carte(tp, "#FFFFFF").move_to(o.px(cx, y0 + (y1 - y0) * 0.465)), carte(tg, "#FFFFFF").move_to(o.px(cx, y0 + (y1 - y0) * 0.82))
    pp = T.point(tp, P(tp), ALERTE, 11)
    g1, g2 = T.point(tg, P(tg), BLEU, 13), T.point(tg, tan(tg), OR, 13)
    ecart = mn.Line(T.p(tg, tan(tg)), T.p(tg, P(tg)), color=ALERTE, stroke_width=12)
    guide = mn.DashedLine(o.px(T.X(tg), T.oy), T.p(tg, tan(tg)), color=GRIS, stroke_width=5)

    def e1():
        return o.Suite([[mn.Create(axes), mn.FadeIn(grad)], [mn.Create(courbe)], [mn.GrowFromCenter(A)], 0.4])
    return [e1, lambda: o.Suite([[mn.Create(droite)], [mn.FadeIn(haut, scale=1.1)], 0.5]),
            lambda: o.Suite([[mn.GrowFromCenter(pp)], [mn.FadeIn(c1, scale=1.1)], 0.6]),
            lambda: o.Suite([[mn.Create(guide)], [mn.GrowFromCenter(g1), mn.GrowFromCenter(g2)], [mn.Create(ecart)],
                             [mn.FadeIn(c2, scale=1.1)], 0.6])]


DERIVEES = {f.__name__: f for f in (secante_tangente, pente_courbe, aire_produit, chaine_facteurs, approximation_tangente)}
