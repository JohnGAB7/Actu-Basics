"""Style manga Lina et Cubo intégré à lmec (DEC-039) : fiche `type_fiche: manga`, pages, personnages, production."""
from __future__ import annotations

import copy
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest
import yaml

RACINE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE / "production"))

from lmec.manga import pages  # noqa: E402
from lmec.manga.production import FicheMangaInvalide, charger, est_manga  # noqa: E402
from lmec.manga.scene import Rendu  # noqa: E402

FICHE = RACINE / "contenus/fiches/2026-12-manga-proba-conditionnelle.yaml"
SCRIPT = RACINE / "production/produire.py"
CACHE = tempfile.mkdtemp(prefix="lmec-cache-manga-")


def brut():
    return yaml.safe_load(FICHE.read_text(encoding="utf-8"))


def ecrire(tmp_path, donnees) -> Path:
    chemin = tmp_path / f"{donnees['id']}.yaml"
    chemin.write_text(yaml.safe_dump(donnees, allow_unicode=True, sort_keys=False), encoding="utf-8")
    return chemin


def test_fiche_manga_reconnue_et_coherente():
    assert est_manga(FICHE)
    assert not est_manga(RACINE / "contenus/fiches/2026-11-lancement-actu-basics.yaml")
    b = charger(FICHE)
    assert b["validation"]["statut"] == "brouillon"          # jamais déclarée validée par JG
    assert b["pages"][-1]["type"] == "retenir"
    for page in b["pages"]:
        assert len(pages.construire(page, "fr").repliques) == len(pages.construire(page, "en").repliques)


def test_corrections_de_la_revue_presentes():
    b = brut()
    definition = next(p for p in b["pages"] if p["type"] == "definition")
    assert definition["hypotheses"]["fr"].startswith("Soient A et B")      # A et B introduits (prototype : « Soit B »)
    fin = b["pages"][-1]["voix"]
    for mot in ("commentaire", "j'aime", "partage", "abonne-toi"):         # appel à l'action complet, au tutoiement
        assert mot in fin["fr"][-1]
    for mot in ("comments", "Like", "share", "subscribe"):
        assert mot in fin["en"][-1]
    assert "?" in fin["fr"][-1] and "?" in fin["en"][-1]                    # question au public
    textes = json.dumps(b["pages"], ensure_ascii=False)
    assert "oublie les autres" not in textes
    assert not re.search(r"\b(INSEE|PIB|BIT)\b", json.dumps([p["voix"] for p in b["pages"]]))


def test_calcul_faux_refuse(tmp_path):
    b = brut()
    b["verifier"][0]["attendu"] = 0.25
    with pytest.raises(FicheMangaInvalide, match="calculé"):
        charger(ecrire(tmp_path, b))


def test_repliques_desequilibrees_refusees(tmp_path):
    b = brut()
    b["pages"][0]["voix"]["en"] = b["pages"][0]["voix"]["en"][:2]
    with pytest.raises(FicheMangaInvalide, match="nombre de répliques"):
        charger(ecrire(tmp_path, b))


def test_glyphe_absent_de_la_police_bd_refuse(tmp_path):
    b = brut()
    b["pages"][0]["cartouche"]["fr"] = "P(A ∩ B) ?"                         # ∩ : seulement dans les formules
    with pytest.raises(FicheMangaInvalide, match="U\\+2229"):
        charger(ecrire(tmp_path, b))


def test_glyphe_absent_de_la_miniature_refuse(tmp_path):
    b = brut()
    b["editions"]["fr"]["miniature"] = "200 € → 297 € ?"                    # → : absent de Bangers
    with pytest.raises(FicheMangaInvalide, match="miniature.*U\\+2192"):
        charger(ecrire(tmp_path, b))


def test_texte_sans_traduction_refuse(tmp_path):
    b = brut()
    del b["pages"][1]["bulle"]["en"]
    with pytest.raises(FicheMangaInvalide, match="en"):
        charger(ecrire(tmp_path, b))


def test_personnages_des_planches_de_jg():
    for nom in ("lina-lance-sans-de", "lina-surprise", "lina-reflechie", "lina-joie", "lina-genee", "lina-salue",
                "cubo-clin", "cubo-montre", "cubo-explique", "cubo-victoire"):
        im = pages.perso(nom, 200)
        assert im.mode == "RGBA" and im.height == 200
        alpha = im.getchannel("A")
        assert alpha.getpixel((0, 0)) == 0 and alpha.getextrema()[1] == 255   # détouré, fond transparent
    with pytest.raises(pages.PageInvalide):
        pages.perso("lina-joie", 200, miroir=True)                        # le Σ du sweat ne s'inverse pas


def test_logo_officiel_par_langue_sur_la_derniere_page():
    for langue, nom in (("fr", "logo-dark.png"), ("en", "logo-dark-en.png")):
        from PIL import Image
        officiel = Image.open(RACINE / "assets/brand/actu-basics" / nom)
        im = pages.logo(langue, 340)
        assert abs(im.width / im.height - officiel.width / officiel.height) < 0.01   # proportions intactes
    for page in brut()["pages"][:-1]:                                       # logo seulement sur la dernière page
        assert all(e.sprite is not pages.logo("fr", 340) for e in pages.construire(page, "fr").elements)


