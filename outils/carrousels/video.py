"""Vidéo verticale avec voix d'un carrousel (rythme de lecture validé par JG le 29/12/2026).

Usage : python outils/carrousels/video.py <contenu.py> <fr|en> <dossier d'images (build.py)> <sortie> [--voix test]

Chaque image dure le temps de sa voix + 1,5 s (JG, 01/01/2027 : la suivante apparaît 1 à 2 s après la fin de la voix) ; l'image « À toi » (EXO) garde 15 s de silence avant le corrigé.
Voix habituelle de la chaîne (production/tts.yaml) : Qwen3 en français, Chatterbox en anglais (DEC-043),
débit 0,9 (DEC-058), gratuites et locales. Aucun secours : si la voix échoue, la vidéo n'est pas faite.
Sorties : video.mp4 (avec logo : Instagram, Facebook), video-tiktok.mp4 (sans logo, DEC-071),
sous-titres.srt, durees.json. Son final à -14 LUFS.
"""
import json
import os
import subprocess
import sys
import wave
from pathlib import Path

ICI = Path(__file__).resolve().parent
DEPOT = ICI.parents[1]
sys.path.insert(0, str(DEPOT / "production"))
import yaml  # noqa: E402
from lmec.tts import Cache, creer_fournisseur, duree_wav  # noqa: E402

TAUX = 48000
DEBUT, ENTRE, FIN, PAUSE_EXO = 0.8, 0.7, 1.5, 15.0


def silence(chemin, secondes):
    with wave.open(str(chemin), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(TAUX)
        w.writeframes(b"\x00\x00" * int(secondes * TAUX))


def hms(t):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"


def main():
    contenu, langue, images, sortie = sys.argv[1], sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4])
    voix = sys.argv[sys.argv.index("--voix") + 1] if "--voix" in sys.argv else None
    g = {"PERSOS": "", "MARQUE": "", "LANG": langue}
    exec(Path(contenu).read_text(encoding="utf-8"), g)
    V, EXO = g["V"], g.get("EXO")
    config = yaml.safe_load((DEPOT / "production" / "tts.yaml").read_text(encoding="utf-8"))
    nom = voix or config["fournisseur_par_langue"][langue]
    f = creer_fournisseur(nom, config, langue)
    f.verifier()
    cache = Cache(Path(os.environ.get("LMEC_CACHE_TTS", DEPOT / ".cache-tts")))
    travail = sortie / "travail"
    travail.mkdir(parents=True, exist_ok=True)
    silence(travail / "debut.wav", DEBUT)
    silence(travail / "entre.wav", ENTRE)
    srt, durees, t0 = [], {}, 0.0
    for n, phrases in V.items():
        for p in phrases:   # DEC-044 : majuscule au début, au moins quatre mots
            assert p[0].isupper() and len(p.split()) >= 4, f"Morceau de voix refusé (DEC-044) : {p!r}"
        morceaux, t = [travail / "debut.wav"], t0 + DEBUT
        for i, p in enumerate(phrases):
            w = travail / f"{n:02d}-{i:02d}.wav"
            cache.obtenir(f, p, w)
            d = duree_wav(w)
            srt.append((t, t + d, p))
            t += d
            morceaux += [w, travail / "entre.wav"]
            t += ENTRE
        fin = PAUSE_EXO if n == EXO else FIN
        silence(travail / f"{n:02d}-fin.wav", fin)
        morceaux[-1] = travail / f"{n:02d}-fin.wav"
        t += fin - ENTRE
        liste = travail / f"{n:02d}.txt"
        liste.write_text("".join(f"file '{m.resolve()}'\n" for m in morceaux), encoding="utf-8")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(liste),
                        "-ar", str(TAUX), "-ac", "1", str(travail / f"{n:02d}.wav")], check=True)
        durees[n] = duree_wav(travail / f"{n:02d}.wav")
        t0 += durees[n]
        print(f"image {n} : {durees[n]:.1f} s", flush=True)
    for variante, dossier in (("video", "video"), ("video-tiktok", "tiktok")):
        clips = []
        for n, d in durees.items():
            c = travail / f"{variante}-{n:02d}.mp4"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", str(images / dossier / f"slide-{n:02d}.jpg"),
                            "-i", str(travail / f"{n:02d}.wav"), "-t", f"{d:.3f}",
                            "-vf", f"scale=1080:1920,setsar=1,fps=30,format=yuv420p,fade=in:st=0:d=0.3,fade=out:st={d - 0.3:.3f}:d=0.3",
                            "-c:v", "libx264", "-crf", "22", "-tune", "stillimage", "-c:a", "aac", "-b:a", "128k",
                            "-ar", "48000", "-ac", "1", str(c)], check=True)
            clips.append(c)
        liste = travail / f"{variante}.txt"
        liste.write_text("".join(f"file '{c.resolve()}'\n" for c in clips), encoding="utf-8")
        brut = travail / f"{variante}-brut.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(liste), "-c", "copy", str(brut)], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(brut), "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                        "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", str(sortie / f"{variante}.mp4")], check=True)
    (sortie / "sous-titres.srt").write_text(
        "".join(f"{i}\n{hms(a)} --> {hms(b)}\n{p}\n\n" for i, (a, b, p) in enumerate(srt, 1)), encoding="utf-8")
    (sortie / "durees.json").write_text(json.dumps({"voix": nom, "images": durees, "total": round(t0, 1)}, indent=1), encoding="utf-8")
    print(f"total {t0 / 60:.0f} min {t0 % 60:02.0f} s, voix {nom}")


if __name__ == "__main__":
    main()
