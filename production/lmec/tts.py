"""Synthèse vocale : fournisseurs interchangeables.

Chaque fournisseur transforme UNE phrase en un fichier WAV. Le reste de la chaîne
(découpage, durées, sous-titres, montage) ne dépend pas du fournisseur.

Fournisseurs :
  kokoro      local, gratuit, hors ligne (paquet `kokoro-onnx` + modèle Kokoro-82M téléchargé) ;
              voix des vidéos rendues avant le 28/11/2026, Piper en secours (voir docs/voice-licenses.md)
  piper       local, gratuit, hors ligne (paquet `piper-tts` + modèle de voix téléchargé)
  chatterbox  local, gratuit (Chatterbox Multilingual V3, licence MIT), dans son propre environnement
              Python (LMEC_CHATTERBOX_PYTHON) ; timbre calqué sur un extrait Kokoro ; aucun secours.
              Voix retenue par JG en français (28/11/2026) puis en anglais (29/11/2026).
  openai      API OpenAI (clé OPENAI_API_KEY), payant à l'usage
  elevenlabs  API ElevenLabs (clé ELEVENLABS_API_KEY), abonnement
  manuel      fichiers enregistrés à la main (un par scène)
  test        bip de synthèse pour les tests automatiques ; JAMAIS publiable

Aucune clé n'est lue ailleurs que dans les variables d'environnement.

Garde-fou de gratuité : avec `gratuit_uniquement: true` dans tts.yaml (réglage par défaut), un
fournisseur payant est refusé dès sa création, et toute requête vers une API payante est bloquée
avant de partir. Seuls les fournisseurs locaux restent possibles.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import shutil
import struct
import subprocess
import urllib.error
import urllib.request
import wave
from pathlib import Path

RACINE_PRODUCTION = Path(__file__).resolve().parent.parent
DOSSIER_VOIX = Path(os.environ.get("LMEC_DOSSIER_VOIX", RACINE_PRODUCTION / "voix"))
DELAI_API_S = 60
# À incrémenter si le format des fichiers du cache change (invalide tout le cache).
VERSION_CACHE = 1


class ErreurTTS(Exception):
    """La narration n'a pas pu être produite (configuration, réseau, quota…)."""


def charger_env(chemin: Path) -> None:
    """Lit un fichier .env local (jamais versionné) sans écraser l'environnement existant."""
    if not chemin.exists():
        return
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        ligne = ligne.strip()
        if ligne and not ligne.startswith("#") and "=" in ligne:
            cle, val = ligne.split("=", 1)
            os.environ.setdefault(cle.strip(), val.strip().strip('"').strip("'"))


def duree_wav(chemin: Path) -> float:
    with wave.open(str(chemin), "rb") as w:
        return w.getnframes() / w.getframerate()


def _vers_wav(source: Path, destination: Path) -> None:
    """Convertit n'importe quel fichier audio en WAV mono 48 kHz (ffmpeg)."""
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(source), "-ac", "1", "-ar", "48000",
                        str(destination)], capture_output=True, text=True)
    if r.returncode != 0:
        raise ErreurTTS(f"Conversion audio impossible ({source.name}) : {r.stderr.strip()[:200]}")


def ralentir(chemin: Path, debit: float) -> None:
    """Change le débit de la voix sans changer sa hauteur (filtre ffmpeg atempo). debit < 1 = plus lent.
    DEC-058 (JG, 12/12/2026) : la voix était trop rapide ; réglage `debit` de tts.yaml, par langue."""
    if abs(debit - 1.0) < 1e-6:
        return
    if not 0.5 <= debit <= 2.0:
        raise ErreurTTS(f"Débit de voix hors limites ({debit}) : entre 0,5 et 2")
    tmp = chemin.with_name(chemin.stem + ".debit.wav")
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(chemin), "-filter:a", f"atempo={debit}",
                        str(tmp)], capture_output=True, text=True)
    if r.returncode != 0:
        raise ErreurTTS(f"Changement de débit impossible ({chemin.name}) : {r.stderr.strip()[:200]}")
    tmp.replace(chemin)