def test_chaque_page_se_dessine_et_change_avec_la_voix():
    for page in brut()["pages"]:
        p = pages.construire(page, "en")
        p.caler([2.0] * len(p.repliques))
        r = Rendu([p])
        debut, fin = r.image(p, 0.2), r.image(p, p.duree - 0.05)
        assert debut.size == (1920, 1080) and debut.tobytes() != fin.tobytes()


def test_production_par_produire_py(tmp_path):
    """Routage de produire.py vers le manga, voix de test, sans vidéo (rapide) : fichiers attendus présents."""
    env = dict(os.environ, LMEC_CACHE_TTS=CACHE)
    r = subprocess.run([sys.executable, str(SCRIPT), str(FICHE), "--voix", "test", "--sans-video", "--langues", "fr",
                        "--sortie", str(tmp_path)], capture_output=True, text=True, env=env)
    assert r.returncode == 0, r.stdout + r.stderr
    dossier = tmp_path / "2026-12-manga-proba-conditionnelle" / "fr"
    for nom in ("narration.wav", "sous-titres.srt", "script-voix-off.txt", "miniature.jpg", "metadonnees.json"):
        assert (dossier / nom).is_file(), nom
    meta = json.loads((dossier / "metadonnees.json").read_text(encoding="utf-8"))
    assert meta["voix"]["fournisseur"] == "test" and meta["validation"]["statut"] == "brouillon"
    rapport = (tmp_path / "2026-12-manga-proba-conditionnelle" / "rapport-qc.md").read_text(encoding="utf-8")
    assert "BLOQUÉ" in rapport and "réservée aux tests" in rapport           # voix de test jamais publiable


def test_rendu_en_deux_temps_voix_seule_puis_montage(tmp_path):
    """--voix-seule remplit le cache sans rien monter ; l'étape suivante reprend toute la voix du cache."""
    cache = tmp_path / "cache"
    env = dict(os.environ, LMEC_CACHE_TTS=str(cache))
    base = [sys.executable, str(SCRIPT), str(FICHE), "--voix", "test", "--langues", "fr", "--sortie", str(tmp_path / "s")]
    r = subprocess.run(base + ["--voix-seule"], capture_output=True, text=True, env=env)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "voix seule" in r.stdout and any(cache.glob("*.wav"))
    assert not (tmp_path / "s" / "2026-12-manga-proba-conditionnelle" / "fr").exists()
    r = subprocess.run(base + ["--sans-video"], capture_output=True, text=True, env=env)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "(0 phrase(s) synthétisée(s)" in r.stdout


def test_mode_final_refuse_un_brouillon(tmp_path):
    env = dict(os.environ, LMEC_CACHE_TTS=CACHE)
    r = subprocess.run([sys.executable, str(SCRIPT), str(FICHE), "--mode", "final", "--voix", "test",
                        "--sortie", str(tmp_path)], capture_output=True, text=True, env=env)
    assert r.returncode != 0 and "brouillon" in r.stdout


def test_decoupage_de_la_voix_sans_morceau_mal_prononce(tmp_path):
    """Vidéo FR, 2 min 39 (JG, 12/12/2026) : « À retenir : » puis « la probabilité… » synthétisés séparément
    étaient inintelligibles. Coupure seulement après . ! ? … ; morceau de moins de 4 mots lu avec le suivant."""
    from lmec.manga.production import decouper_voix
    assert decouper_voix("À retenir : la formule est simple. Et l'ordre compte aussi.") == \
        ["À retenir : la formule est simple.", "Et l'ordre compte aussi."]
    assert decouper_voix("Cubo regarde, et dit : il est pair !") == ["Cubo regarde, et dit : il est pair !"]
    assert decouper_voix("Faux ! On ne divise pas par un.") == ["Faux ! On ne divise pas par un."]
    assert decouper_voix("Pause !") == ["Pause !"]
    b = brut()
    b["pages"][0]["voix"]["fr"][0] = "Lina lance un dé. puis elle attend la réponse de Cubo."
    with pytest.raises(FicheMangaInvalide, match="minuscule"):
        charger(ecrire(tmp_path, b))


def test_sprites_de_john_detoures():
    """John, mentor actuaire (planche de JG du 12/12/2026) : dix sprites détourés, fond transparent."""
    from PIL import Image
    dossier = Path(__file__).resolve().parents[2] / "assets/personnages/manga"
    for nom in ("neutre", "surprise", "joie", "gene", "determine", "reflechi", "explique", "tablette", "salue", "attend"):
        im = Image.open(dossier / f"john-{nom}.png")
        assert im.mode == "RGBA" and im.getpixel((0, 0))[3] == 0, nom


