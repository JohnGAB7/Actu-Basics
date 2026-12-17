"""Forme des requêtes envoyées aux réseaux (sans réseau : session simulée)."""
import json


class Rep:
    def __init__(self, donnees=None, entetes=None, code=200):
        self._d, self.headers, self.status_code = donnees or {}, entetes or {}, code

    def json(self):
        return self._d

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError(self.status_code)


class Session:
    def __init__(self, reponses):
        self.reponses, self.appels = list(reponses), []

    def _r(self, methode, url, **kw):
        if hasattr(kw.get("data"), "read"):
            kw["data"] = kw["data"].read()
        self.appels.append((methode, url, kw))
        return self.reponses.pop(0)

    def post(self, url, **kw): return self._r("POST", url, **kw)
    def put(self, url, **kw): return self._r("PUT", url, **kw)
    def get(self, url, **kw): return self._r("GET", url, **kw)


def test_youtube_programme_en_prive(tmp_path, monkeypatch):
    from outils.publication.youtube import YouTube
    for k in ("YOUTUBE_CLIENT_ID", "YOUTUBE_CLIENT_SECRET", "YOUTUBE_FR_REFRESH_TOKEN"):
        monkeypatch.setenv(k, "x")
    v = tmp_path / "v.mp4"; v.write_bytes(b"123")
    s = Session([Rep({"access_token": "t"}), Rep(entetes={"Location": "https://envoi"}), Rep({"id": "VID"})])
    res = YouTube("youtube_fr", s).envoyer({"titre": "T", "description": "D", "langue": "en"}, str(v),
                                           "2027-01-02T09:00:00Z")
    assert res["id"] == "VID"
    corps = json.loads(s.appels[1][2]["data"])
    assert corps["status"] == {"privacyStatus": "private", "publishAt": "2027-01-02T09:00:00Z",
                               "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True,
                               "embeddable": True, "license": "youtube"}
    assert corps["snippet"]["defaultAudioLanguage"] == "en"
    assert s.appels[2][0] == "PUT" and s.appels[2][2]["data"] == b"123"


def test_facebook_reel_programme(tmp_path, monkeypatch):
    from outils.publication.meta import Facebook
    monkeypatch.setenv("META_FACEBOOK_ACTU_BASICS_ID", "PAGE")
    monkeypatch.setenv("META_FACEBOOK_ACTU_BASICS_TOKEN", "JETON")
    v = tmp_path / "v.mp4"; v.write_bytes(b"12345")
    s = Session([Rep({"video_id": "R1"}), Rep({"success": True}), Rep({"success": True})])
    Facebook("facebook_actu_basics", s).reel({"description": "D"}, str(v), 1798880400)
    assert s.appels[1][2]["headers"]["file_size"] == "5"
    fin = s.appels[2][2]["data"]
    assert fin["video_state"] == "SCHEDULED" and fin["scheduled_publish_time"] == "1798880400"


def test_tiktok_prive_si_public_interdit(tmp_path, monkeypatch):
    from outils.publication.tiktok import TikTok
    for k in ("TIKTOK_CLIENT_KEY", "TIKTOK_CLIENT_SECRET", "TIKTOK_REFRESH_TOKEN"):
        monkeypatch.setenv(k, "x")
    v = tmp_path / "v.mp4"; v.write_bytes(b"0" * 1000)
    ok = {"error": {"code": "ok"}}
    s = Session([Rep({"access_token": "t"}),
                 Rep({**ok, "data": {"privacy_level_options": ["SELF_ONLY"]}}),
                 Rep({**ok, "data": {"publish_id": "P", "upload_url": "https://up"}}),
                 Rep(),
                 Rep({**ok, "data": {"status": "PUBLISH_COMPLETE"}})])
    res = TikTok("tiktok", s, attente=0).publier({"legende": "L"}, str(v))
    assert res["confidentialite"] == "SELF_ONLY"
    init = s.appels[2][2]["json"]
    assert init["source_info"] == {"source": "FILE_UPLOAD", "video_size": 1000, "chunk_size": 1000,
                                   "total_chunk_count": 1}
    assert s.appels[3][2]["headers"]["Content-Range"] == "bytes 0-999/1000"
