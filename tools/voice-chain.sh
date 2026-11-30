#!/usr/bin/env bash
# Clean up and strengthen a phone narration, keeping it natural (no voice changing).
# Usage: voice-chain.sh input.m4a output.wav [start_seconds] [duration_seconds]
set -euo pipefail
in="$1"; out="$2"; ss="${3:-0}"; dur="${4:-}"
filters=(
  "highpass=f=85"                                   # cut rumble, handling noise
  "afftdn=nr=14:nf=-42:tn=1"                        # broadband noise reduction, tracks the room
  "agate=threshold=0.012:ratio=2:attack=5:release=150"  # gently lower room tone between phrases
  "equalizer=f=160:t=q:w=1.0:g=2"                   # warmth / chest
  "equalizer=f=380:t=q:w=1.2:g=-2.5"                # remove boxy phone mud
  "equalizer=f=3500:t=q:w=1.2:g=3"                  # presence, clarity
  "highshelf=f=9500:g=1.5"                          # a little air
  "deesser=i=0.35:m=0.5:f=0.5"                      # tame harsh s sounds
  "acompressor=threshold=-21dB:ratio=3.5:attack=8:release=120:makeup=3"  # steady, stronger delivery
  "loudnorm=I=-14:TP=-1.5:LRA=6"                    # Shorts loudness
)
chain=$(IFS=,; echo "${filters[*]}")
args=(-y -hide_banner -loglevel error -ss "$ss")
[ -n "$dur" ] && args+=(-t "$dur")
ffmpeg "${args[@]}" -i "$in" -af "$chain" -ar 48000 -ac 1 "$out"
