"""Robot de publication ACTU-BASICS (DEC-094).

  python -m outils.publication.robot resume --lot <id> [--empreinte <sha>]
      Contrôle le lot (fichiers et empreinte) et écrit le tableau que JG approuve.
  python -m outils.publication.robot publier [--essai] [--lot <id>]
      Pour chaque lot approuvé par JG : programme ou publie ce qui est dû, et note l'état.
  python -m outils.publication.robot empreinte <lot.yaml>
      Empreinte d'un manifeste local.

Rien n'est publié sans approbation de JG pour l'empreinte exacte du lot.
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import sys
import tempfile
import traceback

from . import lot as L
from . import tiktok as tk
from . import veille
from . import youtube as yt
from .github import GitHub, depuis_environnement
from .meta import Facebook, Instagram

ESSAIS_MAX = 3  # au-delà, l'erreur attend JG ou Claude (statut « erreur » visible dans etat.json)
NOMS = {"youtube": "YouTube", "facebook": "Facebook (vidéo)", "facebook_reel": "Facebook (Reel)",
        "facebook_story": "Facebook (story)",
        "instagram": "Instagram (Reel)", "tiktok": "TikTok"}



def detail(e) -> str:
    """Message d'erreur avec la raison renvoyée par l'API (quota, accès refusé…)."""
    texte = str(e)
    rep = getattr(e, "response", None)
    if rep is not None:
        try:
            err = rep.json().get("error", {})
            raisons = [x.get("reason") for x in err.get("errors", []) if x.get("reason")]
            texte += f" [{', '.join(raisons) or err.get('status', '')} : {str(err.get('message', ''))[:160]}]"
        except Exception:
            texte += f" [{rep.text[:160]}]"
    return texte

def ecrire_resume(texte: str) -> None:
    print(texte)
    chemin = os.environ.get("GITHUB_STEP_SUMMARY")
    if chemin:
        with open(chemin, "a", encoding="utf-8") as f:
            f.write(texte + "\n")


def tableau(lot: L.Lot, etat: dict | None = None) -> str:
    lignes = ["| Quand (Bruxelles) | Plateforme | Compte | Titre ou légende | État |", "|---|---|---|---|---|"]
    for p in lot.publications:
        titre = (p.donnees.get("titre") or p.donnees.get("legende") or p.donnees.get("description", ""))
        titre = titre.splitlines()[0][:80].replace("|", "/")
        e = (etat or {}).get(p.id, {}).get("statut", "à venir")
        lignes.append(f"| {L.heure_locale(p.quand)} | {NOMS[p.plateforme]} | {p.compte} | {titre} | {e} |")
    return "\n".join(lignes)


def charger_lot(gh: GitHub, version: dict) -> L.Lot:
    actif = gh.actif(version, "lot.yaml")
    if not actif:
        raise L.LotInvalide(f"{version['name']} : pas de lot.yaml")
    return L.charger(gh.lire_actif(actif).decode("utf-8"))


def verifier_fichier(gh: GitHub, version: dict, lot: L.Lot, nom: str, dossier: str) -> str:
    actif = gh.actif(version, nom)
    if not actif:
        raise L.LotInvalide(f"fichier {nom} absent de la version {version['name']}")
    chemin = os.path.join(dossier, nom)
    if not os.path.exists(chemin):
        gh.telecharger(actif, chemin)
    if L.sha256_fichier(chemin) != lot.fichiers[nom]["sha256"]:
        raise L.LotInvalide(f"fichier {nom} : contenu différent de celui du lot approuvé")
    return chemin


def cmd_resume(gh: GitHub, lot_id: str, attendue: str | None) -> int:
    version = gh.lot(lot_id)
    lot = charger_lot(gh, version)
    empreinte = lot.empreinte()
    with tempfile.TemporaryDirectory() as d:
        for nom in lot.fichiers:
            verifier_fichier(gh, version, lot, nom, d)
            os.remove(os.path.join(d, nom))
    ecrire_resume(f"## Lot « {lot.id} »\n\n{lot.brut.get('description', '')}\n\n"
                  f"Empreinte : `{empreinte}`\n\n{len(lot.fichiers)} fichiers contrôlés.\n\n{tableau(lot)}\n\n"
                  "En approuvant l'étape « Approbation de JG », JG autorise le robot à publier "
                  "exactement ces publications, à ces heures, avec ces fichiers.")
    if attendue and attendue != empreinte:
        ecrire_resume(f"**Empreinte différente de celle annoncée** (`{attendue}`) : ne pas approuver.")
        return 1
    return 0


def fabriques():
    return {
        "youtube": yt.YouTube, "facebook": Facebook, "facebook_reel": Facebook, "facebook_story": Facebook,
        "instagram": Instagram, "tiktok": tk.TikTok,
    }


# Liens Cloudflare (JG, 31/12/2026) : les sites github.io ne s'ouvrent pas partout ; les légendes
# et descriptions envoyées (hors YouTube) passent par les adresses pages.dev. Le manifeste et son
# empreinte ne changent pas : le remplacement se fait au moment de l'envoi.
LIENS_CLOUDFLARE = (
    ("johngab7.github.io/JG-s-Learning-English/", "jg-s-learning-english.pages.dev/"),
    ("johngab7.github.io/Actu-Basics-Excel/", "actu-basics.pages.dev/excel-site/"),
    ("johngab7.github.io/Actu-Basics/", "actu-basics.pages.dev/"),
)
CHAMPS_TEXTE = ("legende", "description", "titre")


def liens_cloudflare(texte):
    if not isinstance(texte, str):
        return texte
    for de, par in LIENS_CLOUDFLARE:
        texte = texte.replace(de, par)
    return texte


# Liens vers les fiches résumées (JG, 31/12/2026) : le lien d'une légende mène à la fiche résumé de la
# leçon, dans la langue du compte ; sans fiche connue, la page de la leçon reste.
FICHES_AB = (  # morceau de l'identifiant de publication → fiche du site Actu-Basics (docs/fiches/)
    ("act01", "2026-12-manga-act-01-metier-contrat-prime-pure"),
    ("act02", "2026-12-manga-act-02-interet-simple-compose"),
    ("act03", "2026-12-manga-act-a1s01-interet-compose-annuites"),
    ("proba01", "2026-12-manga-proba-01-univers-evenements-probabilite"),
    ("stat03", "2026-12-manga-stat-03-observer-mesurer"),
    ("stat04", "2026-12-manga-stat-04-outils-calcul-1"),
    ("stat05", "2026-12-manga-stat-05-pourcentages-graphiques"),
    ("stat06", "2026-12-manga-stat-06-frequences-histogrammes"),
)
FICHES_EXCEL_N1 = ("interface", "structure", "saisie", "formats", "organiser", "references", "enregistrer")
RE_PAGE_AB = re.compile(r"https://actu-basics\.pages\.dev/labs/[^\s]*")
RE_PAGE_EXCEL = re.compile(r"https://actu-basics\.pages\.dev/excel-site/[\w-]+\.html")
RE_PAGE_ANGLAIS = re.compile(r"https://jg-s-learning-english\.pages\.dev/(?:en/)?lessons/(a\d-\d{3})/?")
RE_ETIQUETTE = re.compile(r"(Leçons? gratuites?|Free lessons?|Leçons?|Lessons?) ?:")


def fiche_resume(p: L.Publication, url: str) -> str | None:
    pid = p.id.lower()
    anglais = p.compte.endswith("_en") or "/en/" in url or pid.endswith("-en")
    m = RE_PAGE_ANGLAIS.match(url)
    if m:
        return f"https://jg-s-learning-english.pages.dev/fiches/lecons/{m.group(1)}.pdf"
    if RE_PAGE_EXCEL.match(url):
        n = re.search(r"\bn(\d+)-", pid + "-")
        if not n:
            return None
        suffixe = "-en" if anglais else ""
        if n.group(1) == "1":
            sujet = next((i for i, x in enumerate(FICHES_EXCEL_N1, 1) if x in pid), None)
            return f"https://actu-basics.pages.dev/excel-site/fiches/fiche-{sujet:02d}{suffixe}.html" if sujet else None
        return f"https://actu-basics.pages.dev/excel-site/fiches/niveau-{int(n.group(1)):02d}{suffixe}.html"
    if RE_PAGE_AB.match(url):
        langue = "en" if anglais else "fr"
        double = re.search(r"stat(\d\d)-(\d\d)", pid)  # carrousel sur deux vidéos : les deux fiches
        cles = [f"stat{double.group(1)}", f"stat{double.group(2)}"] if double else [pid.replace("-", "")]
        fiches = [f"https://actu-basics.pages.dev/fiches/{fiche}-{langue}.pdf"
                  for cle in cles for morceau, fiche in FICHES_AB if morceau in cle]
        return "\n".join(dict.fromkeys(fiches)) or None
    return None


def liens_fiches(p: L.Publication, texte):
    """Chaque ligne qui porte des liens de leçon devient une ligne par fiche résumé (sans doublon)."""
    if not isinstance(texte, str):
        return texte
    lignes = []
    for ligne in texte.split("\n"):
        urls = [m.group(0).rstrip(".,)") for r in (RE_PAGE_AB, RE_PAGE_EXCEL, RE_PAGE_ANGLAIS) for m in r.finditer(ligne)]
        fiches, trouve = [], False
        for u in urls:
            f = fiche_resume(p, u)
            trouve = trouve or bool(f)
            fiches += f.split("\n") if f else [u]  # sans fiche connue, la page de la leçon reste
        fiches = list(dict.fromkeys(fiches))
        if not trouve:
            lignes.append(ligne)
            continue
        anglais = p.compte in ("tiktok_anglais", "instagram_anglais", "facebook_anglais") or \
            p.compte.endswith("_en") or fiches[0].endswith(("-en.pdf", "-en.html"))
        etiquette = "Summary sheet:" if anglais else "Fiche résumé :"
        debut = ligne[:min(ligne.find(u) for u in urls)]
        debut = RE_ETIQUETTE.sub(etiquette, debut, count=1) if RE_ETIQUETTE.search(debut) else debut
        lignes += [debut + f for f in fiches]
    return "\n".join(lignes)


NIVEAUX_ANGLAIS = ((40, "a1"), (90, "a2"), (150, "b1"), (220, "b2"), (290, "c1"))
RE_FICHE = re.compile(r"https://[\w.-]+\.pages\.dev/(?:excel-site/)?fiches/")


def fiche_depuis_id(p: L.Publication) -> str | None:
    """Fiche résumé déduite de l'identifiant, pour une légende courte qui n'a aucun lien (JG, 01/01/2027 :
    chaque légende du jour renvoie à sa fiche)."""
    pid = p.id.lower()
    if "anglais" in p.compte:
        m = re.search(r"\b(a[12]|b[12]|c1)-(\d{3})\b", pid) or re.search(r"anglais-(?:carrousel-)?(\d{3})\b", pid)
        if not m:
            return None
        if len(m.groups()) == 2:
            niv, num = m.group(1), m.group(2)
        else:
            num = m.group(1)
            niv = next((n for borne, n in NIVEAUX_ANGLAIS if int(num) <= borne), None)
        return f"https://jg-s-learning-english.pages.dev/fiches/lecons/{niv}-{num}.pdf" if niv else None
    if "excel" in p.compte:
        return fiche_resume(p, "https://actu-basics.pages.dev/excel-site/x.html")
    if p.compte.endswith(("_fr", "_en")):
        return fiche_resume(p, "https://actu-basics.pages.dev/labs/x/" + ("en/" if p.compte.endswith("_en") else ""))
    return None


def ajouter_fiche(p: L.Publication, texte):
    """Légende courte (TikTok, Instagram, Reel) sans fiche : ajoute la ligne de la fiche résumé avant les mots-clés."""
    if not isinstance(texte, str) or p.plateforme not in ("tiktok", "instagram", "facebook_reel") or RE_FICHE.search(texte):
        return texte
    f = fiche_depuis_id(p)
    if not f:
        return texte
    anglais = "anglais" in p.compte or p.compte.endswith("_en") or f.endswith(("-en.pdf", "-en.html"))
    ajout = "\n".join(("📄 Summary sheet: " if anglais else "📄 Fiche résumé : ") + x for x in f.split("\n"))
    lignes = texte.rstrip("\n").split("\n")
    if len(lignes) > 1 and lignes[-1].lstrip().startswith("#"):
        return "\n".join(lignes[:-1] + [ajout, lignes[-1]])
    return texte.rstrip("\n") + "\n" + ajout


def avec_liens_cloudflare(p: L.Publication) -> L.Publication:
    if p.plateforme == "youtube":
        return p
    d = dict(p.donnees)
    for k in CHAMPS_TEXTE:
        if k in d:
            d[k] = liens_cloudflare(d[k])
    q = L.Publication(p.id, p.plateforme, p.compte, p.quand, d)
    for k in ("legende", "description"):
        if k in d:
            d[k] = ajouter_fiche(q, liens_fiches(q, d[k]))
    return q


ISSUE_LEGENDES = int(os.environ.get("TIKTOK_LEGENDES_ISSUE") or 232)  # « Légendes TikTok à coller »


def message_legende(p: L.Publication) -> str:
    return (f"@JohnGAB7 Brouillon TikTok déposé sur **{p.compte}** (à publier le {L.heure_locale(L.publication_tiktok(p.quand))}) : "
            f"ouvre l'appli TikTok sur ce compte › Boîte de réception › Notifications système, "
            f"colle la légende ci-dessous puis publie.\n\n```\n{p.donnees.get('legende', '')}\n```")


VERSION_TIKTOK_MAIN = "tiktok-a-publier"  # vidéos que TikTok n'a pas livrées en brouillon (JG, 28/12/2026)
TIKTOK_NON_LIVRE = ("TikTok : brouillon toujours en traitement", "TikTok : échec")


def message_tiktok_a_la_main(p: L.Publication, lien: str) -> str:
    return (f"@JohnGAB7 TikTok n'a pas livré le brouillon de **{p.compte}**. Publie-le à la main "
            f"le {L.heure_locale(L.publication_tiktok(p.quand))} : télécharge la vidéo ({lien}), "
            f"puis appli TikTok sur ce compte › + › Importer, colle la légende ci-dessous et publie. "
            f"Si le brouillon arrive quand même dans Notifications système, supprime-le sans le publier."
            f"\n\n```\n{p.donnees.get('legende', '')}\n```")


def tiktok_a_la_main(gh: GitHub, p: L.Publication, video: str) -> str:
    """Brouillon non livré par TikTok : la vidéo va dans la version brouillon « tiktok-a-publier »
    et JG reçoit le lien et la légende sur l'issue des légendes ; le robot ne réessaie pas
    (pas de doublon dans la boîte de réception, pas de passage bloqué). Renvoie le lien."""
    version = gh.version_etat(VERSION_TIKTOK_MAIN)
    nom = f"{L.publication_tiktok(p.quand):%Y-%m-%d-%Hh%M}-{p.compte}-{p.id}.mp4"
    with open(video, "rb") as f:
        actif = gh.deposer(version, nom, f, "video/mp4")
    lien = actif.get("browser_download_url") or version.get("html_url", "")
    gh.commenter(ISSUE_LEGENDES, message_tiktok_a_la_main(p, lien))
    return lien


ISSUE_ALERTES = int(os.environ.get("ALERTES_ISSUE") or 88)  # « Coordination entre sessions Claude »
SHORTS = ("tiktok", "instagram", "facebook_reel")
DEJA_PUBLIEE = "deja_publiee"


def sortie_publique(p: L.Publication) -> dt.datetime:
    """Heure où le Short devient public : pour TikTok, l'heure de publication par JG, pas celle du dépôt."""
    return L.publication_tiktok(p.quand) if p.plateforme == "tiktok" else p.quand


