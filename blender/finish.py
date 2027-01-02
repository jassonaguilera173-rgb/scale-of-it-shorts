"""Finish a 3D Short: place narration, synthesise sound, draw captions and the live counter, encode 1080x1920.
Usage: python finish.py episodes/kitten FRAMES_DIR VOICE_DIR out.mp4 [first_seconds]
episode.py in the episode folder defines SHOTS (name, seconds), STARTS (narration line starts), counter(t), HITS (time, kind)."""
import sys, os, json, subprocess, importlib.util, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
ep, frames, voice, out = sys.argv[1:5]; sys.argv[:] = [x for x in sys.argv if x != '--sound'] + ['--sound'] * ('--sound' in sys.argv); HERE = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location('episode', f'{ep}/episode.py'); E = importlib.util.module_from_spec(sp); sp.loader.exec_module(E)
FPS, SR, W, H = 24, 48000, 1080, 1920
files, kinds = [], []
for sh in E.SHOTS:      # (shot, seconds) or (label, seconds, [(shot, frame), ...]) to reuse frames of other shots
    src = sh[2] if len(sh) > 2 else [(sh[0], i) for i in range(round(sh[1] * FPS))]; files += [f'{frames}/{n}_{i:04d}.png' for n, i in src]; kinds += [sh[0]] * len(src)
total = len(files) / FPS; work = out + '.work'; os.makedirs(work, exist_ok=True)

# ---- narration: cut each line from the take, nudge the tempo, place it ----
a = json.load(open(f'{voice}/align.json')); txt = ''.join(a['characters']); cs, ce = a['character_start_times_seconds'], a['character_end_times_seconds']
lines = [l for _, l in json.load(open(f'{ep}/lines.json'))]; F = E.TEMPO; pos = 0; words = []; filt = [f'[0:a]asplit={len(lines)}' + ''.join(f'[r{k}]' for k in range(len(lines)))]
for k, (l, at) in enumerate(zip(lines, E.STARTS)):
    i = txt.index(l, pos); pos = i + len(l); s0 = max(0, cs[i] - .04); e0 = ce[pos - 1] + .10
    room = (E.STARTS[k + 1] if k + 1 < len(lines) else total) - at - .06; F = max(E.TEMPO, (e0 - s0) / room)      # a slower take is sped up just enough to fit its slot
    if F > 1.25: sys.exit(f'line {k} needs tempo {F:.2f} to fit {room:.2f}s: {l}')
    if F > E.TEMPO: print(f'line {k}: tempo {F:.2f}')
    filt.append(f'[r{k}]atrim={s0:.3f}:{e0:.3f},asetpts=PTS-STARTPTS,rubberband=tempo={F:.4f},afade=t=in:d=0.015,afade=t=out:st={(e0 - s0) / F - .05:.3f}:d=0.05,adelay={int(at * 1000)}[s{k}]')
    j = i
    for w in l.split(' '): words.append((w, at + (cs[j] - s0) / F, at + (ce[j + len(w) - 1] - s0) / F, k)); j += len(w) + 1
filt.append(''.join(f'[s{k}]' for k in range(len(lines))) + f'amix=inputs={len(lines)}:normalize=0,apad=whole_dur={total},atrim=0:{total}[o]')
run = lambda *c: subprocess.run(c, check=True); ff = ['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error']
run(*ff, '-i', f'{voice}/raw.mp3', '-filter_complex', ';'.join(filt), '-map', '[o]', '-ar', str(SR), '-ac', '1', f'{work}/placed.wav')
run('bash', f'{HERE}/../tools/voice-chain.sh', f'{work}/placed.wav', f'{work}/voice.wav', '0', f'{total}', 'podcast')

# ---- sound: everything synthesised here, so there are no rights to clear ----
n = int(total * SR); mix = np.zeros(n); rng = np.random.default_rng(3)
def put(x, t, g):
    i = int(t * SR); x = x[:max(0, n - i)]; mix[i:i + len(x)] += x * g
def env(d, a, r): t = np.arange(int(d * SR)) / SR; return t, np.minimum(1, t / a) * np.exp(-t / r)
def low(x, k): c = np.ones(k) / k; return np.convolve(x, c, 'same')
def pluck(f, d=1.1):   # plucked string
    p = int(SR / f); b = low(rng.uniform(-1, 1, p), 5); o = np.zeros(int(d * SR))
    for i in range(0, len(o), p): m = min(p, len(o) - i); o[i:i + m] = b[:m]; b = .5 * (b + np.roll(b, 1)) * .992
    return o
