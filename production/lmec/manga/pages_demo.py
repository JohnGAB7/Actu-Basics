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
      perso: john-presente                               # personnage à droite, pose fixe (défaut : John, qui bouge)
      voix: {fr: [...], en: [...]}

Pour mieux suivre le raisonnement (JG, 25/12/2026), tout est facultatif :

      but: '\\bar{z}'                                    # ce qu'on veut obtenir, affiché dès le début, en jaune
      termes:                                            # un terme garde sa couleur de ligne en ligne
        - {tex: '\\bar{z}-b', couleur: orange}
      lignes:
        - {tex: 'S=...', deja: true}                     # acquis de la page précédente : déjà au tableau, en pâle
        - {tex: ['S=A', '+2\\times B', '+C']}             # formule longue : une rangée par morceau, écrites à la suite
        - tex: 'A+B'
          note: {fr: "vidéo 7", en: "video 7"}           # justification, en petit, en bleu, à côté de la ligne
          barre: [{tex: 'B', a: [4, 0.02], note: '0'}]   # terme barré à la craie orange (rang: 1 = 2e occurrence)

Instants par défaut : l'énoncé à la réplique 0, la ligne i à la réplique i + 1 (i si pas d'énoncé), bornée à la
dernière (une ligne `deja` ne compte pas) ; chaque élément du croquis avec la ligne de même rang. `a: [réplique, fraction]` impose un instant."""
from __future__ import annotations

import math
import random

from PIL import Image, ImageDraw

from . import craie, effets
from . import encre as E
from .pages import (G, LIBELLES, M, T_BAS, PageInvalide, bandeau_element, bulle, centre, clip, perso, ref, tr, vivant)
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


BUT = {"fr": "But :", "en": "Goal:"}
X_TABLEAU = 1500                # bord droit de l'ardoise ; le personnage occupe le reste
TAILLE_LISIBLE = 36             # en points (50 px) : en dessous, une formule se lit mal sur un téléphone
# John : il réfléchit en gros plan pendant l'énoncé, puis il est en pied pendant l'écriture ; il montre le résultat.
POSES = ("john-presente", "john-tablette", "john-presente", "john-attend")
POSE_ENONCE, POSE_RESULTAT = "john-reflechi", "john-presente"
GROS_PLANS = ("john-reflechi", "john-joie", "john-determine", "john-gene", "john-surprise")


def _couleur(nom: str):
    if nom not in COULEURS:
        raise PageInvalide(f"demonstration : couleur inconnue « {nom} » ({', '.join(COULEURS)})")
    return COULEURS[nom]


def _tailles(mesures: list[dict], haut: int, maxi: int, ecart: int = 16) -> list[int]:
    """Taille (en points) de chaque rangée. Une même taille pour toutes, la plus grande qui fait tenir l'ensemble en
    hauteur ; une formule trop large est réduite seule, et les autres ne la dépassent pas de plus de moitié.
    `mesures` : largeur et hauteur par point, largeur permise, hauteur fixe (note, texte, cadre), taille maximale de la ligne."""
    def pour(t: float) -> list[int]:
        return [max(28, int(min(m["maxi"] or t, t, m["large"] / m["w"]))) if m["w"] else 0 for m in mesures]

    def total(ts: list[int]) -> float:
        return sum(t * m["h"] + m["fixe"] + ecart for t, m in zip(ts, mesures))

    if not any(m["w"] for m in mesures):
        return [0] * len(mesures)
    t = maxi
    while t > 28 and total(pour(t)) > haut:
        t -= 2
    ts = pour(t)
    plafond = max(60, int(1.5 * min(x for x, m in zip(ts, mesures) if m["w"])))
    return [x if m["maxi"] else min(x, plafond) for x, m in zip(ts, mesures)]


def _trait_craie(p: Plan, im: Image.Image, pos, instant, duree: float, graine: int) -> None:
    im = craie.grain(im, graine=graine)
    p.elements.append(Element(effets.trace(im, duree, part_encre=0.92, ordre=effets.ordre_ecriture(im),
                                           pinceau=effets.baton_craie(110)), pos, instant, "aucun", duree))


def _barrer(p: Plan, b: dict, boite: tuple, x: float, y: float, instant: tuple, lg: str, graine: int) -> None:
    """Barre un terme à la craie orange ; `note` : ce qu'il devient (0, 1…), écrit au-dessus du trait."""
    x0, y0, x1, y1 = boite
    w, h, m = int(x1 - x0) + 24, int(y1 - y0) + 8, 8
    im = Image.new("RGBA", (w + 2 * m, h + 2 * m), (0, 0, 0, 0))
    _main_levee(ImageDraw.Draw(im), [(m, h + m), (w + m, m)], COULEURS["orange"], 7, random.Random(graine))
    cx, cy = x + (x0 + x1) / 2, y + (y0 + y1) / 2
    _trait_craie(p, im, (cx, cy), instant, 0.6, graine)
    if b.get("note") is not None:
        n = craie.formule_craie(str(tr(b["note"], lg)), 160, 60, 44, COULEURS["orange"])
        k, f, *s = instant
        p.elements.append(Element(n, (cx + w / 2 + n.width / 2 + 4, cy - h / 2 - 4), (k, f, (s[0] if s else 0) + 0.6), "fondu", 0.3))


