"""Démonstration au tableau (règle « écrit à la main », JG, 24/12/2026).

Une démonstration ou un calcul long se fait à la craie, ligne après ligne, chaque ligne au moment où la voix la dit ;
la craie est visible à la pointe du trait et chaque ligne s'écrit de gauche à droite, trait après trait. À droite de
l'ardoise, un petit croquis à la main peut se dessiner en même temps (axes, courbe, flèches, cercles, textes).

    - type: demonstration
      titre: {fr: "DÉMONSTRATION", en: "PROOF"}          # facultatif (titre par défaut)
      sous_titre: {fr: "...", en: "..."}
      enonce: {fr: "Ce qu'on veut montrer", en: "..."}   # facultatif : écrit en blanc pendant la réplique 0
      lignes:                                            # une ligne = une formule (tex) ou un texte (texte)
        - {tex: 'F(q)=1-e^{-q/\\theta}=p', a: [1, 0.1]}
        - {texte: {fr: "On prend le logarithme :", en: "Take the logarithm:"}}
        - {tex: 'q=-\\theta\\ln(1-p)', encadre: true}       # encadre : un cadre à la craie autour du résultat
      croquis:                                           # facultatif ; coordonnées de 0 à 100 dans le cadre du croquis
        - {forme: axes, a: [1, 0.0]}
        - {forme: courbe, points: [[0, 0], [30, 55], [100, 95]], couleur: jaune}
        - {forme: fleche, de: [50, 0], vers: [50, 70]}
        - {forme: cercle, centre: [50, 70], rayon: 4}
        - {forme: segment, de: [0, 70], vers: [50, 70], pointille: true}
        - {forme: texte, texte: {fr: "q", en: "q"}, position: [50, -8]}
      perso: john-presente                               # personnage à droite (défaut : John)
      voix: {fr: [...], en: [...]}

Instants par défaut : l'énoncé à la réplique 0, la ligne i à la réplique i + 1 (i si pas d'énoncé), bornée à la
dernière ; chaque élément du croquis avec la ligne de même rang. `a: [réplique, fraction]` impose un instant."""
from __future__ import annotations

import math
import random

from PIL import Image, ImageDraw

from . import craie, effets
from . import encre as E
from .pages import (G, LIBELLES, M, T_BAS, PageInvalide, bandeau_element, bulle, centre, clip, ref, tr, vivant)
from .scene import Case, Element, Plan, L, H

TITRES = {"fr": "DÉMONSTRATION", "en": "PROOF"}
COULEURS = {"blanc": craie.CRAIE, "jaune": craie.CRAIE_JAUNE, "orange": (246, 170, 110), "bleu": (150, 200, 240)}


def _ecrire(propre: Image.Image, grenu: Image.Image) -> tuple:
    """Sprite écrit à la craie : ordre d'écriture calculé sur le tracé net, grain de craie à l'écran."""
    duree = effets.duree_ecriture(propre)
    return effets.trace(grenu, duree, part_encre=0.92, ordre=effets.ordre_ecriture(propre),
                        pinceau=effets.baton_craie(110)), duree


