"""Formules mathématiques (notation LaTeX) rendues en image, sans installation de LaTeX.

Utilise le moteur « mathtext » de matplotlib (fractions, indices, exposants, sommes, lettres grecques,
\\binom, \\approx…). Les environnements LaTeX complets (align, tableaux) ne sont pas pris en charge.
"""
from __future__ import annotations

import io
from functools import lru_cache

from PIL import Image


def _mpl():
    import os
    if os.environ.get("MPLBACKEND", "").startswith("module://"):   # hérité d'un carnet Jupyter (Kaggle) : invalide ici
        os.environ["MPLBACKEND"] = "Agg"
    import matplotlib
    matplotlib.use("Agg")
    matplotlib.rcParams["mathtext.fontset"] = "stix"     # rendu proche de LaTeX
    from matplotlib.figure import Figure
    return Figure


def formule_valide(formule: str) -> str | None:
    """None si la formule est rendue, sinon le message d'erreur."""
    try:
        _image(formule, 40, (255, 255, 255))
        return None
    except ImportError:
        return "matplotlib absent : pip install -r production/requirements.txt"
    except Exception as exc:  # ValueError de mathtext : syntaxe
        return str(exc).strip().splitlines()[-1][:160]


@lru_cache(maxsize=64)
def _image(formule: str, taille: int, couleur: tuple) -> Image.Image:
    Figure = _mpl()
    fig = Figure(figsize=(0.01, 0.01), dpi=100)
    fig.text(0, 0, f"${formule}$", fontsize=taille, color=tuple(c / 255 for c in couleur))
    tampon = io.BytesIO()
    fig.savefig(tampon, format="png", transparent=True, bbox_inches="tight", pad_inches=0.04, dpi=100)
    tampon.seek(0)
    im = Image.open(tampon)
    im.load()
    return im.convert("RGBA")


def image_formule(formule: str, couleur: tuple, largeur_max: int, hauteur_max: int,
                  taille_max: int = 110, taille_min: int = 28) -> Image.Image:
    """Plus grande formule qui tient dans largeur_max × hauteur_max."""
    taille = taille_max
    while True:
        im = _image(formule, taille, tuple(couleur))
        if (im.width <= largeur_max and im.height <= hauteur_max) or taille <= taille_min:
            return im
        taille -= 4


def images_formules(lignes: list[str], couleur: tuple, largeur_max: int, hauteur_max: int,
                    interligne: int = 40, taille_max: int = 110, taille_min: int = 28) -> list[Image.Image]:
    """Plusieurs lignes à la MÊME taille (la plus grande qui fait tout tenir)."""
    taille = taille_max
    while True:
        ims = [_image(l, taille, tuple(couleur)) for l in lignes]
        h = sum(im.height for im in ims) + interligne * (len(ims) - 1)
        if (max(im.width for im in ims) <= largeur_max and h <= hauteur_max) or taille <= taille_min:
            return ims
        taille -= 4


# ---------------------------------------------------------------- termes en couleur (démonstrations au tableau)
REPERE = r"\bigstar "                       # signe témoin, absent de nos formules : il délimite un terme


def _occurrences(formule: str, terme: str) -> list[int]:
    """Positions du terme dans la formule, sans couper une commande (« a » n'est pas dans « \\bar »)."""
    import re
    commandes = [m.span() for m in re.finditer(r"\\[A-Za-z]+", formule)]
    sortie, i = [], formule.find(terme)
    while i >= 0:
        j = i + len(terme)
        if not any((d < i < f) or (d < j < f) for d, f in commandes):
            sortie.append(i)
        i = formule.find(terme, max(j, i + 1))
    return sortie


@lru_cache(maxsize=512)
def _glyphes(formule: str, taille: int):
    _mpl()
    from matplotlib.font_manager import FontProperties
    from matplotlib.textpath import text_to_path
    return text_to_path.get_glyphs_mathtext(FontProperties(size=taille), f"${formule}$")


