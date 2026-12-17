#!/usr/bin/env python3
"""Rapport PDF hebdomadaire d'avancement d'ACTU-BASICS pour le CEO (DEC-100).

Sources :
  - docs/pilotage/etat-semaine.yaml (tenu à jour chaque semaine d'après le dépôt et les fils) ;
  - DECISION_LOG.md (décisions des 7 derniers jours, lues automatiquement) ;
  - pull requests ouvertes (API GitHub via `gh`, facultatif : ignoré si indisponible).

Usage :
  python outils/pilotage/rapport_hebdo.py [--etat docs/pilotage/etat-semaine.yaml] [--sortie rapport.pdf]
Dépendances : reportlab, matplotlib, pyyaml.
"""
from __future__ import annotations

import argparse
import datetime as dt
import io
import json
import re
import subprocess
from pathlib import Path

import yaml
import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from reportlab.lib import colors  # noqa: E402
from reportlab.lib.enums import TA_CENTER  # noqa: E402
from reportlab.lib.pagesizes import A4  # noqa: E402
from reportlab.lib.styles import ParagraphStyle  # noqa: E402
from reportlab.lib.units import mm  # noqa: E402
from reportlab.pdfbase import pdfmetrics  # noqa: E402
from reportlab.pdfbase.ttfonts import TTFont  # noqa: E402
from reportlab.platypus import (  # noqa: E402
    Image, KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle,
)

RACINE = Path(__file__).resolve().parents[2]
POLICES = RACINE / "production" / "polices"
LOGO_SOMBRE = RACINE / "assets" / "brand" / "actu-basics" / "logo-dark.png"  # fond sombre : variante sombre

# Charte (production/charte.yaml)
BLEU_NUIT = colors.HexColor("#0B1526")
BLANC_CASSE = colors.HexColor("#F5F3EE")
FOND_BAS = colors.HexColor("#ECE8DC")
OR = colors.HexColor("#F2B134")
OR_FONCE = colors.HexColor("#8A5A00")
METEO = {"vert": "#2E8B57", "orange": "#E08A1E", "rouge": "#C0392B"}
METEO_TXT = {"vert": "Vert", "orange": "Orange", "rouge": "Rouge"}
ETATS = {"publiee": ("#2E8B57", "Publiée"), "programmee": ("#2B6CB0", "Programmée"),
         "proposee": ("#B8B2A3", "Date proposée")}

pdfmetrics.registerFont(TTFont("Serif", str(POLICES / "SourceSerifPro-Regular.ttf")))
pdfmetrics.registerFont(TTFont("SerifB", str(POLICES / "SourceSerifPro-Semibold.ttf")))
pdfmetrics.registerFont(TTFont("Titre", str(POLICES / "Anton-Regular.ttf")))
pdfmetrics.registerFontFamily("Serif", normal="Serif", bold="SerifB", italic="Serif", boldItalic="SerifB")
for f in ("SourceSerifPro-Regular.ttf", "SourceSerifPro-Semibold.ttf"):
    font_manager.fontManager.addfont(str(POLICES / f))
plt.rcParams["font.family"] = "Source Serif Pro"

S = {
    "corps": ParagraphStyle("corps", fontName="Serif", fontSize=10, leading=13.5, textColor=BLEU_NUIT),
    "petit": ParagraphStyle("petit", fontName="Serif", fontSize=8.5, leading=11, textColor=BLEU_NUIT),
    "h1": ParagraphStyle("h1", fontName="Titre", fontSize=17, leading=22, textColor=BLEU_NUIT,
                         spaceBefore=10, spaceAfter=6),
    "kpi_n": ParagraphStyle("kpi_n", fontName="Titre", fontSize=24, leading=28, textColor=BLEU_NUIT,
                            alignment=TA_CENTER),
    "kpi_t": ParagraphStyle("kpi_t", fontName="Serif", fontSize=8.5, leading=10.5, textColor=BLEU_NUIT,
                            alignment=TA_CENTER),
    "th": ParagraphStyle("th", fontName="SerifB", fontSize=8.5, leading=10.5, textColor=colors.white),
}


