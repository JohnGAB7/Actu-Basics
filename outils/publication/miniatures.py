"""Pose des miniatures sur des vidéos YouTube déjà en ligne, sans rien changer d'autre.

Les images sont dans la version brouillon « miniatures-youtube » (à ne jamais publier ni
supprimer), une par vidéo, nommée « <compte>__<id YouTube>.jpg » (par exemple
« youtube_fr__iHH4TR42QbQ.jpg »). L'état (vidéos déjà faites, erreurs) est gardé dans son
« etat.json » : une vidéo réussie n'est jamais renvoyée, donc relancer ne coûte rien.

Coût : 50 unités de quota par miniature (plus 1 pour la vérification). Arrêt net au premier
refus de quota ; le reste part au passage suivant.

Usage : python -m outils.publication.miniatures [--essai] [--comptes youtube_fr,youtube_en] [--limite N]
"""
from __future__ import annotations

import argparse
import datetime as dt
import io
import os
import tempfile

from .github import depuis_environnement
from .youtube import API, YouTube

VERSION = "miniatures-youtube"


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
    images = sorted((x for x in version.get("assets", []) if x["name"].endswith(".jpg")), key=lambda x: x["name"])
    faits_par_compte: dict[str, int] = {}
    yts: dict[str, YouTube] = {}
    bilan = []
    for actif in images:
        compte, vid = actif["name"][:-4].split("__", 1)
        if comptes and compte not in comptes:
            continue
        if etat.get(vid, {}).get("statut") == "posee":
            continue
        if a.limite and faits_par_compte.get(compte, 0) >= a.limite:
            continue
        faits_par_compte[compte] = faits_par_compte.get(compte, 0) + 1
        if a.essai:
            bilan.append(f"ESSAI {compte} {vid} : la miniature serait posée")
            continue
        yt = yts.setdefault(compte, YouTube(compte))
        image = gh.lire_actif(actif)
        with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as f:
            f.write(image)
        try:
            yt.miniature(vid, f.name)
        except Exception as e:  # message de Google, jamais de jeton dedans
            detail = getattr(getattr(e, "response", None), "text", "") or str(e)
            etat[vid] = {"compte": compte, "statut": "erreur", "detail": detail[:500],
                         "quand": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
            bilan.append(f"ERREUR {compte} {vid} : {detail[:300]}")
            if "quota" in detail.lower():
                bilan.append("Quota du jour épuisé : arrêt, le reste au prochain passage.")
                break
            continue
        finally:
            os.unlink(f.name)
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
        etat[vid] = {"compte": compte, "statut": "posee", "ecart": ecart,
                     "quand": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
        bilan.append(f"OK {compte} {vid} (écart avec l'image servie : {ecart if ecart is None else round(ecart, 1)})")
    if not a.essai:
        gh.ecrire_etat(version, etat)
    print("\n".join(bilan) or "Rien à faire.")
    print(f"Posées en tout : {sum(1 for v in etat.values() if v.get('statut') == 'posee')}")
    return 1 if any(l.startswith("ERREUR") for l in bilan) else 0


if __name__ == "__main__":
    raise SystemExit(main())
