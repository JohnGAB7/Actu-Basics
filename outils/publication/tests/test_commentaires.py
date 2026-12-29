"""Commentaires des réseaux (DEC-105) : lecture sans écriture, envoi seulement validé par JG."""
import datetime as dt

from outils.publication.tests.test_clients import Rep, Session

DEPUIS = dt.datetime(2026, 12, 20, tzinfo=dt.timezone.utc)


def _fil(cid, auteur, date, reponses=()):
    return {"snippet": {"topLevelComment": {"id": cid, "snippet": {
        "authorChannelId": {"value": auteur}, "authorDisplayName": auteur, "textOriginal": "Question ?",
        "publishedAt": date, "videoId": "V1", "likeCount": 0}}},
        "replies": {"comments": [{"snippet": {"authorChannelId": {"value": a}}} for a in reponses]}}


def _yt_env(monkeypatch):
    for k in ("YOUTUBE_CLIENT_ID", "YOUTUBE_CLIENT_SECRET", "YOUTUBE_FR_REFRESH_TOKEN"):
        monkeypatch.setenv(k, "x")


def test_youtube_garde_seulement_les_commentaires_sans_reponse(monkeypatch):
    from outils.publication.commentaires import youtube_a_repondre
    _yt_env(monkeypatch)
    fils = [_fil("A", "UCx", "2026-12-28T10:00:00Z"),                       # à répondre
            _fil("B", "UCy", "2026-12-27T10:00:00Z", reponses=["MOI"]),     # déjà répondu
            _fil("C", "MOI", "2026-12-26T10:00:00Z"),                       # notre propre commentaire
            _fil("D", "UCz", "2026-12-01T10:00:00Z")]                       # trop ancien
    s = Session([Rep({"access_token": "t"}), Rep({"items": [{"id": "MOI"}]}), Rep({"items": fils}),
                 Rep({"items": [{"id": "V1", "snippet": {"title": "Vidéo 1"}}]})])
    res = youtube_a_repondre("youtube_fr", DEPUIS, s)
    assert [c["id"] for c in res] == ["A"] and res[0]["publication"] == "Vidéo 1"
    assert all(m == "GET" for m, _, _ in s.appels[1:])


def test_youtube_ne_repond_pas_deux_fois(monkeypatch):
    from outils.publication.commentaires import youtube_repondre
    _yt_env(monkeypatch)
    s = Session([Rep({"access_token": "t"}), Rep({"items": [{"id": "MOI"}]}),
                 Rep({"items": [{"snippet": {"authorChannelId": {"value": "MOI"}}}]})])
    assert youtube_repondre("youtube_fr", "A", "Merci !", s) == "déjà répondu"
    assert len(s.appels) == 3


def test_facebook_ignore_la_page_et_ses_reponses(monkeypatch):
    from outils.publication.commentaires import facebook_a_repondre
    monkeypatch.setenv("META_FACEBOOK_EXCEL_ID", "P"); monkeypatch.setenv("META_FACEBOOK_EXCEL_TOKEN", "t")
    post = {"message": "Leçon 1\nsuite", "permalink_url": "u", "comments": {"data": [
        {"id": "1", "from": {"id": "U", "name": "Awa"}, "message": "Merci", "created_time": "2026-12-28T10:00:00+0000"},
        {"id": "2", "from": {"id": "U2", "name": "Ali"}, "message": "Top", "created_time": "2026-12-28T11:00:00+0000",
         "comments": {"data": [{"from": {"id": "P"}}]}},
        {"id": "3", "from": {"id": "P"}, "message": "Nous", "created_time": "2026-12-28T12:00:00+0000"}]}}
    s = Session([Rep({"data": [post]}), Rep({"data": [post]})])
    res = facebook_a_repondre("facebook_excel", DEPUIS, s)
    assert [c["id"] for c in res] == ["1"] and res[0]["publication"] == "Leçon 1"


def test_repondre_exige_la_validation_et_respecte_les_comptes_bloques(tmp_path):
    from outils.publication.commentaires import repondre
    f = tmp_path / "r.yaml"
    f.write_text("reponses:\n"
                 "  - {compte: youtube_fr, commentaire: A, texte: Merci}\n"
                 "  - {compte: facebook_actu_basics_en, commentaire: B, texte: Thanks, valide_par_jg: oui}\n"
                 "  - {compte: youtube_fr, commentaire: C, texte: Merci, valide_par_jg: oui}\n", encoding="utf-8")
    j = repondre(str(f), essai=True)
    assert "pas de validation" in j[0] and "aucun envoi" in j[1] and "essai" in j[2]
