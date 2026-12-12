"""Qwen3-TTS (Alibaba, Apache 2.0) sur processeur : clonage de la même référence que Chatterbox."""
import sys
import time
from pathlib import Path

import soundfile as sf
import torch
import yaml
from qwen_tts import Qwen3TTSModel

modele, refs, sortie = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
sortie.mkdir(parents=True, exist_ok=True)
textes = yaml.safe_load((Path(__file__).parent / "textes.yaml").read_text(encoding="utf-8"))
torch.set_num_threads(4)
m = Qwen3TTSModel.from_pretrained(modele, device_map="cpu", dtype=torch.float32)
nom = "qwen3-" + modele.split("-")[-2].lower()          # qwen3-1.7b / qwen3-0.6b
for lg, langue in (("fr", "French"), ("en", "English")):
    for i, phrase in enumerate(textes[lg]):
        t0 = time.time()
        wavs, sr = m.generate_voice_clone(text=phrase, language=langue, ref_audio=str(refs / f"reference-{lg}.wav"),
                                          ref_text=textes["reference"][lg])
        sf.write(sortie / f"{nom}-{lg}-{i:02d}.wav", wavs[0], sr)
        print(f"{nom} {lg} {i} : {len(wavs[0]) / sr:.1f} s audio en {time.time() - t0:.0f} s", flush=True)
