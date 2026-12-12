"""Style « manga scientifique » ACTU-BASICS : primitives de dessin (prototype, décembre 2026).

Tout est dessiné par le code (Pillow), sans image importée ni génération par IA : personnages, cases,
bulles, trames et onomatopées sont des formes simples, originales, reproductibles à l'identique.
Les formules passent par le rendu mathtext du moteur (lmec/formules.py), sans installation de LaTeX.

Charte : docs/technique/style-manga.md.
"""
from __future__ import annotations

import math
import random
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RACINE = Path(__file__).resolve().parents[3]
POLICES = RACINE / "production" / "polices"

# --- Palette : encre bleu nuit sur papier, deux couleurs d'accent de la marque, une couleur d'alerte ---
PAPIER = (245, 243, 238)        # fond de page (blanc cassé de la charte)
CASE = (255, 253, 248)          # intérieur d'une case
ENCRE = (11, 21, 38)            # bleu nuit de la charte, utilisé comme encre
OR = (242, 177, 52)             # jaune « chiffre » : résultats, surlignage
BLEU = (62, 124, 177)           # bleu des barres : vêtements, données
ALERTE = (230, 96, 0)           # orange (dérivé de #FF8500, assombri pour le contraste) : erreurs
GRIS = (150, 158, 170)
PEAU = (252, 228, 208)
CHEVEUX = (27, 35, 51)
JOUE = (236, 140, 140)
# Lina : peau brun foncé, cheveux crépus (choix de JG du 11/12/2026 : un personnage noir, pour le public africain)
PEAU_LINA = (120, 78, 52)
CHEVEUX_LINA = (24, 18, 16)
BOUCLE_LINA = (70, 52, 44)
JOUE_LINA = (168, 86, 66)

SS = 2                          # suréchantillonnage des sprites (traits lissés)


def police(nom: str, taille: int) -> ImageFont.FreeTypeFont:
    fichiers = {"bulle": "ComicNeue-Bold.ttf", "sfx": "Bangers-Regular.ttf", "titre": "Bangers-Regular.ttf"}
    chemin = POLICES / fichiers.get(nom, nom)
    if chemin.exists():
        return ImageFont.truetype(str(chemin), taille)
    return ImageFont.truetype("DejaVuSans-Bold.ttf", taille)


