#!/usr/bin/env bash
# Render the TikTok combined cuts and Instagram singles. Usage: render-all.sh out_dir [chromium_path]
set -euo pipefail
out="$1"; browser="${2:-/opt/pw-browsers/chromium}"
cd "$(dirname "$0")/../../remotion"
mkdir -p "$out/tiktok-week1" "$out/instagram-week1"
ids=$(npx remotion compositions src/index.ts --browser-executable="$browser" -q 2>/dev/null | tr ' ' '\n' | grep -E '^(TT|IG)[0-9]')
for id in $ids; do
  dir=tiktok-week1; [[ $id == IG* ]] && dir=instagram-week1
  npx remotion render src/index.ts "$id" "$out/$dir/$id.mp4" --browser-executable="$browser" --concurrency=4 --log=error
done
