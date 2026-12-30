"""YouTube Data API v3 : envoi en privé avec date de sortie, miniature, sous-titres, playlist.

Jetons : un client OAuth (YOUTUBE_CLIENT_ID, YOUTUBE_CLIENT_SECRET) et un jeton de
rafraîchissement par chaîne (par exemple YOUTUBE_FR_REFRESH_TOKEN), obtenus par JG avec
OAuth Playground (voir docs/technique/publication-automatique.md).
Tant que le projet Google n'a pas passé l'audit de conformité de YouTube, toute vidéo envoyée
par l'API reste verrouillée en privé : le robot n'envoie donc rien tant que YOUTUBE_AUDITE
ne vaut pas « oui ».
"""
from __future__ import annotations

import json
import time
import os

import requests

JETON = "https://oauth2.googleapis.com/token"
API = "https://www.googleapis.com/youtube/v3"
ENVOI = "https://www.googleapis.com/upload/youtube/v3"


class YouTube:
    def __init__(self, compte: str, session=None):
        self.compte = compte
        self.s = session or requests.Session()
        self._jeton = None

    def jeton(self) -> str:
        if not self._jeton:
            prefixe = self.compte.upper()  # youtube_fr -> YOUTUBE_FR
            r = self.s.post(JETON, data={
                "client_id": os.environ["YOUTUBE_CLIENT_ID"],
                "client_secret": os.environ["YOUTUBE_CLIENT_SECRET"],
                "refresh_token": os.environ[f"{prefixe}_REFRESH_TOKEN"],
                "grant_type": "refresh_token"}, timeout=60)
            if r.status_code >= 400:  # message de Google (error, error_description) : jamais de jeton dedans
                try:
                    detail = r.json()
                except ValueError:
                    detail = r.status_code
                raise RuntimeError(f"jeton refusé par Google : {detail}")
            self._jeton = r.json()["access_token"]
        return self._jeton

    def _h(self, **autres):
        return {"Authorization": f"Bearer {self.jeton()}", **autres}

    def envoyer(self, p: dict, video: str, publier_a: str | None) -> dict:
        """Envoie la vidéo. publier_a : date RFC 3339 en UTC (vidéo privée jusque-là) ; None = publique tout de suite."""
        statut = {
            "privacyStatus": "private" if publier_a else "public",
            "selfDeclaredMadeForKids": False,
            "containsSyntheticMedia": bool(p.get("contenu_synthetique", True)),
            "embeddable": True,
            "license": "youtube",
        }
        if publier_a:
            statut["publishAt"] = publier_a
        langue = p.get("langue", "fr")
        corps = {
            "snippet": {
                "title": p["titre"], "description": p["description"],
                "tags": p.get("tags", []), "categoryId": str(p.get("categorie", 27)),
                "defaultLanguage": langue, "defaultAudioLanguage": langue,
            },
            "status": statut,
        }
        taille = os.path.getsize(video)
        r = self.s.post(f"{ENVOI}/videos", params={"uploadType": "resumable", "part": "snippet,status"},
                        headers=self._h(**{"Content-Type": "application/json; charset=UTF-8",
                                           "X-Upload-Content-Length": str(taille),
                                           "X-Upload-Content-Type": "video/mp4"}),
                        data=json.dumps(corps), timeout=120)
        r.raise_for_status()
        with open(video, "rb") as f:
            r = self.s.put(r.headers["Location"], data=f,
                           headers=self._h(**{"Content-Type": "video/mp4", "Content-Length": str(taille)}),
                           timeout=7200)
        r.raise_for_status()
        return r.json()

    def reprogrammer(self, video_id: str, publier_a: str | None) -> dict:
        """Change la date de sortie d'une vidéo privée programmée. publier_a : RFC 3339 UTC ;
        None = la remettre en attente (privée, sans date). Le reste du statut est conservé."""
        r = self.s.get(f"{API}/videos", params={"part": "status", "id": video_id}, headers=self._h(), timeout=60)
        r.raise_for_status()
        items = r.json().get("items", [])
        if not items:
            raise RuntimeError(f"vidéo {video_id} introuvable")
        statut = {k: v for k, v in items[0]["status"].items()
                  if k in ("embeddable", "license", "publicStatsViewable", "selfDeclaredMadeForKids", "containsSyntheticMedia")}
        statut["privacyStatus"] = "private"
        if publier_a:
            statut["publishAt"] = publier_a
        r = self.s.put(f"{API}/videos", params={"part": "status"}, headers=self._h(**{"Content-Type": "application/json"}),
                       data=json.dumps({"id": video_id, "status": statut}), timeout=60)
        r.raise_for_status()
        return r.json()

    def remplacer_dans_description(self, video_id: str, de: str, par: str, privee_seulement: bool = True) -> str:
        """Remplace un texte (un lien) dans la description d'une vidéo, sans rien changer d'autre.
        Refuse une vidéo publique si privee_seulement. Relit ensuite la vidéo et vérifie que seuls
        la description a changé (titre, étiquettes, statut et date de sortie identiques)."""
        def lire():
            r = self.s.get(f"{API}/videos", params={"part": "snippet,status", "id": video_id}, headers=self._h(), timeout=60)
            r.raise_for_status()
            items = r.json().get("items", [])
            if not items:
                raise RuntimeError(f"vidéo {video_id} introuvable")
            return items[0]
        avant = lire()
        sn, st = avant["snippet"], avant["status"]
        if privee_seulement and st.get("privacyStatus") != "private":
            return f"NON MODIFIÉE : vidéo {st.get('privacyStatus')} (seules les vidéos privées sont corrigées)"
        n = sn.get("description", "").count(de)
        if not n:
            return "rien à changer (texte absent)"
        nouveau = {k: sn[k] for k in ("title", "categoryId", "tags", "defaultLanguage", "defaultAudioLanguage") if k in sn}
        nouveau["description"] = sn["description"].replace(de, par)
        r = self.s.put(f"{API}/videos", params={"part": "snippet"}, headers=self._h(**{"Content-Type": "application/json"}),
                       data=json.dumps({"id": video_id, "snippet": nouveau}), timeout=60)
        r.raise_for_status()
        # La relecture juste après l'écriture peut encore rendre l'ancienne description (30/12/2026) :
        # on relit jusqu'à trois fois, à cinq secondes d'intervalle, avant de conclure à un écart.
        for essai_lecture in range(3):
            if essai_lecture:
                time.sleep(5)
            apres = lire()
            a, b = apres["snippet"], apres["status"]
            ecarts = [k for k in ("title", "tags", "categoryId", "defaultLanguage", "defaultAudioLanguage") if sn.get(k) != a.get(k)]
            ecarts += [k for k in ("privacyStatus", "publishAt") if st.get(k) != b.get(k)]
            if a.get("description") != nouveau["description"]:
                ecarts.append("description")
            if not ecarts:
                break
        if ecarts:
            return f"ERREUR : écart après modification ({', '.join(ecarts)})"
        return f"lien remplacé ({n} fois) ; titre, étiquettes, statut et date de sortie inchangés ({b.get('publishAt') or 'sans date'})"

    def chaine(self) -> str:
        """Nom et adresse de la chaîne liée au jeton (contrôle, ne modifie rien)."""
        r = self.s.get(f"{API}/channels", params={"part": "snippet", "mine": "true"}, headers=self._h(), timeout=60)
        r.raise_for_status()
        items = r.json().get("items", [])
        if not items:
            return "aucune chaîne liée à ce jeton"
        return ", ".join(f"{i['snippet']['title']} ({i['snippet'].get('customUrl', i['id'])})" for i in items)

    def playlists(self) -> list[str]:
        """Titres des playlists de la chaîne (contrôle, ne modifie rien)."""
        titres, jeton_page = [], None
        while True:
            params = {"part": "snippet", "mine": "true", "maxResults": 50}
            if jeton_page:
                params["pageToken"] = jeton_page
            r = self.s.get(f"{API}/playlists", params=params, headers=self._h(), timeout=60)
            r.raise_for_status()
            d = r.json()
            titres += [it["snippet"]["title"] for it in d.get("items", [])]
            jeton_page = d.get("nextPageToken")
            if not jeton_page:
                return titres

    def videos(self) -> list[dict]:
        """Toutes les vidéos de la chaîne : id, titre, visibilité, date (contrôle, ne modifie rien)."""
        r = self.s.get(f"{API}/channels", params={"part": "contentDetails", "mine": "true"}, headers=self._h(), timeout=60)
        r.raise_for_status()
        items = r.json().get("items", [])
        if not items:
            return []
        envois = items[0]["contentDetails"]["relatedPlaylists"]["uploads"]
        ids, jeton_page = [], None
        while True:
            params = {"part": "contentDetails", "playlistId": envois, "maxResults": 50}
            if jeton_page:
                params["pageToken"] = jeton_page
            r = self.s.get(f"{API}/playlistItems", params=params, headers=self._h(), timeout=60)
            r.raise_for_status()
            d = r.json()
            ids += [it["contentDetails"]["videoId"] for it in d.get("items", [])]
            jeton_page = d.get("nextPageToken")
            if not jeton_page:
                break
        res = []
        for i in range(0, len(ids), 50):
            r = self.s.get(f"{API}/videos", params={"part": "snippet,status,contentDetails", "id": ",".join(ids[i:i + 50])},
                           headers=self._h(), timeout=60)
            r.raise_for_status()
            for v in r.json().get("items", []):
                res.append({"id": v["id"], "titre": v["snippet"]["title"], "date": v["snippet"]["publishedAt"][:10],
                            "visibilite": v["status"]["privacyStatus"], "publier_a": v["status"].get("publishAt", ""),
                            "duree": v["contentDetails"].get("duration", "")})
        return res

    def titre_de(self, video_id: str) -> str | None:
        """Titre de la vidéo si elle existe sur cette chaîne, sinon None."""
        r = self.s.get(f"{API}/videos", params={"part": "snippet", "id": video_id}, headers=self._h(), timeout=60)
        r.raise_for_status()
        items = r.json().get("items", [])
        return items[0]["snippet"]["title"] if items else None

    def playlist_ids(self) -> dict[str, str]:
        """Titre -> identifiant des playlists de la chaîne."""
        res, jeton_page = {}, None
        while True:
            params = {"part": "snippet", "mine": "true", "maxResults": 50}
            if jeton_page:
                params["pageToken"] = jeton_page
            r = self.s.get(f"{API}/playlists", params=params, headers=self._h(), timeout=60)
            r.raise_for_status()
            d = r.json()
            res.update({it["snippet"]["title"]: it["id"] for it in d.get("items", [])})
            jeton_page = d.get("nextPageToken")
            if not jeton_page:
                return res

    def playlist_infos(self) -> dict[str, dict]:
        """Titre -> {id, videos (nombre), confidentialite, description, langue} des playlists de la chaîne."""
        res, jeton_page = {}, None
        while True:
            params = {"part": "snippet,status,contentDetails", "mine": "true", "maxResults": 50}
            if jeton_page:
                params["pageToken"] = jeton_page
            r = self.s.get(f"{API}/playlists", params=params, headers=self._h(), timeout=60)
            r.raise_for_status()
            d = r.json()
            for it in d.get("items", []):
                res[it["snippet"]["title"]] = {
                    "id": it["id"], "videos": it.get("contentDetails", {}).get("itemCount", 0),
                    "confidentialite": it.get("status", {}).get("privacyStatus", "public"),
                    "description": it["snippet"].get("description", ""),
                    "langue": it["snippet"].get("defaultLanguage")}
            jeton_page = d.get("nextPageToken")
            if not jeton_page:
                return res

    def renommer_playlist(self, playlist_id: str, titre: str, description: str = "", langue: str | None = None) -> None:
        """Change le titre d'une playlist (description et langue gardées)."""
        sn = {"title": titre, "description": description}
        if langue:
            sn["defaultLanguage"] = langue
        r = self.s.put(f"{API}/playlists", params={"part": "snippet"}, headers=self._h(), timeout=60,
                       json={"id": playlist_id, "snippet": sn})
        r.raise_for_status()

    def creer_playlist(self, titre: str, confidentialite: str = "public", description: str = "",
                       langue: str | None = None) -> str:
        """Crée une playlist et renvoie son identifiant."""
        sn = {"title": titre, "description": description}
        if langue:
            sn["defaultLanguage"] = langue
        r = self.s.post(f"{API}/playlists", params={"part": "snippet,status"}, headers=self._h(), timeout=60,
                        json={"snippet": sn, "status": {"privacyStatus": confidentialite}})
        r.raise_for_status()
        return r.json()["id"]

    def supprimer_playlist(self, playlist_id: str) -> None:
        """Supprime définitivement la playlist (les vidéos qu'elle contenait ne sont pas touchées)."""
        r = self.s.delete(f"{API}/playlists", params={"id": playlist_id}, headers=self._h(), timeout=60)
        r.raise_for_status()

    def supprimer(self, video_id: str) -> None:
        """Supprime définitivement la vidéo (irréversible)."""
        r = self.s.delete(f"{API}/videos", params={"id": video_id}, headers=self._h(), timeout=60)
        r.raise_for_status()

    def miniature(self, video_id: str, image: str) -> None:
        type_mime = "image/png" if image.lower().endswith(".png") else "image/jpeg"
        with open(image, "rb") as f:
            r = self.s.post(f"{ENVOI}/thumbnails/set", params={"videoId": video_id, "uploadType": "media"},
                            headers=self._h(**{"Content-Type": type_mime}), data=f.read(), timeout=300)
        r.raise_for_status()

    def sous_titres(self, video_id: str, srt: str, langue: str, nom: str = "") -> None:
        meta = json.dumps({"snippet": {"videoId": video_id, "language": langue, "name": nom, "isDraft": False}})
        with open(srt, "rb") as f:
            contenu = f.read()
        frontiere = "actu-basics-frontiere"
        corps = (f"--{frontiere}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n"
                 f"--{frontiere}\r\nContent-Type: application/octet-stream\r\n\r\n").encode() + contenu + \
                f"\r\n--{frontiere}--\r\n".encode()
        r = self.s.post(f"{ENVOI}/captions", params={"uploadType": "multipart", "part": "snippet"},
                        headers=self._h(**{"Content-Type": f"multipart/related; boundary={frontiere}"}),
                        data=corps, timeout=300)
        r.raise_for_status()

    def playlist_id(self, nom_ou_id: str) -> str:
        if nom_ou_id.startswith("PL") and " " not in nom_ou_id:
            return nom_ou_id
        jeton_page = None
        while True:
            params = {"part": "snippet", "mine": "true", "maxResults": 50}
            if jeton_page:
                params["pageToken"] = jeton_page
            r = self.s.get(f"{API}/playlists", params=params, headers=self._h(), timeout=60)
            r.raise_for_status()
            d = r.json()
            for it in d.get("items", []):
                if it["snippet"]["title"].strip().lower() == nom_ou_id.strip().lower():
                    return it["id"]
            jeton_page = d.get("nextPageToken")
            if not jeton_page:
                raise LookupError(f"playlist « {nom_ou_id} » introuvable sur la chaîne {self.compte} "
                                  "(le robot n'en crée pas : la créer dans YouTube Studio)")

    def ajouter_playlist(self, video_id: str, playlist: str) -> None:
        r = self.s.post(f"{API}/playlistItems", params={"part": "snippet"}, headers=self._h(), timeout=60,
                        json={"snippet": {"playlistId": self.playlist_id(playlist),
                                          "resourceId": {"kind": "youtube#video", "videoId": video_id}}})
        r.raise_for_status()


def audite() -> bool:
    return os.environ.get("YOUTUBE_AUDITE", "").strip().lower() in ("oui", "yes", "true", "1")
