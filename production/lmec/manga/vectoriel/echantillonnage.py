"""Animations vectorielles sur l'échantillonnage (côté Manim) : paramètre et statistique, liste de tous les
échantillons, trois distributions à distinguer, effet de la taille. Lois exactes, sans simulation. Mêmes règles et
mêmes outils qu'animations.py, qui enregistre ces animations à la fin."""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import combinations, product

from animations import CLAIR, TRAIT, court, mots, tex
from rendu_manim import ALERTE, BLANC, BLEU, ENCRE, GRIS, OR


def _borner(o, mob, largeur):
    if mob.width > o.lg_px(largeur):
        mob.scale_to_fit_width(o.lg_px(largeur))
    return mob


def _loi_moyenne(probas, n):
    """Même calcul que catalogue_echantillonnage.loi_moyenne (ce fichier tourne sans le moteur) ; accord testé."""
    loi = [1.0]
    for _ in range(n):
        suite = [0.0] * (len(loi) + len(probas) - 1)
        for i, a in enumerate(loi):
            for j, b in enumerate(probas):
                suite[i + j] += a * b
        loi = suite
    return loi


def _pct(v, lg):
    """Pourcentage affiché ; jamais « 100 % » pour une probabilité strictement inférieure à 1."""
    dec = 1 if v < 1 and round(100 * v) in (0, 100) else 0
    return court(100 * v, lg, dec) + (" %" if lg == "fr" else "%")


