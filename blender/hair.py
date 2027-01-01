"""Episode: Her Hair Grew a Mile. Then It Saved the Town.  Usage: python hair.py SHOT OUT_DIR [first] [last] [step] [--draft]
People face +Y at yaw 0. River scenes: near bank y < 0, water at z = -3, far bank y > 22."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from hole import street_set
FPS = 24
SHOTS = {'hook': 2.95, 'hold': 1.15, 'cut': 2.65, 'wish': 2.15, 'year': 2.45, 'minute': 2.8, 'door': 1.65, 'block': 2.1, 'mile': 2.45, 'laugh': 1.65, 'storm': 3.25, 'side': 2.6, 'apple': 3.6, 'strands': 2.15, 'tons': 1.8, 'throw': 3.0, 'cross': 1.65, 'moral': 3.5, 'cta': 3.9}
FAST = {'storm', 'throw', 'hold', 'cross'}
RED = '#d4521c'
IVY = dict(skin='#f4cba8', hair=RED, shirt='#2fae7a', pants='#5a4fb0', shoes='#ffffff', scale=.68, head=1.45)
def put(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw; return p
def ivy(face='happy', style='long'):
    p = person(face=face, style=style, **IVY); lids(p); stand(p); fr = mat('freck', '#d8905c', .8); [ball((.006, .003, .006), (s * x, y, z), fr, p['head'], seg=8) for s in (1, -1) for x, y, z in ((.055, .160, .112), (.078, .148, .118), (.066, .156, .098))]; bm = mat('strap', '#ffd23a', .7); [tube([(s * .09, .118, .06), (s * .095, .130, .28), (s * .10, .085, .50)], .014, bm, p['body']) for s in (1, -1)]; return p
CAST = [dict(skin='#8a5636', hair='#1a1210', shirt='#ffb02e', pants='#3a4f7a', style='short'), dict(skin='#f0c9a4', hair='#dcdce2', shirt='#7a6fd0', pants='#5a4a6a', style='bun', glasses=True, scale=.94), dict(skin='#e0a882', hair='#5a3018', shirt='#e0483a', pants='#3f4450', style='short', stache='#5a3018'), dict(skin='#c98a62', hair='#1c120e', shirt='#3fa0e0', pants='#f0e4d0', style='long', scale=.96), dict(skin='#f4d0b0', hair='#e8c060', shirt='#ff7fb0', pants='#4a6fa0', style='long', scale=.66, head=1.45), dict(skin='#8a5636', hair='#1a1210', shirt='#5fc06a', pants='#8a5a34', style='curly', scale=.68, head=1.45)]
def folk(i, face='happy'): p = person(face=face, **CAST[i % 6]); lids(p); stand(p); return p
class Path:
    """Smooth curve through points, looked up by distance."""
    def __init__(s, pts, n=24):
        P = [Vector(p) for p in pts]; P = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]; Q = []
        for i in range(1, len(P) - 2):
            a, b, c, d = P[i - 1:i + 3]; Q += [.5 * ((2 * b) + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3) for u in np.linspace(0, 1, n, endpoint=False)]
        Q.append(P[-2]); s.P = np.array([tuple(q) for q in Q], 'f'); s.S = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(s.P, axis=0), axis=1))]); s.L = float(s.S[-1])
    def at(s, d): return np.stack([np.interp(d, s.S, s.P[:, i]) for i in range(3)], -1)
def hairmat(col=RED): m = mat('hairm' + col, col, .38, sheen=.5, coat=.35, vary=.22, bump=.35, bump_scale=60); return m
class Lock:
    """A thick lock made of n twisting strands. put(points) lays it along any list of points."""
    def __init__(s, n=14, R_=.06, r=.02, k=60, tw=5.0, m=None, seed=1, tip=.25):
        R = random.Random(seed); s.k, s.tw, s.tip = k, tw, tip; m = m or hairmat(); s.o = []; cu = bpy.data.curves.new('lock', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 2; cu.materials.append(m); s.off = []
        for i in range(n): sp = cu.splines.new('POLY'); sp.points.add(k - 1); q = R_ * math.sqrt((i + .5) / n); s.off.append((q, i * 2.4, R.uniform(.8, 1.2)))
        s.cu = cu; s.ob = bpy.data.objects.new('lock', cu); bpy.context.collection.objects.link(s.ob)
    def put(s, P, wide=1.0):
        P = np.asarray(P, 'f'); d = np.gradient(P, axis=0); T = d / np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); A = np.cross(T, (0, 0, 1)); l = np.linalg.norm(A, axis=1, keepdims=True); A = np.where(l > .05, A / np.maximum(l, 1e-9), np.array((1, 0, 0), 'f')); B = np.cross(A, T); S = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); e = np.clip((S[-1] - S) / max(.3 * S[-1], 1e-6), 0, 1); e = s.tip + (1 - s.tip) * e ** .6
        for sp, (q, a, w) in zip(s.cu.splines, s.off):
            th = a + s.tw * S * w; X = P + (A * np.cos(th)[:, None] + B * np.sin(th)[:, None]) * (q * e * wide)[:, None]; sp.points.foreach_set('co', np.concatenate([X, np.ones((len(X), 1), 'f')], 1).ravel()); sp.points.foreach_set('radius', (.55 + .45 * e).astype('f'))
        s.cu.update_tag()
    def along(s, path, L0, L1, wide=1.0): s.put(path.at(np.linspace(L0, max(L0 + .01, L1), s.k)), wide)
def headpt(p, v): bpy.context.view_layer.update(); return p['head'].matrix_world @ Vector(v)

# ---------- river ----------
def river(storm=False, bridge=None, crowd=True, seed=3):
    """Returns water, bridge pieces, anchor tree top, lights."""
    sky(*((('#33405a', '#5f708a', '#98a8b8') if storm else DAY)), .8 if storm else .95); S = sun((.85, 0, .55), 1.6 if storm else 5, '#cfdcf0' if storm else '#fff0cc', .05 if storm else .01); F = sun((1.1, 0, -.5), 1.9, '#ffeede', .3); gr = mat('grass', '#62b334', .9, bump=.9, bump_scale=3, vary=.3); rk = mat('cliff', '#8a6a50', .95, bump=1, bump_scale=1.6, vary=.35); box((160, 40, .3), (0, -20, -.15), gr); box((160, 60, .3), (0, 52, -.15), gr); R = random.Random(seed)
    for y0, s in ((0, 1), (22, -1)): [blob([((R.uniform(-.8, .8), R.uniform(-.2, .2), R.uniform(-.8, .6)), (R.uniform(.8, 1.3), .5, R.uniform(.7, 1.3))) for _ in range(5)], .16, 3, 'rock').__setattr__('location', (x, y0 - s * .05, -1.7)) for x in np.arange(-16, 17, 1.9)]; box((160, .5, 5), (0, y0 - s * .55, -2.6), rk)
    [o.data.materials.append(rk) for o in bpy.data.objects if o.name.startswith('rock')]; sea = Sea(.26, '#3f93a8', '#1a4a5a'); sea.o.location = (0, 11, -2.9); g = empty(); [house((x, y, 0), c, r, g, seed=i, rot=0) for i, (x, y, c, r) in enumerate(((-14, 36, '#f2c98a', '#8a3a34'), (-3.5, 40, '#a8cfd6', '#4b5563'), (8, 38, '#e9a48d', '#5a4a48'), (19, 37, '#d8e0a0', '#6b4a38')))]; T = [tree((x, y, 0), h, g, i, '#5aa33a') for i, (x, y, h) in enumerate(((-8.5, 30, 6), (13.5, 31, 7), (-20, 30, 7), (24, 29, 6)))]
    tw = mat('tower', '#f4ead4', .7); box((3, 3, 11), (2.4, 46, 5.5), tw, bevel=.1); lathe([(0, 3.4), (2.3, 0), (0, 0)], mat('troof', '#3f7f9a', .5), (2.4, 46, 11), seg=4); cyl(1.1, .2, (2.4, 44.45, 8.8), mat('wface', '#fffdf4', .5), rot=(pi / 2, 0, 0))
    bm = mat('bark', '#5a3f2a', .95, bump=1, bump_scale=7, vary=.3); cyl(.55, 5, (1.6, 24, 2.5), bm, .42); tp = tree((1.6, 24, 1.5), 8, None, 7, '#4f9a34'); B = []
    if bridge: wd = mat('brw', '#a8683a', .7, bump=.5, bump_scale=6, vary=.25); [B.append(box((3.0, .62, .14), (6.4, .2 + i * .70, -.05), wd, bevel=.02)) for i in range(32)]; [B.append(box((.14, 2.2, .14), (6.4 + s * 1.5, 1 + i * 2.2, .95), wd, bevel=.02)) for s in (1, -1) for i in range(10)]; [B.append(box((.16, .16, 1.1), (6.4 + s * 1.5, .2 + i * 2.2, .5), wd)) for s in (1, -1) for i in range(11)]; [B.append(box((.3, .3, 3.4), (6.4 + s * 1.2, y, -1.7), wd)) for s in (1, -1) for y in (6, 11, 16)]
    return sea, B, S, F
def stub():
    """What is left of the bridge."""
    wd = mat('brw', '#a8683a', .7, bump=.5, bump_scale=6, vary=.25); R = random.Random(2)
    for y0, s in ((.2, 1), (21.8, -1)): [box((3.0 - .3 * i * R.random(), .62, .14), (6.4, y0 + s * i * .7, -.05 - .07 * i * i), wd, (-s * .1 * i, 0, R.uniform(-.1, .1)), bevel=.02) for i in range(4)]; [box((.16, .16, 1.1), (6.4 + q * 1.5, y0, .5), wd, (-s * .15, 0, 0)) for q in (1, -1)]
ANCH = Vector((1.25, 23.45, 3.4))
def hang(i, face='wow'): p = folk(i, face); [arm(p, j, 3.05, -.10, .05) for j in (0, 1)]; [setattr(p['legs'][j], 'rotation_euler', ((.35, -.25)[j], 0, 0)) for j in (0, 1)]; [setattr(p['knees'][j], 'rotation_euler', (-.5, 0, 0)) for j in (0, 1)]; return p
def span(a, sag=1.5, n=60, t=0): b = ANCH; u = np.linspace(0, 1, n)[:, None]; P = np.array(a)[None] * (1 - u) + np.array(b)[None] * u; P[:, 2] -= (4 * sag * u * (1 - u))[:, 0]; P[:, 0] += (.10 * np.sin(u[:, 0] * 9 + t * 5) * np.sin(pi * u[:, 0])); return P
def brace(p, t): p['body'].rotation_euler.x = -.30 + .03 * math.sin(t * 20); [setattr(p['legs'][j], 'rotation_euler', ((.55, .05)[j], 0, (.12, -.12)[j])) for j in (0, 1)]; [setattr(p['knees'][j], 'rotation_euler', ((-.25, -.1)[j], 0, 0)) for j in (0, 1)]
def s_hook():
    """Half a town dangles over the river from one girl's hair."""
    sea, *_ = river(); stub(); p = ivy('wow', 'long'); L = Lock(18, .10, .032, 60, 2.5, tip=.9); W = [Lock(4, .06, .03, 16, 12, seed=i, tip=.9) for i in range(1)]; pk = [hang(i) for i in range(6)]; H = [(q, .10 + .095 * i) for i, q in enumerate(pk)]; E = [clone_p(pk[i]) for i in (1, 3, 0)]; H += [(q, .93 - .10 * i) for i, q in enumerate(E)]; cam = Cam(25)
    def f(t, D):
        sea.put(t, 5); put(p, -.9, -.55, .0 - .12, .0); brace(p, t); [arm(p, j, 1.3, .1, .5) for j in (0, 1)]; a = headpt(p, (0, -.05, .30)); h = span(tuple(a + Vector((.02, .25, .02))), 1.1, 60, t); h[0] = tuple(headpt(p, (0, -.10, .22))); L.put(h); ph = [tuple(a)] ; W[0].put(np.array([tuple(headpt(p, (.0, .10, -.10 + .0)))] * 16) + np.linspace(0, .001, 16)[:, None]); u = np.linspace(0, 1, 60)
        for i, (q, s) in enumerate(H): x, y, z = (float(np.interp(s, u, h[:, k])) for k in range(3)); sc = q['root'].scale[0]; sw = .18 * math.sin(t * 3.3 + i * 1.7); q['root'].location = (x + sw * 1.2, y, z - 1.93 * sc); q['root'].rotation_euler = (0, -sw * .5, pi + .5 * math.sin(i * 2.2)); [setattr(q['legs'][j], 'rotation_euler', (.5 * math.sin(t * 9 + i + j * pi), 0, 0)) for j in (0, 1)]
        e = ease(t / D); cam.put(lerp((-3.9, -.6, 1.5), (-5.3, -3.0, 2.5), e), lerp((-.5, 3.2, .7), (.3, 6.5, .2), e), None, .010, t * 2)
    return f
