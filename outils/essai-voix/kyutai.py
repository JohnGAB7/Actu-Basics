"""Kyutai TTS 1.6B (français et anglais) sur processeur, voix prédéfinies du dépôt kyutai/tts-voices."""
import sys
import time
from pathlib import Path

import numpy as np
import sphn
import torch
import yaml
from huggingface_hub import hf_hub_download, list_repo_files
from moshi.models.loaders import CheckpointInfo
from moshi.models.tts import DEFAULT_DSM_TTS_REPO, DEFAULT_DSM_TTS_VOICE_REPO, TTSModel

sortie = Path(sys.argv[1])
sortie.mkdir(parents=True, exist_ok=True)
textes = yaml.safe_load((Path(__file__).parent / "textes.yaml").read_text(encoding="utf-8"))
torch.set_num_threads(4)
fichiers = [f for f in list_repo_files(DEFAULT_DSM_TTS_VOICE_REPO) if f.endswith(".safetensors")]
print("Voix disponibles :", len(fichiers))
for f in fichiers:
    print("  ", f)
fr = [f for f in fichiers if "/fr/" in f or "french" in f.lower() or "_fr" in f.lower()]
en = [f for f in fichiers if f.startswith("expresso/") and "happy" not in f] or fichiers
voix = {"fr": fr[0] if fr else fichiers[0], "en": en[0]}
print("Choix :", voix)
(sortie / "kyutai-voix.txt").write_text(f"fr: {voix['fr']}\nen: {voix['en']}\n", encoding="utf-8")
modele = TTSModel.from_checkpoint_info(CheckpointInfo.from_hf_repo(DEFAULT_DSM_TTS_REPO), n_q=32, temp=0.6, device="cpu")
for lg in ("fr", "en"):
    chemin = hf_hub_download(DEFAULT_DSM_TTS_VOICE_REPO, voix[lg])
    attributs = modele.make_condition_attributes([chemin], cfg_coef=2.0)
    for i, phrase in enumerate(textes[lg]):
        t0 = time.time()
        res = modele.generate([modele.prepare_script([phrase], padding_between=1)], [attributs])
        with modele.mimi.streaming(1), torch.no_grad():
            pcm = np.concatenate([np.clip(modele.mimi.decode(fr_[:, 1:, :]).cpu().numpy()[0, 0], -1, 1)
                                  for fr_ in res.frames[modele.delay_steps:]], axis=-1)
        sphn.write_wav(str(sortie / f"kyutai-{lg}-{i:02d}.wav"), pcm, modele.mimi.sample_rate)
        print(f"kyutai {lg} {i} : {len(pcm) / modele.mimi.sample_rate:.1f} s audio en {time.time() - t0:.0f} s", flush=True)
