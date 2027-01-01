"""Episode: The Island That Sailed Away (HNLMS Abraham Crijnssen, 1942).  Usage: python island.py SHOT OUT_DIR [first] [last] [step] [--draft]
Ship: bow at +X, deck at z = 2.1, sides at y = +-2.6. The sea moves past the ship; the ship stays near the origin."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from people import *
from people import _torus
from kit import _new as new_
from frozen import bird, pt
FPS = 24
SHOTS = {'hook': 3.74, 'peek': 2.59, 'ship': 3.12, 'lost': 6.73, 'far': 3.94, 'slow': 3.19, 'trees': 2.2, 'paint': 2.92, 'still': 2.2, 'statue': 1.43, 'sail': 1.96, 'arrive': 3.25, 'museum': 2.99, 'hold': 3.96, 'cta': 3.9}
FAST = {'trees', 'arrive', 'peek'}
CALM = {'peek': [(1.0, 9)]}
DAY = ('#1f6fd6', '#6fb3f0', '#dcefff')
D = 2.1
# ---------- sea ----------
class Sea:
    """Wavy water. amp: wave height; v: how fast the water runs past (towards -X); wake: foam behind a ship at the origin."""
    def __init__(s, amp=.12, col='#1877b8', deep='#0a3f78', far=900, n=300):
        u = np.linspace(-1, 1, n); g = 34 * u + (far - 34) * np.sign(u) * np.abs(u) ** 7; X, Y = np.meshgrid(g, g); s.X, s.Y, s.n, s.amp = X.ravel(), Y.ravel(), n, amp; s.fade = np.clip(1.2 - np.hypot(s.X, s.Y) / 90, .12, 1)
        idx = np.arange(n * n).reshape(n, n); F = np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], -1).reshape(-1, 4); me = bpy.data.meshes.new('sea'); me.from_pydata(np.stack([s.X, s.Y, 0 * s.X], 1).tolist(), [], F.tolist()); me.polygons.foreach_set('use_smooth', [True] * len(F)); s.me = me; s.o = bpy.data.objects.new('sea', me); bpy.context.collection.objects.link(s.o)
        s.ca = me.attributes.new('foam', 'FLOAT', 'POINT'); m, nt, p = new_('water'); N = nt.nodes.new; L = nt.links.new; tc = N('ShaderNodeTexCoord'); s.mp = N('ShaderNodeMapping'); L(tc.outputs['Object'], s.mp.inputs[0])
        nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .9; nz.inputs['Detail'].default_value = 5; L(s.mp.outputs[0], nz.inputs['Vector']); b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = .45; b.inputs['Distance'].default_value = .18; L(nz.outputs[0], b.inputs['Height']); L(b.outputs[0], p.inputs['Normal'])
        at = N('ShaderNodeAttribute'); at.attribute_name = 'foam'; n2 = N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 1.7; n2.inputs['Detail'].default_value = 7; L(s.mp.outputs[0], n2.inputs['Vector']); ad = N('ShaderNodeMath'); ad.operation = 'ADD'; L(at.outputs['Fac'], ad.inputs[0]); L(n2.outputs[0], ad.inputs[1]); rr = N('ShaderNodeValToRGB'); rr.color_ramp.elements[0].position = .78; rr.color_ramp.elements[1].position = .92; L(ad.outputs[0], rr.inputs[0])
        lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; c1 = N('ShaderNodeMix'); c1.data_type = 'RGBA'; L(lw.outputs['Facing'], c1.inputs[0]); c1.inputs[6].default_value = rgb(deep); c1.inputs[7].default_value = rgb(col); c2 = N('ShaderNodeMix'); c2.data_type = 'RGBA'; L(rr.outputs[0], c2.inputs[0]); L(c1.outputs[2], c2.inputs[6]); c2.inputs[7].default_value = (.9, .95, 1, 1); L(c2.outputs[2], p.inputs['Base Color'])
        ro = N('ShaderNodeMapRange'); ro.inputs[3].default_value = .10; ro.inputs[4].default_value = .8; L(rr.outputs[0], ro.inputs[0]); L(ro.outputs[0], p.inputs['Roughness']); me.materials.append(m)
    def h(s, x, y, t, v):
        q = x + v * t; return s.amp * (np.sin(.42 * q + .18 * y + 1.1 * t) + .6 * np.sin(-.31 * q + .5 * y + 1.5 * t + 1) + .35 * np.sin(1.1 * q - .7 * y + 2.2 * t) + .25 * np.sin(.9 * q + 1.6 * y - 2.0 * t))
    def put(s, t, v=0, wake=0, L=12, W=2.6, shore=()):
        z = s.h(s.X, s.Y, t, v) * s.fade; f = np.zeros_like(z)
        if wake:
            b = L - s.X; a = np.abs(s.Y); arm_ = W * .25 + .34 * b; f = np.where(b > -.5, np.exp(-((a - arm_) / (.35 + .05 * b)) ** 2) * np.exp(-np.maximum(b, 0) / 26) * .55, 0); st = -L - s.X; f += np.where(st > -1, np.exp(-(a / (1.6 + .10 * np.maximum(st, 0))) ** 2) * np.exp(-np.maximum(st, 0) / 30) * .55, 0); hull = np.clip(1 - (s.X / L) ** 2, 0, 1) ** .6 * W; f += np.where((np.abs(s.X) < L), np.exp(-((a - hull - .25) / .35) ** 2) * .38, 0); z += wake * .5 * np.exp(-((a - arm_) / .8) ** 2) * (b > 0) * np.exp(-np.maximum(b, 0) / 14); f *= min(1, wake * 1.0)
        for x, y, r in shore: d = np.hypot(s.X - x, s.Y - y) - r; f = np.maximum(f, .40 * np.exp(-((d - .3 - .25 * math.sin(t * 1.3)) / .5) ** 2))
        co = np.stack([s.X, s.Y, z], 1).ravel(); s.me.vertices.foreach_set('co', co); s.ca.data.foreach_set('value', f); s.me.update(); s.mp.inputs['Location'].default_value = (v * t, 0, .25 * t)
# ---------- plants ----------
def inst(o, loc, rot=0, sc=1.0, parent=None):
    def cp(q): n = q.copy(); bpy.context.collection.objects.link(n); [setattr(cp(c), 'parent', n) for c in q.children]; return n
    n = cp(o); n.location = loc; n.rotation_euler = (0, 0, rot); n.scale = (sc,) * 3 if not hasattr(sc, '__len__') else sc; n.parent = parent; return n
def leaf_m(name, c): m = mat(name, c, .55, vary=.3, bump_scale=3, sss=.1); return m
def palm(h=5, seed=0, col='#4fa03a'):
    R = random.Random(seed); g = empty((0, 0, -300), name='palm'); cx = R.uniform(.5, 1.0) * h * .16; P = [(cx * (q / 7) ** 2, 0, h * q / 7) for q in range(8)]; tube(P, h * .028, mat('ptrunk', '#8a6238', .9, bump=.9, bump_scale=14, vary=.3), g, [1.5, 1.15, 1, .95, .9, .85, .8, .8]); m = leaf_m('frond%d' % seed, col); vs, fs = [], []
    for k in range(11):
        a = 2 * pi * k / 11 + R.uniform(-.2, .2); l = h * R.uniform(.38, .50); up = R.uniform(.25, .95); ca, sa = math.cos(a), math.sin(a)
        def q(u): r = l * u * (1 - .18 * u); return (cx + ca * r, sa * r, h + l * (up * u - (1.05 + .3 * up) * u * u))
        for i in range(15):
            u = .06 + i / 15.5; c = q(u); c2 = q(min(1, u + .055)); w = h * .115 * math.sin(pi * min(1, .12 + u * .9)) ** .7
            for s in (1, -1): n = len(vs); tip = (c[0] + (-sa * s * w) + ca * w * .5, c[1] + ca * s * w + sa * w * .5, c[2] - w * .55); vs += [c, c2, tip]; fs.append((n, n + 1, n + 2))
    me = bpy.data.meshes.new('fronds'); me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new('fronds', me); bpy.context.collection.objects.link(o); o.parent = g; [ball(h * .035, (cx + h * .04 * math.cos(b), h * .04 * math.sin(b), h * .965), mat('coco', '#5a3a1e', .7), g, seg=16) for b in (0, 2.1, 4.2)]; return g
def fern(seed=0, col='#3f8f34', n=130):
    """A leafy bush about 1 across, made of real leaves."""
    R = random.Random(seed); g = empty((0, 0, -300), name='fern'); vs, fs = [], []
    for _ in range(n):
        a, b = R.uniform(0, 2 * pi), R.uniform(-.1, 1.45); d = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))); c = d * R.uniform(.25, .42); c.z *= .9; up = (d * .6 + Vector((R.uniform(-.6, .6), R.uniform(-.6, .6), R.uniform(-.2, .7)))).normalized(); sd = up.cross(d).normalized() * .055; l = R.uniform(.20, .30); k = len(vs); m_ = c + up * l * .5 + d * .03; vs += [tuple(c), tuple(m_ + sd), tuple(c + up * l), tuple(m_ - sd)]; fs.append((k, k + 1, k + 2, k + 3))
    me = bpy.data.meshes.new('leaves'); me.from_pydata(vs, [], fs); me.materials.append(leaf_m('lf%d' % seed, col)); o = bpy.data.objects.new('leaves', me); bpy.context.collection.objects.link(o); o.parent = g; ball((.36, .36, .33), (0, 0, .05), mat('core', '#1f4a1c', .9), g, seg=16); return g
def protos():
    t = [tree((0, 0, 0), 5, None, s, c) for s, c in ((3, '#4c9434'), (8, '#3b7f2e'), (5, '#6aa83a'))]; [setattr(q, 'location', (0, 0, -300)) for q in t]; return dict(tree=t, palm=[palm(5, 1), palm(5, 2, '#5cae40'), palm(5, 4, '#3f9134')], fern=[fern(1), fern(2, '#57a83c'), fern(3, '#2f7a30'), fern(4, '#7cb84a')])
# ---------- ship ----------
def half(x): u = max(-1, min(1, x / 12)); return 2.6 * (1 - max(0, u) ** 2.6) ** .75 * (1 - .28 * max(0, -u) ** 4) if u > -.999 else 1.7
def deck(x): return D + (.9 * max(0, (x - 2) / 10) ** 1.6)
def hull(m, lo=-1.3):
    X = [-12 + i * .5 for i in range(49)]; sec = [(0, lo), (.55, lo * .9), (.86, lo * .35), (.95, .5), (1.0, 1.0)]; vs, fs = [], []
    for x in X:
        w, z = half(x), deck(x); pts = [(w * a, lo + (b - lo) if b <= .5 and k < 4 else (z if b == 1.0 else .5 + 0 * b)) for k, (a, b) in enumerate(sec)]; rk = .55 * max(0, (x - 8) / 4)
        vs += [(x + rk * max(0, zz) / 2 * 1.4, yy, zz) for yy, zz in pts] + [(x + rk * max(0, zz) / 2 * 1.4, -yy, zz) for yy, zz in pts]
    n = 10
    for i in range(len(X) - 1):
        for k in range(4): a = i * n + k; b = a + n; fs.append((a, b, b + 1, a + 1)); fs.append((a + 5, a + 6, b + 6, b + 5))
    fs += [(k, k + 1, k + 6, k + 5) for k in range(4)]; me = bpy.data.meshes.new('hull'); me.from_pydata(vs, [], fs); me.polygons.foreach_set('use_smooth', [True] * len(fs)); me.materials.append(m); o = bpy.data.objects.new('hull', me); bpy.context.collection.objects.link(o)
    s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .06; return o
def planks(g, m):
    X = [-11.9 + i * .5 for i in range(48)] + [11.95]; rk = lambda x: x + .385 * max(0, (x - 8) / 4) * deck(x); vs = []; [vs.extend([(rk(x), max(.01, half(x) - .03), deck(x) - .12), (rk(x), -max(.01, half(x) - .03), deck(x) - .12)]) for x in X]; fs = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(X) - 1)]; me = bpy.data.meshes.new('deck'); me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new('deck', me); bpy.context.collection.objects.link(o); o.parent = g
def rock_m(name='rock'): return mat(name, '#857a68', .95, bump=1, bump_scale=1.1, vary=.45)
def ship(camo=True, P=None, dens=1.0, hm=None, seed=1, skip=None):
    """The minesweeper. camo covers it in trees, bushes and rock paint; `skip(x, y)` keeps a spot clear."""
    g = empty(name='ship'); gr = mat('grey', '#93a1ab', .5, .1, bump=.15, bump_scale=3); hm = hm or (rock_m() if camo else gr); up = mat('upper', '#857a68' if camo else '#a9b5bd', .8 if camo else .5, bump=.4 if camo else .1, bump_scale=2, vary=.35 if camo else 0); dk = mat('dark', '#23282d', .5); hull(hm).parent = g; planks(g, mat('plank', '#b58a58', .75, bump=.5, bump_scale=6, vary=.2))
    if not camo: o = hull(mat('boot', '#8a2b22', .6)); o.parent = g; o.scale = (1.004, 1.012, 1); [setattr(v.co, 'z', min(v.co.z, .28)) for v in o.data.vertices]
    box((3.4, 3.4, 2.1), (2.2, 0, D + 1.0), up, parent=g, bevel=.08); box((2.4, 3.9, 1.1), (2.4, 0, D + 2.6), up, parent=g, bevel=.06); box((2.45, 3.3, .42), (2.42, 0, D + 2.72), dk, parent=g); box((2.9, 4.2, .1), (2.4, 0, D + 3.2), up, parent=g, bevel=.03); [cyl(.16, .05, (1.4 + i * .9, s * 1.71, D + 1.2), dk, parent=g, rot=(pi / 2, 0, 0)) for i in range(3) for s in (1, -1)]
    cyl(.72, 2.6, (-1.6, 0, D + 1.5), up, .62, g, (0, -.10, 0)); cyl(.64, .3, (-1.72, 0, D + 2.85), dk, .62, g, (0, -.10, 0)); box((3.2, 2.6, 1.0), (-5.0, 0, D + .5), up, parent=g, bevel=.06); cyl(.09, 6.2, (.3, 0, D + 4), dk, .05, g); tube([(.3, -1.1, D + 5.6), (.3, 1.1, D + 5.6)], .035, dk, g)
    cyl(.55, .5, (6.9, 0, deck(6.9) + .15), up, .45, g); box((.9, .8, .7), (6.9, 0, deck(6.9) + .65), up, (0, -.1, 0), g, .08); cyl(.075, 2.3, (8.2, 0, deck(6.9) + .85), dk, .055, g, (0, pi / 2 - .1, 0))
    if not camo:
        for s in (1, -1):
            for h in (.45, .85): tube([(x, s * (half(x) - .08), deck(x) + h) for x in [-11.5 + i for i in range(24)]], .018, gr, g)
            [cyl(.02, .9, (x, s * (half(x) - .08), deck(x) + .42), gr, parent=g) for x in [-11.5 + i * 1.0 for i in range(24)]]; b = ball((1.2, .42, .38), (-5, s * 1.9, D + 1.35), mat('boat', '#f2efe6', .5), g)
        cyl(.03, 2.2, (-11.6, 0, D + 1.1), dk, parent=g); [box((1.5, .02, .28), (-12.4, 0, D + 1.95 - i * .28), mat('fl%d' % i, c, .7), parent=g) for i, c in enumerate(('#c8202f', '#ffffff', '#1f4a9a'))]
    else:
        P = P or protos(); R = random.Random(seed); ok = lambda x, y: not (skip and skip(x, y))
        for i in range(int(20 * dens)):
            x = -11 + 21.5 * (i + R.uniform(.1, .9)) / (20 * dens); y = R.uniform(-.75, .75) * half(x); top = D + 3.1 if .9 < x < 3.8 else D + .9 if -6.6 < x < -3.4 else deck(x) - .1
            if -2.5 < x < -.8 or not ok(x, y): continue
            inst(P['palm' if i % 3 else 'tree'][R.randrange(3)], (x, y, top), R.uniform(0, 6.3), R.uniform(.62, 1.0) * (1 if top < 4 else .6), g)
        for i in range(int(120 * dens)):
            x = R.uniform(-11.6, 11.3); s = R.choice((1, -1)); e = i % 5; y = s * (half(x) - (.02 if e < 3 else R.uniform(.3, 1.9)))
            if ok(x, y): inst(P['fern'][R.randrange(4)], (x, y, deck(x) + (R.uniform(-.25, .2) if e < 3 else .15)), R.uniform(0, 6.3), R.uniform(1.1, 1.9), g)
        for i in range(int(44 * dens)):
            x = R.uniform(.4, 4.0) if i % 2 else R.uniform(-6.6, -3.4); s = R.choice((1, -1)); z = D + R.uniform(.9, 3.3 if i % 2 else 1.2); y = s * (1.8 if i % 2 else 1.35) * R.uniform(.3 if z > D + 2.9 else 1, 1)
            if ok(x, y): inst(P['fern'][R.randrange(4)], (x, y, z), R.uniform(0, 6.3), R.uniform(1.2, 1.9), g)
    return g
def smoke(n=7, col='#e9edf2'): m = mat('smoke', col, 1, sss=.5, emit=.05); return [ball(.3, (0, 0, -99), m, seg=20) for _ in range(n)]
def puff(S, t, x=-1.75, z=D + 3.1, rate=.38, back=3.0, y=0):
    for i, o in enumerate(S): a = (t / rate + i) % len(S); k = a / len(S); o.location = (x - back * k, y + .2 * math.sin(i * 3), z + 2.6 * k); o.scale = ((.4 + 1.9 * k) * max(0, min(1, (1 - k) * 2.2)),) * 3
# ---------- people ----------
LOOK = [dict(skin='#f0c6a4', hair='#c8752c'), dict(skin='#e0a882', hair='#3a2418'), dict(skin='#b97a50', hair='#1a1210'), dict(skin='#f3d3b8', hair='#e0b860')]
def sailor(i=0, face='happy', leafy=False, P=None):
    p = person(shirt='#f4f4ee', pants='#22355c', shoes='#1c1c20', style='short', face=face, collar='#22355c', **LOOK[i % 4]); lids(p); h = p['head']; W = mat('hat', '#fafaf5', .8); cyl(.178, .05, (0, -.01, .285), mat('band', '#1f2f55', .7), parent=h); ball((.20, .20, .052), (0, -.01, .325), W, h)
    if leafy and P: R = random.Random(i); [inst(P['fern'][R.randrange(4)], (.13 * math.cos(a), .13 * math.sin(a) - .03, .31 + .05 * (k % 2)), a, .30, h) for k, a in enumerate([j * 2 * pi / 7 for j in range(7)])]; inst(P['fern'][1], (0, -.02, .38), 0, .38, h)
    return p
def place(p, x, y, yaw, z=None): p['root'].location = (x, y, deck(x) - .12 if z is None else z); p['root'].rotation_euler.z = yaw; stand(p); return p
# ---------- places ----------
def isle(x, y, r, P, seed=0, h=1.0, trees=12):
    R = random.Random(seed); g = empty((x, y, 0), name='isle'); o = blob([((R.uniform(-.5, .5) * r, R.uniform(-.35, .35) * r, 0), (r * R.uniform(.4, .65), r * R.uniform(.4, .6), r * h * R.uniform(.2, .42))) for _ in range(7)], r * .06, 2, 'isle'); d = o.modifiers.new('d', 'DISPLACE'); tx = bpy.data.textures.new('it', 'CLOUDS'); tx.noise_scale = r * .25; d.texture = tx; d.strength = r * .22; o.data.materials.append(rock_m('irock')); o.parent = g; ball((r * 1.05, r * .9, .42), (0, 0, -.12), mat('sand', '#ecd6a0', .95, bump=.3, bump_scale=6, vary=.1), g)
    for i in range(trees): a = R.uniform(0, 6.3); q = r * .62 * math.sqrt(R.random()); inst(P['palm' if i % 2 else 'tree'][R.randrange(3)], (q * math.cos(a), q * .8 * math.sin(a), r * h * .30 * (1 - q / r)), a, R.uniform(.8, 1.3), g)
    for i in range(trees * 2): a = R.uniform(0, 6.3); q = r * R.uniform(.3, .85); inst(P['fern'][R.randrange(4)], (q * math.cos(a), q * .85 * math.sin(a), r * h * .28 * (1 - q / r) + .2), a, R.uniform(1.4, 2.4), g)
    return g
def coast(y=150, col='#4c8f4a', hz='#cfe4f6', seed=2, n=9):
    R = random.Random(seed); m = mat('hills', col, .95, vary=.35, bump_scale=.12); haze(m, rgb(hz), .0035); [ball((R.uniform(40, 70), 30, R.uniform(14, 40)), (-170 + i * 340 / n, y + R.uniform(0, 40), -3), m, seg=32) for i in range(n)]
def light(mode='day'):
    if mode == 'day': sky(*DAY, .95); sun((.80, 0, .55), 5, '#fff1d6', .01)
    elif mode == 'dawn': sky('#3f78c8', '#f0b48a', '#ffdf9f', .95); sun((1.0, 0, .75), 4.6, '#ffdcae', .015)
    else:
        sky('#081436', '#173a7c', '#5f93d4', .85); sun((.75, 0, .55), 5.2, '#c4d9ff', .01); R = random.Random(1); m = mat('star', '#ffffff', emit=5)
        for _ in range(150): a, b = R.uniform(0, 2 * pi), R.uniform(.05, 1.2); ball(R.uniform(.5, 1.1), (700 * math.cos(a) * math.cos(b), 700 * math.sin(a) * math.cos(b), 700 * math.sin(b)), m, seg=8)
    return None
def moon(loc, r=34): ball(r, loc, mat('moon', '#fff4d6', .9, emit=2.2, vary=.12, bump_scale=.03), seg=48)
# ---------- shots ----------
def bob(g, t, a=1.0): g.location.z = .10 * a * math.sin(t * 1.7); g.rotation_euler = (.018 * a * math.sin(t * 1.3), .012 * a * math.sin(t * 1.6 + 1), 0)
def s_hook():
    light('night'); moon((-560, 190, 150)); S = Sea(.20, '#2a6fb0', '#0b2f60'); g = ship(); K = smoke(8, '#aab8cc'); cam = Cam(33); area((16, -20, 12), (2, 0, 3), 10, 2600, '#cfe0ff')
    def f(t, D_): S.put(t, 5.0, 1.0); bob(g, t); puff(K, t, back=7); e = ease(t / D_); cam.put(lerp((27, -17, 11), (20.5, -11.5, 5.2), e), lerp((1, 0, 2.8), (4, 0, 3.6), e), None, .12, t)
    return f
def s_peek():
    """Leaves rustle, three sailors pop up, look around, freeze."""
    light('night'); moon((-60, 560, 190), 40); P = protos(); S = Sea(.20, '#2a6fb0', '#0b2f60'); g = ship(P=P, skip=lambda x, y: 3.9 < x < 8.4 and y < -.6); [setattr(c, 'hide_render', True) for c in g.children if c.type == 'MESH' and c.location.x > 6.3 and c.name.startswith(('Cube', 'Cone'))]; R = random.Random(2); B = [inst(P['fern'][i % 4], (4.0 + i * .30, -2.28 + R.uniform(-.1, .12), deck(6) + .05 + R.uniform(-.1, .18)), i, R.uniform(1.0, 1.35), g) for i in range(15)]; C = [sailor(i, ('wow', 'happy', 'wow')[i], True, P) for i in range(3)]; X = (5.25, 6.1, 6.95); area((7, -9, 6), (6, -2, 3.4), 3, 420, '#dbe6ff'); [inst(P['palm'][i % 3], (4.4 + i * 1.3, .9, deck(6)), i, .8, g) for i in range(4)]; cam = Cam(36, 4)
    def f(t, D_):
        S.put(t, 5, 1)
        for i, p in enumerate(C):
            k = ease((t - .10 - .16 * (i % 2) - .1 * i) / .22); o = 1 + .10 * math.sin(min(pi, max(0, t - .32 - .1 * i) * 9)); place(p, X[i], -1.75, pi, deck(6) - .25 - 1.05 * (1 - k * o)); p['root'].parent = None; p['head'].rotation_euler = (0, 0, .75 * math.sin(t * 3.0 + i * 2) * ease((t - .6) / .2) * (1 - ease((t - 1.9) / .15))); blink_p(p, t, (.9 + i * .15, 2.05 + .1 * i)); arm(p, 0, 1.9, .25, 1.0); arm(p, 1, 1.9, .25, 1.0)
        for i, b in enumerate(B): b.rotation_euler = (.12 * math.sin(t * 16 + i) * (t < .7) + .03 * math.sin(t * 3 + i), 0, i)
        cam.put(lerp((6.2, -6.4, 4.0), (6.1, -5.3, 4.05), ease(t / D_)), (6.1, -1.7, 3.92), (6.1, -1.8, 4), .02, t)
    return f
def s_ship():
    light(); coast(120); P = protos(); S = Sea(.10); g = ship(False); isle(-30, 60, 12, P, 3); C = [place(sailor(i), 8.2 - i * 1.9, -1.2 * (1 if i % 2 else .3), -pi / 2 * 0 + pi) for i in range(3)]; [setattr(p['root'], 'parent', g) for p in C]; cam = Cam(33)
    def f(t, D_):
        S.put(t, 0, .0, shore=((-30, 60, 12),)); bob(g, t, .8); [wave_(p, t, i) for i, p in enumerate(C)]; e = ease(t / D_); cam.put(lerp((25, -14, 5.5), (19, -19, 4.5), e), lerp((1, 0, 3.4), (0, 0, 3.4), e), None, .06, t)
    return f
def wave_(p, t, i): arm(p, 0, 2.9, -(.5 + .22 * math.sin(t * 9 + i)), .12); arm(p, 1, .1, .1, .2); blink_p(p, t, (1 + i * .3, 2.5))
Q = .22; MX = lambda lon, lat: ((lon - 122) * Q, (lat + 19) * Q)
def map_set():
    """Table-top map with real coastlines. Returns four toy ships at Surabaya."""
    sky('#5aa0e0', '#a8d0f4', '#e8f4ff', .8); sun((.55, .25, .3), 4.2, '#fff2dc', .03); box((60, 60, .1), (0, 0, -.05), mat('msea', '#1f86c8', .25, coat=.6, bump=.5, bump_scale=3, vary=.06)); G = mat('mland', '#7fb24a', .85, vary=.25, bump_scale=1.2, bump=.5); A = mat('mred', '#d99a52', .85, vary=.22, bump_scale=1.0, bump=.5)
    for ft in json.load(open(os.environ.get('LAND', os.path.expanduser('~/.cache/land/land.json'))))['features']:
        ge = ft['geometry']; ps = ge['coordinates'] if ge['type'] == 'MultiPolygon' else [ge['coordinates']]
        for p in ps:
            r = [(x, y) for x, y in p[0]]
            if not any(85 < x < 165 and -50 < y < 25 for x, y in r) or len(r) > 700: continue
            au = any(125 < x < 140 and -30 < y < -20 for x, y in r) or (min(x for x, y in r) < 120 < max(x for x, y in r) and min(y for x, y in r) < -30); cu = bpy.data.curves.new('land', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = .05; cu.bevel_depth = .015; sp = cu.splines.new('POLY'); sp.points.add(len(r) - 2); [setattr(sp.points[i], 'co', (*MX(*r[i]), 0, 1)) for i in range(len(r) - 1)]; sp.use_cyclic_u = True; cu.materials.append(A if au else G); o = bpy.data.objects.new('land', cu); bpy.context.collection.objects.link(o); o.location.z = .03
    w = mat('ink', '#1d2a3a', .6); wh = mat('inkw', '#ffffff', .5, emit=.25); text('JAVA', .30, (*MX(110.6, -5.1), .06), wh, (0, 0, 0)); text('AUSTRALIA', .22, (*MX(118.3, -25.8), .12), wh, (0, 0, 0)); g = ship(False); T_ = [g] + [inst(g, (0, 0, 0)) for _ in range(3)]; return T_
def s_lost():
    """Four toy ships wait off Java. Three go under, one by one."""
    T_ = map_set(); x, y = MX(112.9, -9.6); L = [(x, y), (x - .40, y - .58), (x + .44, y - .30), (x + .08, y - .78)]; r = .023; R = mat('ring', '#ffffff', .5, emit=.5); rings = [_torus(.20, .012, (a, b, .01), R) for a, b in L[1:]]; cam = Cam(36, 5); M = empty(); big = mat('spot', '#ffd21f', .4, emit=.8); sp = _torus(.55, .018, (x, y, .01), big)
    def f(t, D_):
        for i, (s, (a, b)) in enumerate(zip(T_, L)):
            k = ease((t - (3.2 + (i - 1) * .85)) / .9) if i else 0; s.scale = (r * 1.25,) * 3 if not i else (r if k < .97 else .0001,) * 3; s.location = (a, b, .045 + .012 * math.sin(t * 2.4 + i) - .30 * k); s.rotation_euler = (.05 * math.sin(t * 2 + i), -1.0 * k, -2.3 + .15 * i)
        for i, o in enumerate(rings): k = (t - (3.5 + i * .85)) / .9; o.hide_render = not 0 < k < 1; o.scale = (max(.01, 2.2 * k),) * 2 + (max(.01, 1 - k),)
        k = ease((t - .1) / .4); sp.scale = (k * (1 + .06 * math.sin(t * 6)),) * 2 + (1,); sp.hide_render = t > 2.4; e = ease(t / 2.6); e2 = ease((t - 2.6) / 1.4); cam.put(lerp(lerp((x + .3, y - 3.2, 4.2), (x + .2, y - 1.9, 1.5), e), (x + .05, y - 2.35, 2.0), e2), lerp((x, y + .55, 0), (x, y - .42, 0), max(.35 * e, e2)), (x, y - .3, 0), .01, t)
    return f
def s_far():
    """A dotted line grows from Java to the south-west of Australia."""
    T_ = map_set(); [setattr(s, 'location', (0, 0, -50)) for s in T_[1:]]; W = [(112.9, -9.6), (111.2, -15), (110.8, -21), (111.4, -27), (114.6, -32)]; N = 30; Y = mat('dot', '#ffd21f', .4, emit=.9); P = []
    for i in range(N + 1): u = i / N * (len(W) - 1); k = min(len(W) - 2, int(u)); P.append(MX(*lerp(W[k], W[k + 1], u - k)))
    Dd = [ball((.045, .045, .03), (a, b, .03), Y, seg=14) for a, b in P[2:]]; s = T_[0]; s.scale = (.042,) * 3; fl = empty((*MX(116.2, -31.9), .10)); fl.rotation_euler.x = -.95; cyl(.02, .7, (0, 0, .35), mat('pole', '#ffffff', .4), parent=fl); box((.36, .02, .22), (.19, 0, .58), mat('goal', '#e4352b', .6), parent=fl); cam = Cam(36, 6)
    def f(t, D_):
        g = (t - .1) / 2.0; s.location = (*P[0], .05 + .01 * math.sin(t * 2.4)); s.rotation_euler = (.05 * math.sin(t * 2), 0, -1.9)
        for i, o in enumerate(Dd): k = ease((g - i / len(Dd) * .9) / .1); o.scale = (max(.001, k * (1 + .35 * math.sin(t * 8 - i * .5))),) * 3
        k = ease((t - 1.9) / .25); fl.scale = (max(.001, k * (1 + .2 * math.sin(min(pi, max(0, t - 2.1) * 9)))),) * 3; e = ease(t / 2.4); cam.put(lerp((MX(112, 0)[0], MX(0, -18)[1], 2.6), (MX(114, 0)[0], MX(0, -33)[1], 7.6), e), lerp((*MX(112.5, -9.5), 0), (*MX(114, -20.5), 0), e), None, .01, t)
    return f
def duck(c='#ffd23f', s=1.0):
    g = empty(name='duck'); m = mat('duck', c, .5, sss=.2); ball((.34, .22, .20), (0, 0, .12), m, g); ball(.15, (.24, 0, .44), m, g); ball((.10, .16, .12), (-.32, 0, .24), m, g, (0, .5, 0)); ball((.09, .07, .025), (.40, 0, .41), mat('bill', '#f08a1f', .4), g); [ball(.025, (.34, sd * .10, .49), mat('eyeb', '#101010', .1, coat=1), g, seg=16) for sd in (1, -1)]; [ball((.20, .05, .12), (-.05, sd * .21, .17), m, g) for sd in (1, -1)]; g.scale = (s,) * 3; return g
def s_slow():
    """The ship chugs along. A family of ducks overtakes it."""
    light(); coast(190); S = Sea(.06); g = ship(False); K = smoke(8); p = place(sailor(1, 'sad'), 9.3, -1.25, pi, deck(9.3) - .12); p['root'].parent = g; Du = [duck('#ffffff', 1.9)] + [duck('#ffd23f', 1.15) for _ in range(3)]; cam = Cam(33, 9)
    def f(t, D_):
        S.put(t, 1.3, .45); bob(g, t, .7); puff(K, t, rate=.45, back=2.5); arm(p, 0, .9, .05, 1.1); arm(p, 1, .9, .05, 1.1); p['body'].rotation_euler.x = -.25; x0 = lerp(3.5, 15.5, t / D_); p['head'].rotation_euler = (-.30, 0, max(-.9, min(.9, (x0 - 9.3) * .16))); blink_p(p, t, (1.2, 2.3))
        for i, d in enumerate(Du): x = x0 - (0, 1.5, 2.45, 3.4)[i]; y = -6.4 + .15 * (i % 2); d.location = (x, y, float(S.h(x, y, t, 1.3)) - .05 + .04 * abs(math.sin(t * 7 + i))); d.rotation_euler = (.06 * math.sin(t * 7 + i), 0, .10 * math.sin(t * 3.5 + i))
        cam.put(lerp((19.5, -13.5, 2.9), (20, -12.5, 2.5), t / D_), lerp((8.0, -3.4, 2.1), (9.6, -3.4, 2.0), t / D_), (x0, -6.4, .5), .05, t)
    return f
def s_trees():
    """Time-lapse: sailors hurry past with plants while the deck fills up."""
    light(); coast(150); P = protos(); S = Sea(.06); g = ship(False); R = random.Random(4); IT = []
    for i in range(62):
        x = R.uniform(-9, 9.5); s = R.choice((1, -1)); e = i % 4; y = s * (half(x) - .1 if e else R.uniform(.9, 1.7)); o = inst(P['fern'][R.randrange(4)] if e else P['palm'][R.randrange(3)], (x, y, deck(x) - .05), R.uniform(0, 6), 1, g); IT.append((o, .25 + 1.6 * (i / 62), R.uniform(1.2, 1.9) if e else R.uniform(.55, .85)))
    for i in range(16): x = R.uniform(.9, 3.9); IT.append((inst(P['fern'][i % 4], (x, R.uniform(-1.9, 1.9), D + (3.3 if i % 2 else R.uniform(.8, 2.6))), i, 1, g), .5 + i * .08, 1.7))
    C = [sailor(i, ('happy', 'wow')[i % 2]) for i in range(4)]
    for i, p in enumerate(C): q = inst(P['palm' if i % 2 else 'fern'][i % 3], (-.02, .22, .30), 0, .42 if i % 2 else .95, p['body']); q.rotation_euler = (-.3, .5, 0)
    cam = Cam(30)
    def f(t, D_):
        S.put(t, 0, 0); bob(g, t, .4)
        for o, a, s in IT: k = (t - a) / .22; o.scale = (max(.001, s * ease(k) * (1 + .25 * math.sin(min(pi, max(0, k - .6) * 3)))),) * 3
        for i, p in enumerate(C): d = 1 if i % 2 else -1; x = (3.5 + i * 2.2 + d * 3.4 * t - (4 if d > 0 else -3)) ; x = max(4.9, min(10.2, x)) if i < 9 else x; y = (-1.15, 1.0, -.1, .45)[i]; place(p, x, y, -pi / 2 * d); walk(p, t + i * .3, 3.0, .6, False); arm(p, 0, 1.3, -.1, .9); arm(p, 1, 1.3, -.1, .9)
        cam.put(lerp((15.5, -3.6, 7.4), (14.8, 2.6, 6.9), ease(t / D_)), (3.4, 0, 3.3), None, .05, t)
    return f
def s_paint():
    """Grey metal turns into rock behind the brushes."""
    light(); m, nt, p_ = new_('painted'); N = nt.nodes.new; L = nt.links.new; tc = N('ShaderNodeTexCoord'); sx = N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'], sx.inputs[0]); nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.4; nz.inputs['Detail'].default_value = 5; L(tc.outputs['Object'], nz.inputs['Vector']); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY_ADD'; L(nz.outputs[0], mu.inputs[0]); mu.inputs[1].default_value = 1.3; L(sx.outputs[0], mu.inputs[2]); th = N('ShaderNodeMath'); th.operation = 'LESS_THAN'; L(mu.outputs[0], th.inputs[0]); th.inputs[1].default_value = 0
    rp = N('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position = .32; rp.color_ramp.elements[1].position = .68; rp.color_ramp.elements[0].color = rgb('#4f4638'); rp.color_ramp.elements[1].color = rgb('#b3a488'); x_ = rp.color_ramp.elements.new(.5); x_.color = rgb('#857a68'); L(nz.outputs[0], rp.inputs[0]); mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; L(th.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = rgb('#93a1ab'); L(rp.outputs[0], mx.inputs[7]); L(mx.outputs[2], p_.inputs['Base Color']); p_.inputs['Roughness'].default_value = .6
    P = protos(); S = Sea(.06); g = ship(False, hm=m); R = random.Random(5); [inst(P['fern'][R.randrange(4)], (-7 + i * .42, -half(-7 + i * .42) + .0, D + R.uniform(-.1, .15)), i, R.uniform(1.1, 1.7), g) for i in range(30)]; [inst(P['palm'][i % 3], (-6 + i * 2.1, -1.2, D), i, .8, g) for i in range(6)]; wd = mat('wood', '#a8743c', .8, bump=.5, bump_scale=8); box((4.4, .5, .07), (.1, -3.1, .05), wd, bevel=.01); rp_ = mat('rope', '#d8c08a', .9); [tube([(x, -3.1, .05), (x, -2.75, D + .2)], .02, rp_) for x in (-1.9, 2.1)]; A, B = sailor(0), sailor(3, 'wow'); br = []
    for q in (A, B): h = empty((0, .02, -.30), q['elbows'][0]); cyl(.016, .30, (0, 0, -.05), wd, parent=h); box((.16, .06, .12), (0, 0, -.24), mat('brush', '#6f6450', .9), parent=h, bevel=.02); br.append(h)
    bk = cyl(.14, .24, (.1, -3.1, .22), mat('bucket', '#c9ced3', .3, .9), .16); cyl(.145, .02, (.1, -3.1, .335), mat('pnt', '#857a68', .3)); cam = Cam(36, 6)
    def f(t, D_):
        S.put(t, 0, 0); e = t / D_; th.inputs[1].default_value = lerp(-2.0, 3.3, e)
        for q, x, ph, yaw in ((A, lerp(-1.3, .75, e), 0, -.25), (B, 1.75, 1.5, .25)):
            place(q, x, -3.15, yaw - .0, .09); w = math.sin(t * 9 + ph); arm(q, 0, 2.0 + .45 * w, .1, .25); arm(q, 1, .3, .1, .5); q['body'].rotation_euler.z = .12 * w; q['head'].rotation_euler = (.1, 0, 0); blink_p(q, t, (.8, 2))
        k = ease((t - 1.7) / .3); A['head'].rotation_euler = (0, 0, 1.3 * k); cam.put(lerp((-3.6, -8.6, 1.9), (-2.0, -7.6, 1.7), ease(e)), lerp((-.6, -2.6, 1.35), (.5, -2.7, 1.25), ease(e)), (0, -3.1, 1.2), .03, t)
    return f
def bay(P, cam_=True): coast(170); I = [(-26, 34, 11), (24, 44, 13), (6, 74, 15)]; [isle(x, y, r, P, i + 4, .9, 11) for i, (x, y, r) in enumerate(I)]; return I
def s_still():
    """Broad daylight. Which one is the ship?"""
    light(); P = protos(); S = Sea(.05, '#1fa0c0', '#0d5f95'); g = ship(P=P, dens=1.2); I = bay(P); B = [bird('#f4f4f4') for _ in range(4)]; [setattr(b[0], 'scale', (6,) * 3) for b in B]; cam = Cam(31)
    def f(t, D_):
        S.put(t, 0, 0, shore=[*I]); e = ease(t / D_)
        for i, (b, ws) in enumerate(B): b.location = (-14 + 6 * t + i * 4, 8 + i * 3, 15 + i * 1.3); b.rotation_euler.z = -pi / 2; a = .6 * math.sin(t * 9 + i); ws[0].rotation_euler.y = -a; ws[1].rotation_euler.y = a
        cam.put(lerp((24, -27, 9.5), (19, -23, 7.5), e), lerp((2, 4, 4.6), (1, 2, 4.0), e), None, .05, t)
    return f
def s_statue():
    """Three sailors hold branches and do not move a muscle."""
    light(); P = protos(); S = Sea(.05, '#1fa0c0', '#0d5f95'); I = bay(P); g = ship(P=P, skip=lambda x, y: x > 5.2 and y < 1.2, dens=.8); [setattr(c, 'hide_render', True) for c in g.children if c.type == 'MESH' and c.location.x > 6.3 and c.name.startswith(('Cube', 'Cone'))]; C = [sailor(i, ('wow', 'sad', 'wow')[i], True, P) for i in range(3)]; sw = mat('sweat', '#9fd8ff', .05, coat=1); dr = ball((.018, .018, .028), (0, 0, 0), sw, C[1]['head'], seg=14); cam = Cam(40, 5)
    for i, p in enumerate(C): place(p, 7.0, (-1.05, -.25, .55)[i], -pi / 2); arm(p, 0, 0, 2.25, .2); arm(p, 1, 0, 2.25, .2); [inst(P['fern'][(i + k) % 4], (0, .0, -.42), k, .55, p['elbows'][k]) for k in (0, 1)]
    def f(t, D_):
        S.put(t, 0, 0); [blink_p(p, t, (9,)) for p in C]; blink_p(C[1], t, (.55, .8)); C[0]['head'].rotation_euler.z = -.0; C[2]['head'].rotation_euler.z = .45 * ease((t - .7) / .15) * (1 - ease((t - 1.15) / .15)); dr.location = (.10, .165, lerp(.27, .08, t / D_)); cam.put(lerp((11.3, -.9, 4.3), (10.4, -.5, 4.1), ease(t / D_)), (7, -.25, 3.95), (7, -.25, 4), .01, t)
    return f
def s_sail():
    light('night'); moon((-330, 560, 190), 46); S = Sea(.28, '#2a6fb0', '#0b2f60'); g = ship(); K = smoke(8, '#aab8cc'); area((20, -16, 10), (4, 0, 3), 9, 2400, '#cfe0ff'); W = mat('spray', '#eef6ff', .6); R = random.Random(7); sp = [(ball(R.uniform(.04, .13), (0, 0, 0), W, seg=10), R.random(), R.choice((1, -1)), R.uniform(1.5, 3.4), R.uniform(1.2, 2.6)) for _ in range(60)]; cam = Cam(30)
    def f(t, D_):
        S.put(t, 8.5, 1.3); bob(g, t, 1.6); puff(K, t, rate=.25, back=11)
        for o, a, s, v, u in sp: k = (t * 1.5 + a) % 1; o.location = (12 - 4.5 * k, s * (.5 + v * k), .2 + u * 2.2 * k - 3.2 * k * k); o.scale = (1 - .6 * k,) * 3
        cam.put(lerp((24, -8.5, 1.6), (21, -12.5, 2.6), t / D_), lerp((5, 0, 3.6), (3, 0, 3.8), t / D_), None, .15, t * 2)
    return f
def s_arrive():
    """Morning, Australia ahead. Leaves and hats fly."""
    light('dawn'); P = protos(); S = Sea(.10, '#2b93c8', '#12508c'); g = ship(P=P, skip=lambda x, y: x > 4.6 and abs(y) < 2.0, dens=.8); [setattr(c, 'hide_render', True) for c in g.children if c.type == 'MESH' and c.location.x > 6.3 and c.name.startswith(('Cube', 'Cone'))]; C = [sailor(i, 'happy', i == 1, P) for i in range(4)]; K = [(7.4, -1.05), (8.2, -.25), (7.5, .75), (6.2, 0.1)]
    m = mat('shore', '#c9a468', .95, vary=.3, bump_scale=.1); haze(m, rgb('#ffdcae'), .0025); [ball((60, 26, h), (-60 * 0 - 190, -120 + i * 55, -2), m, seg=32) for i, h in enumerate((9, 13, 10, 14, 9))]; R = random.Random(3); lf = [leaf_m('fl%d' % i, c) for i, c in enumerate(('#57a83c', '#7cb84a', '#3f8f34'))]; fly = [(ball((.09, .05, .01), (0, 0, 0), R.choice(lf), seg=8), R.uniform(5.5, 9), R.uniform(-1.8, 1.8), R.uniform(2.6, 5.2), R.uniform(0, .9), R.uniform(-1, 1)) for _ in range(70)]; W = mat('hatw', '#fafaf5', .8); hs = [ball((.24, .24, .07), (0, 0, 0), W) for _ in range(3)]; cam = Cam(31, 7)
    for c in list(g.children): c.hide_render = c.hide_render
    def f(t, D_):
        S.put(t, 2.5, .6); bob(g, t, .5)
        for i, p in enumerate(C):
            x, y = K[i]; w = abs(math.sin(t * 6.2 + i * 1.1)); place(p, x, y, -pi / 2 + (.25, .0, -.25, 0)[i], deck(x) - .12 + .28 * w); arm(p, 0, 2.9, -(.35 + .2 * math.sin(t * 12 + i)), .15); arm(p, 1, 2.9, -(.35 + .2 * math.cos(t * 12 + i)), .15); [setattr(p['knees'][k], 'rotation_euler', (-.7 * w, 0, 0)) for k in (0, 1)]; [setattr(p['legs'][k], 'rotation_euler', (.35 * w, 0, 0)) for k in (0, 1)]; p['head'].rotation_euler = (.15, .1 * math.sin(t * 6 + i), 0); blink_p(p, t, (1 + .2 * i, 2.3))
        for o, x, y, u, a, v in fly: q = max(0, t - a); z = 3.3 + u * q - 2.0 * q * q; o.location = (x + .2 * math.sin(q * 5 + u), y + v * q, max(2.5, z)); o.rotation_euler = (q * 5 + u, q * 4, u); o.hide_render = q <= 0
        for i, o in enumerate(hs): q = max(0, t - .35 - .3 * i); o.location = (K[i][0] - .1, K[i][1] + .3 * (i - 1) * q, 4.9 + 4.2 * q - 2.6 * q * q); o.rotation_euler = (q * 7, q * 3, 0); o.hide_render = q <= 0 or q > 1.9
        cam.put(lerp((13.9, -2.2, 4.3), (13.3, .8, 4.6), ease(t / D_)), (7.3, -.1, 4.15), (7.5, 0, 4), .03, t)
    return f
def s_museum():
    """Today: a clean ship at the quay, visitors, Dutch houses."""
    light(); S = Sea(.04, '#3a86b0', '#174f7c'); g = ship(False); box((90, 12, 2.2), (0, -9.4, .0), mat('quay', '#a39a8c', .9, bump=.5, bump_scale=2, vary=.15), bevel=.06); R = random.Random(3); W = ['#b5533c', '#e9d9b8', '#7a8fa0', '#c98a4a', '#8a3f34', '#dfe3e0', '#5f7f5a']; wm = mat('win', '#22384a', .1, coat=1); wt = mat('trim', '#ffffff', .7); rf = mat('roof', '#4a3a36', .8)
    for i in range(15):
        x = -44 + i * 6.2; h = R.uniform(8, 11); m = mat('dh%d' % i, W[i % 7], .85, vary=.1, bump_scale=3, bump=.3); box((5.9, 7, h), (x, 24, h / 2), m); [box((5.9 * q, 7, 1.0), (x, 24, h + .5 + j * 1.0), m) for j, q in enumerate((.72, .46, .22))]; [box((1.05, .1, 1.5), (x + a, 20.48, 2.2 + k * 2.6), wm) for a in (-1.7, 0, 1.7) for k in range(int((h - 1.5) / 2.6))]; [box((5.9, .2, .18), (x, 20.45, 1.05 + k * 2.6), wt) for k in range(int((h - 1.5) / 2.6) + 1)]
    box((120, 14, 1.4), (0, 24, .3), mat('quay2', '#8f887c', .9)); V = [person(shirt='#e4572e', hair='#7a4a22', skin='#f0c6a4'), person(shirt='#3b82c4', hair='#1a1210', skin='#7a4a2c', style='curly', scale=.66, cap='#f2b134'), person(shirt='#8e5bb5', hair='#c8752c', skin='#f0c9a4', style='long')]; XY = [(9.4, -5.0), (10.3, -4.7), (11.4, -5.2)]; cyl(.06, 1.3, (7.0, -4.6, 1.7), mat('sp', '#3a3a3a', .5)); box((1.9, .08, .8), (7.0, -4.62, 2.5), mat('sgn', '#1f4a9a', .5), bevel=.03); mu = text('MUSEUM', .34, (7.0, -4.67, 2.38), mat('mt', '#ffffff', .5, emit=.5), (pi / 2, 0, 0)); cam = Cam(31, 10)
    [setattr(o.rotation_euler, 'z', .55) for o in [mu]]; [setattr(o.rotation_euler, 'z', .55) for o in bpy.data.objects if o.location.x == 7.0 and o.type == 'MESH']
    def f(t, D_):
        S.put(t, 0, 0); bob(g, t, .3)
        for i, p in enumerate(V): stand(p); p['root'].location = (*XY[i], 1.1 + (.10 * abs(math.sin(t * 7)) if i == 1 else 0)); p['root'].rotation_euler.z = (.55, .5, .9)[i]; p['head'].rotation_euler = (.15, 0, .2 * math.sin(t * 1.5 + i))
        arm(V[1], 1, 1.75 + .1 * math.sin(t * 8), .1, .1); arm(V[0], 0, .9, .1, 1.5); cam.put(lerp((17.5, -11.5, 4.4), (16.3, -12.5, 4.0), ease(t / D_)), lerp((4.5, 0, 4.0), (4.5, -.5, 3.8), ease(t / D_)), (10, -5, 2), .04, t)
    return f
def s_hold():
    """One sailor in full costume. A bird decides he is a tree."""
    light(); P = protos(); S = Sea(.05, '#1fa0c0', '#0d5f95'); I = bay(P); g = ship(P=P, skip=lambda x, y: x > 5.2 and y < 1.5, dens=.8); [setattr(c, 'hide_render', True) for c in g.children if c.type == 'MESH' and c.location.x > 6.3 and c.name.startswith(('Cube', 'Cone'))]; p = sailor(0, 'wow', True, P); place(p, 7.2, -.35, -pi / 2); R = random.Random(9); [inst(P['fern'][R.randrange(4)], (R.uniform(-.17, .17), .10 * R.choice((1, .9, -1)), R.uniform(.02, .34)), i, .36, p['body']) for i in range(12)]; [inst(P['fern'][(1 + k) % 4], (0, 0, -.42), k, .6, p['elbows'][k]) for k in (0, 1)]; b, ws = bird('#3a6fc4'); b.scale = (1.9,) * 3; cam = Cam(44, 4); [inst(P['fern'][i % 4], (5.7, -1.8 + i * .5, deck(5.7)), i, 1.4) for i in range(7)]
    def f(t, D_):
        S.put(t, 0, 0); k = ease((t - .5) / .75); wob = .05 * math.exp(-max(0, t - 1.25) * 4) * math.sin((t - 1.25) * 22) * (t > 1.25); arm(p, 0, 0, 2.0, .2); arm(p, 1, 0, 2.0, .2); p['body'].rotation_euler.y = wob; z = 4.72; b.location = lerp((6.6, -3.2, 6.2), (7.25, -.37, z + .0), k); b.rotation_euler = (0, 0, lerp(.2, -pi / 2 - .5, k) + .7 * (math.sin(t * 2.2) > .3) * (t > 1.7)); fl = 1 - ease((t - 1.15) / .15); a = .9 * math.sin(t * 40) * fl + .9 * (1 - fl); ws[0].rotation_euler.y = -a if fl else 1.3; ws[1].rotation_euler.y = a if fl else -1.3
        p['head'].rotation_euler = (.0, 0, (.5 * ease((t - .5) / .2) * (1 - ease((t - 1.0) / .2)))); blink_p(p, t, (1.3, 1.5, 3.2)); cam.put(lerp((11.6, -1.3, 4.25), (10.2, -.6, 4.2), ease(t / D_)), (7.2, -.35, 4.05), (7.25, -.35, 4.2), .012, t)
    return f
def s_cta():
    """A small, innocent island. Then it leaves."""
    light(); P = protos(); S = Sea(.05, '#1fa0c0', '#0d5f95', n=360); coast(200); g = empty(name='tiny'); o = ball((1.9, 1.6, .55), (0, 0, -.05), mat('sand2', '#f0dca8', .95, bump=.4, bump_scale=8, vary=.1), g); inst(P['palm'][0], (-.2, .1, .4), .4, .72, g); inst(P['palm'][1], (.45, .3, .35), 2.6, .5, g); [inst(P['fern'][i % 4], (1.0 * math.cos(a), .85 * math.sin(a), .35), a, .8, g) for i, a in enumerate((.3, 1.5, 2.6, 3.9, 5.6))]; b, ws = bird('#f4f4f4'); b.scale = (3.2,) * 3; b.parent = g; p = sailor(3, 'happy', True, P); p['root'].parent = g; K = smoke(6); cam = Cam(34)
    def f(t, D_):
        v = max(0, t - 1.45); x = -.3 + .75 * v * v; g.location = (x, 0, .03 * math.sin(t * 2)); g.rotation_euler = (0, -.05 * ease(v / .3), 0); b.location = (1.15, -.75, .58 + .5 * max(0, math.sin(min(pi, max(0, t - 1.5) * 7)))); b.rotation_euler = (0, 0, -pi / 2 - .9 + (1.2 if .6 < t < 1.1 else 0)); a = .9 * math.sin(t * 40) if 1.5 < t < 2.0 else 1.25; ws[0].rotation_euler.y = a; ws[1].rotation_euler.y = -a
        k = ease((t - 1.9) / .25); stand(p); p['root'].location = (.15, -.75, -.75 - .9 * (1 - k)); p['root'].rotation_euler.z = pi + .1; arm(p, 0, 2.9, -(.5 + .22 * math.sin(t * 11)), .12); arm(p, 1, .6, .2, .9); blink_p(p, t, (2.5, 3.4)); S.put(t, 0, 0, shore=((x, 0, 1.75),))
        if v > .05: X = S.X; f_ = np.where(X < x - 1.2, np.exp(-(S.Y / (.9 + .12 * (x - X))) ** 2) * np.exp(-(x - X) / (1 + 2.5 * v)) * .6, 0); S.ca.data.foreach_set('value', np.maximum(f_, .36 * np.exp(-((np.hypot(X - x, S.Y) - 1.95) / .4) ** 2)))
        puff(K, v * 1.0, x - 1.5, .35, .3, 2.2) if v > .1 else [setattr(q, 'location', (0, 0, -50)) for q in K]; cam.put(lerp((1.2, -8.4, 2.6), (2.2, -9.2, 2.3), ease(t / D_)), lerp((.0, 0, 1.7), (x + .2, 0, 1.6), ease(t / 2)), None, .03, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, CALM, {})
