#!/usr/bin/env python3
"""Prototype « manga scientifique » (FR, environ 75 s) : la probabilité conditionnelle sur un dé.

Notion déjà enseignée (parcours actuariel, A2.01). Déroulé du format étudiant en miniature :
question, définition formelle, intuition, calcul pas à pas, erreur fréquente, exercice avec pause et
correction, à retenir, question au public.

    python production/manga/prototype_proba_conditionnelle.py --voix test        # local, voix de test
    python production/manga/prototype_proba_conditionnelle.py --voix chatterbox  # GitHub Actions
    python production/manga/prototype_proba_conditionnelle.py --voix test --apercu 12.5   # une image
"""
from __future__ import annotations

import argparse
import math
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
PRODUCTION = ICI.parent
sys.path[:0] = [str(ICI), str(PRODUCTION)]

import yaml  # noqa: E402
from PIL import Image  # noqa: E402

import encre as E  # noqa: E402
from scene import Case, Element, Plan, Rendu, piste_audio, srt, lire_wav_48k, L, H  # noqa: E402
from lmec.formules import image_formule  # noqa: E402

M, G = 40, 24        # marge de page, gouttière entre cases


def formule(tex: str, largeur: int, hauteur: int, taille: int = 92, couleur=E.ENCRE) -> Image.Image:
    return image_formule(tex, couleur, largeur, hauteur, taille_max=taille, taille_min=30)


