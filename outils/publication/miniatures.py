"""Pose des miniatures sur des vidéos YouTube déjà en ligne, sans rien changer d'autre.

Les images sont dans `publication/miniatures/`, une par vidéo, nommée
« <compte>__<id YouTube>.jpg » (par exemple « youtube_fr__iHH4TR42QbQ.jpg »). Une nouvelle image
pour une vidéo déjà faite (empreinte différente) est reposée. L'état (vidéos faites, erreurs) est
gardé dans « etat.json » de la version brouillon « miniatures-youtube » (créée par le workflow,
à ne jamais publier ni supprimer) : une vidéo réussie n'est jamais renvoyée.

Coût : 50 unités de quota par miniature (plus 1 pour la vérification). Arrêt net au premier
refus de quota ; le reste part au passage suivant.

Usage : python -m outils.publication.miniatures [--essai] [--comptes youtube_fr,youtube_en] [--limite N]
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import io
from pathlib import Path

from .github import depuis_environnement
from .youtube import API, YouTube

VERSION = "miniatures-youtube"
DOSSIER = Path(__file__).resolve().parents[2] / "publication" / "miniatures"


def ressemblance(a: bytes, b: bytes) -> float | None:
    """Écart moyen (0 = identique, 255 = opposé) entre deux images réduites ; None sans Pillow."""
    try:
        from PIL import Image
    except ImportError:
        return None
    pa = Image.open(io.BytesIO(a)).convert("L").resize((32, 18))
    pb = Image.open(io.BytesIO(b)).convert("L").resize((32, 18))
    return sum(abs(x - y) for x, y in zip(pa.getdata(), pb.getdata())) / (32 * 18)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--essai", action="store_true")
    ap.add_argument("--comptes", default="")
    ap.add_argument("--limite", type=int, default=0, help="au plus N miniatures par compte (0 = toutes)")
    a = ap.parse_args()
    comptes = {c.strip() for c in a.comptes.split(",") if c.strip()}

    gh = depuis_environnement()
    version = gh.version_etat(VERSION)
    etat = gh.lire_etat(version)
    images = sorted(DOSSIER.glob("*__*.jpg"))
    faits_par_compte: dict[str, int] = {}
    yts: dict[str, YouTube] = {}
    bilan = []
    refuses: set[str] = set()  # compte qui refuse (chaîne non vérifiée…) : on n'insiste pas
    for chemin in images:
        compte, vid = chemin.stem.split("__", 1)
        image = chemin.read_bytes()
        empreinte = hashlib.sha256(image).hexdigest()[:16]
        if (comptes and compte not in comptes) or compte in refuses:
            continue
        if etat.get(vid, {}).get("statut") == "posee" and etat[vid].get("empreinte") == empreinte:
            continue
        if a.limite and faits_par_compte.get(compte, 0) >= a.limite:
            continue
        faits_par_compte[compte] = faits_par_compte.get(compte, 0) + 1
        if a.essai:
            bilan.append(f"ESSAI {compte} {vid} : la miniature serait posée")
            continue
        yt = yts.setdefault(compte, YouTube(compte))
        try:
            yt.miniature(vid, str(chemin))
        except Exception as e:  # message de Google, jamais de jeton dedans
            detail = getattr(getattr(e, "response", None), "text", "") or str(e)
            etat[vid] = {"compte": compte, "statut": "erreur", "detail": detail[:500],
                         "quand": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
            bilan.append(f"ERREUR {compte} {vid} : {detail[:300]}")
            if "quota" in detail.lower():
                bilan.append("Quota du jour épuisé : arrêt, le reste au prochain passage.")
                break
            if "forbidden" in detail.lower() or "403" in detail:
                refuses.add(compte)
                bilan.append(f"  {compte} refuse les miniatures : ses autres vidéos attendent.")
            continue
        # vérification : l'image servie par YouTube ressemble-t-elle à la nôtre ?
        ecart = None
        try:
            r = yt.s.get(f"{API}/videos", params={"part": "snippet", "id": vid}, headers=yt._h(), timeout=60)
            r.raise_for_status()
            th = r.json()["items"][0]["snippet"]["thumbnails"]
            url = (th.get("maxres") or th.get("standard") or th.get("high"))["url"]
            servie = yt.s.get(url, timeout=60)
            if servie.ok:
                ecart = ressemblance(image, servie.content)
        except Exception as e:
            bilan.append(f"  (vérification impossible pour {vid} : {e})")
        etat[vid] = {"compte": compte, "statut": "posee", "empreinte": empreinte, "ecart": ecart,
                     "quand": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
        bilan.append(f"OK {compte} {vid} (écart avec l'image servie : {ecart if ecart is None else round(ecart, 1)})")
    if not a.essai:
        gh.ecrire_etat(version, etat)
    print("\n".join(bilan) or "Rien à faire.")
    print(f"Posées en tout : {sum(1 for v in etat.values() if v.get('statut') == 'posee')}")
    return 1 if any(l.startswith("ERREUR") for l in bilan) else 0


if __name__ == "__main__":
    raise SystemExit(main())
