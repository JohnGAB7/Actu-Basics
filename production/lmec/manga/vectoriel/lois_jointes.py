"""Animation `loi_jointe` (côté Manim) : support d'un couple (X, Y) construit inégalité par inégalité, points tests,
marginale tracée par une tranche, contrôle de la masse, événement et probabilité, puis le même calcul dans l'autre
ordre d'intégration (DEC-133, DEC-134).

Grammaire visuelle (compétence `concevoir-une-video`) : support en bleu, événement et tranche de la marginale en or,
frontière d'une inégalité stricte en pointillé orange, frontière incluse en trait plein d'encre. Tous les nombres
viennent de jointes_calcul (fractions exactes). Les données sont contrôlées dans catalogue_lois_jointes.py."""
from __future__ import annotations

from fractions import Fraction as F

import jointes_calcul as J
from analyse import Colonne, Plan2
from animations import CLAIR, TRAIT, mots
from rendu_manim import ALERTE, BLANC, BLEU, ENCRE, GRIS, OR

OR_REGION = "#F7C863"          # aplat opaque de l'événement (un aplat transparent griserait la case)


def _axe(lo: F, hi: F) -> dict:
    lo, hi = min(F(0), lo), max(F(0), hi)
    etendue = float(hi - lo)
    pas = 0.5 if etendue <= 2 else (1 if etendue <= 6 else 2)
    import math
    a = math.floor(float(lo) / pas) * pas
    b = math.ceil(float(hi) / pas) * pas
    if b - float(hi) < 0.15 * pas:
        b += pas
    return {"min": a, "max": b, "pas": pas}


def _ineg_tex(a, b, c, stricte, lg):
    op = "<" if stricte else r"\leq "
    if b != 0:
        d = (c / b, -a / b)
        sens = op if b > 0 else (">" if stricte else r"\geq ")
        return "y" + sens + J.droite_tex(d, "x", lg)
    sens = op if a > 0 else (">" if stricte else r"\geq ")
    return "x" + sens + J.frac_tex(c / a, lg)


def _int_tex(pieces, f_tex, sens, lg):
    """Intégrales doubles, une par morceau (une rangée chacune, DEC-124)."""
    v, w = ("x", "y") if sens == "x" else ("y", "x")
    return list(rf"\int_{{{J.frac_tex(u, lg)}}}^{{{J.frac_tex(t, lg)}}}\int_{{{J.droite_tex(lo, v, lg)}}}^{{{J.droite_tex(hi, v, lg)}}}"
                    rf"{f_tex}\,d{w}\,d{v}" for u, t, lo, hi in pieces)


def _int1_tex(pieces, p, sens, lg):
    v = "x" if sens == "x" else "y"
    return list(rf"\int_{{{J.frac_tex(u, lg)}}}^{{{J.frac_tex(t, lg)}}}\left({J.poly1_tex(J.integrer_tranche(p, lo, hi, sens), v, lg)}\right)d{v}"
                    for u, t, lo, hi in pieces)