def probleme_video_longue(gh: GitHub, p: L.Publication, cache: dict) -> str | None:
    """Un Short ne sort jamais avant sa vidéo longue (JG, 19/12 et 26/12/2026). Le champ « video_longue »
    du Short vaut « <lot>:<publication> » (la vidéo longue, envoyée par le robot) ou « deja_publiee ».
    Renvoie la raison du blocage, ou None si le Short peut partir. Sans champ : pas de contrôle."""
    ref = str(p.donnees.get("video_longue") or "").strip()
    if p.plateforme not in SHORTS or not ref or ref == DEJA_PUBLIEE:
        return None
    lot_id, _, pub_id = ref.rpartition(":")
    if not lot_id or not pub_id:
        return f"champ video_longue « {ref} » illisible (attendu « <lot>:<publication> »)"
    if "versions" not in cache:
        cache["versions"] = {v.get("name"): v for v in gh.lots()}
    version = cache["versions"].get(f"lot-{lot_id}")
    if not version:
        return f"vidéo longue {ref} : son lot n'a pas encore été préparé"
    if lot_id not in cache:
        cache[lot_id] = (charger_lot(gh, version), gh.lire_etat(version))
    lot, etat = cache[lot_id]
    longue = next((x for x in lot.publications if x.id == pub_id), None)
    if not longue:
        return f"vidéo longue {ref} : publication absente de son lot"
    statut = etat.get(pub_id, {}).get("statut")
    if statut not in ("programmee", "publiee"):
        raison = (etat.get(pub_id, {}).get("erreur") or "")[:120]
        return (f"vidéo longue {ref} pas encore envoyée (statut : {statut or 'en attente'}"
                f"{', ' + raison if raison else ''})")
    if longue.quand > sortie_publique(p):
        return (f"vidéo longue {ref} prévue le {L.heure_locale(longue.quand)}, après le Short "
                f"({L.heure_locale(sortie_publique(p))})")
    return None


