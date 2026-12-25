"""Pages manga décrites dans une fiche YAML (`type_fiche: manga`) : chaque type de page a sa mise en page,
ses personnages et ses animations ; la fiche ne fournit que les textes, les formules et les répliques.

Types de page (documentation : docs/technique/style-manga.md, section « Fiche manga ») :
    question, definition, univers, calcul, erreur, exercice, retenir
    et, dans pages_donnees.py : tableau, ensembles, tri, escalier, regles, codage, qcm
    et, dans pages_echantillons.py : tableau-pieges, echantillons, cible

Les textes sont bilingues ({fr: …, en: …}) ou neutres (formules, nombres). Chaque élément apparaît sur une
réplique de la voix : `a: [k, f]` = début de la réplique k + f × sa durée (k compte à partir de 0).
"""
from __future__ import annotations

import math
import random
from functools import lru_cache
from typing import Callable
from pathlib import Path

from PIL import Image, ImageDraw

from ..formules import image_formule
from . import encre as E
from . import effets
from .scene import Case, Element, Plan, L, H

M, G = 40, 24                 # marge de page, gouttière entre cases
T_BAS = 170                   # bas du bandeau de titre
DEPOT = Path(__file__).resolve().parents[3]

# Libellés des bandeaux et onomatopées, par langue (la fiche peut les remplacer).
LIBELLES = {
    "fr": {"definition": "DÉFINITION", "erreur": "ERREUR FRÉQUENTE", "exercice": "À TOI !", "retenir": "À RETENIR",
           "exemple": "EXEMPLE", "faux": "FAUX !", "tadam": "TADAM !", "suite": "À SUIVRE", "pause": "Pause !"},
    "en": {"definition": "DEFINITION", "erreur": "COMMON MISTAKE", "exercice": "YOUR TURN!", "retenir": "KEY TAKEAWAY",
           "exemple": "EXAMPLE", "faux": "WRONG!", "tadam": "TA-DA!", "suite": "COMING NEXT", "pause": "Pause!"},
}

# Tailles minimales pour la lecture sur téléphone (image 1920 × 1080 vue sur ~15 cm de large).
T_CARTOUCHE, T_BULLE, T_FORMULE = 50, 52, 84


class PageInvalide(ValueError):
    pass


# ---------------------------------------------------------------- utilitaires
def tr(valeur, langue: str):
    """Texte de la langue (ou valeur neutre)."""
    if isinstance(valeur, dict):
        if langue not in valeur:
            raise PageInvalide(f"texte sans version « {langue} » : {valeur}")
        return valeur[langue]
    return valeur


def ref(valeur, defaut: tuple) -> tuple:
    if valeur is None:
        return defaut
    v = tuple(valeur)
    if len(v) not in (2, 3):
        raise PageInvalide(f"instant invalide {valeur} : attendu [réplique, fraction] ou [réplique, fraction, secondes]")
    return v


def clip(r):
    return (r[0] + 7, r[1] + 7, r[2] - 7, r[3] - 7)


def centre(r):
    return ((r[0] + r[2]) / 2, (r[1] + r[3]) / 2)


def formule(tex: str, largeur: int, hauteur: int, taille: int = T_FORMULE, couleur=E.ENCRE) -> Image.Image:
    return image_formule(tex, couleur, largeur, hauteur, taille_max=taille, taille_min=30)


