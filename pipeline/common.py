"""Shared helpers: config, ledger, text similarity and video fingerprints."""
import json, os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
STOP = set("a an the of to in on at is are was were do does did would could can will if how what when why who we you your it its really actually so and or for from with".split())


def config():
    return json.load(open(os.path.join(HERE, "config.json")))


def load_ledger(cfg):
    if os.path.exists(cfg["ledger"]):
        return json.load(open(cfg["ledger"]))
    return {"videos": []}


def save_ledger(cfg, ledger):
    os.makedirs(os.path.dirname(cfg["ledger"]), exist_ok=True)
    tmp = cfg["ledger"] + ".tmp"
    with open(tmp, "w") as f:
        json.dump(ledger, f, indent=1)
    os.replace(tmp, cfg["ledger"])


def words(text):
    text = re.sub(r"#\w+", " ", text.lower())
    out = {w[:-1] if w.endswith("s") and len(w) > 3 else w for w in re.findall(r"[a-z0-9]+", text)}
    return out - STOP


def overlap(a, b):
    """Share of meaningful words two texts have in common (0 to 1)."""
    a, b = words(a), words(b)
    return len(a & b) / len(a | b) if a and b else 0.0


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path], capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def fingerprint(path, n=16):
    """256-bit difference hashes of n frames from the first 80% (the end card repeats by design)."""
    dur = float(probe(path)["format"]["duration"]) * 0.8
    raw = subprocess.run(["ffmpeg", "-v", "error", "-t", f"{dur}", "-i", path, "-vf", f"fps={n / dur},scale=17:16:flags=area,format=gray",
                          "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    out = []
    for i in range(0, len(raw) - 271, 272):
        f, bits = raw[i:i + 272], 0
        for y in range(16):
            for x in range(16):
                bits = bits << 1 | (f[y * 17 + x] > f[y * 17 + x + 1] + 1)
        out.append(f"{bits:064x}")
    return out


def frame_match(a, b):
    """Share of frames in a that have a near-identical frame in b. Almost blank frames are ignored."""
    ones = lambda v: bin(v).count("1")
    a, b = [int(x, 16) for x in a], [int(x, 16) for x in b]
    a = [x for x in a if ones(x) >= 12]
    # the allowed difference scales with how much is in the frame, so dark, sparse frames do not all match each other
    return sum(any(ones(x ^ y) <= 0.3 * max(ones(x), ones(y)) for y in b) for x in a) / len(a) if a else 0.0
