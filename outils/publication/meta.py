"""Meta Graph API : page Facebook (vidéo longue et Reel, programmés) et Reels Instagram.

Jetons : un jeton de page longue durée par page Facebook (META_<COMPTE>_TOKEN, par exemple
META_FACEBOOK_ACTU_BASICS_TOKEN) et son identifiant (META_<COMPTE>_ID) ; pour Instagram,
l'identifiant du compte professionnel (META_INSTAGRAM_FR_ID) et le jeton de la page liée
(META_INSTAGRAM_FR_TOKEN). Instagram ne sait pas programmer par l'API : le robot publie à l'heure.
"""
from __future__ import annotations

import json
import os
import time

import requests

VERSION = os.environ.get("META_GRAPH_VERSION", "v25.0")
GRAPH = f"https://graph.facebook.com/{VERSION}"
GRAPH_VIDEO = f"https://graph-video.facebook.com/{VERSION}"
RUPLOAD = "https://rupload.facebook.com"
MORCEAU = 8 * 1024 * 1024


def _ids(compte: str) -> tuple[str, str]:
    prefixe = f"META_{compte.upper()}"
    return os.environ[f"{prefixe}_ID"], os.environ[f"{prefixe}_TOKEN"]


def _verifier(r: requests.Response) -> dict:
    try:
        d = r.json()
    except ValueError:
        r.raise_for_status()
        raise
    if r.status_code >= 400 or "error" in d:
        raise RuntimeError(f"Meta : {d.get('error', d)}")
    return d


def nom_compte(compte: str, session=None) -> str:
    """Nom du compte (page ou Instagram) lié aux identifiants (contrôle, ne modifie rien)."""
    ident, jeton = _ids(compte)
    s = session or requests.Session()
    champs = "username,name" if compte.startswith("instagram") else "name"
    d = _verifier(s.get(f"{GRAPH}/{ident}", params={"fields": champs, "access_token": jeton}, timeout=60))
    return d.get("username") or d.get("name") or ident