def carte_formule(tex: str, largeur: int, hauteur: int, taille: int = 96, fond=(255, 255, 255), surligne=False) -> Image.Image:
    """Formule posée sur une carte (bord d'encre, ombre), jaune si `surligne` (résultat)."""
    f = formule(tex, largeur - 80, hauteur - 50, taille)
    w, h = f.width + 80, f.height + 50
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=18, fill=E.ENCRE)
    d.rounded_rectangle([6, 6, w - 7, h - 7], radius=14, fill=(E.OR if surligne else fond))
    im.alpha_composite(f, ((w - f.width) // 2, (h - f.height) // 2))
    return E.ombre_douce(im, 8, 6, 60)


PERSONNAGES = DEPOT / "assets/personnages/manga"


@lru_cache(maxsize=64)
def perso(nom: str, hauteur: int, miroir: bool = False) -> Image.Image:
    """Lina ou Cubo, dessin des planches de JG (assets/personnages/manga, découpés par decoupe.py), mis à la
    hauteur voulue sans déformation. `miroir` : retourné (Cubo seulement : le Σ du sweat de Lina s'inverserait)."""
    im = Image.open(PERSONNAGES / f"{nom}.png").convert("RGBA")
    if miroir:
        if nom.startswith("lina"):
            raise PageInvalide("Lina ne se retourne pas (le Σ de son sweat serait inversé)")
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    k = hauteur / im.height
    return im.resize((max(1, round(im.width * k)), hauteur), Image.LANCZOS)


def variantes(nom: str) -> list[str]:
    """États de bouche et d'yeux fournis pour ce dessin (amélioration 4) : `<nom>--parle`, `<nom>--a`,
    `<nom>--cligne` dans assets/personnages/manga. Liste vide si le personnage n'en a pas."""
    return [v for v in ("parle", "a", "cligne") if (PERSONNAGES / f"{nom}--{v}.png").exists()]


def vivant(nom: str, hauteur: int, miroir: bool = False, parle: Callable[[float], bool] | None = None):
    """Sprite animé : légère respiration (étirement vertical de 1,5 %, période 2,4 s), pieds fixes. Si le dessin a
    ses variantes, le personnage cligne des yeux (toutes les 3,7 s environ) et, quand `parle(u)` est vrai, sa
    bouche s'ouvre et se ferme au rythme d'une parole (environ 9 changements par seconde)."""
    etats = variantes(nom)
    images = {"": perso(nom, hauteur, miroir)}
    for v in etats:
        images[v] = perso(f"{nom}--{v}", hauteur, miroir)
    base = images[""]
    syllabes = [random.Random(sum(map(ord, nom)) + i).choice(["parle", "a", "parle", ""]) for i in range(64)]
    cache = {}

    def sprite(u: float) -> Image.Image:
        k = round(math.sin(2 * math.pi * u / 2.4) * 4) / 4       # 9 états de respiration, mis en cache
        etat = ""
        if parle is not None and parle(u) and ("parle" in etats or "a" in etats):
            etat = syllabes[int(u * 9) % len(syllabes)]
            etat = etat if etat in etats else ("parle" if "parle" in etats else "")
        elif "cligne" in etats and (u + 0.9) % 3.7 < 0.14:
            etat = "cligne"
        if (k, etat) not in cache:
            src = images[etat]
            h = round(src.height * (1 + 0.015 * k))
            im = Image.new("RGBA", (base.width, base.height + 8), (0, 0, 0, 0))
            etire = src.resize((base.width, h), Image.BILINEAR)
            im.alpha_composite(etire, (0, base.height + 8 - h - 4))
            cache[(k, etat)] = im
        return cache[(k, etat)]
    return sprite


def lignes_vitesse_anim(w, h, centre_xy, **kw):
    cache = {}

    def sprite(u):
        g = int(u * 12) % 6           # 12 changements par seconde, 6 variantes
        if g not in cache:
            cache[g] = E.lignes_vitesse(w, h, centre_xy, graine=g, **kw)
        return cache[g]
    return sprite


def ease(x: float) -> float:
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def de_or(face: int, cote: int) -> Image.Image:
    im = E.de(face, cote)
    halo = Image.new("RGBA", (im.width + 40, im.height + 40), (0, 0, 0, 0))
    ImageDraw.Draw(halo).rounded_rectangle([0, 0, halo.width - 1, halo.height - 1], radius=50, fill=E.OR + (255,))
    halo.alpha_composite(im, (20, 20))
    return halo


def bandeau_element(texte: str, fond=E.ENCRE, encre=(255, 255, 255), sous_titre: str = "") -> Element:
    T = (M, M, L - M, T_BAS)
    return Element(E.bandeau(texte, T[2] - T[0], T[3] - T[1], fond=fond, encre=encre, sous_titre=sous_titre),
                   centre(T), (-1, 0.0), "balayage", 0.4)


def bulle(texte: str, taille: int = T_BULLE, largeur: int = 360, queue=(0.5, 1.15)) -> Image.Image:
    b, _ = E.bulle(texte, taille, largeur, queue=queue)
    return b


@lru_cache(maxsize=8)
def logo(langue: str, cote: int) -> Image.Image:
    """Logo officiel, variante sombre sur le fond clair (charte : logo.sur_fond_clair), redimensionné
    proportionnellement, jamais redessiné."""
    nom = "logo-dark.png" if langue == "fr" else "logo-dark-en.png"
    im = Image.open(DEPOT / "assets/brand/actu-basics" / nom).convert("RGBA")
    k = cote / max(im.width, im.height)
    return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)


# ---------------------------------------------------------------- pages
def page_question(d: dict, lg: str) -> Plan:
    """Lina face au problème. Répliques : 0 situation, 1 information donnée par Cubo, 2 question."""
    p = Plan(tr(d["voix"], lg))
    A = (M, M, 1100, 690)
    B = (1100 + G, M, L - M, 690)
    C = (M, 690 + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0)), Case(B, (0, 0.85), trame=True), Case(C, (2, 0.0), fond=(255, 255, 255))]
    aw, ah = A[2] - A[0] - 14, A[3] - A[1] - 14
    p.elements += [
        Element(lignes_vitesse_anim(aw, ah, (aw * 0.68, ah * 0.48), vide=0.18), centre(A), (0, 0.0), "fondu", clip=clip(A)),
        Element(vivant("lina-lance-sans-de", 600), (270, 375), (-1, 0.0), "glisse", clip=clip(A)),
    ]
    face = int(d.get("de", 6))

    def de_vol(u):
        k = min(1.0, u / 1.3)
        return E.de(face if k >= 1 else 1 + int(u * 9) % 6, 130).rotate((1 - k) * 720, expand=True, resample=Image.BICUBIC)

    def pos_vol(u):
        k = min(1.0, u / 1.3)
        return (450 + k * 330, 220 - math.sin(k * math.pi) * 150 + k * 190)
    p.elements += [
        Element(de_vol, pos_vol, (0, 0.05), "aucun", clip=clip(A)),
        Element(E.sfx(tr(d.get("onomatopee", {"fr": "TOC !", "en": "TOK!"}), lg), 120, angle=-10), (870, 200), (0, 0.75),
                "tampon", 0.22, son="tampon"),
        Element(vivant("cubo-clin", 380), (1500, 470), (0, 0.9), "glisse", clip=clip(B)),
        Element(bulle(tr(d["bulle_cubo"], lg), 56, 380, queue=(0.75, 1.15)), (1530, 150), ref(d.get("a_bulle"), (1, 0.55)),
                "pop", son="pop"),
        Element(E.cartouche(tr(d["cartouche"], lg), 58, 1320), (850, centre(C)[1]), (2, 0.0), "glisse"),
        Element(perso("lina-surprise", 300), (1720, C[3] - 150), (2, 0.2), "pop", clip=clip(C)),
        Element(E.sfx("?!", 120, couleur=E.ALERTE, angle=12), (1585, 820), (2, 0.35), "tampon", 0.2, tremble=2),
    ]
    return p


