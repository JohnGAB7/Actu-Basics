#!/usr/bin/env python3
"""Icône, écran de lancement et icône de notification, d'après le logo officiel (seulement réduit). À lancer une fois ; demande Pillow."""
from pathlib import Path
from PIL import Image, ImageDraw

ICI = Path(__file__).resolve().parents[1]
MARQUE, SORTIE, NUIT = ICI.parent / "assets/brand/actu-basics", ICI / "assets", (0, 14, 37)
SORTIE.mkdir(exist_ok=True)
logo = {n: Image.open(MARQUE / f"{n}.png").convert("RGBA") for n in ("logo-dark", "logo-light", "logo-dark-en", "logo-light-en")}


def carre(image, taille, part, fond=None):
    out = Image.new("RGBA", (taille, taille), (*fond, 255) if fond else (0, 0, 0, 0))
    petit = image.resize((round(taille * part),) * 2, Image.LANCZOS)
    out.alpha_composite(petit, ((taille - petit.width) // 2,) * 2)
    return out


carre(logo["logo-dark"], 1024, .94, NUIT).convert("RGB").save(SORTIE / "icon.png", optimize=True)
carre(logo["logo-dark"], 1024, .62).save(SORTIE / "adaptive.png", optimize=True)
carre(logo["logo-dark"], 512, 1).save(SORTIE / "splash.png", optimize=True)
for nom, image in logo.items():
    carre(image, 420, 1).save(SORTIE / f"{nom}.png", optimize=True)
# Notification : trois barres blanches sur fond transparent, comme Android le demande (ce n'est pas le logo).
n = Image.new("RGBA", (384, 384), (0, 0, 0, 0))
d = ImageDraw.Draw(n)
for x, haut in ((56, 220), (156, 140), (256, 60)):
    d.rounded_rectangle((x, haut, x + 72, 330), 12, fill=(255, 255, 255, 255))
n.resize((96, 96), Image.LANCZOS).save(SORTIE / "notification.png")