def message_alerte(lot_id: str, p: L.Publication, raison: str) -> str:
    return (f"@JohnGAB7 ⚠️ Short retenu par le robot : **{lot_id} / {p.id}** ({p.compte}, prévu le "
            f"{L.heure_locale(sortie_publique(p))}). Raison : {raison}. Il partira tout seul dès que sa vidéo "
            f"longue sera programmée sur YouTube ; sinon, la session Diffusion doit la préparer ou décaler le Short."
            f"\n\n---\n_Generated by [Claude Code](https://claude.ai/code)_")


ECART_COMPLEMENTS = dt.timedelta(minutes=90)  # le quota YouTube revient à 9 h (Bruxelles)
ETAPES_YOUTUBE = ("miniature", "sous-titres", "playlist")
# Compléments ratés refaits seulement pour les sorties proches : le 25/12, les sous-titres des leçons
# programmées jusqu'à fin janvier ont épuisé le quota du jour en une heure (400 unités chacun).
HORIZON_COMPLEMENTS = dt.timedelta(days=3)
# Erreurs passagères (quota du jour, limite d'envois, anti-spam Meta) : elles ne comptent pas dans
# ESSAIS_MAX et sont retentées toutes les heures (le 25/12, trois refus de quota bloquaient un Short pour de bon).
PASSAGERES = ("quotaExceeded", "uploadLimitExceeded", "rateLimitExceeded", "429 Client Error", "'code': 368")
ECART_PASSAGERES = dt.timedelta(minutes=60)