def _main_levee(d: ImageDraw.ImageDraw, pts: list[tuple[float, float]], couleur, ep: int, rnd: random.Random,
                pointille: bool = False) -> None:
    """Trait à main levée : points rapprochés, léger tremblement, épaisseur un peu variable."""
    fins = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 6))
        fins += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(n)]
    fins.append(pts[-1])
    bruit = [(x + rnd.uniform(-1.2, 1.2), y + rnd.uniform(-1.2, 1.2)) for x, y in fins]
    for i, (a, b) in enumerate(zip(bruit, bruit[1:])):
        if pointille and (i // 3) % 2:
            continue
        d.line([a, b], fill=couleur + (255,), width=ep + rnd.choice((0, 0, 1)))


def _forme(f: dict, lg: str, w: int, h: int, rnd: random.Random) -> Image.Image:
    """Un élément du croquis, sur un calque transparent de la taille du cadre (coordonnées 0 à 100, y vers le haut)."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    marge = 40
    X = lambda x: marge + (w - 2 * marge) * float(x) / 100
    Y = lambda y: h - marge - (h - 2 * marge) * float(y) / 100
    P = lambda q: (X(q[0]), Y(q[1]))
    c = COULEURS.get(f.get("couleur", "blanc"))
    if c is None:
        raise PageInvalide(f"demonstration : couleur de croquis inconnue « {f.get('couleur')} » ({', '.join(COULEURS)})")
    ep = int(f.get("epaisseur", 6))
    nom = f.get("forme")
    if nom == "axes":
        _main_levee(d, [P((0, 105)), P((0, 0)), P((105, 0))], c, ep, rnd)
        x, y = P((0, 105))
        _main_levee(d, [(x - 12, y + 18), (x, y), (x + 12, y + 18)], c, ep, rnd)
        x, y = P((105, 0))
        _main_levee(d, [(x - 18, y - 12), (x, y), (x - 18, y + 12)], c, ep, rnd)
    elif nom == "courbe":
        pts = [tuple(q) for q in f["points"]]
        if len(pts) < 2:
            raise PageInvalide("demonstration : une courbe de croquis demande au moins 2 points")
        lisse = []                                   # interpolation douce (Catmull-Rom) entre les points donnés
        ext = [pts[0]] + pts + [pts[-1]]
        for i in range(1, len(ext) - 2):
            p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
            for k in range(12):
                t = k / 12
                lisse.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                          + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
        lisse.append(pts[-1])
        _main_levee(d, [P(q) for q in lisse], c, ep, rnd, f.get("pointille", False))
    elif nom in ("segment", "fleche"):
        a, b = P(f["de"]), P(f["vers"])
        _main_levee(d, [a, b], c, ep, rnd, f.get("pointille", False))
        if nom == "fleche":
            ang = math.atan2(b[1] - a[1], b[0] - a[0])
            for s in (1, -1):
                _main_levee(d, [(b[0] - 24 * math.cos(ang + s * 0.45), b[1] - 24 * math.sin(ang + s * 0.45)), b], c, ep, rnd)
    elif nom == "cercle":
        cx, cy = P(f["centre"])
        r = (w - 2 * marge) * float(f["rayon"]) / 100
        pts = [(cx + r * math.cos(2 * math.pi * k / 40 - 0.6), cy + r * math.sin(2 * math.pi * k / 40 - 0.6)) for k in range(43)]
        _main_levee(d, pts, c, ep, rnd)
        if f.get("plein"):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c + (255,))
    elif nom == "texte":
        t = craie.lignes_texte(tr(f["texte"], lg), int(f.get("taille", 40)), w, c)[0]
        x, y = P(f["position"])
        im.alpha_composite(t, (int(max(0, min(w - t.width, x - t.width / 2))), int(max(0, min(h - t.height, y - t.height / 2)))))
    elif nom == "formule":
        t = craie.formule_craie(tr(f["tex"], lg), int(f.get("largeur", w // 2)), int(f.get("hauteur", 90)), 70, c)
        x, y = P(f["position"])
        im.alpha_composite(t, (int(max(0, min(w - t.width, x - t.width / 2))), int(max(0, min(h - t.height, y - t.height / 2)))))
    else:
        raise PageInvalide(f"demonstration : forme de croquis inconnue « {nom} » (axes, courbe, segment, fleche, cercle, "
                           "texte, formule)")
    return im


def page_demonstration(d: dict, lg: str) -> Plan:
    p = Plan(tr(d["voix"], lg))
    nrep = len(p.repliques)
    A = (M, T_BAS + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.1))]
    p.elements.append(bandeau_element(tr(d.get("titre", TITRES[lg]), lg), sous_titre=tr(d.get("sous_titre", ""), lg)))
    bx0, by0, bx1, by1 = A[0] + 28, A[1] + 24, 1440, A[3] - 22
    p.elements.append(Element(craie.tableau_noir(bx1 - bx0, by1 - by0), centre((bx0, by0, bx1, by1)), (-1, 0.15),
                              "fondu", 0.4, clip=clip(A)))
    croquis = d.get("croquis") or []
    cw = int(d.get("largeur_croquis", 470)) if croquis else 0
    gauche, larg = bx0 + 50, bx1 - bx0 - 100 - (cw + 20 if croquis else 0)
    y = by0 + 50
    decalage = 0
    if d.get("enonce"):
        for j, im in enumerate(craie.lignes_texte(tr(d["enonce"], lg), int(d.get("taille_enonce", 40)), bx1 - bx0 - 100)):
            p.elements.append(Element(im, (gauche + im.width / 2, y + im.height / 2), (0, 0.05 + 0.3 * j), "balayage",
                                      craie.duree_ecriture(im), son="craie"))
            y += im.height + 4
        y += 18
        decalage = 1
    lignes = d["lignes"]
    if not lignes:
        raise PageInvalide("demonstration : au moins une ligne")
    pas = min(170, (by1 - 75 - y) // len(lignes))
    if pas < 70:
        raise PageInvalide(f"demonstration : trop de lignes ({len(lignes)}) pour l'ardoise ; scinder la démonstration")
    taille = int(d.get("taille", 84))
    for i, ligne in enumerate(lignes):
        instant = ref(ligne.get("a"), (min(i + decalage, nrep - 1), 0.08))
        yc = y + i * pas + pas / 2
        couleur = COULEURS.get(ligne.get("couleur", "jaune" if ligne.get("encadre") else "blanc"), craie.CRAIE)
        if "tex" in ligne:
            from ..formules import image_formule
            propre = image_formule(tr(ligne["tex"], lg), couleur, int(ligne.get("largeur", larg)), pas - 16,
                                   taille_max=int(ligne.get("taille", taille)), taille_min=28)
        elif "texte" in ligne:
            propre = craie.lignes_texte(tr(ligne["texte"], lg), int(ligne.get("taille", 42)), larg, couleur)[0]
        else:
            raise PageInvalide("demonstration : une ligne demande « tex » ou « texte »")
        grenu = craie.grain(propre, graine=31 + i)
        sp, duree = _ecrire(propre, grenu)
        x = gauche + int(ligne.get("retrait", 0))
        p.elements.append(Element(sp, (x + propre.width / 2, yc), instant, "aucun", duree, son="craie"))
        if ligne.get("encadre"):                 # cadre à main levée autour du résultat, juste après l'écriture
            w, h = propre.width + 40, propre.height + 26
            cadre = Image.new("RGBA", (w + 12, h + 12), (0, 0, 0, 0))
            rnd = random.Random(7 + i)
            _main_levee(ImageDraw.Draw(cadre), [(6, 8), (w + 4, 6), (w + 6, h + 4), (8, h + 6), (6, 4)], craie.CRAIE_JAUNE, 5, rnd)
            cadre = craie.grain(cadre, graine=55 + i)
            k, f = instant[0], instant[1]
            p.elements.append(Element(effets.trace(cadre, 0.9, part_encre=0.92, ordre=effets.ordre_ecriture(cadre),
                                                   pinceau=effets.baton_craie(110)),
                                      (x + propre.width / 2, yc), (k, f + 0.02, duree + 0.1), "aucun", 0.9))
    if croquis:
        zx0, zy0, zx1, zy1 = bx1 - 50 - cw, by0 + 40 + (y - by0 - 50 if decalage else 0), bx1 - 40, by1 - 60
        w, h = zx1 - zx0, zy1 - zy0
        for j, f in enumerate(croquis):
            im = _forme(f, lg, w, h, random.Random(11 + j))
            propre = im
            grenu = craie.grain(im, graine=71 + j)
            sp, duree = _ecrire(propre, grenu)
            p.elements.append(Element(sp, ((zx0 + zx1) / 2, (zy0 + zy1) / 2),
                                      ref(f.get("a"), (min(j + decalage, nrep - 1), 0.3)), "aucun", duree, son="craie"))
    nom = d.get("perso", "john-presente")
    h = int(d.get("hauteur_perso", 620))
    miroir = bool(d.get("miroir_perso", not nom.startswith("lina")))
    parle = (lambda u: p.parle_a(0.3 + u)) if d.get("perso_parle", False) else None
    p.elements.append(Element(vivant(nom, h, miroir, parle), ((1440 + L - M) / 2 + 10, A[3] - 7 - h / 2 - 4), (-1, 0.3),
                              "glisse", clip=clip(A)))
    if d.get("bulle"):
        bu = bulle(tr(d["bulle"], lg), 38, 380, queue=(0.5, 1.15))
        p.elements.append(Element(bu, ((1440 + L - M) / 2 + 10, A[1] + 16 + bu.height / 2),
                                  ref(d.get("a_bulle"), (nrep - 1, 0.5)), "pop", son="pop"))
    return p


TYPES_DEMO = {"demonstration": page_demonstration}