class Fournisseur:
    nom = "?"
    publiable = True       # False : la vidéo ne peut pas sortir en mode final
    par_scene = False      # True : le fournisseur livre une scène entière (mode manuel)
    debit = 1.0            # débit appliqué après la synthèse (tts.yaml, « debit » par langue) ; < 1 = plus lent

    def __init__(self, config_langue: dict, langue: str):
        self.config = config_langue or {}
        self.langue = langue

    def signature(self) -> str:
        """Identifie la voix : sert de clé de cache (changer de voix = nouvelle synthèse).

        Contient le fournisseur, la langue, TOUTE la configuration de voix de tts.yaml
        (voix, modèle, consignes, vitesse, réglages…) et l'empreinte du modèle local s'il y en a un.
        """
        return json.dumps({"v": VERSION_CACHE, "f": self.nom, "c": self.config, "l": self.langue,
                           "m": self.empreinte_modele()}, sort_keys=True, default=str)

    def empreinte_modele(self) -> str:
        """Identifiant du modèle local (vide pour une API : le modèle est dans la config)."""
        return ""

    def synthetiser(self, texte: str, destination: Path) -> None:
        raise NotImplementedError

    def verifier(self) -> None:
        """Lève ErreurTTS si le fournisseur n'est pas utilisable (clé absente, modèle manquant…)."""


_EMPREINTES: dict[tuple[str, int, int], str] = {}


def empreinte_fichier(chemin: Path) -> str:
    """SHA-256 du contenu d'un fichier (modèle ou voix), calculé une fois par processus.

    Nom et taille ne suffisent pas : deux fichiers différents de même taille réutiliseraient
    le même cache audio (revue ChatGPT, PR #50, issue #53). Le résultat est mémorisé tant que
    taille et date de modification ne changent pas, pour ne pas relire 300 Mo à chaque phrase.
    """
    st = chemin.stat()
    cle = (str(chemin.resolve()), st.st_size, st.st_mtime_ns)
    if cle not in _EMPREINTES:
        h = hashlib.sha256()
        with open(chemin, "rb") as f:
            for bloc in iter(lambda: f.read(1 << 20), b""):
                h.update(bloc)
        _EMPREINTES[cle] = "sha256-" + h.hexdigest()
    return _EMPREINTES[cle]


class Piper(Fournisseur):
    nom = "piper"

    def _modele(self) -> Path:
        nom = self.config.get("modele")
        if not nom:
            raise ErreurTTS(f"tts.yaml : voix.{self.langue}.piper.modele manquant")
        chemin = Path(nom) if Path(nom).is_absolute() else DOSSIER_VOIX / nom
        if not chemin.exists():
            raise ErreurTTS(f"Modèle Piper introuvable : {chemin}. Lancez : python production/telecharger_voix.py")
        return chemin

    def empreinte_modele(self) -> str:
        # Nom + SHA-256 du contenu du .onnx : un modèle remplacé, même de taille identique, invalide le cache.
        try:
            chemin = self._modele()
        except ErreurTTS:
            return "absent"
        return f"{chemin.name}:{empreinte_fichier(chemin)}"

    def verifier(self) -> None:
        try:
            import piper  # noqa: F401
        except ImportError as exc:
            raise ErreurTTS("Paquet « piper-tts » absent : pip install -r production/requirements-voix.txt") from exc
        self._modele()

    def synthetiser(self, texte: str, destination: Path) -> None:
        from piper import PiperVoice, SynthesisConfig
        voix = _charger_piper(str(self._modele()))
        cfg = SynthesisConfig(speaker_id=self.config.get("locuteur"),
                              length_scale=self.config.get("lenteur", 1.0),
                              noise_scale=self.config.get("variation", 0.667),
                              noise_w_scale=self.config.get("variation_rythme", 0.8))
        brut = destination.with_suffix(".piper.wav")
        with wave.open(str(brut), "wb") as w:
            voix.synthesize_wav(texte, w, syn_config=cfg)
        _vers_wav(brut, destination)
        brut.unlink(missing_ok=True)


