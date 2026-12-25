"""Types de page manga pour la statistique descriptive (Parcours statistique, vidéos 1 et 2).

    tableau    table de données construite ligne par ligne ; surlignage d'une ligne, d'une colonne ou d'une cellule ;
               somme d'une colonne
    ensembles  disques emboîtés (population cible, couverte, échantillon) ; points-unités, échantillon qui s'allume
    tri        cartes-variables qui volent vers leur case (nominale, ordinale, discrète, continue…)
    escalier   marches qui montent : chaque marche ajoute une opération permise et un résumé
    regles     règles graduées alignées (°C, °F, K…) : un même repère lu sur plusieurs échelles, rapports affichés
    codage     deux codages d'une échelle ordinale : moyennes qui s'inversent, médianes qui gardent leur ordre
    qcm        question à choix multiples : pause, mauvaises réponses barrées une à une, bonne réponse entourée

Mêmes conventions que pages.py : textes {fr, en} ou neutres, instants `a: [réplique, fraction]`. Tous les nombres
calculés par une page (moyennes, médianes, sommes) le sont ici, jamais saisis à la main dans la fiche.
"""
from __future__ import annotations

import math
import random
import statistics

from PIL import Image, ImageDraw

from . import effets
from . import encre as E
from .pages import (DEPOT, G, LIBELLES, M, T_BAS, PageInvalide, _lignes_calcul, bandeau_element, bulle, carte_formule,
                    centre, clip, ease, formule, perso, ref, tr, vivant)
from .scene import Case, Element, Plan, L, H

BLANC = (255, 255, 255)


def nombre(x: float, lg: str, decimales: int = 2) -> str:
    """Nombre au format de la langue : virgule en français, point en anglais ; zéros inutiles retirés."""
    s = f"{x:.{decimales}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", "{,}") if lg == "fr" else s


def _texte(texte: str, taille: int, couleur=E.ENCRE, police_nom: str = "bulle") -> Image.Image:
    f = E.police(police_nom, taille * E.SS)
    x0, y0, x1, y1 = f.getbbox(texte)
    im = Image.new("RGBA", (x1 - x0 + 8 * E.SS, y1 - y0 + 8 * E.SS), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 * E.SS - x0, 4 * E.SS - y0), texte, font=f, fill=couleur)
    return E.reduire(im)


def _cadre(w: int, h: int, couleur, epaisseur: int = 8, fond=None, rayon: int = 14) -> Image.Image:
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([epaisseur // 2, epaisseur // 2, w - 1 - epaisseur // 2, h - 1 - epaisseur // 2],
                                         radius=rayon, outline=couleur + (255,), width=epaisseur,
                                         fill=(fond + (90,)) if fond else None)
    return im


def _titre(p: Plan, d: dict, lg: str, defaut: str = "", fond=E.ENCRE, encre=BLANC) -> int:
    """Bandeau facultatif ; renvoie le haut de la zone utile."""
    texte = tr(d.get("titre", defaut), lg)
    if not texte:
        return M
    p.elements.append(bandeau_element(texte, fond=fond, encre=encre, sous_titre=tr(d.get("sous_titre", ""), lg)))
    return T_BAS + G


# ---------------------------------------------------------------- tableau
def _grille(colonnes: list[str], lignes: list[list[str]], largeurs: list[int], h_ligne: int, taille: int):
    """Image de la table complète + rectangles (en pixels, relatifs à l'image) de chaque ligne et colonne."""
    w = sum(largeurs) + 8
    h = h_ligne * (len(lignes) + 1) + 8
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w - 1, h - 1], fill=BLANC + (255,), outline=E.ENCRE + (255,), width=6)
    d.rectangle([3, 3, w - 4, h_ligne + 4], fill=E.ENCRE + (255,))
    xs = [4]
    for lw in largeurs:
        xs.append(xs[-1] + lw)
    for k in range(1, len(largeurs)):
        d.line([(xs[k], 4), (xs[k], h - 4)], fill=E.ENCRE + (255,), width=3)
    for r in range(1, len(lignes) + 1):
        d.line([(4, 4 + r * h_ligne), (w - 4, 4 + r * h_ligne)], fill=E.ENCRE + (255,), width=3)
    for c, nom in enumerate(colonnes):
        t = _texte(nom, int(taille * 0.9), BLANC)
        im.alpha_composite(t, (int(xs[c] + (largeurs[c] - t.width) / 2), int(4 + (h_ligne - t.height) / 2)))
    cellules = {}
    for r, ligne in enumerate(lignes):
        for c, val in enumerate(ligne):
            y = 4 + (r + 1) * h_ligne
            cellules[(r, c)] = (xs[c], y, xs[c + 1], y + h_ligne)
    return im, xs, cellules


