#!/usr/bin/env bash
# Zet eigen muziek (+ geluidjes) onder een stille reel, zonder opnieuw te renderen. Luidheid -14 LUFS.
# bash shared/animatie/mux.sh <stil.mp4> <muziek.wav> <uit.mp4> [<sfx-naam>@<seconde>@<volume> …]
set -euo pipefail
D="$(cd "$(dirname "$0")" && pwd)"; v=$1; m=$2; o=$3; shift 3
in=(-i "$v" -i "$m"); fl="[1:a]volume=1[m];"; l="[m]"; n=2
for x in "$@"; do IFS=@ read -r f t g <<<"$x"; in+=(-i "$D/sfx/$f.wav"); ms=$(python3 -c "print(int($t*1000))"); fl+="[$n:a]aformat=channel_layouts=stereo,volume=$g,adelay=$ms|$ms[a$n];"; l+="[a$n]"; n=$((n+1)); done
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$v")
ffmpeg -y -loglevel error "${in[@]}" -filter_complex "$fl${l}amix=inputs=$((n-1)):normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=44100,alimiter=limit=0.8:level=false[o]" -map 0:v -map "[o]" -c:v copy -c:a aac -b:a 192k -movflags +faststart -t "$d" "$o"
echo "✓ $o ($(du -m "$o" | cut -f1) MB)"