def test_illustrations_objets_et_decors():
    """Planches d'objets et de décors créées par JG avec ChatGPT (12/12/2026) : 24 objets détourés, 6 décors."""
    from PIL import Image
    from lmec.manga.decoupe import DECORS, ILLUSTRATIONS, OBJETS
    for nom in (n for v in OBJETS.values() for n in v):
        im = Image.open(ILLUSTRATIONS / "objets" / f"{nom}.png")
        assert im.mode == "RGBA" and im.getpixel((0, 0))[3] == 0, nom
    for nom in (n for v in DECORS.values() for n in v):
        im = Image.open(ILLUSTRATIONS / "decors" / f"{nom}.png")
        assert im.width / im.height > 2, nom          # case large, à recadrer en 16:9 ou en bandeau


# ---------------------------------------------------------------- types de la statistique descriptive
PAGES_DONNEES = Path(__file__).resolve().parent / "donnees" / "manga-pages-donnees.yaml"


def test_types_donnees_construits_dans_les_deux_langues():
    toutes = yaml.safe_load(PAGES_DONNEES.read_text(encoding="utf-8"))
    vus = set()
    for page in toutes:
        plans = [pages.construire(page, lg) for lg in ("fr", "en")]
        assert len(plans[0].repliques) == len(plans[1].repliques)
        for p in plans:
            p.caler([1.0] * len(p.repliques))
            im = Rendu([p]).image(p, p.duree - 0.2)
            assert im.size == (1920, 1080)
        vus.add(page["type"])
    assert vus == {"tableau", "ensembles", "tri", "escalier", "regles", "codage", "qcm", "scene", "barres"}


def test_codage_calcule_moyennes_et_medianes_et_detecte_l_inversion():
    from lmec.manga.pages_donnees import resume_codage
    d = {"groupes": [{"nom": "A", "valeurs": [2, 2, 4]}, {"nom": "B", "valeurs": [1, 3, 3]}],
         "codages": [{1: 1, 2: 2, 3: 3, 4: 4, 5: 5}, {1: 1, 2: 2, 3: 4, 4: 4.5, 5: 5}]}
    (a1, b1), (a2, b2) = resume_codage(d)
    assert a1[1] == pytest.approx(8 / 3) and b1[1] == pytest.approx(7 / 3)
    assert a2[1] == pytest.approx(8.5 / 3) and b2[1] == pytest.approx(3)
    assert (a1[1] - b1[1]) * (a2[1] - b2[1]) < 0             # les moyennes s'inversent
    assert (a1[2], b1[2], a2[2], b2[2]) == (2, 3, 2, 4)       # les médianes gardent leur ordre


@pytest.mark.parametrize("page, message", [
    ({"type": "codage", "voix": {"fr": ["Une phrase de test ici."], "en": ["A test sentence here."]},
      "groupes": [{"nom": "A", "valeurs": [1]}, {"nom": "B", "valeurs": [2]}],
      "codages": [{1: 1, 2: 2}, {1: 2, 2: 1}]}, "croissant"),
    ({"type": "qcm", "voix": {"fr": ["Une phrase de test ici."], "en": ["A test sentence here."]},
      "enonce": "?", "choix": ["a", "b"], "bonne": 5}, "bonne réponse"),
    ({"type": "tableau", "voix": {"fr": ["Une phrase de test ici."], "en": ["A test sentence here."]},
      "colonnes": ["x", "y"], "lignes": [["1"]]}, "autant de cellules"),
])
def test_types_donnees_refusent_les_fiches_incoherentes(page, message):
    with pytest.raises(pages.PageInvalide, match=message):
        pages.construire(page, "fr")


def test_retenir_avec_suite_demande_une_troisieme_replique_et_montre_la_video_suivante():
    d = {"type": "retenir", "formule": "x", "phrase": {"fr": "Phrase.", "en": "Sentence."},
         "bulle": {"fr": "Bulle !", "en": "Bubble!"}, "suite": {"fr": "Vidéo 2 : la suite", "en": "Video 2: next"},
         "voix": {"fr": ["À retenir, une seule chose.", "Abonne-toi pour la suite.", "Merci et à très bientôt !"],
                  "en": ["Remember just one thing.", "Subscribe for what comes next.", "Thanks and see you soon!"]}}
    for lg in ("fr", "en"):
        p = pages.construire(d, lg)
        p.caler([1.0] * 3)
        assert Rendu([p]).image(p, p.duree - 0.2).size == (1920, 1080)
    d["voix"] = {k: v[:2] for k, v in d["voix"].items()}
    with pytest.raises(pages.PageInvalide):
        pages.construire(d, "fr")


