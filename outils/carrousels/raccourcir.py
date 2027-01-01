"""Raccourcit de 3,5 s chaque silence de fin d'image (5-7 s) d'un carrousel fini ; garde les pauses > 10 s (exercice)."""
import re, subprocess, sys
src, dst = sys.argv[1], sys.argv[2]
COUPE, DEBUT = 3.5, 0.8
dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src],capture_output=True,text=True).stdout)
log = subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",src,"-af","silencedetect=n=-45dB:d=3","-f","null","-"],capture_output=True,text=True).stderr
s = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
e = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
coupes = []
for a, b in zip(s, e):
    d = b - a
    if d > 10 or d < 4.5: continue
    if b >= dur - 0.05:            # fin de vidéo : garder 2 s après la voix
        coupes.append((a + 2.0, dur)); continue
    fin = b - DEBUT
    coupes.append((fin - COUPE, fin))
garder, t = [], 0.0
for a, b in coupes:
    garder.append((t, a)); t = b
if t < dur - 0.05: garder.append((t, dur))
import os, tempfile
tmp = tempfile.mkdtemp()
parts = []
for i, (a, b) in enumerate(garder):
    pp = os.path.join(tmp, f"p{i:02d}.mp4"); parts.append(pp)
    subprocess.run(["ffmpeg","-v","error","-y","-threads","2","-ss",f"{a:.3f}","-i",src,"-t",f"{b-a:.3f}",
                    "-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","160k","-ar","48000",pp],check=True)
lst = os.path.join(tmp, "l.txt"); open(lst,"w").write("".join(f"file '{x}'\n" for x in parts))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",lst,"-c","copy","-movflags","+faststart",dst],check=True)
nd = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",dst],capture_output=True,text=True).stdout)
print(f"{src}: {dur:.1f} s -> {nd:.1f} s, {len(coupes)} coupes, pauses gardées : {[round(b-a,1) for a,b in zip(s,e) if b-a>10]}")