def p(texte: str, style: str = "corps") -> Paragraph:
    return Paragraph(str(texte).replace("&", "&amp;").replace("<", "&lt;").replace("**", ""), S[style])


def pastille(meteo: str) -> Table:
    c = colors.HexColor(METEO.get(meteo, "#888888"))
    t = Table([[Paragraph(f'<font color="white"><b>{METEO_TXT.get(meteo, meteo)}</b></font>', S["petit"])]],
              colWidths=[16 * mm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), c), ("LEFTPADDING", (0, 0), (-1, -1), 3),
                           ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
    return t


def tableau(lignes, largeurs, entete=True):
    t = Table(lignes, colWidths=largeurs, repeatRows=1 if entete else 0)
    style = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#CFC9BA")),
        ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, BLANC_CASSE]),
    ]
    if entete:
        style.append(("BACKGROUND", (0, 0), (-1, 0), BLEU_NUIT))
    t.setStyle(TableStyle(style))
    return t


def decisions_recentes(jours: int, ref: dt.date):
    """Décisions de DECISION_LOG.md datées des `jours` derniers jours."""
    texte = (RACINE / "DECISION_LOG.md").read_text(encoding="utf-8")
    res = []
    for m in re.finditer(r"^\| (\d{4}-\d{2}-\d{2}) \| (LMEC-DEC-\d+) \| (.+?) \|", texte, re.M):
        d = dt.date.fromisoformat(m.group(1))
        if ref - dt.timedelta(days=jours) < d <= ref:
            resume = re.sub(r"\*\*|`", "", m.group(3))
            resume = resume if len(resume) < 160 else resume[:157].rsplit(" ", 1)[0] + "…"
            res.append((d.strftime("%d/%m"), m.group(2).replace("LMEC-", ""), resume))
    return res


def pr_ouvertes():
    try:
        sortie = subprocess.run(
            ["gh", "api", "repos/JohnGAB7/Actu-Basics/pulls?state=open&per_page=100"],
            capture_output=True, text=True, timeout=60, check=True).stdout
        return [(f"#{x['number']}", x["title"], x["user"]["login"], x["created_at"][:10], x["draft"])
                for x in json.loads(sortie)]
    except Exception:  # pas de gh ou pas de réseau : section remplacée par un renvoi
        return None


def graphe_portefeuille(programmes) -> io.BytesIO:
    noms = [x["nom"] for x in programmes][::-1]
    cles = [("publiees", "#2E8B57", "Publiées"), ("programmees", "#2B6CB0", "Programmées"),
            ("a_programmer", "#F2B134", "Validées, à programmer"), ("en_production", "#8E7CC3", "En production")]
    fig, ax = plt.subplots(figsize=(7.2, 0.55 * len(noms) + 0.9), dpi=200)
    gauche = [0] * len(noms)
    for cle, coul, lib in cles:
        vals = [x.get(cle, 0) for x in programmes][::-1]
        ax.barh(noms, vals, left=gauche, color=coul, label=lib, height=0.55)
        for i, v in enumerate(vals):
            if v:
                ax.text(gauche[i] + v / 2, i, str(v), ha="center", va="center", fontsize=8,
                        color="white" if cle != "a_programmer" else "#0B1526")
        gauche = [g + v for g, v in zip(gauche, vals)]
    ax.set_xlabel("Vidéos longues", fontsize=8)
    ax.tick_params(labelsize=8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(fontsize=7.5, ncol=4, loc="upper center", bbox_to_anchor=(0.4, -0.28 if len(noms) < 6 else -0.2),
              frameon=False)
    fig.tight_layout()
    b = io.BytesIO()
    fig.savefig(b, format="png", facecolor="white")
    plt.close(fig)
    b.seek(0)
    return b


def graphe_planning(planning, ref: dt.date) -> io.BytesIO:
    progs = list(dict.fromkeys(x["programme"] for x in planning))
    fig, ax = plt.subplots(figsize=(7.4, 0.95 * len(progs) + 1.3), dpi=200)
    for i, prog in enumerate(progs):
        y = len(progs) - 1 - i
        ax.axhline(y, color="#E5E1D6", lw=0.8, zorder=0)
        items = [x for x in planning if x["programme"] == prog]
        for k, x in enumerate(items):
            d = dt.date.fromisoformat(str(x["date"]))
            coul = ETATS[x["etat"]][0]
            ax.scatter([d], [y], s=70, color=coul, zorder=3, edgecolor="#0B1526", lw=0.5)
            ax.annotate(x["titre"], (d, y), xytext=(0, (8, -12, 17)[k % 3]), textcoords="offset points",
                        fontsize=5.6, ha="center", color="#0B1526")
    ax.axvline(ref, color="#C0392B", lw=1, ls="--")
    ax.text(ref, -0.65, " aujourd'hui", color="#C0392B", fontsize=6.5, va="bottom")
    ax.set_yticks(range(len(progs)))
    ax.set_yticklabels(progs[::-1], fontsize=7.5)
    ax.set_ylim(-0.7, len(progs) - 0.4)
    ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=mdates.MO, interval=1))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
    ax.tick_params(axis="x", labelsize=6.5, rotation=45)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    poignees = [plt.Line2D([], [], marker="o", ls="", color=c, markeredgecolor="#0B1526", label=l)
                for c, l in ETATS.values()]
    ax.legend(handles=poignees, fontsize=7, ncol=3, loc="upper center", bbox_to_anchor=(0.5, -0.22),
              frameon=False)
    fig.tight_layout()
    b = io.BytesIO()
    fig.savefig(b, format="png", facecolor="white")
    plt.close(fig)
    b.seek(0)
    return b