def s_hold():
    """Her face: teeth gritted, then a grin."""
    sea, *_ = river(); stub(); p, q = ivy('wow'), ivy('happy'); L = Lock(18, .09, .028, 30, 3, tip=.9); cam = Cam(36)
    def f(t, D):
        sea.put(t, 5); a, b = (q, p) if t > .55 else (p, q); put(b, 0, 0, 0, -30); sh = .008 * math.sin(t * 60); put(a, sh, -2.0, pi); [arm(a, j, 2.6, -.25, 1.3) for j in (0, 1)]; a['body'].rotation_euler.x = -.12; a['head'].rotation_euler = (.05, .05 * math.sin(t * 20), 0); h0 = headpt(a, (0, -.14, .26)); u = np.linspace(0, 1, 30)[:, None]; P = np.array(h0)[None] * (1 - u) + np.array((.9, 20, 3.2))[None] * u; P[:, 2] -= 1.0 * (4 * u * (1 - u))[:, 0]; L.put(P); blink_p(a, t, (.55,)); cam.put(lerp((.0, -4.0, 1.25), (.0, -3.7, 1.22), t / D), (0, -2, 1.20), None, .012, t * 6)
    return f

# ---------- at home ----------
def salon():
    sky('#cfe0f0', '#e8eef4', '#ffffff', .45); box((7, .1, 3.6), (0, 1.5, 1.8), mat('sw', '#ff9fb8', .9)); box((7, 7, .1), (0, -1, -.05), checker('sf', '#ffffff', '#4a5068', 2.2)); gm = mat('gframe', '#ffd23a', .3, .6); lathe([(.44, 0), (.50, .02), (.50, .05), (.44, .06)], gm, (0, 1.38, 1.62)).rotation_euler.x = pi / 2; cyl(.45, .02, (0, 1.42, 1.62), mat('mirr', '#dfeaf4', .04, 1), rot=(pi / 2, 0, 0)); [ball(.035, (.58 * math.cos(a), 1.36, 1.62 + .58 * math.sin(a)), mat('mb', '#fff2c8', .3, emit=7), seg=14) for a in np.arange(0, 6.2, .52)]; area((-1.8, -2.6, 2.9), (0, 0, 1), 1.6, 135, '#fff2e4'); area((2.4, -2.0, 1.6), (0, 0, 1), 1, 36, '#d8e4ff')
