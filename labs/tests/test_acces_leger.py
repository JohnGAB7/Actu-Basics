"""Light access (DEC-136, JG, 27/12/2026): added to the full quality, never in its place."""
import json

import tools.construire as builder

ASSETS = builder.SITE / "assets"


def test_bouton_leger_a_cote_du_theme_dans_les_deux_langues():
    for langue, mot in (("fr", "Léger"), ("en", "Lite")):
        html = builder.bouton_theme(langue)
        assert "data-theme-toggle" in html and "data-leger-toggle" in html and mot in html


def test_la_qualite_complete_reste_la_version_par_defaut():
    js = (ASSETS / "acces.js").read_text(encoding="utf-8")
    # The light mode is only proposed on a slow connection: it never switches by itself.
    assert "saveData" in js and "appliquer(true)" in js
    assert js.count("appliquer(true)") == 1  # only behind the reader's click on the banner button
    for g in ("page.html", "seance.html"):
        gabarit = (builder.SITE / "gabarits" / g).read_text(encoding="utf-8")
        assert "ab-leger" in gabarit and "<noscript>" in gabarit and "acces.js" in gabarit


def test_editeur_de_code_seulement_si_la_seance_montre_du_code():
    assert builder.codemirror({"etapes": [{"type": "quiz"}]}, "../") == ("", "")
    css, js = builder.codemirror({"etapes": [{"type": "code", "code": "print(1)"}]}, "../")
    assert "codemirror.css" in css and "codemirror.js" in js


def test_service_worker_lit_le_reseau_d_abord(tmp_path, monkeypatch):
    monkeypatch.setattr(builder, "SORTIE", tmp_path)
    (tmp_path / "index.html").write_text("x", encoding="utf-8")
    sw = builder.service_worker()
    assert 'const CACHE = "ab-' in sw and "fetch(r).then(garder).catch" in sw
    assert "u.origin !== location.origin" in sw  # never caches YouTube or other sites
    json.dumps(sw)
