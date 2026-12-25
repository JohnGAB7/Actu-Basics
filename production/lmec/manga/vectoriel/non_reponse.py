"""Animations vectorielles des enquêtes (côté Manim) : non-réponse et redressement, calage sur marges, taille efficace
d'un sondage par grappes, poids de réplication. Mêmes règles et mêmes outils que animations.py, qui les enregistre."""
from __future__ import annotations

import math

from animations import CLAIR, TRAIT, Repere, court, fmt, mots, tex
from rendu_manim import ALERTE, BLANC, BLEU, ENCRE, GRIS, OR

PALE = "#E4E6E9"                                       # gris clair opaque : absent du calcul


class Pile:
    """Colonne de cartes empilées de haut en bas, ramenées à la largeur disponible et toujours dans la zone."""

    def __init__(self, o, x0, x1, y, taille=34):
        self.o, self.xc, self.larg, self.y, self.cartes, self.taille = o, (x0 + x1) / 2, x1 - x0, y, [], taille

    def carte(self, *lignes, fond=BLANC, couleur=ENCRE, taille=None):
        """Chaque ligne est un texte, ou une formule si elle commence par « $ »."""
        o, mn, taille = self.o, self.o.mn, taille or self.taille
        g = mn.VGroup(*[o.formule(s[1:], taille=taille * 1.6, couleur=couleur) if s.startswith("$") else o.texte(s, taille, couleur)
                        for s in lignes]).arrange(mn.DOWN, buff=o.lg_px(14))
        if g.width > o.lg_px(self.larg - 44):
            g.scale_to_fit_width(o.lg_px(self.larg - 44))
        r = o.carte(g, fond=fond, marge=18)
        sommet = self.cartes[-1].get_bottom()[1] - o.lg_px(16) if self.cartes else o.px(0, self.y)[1]
        libre = sommet - o.px(0, o.zone[3] - 14)[1]          # la hauteur des polices varie d'une machine à l'autre
        if 0 < libre < r.height:
            r.scale_to_fit_height(libre)
        r.move_to(o.px(self.xc, 0)).shift(mn.UP * (sommet - r.get_top()[1]))
        self.cartes.append(r)
        return r


def pc(v, lg, dec=1):
    return court(v, lg, dec) + (" %" if lg == "fr" else "%")


def _tpc(v, lg, dec=1):
    return tex(court(v, lg, dec)) + r"\,\%"