def passagere(erreur: str | None) -> bool:
    return any(m in (erreur or "") for m in PASSAGERES)


QUOTA_YOUTUBE = {"epuise": False}  # mis à vrai au premier « quotaExceeded » d'un passage


def completer_youtube(client, d: dict, vid: str, chemins: dict, etapes) -> list[str]:
    """Miniature, sous-titres, playlist d'une vidéo déjà envoyée ; renvoie les notes des étapes ratées
    (souvent le quota du jour : elles sont refaites aux passages suivants)."""
    actions = {
        "miniature": lambda: d.get("miniature") and client.miniature(vid, chemins[d["miniature"]]),
        "sous-titres": lambda: d.get("sous_titres") and client.sous_titres(
            vid, chemins[d["sous_titres"]["fichier"]], d["sous_titres"].get("langue", d.get("langue", "fr")),
            d["sous_titres"].get("nom", "")),
        "playlist": lambda: d.get("playlist") and client.ajouter_playlist(vid, d["playlist"]),
    }
    notes = []
    for etape in etapes:
        try:
            actions[etape]()
        except Exception as e:  # la vidéo est envoyée : on note et on continue
            notes.append(f"{etape} : {e}")
    return notes


def etapes_ratees(notes: list[str]) -> list[str]:
    return [e for e in ETAPES_YOUTUBE if any(n.startswith(f"{e} :") for n in notes or [])]


DUREE_STORY = 59  # secondes : une story vidéo de Page ne dépasse pas 60 s (API Stories de Meta)


def couper_story(video: str, duree: int = DUREE_STORY) -> str:
    """Garde les `duree` premières secondes (l'accroche du Short) quand la vidéo est plus longue."""
    import subprocess
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                       capture_output=True, text=True, check=True)
    if float(r.stdout.strip() or 0) <= duree:
        return video
    sortie = video[:-4] + "-story.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video, "-t", str(duree), "-c:v", "libx264", "-preset",
                    "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000",
                    "-ac", "2", "-movflags", "+faststart", sortie], check=True)
    return sortie


def executer(p: L.Publication, que_faire: str, chemins: dict, fab) -> dict:
    d = p.donnees
    video = chemins[d["video"]]
    if p.plateforme == "youtube":
        client = fab["youtube"](p.compte)
        publier_a = p.quand.strftime("%Y-%m-%dT%H:%M:%SZ") if que_faire == "programmer" else None
        res = client.envoyer(d, video, publier_a)
        vid = res["id"]
        notes = completer_youtube(client, d, vid, chemins, ETAPES_YOUTUBE)
        return {"id": vid, "url": f"https://youtu.be/{vid}", "notes": notes}
    if p.plateforme in ("facebook", "facebook_reel"):
        client = fab[p.plateforme](p.compte)
        quand = int(p.quand.timestamp()) if que_faire == "programmer" else None
        return (client.video if p.plateforme == "facebook" else client.reel)(d, video, quand)
    if p.plateforme == "facebook_story":
        return fab["facebook_story"](p.compte).story(d, couper_story(video))
    if p.plateforme == "instagram":
        return fab["instagram"](p.compte).reel(d, video)
    if p.plateforme == "tiktok":
        return fab["tiktok"](p.compte).publier(d, video)
    raise ValueError(p.plateforme)


def bloque(p: L.Publication) -> str | None:
    if p.plateforme == "youtube" and not yt.audite():
        return "audit YouTube pas encore passé (YOUTUBE_AUDITE) : à publier à la main"
    return None


FICHIER_ANNULATIONS = os.path.join(os.path.dirname(__file__), "..", "..", "publication", "annulations.yaml")


def annulations(chemin: str = FICHIER_ANNULATIONS) -> set[str]:
    """Publications retirées d'un lot déjà commencé (« <lot>:<publication> »), décidées dans le fil Diffusion.
    Un lot commencé ne peut plus être redéposé : cette liste versionnée évite qu'une publication parte."""
    import yaml
    if not os.path.isfile(chemin):
        return set()
    with open(chemin, encoding="utf-8") as f:
        d = yaml.safe_load(f) or {}
    return {str(x) for x in d.get("annulees", [])}


def plateformes_en_pause(chemin: str = FICHIER_ANNULATIONS) -> set[str]:
    """Plateformes que le robot ne touche plus du tout pour l'instant (clé « plateformes_en_pause »),
    par exemple après un blocage anti-spam de Meta (19/12/2026). Un nom de compte (« facebook_anglais ») y met
    seulement ce compte en pause (25/12/2026). Rien n'est marqué : tout reprend quand on la retire."""
    import yaml
    if not os.path.isfile(chemin):
        return set()
    with open(chemin, encoding="utf-8") as f:
        d = yaml.safe_load(f) or {}
    return {str(x) for x in d.get("plateformes_en_pause", [])}


