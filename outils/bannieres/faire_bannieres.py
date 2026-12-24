"""Bannières des chaînes YouTube ACTU-BASICS (FR, EN, Excel), aux couleurs du logo sombre officiel.

Usage : python outils/bannieres/faire_bannieres.py [dossier_sortie]
Produit, pour chaque chaîne :
  - <nom>-youtube-2560x1440.png : fichier à téléverser sur YouTube (zone sûre 1546 x 423 au centre) ;
  - <nom>-2172x724.png : même bannière aux dimensions des maquettes de JG (recadrage central).
Version retenue : sans le disque du logo (DEC-092). Les variantes avec logo (banniere_langue, banniere_excel)
n'utilisent que le fichier officiel, réduit proportionnellement.
Dépendances : Pillow, matplotlib (formules en mathtext).
"""
import io
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RACINE = Path(__file__).resolve().parents[2]
MARQUE = RACINE / "assets" / "brand" / "actu-basics"
JOHN = RACINE / "assets" / "personnages" / "manga" / "john-prof-pouce.png"

# Couleurs relevées dans logo-dark.png
NUIT = (0, 12, 36)          # fond du disque #000C24
NUIT_HALO = (0, 30, 68)     # lueur centrale du disque
OR = (255, 204, 46)         # #FFCC2E (« BASICS », flèche, anneau)
OR_FONCE = (240, 170, 20)
CREME = (254, 246, 225)     # #FEF6E1 (« ACTU- », sigma)
BLEU = (23, 140, 230)       # barres #017BD9
CYAN = (41, 199, 253)       # #29C7FD

W, H = 2560, 1440
SUR = (507, 509, 2053, 931)  # zone sûre YouTube (tous appareils)


def police(nom, taille):
    chemins = {
        "black": "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",
        "bold": "/usr/share/fonts/opentype/inter/Inter-Bold.otf",
        "semibold": "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
        "semibolditalic": "/usr/share/fonts/opentype/inter/Inter-SemiBoldItalic.otf",
        "bolditalic": "/usr/share/fonts/opentype/inter/Inter-BoldItalic.otf",
    }
    return ImageFont.truetype(chemins[nom], taille)


def fond():
    im = Image.new("RGB", (W, H), NUIT)
    # halo central, comme la lueur du disque du logo
    halo = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(halo)
    d.ellipse((W / 2 - 1100, H / 2 - 520, W / 2 + 1100, H / 2 + 520), fill=255)
    halo = halo.filter(ImageFilter.GaussianBlur(260))
    im = Image.composite(Image.new("RGB", (W, H), NUIT_HALO), im, halo)
    # quadrillage discret
    grille = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(grille)
    pas = 64
    for x in range(0, W, pas):
        g.line((x, 0, x, H), fill=(60, 120, 200, 22), width=1)
    for y in range(0, H, pas):
        g.line((0, y, W, y), fill=(60, 120, 200, 22), width=1)
    im = Image.alpha_composite(im.convert("RGBA"), grille)
    return im


def courbe(points, largeur, couleur, flou=0, calque=None):
    c = calque or Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.line(points, fill=couleur, width=largeur, joint="curve")
    if flou:
        c = c.filter(ImageFilter.GaussianBlur(flou))
    return c


def bezier(p0, p1, p2, p3, n=200):
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 3 * p0[0] + 3 * (1 - t) ** 2 * t * p1[0] + 3 * (1 - t) * t ** 2 * p2[0] + t ** 3 * p3[0]
        y = (1 - t) ** 3 * p0[1] + 3 * (1 - t) ** 2 * t * p1[1] + 3 * (1 - t) * t ** 2 * p2[1] + t ** 3 * p3[1]
        pts.append((x, y))
    return pts


def trait_lumineux(im, pts, couleur, largeur):
    """Trait avec lueur : halo flou + trait net."""
    for (l, a, f) in ((largeur * 5, 90, 18), (largeur * 2, 160, 5), (largeur, 255, 0)):
        c = courbe(pts, l, couleur + (a,), f)
        im = Image.alpha_composite(im, c)
    return im


def decor(im):
    # vagues d'angle (bleu et or), hors zone sûre : vues sur ordinateur et télévision
    im = trait_lumineux(im, bezier((-40, 560), (200, 520), (420, 330), (560, 0)), BLEU, 6)
    im = trait_lumineux(im, bezier((-40, 470), (160, 440), (330, 260), (430, 0)), OR, 4)
    im = trait_lumineux(im, bezier((W + 40, 880), (W - 200, 920), (W - 420, 1110), (W - 560, H)), BLEU, 6)
    im = trait_lumineux(im, bezier((W + 40, 970), (W - 160, 1000), (W - 330, 1180), (W - 430, H)), OR, 4)
    return im


