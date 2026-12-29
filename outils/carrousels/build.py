"""Carrousels de lecture des chaînes Actu-Basics FR, Actu-Basics EN et Excel (JG, 29/12/2026).

Même format que le carrousel d'anglais validé par JG le 29/12 (A1-012 « No -s on advice ») : une idée par
image, rythme de quelqu'un qui lit pour apprendre, voix, pause avant le corrigé, dernière image d'abonnement.
HumanKind Rising n'est pas concerné.

Usage : python3 outils/carrousels/build.py outils/carrousels/contenus/<id>.py <sortie> [fr|en]
  -> <sortie>/html/NN.html puis, avec rendu.js : instagram/slide-NN.jpg (1080 × 1350, avec logo),
     tiktok/slide-NN.jpg (1080 × 1920, sans logo : DEC-071) et video/slide-NN.jpg (1080 × 1920, avec logo),
     le contenu restant dans la zone centrale 4:5 (marges de l'interface TikTok et Reels).

Le fichier de contenu définit CHAINE ("ab-fr" | "ab-en" | "excel-fr"), TAG, S {n: (thème, HTML)},
V {n: [phrases lues]} et EXO (numéro de l'image « À toi », suivie d'une pause avant le corrigé).
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[1]
MARQUE = RACINE / "assets" / "brand" / "actu-basics"
PERSOS = RACINE / "assets" / "personnages" / "manga"
KATEX = Path(os.environ.get("KATEX_DIST", "/tmp/carr/node_modules/katex/dist"))

CHAINES = {
    "ab-fr": {"nom": "Actu-Basics", "logo": MARQUE / "logo-dark.png", "glisse": "Glisse →", "fin": "Enregistre ✦",
              "accent": "#F2B134", "accent2": "#3BA3F5", "fond": "#0B1526", "fond2": "#1d3357", "lang": "fr"},
    "ab-en": {"nom": "Actu-Basics", "logo": MARQUE / "logo-dark-en.png", "glisse": "Swipe →", "fin": "Save it ✦",
              "accent": "#F2B134", "accent2": "#3BA3F5", "fond": "#0B1526", "fond2": "#1d3357", "lang": "en"},
    "excel-fr": {"nom": "Actu-Basics Excel", "logo": MARQUE / "icones" / "icone-carree-excel-dark-1024.png",
                 "glisse": "Glisse →", "fin": "Enregistre ✦", "accent": "#33C481", "accent2": "#F2B134",
                 "fond": "#0B1526", "fond2": "#123a2c", "lang": "fr"},
}


def css(c, H=1350, O=0):
    return f"""
