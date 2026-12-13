"""Effets d'animation des illustrations (essai demandé par JG le 13/12/2026, à la manière des chaînes d'explication
dessinées, avec des outils libres) :
- `trace` : l'illustration se dessine à l'écran, trait d'encre par trait d'encre, puis ses couleurs se posent ;
- `profondeur` : petit travelling à plusieurs plans (le décor glisse lentement, les personnages et objets un peu
  plus vite), pour donner du relief sans plan vidéo.
Tout est calculé ici, sans logiciel externe : l'ordre de tracé suit les traits d'encre de l'illustration (chaque
trait part de son point le plus haut et avance de proche en proche)."""
from __future__ import annotations

from collections import deque
from pathlib import Path
from typing import Callable

import numpy as np
from PIL import Image

PAS = 48            # états mis en cache pendant le tracé
CRAYON = Path(__file__).resolve().parents[3] / "assets/illustrations/manga/objets/crayon-ecriture.png"


def crayon(hauteur: int) -> tuple[Image.Image, tuple[int, int]]:
    """Crayon d'écriture (Pixabay, provenance dans sources/), incliné comme dans une main droite, le haut fondu.
    Retourne l'image et la position de sa pointe dans l'image."""
    im = Image.open(CRAYON).convert("RGBA")
    im = im.crop((0, max(0, im.height - int(im.width * 4.6)), im.width, im.height))      # partie basse seulement
    a = np.asarray(im).copy()
    n = a.shape[0] // 4
    a[:n, :, 3] = (a[:n, :, 3] * np.linspace(0, 1, n)[:, None]).astype(np.uint8)      # le haut s'efface
    im = Image.fromarray(a, "RGBA")
    k = hauteur / im.height
    im = im.resize((max(1, round(im.width * k)), hauteur), Image.LANCZOS)
    pointe = np.array([im.width / 2, im.height - 1.0])
    angle = -28.0                                       # incliné vers la droite, pointe en bas à gauche
    tourne = im.rotate(angle, resample=Image.BICUBIC, expand=True)
    c = np.array([im.width / 2, im.height / 2])
    t = np.radians(angle)
    v = pointe - c
    rot = np.array([v[0] * np.cos(t) + v[1] * np.sin(t), -v[0] * np.sin(t) + v[1] * np.cos(t)])
    p = rot + np.array([tourne.width / 2, tourne.height / 2])
    return tourne, (int(round(p[0])), int(round(p[1])))


def ordre_de_trace(im: Image.Image, seuil_encre: int = 95) -> np.ndarray:
    """Pour chaque pixel d'encre, l'instant (0 à 1) où le crayon le dessine ; -1 hors encre.
    Les traits sont dessinés l'un après l'autre, du plus long au plus court (le contour d'abord, les détails
    ensuite) ; dans un trait, le crayon avance de proche en proche depuis son point le plus haut."""
    a = np.asarray(im.convert("RGBA")).astype(np.int32)
    lum = (a[..., 0] * 299 + a[..., 1] * 587 + a[..., 2] * 114) // 1000
    chroma = a[..., :3].max(2) - a[..., :3].min(2)
    encre = (a[..., 3] > 128) & (lum < seuil_encre) & (chroma < 50)    # encre = sombre et peu colorée (pas un tableau vert)
    h, w = encre.shape
    dist = np.full((h, w), -1, dtype=np.int32)
    comp = np.full((h, w), -1, dtype=np.int32)
    traits = []                                   # (taille, profondeur max, n° du trait)
    ys, xs = np.nonzero(encre)
    n = 0
    for y0, x0 in zip(ys.tolist(), xs.tolist()):   # balayage ligne par ligne : départ = point le plus haut
        if comp[y0, x0] >= 0:
            continue
        file = deque([(y0, x0)])
        comp[y0, x0], dist[y0, x0] = n, 0
        taille, prof = 0, 0
        while file:
            y, x = file.popleft()
            taille += 1
            d = dist[y, x]
            prof = max(prof, d)
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    yy, xx = y + dy, x + dx
                    if 0 <= yy < h and 0 <= xx < w and encre[yy, xx] and comp[yy, xx] < 0:
                        comp[yy, xx], dist[yy, xx] = n, d + 1
                        file.append((yy, xx))
        traits.append((taille, prof, n))
        n += 1
    if not traits:
        return np.full((h, w), -1.0)
    traits.sort(reverse=True)
    debut = np.zeros(n, dtype=np.float64)
    longueur = np.zeros(n, dtype=np.float64)
    t = 0.0
    for taille, prof, k in traits:
        debut[k], longueur[k] = t, prof + 1
        t += prof + 1 + 3                         # le crayon se lève un court instant entre deux traits
    total = t
    r = np.full((h, w), -1.0)
    m = comp >= 0
    r[m] = (debut[comp[m]] + dist[m]) / total
    return r