# ---------------------------------------------------------------- non-réponse et redressement
def redressement(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    G, k = d["groupes"], d["personnes_par_point"]
    sep = x0 + (x1 - x0) * 0.63
    P = Pile(o, sep + 20, x1 - 25, y0 + 18, taille=28)
    haut = (y1 - y0) / 2
    n_c = sum(g["contactes"] for g in G)
    n_r = sum(g["repondants"] for g in G)
    poids = [(g["contactes"] / n_c) / (g["repondants"] / n_r) for g in G]
    pts, noms, legs = [], [], []
    for b, g in enumerate(G):
        gy = y0 + 25 + b * haut
        noms.append(o.texte(g["nom"], 38).move_to(o.px(x0 + 45, gy + 22), aligned_edge=mn.LEFT))
        rangees = math.ceil(g["contactes"] / 10)
        pas_x, pas_y = (sep - x0 - 110) / 10, (haut - 90) / rangees
        r = min(pas_x, pas_y) * 0.36
        pts.append([mn.Dot(o.px(x0 + 55 + pas_x * (i % 10 + 0.5), gy + 58 + pas_y * (i // 10 + 0.5)), radius=o.lg_px(r),
                           color=GRIS, stroke_color=ENCRE, stroke_width=3) for i in range(g["contactes"])])
    tous = [p for q in pts for p in q]
    couleur = lambda g, i: OR if i < g["oui"] else BLEU                   # noqa: E731
    brut = sum(g["oui"] for g in G) / n_r * 100

    def e_tirage():
        return o.Suite([[mn.FadeIn(n) for n in noms],
                        [mn.LaggedStart(*[mn.GrowFromCenter(p) for p in tous], lag_ratio=0.02)],
                        [mn.FadeIn(P.carte(mots(lg, f"1 point = {k} personnes", f"1 dot = {k} people")))]])

    def e_reponse():
        absents = [p for g, q in zip(G, pts) for p in q[g["repondants"]:]]
        taux = [o.texte(mots(lg, f"{fmt(g['repondants'] * k, lg)} réponses sur {fmt(g['contactes'] * k, lg)}",
                             f"{fmt(g['repondants'] * k, lg)} answers out of {fmt(g['contactes'] * k, lg)}"), 32, ALERTE) for g in G]
        for t, n in zip(taux, noms):
            t.next_to(n, mn.RIGHT, buff=o.lg_px(36))
        legs.extend(taux)
        return o.Suite([[p.animate.set_fill(PALE).set_stroke(GRIS, width=2) for p in absents], [mn.FadeIn(t) for t in taux]])

    def e_brut():
        return o.Suite([[p.animate.set_fill(couleur(g, i)) for g, q in zip(G, pts) for i, p in enumerate(q[:g["repondants"]])],
                        [mn.FadeIn(P.carte(d["legende_oui"], couleur=ENCRE, fond=CLAIR[OR]))],
                        [mn.FadeIn(P.carte(mots(lg, "résultat brut", "raw result"),
                                           rf"$\dfrac{{{sum(g['oui'] for g in G) * k}}}{{{n_r * k}}}={_tpc(brut, lg)}", couleur=ALERTE))]])

    def e_poids():
        neufs = [o.texte(mots(lg, "poids ", "weight ") + court(w, lg), 38, BLEU) for w in poids]
        for t, n in zip(neufs, noms):
            t.next_to(n, mn.RIGHT, buff=o.lg_px(36))
        return o.Suite([[mn.FadeOut(t) for t in legs] + [mn.FadeIn(t) for t in neufs],
                        [p.animate.scale(math.sqrt(w)) for w, g, q in zip(poids, G, pts) for p in q[:g["repondants"]]], 0.5])

    def e_redresse():
        num = [g["oui"] * k * w for g, w in zip(G, poids)]
        s = "+".join(tex(court(v, lg)) for v in num)
        return o.Suite([[mn.FadeIn(P.carte(mots(lg, "résultat redressé", "weighted result"),
                                           rf"$\dfrac{{{s}}}{{{n_r * k}}}={_tpc(sum(num) / (n_r * k) * 100, lg)}", fond=OR), scale=1.2)], 0.8])

    def e_verite():
        vrai = sum(g["oui"] + g["oui_absents"] for g in G)
        anims = [p.animate.set_fill(CLAIR[OR] if i < g["oui_absents"] else CLAIR[BLEU])
                 for g, q in zip(G, pts) for i, p in enumerate(q[g["repondants"]:])]
        return o.Suite([anims, [mn.FadeIn(P.carte(mots(lg, "si tous avaient répondu", "if all had answered"),
                                                  rf"$\dfrac{{{vrai * k}}}{{{n_c * k}}}={_tpc(vrai / n_c * 100, lg)}"))], 0.6])

    return [e_tirage, e_reponse, e_brut, e_poids, e_redresse, e_verite]


# ---------------------------------------------------------------- calage sur marges
def calage(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    T0, L, C = d["table"], d["cibles_lignes"], d["cibles_colonnes"]
    n = sum(map(sum, T0))
    # colonnes : noms, deux cellules, total, cible ; lignes : noms, deux cellules, total, cible
    bx = [x0 + 25, x0 + 235, x0 + 475, x0 + 715, x0 + 875, x0 + 1025]
    hy = (y1 - y0 - 40)
    by = [y0 + 20 + hy * f for f in (0, 0.13, 0.41, 0.69, 0.845, 1.0)]
    mx = lambda i: (bx[i] + bx[i + 1]) / 2                                # noqa: E731
    my = lambda i: (by[i] + by[i + 1]) / 2                                # noqa: E731
    cadre = mn.VGroup()
    for i in range(1, 5):
        for j in range(1, 5):
            if i > 2 and j > 2:
                continue
            fond = CLAIR[OR] if 4 in (i, j) else BLANC
            cadre.add(mn.Rectangle(width=o.lg_px(bx[j + 1] - bx[j]), height=o.lg_px(by[i + 1] - by[i]), color=ENCRE, stroke_width=4,
                                   fill_color=fond, fill_opacity=1).move_to(o.px(mx(j), my(i))))
    tot, cib = mots(lg, "total", "total"), mots(lg, "cible", "target")
    noms = mn.VGroup(*[o.texte(s, 32).move_to(o.px(mx(j), my(0))) for j, s in enumerate(d["noms_colonnes"] + [tot, cib], 1)],
                     *[o.texte(s, 32).move_to(o.px(mx(0), my(i))) for i, s in enumerate(d["noms_lignes"] + [tot, cib], 1)])
    cibles = mn.VGroup(*[o.texte(fmt(v, lg), 40).move_to(o.px(mx(4), my(i))) for i, v in enumerate(L, 1)],
                       *[o.texte(fmt(v, lg), 40).move_to(o.px(mx(j), my(4))) for j, v in enumerate(C, 1)])
    cote = min(by[2] - by[1], bx[2] - bx[1]) - 22
    grand = max(max(map(max, T0)), max(L) * 0.75)

    def carre(v, i, j):
        return mn.Square(side_length=o.lg_px(max(30, cote * math.sqrt(min(1, v / grand)))), color=BLEU, stroke_width=3,
                         fill_color=CLAIR[BLEU], fill_opacity=1).move_to(o.px(mx(j + 1), my(i + 1)))

    def nombre(v, x, y, couleur=ENCRE, taille=40):
        return o.texte(court(v, lg, 1), taille, couleur).move_to(o.px(x, y))

    def totaux(T):
        t = [sum(l) for l in T] + [T[0][j] + T[1][j] for j in (0, 1)]
        pos = [(mx(3), my(1)), (mx(3), my(2)), (mx(1), my(3)), (mx(2), my(3))]
        return [nombre(v, x, y, BLEU if abs(v - c) < 0.35 else ALERTE) for v, (x, y), c in zip(t, pos, L + C)]

    def ecart(T):
        return max([abs(sum(l) - c) for l, c in zip(T, L)] + [abs(T[0][j] + T[1][j] - C[j]) for j in (0, 1)]) / n * 100

    etat = {"T": [list(map(float, l)) for l in T0]}
    etat["carres"] = [[carre(etat["T"][i][j], i, j) for j in (0, 1)] for i in (0, 1)]
    etat["nb"] = [[nombre(etat["T"][i][j], mx(j + 1), my(i + 1)) for j in (0, 1)] for i in (0, 1)]
    etat["tot"] = totaux(etat["T"])

    # à droite : l'écart le plus grand entre un total et sa cible, après chaque passage
    gx0, gx1, gy0, gy1 = bx[5] + 95, x1 - 40, y0 + 160, y1 - 90
    passages = 2 * d.get("cycles", 2)
    ecarts = [ecart(etat["T"])]
    R = Repere(o, gx0, gy0, gx1, gy1)
    ymax = math.ceil(ecarts[0] / 5) * 5
    pas = (gx1 - gx0) / (passages + 1)
    titre = mn.VGroup(o.texte(mots(lg, "plus grand écart", "largest gap"), 32),
                      o.texte(mots(lg, "à une cible (points)", "to a target (points)"), 28)).arrange(mn.DOWN, buff=o.lg_px(6)) \
        .move_to(o.px((gx0 + gx1) / 2, y0 + 62))

    def barre(i, e):
        x, h = gx0 + pas * (i + 0.5), max(3.0, e / ymax * (gy1 - gy0))
        r = mn.Rectangle(width=o.lg_px(pas * 0.62), height=o.lg_px(h), color=ENCRE, stroke_width=4, fill_color=ALERTE if e > 0.5 else BLEU,
                         fill_opacity=1).move_to(o.px(x, gy1 - h / 2))
        return r, mn.VGroup(o.texte(court(e, lg, 1) if e >= 0.05 else mots(lg, "0", "0"), 28).move_to(o.px(x, gy1 - h - 24)),
                            o.texte(str(i), 28).move_to(o.px(x, gy1 + 32)))

    def passage(i, rapide=False):
        """Passage i (1, 3… : lignes ; 2, 4… : colonnes) : facteurs, nouvelles cellules, nouveaux totaux."""
        T, lignes = etat["T"], i % 2 == 1
        f = [L[a] / sum(T[a]) for a in (0, 1)] if lignes else [C[b] / (T[0][b] + T[1][b]) for b in (0, 1)]
        N = [[T[a][b] * (f[a] if lignes else f[b]) for b in (0, 1)] for a in (0, 1)]
        etat["T"] = N
        e = ecart(N)
        ecarts.append(e)
        # facteur : sur la cellule du total, juste avant le changement
        fac = []
        for a in (0, 1):
            t = o.texte("x " + court(f[a], lg, 3 if rapide else 3), 36, BLANC)
            c = o.carte(t, fond=ENCRE, marge=10, bord=3)
            c.move_to(o.px(mx(3), my(a + 1)) if lignes else o.px(mx(a + 1), my(3))).set_z_index(9)
            fac.append(c)
        carres = [[carre(N[a][b], a, b) for b in (0, 1)] for a in (0, 1)]
        nb = [[nombre(N[a][b], mx(b + 1), my(a + 1)) for b in (0, 1)] for a in (0, 1)]
        tt = totaux(N)
        change = []
        for a in (0, 1):
            for b in (0, 1):
                change += [mn.Transform(etat["carres"][a][b], carres[a][b]), mn.FadeOut(etat["nb"][a][b]), mn.FadeIn(nb[a][b].set_z_index(4))]
        change += [mn.FadeOut(t) for t in etat["tot"]] + [mn.FadeIn(t) for t in tt]
        etat["nb"], etat["tot"] = nb, tt
        r, t = barre(i, e)
        return [[mn.FadeIn(c, scale=1.3) for c in fac], 0.3 if rapide else 0.9, change + [mn.FadeOut(c) for c in fac],
                [mn.GrowFromEdge(r, mn.DOWN), mn.FadeIn(t)]]

    def e_table():
        r, t = barre(0, ecarts[0])
        cel = [x for l in etat["carres"] for x in l]
        nb = [x.set_z_index(4) for l in etat["nb"] for x in l]
        return o.Suite([[mn.FadeIn(cadre), mn.FadeIn(noms)], [mn.GrowFromCenter(c) for c in cel] + [mn.FadeIn(x) for x in nb],
                        [mn.FadeIn(x) for x in etat["tot"]], [mn.FadeIn(cibles, scale=1.2)],
                        [mn.Create(R.axes()), mn.FadeIn(titre)], [mn.GrowFromEdge(r, mn.DOWN), mn.FadeIn(t)]])

    def e_lignes():
        return o.Suite(passage(1))

    def e_colonnes():
        return o.Suite(passage(2))

    def e_boucle():
        return o.Suite([x for i in range(3, passages + 1) for x in passage(i, True)])

    def e_poids():
        cartes = []
        for a in (0, 1):
            for b in (0, 1):
                w = etat["T"][a][b] / T0[a][b]
                c = o.carte(o.texte(mots(lg, "poids ", "weight ") + court(w, lg), 32), fond=OR, marge=8, bord=4)
                if c.width > (largeur := abs(o.px(mx(2), 0)[0] - o.px(mx(1), 0)[0]) * 0.92):
                    c.scale_to_fit_width(largeur)          # « weight » est plus long que « poids »
                cartes.append(c.move_to(o.px(mx(b + 1), my(a + 1))).set_z_index(9))
        return o.Suite([[mn.FadeOut(x) for l in etat["nb"] for x in l] +
                        [mn.LaggedStart(*[mn.FadeIn(c, scale=1.3) for c in cartes], lag_ratio=0.4)], 0.5])

    return [e_table, e_lignes, e_colonnes, e_boucle, e_poids]


# ---------------------------------------------------------------- taille efficace d'un sondage par grappes
def taille_efficace(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    n, m, rho, mmax = d["n"], d["taille_grappe"], d["rho"], d["axe_m"]["max"]
    f = lambda t: n / (1 + (t - 1) * rho)                                 # noqa: E731
    R = Repere(o, x0 + 150, y0 + 95, x0 + (x1 - x0) * 0.6, y1 - 125)
    X = lambda t: R.x0 + t / mmax * (R.x1 - R.x0)                         # noqa: E731
    Y = lambda v: R.y(v, 0, n * 1.1)                                      # noqa: E731
    grad = mn.VGroup()
    for k in range(round(mmax / d["axe_m"]["pas"]) + 1):
        t = k * d["axe_m"]["pas"]
        grad.add(mn.Line(o.px(X(t), R.y1), o.px(X(t), R.y1 + 13), color=ENCRE, stroke_width=4),
                 o.texte(fmt(t, lg), 30).move_to(o.px(X(t), R.y1 + 40)))
    for k in range(5):
        v = n * k / 4
        grad.add(mn.Line(o.px(R.x0 - 13, Y(v)), o.px(R.x0, Y(v)), color=ENCRE, stroke_width=4))
        t = o.texte(fmt(v, lg), 30)
        grad.add(t.move_to(o.px(R.x0 - 24, Y(v))).shift(mn.LEFT * t.width / 2))
    nx = o.texte(mots(lg, "personnes interrogées par village (m)", "people interviewed per village (m)"), 32).move_to(o.px((R.x0 + R.x1) / 2, R.y1 + 88))
    ny = o.texte(mots(lg, "taille efficace", "effective sample size"), 32).move_to(o.px(R.x0 - 60, y0 + 28), aligned_edge=mn.LEFT)
    ve = f(m)
    # les n réponses en 100 points, rangées à droite
    gx, gy = R.x1 + 90, y0 + 55
    larg = x1 - 35 - gx
    pas = min(larg / 10, (y1 - y0 - 420) / 10)
    dx = (larg - 10 * pas) / 2
    pts = [mn.Dot(o.px(gx + dx + pas * (i % 10 + 0.5), gy + pas * (i // 10 + 0.5)), radius=o.lg_px(pas * 0.36), color=BLEU, stroke_color=ENCRE,
                  stroke_width=3) for i in range(100)]
    P = Pile(o, gx - 10, x1 - 25, gy + 10 * pas + 25)

    def e_axes():
        plat = mn.DashedLine(o.px(X(1), Y(n)), o.px(X(mmax), Y(n)), color=BLEU, stroke_width=8)
        t = o.texte(mots(lg, "ρ = 0 : aucune ressemblance", "ρ = 0: no similarity"), 32, BLEU)
        t.move_to(o.px(X(mmax), Y(n) + 34), aligned_edge=mn.RIGHT)
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(grad), mn.FadeIn(nx), mn.FadeIn(ny)],
                        [mn.LaggedStart(*[mn.GrowFromCenter(p) for p in pts], lag_ratio=0.02)], [mn.Create(plat), mn.FadeIn(t)]])

    def e_courbe():
        c = mn.VMobject(color=ALERTE, stroke_width=9).set_points_smoothly(
            [o.px(X(1 + (mmax - 1) * i / 60), Y(f(1 + (mmax - 1) * i / 60))) for i in range(61)])
        t = o.texte("ρ = " + court(rho, lg), 38, ALERTE).move_to(o.px(X(mmax) - 60, Y(f(mmax)) - 66))
        return o.Suite([[mn.Create(c)], [mn.FadeIn(t)]])

    def e_point():
        g = mn.VGroup(mn.DashedLine(o.px(X(m), R.y1), o.px(X(m), Y(ve)), color=GRIS, stroke_width=6),
                      mn.DashedLine(o.px(X(m), Y(ve)), o.px(R.x0, Y(ve)), color=GRIS, stroke_width=6))
        p = mn.Dot(o.px(X(m), Y(ve)), radius=o.lg_px(16), color=OR, stroke_color=ENCRE, stroke_width=4).set_z_index(5)
        return o.Suite([[mn.Create(g[0])], [mn.GrowFromCenter(p)], [mn.Create(g[1])],
                        [mn.FadeIn(P.carte(rf"$\mathrm{{deff}}=1+{m - 1}\times {tex(court(rho, lg))}={tex(court(1 + (m - 1) * rho, lg))}"))]])

    def e_grille():
        garde = round(ve / n * 100)
        return o.Suite([[mn.LaggedStart(*[p.animate.set_fill(PALE).set_stroke(GRIS, width=2) for p in reversed(pts[garde:])], lag_ratio=0.05)],
                        [mn.FadeIn(P.carte(rf"$\dfrac{{{tex(fmt(n, lg))}}}{{{tex(court(1 + (m - 1) * rho, lg))}}}\approx {round(ve)}", fond=OR), scale=1.2)], 0.6])

    return [e_axes, e_courbe, e_point, e_grille]


# ---------------------------------------------------------------- jackknife : on retire une grappe à la fois
def jackknife(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    vals, noms = d["valeurs"], d["noms"]
    k, th = len(vals), sum(vals) / len(vals)
    sans = [(sum(vals) - v) / (k - 1) for v in vals]
    sep = x0 + (x1 - x0) * 0.5
    R = Repere(o, x0 + 120, y0 + 70, sep - 40, y1 - 85)
    ymax = d["axe"]["max"]
    Y = lambda v: R.y(v, 0, ymax)                                         # noqa: E731
    grad = R.graduation(0, ymax, d["axe"]["pas"], lg)
    pas = (R.x1 - R.x0) / k
    bars, etis = [], []
    for i, v in enumerate(vals):
        xc = R.x0 + pas * (i + 0.5)
        bars.append(mn.Rectangle(width=o.lg_px(pas * 0.6), height=o.lg_px(R.y1 - Y(v)), color=ENCRE, stroke_width=TRAIT, fill_color=BLEU,
                                 fill_opacity=1).move_to(o.px(xc, (R.y1 + Y(v)) / 2)))
        etis.append(mn.VGroup(o.texte(noms[i], 34).move_to(o.px(xc, R.y1 + 36)), o.texte(court(v, lg), 36, BLANC).move_to(o.px(xc, R.y1 - 40)).set_z_index(5)))
    ligne = lambda v, c, ep=8: mn.DashedLine(o.px(R.x0, Y(v)), o.px(R.x1 + 20, Y(v)), color=c, stroke_width=ep).set_z_index(6)  # noqa: E731
    # tableau à droite : groupe retiré, moyenne des autres, écart, carré
    tx = [sep + 20, sep + 235, sep + 430, sep + 620, x1 - 25]
    h = min(84, (y1 - y0 - 220) / (k + 1))
    ty = lambda r: y0 + 35 + h * (r + 0.5)                                # noqa: E731
    mil = lambda c: (tx[c] + tx[c + 1]) / 2                               # noqa: E731
    entete = mn.VGroup(mn.Rectangle(width=o.lg_px(tx[-1] - tx[0]), height=o.lg_px(h), color=ENCRE, fill_color=ENCRE, fill_opacity=1)
                       .move_to(o.px((tx[0] + tx[-1]) / 2, ty(0))),
                       *[o.texte(s, 32, BLANC).move_to(o.px(mil(c), ty(0))) for c, s in enumerate(
                           [mots(lg, "retiré", "removed"), mots(lg, "résultat", "result"), mots(lg, "écart", "gap"), mots(lg, "carré", "square")])])
    fonds = [mn.Rectangle(width=o.lg_px(tx[-1] - tx[0]), height=o.lg_px(h), color=ENCRE, stroke_width=4, fill_color=BLANC, fill_opacity=1)
             .move_to(o.px((tx[0] + tx[-1]) / 2, ty(i + 1))) for i in range(k)]
    sg = lambda v: court(abs(v), lg) if abs(v) < 1e-9 or v > 0 else "−" + court(abs(v), lg)   # noqa: E731

    def e_barres():
        t = o.texte(mots(lg, "moyenne ", "mean ") + court(th, lg), 36, ALERTE).move_to(o.px(R.x0 + 30, Y(ymax) - 20), aligned_edge=mn.LEFT)
        return o.Suite([[mn.Create(R.axes()), mn.FadeIn(grad)],
                        [mn.LaggedStart(*[mn.GrowFromEdge(b, mn.DOWN) for b in bars], lag_ratio=0.3)] , [mn.FadeIn(e) for e in etis],
                        [mn.Create(ligne(th, ALERTE)), mn.FadeIn(t)], [mn.FadeIn(entete)] + [mn.FadeIn(f) for f in fonds]])

    def e_retire():
        temps = []
        for i in range(k):
            l = ligne(sans[i], OR, 10)
            autres = [j for j in range(k) if j != i]
            temps += [[bars[i].animate.set_fill(PALE)] + [bars[j].animate.set_fill(CLAIR[OR]) for j in autres] +
                      [etis[j][1].animate.set_color(ENCRE) for j in range(k)] + [mn.FadeIn(o.texte(noms[i], 38).move_to(o.px(mil(0), ty(i + 1))))],
                      [mn.Create(l), mn.FadeIn(o.texte(court(sans[i], lg), 38).move_to(o.px(mil(1), ty(i + 1))))], 0.4,
                      [mn.FadeOut(l)]]
        temps.append([b.animate.set_fill(BLEU) for b in bars] + [e[1].animate.set_color(BLANC) for e in etis])
        return o.Suite(temps)

    def e_ecarts():
        return o.Suite([[mn.LaggedStart(*[mn.FadeIn(o.texte(sg(s - th), 38, ALERTE).move_to(o.px(mil(2), ty(i + 1)))) for i, s in enumerate(sans)], lag_ratio=0.5)],
                        [mn.LaggedStart(*[mn.FadeIn(o.texte(court((s - th) ** 2, lg), 38).move_to(o.px(mil(3), ty(i + 1)))) for i, s in enumerate(sans)], lag_ratio=0.5)]])

    def e_bilan():
        S = sum((s - th) ** 2 for s in sans)
        v = (k - 1) / k * S
        P = Pile(o, tx[0], tx[-1], ty(k) + h / 2 + 24)
        return o.Suite([[mn.FadeIn(P.carte(rf"$\hat{{V}}=\dfrac{{{k - 1}}}{{{k}}}\times {tex(court(S, lg))}={tex(court(v, lg))}\qquad\sqrt{{{tex(court(v, lg))}}}\approx {tex(court(math.sqrt(v), lg))}",
                                           fond=OR), scale=1.2)], 0.8])

    return [e_barres, e_retire, e_ecarts, e_bilan]


NON_REPONSE = {f.__name__: f for f in (redressement, calage, taille_efficace, jackknife)}
