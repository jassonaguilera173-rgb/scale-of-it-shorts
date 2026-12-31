#!/bin/bash
# Install Blender and its helpers once per machine. Safe to rerun.
set -e
V="${VENV3D:-$HOME/.venv3d}"
[ -x "$V/bin/python" ] || uv venv -q --python 3.13 "$V"
"$V/bin/python" -c 'import bpy, cv2, numpy, PIL' 2>/dev/null || uv pip install -q --python "$V/bin/python" bpy==5.3.1 numpy pillow opencv-python-headless
"$V/bin/python" -c 'import bpy; print("Blender", bpy.app.version_string, "ready")'