def page_tableau(d: dict, lg: str) -> Plan:
    """Table de données qui se construit ligne par ligne (réplique 0), puis surlignages (`surligne`) et somme d'une
    colonne (`somme`). Champs : colonnes, lignes ; facultatifs : titre, surligne [{ligne|colonne|cellule, etiquette, a}],
    somme {colonne, tex, a}, bulle, a_bulle, cartouche, perso.
    Exercice (DEC-058) : `reponses` = indices des colonnes à compléter. Tout l'énoncé (toutes les lignes, colonnes
    de réponse vides) s'affiche pendant la réplique 0 ; chaque cellule de réponse se remplit ensuite, ligne par ligne,
    pendant la correction (`a_reponses` {ligne: [réplique, fraction]}, par défaut réplique 1 répartie sur les lignes).
    `pause` (secondes, facultatif) : silence avec compte à rebours après l'énoncé (réplique 0)."""
    pause = float(d.get("pause", 0))
    p = Plan(tr(d["voix"], lg), pauses={0: pause} if pause else {})
    haut = _titre(p, d, lg)
    colonnes = [tr(c, lg) for c in d["colonnes"]]
    lignes = [[str(tr(v, lg)) for v in ligne] for ligne in d["lignes"]]
    if any(len(l) != len(colonnes) for l in lignes):
        raise PageInvalide("tableau : chaque ligne doit avoir autant de cellules que de colonnes")
    A = (M, haut, 1480, H - M)
    B = (1480 + G, haut, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0)), Case(B, (-1, 0.2), trame=True)]
    taille = int(d.get("taille", 44))
    zone_w = A[2] - A[0] - 80
    h_ligne = min(96, int((A[3] - A[1] - (200 if d.get("cartouche") or d.get("somme") else 80)) / (len(lignes) + 1)))
    besoins = [max(_texte(colonnes[c], int(taille * 0.9)).width,
                   max(_texte(l[c], taille).width for l in lignes)) + 50 for c in range(len(colonnes))]
    k = min(1.0, zone_w / sum(besoins))
    largeurs = [int(b * k) for b in besoins]
    grille, xs, cellules = _grille(colonnes, lignes, largeurs, h_ligne, taille)
    x0 = centre(A)[0] - grille.width / 2
    # étiquettes de ligne ou de cellule : à droite du tableau ; s'il manque la place, le tableau se décale à gauche
    # plutôt que de laisser l'étiquette masquer la ligne suivante
    larg_et = [bulle(tr(s["etiquette"], lg), 40, 320, queue=None).width for s in d.get("surligne", [])
               if s.get("etiquette") and ("ligne" in s or "cellule" in s)]
    if larg_et and x0 + grille.width + 36 + max(larg_et) >= A[2] - 20:
        x0 = max(A[0] + 40, A[2] - 24 - max(larg_et) - 36 - grille.width)
    y0 = A[1] + 40
    # en-tête puis lignes, une à une, pendant la réplique 0
    entete = grille.crop((0, 0, grille.width, h_ligne + 8))
    p.elements.append(Element(entete, (x0 + grille.width / 2, y0 + entete.height / 2), (-1, 0.15), "balayage", 0.4))
    n = len(lignes)
    reponses = {int(c) for c in d.get("reponses", [])}
    if any(not 0 <= c < len(colonnes) for c in reponses):
        raise PageInvalide("tableau : colonne de réponse inconnue")
    for r in range(n):
        bx0, by0, bx1, by1 = 0, 4 + (r + 1) * h_ligne, grille.width, 4 + (r + 2) * h_ligne + 4
        bande = grille.crop((bx0, by0, bx1, min(grille.height, by1)))
        dl = ImageDraw.Draw(bande)
        differes = []                            # cellules de réponse : dessinées après (au-dessus de) leur ligne
        for c, val in enumerate(lignes[r]):
            t = _texte(val, taille)
            cx0 = xs[c]
            if c in reponses:                    # cellule de réponse : vide dans l'énoncé, remplie à la correction
                rep = Image.new("RGBA", (int(largeurs[c]), int(h_ligne)), (0, 0, 0, 0))
                rep.alpha_composite(t, (int((largeurs[c] - t.width) / 2), int((h_ligne - t.height) / 2)))
                ar = d.get("a_reponses") if isinstance(d.get("a_reponses"), dict) else {}
                defaut = (min(1, len(p.repliques) - 1), (0.1 + 0.8 * r / max(1, n)) if len(p.repliques) > 1 else 0.9)
                differes.append(Element(rep, (x0 + cx0 + largeurs[c] / 2, y0 + by0 + h_ligne / 2),
                                        ref(ar.get(r), defaut), "pop", 0.25, son="pop"))
                continue
            bande.alpha_composite(t, (int(cx0 + (largeurs[c] - t.width) / 2), int((h_ligne - t.height) / 2)))
        dl.line([(0, 0), (0, bande.height)], fill=E.ENCRE + (255,), width=6)
        dl.line([(bande.width - 1, 0), (bande.width - 1, bande.height)], fill=E.ENCRE + (255,), width=6)
        if r == n - 1:
            dl.line([(0, bande.height - 4), (bande.width, bande.height - 4)], fill=E.ENCRE + (255,), width=6)
        a = ref((d.get("a_lignes") or {}).get(r) if isinstance(d.get("a_lignes"), dict) else None, (0, 0.1 + 0.8 * r / max(1, n)))
        p.elements.append(Element(bande, (x0 + bande.width / 2, y0 + by0 + bande.height / 2), a, "glisse", 0.3))
        p.elements.extend(differes)
    bas_table = y0 + grille.height
    for s in d.get("surligne", []):
        couleur = E.ALERTE if s.get("couleur") == "alerte" else E.OR
        if "ligne" in s:
            r = int(s["ligne"])
            rx0, ry0, rx1, ry1 = 0, cellules[(r, 0)][1], grille.width, cellules[(r, 0)][3]
        elif "colonne" in s:
            c = int(s["colonne"])
            rx0, ry0, rx1, ry1 = xs[c], 0, xs[c + 1], grille.height
        elif "cellule" in s:
            rx0, ry0, rx1, ry1 = cellules[tuple(int(v) for v in s["cellule"])]
        else:
            raise PageInvalide("tableau : surligne attend ligne, colonne ou cellule")
        cadre = _cadre(int(rx1 - rx0 + 24), int(ry1 - ry0 + 24), couleur, 9, fond=couleur)
        cx, cy = x0 + (rx0 + rx1) / 2, y0 + (ry0 + ry1) / 2
        t = ref(s.get("a"), (1, 0.0))
        p.elements.append(Element(cadre, (cx, cy), t, "pop", 0.25, fin=ref(s["fin"], (0, 0)) if s.get("fin") else None,
                                  son="pop"))
        if s.get("etiquette"):
            et = bulle(tr(s["etiquette"], lg), 40, 320, queue=None)
            ey = (y0 - 10 - et.height / 2) if "colonne" in s and y0 - et.height > A[1] else min(cy + (ry1 - ry0) / 2 + et.height / 2 + 14, A[3] - et.height / 2 - 10)
            if "ligne" in s or "cellule" in s:
                ey = min(cy + (ry1 - ry0) / 2 + et.height / 2 + 18, A[3] - et.height / 2 - 10)
            ex = min(max(cx, A[0] + et.width / 2 + 20), A[2] - et.width / 2 - 20)
            droite = x0 + grille.width + 36 + et.width / 2
            if ("ligne" in s or "cellule" in s) and droite + et.width / 2 < A[2] - 20:
                ex, ey = droite, cy  # à droite du tableau, sans masquer la ligne suivante
            p.elements.append(Element(et, (ex, ey), (t[0], t[1] + 0.1), "pop", 0.25,
                                      fin=ref(s["fin"], (0, 0)) if s.get("fin") else None))
    if d.get("somme"):
        s = d["somme"]
        c = int(s["colonne"])
        carte = carte_formule(tr(s["tex"], lg), 900, 150, 70, surligne=True)
        cx = min(max(x0 + (xs[c] + xs[c + 1]) / 2, A[0] + carte.width / 2 + 20), A[2] - carte.width / 2 - 20)
        p.elements.append(Element(carte, (cx, min(bas_table + 30 + carte.height / 2, A[3] - carte.height / 2 - 10)),
                                  ref(s.get("a"), (len(p.repliques) - 1, 0.3)), "tampon", 0.25, son="tadam"))
    if d.get("cartouche"):
        cart = E.cartouche(tr(d["cartouche"], lg), 44, A[2] - A[0] - 140)
        p.elements.append(Element(cart, (centre(A)[0], A[3] - cart.height / 2 - 20),
                                  ref(d.get("a_cartouche"), (len(p.repliques) - 1, 0.0)), "glisse"))
    nom = d.get("perso", "cubo-tableau")
    p.elements.append(Element(vivant(nom, 330), (centre(B)[0], B[3] - 175), (-1, 0.3), "glisse", clip=clip(B)))
    n_pause = int(pause)
    for i in range(n_pause):                     # compte à rebours : n, …, 1, une seconde chacun
        p.elements.append(Element(E.sfx(str(n_pause - i), 200, couleur=E.OR, angle=0), (centre(B)[0], B[1] + 180),
                                  (0, 1.0, 0.1 + i), "pop", 0.2, fin=(0, 1.0, 0.95 + i), son="tic"))
    if d.get("bulle"):
        p.elements.append(Element(bulle(tr(d["bulle"], lg), 46, 300, queue=(0.5, 1.15)), (centre(B)[0], B[1] + 150),
                                  ref(d.get("a_bulle"), (0, 0.7)), "pop", son="pop"))
    return p


