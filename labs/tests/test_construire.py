"""Regression tests for the canonical validation/build boundary."""

import pytest

import tools.construire as builder


def test_build_rejects_invalid_content_before_removing_previous_site(tmp_path, monkeypatch):
    output = tmp_path / "_site"
    output.mkdir()
    marker = output / "previous-build.txt"
    marker.write_text("last successful build", encoding="utf-8")

    monkeypatch.setattr(builder, "SORTIE", output)
    monkeypatch.setattr(builder, "verifier_depot", lambda: ["invalid session fixture"])

    with pytest.raises(SystemExit, match="invalid session fixture"):
        builder.construire()

    assert marker.read_text(encoding="utf-8") == "last successful build"


def test_verifier_cli_uses_the_canonical_validator(monkeypatch, capsys):
    errors = ["parcours.yaml: invalid fixture"]
    monkeypatch.setattr(builder, "verifier_depot", lambda: errors)
    monkeypatch.setattr(
        builder,
        "construire",
        lambda: pytest.fail("the validation-only command must not build the site"),
    )

    assert builder.main(["--verifier"]) == 1
    assert "parcours.yaml: invalid fixture" in capsys.readouterr().err


def test_verifier_cli_reports_success_when_canonical_validator_passes(monkeypatch, capsys):
    monkeypatch.setattr(builder, "verifier_depot", lambda: [])

    assert builder.main(["--verifier"]) == 0
    assert "structurally valid" in capsys.readouterr().out


def test_english_pages_write_formula_numbers_the_english_way():
    assert builder.nombres_tex_en(r"\frac{1\,881{,}25^2}{1\,527\,460{,}94}") == r"\frac{1{,}881.25^2}{1{,}527{,}460.94}"
    assert builder.nombres_tex_en(r"f_{1,\,2} = 0{,}05 \quad \theta\,e^{-d/\theta}") == r"f_{1,\,2} = 0.05 \quad \theta\,e^{-d/\theta}"
    s = builder.charger_seance("a2/s01", "en")
    formules = [q["pourquoi"].get("formule", "") for e in s["etapes"] if e["type"] == "quiz" for q in e["questions"]]
    assert not any("{,}" in f for f in formules if "0" in f and "." not in f)
    assert any("0.2 \\times 0.15" in f for f in formules)


def test_homepage_is_bilingual_and_keeps_resume_progression_hook():
    parcours = builder.charger_parcours()
    first = next(builder.seances(parcours))[2]
    session = builder.charger_seance(first)
    titles = {first: (len(session["etapes"]), session["titre"])}

    french = builder.page_accueil(parcours, titles, "fr")
    english = builder.page_accueil(parcours, titles, "en")

    assert 'data-reprendre' in french and 'data-reprendre' in english
    assert 'class="hero-visual"' in french and 'class="hero-visual"' in english
    # One ordered list of the path, for a learner on their own (JG, 24/12/2026).
    assert "Ton parcours, pas à pas" in french and "Your path, step by step" in english
    assert f'href="{first}/index.html"' in french or 'class="pl-row" href="a0/index.html"' in french
    assert french.count('class="pl-row"') == english.count('class="pl-row"') > 0
    template = (builder.SITE / "gabarits" / "page.html").read_text(encoding="utf-8")
    assert "assets/vendor/katex/katex.min.css" in template
    assert "assets/math-render.js" in template


def test_actu_basics_parent_brand_is_consistent_in_both_languages():
    french = builder.marque("", "fr")
    english = builder.marque("", "en")

    assert "PARCOURS ACTUARIEL" in french and "PAR ACTU-BASICS" in french
    assert "ACTUARIAL PATH" in english and "BY ACTU-BASICS" in english
    # Official Actu-Basics logo of the page language (dark disc, charte.yaml logo.sur_fond_clair).
    assert 'assets/logos/logo-dark.png' in french
    assert 'assets/logos/logo-dark-en.png' in english
    assert 'loading="eager" decoding="async"' in french
    assert 'src="../../assets/logos/logo-dark-en.png"' in builder.marque("../../en/", "en", "../../")
    assert 'src="../../assets/logos/logo-dark.png"' in builder.marque("../../", "fr", "../../")
    assert builder.favicon_url("fr") == "assets/logos/logo-dark.png"
    assert builder.favicon_url("en") == "assets/logos/logo-dark-en.png"
    assert builder.titre_site("fr") == "Parcours actuariel · ACTU-BASICS"
    assert builder.titre_site("en") == "Actuarial path · ACTU-BASICS"


def test_footer_brand_uses_asset_base_not_language_root():
    parcours = builder.charger_parcours()
    footer = builder.pied(parcours, "../../en/", "../../index.html", "en", "../../")

    assert 'src="../../assets/logos/logo-dark-en.png"' in footer
    assert 'src="../../en/assets/logos/' not in footer


