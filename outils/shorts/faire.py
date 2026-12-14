"""Shorts verticaux (TikTok, YouTube Shorts) découpés dans une vidéo longue manga déjà rendue.

DEC-067 (point 5), DEC-071, DEC-072. Repris de la description du `faire.py` du fil « Concevoir les leçons »
(vidéo 1, annonce du 14/12 dans l'issue #88) et versionné ici pour toutes les sessions. Ne touche pas au moteur.

    python outils/shorts/faire.py CONFIG.yaml LANGUE VIDEO.mp4 SOUS-TITRES.srt SORTIE/

Image 1080 × 1920 : fond = la vidéo floutée ; en haut, « Actu-Basics · Parcours statistique N » en petit et
effacé (jamais de logo, DEC-071), puis le titre du Short ; au centre la page manga ; dessous, les sous-titres
incrustés ; carte de fin « lien dans la bio » (aucune mention de YouTube). Les marges respectent `zone_ui` de
TikTok (`production/plateformes.yaml`). Les Shorts sont définis par des numéros de blocs du fichier de
sous-titres (FR et EN ont les mêmes blocs, une réplique de voix par bloc).

Configuration (YAML) :
    marque: {fr: "Actu-Basics · Parcours statistique 2", en: "Actu-Basics · Statistics path 2"}
    fin: {fr: "Le cours complet : lien dans la bio", en: "Full lesson: link in bio"}
    shorts:
      - {blocs: [12, 19], titre: {fr: "…", en: "…"}, legende: {fr: "…", en: "…"}, hashtags: {fr: […], en: […]}}
"""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFont

RACINE = Path(__file__).resolve().parents[2]
POLICES = RACINE / "production" / "polices"
L, H = 1080, 1920
ENCRE, JAUNE, IVOIRE = (11, 21, 38), (242, 177, 52), (245, 243, 238)
ZONE = yaml.safe_load((RACINE / "production/plateformes.yaml").read_text(encoding="utf-8"))["plateformes"]["tiktok"]["zone_ui"]
GAUCHE, DROITE = ZONE["gauche"], L - ZONE["droite"]          # 60 → 910 : texte hors des boutons de droite
Y_MARQUE, Y_TITRE = ZONE["haut"] + 40, ZONE["haut"] + 90     # 200, 250
Y_VIDEO, LARG_VIDEO = 560, 1040                              # page manga 1040 × 585, centrée
Y_SOUS_TITRES, BAS_MAX = Y_VIDEO + 585 + 40, H - ZONE["bas"]  # 1185 → 1440
FIN_S = 3.0


def police(nom: str, taille: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(POLICES / nom), taille)


def lire_srt(chemin: Path) -> dict[int, tuple[float, float, str]]:
    def sec(t: str) -> float:
        h, m, s = t.replace(",", ".").split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)
    blocs = {}
    for bloc in re.split(r"\n\s*\n", chemin.read_text(encoding="utf-8-sig").strip()):
        lignes = bloc.strip().splitlines()
        if len(lignes) < 2 or "-->" not in lignes[1]:
            continue
        a, b = (x.strip() for x in lignes[1].split("-->"))
        blocs[int(lignes[0])] = (sec(a), sec(b), " ".join(lignes[2:]).strip())
    return blocs


def couper(texte: str, f: ImageFont.FreeTypeFont, largeur: int) -> list[str]:
    # « ? ! : ; % » ou un guillemet fermant ne commence jamais une ligne.
    texte = re.sub(r"\s+([?!:;»%])", "\u00a0\\1", texte).replace("« ", "«\u00a0")
    mots, lignes, cour = texte.split(" "), [], ""
    for m in mots:
        essai = (cour + " " + m).strip()
        if f.getlength(essai) <= largeur or not cour:
            cour = essai
        else:
            lignes.append(cour)
            cour = m
    return lignes + ([cour] if cour else [])


def texte_contour(d: ImageDraw.ImageDraw, xy, txt, f, rempli, contour, ep):
    d.text(xy, txt, font=f, fill=rempli, stroke_width=ep, stroke_fill=contour)


