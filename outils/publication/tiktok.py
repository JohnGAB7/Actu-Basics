"""TikTok Content Posting API.

Clés : TIKTOK_CLIENT_KEY, TIKTOK_CLIENT_SECRET (secrets de l'environnement « publication »).
Jeton de chaque compte (refresh token, valable un an, renouvelé à chaque usage) : gardé CHIFFRÉ
(clé tirée de TIKTOK_CLIENT_SECRET) dans la version brouillon « robot-tiktok » du dépôt, écrit par
le flux « TikTok : relier un compte » (`tiktok_autoriser.py`) ; à défaut TIKTOK_<COMPTE>_REFRESH_TOKEN.
Tant que l'application n'a pas passé l'examen de TikTok (TIKTOK_AUDITE ≠ « oui »), le robot dépose
la vidéo en BROUILLON dans la boîte de réception TikTok du compte (JG la publie d'un geste, en
public, depuis l'appli : demande de JG du 18/12/2026). Après l'examen : publication directe.
TikTok ne sait pas programmer par l'API : le robot agit à l'heure.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import time

import requests

API = "https://open.tiktokapis.com/v2"
COFFRE = "robot-tiktok"
REDIRECTION = "https://johngab7.github.io/Actu-Basics/tiktok/"
SCOPES = "user.info.basic,user.info.stats,video.list,video.publish,video.upload"  # inventaire et abonnés (JG 19/12)


def _fernet():
    from cryptography.fernet import Fernet
    graine = ("actu-basics-tiktok:" + os.environ["TIKTOK_CLIENT_SECRET"]).encode()
    return Fernet(base64.urlsafe_b64encode(hashlib.sha256(graine).digest()))


class Coffre:
    """Jetons TikTok chiffrés, dans l'actif « jetons.enc » de la version brouillon « robot-tiktok »."""
    def __init__(self, gh):
        self.gh = gh

    def _version(self, creer=False):
        # Toutes les pages : avec plus de 100 versions (lots), le coffre n'est plus sur la première
        # page et le robot croyait les comptes « pas encore reliés » (25/12/2026).
        page = 1
        while True:
            lot = self.gh._get("/releases", per_page=100, page=page)
            for r in lot:
                if r.get("draft") and r.get("name") == COFFRE:
                    return r
            if len(lot) < 100 or page >= 50:
                break
            page += 1
        if not creer:
            return None
        r = self.gh.s.post(f"https://api.github.com/repos/{self.gh.depot}/releases", timeout=60, json={
            "tag_name": COFFRE, "name": COFFRE, "draft": True, "prerelease": True,
            "body": "Jetons TikTok du robot, chiffrés. Ne pas supprimer (sinon relier à nouveau les comptes)."})
        r.raise_for_status()
        return r.json()

    def lire(self) -> dict:
        v = self._version()
        a = v and self.gh.actif(v, "jetons.enc")
        return json.loads(_fernet().decrypt(self.gh.lire_actif(a))) if a else {}

    def ecrire(self, jetons: dict) -> None:
        self.gh.deposer(self._version(creer=True), "jetons.enc",
                        _fernet().encrypt(json.dumps(jetons).encode()))


def coffre_par_defaut():
    if not (os.environ.get("GITHUB_TOKEN") and os.environ.get("GITHUB_REPOSITORY")):
        return None
    from .github import depuis_environnement
    return Coffre(depuis_environnement())
MORCEAU = 10 * 1024 * 1024


def morceaux(taille: int, morceau: int = MORCEAU) -> list[tuple[int, int]]:
    """Découpage exigé par TikTok : morceaux de 5 à 64 Mo, le dernier absorbe le reste."""
    if taille <= morceau:
        return [(0, taille - 1)]
    n = taille // morceau
    return [(i * morceau, (taille - 1) if i == n - 1 else (i + 1) * morceau - 1) for i in range(n)]