class Facebook:
    def __init__(self, compte: str, session=None):
        self.page, self.jeton = _ids(compte)
        self.s = session or requests.Session()

    def titre_de(self, video_id: str) -> str | None:
        """Titre d'une vidéo de la page (None si elle n'existe plus)."""
        r = self.s.get(f"{GRAPH}/{video_id}", params={"fields": "title,from", "access_token": self.jeton}, timeout=60)
        if r.status_code in (400, 404):
            return None
        d = _verifier(r)
        if d.get("from", {}).get("id") not in (None, self.page):
            raise RuntimeError("vidéo d'une autre page")
        return d.get("title") or ""

    def statistiques(self, limite: int = 50) -> dict:
        """Abonnés de la page et vues de ses vidéos et Reels récents (lecture seule, peu d'appels)."""
        jeton = {"access_token": self.jeton}
        page = _verifier(self.s.get(f"{GRAPH}/{self.page}", timeout=60,
                                    params={**jeton, "fields": "name,followers_count,fan_count"}))
        videos = []
        for chemin, sorte in (("videos", "vidéo"), ("video_reels", "Reel")):
            try:
                d = _verifier(self.s.get(f"{GRAPH}/{self.page}/{chemin}", timeout=60, params={
                    **jeton, "limit": str(limite), "fields": "id,title,description,created_time,permalink_url"}))
            except Exception as e:
                videos.append({"sorte": sorte, "erreur": str(e)[:150]})
                continue
            for v in d.get("data", []):
                videos.append({**v, "sorte": sorte})
        vus = {}
        for v in videos:
            if "id" not in v or v["id"] in vus:
                continue
            vus[v["id"]] = v
            for metrique in ("blue_reels_play_count", "total_video_views", "post_video_views"):
                try:
                    d = _verifier(self.s.get(f"{GRAPH}/{v['id']}/video_insights", timeout=60,
                                             params={**jeton, "metric": metrique}))
                    vals = (d.get("data") or [{}])[0].get("values") or [{}]
                    if vals[0].get("value") is not None:
                        v["vues"] = vals[0]["value"]
                        break
                except Exception:
                    continue
        return {"page": page, "videos": sorted(vus.values(), key=lambda v: v.get("created_time", ""))}

    def reprogrammer(self, video_id: str, publier_a: str | None) -> dict:
        """Change la date de sortie d'une vidéo programmée de la page, sans la renvoyer.
        publier_a : RFC 3339 UTC (« 2026-12-21T16:00:00Z »). Meta n'a pas de mise en attente sans date."""
        if not publier_a:
            raise ValueError("Facebook : une date de sortie est obligatoire pour reprogrammer")
        import datetime as _dt
        quand = int(_dt.datetime.fromisoformat(publier_a.replace("Z", "+00:00")).timestamp())
        return _verifier(self.s.post(f"{GRAPH}/{video_id}", timeout=60, data={
            "access_token": self.jeton, "published": "false", "scheduled_publish_time": str(quand)}))

    def remplacer_dans_description(self, video_id: str, de: str, par: str, privee_seulement: bool = True) -> str:
        """Remplace un texte dans la description d'une vidéo de la page, sans rien changer d'autre.
        Refuse une vidéo déjà sortie si privee_seulement ; vérifie ensuite que la date de sortie n'a pas bougé."""
        champs = {"fields": "description,published,scheduled_publish_time", "access_token": self.jeton}
        def lire():
            return _verifier(self.s.get(f"{GRAPH}/{video_id}", params=champs, timeout=60))
        avant = lire()
        if privee_seulement and avant.get("published") is not False:
            return "NON MODIFIÉE : vidéo déjà sortie (seules les vidéos programmées sont corrigées)"
        texte = avant.get("description") or ""
        n = texte.count(de)
        if not n:
            # Texte public de la publication (jamais de jeton) : pour écrire la correction exacte.
            return "rien à changer (texte absent) ; texte actuel : " + json.dumps(texte[:800], ensure_ascii=False)
        nouveau = texte.replace(de, par)
        _verifier(self.s.post(f"{GRAPH}/{video_id}", timeout=60,
                              data={"access_token": self.jeton, "description": nouveau}))
        import time
        for i in range(3):
            if i:
                time.sleep(5)
            apres = lire()
            ecarts = [k for k in ("published", "scheduled_publish_time") if avant.get(k) != apres.get(k)]
            if (apres.get("description") or "") != nouveau:
                ecarts.append("description")
            if not ecarts:
                break
        if ecarts:
            return f"ERREUR : écart après modification ({', '.join(ecarts)})"
        return f"texte remplacé ({n} fois) ; date de sortie inchangée ({avant.get('scheduled_publish_time') or 'sans date'})"

    def supprimer(self, video_id: str) -> None:
        _verifier(self.s.delete(f"{GRAPH}/{video_id}", params={"access_token": self.jeton}, timeout=60))

    def video(self, p: dict, video: str, programme_a: int | None) -> dict:
        """Vidéo longue, envoi par morceaux (jusqu'à 10 Go et 4 h). programme_a : horodatage Unix ou None."""
        url = f"{GRAPH_VIDEO}/{self.page}/videos"
        taille = os.path.getsize(video)
        d = _verifier(self.s.post(url, data={"access_token": self.jeton, "upload_phase": "start",
                                             "file_size": taille}, timeout=120))
        session_id, video_id = d["upload_session_id"], d["video_id"]
        debut, fin = int(d["start_offset"]), int(d["end_offset"])
        with open(video, "rb") as f:
            while debut < fin:
                f.seek(debut)
                morceau = f.read(fin - debut)
                d = _verifier(self.s.post(url, data={"access_token": self.jeton, "upload_phase": "transfer",
                                                     "upload_session_id": session_id, "start_offset": debut},
                                          files={"video_file_chunk": ("morceau", morceau)}, timeout=1800))
                debut, fin = int(d["start_offset"]), int(d["end_offset"])
        fin_donnees = {"access_token": self.jeton, "upload_phase": "finish", "upload_session_id": session_id,
                       "title": p["titre"], "description": p["description"]}
        if programme_a:
            fin_donnees.update(published="false", scheduled_publish_time=str(programme_a))
        _verifier(self.s.post(url, data=fin_donnees, timeout=300))
        return {"id": video_id, "url": f"https://www.facebook.com/{self.page}/videos/{video_id}"}

    def reel(self, p: dict, video: str, programme_a: int | None) -> dict:
        url = f"{GRAPH}/{self.page}/video_reels"
        d = _verifier(self.s.post(url, data={"access_token": self.jeton, "upload_phase": "start"}, timeout=120))
        video_id = d["video_id"]
        taille = os.path.getsize(video)
        with open(video, "rb") as f:
            _verifier(self.s.post(f"{RUPLOAD}/video-upload/{VERSION}/{video_id}", data=f, timeout=1800,
                                  headers={"Authorization": f"OAuth {self.jeton}", "offset": "0",
                                           "file_size": str(taille)}))
        fin = {"access_token": self.jeton, "upload_phase": "finish", "video_id": video_id,
               "description": p["description"]}
        if programme_a:
            fin.update(video_state="SCHEDULED", scheduled_publish_time=str(programme_a))
        else:
            fin.update(video_state="PUBLISHED")
        _verifier(self.s.post(url, data=fin, timeout=300))
        return {"id": video_id, "url": f"https://www.facebook.com/reel/{video_id}"}

    def story(self, p: dict, video: str) -> dict:
        """Story vidéo de la Page (API Stories), publiée tout de suite : Meta ne sait pas la programmer.
        Une story ne prend pas de texte et dure 60 s au plus (le robot coupe la vidéo avant)."""
        url = f"{GRAPH}/{self.page}/video_stories"
        d = _verifier(self.s.post(url, data={"access_token": self.jeton, "upload_phase": "start"}, timeout=120))
        video_id = d["video_id"]
        taille = os.path.getsize(video)
        with open(video, "rb") as f:
            _verifier(self.s.post(d.get("upload_url") or f"{RUPLOAD}/video-upload/{VERSION}/{video_id}", data=f,
                                  timeout=1800, headers={"Authorization": f"OAuth {self.jeton}", "offset": "0",
                                                         "file_size": str(taille)}))
        fin = _verifier(self.s.post(url, timeout=300, data={
            "access_token": self.jeton, "upload_phase": "finish", "video_id": video_id,
            "is_ai_generated": "true" if p.get("contenu_synthetique", True) else "false"}))
        post = fin.get("post_id", video_id)
        return {"id": str(post), "url": f"https://www.facebook.com/stories/{self.page}/{post}"}


