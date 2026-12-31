"""Validate the course plan and YAML sessions before they reach the site generator.

Run with: python -m tools.validation_contenus
The validator is deliberately additive: it keeps the existing YAML format and
reports malformed structures without rewriting or normalizing course content.
"""
from __future__ import annotations

import math
import re
import sys
from pathlib import Path
from typing import Any

from tools.fiche_reference import verifier_fiche

import yaml

ROOT = Path(__file__).resolve().parents[1]
# One engine, several Labs (one per Actu-Basics path): contenus/<lab>/. The actuarial Lab is the default.
LAB_DEFAUT = "actuariat"
CONTENT_DIR = ROOT / "contenus" / LAB_DEFAUT


def choisir_lab(nom: str) -> Path:
    """Point the validator at contenus/<nom>/ and return that folder."""
    global CONTENT_DIR
    dossier = ROOT / "contenus" / nom
    if not (dossier / "parcours.yaml").is_file():
        raise SystemExit(f"Lab inconnu : {nom} (contenus/{nom}/parcours.yaml absent)")
    CONTENT_DIR = dossier
    return dossier
SESSION_ID = re.compile(r"^[a-z0-9][a-z0-9-]{1,19}/s[0-9]{2}$")
PLAN_ID = re.compile(r"^[a-z0-9][a-z0-9-]{0,39}$")


def _text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _number(value: Any) -> bool:
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def _positive_number(value: Any) -> bool:
    return _number(value) and value > 0


def _unknown_keys(mapping: dict, allowed: set[str], label: str) -> list[str]:
    """Report schema keys that are not recognized at this mapping level."""
    return [
        f"{label}: clé inconnue {key!r}."
        for key in sorted(set(mapping) - allowed)
    ]


def _safe_session_path(session_id: Any) -> Path | None:
    if not isinstance(session_id, str) or not SESSION_ID.fullmatch(session_id):
        return None
    path = (CONTENT_DIR / f"{session_id}.yaml").resolve()
    return path if path.is_relative_to(CONTENT_DIR.resolve()) else None


def _safe_exercise_path(value: Any) -> Path | None:
    if not _text(value) or "\\" in value:
        return None
    relative = Path(value)
    if relative.is_absolute() or ".." in relative.parts or relative.parts[:1] != ("exercices",):
        return None
    path = (ROOT / relative).resolve()
    exercise_root = (ROOT / "exercices").resolve()
    return path if path.is_relative_to(exercise_root) else None



YOUTUBE_ID = re.compile(r"^[A-Za-z0-9_-]{11}$")
SORTIE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}[+-]\d{2}:\d{2}$")


def _verifier_ressources(ressources: Any, label: str) -> list[str]:
    """Links to other Actu-Basics resources (full lesson, sheet, workbook): HTTPS only, FR title and URL required."""
    if ressources is None:
        return []
    if not isinstance(ressources, list) or not ressources:
        return [f"{label}: doit être une liste non vide."]
    errors: list[str] = []
    for k, r in enumerate(ressources, 1):
        lab = f"{label} {k}"
        if not isinstance(r, dict):
            errors.append(f"{lab}: doit être un objet.")
            continue
        errors.extend(_unknown_keys(r, {"titre", "en", "url", "url_en"}, lab))
        for key in ("titre", "url"):
            if not _text(r.get(key)):
                errors.append(f"{lab}: « {key} » est requis.")
        for key in ("url", "url_en"):
            if key in r and not (isinstance(r[key], str) and r[key].startswith("https://")):
                errors.append(f"{lab}: « {key} » doit commencer par https://.")
    return errors


FIGURES_DIR = Path(__file__).resolve().parents[1] / "site" / "assets" / "figures"


COURT_URL = re.compile(r"^https://(www\.tiktok\.com/@actu[._]basics[._a-z]*/video/[0-9]{8,25}|www\.youtube\.com/shorts/[A-Za-z0-9_-]{11})$")


def _verifier_courts(courts: Any, label: str) -> list[str]:
    """Shorts already online (DEC-098): plain links in the « Format court » zone of a module, one per language."""
    if courts is None:
        return []
    if not isinstance(courts, list) or not courts:
        return [f"{label}: doit être une liste non vide."]
    errors: list[str] = []
    for k, c in enumerate(courts, 1):
        lab = f"{label} {k}"
        if not isinstance(c, dict):
            errors.append(f"{lab}: doit être un objet.")
            continue
        errors.extend(_unknown_keys(c, {"plateforme", "langue", "url", "titre", "date"}, lab))
        if c.get("plateforme") not in ("tiktok", "youtube"):
            errors.append(f"{lab}: « plateforme » vaut tiktok ou youtube.")
        if c.get("langue") not in ("fr", "en"):
            errors.append(f"{lab}: « langue » vaut fr ou en.")
        if not _text(c.get("titre")):
            errors.append(f"{lab}: « titre » est requis.")
        if not isinstance(c.get("url"), str) or COURT_URL.fullmatch(c["url"]) is None:
            errors.append(f"{lab}: « url » doit être le lien d'une vidéo TikTok Actu-Basics ou d'un Short YouTube.")
    return errors