def _john_vivant(p: Plan, zone, clip_case, instants: list, resultat: tuple | None, avec_enonce: bool, h: int,
                 pose_finale: str = POSE_RESULTAT) -> None:
    """John change de pose avec les étapes : il réfléchit pendant l'énoncé, montre, écoute ou relit ses notes pendant
    l'écriture, et montre le résultat encadré (`pose_finale` : `john-joie` à la fin d'une longue démonstration). Il reste bouche fermée : la voix est celle de la narratrice."""
    suite = [((-1, 0.3), POSE_ENONCE if avec_enonce else POSES[0])]
    suite += [(t, POSES[(i + (0 if avec_enonce else 1)) % len(POSES)]) for i, t in enumerate(instants)]
    if resultat:
        suite = [(t, n) for t, n in suite if t[:2] < resultat[:2]] + [(resultat, pose_finale)]
        suite = [e for k, e in enumerate(suite) if not k or e[1] != suite[k - 1][1]]     # même pose : pas de fondu
    cx, bas = (zone[0] + zone[2]) / 2, zone[3]
    for i, (t, nom) in enumerate(suite):
        gros_plan = nom in GROS_PLANS
        hauteur = 285 if gros_plan else h
        fin = suite[i + 1][0] if i + 1 < len(suite) else None
        p.elements.append(Element(vivant(nom, hauteur, not gros_plan), (cx, bas - hauteur / 2 - (0 if gros_plan else 4)), t,
                                  "glisse" if i == 0 else "fondu", 0.3, clip=clip_case, fin=fin))