# ---------------------------------------------------------------- p fixe, proportion observée variable
def parametre_statistique(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    W, H = x1 - x0, y1 - y0
    c, ech = d["caractere"], d["echantillons"]
    n, k = len(c), len(ech[0])
    cols = 5
    rangs = -(-n // cols)
    larg = W * 0.42
    pas_x, pas_y = larg / cols, (H - 190) / rangs
    r = min(pas_x, pas_y) * 0.30
    centre = [(x0 + 40 + pas_x * (i % cols + 0.5), y0 + 120 + pas_y * (i // cols + 0.5)) for i in range(n)]
    pts = [mn.Circle(radius=o.lg_px(r), color=ENCRE, stroke_width=5, fill_color=OR if c[i] else BLANC, fill_opacity=1)
           .move_to(o.px(*centre[i])) for i in range(n)]
    titre = o.texte(mots(lg, f"population : {n} ", f"population: {n} ") + d["nom"], 38)
    titre = _borner(o, titre, larg + 40).move_to(o.px(x0 + 40 + larg / 2, y0 + 70))
    leg = mn.VGroup(mn.Circle(radius=o.lg_px(15), color=ENCRE, stroke_width=4, fill_color=OR, fill_opacity=1),
                    o.texte(d.get("legende", ""), 34)).arrange(mn.RIGHT, buff=o.lg_px(16))
    leg.move_to(o.px(x0 + 40 + larg / 2, y1 - 34))
    sep = mn.DashedLine(o.px(x0 + larg + 95, y0 + 40), o.px(x0 + larg + 95, y1 - 40), color=GRIS, stroke_width=4)

    xd0, xd1 = x0 + larg + 150, x1 - 60
    p = Fraction(sum(c), n)
    f_p = o.formule(rf"p=\dfrac{{{sum(c)}}}{{{n}}}={tex(court(float(p), lg, 3))}", taille=62)
    carte = o.carte(mn.VGroup(o.texte(mots(lg, "paramètre", "parameter"), 38), f_p).arrange(mn.RIGHT, buff=o.lg_px(34)),
                    fond=OR, marge=20)
    carte.move_to(o.px((xd0 + xd1) / 2, y0 + 105))
    yl = y1 - 95
    X = lambda v: xd0 + 20 + v * (xd1 - xd0 - 40)                                   # noqa: E731
    axe = mn.VGroup(mn.Line(o.px(X(0) - 14, yl), o.px(X(1) + 14, yl), color=ENCRE, stroke_width=TRAIT))
    for j in range(0, 11, 2):
        axe.add(mn.Line(o.px(X(j / 10), yl), o.px(X(j / 10), yl + 14), color=ENCRE, stroke_width=4),
                o.texte(court(j / 10, lg, 1), 30).move_to(o.px(X(j / 10), yl + 42)))
    ligne_p = mn.DashedLine(o.px(X(float(p)), yl), o.px(X(float(p)), yl - 120), color=ALERTE, stroke_width=8)
    nom_p = o.formule("p", taille=56, couleur=ALERTE).move_to(o.px(X(float(p)), yl - 148))

    def lot(j):
        e = ech[j]
        s = sum(c[i] for i in e)
        f = s / k
        anneaux = mn.VGroup(*[mn.Circle(radius=o.lg_px(r + 13), color=BLEU, stroke_width=11).move_to(o.px(*centre[i])) for i in e])
        lig = mn.VGroup(o.texte(mots(lg, f"échantillon {j + 1}", f"sample {j + 1}"), 36, BLEU),
                        o.formule(rf"\hat{{p}}_{j + 1}={s}/{k}={tex(court(f, lg, 3))}", taille=70)).arrange(mn.RIGHT, buff=o.lg_px(30))
        haut = y0 + 215
        dispo = yl - 190 - haut
        lig.move_to(o.px((xd0 + xd1) / 2, haut + dispo * (j + 0.5) / len(ech)))
        pt = mn.Dot(o.px(X(f), yl), radius=o.lg_px(19), color=BLEU, stroke_color=ENCRE, stroke_width=4).set_z_index(5)
        return anneaux, lig, pt

    lots = [lot(j) for j in range(len(ech))]

    def e_pop():
        return o.Suite([[mn.LaggedStart(*[mn.GrowFromCenter(q) for q in pts], lag_ratio=0.06), mn.FadeIn(titre)],
                        [mn.FadeIn(leg), mn.Create(sep)], [mn.FadeIn(carte, scale=1.2)],
                        [mn.Create(axe), mn.Create(ligne_p), mn.FadeIn(nom_p)], 0.6])

    def e_ech(j):
        def etape():
            a, lig, pt = lots[j]
            s = [[mn.FadeOut(lots[j - 1][0])]] if j else []
            fin = [[mn.Indicate(carte, color=OR, scale_factor=1.06), mn.Indicate(nom_p, color=ALERTE)]] if j == len(ech) - 1 else []
            return o.Suite(s + [[mn.LaggedStart(*[mn.Create(u) for u in a], lag_ratio=0.3)], [mn.FadeIn(lig, shift=mn.LEFT * 0.3)],
                                [mn.TransformFromCopy(lig[1], pt)]] + fin + [0.4])
        return etape

    return [e_pop] + [e_ech(j) for j in range(len(ech))]


# ---------------------------------------------------------------- la liste de tous les échantillons
def tous_les_echantillons(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    W, H = x1 - x0, y1 - y0
    v, remise, maxi = d["valeurs"], bool(d.get("remise")), d.get("statistique", "moyenne") == "maximum"
    liste = list(product(v, repeat=2)) if remise else list(combinations(v, 2))
    stat = (lambda e: Fraction(max(e))) if maxi else (lambda e: Fraction(sum(e), 2))
    res = [stat(e) for e in liste]
    N = len(liste)
    lettre = "M" if maxi else r"\bar{x}"
    param = Fraction(max(v)) if maxi else Fraction(sum(v), len(v))
    esp = sum(res, Fraction(0)) / N

    # -- population et paramètre, en haut
    jetons = [mn.VGroup(mn.RoundedRectangle(corner_radius=o.lg_px(12), width=o.lg_px(84), height=o.lg_px(84), color=ENCRE,
                                            stroke_width=5, fill_color=CLAIR[BLEU], fill_opacity=1), o.texte(str(u), 44)) for u in v]
    pop = mn.VGroup(o.texte("population", 38), *jetons).arrange(mn.RIGHT, buff=o.lg_px(22))
    pop.move_to(o.px(x0 + 50, y0 + 78), aligned_edge=mn.LEFT)
    if maxi:
        fp = rf"\mathrm{{max}}={tex(court(float(param), lg))}"
    else:
        fp = rf"\mu=\dfrac{{{'+'.join(str(u) for u in v)}}}{{{len(v)}}}={tex(court(float(param), lg))}"
    c_par = o.carte(o.formule(fp, taille=58), fond=OR, marge=18).move_to(o.px(x1 - 60, y0 + 78), aligned_edge=mn.RIGHT)

    # -- cartes des échantillons, à gauche
    cols = 4 if N > 10 else 2
    lignes = -(-N // cols)
    gx1 = x0 + W * (0.47 if cols == 4 else 0.38)
    haut = y0 + 215
    pasx, pasy = (gx1 - x0 - 30) / cols, min(118, (y1 - 25 - haut) / lignes)
    t_gauche = o.texte(mots(lg, f"{N} échantillons possibles", f"{N} possible samples"), 36)
    t_gauche.move_to(o.px((x0 + 30 + gx1) / 2, haut - 34))
    hc = pasy * 0.78
    cartes = []
    ts, part = (31, 0.33) if cols == 4 else (34, 0.30) if max(v) >= 10 else (42, 0.36)
    for i, (e, s) in enumerate(zip(liste, res)):
        cx, cy = x0 + 30 + pasx * (i % cols + 0.5), haut + pasy * (i // cols + 0.5)
        lc = pasx * 0.92
        fond = mn.RoundedRectangle(corner_radius=o.lg_px(12), width=o.lg_px(lc), height=o.lg_px(hc), color=ENCRE, stroke_width=4,
                                   fill_color=BLANC, fill_opacity=1).move_to(o.px(cx, cy))
        ec = o.texte(mots(lg, " ; ", ", ").join(str(u) for u in e), ts).move_to(o.px(cx - lc * (0.22 if part == 0.36 else 0.17), cy))
        pas = mn.RoundedRectangle(corner_radius=o.lg_px(10), width=o.lg_px(lc * part), height=o.lg_px(hc * 0.74), color=ENCRE,
                                  stroke_width=3, fill_color=CLAIR[OR], fill_opacity=1).move_to(o.px(cx + lc * (0.47 - part / 2), cy))
        cartes.append((mn.VGroup(fond, ec), mn.VGroup(pas, o.texte(court(float(s), lg), ts, ALERTE).move_to(pas))))

    # -- empilement, à droite
    dist = Counter(res)
    vals = sorted(dist)
    lo, hi = min(v), max(v)
    ax0, ax1, base = gx1 + 95, x1 - 70, y1 - 168
    X = lambda u: ax0 + 85 + float((u - lo) / Fraction(hi - lo)) * (ax1 - ax0 - 170)   # noqa: E731
    ecart = min(X(b) - X(a) for a, b in zip(vals, vals[1:]))
    lb = min(ecart * 0.86, 150)
    hb = min((base - (y0 + 300)) / max(dist.values()), 125)
    axe = mn.VGroup(mn.Line(o.px(ax0, base), o.px(ax1, base), color=ENCRE, stroke_width=TRAIT),
                    *[o.texte(court(float(u), lg), 34).move_to(o.px(X(u), base + 34)) for u in vals])
    t_axe = o.formule(lettre, taille=54).move_to(o.px(ax1 + 22, base + 36))
    vus = Counter()
    blocs = []
    for s in res:
        k = vus[s]
        vus[s] += 1
        blocs.append(mn.Rectangle(width=o.lg_px(lb), height=o.lg_px(hb), color=ENCRE, stroke_width=4, fill_color=BLEU, fill_opacity=1)
                     .move_to(o.px(X(s), base - hb * (k + 0.5))))
    probas = [o.formule(rf"\dfrac{{{dist[u]}}}{{{N}}}", taille=54).move_to(o.px(X(u), base - hb * dist[u] - 72)) for u in vals]
    pivot = mn.Triangle(color=ENCRE, stroke_width=5, fill_color=ALERTE, fill_opacity=1).scale(o.lg_px(20))
    pivot.move_to(o.px(X(esp), base + 76))
    dec = float(esp)
    val = court(dec, lg)
    egal = "=" if abs(dec - round(dec, 2)) < 1e-9 else r"\approx "
    if maxi:
        ft = rf"\mathrm{{E}}(M){egal}{tex(val)}\ <\ {tex(court(float(param), lg))}"
    else:
        ft = rf"\mathrm{{E}}(\bar{{X}})={tex(val)}=\mu"
    c_esp = o.formule(ft, taille=56, couleur=ALERTE).next_to(pivot, mn.DOWN, buff=o.lg_px(12))
    o.dans_zone(c_esp, 6)

    def e_pop():
        return o.Suite([[mn.FadeIn(pop[0])], [mn.LaggedStart(*[mn.FadeIn(j, scale=1.3) for j in jetons], lag_ratio=0.25)],
                        [mn.FadeIn(c_par, scale=1.2)], 0.6])

    def e_liste():
        return o.Suite([[mn.FadeIn(t_gauche)],
                        [mn.LaggedStart(*[mn.FadeIn(a, shift=mn.UP * 0.2) for a, _ in cartes], lag_ratio=0.3)], 0.5,
                        [mn.LaggedStart(*[mn.FadeIn(b, scale=1.4) for _, b in cartes], lag_ratio=0.3)], 0.3])

    def e_pile():
        temps = [[mn.Create(axe), mn.FadeIn(t_axe)]]
        paquet = 1 if N <= 10 else 2                              # deux blocs à la fois quand il y en a beaucoup
        for i in range(0, N, paquet):
            temps.append([mn.TransformFromCopy(cartes[j][1][0], blocs[j]) for j in range(i, min(N, i + paquet))])
        return o.Suite(temps + [0.5])

    def e_loi():
        return o.Suite([[mn.LaggedStart(*[mn.FadeIn(q, shift=mn.DOWN * 0.2) for q in probas], lag_ratio=0.3)],
                        [mn.GrowFromCenter(pivot)], [mn.Write(c_esp)],
                        [mn.Indicate(c_par, color=OR, scale_factor=1.08)], 0.5])

    return [e_pop, e_liste, e_pile, e_loi]


# ---------------------------------------------------------------- rangées de distributions sur un même axe
class Rangees:
    """Plusieurs distributions l'une sous l'autre, sur le même axe horizontal (valeurs 0 à m)."""

    def __init__(self, o, m, k, gauche, droite, titre):
        self.o, self.m = o, m
        x0, y0, x1, y1 = o.zone
        self.x0, self.x1 = x0 + gauche, x1 - droite
        self.haut, self.bas = y0 + 40, y1 - 112
        self.h = (self.bas - self.haut) / k
        mn = o.mn
        self.axe = mn.VGroup()
        for v in range(m + 1):
            self.axe.add(o.texte(str(v), 32).move_to(o.px(self.X(v), self.bas + 32)))
        self.axe.add(_borner(o, o.texte(titre, 32), self.x1 - self.x0).move_to(o.px((self.x0 + self.x1) / 2, self.bas + 84)))

    def X(self, v):
        return self.x0 + (v + 0.6) / (self.m + 1.2) * (self.x1 - self.x0)

    def pied(self, i):
        return self.haut + self.h * (i + 1) - 8

    def sol(self, i):
        o = self.o
        return o.mn.Line(o.px(self.x0, self.pied(i)), o.px(self.x1, self.pied(i)), color=ENCRE, stroke_width=5)

    def barres(self, i, vals, poids, pas, couleur, large=0.86, trait=4):
        """Barres de largeur `pas` (en unités de l'axe), hauteur normalisée sur la rangée ; un seul tracé par groupe."""
        o, mn = self.o, self.o.mn
        g = mn.VGroup()
        top = max(poids)
        w = (self.X(pas) - self.X(0)) * large
        for v, q in zip(vals, poids):
            h = q / top * (self.h - 42)
            if h < 1.2:
                continue
            g.add(mn.Rectangle(width=o.lg_px(w), height=o.lg_px(h), color=ENCRE, stroke_width=trait,
                               fill_color=couleur(v) if callable(couleur) else couleur, fill_opacity=1)
                  .move_to(o.px(self.X(v), self.pied(i) - h / 2)))
        return g


def _style(n):
    """Barres serrées quand la taille augmente : (part de la largeur, épaisseur du trait)."""
    return (0.86, 4) if n <= 2 else (0.94, 3) if n <= 10 else (1.0, 1.5) if n <= 40 else (1.0, 0)


def trois_distributions(o, d):
    mn, lg = o.mn, o.lg
    p, eff = d["probas"], d["effectifs"]
    n, m = sum(eff), len(p) - 1
    mu = sum(i * q for i, q in enumerate(p))
    xb = sum(i * q for i, q in enumerate(eff)) / n
    R = Rangees(o, m, 3, 60, (o.zone[2] - o.zone[0]) * 0.40, d["nom"])
    loi = _loi_moyenne(p, n)
    lar, tr_ = _style(n)
    b = [R.barres(0, range(m + 1), p, 1, OR, 0.7), R.barres(1, range(m + 1), eff, 1, CLAIR[BLEU], 0.7),
         R.barres(2, [s / n for s in range(len(loi))], loi, 1 / n, BLEU, lar, tr_)]
    xc, larg = (R.x1 + o.zone[2]) / 2 + 5, o.zone[2] - R.x1 - 60

    def carte(i, titre, f, fond):
        g = mn.VGroup(_borner(o, o.texte(titre, 36), larg - 50), o.formule(f, taille=76)).arrange(mn.DOWN, buff=o.lg_px(16))
        return _borner(o, o.carte(g, fond=fond, marge=20), larg).move_to(o.px(xc, R.haut + R.h * (i + 0.5)))

    ega = lambda x: "=" + tex(court(x, lg))                                           # noqa: E731
    cartes = [carte(0, mots(lg, "la population", "the population"), rf"\mu{ega(mu)}", OR),
              carte(1, mots(lg, f"un échantillon, n = {n}", f"one sample, n = {n}"), rf"\bar{{x}}{ega(xb)}", CLAIR[BLEU]),
              carte(2, mots(lg, "la loi de la moyenne", "the distribution of the mean"), rf"\mathrm{{E}}(\bar{{X}}){ega(mu)}", CLAIR[OR])]
    ligne = mn.DashedLine(o.px(R.X(mu), R.haut - 10), o.px(R.X(mu), R.bas), color=ALERTE, stroke_width=7).set_z_index(6)
    nom_mu = o.formule(r"\mu", taille=54, couleur=ALERTE).move_to(o.px(R.X(mu) + 34, R.haut + 2)).set_z_index(6)
    pt = mn.Dot(o.px(R.X(xb), R.pied(1)), radius=o.lg_px(17), color=ALERTE, stroke_color=ENCRE, stroke_width=4).set_z_index(7)
    pt2 = pt.copy().move_to(o.px(R.X(xb), R.pied(2)))
    chute = mn.Arrow(o.px(R.X(xb), R.pied(1) + 18), o.px(R.X(xb), R.pied(2) - 18), color=ALERTE, stroke_width=TRAIT, buff=0).set_z_index(7)

    def monter(i, extra):
        return [[mn.Create(R.sol(i)), mn.FadeIn(cartes[i], scale=1.1)],
                [mn.LaggedStart(*[mn.GrowFromEdge(x, mn.DOWN) for x in b[i]], lag_ratio=0.12)], extra, 0.5]

    def e_pop():
        return o.Suite([[mn.FadeIn(R.axe)]] + monter(0, [mn.Create(ligne), mn.FadeIn(nom_mu)]))

    def e_un():
        return o.Suite(monter(1, [mn.GrowFromCenter(pt)]))

    def e_loi():
        return o.Suite(monter(2, [mn.GrowArrow(chute), mn.TransformFromCopy(pt, pt2)]))

    def e_fin():
        return o.Suite([[mn.Indicate(c, color=OR, scale_factor=1.05)] for c in cartes] + [0.5])

    return [e_pop, e_un, e_loi, e_fin]


def taille_echantillon(o, d):
    mn, lg = o.mn, o.lg
    p, tailles, tol = d["probas"], d["tailles"], d["tolerance"]
    m = len(p) - 1
    mu = sum(i * q for i, q in enumerate(p))
    R = Rangees(o, m, len(tailles), 235, 330, d["nom"])
    bande = mn.Rectangle(width=o.lg_px(R.X(mu + tol) - R.X(mu - tol)), height=o.lg_px(R.bas - R.haut + 14), stroke_width=0,
                         fill_color=CLAIR[OR], fill_opacity=1).move_to(o.px(R.X(mu), (R.haut + R.bas) / 2 - 4)).set_z_index(-3)
    ligne = mn.DashedLine(o.px(R.X(mu), R.haut - 14), o.px(R.X(mu), R.bas), color=ALERTE, stroke_width=6).set_z_index(6)
    dedans = lambda x: abs(x - mu) <= tol + 1e-9                                       # noqa: E731
    entete = mn.VGroup(o.texte(mots(lg, "à moins de ", "within ") + court(tol, lg), 32),
                       o.texte(mots(lg, "de la vraie moyenne", "of the true mean"), 32)).arrange(mn.DOWN, buff=o.lg_px(6))
    entete = _borner(o, entete, 270).move_to(o.px(R.x1 + 170, R.haut + 8))

    def rangee(i, n):
        loi = _loi_moyenne(p, n)
        xs = [s / n for s in range(len(loi))]
        lar, tr_ = _style(n)
        b = R.barres(i, xs, loi, 1 / n, lambda x: OR if dedans(x) else BLEU, lar, tr_)
        prob = sum(q for x, q in zip(xs, loi) if dedans(x))
        nom = o.formule(rf"n={n}", taille=60).move_to(o.px(o.zone[0] + 125, R.pied(i) - R.h * 0.38))
        c = o.carte(o.texte(_pct(prob, lg), 46), fond=OR, marge=16).move_to(o.px(R.x1 + 170, R.pied(i) - R.h * 0.32))
        return b, nom, c

    lots = [rangee(i, n) for i, n in enumerate(tailles)]

    def etape(i):
        def e():
            b, nom, c = lots[i]
            debut = [[mn.FadeIn(R.axe), mn.FadeIn(bande), mn.Create(ligne), mn.FadeIn(entete)]] if i == 0 else []
            return o.Suite(debut + [[mn.Create(R.sol(i)), mn.FadeIn(nom, shift=mn.RIGHT * 0.2)],
                                    [mn.LaggedStart(*[mn.GrowFromEdge(x, mn.DOWN) for x in b], lag_ratio=0.05)],
                                    [mn.FadeIn(c, scale=1.3)], 0.5])
        return e

    return [etape(i) for i in range(len(tailles))]


ECHANTILLONNAGE = {f.__name__: f for f in (parametre_statistique, tous_les_echantillons, trois_distributions,
                                           taille_echantillon)}