def _verifier_animations(animations: Any, label: str) -> list[str]:
    """Interactive figures of a module (JG, 27/12/2026): one page each, built from site/assets/figures/<figure>.js."""
    if animations is None:
        return []
    if not isinstance(animations, list) or not animations:
        return [f"{label}: doit être une liste non vide."]
    errors: list[str] = []
    vus: set[str] = set()
    for k, a in enumerate(animations, 1):
        lab = f"{label} {k}"
        if not isinstance(a, dict):
            errors.append(f"{lab}: doit être un objet.")
            continue
        errors.extend(_unknown_keys(a, {"id", "figure", "titre", "en", "accroche", "accroche_en"}, lab))
        for key in ("id", "figure", "titre", "en", "accroche", "accroche_en"):
            if not _text(a.get(key)):
                errors.append(f"{lab}: « {key} » est requis.")
        ident, figure = a.get("id"), a.get("figure")
        if _text(ident) and (PLAN_ID.fullmatch(ident) is None or ident in vus):
            errors.append(f"{lab}: « id » doit être un segment de chemin sûr et unique dans le module.")
        vus.add(ident)
        if _text(figure) and (PLAN_ID.fullmatch(figure) is None or not (FIGURES_DIR / f"{figure}.js").is_file()):
            errors.append(f"{lab}: la figure {figure}.js est absente de site/assets/figures/.")
    return errors


def _fichiers_externes(dossier: Path) -> dict:
    """Workbooks copied at build time from another Actu-Basics repository (fichiers/sources.yaml), never versioned here."""
    source = dossier / "sources.yaml"
    if not source.is_file():
        return {}
    return (yaml.safe_load(source.read_text(encoding="utf-8")) or {}).get("fichiers") or {}


