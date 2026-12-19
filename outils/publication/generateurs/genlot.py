import re, sys, yaml
def blocs(md):
    fr, en = re.split(r'\n## English edition', md, 1)
    out = {}
    for lang, part in (("fr", fr), ("en", en)):
        t = re.search(r'\*\*(?:Titre proposé|Titre|Title|Proposed title)\*\*[^\n]*\n(.+)', part).group(1).strip()
        d = re.search(r'\*\*Description\*\*[^\n]*\n+```\n(.*?)\n```', part, re.S).group(1).strip()
        d = re.sub(r'\n[^\n]*\((?:lien à ajouter|link to add)[^\n]*\)\n', '\n', d)
        d = re.sub(r'\n{3,}', '\n\n', d)
        tags = [h[1:] for h in re.findall(r'#\w+', d.split('\n')[-1])]
        out[lang] = (t, d, tags)
    return out
def main(cfg):
    c = yaml.safe_load(open(cfg))
    b = blocs(open(c["fiche_ml"]).read())
    sources, pubs = {}, []
    for lang, compte, heure, pl, nom in (("fr", "youtube_fr", c["heure_fr"], c["playlist_fr"], "Français"),
                                         ("en", "youtube_en", c["heure_en"], c["playlist_en"], "English")):
        pre = f"{c['prefixe']}-{lang}"
        art = f"{c['run']}/{c['artefact'][lang]}/{c['fiche']}/{lang}"
        for ext, f in (("mp4", "video.mp4"), ("jpg", "miniature.jpg"), ("srt", "sous-titres.srt")):
            sources[f"{pre}.{ext}"] = {"artefact": f"{art}/{f}"}
        t, d, tags = b[lang]
        pubs.append({"id": f"youtube-{lang}", "plateforme": "youtube", "compte": compte,
                     "quand": f"{c['date']} {heure}", "video": f"{pre}.mp4", "miniature": f"{pre}.jpg",
                     "sous_titres": {"fichier": f"{pre}.srt", "langue": lang, "nom": nom},
                     "titre": t, "description": d, "tags": tags, "playlist": pl,
                     "langue": lang, "contenu_synthetique": True})
    lot = {"lot": c["lot"], "description": c["description"], "fuseau": "Europe/Brussels",
           "sources": sources, "publications": pubs}
    open(c["sortie"], "w").write(yaml.safe_dump(lot, allow_unicode=True, sort_keys=False, width=1000))
main(sys.argv[1])