def loi_jointe(o, d):
    mn, lg = o.mn, o.lg
    x0, y0, x1, y1 = o.zone
    p = J.polynome(d["densite"])
    f_tex = d.get("tex_densite") or J.poly2_tex(p, lg)
    S = J.inegalites(d["support"])
    pts = J.polygone(S)
    ev = J.inegalites(d["evenement"]) if d.get("evenement") else []
    pe = J.polygone(S + ev) if ev else []
    nom_ev = d.get("nom_evenement") or (d.get("evenement") or "").replace("x", "X").replace("y", "Y")

    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    ax, ay = _axe(min(xs), max(xs)), _axe(min(ys), max(ys))
    cote = min(y1 - y0 - 120, (x1 - x0) * 0.5)
    P = Plan2(o, ax, ay, x0 + 90, y0 + 60, x0 + 90 + cote, y0 + 60 + cote, egal=True)
    droite = P.x1 + 110
    xc, larg = (droite + x1) / 2, x1 - droite - 20

    def poly_mob(sommets, fond, z=-2):
        return mn.Polygon(*[P.p(float(a), float(b)) for a, b in sommets], stroke_width=0, fill_color=fond,
                          fill_opacity=1).set_z_index(z)

    def frontiere(a, b, c, stricte, couleur=None):
        """Segment de la droite a·x + b·y = c dans la fenêtre du repère."""
        X0, X1, Y0, Y1 = ax["min"], ax["max"], ay["min"], ay["max"]
        cand = []
        if b != 0:
            for x in (X0, X1):
                y = float((c - a * F(x)) / b)
                if Y0 - 1e-9 <= y <= Y1 + 1e-9:
                    cand.append((x, y))
        if a != 0:
            for y in (Y0, Y1):
                x = float((c - b * F(y)) / a)
                if X0 - 1e-9 <= x <= X1 + 1e-9:
                    cand.append((x, y))
        cand = sorted(set((round(u, 9), round(v, 9)) for u, v in cand))
        if len(cand) < 2:
            return None
        g, h = P.p(*cand[0]), P.p(*cand[-1])
        if stricte:
            return mn.DashedLine(g, h, color=couleur or ALERTE, stroke_width=TRAIT, dash_length=o.lg_px(22)).set_z_index(3)
        return mn.Line(g, h, color=couleur or ENCRE, stroke_width=TRAIT).set_z_index(3)

    etat = {"colonne": None}

    def colonne():
        etat["colonne"] = Colonne(o, xc, larg, y0 + 30, 22)
        return etat["colonne"]

    def vider():
        anc = etat.get("cartes", [])
        etat["cartes"] = []
        return [mn.FadeOut(m) for m in anc]

    def carte(tex_, fond=BLANC, taille=60, couleur=ENCRE):
        c = etat["colonne"].poser(o.formule(tex_, taille=taille, couleur=couleur), fond=fond)
        etat.setdefault("cartes", []).append(c)
        return c

    def mot(fr, en, couleur=ENCRE, taille=38):
        c = etat["colonne"].poser(o.texte(mots(lg, fr, en), taille, couleur))
        etat.setdefault("cartes", []).append(c)
        return c

    def rangees(debut, morceaux_tex, taille=50):
        """Une somme d'intégrales coupée en rangées lisibles sur téléphone : « P = … », puis « + … »."""
        return [carte((debut if i == 0 else "+") + m, taille=taille) for i, m in enumerate(morceaux_tex)]

    def borne(tex_, x, y, dx, dy, couleur=ENCRE):
        return o.carte(o.formule(tex_, taille=44, couleur=couleur), fond=BLANC, marge=6, bord=3) \
            .move_to(o.px(P.X(x) + dx, P.Y(y) + dy)).set_z_index(8)

    etapes = []

    # 1. Le support, inégalité par inégalité
    def e_support():
        colonne()
        suite = [[mn.Create(P.axes("x", "y"))], [mn.FadeIn(carte(rf"f(x,y)={f_tex}"))]]
        for a, b, c, st in S:
            ligne = frontiere(a, b, c, st)
            t = carte(_ineg_tex(a, b, c, st, lg), couleur=ALERTE if st else ENCRE, taille=56)
            suite.append([mn.Create(ligne), mn.FadeIn(t)] if ligne is not None else [mn.FadeIn(t)])
        region = poly_mob(pts, CLAIR[BLEU])
        cx, cy = sum(map(float, xs)) / len(xs), sum(map(float, ys)) / len(ys)
        etat["nom"] = o.formule("D", taille=80, couleur=BLEU).move_to(P.p(cx, cy)).set_z_index(5)
        etat["region"] = region
        suite += [[mn.FadeIn(region)], [mn.FadeIn(etat["nom"], scale=1.4)]]
        return o.Suite(suite)
    etapes.append(e_support)

    # 2. Points tests
    if d.get("points"):
        def e_points():
            anims = vider() + [mn.FadeOut(etat["nom"])]
            colonne()
            suite = [anims]
            for a, b in d["points"]:
                dedans = all(A * F(str(a)) + B * F(str(b)) < C if st else A * F(str(a)) + B * F(str(b)) <= C for A, B, C, st in S)
                coul = BLEU if dedans else ALERTE
                point = mn.Dot(P.p(a, b), radius=o.lg_px(13), color=coul).set_z_index(9)
                txt = mots(lg, "dans D", "in D") if dedans else mots(lg, "hors de D", "outside D")
                c = mot(f"({J.frac_tex(F(str(a)), lg).replace('{,}', ',')} ; {J.frac_tex(F(str(b)), lg).replace('{,}', ',')}) : {txt}",
                        f"({a}, {b}): {txt}", coul)
                etat.setdefault("points", []).append(point)
                suite.append([mn.FadeIn(point, scale=2), mn.FadeIn(c)])
            return o.Suite(suite)
        etapes.append(e_points)

    # 3. Marginale de X par une tranche verticale
    mx = J.morceaux(S, pts, "x")
    fX = [(u, v, J.integrer_tranche(p, lo, hi, "x")) for u, v, lo, hi in mx]
    xmin, xmax = float(min(xs)), float(max(xs))
    t = mn.ValueTracker(xmin + 0.4 * (xmax - xmin))

    def morceau_en(tv, liste):
        for m in liste:
            if float(m[0]) - 1e-9 <= tv <= float(m[1]) + 1e-9:
                return m
        return liste[-1]

    def tranche_v(liste, couleur, ep):
        def dessin():
            tv = min(max(t.get_value(), xmin + 1e-3), xmax - 1e-3)
            u, v, lo, hi = morceau_en(tv, liste)
            return mn.Line(P.p(tv, J.valeur_droite(lo, tv)), P.p(tv, J.valeur_droite(hi, tv)), color=couleur,
                           stroke_width=ep).set_z_index(6)
        return dessin

    def e_marginale():
        anims = vider() + [mn.FadeOut(m) for m in etat.pop("points", [])] + ([] if d.get("points") else [mn.FadeOut(etat["nom"])])
        colonne()
        tv = t.get_value()
        u, v, lo, hi = morceau_en(tv, mx)
        etat["tranche"] = mn.always_redraw(tranche_v(mx, OR, 12))
        bornes = mn.VGroup(borne("y=" + J.droite_tex(lo, "x", lg), tv, float(J.valeur_droite(lo, tv)), 0, 40),
                           borne("y=" + J.droite_tex(hi, "x", lg), tv, float(J.valeur_droite(hi, tv)), 0, -40))
        etat["bornes"] = bornes
        q = morceau_en(tv, fX)[2]
        l1 = carte(rf"f_X(x)=\int_{{{J.droite_tex(lo, 'x', lg)}}}^{{{J.droite_tex(hi, 'x', lg)}}}{f_tex}\,dy")
        l2 = carte(rf"f_X(x)={d.get('tex_marginale') or J.poly1_tex(q, 'x', lg)}", fond=CLAIR[OR])
        # petit graphique de la marginale, tracé par la tranche
        hmax = max(J.evaluer_1d(m[2], float(m[0]) + (float(m[1]) - float(m[0])) * k / 40) for m in fX for k in range(41))
        ayg = _axe(F(0), F(hmax).limit_denominator(100))
        gy0 = o.d["hauteur"] / 2 - l2.get_bottom()[1] / o.u + 80     # juste sous la dernière carte, en pixels
        G = Plan2(o, ax, ayg, droite + 80, gy0, x1 - 120, min(y1 - 40, gy0 + 230))
        etat["G"] = mn.VGroup(G.axes("x", "f_X", graduer=True))

        def courbe():
            tv = min(max(t.get_value(), xmin + 1e-3), xmax - 1e-3)
            pts_c = []
            for u_, v_, q_ in fX:
                a_, b_ = float(u_), min(float(v_), tv)
                if b_ <= a_:
                    continue
                pts_c += [G.p(a_ + (b_ - a_) * k / 60, J.evaluer_1d(q_, a_ + (b_ - a_) * k / 60)) for k in range(61)]
            if len(pts_c) < 2:
                pts_c = [G.p(xmin, 0), G.p(xmin, 0)]
            return mn.VMobject(color=OR, stroke_width=9).set_points_as_corners(pts_c)

        def vivre():
            etat["courbe"] = mn.always_redraw(courbe)
            o.scene.add(etat["courbe"])
            return []
        return o.Suite([anims, [mn.Create(etat["tranche"])], [mn.FadeIn(bornes)], [mn.FadeIn(l1)], [mn.FadeIn(l2)],
                        [mn.FadeOut(bornes), mn.Create(etat["G"]), t.animate.set_value(xmin)], vivre,
                        [t.animate(rate_func=mn.linear).set_value(xmax)]])
    etapes.append(e_marginale)

    # 4. Contrôle : la marginale a une aire de 1
    def e_controle():
        tex1 = "+".join(rf"\int_{{{J.frac_tex(u, lg)}}}^{{{J.frac_tex(v, lg)}}}f_X(x)\,dx" for u, v, _ in fX)
        total = sum((J.integrer_1d(q, u, v) for u, v, q in fX), F(0))
        c = carte(rf"{tex1}={J.frac_tex(total, lg)}", fond=CLAIR[BLEU], taille=54)
        return o.Suite([[mn.FadeIn(c, shift=mn.UP * 0.2)], [mn.Indicate(c, color=BLEU, scale_factor=1.05)]])
    etapes.append(e_controle)

    # 5. Événement et probabilité
    if ev:
        me = J.morceaux(S + ev, pe, "x")
        prob = J.masse(p, S + ev, pe, "x")
        exs = [float(q[0]) for q in pe]

        def e_evenement():
            anims = vider() + [mn.FadeOut(m) for m in (etat.pop("tranche"), etat.pop("courbe"), etat.pop("G"))]
            colonne()
            lignes = [frontiere(a, b, c, st) for a, b, c, st in ev]
            region = poly_mob(pe, OR_REGION, z=-1)
            q = carte(rf"P({nom_ev})")
            emin, emax = min(exs), max(exs)
            t.set_value(emin + 0.45 * (emax - emin))
            etat["bande"] = mn.always_redraw(lambda: (lambda tv: (lambda m: mn.Line(
                P.p(tv, J.valeur_droite(m[2], tv)), P.p(tv, J.valeur_droite(m[3], tv)), color=ENCRE, stroke_width=9)
                .set_z_index(6))(morceau_en(tv, me)))(min(max(t.get_value(), emin + 1e-3), emax - 1e-3)))
            l1 = rangees(r"P=", _int_tex(me, f_tex, "x", lg))
            l2 = rangees(r"P=", _int1_tex(me, p, "x", lg))
            l3 = carte(r"P=" + J.frac_tex(prob, lg, grand=True), fond=CLAIR[OR], taille=64)
            return o.Suite([anims, [mn.Create(m) for m in lignes if m is not None] + [mn.FadeIn(q)], [mn.FadeIn(region)],
                            [mn.Create(etat["bande"])], [t.animate(rate_func=mn.there_and_back).set_value(emin + 0.05 * (emax - emin))],
                            [mn.FadeIn(m) for m in l1], [mn.FadeIn(m) for m in l2], [mn.FadeIn(l3, scale=1.15)]])
        etapes.append(e_evenement)

    # 6. Le même calcul dans l'autre ordre : tranches horizontales, coupures marquées
    if d.get("deux_ordres", bool(ev)):
        Sx, px_ = (S + ev, pe) if ev else (S, pts)
        mh = J.morceaux(Sx, px_, "y")
        hs = [float(q[1]) for q in px_]
        hmin, hmax = min(hs), max(hs)
        h = mn.ValueTracker(hmin + 0.3 * (hmax - hmin))
        valeur = J.masse(p, Sx, px_, "y")

        def e_autre_ordre():
            anims = vider() + ([mn.FadeOut(etat.pop("bande"))] if "bande" in etat else [])
            colonne()
            etat["bande_h"] = mn.always_redraw(lambda: (lambda tv: (lambda m: mn.Line(
                P.p(J.valeur_droite(m[2], tv), tv), P.p(J.valeur_droite(m[3], tv), tv), color=ENCRE, stroke_width=9)
                .set_z_index(6))(morceau_en(tv, mh)))(min(max(h.get_value(), hmin + 1e-3), hmax - 1e-3)))
            coupures = mn.VGroup()
            for u, v, lo, hi in mh[1:]:
                coupures.add(mn.DashedLine(P.p(ax["min"], float(u)), P.p(ax["max"], float(u)), color=ALERTE,
                                           stroke_width=4, dash_length=o.lg_px(14)).set_z_index(4))
                coupures.add(borne("y=" + J.frac_tex(u, lg), ax["max"], float(u), -70, -32, ALERTE))
            titre = mot("Autre ordre : x d'abord", "Other order: x first", ENCRE)
            l1 = rangees(r"P=" if ev else r"\iint_D f=", _int_tex(mh, f_tex, "y", lg))
            l2 = rangees(r"P=" if ev else r"\iint_D f=", _int1_tex(mh, p, "y", lg))
            l3 = carte((r"P=" if ev else r"\iint_D f=") + J.frac_tex(valeur, lg, grand=True), fond=CLAIR[OR], taille=64)
            return o.Suite([anims + [mn.FadeIn(titre)], [mn.Create(etat["bande_h"])],
                            [h.animate(rate_func=mn.linear).set_value(hmax)], [mn.Create(coupures)],
                            [h.animate(rate_func=mn.smooth).set_value(hmin)], [mn.FadeIn(m) for m in l1], [mn.FadeIn(m) for m in l2],
                            [mn.FadeIn(l3, scale=1.15)]])
        etapes.append(e_autre_ordre)

    return etapes


LOIS_JOINTES = {"loi_jointe": loi_jointe}