def test_scene_decor_video(tmp_path, monkeypatch):
    import shutil
    import subprocess
    from lmec.manga import pages_donnees
    if not shutil.which("ffmpeg"):
        pytest.skip("ffmpeg absent")
    monkeypatch.setattr(pages_donnees, "VIDEOS", tmp_path)
    monkeypatch.setattr(pages_donnees, "CACHE_VIDEO", tmp_path / "cache")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i", "testsrc=size=320x240:rate=24:duration=1",
                    str(tmp_path / "essai.mp4")], check=True)
    d = {"type": "scene", "decor_video": "essai", "voix": {"fr": ["Une phrase assez longue ici."], "en": ["A long enough sentence here."]}}
    p = pages.construire(d, "fr")
    p.caler([2.0])
    r = Rendu([p])
    a, b, c = (r.image(p, t).convert("RGB") for t in (0.6, 0.9, p.duree - 0.1))
    assert a.tobytes() != b.tobytes()                       # le plan bouge
    assert c.size == (1920, 1080)                           # puis reste figé sur sa dernière image
    d["decor_video"] = "absent"
    with pytest.raises(pages.PageInvalide, match="plan vidéo introuvable"):
        pages.construire(d, "fr")


# ---------------------------------------------------------------- graphiques (vidéo 5 du Parcours statistique)
PAGES_GRAPHIQUES = Path(__file__).resolve().parent / "donnees" / "manga-pages-graphiques.yaml"


def test_types_graphiques_construits_dans_les_deux_langues():
    vus = set()
    for page in yaml.safe_load(PAGES_GRAPHIQUES.read_text(encoding="utf-8")):
        plans = [pages.construire(page, lg) for lg in ("fr", "en")]
        assert len(plans[0].repliques) == len(plans[1].repliques)
        for p in plans:
            p.caler([1.0] * len(p.repliques))
            assert Rendu([p]).image(p, p.duree - 0.2).size == (1920, 1080)
        vus.add(page["type"])
    assert vus == {"graphique", "surface"}


def test_graphiques_calculs():
    from lmec.manga.pages_graphiques import cote_juste, graduations, hauteurs_visibles
    assert graduations(476, 494, 2) == list(range(476, 495, 2))
    assert hauteurs_visibles([480, 492], 476) == [4, 16]          # l'œil voit 4 fois plus, la hausse vaut 2,5 %
    assert cote_juste(2) == pytest.approx(1.41421356)
    with pytest.raises(pages.PageInvalide):
        graduations(0, 10, 3)


@pytest.mark.parametrize("page, message", [
    ({"type": "surface", "voix": {"fr": ["Une phrase de test ici."] * 3, "en": ["A test sentence here."] * 3},
      "valeurs": [100, 150], "etiquettes": ["a", "b"]}, "2, 3 ou 4 fois"),
    ({"type": "graphique", "voix": {"fr": ["Une phrase de test ici."], "en": ["A test sentence here."]},
      "abscisses": ["a", "b"], "series": [{"valeurs": [1]}], "axes": {"gauche": {"min": 0, "max": 2, "pas": 1}}},
     "autant de valeurs"),
])
def test_graphiques_refusent_une_page_incoherente(page, message):
    with pytest.raises(pages.PageInvalide, match=message):
        pages.construire(page, "fr")

def test_tableau_exercice_affiche_l_enonce_complet_puis_les_reponses():
    """DEC-058: every row of the statement is visible from the start; only the answer column fills in later."""
    page = {"type": "tableau", "colonnes": [{"fr": "Chiffre", "en": "Figure"}, {"fr": "Source", "en": "Source"}],
            "lignes": [["Sinistres", "administrative"], ["Population", "recensement"]], "reponses": [1],
            "voix": {"fr": ["Voici l'énoncé complet de l'exercice.", "Correction de la première ligne maintenant."],
                     "en": ["Here is the full statement now.", "Now the answer to the first row."]}}
    for lg in ("fr", "en"):
        p = pages.construire(page, lg)
        p.caler([2.0, 2.0])
        r = Rendu([p])
        fin_enonce, fin = r.image(p, 1.9), r.image(p, p.duree - 0.1)
        assert fin_enonce.size == fin.size == (1920, 1080)
        assert fin_enonce.tobytes() != fin.tobytes()          # answers appear during the correction
        sans = pages.construire({k: v for k, v in page.items() if k != "reponses"}, lg)
        sans.caler([2.0, 2.0])
        # at the end, the table with answer columns looks exactly like the plain, fully drawn table
        import numpy as np
        plein = np.asarray(Rendu([sans]).image(sans, sans.duree - 0.1).convert("L"), dtype=int)
        vide = np.asarray(fin_enonce.convert("L"), dtype=int)
        ys, xs = np.where(np.abs(plein - vide) > 60)            # where the answers are written in the plain table
        boite = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1))
        encre = lambda im: (np.asarray(im.convert("L"), dtype=int)[boite] < 100).sum()
        assert encre(fin) > 0.8 * (plein[boite] < 100).sum()     # the answers are really drawn at the end
    with pytest.raises(pages.PageInvalide):
        pages.construire(dict(page, reponses=[5]), "fr")


