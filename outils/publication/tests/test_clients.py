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
    monkeypatch.setenv("TIKTOK_AUDITE", "oui")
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


class CoffreMemoire:
    def __init__(self, jetons): self.jetons = dict(jetons); self.ecritures = 0
    def lire(self): return dict(self.jetons)
    def ecrire(self, j): self.jetons = dict(j); self.ecritures += 1


def test_tiktok_brouillon_avant_examen_et_jeton_renouvele(tmp_path, monkeypatch):
    from outils.publication.tiktok import TikTok
    for k in ("TIKTOK_CLIENT_KEY", "TIKTOK_CLIENT_SECRET"):
        monkeypatch.setenv(k, "x")
    monkeypatch.delenv("TIKTOK_AUDITE", raising=False)
    v = tmp_path / "v.mp4"; v.write_bytes(b"0" * 1000)
    ok = {"error": {"code": "ok"}}
    coffre = CoffreMemoire({"tiktok_fr": "ancien"})
    s = Session([Rep({"access_token": "t", "refresh_token": "nouveau"}),
                 Rep({**ok, "data": {"publish_id": "P", "upload_url": "https://up"}}),
                 Rep(),
                 Rep({**ok, "data": {"status": "SEND_TO_USER_INBOX"}})])
    res = TikTok("tiktok_fr", s, attente=0, coffre=coffre).publier({"legende": "L"}, str(v))
    assert res["confidentialite"] == "brouillon"
    assert s.appels[0][2]["data"]["refresh_token"] == "ancien"
    assert s.appels[1][1].endswith("/post/publish/inbox/video/init/")
    assert coffre.jetons == {"tiktok_fr": "nouveau"} and coffre.ecritures == 1


def test_coffre_tiktok_chiffre(monkeypatch):
    from outils.publication import tiktok as tk
    monkeypatch.setenv("TIKTOK_CLIENT_SECRET", "secret")
    f = tk._fernet()
    brut = f.encrypt(b'{"tiktok_fr": "jeton"}')
    assert b"jeton" not in brut and f.decrypt(brut) == b'{"tiktok_fr": "jeton"}'


def test_tiktok_echanger_code(monkeypatch):
    from outils.publication import tiktok_autoriser as ta
    for k in ("TIKTOK_CLIENT_KEY", "TIKTOK_CLIENT_SECRET"):
        monkeypatch.setenv(k, "x")
    coffre = CoffreMemoire({})
    s = Session([Rep({"access_token": "a", "refresh_token": "r", "scope": "video.upload"}),
                 Rep({"data": {"user": {"display_name": "Actu-Basics"}}})])
    texte = ta.echanger("tiktok_fr", "abc%2A", coffre, s)
    assert s.appels[0][2]["data"]["code"] == "abc*"
    assert coffre.jetons == {"tiktok_fr": "r"} and "Actu-Basics" in texte and "r" not in texte.split("«")[0][-3:]


def test_tiktok_prive_avec_legende_avant_examen(tmp_path, monkeypatch):
    from outils.publication.tiktok import TikTok
    for k in ("TIKTOK_CLIENT_KEY", "TIKTOK_CLIENT_SECRET"):
        monkeypatch.setenv(k, "x")
    monkeypatch.delenv("TIKTOK_AUDITE", raising=False)
    v = tmp_path / "v.mp4"; v.write_bytes(b"0" * 1000)
    ok = {"error": {"code": "ok"}}
    s = Session([Rep({"access_token": "t"}),
                 Rep({**ok, "data": {"privacy_level_options": ["SELF_ONLY"]}}),
                 Rep({**ok, "data": {"publish_id": "P", "upload_url": "https://up"}}),
                 Rep(),
                 Rep({**ok, "data": {"status": "PUBLISH_COMPLETE"}})])
    coffre = CoffreMemoire({"tiktok_fr": "r"})
    res = TikTok("tiktok_fr", s, attente=0, coffre=coffre).publier({"legende": "L", "mode": "prive"}, str(v))
    assert res["confidentialite"] == "SELF_ONLY"
    assert s.appels[2][2]["json"]["post_info"]["title"] == "L"


