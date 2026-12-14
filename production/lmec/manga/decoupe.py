#!/usr/bin/env python3
"""Découpe les personnages (Lina, Cubo, John) des planches fournies par JG (12/12/2026) en sprites détourés.

    python -m lmec.manga.decoupe          (depuis production/)

Sources : assets/personnages/manga/sources/{planche-sprites,fiche-personnages,planche-john,planche-john-enseignant,planche-marvette-presentatrice}.png
Sortie  : assets/personnages/manga/<nom>.png (fond transparent). Les dessins ne sont ni retouchés ni recolorés :
seul le fond papier est rendu transparent (remplissage depuis les bords, puis creux fermés de la couleur du fond).
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

DOSSIER = Path(__file__).resolve().parents[3] / "assets/personnages/manga"
FONDS = {"planche-sprites": (244, 241, 237), "fiche-personnages": (252, 246, 238), "planche-john": (248, 243, 238),
         "planche-john-enseignant": (246, 241, 235), "planche-marvette-presentatrice": (250, 247, 240)}   # couleur du papier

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
    # John, actuaire senior chez Actu-Basics Assurance (entreprise fictive), mentor de Lina ; planche de JG du 12/12/2026
    "john-neutre": ("planche-john", (240, 0, 560, 262), False, 150, 14),
    "john-surprise": ("planche-john", (608, 0, 928, 262), False, 150, 14),
    "john-joie": ("planche-john", (974, 0, 1294, 262), False, 150, 14),
    "john-gene": ("planche-john", (240, 262, 566, 520), False, 150, 14),
    "john-determine": ("planche-john", (607, 262, 933, 520), False, 150, 14),
    "john-reflechi": ("planche-john", (970, 262, 1292, 520), False, 150, 14),
    "john-explique": ("planche-john", (198, 522, 485, 1024), True, 600, 14),
    "john-tablette": ("planche-john", (505, 522, 735, 1024), True, 600, 14),
    "john-salue": ("planche-john", (807, 522, 1039, 1024), True, 600, 14),
    "john-attend": ("planche-john", (1108, 522, 1339, 1024), True, 600, 14),
    # John en enseignant, blouse claire (planche de JG du 14/12/2026) : « John peut aussi être un enseignant »,
    # à utiliser au besoin (salle de classe, tableau). Grand seuil de débris : retire les bords des voisins.
    "john-prof-salue": ("planche-john-enseignant", (0, 0, 335, 1000), True, 20000, 14),
    "john-prof-neutre": ("planche-john-enseignant", (318, 0, 556, 318), False, 1500, 14),
    "john-prof-surprise": ("planche-john-enseignant", (556, 0, 786, 318), False, 1500, 14),
    "john-prof-joie": ("planche-john-enseignant", (786, 0, 1014, 318), False, 1500, 14),
    "john-prof-reflechi": ("planche-john-enseignant", (1014, 0, 1275, 318), False, 1500, 14),
    "john-prof-determine": ("planche-john-enseignant", (1275, 0, 1536, 318), False, 1500, 14),
    "john-prof-presente": ("planche-john-enseignant", (312, 318, 682, 650), True, 1500, 14),
    "john-prof-montre": ("planche-john-enseignant", (682, 318, 1005, 650), True, 1500, 14),
    "john-prof-livre": ("planche-john-enseignant", (1005, 318, 1536, 650), True, 1500, 14),
    "john-prof-cahier": ("planche-john-enseignant", (283, 650, 574, 1000), True, 1500, 14),
    "john-prof-invite": ("planche-john-enseignant", (574, 650, 938, 1000), True, 1500, 14),
    "john-prof-pouce": ("planche-john-enseignant", (938, 650, 1219, 1000), True, 1500, 14),
    # Marvette, personnage récurrent (planches de JG du 14/12/2026), en présentatrice (chemisier bleu canard).
    # La planche « scientifique en blouse » sur papier (planche-marvette-labo.png) n'est pas découpée : sa blouse
    # blanche a la couleur du papier. Sa version transparente est découpée par SPRITES_ALPHA (plus bas).
    "marvette-pied": ("planche-marvette-presentatrice", (0, 0, 300, 1010), True, 20000, dict(tol=14, tol_creux=10)),
    "marvette-neutre": ("planche-marvette-presentatrice", (315, 0, 606, 338), True, 1500, dict(tol=14, tol_creux=4, creux_min=20, creux_max=300, graines="hgd")),
    "marvette-joie": ("planche-marvette-presentatrice", (606, 0, 883, 338), True, 1500, dict(tol=14, tol_creux=4, creux_min=20, creux_max=300, graines="hgd")),
    "marvette-reflechie": ("planche-marvette-presentatrice", (883, 0, 1146, 338), True, 1500, dict(tol=14, tol_creux=4, creux_min=20, creux_max=300, graines="hgd")),
    "marvette-surprise": ("planche-marvette-presentatrice", (1146, 0, 1410, 338), True, 1500, dict(tol=14, tol_creux=4, creux_min=20, creux_max=300, graines="hgd")),
    "marvette-presente": ("planche-marvette-presentatrice", (300, 338, 662, 676), True, 1500, dict(tol=14, tol_creux=4, creux_min=20, creux_max=300, graines="hgd")),
    "marvette-montre": ("planche-marvette-presentatrice", (662, 338, 965, 676), True, 1500, dict(tol=14, tol_creux=4, creux_min=20, creux_max=300, graines="hgd")),
    "marvette-livre": ("planche-marvette-presentatrice", (965, 338, 1290, 676), True, 1500, dict(tol=14, tol_creux=4, creux_min=20, creux_max=300, graines="hgd")),
    "marvette-ecoute": ("planche-marvette-presentatrice", (290, 676, 603, 1000), True, 1500, dict(tol=14, tol_creux=4, creux_min=20, creux_max=300, graines="hgd")),
    "marvette-ecrit": ("planche-marvette-presentatrice", (603, 676, 933, 1000), True, 1500, dict(tol=14, tol_creux=4, creux_min=20, creux_max=300, graines="hgd")),
    "marvette-pouce": ("planche-marvette-presentatrice", (933, 676, 1285, 1000), True, 1500, dict(tol=14, tol_creux=4, creux_min=20, creux_max=300, graines="hgd")),
}


def detourer(src: Image.Image, boite: tuple, creux: bool = False, debris: int = 150, tol: int = 30, tol_creux: int = 12, creux_min: int = 400,
             creux_max: int | None = None, creux_bords: float | None = None, graines: str = "hbgd") -> Image.Image:
    from scipy import ndimage   # outil hors ligne : scipy n'est requis que pour redécouper les planches
    a = np.array(src.crop(boite).convert("RGB")).astype(int)
    fond = np.array(FONDS[getattr(src, 'nom_planche', '')] if getattr(src, 'nom_planche', '') in FONDS else a[2, 2])
    proche = np.abs(a - fond).sum(2)
    lab, _ = ndimage.label(proche <= tol)
    # graines : bords d'où le papier est vidé (h haut, b bas, g gauche, d droite). Une blouse blanche presque de la
    # couleur du papier, coupée par le bas ou les côtés de la boîte, ne doit pas être vidée depuis ces bords.
    cotes = {"h": lab[0], "b": lab[-1], "g": lab[:, 0], "d": lab[:, -1]}
    bords = set(np.unique(np.concatenate([cotes[c] for c in graines]))) - {0}
    transparent = np.isin(lab, list(bords))
    lab_c, n = ndimage.label((proche <= tol_creux) & ~transparent)      # creux fermés (entre les jambes…)
    if creux and n:
        tailles = ndimage.sum(np.ones_like(lab_c), lab_c, range(1, n + 1))
        garder = [i + 1 for i, t in enumerate(tailles) if t >= creux_min and (creux_max is None or t <= creux_max)]
        if creux_bords is not None and garder:          # seulement les creux près des bords (entre bras et corps)
            cx = ndimage.center_of_mass(np.ones_like(lab_c), lab_c, garder)
            w = lab_c.shape[1]
            garder = [k for k, (_, x) in zip(garder, cx) if x < creux_bords * w or x > (1 - creux_bords) * w]
        transparent |= np.isin(lab_c, garder)
    opaque = ~transparent
    lab_o, n = ndimage.label(opaque)                                      # débris isolés
    if n > 1:
        tailles = ndimage.sum(np.ones_like(lab_o), lab_o, range(1, n + 1))
        opaque = np.isin(lab_o, [i + 1 for i, t in enumerate(tailles) if t >= debris])
    alpha = Image.fromarray((opaque * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.7))
    im = src.crop(boite).convert("RGBA")
    im.putalpha(alpha)
    return im.crop(im.getbbox())


def detourer_alpha(src: Image.Image, boite: tuple, part_min: float = 0.2) -> Image.Image:
    """Planche déjà sur fond transparent : seuil du canal alpha (le halo semi-transparent disparaît), puis seules les
    composantes d'au moins `part_min` de la plus grande sont gardées (les bords des voisins tombent)."""
    from scipy import ndimage
    im = src.crop(boite).convert("RGBA")
    a = np.array(im)
    opaque = a[:, :, 3] >= 128
    lab, n = ndimage.label(ndimage.binary_closing(opaque, iterations=2))
    if n > 1:
        tailles = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
        opaque &= np.isin(lab, [i + 1 for i, t in enumerate(tailles) if t >= part_min * tailles.max()])
    a[:, :, 3] = np.where(opaque, 255, 0).astype(np.uint8)
    im = Image.fromarray(a)
    im.putalpha(Image.fromarray(a[:, :, 3]).filter(ImageFilter.GaussianBlur(0.6)))
    return im.crop(Image.fromarray(a[:, :, 3]).getbbox())


