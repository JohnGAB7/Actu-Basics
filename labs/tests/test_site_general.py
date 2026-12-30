"""Site général (docs/) généré par tools/site_general.py (JG, 30/12/2026)."""
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE / "labs" / "tools"))
import site_general as sg  # noqa: E402

DOCS = RACINE / "docs"


def test_docs_a_jour():
    assert sg.main(["--verifier"]) == 0, "Lancer : python3 labs/tools/site_general.py"


def test_adresses_publiees_gardees():
    for c in ["index.html", "parcours/index.html", "bibliotheque/index.html", "fiches/index.html", "a-propos/index.html",
              "lecons/A0-01/index.html", "conditions/index.html", "confidentialite/index.html", "en/index.html",
              "en/paths/index.html", "en/library/index.html", "en/about/index.html", "en/lessons/A0-01/index.html",
              "fiches-du-soir/index.html", "tiktok/index.html", "labs/index.html", "videos/index.html", "en/videos/index.html",
              "en/sheets/index.html"]:
        assert (DOCS / c).is_file(), c


def test_liens_internes():
    pages = sg.pages(sg.charger())
    for chemin, page in pages.items():
        dossier = (DOCS / chemin).parent
        for href in re.findall(r'href="([^"#?]+)', page):
            if href.startswith(("http", "mailto:")):
                continue
            cible = (dossier / href).resolve()
            rel = cible.relative_to(DOCS.resolve()).as_posix() if cible.is_relative_to(DOCS.resolve()) else None
            assert rel is not None, (chemin, href)
            if rel.startswith(("labs/", "compte")):
                continue  # construits par tools/construire.py au déploiement
            assert cible.is_file() or (cible / "index.html").is_file(), (chemin, href)


def test_liens_vers_les_parcours_existent():
    donnees = sg.charger()
    modules = {(m["lab"], m["id"]) for lab in sg.ORDRE for m in donnees["labs"][lab]["modules"] if m["page"]}
    for page in sg.pages(donnees).values():
        for lab, mod in re.findall(r'labs/([a-z]+)/(?:en/)?([a-z0-9-]+)/(?:"|[a-z0-9-]+/")', page):
            if mod in ("en", "fondations"):
                continue
            assert (lab, mod) in modules, (lab, mod)


def test_toutes_les_fiches_listees():
    page = (DOCS / "fiches/index.html").read_text(encoding="utf-8")
    for pdf in (DOCS / "fiches").glob("*.pdf"):
        assert pdf.name in page, pdf.name


def test_videos_et_dates():
    donnees = sg.charger()
    for langue in ("fr", "en"):
        vids = sg.toutes_videos(donnees, langue)
        assert len(vids) >= 30
        for v in vids:
            assert re.fullmatch(r"[A-Za-z0-9_-]{11}", v["id"])
            assert v["sortie"] == "" or re.match(r"\d{4}-\d\d-\d\dT\d\d:\d\d(:\d\d)?([+-]\d\d:\d\d|Z)$", v["sortie"]), v
    page = (DOCS / "videos/index.html").read_text(encoding="utf-8")
    assert page.count('class="vc"') == len(sg.toutes_videos(donnees, "fr"))


def test_mappage_des_fiches():
    assert sg.module_de_fiche("2026-12-manga-stat-07-moyenne-mediane") == ("statistique", "stat-07")
    assert sg.module_de_fiche("2026-12-manga-stat-12-outils-calcul-2") == ("mathematiques", "math-02")
    assert sg.module_de_fiche("2026-12-manga-act-a2b-s01-methode-des-moments") == ("actuariat", "a2b")
    assert sg.module_de_fiche("2026-12-manga-act-a1s06-duration") == ("actuariat", "a1")
    assert all(f["lab_module"] for f in sg.charger_fiches())


def test_entreprise_fictive_et_slogans():
    fr = (DOCS / "index.html").read_text(encoding="utf-8")
    en = (DOCS / "en/index.html").read_text(encoding="utf-8")
    assert "Éveiller par les chiffres." in fr and "entreprise fictive" in fr
    assert "Enlightening through numbers." in en and "fictional company" in en


def test_comptes_tiktok_a_un_seul_endroit():
    sys.path.insert(0, str(RACINE / "labs" / "tools"))
    import comptes
    assert comptes.url_court("https://www.tiktok.com/@actu_basics_fr/video/7719051780662889750") == \
        f"https://www.tiktok.com/@{comptes.comptes()['tiktok']['fr']}/video/7719051780662889750"
    assert comptes.url_court("https://www.youtube.com/shorts/UJToFLRCa7g") == "https://www.youtube.com/shorts/UJToFLRCa7g"
    noms = set(comptes.comptes()["tiktok"].values())
    for page in sg.pages(sg.charger()).values():
        for nom in re.findall(r"tiktok\.com/@([A-Za-z0-9._]+)", page):
            assert nom in noms, nom
