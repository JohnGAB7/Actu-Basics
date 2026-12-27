"""Animations vectorielles de l'exploration d'un jeu de données (côté Manim) : nettoyer un tableau, comparer deux
groupes à x égal. Mêmes règles et mêmes outils que animations.py, qui enregistre ces animations à la fin."""
from __future__ import annotations

from animations import CLAIR, TRAIT, court, mots, tex
from liaisons import Nuage, droite, signe
from rendu_manim import ALERTE, BLANC, BLEU, ENCRE, GRIS, OR

PALE = "#E4E6E9"                                       # gris clair opaque : ligne écartée


def nettoyer_table(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    lignes, k, n = d["lignes"], len(d["colonnes"]), len(d["lignes"])
    par = (n + 1) // 2
    bloc = 640                                                            # largeur d'un bloc de lignes
    h = min(88, (y1 - y0 - 50) / (par + 1))
    poids = [max(len(str(v)) for v in [d["colonnes"][c]] + [l[c] for l in lignes]) + 2 for c in range(k)]
    bords = [bloc * sum(poids[:c]) / sum(poids) for c in range(k + 1)]
    haut = y0 + ((y1 - y0) - h * (par + 1)) / 2
    entetes, rangs = mn.VGroup(), []
    for b in range(2):
        bx = x0 + 30 + b * (bloc + 30)
        entetes.add(mn.Rectangle(width=o.lg_px(bloc), height=o.lg_px(h), color=ENCRE, fill_color=ENCRE, fill_opacity=1,
                                 stroke_width=TRAIT).move_to(o.px(bx + bloc / 2, haut + h / 2)))
        for c in range(k):
            entetes.add(o.texte(d["colonnes"][c], 32, BLANC).move_to(o.px(bx + (bords[c] + bords[c + 1]) / 2, haut + h / 2)))
    for i, l in enumerate(lignes):
        bx, cy = x0 + 30 + (i // par) * (bloc + 30), haut + h * (i % par + 1.5)
        fond = mn.Rectangle(width=o.lg_px(bloc), height=o.lg_px(h), color=ENCRE, fill_color=BLANC, fill_opacity=1,
                            stroke_width=4).move_to(o.px(bx + bloc / 2, cy))
        mots_ = mn.VGroup(*[o.texte(l[c], 36).move_to(o.px(bx + (bords[c] + bords[c + 1]) / 2, cy)) for c in range(k)])
        rangs.append((fond, mots_, bx, cy))

    xc = (x0 + 30 + 2 * bloc + 30 + x1) / 2                               # colonne du compte, à droite
    larg = x1 - (x0 + 30 + 2 * bloc + 30) - 70
    comptes = []

    def carte(texte, fond=BLANC, couleur=ENCRE):
        """Carte du compte des lignes, empilée sous la précédente."""
        t = mn.VGroup(*[o.texte(s, 38, couleur) for s in texte.split("\n")]).arrange(mn.DOWN, buff=o.lg_px(8))
        if t.width > o.lg_px(larg - 40):
            t.scale_to_fit_width(o.lg_px(larg - 40))
        r = o.carte(t, fond=fond, marge=18)
        sommet = comptes[-1].get_bottom()[1] - o.lg_px(30) if comptes else o.px(0, haut)[1]
        r.move_to(o.px(xc, 0)).shift(mn.UP * (sommet - r.get_top()[1]))
        comptes.append(r)
        return r

    i, j = d["doublon"]
    cor, m = d["corriger"], d["manquante"]

    def barrer(r, couleur):
        _, _, bx, cy = rangs[r]
        return mn.Line(o.px(bx + 14, cy), o.px(bx + bloc - 14, cy), color=couleur, stroke_width=9)

    def e_table():
        return o.Suite([[mn.FadeIn(entetes)],
                        [mn.LaggedStart(*[mn.FadeIn(mn.VGroup(f, t)) for f, t, _, _ in rangs], lag_ratio=0.3)] , 0.6,
                        [mn.FadeIn(carte(mots(lg, f"{n} lignes", f"{n} rows")))]])

    def e_copie():
        return o.Suite([[rangs[i][0].animate.set_fill(CLAIR[OR]), rangs[j][0].animate.set_fill(CLAIR[OR])], 0.8,
                        [mn.Create(barrer(j, ALERTE)), rangs[j][0].animate.set_fill(PALE), rangs[j][1].animate.set_color(GRIS)],
                        [rangs[i][0].animate.set_fill(BLANC), mn.FadeIn(carte(mots(lg, "− 1 copie", "− 1 copy"), couleur=ALERTE))]])

    def e_correction():
        _, t, bx, cy = rangs[cor["ligne"]]
        c = cor["colonne"]
        cadre = mn.Rectangle(width=o.lg_px(bords[c + 1] - bords[c] - 8), height=o.lg_px(h - 8), color=ALERTE,
                             stroke_width=9).move_to(o.px(bx + (bords[c] + bords[c + 1]) / 2, cy))
        juste = o.texte(cor["valeur"], 40, BLEU).move_to(t[c])
        return o.Suite([[mn.Create(cadre)], 1.2, [mn.FadeOut(t[c], shift=mn.UP * 0.3), mn.FadeIn(juste, shift=mn.UP * 0.3)],
                        [cadre.animate.set_color(BLEU),
                         mn.FadeIn(carte(mots(lg, f"1 correction\n{lignes[cor['ligne']][c]} devient {cor['valeur']}",
                                                 f"1 correction\n{lignes[cor['ligne']][c]} becomes {cor['valeur']}"), couleur=BLEU))]])

    def e_manque():
        return o.Suite([[rangs[m][0].animate.set_fill(CLAIR[OR])], 0.8,
                        [mn.FadeIn(carte(mots(lg, "− 1 ligne\nincomplète", "− 1 incomplete\nrow"), couleur=ALERTE)),
                         rangs[m][0].animate.set_fill(PALE), rangs[m][1].animate.set_color(GRIS)]])

    def e_bilan():
        return o.Suite([[mn.FadeIn(carte(mots(lg, f"{n - 2} lignes\ncomplètes", f"{n - 2} complete\nrows"), fond=OR), scale=1.3)], 1.0])

    return [e_table, e_copie, e_correction, e_manque, e_bilan]


def groupes_sur_droite(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    A, B = d["groupes"]
    N = Nuage(o, d, x0 + 150, y0 + 110, x0 + (x1 - x0) * 0.66, y1 - 125)
    couleurs = (BLEU, OR)
    points = [N.points(g["x"], g["y"], c) for g, c in zip((A, B), couleurs)]
    legende = mn.VGroup(*[mn.VGroup(mn.Dot(radius=o.lg_px(15), color=c, stroke_color=ENCRE, stroke_width=4), o.texte(g["nom"], 36))
                          .arrange(mn.RIGHT, buff=o.lg_px(14)) for g, c in zip((A, B), couleurs)]) \
        .arrange(mn.DOWN, buff=o.lg_px(16), aligned_edge=mn.LEFT)
    legende.move_to(N.pt(d["axe_x"]["min"], d["axe_y"]["max"]) + mn.RIGHT * (legende.width / 2 + o.lg_px(40)) + mn.DOWN * legende.height / 2)
    a, b = droite(A["x"] + B["x"], A["y"] + B["y"])
    (xa, ya), (xb, yb) = [(sum(g["x"]) / len(g["x"]), sum(g["y"]) / len(g["y"])) for g in (A, B)]
    ecart, part = yb - ya, a * (xb - xa)
    c_ = lambda v: tex(court(v, lg))                                      # noqa: E731
    xc, larg = (N.R.x1 + 60 + x1) / 2, x1 - N.R.x1 - 110
    cartes = []

    def carte(titre, formule_, fond=BLANC, couleur=ENCRE):
        f = o.formule(formule_, taille=70, couleur=couleur)
        g = mn.VGroup(o.texte(titre, 34), f).arrange(mn.DOWN, buff=o.lg_px(16))
        if g.width > o.lg_px(larg - 40):
            g.scale_to_fit_width(o.lg_px(larg - 40))
        r = o.carte(g, fond=fond, marge=20)
        sommet = cartes[-1].get_bottom()[1] - o.lg_px(30) if cartes else o.px(0, y0 + 50)[1]
        r.move_to(o.px(xc, 0)).shift(mn.UP * (sommet - r.get_top()[1]))
        cartes.append(r)
        return r

    def losange(x, y, couleur):
        return mn.Square(side_length=o.lg_px(34), color=ENCRE, stroke_width=5, fill_color=couleur, fill_opacity=1) \
            .rotate(mn.PI / 4).move_to(N.pt(x, y)).set_z_index(8)

    def e_points():
        return o.Suite([[mn.Create(N.axes), mn.FadeIn(N.grad)],
                        [mn.FadeIn(legende[0]), mn.LaggedStart(*[mn.GrowFromCenter(p.set_z_index(5)) for p in points[0]], lag_ratio=0.25)],
                        [mn.FadeIn(legende[1]), mn.LaggedStart(*[mn.GrowFromCenter(p.set_z_index(5)) for p in points[1]], lag_ratio=0.25)]])

    guides = mn.VGroup(*[mn.DashedLine(N.pt(d["axe_x"]["min"], y), N.pt(x, y), color=GRIS, stroke_width=6)
                         for x, y in ((xa, ya), (xb, yb))])

    def e_moyens():
        return o.Suite([[mn.GrowFromCenter(losange(xa, ya, BLEU)), mn.GrowFromCenter(losange(xb, yb, OR))],
                        [mn.Create(guides)],
                        [mn.FadeIn(carte(mots(lg, "écart brut", "raw gap"), rf"{c_(yb)}-{c_(ya)}={c_(ecart)}"))]])

    def e_droite():
        u, v = min(A["x"] + B["x"]), max(A["x"] + B["x"])
        ligne = mn.Line(N.pt(u, a * u + b), N.pt(v, a * v + b), color=ENCRE, stroke_width=8).set_z_index(3)
        return o.Suite([[mn.Create(ligne)],
                        [mn.FadeIn(carte(mots(lg, "droite commune", "shared line"), rf"y={c_(a)}\,x{signe(b, lg)}"))]])

    def e_escalier():
        coin = N.pt(xb, ya)
        plat = mn.Line(N.pt(xa, ya), coin, color=ALERTE, stroke_width=11).set_z_index(6)
        haut_ = mn.Line(coin, N.pt(xb, ya + part), color=ALERTE, stroke_width=11).set_z_index(6)
        t1 = o.formule(rf"{c_(xb - xa)}", taille=70, couleur=ALERTE).next_to(plat, mn.DOWN, buff=o.lg_px(14))
        t2 = o.formule(rf"{c_(part)}", taille=70, couleur=ALERTE).next_to(haut_, mn.RIGHT, buff=o.lg_px(16))
        return o.Suite([[mn.Create(plat), mn.FadeIn(t1)], [mn.Create(haut_), mn.FadeIn(t2)],
                        [mn.FadeIn(carte(d.get("titre_part", mots(lg, "part expliquée", "explained part")),
                                         rf"{c_(a)}\times {c_(xb - xa)}={c_(part)}", couleur=ALERTE))],
                        [mn.FadeIn(carte(mots(lg, "ce qui reste", "what remains"), rf"{c_(ecart)}-{c_(part)}={c_(ecart - part)}", fond=OR), scale=1.2)],
                        0.5])

    return [e_points, e_moyens, e_droite, e_escalier]


EXPLORATION = {f.__name__: f for f in (nettoyer_table, groupes_sur_droite)}