# ---------------------------------------------------------------- ensembles
def page_ensembles(d: dict, lg: str) -> Plan:
    """Disques emboîtés, du plus grand au plus petit (`disques`: [{etiquette, a}]) remplis de points-unités (`points`) ;
    `echantillon` points du plus petit disque s'allument en or ; `exclus` : les points hors du 2e disque pâlissent
    (erreur de couverture). Facultatifs : titre, zoom {etiquette, a} (un point grossi), bulle, cartouche."""
    p = Plan(tr(d["voix"], lg))
    haut = _titre(p, d, lg)
    A = (M, haut, 1440, H - M)
    B = (1440 + G, haut, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0)), Case(B, (-1, 0.2), trame=True)]
    disques = d["disques"]
    if not 1 <= len(disques) <= 4:
        raise PageInvalide("ensembles : de 1 à 4 disques")
    bas = A[3] - (150 if d.get("cartouche") else 40)
    cx, cy = (A[0] + A[2]) / 2, (A[1] + bas) / 2 + 20
    rx0, ry0 = (A[2] - A[0]) / 2 - 60, (bas - A[1]) / 2 - 40
    couleurs = [E.ENCRE, E.BLEU, E.OR, E.ALERTE]
    geo = []
    for i, dq in enumerate(disques):
        k = 1 - 0.27 * i
        rx, ry = rx0 * k, ry0 * k
        gx = cx - (rx0 - rx) * 0.55            # disques intérieurs décalés vers la gauche : place pour l'étiquette
        geo.append((gx, cy + (ry0 - ry) * 0.25, rx, ry))
        im = Image.new("RGBA", (int(2 * rx) + 12, int(2 * ry) + 12), (0, 0, 0, 0))
        ImageDraw.Draw(im).ellipse([6, 6, 2 * rx + 6, 2 * ry + 6], outline=couleurs[i] + (255,), width=8,
                                    fill=(couleurs[i] + (28,)))
        t = ref(dq.get("a"), (-1, 0.2) if i == 0 else (min(i, len(p.repliques) - 1), 0.0))
        p.elements.append(Element(im, (geo[-1][0], geo[-1][1]), t, "pop", 0.35, clip=clip(A)))
        et = _texte(tr(dq["etiquette"], lg), 40, couleurs[i] if i else E.ENCRE)
        ex = geo[-1][0] + rx - et.width / 2 - 30 if i else geo[-1][0]
        ey = geo[-1][1] - ry + et.height / 2 + 14
        p.elements.append(Element(et, (ex, ey), (t[0], t[1] + 0.05), "fondu", 0.3, clip=clip(A)))
    rnd = random.Random(int(d.get("graine", 7)))
    gx, gy, rx, ry = geo[0]
    pts = []
    while len(pts) < int(d.get("points", 60)):
        u, v = rnd.uniform(-1, 1), rnd.uniform(-1, 1)
        if u * u + v * v < 0.82 and not (abs((gx + u * rx - geo[0][0])) < 10 and v * ry < -ry + 60):
            pts.append((gx + u * rx, gy + v * ry))

    def dedans(pt, g):
        return ((pt[0] - g[0]) / g[2]) ** 2 + ((pt[1] - g[1]) / g[3]) ** 2 < 0.85
    interieur = [pt for pt in pts if dedans(pt, geo[-1])]
    n_ech = int(d.get("echantillon", 0))
    if n_ech > len(interieur):
        raise PageInvalide(f"ensembles : {n_ech} points d'échantillon demandés, {len(interieur)} disponibles")
    choisis = set(rnd.sample(range(len(interieur)), n_ech)) if n_ech else set()
    t_ech = ref(d.get("a_echantillon"), (len(p.repliques) - 1, 0.2))
    t_exc = ref(d.get("a_exclus"), (len(p.repliques) - 1, 0.2)) if d.get("exclus") else None
    for j, pt in enumerate(pts):
        allume = pt in interieur and interieur.index(pt) in choisis
        exclu = t_exc is not None and len(geo) > 1 and not dedans(pt, geo[1])

        def sprite(u, j=j, allume=allume, exclu=exclu):
            t = p.instant((-1, 0.4)) + u
            r = 11
            im = Image.new("RGBA", (2 * r + 6, 2 * r + 6), (0, 0, 0, 0))
            dd = ImageDraw.Draw(im)
            if allume and t >= p.instant(t_ech):
                dd.ellipse([0, 0, 2 * r + 5, 2 * r + 5], fill=E.OR + (255,), outline=E.ENCRE + (255,), width=3)
            elif exclu and t >= p.instant(t_exc):
                dd.ellipse([3, 3, 2 * r + 3, 2 * r + 3], fill=E.GRIS + (110,))
            else:
                dd.ellipse([3, 3, 2 * r + 3, 2 * r + 3], fill=E.ENCRE + (230,))
            return im
        p.elements.append(Element(sprite, pt, (-1, 0.4 + 0.01 * j), "pop", 0.2, clip=clip(A)))
    if n_ech:
        p.elements.append(Element(carte_formule(f"n={n_ech}", 260, 120, 70, surligne=True), (A[2] - 170, A[3] - 90 - (110 if d.get("cartouche") else 0)),
                                  (t_ech[0], t_ech[1] + 0.1), "tampon", 0.22, son="tampon"))
    if d.get("cartouche"):
        cart = E.cartouche(tr(d["cartouche"], lg), 44, A[2] - A[0] - 140)
        p.elements.append(Element(cart, (centre(A)[0], A[3] - cart.height / 2 - 18),
                                  ref(d.get("a_cartouche"), (len(p.repliques) - 1, 0.5)), "glisse"))
    p.elements.append(Element(vivant(d.get("perso", "cubo-montre"), 330), (centre(B)[0], B[3] - 175), (-1, 0.3),
                              "glisse", clip=clip(B)))
    if d.get("bulle"):
        p.elements.append(Element(bulle(tr(d["bulle"], lg), 46, 300, queue=(0.5, 1.15)), (centre(B)[0], B[1] + 150),
                                  ref(d.get("a_bulle"), (len(p.repliques) - 1, 0.6)), "pop", son="pop"))
    return p