def rangs_terme(formule: str, terme: str) -> list[range]:
    """Pour chaque occurrence du terme, les rangs de ses signes dans l'ordre de composition de la formule. On compose
    la formule avec un signe témoin de part et d'autre du terme : les signes entre les deux sont ceux du terme.
    Une occurrence qui ne s'isole pas est laissée de côté (déclarer alors le terme entier, « \\sigma_x^2 »)."""
    nus = [g[0] for g in _glyphes(formule, 40)[0]]
    sortie = []
    for i in _occurrences(formule, terme):
        j = i + len(terme)
        marquee = f"{formule[:i]}{REPERE}{terme} {REPERE}{formule[j:]}"
        noms = [g[0] for g in _glyphes(marquee, 40)[0]]
        temoin = _glyphes(REPERE, 40)[0][0][0]
        k = [n for n, nom in enumerate(noms) if nom == temoin]
        if len(k) != 2 or [nom for nom in noms if nom != temoin] != nus:
            continue                          # \\sigma_x dans \\sigma_x^2 : indice et exposant sont composés ensemble
        sortie.append(range(k[0], k[1] - 1))
    return sortie


@lru_cache(maxsize=256)
def formule_en_couleurs(formule: str, taille: int, couleur: tuple, termes: tuple = ()) -> tuple[Image.Image, dict]:
    """Formule dont certains termes ont leur couleur. `termes` : ((terme, couleur ou None), …) ; un terme déclaré
    plus tard l'emporte. Retourne l'image et, par terme, la boîte (x0, y0, x1, y1) en pixels de chaque occurrence."""
    Figure = _mpl()
    from matplotlib.patches import PathPatch
    from matplotlib.path import Path
    from matplotlib.textpath import text_to_path
    from matplotlib.transforms import Affine2D
    glyphes, formes, traits = _glyphes(formule, taille)
    k = taille / text_to_path.FONT_SCALE          # unités des tracés -> points
    chemins = [Path(*formes[nom]).transformed(Affine2D().scale(ech).translate(x, y).scale(k))
               for nom, x, y, ech in glyphes]
    # un trait de fraction finit par un point de fermeture en (0, 0), à ignorer dans les dimensions
    barres = [Path(v, c).transformed(Affine2D().scale(k)) for v, c in traits]
    boites = [c.get_extents() if len(c.vertices) else None for c in chemins]
    cadres = [Path(b.vertices[:4]).get_extents() for b in barres]
    ext = [b for b in boites if b is not None] + cadres
    x0, y0 = min(b.x0 for b in ext), min(b.y0 for b in ext)
    x1, y1 = max(b.x1 for b in ext), max(b.y1 for b in ext)
    px, marge = 100 / 72, 6                       # même échelle que _image (100 points par pouce)
    w, h = int((x1 - x0) * px) + 2 * marge + 1, int((y1 - y0) * px) + 2 * marge + 1

    def boite(bs) -> tuple:
        return (min(b.x0 for b in bs), min(b.y0 for b in bs), max(b.x1 for b in bs), max(b.y1 for b in bs))

    teinte, teinte_barre, trouves = [couleur] * len(chemins), [couleur] * len(barres), {}
    for terme, c in termes:
        trouves[terme] = []
        for rangs in rangs_terme(formule, terme):
            bs = [boites[r] for r in rangs if boites[r] is not None]
            bx0, by0, bx1, by1 = boite(bs)
            dedans = [n for n, b in enumerate(cadres)
                      if bx0 <= (b.x0 + b.x1) / 2 <= bx1 and by0 <= (b.y0 + b.y1) / 2 <= by1]
            bx0, by0, bx1, by1 = boite(bs + [cadres[n] for n in dedans])
            if c is not None:
                for r in rangs:
                    teinte[r] = c
                for n in dedans:
                    teinte_barre[n] = c
            trouves[terme].append((marge + (bx0 - x0) * px, h - marge - (by1 - y0) * px,
                                   marge + (bx1 - x0) * px, h - marge - (by0 - y0) * px))
    fig = Figure(figsize=(w / 100, h / 100), dpi=100)
    place = Affine2D().translate(-x0, -y0).scale(px).translate(marge, marge)
    for chemin, c in list(zip(chemins, teinte)) + list(zip(barres, teinte_barre)):
        fig.add_artist(PathPatch(chemin, transform=place, facecolor=tuple(v / 255 for v in c), edgecolor="none"))
    tampon = io.BytesIO()
    fig.savefig(tampon, format="png", transparent=True, dpi=100)
    tampon.seek(0)
    im = Image.open(tampon)
    im.load()
    return im.convert("RGBA"), trouves