def test_tri_enonce_pose_toutes_les_cartes_avant_la_correction():
    """DEC-058: with `enonce`, every card waits under the boxes from the statement on, then flies to its box."""
    page = {"type": "tri", "enonce": True, "cases": [{"fr": "Oui", "en": "Yes"}, {"fr": "Non", "en": "No"}],
            "cartes": [{"texte": {"fr": "Carte un", "en": "Card one"}, "case": 0, "a": [1, 0.2]},
                       {"texte": {"fr": "Carte deux", "en": "Card two"}, "case": 1, "a": [1, 0.6]}],
            "voix": {"fr": ["Voici les deux cartes à trier.", "Correction des deux cartes maintenant."],
                     "en": ["Here are the two cards.", "Now the answer for both cards."]}}
    for lg in ("fr", "en"):
        p = pages.construire(page, lg)
        p.caler([2.0, 2.0])
        r = Rendu([p])
        assert r.image(p, 1.9).tobytes() != r.image(p, 0.05).tobytes()   # cards visible during the statement
        assert r.image(p, p.duree - 0.1).size == (1920, 1080)


def test_tri_enonce_cartes_longues_et_bulle_de_conclusion():
    """With `enonce`, long cards fit their waiting column, and a bubble that comes after the first answer
    is a conclusion: it stays on screen at the end (only a "pause" bubble disappears at the first answer)."""
    longue = {"fr": "Une carte au texte assez long pour remplir toute une case", "en": "A card with a text long enough to fill a box"}
    page = {"type": "tri", "enonce": True, "cases": [{"fr": "Oui", "en": "Yes"}, {"fr": "Non", "en": "No"}],
            "cartes": [{"texte": longue, "case": j % 2, "a": [1, 0.2 * j]} for j in range(4)],
            "bulle": {"fr": "Conclusion !", "en": "Conclusion!"}, "a_bulle": [1, 0.95],
            "voix": {"fr": ["Voici les quatre cartes à trier.", "Correction des quatre cartes maintenant."],
                     "en": ["Here are the four cards.", "Now the answer for all four cards."]}}
    import numpy as np
    for lg in ("fr", "en"):
        p = pages.construire(page, lg)
        p.caler([2.0, 2.0])
        r = Rendu([p])
        sans = pages.construire({k: v for k, v in page.items() if k != "bulle"}, lg)
        sans.caler([2.0, 2.0])
        fin, fin_sans = (np.asarray(x.image(q, q.duree - 0.05).convert("L"), dtype=int) for x, q in ((r, p), (Rendu([sans]), sans)))
        assert (np.abs(fin - fin_sans) > 60).sum() > 2000          # the conclusion bubble is drawn at the end
        attente = [e for e in p.elements if e.fin is not None and not callable(e.pos) and e.anim == "pop"
                   and e.son is None and not callable(e.sprite)]
        assert len(attente) == 4
        for a in attente:                                       # waiting cards never overlap each other
            for b in attente:
                if a is not b and abs(a.pos[1] - b.pos[1]) < 1:
                    assert abs(a.pos[0] - b.pos[0]) >= (a.sprite.width + b.sprite.width) / 2


# ---------------------------------------------------------------- effets : tracé, profondeur, sons (essai du 13/12)
def test_trace_dessine_l_encre_puis_la_couleur():
    import numpy as np
    from PIL import Image as I, ImageDraw
    from lmec.manga import effets
    im = I.new("RGBA", (120, 80), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rectangle([10, 10, 110, 70], fill=(242, 177, 52, 255), outline=(11, 21, 38, 255), width=4)
    s = effets.trace(im, 2.0, avec_crayon=False)
    a0, a1, a2 = (np.asarray(s(u))[..., 3] for u in (0.0, 0.8, 1.45))
    assert a0.sum() < a1.sum() < a2.sum()                     # le dessin avance
    centre = np.asarray(s(0.8))[40, 60]
    assert centre[3] == 0                                     # la couleur attend la fin du trait
    assert s(5.0) is not None and np.array_equal(np.asarray(s(5.0)), np.asarray(im))


def test_scene_trace_profondeur_et_ambiance(tmp_path, monkeypatch):
    import numpy as np
    import shutil
    import subprocess
    from lmec.manga import scene
    d = {"type": "scene", "decor": "salle-de-classe", "decor_trace": True, "duree_trace": 1.0, "profondeur": 30,
         "objets": [{"nom": "toise", "x": 1500, "y": 600, "hauteur": 300, "anim": "trace"}],
         "persos": [{"nom": "lina-surprise", "x": 330, "hauteur": 400}],
         "voix": {"fr": ["Une phrase assez longue ici."], "en": ["A long enough sentence here."]}}
    p = pages.construire(d, "fr")
    p.caler([3.0])
    r = Rendu([p])
    debut, fin = r.image(p, 0.5).convert("L"), r.image(p, p.duree - 0.1).convert("L")
    assert np.asarray(debut).mean() > np.asarray(fin).mean()  # au début, le décor n'est encore qu'un trait
    if not shutil.which("ffmpeg"):
        pytest.skip("ffmpeg absent")
    monkeypatch.setattr(scene, "SONS", tmp_path)
    d["ambiance"] = "absente"
    with pytest.raises(pages.PageInvalide, match="ambiance introuvable"):
        pages.construire(d, "fr")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i", "sine=frequency=300:duration=1",
                    str(tmp_path / "rue.wav")], check=True)
    x = scene.ambiance("rue", 4.0)
    assert len(x) == 4 * 48000 and abs(x).max() < 0.1 and abs(x[:100]).max() < abs(x[96000:96100]).max()