def trace(im: Image.Image, duree: float, part_encre: float = 0.75,
          reference: Image.Image | None = None, avec_crayon: bool = True,
          deborde: bool = True) -> Callable[[float], Image.Image]:
    """Sprite animé : pendant `duree` secondes, l'encre se trace (sur les trois premiers quarts), puis les
    couleurs se posent en fondu. Après `duree`, l'illustration finale. `reference` : image de même taille où
    chercher l'encre (le décor avant éclaircissement)."""
    im = im.convert("RGBA")
    r = ordre_de_trace(reference if reference is not None else im)
    a = np.asarray(im).copy()
    alpha0 = a[..., 3].astype(np.float32)
    encre = r >= 0
    cache: dict[int, Image.Image] = {}
    # le crayon suit la pointe du trait : pixels d'encre rangés par instant de tracé
    ys, xs = np.nonzero(encre)
    ordre = np.argsort(r[ys, xs])
    instants, pys, pxs = r[ys, xs][ordre], ys[ordre], xs[ordre]
    pinceau = crayon(int(min(260, max(110, 0.42 * min(im.width, im.height) + 60)))) if avec_crayon and len(ys) and CRAYON.exists() else None
    marge = pinceau[0].width + pinceau[0].height if pinceau and deborde else 0
    finale = im
    if marge:                                          # toile élargie pour que le crayon puisse dépasser
        finale = Image.new("RGBA", (im.width + 2 * marge, im.height + 2 * marge), (0, 0, 0, 0))
        finale.alpha_composite(im, (marge, marge))

    def sprite(u: float) -> Image.Image:
        x = min(1.0, max(0.0, u / max(duree, 0.01)))
        k = round(x * PAS * 2)
        if k >= PAS * 2:
            return finale
        if k not in cache:
            x = k / (PAS * 2)
            avance = x / part_encre                # progression du crayon
            couleur = min(1.0, max(0.0, (x - part_encre * 0.85) / (1 - part_encre * 0.85)))
            al = alpha0 * couleur
            al[encre & (r <= avance)] = alpha0[encre & (r <= avance)]
            b = a.copy()
            b[..., 3] = al.astype(np.uint8)
            dessin = Image.fromarray(b, "RGBA")
            if pinceau:
                toile = Image.new("RGBA", finale.size, (0, 0, 0, 0))
                toile.alpha_composite(dessin, (marge, marge))
                if avance < 1.0:                       # le crayon se retire quand l'encre est finie
                    i = min(len(instants) - 1, max(0, int(np.searchsorted(instants, avance)) - 1))
                    cr, (px, py) = pinceau
                    _coller(toile, cr, int(marge + pxs[i] - px), int(marge + pys[i] - py))
                dessin = toile
            cache.clear()                              # rendu image par image : une seule image en mémoire
            cache[k] = dessin
        return cache[k]
    return sprite


def _coller(toile: Image.Image, im: Image.Image, x: int, y: int) -> None:
    """Colle im en (x, y) sur la toile, en coupant ce qui dépasse."""
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(toile.width, x + im.width), min(toile.height, y + im.height)
    if x1 > x0 and y1 > y0:
        toile.alpha_composite(im.crop((x0 - x, y0 - y, x1 - x, y1 - y)), (x0, y0))


def travelling(pos: tuple[float, float], amplitude: float, duree: Callable[[], float]) -> Callable[[float], tuple[float, float]]:
    """Position qui glisse lentement de +amplitude/2 à -amplitude/2 (pixels, horizontalement) pendant `duree()` s
    (la durée de la page, connue seulement une fois la voix calée).
    Un plan proche (personnages, objets) prend une amplitude plus grande que le décor : c'est la parallaxe."""
    x, y = pos

    def p(u: float) -> tuple[float, float]:
        k = min(1.0, max(0.0, u / max(duree(), 0.01)))
        k = k * k * (3 - 2 * k)                   # départ et arrivée en douceur
        return (x + amplitude * (0.5 - k), y)
    return p