def traiter_lot(gh: GitHub, version: dict, maintenant: dt.datetime, essai: bool, fab=None,
                annulees: set[str] | None = None, pauses: set[str] | None = None,
                cache: dict | None = None) -> list[str]:
    cache = {} if cache is None else cache
    annulees = annulations() if annulees is None else annulees
    pauses = plateformes_en_pause() if pauses is None else pauses
    fab = fab or fabriques()
    lot = charger_lot(gh, version)
    empreinte = lot.empreinte()
    approbation = gh.approbation(lot.id, empreinte)
    if not approbation:
        cache.setdefault("lus", {})[lot.id] = (lot, {})  # pour la veille des sorties
        return [f"Lot {lot.id} : pas approuvé par JG pour l'empreinte {empreinte[:12]}…, rien n'est fait "
                f"({len(getattr(gh, '_validations', None) or [])} validations lues)."]
    etat = gh.lire_etat(version)
    cache.setdefault("lus", {})[lot.id] = (lot, etat)  # « etat » est tenu à jour ci-dessous
    cache.setdefault("approuves", set()).add(lot.id)
    journal = []
    with tempfile.TemporaryDirectory() as dossier:
        for p in lot.publications:
            deja = etat.get(p.id, {})
            ratees = etapes_ratees(deja.get("notes")) if p.plateforme == "youtube" else []
            dernier = deja.get("dernier_complement")
            espace = not dernier or maintenant - dt.datetime.fromisoformat(dernier) >= ECART_COMPLEMENTS
            proche = p.quand - maintenant <= HORIZON_COMPLEMENTS
            retiree = f"{lot.id}:{p.id}" in annulees
            if deja.get("statut") in ("programmee", "publiee") and ratees and not essai and espace \
                    and proche and not retiree and not QUOTA_YOUTUBE["epuise"] \
                    and deja.get("essais_complements", 0) < 20:
                try:  # refaire miniature, sous-titres ou playlist ratés (quota du jour épuisé, etc.)
                    chemins = {n: verifier_fichier(gh, version, lot, n, dossier)
                               for n in p.fichiers() if n != p.donnees.get("video")}
                    notes = completer_youtube(fab["youtube"](p.compte), p.donnees, deja["id"], chemins, ratees)
                except Exception as e:
                    notes = deja.get("notes", []) + [f"complements : {e}"]
                if any("quotaExceeded" in n for n in notes):
                    QUOTA_YOUTUBE["epuise"] = True
                deja.update(notes=notes, essais_complements=deja.get("essais_complements", 0) + 1,
                            dernier_complement=maintenant.isoformat())
                etat[p.id] = deja
                journal.append(f"{p.id} : compléments refaits ({', '.join(ratees)}), "
                               f"{'tout est en place' if not etapes_ratees(notes) else 'encore à refaire : ' + ', '.join(etapes_ratees(notes))}")
                gh.ecrire_etat(version, etat)
                continue
            if deja.get("statut") in ("programmee", "publiee", "manquee", "a_la_main", "annulee"):
                continue
            if f"{lot.id}:{p.id}" in annulees:
                etat[p.id] = {"statut": "annulee", "le": maintenant.isoformat(),
                              "note": "retirée (publication/annulations.yaml)"}
                journal.append(f"{p.id} : annulée (publication/annulations.yaml)")
                if not essai:
                    gh.ecrire_etat(version, etat)
                continue
            if p.plateforme in pauses or p.compte in pauses:
                continue
            if deja.get("statut") == "erreur":
                if passagere(deja.get("erreur")):
                    if maintenant - dt.datetime.fromisoformat(deja["le"]) < ECART_PASSAGERES:
                        continue
                    if p.plateforme == "youtube" and QUOTA_YOUTUBE["epuise"]:
                        continue
                elif deja.get("essais", 0) >= ESSAIS_MAX:
                    continue
            que_faire = L.action(p, maintenant)
            if que_faire == "attendre":
                continue
            raison = bloque(p)
            if que_faire == "manquee" or raison:
                statut = "manquee" if que_faire == "manquee" else "a_la_main"
                etat[p.id] = {"statut": statut, "le": maintenant.isoformat(),
                              "note": raison or "heure dépassée de plus de 2 h : à voir avec JG"}
                journal.append(f"{p.id} : {etat[p.id]['note']}")
                if not essai:
                    gh.ecrire_etat(version, etat)
                continue
            probleme = probleme_video_longue(gh, p, cache)
            if probleme:
                journal.append(f"{p.id} : ALERTE, Short retenu ({probleme})")
                if not essai and deja.get("alerte") != probleme:
                    try:  # une seule alerte par raison, pas à chaque passage
                        gh.commenter(ISSUE_ALERTES, message_alerte(lot.id, p, probleme))
                    except Exception as e:
                        journal.append(f"{p.id} : alerte non envoyée ({e})")
                    etat[p.id] = {**deja, "alerte": probleme, "le_alerte": maintenant.isoformat()}
                    gh.ecrire_etat(version, etat)
                continue
            if essai:
                journal.append(f"[essai] {p.id} : {que_faire} sur {NOMS[p.plateforme]} ({p.compte}) "
                               f"pour {L.heure_locale(p.quand)}")
                continue
            if p.plateforme == "youtube" and QUOTA_YOUTUBE["epuise"]:
                journal.append(f"{p.id} : quota YouTube du jour épuisé, envoi au prochain passage")
                continue
            try:
                chemins = {n: verifier_fichier(gh, version, lot, n, dossier) for n in p.fichiers()}
                p = avec_liens_cloudflare(p)
                res = executer(p, que_faire, chemins, fab)
                etat[p.id] = {"statut": "programmee" if que_faire == "programmer" else "publiee",
                              "le": maintenant.isoformat(), "approbation": approbation, **res}
                journal.append(f"{p.id} : {etat[p.id]['statut']} {res.get('url', '')}")
                if res.get("confidentialite") == "brouillon":
                    try:  # TikTok avant l'examen : la légende part en notification à JG (19/12/2026)
                        gh.commenter(ISSUE_LEGENDES, message_legende(p))
                    except Exception as e:
                        journal.append(f"{p.id} : légende non envoyée ({e})")
            except Exception as e:
                texte = detail(e)
                if p.plateforme == "tiktok" and any(m in texte for m in TIKTOK_NON_LIVRE) and not essai:
                    try:
                        lien = tiktok_a_la_main(gh, p, chemins[p.donnees["video"]])
                        etat[p.id] = {"statut": "a_la_main", "le": maintenant.isoformat(), "lien": lien,
                                      "note": f"brouillon non livré par TikTok ({texte[:120]}) : vidéo et légende envoyées à JG"}
                        journal.append(f"{p.id} : à publier à la main, vidéo et légende envoyées à JG ({lien})")
                        gh.ecrire_etat(version, etat)
                        continue
                    except Exception as e2:
                        texte += f" ; envoi à la main impossible : {detail(e2)}"
                essais = etat.get(p.id, {}).get("essais", 0) + (0 if passagere(texte) else 1)
                if p.plateforme == "youtube" and "quotaExceeded" in texte:
                    QUOTA_YOUTUBE["epuise"] = True
                etat[p.id] = {"statut": "erreur", "essais": essais, "le": maintenant.isoformat(),
                              "erreur": texte[:500]}
                journal.append(f"{p.id} : ERREUR ({detail(e)})")
                traceback.print_exc()
            gh.ecrire_etat(version, etat)  # après chaque publication, pour ne jamais publier deux fois
    return journal or [f"Lot {lot.id} : rien à faire maintenant."]