def s_cut():
    """A very bad haircut."""
    salon(); p = ivy('sad', 'bald'); h = p['head']; hm = mat('hair', RED, .6, bump=.9, bump_scale=45); b = blob([((0, -.02, .24), (.185, .18, .13)), ((0, .0, .19), (.19, .175, .06))] + [((.17 * math.sin(a), .17 * math.cos(a), .175 + .035 * math.sin(a * 5)), (.045, .045, .05)) for a in np.arange(0, 6.2, .35)], .012, 3, 'bowl'); b.data.materials.append(hm); b.parent = h; [tube([(x, y, .30), (x * 1.3, y * 1.2, .36), (x * 1.9, y * 1.2, .40 + .02 * k)], .012, hm, h, [1, .8, .3]) for k, (x, y) in enumerate(((.05, -.02), (-.06, .03), (.10, -.06), (-.02, .05)))]; cp = lathe([(.10, .58), (.20, .46), (.30, .25), (.36, -.05), (.38, -.20)], mat('cape', '#6fc8e8', .7, sheen=.3), parent=p['body']); ch = mat('chr', '#d8404a', .4, coat=.5); box((.62, .6, .12), (0, .0, .48), ch, bevel=.04); box((.62, .12, .5), (0, .32, .82), ch, bevel=.05); cyl(.05, .42, (0, 0, .22), mat('cst', '#c8ccd4', .2, .95)); cyl(.28, .04, (0, 0, .02), mat('cst', '#c8ccd4', .2, .95)); m = person(face='happy', **CAST[2]); lids(m); stand(m); sc = empty(); st = mat('steel', '#dfe4ea', .15, .95); BL = [empty(parent=sc) for _ in (0, 1)]; [(box((.02, .006, .17), (0, 0, .085), st, parent=q, bevel=.003), _torus(.026, .007, (0, 0, -.05), mat('sch', '#ffb02e', .4), q, (pi / 2, 0, 0))) for q in BL]; R = random.Random(3); C = [(tube([(0, 0, 0), (.02, 0, .03), (.01, .01, .07)], .010, hm), R.uniform(-.3, .3), R.uniform(-.25, .1), R.random(), R.uniform(0, 6)) for _ in range(26)]; cam = Cam(31)
    def f(t, D):
        sit(p, .1); put(p, 0, -.02, pi, -.02); put(m, .62, .30, pi - .75 + pi * 0); s = .30 * abs(math.sin(t * 9)) * (t < 1.6); [setattr(q.rotation_euler, 'y', (s, -s)[i]) for i, q in enumerate(BL)]; arm(m, 1 if False else 0, 1.75, -.25, .45); arm(m, 1, .5, .35, 1.4); bpy.context.view_layer.update(); hnd = m['elbows'][0].matrix_world @ Vector((0, 0, -.30)); sc.location = hnd; sc.rotation_euler = (0, -1.15, 0); m['head'].rotation_euler = (.06, .18 * ease((t - 1.6) / .3), -.1); p['head'].rotation_euler = (.02, 0, .06 * math.sin(t * 3)); blink_p(p, t, (.7, 1.9, 2.1)); blink_p(m, t, (1.2,))
        for o, x, y, q, a in C: u = (t * .8 + q) % 1; o.location = (x * (1 + .4 * u), y - .1, 1.55 - 1.5 * u); o.rotation_euler = (a + u * 6, u * 5, a)
        e = ease((t - .3) / 1.6); cam.put(lerp((.15, -2.9, 1.2), (.0, -1.95, 1.35), e), lerp((.1, 0, 1.12), (.03, 0, 1.33), e), None, .004, t)
    return f
def s_wish():
    """A wish on a shooting star."""
    stars(k=1.5, glow='#2a2a6a', base='#0a1034'); p = ivy('happy', 'short'); W = mat('nw', '#6a5fc0', .9); [box(s, l, W) for s, l in (((2, .12, 4), (-1.75, 0, 2)), ((2, .12, 4), (1.75, 0, 2)), ((1.5, .12, .9), (0, 0, .45)), ((1.5, .12, 1.4), (0, 0, 3.3)))]; wt = mat('bdt', '#ffffff', .5); [box(s, l, wt, bevel=.01) for s, l in (((1.7, .34, .07), (0, .0, .92)), ((1.7, .2, .08), (0, 0, 2.60)), ((.08, .2, 1.7), (-.80, 0, 1.75)), ((.08, .2, 1.7), (.80, 0, 1.75)))]; cu = mat('curt', '#ff9fb8', .9, sheen=.5); [tube([(s * .92, -.12, 2.7), (s * .80, -.14, 1.8), (s * .95, -.12, .9)], .14, cu) for s in (1, -1)]; pt((-.6, -1.8, 1.9), 75, '#ffd9a8', .3); sun((.9, 0, .3), .5, '#9fb4ff', .3); sm = mat('shoot', '#fff6d0', .4, emit=16); s_ = empty(); ball(.9, (0, 0, 0), sm, s_, seg=16); tr = tube([(0, 0, 0), (8, 0, 5), (17, 0, 10.5)], .55, mat('shtr', '#cfe0ff', .4, emit=7), s_, [1, .5, .05]); cam = Cam(27); [ball((60, 20, 9), (x, 200, -6), mat('hfar', '#1c2a5a', .95), seg=32) for x in (-60, 20, 90)]
    def f(t, D):
        put(p, .0, -.55, .0, .04); [arm(p, j, 1.9, -.28, 1.25) for j in (0, 1)]; p['head'].rotation_euler = (-.20, .06 * math.sin(t * 2), .0); k = (t - .25) / .9; s_.location = (45 - 85 * k, 170, 92 - 50 * k) if 0 < k < 1 else (0, 0, -900); e = ease(t / D); cam.put(lerp((.35, -2.7, 1.25), (.2, -2.3, 1.2), e), lerp((.0, 0, 1.55), (0, 2, 1.95), e), None, .004, t)
    return f
def ruler(x, y, H=3.0, step=.1524):
    """Tall ruler with a tick every six inches."""
    g = empty((x, y, 0)); box((.22, .03, H), (0, 0, H / 2), mat('rul', '#ffd23a', .5, coat=.3), parent=g, bevel=.006); ik = mat('ink', '#23262c', .7); [box((.11 if i % 2 == 0 else .07, .004, .010), (.05, -.017, H - i * step), ik, parent=g) for i in range(1, int(H / step))]; return g
class Head2:
    """Two locks that fall from the sides of her head, over the shoulders and onto the floor."""
    def __init__(s, n=16): s.L = [Lock(n, .075, .022, 70, 4, seed=i) for i in (0, 1)]
    def put(s, p, ln, t=0, spread=1.0):
        for i, q in enumerate((1, -1)):
            a = headpt(p, (q * .13, .02, .20)); b = headpt(p, (q * .17, .045, .02)); x, y = a.x, a.y; d = 1 if b.x > x else -1; P = Path([a, b, (b.x + d * .03, b.y - .04, b.z * .72), (b.x + d * .05, b.y - .05, .35), (b.x + d * .10, b.y - .12, .07), (b.x + d * .42 * spread, b.y - .40, .07), (b.x + d * .05, b.y - .75, .08), (b.x + d * .55 * spread, b.y - .85, .09), (b.x - d * .1, b.y - 1.25, .08), (b.x + d * .7, b.y - 1.7, .08)]); W = P.at(np.linspace(0, min(P.L, ln), s.L[i].k)); W[:, 0] += .012 * np.sin(np.linspace(0, 9, s.L[i].k) + t * 6); s.L[i].put(W)