def test_definition_au_tableau():
    import numpy as np
    d = {"type": "definition", "style": "tableau", "sous_titre": {"fr": "essai", "en": "test"},
         "hypotheses": {"fr": "Soit n individus et k modalités.\nFréquence : effectif divisé par n.",
                        "en": "Let n individuals and k categories.\nFrequency: count divided by n."},
         "formule": r"f_j=\dfrac{n_j}{n}", "lecture": {"fr": "Une part du total", "en": "A share of the total"},
         "voix": {"fr": ["Une première phrase assez longue.", "Une seconde phrase assez longue."],
                  "en": ["A first sentence long enough.", "A second sentence long enough."]}}
    for lg in ("fr", "en"):
        p = pages.construire(d, lg)
        p.caler([3.0, 3.0])
        r = Rendu([p])
        avant, apres = (np.asarray(r.image(p, t).convert("L")) for t in (p.debuts[0] + 0.05, p.duree - 0.1))
        assert apres.shape == (1080, 1920)
        assert (apres > 200).sum() > (avant > 200).sum()      # la craie s'est posée sur l'ardoise
        assert all(e.son is None for e in p.elements if e.anim in ("balayage", "aucun"))   # écriture silencieuse (DEC-123)


def test_definition_au_tableau_hypotheses_reparties():
    d = {"type": "definition", "style": "tableau", "reponse_formule": 2,
         "hypotheses": {"fr": "Soit n individus.\nSoit k modalités.\nFréquence : effectif divisé par n.",
                        "en": "Let n individuals.\nLet k categories.\nFrequency: count divided by n."},
         "formule": r"f_j=\dfrac{n_j}{n}",
         "voix": {lg: ["Une première phrase assez longue.", "Une deuxième phrase assez longue.",
                       "Une troisième phrase assez longue."] for lg in ("fr", "en")}}
    p = pages.construire(d, "fr")
    craies = [e.t[0] for e in p.elements if e.anim == "balayage" and e.t[0] >= 0]
    assert craies[:3] == [0, 0, 1] and craies[3] == 2          # hypothèses sur les répliques 0 et 1, formule en 2
    with pytest.raises(pages.PageInvalide):
        pages.construire({**d, "reponse_formule": 3}, "fr")


def test_trace_avec_crayon():
    from PIL import Image as I, ImageDraw
    from lmec.manga import effets
    im = I.new("RGBA", (200, 120), (0, 0, 0, 0))
    ImageDraw.Draw(im).rectangle([10, 10, 190, 110], fill=(242, 177, 52, 255), outline=(11, 21, 38, 255), width=4)
    s = effets.trace(im, 2.0)
    assert s(0.5).size == s(5.0).size and s(5.0).width > im.width     # toile élargie, le crayon peut dépasser
    d = effets.trace(im, 2.0, deborde=False)
    assert d(0.5).size == im.size


def test_ni_craie_ni_crayon():
    """DEC-123 : l'écriture est silencieuse ; ces deux sons ne reviennent ni par le moteur, ni par une fiche."""
    from lmec.manga import scene
    for nom in ("craie", "crayon"):
        assert not scene.bruitage(nom).any()
        with pytest.raises(pages.PageInvalide, match="bruitage introuvable"):
            pages.construire({"type": "definition", "style": "tableau", "formule": "a=b", "bruitages": [{"nom": nom}],
                              "hypotheses": {"fr": "Soit a.", "en": "Let a."},
                              "voix": {lg: ["Une première phrase assez longue."] * 2 for lg in ("fr", "en")}}, "fr")


def test_jingle_pauses_et_bruitages():
    d = {"type": "scene", "pause_debut": 3.0, "pause_fin": 3.0,
         "bruitages": [{"nom": "jingle", "a": [-1, 0.0], "volume": 2.0}],
         "voix": {"fr": ["Une phrase assez longue ici."], "en": ["A long enough sentence here."]}}
    p = pages.construire(d, "fr")
    p.caler([2.0])
    assert p.debuts[0] == 3.0 and p.duree > 3.0 + 2.0 + 3.0
    assert p.sons == [((-1, 0.0), "jingle", 2.0)]
    d["bruitages"] = [{"nom": "absent"}]
    with pytest.raises(pages.PageInvalide, match="bruitage introuvable"):
        pages.construire(d, "fr")