:root {{ --acc: {c['accent']}; --acc2: {c['accent2']}; --nuit: {c['fond']}; --nuit2: {c['fond2']};
  --creme: #F5F3EE; --creme2: #EAE6DC; --encre: #0B1526; --gris: #5A6478; --rouge: #E5484D; --juste: #2E9E62; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1080px; height: {H}px; overflow: hidden; }}
body {{ font-family: Inter, sans-serif; -webkit-font-smoothing: antialiased; }}
.slide {{ position: relative; width: 1080px; height: {H}px; overflow: hidden; }}
main {{ position: absolute; top: {140+O}px; bottom: {130+O}px; left: 88px; right: 88px; display: flex; flex-direction: column; justify-content: center; }}
.dark {{ background: radial-gradient(1200px 800px at 88% -8%, var(--nuit2) 0%, var(--nuit) 58%) var(--nuit); color: #F5F3EE; }}
.light {{ background: linear-gradient(180deg, var(--creme) 0%, var(--creme2) 100%); color: var(--encre); }}
.grille {{ position: absolute; inset: 0; pointer-events: none; opacity: .06;
  background-image: linear-gradient(currentColor 1px, transparent 1px), linear-gradient(90deg, currentColor 1px, transparent 1px);
  background-size: 54px 54px; }}
.top {{ position: absolute; top: {56+O}px; left: 88px; right: 88px; display: flex; justify-content: space-between; align-items: center; }}
.pill {{ font-weight: 800; font-size: 22px; letter-spacing: .14em; padding: 11px 22px; border-radius: 999px; }}
.dark .pill {{ background: var(--acc); color: var(--nuit); }}
.light .pill {{ background: var(--nuit); color: var(--acc); }}
.count {{ font-weight: 700; font-size: 24px; letter-spacing: .08em; opacity: .65; }}
.foot {{ position: absolute; bottom: {50+O}px; left: 88px; right: 88px; display: flex; justify-content: space-between; align-items: center; font-size: 23px; font-weight: 700; letter-spacing: .03em; }}
.foot .brand {{ display: flex; align-items: center; gap: 14px; opacity: .85; }}
.foot .brand img {{ width: 46px; height: 46px; border-radius: 10px; }}
.foot .swipe {{ color: var(--acc); }}
.light .foot .swipe {{ color: var(--encre); }}
.sanslogo .foot .brand img, .sanslogo .logo {{ display: none !important; }}
.sanslogo .foot .brand {{ font-size: 20px; opacity: .6; }}
h1 {{ font-family: 'Inter Display', Inter; font-weight: 800; font-size: 92px; line-height: 1.02; letter-spacing: -.015em; }}
h2 {{ font-family: 'Inter Display', Inter; font-weight: 800; font-size: 66px; line-height: 1.06; letter-spacing: -.01em; }}
.kicker {{ font-weight: 800; font-size: 25px; letter-spacing: .16em; text-transform: uppercase; color: var(--acc); margin-bottom: 24px; }}
.light .kicker {{ color: #9A6A00; }}
.excel .light .kicker, .light.excel .kicker {{ color: #1A7F4E; }}
p.lead {{ font-size: 36px; line-height: 1.42; font-weight: 500; }}
.dark p.lead {{ color: #D5DCE8; }}
.light p.lead {{ color: #2A3346; }}
.hl {{ color: var(--acc); }}
.light .hl {{ color: #B07A00; }}
.light.excel .hl {{ color: #1A7F4E; }}
.bleu {{ color: var(--acc2); }}
.card {{ border-radius: 26px; padding: 34px 40px; }}
.light .card {{ background: #fff; box-shadow: 0 2px 0 rgba(11,21,38,.06), 0 18px 40px -18px rgba(11,21,38,.28); }}
.dark .card {{ background: rgba(255,255,255,.06); border: 1.5px solid rgba(255,255,255,.13); }}
.wrong, .right {{ display: flex; gap: 22px; align-items: baseline; font-size: 44px; line-height: 1.25; font-weight: 600; }}
.mark {{ flex: none; width: 54px; height: 54px; border-radius: 50%; display: inline-flex; align-items: center; justify-content: center; font-weight: 800; font-size: 30px; transform: translateY(6px); color: #fff; }}
.wrong .mark {{ background: var(--rouge); }}
.right .mark {{ background: var(--juste); }}
.wrong .t {{ text-decoration: line-through; text-decoration-color: var(--rouge); text-decoration-thickness: 4px; }}
.note {{ font-size: 28px; line-height: 1.38; margin-top: 10px; color: var(--gris); }}
.dark .note {{ color: #A9B6CB; }}
.lab {{ font-weight: 800; letter-spacing: .1em; font-size: 22px; text-transform: uppercase; color: var(--gris); }}
.dark .lab {{ color: #A9B6CB; }}
.f {{ font-size: 40px; margin-top: 10px; }}
.katex {{ font-size: 1.04em; }}
.num {{ display: inline-flex; width: 46px; height: 46px; border-radius: 50%; align-items: center; justify-content: center; font-weight: 800; font-size: 26px; background: var(--acc); color: var(--nuit); margin-right: 16px; flex: none; }}
.perso {{ position: absolute; pointer-events: none; }}
.mono {{ font-family: 'DejaVu Sans Mono', monospace; font-weight: 700; }}
/* mini-feuille Excel */
.xl {{ border-collapse: collapse; font-size: 30px; background: #fff; color: #1f1f1f; border-radius: 10px; overflow: hidden; }}
.xl th {{ background: #E8EBEF; color: #555; font-weight: 600; font-size: 22px; padding: 6px 0; border: 1px solid #C9CED6; }}
.xl td {{ border: 1px solid #D5D9E0; padding: 10px 14px; height: 58px; }}
.xl td.rh {{ background: #E8EBEF; color: #555; font-size: 22px; text-align: center; width: 54px; padding: 0; }}
.xl td.sel {{ outline: 4px solid #1A7F4E; outline-offset: -3px; }}
.xl td.err {{ background: #FDECEC; color: #C42B1C; font-weight: 700; }}
.xl td.ok {{ background: #E7F6EE; color: #1A6B40; font-weight: 700; }}
.xl td.vide {{ background: #FFF7DD; }}
.barre {{ display: flex; align-items: center; gap: 0; background: #fff; color: #1f1f1f; border-radius: 10px; font-size: 30px; border: 1px solid #C9CED6; margin-bottom: 14px; }}
.barre .nom {{ width: 120px; padding: 10px 16px; border-right: 1px solid #C9CED6; font-size: 26px; color: #555; }}
.barre .fx {{ padding: 10px 14px; color: #888; font-style: italic; border-right: 1px solid #C9CED6; }}
.barre .fo {{ padding: 10px 18px; font-family: 'DejaVu Sans Mono', monospace; font-weight: 700; }}
.dollar {{ color: #C42B1C; }}
"""


def page(c, n, total, tag, theme, corps, sanslogo, excel, H=1350, O=0):
    pied = f'<span class="swipe">{c["glisse"] if n < total else c["fin"]}</span>'
    return f"""<!DOCTYPE html><html lang="{c['lang']}"><head><meta charset="utf-8">
<link rel="stylesheet" href="file://{KATEX}/katex.min.css">
<script src="file://{KATEX}/katex.min.js"></script>
<script src="file://{KATEX}/contrib/auto-render.min.js"></script>
<style>{css(c, H, O)}</style></head>
<body class="{'sanslogo' if sanslogo else ''} {'excel' if excel else ''}"><div class="slide {theme} {'excel' if excel else ''}"><div class="grille"></div>
<div class="top"><span class="pill">{tag}</span><span class="count">{n:02d} / {total}</span></div>
<main>{corps}</main>
<div class="foot"><span class="brand"><img src="file://{c['logo']}">{c['nom']}</span>{pied}</div>
</div>
<script>renderMathInElement(document.body,{{delimiters:[{{left:'\\\\(',right:'\\\\)',display:false}}],throwOnError:true}});
document.fonts.ready.then(()=>{{const m=document.querySelector('main');document.body.dataset.deborde=(m.scrollHeight>m.clientHeight+2)?'1':'0';document.body.dataset.pret='1'}});</script>
</body></html>"""


def typo_fr(html):
    """Espaces insécables du français, sans toucher aux balises ni aux formules \\( … \\)."""
    morceaux = re.split(r"(<[^>]+>|\\\(.*?\\\))", html, flags=re.S)
    for i in range(0, len(morceaux), 2):
        t = morceaux[i]
        t = re.sub(r" ([:;?!»])", "\u00a0\\1", t)
        t = t.replace("« ", "«\u00a0")
        t = re.sub(r"(\d) (\d{3})", "\\1\u202f\\2", t)
        t = re.sub(r"(\d) (%|€|°)", "\\1\u00a0\\2", t)
        morceaux[i] = t
    return "".join(morceaux)


def charger(contenu, lang=""):
    g = {"PERSOS": PERSOS, "MARQUE": MARQUE, "LANG": lang}
    exec(Path(contenu).read_text(encoding="utf-8"), g)
    return g


def main():
    contenu, sortie = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    g = charger(contenu, sys.argv[3] if len(sys.argv) > 3 else "")
    c = CHAINES[g["CHAINE"]]
    S = g["S"]
    total = len(S)
    html = sortie / "html"
    html.mkdir(parents=True, exist_ok=True)
    taches = []
    for n, (theme, corps) in S.items():
        if c["lang"] == "fr":
            corps = typo_fr(corps)
        for variante, sanslogo, H, O in (("insta", False, 1350, 0), ("tiktok", True, 1920, 285), ("video", False, 1920, 285)):
            f = html / f"{n:02d}-{variante}.html"
            f.write_text(page(c, n, total, g["TAG"], theme, corps, sanslogo, g["CHAINE"].startswith("excel"), H, O),
                         encoding="utf-8")
            taches.append({"html": str(f), "png": str(html / f"{n:02d}-{variante}.png"), "h": H})
    (sortie / "taches.json").write_text(json.dumps(taches), encoding="utf-8")
    subprocess.run(["node", str(ICI / "rendu.js"), str(sortie / "taches.json")], check=True)
    from PIL import Image
    for d, v in (("instagram", "insta"), ("tiktok", "tiktok"), ("video", "video")):
        (sortie / d).mkdir(exist_ok=True)
        for n in S:
            Image.open(html / f"{n:02d}-{v}.png").convert("RGB").save(sortie / d / f"slide-{n:02d}.jpg", quality=94)
    print(f"{total} images -> {sortie}")


if __name__ == "__main__":
    main()