# Planches sur fond transparent : nom : (planche, boîte). Marvette scientifique, version transparente de JG (14/12/2026).
SPRITES_ALPHA = {
    "marvette-labo-pied": ("planche-marvette-labo-transparente", (0, 0, 318, 1024)),
    "marvette-labo-neutre": ("planche-marvette-labo-transparente", (298, 0, 547, 430)),
    "marvette-labo-sourire": ("planche-marvette-labo-transparente", (547, 0, 789, 430)),
    "marvette-labo-joie": ("planche-marvette-labo-transparente", (789, 0, 1059, 430)),
    "marvette-labo-reflechie": ("planche-marvette-labo-transparente", (1059, 0, 1340, 430)),
    "marvette-labo-presente": ("planche-marvette-labo-transparente", (285, 440, 620, 970)),
    "marvette-labo-cahier": ("planche-marvette-labo-transparente", (620, 440, 912, 970)),
    "marvette-labo-fiole": ("planche-marvette-labo-transparente", (912, 440, 1330, 970)),
    # Andrea, scientifique aux cheveux bouclés, nouveau personnage (planche transparente de JG, 14/12/2026, DEC-076).
    # La pose avec un collègue de dos (en haut, 3e) n'est pas découpée.
    "andrea-pied": ("planche-andrea-labo-transparente", (0, 0, 279, 1086)),
    "andrea-cahier": ("planche-andrea-labo-transparente", (290, 0, 524, 380)),
    "andrea-microscope": ("planche-andrea-labo-transparente", (524, 0, 820, 380)),
    "andrea-tablette": ("planche-andrea-labo-transparente", (1150, 0, 1440, 380)),
    "andrea-presente": ("planche-andrea-labo-transparente", (277, 385, 540, 700)),
    "andrea-reflechie": ("planche-andrea-labo-transparente", (540, 385, 762, 700)),
    "andrea-surprise": ("planche-andrea-labo-transparente", (762, 385, 992, 700)),
    "andrea-rire": ("planche-andrea-labo-transparente", (992, 385, 1230, 700)),
    "andrea-perplexe": ("planche-andrea-labo-transparente", (250, 705, 470, 1086)),
    "andrea-pouce": ("planche-andrea-labo-transparente", (470, 705, 712, 1086)),
    "andrea-montre": ("planche-andrea-labo-transparente", (712, 705, 980, 1086)),
    "andrea-salue": ("planche-andrea-labo-transparente", (953, 705, 1230, 1086)),
}