def vague(im):
    """Vague bleu et or sous le contenu, dans la zone sûre (au premier plan, couvre le bas de John)."""
    im = trait_lumineux(im, bezier((560, 940), (1000, 890), (1550, 985), (2060, 930)), CYAN, 5)
    im = trait_lumineux(im, bezier((540, 952), (1000, 908), (1550, 1005), (2080, 946)), OR, 6)
    return im


def coller(im, calque, xy):
    tmp = Image.new("RGBA", im.size, (0, 0, 0, 0))
    tmp.paste(calque, (int(xy[0]), int(xy[1])), calque)
    return Image.alpha_composite(im, tmp)


# ---------- icônes (dessinées à 4x puis réduites) ----------

def icone(fonction, taille):
    k = 4
    c = Image.new("RGBA", (taille * k, taille * k), (0, 0, 0, 0))
    fonction(ImageDraw.Draw(c), taille * k)
    return c.resize((taille, taille), Image.LANCZOS)


def i_barres(d, s):
    l = s * 0.2
    for i, h in enumerate((0.35, 0.6, 0.9)):
        x = s * 0.1 + i * s * 0.29
        d.rounded_rectangle((x, s * (0.95 - h), x + l, s * 0.95), radius=s * 0.03,
                            fill=CYAN if i == 2 else BLEU)


def i_de(d, s):
    w = s * 0.055
    haut = [(s * .5, s * .08), (s * .92, s * .28), (s * .5, s * .48), (s * .08, s * .28)]
    d.polygon(haut, outline=CREME, width=int(w))
    d.line([(s * .08, s * .28), (s * .08, s * .72), (s * .5, s * .92), (s * .92, s * .72), (s * .92, s * .28)],
           fill=CREME, width=int(w), joint="curve")
    d.line([(s * .5, s * .48), (s * .5, s * .92)], fill=CREME, width=int(w))
    r = s * 0.045
    for (x, y) in [(.5, .28), (.22, .45), (.36, .68), (.64, .55), (.78, .78), (.71, .62)]:
        d.ellipse((s * x - r, s * y - r, s * x + r, s * y + r), fill=CYAN)


def i_bouclier(d, s):
    w = int(s * 0.06)
    pts = [(s * .5, s * .05), (s * .88, s * .2), (s * .84, s * .58), (s * .5, s * .95), (s * .16, s * .58),
           (s * .12, s * .2), (s * .5, s * .05)]
    d.line(pts, fill=CREME, width=w, joint="curve")
    d.line([(s * .27, s * .62), (s * .42, s * .46), (s * .53, s * .56), (s * .72, s * .34)], fill=OR,
           width=w, joint="curve")
    d.polygon([(s * .76, s * .27), (s * .77, s * .43), (s * .63, s * .33)], fill=OR)


def i_calculette(d, s):
    w = int(s * 0.06)
    d.rounded_rectangle((s * .18, s * .05, s * .82, s * .95), radius=s * .08, outline=CREME, width=w)
    d.rectangle((s * .3, s * .17, s * .7, s * .33), fill=CYAN)
    r = s * 0.045
    for i in range(3):
        for j in range(3):
            x, y = s * (.33 + .17 * i), s * (.48 + .15 * j)
            d.ellipse((x - r, y - r, x + r, y + r), fill=OR if (i, j) == (2, 2) else CREME)


def i_code(d, s):
    w = int(s * 0.08)
    d.line([(s * .3, s * .25), (s * .08, s * .5), (s * .3, s * .75)], fill=CREME, width=w, joint="curve")
    d.line([(s * .7, s * .25), (s * .92, s * .5), (s * .7, s * .75)], fill=CREME, width=w, joint="curve")
    d.line([(s * .58, s * .15), (s * .42, s * .85)], fill=OR, width=w)


def i_tableur(d, s):
    w = int(s * 0.05)
    d.rounded_rectangle((s * .06, s * .12, s * .94, s * .88), radius=s * .06, outline=CYAN, width=w)
    d.rectangle((s * .06, s * .12, s * .94, s * .3), fill=BLEU)
    for x in (.36, .65):
        d.line([(s * x, s * .12), (s * x, s * .88)], fill=CYAN, width=w)
    for y in (.49, .68):
        d.line([(s * .06, s * y), (s * .94, s * y)], fill=CYAN, width=w)