def page_demonstration(d: dict, lg: str) -> Plan:
    from ..formules import _image, formule_en_couleurs
    p = Plan(tr(d["voix"], lg))
    nrep = len(p.repliques)
    A = (M, T_BAS + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.1))]
    p.elements.append(bandeau_element(tr(d.get("titre", TITRES[lg]), lg), sous_titre=tr(d.get("sous_titre", ""), lg)))
    bx0, by0, bx1, by1 = A[0] + 28, A[1] + 24, X_TABLEAU, A[3] - 22
    p.elements.append(Element(craie.tableau_noir(bx1 - bx0, by1 - by0), centre((bx0, by0, bx1, by1)), (-1, 0.15),
                              "fondu", 0.4, clip=clip(A)))
    lignes = d["lignes"]
    if not lignes:
        raise PageInvalide("demonstration : au moins une ligne")
    croquis = d.get("croquis") or []
    cw = int(d.get("largeur_croquis", 470)) if croquis else 0
    gauche, larg_tot = bx0 + 50, bx1 - bx0 - 100
    larg = larg_tot - (cw + 20 if croquis else 0)
    y = by0 + 44
    decalage = 0

    # Énoncé, puis but : ce qu'on cherche reste visible pendant toute la page.
    but = None
    if d.get("but"):
        etiquette = craie.lignes_texte(BUT[lg], 46, 300, craie.CRAIE_JAUNE)[0]
        f = craie.formule_craie(tr(d["but"], lg), larg_tot // 2, 76, 50)
        but = Image.new("RGBA", (etiquette.width + 14 + f.width, max(etiquette.height, f.height)), (0, 0, 0, 0))
        but.alpha_composite(etiquette, (0, (but.height - etiquette.height) // 2))
        but.alpha_composite(f, (etiquette.width + 14, (but.height - f.height) // 2))
    if d.get("enonce"):
        texte, te = tr(d["enonce"], lg), int(d.get("taille_enonce", 52))
        dispo = larg_tot - (but.width + 50 if but else 0)
        ims = craie.lignes_texte(texte, te, dispo)
        if len(ims) > 1 and "taille_enonce" not in d:       # sur une seule ligne si une taille à peine plus petite suffit
            for t in (48, 44):
                essai = craie.lignes_texte(texte, t, dispo)
                if len(essai) < len(ims):
                    ims = essai
                    break
        if len(ims) > 2 and "taille_enonce" not in d:       # un énoncé long laisse la place aux formules
            ims = craie.lignes_texte(texte, 40, dispo)
        if but and len(ims) > 1:                            # le but passe sous l'énoncé
            ims = craie.lignes_texte(texte, te, larg_tot)
        for j, im in enumerate(ims):
            p.elements.append(Element(im, (gauche + im.width / 2, y + im.height / 2), (0, 0.05 + 0.3 * j), "balayage",
                                      craie.duree_ecriture(im)))
            y += im.height
        if but and len(ims) == 1 and ims[0].width <= dispo:
            p.elements.append(Element(but, (gauche + larg_tot - but.width / 2, y - ims[0].height / 2), (0, 0.45), "balayage", 0.9))
            but = None
        decalage = 1
    if but:
        p.elements.append(Element(but, (gauche + but.width / 2, y + but.height / 2), (0, 0.45), "balayage", 0.9))
        y += but.height
    if decalage or d.get("but"):
        y += 14

    # Rangées : une par ligne, plusieurs si la formule est donnée en morceaux.
    rangees = []                                  # (n° de ligne, tex ou None, retrait)
    for i, ligne in enumerate(lignes):
        if "tex" in ligne:
            t = tr(ligne["tex"], lg)
            for j, morceau in enumerate(t if isinstance(t, list) else [t]):
                rangees.append((i, morceau, int(ligne.get("retrait", 0)) + (70 if j else 0)))
        elif "texte" in ligne:
            rangees.append((i, None, int(ligne.get("retrait", 0))))
        else:
            raise PageInvalide("demonstration : une ligne demande « tex » ou « texte »")
    haut = by1 - 66 - y
    if haut // len(rangees) < 70:
        raise PageInvalide(f"demonstration : trop de lignes ({len(rangees)}) pour l'ardoise ; scinder la démonstration")
    notes = {i: craie.lignes_texte(tr(l["note"], lg), 42, larg, COULEURS["bleu"])[0] for i, l in enumerate(lignes) if l.get("note")}
    derniere = {i: r for r, (i, _, _) in enumerate(rangees)}     # la note suit la dernière rangée de sa ligne
    mesures, dessous = [], set()
    for r, (i, tex, retrait) in enumerate(rangees):
        if tex is None:
            mesures.append({"w": 0, "h": 0, "large": 0, "maxi": None, "fixe": int(1.35 * int(lignes[i].get("taille", 46)))})
            continue
        im = _image(tex, 40, craie.CRAIE)
        m = {"w": im.width / 40, "h": im.height / 40, "fixe": 22 if lignes[i].get("encadre") and r == derniere[i] else 0, "maxi": lignes[i].get("taille"),
             "large": min(int(lignes[i].get("largeur", larg)), larg - retrait)}
        if i in notes and r == derniere[i]:       # à droite si la formule reste lisible, sinon dessous
            reste = m["large"] - notes[i].width - 40
            if reste / m["w"] >= min(48, m["large"] / m["w"]):
                m["large"] = reste
            else:
                m["fixe"] += notes[i].height
                dessous.add(r)
        mesures.append(m)
    tailles = _tailles(mesures, haut, int(d.get("taille", 84)))
    hauteurs = [t * m["h"] + m["fixe"] for t, m in zip(tailles, mesures)]
    ecart = min(64, max(0, haut - sum(hauteurs)) / len(rangees))
    milieux, bas = [], y
    for h_r in hauteurs:
        milieux.append(bas + (h_r + ecart) / 2)
        bas += h_r + ecart

    termes = [(tr(t["tex"], lg), _couleur(t.get("couleur", "orange"))) for t in d.get("termes") or []]
    instants, resultat, rang_voix, fait, barres = [], None, decalage, {}, {}
    for r, (i, tex, retrait) in enumerate(rangees):
        ligne = lignes[i]
        deja = bool(ligne.get("deja"))
        if i not in fait:                         # première rangée de la ligne : son instant
            fait[i] = ref(ligne.get("a"), (-1, 0.5) if deja else (min(rang_voix, nrep - 1), 0.08))
            if not deja:
                rang_voix += 1
                instants.append(fait[i])
            barres[i] = {n: b for n, b in enumerate(ligne.get("barre") or [])}
        k, f, *s = fait[i]
        instant = (k, f, s[0] if s else 0.0)
        yc = milieux[r]
        x = gauche + retrait
        couleur = _couleur(ligne.get("couleur", "jaune" if ligne.get("encadre") else "blanc"))
        boites = {}
        if tex is None:
            propre = craie.lignes_texte(tr(ligne["texte"], lg), int(ligne.get("taille", 46)), larg - retrait, couleur)[0]
        else:
            if tailles[r] < TAILLE_LISIBLE:
                p.alertes.append(f"formule trop petite pour un téléphone, à couper en morceaux (tex: [.., ..]) : « {tex[:60]} »")
            voulus = [] if ligne.get("termes") is False else list(termes)
            voulus += [(tr(b["tex"], lg), None) for b in barres[i].values() if tr(b["tex"], lg) not in [t for t, _ in voulus]]
            voulus = [(t, c) for t, c in voulus if t in tex]
            if voulus:
                propre, boites = formule_en_couleurs(tex, tailles[r], tuple(couleur), tuple(voulus))
            else:
                propre = _image(tex, tailles[r], tuple(couleur))
        note = notes.get(i) if r == derniere[i] else None
        if note is not None and r in dessous:
            yc -= note.height / 2
        cx = x + propre.width / 2
        grenu = craie.grain(propre, graine=31 + r)
        if deja:
            grenu.putalpha(grenu.getchannel("A").point(lambda v: int(v * 0.62)))
            p.elements.append(Element(grenu, (cx, yc), instant, "fondu", 0.4))
            duree = 0.0
        else:
            sp, duree = _ecrire(propre, grenu)
            p.elements.append(Element(sp, (cx, yc), instant, "aucun", duree))
        fait[i] = (k, f, instant[2] + duree + 0.15)          # la rangée suivante s'écrit à la suite
        if note is not None:
            pos = ((x + note.width / 2 + 10, yc + propre.height / 2 + note.height / 2) if r in dessous
                   else (gauche + larg - note.width / 2, yc))
            p.elements.append(Element(note, pos, fait[i], "balayage", 0.6))
        if ligne.get("encadre"):                 # cadre à main levée autour du résultat, juste après l'écriture
            w, h = propre.width + 40, propre.height + 26
            cadre = Image.new("RGBA", (w + 12, h + 12), (0, 0, 0, 0))
            _main_levee(ImageDraw.Draw(cadre), [(6, 8), (w + 4, 6), (w + 6, h + 4), (8, h + 6), (6, 4)], craie.CRAIE_JAUNE, 5,
                        random.Random(7 + i))
            _trait_craie(p, cadre, (cx, yc), fait[i], 0.9, 55 + i)
            resultat = fait[i]
        for n, b in list(barres[i].items()):
            trouves = boites.get(tr(b["tex"], lg)) or []
            rang = int(b.get("rang", 0))
            if rang < len(trouves):
                _barrer(p, b, trouves[rang], x, yc - propre.height / 2, ref(b.get("a"), fait[i]), lg, 91 + 7 * i + n)
                del barres[i][n]
        if r == derniere[i] and barres[i]:
            raise PageInvalide(f"demonstration : terme à barrer introuvable : « {tr(next(iter(barres[i].values()))['tex'], lg)} »")
    if croquis:
        zx0, zy0, zx1, zy1 = bx1 - 50 - cw, y, bx1 - 40, by1 - 60
        w, h = zx1 - zx0, zy1 - zy0
        for j, f in enumerate(croquis):
            im = _forme(f, lg, w, h, random.Random(11 + j))
            sp, duree = _ecrire(im, craie.grain(im, graine=71 + j))
            p.elements.append(Element(sp, ((zx0 + zx1) / 2, (zy0 + zy1) / 2),
                                      ref(f.get("a"), (min(j + decalage, nrep - 1), 0.3)), "aucun", duree))
    zone = (X_TABLEAU, A[1], L - M, A[3] - 7)
    xp = (zone[0] + zone[2]) / 2
    h = int(d.get("hauteur_perso", 620))
    if d.get("perso") or d.get("perso_parle") or d.get("bulle"):       # pose fixe choisie par la fiche
        nom = d.get("perso", "john-presente")
        if "hauteur_perso" not in d:                       # un dessin large (bras tendu) ne cache pas l'ardoise
            h = min(h, int(400 / (perso(nom, 400).width / 400)))
        miroir = bool(d.get("miroir_perso", not nom.startswith("lina")))
        parle = (lambda u: p.parle_a(0.3 + u)) if d.get("perso_parle", False) else None
        p.elements.append(Element(vivant(nom, h, miroir, parle), (xp, zone[3] - h / 2 - 4), (-1, 0.3), "glisse", clip=clip(A)))
    else:
        _john_vivant(p, zone, clip(A), instants, resultat, bool(decalage), h,
                     d.get("pose_finale", POSE_RESULTAT))
    if d.get("bulle"):
        bu = bulle(tr(d["bulle"], lg), 38, 350, queue=(0.5, 1.15))
        p.elements.append(Element(bu, (xp, A[1] + 16 + bu.height / 2),
                                  ref(d.get("a_bulle"), (nrep - 1, 0.5)), "pop", son="pop"))
    return p


TYPES_DEMO = {"demonstration": page_demonstration}