# ---------------------------------------------------------------- tri
def page_tri(d: dict, lg: str) -> Plan:
    """Cartes qui volent du bas de la page vers leur case. Champs : cases [{fr,en}] (2 à 4), cartes
    [{texte, case, a}] ; facultatifs : titre, bulle, a_bulle, perso. Par défaut, les cartes partent l'une après
    l'autre, réparties sur toutes les répliques.
    Exercice (DEC-058) : `enonce: true` pose d'abord toutes les cartes en attente sous les cases (énoncé complet,
    dès `a_enonce`, par défaut réplique 0 ; ou `a_enonce` de chaque carte), puis chacune vole vers sa case à son `a`.
    `hauteur_case` (470 px par défaut) : la réduire laisse la place à une troisième rangée de cartes en attente."""
    p = Plan(tr(d["voix"], lg))
    haut = _titre(p, d, lg)
    cases = [tr(c, lg) for c in d["cases"]]
    if not 2 <= len(cases) <= 4:
        raise PageInvalide("tri : de 2 à 4 cases")
    A = (M, haut, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0))]
    n = len(cases)
    largeur = (A[2] - A[0] - 80 - (n - 1) * 30) / n
    haut_case = int(d.get("hauteur_case", 470))
    boites = []
    for i, nom in enumerate(cases):
        x = A[0] + 40 + i * (largeur + 30)
        boites.append((x, A[1] + 40, x + largeur, A[1] + 40 + haut_case))
        im = _cadre(int(largeur), haut_case, [E.BLEU, E.OR, E.ALERTE, E.ENCRE][i % 4], 9, fond=None, rayon=26)
        et = E.cartouche(nom, 40, int(largeur) - 60)
        im.alpha_composite(et, (int((largeur - et.width) / 2), 18))
        p.elements.append(Element(im, centre(boites[-1]), (-1, 0.1 + 0.1 * i), "pop", 0.3))
    cartes = d["cartes"]
    par_case = {i: 0 for i in range(n)}
    depart = (L / 2 - 200, H - M - 120)
    total = len(cartes)
    enonce = bool(d.get("enonce"))
    if enonce and total > 6:
        raise PageInvalide("tri : au plus 6 cartes avec enonce")
    zone_y0 = A[1] + 40 + haut_case + 30            # zone d'attente : sous les cases, à gauche du personnage
    larg_att = (A[2] - A[0] - 420 - 40) / 2
    # avec enonce, une carte doit tenir dans sa colonne d'attente (deux colonnes) comme dans sa case
    w_carte = int(min(largeur - 70, larg_att - 90)) if enonce else int(largeur) - 70   # cartouche : texte + 72 px
    h_att = max(E.cartouche(tr(c["texte"], lg), 38, w_carte, fond=BLANC).height for c in cartes) + 12
    premier = None                                  # première carte corrigée : la bulle « pause » s'efface alors
    for j, c in enumerate(cartes):
        i = int(c["case"])
        if not 0 <= i < n:
            raise PageInvalide(f"tri : case {i} inexistante")
        k = par_case[i]
        par_case[i] += 1
        carte = E.cartouche(tr(c["texte"], lg), 38, w_carte, fond=BLANC)
        bx = centre(boites[i])[0]
        by = boites[i][1] + 130 + k * (carte.height + 14) + carte.height / 2
        nr = len(p.repliques)
        t = ref(c.get("a"), (min(nr - 1, int(j * nr / total)), (j * nr / total) % 1))

        dep = depart
        if enonce:
            dep = (A[0] + 20 + larg_att * (j % 2 + 0.5), zone_y0 + (j // 2) * h_att + h_att / 2)
            premier = t if premier is None or tuple(t[:2]) < tuple(premier[:2]) else premier
            te = ref(c.get("a_enonce", d.get("a_enonce")), (0, min(0.9, 0.3 + 0.1 * j)))
            p.elements.append(Element(carte, dep, te, "pop", 0.2, fin=t))

        def pos(u, bx=bx, by=by, dep=dep):
            q = ease(u / 0.7)
            return (dep[0] + (bx - dep[0]) * q, dep[1] + (by - dep[1]) * q - math.sin(q * math.pi) * 160)
        p.elements.append(Element(carte, pos, t, "aucun" if enonce else "pop", 0.0 if enonce else 0.2, son="pop"))
    p.elements.append(Element(vivant(d.get("perso", "lina-reflechie"), 300), (A[2] - 180, A[3] - 155), (-1, 0.3), "glisse",
                              clip=clip(A)))
    if d.get("bulle"):
        t_b = ref(d.get("a_bulle"), (len(p.repliques) - 1, 0.4))
        # bulle « pause » : posée pendant l'énoncé, effacée à la première réponse. Une bulle qui arrive
        # après la première réponse est une conclusion : elle reste à sa place habituelle.
        pause = enonce and premier is not None and tuple(t_b[:2]) < tuple(premier[:2])
        b = bulle(tr(d["bulle"], lg), 44, 300 if pause else 360, queue=(0.5, 1.15) if pause else (0.85, 1.2))
        pos_b = (A[2] - 190, A[3] - 300 - b.height / 2) if pause else (A[2] - 520, A[3] - 260)
        p.elements.append(Element(b, pos_b, t_b, "pop", son="pop", fin=premier if pause else None))
    return p


# ---------------------------------------------------------------- escalier
def page_escalier(d: dict, lg: str) -> Plan:
    """Marches de gauche à droite, chacune plus haute : nom, opération ajoutée (formule), résumé permis.
    Champs : marches [{nom, operation, resume, a}] ; facultatifs : titre, bulle. Par défaut, la marche i apparaît
    sur la réplique i+1 (la réplique 0 présente l'escalier)."""
    p = Plan(tr(d["voix"], lg))
    haut = _titre(p, d, lg)
    A = (M, haut, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0))]
    marches = d["marches"]
    n = len(marches)
    larg = (A[2] - A[0] - 360) / n
    base = 190
    pas_h = (A[3] - A[1] - 260 - base) / max(1, n - 1)
    couleurs = [E.GRIS, E.BLEU, E.OR, E.ALERTE]
    for i, m in enumerate(marches):
        x0 = A[0] + 30 + i * larg
        h = base + i * pas_h
        y1 = A[3] - 20
        y0 = y1 - h
        im = Image.new("RGBA", (int(larg) - 10, int(h)), (0, 0, 0, 0))
        dd = ImageDraw.Draw(im)
        dd.rectangle([0, 0, im.width - 1, im.height - 1], fill=couleurs[i % 4] + (255,), outline=E.ENCRE + (255,), width=7)
        t = ref(m.get("a"), (min(i + 1, len(p.repliques) - 1), 0.0))
        p.elements.append(Element(im, (x0 + im.width / 2, y0 + h / 2), t, "glisse", 0.3, son="pop"))
        nom = _texte(tr(m["nom"], lg), 46, BLANC if i % 4 != 2 else E.ENCRE, "titre")
        p.elements.append(Element(nom, (x0 + im.width / 2, y0 + 50), (t[0], t[1] + 0.05), "fondu", 0.3))
        op = formule(tr(m["operation"], lg), int(larg) - 40, 90, 70)
        p.elements.append(Element(op, (x0 + im.width / 2, y0 - 70), (t[0], t[1] + 0.15), "pop", 0.25))
        res = E.cartouche(tr(m["resume"], lg), 34, int(larg) - 50)
        p.elements.append(Element(res, (x0 + im.width / 2, min(y0 + 110 + res.height / 2, y1 - res.height / 2 - 12)),
                                  (t[0], t[1] + 0.35), "glisse"))
    p.elements.append(Element(vivant(d.get("perso", "cubo-explique"), 260), (A[2] - 150, A[3] - 140), (-1, 0.3), "glisse",
                              clip=clip(A)))
    if d.get("bulle"):
        p.elements.append(Element(bulle(tr(d["bulle"], lg), 42, 300, queue=(0.6, 1.2)), (A[2] - 170, A[1] + 120),
                                  ref(d.get("a_bulle"), (0, 0.5)), "pop", son="pop"))
    return p