_CACHE_PIPER: dict = {}


def _charger_piper(chemin: str):
    import logging
    # Piper signale chaque phonème absent du modèle (voyelles nasales des anciennes voix FR) :
    # limite connue, documentée dans docs/technique/voix-off.md ; inutile d'inonder la console.
    logging.getLogger("piper").setLevel(logging.ERROR)
    if chemin not in _CACHE_PIPER:
        from piper import PiperVoice
        _CACHE_PIPER[chemin] = PiperVoice.load(chemin)
    return _CACHE_PIPER[chemin]


FOURNISSEURS_PAYANTS = ("openai", "elevenlabs")
# Activé par creer_fournisseur quand tts.yaml impose la gratuité : dernier verrou avant le réseau.
_GRATUIT_UNIQUEMENT = {"actif": False}


class ServicePayantRefuse(ErreurTTS):
    """Tentative d'utiliser un service payant alors que la gratuité est imposée."""


def _requete(url: str, entetes: dict, corps: dict) -> bytes:
    if _GRATUIT_UNIQUEMENT["actif"]:
        raise ServicePayantRefuse(f"Appel refusé vers {url.split('/')[2]} : service payant, interdit par "
                                  "« gratuit_uniquement: true » (tts.yaml)")
    req = urllib.request.Request(url, data=json.dumps(corps).encode(), headers=entetes, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=DELAI_API_S) as rep:
            return rep.read()
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode(errors="replace")[:300]
        raise ErreurTTS(f"{url.split('/')[2]} a répondu {exc.code} : {detail}") from exc
    except urllib.error.URLError as exc:
        raise ErreurTTS(f"Réseau indisponible pour {url.split('/')[2]} : {exc.reason}") from exc