class TikTok:
    def __init__(self, compte: str, session=None, attente=10, essais=90, coffre=None):
        self.compte = compte
        self.coffre = coffre if coffre is not None else coffre_par_defaut()
        self.s = session or requests.Session()
        self.attente, self.essais = attente, essais
        self._jeton = None

    def jeton(self) -> str:
        if not self._jeton:
            jetons = self.coffre.lire() if self.coffre else {}
            ancien = jetons.get(self.compte) or os.environ.get(f"{self.compte.upper()}_REFRESH_TOKEN")
            if not ancien:
                raise RuntimeError(f"TikTok : compte {self.compte} pas encore relié (flux « TikTok : relier le compte … »)")
            r = self.s.post(f"{API}/oauth/token/", timeout=60, data={
                "client_key": os.environ["TIKTOK_CLIENT_KEY"].strip(),
                "client_secret": os.environ["TIKTOK_CLIENT_SECRET"].strip(),
                "grant_type": "refresh_token", "refresh_token": ancien})
            r.raise_for_status()
            d = r.json()
            if "access_token" not in d:
                raise RuntimeError(f"TikTok : jeton refusé ({d.get('error_description') or d.get('error')})")
            self._jeton = d["access_token"]
            if self.coffre and d.get("refresh_token") and d["refresh_token"] != ancien:
                jetons[self.compte] = d["refresh_token"]
                self.coffre.ecrire(jetons)
        return self._jeton

    def _post(self, chemin, corps):
        r = self.s.post(f"{API}{chemin}", json=corps, timeout=120,
                        headers={"Authorization": f"Bearer {self.jeton()}",
                                 "Content-Type": "application/json; charset=UTF-8"})
        d = r.json()
        if r.status_code >= 400 or d.get("error", {}).get("code", "ok") != "ok":
            raise RuntimeError(f"TikTok : {d.get('error', d)}")
        return d.get("data", {})

    def _envoyer(self, d: dict, video: str, taille: int, parts) -> None:
        with open(video, "rb") as f:
            for debut, fin in parts:
                f.seek(debut)
                r = self.s.put(d["upload_url"], data=f.read(fin - debut + 1), timeout=1800, headers={
                    "Content-Type": "video/mp4", "Content-Range": f"bytes {debut}-{fin}/{taille}"})
                r.raise_for_status()

    def videos(self, maximum: int = 200) -> list[dict]:
        """Vidéos publiques déjà en ligne sur le compte (scope video.list), les plus récentes d'abord."""
        out, curseur = [], None
        while len(out) < maximum:
            corps = {"max_count": 20} | ({"cursor": curseur} if curseur else {})
            r = self.s.post(f"{API}/video/list/?fields=id,title,video_description,create_time,share_url",
                            json=corps, timeout=60, headers={"Authorization": f"Bearer {self.jeton()}",
                                                             "Content-Type": "application/json; charset=UTF-8"})
            d = r.json()
            if r.status_code >= 400 or d.get("error", {}).get("code", "ok") != "ok":
                raise RuntimeError(f"TikTok : {d.get('error', d)}")
            data = d.get("data", {})
            out += data.get("videos", [])
            if not data.get("has_more"):
                break
            curseur = data.get("cursor")
        return out

    def brouillon(self, video: str) -> dict:
        """Dépose la vidéo dans la boîte de réception TikTok du compte (scope video.upload) :
        le titulaire ajoute la légende proposée et publie lui-même, en public."""
        taille = os.path.getsize(video)
        parts = morceaux(taille)
        d = self._post("/post/publish/inbox/video/init/", {"source_info": {
            "source": "FILE_UPLOAD", "video_size": taille,
            "chunk_size": parts[0][1] + 1 if len(parts) == 1 else MORCEAU, "total_chunk_count": len(parts)}})
        self._envoyer(d, video, taille, parts)
        for _ in range(self.essais):
            etat = self._post("/post/publish/status/fetch/", {"publish_id": d["publish_id"]})
            if etat.get("status") in ("SEND_TO_USER_INBOX", "PUBLISH_COMPLETE"):
                return {"id": d["publish_id"], "confidentialite": "brouillon", "url": ""}
            if etat.get("status") == "FAILED":
                raise RuntimeError(f"TikTok : échec ({etat.get('fail_reason')})")
            time.sleep(self.attente)
        raise RuntimeError("TikTok : brouillon toujours en traitement, à vérifier dans l'appli")

    def publier(self, p: dict, video: str) -> dict:
        # Avant l'examen : brouillon (sans légende, limite de l'API) ou, si le lot demande
        # « mode: prive », publication directe visible seulement par le titulaire, avec la légende ;
        # JG la passe en public dans l'appli (essai du 19/12/2026).
        if not audite() and p.get("mode") != "prive":
            return self.brouillon(video)
        options = self._post("/post/publish/creator_info/query/", {}).get("privacy_level_options", [])
        niveau = "PUBLIC_TO_EVERYONE" if "PUBLIC_TO_EVERYONE" in options else "SELF_ONLY"
        taille = os.path.getsize(video)
        parts = morceaux(taille)
        d = self._post("/post/publish/video/init/", {
            "post_info": {"title": p["legende"], "privacy_level": niveau,
                          "disable_comment": False, "disable_duet": False, "disable_stitch": False,
                          "is_aigc": bool(p.get("contenu_synthetique", True))},
            "source_info": {"source": "FILE_UPLOAD", "video_size": taille,
                            "chunk_size": parts[0][1] + 1 if len(parts) == 1 else MORCEAU,
                            "total_chunk_count": len(parts)}})
        self._envoyer(d, video, taille, parts)
        for _ in range(self.essais):
            etat = self._post("/post/publish/status/fetch/", {"publish_id": d["publish_id"]})
            if etat.get("status") == "PUBLISH_COMPLETE":
                ids = etat.get("publicaly_available_post_id") or etat.get("publicly_available_post_id") or []
                return {"id": d["publish_id"], "confidentialite": niveau,
                        "url": f"https://www.tiktok.com/video/{ids[0]}" if ids else ""}
            if etat.get("status") == "FAILED":
                raise RuntimeError(f"TikTok : échec ({etat.get('fail_reason')})")
            time.sleep(self.attente)
        raise RuntimeError("TikTok : publication toujours en traitement, à vérifier dans l'appli")


def audite() -> bool:
    return os.environ.get("TIKTOK_AUDITE", "").strip().lower() in ("oui", "yes", "true", "1")