def test_instagram_reel_par_video_url(tmp_path, monkeypatch):
    from outils.publication.meta import Instagram
    monkeypatch.setenv("META_INSTAGRAM_FR_ID", "IG")
    monkeypatch.setenv("META_INSTAGRAM_FR_TOKEN", "JETON")
    v = tmp_path / "v.mp4"; v.write_bytes(b"1")
    s = Session([Rep({"id": "C1"}), Rep({"status_code": "FINISHED"}), Rep({"id": "M1"}),
                 Rep({"permalink": "https://instagram.com/reel/x"})])
    res = Instagram("instagram_fr", s, attente=0).reel({"legende": "L", "video_url": "https://raw.example/v.mp4"}, str(v))
    d = s.appels[0][2]["data"]
    assert d["video_url"] == "https://raw.example/v.mp4" and "upload_type" not in d
    assert len(s.appels) == 4 and "rupload" not in s.appels[1][1]
    assert res == {"id": "M1", "url": "https://instagram.com/reel/x"}


def test_tiktok_videos_pagine(monkeypatch):
    from outils.publication.tiktok import TikTok
    t = TikTok.__new__(TikTok)
    t.jeton = lambda: "J"
    s = Session([Rep({"data": {"videos": [{"id": "1"}], "has_more": True, "cursor": 5}, "error": {"code": "ok"}}),
                 Rep({"data": {"videos": [{"id": "2"}], "has_more": False}, "error": {"code": "ok"}})])
    t.s = s
    assert [v["id"] for v in t.videos()] == ["1", "2"]
    assert "/video/list/" in s.appels[0][1] and s.appels[1][2]["json"]["cursor"] == 5


def test_facebook_story(tmp_path, monkeypatch):
    from outils.publication.meta import Facebook
    monkeypatch.setenv("META_FACEBOOK_ACTU_BASICS_ID", "PAGE")
    monkeypatch.setenv("META_FACEBOOK_ACTU_BASICS_TOKEN", "JETON")
    v = tmp_path / "v.mp4"; v.write_bytes(b"1234567")
    s = Session([Rep({"video_id": "S1", "upload_url": "https://rupload.facebook.com/video-upload/v25.0/S1"}),
                 Rep({"success": True}), Rep({"success": True, "post_id": "P9"})])
    res = Facebook("facebook_actu_basics", s).story({"video": "v.mp4"}, str(v))
    assert s.appels[0][1].endswith("/PAGE/video_stories") and s.appels[0][2]["data"]["upload_phase"] == "start"
    assert s.appels[1][1] == "https://rupload.facebook.com/video-upload/v25.0/S1"
    assert s.appels[1][2]["headers"]["file_size"] == "7"
    fin = s.appels[2][2]["data"]
    assert fin["upload_phase"] == "finish" and fin["video_id"] == "S1" and fin["is_ai_generated"] == "true"
    assert res["id"] == "P9"


def test_couper_story(tmp_path):
    import subprocess
    from outils.publication.robot import couper_story
    v = tmp_path / "v.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=c=black:s=540x960:r=24:d=4",
                    "-f", "lavfi", "-i", "sine=d=4", "-shortest", "-pix_fmt", "yuv420p", str(v)], check=True)
    assert couper_story(str(v), 10) == str(v)
    court = couper_story(str(v), 2)
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", court],
                             capture_output=True, text=True).stdout)
    assert court.endswith("-story.mp4") and d <= 2.2


def test_facebook_statistiques(monkeypatch):
    from outils.publication.meta import Facebook
    monkeypatch.setenv("META_FACEBOOK_EXCEL_ID", "PAGE")
    monkeypatch.setenv("META_FACEBOOK_EXCEL_TOKEN", "JETON")
    s = Session([Rep({"name": "P", "followers_count": 12, "fan_count": 10}),
                 Rep({"data": [{"id": "V1", "title": "Long", "created_time": "2026-12-18T10:00:00+0000"}]}),
                 Rep({"data": [{"id": "R1", "description": "Short", "created_time": "2026-12-19T10:00:00+0000"}]}),
                 Rep(code=400),
                 Rep({"data": [{"values": [{"value": 57}]}]}),
                 Rep({"data": [{"values": [{"value": 9}]}]})])
    st = Facebook("facebook_excel", s).statistiques()
    assert st["page"]["followers_count"] == 12
    assert [(v["id"], v["sorte"], v["vues"]) for v in st["videos"]] == [("V1", "vidéo", 57), ("R1", "Reel", 9)]
