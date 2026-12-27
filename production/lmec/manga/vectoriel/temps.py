"""Animations vectorielles sur les évolutions dans le temps (côté Manim) : évolutions successives et taux moyen,
indices et changement de base, panier de Laspeyres et de Paasche, moyenne mobile. Mêmes règles et mêmes outils
qu'animations.py, qui enregistre ces animations à la fin."""
from __future__ import annotations

from animations import CLAIR, TRAIT, Repere, court, mots, tex
from rendu_manim import ALERTE, BLANC, BLEU, ENCRE, GRIS, OR


def poids_mobile(ordre: int) -> list[float]:
    """Mêmes poids que catalogue_temps.poids_mobile (ce fichier tourne sans le moteur) ; accord vérifié par les tests."""
    if ordre % 2:
        return [1.0] * ordre
    return [0.5] + [1.0] * (ordre - 1) + [0.5]


def _pourcent(v, lg, dec=1):
    """Évolution signée : « +25 % », « -4 % »."""
    return ("+" if v >= 0 else "-") + court(abs(v), lg, dec) + (" %" if lg == "fr" else "%")


def _egal(v, dec):
    return "=" if abs(v - round(v, dec)) < 1e-9 else r"\approx "


class Temps:
    """Repère d'une série chronologique : dates en abscisse, valeurs graduées en ordonnée."""

    def __init__(self, o, dates, axe, x0, y0, x1, y1, nom=""):
        self.o, self.axe, self.n = o, axe, len(dates)
        self.R = Repere(o, x0, y0, x1, y1)
        mn = o.mn
        self.axes = self.R.axes()
        self.grad = self.R.graduation(axe["min"], axe["max"], axe["pas"], o.lg, taille=30)
        if nom:
            self.grad.add(o.texte(nom, 32).move_to(o.px(x0 - 90, y0 - 62), aligned_edge=mn.LEFT))
        for i, d in enumerate(dates):
            self.grad.add(mn.Line(o.px(self.X(i), y1), o.px(self.X(i), y1 + 12), color=ENCRE, stroke_width=4),
                          o.texte(str(d), 30).move_to(o.px(self.X(i), y1 + 42)))

    def X(self, i):
        return self.R.x0 + (self.R.x1 - self.R.x0) * (i + 0.5) / self.n

    def Y(self, v):
        return self.R.y(v, self.axe["min"], self.axe["max"])

    def pt(self, i, v):
        return self.o.px(self.X(i), self.Y(v))

    def ligne(self, vals, couleur, ep=9, debut=0):
        return self.o.mn.VMobject(color=couleur, stroke_width=ep).set_points_as_corners(
            [self.pt(debut + i, v) for i, v in enumerate(vals)])

    def rond(self, i, v, couleur, r=15):
        return self.o.mn.Dot(self.pt(i, v), radius=self.o.lg_px(r), color=couleur, stroke_color=ENCRE,
                             stroke_width=4).set_z_index(5)


def _borner(o, mob, largeur):
    if mob.width > o.lg_px(largeur):
        mob.scale_to_fit_width(o.lg_px(largeur))
    return mob