def sans_de(im: Image.Image) -> Image.Image:
    """Retire les composantes isolées situées entièrement dans le quart droit (le dé lancé)."""
    from scipy import ndimage   # outil hors ligne : scipy n'est requis que pour redécouper les planches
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
        nommes = options.pop() if options and isinstance(options[-1], dict) else {}
        im = detourer(planches[planche], boite, *options, **nommes)
        im.save(DOSSIER / f"{nom}.png", optimize=True)
        print(nom)
        if nom == "lina-lance":       # variante sans le dé en vol : la vidéo l'anime elle-même
            sans_de(im).save(DOSSIER / "lina-lance-sans-de.png", optimize=True)
    for nom, (planche, boite) in SPRITES_ALPHA.items():
        detourer_alpha(Image.open(DOSSIER / "sources" / f"{planche}.png"), boite).save(DOSSIER / f"{nom}.png", optimize=True)
        print(nom)


# ---------------------------------------------------------------- illustrations d'objets et de décors
# Planches créées par JG avec ChatGPT (règle du 12/12/2026), dans assets/illustrations/manga/sources/.
# Objets : repérés automatiquement (taches d'encre sur le papier), rangés par ligne puis de gauche à droite.
ILLUSTRATIONS = Path(__file__).resolve().parents[3] / "assets/illustrations/manga"
OBJETS = {
    "objets-hasard": ["de", "pieces", "urne", "cartes", "roue", "sac-billes", "gobelet-des", "sablier"],
    "objets-quotidien": ["panier-mangues", "moto-taxi", "taxi-collectif", "smartphone",
                         "ballon", "parapluie", "cacaoyer", "tirelire"],
    "objets-assurance": ["dossier", "contrat", "maison", "voiture",
                         "centre-sante", "test-medical", "calculatrice", "tablette-graphique"],
    # Parcours statistique, vidéo 1 (images de JG du 12/12/2026, une par planche)
    "objet-thermometre": ["thermometre"],
    "objet-fiche-satisfaction": ["fiche-satisfaction"],
    "objet-dossiers-sinistres": ["dossiers-sinistres"],
    # Parcours statistique, vidéo 3 (images de JG du 12/12/2026, une par planche)
    "objet-questionnaires": ["questionnaires"],
    "objet-pese-personne": ["pese-personne"],
    # Parcours statistique, vidéo 4
    "objet-pot-karite": ["pot-karite"],
    "objet-jerrican": ["jerrican"],
    "objet-carnet-comptes": ["carnet-comptes"],
    "objet-liasse-billets": ["liasse-billets"],
    "objet-journal": ["journal"],
    "objet-loupe": ["loupe"],
    "objet-dossier-cadenas": ["dossier-cadenas"],
    "objet-chronometre": ["chronometre"],
    "objet-toise": ["toise"],
    # Parcours statistique, vidéo 2 (images de JG du 12/12/2026)
    "objet-detecteur-fumee": ["detecteur-fumee"],
    "objet-enveloppe-scellee": ["enveloppe-scellee"],
}
AVEC_CREUX = {"chronometre"}   # boucle du cordon : creux fermé à vider
DECORS = {"decors-1": ["arret-bus", "salle-de-classe", "bureau-assurance", "marche", "bibliotheque", "terrain-foot"]}   # ordre de lecture de la planche (corrigé le 12/12 : les 4 premiers noms étaient permutés)
# Décors fournis seuls, en pleine image (sans cadre) : copiés tels quels.
DECORS_SEULS = {"decor-gare-routiere": "gare-routiere",
                "decor-kiosque-journaux": "kiosque-journaux",
                "decor-rue-ecole": "rue-ecole",
                "decor-bureau-executif": "bureau-executif"}