def test_short_domain_labels_keep_full_titles_off_navigation_surfaces():
    parcours = builder.charger_parcours()
    fr = [builder.dom_court(d, "fr") for d in parcours["domaines"]]
    en = [builder.dom_court(d, "en") for d in parcours["domaines"]]
    assert fr == ["Fondamentaux", "Vie", "Retraite", "Non-vie", "ALM", "Risque", "Outils"]
    assert en == ["Foundations", "Life", "Pensions", "P&C", "ALM", "Risk", "Tools"]
    first = next(builder.seances(parcours))[2]
    session = builder.charger_seance(first)
    homepage = builder.page_accueil(parcours, {first: (len(session["etapes"]), session["titre"])}, "fr")
    assert "Pensions and employee benefits" not in homepage
    assert "Asset-liability management" not in homepage
    assert '<h3 class="pl-dom-t">Fondamentaux</h3>' in homepage
    assert '<a class="pl-dom-lien" href="fondamentaux/index.html">' in homepage


def test_lab_brand_names_are_bilingual_and_parent_brand_is_explicit():
    assert builder.titre_site("fr") == "Parcours actuariel · ACTU-BASICS"
    assert builder.titre_site("en") == "Actuarial path · ACTU-BASICS"
    assert "PARCOURS ACTUARIEL" in builder.marque("", "fr")
    assert "PAR ACTU-BASICS" in builder.marque("", "fr")
    assert "ACTUARIAL PATH" in builder.marque("", "en")
    assert "BY ACTU-BASICS" in builder.marque("", "en")


def test_lesson_shell_uses_full_desktop_workspace_and_step_labels():
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    template = (root / "site" / "gabarits" / "seance.html").read_text(encoding="utf-8")
    stylesheet = (root / "site" / "assets" / "style.css").read_text(encoding="utf-8")
    script = (root / "site" / "assets" / "seance.js").read_text(encoding="utf-8")

    assert 'class="lesson-shell gutter"' in template
    assert 'class="lesson-rail"' in template
    assert "grid-template-columns:260px minmax(0,1fr)" in stylesheet
    assert "rail-step-name" in script
    assert 'type="image/png"' in template
    assert '(<(?:strong|b)>[A-Z]<\\/(?:strong|b)>)\\s*[-–—]\\s*(?=<)' in script


def test_rich_enumeration_separator_is_removed_before_any_inline_formula_tag():
    import re

    source = (builder.SITE / "assets" / "seance.js").read_text(encoding="utf-8")
    assert "template.innerHTML = String(value ?? \"\").replace" in source
    pattern = re.compile(r'(<(?:strong|b)>[A-Z]</(?:strong|b)>)\s*[-–—]\s*(?=<)')
    assert pattern.sub(r"\1 ", '<strong>A</strong>-<span class="katex">δ=i</span>') == (
        '<strong>A</strong> <span class="katex">δ=i</span>'
    )


def test_logo_leads_back_to_actu_basics_and_one_account_for_all_paths():
    """JG, 20/12/2026: the logo always returns to the general site; one account page for every path."""
    fr, en = builder.marque("", "fr"), builder.marque("../en/", "en", "../")
    assert 'class="brand-mark" href="https://johngab7.github.io/Actu-Basics/"' in fr
    assert 'class="brand-mark" href="https://johngab7.github.io/Actu-Basics/en/"' in en
    assert builder.url_compte("fr") == "https://johngab7.github.io/Actu-Basics/compte/"
    assert builder.url_compte("en") == "https://johngab7.github.io/Actu-Basics/compte/en/"
    parcours = builder.charger_parcours()
    assert builder.url_compte("fr") in builder.entete(parcours, "", "en/index.html", "fr")
    assert "data-theme-toggle" in builder.entete(parcours, "", "en/index.html", "fr")


def test_global_account_page_lists_every_path(tmp_path, monkeypatch):
    monkeypatch.setattr(builder, "RACINE", builder.RACINE)
    sortie = builder.construire_compte_global()
    page = (sortie / "index.html").read_text(encoding="utf-8")
    assert "data-compte" in page
    for nom in builder.labs_disponibles():
        assert f"labs/{nom}/index.html" in page
    assert (sortie / "en" / "index.html").is_file()


def test_global_account_page_light_logo_on_light_theme():
    """Account page: light-disc logo on the light theme, dark disc only on the dark theme (JG, 20/12/2026)."""
    sortie = builder.construire_compte_global()
    for page in (sortie / "index.html", sortie / "en" / "index.html"):
        html = page.read_text(encoding="utf-8")
        assert 'class="brand-logo brand-logo-light"' in html
        assert 'class="brand-logo brand-logo-dark"' in html