class Instagram:
    def __init__(self, compte: str, session=None, attente=10, essais=60):
        self.ig, self.jeton = _ids(compte)
        self.s = session or requests.Session()
        self.attente, self.essais = attente, essais

    def publications(self, limite: int = 100) -> list[dict]:
        """Publications déjà en ligne (date, type, début de légende, lien), les plus récentes d'abord."""
        d = _verifier(self.s.get(f"{GRAPH}/{self.ig}/media", timeout=60, params={
            "fields": "timestamp,media_type,media_product_type,caption,permalink",
            "limit": str(limite), "access_token": self.jeton}))
        return d.get("data", [])

    def reel(self, p: dict, video: str) -> dict:
        base = {"access_token": self.jeton, "media_type": "REELS",
                "caption": p["legende"], "share_to_feed": "true"}
        if p.get("video_url"):
            # Instagram va chercher lui-même la vidéo à une adresse publique (dépôt public) :
            # contourne l'envoi « resumable » qui échoue (ProcessingFailedError, 18/12/2026).
            d = _verifier(self.s.post(f"{GRAPH}/{self.ig}/media", timeout=120,
                                      data={**base, "video_url": p["video_url"]}))
            conteneur = d["id"]
        else:
            d = _verifier(self.s.post(f"{GRAPH}/{self.ig}/media", timeout=120,
                                      data={**base, "upload_type": "resumable"}))
            conteneur = d["id"]
            taille = os.path.getsize(video)
            with open(video, "rb") as f:
                _verifier(self.s.post(d.get("uri") or f"{RUPLOAD}/ig-api-upload/{VERSION}/{conteneur}", data=f,
                                      timeout=1800, headers={"Authorization": f"OAuth {self.jeton}",
                                                             "offset": "0", "file_size": str(taille)}))
        for _ in range(self.essais):
            etat = _verifier(self.s.get(f"{GRAPH}/{conteneur}", timeout=60,
                                        params={"fields": "status_code,status", "access_token": self.jeton}))
            if etat.get("status_code") == "FINISHED":
                break
            if etat.get("status_code") in ("ERROR", "EXPIRED"):
                raise RuntimeError(f"Instagram : traitement refusé ({etat})")
            time.sleep(self.attente)
        else:
            raise RuntimeError("Instagram : traitement trop long, nouvel essai au prochain passage")
        d = _verifier(self.s.post(f"{GRAPH}/{self.ig}/media_publish", timeout=120,
                                  data={"access_token": self.jeton, "creation_id": conteneur}))
        lien = _verifier(self.s.get(f"{GRAPH}/{d['id']}", timeout=60,
                                    params={"fields": "permalink", "access_token": self.jeton}))
        return {"id": d["id"], "url": lien.get("permalink", "")}