# ---------------------------------------------------------------- règles graduées
def page_regles(d: dict, lg: str) -> Plan:
    """Règles graduées horizontales alignées : la même position physique lue sur chaque échelle (changement
    d'unité affine). Champs : regles [{nom, valeurs, a}] (les valeurs de même rang sont alignées ; la 1re règle fixe
    l'abscisse), reperes [{rang, a}] (flèches verticales), lignes [{tex, a}] (calculs sous les règles), resultat
    facultatif {tex, a}. Facultatifs : titre, bulle."""
    p = Plan(tr(d["voix"], lg))
    haut = _titre(p, d, lg)
    A = (M, haut, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0))]
    regles = d["regles"]
    ref_vals = [float(v) for v in regles[0]["valeurs"]]
    if any(len(r["valeurs"]) != len(ref_vals) for r in regles):
        raise PageInvalide("regles : toutes les règles doivent avoir le même nombre de valeurs")
    lo, hi = min(ref_vals), max(ref_vals)
    marge = (hi - lo) * 0.35 or 1
    xa, xb = A[0] + 330, A[2] - 330
    X = lambda v: xa + (v - (lo - marge)) / ((hi + marge) - (lo - marge)) * (xb - xa)
    pas_y = 96
    y_top = A[1] + 70
    for i, r in enumerate(regles):
        y = y_top + i * pas_y
        t = ref(r.get("a"), (-1, 0.2 + 0.25 * i) if i == 0 else (0, 0.3 * i))
        im = Image.new("RGBA", (int(xb - xa) + 40, 60), (0, 0, 0, 0))
        dd = ImageDraw.Draw(im)
        dd.line([(20, 20), (im.width - 20, 20)], fill=E.ENCRE + (255,), width=6)
        for q in range(0, 41):
            x = 20 + q * (im.width - 40) / 40
            dd.line([(x, 20), (x, 20 + (26 if q % 5 == 0 else 13))], fill=E.ENCRE + (255,), width=3)
        p.elements.append(Element(im, ((xa + xb) / 2, y + 10), t, "balayage", 0.5))
        p.elements.append(Element(_texte(tr(r["nom"], lg), 54, E.BLEU, "titre"), (A[0] + 150, y), t, "pop", 0.25))
        for rang, v in enumerate(r["valeurs"]):
            txt = _texte(nombre(float(v), lg).replace("{,}", ","), 40)
            p.elements.append(Element(txt, (X(ref_vals[rang]), y + 60), (t[0], t[1] + 0.05), "fondu", 0.3))
    y_bas = y_top + (len(regles) - 1) * pas_y + 60
    for rp in d.get("reperes", []):
        rang = int(rp["rang"])
        h = y_bas - y_top + 70
        im = Image.new("RGBA", (40, int(h)), (0, 0, 0, 0))
        ImageDraw.Draw(im).line([(20, 0), (20, h)], fill=E.ALERTE + (255,), width=7)
        p.elements.append(Element(im, (X(ref_vals[rang]), (y_top - 50 + y_bas) / 2 + 10), ref(rp.get("a"), (0, 0.5)),
                                  "balayage", 0.4, son="pop"))
    lignes = d.get("lignes", [])
    y0 = y_bas + 110
    pas = min(150, (A[3] - 40 - y0) // max(1, len(lignes)))
    droite = A[0] + 80
    for k, li in enumerate(lignes):
        f = formule(tr(li["tex"], lg), li.get("largeur", 1100), pas - 10, li.get("taille", 66))
        p.elements.append(Element(f, (A[0] + 80 + f.width / 2, y0 + k * pas), ref(li.get("a"), (min(k + 1, len(p.repliques) - 1), 0.2)),
                                  "balayage", 0.6))
        droite = A[0] + 80 + f.width
    if d.get("resultat"):
        r = d["resultat"]
        carte = carte_formule(tr(r["tex"], lg), 700, 150, 66, surligne=True)
        p.elements.append(Element(carte, (min(droite + 40 + carte.width / 2, A[2] - carte.width / 2 - 20), y0 + (len(lignes) - 1) * pas),
                                  ref(r.get("a"), (len(p.repliques) - 1, 0.6)), "tampon", 0.25, son="tadam"))
    p.elements.append(Element(perso(d.get("perso", "lina-reflechie"), 250), (A[2] - 130, A[3] - 130), (-1, 0.3), "glisse",
                              clip=clip(A)))
    if d.get("bulle"):
        p.elements.append(Element(bulle(tr(d["bulle"], lg), 42, 320, queue=(0.7, 1.2)), (A[2] - 330, A[3] - 330),
                                  ref(d.get("a_bulle"), (len(p.repliques) - 1, 0.5)), "pop", son="pop"))
    return p


# ---------------------------------------------------------------- codage ordinal
def page_codage(d: dict, lg: str) -> Plan:
    """Deux codages croissants d'une échelle ordinale, chacun sur son axe. Les réponses de chaque groupe y sont des
    points ; la moyenne (triangle) de chaque groupe est placée sur l'axe ; moyennes et médianes sont CALCULÉES ici et
    écrites sous l'axe ; un tampon « INVERSÉ ! » apparaît si l'ordre des moyennes change d'un codage à l'autre.
    Champs : groupes [{nom, valeurs}] (2 groupes, valeurs = catégories), codages [{categorie: code}] (2 codages
    croissants), a_codage2 ; facultatifs : titre, bulle. Répliques : le 2e axe apparaît à `a_codage2`."""
    p = Plan(tr(d["voix"], lg))
    haut = _titre(p, d, lg)
    A = (M, haut, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0))]
    groupes = d["groupes"]
    codages = [{int(k): float(v) for k, v in c.items()} for c in d["codages"]]
    if len(groupes) != 2 or len(codages) != 2:
        raise PageInvalide("codage : exactement 2 groupes et 2 codages")
    for c in codages:
        cles = sorted(c)
        if any(c[a] >= c[b] for a, b in zip(cles, cles[1:])):
            raise PageInvalide("codage : chaque codage doit être strictement croissant (il garde l'ordre)")
    vmin = min(min(c.values()) for c in codages)
    vmax = max(max(c.values()) for c in codages)
    xa, xb = A[0] + 220, A[2] - 420
    X = lambda v: xa + (v - vmin) / (vmax - vmin) * (xb - xa)
    couleurs = [E.BLEU, E.ALERTE]
    zone_h = (A[3] - A[1] - 40) / 2
    t2 = ref(d.get("a_codage2"), (max(1, len(p.repliques) // 2), 0.0))
    resume = []
    for ig, g in enumerate(groupes):                      # légende : couleur de chaque groupe
        p.elements.append(Element(_texte(f"● {tr(g['nom'], lg)}", 44, couleurs[ig]), (A[2] - 330 + 110 * ig, A[1] + 50),
                                  (-1, 0.3), "pop", 0.25))
    for ic, cod in enumerate(codages):
        y = A[1] + 20 + ic * zone_h + zone_h * 0.55
        t = (-1, 0.2) if ic == 0 else t2
        im = Image.new("RGBA", (int(xb - xa) + 60, 50), (0, 0, 0, 0))
        dd = ImageDraw.Draw(im)
        dd.line([(30, 25), (im.width - 30, 25)], fill=E.ENCRE + (255,), width=6)
        p.elements.append(Element(im, ((xa + xb) / 2, y), t, "balayage", 0.5))
        p.elements.append(Element(_texte(f"{'Codage' if lg == 'fr' else 'Coding'} {ic + 1}", 46, E.ENCRE, "titre"),
                                  (A[0] + 110, y - zone_h * 0.38), t, "pop", 0.25))
        for cat, code in sorted(cod.items()):
            gr = Image.new("RGBA", (12, 40), (0, 0, 0, 0))
            ImageDraw.Draw(gr).line([(6, 0), (6, 40)], fill=E.ENCRE + (255,), width=4)
            p.elements.append(Element(gr, (X(code), y), (t[0], t[1] + 0.05), "fondu", 0.3))
            et = _texte(nombre(code, lg).replace("{,}", ","), 34, E.GRIS)
            p.elements.append(Element(et, (X(code), y + 40), (t[0], t[1] + 0.05), "fondu", 0.3))
        lignes_res = []
        for ig, g in enumerate(groupes):
            vals = [cod[int(v)] for v in g["valeurs"]]
            moy, med = statistics.mean(vals), statistics.median(vals)
            dy = -55 if ig == 0 else -105
            vus = {}
            for v in vals:
                k = vus.get(v, 0)
                vus[v] = k + 1
                pt = Image.new("RGBA", (34, 34), (0, 0, 0, 0))
                ImageDraw.Draw(pt).ellipse([2, 2, 31, 31], fill=couleurs[ig] + (255,), outline=E.ENCRE + (255,), width=3)
                p.elements.append(Element(pt, (X(v) + 18 * k, y + dy), (t[0], t[1] + 0.15 + 0.1 * ig), "pop", 0.2))
            tri = Image.new("RGBA", (44, 40), (0, 0, 0, 0))
            ImageDraw.Draw(tri).polygon([(22, 38), (2, 2), (42, 2)], fill=couleurs[ig] + (255,), outline=E.ENCRE + (255,))
            p.elements.append(Element(tri, (X(moy), y - 22 - 6 * ig), (t[0], t[1] + 0.5), "pop", 0.25, son="pop"))
            nom = tr(g["nom"], lg)
            lignes_res.append((ig, nom, moy, med))
        resume.append(lignes_res)
        txt = "\\quad ".join(
            f"\\bar x_{{{nom}}}\\approx {nombre(moy, lg)}\\ \\ \\mathrm{{m\\acute ed}}_{{{nom}}}={nombre(med, lg)}"
            if lg == "fr" else f"\\bar x_{{{nom}}}\\approx {nombre(moy, lg)}\\ \\ \\mathrm{{med}}_{{{nom}}}={nombre(med, lg)}"
            for ig, nom, moy, med in lignes_res)
        f = formule(txt, int(xb - xa) + 200, 70, 50)
        p.elements.append(Element(f, ((xa + xb) / 2 + 60, y + 105), (t[0], t[1] + 0.7), "balayage", 0.6))
    # verdict : l'ordre des moyennes s'inverse-t-il ? (calculé, jamais saisi)
    m1 = resume[0][0][2] - resume[0][1][2]
    m2 = resume[1][0][2] - resume[1][1][2]
    if m1 * m2 < 0:
        p.elements.append(Element(E.tampon("INVERSÉ !" if lg == "fr" else "FLIPPED!", 70, angle=-10), (A[2] - 200, centre(A)[1]),
                                  (t2[0], t2[1] + 0.85), "tampon", 0.22, son="tampon"))
    p.elements.append(Element(vivant(d.get("perso", "cubo-explique"), 220), (A[2] - 140, A[3] - 120), (-1, 0.3), "glisse",
                              clip=clip(A)))
    if d.get("bulle"):
        p.elements.append(Element(bulle(tr(d["bulle"], lg), 40, 300, queue=(0.6, 1.2)), (A[2] - 200, A[1] + 110),
                                  ref(d.get("a_bulle"), (len(p.repliques) - 1, 0.5)), "pop", son="pop"))
    return p


def resume_codage(d: dict) -> list[list[tuple[str, float, float]]]:
    """Moyennes et médianes de chaque groupe sous chaque codage (pour les tests et le bloc `verifier`)."""
    out = []
    for c in d["codages"]:
        cod = {int(k): float(v) for k, v in c.items()}
        out.append([(str(g["nom"]), statistics.mean(cod[int(v)] for v in g["valeurs"]),
                     statistics.median(cod[int(v)] for v in g["valeurs"])) for g in d["groupes"]])
    return out


# ---------------------------------------------------------------- QCM
def page_qcm(d: dict, lg: str) -> Plan:
    """Question à choix multiples. Réplique 0 : énoncé, suivi d'une pause avec compte à rebours. Puis les mauvaises
    réponses sont barrées dans l'ordre de `barrer` [{choix, a}], et la bonne (`bonne`, index) est entourée.
    Champs : enonce, choix [{fr,en}] (2 à 5), bonne ; facultatifs : titre, sous_titre, pause, barrer, taille (corps des
    choix, 36 par défaut), lignes (calcul de la correction, écrit à droite des choix comme sur une page `exercice`)."""
    p = Plan(tr(d["voix"], lg), pauses={0: float(d.get("pause", 4))})
    haut = _titre(p, d, lg, LIBELLES[lg]["exercice"], fond=E.OR, encre=E.ENCRE)
    A = (M, haut, 1500, H - M)
    B = (1500 + G, haut, L - M, H - M)
    p.cases = [Case(A, (-1, 0.1)), Case(B, (-1, 0.2), trame=True)]
    taille = int(d.get("taille", 36))
    enonce = E.cartouche(tr(d["enonce"], lg), min(taille + 4, 54), A[2] - A[0] - 100)
    p.elements.append(Element(enonce, (centre(A)[0], A[1] + 30 + enonce.height / 2), (0, 0.05), "glisse"))
    choix = d["choix"]
    if not 2 <= len(choix) <= 5:
        raise PageInvalide("qcm : de 2 à 5 choix")
    bonne = int(d["bonne"])
    if not 0 <= bonne < len(choix):
        raise PageInvalide("qcm : index de la bonne réponse hors des choix")
    y = A[1] + 60 + enonce.height
    pas = min(120 + 3 * max(0, taille - 36), (A[3] - 30 - y) / len(choix))
    lettres = "ABCDE"
    pos = []
    for i, c in enumerate(choix):
        ligne = E.cartouche(f"({lettres[i]})  {tr(c, lg)}", taille, A[2] - A[0] - 140, fond=BLANC)
        cy = y + i * pas + pas / 2
        pos.append((A[0] + 50 + ligne.width / 2, cy, ligne.width, ligne.height))
        p.elements.append(Element(ligne, pos[-1][:2], (0, 0.3 + 0.12 * i), "glisse", 0.25))
    pause = float(d.get("pause", 4))
    n = max(1, int(pause))
    for i in range(n):
        p.elements.append(Element(E.sfx(str(n - i), 200, couleur=E.OR, angle=0), (centre(B)[0], B[1] + 200),
                                  (0, 1.0, 0.1 + i), "pop", 0.2, fin=(0, 1.0, 0.95 + i), son="tic"))
    if d.get("lignes"):              # calcul de la correction, à droite du choix le plus large
        x0 = int(max(cx + w / 2 for cx, _, w, _ in pos)) + 70
        libre = A[2] - 30 - x0
        if libre < 300:
            raise PageInvalide("qcm : pas la place pour `lignes` à droite des choix (choix trop longs)")
        pl = int(min(170, (A[3] - 30 - y) / len(d["lignes"])))
        p.elements += _lignes_calcul(p, lg, d["lignes"], x0, int(y + pl / 2), pl, libre, d.get("taille_lignes", 70))[0]
    nr = len(p.repliques)
    barrer = d.get("barrer") or [{"choix": i} for i in range(len(choix)) if i != bonne]
    for k, b in enumerate(barrer):
        i = int(b["choix"])
        if i == bonne:
            raise PageInvalide("qcm : la bonne réponse ne peut pas être barrée")
        cx, cy, w, h = pos[i]
        im = Image.new("RGBA", (int(w) + 20, 30), (0, 0, 0, 0))
        ImageDraw.Draw(im).line([(0, 15), (im.width, 15)], fill=E.ALERTE + (255,), width=9)
        t = ref(b.get("a"), (min(nr - 1, 1 + k * max(1, nr - 2) // max(1, len(barrer))), 0.3))
        p.elements.append(Element(im, (cx, cy), t, "balayage", 0.3, son="tampon"))
    cx, cy, w, h = pos[bonne]
    p.elements.append(Element(_cadre(int(w) + 40, int(h) + 30, E.OR, 10, rayon=30), (cx, cy),
                              ref(d.get("a_bonne"), (nr - 1, 0.3)), "pop", 0.3, son="tadam"))
    p.elements.append(Element(vivant(d.get("perso", "cubo-montre"), 300), (centre(B)[0], B[3] - 165), (-1, 0.3), "glisse",
                              clip=clip(B)))
    p.elements.append(Element(bulle(LIBELLES[lg]["pause"], 52, 240), (centre(B)[0], B[1] + 420), (0, 0.85), "pop",
                              fin=(1, 0.0), son="pop"))
    return p


TYPES_DONNEES = {"tableau": page_tableau, "ensembles": page_ensembles, "tri": page_tri, "escalier": page_escalier,
                 "regles": page_regles, "codage": page_codage, "qcm": page_qcm}


# ---------------------------------------------------------------- scène libre
ILLUSTRATIONS = DEPOT / "assets/illustrations/manga"


def _illustration(dossier: str, nom: str) -> Image.Image:
    chemin = ILLUSTRATIONS / dossier / f"{nom}.png"
    if not chemin.exists():
        raise PageInvalide(f"illustration introuvable : {dossier}/{nom} (DEC-052 : la demander d'abord à JG)")
    return Image.open(chemin).convert("RGBA")


def _decor(nom: str, w: int, h: int, opacite: float, brut: bool = False):
    """Décor de la banque, recadré pour couvrir la case, éclairci pour laisser lire les personnages et les bulles.
    brut=True : renvoie aussi le décor recadré avant éclaircissement (pour y chercher les traits d'encre)."""
    im = _illustration("decors", nom).convert("RGB")
    k = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x0, y0 = (im.width - w) // 2, (im.height - h) // 2
    im = im.crop((x0, y0, x0 + w, y0 + h))
    voile = Image.new("RGB", im.size, E.CASE)
    clair = Image.blend(voile, im, opacite).convert("RGBA")
    return (clair, im) if brut else clair


VIDEOS = DEPOT / "assets/videos/manga"
CACHE_VIDEO = DEPOT / ".cache-video"


def _decor_video(nom: str, w: int, h: int, opacite: float):
    """Plan vidéo court (DEC-064 : généré par JG dans une appli de vidéo IA, à partir d'un décor de la banque) joué
    comme décor de case : recadré pour couvrir la case, éclairci comme un décor fixe, joué une fois à 30 images/s
    puis figé sur sa dernière image. Le son du plan est ignoré. Retourne une fonction u (s) -> image."""
    import hashlib
    import subprocess
    chemin = VIDEOS / f"{nom}.mp4"
    if not chemin.exists():
        raise PageInvalide(f"plan vidéo introuvable : assets/videos/manga/{nom}.mp4")
    cle = hashlib.sha1(chemin.read_bytes() + f"{w}x{h}".encode()).hexdigest()[:16]
    dossier = CACHE_VIDEO / cle
    if not (dossier / "fini").exists():
        dossier.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(chemin), "-an", "-vf",
                        f"fps=30,scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h}",
                        "-q:v", "2", str(dossier / "%05d.jpg")], check=True)
        (dossier / "fini").write_text("ok")
    images = sorted(dossier.glob("*.jpg"))
    if not images:
        raise PageInvalide(f"plan vidéo illisible : {nom}")
    voile = Image.new("RGB", (w, h), E.CASE)
    memo = {}

    def image(u: float) -> Image.Image:
        i = min(max(0, int(u * 30)), len(images) - 1)
        if i not in memo:
            memo.clear()
            memo[i] = Image.blend(voile, Image.open(images[i]).convert("RGB"), opacite).convert("RGBA")
        return memo[i]
    return image


def page_scene(d: dict, lg: str) -> Plan:
    """Scène libre : décor de la banque, personnages, objets illustrés, bulles, onomatopée, liste numérotée
    (sommaire, plan) et cartouche de narration. Sert aux ouvertures, aux transitions et aux conclusions.
    Champs (tous facultatifs sauf voix) : titre, decor, decor_video (plan vidéo de assets/videos/manga, joué une fois
    puis figé ; remplace decor), decor_trace (le décor se dessine, duree_trace s), ambiance (son d'assets/sons/manga, très bas), profondeur (travelling à plusieurs
    plans, amplitude du décor en px ; personnages et objets 1,6 fois plus), opacite_decor, persos [{nom, x, hauteur, a, vivant, parle (bouche animée pendant les répliques)}],
    objets [{nom, x, y, hauteur, a, anim (pop… ou trace), duree_trace}], bulles [{texte, x, y, largeur, queue, a}], onomatopee {texte, x, y, a},
    liste [{texte, a}], cartouche {texte, a}. Positions en pixels de la page (1920 × 1080)."""
    p = Plan(tr(d["voix"], lg))
    haut = _titre(p, d, lg)
    bas = H - M - (150 if d.get("cartouche") else 0)
    A = (M, haut, L - M, bas)
    p.cases = [Case(A, (-1, 0.0))]
    p.ambiance = d.get("ambiance")
    if p.ambiance and not any((DEPOT / "assets/sons/manga" / f"{p.ambiance}.{x}").exists() for x in ("wav", "mp3", "ogg")):
        raise PageInvalide(f"ambiance introuvable : assets/sons/manga/{p.ambiance} (la demander à JG, Pixabay d'abord)")
    amp = float(d.get("profondeur", 0))          # travelling à plusieurs plans (px) : décor amp, premier plan 1,6 amp
    loin = (lambda pos: effets.travelling(pos, amp, lambda: p.duree)) if amp else (lambda pos: pos)
    pres = (lambda pos: effets.travelling(pos, 1.6 * amp, lambda: p.duree)) if amp else (lambda pos: pos)
    wd, hd = A[2] - A[0] - 14 + int(amp) + 2, A[3] - A[1] - 14
    apres_trace = float(d.get("duree_trace", 3.0)) if d.get("decor_trace") and d.get("decor") else 0.0   # personnages après le dessin
    if d.get("decor_video"):
        dec = _decor_video(d["decor_video"], wd, hd, float(d.get("opacite_decor", 0.45)))
        p.elements.append(Element(dec, loin(centre(A)), (-1, 0.05), "fondu", 0.4, clip=clip(A)))
    elif d.get("decor"):
        dec, brut = _decor(d["decor"], wd, hd, float(d.get("opacite_decor", 0.45)), brut=True)
        if d.get("decor_trace"):                 # le décor se dessine, puis ses couleurs se posent
            duree = float(d.get("duree_trace", 3.0))
            p.elements.append(Element(effets.trace(dec, duree, reference=brut, deborde=False), loin(centre(A)), (-1, 0.05),
                                      "aucun", duree, clip=clip(A), son="crayon"))
        else:
            p.elements.append(Element(dec, loin(centre(A)), (-1, 0.05), "fondu", 0.4, clip=clip(A)))
    if d.get("liste"):
        items = d["liste"]
        x_liste = int(d.get("x_liste", 620))
        pas = min(150, (A[3] - A[1] - 80) / len(items))
        for i, it in enumerate(items):
            c = E.cartouche(f"{i + 1}. {tr(it['texte'], lg)}", 46, 1050, fond=BLANC)
            p.elements.append(Element(c, (x_liste + c.width / 2, A[1] + 70 + i * pas + pas / 2 - 30),
                                      ref(it.get("a"), (min(i, len(p.repliques) - 1), 0.1)), "glisse", 0.3, son="pop"))
    for o in d.get("objets", []):
        im = _illustration("objets", o["nom"])
        h = int(o.get("hauteur", 300))
        im = im.resize((max(1, round(im.width * h / im.height)), h), Image.LANCZOS)
        if o.get("anim") == "trace":             # l'objet se dessine trait par trait (pas d'ombre pendant le tracé)
            duree = float(o.get("duree_trace", 1.8))
            p.elements.append(Element(effets.trace(im, duree), pres((float(o["x"]), float(o["y"]))),
                                      ref(o.get("a"), (-1, 0.3)), "aucun", duree, clip=clip(A), son="crayon"))
        else:
            p.elements.append(Element(E.ombre_douce(im, 6, 5, 50), pres((float(o["x"]), float(o["y"]))),
                                      ref(o.get("a"), (-1, 0.3)), o.get("anim", "pop"), 0.3, clip=clip(A)))
    for q in d.get("persos", []):
        h = int(q.get("hauteur", 520))
        r_q = ref(q.get("a"), (-1, 0.2 + apres_trace))
        parle = (lambda u, r_q=r_q: p.parle_a(p.instant(r_q) + u)) if q.get("parle") else None
        sp = vivant(q["nom"], h, parle=parle) if q.get("vivant", True) else perso(q["nom"], h)
        p.elements.append(Element(sp, pres((float(q["x"]), A[3] - 7 - h / 2 - 4)), ref(q.get("a"), (-1, 0.2 + apres_trace)), "glisse", 0.3,
                                  clip=clip(A)))
    if d.get("onomatopee"):
        o = d["onomatopee"]
        p.elements.append(Element(E.sfx(tr(o["texte"], lg), int(o.get("taille", 120)), angle=-8), (float(o["x"]), float(o["y"])),
                                  ref(o.get("a"), (0, 0.3)), "tampon", 0.22, son="tampon", clip=clip(A)))
    for b in d.get("bulles", []):
        p.elements.append(Element(bulle(tr(b["texte"], lg), int(b.get("taille", 48)), int(b.get("largeur", 380)),
                                        queue=tuple(b["queue"]) if b.get("queue") else (0.5, 1.15)),
                                  (float(b["x"]), float(b["y"])), ref(b.get("a"), (0, 0.4)), "pop", son="pop"))
    if d.get("cartouche"):
        c = d["cartouche"]
        cart = E.cartouche(tr(c["texte"], lg), 50, L - 2 * M - 120)
        p.elements.append(Element(cart, (L / 2, H - M - 70), ref(c.get("a"), (-1, 0.2)), "glisse"))
    return p


TYPES_DONNEES["scene"] = page_scene


# ---------------------------------------------------------------- diagramme en barres
def page_barres(d: dict, lg: str) -> Plan:
    """Diagramme en barres qui poussent une à une, valeur au-dessus de chaque barre. Champs : barres [{etiquette,
    valeur, a, couleur (bleu|or|alerte|gris)}] ; facultatifs : titre, sous_titre, unite (texte sous l'axe),
    rupture {apres (indice de la barre), etiquette, a} (trait vertical pointillé : changement de méthode),
    cartouche + a_cartouche, bulle + a_bulle, perso. Par défaut, la barre i apparaît sur la réplique 0, l'une
    après l'autre ; la rupture sur la dernière réplique."""
    p = Plan(tr(d["voix"], lg))
    haut = _titre(p, d, lg)
    A = (M, haut, 1440, H - M)
    B = (1440 + G, haut, L - M, H - M)
    p.cases = [Case(A, (-1, 0.0)), Case(B, (-1, 0.2), trame=True)]
    barres = d["barres"]
    if not 2 <= len(barres) <= 10:
        raise PageInvalide("barres : 2 à 10 barres")
    vmax = max(float(b["valeur"]) for b in barres) or 1
    n = len(barres)
    gx0, gx1 = A[0] + 70, A[2] - 50
    bas = A[3] - (190 if d.get("cartouche") else 110)
    h_max = bas - A[1] - 150
    pas = (gx1 - gx0) / n
    larg = int(pas * 0.62)
    teintes = {"bleu": E.BLEU, "or": E.OR, "alerte": E.ALERTE, "gris": E.GRIS}
    axe = Image.new("RGBA", (int(gx1 - gx0 + 20), 10), E.ENCRE + (255,))
    p.elements.append(Element(axe, ((gx0 + gx1) / 2, bas + 5), (0, 0.0), "balayage", 0.4))
    for i, b in enumerate(barres):
        v = float(b["valeur"])
        h = max(8, int(h_max * v / vmax))
        coul = teintes.get(b.get("couleur", "bleu"), E.BLEU)
        plein = Image.new("RGBA", (larg, h), (0, 0, 0, 0))
        ImageDraw.Draw(plein).rectangle([0, 0, larg - 1, h - 1], fill=coul + (255,), outline=E.ENCRE + (255,), width=6)
        cache = {}

        def pousse(u: float, plein=plein, cache=cache) -> Image.Image:
            k = round(min(1.0, ease(u / 0.6)) * 20)            # 21 états, mis en cache
            if k not in cache:
                im = Image.new("RGBA", plein.size, (0, 0, 0, 0))
                hh = max(1, round(plein.height * k / 20))
                im.alpha_composite(plein.crop((0, 0, plein.width, hh)), (0, plein.height - hh))
                cache[k] = im
            return cache[k]

        cx = gx0 + pas * (i + 0.5)
        t = ref(b.get("a"), (0, min(0.9, 0.15 + i * 0.7 / n)))
        p.elements.append(Element(pousse, (cx, bas - h / 2), t, "aucun", 0.0, son="tic"))
        val = _texte(nombre(v, lg, b.get("decimales", 0)).replace("{,}", ","), 42, E.ENCRE, "titre")
        p.elements.append(Element(val, (cx, bas - h - 36), (t[0], t[1] + 0.06), "pop", 0.25))
        et = _texte(tr(b["etiquette"], lg) if isinstance(b["etiquette"], dict) else str(b["etiquette"]), 36)
        p.elements.append(Element(et, (cx, bas + 40), (t[0], t[1]), "fondu", 0.25))
    if d.get("unite"):
        p.elements.append(Element(_texte(tr(d["unite"], lg), 32, E.GRIS), (gx0 + 160, A[1] + 50), (0, 0.0), "fondu"))
    r = d.get("rupture")
    if r:
        x = gx0 + pas * (int(r["apres"]) + 1)
        trait = Image.new("RGBA", (10, int(bas - A[1] - 60)), (0, 0, 0, 0))
        dd = ImageDraw.Draw(trait)
        for y in range(0, trait.height, 34):
            dd.rectangle([0, y, 9, y + 20], fill=E.ALERTE + (255,))
        t = ref(r.get("a"), (len(p.repliques) - 1, 0.1))
        p.elements.append(Element(trait, (x, A[1] + 40 + trait.height / 2), t, "balayage", 0.4, son="tampon"))
        if r.get("etiquette"):
            et = bulle(tr(r["etiquette"], lg), 38, 340, queue=None)
            ex = x - et.width / 2 - 24 if x - et.width - 24 > A[0] + 20 else x + et.width / 2 + 24
            p.elements.append(Element(et, (ex, A[1] + 70 + et.height / 2), (t[0], t[1] + 0.15), "pop", 0.25))
    if d.get("cartouche"):
        p.elements.append(Element(E.cartouche(tr(d["cartouche"], lg), 42, 1250), ((A[0] + A[2]) / 2, A[3] - 60),
                                  ref(d.get("a_cartouche"), (len(p.repliques) - 1, 0.5)), "glisse"))
    p.elements.append(Element(vivant(d.get("perso", "lina-reflechie"), 300), (centre(B)[0], B[3] - 165), (-1, 0.3),
                              "glisse", clip=clip(B)))
    if d.get("bulle"):
        p.elements.append(Element(bulle(tr(d["bulle"], lg), 44, 300, queue=(0.5, 1.15)), (centre(B)[0], B[1] + 200),
                                  ref(d.get("a_bulle"), (len(p.repliques) - 1, 0.4)), "pop", son="pop"))
    return p


TYPES_DONNEES["barres"] = page_barres


from .pages_echantillons import TYPES_ECHANTILLONS  # noqa: E402  (sampling pages, statistics path video 2)

TYPES_DONNEES.update(TYPES_ECHANTILLONS)