def test_every_path_is_valid_and_links_its_resources():
    """Every path (Excel included, JG 23/12/2026) passes the structural check; resources are HTTPS links."""
    from tools import validation_contenus as v
    for nom in builder.labs_disponibles():
        builder.choisir_lab(nom)
        try:
            v.choisir_lab(nom)
            assert v.verifier_parcours(builder.charger_parcours()) == [], nom
            for _, _, sid in builder.seances(builder.charger_parcours()):
                assert builder.verifier_seance(builder.charger_seance(sid)) == [], sid
        finally:
            builder.choisir_lab("actuariat")
            v.choisir_lab("actuariat")
    assert "excel" in builder.labs_disponibles() and "excel" in builder.ORDRE_PARCOURS


def test_chaque_parcours_a_son_identite_visuelle():
    """JG, 25/12/2026 : même structure, design propre à chaque parcours (Excel : tableur, barre de formule)."""
    import subprocess, sys
    subprocess.run([sys.executable, "tools/construire.py", "--lab", "excel"], check=True, cwd=builder.RACINE, capture_output=True)
    page = (builder.RACINE / "_site" / "excel" / "index.html").read_text(encoding="utf-8")
    assert '<html lang="fr" data-parcours="excel">' in page
    assert 'data-visuel="tableur"' in page and '=SOMME(D2:D4)' in page
    css = (builder.RACINE / "site" / "assets" / "style.css").read_text(encoding="utf-8")
    for nom in ("excel", "statistique", "probabilites", "mathematiques"):
        assert f':root[data-parcours="{nom}"]' in css


def test_parcours_excel_sert_ses_fichiers_sans_renvoi_vers_l_ancien_site():
    """JG, 25/12/2026 : le Niveau 1 vit dans le parcours (séances, fiches, classeurs), sans lien vers l'ancien site Excel."""
    import subprocess, sys, yaml
    subprocess.run([sys.executable, "tools/construire.py", "--lab", "excel"], check=True, cwd=builder.RACINE, capture_output=True)
    page = (builder.RACINE / "_site" / "excel" / "xl-1-07" / "index.html").read_text(encoding="utf-8")
    assert "<h1>Enregistrer, partager et imprimer</h1>" in page
    assert 'href="../fichiers/Actu-Basics-Excel-Niveau1.xlsx" download' in page and 'href="../fichiers/ventes_fictives.csv" download' in page
    assert (builder.RACINE / "_site" / "excel" / "fichiers" / "ventes_fictives.csv").is_file()
    plan = yaml.safe_load((builder.RACINE / "contenus" / "excel" / "parcours.yaml").read_text(encoding="utf-8"))
    niveau1 = plan["domaines"][0]["modules"]
    assert all(m.get("seances") and not m.get("ressources") for m in niveau1)


def test_parcours_mathematiques_suit_le_plan_valide():
    """DEC-121 (JG, 24/12/2026) : trois étapes et les 23 leçons du plan, mêmes titres FR et EN, sans leçon annoncée ouverte à tort."""
    import re, yaml
    depot = builder.RACINE.parent
    plan = re.findall(r"^\| (\d+) \| (.+?) \| (.+?) \|", (depot / "docs/parcours/parcours-mathematiques.md").read_text(encoding="utf-8"), re.M)
    parcours = yaml.safe_load((builder.RACINE / "contenus/mathematiques/parcours.yaml").read_text(encoding="utf-8"))
    assert [d["titre"] for d in parcours["domaines"]] == ["Fondations", "Outils de l'actuaire", "Vers les examens"]
    modules = [m for d in parcours["domaines"] for m in d["modules"]]
    lecons = [m for m in modules if m["titre"].startswith("L")]
    assert [(m["titre"], m["en"]) for m in lecons] == [(f"L{int(n):02d} · {fr}", en) for n, fr, en in plan] and len(lecons) == 23
    # The sessions already online keep their identifiers: addresses and learners' progress depend on them.
    assert {f"math-0{k}/s01" for k in range(1, 6)} <= {s for m in modules for s in m.get("seances", [])}
    for page in ("docs/index.html", "docs/en/index.html", "docs/parcours/index.html", "docs/en/paths/index.html"):
        assert "junior" not in (depot / page).read_text(encoding="utf-8").lower()
    # The home page shows the 23 lessons at their place; planned ones are not links (JG, 25/12/2026).
    builder.choisir_lab("mathematiques")
    try:
        accueil = builder.plan_parcours(parcours, "fr")
    finally:
        builder.choisir_lab(builder.LAB_DEFAUT)
    assert all(builder.e(m["titre"].split(" · ", 1)[1]) in accueil for m in lecons)
    assert accueil.count('<span class="pl-row a-venir">') == sum(not m.get("seances") for m in modules)
