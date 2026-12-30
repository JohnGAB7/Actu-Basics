"""Fiches-résumé en PDF gratuit sur le site (DEC-067).

Chaque `docs/storyboards/<épisode>/fiche-resume-<langue>.md` devient `docs/fiches/<épisode>-<langue>.pdf`
(logo officiel, slogan, lien vers le site) ; `docs/fiches/index.html` les liste, FR et EN.

    python outils/fiches_pdf/generer.py

Outils : pandoc (Markdown → HTML) et le Chromium de Playwright (HTML → PDF, format A4), via Node.
"""
from __future__ import annotations

import base64
import html
import re
import subprocess
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
SOURCES = RACINE / "docs" / "storyboards"
SORTIE = RACINE / "docs" / "fiches"
LOGO = {"fr": RACINE / "assets/brand/actu-basics/logo-dark.png",          # fond clair : variante sombre
        "en": RACINE / "assets/brand/actu-basics/logo-dark-en.png"}      # (production/charte.yaml, sur_fond_clair)
SLOGAN = {"fr": "Éveiller par les chiffres.", "en": "Enlightening through numbers."}
PIED = {"fr": "Fiche gratuite · actu-basics · Actu-Basics Assurance est une entreprise fictive.",
        "en": "Free summary sheet · actu-basics · Actu-Basics Insurance is a fictional company."}

CSS = """
@page { size: A4; margin: 14mm 14mm 16mm 14mm; }
body { font-family: "DejaVu Sans", Arial, sans-serif; font-size: 10.2pt; color: #0B1526; line-height: 1.38; }
header { display: flex; align-items: center; justify-content: space-between; border-bottom: 3px solid #F2B134;
         padding-bottom: 6px; margin-bottom: 10px; }
header img { height: 46px; }
header .slogan { font-style: italic; color: #3E7CB1; }
h1 { font-size: 15pt; margin: 4px 0 6px; } h2 { font-size: 12pt; color: #3E7CB1; margin: 12px 0 4px;
     border-left: 5px solid #E66000; padding-left: 6px; } h3 { font-size: 10.8pt; }
table { border-collapse: collapse; width: 100%; margin: 6px 0; font-size: 9.4pt; }
th { background: #0B1526; color: #fff; } th, td { border: 1px solid #9aa7b5; padding: 3px 6px; text-align: left; }
tr:nth-child(even) td { background: #F5F3EE; }
code { font-family: "DejaVu Sans Mono", monospace; }
h2 { break-after: avoid; }
footer { margin-top: 14px; border-top: 1px solid #9aa7b5; padding-top: 4px; font-size: 8.4pt; color: #55606c; }
"""


def _fragment(md: Path) -> str:
    r = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5", str(md)], capture_output=True, text=True, check=True)
    return r.stdout


def _page(md: Path, langue: str) -> str:
    logo = base64.b64encode(LOGO[langue].read_bytes()).decode()
    return (f'<!doctype html><html lang="{langue}"><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<header><img src="data:image/png;base64,{logo}" alt="ACTU-BASICS">'
            f'<span class="slogan">{SLOGAN[langue]}</span></header>{_fragment(md)}'
            f'<footer>{PIED[langue]}</footer></body></html>')


def _titre(md: Path) -> str:
    texte = md.read_text(encoding="utf-8")
    gras = re.search(r"^\*\*(.+?)\*\*\s*$", texte, re.M)
    titre = re.search(r"^#\s+(.+)$", texte, re.M)
    return (gras or titre).group(1).strip() if (gras or titre) else md.parent.name


def _pdf(pages: list[tuple[Path, Path]]) -> None:
    """Un seul lancement de Chromium pour toutes les fiches."""
    paires = ",".join(f"[{str(h)!r},{str(p)!r}]".replace("'", '"') for h, p in pages)
    script = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const pg=await b.newPage();"
              f"for(const [h,p] of [{paires}]){{await pg.goto('file://'+h);"
              "await pg.pdf({path:p,format:'A4',printBackground:true,preferCSSPageSize:true});}"
              "await b.close();})().catch(e=>{console.error(e);process.exit(1);});")
    subprocess.run(["node", "-e", script], check=True)


# Thème clair ou sombre du site (assets/js/theme.js), appliqué avant l'affichage pour éviter un clignotement.
THEME = ('<script>(function(){var t=null;try{t=localStorage.getItem("ab-theme")}catch(e){}if(!t)t=window.matchMedia&&matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light";document.documentElement.setAttribute("data-theme",t)})();</script>'
         '<script src="../assets/js/theme.js" defer></script>')


def _index(fiches: list[tuple[str, str, str]]) -> str:
    lignes = {"fr": [], "en": []}
    for episode, langue, titre in fiches:
        lignes[langue].append(f'<li><a href="{episode}-{langue}.pdf">{html.escape(titre)}</a></li>')
    return ('<!doctype html><html lang="fr"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Fiches-résumé gratuites · ACTU-BASICS</title><link rel="stylesheet" href="../assets/css/main.css">'
            f'{THEME}</head><body><main id="contenu"><section class="section"><div class="container">'
            '<span class="eyebrow">Gratuit · Free</span><h1>Fiches-résumé des vidéos</h1>'
            "<p>Une page par épisode : définitions, formules, méthode, erreurs fréquentes et exercices corrigés.</p>"
            f'<h2>Français</h2><ul>{"".join(lignes["fr"])}</ul>'
            f'<h2 lang="en">English</h2><ul lang="en">{"".join(lignes["en"])}</ul>'
            '<p><a href="../index.html">← ACTU-BASICS</a></p></div></section></main></body></html>\n')


def main() -> None:
    SORTIE.mkdir(parents=True, exist_ok=True)
    fiches, pages = [], []
    with tempfile.TemporaryDirectory() as tmp:
        for md in sorted(SOURCES.glob("*/fiche-resume-*.md")):
            langue = md.stem.rsplit("-", 1)[-1]
            if langue not in LOGO:
                continue
            h = Path(tmp) / f"{md.parent.name}-{langue}.html"
            h.write_text(_page(md, langue), encoding="utf-8")
            pages.append((h, SORTIE / f"{md.parent.name}-{langue}.pdf"))
            fiches.append((md.parent.name, langue, _titre(md)))
        if pages:
            _pdf(pages)
    # La page docs/fiches/index.html (et /en/sheets/) est construite avec tout le site général (JG, 30/12/2026).
    subprocess.run(["python3", str(RACINE / "labs" / "tools" / "site_general.py")], check=True)
    for episode, langue, titre in fiches:
        print(f"  {episode}-{langue}.pdf  {titre}")


if __name__ == "__main__":
    main()
