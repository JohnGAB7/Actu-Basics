"""TikTok Content Posting API (publication directe d'une vidéo).

Jetons : TIKTOK_CLIENT_KEY, TIKTOK_CLIENT_SECRET et TIKTOK_<COMPTE>_REFRESH_TOKEN (valable un an).
Tant que l'application n'a pas passé l'audit de TikTok, tout ce qu'elle publie reste privé :
le robot ne publie donc rien tant que TIKTOK_AUDITE ne vaut pas « oui ». TikTok ne sait pas
programmer par l'API : le robot publie à l'heure. Les listes de lecture se règlent dans l'appli.
"""
from __future__ import annotations

import os
import time

import requests

API = "https://open.tiktokapis.com/v2"
MORCEAU = 10 * 1024 * 1024


def morceaux(taille: int, morceau: int = MORCEAU) -> list[tuple[int, int]]:
    """Découpage exigé par TikTok : morceaux de 5 à 64 Mo, le dernier absorbe le reste."""
    if taille <= morceau:
        return [(0, taille - 1)]
    n = taille // morceau
    return [(i * morceau, (taille - 1) if i == n - 1 else (i + 1) * morceau - 1) for i in range(n)]


class TikTok:
    def __init__(self, compte: str, session=None, attente=10, essais=90):
        self.compte = compte
        self.s = session or requests.Session()
        self.attente, self.essais = attente, essais
        self._jeton = None

    def jeton(self) -> str:
        if not self._jeton:
            r = self.s.post(f"{API}/oauth/token/", timeout=60, data={
                "client_key": os.environ["TIKTOK_CLIENT_KEY"],
                "client_secret": os.environ["TIKTOK_CLIENT_SECRET"],
                "grant_type": "refresh_token",
                "refresh_token": os.environ[f"{self.compte.upper()}_REFRESH_TOKEN"]})
            r.raise_for_status()
            self._jeton = r.json()["access_token"]
        return self._jeton

    def _post(self, chemin, corps):
        r = self.s.post(f"{API}{chemin}", json=corps, timeout=120,
                        headers={"Authorization": f"Bearer {self.jeton()}",
                                 "Content-Type": "application/json; charset=UTF-8"})
        d = r.json()
        if r.status_code >= 400 or d.get("error", {}).get("code", "ok") != "ok":
            raise RuntimeError(f"TikTok : {d.get('error', d)}")
        return d.get("data", {})

    def publier(self, p: dict, video: str) -> dict:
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
        with open(video, "rb") as f:
            for debut, fin in parts:
                f.seek(debut)
                r = self.s.put(d["upload_url"], data=f.read(fin - debut + 1), timeout=1800, headers={
                    "Content-Type": "video/mp4", "Content-Range": f"bytes {debut}-{fin}/{taille}"})
                r.raise_for_status()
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
