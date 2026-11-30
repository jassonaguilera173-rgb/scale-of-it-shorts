#!/usr/bin/env bash
# Clean up and strengthen a phone narration, keeping it natural (no voice changing).
# Usage: voice-chain.sh input.m4a output.wav [start_seconds] [duration_seconds] [preset: natural|podcast]
set -euo pipefail
in="$1"; out="$2"; ss="${3:-0}"; dur="${4:-}"; preset="${5:-podcast}"
if [ "$preset" = "podcast" ]; then
filters=(
  "highpass=f=75"                                   # cut rumble
  "afftdn=nr=22:nf=-40:tn=1"                        # stronger noise removal
  "agate=threshold=0.02:ratio=3:attack=3:release=120:range=0.08"  # dry: pull room echo down between words
  "lowshelf=f=130:g=4"                              # close-mic "proximity" warmth and weight
  "equalizer=f=300:t=q:w=1.0:g=-4"                  # remove boxy room/phone sound
  "equalizer=f=2200:t=q:w=1.4:g=-1"                 # smooth harshness
  "equalizer=f=4500:t=q:w=1.0:g=4"                  # crisp presence
  "highshelf=f=11000:g=3"                           # air / sparkle
  "deesser=i=0.5:m=0.5:f=0.5"                       # tame s sounds after the boost
  "acompressor=threshold=-24dB:ratio=4:attack=4:release=90:makeup=4"   # podcast-style even level
  "acompressor=threshold=-12dB:ratio=8:attack=1:release=50"           # catch peaks
  "loudnorm=I=-14:TP=-1.5:LRA=4"                    # Shorts loudness, tight range
)
else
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
fi
chain=$(IFS=,; echo "${filters[*]}")
args=(-y -hide_banner -loglevel error -ss "$ss")
[ -n "$dur" ] && args+=(-t "$dur")
ffmpeg "${args[@]}" -i "$in" -af "$chain" -ar 48000 -ac 1 "$out"