def reduire(im: Image.Image, facteur: int = SS) -> Image.Image:
    return im.resize((max(1, im.width // facteur), max(1, im.height // facteur)), Image.LANCZOS)


# ---------------------------------------------------------------- texte
def couper(texte: str, fonte, largeur: int) -> list[str]:
    lignes, courante = [], ""
    mots = []
    for m in [m for m in texte.split(" ") if m]:
        # typographie française : « ! ? : ; » et « » » ne commencent jamais une ligne
        if mots and (m in ("!", "?", ":", ";", "»", "!»", "?»") or m.startswith("»")):
            mots[-1] = f"{mots[-1]} {m}"
        else:
            mots.append(m)
    for mot in mots:
        essai = f"{courante} {mot}".strip()
        if fonte.getlength(essai) <= largeur or not courante:
            courante = essai
        else:
            lignes.append(courante)
            courante = mot
    if courante:
        lignes.append(courante)
    return lignes


def bloc_texte(texte: str, fonte, largeur: int, couleur=ENCRE, interligne: float = 1.18,
               centre: bool = True) -> Image.Image:
    lignes = []
    for paragraphe in texte.split("\n"):
        lignes += couper(paragraphe, fonte, largeur)
    h_ligne = int(fonte.size * interligne)
    w = max(int(fonte.getlength(l)) for l in lignes) + 8
    im = Image.new("RGBA", (w, h_ligne * len(lignes) + 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lignes):
        x = (w - fonte.getlength(l)) / 2 if centre else 0
        d.text((x, i * h_ligne), l, font=fonte, fill=couleur)
    return im


# ---------------------------------------------------------------- bulles et cartouches
def bulle(texte: str, taille: int = 46, largeur_max: int = 420, queue: tuple[float, float] | None = (0.3, 1.0),
          forme: str = "ovale", fond=(255, 255, 255), encre=ENCRE) -> tuple[Image.Image, tuple[int, int]]:
    """Bulle de dialogue. `queue` : direction de la pointe, en fraction de la bulle (0..1, 0..1, hors bulle
    si > 1). Retourne (sprite, point d'ancrage de la pointe dans le sprite)."""
    fonte = police("bulle", taille * SS)
    txt = bloc_texte(texte, fonte, largeur_max * SS, couleur=encre)
    if forme == "ovale":
        bw, bh = int(txt.width * 1.32 + 60 * SS), int(txt.height * 1.45 + 50 * SS)
    else:
        bw, bh = txt.width + 70 * SS, txt.height + 50 * SS
    marge = 130 * SS
    im = Image.new("RGBA", (bw + 2 * marge, bh + 2 * marge), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x0, y0 = marge, marge
    trait = 6 * SS
    pointe = None
    if queue:
        qx, qy = queue
        cx, cy = x0 + bw / 2, y0 + bh / 2
        px, py = x0 + qx * bw, y0 + qy * bh
        # prolonge la pointe hors de la bulle
        vx, vy = px - cx, py - cy
        n = math.hypot(vx, vy) or 1
        pointe = (px + vx / n * 55 * SS, py + vy / n * 55 * SS)
        base = 0.16 * min(bw, bh)
        ox, oy = -vy / n * base, vx / n * base
        tri = [(cx * 0.4 + px * 0.6 + ox, cy * 0.4 + py * 0.6 + oy), pointe,
               (cx * 0.4 + px * 0.6 - ox, cy * 0.4 + py * 0.6 - oy)]
        d.polygon(tri, fill=encre)
    rect = [x0, y0, x0 + bw, y0 + bh]
    if forme == "ovale":
        d.ellipse(rect, fill=encre)
        d.ellipse([x0 + trait, y0 + trait, x0 + bw - trait, y0 + bh - trait], fill=fond)
    else:
        d.rounded_rectangle(rect, radius=26 * SS, fill=encre)
        d.rounded_rectangle([x0 + trait, y0 + trait, x0 + bw - trait, y0 + bh - trait], radius=22 * SS, fill=fond)
    if queue:
        # intérieur de la pointe (la bulle reste ouverte vers la pointe)
        k = trait * 1.9
        cx, cy = x0 + bw / 2, y0 + bh / 2
        px, py = pointe
        vx, vy = px - cx, py - cy
        n = math.hypot(vx, vy)
        tri_int = [(t[0] - vx / n * k * 0.2, t[1] - vy / n * k * 0.2) for t in tri]
        a, p, b = tri_int
        rentre = lambda q: (q[0] + (cx - q[0]) * 0.06, q[1] + (cy - q[1]) * 0.06)
        p_int = (p[0] - vx / n * k * 1.6, p[1] - vy / n * k * 1.6)
        ax, ay = a[0] + (b[0] - a[0]) * 0.12, a[1] + (b[1] - a[1]) * 0.12
        bx, by = b[0] + (a[0] - b[0]) * 0.12, b[1] + (a[1] - b[1]) * 0.12
        d.polygon([rentre((ax, ay)), p_int, rentre((bx, by))], fill=fond)
    im.alpha_composite(txt, (int(x0 + (bw - txt.width) / 2), int(y0 + (bh - txt.height) / 2 + 4 * SS)))
    boite = im.getbbox()
    im = im.crop(boite)
    ancre = (int((pointe[0] - boite[0]) / SS), int((pointe[1] - boite[1]) / SS)) if pointe else (im.width // (2 * SS), im.height // SS)
    return reduire(im), ancre


def cartouche(texte: str, taille: int = 42, largeur_max: int = 900, fond=(255, 255, 255), encre=ENCRE,
              police_nom: str = "bulle") -> Image.Image:
    """Cartouche rectangulaire de narration (texte du narrateur, énoncés)."""
    fonte = police(police_nom, taille * SS)
    txt = bloc_texte(texte, fonte, largeur_max * SS, couleur=encre)
    w, h = txt.width + 60 * SS, txt.height + 40 * SS
    im = Image.new("RGBA", (w + 12 * SS, h + 12 * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([10 * SS, 10 * SS, w + 10 * SS, h + 10 * SS], fill=encre)           # ombre portée
    d.rectangle([0, 0, w, h], fill=encre)
    d.rectangle([5 * SS, 5 * SS, w - 5 * SS, h - 5 * SS], fill=fond)
    im.alpha_composite(txt, ((w - txt.width) // 2, (h - txt.height) // 2 + 3 * SS))
    return reduire(im)


def bandeau(texte: str, largeur: int, hauteur: int, fond=ENCRE, encre=(255, 255, 255), sous_titre: str = "") -> Image.Image:
    """Bandeau de titre (début de chapitre, « Définition », « Erreur fréquente »)."""
    im = Image.new("RGBA", (largeur * SS, hauteur * SS), fond + (255,))
    d = ImageDraw.Draw(im)
    f = police("titre", int(hauteur * 0.62) * SS)
    d.text((40 * SS, (hauteur * SS - f.size) // 2 - 2 * SS), texte, font=f, fill=encre)
    fin_texte = 40 * SS + f.getlength(texte)
    if sous_titre:
        f2 = police("bulle", int(hauteur * 0.30) * SS)
        x = 40 * SS + f.getlength(texte) + 40 * SS
        fin_texte = x + f2.getlength(sous_titre)
        d.text((x, (hauteur * SS - f2.size) // 2 + 6 * SS), sous_titre, font=f2, fill=encre)
    # frise « mixte panafricain » à droite (choix de JG, 12/12/2026) : triangle (motif d'origine, inspiration wax),
    # losange ajouré (inspiration ndop des Grassfields camerounais), double chevron ; formes géométriques
    # originales, sans reprise d'un tissu ou d'un symbole précis.
    pas = 58 * SS
    n = max(0, min(12, int((largeur * SS - fin_texte - 80 * SS) // pas)))
    hh = hauteur * SS
    clair = (255, 250, 235)
    fond3 = tuple(fond[:3])

    def lum(c):
        return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]

    def teinte(c):                                       # couleur peu visible sur ce fond : encre ou clair
        c = tuple(c)
        if abs(lum(c) - lum(fond3)) >= 80:
            return c
        return ENCRE if lum(fond3) > 110 else clair
    for i in range(n):
        cx = largeur * SS - 20 * SS - (i + 0.5) * pas
        forme = i % 3
        if forme == 0:                                   # triangle à point
            c = teinte(ALERTE)
            d.polygon([(cx - 22 * SS, hh * 0.80), (cx, hh * 0.20), (cx + 22 * SS, hh * 0.80)], fill=c + (255,))
            d.ellipse([cx - 6 * SS, hh * 0.55, cx + 6 * SS, hh * 0.55 + 12 * SS], fill=fond3 + (255,))
        elif forme == 1:                                 # losange ajouré à cœur plein
            c = teinte(clair)
            ry, rx = hh * 0.30, hh * 0.26
            for k, coul in ((1.0, c), (0.64, fond3), (0.24, c)):
                d.polygon([(cx, hh / 2 - ry * k), (cx + rx * k, hh / 2), (cx, hh / 2 + ry * k), (cx - rx * k, hh / 2)],
                          fill=coul + (255,))
        else:                                            # double chevron
            c = teinte(OR)
            for dy in (-0.11, 0.07):
                y = hh * (0.5 + dy)
                d.line([(cx - 20 * SS, y - hh * 0.11), (cx, y + hh * 0.02), (cx + 20 * SS, y - hh * 0.11)],
                       fill=c + (255,), width=max(1, int(hh * 0.065)), joint="curve")
    return reduire(im)


# ---------------------------------------------------------------- onomatopées et tampons
def sfx(texte: str, taille: int = 150, couleur=OR, angle: float = -8, contour=ENCRE) -> Image.Image:
    f = police("sfx", taille * SS)
    w = int(f.getlength(texte)) + 80 * SS
    h = int(taille * 1.4) * SS
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # ombre décalée puis lettre à gros contour
    d.text((40 * SS + 10 * SS, 10 * SS + 10 * SS), texte, font=f, fill=contour, stroke_width=14 * SS, stroke_fill=contour)
    d.text((40 * SS, 10 * SS), texte, font=f, fill=couleur, stroke_width=10 * SS, stroke_fill=contour)
    im = im.rotate(angle, resample=Image.BICUBIC, expand=True)
    return reduire(im.crop(im.getbbox()))


def tampon(texte: str, taille: int = 110, couleur=ALERTE, angle: float = 12) -> Image.Image:
    """Tampon encreur « FAUX ! » : cadre double, encre de couleur un peu irrégulière."""
    f = police("sfx", taille * SS)
    tw = int(f.getlength(texte))
    w, h = tw + 90 * SS, int(taille * 1.45) * SS
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=18 * SS, outline=couleur, width=10 * SS)
    d.rounded_rectangle([16 * SS, 16 * SS, w - 17 * SS, h - 17 * SS], radius=12 * SS, outline=couleur, width=4 * SS)
    d.text(((w - tw) // 2, (h - f.size) // 2 - 4 * SS), texte, font=f, fill=couleur)
    rnd = random.Random(3)
    a = im.getchannel("A")
    trous = Image.new("L", im.size, 255)
    dt = ImageDraw.Draw(trous)
    for _ in range(260):
        x, y, r = rnd.randrange(w), rnd.randrange(h), rnd.randrange(2, 7) * SS
        dt.ellipse([x - r, y - r, x + r, y + r], fill=rnd.choice([0, 90, 160]))
    im.putalpha(Image.composite(a, Image.new("L", im.size, 0), trous).point(lambda v: v * 0.92))
    im = im.rotate(angle, resample=Image.BICUBIC, expand=True)
    return reduire(im)


# ---------------------------------------------------------------- fonds de case
@lru_cache(maxsize=16)
def trame(largeur: int, hauteur: int, pas: int = 14, rayon: float = 2.6, couleur=ENCRE, opacite: int = 70,
          degrade: bool = True) -> Image.Image:
    """Trame de points (screentone), dégradée du haut vers le bas si `degrade`."""
    im = Image.new("RGBA", (largeur * SS, hauteur * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    p = pas * SS
    for j, y in enumerate(range(0, hauteur * SS + p, p)):
        dec = (p // 2) if j % 2 else 0
        k = (y / (hauteur * SS)) if degrade else 1.0
        r = rayon * SS * (0.35 + 0.65 * k)
        for x in range(-p, largeur * SS + p, p):
            d.ellipse([x + dec - r, y - r, x + dec + r, y + r], fill=couleur + (opacite,))
    return reduire(im)


def lignes_vitesse(largeur: int, hauteur: int, centre: tuple[float, float], graine: int, nombre: int = 120,
                   vide: float = 0.32, couleur=ENCRE) -> Image.Image:
    """Lignes de concentration (radiales) : la case « respire » quand on change la graine à chaque image."""
    rnd = random.Random(graine)
    im = Image.new("RGBA", (largeur * SS, hauteur * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, cy = centre[0] * SS, centre[1] * SS
    R = math.hypot(largeur, hauteur) * SS
    r0 = vide * min(largeur, hauteur) * SS
    for i in range(nombre):
        a = 2 * math.pi * (i + rnd.random() * 0.8) / nombre
        debut = r0 * (0.8 + rnd.random() * 0.9)
        epais = (0.004 + rnd.random() * 0.010)
        p1 = (cx + math.cos(a) * debut, cy + math.sin(a) * debut)
        p2 = (cx + math.cos(a - epais) * R, cy + math.sin(a - epais) * R)
        p3 = (cx + math.cos(a + epais) * R, cy + math.sin(a + epais) * R)
        d.polygon([p1, p2, p3], fill=couleur + (255,))
    return reduire(im)


# ---------------------------------------------------------------- dé
def de(face: int, cote: int = 180, fond=(255, 255, 255), grise: bool = False, relief: bool = True) -> Image.Image:
    """Face de dé vue de face (avec un léger relief)."""
    s = cote * SS
    m = int(0.12 * s) if relief else 0
    im = Image.new("RGBA", (s + m, s + m), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    encre = GRIS if grise else ENCRE
    if relief:
        d.rounded_rectangle([m, m, s + m - 1, s + m - 1], radius=int(0.18 * s), fill=encre)
    d.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(0.18 * s), fill=encre)
    t = int(0.045 * s)
    d.rounded_rectangle([t, t, s - 1 - t, s - 1 - t], radius=int(0.15 * s), fill=(235, 235, 235) if grise else fond)
    pos = {1: [(0.5, 0.5)], 2: [(0.27, 0.27), (0.73, 0.73)], 3: [(0.27, 0.27), (0.5, 0.5), (0.73, 0.73)],
           4: [(0.27, 0.27), (0.73, 0.27), (0.27, 0.73), (0.73, 0.73)],
           5: [(0.27, 0.27), (0.73, 0.27), (0.5, 0.5), (0.27, 0.73), (0.73, 0.73)],
           6: [(0.27, 0.24), (0.73, 0.24), (0.27, 0.5), (0.73, 0.5), (0.27, 0.76), (0.73, 0.76)]}[face]
    r = 0.085 * s
    for px, py in pos:
        d.ellipse([px * s - r, py * s - r, px * s + r, py * s + r], fill=encre)
    return reduire(im)


# ---------------------------------------------------------------- personnages originaux
def _oeil(d: ImageDraw.ImageDraw, cx: float, cy: float, k: float, etat: str, regard=(0.0, 0.0), iris=BLEU) -> None:
    """Œil de style manga : grand, iris bleu, deux reflets. etat : ouvert | ferme | joie | grand."""
    if etat == "ferme":
        d.arc([cx - 46 * k, cy - 20 * k, cx + 46 * k, cy + 30 * k], 200, 340, fill=ENCRE, width=int(8 * k))
        return
    if etat == "joie":
        d.arc([cx - 44 * k, cy - 10 * k, cx + 44 * k, cy + 50 * k], 200, 340, fill=ENCRE, width=int(10 * k))
        return
    gx, gy = 0.5 * k * 0 + regard[0] * 10 * k, regard[1] * 10 * k
    ry = 52 if etat == "grand" else 46
    d.ellipse([cx - 38 * k, cy - ry * k, cx + 38 * k, cy + ry * k], fill=(255, 255, 255), outline=ENCRE, width=int(4 * k))
    ir = 22 if etat == "grand" else 28
    d.ellipse([cx - ir * k + gx, cy - (ir + 10) * k + gy + 6 * k, cx + ir * k + gx, cy + (ir + 10) * k + gy + 6 * k], fill=iris)
    pr = 11 if etat == "grand" else 14
    d.ellipse([cx - pr * k + gx, cy - pr * k + gy + 8 * k, cx + pr * k + gx, cy + pr * k + gy + 8 * k], fill=ENCRE)
    d.ellipse([cx - 20 * k + gx, cy - 26 * k + gy, cx - 4 * k + gx, cy - 10 * k + gy], fill=(255, 255, 255))
    d.ellipse([cx + 6 * k + gx, cy + 14 * k + gy, cx + 14 * k + gx, cy + 22 * k + gy], fill=(255, 255, 255))
    # trait de cils épais au-dessus
    d.arc([cx - 46 * k, cy - (ry + 6) * k, cx + 46 * k, cy + (ry + 6) * k], 195, 345, fill=ENCRE, width=int(11 * k))


@lru_cache(maxsize=64)
def lina(expression: str = "neutre", hauteur: int = 560, cligne: bool = False, regard: tuple = (0.0, 0.0)) -> Image.Image:
    """Lina, l'étudiante (personnage original ACTU-BASICS) : jeune femme noire, macarons crépus, bandeau jaune,
    créoles dorées, sweat bleu à bande géométrique.
    Expressions : neutre, surprise, joie, sueur, reflexion, decidee."""
    k = SS
    W, H = 560 * k, 700 * k
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx, cy = W / 2, 300 * k
    t = int(7 * k)
    PEAU, CHEVEUX, JOUE = PEAU_LINA, CHEVEUX_LINA, JOUE_LINA
    def boucle(x, y, r, couleur):
        """Masse de cheveux crépus : un disque au bord festonné, avec des boucles dessinées."""
        n = 16
        for i in range(n):
            a = 2 * math.pi * i / n
            d.ellipse([x + math.cos(a) * r * 0.86 - r * 0.24, y + math.sin(a) * r * 0.86 - r * 0.24,
                       x + math.cos(a) * r * 0.86 + r * 0.24, y + math.sin(a) * r * 0.86 + r * 0.24], fill=couleur)
        d.ellipse([x - r * 0.9, y - r * 0.9, x + r * 0.9, y + r * 0.9], fill=couleur)
        rnd = random.Random(int(x + y))
        for _ in range(int(r / k / 4)):
            a, rr = rnd.random() * 2 * math.pi, rnd.random() * r * 0.8
            px, py, q = x + math.cos(a) * rr, y + math.sin(a) * rr, 12 * k
            d.arc([px - q, py - q, px + q, py + q], rnd.randrange(0, 360), rnd.randrange(0, 360) + 200, fill=BOUCLE_LINA, width=int(3 * k))
    # deux macarons (afro puffs) derrière la tête
    for s in (-1, 1):
        boucle(cx + s * 150 * k, cy - 175 * k, 105 * k, CHEVEUX)
    # buste : sweat à capuche et bande à motifs géométriques (inspiration wax, motif original)
    d.rounded_rectangle([cx - 230 * k, cy + 190 * k, cx + 230 * k, H + 80 * k], radius=120 * k, fill=ENCRE)
    d.rounded_rectangle([cx - 222 * k, cy + 198 * k, cx + 222 * k, H + 80 * k], radius=114 * k, fill=BLEU)
    yb, hb = cy + 330 * k, 46 * k
    d.rectangle([cx - 222 * k, yb, cx + 222 * k, yb + hb], fill=(255, 250, 235))
    for i, x in enumerate(range(int(cx - 222 * k), int(cx + 222 * k), int(46 * k))):
        c = (OR, ALERTE, ENCRE)[i % 3]
        d.polygon([(x, yb + hb), (x + 23 * k, yb), (x + 46 * k, yb + hb)], fill=c)
        d.ellipse([x + 17 * k, yb + hb * 0.55, x + 29 * k, yb + hb * 0.55 + 12 * k], fill=(255, 250, 235))
    d.line([(cx - 222 * k, yb), (cx + 222 * k, yb)], fill=ENCRE, width=int(4 * k))
    d.line([(cx - 222 * k, yb + hb), (cx + 222 * k, yb + hb)], fill=ENCRE, width=int(4 * k))
    d.polygon([(cx - 70 * k, cy + 200 * k), (cx, cy + 300 * k), (cx + 70 * k, cy + 200 * k)], fill=ENCRE)
    d.polygon([(cx - 56 * k, cy + 204 * k), (cx, cy + 284 * k), (cx + 56 * k, cy + 204 * k)], fill=(255, 255, 255))
    # sigma brodé sur le sweat (clin d'œil à la marque, dessiné, pas le logo)
    f = ImageFont.truetype("DejaVuSans-Bold.ttf", 56 * k)
    d.text((cx + 110 * k, cy + 235 * k), "Σ", font=f, fill=OR, stroke_width=3 * k, stroke_fill=ENCRE)
    # cou
    d.rectangle([cx - 38 * k, cy + 120 * k, cx + 38 * k, cy + 205 * k], fill=PEAU, outline=ENCRE, width=t)
    # visage : ovale + menton
    d.polygon([(cx - 158 * k, cy + 10 * k), (cx - 60 * k, cy + 175 * k), (cx, cy + 192 * k),
               (cx + 60 * k, cy + 175 * k), (cx + 158 * k, cy + 10 * k)], fill=ENCRE)
    d.ellipse([cx - 168 * k, cy - 170 * k, cx + 168 * k, cy + 150 * k], fill=ENCRE)
    d.polygon([(cx - 150 * k, cy + 10 * k), (cx - 56 * k, cy + 167 * k), (cx, cy + 183 * k),
               (cx + 56 * k, cy + 167 * k), (cx + 150 * k, cy + 10 * k)], fill=PEAU)
    d.ellipse([cx - 160 * k, cy - 162 * k, cx + 160 * k, cy + 142 * k], fill=PEAU)
    # oreilles et créoles dorées
    for s in (-1, 1):
        ox = cx + s * 160 * k
        d.ellipse([ox - 22 * k, cy + 10 * k, ox + 22 * k, cy + 70 * k], fill=PEAU, outline=ENCRE, width=int(5 * k))
        d.ellipse([ox - 20 * k, cy + 62 * k, ox + 20 * k, cy + 112 * k], outline=OR, width=int(7 * k))
    # chevelure crépue : calotte festonnée sur le front
    d.chord([cx - 172 * k, cy - 200 * k, cx + 172 * k, cy + 40 * k], 180, 360, fill=CHEVEUX)
    for i in range(9):
        x = cx - 150 * k + i * 37.5 * k
        y = cy - 80 * k + abs(i - 4) ** 1.6 * 4 * k
        d.ellipse([x - 26 * k, y - 26 * k, x + 26 * k, y + 22 * k], fill=CHEVEUX)
    rnd = random.Random(11)
    for _ in range(26):
        px, py, q = cx + rnd.uniform(-140, 140) * k, cy + rnd.uniform(-185, -70) * k, 11 * k
        d.arc([px - q, py - q, px + q, py + q], rnd.randrange(0, 360), rnd.randrange(0, 360) + 200, fill=BOUCLE_LINA, width=int(3 * k))
    # bandeau jaune à losanges bleus entre la calotte et les macarons
    d.arc([cx - 172 * k, cy - 200 * k, cx + 172 * k, cy + 40 * k], 200, 340, fill=OR, width=int(26 * k))
    for a in range(212, 336, 16):
        r = math.radians(a)
        px, py = cx + math.cos(r) * 159 * k, cy - 80 * k + math.sin(r) * 107 * k
        d.polygon([(px, py - 8 * k), (px + 7 * k, py), (px, py + 8 * k), (px - 7 * k, py)], fill=BLEU)
    # yeux
    ey = cy + 20 * k
    etat = {"surprise": "grand", "joie": "joie"}.get(expression, "ouvert")
    if cligne and etat == "ouvert":
        etat = "ferme"
    reg = regard if expression != "reflexion" else (0.6, -0.8)
    for s in (-1, 1):
        _oeil(d, cx + s * 72 * k, ey, k, etat, reg, iris=(104, 62, 36))
    # sourcils
    if expression == "sueur":
        for s in (-1, 1):
            d.line([(cx + s * 110 * k, cy - 52 * k), (cx + s * 40 * k, cy - 70 * k)], fill=CHEVEUX, width=int(8 * k))
    elif expression == "decidee":
        for s in (-1, 1):
            d.line([(cx + s * 112 * k, cy - 70 * k), (cx + s * 38 * k, cy - 50 * k)], fill=CHEVEUX, width=int(9 * k))
    elif expression in ("surprise", "joie"):
        for s in (-1, 1):
            d.arc([cx + s * 72 * k - 45 * k, cy - 92 * k, cx + s * 72 * k + 45 * k, cy - 52 * k], 200, 340, fill=CHEVEUX, width=int(7 * k))
    else:
        for s in (-1, 1):
            d.arc([cx + s * 72 * k - 42 * k, cy - 80 * k, cx + s * 72 * k + 42 * k, cy - 44 * k], 205, 335, fill=CHEVEUX, width=int(7 * k))
    # joues
    if expression in ("joie", "sueur", "surprise"):
        for s in (-1, 1):
            for i in range(3):
                x = cx + s * 105 * k + (i - 1) * 16 * k
                d.line([(x - 6 * k, cy + 100 * k), (x + 6 * k, cy + 82 * k)], fill=JOUE, width=int(5 * k))
    # bouche
    my = cy + 118 * k
    if expression == "surprise":
        d.ellipse([cx - 18 * k, my - 18 * k, cx + 18 * k, my + 26 * k], fill=ENCRE)
        d.ellipse([cx - 9 * k, my + 6 * k, cx + 9 * k, my + 20 * k], fill=JOUE)
    elif expression == "joie":
        d.chord([cx - 46 * k, my - 34 * k, cx + 46 * k, my + 40 * k], 0, 180, fill=ENCRE)
        d.chord([cx - 26 * k, my + 8 * k, cx + 26 * k, my + 36 * k], 0, 180, fill=JOUE)
    elif expression == "sueur":
        d.line([(cx - 30 * k, my), (cx - 15 * k, my - 8 * k), (cx, my), (cx + 15 * k, my - 8 * k), (cx + 30 * k, my)],
               fill=ENCRE, width=int(6 * k), joint="curve")
        # goutte de sueur
        gx, gy = cx + 175 * k, cy - 60 * k
        d.polygon([(gx, gy - 50 * k), (gx - 24 * k, gy + 6 * k), (gx + 24 * k, gy + 6 * k)], fill=(200, 230, 250), outline=ENCRE)
        d.ellipse([gx - 25 * k, gy - 18 * k, gx + 25 * k, gy + 30 * k], fill=(200, 230, 250), outline=ENCRE, width=int(5 * k))
    elif expression == "decidee":
        d.line([(cx - 28 * k, my), (cx + 28 * k, my - 4 * k)], fill=ENCRE, width=int(7 * k))
    elif expression == "reflexion":
        d.line([(cx - 20 * k, my + 4 * k), (cx + 22 * k, my - 2 * k)], fill=ENCRE, width=int(6 * k))
    else:
        d.arc([cx - 30 * k, my - 24 * k, cx + 30 * k, my + 12 * k], 20, 160, fill=ENCRE, width=int(7 * k))
    # nez
    d.arc([cx - 22 * k, cy + 58 * k, cx + 22 * k, cy + 86 * k], 20, 160, fill=(70, 42, 28), width=int(5 * k))
    im = reduire(im)
    if hauteur != im.height:
        im = im.resize((int(im.width * hauteur / im.height), hauteur), Image.LANCZOS)
    return im


@lru_cache(maxsize=64)
def cubo(expression: str = "neutre", hauteur: int = 420, cligne: bool = False, bras: str = "repos") -> Image.Image:
    """Cubo, le dé-professeur (personnage original ACTU-BASICS) : un dé à lunettes rondes, petits bras.
    Expressions : neutre, explique, malin, joie. Bras : repos, montre_gauche, montre_droite, leve."""
    k = SS
    W, H = 640 * k, 640 * k
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    t = int(9 * k)
    x0, y0, s = 150 * k, 190 * k, 320 * k          # face avant
    dx, dy = 90 * k, -80 * k                         # profondeur
    # pieds
    for fx in (x0 + 80 * k, x0 + s - 80 * k):
        d.ellipse([fx - 50 * k, y0 + s - 20 * k, fx + 50 * k, y0 + s + 45 * k], fill=ENCRE)
        d.ellipse([fx - 42 * k, y0 + s - 12 * k, fx + 42 * k, y0 + s + 36 * k], fill=BLEU)
    # dessus et côté
    dessus = [(x0, y0), (x0 + dx, y0 + dy), (x0 + s + dx, y0 + dy), (x0 + s, y0)]
    cote = [(x0 + s, y0), (x0 + s + dx, y0 + dy), (x0 + s + dx, y0 + s + dy), (x0 + s, y0 + s)]
    d.polygon(dessus, fill=(255, 250, 235), outline=ENCRE, width=t)
    d.polygon(cote, fill=(215, 222, 232), outline=ENCRE, width=t)
    # points du dessus (trois) et du côté (deux)
    for u in (0.25, 0.5, 0.75):
        px = x0 + u * s + (1 - u) * dx * 0.5 + dx * 0.25
        py = y0 + dy * (0.25 + 0.5 * (1 - u))
        d.ellipse([px - 16 * k, py - 9 * k, px + 16 * k, py + 9 * k], fill=ENCRE)
    for u, v in ((0.3, 0.3), (0.7, 0.7)):
        px, py = x0 + s + dx * u, y0 + dy * u + s * v
        d.ellipse([px - 9 * k, py - 16 * k, px + 9 * k, py + 16 * k], fill=ENCRE)
    # face avant
    d.rounded_rectangle([x0, y0, x0 + s, y0 + s], radius=40 * k, fill=(255, 255, 255), outline=ENCRE, width=t)
    # bras
    def bras_trait(depart, coude, main):
        d.line([depart, coude, main], fill=ENCRE, width=int(14 * k), joint="curve")
        d.ellipse([main[0] - 26 * k, main[1] - 26 * k, main[0] + 26 * k, main[1] + 26 * k], fill=(255, 255, 255), outline=ENCRE, width=int(7 * k))
    g, dr = (x0, y0 + s * 0.62), (x0 + s, y0 + s * 0.62)
    if bras == "montre_gauche":
        bras_trait(g, (x0 - 80 * k, y0 + s * 0.45), (x0 - 135 * k, y0 + s * 0.22))
        bras_trait(dr, (x0 + s + 60 * k, y0 + s * 0.75), (x0 + s + 70 * k, y0 + s * 0.92))
    elif bras == "montre_droite":
        bras_trait(dr, (x0 + s + 80 * k, y0 + s * 0.45), (x0 + s + 135 * k, y0 + s * 0.22))
        bras_trait(g, (x0 - 60 * k, y0 + s * 0.75), (x0 - 70 * k, y0 + s * 0.92))
    elif bras == "leve":
        bras_trait(g, (x0 - 90 * k, y0 + s * 0.4), (x0 - 95 * k, y0 + s * 0.02))
        bras_trait(dr, (x0 + s + 90 * k, y0 + s * 0.4), (x0 + s + 95 * k, y0 + s * 0.02))
    else:
        bras_trait(g, (x0 - 60 * k, y0 + s * 0.75), (x0 - 70 * k, y0 + s * 0.92))
        bras_trait(dr, (x0 + s + 60 * k, y0 + s * 0.75), (x0 + s + 70 * k, y0 + s * 0.92))
    # lunettes rondes et yeux
    ey = y0 + s * 0.42
    for i, sgn in enumerate((-1, 1)):
        ex = x0 + s / 2 + sgn * 72 * k
        ferme = cligne or (expression == "malin" and sgn == 1)
        if expression == "joie":
            d.arc([ex - 30 * k, ey - 18 * k, ex + 30 * k, ey + 30 * k], 200, 340, fill=ENCRE, width=int(9 * k))
        elif ferme:
            d.line([(ex - 26 * k, ey + 4 * k), (ex + 26 * k, ey + 4 * k)], fill=ENCRE, width=int(9 * k))
        else:
            d.ellipse([ex - 20 * k, ey - 30 * k, ex + 20 * k, ey + 30 * k], fill=ENCRE)
            d.ellipse([ex - 10 * k, ey - 20 * k, ex + 2 * k, ey - 6 * k], fill=(255, 255, 255))
        d.ellipse([ex - 52 * k, ey - 50 * k, ex + 52 * k, ey + 50 * k], outline=ENCRE, width=int(7 * k))
    d.line([(x0 + s / 2 - 20 * k, ey - 8 * k), (x0 + s / 2 + 20 * k, ey - 8 * k)], fill=ENCRE, width=int(7 * k))
    # bouche
    my = y0 + s * 0.74
    mx = x0 + s / 2
    if expression in ("explique", "joie"):
        d.chord([mx - 44 * k, my - 30 * k, mx + 44 * k, my + 38 * k], 0, 180, fill=ENCRE)
        d.chord([mx - 24 * k, my + 8 * k, mx + 24 * k, my + 34 * k], 0, 180, fill=JOUE)
    elif expression == "malin":
        d.arc([mx - 40 * k, my - 30 * k, mx + 30 * k, my + 14 * k], 20, 150, fill=ENCRE, width=int(8 * k))
    else:
        d.arc([mx - 34 * k, my - 28 * k, mx + 34 * k, my + 12 * k], 20, 160, fill=ENCRE, width=int(8 * k))
    im = reduire(im.crop(im.getbbox()))
    if hauteur != im.height:
        im = im.resize((int(im.width * hauteur / im.height), hauteur), Image.LANCZOS)
    return im


def ombre_douce(im: Image.Image, decalage: int = 10, flou: int = 8, opacite: int = 70) -> Image.Image:
    """Ombre portée légère sous un sprite (cartes de formules)."""
    w, h = im.width + decalage + 2 * flou, im.height + decalage + 2 * flou
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    a = im.getchannel("A").point(lambda v: opacite if v > 0 else 0)
    o = Image.new("RGBA", im.size, ENCRE + (0,))
    o.putalpha(a)
    out.alpha_composite(o, (flou + decalage, flou + decalage))
    out = out.filter(ImageFilter.GaussianBlur(flou))
    out.alpha_composite(im, (flou, flou))
    return out