def cmd_publier(gh: GitHub, essai: bool, lot_id: str | None, maintenant=None) -> int:
    maintenant = maintenant or dt.datetime.now(dt.timezone.utc)
    erreurs = 0
    QUOTA_YOUTUBE["epuise"] = False
    cache = {}  # lots des vidéos longues, lus une fois par passage
    illisibles = 0
    try:  # d'abord les retraits planifiés : ils passent avant les envois, qui consomment le quota YouTube
        traiter_planifiees(gh, maintenant, essai)  # échecs (quota…) refaits aux passages suivants
    except Exception as e:
        erreurs += 1
        ecrire_resume(f"### Suppressions planifiées\n- ERREUR ({detail(e)})")
        traceback.print_exc()
    # Lots dans l'ordre de leur nom, qui commence par leur date : les sorties proches passent avant les
    # lointaines quand le quota YouTube du jour ne suffit pas pour tout envoyer.
    for version in sorted(gh.lots(), key=lambda v: v.get("name", "")):
        if lot_id and version["name"] != f"lot-{lot_id}":
            continue
        try:
            journal = traiter_lot(gh, version, maintenant, essai, cache=cache)
        except Exception as e:
            journal = [f"{version['name']} : ERREUR ({detail(e)})"]
            illisibles += 1
            traceback.print_exc()
        erreurs += sum("ERREUR" in j for j in journal)
        ecrire_resume(f"### {version['name']}\n" + "\n".join(f"- {j}" for j in journal))
    if not lot_id and not illisibles:  # un lot illisible ferait croire à une sortie absente
        try:
            alertes = veille.surveiller(gh, cache.get("lus", {}), cache.get("approuves", set()), annulations(),
                                        maintenant, essai, ISSUE_ALERTES)
            ecrire_resume("### Veille des sorties\n" + "\n".join(f"- {a}" for a in alertes or ["Rien à signaler."]))
        except Exception as e:  # la veille ne doit jamais empêcher de publier
            ecrire_resume(f"### Veille des sorties\n- non faite ({detail(e)})")
            traceback.print_exc()
    return 1 if erreurs else 0


COMPTES = {
    "youtube": ("youtube_fr", "youtube_en", "youtube_excel", "youtube_anglais", "youtube_humankind"),
    "meta": ("facebook_actu_basics", "facebook_actu_basics_en", "facebook_excel", "facebook_anglais",
             "instagram_fr", "instagram_en", "instagram_excel", "instagram_anglais",
             "facebook_humankind", "instagram_humankind"),
}


def cmd_verifier() -> int:
    """Pour chaque compte dont les secrets existent : à quelle chaîne ou page mène-t-il ? Rien n'est publié."""
    from .meta import nom_compte
    lignes = ["| Compte | Résultat |", "|---|---|"]
    for c in COMPTES["youtube"]:
        if not os.environ.get(f"{c.upper()}_REFRESH_TOKEN"):
            lignes.append(f"| {c} | pas encore de jeton |")
            continue
        try:
            client = yt.YouTube(c)
            listes = " ; ".join(f"« {t} »" for t in client.playlists()) or "aucune"
            lignes.append(f"| {c} | {client.chaine()} — playlists : {listes} |")
        except Exception as e:
            lignes.append(f"| {c} | ERREUR : {detail(e)[:400]} |")
    for c in COMPTES["meta"]:
        if not os.environ.get(f"META_{c.upper()}_TOKEN"):
            lignes.append(f"| {c} | pas encore de jeton |")
            continue
        try:
            lignes.append(f"| {c} | {nom_compte(c)} |")
        except Exception as e:
            lignes.append(f"| {c} | ERREUR : {detail(e)[:400]} |")
    inventaire = []
    for c in COMPTES["youtube"]:
        if not os.environ.get(f"{c.upper()}_REFRESH_TOKEN"):
            continue
        try:
            vids = yt.YouTube(c).videos()
        except Exception as e:
            inventaire.append(f"\n### {c}\n\nERREUR : {detail(e)[:400]}")
            continue
        t = [f"\n### {c} ({len(vids)} vidéos)\n", "| Date | Visibilité | Durée | Titre | Lien |", "|---|---|---|---|---|"]
        for v in sorted(vids, key=lambda v: v["date"]):
            vis = v["visibilite"] + (f" → {v['publier_a'][:16]}" if v["publier_a"] else "")
            titre = v["titre"].replace("|", "/")
            t.append(f"| {v['date']} | {vis} | {v['duree']} | {titre} | https://youtu.be/{v['id']} |")
        inventaire.append("\n".join(t))
    from .meta import Instagram
    for c in [c for c in COMPTES["meta"] if c.startswith("instagram_")]:
        if not os.environ.get(f"META_{c.upper()}_TOKEN"):
            continue
        try:
            pubs = Instagram(c).publications()
        except Exception as e:
            inventaire.append(f"\n### {c}\n\nERREUR : {detail(e)[:400]}")
            continue
        t = [f"\n### {c} ({len(pubs)} publications)\n", "| Date | Type | Légende | Lien |", "|---|---|---|---|"]
        for m in pubs:
            leg = (m.get("caption") or "").replace("|", "/").replace("\n", " ")[:80]
            t.append(f"| {m.get('timestamp', '')[:16]} | {m.get('media_product_type') or m.get('media_type', '')} | {leg} | {m.get('permalink', '')} |")
        inventaire.append("\n".join(t))
    for c in [c for c in COMPTES["meta"] if c.startswith("facebook_")]:
        if not os.environ.get(f"META_{c.upper()}_TOKEN"):
            continue
        try:
            st = Facebook(c).statistiques()
        except Exception as e:
            inventaire.append(f"\n### {c}\n\nERREUR : {detail(e)[:400]}")
            continue
        pg = st["page"]
        t = [f"\n### {c} : {pg.get('followers_count', '?')} abonnés, {pg.get('fan_count', '?')} mentions J'aime "
             f"({len(st['videos'])} vidéos)\n", "| Date | Sorte | Vues | Titre | Lien |", "|---|---|---|---|---|"]
        for v in st["videos"]:
            titre = (v.get("title") or v.get("description") or v.get("erreur") or "").replace("|", "/").replace("\n", " ")[:70]
            t.append(f"| {v.get('created_time', '')[:16]} | {v['sorte']} | {v.get('vues', '?')} | {titre} | {v.get('permalink_url', '')} |")
        inventaire.append("\n".join(t))
    for c in ("tiktok_fr", "tiktok_en", "tiktok_excel", "tiktok_anglais", "tiktok_humankind"):
        try:
            vids = tk.TikTok(c).videos()
        except Exception as e:
            inventaire.append(f"\n### {c}\n\nERREUR (scope video.list ?) : {detail(e)[:400]}")
            continue
        t = [f"\n### {c} ({len(vids)} vidéos)\n", "| Date | Titre | Lien |", "|---|---|---|"]
        for v in sorted(vids, key=lambda v: v.get("create_time", 0)):
            quand = dt.datetime.fromtimestamp(v.get("create_time", 0), dt.timezone.utc).strftime("%Y-%m-%d %H:%M")
            titre = (v.get("title") or v.get("video_description") or "").replace("|", "/").replace("\n", " ")[:80]
            t.append(f"| {quand} | {titre} | {v.get('share_url', '')} |")
        inventaire.append("\n".join(t))
    lignes.append(f"| YouTube audité | {'oui' if yt.audite() else 'non'} |")
    lignes.append(f"| TikTok audité | {'oui' if tk.audite() else 'non'} |")
    ecrire_resume("## Vérification des accès\n\n" + "\n".join(lignes)
                  + "\n\n## Inventaire des vidéos\n" + "\n".join(inventaire))
    return 1 if "ERREUR" in "\n".join(lignes) else 0