def boites_objets(src: Image.Image, n: int, marge: int = 6) -> list[tuple]:
    """Boîtes des n plus grands objets de la planche, sans les boîtes contenues dans une autre."""
    from scipy import ndimage   # outil hors ligne : scipy n'est requis que pour redécouper les planches
    a = np.array(src.convert("RGB")).astype(int)
    encre = ndimage.binary_fill_holes(ndimage.binary_dilation(np.abs(a - a[3, 3]).sum(2) > 30, iterations=marge))
    lab, _ = ndimage.label(encre)
    boites = [(s[1].start, s[0].start, s[1].stop, s[0].stop) for s in ndimage.find_objects(lab)]
    boites = sorted(boites, key=lambda b: (b[2] - b[0]) * (b[3] - b[1]), reverse=True)[:n]
    if len(boites) != n:
        raise ValueError(f"{len(boites)} objets trouvés au lieu de {n}")
    haut = sorted(b[1] for b in boites)
    seuil = (haut[0] + haut[-1]) / 2
    return sorted(boites, key=lambda b: (b[1] > seuil, b[0]))


def boites_decors(src: Image.Image, n: int, retrait: int = 6) -> list[tuple]:
    """Cases rectangulaires des décors (cadre d'encre), rognées à l'intérieur du cadre."""
    return [(x0 + retrait, y0 + retrait, x1 - retrait, y1 - retrait) for x0, y0, x1, y1 in boites_objets(src, n, marge=2)]


def boite_tout(src: Image.Image, seuil: int = 30, marge: int = 4) -> tuple:
    """Boîte de tout ce qui n'est pas le fond : une planche à un seul objet fait de plusieurs morceaux (pile de
    feuilles, enveloppes et stylo) reste entière."""
    a = np.array(src.convert("RGB")).astype(int)
    ys, xs = np.nonzero(np.abs(a - a[3, 3]).sum(2) > seuil)
    return (max(0, xs.min() - marge), max(0, ys.min() - marge), min(src.width, xs.max() + 1 + marge),
            min(src.height, ys.max() + 1 + marge))


