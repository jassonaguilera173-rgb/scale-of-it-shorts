"""Episode: The Dog Who Was Told to Stay. The dog sits at the origin facing -Y, towards the harbour; a thousand years change around him.
Usage: python stay.py SHOT OUT_DIR [first] [last] [step] [--draft]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit2 import *
from kit2 import _ss, _mix
FPS = 24
SHOTS = {'city': 6.15, 'word': 2.0, 'ship': 4.15, 'years': 2.85, 'tele': 3.0, 'dog1': 2.0, 'fly': 2.65, 'dog2': 1.9, 'moon': 3.05, 'dog3': 2.0, 'grow': 3.55, 'girl': 4.8, 'kind': 3.1, 'up': 1.7, 'walk': 2.2, 'outro': 4.8}
FAST = {'up', 'grow', 'fly', 'girl', 'walk'}
DAY, GOLD, NIGHT = ('#1f6fd6', '#6fb3f0', '#dcefff'), ('#4f86d0', '#ffc98a', '#ffe3b8'), ('#050a1e', '#0e1c44', '#24386e')
H_ = .62                                                   # the dog's sitting height in metres
SEA = -6.3
hgt = lambda x, y: (min(-5.2 * _ss(5, 24, math.hypot(x, y)), -5.9 * _ss(-1.5, -13, y)) - 2.4 * _ss(-14, -26, y) + .35 * noise.noise(Vector((x * .12, y * .12, 1))) * _ss(3, 9, math.hypot(x, y)) + 9 * _ss(70, 220, math.hypot(x, y)) * _ss(-10, 40, y) * (.6 + .6 * noise.noise(Vector((x * .01, y * .01, 4)))))

def spaced(a, b, n, p=1.0): return [a + (b - a) * (i / (n - 1)) ** p for i in range(n)]
def hill(W, col='#62a83a', trees=40, seed=1, sea='#2b8c9c', grass=True):
    """Hill above a harbour: sea in front (-Y), land behind."""
    xs = sorted([s * v for v in spaced(.35, 240, 26, 2) for s in (1, -1)]); ys = sorted([-v for v in spaced(.35, 60, 20, 1.7)] + spaced(.3, 240, 26, 2)); o = surface(hgt, xs, ys, mat('hill', col, .95, bump=.9, bump_scale=5, vary=.35)); W.add(o); m, mp = water_mat(sea, .35, .7, .3, .08); bpy.ops.mesh.primitive_plane_add(size=1400); p = bpy.context.object; p.data.materials.append(m); p.location = (0, 0, SEA); W.add(p); R = random.Random(seed); sp = []
    for _ in range(trees): x, y = R.choice((1, -1)) * R.uniform(14, 90), R.uniform(-12, 110); sp.append((x, y, hgt(x, y) - .2))
    for i in range(7): a = R.uniform(0, 2 * pi); W.add(ball((R.uniform(30, 70), 16, R.uniform(4, 9)), (-260 + i * 90, -330 - 30 * (i % 3), SEA), mat('isle', '#6f9f6a', .95, vary=.3), seg=24))
    W.add(*forest(sp, 7, seed=seed)) if sp else None
    if grass:
        g = mat('tuft', '#7cc24a', .8); vs, fs = [], []
        for _ in range(5200):
            r, a = 3.4 * R.random() ** .6, R.uniform(0, 2 * pi); x, y = r * math.cos(a), r * math.sin(a); h, b, q = R.uniform(.03, .085), R.uniform(0, pi), R.uniform(-.03, .03); i = len(vs); dx, dy = .005 * math.cos(b), .005 * math.sin(b); vs += [(x - dx, y - dy, 0), (x + dx, y + dy, 0), (x + q, y + q * .6, h)]; fs.append((i, i + 1, i + 2))
        me = bpy.data.meshes.new('tufts'); me.from_pydata(vs, [], fs); me.materials.append(g); o = bpy.data.objects.new('tufts', me); bpy.context.collection.objects.link(o); W.add(o)
    return mp

def houses(W, n=14, style='old', seed=3):
    R = random.Random(seed); cols = {'old': (('#f0e2c0', '#8a5a34'), ('#e6d0a0', '#7a4a2c'), ('#d9c6a8', '#6b4a38')), 'brick': (('#c0603f', '#4a4f58'), ('#e0b080', '#5a3a34'), ('#a84a3a', '#3f5560')), 'mid': (('#f4d27a', '#a84a3a'), ('#8fc0c8', '#4a4f58'), ('#f0b0a0', '#6b4a38'))}[style]; out = []
    for i in range(n):
        s = 1 if i % 2 else -1; x, y = s * R.uniform(9, 15 + n), 11 + (i // 2) * 9.5 + R.uniform(-2, 2); g = empty((x, y, hgt(x, y) - .1), None, 'h'); W.add(g); c = cols[i % 3]; house((0, 0, 0), c[0], c[1], g, seed=i, rot=-s * .5 + R.uniform(-.2, .2), h=5.2 if style == 'old' else 7.5); g.scale = (.85,) * 3; out.append(g)
    return out
TW = [('#f0a04a', '#ffe0a0'), ('#5a86b0', '#cfe8ff'), ('#e8e2d4', '#ffdf9a'), ('#3f6f7f', '#bfefff'), ('#c8664a', '#ffd28a'), ('#8a93a6', '#fff0c8')]
def towers(W, seed=2, night=False):
    """Skyscrapers left, right and behind; returns [(object, height)]."""
    R = random.Random(seed); M = [windows_mat('tw%d' % i, a, b, (.35, .333), .35 if not night else .6, 1.0 if not night else 4) for i, (a, b) in enumerate(TW)]; out = []; i = 0
    for s in (1, -1):
        for j in range(7):
            for c in range(2): h = R.uniform(26, 62) + 18 * c + 2 * j; w = R.uniform(9, 12); x, y = s * (15.5 + c * 15 + R.uniform(-1, 1)), -14 + j * 14.5; o = W.add(box((w, w, h), (x, y, h / 2), M[i % 6])); t = box((w * .5, w * .5, 3), (0, 0, h / 2 + 1.5), mat('roofb', '#dfe3e6', .6)); t.parent = o; out.append((o, h)); i += 1
    for j in range(4): h = R.uniform(60, 95); x = -18 + j * 12.5; o = W.add(box((11, 11, h), (x, 92 + 6 * (j % 2), h / 2), M[(j + 2) % 6])); out.append((o, h))
    return out
def plaza(W, sea='#2b8c9c'):
    """Modern city floor: the dog still has his small round patch of grass."""
    m, mp = water_mat(sea, .35, .7, .3, .08); bpy.ops.mesh.primitive_plane_add(size=1400); p = bpy.context.object; p.data.materials.append(m); p.location = (0, -731, -1.6); W.add(p); W.add(box((500, 260, 2), (0, 99, -1.06), mat('asph', '#5a5f68', .9, bump=.4, bump_scale=8, vary=.12))); pv = mat('pave', '#cfc8ba', .85, bump=.3, bump_scale=6, vary=.12); [W.add(box((80, 260, .16), (s * 49, 99, 0), pv, bevel=.03)) for s in (1, -1)]; W.add(cyl(2.3, .2, (0, 0, -.03), mat('curb', '#e9e4d8', .7))); W.add(cyl(2.1, .24, (0, 0, -.03), mat('soil', '#5fa83a', .95, bump=.8, bump_scale=8, vary=.3)))
    wh = mat('line', '#f7f5ea', .7); [W.add(box((.22, 2.4, .02), (s * 4.6, -24 + i * 5.5, -.05), wh)) for s in (0,) for i in range(0)]; [W.add(box((.18, 2.2, .02), (0, 5.5 + i * 5, -.05), wh)) for i in range(16)]; R = random.Random(5); g = mat('tuft', '#7cc24a', .8); vs, fs = [], []
    for _ in range(3600):
        r, a = 2.05 * R.random() ** .5, R.uniform(0, 2 * pi); x, y = r * math.cos(a), r * math.sin(a); h, b, q = R.uniform(.03, .08), R.uniform(0, pi), R.uniform(-.03, .03); i = len(vs); dx, dy = .005 * math.cos(b), .005 * math.sin(b); vs += [(x - dx, y - dy, .09), (x + dx, y + dy, .09), (x + q, y + q * .6, .09 + h)]; fs.append((i, i + 1, i + 2))
    me = bpy.data.meshes.new('tufts'); me.from_pydata(vs, [], fs); me.materials.append(g); o = bpy.data.objects.new('tufts', me); bpy.context.collection.objects.link(o); W.add(o); W.add(box((60, .5, 1.0), (0, -30.6, .2), pv)); return mp
def kid(W, kind='boy', face='happy', scale=1.0):
    p = person('#e8b48c', '#4a2c18', '#e9dcc0', '#7a5a3a', face, scale=scale) if kind == 'boy' else person('#e8b48c', '#4a2c18', '#ffd24a', '#3f6fb0', face, long_hair=True, scale=scale)
    p['flap'] = scarf(p); W.add(p['root']); return p
def dogset(stand=False, k=1.0):
    W = World(H_); d = dog(stand, density=k); return W, d
def alive(d, t, look=0, tail=.25, times=(1.1, 2.9), amp=1):
    d['head'].rotation_euler = (.02 + .03 * amp * math.sin(t * 2.1), .07 * amp * math.sin(t * 1.3), look + .08 * amp * math.sin(t * .9)); d['tail'].rotation_euler.z = tail * math.sin(t * (4 if tail < .3 else 13)); blink(d, t, times); [setattr(e, 'rotation_euler', (0, s * -.07 * abs(math.sin(t * 2.3)), 0)) for e, s in zip(d['ears'], (1, -1))]; d['root'].scale.z = 1 + .007 * math.sin(t * 4)
def day(e=4.6): sun((.80, 0, .55), e, '#fff0d0', .012)

def moon(W, loc, r, e=.95, seed=3):
    g = W.add(empty(loc, None, 'moon')); ball(r, (0, 0, 0), mat('moon', '#f4e6bd', .95, emit=e), g); R = random.Random(seed); C = mat('crater', '#d3c295', .95, emit=e * .8); E = mat('crater2', '#e3d4a8', .95, emit=e * .9)
    for i in range(26):
        x, z = R.uniform(-.85, .85), R.uniform(-.85, .85); k = R.uniform(.05, .2)
        if x * x + z * z > .8: continue
        v = Vector((x, math.sqrt(1 - x * x - z * z), z)); o = ball((r * k, r * k, r * .012), v * r * 1.0, C if i % 3 else E, g, seg=20); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = v.to_track_quat('Z', 'Y')
    return g

# ---------- shots ----------
def s_city():
    sky(*DAY, .95); sun((.86, 0, .10), 5.0, '#fff0d0', .012); W, d = dogset(); d['root'].location.z = .09 * W.k; plaza(W); towers(W); C = [Copies(carm(c)) for c in ('#e0452e', '#f4c430', '#3f8fd0', '#f4f4f2', '#3fa86a')]; R = random.Random(4); I = []
    for i in range(26): s = 1 if i % 2 else -1; I.append((W.add(C[i % 5].add((0, 0, 0), pi if s > 0 else 0)), s, 4.3 + 0 * (i % 3), (i // 2) * 11 + R.uniform(-1.5, 1.5), 9))
    P = []
    for i in range(8): p = person(('#c98a62', '#7a4a2c', '#f0c9a4', '#e0a987')[i % 4], ('#2a1710', '#8a4a20', '#d9a640')[i % 3], ('#d8433b', '#3f7fd0', '#58a65c', '#f0a030')[i % 4], '#33405a', 'happy', long_hair=bool(i % 2), scale=1.32); W.add(p['root']); P.append((p, 1 if i % 2 else -1, R.uniform(0, 6)))
    cam = Cam(25)
    def f(t, D):
        alive(d, t, -.1 + .5 * (ease((t - 1.2) / .3) - ease((t - 2.1) / .3)), .2, (.9, 2.6, 4.4))
        for o, s, x, o0, v in I: y = ((o0 + s * v * t) % 143) - 26; o.location = (s * (x + 2.0 * math.exp(-(y / 5) ** 2) * 0), y, -.06)
        for p, s, o0 in P: z = run(p, t, 3.2, .5, o0); y = ((o0 * 3.2 + s * 1.5 * t) % 19) - 9; p['root'].location = (s * (10.6 + .3 * math.sin(o0)) * .95, y, .08 + z * .4); p['root'].rotation_euler.z = 0 if s > 0 else pi
        e = ease((t - .9) / (D - 1.1)); W.cam(cam, lerp((.35, -1.75, .42), (1.6, -14.5, 7.6), e ** 1.3), lerp((0, 0, .50), (0, 12, 10.5), e), None, .01 + .05 * e, t)
    return f

def s_word():
    sky(*GOLD, 1.0); sun((1.05, 0, -.75), 4.4, '#ffdca8', .02); W, d = dogset(); hill(W, '#6aa83c', 34); b = kid(W, scale=.92); b['root'].location = (-.12, -.68, -.04); b['root'].rotation_euler.z = -.1; [setattr(l, 'rotation_euler', (-1.5, 0, 0)) for l in b['legs']]; b['root'].location.z = -.30; cam = Cam(34, 7)
    def f(t, D):
        alive(d, t, .05, .5, (1.3,)); u = ease((t - .25) / .5); b['arms'][0].rotation_euler = (1.35 * u, 0, -.25); b['arms'][1].rotation_euler = (.3, 0, 0); b['flap'].rotation_euler.x = .3 * math.sin(t * 5); e = ease(t / D); W.cam(cam, lerp((1.55, -1.25, .62), (1.25, -1.15, .55), e), lerp((0, -.32, .42), (0, -.32, .42), e), (0, -.2, .5), .005, t)
    return f

def s_ship():
    sky(*GOLD, 1.0); sun((1.0, 0, 2.4), 3.6, '#ffdca8', .02); sun((.9, 0, .4), 1.6, '#cfe0ff', .05); W, d = dogset(); mp = hill(W, '#6aa83c', 24); s = sailship(); W.add(s); s.scale = (1.35,) * 3; b = kid(W, scale=1.0); b['root'].parent = s; b['root'].location = (.3, 6.6, 2.65); b['root'].scale = (1.55,) * 3; cam = Cam(36); box_ = mat('pier', '#8a5f38', .8, bump=.5, bump_scale=3); [W.add(box((3.4, .9, .2), (-5.2, -25 - i, SEA + 1.0), box_)) for i in range(12)]; [W.add(cyl(.16, 2.6, (-5.2 + q * 1.6, -26 - i * 3.6, SEA + .4), box_)) for i in range(4) for q in (1, -1)]
    def f(t, D):
        alive(d, t, .0, .12, (1.5,)); v = max(0, t - .3); s.location = (2.2 + .1 * v, -31 - 2.2 * v - .4 * v * v, SEA); s.rotation_euler = (.015 * math.sin(t * 2), .03 * math.sin(t * 1.6), .12); mp.inputs['Location'].default_value = (0, t * .3, t * .3); u = ease((t - 2.3) / .35); w = ease((t - .2) / .3) * (1 - u); b['arms'][0].rotation_euler = (1.75 * u, -2.4 * w - .4 * w * math.sin(t * 10), 0); b['arms'][1].rotation_euler = (0, .2, 0); b['flap'].rotation_euler.x = .6 + .3 * math.sin(t * 7); d['ears'][0].rotation_euler.y += .1; e = ease(t / D); W.cam(cam, lerp((.50, 2.7, 1.45), (.38, 2.2, 1.25), e), lerp((.9, -30, -3.2), (1.0, -30, -2.6), e), None, .01, t)
    return f

def s_years():
    """Seasons race past: the sun spins, snow falls, flowers open."""
    sky(*DAY, .9); S = sun((.8, 0, .5), 4.6, '#fff0d0', .012); W, d = dogset(); hill(W, trees=40); cam = Cam(38, 9); R = random.Random(3); sn = mat('snow', '#ffffff', .6); F = [(W.add(ball(R.uniform(.006, .013), (0, 0, 0), sn, seg=6)), R.uniform(-.8, .8), R.uniform(-.9, .9), R.uniform(0, 1.6)) for _ in range(120)]; fl = []; cap = blob([((0, -.02, .20), (.15, .14, .045)), ((.05, .02, .22), (.08, .08, .04))], .01, 4, 'cap'); cap.data.materials.append(sn); cap.parent = d['head']
    for i in range(46): a, r = R.uniform(0, 2 * pi), R.uniform(.28, 1.3); g = empty((r * math.cos(a), r * math.sin(a), 0)); W.add(g); c = mat('fl%d' % (i % 4), ('#ff5f7e', '#ffd23f', '#ffffff', '#a070ff')[i % 4], .6); cyl(.003, .10, (0, 0, .05), mat('stem', '#4a8a2c', .8), parent=g); [ball((.013, .009, .004), (.014 * math.cos(q), .014 * math.sin(q), .10), c, g, rot=(0, 0, q), seg=10) for q in [2 * pi * j / 5 for j in range(5)]]; ball(.007, (0, 0, .103), mat('fmid', '#ffb020', .6), g, seg=8); fl.append((g, R.uniform(0, .3)))
    wb = bpy.context.scene.world.node_tree.nodes; bg = [n for n in wb if n.type == 'BACKGROUND'][0]
    def f(t, D):
        alive(d, t, 0, .2, (.8, 2.2)); a = 2 * pi * t * 1.05; S.rotation_euler = (.9 * math.cos(a) * 1.0, .9 * math.sin(a), .5); q = .55 + .45 * math.cos(a); S.data.energy = .4 + 4.4 * q; bg.inputs[1].default_value = .22 + .72 * q; w = ease((t - .35) / .3) * (1 - ease((t - 1.5) / .25)); u = ease((t - 1.65) / .4)
        for o, x, y, z in F: o.location = (x + .05 * math.sin(t * 3 + z * 9), y, (z - t * .9) % 1.6) if w > .05 else (0, 0, -9)
        cap.scale = (max(.001, w),) * 3
        for g, o0 in fl: g.scale = (max(.001, 1.3 * ease((t - 1.6 - o0) / .3)),) * 3
        e = ease(t / D); W.cam(cam, lerp((.35, -2.1, .45), (.12, -1.75, .42), e), (0, 0, .42), (0, -.1, .5), .004, t)
    return f

def s_tele():
    sky(*NIGHT, 1.0, 1.0); sun((.75, 0, 2.5), 1.5, '#a8c4ff', .03); sun((.9, 0, .4), .7, '#8fb0ff', .06); W, d = dogset(); hill(W, '#4a8a4a', 20, sea='#143a5c'); moon(W, (-120, -520, 190), 34); p = person('#f0c9a4', '#6b4020', '#2f3f6f', '#3a2c20', 'wow', scale=1.32, beard='#6b4020'); W.add(p['root']); p['root'].location = (-.95, -.35, -.02); p['root'].rotation_euler.z = pi - .16; K = mat('hatb', '#1c1a1e', .8); lathe([(0, .52), (.10, .52), (.125, .33), (.13, .30), (.25, .285), (.25, .275), (.1, .28)], K, parent=p['head']); cyl(.138, .035, (0, 0, .335), mat('hband', '#c8a040', .4, .5), parent=p['head']); ball((.10, .05, .03), (0, .14, .87 - .9), mat('ruff', '#ffffff', .8), p['head'])
    T = W.add(empty((-.86, -1.02, 1.12), None, 'tel')); B = mat('brass', '#e0a83a', .25, .9); L = mat('leath', '#6b3a22', .6); cyl(.045, .5, (0, 0, .12), L, parent=T); cyl(.058, .34, (0, 0, .46), B, parent=T); cyl(.034, .22, (0, 0, -.2), B, parent=T); T.rotation_euler = (1.18, 0, .10); wd = mat('tri', '#8a5a30', .6); [W.add(tube([(-.86, -1.02, 1.08), (-.86 + .42 * math.cos(a), -1.02 + .42 * math.sin(a), -.05)], .022, wd)) for a in (.5, 2.6, 4.7)]; area((-.2 * W.k, .5 * W.k, 1.3 * W.k), (-.8 * W.k, -.6 * W.k, .8 * W.k), 1.2, 160, '#ffcf90'); s = sailship(); W.add(s); s.location = (16, -75, SEA); s.rotation_euler.z = 1.3; cam = Cam(27)
    def f(t, D):
        alive(d, t, .0, .15, (1.2,)); p['root'].rotation_euler.x = -.10; p['head'].rotation_euler = (.12 - .35 * ease((t - 1.9) / .3), 0, -.5 * ease((t - 1.9) / .3)); p['arms'][0].rotation_euler = (1.35, .1, 0); p['arms'][1].rotation_euler = (1.45 + 1.0 * ease((t - 1.8) / .3), 0, 0); e = ease(t / D); W.cam(cam, lerp((.9, 2.5, .75), (.55, 2.1, .7), e), lerp((-.95, -4, 1.0), (-.95, -4, 1.3), e), None, .008, t)
    return f

def front(W, cam, d, t, D, k=0):
    """The same close-up in every century."""
    e = ease(t / D); W.cam(cam, lerp((.0, -1.95, .36), (.0, -1.62, .40), e), (0, 0, .47), (0, -.12, .52), .003, t)
def s_dog1():
    sky('#4a7cc4', '#ffc69a', '#ffe0b4', 1.0); sun((1.1, 0, -.7), 4.2, '#ffc48a', .03); W, d = dogset(); hill(W, '#5a9a3c', 24, 2); houses(W, 12, 'old'); b = ball((.05, .07, .045), (0, 0, .28), mat('bird', '#4f8fe0', .7), d['head']); ball(.034, (0, -.05, .325), mat('bird', '#4f8fe0', .7), d['head']); cyl(.012, .035, (0, -.09, .322), mat('beak', '#ffb020', .5), .001, d['head'], rot=(pi / 2, 0, 0)); [ball(.007, (s * .022, -.076, .335), mat('beye', '#0a0a0a', .1), d['head']) for s in (1, -1)]; cam = Cam(38, 9)
    def f(t, D): alive(d, t, 0, .2, (.9,)); front(W, cam, d, t, D)
    return f
def s_fly():
    sky(*DAY, .95); sun((.75, 0, 2.3), 4.0, '#fff0d0', .012); sun((.9, 0, .3), 1.2, '#dce8ff', .05); W, d = dogset(); mp = hill(W, trees=18); g, q = biplane(); W.add(g); s = steamer(); W.add(s); s.location = (20, -95, SEA); s.rotation_euler.z = 1.25; s2 = sailship(); W.add(s2); s2.location = (-26, -60, SEA); s2.rotation_euler.z = -1.2; cam = Cam(25); pf = [W.add(ball(1, (0, 0, 0), mat('smk', '#f2efe8', .95), seg=14)) for _ in range(12)]
    def f(t, D):
        y = 9 - 15 * t; g.location = (-2.6 + .55 * t, y, 3.3 + .55 * t + .15 * math.sin(t * 4)); g.rotation_euler = (-.05 + .03 * math.sin(t * 5), .07 * math.sin(t * 3), .04); q.rotation_euler.y = t * 47; look = ease((t - .5) / .25); alive(d, t, .25 * look * (1 - ease((t - 1.3) / .8)), .5, (.4, 1.9)); d['head'].rotation_euler.x = -.45 * look * (1 - ease((t - 1.5) / .8)); s.location.x = 20 - 1.5 * t
        for i, o in enumerate(pf): u = (i / 12 + t * .22) % 1; o.location = (s.location.x + 2 + 20 * u, -95 + 2 * math.sin(i), SEA + 11 + 9 * u); o.scale = (.8 + 3.2 * u,) * 3
        e = ease(t / D); W.cam(cam, lerp((.75, 2.6, .55), (.6, 2.3, .6), e), lerp((-.4, -10, 3.2), (-.2, -14, 2.6), e), None, .03, t * 2)
    return f
def s_dog2():
    sky(*DAY, .95); day(); W, d = dogset(); hill(W, trees=20, seed=3); houses(W, 16, 'brick', 5); cam = Cam(38, 9); R = random.Random(2); tw = mat('twig', '#8a6236', .9); g = empty((0, .0, .235), d['head'], 'nest')
    for i in range(46): a = R.uniform(0, 2 * pi); r = R.uniform(.075, .10); z = R.uniform(0, .05); tube([(r * math.cos(a), r * math.sin(a), z), (r * math.cos(a + .6) * 1.06, r * math.sin(a + .6) * 1.06, z + R.uniform(-.01, .02)), (r * math.cos(a + 1.2), r * math.sin(a + 1.2), z + R.uniform(-.01, .02))], .006, tw, g)
    ch = []
    for i, x in enumerate((-.04, .04)): c = empty((x, -.01, .05), g, 'chick'); ball((.034, .034, .04), (0, 0, 0), mat('chick', '#ffd84a', .8), c); [ball(.006, (s * .014, -.031, .012), mat('beye', '#0a0a0a', .1), c) for s in (1, -1)]; cyl(.01, .03, (0, -.042, 0), mat('beak', '#ff8a20', .5), .001, c, rot=(pi / 2, 0, 0)); ch.append(c)
    def f(t, D): alive(d, t, 0, .2, (1.0,)); [setattr(c.location, 'z', .05 + .025 * abs(math.sin(t * 9 + i * 1.4))) for i, c in enumerate(ch)]; front(W, cam, d, t, D)
    return f
def s_moon():
    sky(*NIGHT, 1.0, 1.0); sun((.75, 0, 2.7), 1.6, '#b4ccff', .03); sun((.9, 0, .4), .6, '#8fb0ff', .06); W, d = dogset(); hill(W, '#4a8a4a', 16, sea='#163f63'); moon(W, (-20, -560, 190), 66); A = person('#f0c9a4', '#2a1710', '#ffffff', '#ffffff', 'happy', scale=27); W.add(A['root']); A['root'].location = (-28, -560, 252); A['root'].rotation_euler.y = -.12; gm = mat('suit', '#ffffff', .6, emit=.55); ball((.215, .215, .215), (0, .01, .16), gm, A['head']); ball((.17, .08, .13), (0, .15, .16), mat('visor', '#ffb52e', .1, .6, emit=.35), A['head']); box((.26, .14, .34), (0, -.17, .66), gm, parent=A['root'], bevel=.04); fp = W.add(empty((12, -560, 250), None, 'flag')); cyl(.7, 34, (0, 0, 17), mat('pole', '#ffffff', .5, emit=.8), parent=fp); box((18, .6, 11), (-9.5, 0, 28), mat('flagc', '#ff5a4a', .8, emit=.8), parent=fp); P = []
    for i, (x, y, c, h, lh, s) in enumerate(((-.85, -.55, '#e0662e', '#3a2416', True, 1.3), (-1.5, -.2, '#3f8f8a', '#8a5a2a', False, 1.36), (-.35, -1.15, '#f0c040', '#2a1710', False, .85), (1.15, -.9, '#b0507a', '#6b4020', True, 1.28))): p = person('#e8b48c' if i != 1 else '#8a5636', h, c, '#4a5a8a', 'wow', long_hair=lh, scale=s); W.add(p['root']); p['root'].location = (x, y, -.03); p['root'].rotation_euler.z = pi + .05 * (i - 1); P.append(p)
    area((.5 * W.k, 1.6 * W.k, 1.9 * W.k), (-.5 * W.k, -.6 * W.k, .7 * W.k), 1.6, 330, '#ffd9a0'); s = steamer(); W.add(s); s.location = (34, -120, SEA); s.rotation_euler.z = 1.4; cam = Cam(25)
    def f(t, D):
        alive(d, t, 0, .15, (1.5,)); d['head'].rotation_euler.x = -.22
        for i, p in enumerate(P): p['head'].rotation_euler = (-.42, .05 * math.sin(t * 2 + i), 0); u = ease((t - .5 - .3 * i) / .3); p['arms'][i % 2].rotation_euler = (2.25 * u, 0, 0)
        A['arms'][0].rotation_euler = (0, -2.4 - .35 * math.sin(t * 8), 0); A['root'].location.z = 250 + 9 * abs(math.sin(t * 2.6)); e = ease(t / D); W.cam(cam, lerp((.35, 2.7, .55), (.2, 2.35, .6), e), lerp((-.3, -5, 1.55), (-.3, -5, 1.9), e), None, .008, t)
    return f
def s_dog3():
    sky(*NIGHT, 1.3, 1.0); sun((.75, 0, .7), 1.5, '#b4ccff', .03); W, d = dogset(); plaza(W); st = houses(W, 14, 'mid', 8); [setattr(g.location, 'z', 0) for g in st]; c = carm('#58b0a8'); W.add(c); ps = mat('post', '#2c3036', .5); [(W.add(cyl(.05, 3.6, (x, y, 1.8), ps)), W.add(ball(.16, (x, y, 3.7), mat('bulb', '#ffd890', .3, emit=14)))) for x, y in ((-3.2, 5), (3.2, 8), (-3.6, 14))]; area((-.9 * W.k, -1.4 * W.k, 1.5 * W.k), (0, 0, .45 * W.k), 1.0, 130, '#ffdca8'); d['root'].location.z = .09 * W.k; cam = Cam(38, 9); hp = empty((0, 0, .2), d['head']); [ball((.055, .03, .055), (s * .245, .02, -.14), mat('phone', '#e0452e', .4), hp) for s in ()]; pz = None; W.add(cyl(.05, .03, (.28, -.25, .11), mat('bowlm', '#c8ccd0', .3, .8)))
    def f(t, D): alive(d, t, 0, .2, (1.1,)); c.location = (-9 + 8.5 * t, 4.4, -.05); c.rotation_euler.z = pi / 2; front(W, cam, d, t, D)
    return f
def s_grow():
    sky(*DAY, .95); day(4.8); W, d = dogset(); d['root'].location.z = .09 * W.k; plaza(W); T = towers(W); H = houses(W, 12, 'brick', 5); [setattr(g, 'location', (g.location.x * .8, g.location.y * .75, 0)) for g in H]; C = [Copies(carm(c)) for c in ('#e0452e', '#f4c430', '#3f8fd0')]; I = [(W.add(C[i % 3].add((0, 0, 0), pi if i % 2 else 0)), 1 if i % 2 else -1, i * 9.0) for i in range(14)]; cam = Cam(25)
    def f(t, D):
        alive(d, t, 0, .2, (.9, 2.4))
        for i, g in enumerate(H): a = ease((t - .05 - .05 * i) / .25); b = ease((t - 1.5 - .05 * i) / .3); g.scale = (.85, .85, max(.001, .85 * a * (1 - b) * (1 + .25 * math.sin(min(1, a) * pi)))); g.location.z = 0 if b < 1 else -30
        for i, (o, h) in enumerate(T): j = (i % 14) * 2 + i // 14 if i < 28 else i; a = (t - 1.5 - .042 * j) / .55; u = ease(a) + (.06 * math.exp(-(a - 1) * 4) * math.sin((a - 1) * 12) if a > 1 else 0); o.scale.z = max(.001, u) ; o.location.z = h / 2 * u - (3 if u < .01 else 0)
        for o, s, y0 in I: o.location = (s * 4.3, ((y0 + s * 16 * t) % 126) - 22, -.06 if t > 1.4 else -20)
        e = ease(t / D); W.cam(cam, lerp((.3, -3.4, .75), (1.2, -9.5, 3.6), e), lerp((0, 4, 1.3), (0, 12, 9.0), e), None, .04, t * 2)
    return f

def harbour_now(W, gold=True):
    mp = plaza(W); towers(W); wd = mat('pier', '#a87848', .75, bump=.5, bump_scale=3, vary=.2); [W.add(box((3.6, .42, .14), (0, -31 - i * .46, -.1), wd, bevel=.02)) for i in range(44)]; [W.add(cyl(.17, 2.4, (s * 1.7, -33 - i * 4, -.2), wd)) for i in range(5) for s in (1, -1)]; return mp
def s_girl():
    sky(*GOLD, 1.3); sun((.72, 0, pi - .12), 4.4, '#ffe2b4', .02); W, d = dogset(); d['root'].location.z = .09 * W.k; harbour_now(W); s = steamer(L=30, col='#ffffff', fun=('#2f7fc0', 1)); W.add(s); s.location = (-7.5, -46, -1.2); g = kid(W, 'girl', 'happy', 1.05); cam = Cam(30, 12)
    def f(t, D):
        alive(d, t, 0, .12 + .5 * ease((t - 2.8) / .3), (1.0, 2.5, 4.0)); y = lerp(-10.5, -2.0, min(1, t / 4.4)); z = run(g, t, 3.4, .55); g['root'].location = (-1.0 + 1.38 * ease(t / 4.4), y, -.05 + z * .5); g['flap'].rotation_euler = (.5 + .35 * math.sin(t * 7), 0, .2 * math.sin(t * 5)); g['head'].rotation_euler = (.05, 0, 0); u = ease((t - 3.0) / .3); [setattr(e, 'rotation_euler', (0, s_ * -.35 * u, 0)) for e, s_ in zip(d['ears'], (1, -1))]; d['head'].rotation_euler.y = .22 * ease((t - 3.3) / .3)
        e = ease(t / D); W.cam(cam, lerp((.48, 2.5, 1.1), (.36, 1.9, .95), e), lerp((.2, -8, .35), (.55, -8, .25), e), (0, min(-2.6, y), .8), .008, t)
    return f

def s_kind():
    sky(*GOLD, 1.35); sun((.85, 0, .16), 4.8, '#ffe2b4', .02); sun((.6, 0, 1.9), 1.2, '#fff0dc', .2); W, d = dogset(); d['root'].location.z = .09 * W.k; harbour_now(W); g = kid(W, 'girl', 'happy', .95); area((2.3 * W.k, -1.3 * W.k, 1.5 * W.k), (0, -.2 * W.k, .5 * W.k), 2.2, 800, '#ffe8c8'); g['root'].location = (-.02, -.60, -.22); [setattr(l, 'rotation_euler', (-1.5, 0, 0)) for l in g['legs']]; cam = Cam(36, 7)
    def f(t, D):
        u = ease((t - .2) / .5); alive(d, t, .0, .15 + .5 * ease((t - 1.5) / .3), (.9, 1.5)); d['head'].rotation_euler.x = .10 * u + .04 * math.sin(t * 5) * u; [setattr(e, 'rotation_euler', (0, s * .12 * u, 0)) for e, s in zip(d['ears'], (1, -1))]; g['arms'][0].rotation_euler = (1.98 * u + .07 * math.sin(t * 5), 0, .15); g['arms'][1].rotation_euler = (1.45 * u, 0, -.2); g['head'].rotation_euler = (.04, .10 * math.sin(t * 1.5), 0); g['root'].rotation_euler.x = -.12 * ease((t - .1) / .4); g['flap'].rotation_euler.x = .2 * math.sin(t * 4); e = ease(t / D); W.cam(cam, lerp((1.75, -.75, .62), (1.35, -.85, .58), e), (0, -.33, .50), (0, -.3, .5), .005, t)
    return f

def s_up():
    """He stands for the first time in a thousand years."""
    sky(*GOLD, 1.35); sun((.85, 0, .16), 4.8, '#ffe2b4', .02); W = World(H_); a_, b_ = dog(False), dog(True); harbour_now(W); cam = Cam(30, 9); R = random.Random(1); du = [(W.add(ball(R.uniform(.006, .018), (0, 0, 0), mat('dust', '#e8dcc0', .9), seg=6)), R.uniform(0, 2 * pi), R.uniform(.5, 1.7), R.uniform(.5, 1.9)) for _ in range(60)]; z0 = .09 * W.k
    def f(t, D):
        s = ease((t - .30) / .16); q = t - .42; a_['root'].location = (0, 0, z0 if q < 0 else -60); b_['root'].location = (0, .1, z0 if q >= 0 else -60); a_['root'].scale = (1 + .05 * ease(t / .3), 1 + .05 * ease(t / .3), 1 - .10 * ease(t / .28) + .16 * s); alive(b_, t, 0, .75, (1.3,)); a_['tail'].rotation_euler.z = .6 * math.sin(t * 14)
        if q >= 0: v = .12 * math.exp(-q * 7) * math.cos(q * 20); b_['root'].scale = (1 - v, 1 - v, 1 + v); k = math.exp(-((q - .62) / .24) ** 2); b_['root'].rotation_euler.y = .20 * k * math.sin(t * 42); b_['head'].rotation_euler.y = .5 * k * math.sin(t * 42 + .8); [setattr(e, 'rotation_euler', (0, -.9 * k * math.sin(t * 42 + 1), 0)) for e in b_['ears']]
        for o, a, v, w in du: u = t - .8; o.location = (.1 * math.cos(a) + v * u * math.cos(a) * .5, .1 * math.sin(a) + v * u * math.sin(a) * .5, .35 + w * u * .6 - 1.6 * u * u) if 0 < u < .9 else (0, 0, -40)
        e = ease(t / D); W.cam(cam, lerp((.6, -1.4, .42), (.7, -1.72, .5), e), (0, -.02, .48), (0, -.15, .5), .01, t * 2)
    return f

def s_walk():
    sky('#3a66b8', '#ffb070', '#ffe0a8', 1.05); sun((1.25, 0, -2.75), 3.6, '#ffc888', .02); sun((.8, 0, pi), 3.0, '#ffe9d0', .06); W, d = dogset(True); mp = harbour_now(W); g = kid(W, 'girl', 'happy', 1.05); W.add(ball(24, (30, -620, 42), mat('sunb', '#ffe09a', .9, emit=7))); s = steamer(L=30, col='#ffffff', fun=('#2f7fc0', 1)); W.add(s); s.location = (-10.5, -50, -1.2); f_ = scarf(d); cam = Cam(32)
    def f(t, D):
        y = -33.9 - 1.7 * t; z = run(g, t, 3.6, .5); g['root'].location = (-.42, y, -.04 + z * .5); g['root'].rotation_euler.z = pi; g['flap'].scale = (.01,) * 3; g['arms'][1].rotation_euler = (.2, .75, 0); d['root'].location = Vector((.45, y + .1, -.02 + .02 * abs(math.sin(t * 11)))) * W.k; alive(d, t, .5 * ease((t - .6) / .3) * (1 - ease((t - 1.6) / .3)), .8, ()); w = math.sin(t * 11); [setattr(l, 'rotation_euler', (x * .5 * w, 0, 0)) for l, x in zip(d['legs'], (1, -1, -1, 1))]; g['head'].rotation_euler.z = -.5 * ease((t - .5) / .3); e = ease(t / D); W.cam(cam, lerp((.1, -31.3, .75), (.1, -32.7, .95), e), (0, -40, .62), None, .01, t)
    return f

def s_outro():
    sky(*DAY, .95); day(); W, d = dogset(); hill(W, trees=40, seed=6); houses(W, 8, 'mid', 4); g = kid(W, 'girl', 'happy', .95); g['root'].location = (-.36, .03, -.24); g['root'].rotation_euler.z = pi - .30; [setattr(l, 'rotation_euler', (1.5, 0, s * .2)) for l, s in zip(g['legs'], (1, -1))]; g['root'].location.z = -.36; fl = scarf(d); g['flap'].parent.scale = (.001,) * 3; cam = Cam(36, 9); ht = mat('heart', '#ff4f6d', .35, coat=.6, emit=.5); H = []
    for i in range(6):
        h = blob([((s * .05, 0, .04), (.065, .04, .065)) for s in (1, -1)] + [((0, 0, -.01), (.07, .04, .06)), ((0, 0, -.06), (.035, .03, .05))], .008, 4, 'heart'); h.data.materials.append(ht); H.append(h)
    def f(t, D):
        u = ease((t - 1.6) / .4); alive(d, t, .12 * u, .6, (1.2, 2.7, 4.0)); d['head'].rotation_euler.y = .16 * math.sin(t * 1.7); g['arms'][1].rotation_euler = (-.25 * u, 1.25 * u + .2, 0); w = ease((t - 2.6) / .3); g['arms'][0].rotation_euler = (.2, -2.5 * w - .35 * w * math.sin(t * 10), 0); g['root'].rotation_euler.y = -.10 * u; g['head'].rotation_euler = (.03, .12 * math.sin(t * 2) - .15 * u, 0); fl.rotation_euler.x = .12 * math.sin(t * 4)
        for i, h in enumerate(H): q = (t - 1.9 - i * .4) / 1.5; h.location = (.45 * math.sin(i * 2.4 + 1) - .2, .25, 1.35 + .6 * q); h.scale = (max(.001, .75 * ease(q * 4) * (1 - ease((q - .7) / .3))),) * 3 if 0 < q < 1 else (.001,) * 3
        e = ease(t / D); W.cam(cam, lerp((.2, -1.75, .5), (.05, -2.1, .55), e), lerp((-.10, 0, .46), (-.14, 0, .47), e), (0, -.15, .5), .004, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