def page_definition(d: dict, lg: str) -> Plan:
    """Définition formelle. Répliques : 0 hypothèses, 1 formule (puis lecture en mots).
    `style: tableau` : la même définition écrite à la craie sur le tableau, John (ou `perso`) à côté."""
    if d.get("style") == "tableau":
        return _definition_tableau(d, lg)
    p = Plan(tr(d["voix"], lg))
    A = (M, T_BAS + G, 1320, H - M)
    B = (1320 + G, T_BAS + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.1)), Case(B, (-1, 0.25), trame=True)]
    p.elements += [
        bandeau_element(tr(d.get("titre", LIBELLES[lg]["definition"]), lg), sous_titre=tr(d.get("sous_titre", ""), lg)),
    ]
    hyp = E.cartouche(tr(d["hypotheses"], lg), 52, 1150, police_nom="bulle")
    yh = max(300, A[1] + 30 + hyp.height / 2)              # un long texte descend au lieu de mordre le bandeau
    yf = max(590, yh + hyp.height / 2 + 200)
    p.elements += [
        Element(hyp, (680, yh), (0, 0.1), "glisse"),
        Element(carte_formule(tr(d["formule"], lg), 1180, 360 if yf <= 590 else 300, 124, surligne=True), (680, yf),
                (1, 0.05), "balayage", 0.9),
    ]
    if d.get("lecture"):
        p.elements.append(Element(E.cartouche(tr(d["lecture"], lg), 48, 1150), (680, 900), ref(d.get("a_lecture"), (1, 0.4)), "glisse"))
    p.elements.append(Element(vivant("cubo-montre", 330), (1615, 840), (-1, 0.3), "glisse", clip=clip(B)))
    if d.get("bulle"):
        p.elements.append(Element(bulle(tr(d["bulle"], lg), 48, 300, queue=(0.6, 1.15)), (1620, 400), ref(d.get("a_bulle"), (1, 0.6)),
                                  "pop", son="pop"))
    return p


