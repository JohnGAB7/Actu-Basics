"""Fiches-résumé en PDF sur le site (DEC-067).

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
PIED = {"fr": "Fiche résumé · actu-basics · Actu-Basics Assurance est une entreprise fictive.",
        "en": "Summary sheet · actu-basics · Actu-Basics Insurance is a fictional company."}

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
sup, sub { font-size: 0.72em; line-height: 0; }
math { font-size: 1.05em; } math[display=block] { margin: 4px 0; }
h2 { break-after: avoid; }
footer { margin-top: 14px; border-top: 1px solid #9aa7b5; padding-top: 4px; font-size: 8.4pt; color: #55606c; }
"""


_P1 = r"\((?:[^()<>]|\((?:[^()<>]|\((?:[^()<>]|\([^()<>]*\))*\))*\))+\)"      # parenthèses, jusqu'à quatre niveaux
_EXPOSANT = re.compile(rf"\^(?:({_P1})|\{{([^{{}}<>]+)\}}|([−-]?(?:\d+(?:[.,]\d+)?|[A-Za-zα-ω]+|∞)))")
_INDICE = re.compile(r"(?<=[A-Za-zÀ-ÿα-ωℓ₀₁₂)∫∬Σ])_(?:\{([^{}<>]+)\}|(\d+(?:[.,]\d+)?|[A-Za-zα-ω]+(?:,\d+)?|∞))")


def _formule(texte: str) -> str:
    def exposant(g: re.Match) -> str:
        if g[1] == "(k)" and g.string[g.end():g.end() + 1] == "(":      # M^(k)(0) : dérivée d'ordre k, pas une puissance
            return "<sup>(k)</sup>"
        return f"<sup>{_formule(g[1][1:-1] if g[1] else g[2] or g[3])}</sup>"
    texte = _EXPOSANT.sub(exposant, texte)
    return _INDICE.sub(lambda g: f"<sub>{g[1] or g[2]}</sub>", texte)


def exposants_indices(fragment: str) -> str:
    """Écrit v^(n+1) et f_X comme dans un livre (exposant, indice), hors balises et hors code."""
    morceaux, dans_code = re.split(r"(<[^>]+>)", fragment), 0
    for i, m in enumerate(morceaux):
        if i % 2:
            dans_code += m.startswith(("<code", "<pre", "<math")) - m.startswith(("</code", "</pre", "</math"))
        elif not dans_code:
            morceaux[i] = _formule(m)
    return "".join(morceaux)


_VIRGULE = re.compile(r"</mn>(?:<mrow>)?<mo[^>]*>,</mo>(?:</mrow>)?<mn>")


def nombres_a_virgule(texte_math: str) -> str:
    """0{,}45 et 1{,}000 : un seul nombre dans la formule, sinon Chromium écrit « 0, 45 » et « 1, 000 »."""
    def formule(g: re.Match) -> str:
        # Seules les virgules écrites {,} dans la source appartiennent à un nombre (pas celle de [a, b[).
        source = html.unescape(g[2])
        attendues = iter(re.findall(r"(?<=\d)\s*(\{,\}|,)(?=\s*\d)", source))
        return _VIRGULE.sub(lambda v: "," if next(attendues, ",") == "{,}" else v[0], g[1]) + g[0][len(g[1]):]
    return re.sub(r"(<math.*?)<annotation[^>]*>(.*?)</annotation>", formule, texte_math, flags=re.S)


def _fragment(md: Path) -> str:
    # Une fiche qui commence par <!-- math --> écrit ses formules en LaTeX ($…$, $$…$$) : MathML, affiché tel quel par Chromium.
    texte = md.read_text(encoding="utf-8")
    if texte.startswith("<!-- math -->"):
        texte = re.sub(r"(\d+\{,\}\d+)(?=[\^_])", r"{\1}", texte)      # 1{,}105^2 : la puissance porte sur tout le nombre
        r = subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", "--mathml"], input=texte, capture_output=True, text=True, check=True)
        return nombres_a_virgule(r.stdout)
    r = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5", str(md)], capture_output=True, text=True, check=True)
    return exposants_indices(r.stdout)


def _logo_reduit(langue: str) -> bytes:
    """Logo officiel réduit proportionnellement (affiché à 46 px de haut) : 1,2 Mo de moins par fiche (DEC-136),
    sans recadrage ni changement de couleur."""
    import io
    from PIL import Image
    with Image.open(LOGO[langue]) as image:
        image.thumbnail((240, 240), Image.LANCZOS)
        tampon = io.BytesIO()
        image.save(tampon, format="PNG", optimize=True)
        return tampon.getvalue()


def _page(md: Path, langue: str) -> str:
    logo = base64.b64encode(_logo_reduit(langue)).decode()
    return (f'<!doctype html><html lang="{langue}"><head><meta charset="utf-8"><title>{html.escape(_titre(md))} · ACTU-BASICS</title><style>{CSS}</style></head><body>'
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
