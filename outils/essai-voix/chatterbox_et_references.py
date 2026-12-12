"""Chatterbox (voix actuelle, réglages de tts.yaml) + références Kokoro pour le clonage Qwen3-TTS."""
import sys
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE / "production"))
from lmec import tts  # noqa: E402
from lmec.narration import preparer_pour_voix  # noqa: E402

textes = yaml.safe_load((Path(__file__).parent / "textes.yaml").read_text(encoding="utf-8"))
config = yaml.safe_load((RACINE / "production/tts.yaml").read_text(encoding="utf-8"))
lexique = config.get("prononciation") or {}
sortie = Path(sys.argv[1])
sortie.mkdir(parents=True, exist_ok=True)
for lg in ("fr", "en"):
    k = tts.creer_fournisseur("kokoro", config, lg)
    k.verifier()
    k.synthetiser(textes["reference"][lg], sortie / f"reference-{lg}.wav")
    (sortie / f"reference-{lg}.txt").write_text(textes["reference"][lg], encoding="utf-8")
    c = tts.creer_fournisseur("chatterbox", config, lg)
    c.verifier()
    for i, phrase in enumerate(textes[lg]):
        c.synthetiser(preparer_pour_voix(phrase, lg, lexique), sortie / f"chatterbox-{lg}-{i:02d}.wav")
        print(f"chatterbox {lg} {i}", flush=True)