def carte_formule(tex: str, largeur: int, hauteur: int, taille: int = 96, fond=(255, 255, 255), surligne=False) -> Image.Image:
    """Formule posée sur une carte (bord d'encre, ombre), surlignée en jaune si `surligne`."""
    f = formule(tex, largeur - 80, hauteur - 50, taille)
    w, h = f.width + 80, f.height + 50
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    from PIL import ImageDraw
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=18, fill=E.ENCRE)
    d.rounded_rectangle([6, 6, w - 7, h - 7], radius=14, fill=(E.OR if surligne else fond))
    im.alpha_composite(f, ((w - f.width) // 2, (h - f.height) // 2))
    return E.ombre_douce(im, 8, 6, 60)


def personnage(fabrique, timeline: list[tuple[float, str]], plan: Plan, base_t: tuple[int, float], **kw):
    """Sprite animé : expression selon la ligne du temps (en secondes depuis l'apparition), clignement."""
    def sprite(u: float) -> Image.Image:
        expr = timeline[0][1]
        for t, e in timeline:
            if u >= t:
                expr = e
        cligne = (u % 3.7) > 3.55
        return fabrique(expr, cligne=cligne, **kw)
    return sprite


def respire(cx: float, cy: float, amp: float = 4, periode: float = 2.4):
    return lambda u: (cx, cy + amp * math.sin(2 * math.pi * u / periode))


def lignes_vitesse_anim(w, h, centre, **kw):
    cache = {}
    def sprite(u):
        g = int(u * 12) % 6           # 12 changements par seconde, 6 variantes
        if g not in cache:
            cache[g] = E.lignes_vitesse(w, h, centre, graine=g, **kw)
        return cache[g]
    return sprite


def plans() -> list[Plan]:
    P = []

    # ------------------------------------------------------------ 1. La question
    p = Plan(["On lance un dé équilibré.",
              "Cubo regarde, et dit seulement : il est pair.",
              "Quelle est la probabilité d'avoir un six ?"])
    A = (M, M, 1100, 700)
    B = (1100 + G, M, L - M, 700)
    C = (M, 700 + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0)), Case(B, (0, 0.85), trame=True), Case(C, (2, 0.0), fond=(255, 255, 255))]
    aw, ah = A[2] - A[0] - 14, A[3] - A[1] - 14
    p.elements += [
        Element(lignes_vitesse_anim(aw, ah, (aw * 0.68, ah * 0.48), vide=0.18), ((A[0] + A[2]) / 2, (A[1] + A[3]) / 2),
                (0, 0.0), "fondu", clip=(A[0] + 7, A[1] + 7, A[2] - 7, A[3] - 7)),
        Element(personnage(E.lina, [(0, "decidee")], p, (0, 0), hauteur=520), respire(300, 470), (-1, 0.0), "glisse",
                clip=(A[0] + 7, A[1] + 7, A[2] - 7, A[3] - 7)),
    ]
    # le dé vole en tournant, puis retombe
    def de_vol(u):
        k = min(1.0, u / 1.3)
        ang = (1 - k) * 720
        return E.de(6 if k >= 1 else 1 + int(u * 9) % 6, 120).rotate(ang, expand=True, resample=Image.BICUBIC)
    def pos_vol(u):
        k = min(1.0, u / 1.3)
        return (430 + k * 330, 330 - math.sin(k * math.pi) * 190 + k * 80)
    p.elements += [
        Element(de_vol, pos_vol, (0, 0.05), "aucun", clip=(A[0] + 7, A[1] + 7, A[2] - 7, A[3] - 7)),
        Element(E.sfx("TOC !", 120, angle=-10), (870, 210), (0, 0.75), "tampon", 0.22, son="tampon"),
        # case B : Cubo cache le dé
        Element(personnage(E.cubo, [(0, "malin")], p, (1, 0), hauteur=420, bras="leve"), respire(1500, 440, 3),
                (0, 0.9), "glisse", clip=(B[0] + 7, B[1] + 7, B[2] - 7, B[3] - 7)),
    ]
    b, _ = E.bulle("Il est pair\u00a0!", 52, queue=(0.75, 1.15))
    p.elements += [Element(b, (1530, 150), (1, 0.55), "pop", son="pop")]
    q = E.cartouche("On sait que le résultat est PAIR.\nQuelle est la probabilité d'obtenir 6 ?", 50, 1300)
    p.elements += [Element(q, (840, (C[1] + C[3]) / 2), (2, 0.0), "glisse"),
                   Element(E.lina("surprise", 290), (1720, C[3] - 150), (2, 0.2), "pop", clip=(C[0] + 7, C[1] + 7, C[2] - 7, C[3] - 7)),
                   Element(E.sfx("?!", 120, couleur=E.ALERTE, angle=12), (1580, 820), (2, 0.35), "tampon", 0.2, tremble=2)]
    P.append(p)

    # ------------------------------------------------------------ 2. Définition formelle
    p = Plan(["Définition. Soit B un événement de probabilité non nulle.",
              "P de A sachant B égale P de A inter B, divisé par P de B."])
    T = (M, M, L - M, 170)
    A = (M, 170 + G, 1320, H - M)
    B = (1320 + G, 170 + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.1)), Case(B, (-1, 0.25), trame=True)]
    p.elements += [
        Element(E.bandeau("DÉFINITION", T[2] - T[0], T[3] - T[1], sous_titre="probabilité conditionnelle · conditional probability"),
                ((T[0] + T[2]) / 2, (T[1] + T[3]) / 2), (-1, 0.0), "balayage", 0.4),
        Element(formule(r"\mathrm{Soit}\ B\ \mathrm{tel\ que}\ P(B)>0.", 1100, 110, 64), (680, 330), (0, 0.15), "balayage", 0.6),
        Element(carte_formule(r"P(A\mid B)=\dfrac{P(A\cap B)}{P(B)}", 1150, 360, 120, surligne=True), (680, 600), (1, 0.05), "balayage", 0.9),
        Element(E.cartouche("« probabilité de A sachant B »", 40, 1000), (680, 900), (1, 0.35), "glisse"),
        Element(personnage(E.cubo, [(0, "explique")], p, (0, 0), hauteur=330, bras="montre_gauche"), respire(1615, 800, 3),
                (-1, 0.3), "glisse", clip=(B[0] + 7, B[1] + 7, B[2] - 7, B[3] - 7)),
    ]
    b, _ = E.bulle("Retiens-la bien\u00a0!", 44, 300, queue=(0.6, 1.15))
    p.elements += [Element(b, (1620, 400), (1, 0.6), "pop", son="pop")]
    P.append(p)

    # ------------------------------------------------------------ 3. Intuition : l'univers rétrécit
    p = Plan(["L'idée : B est arrivé, donc on oublie les autres résultats.",
              "L'univers rétrécit à deux, quatre et six."])
    A = (M, M, L - M, 660)
    B = (M, 660 + G, 900, H - M)
    C = (900 + G, 660 + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0)), Case(B, (1, 0.3), trame=True), Case(C, (1, 0.55))]
    clipA = (A[0] + 7, A[1] + 7, A[2] - 7, A[3] - 7)
    aw, ah = A[2] - A[0] - 14, A[3] - A[1] - 14
    p.elements += [Element(lignes_vitesse_anim(aw, ah, (aw / 2, ah * 0.55), vide=0.36), ((A[0] + A[2]) / 2, (A[1] + A[3]) / 2),
                           (1, 0.0), "fondu", clip=clipA)]
    # cadre Ω puis cadre B
    from PIL import ImageDraw
    def cadre(w, h, couleur, etiquette_tex):
        im = Image.new("RGBA", (w, h + 90), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([3, 90, w - 4, h + 86], radius=40, outline=couleur, width=9)
        lab = formule(etiquette_tex, w - 40, 80, 60, couleur=couleur)
        im.alpha_composite(lab, (30, 0))
        return im
    omega = cadre(1500, 250, E.ENCRE, r"\Omega=\{1,2,3,4,5,6\}")
    cadreB = cadre(760, 250, E.BLEU, r"B=\{2,4,6\}")
    y_des = 400
    xs = [L / 2 + (i - 2.5) * 235 for i in range(6)]
    xs_pairs = [L / 2 + (j - 1) * 235 for j in range(3)]
    p.elements += [Element(omega, (L / 2, y_des - 45), (-1, 0.0), "fondu", fin=(0, 0.7), clip=clipA)]
    for i in range(6):
        face = i + 1
        pair = face % 2 == 0
        if pair:
            j = face // 2 - 1
            def pos(u, x0=xs[i], x1=xs_pairs[j], p=p):
                t1 = p.instant((1, 0.0)) - p.instant((-1, 0.0))
                k = E_ease((u - t1) / 0.6)
                return (x0 + (x1 - x0) * k, y_des)
            sprite = (lambda u, f=face, p=p: E.de(f, 170) if u < p.instant((1, 0.55)) or f != 6 else _de_or(f))
        else:
            def pos(u, x0=xs[i], p=p):
                t1 = p.instant((0, 0.55))
                k = E_ease((u - t1) / 0.7)
                return (x0, y_des + k * 260)
            sprite = (lambda u, f=face, p=p: E.de(f, 170, grise=u >= p.instant((0, 0.5))))
        p.elements.append(Element(sprite, pos, (-1, 0.05 * i), "pop", clip=clipA, fin=None if pair else (1, 0.0)))
    p.elements += [Element(cadreB, (L / 2, y_des - 45), (1, 0.15), "pop", 0.35, clip=clipA, son="pop"),
                   Element(E.sfx("ZOOM !", 120, couleur=E.BLEU, angle=-6), (1560, 130), (1, 0.1), "tampon", 0.22, clip=clipA),
                   Element(E.lina("surprise", 330), ((B[0] + B[2]) / 2 - 140, B[3] - 175), (1, 0.3), "glisse",
                           clip=(B[0] + 7, B[1] + 7, B[2] - 7, B[3] - 7))]
    b, _ = E.bulle("On ne garde que B\u00a0!", 44, 300, queue=(0.0, 0.9))
    p.elements += [Element(b, (700, 840), (1, 0.4), "pop", son="pop"),
                   Element(E.cartouche("Sachant B = on se place DANS B.\nUn seul 6 parmi 3 résultats.", 44, 820),
                           ((C[0] + C[2]) / 2, (C[1] + C[3]) / 2), (1, 0.6), "glisse")]
    P.append(p)

    # ------------------------------------------------------------ 4. Calcul pas à pas
    p = Plan(["A, c'est avoir six. B, c'est deux, quatre ou six : P de B égale trois sixièmes, soit un demi.",
              "A inter B, c'est un six pair : P de A inter B égale un sixième.",
              "Donc un sixième divisé par un demi : un sixième fois deux, deux sixièmes, soit un tiers.",
              "Un seul six parmi trois résultats pairs : un sur trois, ça colle !"])
    A = (M, M, 1430, H - M)
    B = (1430 + G, M, L - M, 600)
    C = (1430 + G, 600 + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0)), Case(B, (-1, 0.2), trame=True), Case(C, (3, 0.0), trame=True, trame_opacite=40)]
    x0 = 90
    def ligne(tex, y, ref, taille=76, larg=1260):
        f = formule(tex, larg, 178, taille)
        return Element(f, (x0 + f.width / 2, y), ref, "balayage", 0.7)
    p.elements += [
        Element(E.cartouche("A = « obtenir 6 »  ·  B = « résultat pair »", 40, 1200), (735, 120), (0, 0.0), "glisse"),
        ligne(r"B=\{2,4,6\}\quad\Rightarrow\quad P(B)=\dfrac{3}{6}=\dfrac{1}{2}", 285, (0, 0.3)),
        ligne(r"A\cap B=\{6\}\quad\Rightarrow\quad P(A\cap B)=\dfrac{1}{6}", 470, (1, 0.0)),
        ligne(r"P(A\mid B)=\dfrac{P(A\cap B)}{P(B)}=\dfrac{1/6}{1/2}", 660, (2, 0.0)),
        ligne(r"=\dfrac{1}{6}\times 2=\dfrac{2}{6}", 850, (2, 0.45), larg=700),
        Element(carte_formule(r"=\dfrac{1}{3}", 360, 200, 80, surligne=True), (1150, 850), (2, 0.85), "tampon", 0.25, son="tadam"),
        Element(E.sfx("TADAM !", 90, angle=-8), (1180, 690), (2, 0.9), "pop", 0.25, fin=(3, 0.6)),
        Element(personnage(E.cubo, [(0, "explique")], p, (0, 0), hauteur=300, bras="montre_gauche"), respire(1670, 360, 3),
                (-1, 0.3), "glisse", clip=(B[0] + 7, B[1] + 7, B[2] - 7, B[3] - 7)),
        Element(E.lina("joie", 330), ((C[0] + C[2]) / 2, C[3] - 165), (3, 0.0), "glisse", clip=(C[0] + 7, C[1] + 7, C[2] - 7, C[3] - 7)),
    ]
    b, _ = E.bulle("1 sur 3\u00a0!", 46, 260, queue=(0.5, 1.2))
    p.elements += [Element(b, (1680, 700), (3, 0.5), "pop", son="pop")]
    P.append(p)

    # ------------------------------------------------------------ 5. Erreur fréquente
    p = Plan(["Erreur fréquente : répondre un sixième.",
              "Un sixième, c'est P de A inter B : on a oublié que le résultat est pair."])
    T = (M, M, L - M, 170)
    A = (M, 170 + G, 820, H - M)
    B = (820 + G, 170 + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.1), trame=True, trame_opacite=90), Case(B, (-1, 0.2))]
    p.elements += [
        Element(E.bandeau("ERREUR FRÉQUENTE", T[2] - T[0], T[3] - T[1], fond=E.ALERTE), ((T[0] + T[2]) / 2, (T[1] + T[3]) / 2),
                (-1, 0.0), "balayage", 0.4),
        Element(E.lina("sueur", 470), ((A[0] + A[2]) / 2, A[3] - 235), (-1, 0.2), "glisse", clip=(A[0] + 7, A[1] + 7, A[2] - 7, A[3] - 7)),
    ]
    b, _ = E.bulle("Euh… c'est 1/6\u00a0?", 46, 320, queue=(0.5, 1.2))
    p.elements += [Element(b, (430, 330), (0, 0.15), "pop", son="pop"),
                   Element(carte_formule(r"P(A\mid B)=\dfrac{1}{6}\ ?", 900, 200, 80), (1350, 340), (0, 0.2), "glisse"),
                   Element(E.tampon("FAUX !", 100), (1700, 235), (0, 0.75), "tampon", 0.22, son="tampon"),
                   Element(formule(r"\dfrac{1}{6}=P(A\cap B)", 900, 170, 76, couleur=E.ALERTE), (1350, 560), (1, 0.0), "balayage", 0.6),
                   Element(E.cartouche("Information oubliée : le résultat est pair.", 38, 860), (1350, 700), (1, 0.45), "glisse"),
                   Element(carte_formule(r"P(A\mid B)=\dfrac{1}{3}", 900, 200, 80, surligne=True), (1350, 880), (1, 0.8), "pop", son="tadam")]
    P.append(p)

    # ------------------------------------------------------------ 6. Exercice, pause, correction
    p = Plan(["À toi : sachant que le résultat est au moins cinq, quelle est la probabilité d'un six ? Mets sur pause.",
              "Correction. B, c'est cinq ou six : P de B égale deux sixièmes, soit un tiers. P de A inter B égale un sixième.",
              "Un sixième divisé par un tiers : un sixième fois trois, trois sixièmes, soit un demi."],
             pauses={0: 3.2})
    T = (M, M, L - M, 170)
    A = (M, 170 + G, 1430, H - M)
    B = (1430 + G, 170 + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.1)), Case(B, (-1, 0.2), trame=True)]
    p.elements += [
        Element(E.bandeau("À TOI !", T[2] - T[0], T[3] - T[1], fond=E.OR, encre=E.ENCRE, sous_titre="exercice d'application directe"),
                ((T[0] + T[2]) / 2, (T[1] + T[3]) / 2), (-1, 0.0), "balayage", 0.4),
        Element(E.cartouche("Même dé. Sachant que le résultat est AU MOINS 5,\nquelle est la probabilité d'obtenir 6 ?", 42, 1250),
                (735, 320), (0, 0.1), "glisse"),
        Element(personnage(E.cubo, [(0, "malin")], p, (0, 0), hauteur=300, bras="leve"), respire(1665, 820, 3),
                (-1, 0.3), "glisse", clip=(B[0] + 7, B[1] + 7, B[2] - 7, B[3] - 7)),
    ]
    b, _ = E.bulle("Pause\u00a0!", 50, 260, queue=(0.5, 1.2))
    p.elements.append(Element(b, (1665, 420), (0, 0.85), "pop", fin=(1, 0.0), son="pop"))
    # compte à rebours pendant la pause
    for i, n in enumerate((3, 2, 1)):
        p.elements.append(Element(E.sfx(str(n), 220, couleur=E.OR, angle=0), (735, 690), (0, 1.0 + 0.0), "pop", 0.2,
                                  fin=(0, 1.0), son="tic"))
    # (les chiffres sont décalés d'une seconde chacun : voir plus bas)
    rebours = p.elements[-3:]
    for i, e in enumerate(rebours):
        e.t = (-1, 0.0)
    p.elements += [
        Element(formule(r"B=\{5,6\}\quad\Rightarrow\quad P(B)=\dfrac{2}{6}=\dfrac{1}{3}", 1260, 160, 66), (680, 545), (1, 0.15), "balayage", 0.7),
        Element(formule(r"A\cap B=\{6\}\quad\Rightarrow\quad P(A\cap B)=\dfrac{1}{6}", 1260, 160, 66), (680, 710), (1, 0.6), "balayage", 0.7),
        Element(formule(r"P(A\mid B)=\dfrac{1/6}{1/3}=\dfrac{1}{6}\times 3=\dfrac{3}{6}", 1000, 170, 66), (590, 885), (2, 0.0), "balayage", 0.9),
        Element(carte_formule(r"=\dfrac{1}{2}", 300, 180, 70, surligne=True), (1220, 880), (2, 0.85), "tampon", 0.25, son="tadam"),
    ]
    P.append(p)
    p._rebours = rebours                                    # calés après caler() (voir caler_rebours)

    # ------------------------------------------------------------ 7. À retenir + question au public
    p = Plan(["À retenir : P de A sachant B égale P de A inter B, divisé par P de B. On se place dans B, puis on recompte.",
              "Et toi, où vois-tu une probabilité conditionnelle dans ta vie ? Dis-le en commentaire, et abonne-toi !"])
    A = (M, M, L - M, 620)
    B = (M, 620 + G, 1240, H - M)
    C = (1240 + G, 620 + G, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0)), Case(B, (1, 0.0), trame=True), Case(C, (1, 0.3), fond=E.PAPIER)]
    p.elements += [
        Element(E.bandeau("À RETENIR", 520, 100), (M + 7 + 260, M + 7 + 50), (-1, 0.1), "balayage", 0.4),
        Element(carte_formule(r"P(A\mid B)=\dfrac{P(A\cap B)}{P(B)}\qquad (P(B)>0)", 1500, 260, 100, surligne=True), (L / 2, 320), (0, 0.0), "balayage", 0.9),
        Element(E.cartouche("On se place dans B, puis on recompte.", 46, 1300), (L / 2, 520), (0, 0.6), "glisse"),
        Element(E.lina("joie", 340), (330, H - M - 175), (1, 0.1), "glisse", clip=(B[0] + 7, B[1] + 7, B[2] - 7, B[3] - 7)),
        Element(E.cubo("joie", 300, bras="leve"), (900, H - M - 160), (1, 0.15), "glisse", clip=(B[0] + 7, B[1] + 7, B[2] - 7, B[3] - 7)),
    ]
    b, _ = E.bulle("Ton exemple en commentaire\u00a0!", 40, 300, queue=(0.1, 1.1))
    p.elements += [Element(b, (640, 760), (1, 0.4), "pop", son="pop")]
    logo = Image.open(PRODUCTION.parent / "assets/brand/actu-basics/logo-dark.png").convert("RGBA")   # fond clair : variante sombre (charte)
    logo = logo.resize((330, 330), Image.LANCZOS)                                                    # redimensionnement proportionnel seul
    p.elements += [Element(logo, ((C[0] + C[2]) / 2, (C[1] + C[3]) / 2), (1, 0.35), "fondu", 0.5)]
    P.append(p)
    return P