def calque_haut(marque: str, titre: str) -> Image.Image:
    im = Image.new("RGBA", (L, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    fm = police("ComicNeue-Bold.ttf", 30)
    d.text(((L - fm.getlength(marque)) / 2, Y_MARQUE), marque, font=fm, fill=IVOIRE + (150,))
    ft = police("Bangers-Regular.ttf", 84)
    lignes = couper(titre, ft, DROITE - GAUCHE)
    while len(lignes) > 3:
        ft = police("Bangers-Regular.ttf", ft.size - 6)
        lignes = couper(titre, ft, DROITE - GAUCHE)
    y = Y_TITRE
    for li in lignes:
        texte_contour(d, ((L - ft.getlength(li)) / 2, y), li, ft, JAUNE, ENCRE, 6)
        y += int(ft.size * 1.05)
    if y > Y_VIDEO - 10:
        raise SystemExit(f"Titre trop long : {titre!r}")
    return im


def decouper_long(texte: str, max_car: int = 150) -> list[str]:
    """Coupe un sous-titre trop long en groupes de phrases (après « . ! ? … »), pour rester en grande police."""
    if len(texte) <= max_car:
        return [texte]
    phrases = re.split(r"(?<=[.!?…])\s+(?=[A-ZÀ-ÖØ-Ý«“])", texte)
    groupes, cour = [], ""
    for ph in phrases:
        if cour and len(cour) + 1 + len(ph) > max_car:
            groupes.append(cour)
            cour = ph
        else:
            cour = (cour + " " + ph).strip()
    return groupes + ([cour] if cour else [])


def calque_sous_titre(texte: str) -> Image.Image:
    im = Image.new("RGBA", (L, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = police("ComicNeue-Bold.ttf", 46)
    while True:
        lignes = couper(texte, f, DROITE - GAUCHE - 40)
        hauteur = len(lignes) * int(f.size * 1.2) + 30
        if Y_SOUS_TITRES + hauteur <= BAS_MAX or f.size <= 30:
            break
        f = police("ComicNeue-Bold.ttf", f.size - 4)
    d.rounded_rectangle((GAUCHE, Y_SOUS_TITRES, DROITE, Y_SOUS_TITRES + hauteur), 22, fill=ENCRE + (200,))
    y = Y_SOUS_TITRES + 15
    for li in lignes:
        d.text(((GAUCHE + DROITE - f.getlength(li)) / 2, y), li, font=f, fill=IVOIRE)
        y += int(f.size * 1.2)
    return im


def calque_fin(texte: str) -> Image.Image:
    im = Image.new("RGBA", (L, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x0, x1 = (L - LARG_VIDEO) // 2, (L + LARG_VIDEO) // 2
    d.rounded_rectangle((x0, Y_VIDEO, x1, Y_VIDEO + 585), 30, fill=ENCRE + (235,), outline=JAUNE, width=8)
    f = police("Bangers-Regular.ttf", 92)
    lignes = couper(texte, f, LARG_VIDEO - 160)
    y = Y_VIDEO + (585 - len(lignes) * int(f.size * 1.1)) // 2
    for li in lignes:
        d.text(((L - f.getlength(li)) / 2, y), li, font=f, fill=JAUNE)
        y += int(f.size * 1.1)
    return im


def faire_short(video: Path, blocs: dict, n: int, s: dict, langue: str, conf: dict, sortie: Path, tmp: Path) -> Path:
    a, b = s["blocs"]
    debut = max(0.0, blocs[a][0] - 0.15)
    fin = blocs[b][1] + 0.5
    duree = fin - debut
    calques = [calque_haut(conf["marque"][langue], s["titre"][langue])]
    fen = []
    for k in range(a, b + 1):
        if k in blocs:
            t0, t1, txt = blocs[k]
            morceaux = decouper_long(txt)
            total = sum(len(m) for m in morceaux)
            for m in morceaux:                       # un long bloc est affiché phrase par phrase
                t_m = t0 + (t1 - t0) * len(m) / total
                calques.append(calque_sous_titre(m))
                fen.append((max(0, t0 - debut), min(duree, t_m - debut)))
                t0 = t_m
    calques.append(calque_fin(conf["fin"][langue]))
    fen = [(0, duree + FIN_S)] + fen + [(duree, duree + FIN_S)]
    entrees, chemins = [], []
    for i, c in enumerate(calques):
        p = tmp / f"c{n}-{i}.png"
        c.save(p)
        entrees += ["-i", str(p)]
    x_v = (L - LARG_VIDEO) // 2
    filtre = (f"[0:v]tpad=stop_mode=clone:stop_duration={FIN_S},split[f][p];"
              f"[f]scale=-2:{H},crop={L}:{H},boxblur=30:2,eq=brightness=-0.18[fond];"
              f"[p]scale={LARG_VIDEO}:-2[page];[fond][page]overlay={x_v}:{Y_VIDEO}[v0]")
    for i, (t0, t1) in enumerate(fen):
        filtre += f";[v{i}][{i + 1}:v]overlay=0:0:enable='between(t,{t0:.3f},{t1:.3f})'[v{i + 1}]"
    filtre += f";[0:a]apad=pad_dur={FIN_S}[a]"
    nom = sortie / f"short-{n}-{langue}.mp4"
    cmd = (["ffmpeg", "-y", "-v", "error", "-ss", f"{debut:.3f}", "-t", f"{duree:.3f}", "-i", str(video)] + entrees
           + ["-filter_complex", filtre, "-map", f"[v{len(fen)}]", "-map", "[a]", "-r", "30", "-c:v", "libx264",
              "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
              "-movflags", "+faststart", str(nom)])
    subprocess.run(cmd, check=True)
    return nom


def main() -> None:
    conf_p, langue, video, srt_p, sortie = sys.argv[1:6]
    conf = yaml.safe_load(Path(conf_p).read_text(encoding="utf-8"))
    sortie = Path(sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    blocs = lire_srt(Path(srt_p))
    legendes = [f"# Légendes TikTok / YouTube Shorts ({langue})\n"]
    with tempfile.TemporaryDirectory() as t:
        for n, s in enumerate(conf["shorts"], 1):
            nom = faire_short(Path(video), blocs, n, s, langue, conf, sortie, Path(t))
            d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                      str(nom)], capture_output=True, text=True, check=True).stdout)
            legendes.append(f"## Short {n} · {s['titre'][langue]} ({d:.0f} s)\n\n{s['legende'][langue]}\n\n"
                            f"{' '.join(s['hashtags'][langue])}\n")
            print(f"{nom.name} : {d:.1f} s")
    (sortie / f"LEGENDES-TIKTOK-{langue}.md").write_text("\n".join(legendes), encoding="utf-8")


if __name__ == "__main__":
    main()
