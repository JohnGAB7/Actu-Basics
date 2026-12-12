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
