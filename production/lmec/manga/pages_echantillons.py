"""Manga page types for sampling (Statistics path, video 2: sources, samples and selection bias).

    tableau-pieges  the "trap board": one line per method with its estimate, a 0-100 % gauge where each estimate
                    slides to its value; the true value stays under a padlock until it drops as a vertical line,
                    then every gap to the truth is printed (computed here, never typed in the fiche)
    echantillons    a tiny population of lettered units; every possible sample of size n is listed one by one with
                    its proportion, then the average of all of them; optional variant where some units are never
                    reachable (selection bias), with its own average and the resulting bias
    cible           two targets drawn by the engine: chance (darts scattered around the centre) and bias (darts
                    grouped away from the centre)

Same conventions as pages.py: texts {fr, en} or neutral, instants `a: [replique, fraction]`. Every number shown
(proportions, averages, gaps) is computed here.
"""
from __future__ import annotations

import itertools
import math
import random

from PIL import Image, ImageDraw

from . import encre as E
from .pages import G, M, PageInvalide, bulle, carte_formule, centre, clip, ease, ref, tr, vivant
from .pages_donnees import BLANC, _cadre, _texte, _titre, nombre  # noqa: F401
from .scene import Case, Element, Plan, L, H

TEXTES = {
    "fr": {"verite": "Vraie valeur", "moyenne": "Moyenne", "biais": "Biais", "points": "points", "hasard": "Hasard",
           "jamais": "jamais interrogé"},
    "en": {"verite": "True value", "moyenne": "Average", "biais": "Bias", "points": "points", "hasard": "Chance",
           "jamais": "never asked"},
}


def _num(x: float, lg: str, decimales: int = 1) -> str:
    s = f"{x:.{decimales}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", ",") if lg == "fr" else s


def _pourcent(x: float, lg: str, decimales: int = 1) -> str:
    return _num(x, lg, decimales) + (" %" if lg == "fr" else "%")


def _ecart(x: float, lg: str) -> str:
    s = _num(abs(x), lg, 1)
    signe = "+" if x > 1e-9 else ("−" if x < -1e-9 else "±")
    return f"{signe} {s}" if lg == "fr" else f"{signe}{s}"


