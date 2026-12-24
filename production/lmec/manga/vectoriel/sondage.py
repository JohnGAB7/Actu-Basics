"""Animations vectorielles des plans de sondage (côté Manim) : tirer, stratifier, grapper, pondérer. Mêmes règles et
mêmes outils que animations.py, qui enregistre ces animations à la fin."""
from __future__ import annotations

import random

from animations import TRAIT, court, mots, tex
from rendu_manim import ALERTE, BLANC, BLEU, ENCRE, GRIS, OR

PALE = "#D9DDE2"                                       # individu non tiré
COULEURS = (BLEU, OR, ALERTE)


def _deux_points(lg: str) -> str:
    return " : " if lg == "fr" else ": "


def _empiler(o, lignes, larg, taille=38):
    """Lignes de texte centrées, ramenées à la largeur `larg` (pixels) si besoin."""
    mn = o.mn
    g = mn.VGroup(*[o.texte(s, t, c) for s, t, c in lignes]).arrange(mn.DOWN, buff=o.lg_px(16))
    if g.width > o.lg_px(larg):
        g.scale_to_fit_width(o.lg_px(larg))
    return g


# ---------------------------------------------------------------- trois façons de tirer n individus
def plans_tirage(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    b, n, zones = d["par_bloc"], d["n"], d["zones"]
    hasard = random.Random(d.get("graine", 1))
    gx, larg = x0 + 30, (x1 - x0) * 0.70                                  # plan de la ville, 5 blocs sur 2 rangées
    lb, hb = (larg - 4 * 24) / 5, (y1 - y0 - 60 - 30) / 2
    cols = 3 if b == 12 else 2
    rangees = -(-b // cols)
    zone_de = [k for k, z in enumerate(zones) for _ in range(z["blocs"])]
    cadres, points = [], []                                               # points[bloc][individu]
    for i, k in enumerate(zone_de):
        cx, cy = gx + (i % 5) * (lb + 24) + lb / 2, y0 + 30 + (i // 5) * (hb + 30) + hb / 2
        cadres.append(mn.RoundedRectangle(corner_radius=o.lg_px(18), width=o.lg_px(lb), height=o.lg_px(hb), color=COULEURS[k],
                                          stroke_width=8, fill_color=BLANC, fill_opacity=1).move_to(o.px(cx, cy)))
        px, py = lb / (cols + 0.4), hb / (rangees + 0.8)
        r = min(px, py) * 0.33
        points.append([mn.Circle(radius=o.lg_px(r), color=ENCRE, stroke_width=4, fill_color=COULEURS[k], fill_opacity=1)
                       .move_to(o.px(cx + (c - (cols - 1) / 2) * px, cy + (l - (rangees - 1) / 2) * py))
                       for c, l in ((q % cols, q // cols) for q in range(b))])
    tous = [(i, j) for i in range(10) for j in range(b)]
    simple = set(hasard.sample(tous, n))
    strates = set()
    for k in range(len(zones)):
        membres = [t for t in tous if zone_de[t[0]] == k]
        strates |= set(hasard.sample(membres, n * zones[k]["blocs"] // 10))
    tires = sorted(hasard.sample(range(10), n // b))
    grappes = {(i, j) for i in tires for j in range(b)}
    xc, lc = (gx + larg + x1) / 2 + 6, x1 - gx - larg - 60
    etat = {}

    def carte(titre, choisis):
        lignes = [(titre, 42, ENCRE)]
        for k, z in enumerate(zones):
            lignes.append((f"{z['nom']}{_deux_points(lg)}{sum(zone_de[i] == k for i, _ in choisis)}", 40, ENCRE))
        g = _empiler(o, lignes, lc - 50)
        for k in range(len(zones)):
            g[k + 1].align_to(g[1], mn.LEFT)
        pastilles = mn.VGroup(*[mn.Circle(radius=o.lg_px(13), color=ENCRE, stroke_width=4, fill_color=COULEURS[k], fill_opacity=1)
                                .next_to(g[k + 1], mn.LEFT, buff=o.lg_px(12)) for k in range(len(zones))])
        g = mn.VGroup(*g, *pastilles)
        if g.width > o.lg_px(lc - 40):
            g.scale_to_fit_width(o.lg_px(lc - 40))
        return o.carte(g, fond=BLANC, marge=20).move_to(o.px(xc, (y0 + y1) / 2))

    def montrer(titre, choisis, par_bloc=False):
        """Rallume tout le monde, éteint ceux qui ne sont pas tirés, puis change la carte."""
        change = [mn.FadeIn(c := carte(titre, choisis), shift=mn.LEFT * 0.2)]
        if "carte" in etat:
            change.append(mn.FadeOut(etat["carte"]))
        etat["carte"] = c
        rallume = [points[i][j].animate.set_fill(COULEURS[zone_de[i]]).set_stroke(ENCRE, 4) for i, j in tous]
        rallume += [cadres[i].animate.set_stroke(COULEURS[zone_de[i]], 8) for i in range(10)]
        eteint = [points[i][j].animate.set_fill(PALE).set_stroke(PALE, 2) for i, j in tous if (i, j) not in choisis]
        if par_bloc:
            eteint += [cadres[i].animate.set_stroke(ENCRE, 13) for i in tires]
        saut = [mn.Indicate(points[i][j], color=COULEURS[zone_de[i]], scale_factor=1.35) for i, j in sorted(choisis)]
        return o.Suite([rallume, eteint, [mn.LaggedStart(*saut, lag_ratio=0.08)], change, 1.5])

    def e_population():
        legende = [(z["nom"], z["blocs"] * b) for z in zones]
        g = mn.VGroup(*[mn.VGroup(mn.Circle(radius=o.lg_px(15), color=ENCRE, stroke_width=4, fill_color=COULEURS[k], fill_opacity=1),
                                  o.texte(f"{nom}{_deux_points(lg)}{v}", 40)).arrange(mn.RIGHT, buff=o.lg_px(14))
                        for k, (nom, v) in enumerate(legende)]).arrange(mn.DOWN, buff=o.lg_px(20), aligned_edge=mn.LEFT)
        if g.width > o.lg_px(lc - 40):
            g.scale_to_fit_width(o.lg_px(lc - 40))
        etat["carte"] = o.carte(g, fond=BLANC, marge=20).move_to(o.px(xc, (y0 + y1) / 2))
        return o.Suite([[mn.LaggedStart(*[mn.FadeIn(c) for c in cadres], lag_ratio=0.15)],
                        [mn.LaggedStart(*[mn.FadeIn(mn.VGroup(*p)) for p in points], lag_ratio=0.15)],
                        [mn.FadeIn(etat["carte"])], 0.5])

    return [e_population,
            lambda: montrer(mots(lg, "Aléatoire simple", "Simple random"), simple),
            lambda: montrer(mots(lg, "Stratifié", "Stratified"), strates),
            lambda: montrer(mots(lg, "Par grappes", "Cluster"), grappes, par_bloc=True)]


# ---------------------------------------------------------------- ce que la stratification enlève
def variance_strates(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    S, n = d["strates"], d["n"]
    mu = sum(s["poids"] * s["moyenne"] for s in S)
    intra = sum(s["poids"] * s["ecart"] ** 2 for s in S)
    inter = sum(s["poids"] * (s["moyenne"] - mu) ** 2 for s in S)
    neyman = sum(s["poids"] * s["ecart"] for s in S) ** 2
    total = intra + inter
    base, haut = y1 - 215, y0 + 60
    ech = (base - haut) / total
    col = [x0 + (x1 - x0) * f for f in (0.17, 0.52, 0.85)]
    W = 230
    v = lambda x, dec=3: tex(court(x, lg, dec))                           # noqa: E731

    def barre(cx, bas, h, couleur):
        return mn.Rectangle(width=o.lg_px(W), height=o.lg_px(h * ech), color=ENCRE, stroke_width=TRAIT, fill_color=couleur,
                            fill_opacity=1).move_to(o.px(cx, base - (bas + h / 2) * ech))

    def pied(cx, titre, num):
        t = o.texte(titre, 38).move_to(o.px(cx, base + 40))
        f = o.formule(rf"\dfrac{{{v(num)}}}{{{n}}}={v(num / n)}", taille=62).move_to(o.px(cx, base + 142))
        return t, f

    sol = mn.Line(o.px(x0 + 50, base), o.px(x1 - 50, base), color=ENCRE, stroke_width=TRAIT)
    tout = barre(col[0], 0, total, GRIS)
    b_intra, b_inter = barre(col[0], 0, intra, BLEU), barre(col[0], intra, inter, OR)
    n_tout = o.formule(v(total), taille=80, couleur=BLANC).move_to(tout)
    n_intra = o.formule(v(intra), taille=72, couleur=BLANC).move_to(b_intra)
    n_inter = o.formule(v(inter), taille=72).move_to(b_inter)

    def e_total():
        t, f = pied(col[0], mots(lg, "aléatoire simple", "simple random"), total)
        return o.Suite([[mn.Create(sol)], [mn.GrowFromEdge(tout, mn.DOWN)], [mn.FadeIn(n_tout), mn.FadeIn(t)], [mn.FadeIn(f)]])

    def e_parts():
        cote = o.lg_px(20)
        l1 = o.texte(mots(lg, "entre\nles strates", "between\nstrata"), 36).next_to(b_inter, mn.RIGHT, buff=cote)
        l2 = o.texte(mots(lg, "dans\nles strates", "within\nstrata"), 36, BLEU).next_to(b_intra, mn.RIGHT, buff=cote)
        return o.Suite([[mn.FadeOut(n_tout), mn.FadeIn(b_intra), mn.FadeIn(b_inter), mn.FadeOut(tout)],
                        [mn.FadeIn(n_intra), mn.FadeIn(l2)], [mn.FadeIn(n_inter), mn.FadeIn(l1)]])

    def e_prop():
        t, f = pied(col[1], mots(lg, "stratifié proportionnel", "proportional strata"), intra)
        c_intra, c_inter = barre(col[1], 0, intra, BLEU), barre(col[1], intra, inter, OR)
        nb = o.formule(v(intra), taille=72, couleur=BLANC).move_to(c_intra)
        croix = mn.VGroup(mn.Line(c_inter.get_corner(mn.UL), c_inter.get_corner(mn.DR), color=ALERTE, stroke_width=11),
                          mn.Line(c_inter.get_corner(mn.UR), c_inter.get_corner(mn.DL), color=ALERTE, stroke_width=11))
        return o.Suite([[mn.TransformFromCopy(b_intra, c_intra), mn.TransformFromCopy(b_inter, c_inter), mn.FadeIn(t)],
                        [mn.Create(croix)], [mn.FadeOut(mn.VGroup(c_inter, croix), shift=mn.UP * 0.6), mn.FadeIn(nb)], [mn.FadeIn(f)]])

    def e_neyman():
        t, f = pied(col[2], mots(lg, "stratifié, Neyman", "Neyman strata"), neyman)
        c = barre(col[2], 0, neyman, BLEU)
        nb = o.formule(v(neyman), taille=72, couleur=BLANC).move_to(c)
        return o.Suite([[mn.GrowFromEdge(c, mn.DOWN), mn.FadeIn(t)], [mn.FadeIn(nb)], [mn.FadeIn(f)], 0.6])

    return [e_total, e_parts, e_prop, e_neyman]


# ---------------------------------------------------------------- des voisins qui se ressemblent
def effet_grappe(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    m, b, rhos = d["m"], d["b"], d["rhos"]
    hasard = random.Random(d.get("graine", 3))
    par = m // 2
    larg = (x1 - x0) * 0.66
    lb, hb = (larg - 30 - (par - 1) * 22) / par, (y1 - y0 - 90) / 2
    cols = 4 if b <= 20 else 5
    rangees = -(-b // cols)
    boites, points = [], []
    for i in range(m):
        cx, cy = x0 + 30 + (i % par) * (lb + 22) + lb / 2, y0 + 30 + (i // par) * (hb + 30) + hb / 2
        boites.append(mn.RoundedRectangle(corner_radius=o.lg_px(16), width=o.lg_px(lb), height=o.lg_px(hb), color=ENCRE,
                                          stroke_width=TRAIT, fill_color=BLANC, fill_opacity=1).move_to(o.px(cx, cy)))
        px, py = lb / (cols + 0.5), hb / (rangees + 0.6)
        points.append([mn.Circle(radius=o.lg_px(min(px, py) * 0.36), color=ENCRE, stroke_width=4, fill_color=PALE, fill_opacity=1)
                       .move_to(o.px(cx + (q % cols - (cols - 1) / 2) * px, cy + (q // cols - (rangees - 1) / 2) * py))
                       for q in range(b)])
    xc, lc = (x0 + larg + x1) / 2 + 12, x1 - x0 - larg - 70
    etat = {}

    def reponses(rho):
        """Deux réponses possibles, une sur deux en moyenne ; loi bêta par grappe : corrélation rho entre deux voisins."""
        if rho >= 1:
            p = [1.0] * (m // 2) + [0.0] * (m - m // 2)
            hasard.shuffle(p)
        elif rho <= 0:
            p = [0.5] * m
        else:
            a = 0.5 * (1 - rho) / rho
            p = [hasard.betavariate(a, a) for _ in range(m)]
        return [[BLEU if hasard.random() < q else OR for _ in range(b)] for q in p]

    def carte(rho):
        deff = 1 + (b - 1) * rho
        neff = m * b / deff
        egal = "=" if abs(neff - round(neff)) < 1e-9 else r"\approx"
        blocs = mn.VGroup(o.formule(rf"\rho={tex(court(rho, lg))}", taille=96),
                          o.formule(rf"1+{b - 1}\times {tex(court(rho, lg))}={tex(court(round(deff, 4), lg))}", taille=66),
                          o.texte(mots(lg, f"{m * b} réponses valent", f"{m * b} answers are worth"), 38),
                          o.formule(rf"\dfrac{{{m * b}}}{{{tex(court(round(deff, 4), lg))}}}{egal}{round(neff)}", taille=84, couleur=ALERTE)) \
            .arrange(mn.DOWN, buff=o.lg_px(34))
        if blocs.width > o.lg_px(lc - 40):
            blocs.scale_to_fit_width(o.lg_px(lc - 40))
        return o.carte(blocs, fond=BLANC, marge=22).move_to(o.px(xc, (y0 + y1) / 2))

    def e_grappes():
        etat["carte"] = o.carte(_empiler(o, [(mots(lg, f"{m} grappes", f"{m} clusters"), 46, ENCRE),
                                             (mots(lg, f"de {b} personnes", f"of {b} people"), 46, ENCRE),
                                             (f"n = {m * b}", 60, BLEU)], lc - 40), fond=BLANC, marge=22).move_to(o.px(xc, (y0 + y1) / 2))
        return o.Suite([[mn.LaggedStart(*[mn.FadeIn(c) for c in boites], lag_ratio=0.12)],
                        [mn.LaggedStart(*[mn.FadeIn(mn.VGroup(*p)) for p in points], lag_ratio=0.12)], [mn.FadeIn(etat["carte"])]])

    def e_rho(rho):
        def jouer():
            couleurs = reponses(rho)
            nouvelle, ancienne = carte(rho), etat["carte"]
            etat["carte"] = nouvelle
            return o.Suite([[mn.LaggedStart(*[mn.AnimationGroup(*[p.animate.set_fill(c) for p, c in zip(points[i], couleurs[i])])
                                              for i in range(m)], lag_ratio=0.12)],
                            [mn.FadeOut(ancienne)], [mn.FadeIn(nouvelle)], 1.5])
        return jouer

    return [e_grappes] + [e_rho(r) for r in rhos]


# ---------------------------------------------------------------- redonner à chacun sa place : les poids
def poids_echantillon(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    S, axe = d["strates"], d["axe"]
    N, n = sum(s["N"] for s in S), sum(s["n"] for s in S)
    part_e, part_p = [s["n"] / n for s in S], [s["N"] / N for s in S]
    brute = sum(p * s["moyenne"] for p, s in zip(part_e, S))
    juste = sum(p * s["moyenne"] for p, s in zip(part_p, S))
    gx0, gx1 = x0 + 90, x1 - 90
    yb, hb = y0 + 190, 130                                                # barre empilée
    ya = y0 + 520                                                         # axe des moyennes
    t = mn.ValueTracker(0.0)
    X = lambda v: gx0 + (v - axe["min"]) / (axe["max"] - axe["min"]) * (gx1 - gx0)      # noqa: E731
    c_ = lambda v: court(round(v, 3), lg)                                 # noqa: E731
    pc = " %" if lg == "fr" else "%"

    def parts():
        s = t.get_value()
        return [(1 - s) * a + s * b for a, b in zip(part_e, part_p)]

    def barre():
        g, x = mn.VGroup(), gx0
        for k, p in enumerate(parts()):
            w = p * (gx1 - gx0)
            r = mn.Rectangle(width=o.lg_px(w), height=o.lg_px(hb), color=ENCRE, stroke_width=TRAIT, fill_color=COULEURS[k],
                             fill_opacity=1).move_to(o.px(x + w / 2, yb))
            g.add(r, o.texte(f"{c_(round(100 * p, 1))}{pc}", 42, BLANC if k == 0 else ENCRE).move_to(r))
            x += w
        return g

    def noms():
        g, x = mn.VGroup(), gx0
        for s, p in zip(S, parts()):
            w = p * (gx1 - gx0)
            g.add(o.texte(s["nom"], 36).move_to(o.px(x + w / 2, yb - hb / 2 - 34)))
            x += w
        return g

    def repere():
        m = sum(p * s["moyenne"] for p, s in zip(parts(), S))
        tri = mn.Triangle(color=ENCRE, stroke_width=TRAIT, fill_color=ENCRE, fill_opacity=1).scale_to_fit_width(o.lg_px(44)) \
            .move_to(o.px(X(m), ya + 34))
        return mn.VGroup(tri, o.texte(c_(round(m, 2)), 52).next_to(tri, mn.DOWN, buff=o.lg_px(12)))

    ligne = mn.VGroup(mn.Line(o.px(gx0, ya), o.px(gx1, ya), color=ENCRE, stroke_width=TRAIT))
    v = axe["min"]
    while v <= axe["max"]:
        ligne.add(mn.Line(o.px(X(v), ya - 9), o.px(X(v), ya + 9), color=ENCRE, stroke_width=4))
        v += axe["pas"]
    pts = mn.VGroup(*[mn.VGroup(mn.Dot(o.px(X(s["moyenne"]), ya), radius=o.lg_px(17), color=COULEURS[k], stroke_color=ENCRE, stroke_width=4),
                                o.texte(c_(s["moyenne"]), 38).move_to(o.px(X(s["moyenne"]), ya - 48))) for k, s in enumerate(S)])
    unite = o.texte(d.get("unite", ""), 32).move_to(o.px(gx1, ya - 110))
    unite.align_to(o.px(gx1, 0), mn.RIGHT)
    etat = {}

    def titre(texte):
        return o.texte(texte, 42).move_to(o.px((gx0 + gx1) / 2, y0 + 40))

    def e_echantillon():
        etat["titre"] = titre(mots(lg, f"dans l'échantillon : {n} réponses", f"in the sample: {n} answers"))
        etat["b"], etat["n"], etat["r"] = barre(), noms(), repere()   # fixes hors du glissement : textes redessinés seulement là
        return o.Suite([[mn.FadeIn(etat["titre"]), mn.FadeIn(etat["b"]), mn.FadeIn(etat["n"])],
                        [mn.Create(ligne), mn.FadeIn(unite), mn.FadeIn(pts)], [mn.FadeIn(etat["r"])], 0.5])

    def e_poids():
        g, x = mn.VGroup(), gx0
        for s, p in zip(S, part_e):
            w = p * (gx1 - gx0)
            g.add(o.formule(rf"d=\dfrac{{{tex(court(s['N'], lg))}}}{{{s['n']}}}={s['N'] // s['n']}", taille=62, couleur=ENCRE)
                  .move_to(o.px(x + w / 2, yb + hb / 2 + 70)))
            x += w
        etat["poids"] = g
        return o.Suite([[mn.FadeIn(f, shift=mn.DOWN * 0.2)] for f in g])

    def e_glisse():
        neuf = titre(mots(lg, "avec les poids : la forme de la population", "with the weights: the shape of the population"))
        def glisser():
            for cle, f in (("b", barre), ("n", noms), ("r", repere)):
                etat[cle].add_updater(lambda m, f=f: m.become(f()))
            return [t.animate(rate_func=mn.smooth).set_value(1.0)]

        def poser():
            for cle, f in (("b", barre), ("n", noms), ("r", repere)):
                etat[cle].clear_updaters()
                etat[cle].become(f())
            return []

        return o.Suite([[mn.FadeOut(etat["poids"]), mn.FadeOut(etat["titre"])], [mn.FadeIn(neuf)], glisser, poser])

    def e_calcul():
        somme = "+".join(rf"{tex(court(s['N'], lg))}\times {tex(c_(s['moyenne']))}" for s in S)
        f = o.formule(rf"\dfrac{{{somme}}}{{{tex(court(N, lg))}}}={tex(c_(juste))}", taille=74)
        if f.width > o.lg_px(gx1 - gx0 - 60):
            f.scale_to_fit_width(o.lg_px(gx1 - gx0 - 60))
        return o.Suite([[mn.FadeIn(o.carte(f, fond=OR, marge=20).move_to(o.px((gx0 + gx1) / 2, y1 - 95)))], 1.0])

    assert abs(brute - sum(s["n"] * s["moyenne"] for s in S) / n) < 1e-9
    return [e_echantillon, e_poids, e_glisse, e_calcul]


SONDAGE = {f.__name__: f for f in (plans_tirage, variance_strates, effet_grappe, poids_echantillon)}