def construire(etat: dict, sortie: Path):
    ref = dt.date.fromisoformat(str(etat["date_rapport"]))
    largeur = A4[0] - 30 * mm

    def fond(c, doc):
        c.saveState()
        c.setFillColor(BLEU_NUIT)
        if doc.page == 1:
            c.rect(0, A4[1] - 62 * mm, A4[0], 62 * mm, fill=1, stroke=0)
            c.drawImage(str(LOGO_SOMBRE), A4[0] - 15 * mm - 46 * mm, A4[1] - 56 * mm, 46 * mm, 46 * mm,
                        mask="auto")
            c.setFillColor(OR)
            c.setFont("Titre", 11)
            c.drawString(15 * mm, A4[1] - 16 * mm, "ACTU-BASICS · PILOTAGE")
            c.setFillColor(colors.white)
            c.setFont("Titre", 24)
            c.drawString(15 * mm, A4[1] - 30 * mm, "Rapport d'avancement hebdomadaire")
            c.setFont("Serif", 11)
            c.drawString(15 * mm, A4[1] - 39 * mm, f"Semaine {etat['semaine']} · {etat['periode']}")
            c.drawString(15 * mm, A4[1] - 46 * mm, "À l'attention de JG, CEO · confidentiel")
        else:
            c.rect(0, A4[1] - 10 * mm, A4[0], 10 * mm, fill=1, stroke=0)
            c.setFillColor(colors.white)
            c.setFont("Serif", 8)
            c.drawString(15 * mm, A4[1] - 6.5 * mm, f"ACTU-BASICS · Rapport hebdomadaire {etat['semaine']}")
        c.setFillColor(BLEU_NUIT)
        c.setFont("Serif", 7.5)
        c.drawString(15 * mm, 8 * mm, f"Généré le {ref.strftime('%d/%m/%Y')} d'après le dépôt GitHub "
                                      "(source de vérité) · Éveiller par les chiffres.")
        c.drawRightString(A4[0] - 15 * mm, 8 * mm, f"Page {doc.page}")
        c.restoreState()

    doc = SimpleDocTemplate(str(sortie), pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm,
                            topMargin=16 * mm, bottomMargin=15 * mm,
                            title=f"ACTU-BASICS, rapport hebdomadaire {etat['semaine']}", author="ACTU-BASICS")
    h = []
    h.append(Spacer(1, 50 * mm))

    # Météo et chiffres clés
    progs = etat["programmes"]
    tot = {k: sum(x.get(k, 0) for x in progs) for k in ("publiees", "programmees", "a_programmer", "en_production")}
    nb_dec = len(etat.get("decisions_ceo", []))
    m = etat["meteo"]
    h.append(Table([[Table([[Paragraph("<b>Météo du projet</b>", S["corps"]), pastille(m)]],
                          colWidths=[32 * mm, 20 * mm],
                          style=[("LEFTPADDING", (0, 0), (-1, -1), 0), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")],
                          hAlign="LEFT")], [p(etat["meteo_phrase"])]],
                   colWidths=[largeur],
                   style=[("BACKGROUND", (0, 0), (-1, -1), BLANC_CASSE), ("LINEBEFORE", (0, 0), (0, -1), 4, OR),
                          ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 5),
                          ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    h.append(Spacer(1, 5 * mm))
    tuiles = [(tot["publiees"], "vidéos longues publiées"), (tot["programmees"], "programmées"),
              (tot["a_programmer"], "validées, à programmer"), (tot["en_production"], "en production"),
              (nb_dec, "décisions attendues de toi")]
    t = Table([[p(str(n), "kpi_n") for n, _ in tuiles], [p(l, "kpi_t") for _, l in tuiles]],
              colWidths=[largeur / 5] * 5)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), FOND_BAS), ("BOX", (0, 0), (-1, -1), 0.5, BLEU_NUIT),
                           ("LINEAFTER", (0, 0), (-2, -1), 0.5, colors.white),
                           ("BACKGROUND", (2, 0), (2, -1), OR), ("BACKGROUND", (4, 0), (4, -1), OR)]))
    h.append(t)

    # 1. Décisions du CEO
    h.append(p("1. Ce que tu dois décider", "h1"))
    lignes = [[p("N°", "th"), p("Décision", "th"), p("Pourquoi", "th"), p("Où agir", "th"), p("Échéance", "th")]]
    for i, d in enumerate(etat.get("decisions_ceo", []), 1):
        lignes.append([p(i, "petit"), p(d["quoi"], "petit"), p(d["pourquoi"], "petit"), p(d["ou"], "petit"),
                       p(d["echeance"], "petit")])
    h.append(tableau(lignes, [8 * mm, 58 * mm, 52 * mm, 37 * mm, largeur - 155 * mm]))

    # 2. Portefeuille
    h.append(PageBreak())
    h.append(p("2. Portefeuille : où en est chaque programme", "h1"))
    img = graphe_portefeuille(progs)
    h.append(Image(img, width=largeur, height=largeur * (0.55 * len(progs) + 0.9) / 7.2))
    lignes = [[p(x, "th") for x in ("Programme", "Responsable", "Plan", "Météo", "Commentaire")]]
    for x in progs:
        lignes.append([p(x["nom"], "petit"), p(x["responsable"], "petit"),
                       p(x["plan"] or "à définir", "petit"), pastille(x["meteo"]), p(x["commentaire"], "petit")])
    h.append(tableau(lignes, [38 * mm, 42 * mm, 14 * mm, 19 * mm, largeur - 113 * mm]))
    h.append(Spacer(1, 2 * mm))
    h.append(p("Plan = nombre de vidéos longues prévues par le plan du programme (proposé ou validé).", "petit"))

    h.append(p("Publication et plateformes", "h1"))
    lignes = [[p("Plateforme", "th"), p("Météo", "th"), p("État", "th")]]
    for x in etat.get("plateformes", []):
        lignes.append([p(x["nom"], "petit"), pastille(x["meteo"]), p(x["etat"], "petit")])
    h.append(tableau(lignes, [45 * mm, 19 * mm, largeur - 64 * mm]))

    # 3. Planning
    h.append(PageBreak())
    h.append(p("3. Planning de publication (vidéos longues)", "h1"))
    progs_plan = list(dict.fromkeys(x["programme"] for x in etat["planning"]))
    img = graphe_planning(etat["planning"], ref)
    h.append(Image(img, width=largeur, height=largeur * (0.95 * len(progs_plan) + 1.3) / 7.4))
    h.append(p("Source : contenus/calendrier-publication.md (calendrier global, DEC-081). Une date « proposée » "
               "attend le choix du rythme de publication.", "petit"))
    lignes = [[p(x, "th") for x in ("Date", "Programme", "Vidéo", "État")]]
    for x in sorted(etat["planning"], key=lambda z: str(z["date"])):
        d = dt.date.fromisoformat(str(x["date"]))
        lignes.append([p(d.strftime("%d/%m/%Y"), "petit"), p(x["programme"], "petit"), p(x["titre"], "petit"),
                       p(ETATS[x["etat"]][1], "petit")])
    h.append(Spacer(1, 3 * mm))
    h.append(tableau(lignes, [22 * mm, 55 * mm, 65 * mm, largeur - 142 * mm]))

    # 4. Réalisé / prévu
    h.append(PageBreak())
    h.append(p("4. Réalisé cette semaine", "h1"))
    for x in etat.get("realise", []):
        h.append(p("• " + x))
    h.append(p("5. Prévu la semaine prochaine", "h1"))
    for x in etat.get("prevu", []):
        h.append(p("• " + x))

    # 6. Risques
    h.append(p("6. Risques et échéances", "h1"))
    lignes = [[p("Niveau", "th"), p("Risque", "th"), p("Parade", "th")]]
    for x in etat.get("risques", []):
        lignes.append([pastille(x["niveau"]), p(x["quoi"], "petit"), p(x["parade"], "petit")])
    h.append(tableau(lignes, [19 * mm, 85 * mm, largeur - 104 * mm]))

    # 7. Décisions consignées
    dec = decisions_recentes(7, ref)
    bloc = [p("7. Décisions consignées cette semaine (DECISION_LOG.md)", "h1")]
    if dec:
        MAX = 12
        lignes = [[p("Date", "th"), p("N°", "th"), p("Décision", "th")]]
        lignes += [[p(a, "petit"), p(b, "petit"), p(c, "petit")] for a, b, c in dec[-MAX:][::-1]]
        if len(dec) > MAX:
            lignes.append([p("", "petit"), p("", "petit"),
                           p(f"… et {len(dec) - MAX} autres décisions cette semaine ({dec[0][1]} à {dec[-MAX - 1][1]}) : "
                             "voir DECISION_LOG.md.", "petit")])
        bloc.append(tableau(lignes, [14 * mm, 17 * mm, largeur - 31 * mm]))
    else:
        bloc.append(p("Aucune décision nouvelle."))
    h.append(KeepTogether(bloc[:1]))
    h.extend(bloc[1:])

    # 8. Chantiers ouverts
    prs = pr_ouvertes()
    h.append(p("8. Chantiers ouverts (pull requests)", "h1"))
    if prs is None:
        h.append(p("Liste indisponible au moment du rendu : voir github.com/JohnGAB7/Actu-Basics/pulls."))
    else:
        lignes = [[p("PR", "th"), p("Titre", "th"), p("Auteur", "th"), p("Ouverte le", "th")]]
        for n, titre, auteur, date, brouillon in prs:
            lignes.append([p(n, "petit"), p(titre + (" (brouillon)" if brouillon else ""), "petit"),
                           p("ChatGPT" if "chatgpt" in titre.lower() else auteur, "petit"),
                           p(dt.date.fromisoformat(date).strftime("%d/%m"), "petit")])
        h.append(tableau(lignes, [12 * mm, 120 * mm, 26 * mm, largeur - 158 * mm]))

    doc.build(h, onFirstPage=fond, onLaterPages=fond)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--etat", default=str(RACINE / "docs" / "pilotage" / "etat-semaine.yaml"))
    ap.add_argument("--sortie", default=None)
    a = ap.parse_args()
    etat = yaml.safe_load(Path(a.etat).read_text(encoding="utf-8"))
    sortie = Path(a.sortie or f"actu-basics-rapport-hebdo-{etat['semaine']}.pdf")
    construire(etat, sortie)
    print(sortie)


if __name__ == "__main__":
    main()