def whoosh(d=.7): t = np.arange(int(d * SR)) / SR; x = rng.normal(0, 1, len(t)); y = low(x, 12) - low(x, 90); return y * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2 * 3
def boom(d=1.8): t, e = env(d, .004, .5); return np.sin(2 * np.pi * (38 * t + 9 * (1 - np.exp(-t * 14)))) * e + low(rng.normal(0, 1, len(t)), 160) * e * 4
def pop(f=240): t, e = env(.45, .004, .11); return np.sin(2 * np.pi * (f * t + f * .05 * np.sin(2 * np.pi * 9 * t) + f * .9 * t * t)) * e
def purr(d): t = np.arange(int(d * SR)) / SR; x = low(rng.normal(0, 1, len(t)), 60) * 8; am = np.clip(np.sin(2 * np.pi * 25 * t), 0, 1) ** 1.5; br = .55 + .45 * np.sin(2 * np.pi * .45 * t); return x * am * br * np.minimum(1, np.minimum(t, d - t) / .25)
def bell(g=1.0):       # small collar bell: high partials that do not line up
    t, e = env(.9, .001, .16); return g * sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in ((2730, 1, .30), (4120, .7, .2), (5480, .45, .14), (7350, .25, .08), (2790, .5, .26)))
def clang(g=1.0):      # hollow metal can
    t, e = env(1.4, .001, .3); return g * (sum(a * np.sin(2 * np.pi * f * t + a) * np.exp(-t / d) for f, a, d in ((196, 1, .35), (331, .8, .3), (523, .7, .22), (871, .5, .16), (1290, .4, .12), (2110, .25, .08))) + low(rng.normal(0, 1, len(t)), 6) * np.exp(-t / .03) * 2)
def rattle(d):         # dry food pouring
    x = np.zeros(int(d * SR)); m = np.arange(int(.02 * SR)) / SR
    for i in rng.integers(0, len(x) - len(m), int(d * 230)): x[i:i + len(m)] += rng.uniform(.1, .5) * np.sin(2 * np.pi * rng.uniform(900, 2600) * m) * np.exp(-m / .004)
    return x * np.interp(np.arange(len(x)) / SR, (0, .4, d - .5, d), (0, 1, 1, 0))
def rewind(d):          # tape spooling back
    t = np.arange(int(d * SR)) / SR; f = 500 + 1500 * (t / d) + 260 * np.sin(2 * np.pi * 15 * t); p = 2 * np.pi * np.cumsum(f) / SR; return (np.sin(p) * .5 + np.sin(p * 1.51) * .3 + low(rng.normal(0, 1, len(t)), 8)) * np.clip(np.sin(2 * np.pi * 15 * t) + .8, 0, 1) * np.minimum(1, np.minimum(t, d - t) / .06)
def crickets(d): t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * 4300 * t) * np.clip(np.sin(2 * np.pi * 31 * t), 0, 1) * (np.sin(2 * np.pi * 1.45 * t) > .1) * np.minimum(1, np.minimum(t, d - t) / .3)
def wind(d):            # slow gusts
    t = np.arange(int(d * SR)) / SR; x = low(rng.normal(0, 1, len(t)), 40) * 6; return x * (.6 + .4 * np.sin(2 * np.pi * .31 * t + 1)) * np.minimum(1, np.minimum(t, d - t) / .4)