# ---------------------------------------------------------------- tableau des pièges
def _cadenas() -> Image.Image:
    """The hidden true value: a large "?" in a dark box with a gold frame."""
    q = _texte("?", 110, E.OR, "titre")
    boite = _cadre(q.width + 90, q.height + 50, E.OR, 9, fond=E.ENCRE, rayon=18)
    fond = Image.new("RGBA", boite.size, (0, 0, 0, 0))
    ImageDraw.Draw(fond).rounded_rectangle([4, 4, boite.width - 5, boite.height - 5], radius=18, fill=E.ENCRE + (255,))
    fond.alpha_composite(boite)
    fond.alpha_composite(q, ((fond.width - q.width) // 2, (fond.height - q.height) // 2))
    return fond


def page_tableau_pieges(d: dict, lg: str) -> Plan:
    """Trap board. Fields: lignes [{methode, valeur (in %), a, affiche}] ; optional: titre, vraie {valeur, a},
    bulle, a_bulle, perso. A value above 100 is shown as written (`affiche`, e.g. "120 %") and its marker stops at
    the end of the gauge, in orange."""
    p = Plan(tr(d["voix"], lg))
    haut = _titre(p, d, lg, {"fr": "TABLEAU DES PIÈGES", "en": "TRAP BOARD"})
    A = (M, haut, 1480, H - M)
    B = (1480 + G, haut, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0)), Case(B, (-1, 0.2), trame=True)]
    lignes = d.get("lignes") or []
    if len(lignes) > 6:
        raise PageInvalide("tableau-pieges : au plus 6 lignes")
    vraie = d.get("vraie")
    t_vraie = ref(vraie.get("a"), (len(p.repliques) - 1, 0.0)) if vraie else None
    # gauge
    gx0, gx1 = A[0] + 90, A[2] - 90
    gy = A[3] - 150
    jauge = Image.new("RGBA", (int(gx1 - gx0) + 40, 150), (0, 0, 0, 0))
    dj = ImageDraw.Draw(jauge)
    dj.rounded_rectangle([20, 50, jauge.width - 20, 80], radius=15, fill=BLANC + (255,), outline=E.ENCRE + (255,), width=5)
    for k in range(0, 101, 10):
        x = 20 + (jauge.width - 40) * k / 100
        dj.line([(x, 80), (x, 96 if k % 50 else 106)], fill=E.ENCRE + (255,), width=4)
        if k % 20 == 0:
            t = _texte(_pourcent(k, lg, 0), 30)
            jauge.alpha_composite(t, (int(min(max(x - t.width / 2, 0), jauge.width - t.width)), 108))
    p.elements.append(Element(jauge, ((gx0 + gx1) / 2, gy + 25), (-1, 0.2), "balayage", 0.4))

    def x_de(v):
        return gx0 + (gx1 - gx0) * min(100.0, max(0.0, v)) / 100

    couleurs = [E.BLEU, E.ALERTE, E.OR, (90, 150, 90), (140, 90, 160), E.GRIS]
    hauteur_ligne = min(100, (gy - 90 - A[1] - 40) / max(1, len(lignes)))
    for i, li in enumerate(lignes):
        v = float(li["valeur"])
        coul = E.ALERTE if v > 100 else couleurs[i % len(couleurs)]
        t = ref(li.get("a"), (min(i, len(p.repliques) - 1), 0.2))
        y = A[1] + 50 + i * hauteur_ligne + hauteur_ligne / 2
        pastille = Image.new("RGBA", (44, 44), (0, 0, 0, 0))
        ImageDraw.Draw(pastille).ellipse([2, 2, 41, 41], fill=coul + (255,), outline=E.ENCRE + (255,), width=4)
        lettre = _texte(str(i + 1), 26, BLANC)
        pastille.alpha_composite(lettre, ((44 - lettre.width) // 2, (44 - lettre.height) // 2))
        p.elements.append(Element(pastille, (A[0] + 60, y), t, "pop", 0.25, son="pop"))
        meth = E.cartouche(tr(li["methode"], lg), 38, 800, fond=BLANC)
        p.elements.append(Element(meth, (A[0] + 100 + meth.width / 2, y), t, "glisse", 0.3))
        aff = tr(li["affiche"], lg) if li.get("affiche") else _pourcent(v, lg)
        val = _texte(aff, 50, coul if v > 100 else E.ENCRE, "titre")
        xv = A[0] + 1000
        p.elements.append(Element(val, (xv, y), (t[0], t[1] + 0.08), "tampon", 0.22, son="tampon"))
        if t_vraie is not None:
            ec = _texte("—" if v > 100 else _ecart(v - float(vraie["valeur"]), lg), 42,
                        E.ALERTE if v > 100 or abs(v - float(vraie["valeur"])) >= 1 else (60, 130, 60))
            p.elements.append(Element(ec, (A[0] + 1240, y), (t_vraie[0], t_vraie[1] + 0.25 + 0.08 * i), "pop", 0.25))

        # marker sliding along the gauge to its value
        marq = Image.new("RGBA", (64, 72), (0, 0, 0, 0))
        ImageDraw.Draw(marq).polygon([(32, 70), (2, 4), (62, 4)], fill=coul + (255,), outline=E.ENCRE + (255,))
        marq.alpha_composite(lettre, ((64 - lettre.width) // 2, 8))
        xf = x_de(v)

        def pos(u, xf=xf):
            return (gx0 + (xf - gx0) * ease(min(1.0, u / 0.9)), gy - 6 - 14 * (i % 2))
        p.elements.append(Element(marq, pos, (t[0], t[1] + 0.1), "fondu", 0.2))
    if vraie:
        xv = x_de(float(vraie["valeur"]))
        p.elements.append(Element(_cadenas(), ((gx0 + gx1) / 2, gy - 110), (-1, 0.3), "pop", 0.3, fin=t_vraie))
        trait = Image.new("RGBA", (14, 220), (0, 0, 0, 0))
        ImageDraw.Draw(trait).rectangle([3, 0, 10, 219], fill=E.OR + (255,), outline=E.ENCRE + (255,), width=2)
        p.elements.append(Element(trait, (xv, gy - 40),
                                  t_vraie, "balayage", 0.01, son="tadam",
                                  ))
        et = E.cartouche(f"{TEXTES[lg]['verite']} : {_pourcent(float(vraie['valeur']), lg)}" if lg == "fr"
                         else f"{TEXTES[lg]['verite']}: {_pourcent(float(vraie['valeur']), lg)}", 40, 600, fond=E.OR)
        p.elements.append(Element(et, (min(max(xv, A[0] + et.width / 2 + 20), A[2] - et.width / 2 - 20), gy - 115),
                                  (t_vraie[0], t_vraie[1] + 0.05), "tampon", 0.25))
    else:
        p.elements.append(Element(_cadenas(), ((gx0 + gx1) / 2, gy - 110), (-1, 0.3), "pop", 0.3))
    p.elements.append(Element(vivant(d.get("perso", "john-reflechi"), 330), (centre(B)[0], B[3] - 175), (-1, 0.3),
                              "glisse", clip=clip(B)))
    if d.get("bulle"):
        p.elements.append(Element(bulle(tr(d["bulle"], lg), 44, 300, queue=(0.5, 1.15)), (centre(B)[0], B[1] + 160),
                                  ref(d.get("a_bulle"), (len(p.repliques) - 1, 0.3)), "pop", son="pop"))
    return p


# ---------------------------------------------------------------- tous les échantillons
def _pion(nom: str, marque: bool, gris: bool = False, r: int = 46) -> Image.Image:
    im = Image.new("RGBA", (2 * r + 8, 2 * r + 8), (0, 0, 0, 0))
    fond = E.GRIS if gris else (E.OR if marque else BLANC)
    ImageDraw.Draw(im).ellipse([4, 4, 2 * r + 4, 2 * r + 4], fill=fond + (255,), outline=E.ENCRE + (255,), width=6)
    t = _texte(nom, int(r * 1.1), E.ENCRE, "titre")
    im.alpha_composite(t, ((im.width - t.width) // 2, (im.height - t.height) // 2))
    return im


def page_echantillons(d: dict, lg: str) -> Plan:
    """Every possible sample. Fields: unites [{nom, marque (bool)}] (2 to 6 units), taille (sample size);
    optional: legende {fr,en} (what `marque` means), a_unites, a_paires [replique, fraction], a_moyenne,
    exclus [names never reachable], a_exclus, a_moyenne_exclus, titre, bulle, a_bulle.
    The engine lists the combinations, computes each proportion of marked units, their average, the true
    proportion and, with `exclus`, the average over the reachable samples and the bias."""
    p = Plan(tr(d["voix"], lg))
    haut = _titre(p, d, lg, {"fr": "DÉMONSTRATION", "en": "PROOF"})
    A = (M, haut, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0))]
    unites = d["unites"]
    if not 2 <= len(unites) <= 6:
        raise PageInvalide("echantillons : de 2 à 6 unités")
    n = int(d["taille"])
    if not 1 <= n < len(unites):
        raise PageInvalide("echantillons : taille entre 1 et le nombre d'unités moins 1")
    noms = [str(u["nom"]) for u in unites]
    marque = {str(u["nom"]): bool(u.get("marque")) for u in unites}
    exclus = [str(x) for x in d.get("exclus", [])]
    if any(x not in noms for x in exclus):
        raise PageInvalide("echantillons : unité exclue inconnue")
    combis = list(itertools.combinations(noms, n))
    if len(combis) > 10:
        raise PageInvalide("echantillons : au plus 10 échantillons possibles")
    props = [100 * sum(marque[u] for u in c) / n for c in combis]
    vraie = 100 * sum(marque.values()) / len(noms)
    moyenne = sum(props) / len(props)
    nr = len(p.repliques)
    t_ex = ref(d.get("a_exclus"), (max(0, nr - 2), 0.0)) if exclus else None
    # units on top
    xu0 = A[0] + 120
    for i, u in enumerate(noms):
        t = ref(d.get("a_unites"), (0, 0.15))
        p.elements.append(Element(_pion(u, marque[u]), (xu0 + i * 120, A[1] + 80), (t[0], t[1] + 0.06 * i), "pop", 0.25,
                                  son="pop"))
        if u in exclus:
            def gris(uu, u=u):
                return _pion(u, marque[u], gris=True)
            p.elements.append(Element(gris, (xu0 + i * 120, A[1] + 80), t_ex, "fondu", 0.4))
    if d.get("legende"):
        lgd = E.cartouche(tr(d["legende"], lg), 34, 700, fond=BLANC)
        p.elements.append(Element(lgd, (xu0 + len(noms) * 120 + lgd.width / 2, A[1] + 80), ref(d.get("a_unites"), (0, 0.4)),
                                  "glisse", 0.3))
    # list of samples (left column)
    t_p = ref(d.get("a_paires"), (min(1, nr - 1), 0.05))
    y0 = A[1] + 180
    pas = min(84, (A[3] - 260 - y0) / len(combis))
    col_x = A[0] + 80
    for j, (c, pr) in enumerate(zip(combis, props)):
        ligne = Image.new("RGBA", (560, int(pas) - 8), (0, 0, 0, 0))
        k = 0
        for u in c:
            pi = _pion(u, marque[u], r=int(pas * 0.4))
            ligne.alpha_composite(pi, (k, (ligne.height - pi.height) // 2))
            k += pi.width + 6
        tv = _texte(_pourcent(pr, lg, 1), 42)
        ligne.alpha_composite(tv, (300, (ligne.height - tv.height) // 2))
        y = y0 + j * pas + pas / 2
        t = (t_p[0], min(0.95, t_p[1] + 0.85 * j / len(combis)))
        p.elements.append(Element(ligne, (col_x + ligne.width / 2, y), t, "glisse", 0.25, son="pop"))
        if exclus and any(u in exclus for u in c):
            barre = Image.new("RGBA", (460, 20), (0, 0, 0, 0))
            ImageDraw.Draw(barre).line([(0, 10), (460, 10)], fill=E.ALERTE + (255,), width=8)
            p.elements.append(Element(barre, (col_x + 230, y), (t_ex[0], t_ex[1] + 0.1 + 0.05 * j), "balayage", 0.3,
                                      son="tampon"))
    # average of all samples
    somme = "+".join(nombre(x, lg, 1) for x in props)
    tex = f"\\dfrac{{{somme}}}{{{len(props)}}}={nombre(moyenne, lg, 1)}\\,\\%"
    carte = carte_formule(tex, 1000, 170, 60, surligne=True)
    p.elements.append(Element(carte, (A[0] + 760 + carte.width / 2 - 100, A[1] + 300),
                              ref(d.get("a_moyenne"), (min(2, nr - 1), 0.3)), "tampon", 0.25, son="tadam"))
    ver = E.cartouche(f"{TEXTES[lg]['verite']} : {_pourcent(vraie, lg)}" if lg == "fr" else
                      f"{TEXTES[lg]['verite']}: {_pourcent(vraie, lg)}", 40, 600, fond=E.OR)
    p.elements.append(Element(ver, (A[0] + 760 + ver.width / 2, A[1] + 440),
                              ref(d.get("a_moyenne"), (min(2, nr - 1), 0.5)), "pop", 0.25))
    if exclus:
        restants = [pr for c, pr in zip(combis, props) if not any(u in exclus for u in c)]
        if not restants:
            raise PageInvalide("echantillons : aucun échantillon atteignable avec ces exclusions")
        m2 = sum(restants) / len(restants)
        tex2 = (f"\\dfrac{{{'+'.join(nombre(x, lg, 1) for x in restants)}}}{{{len(restants)}}}"
                f"\\approx{nombre(m2, lg, 1)}\\,\\%")
        carte2 = carte_formule(tex2, 1000, 170, 60, surligne=False)
        t2 = ref(d.get("a_moyenne_exclus"), (nr - 1, 0.2))
        p.elements.append(Element(carte2, (A[0] + 760 + carte2.width / 2 - 100, A[1] + 600), t2, "tampon", 0.25,
                                  son="tampon"))
        b = E.cartouche((f"{TEXTES[lg]['biais']} : {_ecart(m2 - vraie, lg)} {TEXTES[lg]['points']}" if lg == "fr"
                         else f"{TEXTES[lg]['biais']}: {_ecart(m2 - vraie, lg)} {TEXTES[lg]['points']}"), 44, 700,
                        fond=BLANC, encre=E.ALERTE)
        p.elements.append(Element(b, (A[0] + 760 + b.width / 2, A[1] + 740), (t2[0], t2[1] + 0.3), "pop", 0.25,
                                  son="pop"))
    if d.get("bulle"):
        p.elements.append(Element(bulle(tr(d["bulle"], lg), 44, 340), (A[2] - 260, A[3] - 160),
                                  ref(d.get("a_bulle"), (nr - 1, 0.6)), "pop", son="pop"))
    return p


# ---------------------------------------------------------------- deux cibles
def _cible(r: int) -> Image.Image:
    im = Image.new("RGBA", (2 * r + 10, 2 * r + 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    couleurs = [BLANC, E.BLEU, BLANC, E.BLEU, E.OR]
    for k, c in enumerate(couleurs):
        rr = r * (1 - k / len(couleurs))
        d.ellipse([5 + r - rr, 5 + r - rr, 5 + r + rr, 5 + r + rr], fill=c + (255,), outline=E.ENCRE + (255,), width=5)
    return im


def _flechette(angle: float) -> Image.Image:
    im = Image.new("RGBA", (90, 90), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.line([(45, 45), (82, 14)], fill=E.ENCRE + (255,), width=6)
    d.polygon([(82, 14), (74, 6), (89, 2), (86, 20)], fill=E.ALERTE + (255,))
    d.ellipse([39, 39, 51, 51], fill=E.ALERTE + (255,), outline=E.ENCRE + (255,), width=3)
    return im.rotate(angle, resample=Image.BICUBIC, center=(45, 45))


def page_cible(d: dict, lg: str) -> Plan:
    """Two targets side by side. Fields: cibles [{etiquette, mode: hasard|biais, a}] (1 or 2); optional:
    fleches (darts per target, default 7), decalage (offset of the biased group, as a fraction of the radius),
    graine, titre, bulle, a_bulle, perso. The centre is the true value."""
    p = Plan(tr(d["voix"], lg))
    haut = _titre(p, d, lg)
    A = (M, haut, 1480, H - M)
    B = (1480 + G, haut, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0)), Case(B, (-1, 0.2), trame=True)]
    cibles = d["cibles"]
    if not 1 <= len(cibles) <= 2:
        raise PageInvalide("cible : 1 ou 2 cibles")
    rnd = random.Random(int(d.get("graine", 11)))
    nf = int(d.get("fleches", 7))
    r = int(min((A[2] - A[0]) / (2 * len(cibles)) - 70, (A[3] - A[1]) / 2 - 110))
    nr = len(p.repliques)
    for i, c in enumerate(cibles):
        cx = A[0] + (A[2] - A[0]) * (2 * i + 1) / (2 * len(cibles))
        cy = A[1] + 60 + r
        t = ref(c.get("a"), (min(i + 1, nr - 1), 0.0))
        p.elements.append(Element(_cible(r), (cx, cy), t, "pop", 0.3, son="pop"))
        et = E.cartouche(tr(c["etiquette"], lg), 42, 2 * r, fond=BLANC)
        p.elements.append(Element(et, (cx, cy + r + 60), (t[0], t[1] + 0.05), "glisse", 0.3))
        biais = c.get("mode") == "biais"
        dx, dy = (float(d.get("decalage", 0.55)) * r, -0.35 * r) if biais else (0.0, 0.0)
        etal = 0.12 * r if biais else 0.42 * r
        for j in range(nf):
            if biais:
                fx, fy = dx + rnd.gauss(0, etal), dy + rnd.gauss(0, etal)
            else:
                a = 2 * math.pi * (j + rnd.random() * 0.6) / nf
                rr = etal * (0.45 + 0.6 * rnd.random())
                fx, fy = rr * math.cos(a), rr * math.sin(a)
            fl = _flechette(rnd.uniform(-20, 20))
            tf = (t[0], min(0.98, t[1] + 0.2 + 0.7 * j / nf))

            def pos(u, fx=fx, fy=fy, cx=cx, cy=cy):
                q = ease(min(1.0, u / 0.25))
                return (cx + fx + (1 - q) * 260, cy + fy - (1 - q) * 160)
            p.elements.append(Element(fl, pos, tf, "fondu", 0.1, son="tic", clip=clip(A)))
    p.elements.append(Element(vivant(d.get("perso", "cubo-explique"), 330), (centre(B)[0], B[3] - 175), (-1, 0.3), "glisse",
                              clip=clip(B)))
    if d.get("bulle"):
        p.elements.append(Element(bulle(tr(d["bulle"], lg), 44, 300, queue=(0.5, 1.15)), (centre(B)[0], B[1] + 160),
                                  ref(d.get("a_bulle"), (nr - 1, 0.5)), "pop", son="pop"))
    return p


TYPES_ECHANTILLONS = {"tableau-pieges": page_tableau_pieges, "echantillons": page_echantillons, "cible": page_cible}