# ---------------------------------------------------------------- évolutions successives, puis taux moyen
def chaine_evolutions(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    v, n = d["valeurs"], len(d["valeurs"])
    T = Temps(o, d["dates"], d["axe"], x0 + 165, y0 + 125, x0 + (x1 - x0) * 0.62, y1 - 85, d.get("nom", ""))
    courbe = T.ligne(v, BLEU).set_z_index(2)
    ronds = [T.rond(i, u, BLEU) for i, u in enumerate(v)]
    etiq = []
    for i, u in enumerate(v):                                    # au-dessus ; décalée à gauche si la courbe monte ensuite
        monte = i + 1 < n and v[i + 1] > u
        etiq.append(o.texte(court(u, lg), 34).move_to(o.px(T.X(i) - (45 if monte and i else 0), T.Y(u) - 48)).set_z_index(6))
    coefs = [v[i + 1] / v[i] for i in range(n - 1)]
    glob, moy = v[-1] / v[0], (v[-1] / v[0]) ** (1 / (n - 1))
    xc, larg = (T.R.x1 + x1) / 2 + 25, x1 - T.R.x1 - 90
    H = y1 - y0

    plaques = []
    for i, c in enumerate(coefs):                                # au milieu de chaque segment, à l'écart du trait
        g = o.carte(mn.VGroup(o.formule(rf"\times {tex(court(c, lg, 3))}", taille=58),
                              o.texte(_pourcent((c - 1) * 100, lg), 30, BLEU if c >= 1 else ALERTE)).arrange(mn.DOWN, buff=o.lg_px(8)),
                    fond=CLAIR[BLEU] if c >= 1 else CLAIR[ALERTE], marge=14, bord=4)
        ym = (T.Y(v[i]) + T.Y(v[i + 1])) / 2
        g.move_to(o.px((T.X(i) + T.X(i + 1)) / 2 + 30, min(ym + 140, T.R.y1 - 75))).set_z_index(4)
        plaques.append(g)

    def carte(titre, formules, y, fond, taille=62):
        g = mn.VGroup(o.texte(titre, 36), *[o.formule(f, taille=taille) for f in formules]).arrange(mn.DOWN, buff=o.lg_px(22))
        return _borner(o, o.carte(g, fond=fond), larg).move_to(o.px(xc, y))

    produit = r"\times ".join(tex(court(c, lg, 3)) for c in coefs)
    c_glob = carte(mots(lg, "évolution globale", "overall change"),
                   [produit + "=" + tex(court(glob, lg, 4)), rf"{tex(_pourcent((glob - 1) * 100, lg))}".replace("%", r"\%")], y0 + H * 0.25, BLANC)
    racine = rf"\sqrt[{n - 1}]{{{tex(court(glob, lg, 4))}}}" if n > 3 else rf"\sqrt{{{tex(court(glob, lg, 4))}}}"
    c_moy = carte(mots(lg, "taux moyen", "average rate"),
                  [racine + _egal(moy, 4) + tex(court(moy, lg, 4)), tex(_pourcent((moy - 1) * 100, lg)).replace("%", r"\%")
                   + mots(lg, r"\ \mathrm{par\ an}", r"\ \mathrm{per\ year}")], y0 + H * 0.70, OR)
    regulier = [v[0] * moy ** i for i in range(n)]
    pointille = mn.DashedVMobject(T.ligne(regulier, ALERTE, 8), num_dashes=40).set_z_index(3)
    croix = [T.rond(i, u, OR, 12) for i, u in enumerate(regulier) if 0 < i < n - 1]

    def e_serie():
        return o.Suite([[mn.Create(T.axes), mn.FadeIn(T.grad)], [mn.Create(courbe)],
                        [mn.LaggedStart(*[mn.GrowFromCenter(r) for r in ronds], lag_ratio=0.2),
                         mn.LaggedStart(*[mn.FadeIn(t) for t in etiq], lag_ratio=0.2)], 0.4])

    def e_coefs():
        return o.Suite([[mn.FadeIn(p, scale=1.3)] for p in plaques] + [0.4])

    def e_global():
        return o.Suite([[mn.Indicate(p, color=OR, scale_factor=1.12) for p in plaques], [mn.FadeIn(c_glob, scale=1.2)], 0.6])

    def e_moyen():
        return o.Suite([[mn.FadeOut(*plaques)], [mn.Create(pointille)], [mn.GrowFromCenter(c) for c in croix],
                        [mn.FadeIn(c_moy, scale=1.2)], 0.6])

    return [e_serie, e_coefs, e_global, e_moyen]


# ---------------------------------------------------------------- deux indices, puis changement de base
def indices_base(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    S, b = d["series"], d["nouvelle_base"]
    dates = d["dates"]
    n = len(dates)
    T = Temps(o, dates, d["axe"], x0 + 165, y0 + 115, x0 + (x1 - x0) * 0.66, y1 - 85, mots(lg, "indice", "index"))
    teintes = [BLEU, ALERTE]
    s = mn.ValueTracker(0.0)
    indice = lambda k, i: 100 * S[k]["valeurs"][i] / (S[k]["valeurs"][0] + s.get_value() * (S[k]["valeurs"][b] - S[k]["valeurs"][0]))   # noqa: E731
    xc, larg = (T.R.x1 + x1) / 2 + 45, x1 - T.R.x1 - 130
    H = y1 - y0

    def trace(k):
        vals = [indice(k, i) for i in range(n)]
        return mn.VGroup(T.ligne(vals, teintes[k]), *[T.rond(i, u, teintes[k], 13) for i, u in enumerate(vals)])

    def finales():
        """Dernier indice de chaque série, à droite de la courbe."""
        ys = [T.Y(indice(k, n - 1)) for k in range(2)]
        manque = 46 - abs(ys[0] - ys[1])                         # étiquettes trop proches : écartées, sans changer d'ordre
        if manque > 0:
            sens = 1 if ys[0] >= ys[1] else -1
            ys = [ys[0] + sens * manque / 2, ys[1] - sens * manque / 2]
        return mn.VGroup(*[o.texte(court(indice(k, n - 1), lg, 1), 38, teintes[k])
                           .move_to(o.px(T.X(n - 1) + 28, ys[k]), aligned_edge=mn.LEFT) for k in range(2)]).set_z_index(6)

    cent = mn.DashedLine(o.px(T.R.x0, T.Y(100)), o.px(T.R.x1, T.Y(100)), color=GRIS, stroke_width=5)
    noms = [o.carte(o.texte(S[k]["nom"], 36, teintes[k]), marge=16, bord=4) for k in range(2)]
    mn.VGroup(*noms).arrange(mn.DOWN, buff=o.lg_px(18)).move_to(o.px(xc, y0 + H * 0.16))
    anneau = lambda i: mn.Circle(radius=o.lg_px(36), color=OR, stroke_width=11).move_to(T.pt(i, 100)).set_z_index(7)   # noqa: E731

    def pancarte(i):
        t = mn.VGroup(o.texte(mots(lg, "base 100", "base 100"), 38), o.texte(mots(lg, "en ", "in ") + str(dates[i]), 38)).arrange(mn.DOWN, buff=o.lg_px(8))
        return o.carte(t, fond=OR, marge=22).move_to(o.px(xc, y0 + H * 0.45))

    p0, p1 = pancarte(0), pancarte(b)
    a0 = anneau(0)
    etat = {}

    def e_series():
        etat["c"] = [trace(0), trace(1)]
        return o.Suite([[mn.Create(T.axes), mn.FadeIn(T.grad), mn.Create(cent)], [mn.Create(a0), mn.FadeIn(p0, scale=1.2)],
                        [mn.FadeIn(noms[0]), mn.Create(etat["c"][0][0])], [mn.GrowFromCenter(r) for r in etat["c"][0][1:]],
                        [mn.FadeIn(noms[1]), mn.Create(etat["c"][1][0])], [mn.GrowFromCenter(r) for r in etat["c"][1][1:]]])

    def e_lecture():
        etat["f"] = finales()
        return o.Suite([[mn.FadeIn(etat["f"][0], scale=1.6)], [mn.FadeIn(etat["f"][1], scale=1.6)], 0.6])

    def e_base():
        # les pièces fixes laissent la place aux pièces qui suivent la base
        for m in etat["c"] + [etat["f"]]:
            o.scene.remove(m, *m)
        vifs = [mn.always_redraw(lambda k=k: trace(k)) for k in range(2)] + [mn.always_redraw(finales)]
        o.scene.add(*vifs)
        return o.Suite([[mn.ReplacementTransform(p0, p1), a0.animate.move_to(T.pt(b, 100))],
                        [s.animate(rate_func=mn.smooth).set_value(1.0)], 0.6])

    def e_meme():
        i, j = b, n - 1
        k = d.get("serie_lue", 0)
        v = S[k]["valeurs"]
        a, z = 100 * v[i] / v[0], 100 * v[j] / v[0]
        q = v[j] / v[i]
        g = mn.VGroup(o.texte(f"{S[k]['nom']}, {dates[i]}-{dates[j]}", 32, teintes[k]),
                      o.formule(rf"\dfrac{{{tex(court(z, lg, 1))}}}{{{tex(court(a, lg, 1))}}}=\dfrac{{{tex(court(100 * q, lg, 1))}}}{{100}}", taille=64),
                      o.formule(_egal(q, 3) + tex(court(q, lg, 3)), taille=64)).arrange(mn.DOWN, buff=o.lg_px(18))
        c = _borner(o, o.carte(g, fond=BLANC), larg + 60).move_to(o.px(xc, y0 + H * 0.78))
        o.dans_zone(c)
        return o.Suite([[mn.FadeIn(c, scale=1.2)], 0.8])

    return [e_series, e_lecture, e_base, e_meme]


# ---------------------------------------------------------------- panier : Laspeyres puis Paasche
def panier_prix(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    B, (a0, a1) = d["biens"], d["dates"]
    paasche = all("q1" in b for b in B)
    teintes = [(CLAIR[BLEU], BLEU), (CLAIR[OR], OR), (CLAIR[ALERTE], ALERTE), (BLANC, GRIS)]
    cout = lambda p, q: [b[p] * b[q] for b in B]   # noqa: E731
    colonnes = [("p0", "q0"), ("p1", "q0")] + ([("p0", "q1"), ("p1", "q1")] if paasche else [])
    maxi = max(sum(cout(*c)) for c in colonnes)
    bas, haut = y1 - 125, y0 + 95
    W, H = x1 - x0, y1 - y0
    centres = [0.09, 0.235, 0.43, 0.575] if paasche else [0.16, 0.42]
    larg = W * (0.125 if paasche else 0.18)
    xc, lc = x0 + W * (0.835 if paasche else 0.78), W * (0.30 if paasche else 0.36)
    an = {"0": str(a0), "1": str(a1)}

    def barre(k):
        p, q = colonnes[k]
        x, y, segs = x0 + W * centres[k], bas, []
        for b, m, (clair, trait) in zip(B, cout(p, q), teintes):
            h = m / maxi * (bas - haut)
            r = mn.Rectangle(width=o.lg_px(larg), height=o.lg_px(h), color=ENCRE, stroke_width=5, fill_color=clair, fill_opacity=1)
            t = _borner(o, o.texte(f"{b['nom']} {court(m, lg)}", 30), larg - 16)
            segs.append(mn.VGroup(r, t).move_to(o.px(x, y - h / 2)))
            y -= h
        total = o.texte(court(sum(cout(p, q)), lg), 40).move_to(o.px(x, y - 34))
        pied = mn.VGroup(o.texte(mots(lg, "prix ", "prices ") + an[p[1]], 30, ALERTE if p == "p1" else ENCRE),
                         o.texte(mots(lg, "quantités ", "quantities ") + an[q[1]], 30, BLEU if q == "q1" else ENCRE)).arrange(mn.DOWN, buff=o.lg_px(10))
        _borner(o, pied, larg).move_to(o.px(x, bas + 58))
        return segs, total, pied

    barres = [barre(k) for k in range(len(colonnes))]
    sol = mn.Line(o.px(x0 + 30, bas), o.px(x0 + W * (0.66 if paasche else 0.55), bas), color=ENCRE, stroke_width=TRAIT)

    def carte(lettre, k, y, fond):
        n0, n1 = sum(cout(*colonnes[k])), sum(cout(*colonnes[k + 1]))
        i = 100 * n1 / n0
        g = mn.VGroup(o.texte("Laspeyres" if lettre == "L" else "Paasche", 40),
                      o.formule(rf"{lettre}=100\times\dfrac{{{tex(court(n1, lg))}}}{{{tex(court(n0, lg))}}}", taille=58),
                      o.formule(rf"{lettre}{_egal(i, 1)}{tex(court(i, lg, 1))}", taille=70)).arrange(mn.DOWN, buff=o.lg_px(20))
        return _borner(o, o.carte(g, fond=fond), lc).move_to(o.px(xc, y))

    c_l = carte("L", 0, y0 + H * (0.25 if paasche else 0.45), OR)

    def monter(k):
        segs, total, pied = barres[k]
        return [[mn.FadeIn(pied)], [mn.LaggedStart(*[mn.FadeIn(s, shift=mn.UP * 0.3) for s in segs], lag_ratio=0.4)], [mn.FadeIn(total, scale=1.4)]]

    def e_base():
        return o.Suite([[mn.Create(sol)]] + monter(0) + [0.3])

    def e_aujourdhui():
        return o.Suite(monter(1) + [0.3])

    def e_laspeyres():
        return o.Suite([[mn.FadeIn(c_l, scale=1.2)], 0.8])

    etapes = [e_base, e_aujourdhui, e_laspeyres]
    if paasche:
        c_p = carte("P", 2, y0 + H * 0.72, CLAIR[BLEU])

        def e_paasche():
            return o.Suite(monter(2) + monter(3) + [[mn.FadeIn(c_p, scale=1.2)], 0.4])

        etapes.append(e_paasche)
    return etapes


# ---------------------------------------------------------------- moyenne mobile : la fenêtre glisse
def moyenne_mobile(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    v, k = d["valeurs"], d["ordre"]
    n, w = len(v), poids_mobile(k)
    m = len(w) // 2
    T = Temps(o, d["dates"], d["axe"], x0 + 145, y0 + 235, x1 - 70, y1 - 85, d.get("nom", ""))
    brute = T.ligne(v, BLEU, 8).set_z_index(2)
    ronds = [T.rond(i, u, BLEU, 13) for i, u in enumerate(v)]
    lisse = {t: sum(p * v[t - m + j] for j, p in enumerate(w)) / k for t in range(m, n - m)}
    pas = T.X(1) - T.X(0)

    def fenetre(t):
        r = mn.Rectangle(width=o.lg_px(pas * (len(w) - 0.16)), height=o.lg_px(T.R.y1 - T.R.y0 + 20), color=OR, stroke_width=9,
                         fill_color=CLAIR[OR], fill_opacity=1)
        return r.move_to(o.px(T.X(t), (T.R.y0 + T.R.y1) / 2)).set_z_index(-2)

    def calcul(t):
        termes = [(r"\frac{1}{2}\!\times\!" if p == 0.5 else "") + tex(court(v[t - m + j], lg)) for j, p in enumerate(w)]
        f = o.formule(rf"\dfrac{{{'+'.join(termes)}}}{{{k}}}{_egal(lisse[t], 2)}{tex(court(lisse[t], lg))}", taille=66)
        return o.carte(f, fond=BLANC, marge=20).move_to(o.px((x0 + x1) / 2 + 190, y0 + 92))

    points = {t: T.rond(t, u, ALERTE, 16).set_z_index(7) for t, u in lisse.items()}
    courbe = T.ligne([lisse[t] for t in range(m, n - m)], ALERTE, 13, m).set_z_index(6)
    demi = mn.VGroup()
    if k % 2 == 0:                                               # les deux valeurs du bord comptent pour moitié
        demi.add(*[o.formule(r"\times\frac{1}{2}", taille=46).move_to(o.px(T.X(i), T.R.y0 + 22)) for i in (0, 2 * m)])
    etat = {}
    ts = list(range(m, n - m))

    def e_serie():
        return o.Suite([[mn.Create(T.axes), mn.FadeIn(T.grad)], [mn.Create(brute)],
                        [mn.LaggedStart(*[mn.GrowFromCenter(r) for r in ronds], lag_ratio=0.1)], 0.3])

    def e_premiere():
        etat["f"], etat["c"] = fenetre(m), calcul(m)
        return o.Suite([[mn.FadeIn(etat["f"])], [mn.FadeIn(demi)] if len(demi) else 0.01, [mn.FadeIn(etat["c"], scale=1.1)],
                        [mn.FadeIn(points[m], shift=mn.DOWN * 0.8)], 0.5])

    def e_glisse():
        temps = [[mn.FadeOut(demi)]] if len(demi) else []
        for t in ts[1:]:
            def bouge(t=t):
                neuf = calcul(t)
                ancien, etat["c"] = etat["c"], neuf
                return [etat["f"].animate.move_to(o.px(T.X(t), (T.R.y0 + T.R.y1) / 2)), mn.FadeOut(ancien), mn.FadeIn(neuf),
                        mn.FadeIn(points[t], shift=mn.DOWN * 0.5)]
            temps += [bouge, 0.6]
        return o.Suite(temps)

    def e_tendance():
        vides = [mn.Circle(radius=o.lg_px(24), color=GRIS, stroke_width=6).move_to(o.px(T.X(i), T.R.y1 - 34)) for i in range(n) if i not in lisse]
        q = [o.texte("?", 32, GRIS).move_to(c) for c in vides]
        fin = d.get("fin")
        carte = o.carte(o.texte(fin, 40), fond=OR, marge=22).move_to(o.px((x0 + x1) / 2 + 190, y0 + 92)) if fin else None
        return o.Suite([[mn.FadeOut(etat["f"]), mn.FadeOut(etat["c"])], [mn.Create(courbe), brute.animate.set_stroke(color=GRIS, width=5)],
                        [mn.FadeIn(x) for x in vides + q] + ([mn.FadeIn(carte, scale=1.2)] if carte else []), 0.6])

    return [e_serie, e_premiere, e_glisse, e_tendance]


TEMPS = {f.__name__: f for f in (chaine_evolutions, indices_base, panier_prix, moyenne_mobile)}
