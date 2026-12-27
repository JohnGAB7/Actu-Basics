#!/bin/bash
# usage: zipstat.sh N slug art_fr art_en
set -e
N=$1; S=$2; L=/mnt/project-files/actu-basics/parcours-statistique/video-0$N-$S
mkdir -p "$L"; W=/tmp/stz/$N; rm -rf $W; mkdir -p $W; cd $W
for pair in "fr:$3" "en:$4"; do
  l=${pair%%:*}; a=${pair#*:}
  gh api repos/JohnGAB7/Actu-Basics/actions/artifacts/$a/zip > a.zip
  unzip -q -o a.zip -d x; rm a.zip
  d=$(dirname $(find x -path "*/$l/video.mp4"))
  mkdir -p z; mv $d/video.mp4 z/parcours-statistique-0$N-$S-$l.mp4; mv $d/sous-titres.srt z/parcours-statistique-0$N-$S-$l.srt; mv $d/miniature.jpg z/miniature-$l.jpg
  (cd z && zip -q -0 ../parcours-statistique-0$N-$S-$l.zip *); unzip -tq parcours-statistique-0$N-$S-$l.zip
  cp parcours-statistique-0$N-$S-$l.zip "$L/"; rm -rf z x parcours-statistique-0$N-$S-$l.zip
done
ls -la "$L"