def i_cloche(d, s):
    w = int(s * 0.05)
    pts = [(s * (.05 + .9 * i / 100), s * (.85 - .7 * math.exp(-((i - 50) / 17) ** 2))) for i in range(101)]
    d.line(pts, fill=CYAN, width=w, joint="curve")
    d.line([(s * .05, s * .87), (s * .95, s * .87)], fill=CYAN, width=int(w * .7))
    for y in range(int(s * .18), int(s * .85), int(s * .09)):
        d.line([(s * .5, y), (s * .5, y + s * .045)], fill=CREME, width=int(w * .6))


def i_survie(d, s):
    w = int(s * 0.05)
    d.line([(s * .12, s * .9), (s * .12, s * .08)], fill=CREME, width=w)
    d.line([(s * .1, s * .9), (s * .95, s * .9)], fill=CREME, width=w)
    pts = [(s * (.12 + .8 * i / 100), s * (.15 + .73 * (1 - math.exp(-i / 22)))) for i in range(101)]
    d.line(pts, fill=CYAN, width=w, joint="curve")


def formule(tex, taille, couleur):
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import mathtext
    from matplotlib.font_manager import FontProperties
    buf = io.BytesIO()
    mathtext.math_to_image(tex, buf, prop=FontProperties(size=taille, math_fontfamily="stix"), dpi=100,
                           format="png", color="black")
    buf.seek(0)
    gris = Image.open(buf).convert("L")
    alpha = gris.point(lambda v: 255 - v)
    im = Image.new("RGBA", gris.size, couleur + (255,))
    im.putalpha(alpha)
    return im.crop(alpha.getbbox())


def texte(im, xy, s, f, couleur, ancre="la", ombre=True):
    d = ImageDraw.Draw(im)
    if ombre:
        c = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(c).text((xy[0] + 3, xy[1] + 4), s, font=f, fill=(0, 0, 0, 170), anchor=ancre)
        im = Image.alpha_composite(im, c.filter(ImageFilter.GaussianBlur(4)))
        d = ImageDraw.Draw(im)
    d.text(xy, s, font=f, fill=couleur, anchor=ancre)
    return im


def ajuste(nom, taille, s, largeur):
    """Plus grande taille <= taille pour que le texte tienne dans la zone sûre."""
    while taille > 10 and police(nom, taille).getbbox(s)[2] > largeur:
        taille -= 1
    return police(nom, taille)