def _definition_tableau(d: dict, lg: str) -> Plan:
    from . import craie
    p = Plan(tr(d["voix"], lg))
    A = (M, T_BAS + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.1))]
    p.elements.append(bandeau_element(tr(d.get("titre", LIBELLES[lg]["definition"]), lg),
                                      sous_titre=tr(d.get("sous_titre", ""), lg)))
    bx0, by0, bx1, by1 = A[0] + 28, A[1] + 24, 1440, A[3] - 22
    p.elements.append(Element(craie.tableau_noir(bx1 - bx0, by1 - by0), centre((bx0, by0, bx1, by1)), (-1, 0.15),
                              "fondu", 0.4, clip=clip(A)))
    gauche, larg = bx0 + 55, bx1 - bx0 - 110
    taille = int(d.get("taille_texte", 46))
    lignes = craie.lignes_texte(tr(d["hypotheses"], lg), taille, larg)
    pas, n = int(taille * 1.32), len(lignes)
    lect = craie.lignes_texte(tr(d["lecture"], lg), 38, larg)[:1] if d.get("lecture") else []
    reste = by1 - by0 - 130 - n * pas - 40 - (90 if lect else 0)
    f = craie.formule_craie(tr(d["formule"], lg), larg, max(120, min(260, reste)), 116)
    total = n * pas + 40 + f.height + (30 + lect[0].height if lect else 0)
    haut = by0 + max(55, (by1 - by0 - 40 - total) / 2)          # le bloc est centré sur l'ardoise
    # Les hypothèses s'écrivent pendant les répliques 0 à kf - 1 (réparties dans l'ordre), la formule à la réplique kf.
    kf = int(d.get("reponse_formule", 1))
    if not 1 <= kf < len(p.repliques):
        raise PageInvalide(f"definition : reponse_formule={kf} hors des répliques 1 à {len(p.repliques) - 1}")
    groupes = [[i for i in range(n) if i * kf // max(n, 1) == k] for k in range(kf)]
    for k, groupe in enumerate(groupes):
        for j, i in enumerate(groupe):
            im = lignes[i]
            p.elements.append(Element(im, (gauche + im.width / 2, haut + i * pas + im.height / 2),
                                      (k, 0.04 + 0.86 * j / len(groupe)), "balayage", craie.duree_ecriture(im)))
    yf = haut + n * pas + 40 + f.height / 2
    p.elements.append(Element(f, ((bx0 + bx1) / 2, yf), (kf, 0.05), "balayage", max(1.2, craie.duree_ecriture(f))))
    for im in lect:
        p.elements.append(Element(im, ((bx0 + bx1) / 2, yf + f.height / 2 + 30 + im.height / 2),
                                  ref(d.get("a_lecture"), (kf, 0.45)), "balayage", craie.duree_ecriture(im)))
    nom = d.get("perso", "john-presente")
    h = int(d.get("hauteur_perso", 620))
    miroir = bool(d.get("miroir_perso", not nom.startswith("lina")))   # il montre le tableau ; Lina jamais en miroir
    parle = (lambda u: p.parle_a(0.3 + u)) if d.get("perso_parle", True) else None
    p.elements.append(Element(vivant(nom, h, miroir, parle), ((1440 + L - M) / 2 + 10, A[3] - 7 - h / 2 - 4), (-1, 0.3), "glisse",
                              clip=clip(A)))
    if d.get("bulle"):
        bu = bulle(tr(d["bulle"], lg), 38, 380, queue=(0.5, 1.15))     # sous le bandeau, au-dessus de la tête
        p.elements.append(Element(bu, ((1440 + L - M) / 2 + 10, A[1] + 16 + bu.height / 2),
                                  ref(d.get("a_bulle"), (kf, 0.6)), "pop", son="pop"))
    return p


def page_univers(d: dict, lg: str) -> Plan:
    """Intuition : l'univers Ω (faces de dé) se restreint à l'événement B ; la face cible s'illumine.
    Répliques : 0 on ne regarde plus que les issues de B, 1 B devient le nouvel univers."""
    p = Plan(tr(d["voix"], lg))
    omega = [int(x) for x in d["omega"]]
    garde = [int(x) for x in d["garde"]]
    cible = d.get("cible")
    A = (M, M, L - M, 660)
    B = (M, 660 + G, 900, H - M)
    C = (900 + G, 660 + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0)), Case(B, (1, 0.3), trame=True), Case(C, (1, 0.55))]
    cA = clip(A)
    aw, ah = A[2] - A[0] - 14, A[3] - A[1] - 14
    p.elements.append(Element(lignes_vitesse_anim(aw, ah, (aw / 2, ah * 0.55), vide=0.36), centre(A), (1, 0.0), "fondu", clip=cA))

    def cadre(w, h, couleur, tex):
        im = Image.new("RGBA", (w, h + 100), (0, 0, 0, 0))
        dd = ImageDraw.Draw(im)
        dd.rounded_rectangle([3, 100, w - 4, h + 96], radius=40, outline=couleur, width=9)
        im.alpha_composite(formule(tex, w - 40, 90, 70, couleur=couleur), (30, 0))
        return im
    pas = 235
    y = 400
    xs = [L / 2 + (i - (len(omega) - 1) / 2) * pas for i in range(len(omega))]
    xs_g = [L / 2 + (j - (len(garde) - 1) / 2) * pas for j in range(len(garde))]
    p.elements.append(Element(cadre(len(omega) * pas + 90, 250, E.ENCRE, tr(d["etiquette_omega"], lg)), (L / 2, y - 50), (-1, 0.0),
                              "fondu", fin=(0, 0.7), clip=cA))
    for i, face in enumerate(omega):
        if face in garde:
            j = garde.index(face)

            def pos(u, x0=xs[i], x1=xs_g[j]):
                k = ease((u - (p.instant((1, 0.0)) - p.instant((-1, 0.05 * i)))) / 0.6)
                return (x0 + (x1 - x0) * k, y)

            def sprite(u, f=face, i=i):
                allume = cible is not None and f == int(cible) and u >= p.instant((1, 0.55)) - p.instant((-1, 0.05 * i))
                return de_or(f, 170) if allume else E.de(f, 170)
            p.elements.append(Element(sprite, pos, (-1, 0.05 * i), "pop", clip=cA))
        else:
            def pos(u, x0=xs[i], i=i):
                k = ease((u - (p.instant((0, 0.55)) - p.instant((-1, 0.05 * i)))) / 0.7)
                return (x0, y + k * 260)

            def sprite(u, f=face, i=i):
                return E.de(f, 170, grise=u >= p.instant((0, 0.5)) - p.instant((-1, 0.05 * i)))
            p.elements.append(Element(sprite, pos, (-1, 0.05 * i), "pop", clip=cA, fin=(1, 0.0)))
    p.elements += [
        Element(cadre(len(garde) * pas + 90, 250, E.BLEU, tr(d["etiquette_b"], lg)), (L / 2, y - 50), (1, 0.15), "pop", 0.35, clip=cA, son="pop"),
        Element(E.sfx("ZOOM !" if lg == "fr" else "ZOOM!", 120, couleur=E.BLEU, angle=-6), (1560, 130), (1, 0.1), "tampon", 0.22, clip=cA),
        Element(perso("lina-reflechie", 330), (centre(B)[0] - 170, B[3] - 172), (1, 0.3), "glisse", clip=clip(B)),
        Element(bulle(tr(d["bulle"], lg), 50, 320, queue=(0.0, 0.9)), (690, 830), (1, 0.4), "pop", son="pop"),
        Element(E.cartouche(tr(d["cartouche"], lg), 50, 880), centre(C), (1, 0.6), "glisse"),
    ]
    return p


