#!/usr/bin/env python3
"""Découpe les personnages Lina et Cubo des planches fournies par JG (12/12/2026) en sprites détourés.

    python -m lmec.manga.decoupe          (depuis production/)

Sources : assets/personnages/manga/sources/{planche-sprites,fiche-personnages}.png
Sortie  : assets/personnages/manga/<nom>.png (fond transparent). Les dessins ne sont ni retouchés ni recolorés :
seul le fond papier est rendu transparent (remplissage depuis les bords, puis creux fermés de la couleur du fond).
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

DOSSIER = Path(__file__).resolve().parents[3] / "assets/personnages/manga"
FONDS = {"planche-sprites": (244, 241, 237), "fiche-personnages": (252, 246, 238)}   # couleur du papier

# nom : (planche, boîte x0, y0, x1, y1[, vider les creux fermés couleur papier, surface minimale gardée])
SPRITES = {
    "lina-neutre": ("planche-sprites", (70, 0, 334, 262)),
    "lina-surprise": ("planche-sprites", (434, 0, 705, 262)),
    "lina-joie": ("planche-sprites", (814, 0, 1085, 262)),
    "lina-genee": ("planche-sprites", (1181, 0, 1412, 262)),
    "lina-determinee": ("planche-sprites", (70, 268, 334, 557)),
    "lina-reflechie": ("planche-sprites", (434, 268, 705, 557)),
    "cubo-neutre": ("planche-sprites", (84, 568, 305, 787)),
    "cubo-explique": ("planche-sprites", (431, 568, 708, 787)),
    "cubo-clin": ("planche-sprites", (806, 568, 1069, 787)),
    "cubo-joyeux": ("planche-sprites", (1159, 566, 1457, 787)),
    "cubo-tableau": ("planche-sprites", (254, 800, 688, 1020)),
    "cubo-victoire": ("planche-sprites", (898, 786, 1213, 1020)),
    "lina-lance": ("fiche-personnages", (15, 432, 345, 1005), True, 600),
    "lina-salue": ("fiche-personnages", (345, 376, 575, 1005), True, 600),
    "cubo-montre": ("fiche-personnages", (625, 455, 975, 770), True, 600),
}


def detourer(src: Image.Image, boite: tuple, creux: bool = False, debris: int = 150, tol: int = 30, tol_creux: int = 12, creux_min: int = 400) -> Image.Image:
    a = np.array(src.crop(boite).convert("RGB")).astype(int)
    fond = np.array(FONDS[getattr(src, 'nom_planche', '')] if getattr(src, 'nom_planche', '') in FONDS else a[2, 2])
    proche = np.abs(a - fond).sum(2)
    lab, _ = ndimage.label(proche <= tol)
    bords = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    transparent = np.isin(lab, list(bords))
    lab_c, n = ndimage.label((proche <= tol_creux) & ~transparent)      # creux fermés (entre les jambes…)
    if creux and n:
        tailles = ndimage.sum(np.ones_like(lab_c), lab_c, range(1, n + 1))
        transparent |= np.isin(lab_c, [i + 1 for i, t in enumerate(tailles) if t >= creux_min])
    opaque = ~transparent
    lab_o, n = ndimage.label(opaque)                                      # débris isolés
    if n > 1:
        tailles = ndimage.sum(np.ones_like(lab_o), lab_o, range(1, n + 1))
        opaque = np.isin(lab_o, [i + 1 for i, t in enumerate(tailles) if t >= debris])
    alpha = Image.fromarray((opaque * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.7))
    im = src.crop(boite).convert("RGBA")
    im.putalpha(alpha)
    return im.crop(im.getbbox())


def sans_de(im: Image.Image) -> Image.Image:
    """Retire les composantes isolées situées entièrement dans le quart droit (le dé lancé)."""
    a = np.array(im)
    lab, n = ndimage.label(a[:, :, 3] > 0)
    for i, s in enumerate(ndimage.find_objects(lab), 1):
        if s is not None and s[1].start > 0.8 * im.width:
            a[:, :, 3][lab == i] = 0
    return Image.fromarray(a)


def main() -> None:
    planches = {}
    for nom, (planche, boite, *options) in SPRITES.items():
        if planche not in planches:
            planches[planche] = Image.open(DOSSIER / "sources" / f"{planche}.png")
            planches[planche].nom_planche = planche
        im = detourer(planches[planche], boite, *options)
        im.save(DOSSIER / f"{nom}.png", optimize=True)
        print(nom)
        if nom == "lina-lance":       # variante sans le dé en vol : la vidéo l'anime elle-même
            sans_de(im).save(DOSSIER / "lina-lance-sans-de.png", optimize=True)


if __name__ == "__main__":
    main()