def illustrations() -> None:
    (ILLUSTRATIONS / "objets").mkdir(parents=True, exist_ok=True)
    (ILLUSTRATIONS / "decors").mkdir(parents=True, exist_ok=True)
    for planche, noms in OBJETS.items():
        src = Image.open(ILLUSTRATIONS / "sources" / f"{planche}.png")
        # planche à un seul objet : tout ce qui n'est pas le fond (les trois premières, découpées avant, gardent
        # leur découpe d'origine)
        entiere = len(noms) == 1 and planche not in ("objet-thermometre", "objet-fiche-satisfaction", "objet-dossiers-sinistres")
        boites = [boite_tout(src)] if entiere else boites_objets(src, len(noms))
        for nom, b in zip(noms, boites):
            b = (max(0, b[0] - 4), max(0, b[1] - 4), min(src.width, b[2] + 4), min(src.height, b[3] + 4))
            detourer(src, b, nom in AVEC_CREUX, 300, 18).save(ILLUSTRATIONS / "objets" / f"{nom}.png", optimize=True)
            print(nom)
    for planche, noms in DECORS.items():
        src = Image.open(ILLUSTRATIONS / "sources" / f"{planche}.png").convert("RGB")
        for nom, b in zip(noms, boites_decors(src, len(noms))):
            src.crop(b).save(ILLUSTRATIONS / "decors" / f"{nom}.png", optimize=True)
            print(nom)
    for planche, nom in DECORS_SEULS.items():
        Image.open(ILLUSTRATIONS / "sources" / f"{planche}.png").convert("RGB").save(
            ILLUSTRATIONS / "decors" / f"{nom}.png", optimize=True)
        print(nom)


# ---------------------------------------------------------------- expressions (amélioration 4, 13/12/2026)
# Planches ChatGPT de JG : 4 états d'un même dessin, de gauche à droite (bouche fermée, entrouverte, « a »,
# yeux fermés). Le premier devient le personnage `<nom>`, les autres ses variantes `<nom>--parle`, `--a`,
# `--cligne`, toutes sur la même toile et calées au pixel près sur le premier (corrélation des contours).
EXPRESSIONS = {"expressions-lina": ("lina-buste", ["", "parle", "a", "cligne"]),
               "expressions-cubo": ("cubo-face", ["", "parle", "a", "cligne"]),
               "expressions-john": ("john-presente", ["", "parle", "a", None])}   # 4e = clin d'œil : écarté


def _calage(ref: np.ndarray, im: np.ndarray, rayon: int = 12) -> tuple[int, int]:
    """Décalage (dx, dy) qui superpose au mieux l'opacité de im sur celle de ref."""
    best, arg = None, (0, 0)
    h, w = ref.shape
    for dy in range(-rayon, rayon + 1):
        for dx in range(-rayon, rayon + 1):
            a = ref[max(0, dy):h + min(0, dy), max(0, dx):w + min(0, dx)]
            b = im[max(0, -dy):h + min(0, -dy), max(0, -dx):w + min(0, -dx)]
            e = np.abs(a - b).mean()
            if best is None or e < best:
                best, arg = e, (dx, dy)
    return arg


def expressions() -> None:
    for planche, (nom, etats) in EXPRESSIONS.items():
        src = Image.open(DOSSIER / "sources" / f"{planche}.png").convert("RGB")
        boites = sorted(boites_objets(src, 4), key=lambda b: b[0])
        # Cubo : sa face est blanche comme le papier, ses creux restent pleins (comme ses autres dessins)
        creux = not nom.startswith("cubo")
        ims = [detourer(src, (b[0] - 6, b[1] - 6, b[2] + 6, b[3] + 6), creux, 300, 18) for b in boites]
        W, H = max(i.width for i in ims) + 40, max(i.height for i in ims) + 40
        toiles = []
        for im in ims:                                  # pieds (bas) et centre alignés d'abord
            t = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            t.alpha_composite(im, ((W - im.width) // 2, H - 20 - im.height))
            toiles.append(t)
        ref = np.asarray(toiles[0])[..., 3].astype(np.float32) / 255
        for t, etat in zip(toiles, etats):
            if etat is None:
                continue
            if etat:
                dx, dy = _calage(ref, np.asarray(t)[..., 3].astype(np.float32) / 255)
                t2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                t2.alpha_composite(t, (dx, dy)) if dx >= 0 and dy >= 0 else t2.paste(t, (dx, dy), t)
                t = t2
            t.save(DOSSIER / (f"{nom}--{etat}.png" if etat else f"{nom}.png"), optimize=True)
            print(nom, etat or "base")


if __name__ == "__main__":
    main()
    illustrations()
    expressions()
