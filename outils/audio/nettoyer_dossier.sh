#!/usr/bin/env bash
# Nettoie sur place toutes les vidéos MP4 d'un dossier (voir LISEZMOI.md) : outils/audio/nettoyer_dossier.sh DOSSIER
set -euo pipefail
ici="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"
resume="${GITHUB_STEP_SUMMARY:-/dev/stdout}"
mapfile -d '' videos < <(find "$1" -name '*.mp4' -print0 | sort -z)
(( ${#videos[@]} )) || { echo "::error::Aucune vidéo dans l'artefact"; exit 1; }
for v in "${videos[@]}"; do
  options=()
  [ -f "$(dirname "$v")/narration.wav" ] && options=(--narration "$(dirname "$v")/narration.wav")
  rm -f "$tmp/propre.mp4"
  python "$ici/retirer_craie.py" "$v" "$tmp/propre.mp4" "${options[@]}" | tee "$tmp/bilan.json"
  echo "- \`$(cat "$tmp/bilan.json")\`" >> "$resume"
  [ -f "$tmp/propre.mp4" ] || { echo "Aucun son de craie : vidéo inchangée."; continue; }
  a=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 "$v")
  b=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$tmp/propre.mp4")
  python -c "import sys; a, b = map(float, sys.argv[1:]); sys.exit(abs(a - b) > 0.1)" "$a" "$b" \
    || { echo "::error::Durée changée : $a s puis $b s"; exit 1; }
  mv "$tmp/propre.mp4" "$v"
done