def zap(d=.5): t = np.arange(int(d * SR)) / SR; return np.sign(np.sin(2 * np.pi * 60 * t)) * rng.uniform(0, 1, len(t)) * (low(rng.normal(0, 1, len(t)), 900) > 0) * np.exp(-t / (d * .5))
def knock(g=1.0): t, e = env(.3, .001, .05); return g * (np.sin(2 * np.pi * 150 * t) + .5 * np.sin(2 * np.pi * 237 * t)) * e + g * low(rng.normal(0, 1, len(t)), 10) * np.exp(-t / .012) * 2
def ding(f=1046): t, e = env(1.6, .002, .45); return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / .2)) * e
def hum(d, f=55): t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.01 * t) + .25 * np.sin(2 * np.pi * f * 3.02 * t)) * (.8 + .2 * np.sin(2 * np.pi * .7 * t)) * np.minimum(1, np.minimum(t, d - t) / .4)
def splash(d=1.1): t = np.arange(int(d * SR)) / SR; x = rng.normal(0, 1, len(t)); return (low(x, 5) - low(x, 50)) * np.minimum(1, t / .02) * np.exp(-t / (d * .3)) * 1.6
def waves(d): t = np.arange(int(d * SR)) / SR; x = rng.normal(0, 1, len(t)); return (low(x, 14) - low(x, 160)) * (.35 + .65 * np.clip(np.sin(2 * np.pi * .23 * t), 0, 1) ** 2) * np.minimum(1, np.minimum(t, d - t) / .4) * 2
def click(): t, e = env(.08, .0005, .01); return np.sin(2 * np.pi * 1900 * t) * e + rng.normal(0, 1, len(t)) * np.exp(-t / .003)
def engine(d, f=42): t = np.arange(int(d * SR)) / SR; p = 2 * np.pi * np.cumsum(f * (1 + .04 * np.sin(2 * np.pi * .8 * t))) / SR; return np.tanh(3 * np.sin(p) * (1 + .4 * np.sin(p / 2))) * .5 * np.minimum(1, np.minimum(t, d - t) / .3)
def siren(d): t = np.arange(int(d * SR)) / SR; p = 2 * np.pi * np.cumsum(760 + 260 * np.sin(2 * np.pi * .55 * t)) / SR; return np.sin(p) * np.minimum(1, np.minimum(t, d - t) / .4)
N = lambda m: 440 * 2 ** ((m - 69) / 12); ch = E.CHORDS; beat = 60 / E.BPM
for b in range(int(total / beat) + 1):
    c = ch[(b // 4) % len(ch)]; t = b * beat; put(pluck(N(c[0] - 12)), t, .30 if b % 2 == 0 else .0)
    for q in (0, .5):
        put(pluck(N(c[1 + (b * 2 + int(q * 2)) % (len(c) - 1)] + 12), .6), t + q * beat, .13)
for a_, b_, g in getattr(E, 'QUIET', ()): mix[int(a_ * SR):int(b_ * SR)] *= g
KIND = dict(wind=(wind, .09), zap=(zap, .16), knock=(knock, .55), ding=(ding, .16), hum=(hum, .09), splash=(splash, .28), waves=(waves, .10), click=(click, .22), engine=(engine, .09), siren=(siren, .03), rewind=(rewind, .20), bell=(bell, .13), clang=(clang, .20), rattle=(rattle, .16), crickets=(crickets, .025), whoosh=(whoosh, .22), boom=(boom, .55), pop=(pop, .28))
for h in E.HITS:
    if h[1] == 'purr': put(purr(h[2]), h[0], .30); continue
    f, g = KIND[h[1]]; put(f(*h[2:]), h[0], g)
mix = np.tanh(mix); w = wave.open(f'{work}/fx.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32000).astype('<i2').tobytes()); w.close()
run(*ff, '-i', f'{work}/voice.wav', '-i', f'{work}/fx.wav', '-filter_complex',
    f'[0]asplit[v][k];[1]volume=.85[m];[m][k]sidechaincompress=threshold=.04:ratio=5:attack=15:release=260[d];[v][d]amix=2:normalize=0,afade=t=out:st={total - .25}:d=0.25,loudnorm=I=-14:TP=-1.5:LRA=7[o]', '-map', '[o]', '-ar', str(SR), f'{work}/mix.wav')

# ---- captions and counter ----
def font(sz, wt=900):
    f = ImageFont.truetype(f'{HERE}/Montserrat.ttf', sz); f.set_variation_by_axes([wt]); return f
CAP, NUM, SUB, NIGHT = font(82), font(104), font(38, 800), font(40, 800)
words.sort(key=lambda x: x[1]); groups = []; cur = []
for w_ in words:   # up to 3 words or 17 letters per caption, never across a sentence
    if cur and (len(cur) == 3 or sum(len(x[0]) + 1 for x in cur) + len(w_[0]) > 17 or cur[-1][3] != w_[3] or cur[-1][0][-1] in '.,'): groups.append(cur); cur = []
    cur.append(w_)
groups.append(cur)
def caption(d, t):
    for gi, g in enumerate(groups):
        end = min(g[-1][2] + .35, groups[gi + 1][0][1] if gi + 1 < len(groups) else 99)
        if g[0][1] <= t < end:
            tw = [x[0].upper().rstrip('.,') for x in g]; sp_ = 24; ws = [d.textlength(x, CAP) for x in tw]; x = (W - sum(ws) - sp_ * (len(ws) - 1)) / 2
            k = min(1, (t - g[0][1]) / .10); y = 1330 + (1 - k) * 22
            for q, s, wd in zip(g, tw, ws):
                d.text((x, y + 5), s, font=CAP, fill=(0, 0, 0, 150), stroke_width=11, stroke_fill=(0, 0, 0, 150)); d.text((x, y), s, font=CAP, fill='#ffd21f' if q[1] <= t < q[2] + .06 else 'white', stroke_width=9, stroke_fill='#10131c'); x += wd + sp_
            return
def hud(d, t):
    c = E.counter(t)
    if not c: return
    night, num, sub = c; y = 235
    tw = d.textlength(night, NIGHT); d.rounded_rectangle((W / 2 - tw / 2 - 30, y, W / 2 + tw / 2 + 30, y + 62), 31, fill='#e8323c'); d.text((W / 2, y + 31), night, font=NIGHT, fill='white', anchor='mm')
    wide = d.textlength(num, NUM); big = NUM if wide <= W - 130 else font(int(104 * (W - 130) / wide))   # long counters shrink to fit
    d.text((W / 2, y + 130), num, font=big, fill='white', anchor='mm', stroke_width=9, stroke_fill='#10131c')
    if sub: d.text((W / 2, y + 215), sub, font=SUB, fill='#ffd21f', anchor='mm', stroke_width=6, stroke_fill='#10131c')
def tag(d, t):         # small on-screen prompt near the end
    a_, b_, s = getattr(E, 'TAG', (9e9, 0, ''))
    if a_ <= t < b_:
        k = min(1, (t - a_) / .15); tw = d.textlength(s, CAP) * .62; f = font(50); y = 215 - (1 - k) * 60; d.rounded_rectangle((W / 2 - tw / 2 - 40, y, W / 2 + tw / 2 + 40, y + 88), 44, fill='#e8323c'); d.text((W / 2, y + 44), s, font=f, fill='white', anchor='mm')
load = lambda p: np.array(Image.open(p).convert('RGB'))
def between(p):
    """In-between frame from its two rendered neighbours, moving pixels along the optical flow both ways."""
    import cv2
    k = int(p[-8:-4]); a, b = (p[:-8] + f'{q:04d}.png' for q in (k - 1, k + 1)); A, B = load(a), load(b); ga, gb = (cv2.cvtColor(x, cv2.COLOR_RGB2GRAY) for x in (A, B))
    dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); fw, bw = dis.calc(ga, gb, None), dis.calc(gb, ga, None)
    yy, xx = np.mgrid[0:A.shape[0], 0:A.shape[1]].astype('f'); wp = lambda im, f: cv2.remap(im, xx - f[..., 0] * .5, yy - f[..., 1] * .5, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype('f')
    x, y = wp(A, fw), wp(B, bw); d = np.abs(x - y).max(2, keepdims=True); m = np.clip((d - 40) / 60, 0, 1)      # where the two disagree, trust the nearer earlier frame
    return np.clip(x * (.5 + .5 * m) + y * (.5 - .5 * m), 0, 255).astype('uint8')
def tape(im, i):        # rewind look: torn rows, colour split, scan lines
    r = np.random.default_rng(i); o = np.array(im); o[..., 0] = np.roll(o[..., 0], 14, 1); o[..., 2] = np.roll(o[..., 2], -14, 1)
    for _ in range(7): y = r.integers(0, H - 160); h = r.integers(20, 160); o[y:y + h] = np.roll(o[y:y + h], r.integers(-120, 120), 1)
    o[::6] = (o[::6] * .72).astype('uint8'); return Image.fromarray(o)
lim = float(sys.argv[5]) if len(sys.argv) > 5 and sys.argv[5][0] != '-' else 1e9
if '--sound' in sys.argv: sys.exit(0)
enc = subprocess.Popen(ff + ['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f'{work}/mix.wav', '-vf', 'unsharp=5:5:0.5,noise=alls=3:allf=t', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
for i, p in enumerate(files):
    if i / FPS > lim: break
    im = Image.fromarray(load(p) if os.path.exists(p) else between(p)).resize((W, H), Image.LANCZOS)
    if kinds[i] == 'rewind': im = tape(im, i)
    d = ImageDraw.Draw(im, 'RGBA'); hud(d, i / FPS); tag(d, i / FPS); caption(d, i / FPS); enc.stdin.write(im.tobytes())
enc.stdin.close(); enc.wait(); print(out, f'{total:.2f}s', 'line ends', [round(max(x[2] for x in words if x[3] == k), 2) for k in range(len(lines))], 'missing frames', sum(not os.path.exists(p) for p in files))