def _lignes_calcul(p: Plan, lg: str, lignes: list, x0: int, y0: int, pas: int, larg: int, taille: int) -> tuple[list[Element], int]:
    """Une formule par ligne, balayée de gauche à droite ; retourne aussi le bord droit de la dernière ligne."""
    els, droite = [], x0
    for n, ligne in enumerate(lignes):
        f = formule(tr(ligne["tex"], lg), ligne.get("largeur", larg), min(175, pas - 10), ligne.get("taille", taille))
        if ligne.get("ecriture") == "main":      # écrite à la main, crayon visible (règle de JG du 24/12/2026)
            duree = effets.duree_ecriture(f)
            els.append(Element(effets.ecriture(f, duree), (x0 + f.width / 2, y0 + n * pas), ref(ligne.get("a"), (n, 0.2)),
                               "aucun", duree))
        else:
            els.append(Element(f, (x0 + f.width / 2, y0 + n * pas), ref(ligne.get("a"), (n, 0.2)), "balayage", 0.7))
        droite = x0 + f.width
    return els, droite


def _carte_resultat(lg: str, r: dict, droite: int, y: float, limite: int, defaut: tuple, taille: int = 84) -> Element:
    """Carte jaune du résultat, à droite de la dernière ligne (ou à la position donnée par la fiche)."""
    carte = carte_formule(tr(r["tex"], lg), int(r.get("largeur", 380)), 200, taille, surligne=True)
    x = r.get("x") or min(droite + 40 + carte.width / 2, limite - carte.width / 2)
    if not r.get("x") and not r.get("y") and droite + 20 + carte.width > limite:
        # pas la place à droite de la dernière ligne : la carte passe dessous, sans masquer le calcul
        x, y = limite - carte.width / 2, y + 85 + carte.height / 2
    return Element(carte, (x, r.get("y", y)), ref(r.get("a"), defaut), "tampon", 0.25, son="tadam")


