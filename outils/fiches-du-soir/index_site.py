# Écrit docs/fiches-du-soir/index.html (lien de bio stable) d'après les PDF présents dans docs/fiches-du-soir/AAAA-MM-JJ/.
import os, html, datetime, json
RAC = os.path.join(os.path.dirname(__file__), "..", "..", "docs", "fiches-du-soir")
NOMS = {"actu-basics-fr": ("Actu-Basics", "fr"), "actu-basics-en": ("Actu-Basics (English)", "en"), "excel-fr": ("Excel", "fr")}
TITRES = {}
try:
    import json; TITRES = json.load(open(os.path.join(RAC, "titres.json")))
except FileNotFoundError:
    pass
jours = sorted([d for d in os.listdir(RAC) if d[:2] == "20" and os.path.isdir(os.path.join(RAC, d))], reverse=True)
lignes = []
for j in jours:
    dt = datetime.date.fromisoformat(j)
    lignes.append(f'<h2 id="{j}">{dt.strftime("%d/%m/%Y")}</h2><ul>')
    for f in sorted(os.listdir(os.path.join(RAC, j))):
        if not f.endswith(".pdf"): continue
        cle = f[:-4]; chaine, lang = NOMS.get(cle, (cle, "fr"))
        t = TITRES.get(j, {}).get(cle, "")
        ko = os.path.getsize(os.path.join(RAC, j, f)) // 1024
        lignes.append(f'<li lang="{lang}"><a href="{j}/{f}">{html.escape(chaine)} · {html.escape(t)}</a> <small>(PDF, {ko} {'KB' if lang == 'en' else 'Ko'})</small></li>')
    lignes.append("</ul>")
car = []
try:
    for c in json.load(open(os.path.join(RAC, "carrousels", "liens.json"))):
        ko = ""
        chemin = os.path.normpath(os.path.join(RAC, c["lien"]))
        if os.path.exists(chemin): ko = f" <small>(PDF, {os.path.getsize(chemin) // 1024} {'KB' if c['lang'] == 'en' else 'Ko'})</small>"
        car.append(f'<li lang="{c["lang"]}"><a href="{c["lien"]}">{html.escape(c["titre"])}</a>{ko}</li>')
except FileNotFoundError:
    pass
bloc_car = ('<h2 id="carrousels">Carrousels · fiches résumé</h2><ul>' + "".join(car) + "</ul>") if car else ""
page = f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Fiches résumé · Actu-Basics</title><link rel="stylesheet" href="../assets/css/main.css"></head><body><main id="contenu"><section class="section"><div class="narrow">
<h1>Fiches résumé · Summary sheets</h1>
<p>Chaque soir, la fiche résumé de la leçon du jour, en PDF léger, sans compte.</p>
<p lang="en">Every evening, the summary sheet of the day's lesson, as a light PDF. No account needed.</p>
{bloc_car}{''.join(lignes)}
<p><a href="../">Actu-Basics</a></p>
</div></section></main></body></html>
"""
open(os.path.join(RAC, "index.html"), "w").write(page)
print("ok", len(jours), "jour(s)")
