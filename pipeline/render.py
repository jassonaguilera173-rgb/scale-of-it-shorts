#!/usr/bin/env python3
"""Render one 3D episode to video.mp4.

Usage: render.py EPISODE_DIR [--frames] [--redo SHOT ...] [--wait]
episode.json needs "scene": NAME. The shots are in blender/NAME.py and the timings in blender/episodes/NAME/.
EPISODE_DIR/voice must hold raw.mp3 and align.json from the narration step.
Takes about 2 hours for 70 seconds on 4 CPUs, so start it in the background. Finished frames are kept in EPISODE_DIR/frames
and skipped, so after a stop run the same command again. After changing a shot's code or length, name it with --redo.
--wait starts nothing: it waits up to 9 minutes for a running render. Exit code 0 is done, 75 still running, 1 failed.
"""
import glob, importlib.util, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = os.path.join(os.environ.get("VENV3D", os.path.expanduser("~/.venv3d")), "bin", "python")
WORKERS = 3  # about 3 GB of memory each


def needed(ep_dir):
    """Every frame the video uses, as (shot, frame number), in the same order finish.py uses."""
    spec = importlib.util.spec_from_file_location("episode", f"{ep_dir}/episode.py")
    e = importlib.util.module_from_spec(spec); spec.loader.exec_module(e)
    return [f for s in e.SHOTS for f in (s[2] if len(s) > 2 else [(s[0], i) for i in range(round(s[1] * 24))])]


def missing(want, frames):
    """Frames finish.py could not draw: neither rendered nor between two rendered neighbours."""
    has = lambda s, i: os.path.exists(f"{frames}/{s}_{i:04d}.png")
    return sorted({(s, i) for s, i in want if not has(s, i) and not (has(s, i - 1) and has(s, i + 1))})


def alive(pid_file, frames):
    """True while a render, or a Blender it left behind, is still working on this episode."""
    try:
        pid = open(pid_file).read().strip()
    except OSError:
        return False
    for p in glob.glob("/proc/[0-9]*/cmdline"):
        try:
            cmd = open(p).read().split("\0")
        except OSError:
            continue
        if p.split("/")[2] != str(os.getpid()) and (frames in cmd or (p.split("/")[2] == pid and any("render.py" in c for c in cmd))):
            return True
    return False


def main(argv):
    d = os.path.abspath(argv[0]); frames, out, pid = f"{d}/frames", f"{d}/video.mp4", f"{d}/render.pid"
    redo = argv[argv.index("--redo") + 1:] if "--redo" in argv else []
    scene = json.load(open(f"{d}/episode.json"))["scene"]
    if not re.fullmatch(r"[a-z0-9_]+", scene):
        sys.exit(f"scene name '{scene}' may only have small letters, digits and _")
    code, ep_dir = f"{ROOT}/blender/{scene}.py", f"{ROOT}/blender/episodes/{scene}"
    want = needed(ep_dir)
    if "--wait" in argv:
        for _ in range(108):
            if not alive(pid, frames):
                print("done" if os.path.exists(out) else f"stopped, {len(missing(want, frames))} frames missing: read {d}/*.log and run it again")
                return 0 if os.path.exists(out) else 1
            time.sleep(5)
        print(f"still running, {len(missing(want, frames))} of {len(set(want))} frames to go")
        return 75
    if alive(pid, frames):
        sys.exit("this episode is already rendering")
    for f in ("raw.mp3", "align.json"):
        if not os.path.exists(f"{d}/voice/{f}"):
            sys.exit(f"voice/{f} is missing: narrate first")
    os.makedirs(frames, exist_ok=True)
    with open(pid, "w") as f:
        f.write(str(os.getpid()))
    if os.path.exists(out):
        os.remove(out)  # an old cut must never pass for the new one
    for s in redo:
        [os.remove(p) for p in glob.glob(f"{frames}/{glob.escape(s)}_[0-9]*.png")]
    count = {}
    for s, i in missing(want, frames):
        count[s] = count.get(s, 0) + 1

    def shot(s):
        with open(f"{d}/{s}.log", "a") as log:
            return s, subprocess.run([PY, "-W", "ignore", code, s, frames], stdout=log, stderr=log).returncode

    t0 = time.time()
    with ThreadPoolExecutor(WORKERS) as pool:  # longest shots first, so the last one does not run alone
        for s, rc in pool.map(shot, sorted(count, key=lambda s: -count[s])):
            print(f"{s}: {'ok' if rc == 0 else f'FAILED, see {d}/{s}.log'} ({(time.time() - t0) / 60:.0f} min)", flush=True)
    if left := missing(want, frames):
        sys.exit(f"{len(left)} frames are missing, first {left[0]}. Run the same command again.")
    if "--frames" in argv:  # stop here, so that smear.py can look for in-between frames that need rendering too
        os.remove(pid); return 0
    tmp = f"{d}/cut.mp4"
    if subprocess.run([PY, f"{ROOT}/blender/finish.py", ep_dir, frames, f"{d}/voice", tmp]).returncode:
        sys.exit("finish.py failed")
    os.replace(tmp, out); os.remove(pid); print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