def page_calcul(d: dict, lg: str) -> Plan:
    """Exemple résolu : une ligne de calcul par réplique, résultat sur carte jaune, vérification de Lina."""
    p = Plan(tr(d["voix"], lg))
    haut = M
    if d.get("titre"):
        p.elements.append(bandeau_element(tr(d["titre"], lg), sous_titre=tr(d.get("sous_titre", ""), lg)))
        haut = T_BAS + G
    A = (M, haut, 1440, H - M)
    B = (1440 + G, haut, L - M, 610)
    C = (1440 + G, 610 + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0)), Case(B, (-1, 0.2), trame=True)]
    y = haut + 80
    if d.get("cartouche"):
        p.elements.append(Element(E.cartouche(tr(d["cartouche"], lg), 46, 1300), (740, y), (0, 0.0), "glisse"))
        y += 130
    lignes = d["lignes"]
    pas = min(190, (A[3] - 60 - y) // max(1, len(lignes)))
    r = d["resultat"]
    for _ in range(2):
        els, droite = _lignes_calcul(p, lg, lignes, 90, y + 70, pas, 1280, d.get("taille", T_FORMULE))
        yr = y + 70 + (len(lignes) - 1) * pas
        carte = _carte_resultat(lg, r, droite, yr, A[2] - 30, (len(lignes) - 1, 0.85))
        deborde = carte.pos[1] + carte.sprite.height / 2 - (A[3] - 15)
        if deborde <= 0 or len(lignes) < 2:
            break
        # carte passée sous la dernière ligne et coupée par le bas de la case : on resserre les lignes
        pas -= int(deborde / (len(lignes) - 1)) + 1
    p.elements += els
    sfx = E.sfx(tr(d.get("onomatopee", LIBELLES[lg]["tadam"]), lg), 90, angle=-8)
    cx, cw, ch = carte.pos[0], carte.sprite.width, carte.sprite.height
    if carte.pos[1] > yr + 10:                            # carte passée sous la dernière ligne : onomatopée à sa gauche
        pos_sfx = (max(A[0] + 20 + sfx.width / 2, cx - cw / 2 - 30 - sfx.width / 2), carte.pos[1])
    elif cx + cw / 2 + 20 + sfx.width < A[2] - 10:        # à droite de la carte : ne masque aucune ligne
        pos_sfx = (cx + cw / 2 + 20 + sfx.width / 2, yr)
    elif yr + ch / 2 + 20 + sfx.height < A[3] - 10:       # sinon dessous
        pos_sfx = (cx, yr + ch / 2 + 10 + sfx.height / 2)
    else:                                                 # sinon à cheval sur la gouttière de droite, à la hauteur de la
        pos_sfx = (A[2] + 10, yr - ch / 2 + 15)           # carte : ne masque plus la fin de l'avant-dernière ligne
    p.elements += [
        carte,
        Element(sfx, pos_sfx,
                ref(r.get("a"), (len(lignes) - 1, 0.9)), "pop", 0.25),
        Element(vivant("cubo-explique", 280, miroir=True), (1675, (B[1] + B[3]) / 2 + 40), (-1, 0.3), "glisse", clip=clip(B)),
    ]
    v = d.get("verification")
    if v:
        k = ref(v.get("a"), (len(p.repliques) - 1, 0.0))
        p.cases.append(Case(C, k, trame=True, trame_opacite=40))
        p.elements += [Element(perso("lina-joie", 230), (centre(C)[0] + 70, C[3] - 120), k, "glisse", clip=clip(C)),
                       Element(bulle(tr(v["bulle"], lg), 46, 330, queue=(0.7, 1.25)), (centre(C)[0] - 20, C[1] + 85),
                               (k[0], k[1] + 0.4), "pop", son="pop")]
    return p


def page_erreur(d: dict, lg: str) -> Plan:
    """Erreur fréquente. Répliques : 0 Lina propose la mauvaise réponse (tampon FAUX !), 1 explication et correction.
    Colonne de droite empilée selon la hauteur réelle de chaque élément : rien ne se chevauche."""
    p = Plan(tr(d["voix"], lg))
    A = (M, T_BAS + G, 820, H - M)
    B = (820 + G, T_BAS + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.1), trame=True, trame_opacite=90), Case(B, (-1, 0.2))]
    xb = centre(B)[0]
    larg = B[2] - B[0] - 80
    stamp = E.tampon(tr(d.get("tampon", LIBELLES[lg]["faux"]), lg), 90)
    faux = carte_formule(tr(d["faux"], lg), larg - stamp.width + 20, 190, 80)   # le tampon se pose à sa droite
    expl = formule(tr(d["explication"], lg), larg, 140, 72, couleur=E.ALERTE)
    cart = E.cartouche(tr(d["cartouche"], lg), 44, larg)
    corr = carte_formule(tr(d["correction"], lg), larg, 190, 80, surligne=True)
    hauts = [faux.height, expl.height, cart.height, corr.height]
    libre = (B[3] - B[1] - 40) - sum(hauts)
    ecart = max(8, libre / 5)
    ys, y = [], B[1] + 20 + ecart
    for h in hauts:
        ys.append(y + h / 2)
        y += h + ecart
    x_faux = B[0] + 40 + faux.width / 2
    p.elements += [
        bandeau_element(tr(d.get("titre", LIBELLES[lg]["erreur"]), lg), fond=E.ALERTE),
        Element(perso("lina-genee", 470), (centre(A)[0], A[3] - 235), (-1, 0.2), "glisse", clip=clip(A)),
        Element(bulle(tr(d["bulle"], lg), 54, 330, queue=(0.5, 1.2)), (430, 340), (0, 0.15), "pop", son="pop"),
        Element(faux, (x_faux, ys[0]), (0, 0.2), "glisse"),
        Element(stamp, (min(B[2] - stamp.width / 2 - 10, x_faux + faux.width / 2 + stamp.width / 2 - 30), ys[0]),
                (0, 0.75), "tampon", 0.22, son="tampon"),
        Element(expl, (xb, ys[1]), (1, 0.0), "balayage", 0.6),
        Element(cart, (xb, ys[2]), (1, 0.35), "glisse"),
        Element(corr, (xb, ys[3]), (1, 0.8), "pop", son="tadam"),
    ]
    return p


