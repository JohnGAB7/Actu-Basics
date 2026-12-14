"""DEC-067 : la piste finale d'une vidéo manga est ramenée à la référence de YouTube (-14 LUFS), sans changer sa durée."""
import re
import shutil
import subprocess
import wave

import numpy as np
import pytest

from lmec.manga.production import normaliser_volume
from lmec.narration import CIBLE_LUFS

pytestmark = pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg absent")


def _ecrire(chemin, x, sr=48000):
    with wave.open(str(chemin), "wb") as w:
        w.setnchannels(1), w.setsampwidth(2), w.setframerate(sr)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def _lufs(chemin):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(chemin), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    return float(re.findall(r"I:\s+(-?\d+\.\d) LUFS", r.stderr)[-1])


def test_piste_faible_ramenee_a_la_cible_sans_changer_de_duree(tmp_path):
    assert CIBLE_LUFS == -14
    sr, duree = 48000, 6.0
    t = np.arange(int(sr * duree)) / sr
    voix = 0.03 * np.sin(2 * np.pi * 220 * t) * (1 + 0.5 * np.sin(2 * np.pi * 3 * t))   # une « voix » trop faible
    wav = tmp_path / "narration.wav"
    _ecrire(wav, voix)
    assert _lufs(wav) < -25
    normaliser_volume(wav, duree)
    assert abs(_lufs(wav) - CIBLE_LUFS) < 1.0
    with wave.open(str(wav)) as w:
        assert w.getframerate() == 48000 and w.getnchannels() == 1
        assert abs(w.getnframes() / 48000 - duree) < 0.01


def test_voix_coupee_de_silences_au_plus_pres_de_la_cible(tmp_path):
    """Phrases et silences, comme une narration : à 0,5 LUFS de la cible (vraie narration de la vidéo 1 : une passe -14,8, deux passes -14,1)."""
    sr, duree = 48000, 20.0
    t = np.arange(int(sr * duree)) / sr
    parole = 0.05 * np.sin(2 * np.pi * 180 * t) * (1 + 0.6 * np.sin(2 * np.pi * 4 * t))
    parole *= (np.sin(2 * np.pi * t / 5) > -0.3)          # environ un tiers de silence
    wav = tmp_path / "narration.wav"
    _ecrire(wav, parole)
    normaliser_volume(wav, duree)
    assert abs(_lufs(wav) - CIBLE_LUFS) < 0.5
