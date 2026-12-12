"""Serveur de synthèse pour Qwen3-TTS (voix française, DEC-043) et Kyutai TTS (essais), exécuté dans leur PROPRE environnement
Python (torch, qwen-tts ou moshi), comme chatterbox_serveur.py. N'importe rien du moteur.

    <python-qwen3>  production/lmec/voix_serveur.py qwen3
    <python-kyutai> production/lmec/voix_serveur.py kyutai

Une requête JSON par ligne : {"texte", "destination", "langue", ...} ; réponse {"ok": true} ou {"ok": false, "erreur"}.
"""
from __future__ import annotations

import json
import os
import sys

LANGUES_QWEN = {"fr": "French", "en": "English"}


def main() -> int:
    nom = sys.argv[1]
    sortie = sys.stdout
    sys.stdout = sys.stderr                              # les messages des bibliothèques ne polluent pas le protocole
    import numpy as np
    import torch
    torch.set_num_threads(max(1, os.cpu_count() or 1))
    appareil = "cuda" if torch.cuda.is_available() else "cpu"
    modeles: dict = {}

    def qwen(r):
        import soundfile as sf
        from qwen_tts import Qwen3TTSModel
        m = modeles.get(r["modele"])
        if m is None:
            m = modeles[r["modele"]] = Qwen3TTSModel.from_pretrained(
                r["modele"], device_map=appareil, dtype=torch.float32 if appareil == "cpu" else torch.bfloat16)
        torch.manual_seed(7)
        wavs, sr = m.generate_voice_clone(text=r["texte"], language=LANGUES_QWEN[r["langue"]],
                                          ref_audio=r["reference"], ref_text=r["reference_texte"])
        sf.write(r["destination"], wavs[0], sr)

    def kyutai(r):
        import sphn
        from huggingface_hub import hf_hub_download
        from moshi.models.loaders import CheckpointInfo
        from moshi.models.tts import DEFAULT_DSM_TTS_REPO, DEFAULT_DSM_TTS_VOICE_REPO, TTSModel
        m = modeles.get("kyutai")
        if m is None:
            m = modeles["kyutai"] = TTSModel.from_checkpoint_info(CheckpointInfo.from_hf_repo(DEFAULT_DSM_TTS_REPO),
                                                                  n_q=32, temp=0.6, device=appareil)
        attributs = m.make_condition_attributes([hf_hub_download(DEFAULT_DSM_TTS_VOICE_REPO, r["voix"])], cfg_coef=2.0)
        torch.manual_seed(7)
        res = m.generate([m.prepare_script([r["texte"]], padding_between=1)], [attributs])
        with m.mimi.streaming(1), torch.no_grad():
            pcm = np.concatenate([np.clip(m.mimi.decode(f[:, 1:, :]).cpu().numpy()[0, 0], -1, 1)
                                  for f in res.frames[m.delay_steps:]], axis=-1)
        sphn.write_wav(r["destination"], pcm, m.mimi.sample_rate)

    synthese = {"qwen3": qwen, "kyutai": kyutai}[nom]
    print(json.dumps({"ok": True, "pret": True}), file=sortie, flush=True)
    for ligne in sys.stdin:
        if not ligne.strip():
            continue
        try:
            synthese(json.loads(ligne))
            print(json.dumps({"ok": True}), file=sortie, flush=True)
        except Exception as exc:                         # noqa: BLE001 — renvoyé au moteur
            print(json.dumps({"ok": False, "erreur": f"{type(exc).__name__}: {exc}"[:500]}), file=sortie, flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
