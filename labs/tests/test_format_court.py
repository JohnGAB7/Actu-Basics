"""« Format court » (DEC-098): the Shorts already online are plain links on the module page, in the page language."""
import yaml

import tools.construire as builder
import tools.validation_contenus as validation


def test_les_courts_declares_sont_valides_et_bilingues():
    total = 0
    for lab in ("statistique", "actuariat", "mathematiques", "excel"):
        p = yaml.safe_load((builder.RACINE / "contenus" / lab / "parcours.yaml").read_text(encoding="utf-8"))
        for d in p["domaines"]:
            for m in d["modules"]:
                courts = m.get("courts") or []
                assert validation._verifier_courts(courts or None, m["id"]) == []
                assert len({c["url"] for c in courts}) == len(courts), m["id"]  # jamais deux fois le même Short
                total += len(courts)
    assert total >= 60


def test_verificateur_refuse_un_lien_etranger():
    erreurs = validation._verifier_courts([{"plateforme": "tiktok", "langue": "fr", "url": "https://example.com/v/1", "titre": "x"}], "m")
    assert erreurs and "url" in erreurs[0]


def test_zone_format_court_dans_la_langue_de_la_page():
    m = {"id": "stat-02", "courts": [
        {"plateforme": "tiktok", "langue": "fr", "url": "https://www.tiktok.com/@actu.basics.fr/video/7720976334486293799", "titre": "Bonjour"},
        {"plateforme": "youtube", "langue": "en", "url": "https://www.youtube.com/shorts/CUnZq_SHLGY", "titre": "Hello"}]}
    fr, en = builder.format_court(m, "fr"), builder.format_court(m, "en")
    assert "Format court" in fr and "Bonjour" in fr and "Hello" not in fr and "<iframe" not in fr
    assert "Short format" in en and "YouTube Shorts" in en and "Bonjour" not in en
    assert builder.format_court({"id": "x"}, "fr") == ""