def studio(c1='#4fb8c8', c2='#3a9ab0'): sky('#cfe0f0', '#e8eef4', '#ffffff', .5); m = mat('std', c1, .9); box((14, .1, 9), (0, 2.2, 4.5), m); box((14, 9, .1), (0, -1.5, -.05), mat('std2', c2, .8)); area((-2.2, -3.4, 3.4), (0, 0, 1), 2.0, 250, '#fff4e4'); area((2.6, -2.6, 1.6), (0, 0, 1), 1.4, 60, '#d8e8ff')
def s_year():
    """Normal hair: twelve months, six inches."""
    studio(); p = ivy('happy', 'short'); H = Head2(); ruler(.60, .2, 1.95); cal = empty((-.62, .3, 1.72)); box((.46, .03, .50), (0, 0, 0), mat('cb', '#ffffff', .7), parent=cal, bevel=.01); box((.46, .035, .12), (0, -.002, .20), mat('cr_', '#e0322e', .6), parent=cal, bevel=.01); ik = mat('ink', '#23262c', .7); M = [text(m, .15, (0, -.02, -.05), ik, parent=cal, depth=.001) for m in 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()]; ar = empty((.42, .1, 1.5)); cyl(.045, .09, (0, 0, 0), mat('arw', '#ff3a3a', .4, emit=.5), .001, ar, (0, pi / 2, 0)); cam = Cam(33)
    def f(t, D): k = ease((t - .3) / 1.7); put(p, -.05, 0, pi); H.put(p, .10 + .1524 * k, t); i = min(11, int(12 * k)); [setattr(m, 'hide_render', j != i) for j, m in enumerate(M)]; cal.scale = (1, 1, 1 - .15 * abs(math.sin(k * 12 * pi))); ar.location.z = headpt(p, (0, 0, .18)).z - .10 - .1524 * k; p['head'].rotation_euler = (0, 0, .12 * math.sin(t * 1.6)); blink_p(p, t, (.6, 1.5)); cam.put(lerp((.0, -2.5, 1.35), (0, -2.3, 1.35), t / D), (0, 0, 1.22), None, .003, t)
    return f
def s_minute():
    """Hers: six inches a minute, and she watches it go."""
    studio('#ff9a5a', '#e87f48'); p = ivy('wow', 'short'); H = Head2(20); ruler(.74, .3, 1.95); ck = empty((-.66, .5, 1.66)); cyl(.28, .05, (0, 0, 0), mat('ckr', '#3f5fd0', .4, coat=.5), parent=ck, rot=(pi / 2, 0, 0)); cyl(.24, .055, (0, -.002, 0), mat('wface', '#fffdf4', .5), parent=ck, rot=(pi / 2, 0, 0)); ik = mat('ink', '#23262c', .7); [box((.014, .004, .04), (.20 * math.sin(a), -.032, .20 * math.cos(a)), ik, (0, a, 0), ck) for a in np.arange(0, 6.2, pi / 6)]; h = [empty((0, -.036, 0), ck) for _ in (0, 1)]; box((.022, .004, .12), (0, 0, .05), ik, parent=h[0]); box((.012, .004, .19), (0, -.004, .08), mat('sec', '#ff3a3a', .5), parent=h[1]); cam = Cam(31)
    def f(t, D):
        ln = .15 + 3.3 * ease((t - .15) / 2.6) ** 1.2; put(p, -.05, .2, pi); H.put(p, ln, t); h[1].rotation_euler.y = t * 16; h[0].rotation_euler.y = .6 + t * .8; u = ease((t - .5) / .3); [arm(p, j, lerp(.1, 1.15, u), lerp(.08, .35, u), lerp(.2, 1.5, u), -.3 * u) for j in (0, 1)]; p['head'].rotation_euler = (.12 * u, 0, .45 * math.sin(t * 3.4)); blink_p(p, t, (.45, 1.7)); e = ease(t / D); cam.put(lerp((.0, -2.4, 1.35), (0, -3.5, 1.5), e), lerp((0, 0, 1.25), (0, -.2, .95), e), None, .004, t)
    return f

# ---------- out of the house ----------
def s_door():
    """By lunch it is out of the door."""
    sky(*DAY, .95); sun((.8, 0, .6), 5, '#fff0cc', .01); g = empty(); house((0, 8, 0), '#8fc8d8', '#8a3a34', g, seed=4); box((60, 60, .1), (0, 10, -.06), mat('grass', '#62b334', .9, bump=.9, bump_scale=3, vary=.3)); box((1.3, 9, .04), (0, -.6, .0), mat('pathm', '#d8cbb0', .9, bump=.5, bump_scale=6)); dk = mat('dkdoor', '#2a1c18', .9); box((1.15, .06, 2.2), (0, 3.42, 1.1), dk); d = empty((.56, 3.36, 0)); box((1.08, .07, 2.15), (-.54, 0, 1.1), mat('door2', '#e0483a', .4, coat=.4), parent=d, bevel=.02); ball(.05, (-.98, -.07, 1.05), mat('knb', '#ffd23a', .2, .9), d); d.rotation_euler.z = 1.9; [tree((x, y, 0), h, g, i, '#5aa33a') for i, (x, y, h) in enumerate(((-4.6, 5, 4), (5.6, 7, 5)))]; fm = mat('fl_y', '#ffd23a', .6); fp = mat('fl_p', '#ff7fb0', .6); R = random.Random(3); [(cyl(.012, .25, (x, y, .12), mat('stem', '#3f8a34', .8)), ball((.06, .06, .04), (x, y, .26), (fm, fp)[i % 2], seg=12)) for i in range(40) for x, y in [(R.choice((-1, 1)) * R.uniform(.85, 1.9), R.uniform(-1, 3))]]; PT = [Path([(.1 + o, 4.4, .5), (.0 + o, 3.2, .14), (-.25 + o, 2.2, .10), (.25 + o, 1.2, .10), (-.2 + o, .2, .10), (.25 + o, -.8, .10), (-.1 + o, -1.8, .10), (.1 + o, -3.5, .1)]) for o in (-.22, 0, .22)]; L = [Lock(16, .13, .034, 80, 2.5, seed=i) for i in range(3)]; ct = ball; cam = Cam(27)
    def f(t, D): k = ease(t / 1.5); [l.along(p, 0, .9 + 5.6 * max(0, k * (1, 1.08, .94)[i])) for i, (l, p) in enumerate(zip(L, PT))]; cam.put(lerp((.5, -3.0, 1.1), (.3, -3.4, 1.5), ease(t / D)), (0, 2.5, 1.15), None, .005, t)
    return f
