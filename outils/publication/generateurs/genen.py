import re, sys, yaml, pathlib
plan = pathlib.Path("/tmp/plan-en.md").read_text()
BR = "claude/project-thread-ewyrj3-anglais"
PL = {"a1": "A1 English — Beginner | JG's Learning English", "a2": "A2 English — Elementary | JG's Learning English"}
def lot(lid, date, suivante=None):
    up = lid.upper()
    sec = re.search(rf"### {up} —.*?(?=\n### |\n## 7)", plan, re.S).group(0)
    titre = re.search(r"\*\*Titre YouTube[^`]*`([^`]+)`", sec).group(1)
    desc = re.search(r"\*\*Description\*\*\n```\n(.*?)\n```", sec, re.S).group(1)
    if suivante:
        desc = re.sub(r"Next lesson: .*", f"Next lesson: {suivante}", desc)
    tags = [t.strip() for t in re.search(r"\*\*Tags\*\* : (.*)", sec).group(1).split(",")]
    com = re.search(r"\*\*Commentaire épinglé\*\* : `([^`]+)`", sec).group(1)
    v, s = f"en-{lid}.mp4", f"en-{lid}.srt"
    doc = {
        "lot": f"2026-12-anglais-{lid}",
        "description": f"JG's Learning English {up} « {titre} », vidéo longue sur @JGsLearningEnglish (A1 avant A2, consigne de JG du 18/12 ; vidéo validée d'office, DEC-101). Commentaire à épingler : {com}",
        "fuseau": "Europe/Brussels",
        "sources": {v: {"branche": BR, "chemin": f"lot/{v}"}, s: {"branche": BR, "chemin": f"lot/{s}"}},
        "publications": [{
            "id": "youtube-anglais", "plateforme": "youtube", "compte": "youtube_anglais",
            "quand": date, "video": v,
            "sous_titres": {"fichier": s, "langue": "en", "nom": "English"},
            "titre": titre, "description": desc, "tags": tags, "langue": "en",
            "contenu_synthetique": False, "playlist": PL[lid[:2]],
        }],
    }
    out = pathlib.Path(sys.argv[1]) / f"2026-12-anglais-{lid}.yaml"
    out.write_text(yaml.safe_dump(doc, allow_unicode=True, sort_keys=False, width=1000))
    print(out, len(titre))
lot("a1-003", "2026-12-19 18:00")
lot("a1-004", "2026-12-20 18:00")
lot("a1-005", "2026-12-21 18:00", "The present simple (A1-006).")
