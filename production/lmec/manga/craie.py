"""La leçon écrite à la craie sur le tableau (amélioration 1 proposée à JG le 13/12/2026, après DEC-066).

Le tableau est dessiné par le moteur (cadre de bois, ardoise verte, traces d'effaçage, auget avec craie et brosse) ;
les textes et les formules s'y écrivent à la craie, ligne après ligne, de gauche à droite, avec le grain irrégulier
de la craie, sans aucun bruitage (DEC-123, JG, 25/12/2026 : juste écrire). Mêmes contenus qu'une page `definition` (hypothèses, formule, lecture) : seule la
mise en scène change (`style: tableau`)."""
from __future__ import annotations

import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from . import encre as E
from ..formules import image_formule

ARDOISE = (38, 72, 58)
BOIS = (150, 98, 52)
BOIS_SOMBRE = (112, 70, 36)
CRAIE = (246, 244, 236)
CRAIE_JAUNE = (248, 222, 120)


def tableau_noir(w: int, h: int, graine: int = 3) -> Image.Image:
    """Ardoise verte encadrée de bois, avec un voile d'anciennes traces de craie mal effacées."""
    rnd = random.Random(graine)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cadre, auget = 26, 30
    d.rounded_rectangle([0, 0, w - 1, h - 1 - auget // 2], radius=10, fill=E.ENCRE)
    d.rounded_rectangle([5, 5, w - 6, h - 6 - auget // 2], radius=8, fill=BOIS)
    d.rectangle([5, h - 6 - auget // 2 - 10, w - 6, h - 6 - auget // 2], fill=BOIS_SOMBRE)
    ix0, iy0, ix1, iy1 = cadre, cadre, w - cadre, h - cadre - auget
    ardoise = Image.new("RGB", (ix1 - ix0, iy1 - iy0), ARDOISE)
    voile = Image.new("L", ardoise.size, 0)
    dv = ImageDraw.Draw(voile)
    for _ in range(14):                                  # coups de brosse : arcs larges et pâles
        x, y = rnd.randrange(ardoise.width), rnd.randrange(ardoise.height)
        rx, ry = rnd.randint(120, 380), rnd.randint(30, 90)
        dv.ellipse([x - rx, y - ry, x + rx, y + ry], fill=rnd.randint(10, 22))
    voile = voile.filter(ImageFilter.GaussianBlur(28))
    ardoise = Image.composite(Image.new("RGB", ardoise.size, (120, 150, 136)), ardoise, voile)
    bruit = np.asarray(ardoise).astype(np.int16) + np.random.default_rng(graine).integers(-6, 7, (ardoise.height, ardoise.width, 1))
    ardoise = Image.fromarray(np.clip(bruit, 0, 255).astype(np.uint8), "RGB")
    im.paste(ardoise, (ix0, iy0))
    d.rectangle([ix0 - 3, iy0 - 3, ix1 + 2, iy1 + 2], outline=E.ENCRE, width=4)
    # auget, morceau de craie et brosse
    ay = h - auget - 4
    d.rounded_rectangle([12, ay, w - 13, h - 1], radius=6, fill=E.ENCRE)
    d.rounded_rectangle([16, ay + 4, w - 17, h - 5], radius=4, fill=BOIS)
    d.rounded_rectangle([w * 0.18, ay - 10, w * 0.18 + 70, ay + 4], radius=5, fill=CRAIE, outline=E.ENCRE, width=3)
    d.rounded_rectangle([w * 0.72, ay - 26, w * 0.72 + 150, ay + 4], radius=6, fill=(70, 60, 54), outline=E.ENCRE, width=3)
    d.rectangle([w * 0.72 + 6, ay - 8, w * 0.72 + 144, ay - 2], fill=(220, 216, 206))
    return im


def grain(im: Image.Image, graine: int = 1) -> Image.Image:
    """Grain de craie : opacité irrégulière, petits manques, bords légèrement poudreux."""
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    rng = np.random.default_rng(graine)
    al = a[..., 3] / 255
    texture = rng.uniform(0.55, 1.0, al.shape) * (rng.random(al.shape) > 0.06)
    al = al * texture
    sortie = a.copy()
    sortie[..., 3] = np.clip(al * 255, 0, 255)
    out = Image.fromarray(sortie.astype(np.uint8), "RGBA")
    poudre = out.filter(ImageFilter.GaussianBlur(1.2))
    poudre.putalpha(poudre.getchannel("A").point(lambda v: int(v * 0.35)))
    poudre.alpha_composite(out)
    return poudre


def lignes_texte(texte: str, taille: int, largeur: int, couleur=CRAIE) -> list[Image.Image]:
    """Un texte à la craie, coupé en lignes qui tiennent dans `largeur` (une image par ligne, pour les écrire
    l'une après l'autre)."""
    police = E.police("bulle", taille)
    lignes: list[str] = []
    for para in texte.split("\n"):
        mots, cour = [m for m in para.split(" ") if m], ""     # espace insécable : jamais de coupure
        for m in mots:
            essai = (cour + " " + m).strip()
            if police.getlength(essai) <= largeur or not cour:
                cour = essai
            else:
                lignes.append(cour)
                cour = m
        if cour:
            lignes.append(cour)
    images = []
    for k, ligne in enumerate(lignes):
        w = int(police.getlength(ligne)) + 16
        im = Image.new("RGBA", (w, int(taille * 1.35)), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((8, int(taille * 0.12)), ligne, font=police, fill=couleur + (255,))
        images.append(grain(im, graine=k + 7))
    return images


def formule_craie(tex: str, largeur: int, hauteur: int, taille: int = 110, couleur=CRAIE_JAUNE) -> Image.Image:
    return grain(image_formule(tex, couleur, largeur, hauteur, taille_max=taille, taille_min=30), graine=99)


def duree_ecriture(im: Image.Image) -> float:
    """Temps pour écrire une ligne à la main : environ 900 pixels par seconde, entre 0,5 et 2,2 s."""
    return max(0.5, min(2.2, im.width / 900))