class Kokoro(Fournisseur):
    """Kokoro-82M (ONNX), exécuté en local sur le processeur. Aucun appel réseau à la synthèse."""
    nom = "kokoro"
    TAUX = 24000

    def _fichiers(self) -> tuple[Path, Path]:
        modele = DOSSIER_VOIX / self.config.get("modele", "kokoro-v1.0.onnx")
        voix = DOSSIER_VOIX / self.config.get("fichier_voix", "voices-v1.0.bin")
        for f in (modele, voix):
            if not f.exists():
                raise ErreurTTS(f"Fichier Kokoro introuvable : {f}. Lancez : python production/telecharger_voix.py")
        return modele, voix

    def empreinte_modele(self) -> str:
        try:
            modele, voix = self._fichiers()
        except ErreurTTS:
            return "absent"
        return f"{modele.name}:{empreinte_fichier(modele)}|{voix.name}:{empreinte_fichier(voix)}"

    def verifier(self) -> None:
        try:
            import kokoro_onnx  # noqa: F401
        except ImportError as exc:
            raise ErreurTTS("Paquet « kokoro-onnx » absent : pip install -r production/requirements-voix.txt") from exc
        self._fichiers()
        if not self.config.get("voix"):
            raise ErreurTTS(f"tts.yaml : voix.{self.langue}.kokoro.voix manquant (ex. ff_siwis, af_heart)")
        if self.config["voix"] not in _charger_kokoro(*map(str, self._fichiers())).get_voices():
            raise ErreurTTS(f"Voix Kokoro « {self.config['voix']} » absente du fichier de voix")

    def synthetiser(self, texte: str, destination: Path) -> None:
        import numpy as np
        moteur = _charger_kokoro(*map(str, self._fichiers()))
        echantillons, taux = moteur.create(texte, voice=self.config["voix"], speed=self.config.get("vitesse", 1.0),
                                           lang=self.config.get("langue", "fr-fr" if self.langue == "fr" else "en-us"))
        brut = destination.with_suffix(".kokoro.wav")
        with wave.open(str(brut), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(taux)
            w.writeframes((np.clip(echantillons, -1, 1) * 32767).astype(np.int16).tobytes())
        _vers_wav(brut, destination)
        brut.unlink(missing_ok=True)


_CACHE_KOKORO: dict = {}


def _charger_kokoro(modele: str, voix: str):
    import logging
    logging.getLogger("kokoro_onnx").setLevel(logging.ERROR)
    if (modele, voix) not in _CACHE_KOKORO:
        from kokoro_onnx import Kokoro as MoteurKokoro
        _CACHE_KOKORO[(modele, voix)] = MoteurKokoro(modele, voix)
    return _CACHE_KOKORO[(modele, voix)]


class Chatterbox(Fournisseur):
    """Chatterbox Multilingual V3, local et gratuit (licence MIT), sur le processeur.

    Chatterbox exige d'autres versions de numpy et de torch que Kokoro : il tourne dans un environnement
    Python séparé (variable LMEC_CHATTERBOX_PYTHON, ou `python` dans tts.yaml), via un petit serveur
    (lmec/chatterbox_serveur.py) chargé une seule fois. Le timbre est calqué sur une référence de quelques
    secondes produite par Kokoro (texte et voix fixés dans tts.yaml) : la référence est reproductible et
    n'est pas versionnée. Graine fixe : une même phrase donne le même audio (cache cohérent).
    """
    nom = "chatterbox"

    def _python(self) -> str:
        return os.environ.get("LMEC_CHATTERBOX_PYTHON") or self.config.get("python") or ""

    def _reference(self) -> Path:
        """Extrait Kokoro qui donne son timbre à la voix (créé une fois, puis réutilisé)."""
        ref = self.config.get("reference") or {}
        texte, voix = ref.get("texte"), ref.get("kokoro_voix")
        if not (texte and voix):
            raise ErreurTTS(f"tts.yaml : voix.{self.langue}.chatterbox.reference (texte, kokoro_voix) manquant")
        duree = float(ref.get("duree", 10))
        cle = hashlib.sha256(json.dumps([texte, voix, ref.get("langue"), duree], ensure_ascii=False).encode()).hexdigest()[:12]
        chemin = DOSSIER_VOIX / f"chatterbox-reference-{self.langue}-{cle}.wav"
        if chemin.exists():
            return chemin
        try:
            import numpy as np
            kokoro = Kokoro({}, self.langue)
            moteur = _charger_kokoro(*map(str, kokoro._fichiers()))
            x, taux = moteur.create(texte, voice=voix, speed=1.0, lang=ref.get("langue", "fr-fr"))
        except ErreurTTS:
            raise
        except Exception as exc:  # noqa: BLE001
            raise ErreurTTS(f"Référence Chatterbox impossible à produire avec Kokoro : {exc}") from exc
        x = x[: int(duree * taux)]
        temporaire = chemin.with_suffix(".tmp")
        with wave.open(str(temporaire), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(taux)
            w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
        temporaire.replace(chemin)
        return chemin

    def empreinte_modele(self) -> str:
        # La référence dépend de la config (déjà dans la signature) et du modèle Kokoro qui la produit.
        base = "ref-kokoro:" + Kokoro({}, self.langue).empreinte_modele()
        appareil = os.environ.get("LMEC_CHATTERBOX_DEVICE", "cpu").strip().lower() or "cpu"
        # Sur carte graphique, le même tirage ne donne pas exactement le même audio : cache séparé.
        return base if appareil == "cpu" else f"{base}|{appareil}"

    def verifier(self) -> None:
        py = self._python()
        if not py or not Path(py).exists():
            raise ErreurTTS("Environnement Chatterbox absent : définir LMEC_CHATTERBOX_PYTHON "
                            "(voir docs/technique/voix-off.md)")
        r = subprocess.run([py, "-c", "import chatterbox.mtl_tts"], capture_output=True, text=True, timeout=300)
        if r.returncode != 0:
            raise ErreurTTS(f"Chatterbox non installé dans {py} : {r.stderr.strip()[-200:]}")
        self._reference()

    def synthetiser(self, texte: str, destination: Path) -> None:
        serveur = _serveur_chatterbox(self._python())
        brut = destination.with_suffix(".chatterbox.wav")
        requete = {"texte": texte, "destination": str(brut.resolve()), "reference": str(self._reference().resolve()),
                   "langue": self.langue, "expressivite": self.config.get("expressivite", 0.6),
                   "cfg": self.config.get("cfg", 0.5), "graine": self.config.get("graine", 7)}
        serveur.stdin.write(json.dumps(requete, ensure_ascii=False) + "\n")
        serveur.stdin.flush()
        reponse = _lire_reponse(serveur)
        if not reponse.get("ok"):
            raise ErreurTTS(f"Chatterbox : {reponse.get('erreur', 'échec inconnu')}")
        _vers_wav(brut, destination)
        brut.unlink(missing_ok=True)


_SERVEURS_CHATTERBOX: dict = {}


def _lire_reponse(serveur) -> dict:
    ligne = serveur.stdout.readline()
    if not ligne:
        raise ErreurTTS(f"Le serveur de voix s'est arrêté (code {serveur.poll()})")
    return json.loads(ligne)


def _serveur_chatterbox(python: str):
    """Lance le serveur Chatterbox une fois par processus (le modèle met du temps à charger)."""
    serveur = _SERVEURS_CHATTERBOX.get(python)
    if serveur is None or serveur.poll() is not None:
        script = Path(__file__).resolve().parent / "chatterbox_serveur.py"
        serveur = subprocess.Popen([python, str(script)], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                   text=True, encoding="utf-8", bufsize=1)
        if not _lire_reponse(serveur).get("pret"):
            raise ErreurTTS("Le serveur Chatterbox n'a pas démarré")
        _SERVEURS_CHATTERBOX[python] = serveur
    return serveur


class OpenAI(Fournisseur):
    nom = "openai"
    URL = "https://api.openai.com/v1/audio/speech"

    def verifier(self) -> None:
        if not os.environ.get("OPENAI_API_KEY"):
            raise ErreurTTS("Variable OPENAI_API_KEY absente (fichier .env local ou secret GitHub)")

    def synthetiser(self, texte: str, destination: Path) -> None:
        self.verifier()
        corps = {"model": self.config.get("modele", "gpt-4o-mini-tts"), "voice": self.config.get("voix", "alloy"),
                 "input": texte, "response_format": "wav"}
        if self.config.get("consignes") and not corps["model"].startswith("tts-1"):
            corps["instructions"] = self.config["consignes"]
        if self.config.get("vitesse"):
            corps["speed"] = self.config["vitesse"]
        audio = _requete(self.URL, {"Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}",
                                    "Content-Type": "application/json"}, corps)
        brut = destination.with_suffix(".api.wav")
        brut.write_bytes(audio)
        _vers_wav(brut, destination)
        brut.unlink(missing_ok=True)


class ElevenLabs(Fournisseur):
    nom = "elevenlabs"

    def verifier(self) -> None:
        if not os.environ.get("ELEVENLABS_API_KEY"):
            raise ErreurTTS("Variable ELEVENLABS_API_KEY absente (fichier .env local ou secret GitHub)")
        if not self.config.get("voice_id"):
            raise ErreurTTS(f"tts.yaml : voix.{self.langue}.elevenlabs.voice_id manquant")

    def synthetiser(self, texte: str, destination: Path) -> None:
        self.verifier()
        url = (f"https://api.elevenlabs.io/v1/text-to-speech/{self.config['voice_id']}"
               "?output_format=mp3_44100_128")
        corps = {"text": texte, "model_id": self.config.get("modele", "eleven_multilingual_v2")}
        if self.config.get("forcer_langue"):  # pris en charge par certains modèles seulement
            corps["language_code"] = self.langue
        if self.config.get("reglages"):
            corps["voice_settings"] = self.config["reglages"]
        audio = _requete(url, {"xi-api-key": os.environ["ELEVENLABS_API_KEY"],
                               "Content-Type": "application/json", "Accept": "audio/mpeg"}, corps)
        brut = destination.with_suffix(".mp3")
        brut.write_bytes(audio)
        _vers_wav(brut, destination)
        brut.unlink(missing_ok=True)


class Manuel(Fournisseur):
    """Enregistrements faits à la main : <dossier>/<NN>.(wav|mp3|m4a), un fichier par scène."""
    nom = "manuel"
    par_scene = True

    def __init__(self, config_langue, langue, dossier: Path | None = None):
        super().__init__(config_langue, langue)
        self.dossier = dossier

    def verifier(self) -> None:
        if not self.dossier or not self.dossier.is_dir():
            raise ErreurTTS(f"Dossier d'enregistrements introuvable : {self.dossier}")

    def fichier_scene(self, numero: int) -> Path:
        for ext in ("wav", "mp3", "m4a", "aac", "ogg"):
            f = self.dossier / f"{numero:02d}.{ext}"
            if f.exists():
                return f
        raise ErreurTTS(f"Enregistrement manquant pour la scène {numero} : {self.dossier}/{numero:02d}.mp3")

    def synthetiser_scene(self, numero: int, destination: Path) -> None:
        _vers_wav(self.fichier_scene(numero), destination)


class VoixTest(Fournisseur):
    """Son de test (bip doux) d'une durée réaliste : permet de tester la chaîne sans voix ni clé."""
    nom = "test"
    publiable = False

    def synthetiser(self, texte: str, destination: Path) -> None:
        duree = max(0.6, len(texte) / 15.0)
        taux = 48000
        with wave.open(str(destination), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(taux)
            images = bytearray()
            for i in range(int(duree * taux)):
                enveloppe = min(1.0, i / 2000, (duree * taux - i) / 2000)
                images += struct.pack("<h", int(3000 * enveloppe * math.sin(2 * math.pi * 220 * i / taux)))
            w.writeframes(bytes(images))


class _VoixServeur(Fournisseur):
    """Voix locale gratuite servie par un petit serveur dans son propre environnement Python
    (lmec/voix_serveur.py), comme Chatterbox. Ajoutée pour l'essai comparatif demandé par JG le 12/12/2026 ;
    Qwen3 est depuis la voix française (DEC-043, tts.yaml), Kyutai reste disponible pour des essais."""
    variable = ""                   # variable d'environnement : chemin du Python de son environnement
    DEFAUTS: dict = {}

    def _python(self) -> str:
        return os.environ.get(self.variable) or self.config.get("python") or ""

    def _reglages(self) -> dict:
        return {**self.DEFAUTS.get(self.langue, {}), **self.config}

    def verifier(self) -> None:
        py = self._python()
        if not py or not Path(py).exists():
            raise ErreurTTS(f"Environnement {self.nom} absent : définir {self.variable}")

    def _requete(self) -> dict:
        return {}

    def synthetiser(self, texte: str, destination: Path) -> None:
        serveur = _serveur_voix(self._python(), self.nom)
        brut = destination.with_suffix(f".{self.nom}.wav")
        requete = {"texte": texte, "destination": str(brut.resolve()), "langue": self.langue, **self._requete()}
        serveur.stdin.write(json.dumps(requete, ensure_ascii=False) + "\n")
        serveur.stdin.flush()
        reponse = _lire_reponse(serveur)
        if not reponse.get("ok"):
            raise ErreurTTS(f"{self.nom} : {reponse.get('erreur', 'échec inconnu')}")
        _vers_wav(brut, destination)
        brut.unlink(missing_ok=True)


class Qwen3(_VoixServeur):
    """Qwen3-TTS (Alibaba, Apache 2.0), clonage de voix : même timbre de départ que Chatterbox (voix Kokoro
    ff_siwis / af_heart), à partir d'une phrase de référence dont la transcription est connue."""
    nom = "qwen3"
    variable = "LMEC_QWEN3_PYTHON"
    DEFAUTS = {
        "fr": {"modele": "Qwen/Qwen3-TTS-12Hz-1.7B-Base", "kokoro_voix": "ff_siwis", "kokoro_langue": "fr-fr",
               "reference": "Bonjour et bienvenue. Aujourd'hui, nous allons apprendre ensemble à lire les chiffres avec calme et précision."},
        "en": {"modele": "Qwen/Qwen3-TTS-12Hz-1.7B-Base", "kokoro_voix": "af_heart", "kokoro_langue": "en-us",
               "reference": "Hello and welcome. Today, we are going to learn together how to read numbers calmly and precisely."},
    }

    def _reference(self) -> Path:
        r = self._reglages()
        cle = hashlib.sha256(json.dumps([r["reference"], r["kokoro_voix"]], ensure_ascii=False).encode()).hexdigest()[:12]
        chemin = DOSSIER_VOIX / f"qwen3-reference-{self.langue}-{cle}.wav"
        if not chemin.exists():
            import numpy as np
            moteur = _charger_kokoro(*map(str, Kokoro({}, self.langue)._fichiers()))
            x, taux = moteur.create(r["reference"], voice=r["kokoro_voix"], speed=1.0, lang=r["kokoro_langue"])
            with wave.open(str(chemin), "wb") as w:
                w.setnchannels(1)
                w.setsampwidth(2)
                w.setframerate(taux)
                w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
        return chemin

    def empreinte_modele(self) -> str:
        return "ref-kokoro:" + Kokoro({}, self.langue).empreinte_modele() + "|" + json.dumps(self._reglages(), sort_keys=True)

    def _requete(self) -> dict:
        r = self._reglages()
        return {"modele": r["modele"], "reference": str(self._reference().resolve()), "reference_texte": r["reference"]}


class Kyutai(_VoixServeur):
    """Kyutai TTS 1.6B français-anglais (CC BY 4.0), voix prédéfinies du dépôt kyutai/tts-voices
    (pas de clonage public)."""
    nom = "kyutai"
    variable = "LMEC_KYUTAI_PYTHON"
    DEFAUTS = {
        "fr": {"voix": "cml-tts/fr/10087_11650_000028-0002.wav.1e68beda@240.safetensors"},
        "en": {"voix": "expresso/ex01-ex02_default_001_channel1_168s.wav.1e68beda@240.safetensors"},
    }

    def empreinte_modele(self) -> str:
        return json.dumps(self._reglages(), sort_keys=True)

    def _requete(self) -> dict:
        return {"voix": self._reglages()["voix"]}


_SERVEURS_VOIX: dict = {}


def _serveur_voix(python: str, nom: str):
    serveur = _SERVEURS_VOIX.get((python, nom))
    if serveur is None or serveur.poll() is not None:
        script = Path(__file__).resolve().parent / "voix_serveur.py"
        serveur = subprocess.Popen([python, str(script), nom], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                   text=True, encoding="utf-8", bufsize=1)
        if not _lire_reponse(serveur).get("pret"):
            raise ErreurTTS(f"Le serveur {nom} n'a pas démarré")
        _SERVEURS_VOIX[(python, nom)] = serveur
    return serveur


FOURNISSEURS = {c.nom: c for c in (Kokoro, Chatterbox, Qwen3, Kyutai, Piper, OpenAI, ElevenLabs, Manuel, VoixTest)}


def creer_fournisseur(nom: str, config_tts: dict, langue: str, dossier_manuel: Path | None = None) -> Fournisseur:
    if nom not in FOURNISSEURS:
        raise ErreurTTS(f"Fournisseur TTS inconnu « {nom} » ({', '.join(FOURNISSEURS)})")
    _GRATUIT_UNIQUEMENT["actif"] = bool(config_tts.get("gratuit_uniquement", True))
    if _GRATUIT_UNIQUEMENT["actif"] and nom in FOURNISSEURS_PAYANTS:
        raise ServicePayantRefuse(f"Fournisseur « {nom} » payant refusé : tts.yaml impose « gratuit_uniquement: true ». "
                                  "Le passer à false est une décision de dépense, réservée à JG.")
    cfg = ((config_tts.get("voix") or {}).get(langue) or {}).get(nom, {})
    if nom == "manuel":
        return Manuel(cfg, langue, dossier_manuel)
    f = FOURNISSEURS[nom](cfg, langue)
    debit = config_tts.get("debit", 1.0)
    if nom != "test":       # la voix de test garde des durées fixes pour les tests
        f.debit = float(debit.get(langue, 1.0) if isinstance(debit, dict) else debit)
    return f


def creer_avec_secours(nom: str, config_tts: dict, langue: str,
                       dossier_manuel: Path | None = None) -> tuple[Fournisseur, str | None]:
    """Crée le fournisseur et vérifie qu'il est utilisable ; sinon, bascule sur le fournisseur de
    secours de tts.yaml (« secours: {kokoro: piper} »). Retourne (fournisseur, note de bascule)."""
    principal = creer_fournisseur(nom, config_tts, langue, dossier_manuel)
    try:
        principal.verifier()
        return principal, None
    except ServicePayantRefuse:
        raise
    except ErreurTTS as exc:
        secours = (config_tts.get("secours") or {}).get(nom)
        if not secours:
            raise
        remplacant = creer_fournisseur(secours, config_tts, langue, dossier_manuel)
        remplacant.verifier()
        return remplacant, f"Voix « {nom} » indisponible ({exc}) : secours « {secours} » utilisé"


class Cache:
    """Évite de payer deux fois la même phrase.

    Clé = SHA-256 de (version du cache, fournisseur, langue, configuration complète de la voix,
    empreinte du modèle local, texte exact envoyé à la synthèse, lexique de prononciation compris).
    Changer un mot, une voix, une consigne ou une vitesse donne une nouvelle clé : jamais de
    réutilisation d'un audio qui ne correspond pas. Le fournisseur « manuel » n'est pas mis en cache.
    """

    def __init__(self, dossier: Path, seulement: bool = False):
        self.dossier = dossier
        # seulement : aucune synthèse, une phrase absente du cache est une erreur. Sert à refaire la seule piste
        # audio d'une vidéo déjà rendue (DEC-123) : une voix resynthétisée changerait les durées, donc l'image.
        self.seulement = seulement
        dossier.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def cle(fournisseur: Fournisseur, texte: str) -> str:
        return hashlib.sha256((fournisseur.signature() + "\n" + texte).encode()).hexdigest()[:32]

    def obtenir(self, fournisseur: Fournisseur, texte: str, destination: Path) -> bool:
        """Copie l'audio en cache vers `destination` (True) ou le synthétise et le range (False)."""
        fichier = self.dossier / f"{self.cle(fournisseur, texte)}.wav"
        if fichier.exists() and fichier.stat().st_size > 44:
            shutil.copyfile(fichier, destination)
            os.utime(fichier)  # « dernière utilisation », pour le nettoyage
            ralentir(destination, fournisseur.debit)   # le cache garde la voix brute : changer le débit ne resynthétise rien
            return True
        if self.seulement:
            raise ErreurTTS(f"phrase absente du cache (mode cache seul) : « {texte[:60]} »")
        fournisseur.synthetiser(texte, destination)
        temporaire = fichier.with_suffix(".tmp")
        shutil.copyfile(destination, temporaire)
        temporaire.replace(fichier)  # écriture atomique : pas de fichier à moitié écrit en cache
        ralentir(destination, fournisseur.debit)
        return False

    def nettoyer(self, jours: int = 90) -> int:
        """Supprime les audios inutilisés depuis `jours` jours (le cache ne grossit pas sans fin)."""
        import time
        limite = time.time() - jours * 86400
        supprimes = 0
        for f in self.dossier.glob("*"):
            if f.stat().st_mtime < limite:  # chaque utilisation remet la date à jour
                f.unlink(missing_ok=True)
                supprimes += 1
        return supprimes