def appliquer_suppression(doc: dict, essai: bool, faits: dict | None = None, cle: str = "") -> tuple[list[str], int]:
    """Lignes du tableau et nombre d'erreurs pour les vidéos d'une liste de suppression.
    faits : vidéos déjà traitées (« <cle>:<compte>:<id> » -> résultat), sautées puis complétées ;
    sert aux suppressions planifiées, refaites à chaque passage jusqu'à réussite."""
    garder = set(doc.get("garder") or [])
    # « publiques: true » : la liste corrige aussi des vidéos publiques (accord explicite de JG, ex. 27/12/2026).
    publiques = doc.get("publiques") is True
    lignes, clients, erreurs = [], {}, 0
    for v in doc.get("videos") or []:
        c, vid, titre = v["compte"], v["id"], v["titre"]
        action = "remplacer" if "remplacer" in v else v.get("reprogrammer", "supprimer")
        marque = f"{cle}:{c}:{vid}:{action}"
        if faits is not None and marque in faits:
            continue
        if vid in garder:
            res = "gardée (liste « garder »)"
        elif c.startswith("youtube") and QUOTA_YOUTUBE["epuise"]:
            res = "ERREUR : quota YouTube du jour épuisé, refait au passage suivant"
            erreurs += 1
        else:
            try:
                client = clients.setdefault(c, Facebook(c) if c.startswith("facebook") else yt.YouTube(c))
                actuel = client.titre_de(vid)
                if actuel is None:
                    res = "déjà absente"
                elif actuel.replace("|", "/").strip() != titre.replace("|", "/").strip():
                    res = f"NON SUPPRIMÉE : titre différent (« {actuel} »)"
                    erreurs += 1
                elif "remplacer" in v:
                    # Correction d'un texte de la description (lien, mention), vidéo privée ou programmée seulement ; le reste ne bouge pas.
                    de, par = v["remplacer"]["de"], v["remplacer"]["par"]
                    if essai:
                        res = (f"remplacerait « {de} » par « {par} »"
                               + (" (vidéos publiques comprises)" if publiques else " (vidéos privées seulement)"))
                    elif not c.startswith(("youtube", "facebook")):
                        res = "ERREUR : remplacement prévu pour YouTube et Facebook seulement"
                    else:
                        res = client.remplacer_dans_description(vid, de, par, privee_seulement=not publiques)
                    if res.startswith(("ERREUR", "NON MODIFIÉE")):
                        erreurs += 1
                elif "reprogrammer" in v:
                    quand = v["reprogrammer"]  # RFC 3339 UTC, ou vide : en attente (privée, sans date)
                    cible = f"programmée le {quand}" if quand else "remise en attente (privée, sans date)"
                    if essai:
                        res = f"serait {cible}"
                    else:
                        client.reprogrammer(vid, quand or None)
                        res = cible
                elif essai:
                    res = "serait supprimée"
                else:
                    client.supprimer(vid)
                    res = "supprimée"
            except Exception as e:
                res = f"ERREUR : {detail(e)[:300]}"
                if "quotaExceeded" in res:
                    QUOTA_YOUTUBE["epuise"] = True
                erreurs += 1
        if faits is not None and not essai and not res.startswith(("ERREUR", "NON SUPPRIMÉE", "NON MODIFIÉE")):
            faits[marque] = res
        lien = f"https://www.facebook.com/{vid}" if c.startswith("facebook") else f"https://youtu.be/{vid}"
        lignes.append(f"| {c} | {lien} | {titre.replace('|', '/')} | {res} |")
    return lignes, erreurs


PLANIFIEES = "publication/suppressions/planifiees.yaml"
ETAT_PLANIFIEES = "etat-suppressions-planifiees"