def pastille(im, xy, s, taille):
    f = police("black", taille)
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = d.textbbox((0, 0), s, font=f, anchor="ls")
    pad_x, pad_y = taille * 0.45, taille * 0.28
    w, h = (x1 - x0) + 2 * pad_x, (y1 - y0) + 2 * pad_y
    c = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(c).rounded_rectangle((xy[0], xy[1] + 6, xy[0] + w, xy[1] + h + 6), radius=h * .3,
                                        fill=(0, 0, 0, 150))
    im = Image.alpha_composite(im, c.filter(ImageFilter.GaussianBlur(6)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((xy[0], xy[1], xy[0] + w, xy[1] + h), radius=h * .3, fill=OR)
    d.text((xy[0] + pad_x - x0, xy[1] + pad_y - y0), s, font=f, fill=NUIT, anchor="ls")
    # rayons d'éclat, comme sur les maquettes
    cx, cy = xy[0] + w + 6, xy[1] + h * .3
    for ang in (-45, -15, 15):
        a = math.radians(ang)
        d.line([(cx + 18 * math.cos(a), cy + 18 * math.sin(a)), (cx + 44 * math.cos(a), cy + 44 * math.sin(a))],
               fill=OR, width=8)
    return im, w, h


def separateur(im, x, y0, y1):
    d = ImageDraw.Draw(im)
    d.line([(x, y0), (x, y1)], fill=OR, width=4)
    return im


def piliers(im, x0, x1, y, elements, taille_icone, taille_texte):
    n = len(elements)
    pas = (x1 - x0) / n
    plus_long = max((l for _, ls in elements for l in ls), key=lambda l: police("bold", taille_texte).getbbox(l)[2])
    f = ajuste("bold", taille_texte, plus_long, pas - 28)
    for i, (fn, lignes) in enumerate(elements):
        cx = x0 + pas * (i + 0.5)
        ic = icone(fn, taille_icone)
        im = coller(im, ic, (cx - taille_icone / 2, y))
        for k, ligne in enumerate(lignes):
            im = texte(im, (cx, y + taille_icone + 14 + k * taille_texte * 1.12), ligne, f, CREME, "mt")
        if i:
            im = separateur(im, x0 + pas * i, y + 10, y + taille_icone + 14 + taille_texte * 1.12 * len(lignes))
    return im


def soulignement(im, x0, x1, y):
    pts = bezier((x0, y + 6), (x0 + (x1 - x0) * .35, y - 6), (x0 + (x1 - x0) * .7, y - 4), (x1, y + 4))
    c = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    for i, p in enumerate(pts):
        r = 2 + 5 * math.sin(math.pi * i / (len(pts) - 1))
        d.ellipse((p[0] - r, p[1] - r, p[0] + r, p[1] + r), fill=OR)
    return Image.alpha_composite(im, c)


def base(logo, avec_logo=True):
    im = decor(fond())
    # John (sprite officiel john-prof-pouce, DEC-073), à gauche
    john = Image.open(JOHN).convert("RGBA")
    hj = 395
    john = john.resize((round(john.width * hj / john.height), hj), Image.LANCZOS)
    ombre = Image.new("RGBA", john.size, (0, 0, 0, 0))
    ombre.putalpha(john.getchannel("A").point(lambda a: int(a * .55)))
    im = coller(im, ombre.filter(ImageFilter.GaussianBlur(10)), (SUR[0] + 22, SUR[3] - hj + 4))
    im = coller(im, john, (SUR[0] + 14, SUR[3] - hj))
    if not avec_logo:
        return vague(im), SUR[0] + 14 + john.width + 50
    # logo officiel, réduit proportionnellement seulement
    lg = Image.open(MARQUE / logo).convert("RGBA")
    dl = 372
    lg = lg.resize((dl, dl), Image.LANCZOS)
    halo = Image.new("RGBA", (dl + 120, dl + 120), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((60, 60, dl + 60, dl + 60), fill=CYAN + (70,))
    xl = SUR[0] + 14 + john.width + 18
    im = coller(im, halo.filter(ImageFilter.GaussianBlur(28)), (xl - 60, 720 - dl / 2 - 60))
    im = coller(im, lg, (xl, 720 - dl / 2))
    im = vague(im)
    return im, xl + dl + 46


def ligne_formules(im, x0, x1, y, h):
    """Cloche, P(A|B) | E(X) | S(t), répartis sur [x0, x1]."""
    elems = [icone(i_cloche, h),
             formule(r"$P(A\,|\,B)=\dfrac{P(A\cap B)}{P(B)}$", 21, CREME),
             formule(r"$E(X)=\sum\, x\,p(x)$", 22, CREME),
             icone(i_survie, h)]
    larg = sum(e.width for e in elems)
    esp = (x1 - x0 - larg) / (len(elems) - 1)
    x = x0
    for i, e in enumerate(elems):
        im = coller(im, e, (x, y + (h - e.height) / 2))
        x += e.width
        if i in (1, 2):
            im = separateur(im, x + esp / 2, y + h * .15, y + h * .85)
        x += esp
    return im


def banniere_langue(logo, pastille_txt, slogan, labels):
    im, x0 = base(logo)
    x1 = SUR[2] - 10
    im = ligne_formules(im, x0, x1, SUR[1] + 8, 76)
    im, pw, ph = pastille(im, (x0, SUR[1] + 112), pastille_txt, 44)
    im = texte(im, (x0, SUR[1] + 112 + ph + 18), slogan, ajuste("bolditalic", 52, slogan, x1 - x0), CREME)
    im = soulignement(im, x0 + 10, x0 + 560, SUR[1] + 112 + ph + 92)
    im = piliers(im, x0 - 30, x1, SUR[1] + 296, [(i_barres, [labels[0]]), (i_de, [labels[1]]),
                                                  (i_bouclier, [labels[2]])], 56, 30)
    return im


def titre(im, x, y, taille):
    """« Actu-Basics » écrit dans les couleurs du mot du logo (crème puis or)."""
    f = police("black", taille)
    im = texte(im, (x, y), "Actu-", f, CREME, "ls")
    w = ImageDraw.Draw(im).textlength("Actu-", font=f)
    im = texte(im, (x + w, y), "Basics", f, OR, "ls")
    return im, w + ImageDraw.Draw(im).textlength("Basics", font=f)


def banniere_langue_sans_logo(pastille_txt, slogan, labels):
    im, x0 = base(None, avec_logo=False)
    x1 = SUR[2] - 10
    im = ligne_formules(im, x0 + 40, x1 - 40, SUR[1] + 6, 70)
    im, wt = titre(im, x0, SUR[1] + 168, 92)
    if pastille_txt:  # JG 19/12 : plus de mention de langue (la langue se lit au slogan et au nom de la chaîne)
        im, pw, ph = pastille(im, (x0 + wt + 30, SUR[1] + 104), pastille_txt, 44)
    f = ajuste("bolditalic", 50, slogan, x1 - x0)
    im = texte(im, (x0 + 4, SUR[1] + 186), slogan, f, CREME)
    im = soulignement(im, x0 + 10, x0 + 620, SUR[1] + 254)
    im = piliers(im, x0 - 10, x1, SUR[1] + 276, [(i_barres, [labels[0]]), (i_de, [labels[1]]),
                                                  (i_bouclier, [labels[2]])], 54, 32)
    return im


def banniere_excel_sans_logo():
    im, x0 = base(None, avec_logo=False)
    x1 = SUR[2] - 10
    xi = x0 + 260
    for k, fn in enumerate((i_barres, i_tableur)):
        im = coller(im, icone(fn, 62), (xi + k * 130, SUR[1] + 8))
        im = separateur(im, xi + k * 130 + 96, SUR[1] + 16, SUR[1] + 64)
    im = texte(im, (xi + 2 * 130 + 6, SUR[1] + 40), "Σ", police("bold", 70), CREME, "lm")
    im, wt = titre(im, x0, SUR[1] + 168, 92)
    im, pw, ph = pastille(im, (x0 + wt + 30, SUR[1] + 92), "Excel", 58)
    t = "Learn Excel. Understand data. Work smarter."
    im = texte(im, (x0 + 4, SUR[1] + 188), t, ajuste("bolditalic", 40, t, x1 - x0), CREME)
    im = soulignement(im, x0 + 10, x0 + 640, SUR[1] + 246)
    im = piliers(im, x0 - 10, x1, SUR[1] + 262, [(i_calculette, ["Essential", "Functions"]),
                                                  (i_barres, ["Data", "Analysis"]),
                                                  (i_code, ["Automation", "(VBA)"]),
                                                  (i_bouclier, ["Actuarial", "Applications"])], 48, 28)
    return im


def couverture_facebook(slogan="Éveiller par les chiffres.", labels=("Statistiques", "Probabilités", "Actuariat")):
    """Couverture de la page Facebook (française) : 1640 x 624, contenu dans la partie centrale
    visible aussi sur téléphone (environ 1110 px de large). Excel et les trois parcours."""
    global SUR
    ox, oy = (W - 1640) // 2, (H - 624) // 2
    ancien = SUR
    SUR = (ox + 262, oy + 40, ox + 1378, oy + 546)
    try:
        im, x0 = base(None, avec_logo=False)
        x1 = SUR[2] - 6
        im = ligne_formules(im, x0 + 10, x1 - 10, SUR[1] + 10, 64)
        im, wt = titre(im, x0, SUR[1] + 205, 96)
        im = texte(im, (x0 + 4, SUR[1] + 232), slogan, ajuste("bolditalic", 50, slogan, x1 - x0), CREME)
        im = soulignement(im, x0 + 10, x0 + 560, SUR[1] + 306)
        # JG 19/12 : la page Excel a sa propre couverture ; ici les trois parcours seulement, sans mention de langue.
        im = piliers(im, x0 - 20, x1 + 10, SUR[1] + 350, [(i_barres, [labels[0]]), (i_de, [labels[1]]),
                                                          (i_bouclier, [labels[2]])], 50, 26)
    finally:
        SUR = ancien
    return im.crop((ox, oy, ox + 1640, oy + 624))


def couverture_facebook_excel():
    """Couverture de la page Facebook Excel : 1640 x 624, même zone utile que couverture_facebook()."""
    global SUR
    ox, oy = (W - 1640) // 2, (H - 624) // 2
    ancien = SUR
    SUR = (ox + 262, oy + 40, ox + 1378, oy + 546)
    try:
        im, x0 = base(None, avec_logo=False)
        x1 = SUR[2] - 6
        xi = x0 + 150
        for k, fn in enumerate((i_barres, i_tableur)):
            im = coller(im, icone(fn, 58), (xi + k * 124, SUR[1] + 18))
            im = separateur(im, xi + k * 124 + 90, SUR[1] + 26, SUR[1] + 70)
        im = texte(im, (xi + 2 * 124 + 6, SUR[1] + 48), "Σ", police("bold", 66), CREME, "lm")
        im, wt = titre(im, x0, SUR[1] + 190, 80)
        im, pw, ph = pastille(im, (x0 + 4, SUR[1] + 208), "Excel", 44)
        t = "Learn Excel. Understand data. Work smarter."
        im = texte(im, (x0 + 4, SUR[1] + 208 + ph + 14), t, ajuste("bolditalic", 34, t, x1 - x0), CREME)
        im = soulignement(im, x0 + 10, x0 + 520, SUR[1] + 208 + ph + 64)
        im = piliers(im, x0 - 20, x1 + 10, SUR[1] + 372, [(i_calculette, ["Essential", "Functions"]),
                                                          (i_barres, ["Data", "Analysis"]),
                                                          (i_code, ["Automation", "(VBA)"]),
                                                          (i_bouclier, ["Actuarial", "Applications"])], 40, 22)
    finally:
        SUR = ancien
    return im.crop((ox, oy, ox + 1640, oy + 624))


def banniere_excel():
    im, x0 = base("logo-dark-en.png")
    x1 = SUR[2] - 10
    im, pw, ph = pastille(im, (x0, SUR[1] + 22), "Excel", 64)
    # icônes : barres | tableur | sigma
    xi = x0 + pw + 70
    for k, fn in enumerate((i_barres, i_tableur)):
        im = coller(im, icone(fn, 72), (xi + k * 140, SUR[1] + 26))
        im = separateur(im, xi + k * 140 + 106, SUR[1] + 36, SUR[1] + 92)
    im = texte(im, (xi + 2 * 140 + 10, SUR[1] + 62), "Σ", police("bold", 80), CREME, "lm")
    im = texte(im, (x0, SUR[1] + 22 + ph + 22), "Learn Excel. Understand data. Work smarter.",
               ajuste("bolditalic", 38, "Learn Excel. Understand data. Work smarter.", x1 - x0), CREME)
    im = soulignement(im, x0 + 10, x0 + 600, SUR[1] + 22 + ph + 80)
    im = piliers(im, x0 - 30, x1, SUR[1] + 232, [(i_calculette, ["Essential", "Functions"]),
                                                  (i_barres, ["Data", "Analysis"]),
                                                  (i_code, ["Automation", "(VBA)"]),
                                                  (i_bouclier, ["Actuarial", "Applications"])], 54, 27)
    return im


def main():
    sortie = Path(sys.argv[1]) if len(sys.argv) > 1 else MARQUE / "bannieres"
    sortie.mkdir(parents=True, exist_ok=True)
    # Version retenue par JG le 17/12 : sans le disque du logo (déjà la photo de profil de la chaîne),
    # titre « Actu-Basics » aux couleurs du mot du logo. Les fonctions avec logo restent disponibles.
    bannieres = {
        "banniere-actu-basics-fr": banniere_langue_sans_logo(None, "Éveiller par les chiffres.",
                                                             ["Statistiques", "Probabilités", "Actuariat"]),
        "banniere-actu-basics-en": banniere_langue_sans_logo(None, "Enlightening through numbers.",
                                                             ["Statistics", "Probability", "Actuarial Science"]),
        "banniere-actu-basics-excel": banniere_excel_sans_logo(),
    }
    couverture_facebook().convert("RGB").save(sortie / "couverture-facebook-actu-basics-fr-1640x624.png",
                                              optimize=True)
    couverture_facebook("Enlightening through numbers.",
                        ("Statistics", "Probability", "Actuarial Science")).convert("RGB").save(
        sortie / "couverture-facebook-actu-basics-en-1640x624.png", optimize=True)
    couverture_facebook_excel().convert("RGB").save(sortie / "couverture-facebook-actu-basics-excel-1640x624.png",
                                                    optimize=True)
    print("écrit couvertures Facebook")
    for nom, im in bannieres.items():
        im = im.convert("RGB")
        im.save(sortie / f"{nom}-youtube-2560x1440.png", optimize=True)
        cx, cy = W // 2, H // 2
        im.crop((cx - 1086, cy - 362, cx + 1086, cy + 362)).save(sortie / f"{nom}-2172x724.png", optimize=True)
        print("écrit", nom)


if __name__ == "__main__":
    main()