def page_exercice(d: dict, lg: str) -> Plan:
    """Exercice avec pause et compte à rebours. Répliques : 0 énoncé (suivi de la pause), puis la correction,
    une ligne de calcul par réplique."""
    p = Plan(tr(d["voix"], lg), pauses={0: float(d.get("pause", 3.2))})
    A = (M, T_BAS + G, 1440, H - M)
    B = (1440 + G, T_BAS + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.1)), Case(B, (-1, 0.2), trame=True)]
    enonce = E.cartouche(tr(d["enonce"], lg), 52, 1300)
    p.elements += [
        bandeau_element(tr(d.get("titre", LIBELLES[lg]["exercice"]), lg), fond=E.OR, encre=E.ENCRE,
                        sous_titre=tr(d.get("sous_titre", ""), lg)),
        Element(enonce, (740, 320), (0, 0.1), "glisse"),
        Element(vivant("cubo-montre", 300), (1670, 850), (-1, 0.3), "glisse", clip=clip(B)),
        Element(bulle(LIBELLES[lg]["pause"], 56, 260), (1670, 420), (0, 0.85), "pop", fin=(1, 0.0), son="pop"),
    ]
    pause = float(d.get("pause", 3.2))
    n = max(1, int(pause))
    for i in range(n):                                   # compte à rebours : n, …, 1, une seconde chacun
        p.elements.append(Element(E.sfx(str(n - i), 240, couleur=E.OR, angle=0), (740, 690), (0, 1.0, 0.1 + i), "pop", 0.2,
                                  fin=(0, 1.0, 0.95 + i), son="tic"))
    y0 = max(520, 320 + enonce.height // 2 + 70)      # première ligne de la correction jamais sous l'énoncé
    if d.get("donnees"):            # données chiffrées en formule (les symboles ∩, ∣… n'existent pas dans la police BD)
        f = formule(tr(d["donnees"], lg), 1300, 100, 70)
        yd = max(450, 320 + enonce.height // 2 + 15 + f.height // 2)      # jamais sous l'énoncé
        p.elements.append(Element(f, (740, yd), (0, 0.3), "balayage", 0.6))
        y0 = yd + 130
    lignes = d["lignes"]
    pas = min(170, (A[3] - 70 - y0) // max(1, len(lignes)))
    for _ in range(2):          # carte du résultat sous la dernière ligne et hors de la case : on resserre les lignes
        els, droite = _lignes_calcul(p, lg, lignes, 80, y0, pas, 1300, d.get("taille", 76))
        yr = y0 + (len(lignes) - 1) * pas
        carte = _carte_resultat(lg, d["resultat"], droite, yr, A[2] - 30, (len(p.repliques) - 1, 0.85), 76)
        deborde = carte.pos[1] + carte.sprite.height / 2 - (A[3] - 15)
        if deborde <= 0 or len(lignes) < 2:
            break
        pas -= int(deborde / (len(lignes) - 1)) + 1
    p.elements += els
    p.elements.append(carte)
    return p


def page_retenir(d: dict, lg: str) -> Plan:
    """À retenir, puis clôture : question au public, appel à l'action, logo officiel.
    Répliques : 0 la formule et la méthode, 1 la question au public et l'appel à l'action ; avec `suite` (titre de la
    vidéo suivante), 2 le mot de fin et l'orientation vers la suite."""
    p = Plan(tr(d["voix"], lg))
    A = (M, M, L - M, 620)
    B = (M, 620 + G, 1240, H - M)
    C = (1240 + G, 620 + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0)), Case(B, (1, 0.0), trame=True), Case(C, (1, 0.3), fond=E.PAPIER)]
    # Mot de fin et orientation vers la suite (règle de JG, 12/12/2026) : `suite` = titre de la vidéo suivante,
    # montré sur la 3e réplique à la place de la formule.
    fin_suite = None
    if d.get("suite"):
        if len(p.repliques) < 3:
            raise PageInvalide("retenir : `suite` demande une 3e réplique (mot de fin et vidéo suivante)")
        fin_suite = (2, 0.0)
        p.elements += [
            Element(E.bandeau(LIBELLES[lg]["suite"], 560, 100), (L / 2, 190), (2, 0.05), "balayage", 0.4),
            Element(E.cartouche(tr(d["suite"], lg), 60, 1500), (L / 2, 400), (2, 0.2), "glisse"),
        ]
    p.elements += [
        Element(E.bandeau(tr(d.get("titre", LIBELLES[lg]["retenir"]), lg), 560, 100), (M + 7 + 280, M + 7 + 50), (-1, 0.1), "balayage", 0.4,
                fin=fin_suite),
        Element(carte_formule(tr(d["formule"], lg), 1560, 270, 104, surligne=True), (L / 2, 315), (0, 0.0), "balayage", 0.9,
                fin=fin_suite),
        Element(E.cartouche(tr(d["phrase"], lg), 54, 1400), (L / 2, 525), (0, 0.6), "glisse", fin=fin_suite),
        Element(vivant("lina-salue", 390), (330, H - M - 200), (1, 0.1), "glisse", clip=clip(B)),
        Element(vivant("cubo-victoire", 260), (950, H - M - 140), (1, 0.15), "glisse", clip=clip(B)),
        Element(bulle(tr(d["bulle"], lg), 44, 330, queue=(0.1, 1.1)), (650, 760), (1, 0.4), "pop", son="pop"),
        Element(logo(lg, 340), centre(C), (1, 0.35), "fondu", 0.5),
    ]
    return p


TYPES = {"question": page_question, "definition": page_definition, "univers": page_univers, "calcul": page_calcul,
         "erreur": page_erreur, "exercice": page_exercice, "retenir": page_retenir}

from .pages_donnees import TYPES_DONNEES  # noqa: E402  (types de la statistique descriptive)

TYPES.update(TYPES_DONNEES)

from .pages_graphiques import TYPES_GRAPHIQUES  # noqa: E402  (graphiques : axe tronqué, double échelle, surface)

TYPES.update(TYPES_GRAPHIQUES)
from .vectoriel import TYPES_VECTO  # noqa: E402
TYPES.update(TYPES_VECTO)
from .pages_demo import TYPES_DEMO  # noqa: E402  (démonstration au tableau, écrite à la craie)
TYPES.update(TYPES_DEMO)


def construire(page: dict, langue: str) -> Plan:
    t = page.get("type")
    if t not in TYPES:
        raise PageInvalide(f"type de page inconnu « {t} » ({', '.join(TYPES)})")
    if page.get("ecriture") == "main" and page.get("lignes"):   # toute la page écrite à la main (une ligne peut dire non)
        page = {**page, "lignes": [{"ecriture": "main", **l} for l in page["lignes"]]}
    try:
        p = TYPES[t](page, langue)
    except KeyError as exc:
        raise PageInvalide(f"page « {t} » : champ obligatoire manquant {exc}") from exc
    if page.get("pause_debut"):               # silence avant la première réplique (jingle d'ouverture)
        p.avant = float(page["pause_debut"])
    for k, s in (page.get("pauses") or {}).items():   # {réplique: secondes} : pause de réflexion sur toute page
        if not 0 <= int(k) < len(p.repliques):
            raise PageInvalide(f"pauses : réplique {k} inexistante")
        p.pauses[int(k)] = p.pauses.get(int(k), 0.0) + float(s)
    if page.get("pause_fin"):                 # silence après la dernière réplique (jingle de fin)
        k = len(p.repliques) - 1
        p.pauses[k] = p.pauses.get(k, 0.0) + float(page["pause_fin"])
    for b in page.get("bruitages", []):       # sur toute page : ex. le jingle ACTU-BASICS à l'ouverture et à la fin
        if not any((DEPOT / "assets/sons/manga" / f"{b['nom']}.{x}").exists() for x in ("wav", "mp3", "ogg")):
            raise PageInvalide(f"bruitage introuvable : assets/sons/manga/{b['nom']}")
        p.sons.append((ref(b.get("a"), (-1, 0.0)), b["nom"], float(b.get("volume", 1.0))))
    return p
