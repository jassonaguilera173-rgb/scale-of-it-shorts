#!/bin/bash
# Draft stills of every shot as one contact sheet. Usage: try3d.sh SCENE out.png "SHOT:FRAME,FRAME,..." ...
cd "$(dirname "$0")/../blender"; S=$1; O=$2; shift 2; T=$(mktemp -d); export LAND=${LAND:-$HOME/.cache/land/land.json}
one() { S=$1; T=$2; IFS=: read n fs <<< "$3"; for f in ${fs//,/ }; do ~/.venv3d/bin/python -W ignore $S.py $n $T $f $f 1 --draft > $T/$n.log 2>&1 || { echo "FAILED $n"; grep -v WARNING $T/$n.log | tail -4; }; done; }
export -f one; printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'one "$0" "$1" "$2"' $S $T {}
montage $(ls -tr $T/*.png) -tile 7x -geometry 270x480+3+3 $O 2>/dev/null || ~/.venv3d/bin/python - $T $O <<'P'
import sys,glob,os; from PIL import Image
f=sorted((p for p in glob.glob(sys.argv[1]+'/*.png') if not os.path.basename(p).startswith('_')),key=lambda p:p); n=min(7,len(f)); r=-(-len(f)//n); im=Image.new('RGB',(n*276,r*486))
for i,p in enumerate(f): im.paste(Image.open(p).convert('RGB').resize((270,480)),((i%n)*276,(i//n)*486))
im.save(sys.argv[2]); print([os.path.basename(p)[:-4] for p in f])
P