def _de_or(face: int) -> Image.Image:
    im = E.de(face, 170)
    halo = Image.new("RGBA", (im.width + 40, im.height + 40), (0, 0, 0, 0))
    from PIL import ImageDraw
    ImageDraw.Draw(halo).rounded_rectangle([0, 0, halo.width - 1, halo.height - 1], radius=50, fill=E.OR + (255,))
    halo.alpha_composite(im, (20, 20))
    return halo


def E_ease(x: float) -> float:
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def caler_rebours(p: Plan) -> None:
    """Le compte à rebours occupe la pause qui suit la réplique 0 : 4, 3, 2, 1, une seconde chacun."""
    debut = p.debuts[0] + p.durees[0] + 0.1
    for i, e in enumerate(getattr(p, "_rebours", [])):
        e.t = (-1, debut + i)
        e.fin = (-1, debut + i + 0.85)


# ---------------------------------------------------------------- voix
def synthese(textes: list[str], dossier: Path, voix: str) -> list[Path]:
    from lmec import tts
    config = yaml.safe_load((PRODUCTION / "tts.yaml").read_text(encoding="utf-8"))
    f = tts.creer_fournisseur(voix, config, "fr")
    f.verifier()
    cache = tts.Cache(PRODUCTION.parent / ".cache-tts")
    sorties = []
    for i, t in enumerate(textes):
        dest = dossier / f"replique-{i + 1:02d}.wav"
        cache.obtenir(f, t, dest)
        sorties.append(dest)
        print(f"  voix {i + 1}/{len(textes)} : {tts.duree_wav(dest):.1f} s", flush=True)
    return sorties


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--voix", default="test", help="chatterbox | test")
    ap.add_argument("--sortie", default=str(PRODUCTION.parent / "sortie" / "manga-proba-conditionnelle" / "fr"))
    ap.add_argument("--apercu", type=float, nargs="*", help="instants (s) à exporter en PNG, sans vidéo")
    a = ap.parse_args()
    sortie = Path(a.sortie)
    (sortie / "voix").mkdir(parents=True, exist_ok=True)
    P = plans()
    textes = [r for p in P for r in p.repliques]
    fichiers = synthese(textes, sortie / "voix", a.voix)
    audios = [lire_wav_48k(f) for f in fichiers]
    i = 0
    voix_par_plan = []
    for p in P:
        n = len(p.repliques)
        p.caler([len(x) / 48000 for x in audios[i:i + n]])
        voix_par_plan.append(audios[i:i + n])
        i += n
        caler_rebours(p)
    rendu = Rendu(P)
    total = sum(p.duree for p in P)
    print(f"Durée : {total:.1f} s")
    if a.apercu is not None:
        for t in a.apercu:
            acc = 0.0
            for p in P:
                if t < acc + p.duree:
                    im = rendu.camera(rendu.image(p, t - acc), p, t - acc)
                    im.convert("RGB").save(sortie / f"apercu-{t:05.1f}.png")
                    break
                acc += p.duree
        return 0
    nom = "actu-basics-manga-proba-conditionnelle-fr-v01"
    piste_audio(P, voix_par_plan, sortie / f"{nom}-voix.wav")
    srt(P, sortie / f"{nom}.srt")
    (sortie / f"{nom}-script.txt").write_text("\n\n".join(textes) + "\n", encoding="utf-8")
    rendu.video(sortie / f"{nom}.mp4", sortie / f"{nom}-voix.wav")
    # planche de contrôle : une image toutes les 4 secondes
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(sortie / f"{nom}.mp4"), "-vf",
                    "fps=1/4,scale=480:-1,tile=4x6:padding=6:color=white", "-frames:v", "1", "-q:v", "3",
                    str(sortie / "planche-controle-v01.jpg")], check=True)
    print(f"Vidéo : {sortie / (nom + '.mp4')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