def test_bouche_et_clignement(tmp_path, monkeypatch):
    import shutil
    from lmec.manga import pages as P
    for nom in ("lina-neutre", "lina-neutre--parle", "lina-neutre--a", "lina-neutre--cligne"):
        src = P.PERSONNAGES / "lina-neutre.png"
        shutil.copy(src, tmp_path / f"{nom}.png")
    from PIL import Image as I
    for v, c in (("parle", (255, 0, 0, 255)), ("a", (0, 255, 0, 255)), ("cligne", (0, 0, 255, 255))):
        im = I.open(tmp_path / f"lina-neutre--{v}.png").convert("RGBA")
        im.paste(c, (0, 0, im.width // 3, im.height // 3))
        im.save(tmp_path / f"lina-neutre--{v}.png")
    monkeypatch.setattr(P, "PERSONNAGES", tmp_path)
    P.perso.cache_clear()
    assert P.variantes("lina-neutre") == ["parle", "a", "cligne"]
    sp = P.vivant("lina-neutre", 300, parle=lambda u: 1.0 <= u <= 3.0)
    coins = {sp(u).getpixel((5, 30))[:3] for u in [1.0 + i / 30 for i in range(60)]}
    assert len(coins) >= 2                                   # la bouche change pendant la réplique
    assert sp(2.8 + 0.0).size == sp(0.0).size
    assert any(sp(u).getpixel((5, 30))[:3] == (0, 0, 255) for u in [i / 30 for i in range(30 * 8)] if not 1.0 <= u <= 3.0)
    P.perso.cache_clear()


# ---------------------------------------------------------------- échantillons (vidéo 2 du Parcours statistique, repris de la branche 5ozrmb)
FICHE_STAT_02 = RACINE / "contenus/fiches/2026-12-manga-stat-02-sources-echantillons-biais.yaml"


def test_types_echantillons_construits_dans_les_deux_langues():
    """Trap board, all-samples demonstration and target (statistics path, video 2)."""
    toutes = yaml.safe_load(FICHE_STAT_02.read_text(encoding="utf-8"))["pages"]
    vus = set()
    for page in toutes:
        if page["type"] not in {"tableau-pieges", "echantillons", "cible"}:
            continue
        plans = [pages.construire(page, lg) for lg in ("fr", "en")]
        assert len(plans[0].repliques) == len(plans[1].repliques)
        for p in plans:
            p.caler([1.0] * len(p.repliques))
            assert Rendu([p]).image(p, p.duree - 0.2).size == (1920, 1080)
        vus.add(page["type"])
    assert vus == {"tableau-pieges", "echantillons", "cible"}


def test_echantillons_calcule_la_moyenne_et_le_biais():
    from lmec.manga.pages_echantillons import _ecart, _pourcent
    assert _pourcent(47.5, "fr") == "47,5 %" and _pourcent(20, "en", 0) == "20%"
    assert _ecart(7.5, "fr") == "+ 7,5" and _ecart(-0.5, "en") == "−0.5"
    with pytest.raises(pages.PageInvalide):
        pages.construire({"type": "echantillons", "unites": [{"nom": "A"}], "taille": 1,
                          "voix": {"fr": ["Une phrase de test ici."], "en": ["One test sentence here."]}}, "fr")


def test_terme_en_couleur_isole_dans_la_formule():
    from lmec import formules
    tex = r"a\times\bar{x}+a^2=\dfrac{\sigma_x\times a}{\sigma_x^2}"
    assert len(formules.rangs_terme(tex, "a")) == 3       # « a » isolé, jamais le a de \\bar
    assert len(formules.rangs_terme(tex, r"\sigma_x")) == 1              # \\sigma_x^2 se déclare en entier
    im, boites = formules.formule_en_couleurs(tex, 50, (255, 255, 255), ((r"\bar{x}", (255, 0, 0)),))
    x0, y0, x1, y1 = boites[r"\bar{x}"][0]
    rouge = [(x, y) for x in range(im.width) for y in range(im.height)
             if im.getpixel((x, y))[3] > 200 and im.getpixel((x, y))[1] < 60]
    assert rouge and all(x0 - 2 <= x <= x1 + 2 and y0 - 2 <= y <= y1 + 2 for x, y in rouge)


def test_demonstration_au_tableau_ecrite_a_la_main():
    """Règle de JG du 24/12/2026 : démonstration à la craie, ligne après ligne, et calcul écrit au crayon."""
    from lmec.manga import effets
    page = {"type": "demonstration", "enonce": {"fr": "On cherche q.", "en": "We look for q."},
            "lignes": [{"tex": "1-e^{-q}=p"}, {"texte": {"fr": "Donc :", "en": "So:"}}, {"tex": "q=-\\ln(1-p)", "encadre": True}],
            "croquis": [{"forme": "axes"}, {"forme": "courbe", "points": [[0, 0], [40, 70], [100, 95]], "couleur": "jaune"},
                        {"forme": "fleche", "de": [40, 70], "vers": [40, 0]}, {"forme": "texte", "texte": "q", "position": [40, 8]}],
            "voix": {"fr": ["Voici la question posée.", "On écrit la fonction de répartition.", "On isole la variable cherchée.",
                            "Et voici le résultat final."],
                     "en": ["Here is the question asked.", "We write the distribution function.", "We isolate the unknown variable.",
                            "And here is the final result."]}}
    for lg in ("fr", "en"):
        p = pages.construire(page, lg)
        p.caler([3.0] * 4)
        ecrits = [e for e in p.elements if e.anim == "aucun" and callable(e.sprite)]
        assert len(ecrits) >= 3 + 1 + 4                    # trois lignes, le cadre, quatre éléments du croquis
        assert [e.t[0] for e in ecrits[:3]] == [1, 2, 3]   # une ligne par réplique, après l'énoncé
    with pytest.raises(pages.PageInvalide):
        pages.construire({**page, "croquis": [{"forme": "triangle"}]}, "fr")
    # Suivi du raisonnement (25/12/2026) : but affiché, acquis, terme en couleur, terme barré, formule en morceaux.
    suivi = {**page, "but": "q", "croquis": [], "termes": [{"tex": "e^{-q}", "couleur": "bleu"}],
             "lignes": [{"tex": "p<1", "deja": True}, {"tex": ["1-e^{-q}", "=p"], "note": "vidéo 9"},
                        {"tex": "e^{-q}=1-p+q-q", "barre": [{"tex": "+q-q", "a": [3, 0.1], "note": "0"}]},
                        {"tex": "q=-\\ln(1-p)", "encadre": True}]}
    p = pages.construire(suivi, "fr")
    p.caler([3.0] * 4)
    ecrits = [e.t[0] for e in p.elements if e.anim == "aucun" and callable(e.sprite)]
    assert ecrits == [1, 1, 2, 3, 3, 3]                      # l'acquis ne s'écrit pas et ne prend pas de réplique
    assert not p.alertes and Rendu([p]).image(p, p.duree - 0.1).size == (1920, 1080)
    with pytest.raises(pages.PageInvalide):                  # terme à barrer absent de la formule
        pages.construire({**suivi, "lignes": [{"tex": "a=b", "barre": [{"tex": "c"}]}]}, "fr")
    calc = {"type": "calcul", "ecriture": "main", "lignes": [{"tex": "1+1=2"}], "resultat": {"tex": "2"},
            "voix": {"fr": ["On additionne les deux nombres.", "Le résultat est bien deux."],
                     "en": ["We add the two numbers.", "The result is indeed two."]}}
    p = pages.construire(calc, "fr")
    ecrits = [e for e in p.elements if e.anim == "aucun" and callable(e.sprite)]
    assert ecrits and all(e.son is None for e in ecrits)      # écrit à la main, sans bruit (DEC-123)
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (200, 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([10, 10, 30, 30], fill=(0, 0, 0, 255))
    d.rectangle([150, 10, 170, 30], fill=(0, 0, 0, 255))
    r = effets.ordre_ecriture(im)
    assert r[20, 20] < r[20, 160]                        # écrit de gauche à droite


def test_signe_fois_entre_expressions():
    """DEC-120 : « E[N] E[X] » est signalé, « E[N] × E[X] », « E[N] · E[X] » (précision du 24/12), « 2x », « 5\\,000 » et « \\,dt » ne le sont pas."""
    from lmec.manga.production import controler_produits
    page = lambda tex: {"pages": [{"type": "calcul", "lignes": [{"tex": tex}]}]}
    assert controler_produits(page(r"E[S]=E[N]\,E[X]"))
    assert controler_produits(page(r"\mathrm{Var}(S)=\left(E[N^{2}]-E[N]^{2}\right)(E[X])^{2}"))
    assert controler_produits(page({"fr": r"P(A)\,P(B)", "en": r"P(A)\,P(B)"}))
    for propre in (r"E[S]=E[N]\times E[X]", r"2\theta^{2}", r"5\,000\times 2", r"\int_{0}^{x}f(t)\,dt",
                   r"0{,}3\,e^{-0{,}3}", r"50\,000\ \text{€}", r"\mathcal{N}\left(n\mu,\,n\sigma^{2}\right)",
                   r"E[X]=2\,000\qquad E[N]=5", r"E[S]=E[N]\cdot E[X]", r"n\cdot p\cdot(1-p)"):
        assert not controler_produits(page(propre)), propre


def test_qcm_calcul_a_droite_des_choix():
    """`taille` agrandit les choix ; `lignes` écrit le calcul de la correction, et refuse de déborder."""
    voix = {l: ["Une phrase de test ici.", "Une autre phrase de test."] for l in ("fr", "en")}
    base = {"type": "qcm", "voix": voix, "enonce": "Question ?", "choix": ["1", "2"], "bonne": 1}
    sans = pages.construire(base, "fr")
    avec = pages.construire({**base, "taille": 56, "lignes": [{"tex": "x=2", "a": [1, 0.1]}]}, "fr")
    assert len(avec.elements) == len(sans.elements) + 1
    with pytest.raises(pages.PageInvalide):
        pages.construire({**base, "choix": ["un choix beaucoup trop long pour laisser une place au calcul à droite", "2"],
                    "taille": 56, "lignes": [{"tex": "x=2"}]}, "fr")