def _verifier_fichiers(fichiers: Any, label: str) -> list[str]:
    """Files of the path served by the site itself (contenus/<lab>/fichiers/): a title and a file name that exists."""
    if fichiers is None:
        return []
    if not isinstance(fichiers, list) or not fichiers:
        return [f"{label}: doit être une liste non vide."]
    errors: list[str] = []
    dossier = CONTENT_DIR / "fichiers"
    for k, f in enumerate(fichiers, 1):
        lab = f"{label} {k}"
        if not isinstance(f, dict):
            errors.append(f"{lab}: doit être un objet.")
            continue
        errors.extend(_unknown_keys(f, {"titre", "en", "fichier", "fichier_en"}, lab))
        if not _text(f.get("titre")):
            errors.append(f"{lab}: « titre » est requis.")
        for key in ("fichier", "fichier_en"):
            nom = f.get(key)
            if key == "fichier_en" and nom is None:
                continue
            if not (isinstance(nom, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*\.(xlsx|csv|pdf|bas)", nom)):
                errors.append(f"{lab}: « {key} » doit être un nom de fichier .xlsx, .csv, .pdf ou .bas.")
            elif not ((dossier / nom).is_file() or nom in _fichiers_externes(dossier)):
                errors.append(f"{lab}: {nom} est absent de fichiers/ et de fichiers/sources.yaml.")
    return errors


def _verifier_videos(videos: Any, label: str) -> list[str]:
    """Actu-Basics videos: an 11-character YouTube id, a language and a title.

    « sortie » (optional) is the scheduled YouTube release, ISO 8601 with its UTC offset
    (2026-12-25T10:00:00+01:00): before it the site announces the date instead of the player.
    """
    if videos is None:
        return []
    if not isinstance(videos, list) or not videos:
        return [f"{label}: « videos » doit être une liste non vide."]
    errors: list[str] = []
    for index, video in enumerate(videos, 1):
        item = f"{label}[{index}]"
        if not isinstance(video, dict):
            errors.append(f"{item}: la vidéo doit être un objet YAML.")
            continue
        errors.extend(_unknown_keys(video, {"id", "langue", "titre", "duree", "sortie"}, item))
        if not isinstance(video.get("id"), str) or not YOUTUBE_ID.fullmatch(video["id"]):
            errors.append(f"{item}: « id » doit être un identifiant YouTube de 11 caractères.")
        if video.get("langue") not in {"fr", "en"}:
            errors.append(f"{item}: « langue » doit valoir fr ou en.")
        if not _text(video.get("titre")):
            errors.append(f"{item}: « titre » doit être un texte non vide.")
        if "duree" in video and not _text(video.get("duree")):
            errors.append(f"{item}: « duree » doit être un texte comme 6:42.")
        if "sortie" in video and not (isinstance(video["sortie"], str) and SORTIE.fullmatch(video["sortie"])):
            errors.append(f"{item}: « sortie » doit être une date ISO avec fuseau, comme 2026-12-25T10:00:00+01:00.")
    return errors


# Fields whose meaning is not linguistic and must remain in the French source.
# "formule" is the sole exception: only its \text{...} labels may be translated.
NON_TRADUISIBLES = {
    "id", "module", "en", "actu_basics", "type", "minutes", "duree", "table", "taux",
    "reponse", "valeur", "tolerance", "cle", "expr", "fichier", "interactif", "signature",
    "url", "cartes", "statut", "formule", "media", "niveau", "outils",
    "terme_fr", "terme_en", "cible",
}
LANGUES_MEDIA = ("fr", "en")
# Video files served from site/assets/ (Actu-Basics videos, on the site until they are published on YouTube).
MEDIA_PATH = re.compile(r"^videos/[a-z0-9][a-z0-9-]*\.(mp4|vtt)$")
ASSETS_DIR = ROOT / "site" / "assets"


def _nombres_texte(texte: str, langue: str) -> list[str]:
    """Extract numeric tokens while normalizing French/English separators.

    Signs, exponents, percentages and per-mille units remain part of each token.
    """
    value = texte.replace("{,}", ",")
    value = re.sub(r"\\,\s*(?=\\?[%‰])", " ", value)
    value = re.sub(r"(?<=\d)(?:\\,|\\ |\u202f|\u00a0| )(?=\d{3}\b)", "", value)
    if langue == "fr":
        value = re.sub(r"(?<=\d),(?=\d)", ".", value)
    else:
        value = re.sub(r"(?<=\d),(?=\d{3}\b)", "", value)
    pattern = r"(?:(?<![\d.])[+\-−])?(?<![\d.])\d+(?:\.\d+)?(?:[eE][+\-−]?\d+)?(?:\s*\\?[%‰])?"
    return sorted(
        token.replace("−", "-").replace(" ", "").replace(r"\%", "%")
        for token in re.findall(pattern, value)
    )


def _formule_sans_libelles(formule: str) -> str:
    """Blank translatable LaTeX text labels while preserving mathematical structure."""
    # Interval separator: [0 ; 10[ in French, [0, 10[ in English (as in the English video).
    formule = re.sub(r"([\[\]][\w.]+) ?[;,] ?([\w.]+[\[\]])", r"\1 ; \2", formule)
    return re.sub(r"\\text\{[^{}]*\}", r"\\text{}", formule)


CODE_TRADUISIBLE = {"depart", "python"}


def _defs(code: str) -> list[str]:
    return [ligne.strip() for ligne in code.splitlines() if ligne.strip().startswith("def ")]


def fusionner_overlay(base: Any, overlay: Any, chemin: str = "séance") -> Any:
    """Merge a sparse English overlay after enforcing its structural contract."""
    if isinstance(overlay, dict):
        if not isinstance(base, dict):
            raise ValueError(f"{chemin} : structure différente du français")
        merged = dict(base)
        for key, value in overlay.items():
            if key not in base:
                raise ValueError(f"{chemin}.{key} : clé absente du français")
            if key in NON_TRADUISIBLES and key != "formule":
                raise ValueError(f"{chemin}.{key} : ce champ reste dans le fichier français")
            if key in CODE_TRADUISIBLE:
                # Python may translate its comments and docstrings, never its definitions.
                if not isinstance(base[key], str) or not isinstance(value, str) or _defs(value) != _defs(base[key]):
                    raise ValueError(f"{chemin}.{key} : le code traduit doit garder les mêmes lignes « def »")
            if key == "formule":
                if not isinstance(base[key], str) or not isinstance(value, str):
                    raise ValueError(f"{chemin}.{key} : la formule doit rester un texte")
                if _formule_sans_libelles(value) != _formule_sans_libelles(base[key]):
                    raise ValueError(f"{chemin}.{key} : une formule ne peut changer que ses \\text{{…}}")
                merged[key] = value
            else:
                merged[key] = fusionner_overlay(base[key], value, f"{chemin}.{key}")
        return merged
    if isinstance(overlay, list):
        if not isinstance(base, list):
            raise ValueError(f"{chemin} : type différent du français")
        if len(base) != len(overlay):
            raise ValueError(f"{chemin} : liste de longueur différente du français")
        return [
            fusionner_overlay(original, translated, f"{chemin}[{index}]")
            for index, (original, translated) in enumerate(zip(base, overlay))
        ]
    if type(overlay) is not type(base):
        raise ValueError(f"{chemin} : type différent du français")
    if isinstance(overlay, str):
        if base.strip() and not overlay.strip():
            raise ValueError(f"{chemin} : texte vide")
        if _nombres_texte(overlay, "en") != _nombres_texte(base, "fr"):
            raise ValueError(
                f"{chemin} : chiffres différents du français "
                f"({_nombres_texte(base, 'fr')} ≠ {_nombres_texte(overlay, 'en')})"
            )
    return overlay


def _contient_texte_a_traduire(value: Any) -> bool:
    if isinstance(value, dict):
        return any(
            _contient_texte_a_traduire(child)
            for key, child in value.items()
            if key not in NON_TRADUISIBLES
        )
    if isinstance(value, list):
        return any(_contient_texte_a_traduire(child) for child in value)
    if isinstance(value, str):
        without_markup = re.sub(r"\$[^$]*\$|<[^>]+>", "", value)
        return bool(re.search(r"[a-zà-ÿ]{4,}", without_markup))
    return False


def verifier_overlay_traduction(
    session: Any, overlay: Any, *, session_id: str = "<inconnue>"
) -> list[str]:
    """Validate an English overlay and report translatable French text it omits."""
    if not isinstance(overlay, dict):
        return [f"{session_id} : l'overlay anglais doit être un objet YAML (mapping)."]
    try:
        fusionner_overlay(session, overlay, session_id)
    except (TypeError, ValueError) as exc:
        return [str(exc)]

    missing: list[str] = []

    def inspect(original: Any, translated: Any, path: str) -> None:
        if isinstance(original, dict):
            if not isinstance(translated, dict):
                if _contient_texte_a_traduire(original):
                    missing.append(path)
                return
            for key, value in original.items():
                if key in NON_TRADUISIBLES:
                    continue
                if key in CODE_TRADUISIBLE and key not in translated and "def " in str(value) \
                        and not re.search(r"[àâçéèêëîïôûùü]", str(value)):
                    continue  # Code written in English may stay as it is on the English page.
                if key not in translated:
                    if _contient_texte_a_traduire(value):
                        missing.append(f"{path}.{key}")
                else:
                    inspect(value, translated[key], f"{path}.{key}")
        elif isinstance(original, list):
            if not isinstance(translated, list) or len(original) != len(translated):
                return  # The structural error is already reported by fusionner_overlay.
            for index, (left, right) in enumerate(zip(original, translated)):
                inspect(left, right, f"{path}[{index}]")

    inspect(session, overlay, session_id)
    return [f"{path} : texte non traduit" for path in missing]

def _verifier_media(media: Any, label: str) -> list[str]:
    """Video files of a « video » step: one MP4 (and optional WebVTT subtitles) per language, under site/assets/videos/."""
    if not isinstance(media, dict) or set(media) != set(LANGUES_MEDIA):
        return [f"{label}: « media » doit donner une vidéo par langue ({', '.join(LANGUES_MEDIA)})."]
    errors: list[str] = []
    for langue in LANGUES_MEDIA:
        item, where = media[langue], f"{label}, media.{langue}"
        if not isinstance(item, dict) or "src" not in item:
            errors.append(f"{where}: « src » est requis.")
            continue
        errors.extend(_unknown_keys(item, {"src", "sous_titres"}, where))
        for key, ext in (("src", ".mp4"), ("sous_titres", ".vtt")):
            if key not in item:
                continue
            value = item[key]
            if not isinstance(value, str) or not MEDIA_PATH.match(value) or not value.endswith(ext):
                errors.append(f"{where}: « {key} » doit être un chemin videos/<nom>{ext} relatif à site/assets/.")
            elif not (ASSETS_DIR / value).is_file():
                errors.append(f"{where}: fichier introuvable site/assets/{value}.")
    return errors


def verifier_seance(session: Any, *, session_id: str = "<inconnue>") -> list[str]:
    """Return all structural errors found in one session mapping."""
    errors: list[str] = []
    if not isinstance(session, dict):
        return [f"{session_id}: la séance doit être un objet YAML (mapping)."]

    errors.extend(_unknown_keys(
        session,
        {"id", "module", "titre", "en", "duree", "taux", "table", "actu_basics", "etapes", "fiche"},
        session_id,
    ))
    if "fiche" in session:
        errors.extend(verifier_fiche(session["fiche"], session_id=session_id))
    table = session.get("table")
    if table is not None:
        if not isinstance(table, dict):
            errors.append(f"{session_id}: « table » doit être un objet YAML.")
        else:
            errors.extend(_unknown_keys(table, {"nom", "k", "s", "g", "c", "omega"}, f"{session_id}.table"))
    actu_basics = session.get("actu_basics")
    if actu_basics is not None:
        if not isinstance(actu_basics, dict):
            errors.append(f"{session_id}: « actu_basics » doit être un objet YAML.")
        else:
            errors.extend(_unknown_keys(
                actu_basics, {"episode", "statut", "accroche_fr", "accroche_en", "videos"}, f"{session_id}.actu_basics"
            ))
            errors.extend(_verifier_videos(actu_basics.get("videos"), f"{session_id}.actu_basics.videos"))

    for key in ("id", "module", "titre", "en", "duree", "etapes"):
        if key not in session:
            errors.append(f"{session_id}: champ requis manquant « {key} ».")

    if not _text(session.get("id")):
        errors.append(f"{session_id}: « id » doit être un texte non vide.")
    elif SESSION_ID.fullmatch(session["id"]) is None:
        errors.append(f"{session_id}: « id » doit suivre le format domaine/seance.")
    if not _text(session.get("module")):
        errors.append(f"{session_id}: « module » doit être un texte non vide.")
    elif _text(session.get("id")) and session["id"].split("/", 1)[0] != session["module"]:
        errors.append(f"{session_id}: « module » ne correspond pas au préfixe de « id ».")
    for key in ("titre", "en"):
        if not _text(session.get(key)):
            errors.append(f"{session_id}: « {key} » doit être un texte non vide.")
    if not _positive_number(session.get("duree")):
        errors.append(f"{session_id}: « duree » doit être un nombre strictement positif.")

    steps = session.get("etapes")
    if not isinstance(steps, list) or not steps:
        errors.append(f"{session_id}: « etapes » doit être une liste non vide.")
        return errors

    for index, step in enumerate(steps, 1):
        label = f"{session_id}, étape {index}"
        if not isinstance(step, dict):
            errors.append(f"{label}: chaque étape doit être un objet YAML.")
            continue

        step_type = step.get("type")
        if not isinstance(step_type, str) or step_type not in {"video", "rappel", "quiz", "calcul", "code", "vocabulaire"}:
            errors.append(f"{label}: type d'étape inconnu {step_type!r}.")
            continue
        step_keys = {
            "video": {"type", "titre", "minutes", "texte", "media"},
            "rappel": {"type", "titre", "minutes", "blocs"},
            "quiz": {"type", "titre", "minutes", "intro", "questions"},
            "calcul": {"type", "titre", "minutes", "intro", "donnees", "champs", "solution"},
            "code": {"type", "titre", "minutes", "intro", "fichier", "depart", "tests",
                     "enonce", "fonctions", "exemple", "indices", "solution"},
            "vocabulaire": {"type", "titre", "minutes", "intro", "cartes"},
        }[step_type]
        errors.extend(_unknown_keys(step, step_keys, label))
        if not _text(step.get("titre")):
            errors.append(f"{label}: « titre » doit être un texte non vide.")
        if not _positive_number(step.get("minutes")):
            errors.append(f"{label}: « minutes » doit être un nombre strictement positif.")

        if step_type == "video":
            if not _text(step.get("texte")):
                errors.append(f"{label}: « texte » est requis pour une vidéo.")
            if "media" in step:
                errors.extend(_verifier_media(step["media"], label))

        elif step_type == "rappel":
            blocks = step.get("blocs")
            if not isinstance(blocks, list) or not blocks:
                errors.append(f"{label}: « blocs » doit être une liste non vide.")
                continue
            for block_index, block in enumerate(blocks, 1):
                block_label = f"{label}, bloc {block_index}"
                if not isinstance(block, dict):
                    errors.append(f"{block_label}: le bloc doit être un objet YAML.")
                    continue
                errors.extend(_unknown_keys(
                    block, {"p", "formule", "note", "interactif", "sources"}, block_label
                ))
                recognized = {"p", "formule", "note", "interactif", "sources"}
                if not recognized.intersection(block):
                    errors.append(f"{block_label}: aucun champ de contenu reconnu.")
                for key in ("p", "formule", "note", "interactif"):
                    if key in block and not _text(block[key]):
                        errors.append(f"{block_label}: « {key} » doit être un texte non vide.")
                if "sources" in block:
                    sources = block["sources"]
                    if not isinstance(sources, list):
                        errors.append(f"{block_label}: « sources » doit être une liste.")
                    else:
                        for source_index, source in enumerate(sources, 1):
                            source_label = f"{block_label}, source {source_index}"
                            if not isinstance(source, dict):
                                errors.append(f"{source_label}: la source doit être un objet YAML.")
                                continue
                            errors.extend(_unknown_keys(source, {"titre", "detail", "url"}, source_label))
                            if not _text(source.get("titre")) or not _text(source.get("detail")):
                                errors.append(f"{source_label}: « titre » et « detail » sont requis.")
                            elif "url" in source and not _text(source["url"]):
                                errors.append(f"{source_label}: « url » doit être un texte non vide.")

        elif step_type == "quiz":
            if not _text(step.get("intro")):
                errors.append(f"{label}: « intro » est requis pour un quiz.")
            questions = step.get("questions")
            if not isinstance(questions, list) or not questions:
                errors.append(f"{label}: « questions » doit être une liste non vide.")
                continue
            for question_index, question in enumerate(questions, 1):
                question_label = f"{label}, question {question_index}"
                if not isinstance(question, dict):
                    errors.append(f"{question_label}: la question doit être un objet YAML.")
                    continue
                errors.extend(_unknown_keys(question, {"q", "options", "reponse", "pourquoi"}, question_label))
                if not _text(question.get("q")):
                    errors.append(f"{question_label}: « q » doit être un texte non vide.")
                options = question.get("options")
                if not isinstance(options, list) or len(options) < 2 or not all(_text(option) for option in options):
                    errors.append(f"{question_label}: « options » doit contenir au moins deux textes non vides.")
                answer = question.get("reponse")
                if not isinstance(answer, int) or isinstance(answer, bool) or not isinstance(options, list) or not 0 <= answer < len(options):
                    errors.append(f"{question_label}: « reponse » doit désigner un index d'option existant.")
                explanation = question.get("pourquoi")
                if not isinstance(explanation, dict) or not all(_text(explanation.get(key)) for key in ("rappel", "formule", "exemple")):
                    errors.append(f"{question_label}: « pourquoi » doit contenir rappel, formule et exemple.")
                else:
                    errors.extend(_unknown_keys(
                        explanation, {"rappel", "formule", "exemple", "piege"}, f"{question_label}.pourquoi"
                    ))

        elif step_type == "calcul":
            if not _text(step.get("intro")):
                errors.append(f"{label}: « intro » est requis pour un calcul.")
            data = step.get("donnees")
            if not isinstance(data, dict):
                errors.append(f"{label}: « donnees » doit être un objet YAML.")
            else:
                errors.extend(_unknown_keys(data, {"entetes", "lignes"}, f"{label}.donnees"))
                headers, rows = data.get("entetes"), data.get("lignes")
                if not isinstance(headers, list) or not headers or not all(_text(item) for item in headers):
                    errors.append(f"{label}: « donnees.entetes » doit être une liste de textes non vides.")
                if not isinstance(rows, list) or not rows:
                    errors.append(f"{label}: « donnees.lignes » doit être une liste non vide.")
                elif isinstance(headers, list):
                    for row_index, row in enumerate(rows, 1):
                        if not isinstance(row, list) or len(row) != len(headers):
                            errors.append(f"{label}: la ligne {row_index} doit avoir autant de cellules que d'en-têtes.")
            fields = step.get("champs")
            if not isinstance(fields, list) or not fields:
                errors.append(f"{label}: « champs » doit être une liste non vide.")
            else:
                seen_keys: set[str] = set()
                for field_index, field in enumerate(fields, 1):
                    field_label = f"{label}, champ {field_index}"
                    if not isinstance(field, dict):
                        errors.append(f"{field_label}: le champ doit être un objet YAML.")
                        continue
                    errors.extend(_unknown_keys(
                        field, {"cle", "libelle", "valeur", "tolerance"}, field_label
                    ))
                    key = field.get("cle")
                    if not _text(key) or key in seen_keys:
                        errors.append(f"{field_label}: « cle » doit être un texte non vide et unique.")
                    else:
                        seen_keys.add(key)
                    if not _text(field.get("libelle")):
                        errors.append(f"{field_label}: « libelle » doit être un texte non vide.")
                    if not _number(field.get("valeur")):
                        errors.append(f"{field_label}: « valeur » doit être un nombre fini.")
                    tolerance = field.get("tolerance")
                    if not _number(tolerance) or tolerance < 0:
                        errors.append(f"{field_label}: « tolerance » doit être un nombre fini positif ou nul.")
            if not _text(step.get("solution")):
                errors.append(f"{label}: « solution » doit être un texte non vide.")

        elif step_type == "code":
            if not _text(step.get("intro")):
                errors.append(f"{label}: « intro » est requis pour un exercice de code.")
            if not _text(step.get("depart")):
                errors.append(f"{label}: « depart » doit être un texte non vide.")
            exercise = _safe_exercise_path(step.get("fichier"))
            if exercise is None:
                errors.append(f"{label}: « fichier » doit être un chemin relatif sûr sous exercices/.")
            elif not exercise.is_file():
                errors.append(f"{label}: fichier d'exercice introuvable : {step['fichier']!r}.")
            errors.extend(_verifier_code_guide(step, label))
            tests = step.get("tests")
            if not isinstance(tests, list) or not tests:
                errors.append(f"{label}: « tests » doit être une liste non vide.")
            else:
                for test_index, test in enumerate(tests, 1):
                    test_label = f"{label}, test {test_index}"
                    if not isinstance(test, dict):
                        errors.append(f"{test_label}: le test doit être un objet YAML.")
                        continue
                    errors.extend(_unknown_keys(test, {"nom", "expr"}, test_label))
                    if not _text(test.get("nom")) or not _text(test.get("expr")):
                        errors.append(f"{test_label}: « nom » et « expr » sont requis.")

        elif step_type == "vocabulaire":
            if not _text(step.get("intro")):
                errors.append(f"{label}: « intro » est requis pour le vocabulaire.")
            cards = step.get("cartes")
            if not isinstance(cards, list) or not cards:
                errors.append(f"{label}: « cartes » doit être une liste non vide.")
            else:
                for card_index, card in enumerate(cards, 1):
                    if not isinstance(card, list) or len(card) != 3 or not all(_text(item) for item in card):
                        errors.append(f"{label}, carte {card_index}: trois textes non vides sont requis.")

    return errors


def verifier_parcours(plan: Any) -> list[str]:
    """Validate domain/module identifiers and every plan-to-session reference."""
    errors: list[str] = []
    if not isinstance(plan, dict):
        return ["parcours.yaml: la racine doit être un objet YAML."]
    errors.extend(_unknown_keys(plan, {"titre", "sous_titre", "sous_titre_en", "domaines", "lab"}, "parcours.yaml"))
    for key in ("titre", "sous_titre", "sous_titre_en", "domaines"):
        if key not in plan:
            errors.append(f"parcours.yaml: champ requis manquant « {key} ».")
    for key in ("titre", "sous_titre"):
        if not _text(plan.get(key)):
            errors.append(f"parcours.yaml: « {key} » doit être un texte non vide.")

    domains = plan.get("domaines")
    if not isinstance(domains, list) or not domains:
        return errors + ["parcours.yaml: « domaines » doit être une liste non vide."]

    domain_ids: set[str] = set()
    module_ids: set[str] = set()
    session_ids: set[str] = set()
    for domain_index, domain in enumerate(domains, 1):
        label = f"parcours.yaml, domaine {domain_index}"
        if not isinstance(domain, dict):
            errors.append(f"{label}: le domaine doit être un objet YAML.")
            continue
        errors.extend(_unknown_keys(
            domain, {"id", "titre", "en", "accroche", "accroche_en", "modules"}, label
        ))
        domain_id = domain.get("id")
        if not _text(domain_id) or domain_id in domain_ids:
            errors.append(f"{label}: « id » doit être un texte non vide et unique.")
        else:
            domain_ids.add(domain_id)
        if _text(domain_id) and PLAN_ID.fullmatch(domain_id) is None:
            errors.append(f"{label}: identifiant de domaine invalide pour un segment de chemin sûr.")
        for key in ("titre", "en", "accroche", "accroche_en"):
            if not _text(domain.get(key)):
                errors.append(f"{label}: « {key} » doit être un texte non vide.")
        modules = domain.get("modules")
        if not isinstance(modules, list):
            errors.append(f"{label}: « modules » doit être une liste.")
            continue
        for module_index, module in enumerate(modules, 1):
            module_label = f"{label}, module {module_index}"
            if not isinstance(module, dict):
                errors.append(f"{module_label}: le module doit être un objet YAML.")
                continue
            errors.extend(_unknown_keys(module, {"id", "titre", "en", "seances", "videos_intro", "ressources", "fichiers", "animations", "courts"}, module_label))
            errors.extend(_verifier_courts(module.get("courts"), f"{module_label}, courts"))
            errors.extend(_verifier_animations(module.get("animations"), f"{module_label}, animations"))
            errors.extend(_verifier_fichiers(module.get("fichiers"), f"{module_label}, fichiers"))
            errors.extend(_verifier_videos(module.get("videos_intro"), f"{module_label}, videos_intro"))
            errors.extend(_verifier_ressources(module.get("ressources"), f"{module_label}, ressources"))
            module_id = module.get("id")
            if not _text(module_id) or module_id in module_ids:
                errors.append(f"{module_label}: « id » doit être un texte non vide et unique.")
            else:
                module_ids.add(module_id)
            if _text(module_id) and PLAN_ID.fullmatch(module_id) is None:
                errors.append(f"{module_label}: identifiant de module invalide pour un segment de chemin sûr.")
            for key in ("titre", "en"):
                if not _text(module.get(key)):
                    errors.append(f"{module_label}: « {key} » doit être un texte non vide.")
            session_refs = module.get("seances", [])
            if not isinstance(session_refs, list):
                errors.append(f"{module_label}: « seances » doit être une liste.")
                continue
            for session_id in session_refs:
                if not isinstance(session_id, str) or session_id in session_ids:
                    errors.append(f"{module_label}: référence de séance invalide ou dupliquée {session_id!r}.")
                    continue
                session_ids.add(session_id)
                path = _safe_session_path(session_id)
                if path is None:
                    errors.append(f"{module_label}: chemin de séance invalide {session_id!r}.")
                    continue
                if not path.is_file():
                    errors.append(f"{module_label}: fichier de séance introuvable {session_id!r}.")
                    continue
                try:
                    session = yaml.safe_load(path.read_text(encoding="utf-8"))
                except (OSError, yaml.YAMLError) as exc:
                    errors.append(f"{session_id}: impossible de lire le YAML ({exc}).")
                    continue
                errors.extend(verifier_seance(session, session_id=session_id))
                if isinstance(session, dict):
                    if session.get("id") != session_id:
                        errors.append(f"{session_id}: l'« id » du fichier ne correspond pas à sa référence dans le plan.")
                    if session.get("module") != module_id:
                        errors.append(f"{session_id}: le module de la séance ne correspond pas au module du plan.")
                    # The English layer is optional for French-only deployments. Once the
                    # contents/en directory exists, every referenced session must have an overlay.
                    english_path = CONTENT_DIR / "en" / f"{session_id}.yaml"
                    if (CONTENT_DIR / "en").is_dir():
                        if not english_path.is_file():
                            errors.append(
                                f"{session_id}: traduction anglaise manquante "
                                f"(contenus/en/{session_id}.yaml)."
                            )
                        else:
                            try:
                                overlay = yaml.safe_load(english_path.read_text(encoding="utf-8"))
                            except (OSError, yaml.YAMLError) as exc:
                                errors.append(f"{session_id}: impossible de lire l'overlay anglais ({exc}).")
                            else:
                                errors.extend(
                                    verifier_overlay_traduction(session, overlay, session_id=session_id)
                                )

    return errors


def verifier_depot() -> list[str]:
    """Validate the course plan and all sessions referenced by it."""
    plan_path = CONTENT_DIR / "parcours.yaml"
    try:
        plan = yaml.safe_load(plan_path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as exc:
        return [f"parcours.yaml: impossible de lire le YAML ({exc})."]
    return verifier_parcours(plan)


def main() -> int:
    errors = verifier_depot()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Course plan and referenced sessions are structurally valid.")
    return 0


def _verifier_code_guide(step: dict, label: str) -> list[str]:
    """Optional beginner frame of a code step: statement, functions, worked example, hints, solution."""
    errors: list[str] = []
    if "enonce" in step:
        blocs = step["enonce"]
        if not isinstance(blocs, list) or not blocs:
            errors.append(f"{label}: « enonce » doit être une liste non vide de blocs.")
        else:
            for k, b in enumerate(blocs, 1):
                if not isinstance(b, dict) or len(b) != 1 or next(iter(b)) not in {"p", "note", "formule", "donnees"}:
                    errors.append(f"{label}, énoncé {k}: un bloc p, note, formule ou donnees est attendu.")
                elif "donnees" in b:
                    d = b["donnees"]
                    if not (isinstance(d, dict) and isinstance(d.get("entetes"), list) and isinstance(d.get("lignes"), list)
                            and all(_text(h) for h in d["entetes"])
                            and all(isinstance(r, list) and len(r) == len(d["entetes"]) for r in d["lignes"])):
                        errors.append(f"{label}, énoncé {k}: tableau « donnees » mal formé.")
    if "fonctions" in step:
        fns = step["fonctions"]
        if not isinstance(fns, list) or not fns:
            errors.append(f"{label}: « fonctions » doit être une liste non vide.")
        else:
            defs = [l.strip() for l in str(step.get("depart", "")).splitlines() if l.strip().startswith("def ")]
            for k, f in enumerate(fns, 1):
                if not isinstance(f, dict):
                    errors.append(f"{label}, fonction {k}: un objet est attendu.")
                    continue
                errors.extend(_unknown_keys(f, {"signature", "role", "recoit", "renvoie", "exemple"}, f"{label}, fonction {k}"))
                if not all(_text(f.get(x)) for x in ("signature", "role", "recoit", "renvoie")):
                    errors.append(f"{label}, fonction {k}: signature, role, recoit et renvoie sont requis.")
                elif f"def {f['signature']}:" not in defs:
                    errors.append(f"{label}, fonction {k}: « {f['signature']} » n'est pas une fonction du code de départ.")
    for cle in ("exemple", "solution"):
        if cle in step:
            x = step[cle]
            if not isinstance(x, dict) or not _text(x.get("python")) or not isinstance(x.get("explication"), list) \
                    or not x["explication"] or not all(_text(t) for t in x["explication"]):
                errors.append(f"{label}: « {cle} » doit contenir « python » et une liste « explication ».")
            else:
                errors.extend(_unknown_keys(x, {"texte", "python", "explication"}, f"{label}, {cle}"))
    if "indices" in step:
        ind = step["indices"]
        if not isinstance(ind, list) or not ind or not all(_text(t) for t in ind):
            errors.append(f"{label}: « indices » doit être une liste non vide de textes.")
    return errors


if __name__ == "__main__":
    raise SystemExit(main())