def town():
    """Little town seen from above: three by four blocks, fields around. Roads at x = -30, 0, 30 and every 30 in y."""
    sky(*DAY, .95); sun((.7, 0, .6), 5, '#fff0cc', .01); sun((.5, 0, -2), .9, '#dce8ff', .3); box((3000, 3000, .1), (0, 0, -.12), mat('fld', '#7cc24a', .95, bump=.6, bump_scale=.2, vary=.35)); R = random.Random(5); fc = [mat('fd%d' % i, c, .95, bump=.5, bump_scale=.5, vary=.15) for i, c in enumerate(('#e8c860', '#9ac84a', '#c8a050', '#5fae3a', '#f0e08a'))]
    for i in range(-5, 6):
        for j in range(-4, 8):
            if abs(i) < 2 and -1 < j < 3: continue
            box((66, 50, .1), (i * 72 + 6, j * 56 - 20, -.06), fc[(i * 3 + j * 5) % 5])
    rd = mat('road', '#6a7078', .9); [box((7, 128, .06), (x, 45, 0), rd) for x in (-30, 0, 30)]; [box((67, 7, .07), (0, y, 0), rd) for y in (-15, 15, 45, 75, 105)]; box((900, 9, .05), (0, -15, 0), rd); cols = (('#f2c98a', '#8a3a34'), ('#a8cfd6', '#4b5563'), ('#e9a48d', '#5a4a48'), ('#d8e0a0', '#6b4a38'), ('#f4ead4', '#3f7f9a')); P = []
    for i, (w, r) in enumerate(cols): g = empty(); house((0, 0, 0), w, r, g, seed=i); P.append(Copies(g))
    for bx in (-15, 15):
        for by in (0, 30, 60, 90): [P[R.randrange(5)].add((bx + sx * 6, by + sy * 6.2, 0), 0 if sy < 0 else pi, .88) for sx in (1, -1) for sy in (1, -1)]
    T = [Copies(tree((0, 0, 0), 6, None, s, c)) for s, c in ((3, '#4c9434'), (8, '#3b7f2e'))]; [T[R.randrange(2)].add((x, y, 0), R.uniform(0, 6), R.uniform(.7, 1.3)) for x, y in [(R.uniform(-170, 170), R.uniform(-60, 260)) for _ in range(200)] if not (-36 < x < 36 and -22 < y < 112) and abs(y + 15) > 9]; [T[0].add((s * 15 + R.uniform(-2, 2), by, 0), R.uniform(0, 6), .8) for s in (1, -1) for by in (0, 30, 60, 90)]
    return Path([(-9, -6, 1.6), (-9, -11, .5), (-4, -15, .5), (0, -11, .5), (0, 5, .5), (0, 12, .5), (-5, 15, .5), (-26, 15, .5), (-30, 20, .5), (-30, 40, .5), (-26, 45, .5), (-4, 45, .5), (4, 45, .5), (26, 45, .5), (30, 40, .5), (30, 20, .5), (30, -10, .5), (36, -15, .5), (70, -15, .5), (110, -10, .5), (120, 20, .5), (90, 50, .5), (110, 90, .5), (80, 130, .5), (20, 125, .5), (-30, 140, .5), (-80, 120, .5), (-110, 80, .5), (-70, 50, .5), (-105, 20, .5), (-80, -20, .5), (-120, -60, .5)], 14)
def s_block():
    """By Friday it is round the block."""
    P = town(); L = Lock(14, .62, .20, 260, .6); cam = Cam(30)
    def f(t, D): k = ease(t / 1.9); L.along(P, 0, 20 + 150 * k); cam.put(lerp((-14, -40, 20), (-8, -44, 46), ease(t / D)), lerp((-7, 0, 0), (-3, 20, 0), ease(t / D)), None, .05, t)
    return f
def s_mile():
    """By Sunday: nearly a mile."""
    P = town(); L = Lock(12, 1.5, .55, 420, .25); cam = Cam(30)
    def f(t, D): k = ease(t / 2.1); L.along(P, 0, 170 + (P.L - 180) * k); cam.put(lerp((-8, -60, 62), (0, -190, 250), ease(t / 2.2)), lerp((-3, 20, 0), (0, 45, 0), ease(t / 2.2)), None, .05, t)
    return f
def s_laugh():
    """She pulls it along in a wagon while the street laughs."""
    sky(*DAY, .95); sun((.8, 0, .6), 5, '#fff0cc', .01); street_set(); p = ivy('sad'); wg = empty(); rm = mat('wag', '#e0322e', .3, coat=.8); box((.62, 1.0, .22), (0, 0, .30), rm, parent=wg, bevel=.03); [cyl(.11, .06, (x, y, .11), mat('whl', '#1a1c20', .7), parent=wg, rot=(0, pi / 2, 0)) for x in (-.32, .32) for y in (-.34, .34)]; R = random.Random(4); W = [Lock(12, .07, .024, 70, 4, seed=i) for i in range(5)]
    for i, l in enumerate(W): a = np.linspace(0, 11 + i, 70); l.put(np.stack([(.25 - .02 * i) * np.cos(a + i) * (1 - .04 * a / 3), (.42 - .03 * i) * np.sin(a + i), .42 + .10 * i + .02 * a / 3 + .02 * np.sin(a * 3)], 1)); l.ob.parent = wg
    B = Lock(12, .07, .022, 30, 4); cr = [folk(i) for i in range(6)]; X = [(-2.3, 3.2), (-1.5, 4.6), (1.5, 4.0), (2.3, 3.0), (-2.6, 5.4), (2.2, 5.6)]; cam = Cam(28)
    def f(t, D):
        y = -.45 - .75 * t; put(p, -.12, y, pi); p['root'].location.z = walk(p, t, 1.8, .4); arm(p, 0, -.5, .1, .1); p['head'].rotation_euler = (.24, 0, .0); wg.location = (-.05, y + 1.25, 0); a = headpt(p, (0, -.13, .12)); B.put(Path([a, (a.x, a.y + .15, .70), (-.05, y + .55, .48), (-.05, y + .9, .55)]).at(np.linspace(0, 1.4, 30)))
        for i, (q, (x, yy)) in enumerate(zip(cr, X)): h = abs(math.sin(t * 11 + i * 1.3)); put(q, x, yy, pi - math.atan2(x, yy + 1) * -1 * .6, .03 * h); q['body'].rotation_euler.x = -.10 - .12 * h; arm(q, i % 2, 1.35, .0, .15); arm(q, 1 - i % 2, .7, .2, 1.7, .5); q['head'].rotation_euler = (.22 * h - .15, 0, 0)
        cam.put(lerp((.15, -4.2, 1.15), (.1, -4.5, 1.2), t / D), (0, 1, 1.05), None, .006, t)
    return f

# ---------- the storm ----------
def rain(n=170, seed=3, span=(7, -3, 16), H=8):
    m = mat('rain', '#cfe0f4', .2, emit=.5); P = Copies(cyl(.006, .55, (0, 0, 0), m)); R = random.Random(seed); I = [(P.add((0, 0, -9)), R.uniform(-span[0], span[0]), R.uniform(span[1], span[2]), R.random()) for _ in range(n)]; [setattr(e.rotation_euler, 'y', .22) for e, *_ in I]
    def go(t): [setattr(e, 'location', (x - .22 * H * (1 - u), y, H * (1 - u) - 2)) for e, x, y, q in I for u in [(t * 1.7 + q) % 1]]
    return go