def traiter_planifiees(gh: GitHub, maintenant: dt.datetime, essai: bool, chemin: str = PLANIFIEES) -> list[str]:
    """Suppressions et remises en attente planifiées (fichier versionné, décisions de JG) : chaque passage
    du robot, quel qu'en soit le déclencheur, applique celles dont la fenêtre est ouverte, jusqu'à réussite.
    Ainsi un retrait prévu à 9 h ne dépend plus d'une session Claude ni d'un horaire précis."""
    import yaml
    if not os.path.exists(chemin):
        return []
    with open(chemin, encoding="utf-8") as f:
        prevues = (yaml.safe_load(f) or {}).get("planifiees") or []
    a_faire = []
    for p in prevues:
        debut = dt.datetime.fromisoformat(str(p["a_partir_de"]).replace("Z", "+00:00"))
        fin = dt.datetime.fromisoformat(str(p["jusqu_a"]).replace("Z", "+00:00"))
        if debut <= maintenant < fin:
            a_faire.append(p["fichier"])
    if not a_faire:
        return []
    version = gh.version_etat(ETAT_PLANIFIEES)
    faits = gh.lire_etat(version)
    avant = dict(faits)
    journal = []
    for fichier in a_faire:
        try:
            with open(fichier, encoding="utf-8") as f:
                doc = yaml.safe_load(f)
        except OSError as e:
            ecrire_resume(f"### Suppression planifiée {fichier}\n- ERREUR : {e}")
            continue
        lignes, erreurs = appliquer_suppression(doc, essai, faits, cle=os.path.basename(fichier))
        if lignes:
            ecrire_resume(f"### Suppression planifiée {os.path.basename(fichier)}\n\n"
                          "| Compte | Vidéo | Titre | Résultat |\n|---|---|---|---|\n" + "\n".join(lignes))
            print("\n".join(lignes))
            journal.append(f"{fichier} : {len(lignes) - erreurs} faite(s), {erreurs} à refaire")
    if faits != avant and not essai:
        gh.ecrire_etat(version, faits)
    return journal


def cmd_supprimer(fichier: str, essai: bool) -> int:
    """Supprime (ou, avec la clé « reprogrammer », change la date de sortie YouTube de) les vidéos d'une liste
    versionnée (publication/suppressions/), décidée par JG.
    Garde-fous : la vidéo doit exister sur la chaîne du compte indiqué, son titre doit être celui de
    la liste, et aucun identifiant de « garder » n'est jamais supprimé."""
    import yaml
    with open(fichier, encoding="utf-8") as f:
        doc = yaml.safe_load(f)
    lignes = [f"## Suppression {doc.get('suppression', '')}{' (essai à blanc)' if essai else ''}",
              "", f"Décision : {doc.get('decision', '?')}", "",
              "| Compte | Vidéo | Titre | Résultat |", "|---|---|---|---|"]
    tableau, erreurs = appliquer_suppression(doc, essai)
    lignes += tableau
    clients = {}
    if doc.get("playlists"):
        lignes += ["", "| Compte | Playlist | Résultat |", "|---|---|---|"]
    for pl in doc.get("playlists") or []:
        c, titre = pl["compte"], pl["titre"]
        action = pl.get("action", "supprimer")
        try:
            client = clients.setdefault(c, yt.YouTube(c))
            if action == "supprimer":
                pid = client.playlist_ids().get(titre)
                if pid is None:
                    res = "déjà absente"
                elif essai:
                    res = "serait supprimée"
                else:
                    client.supprimer_playlist(pid)
                    res = "supprimée"
            elif action == "renommer":
                # Renomme seulement une playlist vide (sinon ses vidéos décident : on prévient sans rien toucher).
                infos = client.playlist_infos()
                nouveau = pl["nouveau_titre"]
                if nouveau in infos:
                    res = "déjà renommée"
                elif titre not in infos:
                    res = "ERREUR : playlist absente"
                    erreurs += 1
                elif infos[titre]["videos"]:
                    res = f"NON RENOMMÉE : elle contient {infos[titre]['videos']} vidéo(s)"
                    erreurs += 1
                elif essai:
                    res = f"serait renommée « {nouveau} » (vide)"
                else:
                    i = infos[titre]
                    client.renommer_playlist(i["id"], nouveau, i["description"], i["langue"])
                    res = f"renommée « {nouveau} »"
            elif action == "creer":
                infos = client.playlist_infos()
                modele = infos.get(pl.get("modele", ""), {})
                conf = pl.get("confidentialite") or modele.get("confidentialite", "public")
                if titre in infos:
                    res = "existe déjà"
                elif essai:
                    res = f"serait créée ({conf})"
                else:
                    pid = client.creer_playlist(titre, conf, pl.get("description", ""), modele.get("langue"))
                    res = f"créée ({conf}, {pid})"
            else:
                res = f"ERREUR : action inconnue « {action} »"
                erreurs += 1
        except Exception as e:
            res = f"ERREUR : {detail(e)[:300]}"
            erreurs += 1
        lignes.append(f"| {c} | {titre.replace('|', '/')} | {res} |")
    ecrire_resume("\n".join(lignes))
    print("\n".join(lignes))
    return 1 if erreurs else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="robot")
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("resume"); r.add_argument("--lot", required=True); r.add_argument("--empreinte")
    p = sp.add_parser("publier"); p.add_argument("--essai", action="store_true"); p.add_argument("--lot")
    e = sp.add_parser("empreinte"); e.add_argument("fichier")
    sp.add_parser("verifier")
    s = sp.add_parser("supprimer"); s.add_argument("fichier"); s.add_argument("--essai", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "empreinte":
        with open(a.fichier, encoding="utf-8") as f:
            print(L.charger(f.read()).empreinte())
        return 0
    if a.cmd == "verifier":
        return cmd_verifier()
    if a.cmd == "supprimer":
        return cmd_supprimer(a.fichier, a.essai)
    gh = depuis_environnement()
    if a.cmd == "resume":
        return cmd_resume(gh, a.lot, a.empreinte)
    return cmd_publier(gh, a.essai, a.lot)


if __name__ == "__main__":
    sys.exit(main())