def s_storm():
    """The river rises; the bridge goes."""
    sea, B, S, F = river(True, True); rn = rain(); R = random.Random(6); Z = [(o, o.location.copy(), R.uniform(-1, 1), R.uniform(-1, 1), max(0, .9 + .09 * abs(o.location.y - 11) + R.uniform(0, .2))) for o in B]; z = zap(mat('zapm', '#e8f4ff', .3, emit=30), 12, .25); fm = soft('#eef8ff', .5, .3); SP = [(ball(R.uniform(.25, .6), (0, 0, -99), fm, seg=14), R.uniform(3, 20), R.uniform(-1.5, 1.5), R.uniform(.6, 1.2), R.uniform(0, .5)) for _ in range(40)]; b = [n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'][0]; cam = Cam(26)
    def f(t, D):
        sea.amp = .26; sea.S = None if False else None; sea.put(t * 1.2, 11); sea.o.location.z = -2.7 + .7 * ease(t / 1.2); rn(t); fl = (.25 < t < .33) or (.40 < t < .46) or (1.55 < t < 1.62); b.inputs[1].default_value = 2.2 if fl else .8; S.data.energy = 7 if fl else 1.6; z(*(((-8, 120, 75), (-14, 120, 5), int(t * 12), .10) if fl else (None,)))
        for o, l, a, c, t0 in Z:
            u = max(0, t - t0); zf = l.z - 4.9 * u * u * .55; w = zf < -2.3; v = max(0, u - math.sqrt(max(0, (l.z + 2.3)) / 2.7)) if w else 0; o.location = (l.x + .4 * a * u + 7 * v, l.y + .3 * c * u, max(zf, -2.25 + .15 * math.sin(t * 7 + a * 9))); o.rotation_euler = (1.4 * c * min(u, .9), 1.2 * a * min(u, .9), .8 * a * min(u, 1.2)); k = max(0, 1 - u * 20); o.location.x += .05 * math.sin(t * 40 + c * 9) * (t > .5) * k
        for o, y, a, w, q in SP: u = (t - 1.35 - q); k = u / .8; o.location = (6.4 + a * (1 + k) + 2.5 * max(0, u), y, -2 + 3.4 * w * 4 * k * (1 - k) * .5) if 0 < k < 1 else (0, 0, -99)
        e = ease(t / D); cam.put(lerp((1.6, -5.2, 2.8), (2.4, -4.0, 2.6), e), (5.6, 10, -.1), None, .02 + .04 * (1.0 < t < 1.9), t * 4)
    return f
def crowdcopies(n, seed=4, face='wow', up_=True, faces=(0, 1, 2, 3, 4, 5)):
    P = []
    for i in faces: p = folk(i, face); [arm(p, j, 2.75 if up_ else .15, (-.35, -.5)[j] if up_ else .1, .2) for j in (0, 1)]; P.append(Copies(p['root']))
    return P
def s_side():
    """Half the town on the far bank; Ivy on this one, looking at her hair."""
    sea, B, S, F = river(True); stub(); rn = rain(110); P = crowdcopies(0); R = random.Random(2); I = [(P[i % 6].add((0, 0, 0), pi + R.uniform(-.3, .3)), -4.4 + (i % 9) * 1.05 + R.uniform(-.2, .2), 23.0 + (i // 9) * 1.3 + R.uniform(-.2, .3), R.uniform(0, 6)) for i in range(25)]; p = ivy('sad'); H = Lock(18, .10, .03, 60, 3); W = Lock(16, .12, .034, 90, 3, seed=4); cam = Cam(30)
    def f(t, D):
        sea.put(t, 9); sea.o.location.z = -2.0; rn(t); [setattr(e, 'location', (x, y, .22 * abs(math.sin(t * 7 + q)))) for e, x, y, q in I]; put(p, -.55, -.9, lerp(.0, .9, ease((t - 1.3) / .4))); a = headpt(p, (0, -.13, .14)); u = ease((t - 1.5) / .35); arm(p, 1 if False else 0, lerp(.1, 1.5, u), -.1, .6); arm(p, 1, .15, .1, .2); p['head'].rotation_euler = (.05 + .1 * u, 0, lerp(0, .4, u)); H.put(Path([a, (a.x - .02, a.y - .10, .75), (a.x + .06, a.y - .14, .30), (a.x + .25, a.y - .25, .10), (a.x + .7, a.y - .1, .12)]).at(np.linspace(0, 2.0, 60))); th = np.linspace(0, 22, 90); W.put(np.stack([.75 + (.50 - .012 * th) * np.cos(th), -.95 + (.38 - .008 * th) * np.sin(th), .10 + .022 * th], 1)); e = ease(t / D); cam.put(lerp((.3, -4.5, 1.9), (.15, -3.6, 1.7), e), lerp((.2, 12, .6), (.1, 8, .75), e), None, .008, t)
    return f

# ---------- the sums ----------
def apple(r=.16): g = empty(name='apple'); lathe([(r * 1.04 * math.sin(a) ** .8, r * (-math.cos(a) * .95 - .22 * math.exp(-((a - pi) / .35) ** 2) * (1 if a > 2 else 0) + .08 * math.exp(-(a / .3) ** 2))) for a in np.linspace(0, pi, 28)], mat('appl', '#e0242a', .22, coat=.9, vary=.25, bump_scale=3), parent=g, seg=64); tube([(0, 0, .6 * r), (.04 * r, 0, 1.0 * r), (.16 * r, 0, 1.35 * r)], .05 * r, mat('apst', '#5a3a22', .8), g); l = ball((.34 * r, .16 * r, .04 * r), (.42 * r, 0, 1.15 * r), mat('apl', '#4fae34', .5), g, (0, -.4, 0)); return g
def s_apple():
    """One single hair, one whole apple."""
    studio('#6a5fd0', '#574cc0'); hm = mat('onehair', '#ff7a2a', .3, emit=.25, coat=.5); h = cyl(.0045, 1, (0, 0, -.5), hm); hp = empty((0, -.2, 2.35)); h.parent = hp; a = apple(.20); sc = empty(); s1 = text('100 GRAMS', .13, (0, -.2, .80), mat('sgw', '#ffffff', .5, emit=.5), depth=.006); p = ivy('wow'); cam = Cam(36)
    def f(t, D):
        k = ease((t - .25) / .45); q = math.exp(-max(0, t - .7) * 2.6) * math.sin(max(0, t - .7) * 15) * .09; z = lerp(2.6, 1.05, k) + q * (t > .7); hp.scale = (1, 1, 2.35 - z - .20); hp.rotation_euler = (0, .04 * math.sin(t * 2.3), 0); a.location = (-.04 * math.sin(t * 2.3) * (2.35 - z), -.2, z); a.rotation_euler = (0, 0, t * .9); u = ease((t - 1.5) / .2); s1.scale = (max(.001, u * (1 + .25 * math.sin(pi * u))),) * 3; put(p, lerp(-1.4, -.50, ease((t - 1.9) / .5)), .55, pi + .4 * -1, -.02); p['head'].rotation_euler = (-.02, 0, -.35); arm(p, 0, 1.35 * ease((t - 2.3) / .3), .0, .3); blink_p(p, t, (2.6,)); e = ease(t / 2.0); cam.put(lerp((.0, -2.3, 1.25), (0, -2.75, 1.2), e), (0, 0, 1.15), None, .003, t)
    return f
def s_strands():
    """A hundred thousand of them gather into one rope."""
    studio('#6a5fd0', '#574cc0'); R = random.Random(3); ms = [mat('st%d' % i, c, .35, coat=.5, emit=.12) for i, c in enumerate((RED, '#ff8a3a', '#b83f12', '#ff6a1e'))]; C_ = []
    for m in ms:
        cu = bpy.data.curves.new('sts', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .006; cu.bevel_resolution = 1; cu.materials.append(m); o = bpy.data.objects.new('sts', cu); bpy.context.collection.objects.link(o); S = []
        for _ in range(95): sp = cu.splines.new('POLY'); sp.points.add(27); S.append((sp, R.uniform(-1.0, 1.0), R.uniform(-.3, .6), math.sqrt(R.random()) * .13, R.uniform(0, 6.28), R.uniform(.7, 1.3)))
        C_.append((cu, S))
    zs = np.linspace(2.9, -.4, 28); cam = Cam(36)
    def f(t, D):
        k = ease((t - .15) / 1.3)
        for cu, S in C_:
            for sp, x, y, r, a, w in S: th = a + 2.6 * (zs - 1) * k; X = (1 - k) * (x + .05 * np.sin(zs * 3 * w + t * 3 + a)) + k * r * np.cos(th); Y = (1 - k) * y + k * r * np.sin(th) - .1; sp.points.foreach_set('co', np.stack([X, Y, zs, np.ones(28)], 1).astype('f').ravel())
            cu.update_tag()
        cam.put(lerp((.5, -2.2, 1.3), (-.2, -2.0, 1.2), t / D), (0, 0, 1.2), None, .003, t)
    return f
def s_tons():
    """Ten tons, held."""
    studio('#6a5fd0', '#574cc0'); L = Lock(20, .15, .045, 40, 2.6, tip=.95); w = empty(); im = mat('ironw', '#3a3f4a', .35, .7, bump=.3, bump_scale=12, vary=.1); lathe([(0, 0), (.62, 0), (.66, .05), (.50, .86), (.44, .92), (0, .92)], im, parent=w, seg=6); _torus(.13, .038, (0, 0, 1.02), im, w, (pi / 2, 0, 0)); text('10', .40, (0, -.535, .52), mat('wt', '#ffffff', .5, emit=.4), parent=w, depth=.01, rot=(pi / 2 - .17, 0, 0)); text('TONS', .17, (0, -.575, .22), mat('wt', '#ffffff', .5, emit=.4), parent=w, depth=.01, rot=(pi / 2 - .17, 0, 0)); w.rotation_euler.z = 0; cam = Cam(31)
    def f(t, D): k = ease(t / .35); q = math.exp(-max(0, t - .35) * 3.5) * math.sin(max(0, t - .35) * 17) * .10 * (t > .35); z = lerp(1.9, .55, k) - q; a = .05 * math.sin(t * 2.6); w.location = (-a * 1.6, 0, z); w.rotation_euler = (0, a, pi / 6 * 0 + .0); u = np.linspace(0, 1, 40)[:, None]; L.put(np.array((0, 0, 4.2))[None] * (1 - u) + np.array((-a * 1.6, 0, z + 1.05))[None] * u); cam.put(lerp((0, -3.5, 1.4), (0, -3.2, 1.35), t / D), (0, 0, 1.25), None, .03 * math.exp(-max(0, t - .3) * 5) * (t > .3) + .002, t * 6)
    return f

# ---------- the rescue ----------
def s_throw():
    """She swings it round and lets go."""
    sea, B, S, F = river(); stub(); P = crowdcopies(0); R = random.Random(2); I = [(P[i % 6].add((0, 0, 0), pi + R.uniform(-.3, .3)), -3.8 + (i % 9) * 1.15 + R.uniform(-.2, .2), 24.6 + (i // 9) * 1.3 + R.uniform(-.2, .3), R.uniform(0, 6)) for i in range(18)]; p = ivy('happy'); L = Lock(18, .10, .032, 90, 2.2, tip=.7); cam = Cam(26); T0 = 1.25; T1 = 2.35
    def f(t, D):
        sea.put(t, 6); [setattr(e, 'location', (x, y, .25 * abs(math.sin(t * 7 + q)))) for e, x, y, q in I]; put(p, -.55, -.8, 0); w = t * 9.5; k = (t - T0) / (T1 - T0); a = headpt(p, (0, -.08, .30)); sp = t < T0
        arm(p, 0, 2.9, -.05 + .1 * math.sin(w), .1); arm(p, 1, .6, .4, .4)
        if sp: p['body'].rotation_euler = (.05 * math.sin(w), .08 * math.cos(w), 0); h = p['elbows'][0].matrix_world @ Vector((0, 0, -.28)); th = np.linspace(0, 1, 90); r = .25 + .55 * th; ang = w - th * 7.5; Q = np.stack([h.x + .0 + r * np.cos(ang) * np.minimum(1, th * 5), h.y + r * np.sin(ang) * np.minimum(1, th * 5), h.z + .10 + .25 * th], 1); q = np.minimum(1, th * 9)[:, None]; L.put(np.array(a)[None] * (1 - q) + Q * q)
        else:
            p['body'].rotation_euler = (-.22 * ease(k * 5), 0, 0); arm(p, 0, lerp(2.9, 1.55, ease(k * 5)), -.05, .1); arm(p, 1, .9, .3, .5); a = headpt(p, (0, -.05, .32)); k = min(1, k); tip = Vector(a).lerp(ANCH, k); tip.z += 4 * 4.2 * k * (1 - k) * .6; u = np.linspace(0, 1, 90); Q = np.array(a)[None] * (1 - u[:, None]) + np.array(tip)[None] * u[:, None]; arc = 4 * u * (1 - u); Q[:, 2] += arc * (1.6 * k * (1 - k) * 2 - .9 * k * k); Q[:, 0] += .35 * (1 - k) * np.sin(u * 14 - t * 20) * u; Q[:, 2] += .25 * (1 - k) * np.cos(u * 12 - t * 18) * u; L.put(Q)
            if k >= 1: brace(p, t); [arm(p, j, 1.3, .1, .5) for j in (0, 1)]
        e = ease((t - 1.0) / 1.0); cam.put(lerp((-.1, -4.2, 1.9), (-1.7, -4.0, 2.5), e), lerp((-.3, 4, 1.5), (.4, 10, 1.2), e), None, .008, t * 2)
    return f
def s_cross():
    """Zip lines: umbrellas, coat hangers, one frying pan."""
    sea, B, S, F = river(); stub(); p = ivy('happy'); L = Lock(18, .10, .032, 60, 2.2, tip=.9); Q = [hang(i, 'happy') for i in range(6)]; U = []
    for i, q in enumerate(Q): g = empty(); c = ('#e0322e', '#ffc22e', '#3f8fe0', '#8a5fd0', '#3fb56a', '#ff7fb0')[i]; lathe([(0, .0), (.28, -.05), (.48, -.20), (.44, -.16), (.26, -.02), (0, .03)], mat('umb' + c, c, .6, sheen=.3), parent=g, seg=8); cyl(.010, .55, (0, 0, -.25), mat('umst', '#2a2f38', .4), parent=g); U.append(g)
    cam = Cam(26)
    def f(t, D):
        sea.put(t, 5); put(p, -.9, -.55, -.12); brace(p, t); [arm(p, j, 1.3, .1, .5) for j in (0, 1)]; h = span(tuple(headpt(p, (0, -.05, .33))), .9, 60, t); L.put(h); u = np.linspace(0, 1, 60)
        for i, (q, g) in enumerate(zip(Q, U)):
            s = .95 - .155 * (5 - i) - .30 * t + .0; s = s if s > .12 else s + .95; x, y, z = (float(np.interp(s, u, h[:, k])) for k in range(3)); sc = q['root'].scale[0]; q['root'].location = (x, y, z - 1.93 * sc - .30); q['root'].rotation_euler = (.25, 0, pi); g.location = (x, y, z + .12); [setattr(q['legs'][j], 'rotation_euler', (.5 * math.sin(t * 9 + i + j * pi) + .3, 0, 0)) for j in (0, 1)]
        cam.put(lerp((-5.2, -2.6, 2.5), (-4.4, -1.6, 2.0), t / D), (.1, 5.8, .5), None, .012, t * 3)
    return f
def s_moral():
    """Everybody is across. Nobody laughs."""
    sky('#4f8fd8', '#ffb87a', '#ffe2b0', 1.0); sun((1.15, 0, 2.5), 3.6, '#ffc888', .02); sun((.85, 0, .5), 3.0, '#ffe4c8', .2); box((160, 40, .3), (0, -20, -.15), mat('grass', '#62b334', .9, bump=.9, bump_scale=3, vary=.3)); p = ivy('happy'); P = crowdcopies(0, face='happy'); R = random.Random(2); I = [(P[i % 6].add((0, 0, 0), pi + R.uniform(-.25, .25)), x, y, R.uniform(0, 6)) for i, (x, y) in enumerate(((-1.9, 1.5), (-1.15, 2.3), (1.1, 2.2), (1.9, 1.4), (-.35, 3.0), (.55, 3.2), (-2.5, 3.0), (2.6, 2.9), (-1.6, 3.9), (1.6, 4.0), (0, 4.4)))]; sea = Sea(.08, '#3f93a8', '#1a4a5a'); sea.o.location = (0, 24, -.40); box((160, 60, .3), (0, 62, -.15), mat('grass', '#62b334', .9)); g = empty(); [house((x, 52, 0), c, r, g, seed=i) for i, (x, c, r) in enumerate(((-16, '#f2c98a', '#8a3a34'), (-3.5, '#a8cfd6', '#4b5563'), (9, '#e9a48d', '#5a4a48'), (21, '#d8e0a0', '#6b4a38')))]; box((160, 7, .3), (0, 3.2, -.16), mat('grass', '#62b334', .9)); H = Lock(20, .11, .034, 120, 2.5); k_ = folk(4); cols = ('#ff5a5a', '#ffd23a', '#5ac8ff', '#7ae05a', '#ff8ae0'); CF = [(box((.05, .003, .03), (0, 0, -9), mat('cf%d' % (i % 5), cols[i % 5], .6)), R.uniform(-2.4, 2.4), R.uniform(-.8, 3.5), R.random(), R.uniform(0, 6)) for i in range(90)]; cam = Cam(28)
    def f(t, D):
        sea.put(t, 2); [setattr(e, 'location', (x, y, .26 * abs(math.sin(t * 6.5 + q)))) for e, x, y, q in I]; put(p, .02, -.15, pi); put(k_, .52, -.02, pi + .9); [arm(k_, j, 1.35, -.15, .55) for j in (0, 1)]; k_['head'].rotation_euler = (0, .2, 0); u = ease((t - .6) / .3); arm(p, 0, .2 + .2 * u, .9 * u, .9 * u + .2); arm(p, 1, .15 + 2.5 * u, .1 - .5 * u, .2 + .15 * math.sin(t * 9) * u); p['head'].rotation_euler = (-.03, .05 * math.sin(t * 3), 0); blink_p(p, t, (.5, 1.9, 2.9)); a = headpt(p, (.12, -.06, .18)); H.put(Path([a, (a.x - .12, a.y - .06, .85), (a.x - .18, a.y - .14, .35), (a.x - .3, a.y - .28, .10), (-.75, -.55, .10), (-.35, -.95, .10), (.3, -.75, .10), (.8, -.95, .11), (.55, -1.35, .10), (-.3, -1.35, .1)]).at(np.linspace(0, 5.2, 120)))
        for o, x, y, q, r in CF: v = (t * .28 + q) % 1; o.location = (x + .2 * math.sin(t * 3 + r), y, 3.4 * (1 - v)); o.rotation_euler = (t * 5 + r, t * 4, r)
        e = ease(t / D); cam.put(lerp((.0, -2.9, 1.1), (.0, -4.0, 1.35), e), lerp((.05, 0, 1.0), (0, 1, 1.25), e), None, .005, t)
    return f
def s_cta():
    """A hair swing. Hang on."""
    sky(*DAY, .95); sun((.8, 0, .6), 5, '#fff0cc', .01); sun((.9, 0, -.9), 1.0, '#dce8ff', .2); surface(lambda x, y: .05 * noise.noise(Vector((x * .5, y * .5, 0))) - .0006 * max(0, y) ** 2, [x - 24 for x in range(49)], [y - 6 for y in range(70)], mat('grass', '#6fbf3e', .9, bump=.9, bump_scale=3, vary=.3)); bk = mat('bark', '#6b4a30', .95, bump=1, bump_scale=7, vary=.3); cyl(.42, 4.6, (-1.75, 1.1, 2.2), bk, .32); tube([(-1.75, 1.1, 2.6), (-.9, .8, 3.0), (.1, .55, 3.05), (1.5, .4, 3.25)], .17, bk, None, [1.3, 1.1, .9, .5]); lv = tree((-1.6, 1.8, 1.2), 7, None, 6, '#4f9a34'); g = empty(); [tree((x, y, -.3), h, g, i, '#5aa33a') for i, (x, y, h) in enumerate(((5, 14, 5), (-7, 18, 6), (9, 22, 6)))]; p = ivy('happy'); q = folk(5, 'happy'); L = [Lock(12, .05, .020, 50, 4, seed=i, tip=.9) for i in (0, 1)]; s_ = box((.52, .22, .05), (0, 0, 0), mat('seat', '#ffd23a', .5), bevel=.015); H = Lock(14, .07, .024, 50, 4, tip=.9); cam = Cam(27)
    def f(t, D):
        sit(p, .1); put(p, -.62, .58, pi - .1, 2.63); th = .62 * math.sin(t * 2.5 + 2.2); R_ = 2.15; pv = Vector((.42, .55, 3.02)); d = Vector((0, -math.sin(th), -math.cos(th))); c = pv + d * R_; s_.location = c; s_.rotation_euler = (th * -1, 0, 0)
        for i, x in enumerate((-.22, .22)): a = pv + Vector((x, 0, .12)); b = c + Vector((x, 0, 0)); u = np.linspace(0, 1, 50)[:, None]; L[i].put(np.array(a)[None] * (1 - u) + np.array(b)[None] * u)
        h = headpt(p, (-.12, -.05, .15)); H.put(Path([h, (h.x + .10, h.y + .1, h.z - .25), (-.1, .75, 3.18), (.2, .58, 3.26), (.42, .55, 3.24)]).at(np.linspace(0, 1.5, 50))); q['root'].rotation_euler = (th, 0, pi); sc = q['root'].scale[0]; lg = .55 * math.cos(t * 2.5 + 2.2); sit(q, .06, -.9 + .7 * lg, 1.45); n = Vector((0, -math.sin(th), -math.cos(th))); q['root'].location = c - (Vector((0, math.sin(th), math.cos(th))) * (.86 * sc - .09)); [arm(q, j, 1.9, .05, .9) for j in (0, 1)]; q['head'].rotation_euler = (-.1, 0, .0); [arm(p, j, .5, .15, .3) for j in (0, 1)]; w = ease((t - 2.2) / .3); arm(p, 0, .5 + 1.9 * w, -.1 * w, .3 + .25 * math.sin(t * 10) * w); p['head'].rotation_euler = (.22, 0, -.25); blink_p(p, t, (.8, 2.4)); blink_p(q, t, (1.3, 3.1)); e = ease(t / D); cam.put(lerp((.45, -3.0, 1.25), (.25, -3.7, 1.5), e), lerp((.2, 0, 1.55), (.0, 0, 1.98), e), None, .005, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
