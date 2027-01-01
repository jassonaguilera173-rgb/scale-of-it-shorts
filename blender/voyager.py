"""Episode: There's a Heartbeat Leaving the Solar System (Ann Druyan's recording on the Voyager record, true story).  Usage: python voyager.py SHOT OUT_DIR [first] [last] [step] [--draft]
Real people are shown only from behind or in silhouette. People face +Y at yaw 0, so yaw 0 shows their back."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
FPS = 24
SHOTS = {'ship': 2.55, 'woman': 2.75, 'back': 1.5, 'year': 1.6, 'team': 2.9, 'record': 2.9, 'two': 1.55, 'anyone': 2.1, 'search': 2.85, 'china': 1.4, 'age': 2.3, 'hotel': 2.3, 'callback': 1.2, 'engaged': 2.05, 'hospital': 2.55, 'waves': 3.7, 'thinking': 2.25, 'gone': 1.2, 'billion': 3.3, 'call': 1.55, 'cta': 4.0}
FAST = {'two', 'cta', 'callback', 'back'}
PINK = '#ff5a8a'
def put(p, x, y, yaw=0, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw; return p
def gold(): return mat('goldr', '#ffb52e', .30, .35, coat=.5, emit=.20)
def ecg(x):
    """One heartbeat, x from 0 to 1."""
    x = x % 1; return .10 * math.exp(-((x - .22) / .035) ** 2) - .14 * math.exp(-((x - .33) / .012) ** 2) + 1.0 * math.exp(-((x - .37) / .016) ** 2) - .30 * math.exp(-((x - .41) / .014) ** 2) + .18 * math.exp(-((x - .58) / .05) ** 2)
def beatk(u): u = u % 1; return math.exp(-((u - .12) / .06) ** 2) + .6 * math.exp(-((u - .32) / .07) ** 2)
def heart(s=1.0, parent=None, col=PINK, e=1.2):
    """A puffy heart facing -Y."""
    g = empty(parent=parent); P = []
    for a in np.linspace(0, 2 * pi, 40, endpoint=False): P.append((16 * math.sin(a) ** 3 / 17, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 17 + .12))
    V, F = [], []; prof = ((0.02, .34), (.35, .30), (.65, .22), (.88, .10), (1, 0), (.88, -.10), (.65, -.22), (.35, -.30), (.02, -.34)); n = len(P)
    for r, y in prof: V += [(x * r, y, z * r) for x, z in P]
    for j in range(len(prof) - 1): F += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    me = bpy.data.meshes.new('heart'); me.from_pydata(V, [], F); m = mat('hrt' + col, col, .25, coat=.6, emit=e); me.materials.append(m); [setattr(q, 'use_smooth', True) for q in me.polygons]; o = bpy.data.objects.new('heart', me); bpy.context.collection.objects.link(o); o.parent = g; o.scale = (s * .5,) * 3; return g, m

# ---------- the spacecraft and its record ----------
def disc_(parent=None, r=1.0):
    """The golden record: grooves, label and a few engraved marks, facing -Y."""
    g = empty(parent=parent, name='disc'); pr = [(0, .02), (.05, .02), (.05, .035), (.30, .035), (.31, .02)] + [(.32 + .009 * i, .028 if i % 2 else .014) for i in range(68)] + [(.94, .03), (1.0, .03), (1.0, -.02), (0, -.02)]; o = lathe([(a * r, b * r) for a, b in pr], gold(), parent=g, seg=128); o.rotation_euler.x = pi / 2; d = mat('engr', '#8a5410', .4, .8); text('THE SOUNDS', .060 * r, (0, -.040 * r, .15 * r), d, parent=g, depth=.002 * r); text('OF EARTH', .060 * r, (0, -.040 * r, -.20 * r), d, parent=g, depth=.002 * r); cyl(.05 * r, .03 * r, (0, -.028 * r, 0), mat('hole', '#1a1206', .6), parent=g, rot=(pi / 2, 0, 0)); return g
def voyager(parent=None):
    """Spacecraft, dish about 2 across, dish axis +Z, record on the side that faces -Y."""
    g = empty(parent=parent, name='voy'); wh = mat('vwh', '#f4f4f0', .5, coat=.2); bk = mat('vbk', '#23262e', .5, .2); gd = mat('foil2', '#d89a34', .3, .9, bump=.9, bump_scale=14); al = mat('valu', '#b8bec8', .3, .9)
    lathe([(0, .10), (.3, .125), (.65, .21), (1.0, .36), (1.02, .35), (.66, .185), (.3, .09), (0, .06)], wh, parent=g, seg=72); [tube([(.55 * math.cos(a), .55 * math.sin(a), .18), (0, 0, .72)], .012, al, g) for a in (0.3, 2.4, 4.5)]; lathe([(0, .70), (.10, .72), (.13, .76), (0, .78)], wh, parent=g, seg=32); cyl(.07, .12, (0, 0, .14), al, parent=g)
    lathe([(0, .06), (.42, .06), (.46, .02), (.46, -.26), (.42, -.30), (0, -.30)], bk, parent=g, seg=10); lathe([(.462, -.01), (.47, -.02), (.47, -.23), (.462, -.24)], gd, parent=g, seg=10); ball(.15, (0, 0, -.34), gd, g, seg=24)
    def truss(a, b, n, w=.045): a, b = Vector(a), Vector(b); d = (b - a).normalized(); u = d.orthogonal().normalized() * w; v = d.cross(u).normalized() * w; C = [u + v, u - v, -u - v, -u + v]; [tube([tuple(a + c), tuple(b + c)], .008, al, g) for c in C]; [tube([tuple(a + (b - a) * (i / n) + C[i % 4]), tuple(a + (b - a) * ((i + 1) / n) + C[(i + 1) % 4])], .006, al, g) for i in range(n)]
    truss((.45, 0, -.12), (1.55, .1, -.2), 9); box((.26, .22, .26), (1.55, .1, -.26), bk, parent=g, bevel=.02); cyl(.07, .2, (1.62, -.10, -.30), wh, parent=g, rot=(pi / 2, 0, 0)); cyl(.055, .02, (1.62, -.205, -.30), mat('lens', '#3050a0', .05, coat=1), parent=g, rot=(pi / 2, 0, 0)); truss((-.45, 0, -.15), (-1.0, .1, -.4), 5); [cyl(.10, .30, (-1.15 - .30 * i, .12, -.46 - .12 * i), bk, parent=g, rot=(0, pi / 2 - .38, 0)) for i in range(3)]; [tube([(q * .2, .2, -.3), (q * 1.5, 1.8, -1.0)], .010, al, g) for q in (1, -1)]; truss((0, .45, -.1), (.3, 3.2, .5), 20, .03); r = disc_(g, .25); r.location = (0, -.50, -.15); return g, r
def space(k=1.0, glow='#1a1040'): stars(k=k, glow=glow, base='#04050f')
def wave3(n=260, r=.020, col=PINK, e=5):
    """A heartbeat line in space; go(f) places it from f(s) -> point, s in 0..1."""
    cu = bpy.data.curves.new('wave', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 2; sp = cu.splines.new('POLY'); sp.points.add(n - 1); cu.materials.append(mat('wavm', col, .4, emit=e)); o = bpy.data.objects.new('wave', cu); bpy.context.collection.objects.link(o); nosh(o)
    def go(f, taper=True):
        for i, p in enumerate(sp.points): s = i / (n - 1); q = f(s); p.co = (*q, 1); p.radius = (min(1, 6 * s) * min(1, 6 * (1 - s))) if taper else 1
    return go
def s_ship():
    """A heartbeat leaving the solar system."""
    space(1.1); g, rec = voyager(); w = wave3(300, .016); gl = ball(.34, (0, 0, 0), soft(PINK, .42, 1.1), rec, seg=24); nosh(gl); s = sun((math.radians(60), 0, math.radians(-35)), 3.6, '#fff0d8', .01); area((1, -5, -1.5), (0, 0, 0), 3, 170, '#ffe8d8'); sn = ball(.10, (-5.0, 26, 9.3), mat('sunb', '#fff4d0', .5, emit=40), seg=20); nosh(sn); nosh(ball(1.0, (-5.0, 26, 9.3), soft('#ffdf90', .6, 2), seg=24)); pl = ball(.9, (3.6, 20, 5.9), mat('nep', '#3f6fe0', .6, vary=.1, bump_scale=2), seg=48); cam = Cam(36)
    def f(t, D):
        g.rotation_euler = (-.16, .16 + .05 * math.sin(t), .22 + .08 * t); g.location = (0, .2 * t, 0); bpy.context.view_layer.update(); o = rec.matrix_world.translation.copy(); b = beatk(t / .8 + .2); gl.scale = (.5 + .9 * b,) * 3; w(lambda s: (o.x - .02 - 2.9 * s, o.y - .12 - .7 * s, o.z - .05 - .25 * s + .62 * ecg(s * 3 - t / .8 - .15) * min(1, 5 * s) * (1 - .5 * s))); w2(lambda s: (o.x + 2.9 * s, o.y - .12 - .7 * s, o.z - .05 + .15 * s + .62 * ecg(s * 3 - t / .8 - .15) * min(1, 5 * s) * (1 - .5 * s)))
        cam.put(lerp((.3, -3.4, -.45), (-.2, -5.0, -.5), ease(t / D)), (0, 0, lerp(.1, .28, ease(t / D))), None, .01, t)
    w2 = wave3(300, .016); return f

# ---------- 1977 ----------
def ann(face='happy'): p = person(face=face, skin='#f0c4a0', hair='#3a2216', shirt='#c8503a', pants='#3f5f8a', shoes='#6a3a20', style='long'); stand(p); return p
def carl(): p = person(face='happy', skin='#eebd94', hair='#241712', shirt='#8a6a44', pants='#4a4038', shoes='#2a1c12', style='short'); stand(p); m = mat('turtle', '#8a2e2a', .8); cyl(.072, .06, (0, 0, .535), m, parent=p['body']); return p
def silh(g, col='#0a0a14'):
    m = mat('sil', col, 1.0)
    for o in [g] + list(g.children_recursive):
        if o.type in ('MESH', 'CURVE', 'FONT'): o.data.materials.clear(); o.data.materials.append(m)
def s_woman():
    """A woman who had just fallen in love: her outline at the window, a light in her chest."""
    space(1.5, '#5a2a6a'); wl = mat('nwal', '#3a2a4a', .9); w = mat('wfr2', '#e8dcc8', .6); [box(s, l, wl) for s, l in (((3, .12, 1.0), (0, 1.0, .35)), ((3, .12, 1.4), (0, 1.0, 3.3)), ((1.0, .12, 4), (-1.28, 1.0, 2)), ((1.0, .12, 4), (1.28, 1.0, 2)))]; [box(s, l, w, bevel=.01) for s, l in (((1.7, .2, .07), (0, .98, .86)), ((1.66, .14, .06), (0, .98, 2.62)), ((.06, .14, 1.8), (-.78, .98, 1.75)), ((.06, .14, 1.8), (.78, .98, 1.75)), ((.04, .10, 1.8), (0, .98, 1.75)))]; cu = mat('curt', '#b8405a', .9, sheen=.4); [[cyl(.055, 2.1, (q * (.86 + .09 * i), .84, 1.72), cu) for i in range(4)] for q in (1, -1)]; box((6, 4, .05), (0, 0, -.02), mat('wdf', '#6a4028', .5, coat=.3)); p = ann(); put(p, 0, .35, 0); h, hm = heart(.20, p['body']); h.location = (-.02, -.21, .27); gl = ball(.24, (0, -.17, .27), soft(PINK, .55, 1.6), p['body'], seg=24); nosh(gl); hs = [heart(.07, None, PINK, 2)[0] for _ in range(7)]; area((0, -2.6, 2.4), (0, .4, 1.0), 2, 95, '#ffc89a'); l = pt((0, .0, 1.1), 3, PINK, .1); cam = Cam(36)
    def f(t, D): b = beatk(t / .8 + .1); h.scale = (1 + .25 * b,) * 3; gl.scale = (.7 + .5 * b,) * 3; l.data.energy = 2 + 5 * b; em(hm, 1.2 + 1.5 * b); p['head'].rotation_euler = (-.10, .13 * math.sin(t * 1.5), .08 * math.sin(t)); [arm(p, j, .35, -.1, 1.5, .5) for j in (0, 1)]; p['body'].rotation_euler.y = .03 * math.sin(t * 1.5); [(setattr(o, 'location', (.18 * math.sin(i * 2.2 + t * 2), .2, 1.15 + 1.2 * ((t * .45 + i / 7) % 1))), setattr(o, 'scale', (.2 + math.sin(pi * ((t * .45 + i / 7) % 1)),) * 3)) for i, o in enumerate(hs)]; cam.put(lerp((.35, -2.9, 1.5), (0, -2.35, 1.42), ease(t / D)), (0, .5, 1.42), None, .004, t)
    return f
def deck(parent=None):
    """A record player with the golden record on it. Returns root, platter, arm."""
    g = empty(parent=parent); wd = mat('wal', '#8a4f28', .4, coat=.4, bump=.2, bump_scale=6, vary=.15); box((1.5, 1.2, .18), (0, 0, .09), wd, parent=g, bevel=.03); box((1.42, 1.12, .02), (0, 0, .185), mat('dktop', '#2a2c32', .4), parent=g); pl = empty((-.15, 0, .21), g); cyl(.52, .03, (0, 0, 0), mat('tin', '#d8dde4', .2, .95), parent=pl); d = disc_(pl, .50); d.rotation_euler.x = -pi / 2; d.location.z = .03; a = empty((.56, .38, .26), g); cyl(.05, .09, (0, 0, -.02), mat('tin', '#d8dde4', .2, .95), parent=a); tube([(0, 0, .04), (-.02, -.35, .05), (-.10, -.62, .04)], .016, mat('tin', '#d8dde4', .2, .95), a); box((.05, .09, .03), (-.11, -.65, .03), mat('hdsh', '#d0382e', .4), parent=a, bevel=.006); [cyl(.03, .03, (.35 + .13 * i, -.48, .205), mat('tin', '#d8dde4', .2, .95), parent=g) for i in range(3)]; return g, pl, a
def warm(col='#8a5a3a', lo='#5a3a28'):
    sky('#e0c8a8', '#f0e0c8', '#fff0dc', .32); box((9, .1, 4.4), (0, 2.2, 2.2), mat('w70', '#d89a4a', .9)); [box((.16, .02, 4.4), (x, 2.14, 2.2), mat('w70s', '#e8b86a', .9)) for x in np.arange(-3.6, 3.7, .45)]; box((9, 7, .1), (0, -1, -.05), mat('fl70', '#7a4a2a', .6, bump=.3, bump_scale=30)); area((-2.0, -2.2, 3.0), (0, .4, .8), 1.8, 130, '#ffe4bc'); area((2.2, -1.4, 2.0), (0, 0, 1), 1.0, 34, '#ffc890')
def s_back():
    """Spinning back in time on the record itself."""
    sky('#2a1408', '#5a3010', '#8a5018', .7); g, pl, a = deck(); area((-2, -2, 3), (0, 0, 0), 1.5, 150, '#fff0d8'); area((2.5, 1, 1.5), (0, 0, 0), 1, 60, '#ff9a5a'); cam = Cam(40)
    def f(t, D): pl.rotation_euler.z = -(-t * 3 if t < .2 else -.6 + 26 * (t - .2)); a.rotation_euler.z = -.42; cam.put(lerp((.5, -1.9, 1.7), (.1, -1.2, 1.5), ease(t / D)), (-.10, 0, .2), None, .004, t, lerp(.25, -.15, ease(t / D)))
    return f
def s_year():
    """1977."""
    warm(); b = empty((0, 1.9, 1.75)); box((1.15, .05, 1.25), (0, 0, 0), mat('calp', '#fffaf0', .8), parent=b, bevel=.01); box((1.15, .06, .34), (0, -.005, .46), mat('calr', '#d0402e', .6), parent=b, bevel=.01); text('SUMMER', .17, (0, -.04, .40), mat('calw', '#ffffff', .6), parent=b, depth=.004); text('1977', .44, (0, -.03, -.16), mat('calk', '#2a2420', .6), parent=b, depth=.01); [_torus(.05, .010, (x, -.02, .62), mat('tin', '#d8dde4', .2, .95), b, (0, pi / 2, 0)) for x in np.linspace(-.45, .45, 6)]; wd = mat('wal', '#8a4f28', .4, coat=.4, bump=.2, bump_scale=6, vary=.15); box((2.6, .7, .7), (0, 1.5, .35), wd, bevel=.03); g, pl, a = deck(); g.scale = (.42,) * 3; g.location = (-.42, 1.4, .70); lg = lathe([(0, 0), (.10, 0), (.11, .02), (.05, .10), (.09, .22), (.07, .42), (.03, .50), (0, .50)], glass('lvg', '#ffb060', 1.2), (.55, 1.4, .70), seg=40); lv = [ball((.03, .03, .04), (.55, 1.4, .8), mat('lavb', '#ff5a2a', .3, emit=3), seg=16) for _ in range(5)]; pt((.55, 1.3, .85), 3, '#ff7a3a', .08); pg = [box((1.1, .012, .9), (0, -.04, -.14), mat('calp2', '#fff4e4', .8), parent=b) for _ in range(0)]; cam = Cam(36)
    def f(t, D): pl.rotation_euler.z = -t * 3.5; [setattr(o, 'location', (.55 + .02 * math.sin(i * 2), 1.4, .80 + .30 * (.5 + .5 * math.sin(t * 1.2 + i * 1.5)))) for i, o in enumerate(lv)]; k = ease(t / .25); b.scale = (.9 + .1 * k + .08 * math.sin(pi * k),) * 3; cam.put(lerp((.15, -1.1, 1.6), (0, -.6, 1.52), ease(t / D)), (0, 1.8, 1.46), None, .003, t)
    return f
def tapes(loc): g = empty(loc); box((.30, .05, .40), (0, 0, .2), mat('tpb', '#c8ccd4', .4, .5), parent=g, bevel=.015); R = [empty((x, -.04, .28), g) for x in (-.075, .075)]; [(cyl(.065, .012, (0, 0, 0), mat('tpr', '#e8e4dc', .4), parent=r, rot=(pi / 2, 0, 0)), cyl(.045, .014, (0, 0, 0), mat('tpt', '#4a2a1a', .5), parent=r, rot=(pi / 2, 0, 0)), [cyl(.012, .018, (.032 * math.cos(a), 0, .032 * math.sin(a)), mat('hole', '#1a1206', .6), parent=r, rot=(pi / 2, 0, 0)) for a in (0, 2.1, 4.2)]) for r in R]; [cyl(.016, .02, (x, -.03, .09), mat('tin', '#d8dde4', .2, .95), parent=g, rot=(pi / 2, 0, 0)) for x in (-.09, -.03, .03, .09)]; return g, R
def s_team():
    """Two people at a table full of records, seen from behind."""
    warm(); bd = empty((0, 2.08, 1.95)); box((2.2, .05, 1.15), (0, 0, 0), mat('cork', '#b07a44', .95, bump=.6, bump_scale=40), parent=bd, bevel=.02); R = random.Random(4); C = [('#3f7fd0', 'ocean'), ('#4f9a44', 'tree'), ('#e8a52a', 'sun'), ('#c0503a', 'face'), ('#7a5ab0', 'city'), ('#f4e8d0', 'dna')]
    for i, (c, n) in enumerate(C): x, z = -.78 + .78 * (i % 3), .28 - .55 * (i // 3); q = empty((x + R.uniform(-.05, .05), -.04, z), bd); q.rotation_euler.y = R.uniform(-.12, .12); box((.52, .01, .42), (0, 0, 0), mat('phw', '#fffaf0', .7), parent=q); box((.45, .014, .33), (0, 0, .015), mat('phc' + c, c, .6), parent=q); ball((.09, .012, .09), (0, -.004, .02), mat('phd' + n, '#fff0c0' if i != 5 else '#3a5ab0', .6), q, seg=20); ball(.014, (0, -.02, .17), mat('pin', '#e0281e', .3, coat=.5), q, seg=10)
    wd = mat('wal', '#8a4f28', .4, coat=.4, bump=.2, bump_scale=6, vary=.15); box((2.5, .8, .06), (0, 1.15, .86), wd, bevel=.012); [box((.07, .07, .86), (x, y, .43), wd) for x in (-1.15, 1.15) for y in (.82, 1.48)]; g, pl, a = deck(); g.scale = (.50,) * 3; g.location = (0, 1.12, .89); T = [tapes((-.78, 1.25, .89)), tapes((.80, 1.28, .89))]; sl = ('#3f7fd0', '#e8a52a', '#c0503a', '#4f9a44'); [box((.34, .34, .012), (.62 * q, .92, .90 + .013 * i), mat('sl%d' % (i % 4), sl[i % 4], .6), (0, 0, R.uniform(-.3, .3))) for q in (1, -1) for i in range(7)]; A, K = ann(), carl(); cam = Cam(33)
    def f(t, D): pl.rotation_euler.z = -t * 3.5; [[setattr(r.rotation_euler, 'y', t * 2) for r in q[1]] for q in T]; put(A, -.42, .42, -.18); put(K, .44, .42, .18); u = ease((t - .7) / .35); arm(A, 0, .9, -.05, .6); arm(A, 1, .9, .0, .5); arm(K, 1, .95, .0, .5); arm(K, 0, .5 + 1.35 * u, .2 * u, .7 - .4 * u); lk = ease((t - 1.5) / .3); A['head'].rotation_euler = (.14 * (1 - lk), 0, -.48 * lk + .1 * math.sin(t * 2)); K['head'].rotation_euler = (.14 * (1 - lk) - .1 * u * (1 - lk), 0, .48 * lk); e = ease(t / D); cam.put(lerp((.1, -2.9, 1.75), (0, -2.3, 1.62), e), (0, .9, 1.40), None, .004, t)
    return f
def note(s=1.0, parent=None, col='#ffe27a', two=False):
    g = empty(parent=parent); m = mat('nt' + col, col, .35, coat=.4, emit=1.0); ball((.06 * s, .03 * s, .045 * s), (0, 0, 0), m, g, seg=18, rot=(0, -.4, 0)); box((.014 * s, .014 * s, .24 * s), (.05 * s, 0, .13 * s), m, parent=g)
    if two: ball((.06 * s, .03 * s, .045 * s), (.17 * s, 0, .03 * s), m, g, seg=18, rot=(0, -.4, 0)); box((.014 * s, .014 * s, .24 * s), (.22 * s, 0, .16 * s), m, parent=g); box((.185 * s, .016 * s, .045 * s), (.135 * s, 0, .26 * s), m, (0, -.16, 0), g)
    else: tube([(.05 * s, 0, .25 * s), (.12 * s, 0, .19 * s), (.11 * s, 0, .11 * s)], .012 * s, m, g, [1.4, 1, .3])
    return g
def s_record():
    """Music and sounds from Earth."""
    space(.9, '#3a1e10'); d = disc_(None, 1.0); area((-2.4, -3, 2.5), (0, 0, 0), 1.6, 200, '#fff0d0'); area((2.6, -2, -1), (0, 0, 0), 1.2, 60, '#ff9a5a'); area((0, -4, 4), (0, 0, 0), .5, 60, '#ffffff'); N = [note(1.5, None, c, i % 2 == 0) for i, c in enumerate(('#ffe27a', '#ff8ab0', '#8ad8ff', '#a8f09a', '#ffb05a', '#d0a0ff'))]
    wb = mat('whal', '#3f7fc8', .35, coat=.5); wh = blob([((0, 0, 0), (.34, .14, .15)), ((-.30, 0, .03), (.20, .07, .07)), ((-.50, .0, .12), (.10, .15, .025)), ((.05, -.16, -.10), (.07, .12, .02))], .012, 6, 'whale'); wh.data.materials.append(wb); wg = empty(); wh.parent = wg; ball((.24, .10, .06), (.08, -.05, -.10), mat('whb', '#dff0ff', .5), wg, seg=20); ball(.018, (.22, -.13, .01), mat('deye', '#0a0a0c', .06, coat=1), wg, seg=12)
    bm = mat('brd', '#ffce3a', .5, coat=.2); bg = empty(); bo = blob([((0, 0, 0), (.13, .10, .11)), ((.10, 0, .10), (.085, .08, .085)), ((-.17, 0, .03), (.09, .04, .02))], .008, 5, 'bird'); bo.data.materials.append(bm); bo.parent = bg; cyl(.03, .08, (.205, 0, .10), mat('bbk', '#ff8a2e', .4), .002, bg, (0, pi / 2, 0)); ball(.014, (.14, -.07, .125), mat('deye', '#0a0a0c', .06, coat=1), bg, seg=10); wgs = [empty((0, q * .06, .05), bg) for q in (1, -1)]; [ball((.07, .11, .012), (-.02, q * .10, 0), mat('brw', '#f0a82a', .5), w, seg=16) for w, q in zip(wgs, (1, -1))]; cam = Cam(36)
    def f(t, D):
        d.rotation_euler = (.0, t * 1.0, 0); d.rotation_euler.x = -.12; d.rotation_euler.z = .35 * math.sin(t * .9 - .5)
        for i, o in enumerate(N): u = ease((t - .9 - .09 * i) / .4); a = i * 1.05 + .5 + t * .25; o.location = (1.0 * u * math.cos(a), -.35 - .2 * u, .05 + 1.45 * u * math.sin(a)); o.scale = (max(.001, u),) * 3; o.rotation_euler.y = .25 * math.sin(t * 5 + i)
        u = ease((t - 1.8) / .35); wg.scale = (1.15 * u + .001,) * 3; wg.location = (-.10, -.75, -.72 + .05 * math.sin(t * 4)); wg.rotation_euler = (0, .12 * math.sin(t * 4), .25); u = ease((t - 2.1) / .3); bg.scale = (1.1 * u + .001,) * 3; bg.location = (.42, -.75, .78 + .04 * math.sin(t * 9)); [setattr(w.rotation_euler, 'x', q * .8 * math.sin(t * 24)) for w, q in zip(wgs, (1, -1))]; bg.rotation_euler.z = .2
        cam.put(lerp((.3, -2.9, .1), (0, -4.5, .1), ease(t / 1.3)), (0, 0, 0), None, .006, t)
    return f
def s_two():
    """Bolted to two spacecraft."""
    space(1.0); V = [voyager(), voyager()]; sun((math.radians(60), 0, math.radians(-35)), 3.6, '#fff0d8', .01); e = globe(3.2, clouds=1); e = e[0] if isinstance(e, tuple) else e; e.location = (0, 6, -5.6); [nosh(ball(.32, V[i][1].location, soft('#ffce5a', .35, .8), V[i][0], seg=16)) for i in (0, 1)]; area((1, -5, -1), (0, 0, 0), 3, 160, '#ffe8d0'); cam = Cam(34)
    def f(t, D):
        for i, (g, r) in enumerate(V): q = (-1, 1)[i]; k = ease((t - .15 * i) / 1.3); g.location = (q * (.35 + .55 * k), 1.0 * i, lerp(-2.6, (.95, -.45)[i], k)); g.rotation_euler = (-.12, .16 * q, .25 - .5 * i + .12 * t); g.scale = (.72,) * 3
        cam.put((0, -5.6, .1), (0, 0, .30), None, .008, t)
    return f
def alien(parent=None):
    """A small curious alien with three eyes and headphones. Returns root, body, head, lids, arms."""
    g = empty(parent=parent); bd = empty(parent=g); m = mat('alm', '#4fd0b0', .35, coat=.45, sss=.3); b = blob([((0, 0, .26), (.20, .17, .24)), ((0, 0, .06), (.17, .14, .08)), ((.11, -.05, .03), (.09, .12, .04)), ((-.11, -.05, .03), (.09, .12, .04))], .014, 7, 'alb'); b.data.materials.append(m); b.parent = bd; ball((.13, .05, .16), (0, -.135, .24), mat('alt', '#d8f8d0', .5, sss=.3), bd, seg=24); hd = empty((0, 0, .48), bd); h = blob([((0, 0, .20), (.34, .26, .24)), ((0, 0, .06), (.16, .14, .10))], .014, 7, 'alh'); h.data.materials.append(m); h.parent = hd; L_ = []
    for x, z, r in ((0, .27, .095), (-.175, .19, .078), (.175, .19, .078)): e = empty((x, -.215 + abs(x) * .35, z), hd); e.rotation_euler.z = x * 1.6; ball(r, (0, 0, 0), mat('few', '#ffffff', .15, coat=1), e, seg=28); ball((r * .62, r * .4, r * .66), (0, -r * .72, 0), mat('alp', '#1a1030', .05, coat=1), e, seg=22); ball(r * .2, (r * .25, -r * 1.05, r * .3), mat('dspk', '#ffffff', .2, emit=2), e, seg=10); l = ball(r * 1.06, (0, 0, 0), m, e, seg=24); L_.append((l, r))
    tube([(-.09, -.25, .085), (-.04, -.268, .060), (.04, -.268, .060), (.09, -.25, .085)], .009, mat('almo', '#14403a', .5), hd); [(tube([(q * .10, 0, .40), (q * .14, 0, .52), (q * .20, 0, .58)], .014, m, hd), ball(.038, (q * .20, 0, .60), mat('alan', '#ffd23a', .3, emit=2), hd, seg=16)) for q in (1, -1)]; hp = mat('hpb', '#e0405a', .3, coat=.6); tube([(.345 * math.cos(a), .0, .22 + .27 * math.sin(a)) for a in np.linspace(.0, pi, 15)], .022, hp, hd); [(cyl(.10, .07, (q * .345, 0, .20), hp, parent=hd, rot=(0, pi / 2, 0)), cyl(.085, .05, (q * .31, 0, .20), mat('hpp', '#2a2230', .8), parent=hd, rot=(0, pi / 2, 0))) for q in (1, -1)]; A = []
    for q in (1, -1): a = empty((q * .18, -.02, .36), bd); tube([(0, 0, 0), (q * .10, -.06, -.08), (q * .12, -.18, -.08)], .036, m, a, [1.2, 1, .9]); [ball(.024, (q * .12 + x, -.215, -.08), m, a, seg=12) for x in (-.03, .0, .03)]; A.append(a)
    return dict(root=g, body=bd, head=hd, lids=L_, arms=A)
def ablink(a, t, times, low=0):
    k = max([max(0, 1 - abs(t - b) / .11) for b in times] + [low]); [(setattr(l, 'scale', (1, 1, 1)), setattr(l, 'location', (0, .03 * (1 - k) + .9 * r * (1 - k), r * .55 * (1 - k)))) for l, r in a['lids']]
def planet_():
    stars(k=1.3, glow='#6a2a8a', base='#120828'); gm = mat('agr', '#b06ad0', .9, bump=1, bump_scale=2, vary=.25); surface(lambda x, y: .15 * math.sin(x * 1.3) * math.cos(y) + .7 * _ss(4, 14, y) * (1 + .4 * math.sin(x * .7)), np.linspace(-16, 16, 80), np.linspace(-4, 26, 80), gm); p = ball(3.2, (4.5, 30, 12), mat('agas', '#ffb06a', .7, vary=.25, bump_scale=1), seg=64); o = _torus(4.8, .30, (4.5, 30, 12), mat('arng', '#ffe0b0', .8), None, (1.25, .3, 0)); o.scale.z = .06; st = mat('mstm', '#e8e0ff', .5, sss=.3); R = random.Random(2)
    for x, y, h in ((-1.7, 2.2, 1.5), (1.9, 2.8, 2.0), (-2.9, 4.5, 2.6), (3.4, 5.4, 2.4), (.9, 5.5, 1.3)): c = R.choice(('#3fd0ff', '#ff6ab0', '#9aff8a')); tube([(x, y, -.1), (x + .1, y, h * .5), (x, y, h)], .09, st); lathe([(0, .35), (.25, .32), (.48, .14), (.52, 0), (.40, .02), (0, .05)], mat('mcp' + c, c, .4, coat=.3, emit=.7), (x, y, h - .05), seg=36)
    sun((math.radians(48), math.radians(-20), math.radians(-25)), 3.0, '#ffe0f0', .03); area((1.5, -2.5, 1.5), (0, 0, .6), 1.2, 30, '#9ad0ff')
def s_anyone():
    """In case anyone is out there: someone is, listening."""
    planet_(); g, pl, a = deck(); g.scale = (.62,) * 3; g.location = (.38, -.25, .02); g.rotation_euler.z = -.25; A = alien(); A['root'].location = (-.34, .35, 0); A['root'].rotation_euler.z = .22; N = [note(.9, None, c, i % 2 == 0) for i, c in enumerate(('#ffe27a', '#ff8ab0', '#8ad8ff'))]; cam = Cam(36)
    def f(t, D):
        pl.rotation_euler.z = -t * 3.5; a.rotation_euler.z = -.42; b = math.sin(t * 7.5); A['body'].scale = (1 - .02 * b, 1, 1 + .03 * b); A['head'].rotation_euler = (.10 * (1 - ease((t - .7) / .3)), .14 * math.sin(t * 3.75), -.25 * (1 - ease((t - .8) / .3))); [setattr(q, 'rotation_euler', (-.25 + .2 * math.sin(t * 7.5 + i * pi), 0, 0)) for i, q in enumerate(A['arms'])]; ablink(A, t, (.5, 1.5)); [(setattr(o, 'location', (.35 + .25 * math.sin(i * 2 + t * 2), -.15, .45 + 1.1 * ((t * .5 + i / 3) % 1))), setattr(o, 'scale', (math.sin(pi * ((t * .5 + i / 3) % 1)) + .001,) * 3)) for i, o in enumerate(N)]; cam.put(lerp((.5, -3.7, 1.0), (.1, -2.9, .85), ease(t / D)), lerp((.05, .5, 1.0), (.02, .2, .68), ease(t / D)), None, .004, t)
    return f

# ---------- the song and the call ----------
def s_search():
    """Hunting through stacks of records, then one glows."""
    warm(); sl = ('#3f7fd0', '#e8a52a', '#c0503a', '#4f9a44', '#7a5ab0', '#f4e8d0'); M = [mat('sl%d' % i, c, .6) for i, c in enumerate(sl)]; wd = mat('wal', '#8a4f28', .4, coat=.4, bump=.2, bump_scale=6, vary=.15); R = random.Random(2)
    SP = [Copies(box((.022, .34, .36), (0, 0, 0), m)) for m in M]; FL = [Copies(box((.40, .40, .018), (0, 0, 0), m)) for m in M]
    for z in (.45, .95, 1.45, 1.95, 2.45): box((3.6, .42, .04), (0, 1.95, z), wd); [R.choice(SP).add((x, 1.93, z + .205 - R.uniform(0, .012))).__setattr__('rotation_euler', (0, R.uniform(-.05, .05), 0)) for x in np.arange(-1.72, 1.74, .030)]
    [box((.05, .42, 3), (x, 1.95, 1.5), wd) for x in (-1.8, -.6, .6, 1.8)]
    for x, y, n in ((-.85, .7, 34), (.88, .75, 46), (-1.25, .3, 18), (1.25, .2, 24)): [R.choice(FL).add((x + R.uniform(-.03, .03), y + R.uniform(-.03, .03), .012 + .0195 * i), R.uniform(-.25, .25)) for i in range(n)]
    p = ann(); d = empty(); box((.42, .02, .42), (0, 0, 0), M[2], parent=d, bevel=.004); cyl(.15, .012, (0, -.012, 0), mat('slgo', '#ffd23a', .4, emit=1.2), parent=d, rot=(pi / 2, 0, 0)); gl = ball(.42, (0, -.0, 0), soft('#ffd25a', .6, 1.5), d, seg=24); nosh(gl); fl = [empty() for _ in range(5)]; [box((.40, .016, .40), (0, 0, 0), M[i], parent=e, bevel=.004) for i, e in enumerate(fl)]; l = pt((0, .5, 1.9), 0, '#ffd25a', .1); cam = Cam(33)
    def f(t, D):
        k = ease((t - 1.55) / .35); put(p, 0, .55, 0, .04 * abs(math.sin(t * 9)) * (t > 1.8))
        for i, e in enumerate(fl): u = (t - .26 * i - .1) / .55; s = 1 if i % 2 else -1; e.location = (s * (.25 + 1.0 * u), .95 - .2 * u, 1.35 + 1.1 * u - 2.1 * u * u) if 0 < u < 1.1 else (0, 0, -9); e.rotation_euler = (2 * u, 4 * u * s, u)
        sw = math.sin(t * 12) * (1 - k); arm(p, 0, lerp(1.1 + .25 * sw, 2.55, k), lerp(0, -.18, k), lerp(.5, .15, k)); arm(p, 1, lerp(1.1 - .25 * sw, 2.55, k), lerp(0, -.18, k), lerp(.5, .15, k)); p['head'].rotation_euler = (.22 * (1 - k) - .25 * k, 0, .25 * math.sin(t * 6) * (1 - k)); d.location = (0, .62, lerp(.9, 1.98, k)) if t > 1.5 else (0, 0, -9); gl.scale = (k * (.9 + .12 * math.sin(t * 8)) + .001,) * 3; l.data.energy = 10 * k; cam.put(lerp((.1, -2.6, 1.5), (0, -2.35, 1.55), ease(t / D)), (0, .8, 1.42), None, .004, t)
    return f
def karst(x, y, r, h, m, seed):
    R = random.Random(seed); nz = lambda u, v: 1 + .22 * noise.noise(Vector((math.cos(u) * 2 + seed, math.sin(u) * 2, v * 4))); n, k = 72, 30; V = [(x + r * (1 - v ** 3.2) ** .5 * math.cos(u) * nz(u, v), y + r * (1 - v ** 3.2) ** .5 * math.sin(u) * nz(u, v), h * v) for v in np.linspace(0, 1, k) for u in np.linspace(0, 2 * pi, n, endpoint=False)]; me = bpy.data.meshes.new('ka'); me.from_pydata(V, [], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k - 1) for i in range(n)]); me.materials.append(m); [setattr(q, 'use_smooth', True) for q in me.polygons]; o = bpy.data.objects.new('ka', me); bpy.context.collection.objects.link(o)
def china_():
    sky('#8fb8d8', '#f0d8c0', '#ffe8cc', .85); [karst(x, y, r, h, mat('k%d' % d, c, .9, bump=1, bump_scale=1.2, vary=.3), i) for i, (x, y, r, h, d, c) in enumerate(((-5.5, 20, 2.4, 9, 0, '#4f8a5a'), (5.2, 22, 2.8, 11, 0, '#4f8a5a'), (-1.5, 32, 3.2, 14, 1, '#7aa89a'), (9, 34, 3.4, 13, 1, '#7aa89a'), (-10, 34, 3.6, 12, 1, '#7aa89a'), (3.2, 48, 4, 19, 2, '#a8c4c4'), (-7, 50, 4.5, 17, 2, '#a8c4c4')))]; box((80, 80, .02), (0, 30, 0), mat('rivr', '#7fb8c0', .12, coat=.6)); V = [veil((0, y, z), (40, 5), '#fff4e4', a, 1.4, (1, 2.2), emit=.5) for y, z, a in ((17, 1.5, .7), (27, 2.5, .8), (42, 4, .9))]; sun((math.radians(62), 0, math.radians(-50)), 3.2, '#ffdcb0', .03); return V
def guqin(loc, s=1.0, yaw=0):
    """A seven-string guqin, strings up, long side across. Returns root and string objects."""
    g = empty(loc); g.scale = (s,) * 3; g.rotation_euler.z = yaw; lq = mat('lacq', '#5a1e14', .2, coat=.8, vary=.15, bump_scale=5); X = np.linspace(-1, 1, 40); wd = lambda x: .20 - .035 * math.exp(-((x + .35) / .10) ** 2) - .035 * math.exp(-((x - .62) / .10) ** 2) - .03 * (x < -.9); V = [v for x in X for v in ((x, -wd(x), 0), (x, -wd(x) * .9, .07), (x, 0, .10), (x, wd(x) * .9, .07), (x, wd(x), 0))]; me = bpy.data.meshes.new('gq'); me.from_pydata(V, [], [(5 * i + j, 5 * (i + 1) + j, 5 * (i + 1) + j + 1, 5 * i + j + 1) for i in range(39) for j in range(4)] + [(0, 1, 2, 3, 4), tuple(5 * 39 + k for k in (4, 3, 2, 1, 0))]); me.materials.append(lq); o = bpy.data.objects.new('gq', me); bpy.context.collection.objects.link(o); o.parent = g; [ball(.012, (x, -.155, .088), mat('hui', '#fff8e8', .2, coat=.6), g, seg=12) for x in np.linspace(-.72, .55, 13)]; box((.03, .30, .03), (.78, 0, .105), mat('brdg', '#2a100a', .3, coat=.6), parent=g, bevel=.005); S = [tube([(-.95, -.11 + .036 * i, .095), (0, -.11 + .036 * i, .122), (.78, -.11 + .036 * i, .124)], .0035, mat('strn', '#fff4dc', .3, emit=.5), g) for i in range(7)]; [tube([(.96, .1 * q, .03), (1.03, .1 * q, -.06), (1.01, .1 * q, -.22)], .018, mat('tass', '#e0382e', .8), g, [1, 1, 1.5]) for q in (1, 0, -1)]; return g, S
def s_china():
    """From China: misty peaks over a river."""
    V = china_(); b = empty((.6, 9, .05)); hl = mat('jnk', '#5a3420', .7); blob_ = lathe([(0, -.1), (.5, -.08), (.62, .05), (.60, .08), (0, .06)], hl, parent=b, seg=32); blob_.scale = (2.0, .7, 1.3); cyl(.02, 1.9, (.0, 0, .95), hl, parent=b); sm = mat('jsl', '#d8482e', .8); [box((1.05 - .12 * i, .02, .30), (.05, 0, .45 + .32 * i), sm, (0, -.06, 0), b, .01) for i in range(5)]; cam = Cam(33)
    def f(t, D): b.location.x = .9 - .35 * t; b.rotation_euler.y = .02 * math.sin(t * 2); [setattr(mp.inputs['Location'], 'default_value', (.06 * t * (i + 1), 0, 0)) for i, (o, mp, _) in enumerate(V)]; cam.put(lerp((.0, -1.5, 1.2), (0, .5, 2.0), ease(t / D)), lerp((0, 20, 5.5), (0, 20, 5.0), ease(t / D)), None, .02, t)
    return f
def s_age():
    """Twenty-five hundred years old."""
    V = china_(); g, S = guqin((0, .55, .74), .92, .16); g.rotation_euler.x = .62; rk = mat('grk', '#7a8480', .85, bump=1, bump_scale=3, vary=.25); [ball((a, b, c_), (x, y, z), rk, seg=28) for a, b, c_, x, y, z in ((1.35, .7, .35, 0, .75, .25), (.7, .6, .3, -1.1, 1.2, .1), (.6, .5, .25, 1.2, .4, .05))]; N = [note(1.0, None, c, i % 2 == 0) for i, c in enumerate(('#ffe27a', '#ff8ab0', '#8ad8ff', '#a8f09a', '#ffffff'))]; pm = mat('ptl', '#ffb0c8', .6, sss=.3); P = [ball((.035, .024, .006), (0, 0, -9), pm, seg=10) for _ in range(26)]; R = random.Random(3); I = [(R.uniform(-1.6, 1.6), R.uniform(0, 2.2), R.uniform(0, 2.6), R.uniform(0, 6)) for _ in P]; cam = Cam(36)
    def f(t, D):
        for i, s in enumerate(S): s.location.z = .006 * math.sin(t * 90 + i) * math.exp(-((t * 2.2 + i * .35) % 2.4) * 1.6)
        [(setattr(o, 'location', (-.55 + .28 * i + .1 * math.sin(t * 3 + i), .5, .85 + 1.2 * ((t * .42 + i * .23) % 1))), setattr(o, 'scale', (math.sin(pi * ((t * .42 + i * .23) % 1)) + .001,) * 3)) for i, o in enumerate(N)]; [(setattr(o, 'location', (x + .25 * math.sin(t + q) - .25 * t, y, (z - .5 * t) % 2.6)), setattr(o, 'rotation_euler', (t * 2 + q, t + q, 0))) for o, (x, y, z, q) in zip(P, I)]; cam.put(lerp((.6, -2.3, 1.75), (-.1, -2.9, 1.75), ease(t / D)), (0, .8, 1.06), None, .004, t)
    return f
def phone(col='#d0382e', parent=None, s=1.0):
    """1970s dial phone facing -Y. Returns root, handset, dial."""
    g = empty(parent=parent); g.scale = (s,) * 3; m = mat('ph' + col, col, .25, coat=.7); b = blob([((0, .02, .05), (.16, .15, .05)), ((0, .06, .10), (.12, .10, .06)), ((0, .09, .14), (.09, .06, .03))], .007, 6, 'phb'); b.data.materials.append(m); b.parent = g; dl = empty((0, -.045, .125), g); dl.rotation_euler.x = -.85 + pi / 2 - pi / 2; d2 = empty(parent=dl); dl.rotation_euler.x = .75; cyl(.078, .012, (0, 0, 0), mat('dlw', '#fffaf0', .4), parent=d2); cyl(.072, .010, (0, 0, .008), glass('dlg', '#ffffff', 1.1), parent=d2); [cyl(.0115, .012, (.053 * math.cos(a), .053 * math.sin(a), .010), mat('dlh', '#2a2420', .5), parent=d2) for a in np.linspace(.6, 5.4, 10)]; cyl(.026, .016, (0, 0, .008), m, parent=d2); [box((.02, .05, .03), (q * .075, .09, .175), m, parent=g, bevel=.006) for q in (1, -1)]; h = empty((0, .09, .215), g); tube([(-.14, 0, -.012), (-.11, 0, .018), (0, 0, .03), (.11, 0, .018), (.14, 0, -.012)], .020, m, h); [lathe([(0, .03), (.03, .03), (.042, .0), (.040, -.018), (0, -.018)], m, (q * .14, 0, -.02), h, 32) for q in (1, -1)]; return g, h, d2
def handset(p, i=0, col='#d0382e'):
    """A handset held at the ear of someone seen from behind."""
    g, h, _ = phone(col); [bpy.data.objects.remove(o) for o in list(g.children_recursive) if o is not h and h not in (o.parent,) and o is not g and o.name and o not in h.children_recursive]; q = 1 if i == 0 else -1; h.parent = p['head']; h.location = (q * .235, .02, .10); h.rotation_euler = (0, pi / 2 - q * .10, .25 * q); h.scale = (1.0,) * 3; return h
def coil(pts, turns=26, r=.022, w=.006, m=None, parent=None):
    """Curly phone cord along points."""
    P = [Vector(p) for p in pts]; n = turns * 9; V = []
    for i in range(n + 1): u = i / n * (len(P) - 1); k = min(int(u), len(P) - 2); q = P[k].lerp(P[k + 1], u - k); a = 2 * pi * turns * i / n; V.append((q.x + r * math.cos(a) * .6, q.y + r * math.sin(a), q.z + r * math.cos(a)))
    return tube(V, w, m, parent)
def nightroom(wall='#4a3a6a', lamp='#ffc070'):
    sky('#1a1438', '#2a1e4a', '#3a2a5a', .5); box((9, .1, 4.4), (0, 2.0, 2.2), mat('nrw', wall, .9)); box((9, 7, .1), (0, -1, -.05), mat('nrf', '#5a3a4a', .8, bump=.4, bump_scale=40)); ng = mat('nrg', '#1a2a5a', .2, emit=.5); box((1.5, .06, 1.5), (0, 1.96, 2.05), ng); w = mat('wfr2', '#e8dcc8', .6); [box(s, l, w, bevel=.01) for s, l in (((1.62, .1, .07), (0, 1.93, 1.28)), ((1.62, .1, .07), (0, 1.93, 2.82)), ((.07, .1, 1.6), (-.77, 1.93, 2.05)), ((.07, .1, 1.6), (.77, 1.93, 2.05)), ((.04, .08, 1.5), (0, 1.93, 2.05)))]; R = random.Random(1); [ball(R.uniform(.007, .014), (R.uniform(-.7, .7), 1.92, R.uniform(1.6, 2.75)), mat('nst', '#ffffff', .5, emit=5), seg=8) for _ in range(34)]; sm = mat('sky2', '#0c1228', .9); lt = mat('litw', '#ffd27a', .5, emit=3)
    for i in range(7): h = R.uniform(.2, .62); x = -.66 + .22 * i; box((.2, .02, h), (x, 1.925, 1.3 + h / 2), sm); [box((.022, .01, .03), (x + R.uniform(-.07, .07), 1.912, 1.36 + R.uniform(0, h - .1)), lt) for _ in range(5)]
def lamp_(loc, col='#ffc070', e=14): x, y, z = loc; lathe([(0, 0), (.08, 0), (.085, .02), (.03, .06), (.05, .16), (.02, .26), (0, .26)], mat('lmb', '#3f8a8a', .25, coat=.7), loc, seg=32); lathe([(.10, .42), (.17, .22), (.165, .22), (.095, .42)], mat('lms', '#ffe0a8', .8, emit=1.6), loc, seg=40); pt((x, y - .05, z + .3), e, col, .1)
def s_hotel():
    """She calls Carl's hotel."""
    nightroom(); wd = mat('wal', '#8a4f28', .4, coat=.4, bump=.2, bump_scale=6, vary=.15); box((1.7, .5, .80), (0, 1.35, .40), wd, bevel=.02); lamp_((-.62, 1.3, .80)); g, h, d = phone(); g.location = (.30, 1.25, .80); g.scale = (1.25,) * 3; h.hide_render = True; [setattr(o, 'hide_render', True) for o in h.children_recursive]; g2, pl, a = deck(); g2.scale = (.34,) * 3; g2.location = (-.16, 1.38, .80); p = ann(); handset(p, 1); co = coil([(-.0 + .25, .55, 1.28), (.34, .8, 1.0), (.38, 1.05, .86), (.34, 1.2, .86)], 22, .018, .005, mat('crd', '#d0382e', .4)); bu = empty((.0, 1.0, 2.2)); area((0, -2.4, 2.6), (0, .6, 1), 2, 190, '#cdb8ff'); N = [note(.7, None, c, i % 2 == 0) for i, c in enumerate(('#ffe27a', '#ff8ab0', '#8ad8ff'))]; cam = Cam(34)
    def f(t, D): pl.rotation_euler.z = -t * 3.5; a.rotation_euler.z = -.42; put(p, .05, .52, -.05, .03 * abs(math.sin(t * 7)) * (t > .8)); arm(p, 1, 1.95, .35, 1.95); arm(p, 0, .7 + .3 * math.sin(t * 6), .35, .9); p['head'].rotation_euler = (-.04, .06 * math.sin(t * 4), .18 * math.sin(t * 2.2)); [(setattr(o, 'location', (-.16 + .15 * math.sin(i * 2 + t * 2), 1.25, 1.0 + .9 * ((t * .5 + i / 3) % 1))), setattr(o, 'scale', (math.sin(pi * ((t * .5 + i / 3) % 1)) + .001,) * 3)) for i, o in enumerate(N)]; cam.put(lerp((.3, -2.6, 1.55), (.05, -2.1, 1.48), ease(t / D)), (.02, .9, 1.36), None, .004, t)
    return f
def splitroom():
    sky('#2a1a3a', '#4a2a5a', '#6a3a6a', .6); box((4, .1, 6), (-2, 1.2, 2), mat('spl', '#c8486a', .9)); box((4, .1, 6), (2, 1.2, 2), mat('spr', '#2f6fb0', .9)); box((8, 3, .06), (0, .5, .0), mat('stp', '#8a4f28', .35, coat=.5, bump=.2, bump_scale=6, vary=.15)); area((-1.6, -2.4, 3.0), (0, .4, .8), 1.8, 130, '#fff0dc'); area((2.0, -1.6, 1.6), (0, .3, .6), 1.0, 30, '#dcebff')
def s_callback():
    """He calls back: both phones ring."""
    splitroom(); g, h, d = phone('#d0382e'); g.location = (0, .1, .03); g.scale = (2.6,) * 3; W = [nosh(_torus(.30, .012, (0, .6, .9), mat('rngw', '#ffe27a', .4, emit=2), None, (pi / 2, 0, 0))) for _ in range(3)]; cam = Cam(36)
    def f(t, D):
        r = 1 if t < .72 else 0; h.location = (0, .09, .215 + .030 * abs(math.sin(t * 46)) * r + .22 * ease((t - .78) / .2)); h.rotation_euler = (0, .10 * math.sin(t * 52) * r - .35 * ease((t - .78) / .2), .05 * math.sin(t * 40) * r); g.rotation_euler.z = .03 * math.sin(t * 60) * r
        for i, o in enumerate(W): u = (t * 1.9 + i / 3) % 1; k = (1 + 1.9 * u) if r else .001; o.scale = (k, k, k * (1 - u)); o.location = (0, .55, .62)
        cam.put(lerp((.2, -2.3, 1.25), (0, -2.0, 1.1), ease(t / D)), (0, .2, .52), None, .004 + .012 * r, t * 5)
    return f
def s_engaged():
    """By the time they hang up, they're engaged: the two cords make a heart, with a ring in it."""
    splitroom(); A, B = phone('#d0382e'), phone('#2a8ad0'); A[0].location, B[0].location = (-.62, .2, .03), (.62, .2, .03); [setattr(q[0], 'scale', (1.75,) * 3) for q in (A, B)]; n = 120; P = []
    for a in np.linspace(pi, -pi, n): P.append((.72 * 16 * math.sin(a) ** 3 / 17 * -1, .55, 1.42 + .66 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 17))
    H = [coil(P[i:i + 7], 3, .030, .013, mat('crh%d' % (i < n // 2), '#ff5a7a' if i < n // 2 else '#5ac0ff', .35, emit=.5)) for i in range(0, n - 6, 6)]; rg = empty((0, .35, 1.42)); _torus(.17, .022, (0, 0, 0), gold(), rg, (pi / 2, 0, 0)); dm = lathe([(0, -.09), (.085, 0), (.055, .04), (0, .04)], mat('diam', '#e8f8ff', .03, coat=1, emit=.7), (0, 0, .24), rg, 8); sp = [ball((.10, .004, .010), (0, -.04, .27), mat('spkl', '#ffffff', .3, emit=6), rg, (0, a, 0), 10) for a in (0, pi / 2, pi / 4, -pi / 4)]; [nosh(o) for o in sp]; cam = Cam(35)
    def f(t, D): k = ease(t / .95) * (len(H) + .5); m = len(H) / 2; [setattr(o, 'hide_render', not (i < k / 2 or len(H) - 1 - i < k / 2)) for i, o in enumerate(H)]; u = ease((t - 1.0) / .25); rg.scale = (max(.001, 1.2 * u * (1 + .35 * math.sin(pi * u))),) * 3; rg.rotation_euler.z = .5 * math.sin(t * 3); [setattr(o, 'scale', (max(.001, abs(math.sin(t * 9 + i * .8))) if o else 1, 1, 1)) for i, o in enumerate(sp)]; cam.put(lerp((.15, -3.1, 1.45), (0, -2.75, 1.25), ease(t / D)), (0, .4, 1.02), None, .004, t)
    return f

# ---------- the recording ----------
def wires(pts, m): return [tube(p, .007, m) for p in pts]
def scope(loc, s=1.0, col='#39ff88', rows=1, yaw=0):
    """Medical monitor; returns draw(t, fn list)."""
    g = empty(loc); g.scale = (s,) * 3; g.rotation_euler.z = yaw; box((.66, .36, .50), (0, .18, .25), mat('mon', '#c8ccc8', .5), parent=g, bevel=.03); box((.52, .02, .36), (0, -.008, .27), mat('mons', '#06160e', .15, coat=.8), parent=g, bevel=.02); [cyl(.016, .02, (-.22 + .07 * i, -.01, .045), mat('mk%d' % (i % 2), ('#d0382e', '#e8e4dc')[i % 2], .4), parent=g, rot=(pi / 2, 0, 0)) for i in range(7)]; n = 130; D_ = []
    for r in range(rows): cu = bpy.data.curves.new('sc', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .006; sp = cu.splines.new('POLY'); sp.points.add(n - 1); cu.materials.append(mat('scg' + col, col, .4, emit=5)); o = bpy.data.objects.new('sc', cu); bpy.context.collection.objects.link(o); o.parent = g; nosh(o); D_.append(sp)
    def draw(t, F):
        for r, (sp, fn) in enumerate(zip(D_, F)):
            for i, p in enumerate(sp.points): x = i / (n - 1); p.co = (-.23 + .46 * x, -.026, .27 + (.085 - .17 * r if rows > 1 else 0) + fn(x - t), 1)
    return draw
brainw = lambda u, s=.03: s * (math.sin(u * 47) * .5 + math.sin(u * 83 + 1) * .35 + math.sin(u * 21 + 2) * .5)
def s_hospital():
    """She lies still while the machines listen; seen from behind the bed."""
    sky('#bfe0e0', '#e0f0ec', '#ffffff', .35); box((9, .1, 4.4), (0, 3.4, 2.2), mat('hw', '#9ccfc4', .9)); box((9, 9, .1), (0, 0, -.05), checker('hf', '#f0f4f0', '#a8c8c0', 1.7)); sh = mat('sht', '#fdfdfb', .9, sheen=.3); bl = mat('blk', '#5a8ac8', .95, sheen=.5, bump=.5, bump_scale=40); mt = mat('tin', '#d8dde4', .2, .95); box((1.05, 2.3, .22), (0, .6, .62), sh, bevel=.05); [cyl(.025, .6, (x, y, .3), mt) for x in (-.48, .48) for y in (-.45, 1.65)]; ball((.34, .22, .10), (0, -.30, .78), sh, seg=32); p = ann(); p['root'].rotation_euler.x = pi / 2; p['root'].location = (0, 1.16, .84); b = blob([((0, .55, .80), (.36, .62, .16)), ((0, 1.15, .78), (.30, .5, .14))], .03, 8, 'bk'); b.data.materials.append(bl); ball((.165, .05, .062), (0, .135, .165), mat('mask', '#2a3a7a', .8, sheen=.4), p['head'], seg=28); [arm(p, j, .05, .18, .12) for j in (0, 1)]; box((1.12, 1.9, .05), (0, .85, .72), bl, bevel=.02); rd, wm = mat('eld', '#e8e4dc', .5), mat('wrm', '#d0382e', .5); hz = 1.0
    E_ = [(-.15, -.28, .96), (-.06, -.33, 1.03), (.06, -.33, 1.03), (.15, -.28, .96)]; [cyl(.024, .02, e, rd, rot=(.9, 0, 0)) for e in E_]; wires([[e, (e[0] * 2.2, -.25, 1.18), (.62, -.05, 1.25 + .03 * i), (.95, .35, 1.02)] for i, e in enumerate(E_)], wm); wires([[(-.06, .45, .98), (-.35, .3, 1.2), (-.95, .4, 1.05)]], mat('wrb', '#2f5fd0', .5)); A = scope((1.05, .55, .98), 1.0, '#39ff88', 1, -.5); B = scope((-1.05, .55, .98), 1.0, PINK, 1, .5); cart = mat('crt', '#e8ecec', .5); [box((.7, .5, .96), (x, .75, .48), cart, bevel=.02) for x in (-1.1, 1.1)]; area((-1.6, -2.0, 3.2), (0, .6, .8), 1.8, 130, '#fff6ea'); area((2, -1.2, 2), (0, .5, .9), 1, 30, '#dcf4ff'); gl = ball(.26, (0, .45, 1.0), soft(PINK, .6, 1.6), seg=24); nosh(gl); cam = Cam(33)
    def f(t, D): A(t * .5, [lambda u: brainw(u)]); B(t * .55, [lambda u: .11 * ecg(u * 2) - .02]); bt = beatk(t * 1.1); gl.scale = (.6 + .5 * bt,) * 3; b.scale.z = 1 + .03 * math.sin(t * 2.4); cam.put(lerp((.3, -2.5, 2.1), (0, -2.0, 1.85), ease(t / D)), (0, .55, .95), None, .004, t)
    return f
def s_waves():
    """Pens draw her brain waves and her heartbeat on paper."""
    sky('#8fb8b8', '#c8e0dc', '#ffffff', .45); pp = mat('ppr2', '#fffdf4', .85); gr = mat('grid', '#f0b8b0', .9); cs = mat('mon', '#c8ccc8', .5); box((2.9, .5, .25), (0, 1.25, .02), cs, bevel=.04); box((2.5, 5, .02), (0, -.6, .0), pp); mv = empty(); [box((.006, 9, .004), (x, 0, .011), gr) for x in np.linspace(-1.2, 1.2, 25)]; [box((2.5, .006, .004), (0, .1 * i - 4, .011), gr, parent=mv) for i in range(60)]; box((8, 9, .02), (0, 0, -.15), mat('dskm', '#5f8a8a', .5, coat=.3))
    n = 300; L_ = []; cols = ('#2f5fd0', '#2f5fd0', '#2f5fd0', '#e0305a'); X = (-.90, -.45, 0.0, .62); pens = []
    for c, x in zip(cols, X): cu = bpy.data.curves.new('ink', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .014; sp = cu.splines.new('POLY'); sp.points.add(n - 1); cu.materials.append(mat('ink' + c, c, .5, emit=.35)); o = bpy.data.objects.new('ink', cu); bpy.context.collection.objects.link(o); nosh(o); L_.append(sp); e = empty((x, 1.05, .16)); tube([(0, 0, .04), (0, -.25, .05), (0, -.38, -.13)], .016, mat('tin', '#d8dde4', .2, .95), e); box((.07, .12, .05), (0, .02, .05), mat('pn' + c, c, .4, coat=.4), parent=e, bevel=.01); pens.append(e)
    F = [lambda u: brainw(u * .22, .10), lambda u: brainw(u * .2 + 3, .12), lambda u: brainw(u * .25 + 7, .09), lambda u: .36 * ecg(u / 1.1) - .06]; area((-1.8, -2.4, 3.0), (0, 0, 0), 1.8, 170, '#fff6ea'); area((2, .5, 1.6), (0, 0, 0), 1, 40, '#ffd0dc'); h, hm = heart(.36); h.location = (.62, -1.15, .22); h.rotation_euler.x = -.9; nosh(h.children[0]); cam = Cam(36)
    def f(t, D):
        s = t * 1.15; mv.location.y = -(s % .1); y0 = .67
        for sp, x, fn in zip(L_, X, F):
            for i, p in enumerate(sp.points): d = 3.6 * i / (n - 1); u = s - d; k = 1 if u > -1.6 else 0; p.co = (x + fn(u) * k, y0 - d, .022, 1)
        for e, x, fn in zip(pens, X, F): e.location.x = x + fn(s)
        b = beatk(s / 1.1 - .28); q = ease((t - 1.5) / .3); h.scale = (q * (1 + .3 * b) + .001,) * 3; em(hm, .8 + b); e_ = ease(t / D); cam.put(lerp((-.35, -2.2, 1.9), (.30, -2.4, 2.1), e_), lerp((-.25, .15, 0), (.12, -.15, 0), e_), None, .003, t)
    return f
def s_thinking():
    """Thinking about being in love: a head in outline, full of warm light."""
    sky('#2a0e2e', '#6a1e4a', '#c8486a', .8); gl0 = ball((1.6, .1, 1.6), (0, 2.5, 1.45), soft('#ff9ab0', .8, 1.3), seg=40); nosh(gl0); p = ann(); put(p, 0, 0, -pi / 2); silh(p['root'], '#1a0a1e'); hs = [heart(s, None, c, 1.6)[0] for s, c in ((.13, PINK), (.09, '#ff8aa8'), (.11, '#ffb04a'), (.08, '#ff5a6a'), (.10, '#ffd0dc'), (.07, PINK), (.12, '#ff8a4a'), (.09, PINK), (.08, '#ffb04a'))]; R = random.Random(2); dl = pt((-1, -2, 2), 20, '#ff9ab0', .5); w = wave3(200, .008, '#ffe0e8', 3); cam = Cam(44)
    def f(t, D):
        p['head'].rotation_euler = (-.10 + .03 * math.sin(t * 1.6), 0, 0); arm(p, 0, .1, .05, .2); arm(p, 1, .1, .05, .2)
        for i, o in enumerate(hs): a = t * .9 + i * .7; r = .10 + .012 * i; o.location = (-.01 + r * math.cos(a), -.30, 1.545 + .9 * r * math.sin(a * 1.3)) if i < 5 else (-.1 + .12 * math.sin(a * 2), -.30, 1.72 + .8 * ((t * .3 + i * .23) % 1)); k = (.8 + .25 * math.sin(t * 5 + i)) * (1 if i < 5 else math.sin(pi * ((t * .3 + i * .23) % 1))); o.scale = (k + .001,) * 3
        w(lambda s: (-1.2 + 2.4 * s, .6, 1.0 + .28 * ecg(s * 2.2 - t * 1.0))); cam.put(lerp((.05, -2.9, 1.5), (0, -2.35, 1.52), ease(t / D)), (0, 0, lerp(1.35, 1.47, ease(t / D))), None, .003, t)
    return f
def s_gone():
    """An empty chair and a telescope by the window."""
    nightroom('#3a3a5a'); wd = mat('wal', '#8a4f28', .4, coat=.4, bump=.2, bump_scale=6, vary=.15); cu = mat('cush', '#8a2e2a', .9, sheen=.5); g = empty((-.28, .95, 0)); g.rotation_euler.z = .35; box((.56, .54, .12), (0, 0, .44), cu, parent=g, bevel=.04); box((.56, .12, .72), (0, -.27, .80), cu, (.10, 0, 0), g, .05); [box((.10, .56, .10), (q * .31, 0, .62), cu, parent=g, bevel=.04) for q in (1, -1)]; [box((.06, .06, .42), (x, y, .2), wd, parent=g) for x in (-.24, .24) for y in (-.22, .22)]; t_ = empty((.52, 1.35, 1.22)); t_.rotation_euler = (-.75, 0, .1); cyl(.06, .7, (0, 0, 0), mat('tel', '#e8e4dc', .3, coat=.5), parent=t_, rot=(pi / 2, 0, 0)).__setattr__('rotation_euler', (0, 0, 0)); cyl(.068, .08, (0, 0, .36), gold(), parent=t_); cyl(.03, .12, (0, 0, -.40), gold(), parent=t_); [tube([(.52, 1.35, 1.18), (.52 + .32 * math.cos(a), 1.35 + .28 * math.sin(a), 0)], .018, wd) for a in (.5, 2.6, 4.7)]; lamp_((-.95, 1.5, .62), e=10); box((.4, .4, .62), (-.95, 1.5, .31), wd, bevel=.02); tur = mat('turtle', '#8a6a44', .9, sheen=.3); b = blob([((-.28, .66, 1.16), (.27, .07, .05)), ((-.28, .60, .95), (.26, .04, .20))], .012, 6, 'jk'); b.data.materials.append(tur); area((0, -2.4, 2.6), (0, .6, 1), 2, 200, '#c0c4ff'); cam = Cam(34)
    def f(t, D): cam.put(lerp((.1, -2.0, 1.45), (.05, -1.7, 1.45), ease(t / D)), (0, 1.0, 1.25), None, .003, t)
    return f
def s_billion():
    """The record goes on, for a billion years: toward the galaxy."""
    space(1.3, '#2a1450'); g, rec = voyager(); R = random.Random(5); gx = empty((0, 60, 24)); gx.rotation_euler = (1.15, .35, 0); dm = [mat('gs%d' % i, c, .5, emit=e) for i, (c, e) in enumerate((('#fff0d0', 7), ('#a8c8ff', 6), ('#ff9ad0', 5), ('#ffffff', 9)))]; S_ = [Copies(ball(.16, (0, 0, 0), m, seg=6)) for m in dm]
    for i in range(1500): a = R.random() ** .6 * 9; r = 1.5 + 2.1 * a; an = a * .72 + pi * (i % 2) + R.gauss(0, .17); S_[R.randrange(4)].add((r * math.cos(an) + R.gauss(0, .5), r * math.sin(an) + R.gauss(0, .5), R.gauss(0, .35)), 0, R.uniform(.4, 1.5), gx)
    nosh(ball((5, 5, 2.4), (0, 0, 0), soft('#ffe0b0', .95, 2.6), gx, seg=32)); nosh(ball((17, 17, 1.2), (0, 0, 0), soft('#6a6aff', .35, .8), gx, seg=40)); sun((math.radians(60), 0, math.radians(-35)), 3.0, '#ffe8d0', .01); area((1, -5, -1.5), (0, 0, 0), 3, 150, '#d8c8ff'); w = wave3(420, .016); gl = ball(.34, (0, 0, 0), soft(PINK, .42, 1.1), rec, seg=24); nosh(gl); cam = Cam(35)
    def f(t, D):
        k = ease(t / D); g.location = (.0, 10 * k, .9 * k); g.rotation_euler = (-.10, .12, .25 + .12 * t); gx.rotation_euler.z = .06 * t; bpy.context.view_layer.update(); o = rec.matrix_world.translation.copy(); b = beatk(t / .8 + .2); gl.scale = (.5 + .9 * b,) * 3; w(lambda s: (o.x + .9 * math.sin(s * 2.6) * s, o.y - .15 - (3.4 + 9 * k) * s, o.z - 1.35 * s * (1 - .3 * s) + (.42 + .2 * k) * ecg(s * 4 - t / .8 - .15) * min(1, 6 * s))); cam.put((.2, -4.6, .9), (0, 5, lerp(.9, 2.1, k)), None, .01, t)
    return f
def s_call():
    """So make the phone call."""
    nightroom('#5a4a8a'); p = person(face='happy', skin='#8a5636', hair='#1c120e', shirt='#ffb81e', pants='#3f5f9a', shoes='#ffffff', style='curly', hood=True, scale=.9, head=1.3); lids(p); stand(p); g = empty(); box((.085, .012, .165), (0, 0, 0), mat('mph', '#16181e', .2, coat=.8), parent=g, bevel=.012); box((.076, .004, .15), (0, .008, 0), mat('mps', '#4ae08a', .3, emit=1.6), parent=g, bevel=.006); l = pt((0, -.35, 1.25), 1.5, '#6affa0', .05); hs = [heart(.09, None, PINK, 1.6)[0] for _ in range(6)]; area((-1.6, -2.4, 2.8), (0, .3, 1.1), 1.6, 110, '#ffe8d0'); area((1.8, -1.2, 1.8), (0, .2, 1), 1, 30, '#b8a0ff'); cam = Cam(38)
    def f(t, D): put(p, 0, .3, pi); k = ease((t - .55) / .3); hold(p, 0, g, lerp(1.15, 2.05, k), lerp(.55, 1.85, k), lerp(-.25, -.02, k), 0, 0, .0, -.33); arm(p, 1, .25 + .7 * k, .1 - .2 * k, .4 + 1.0 * k); p['head'].rotation_euler = (.20 * (1 - k), .14 * k * math.sin(t * 4), .1 * k); blink_p(p, t, (.4, 1.2)); l.data.energy = 1.5 * (1 - k); [(setattr(o, 'location', (.24 + .16 * math.sin(i * 2 + t * 3), .1, 1.35 + .8 * ((t * .7 + i / 6) % 1))), setattr(o, 'scale', (k * math.sin(pi * ((t * .7 + i / 6) % 1)) + .001,) * 3)) for i, o in enumerate(hs)]; cam.put(lerp((.15, -2.0, 1.4), (0, -1.75, 1.36), ease(t / D)), (.02, .2, 1.24), None, .003, t)
    return f
def s_cta():
    """Stories worth sending: the alien dances, and waves back."""
    planet_(); g, pl, a = deck(); g.scale = (.50,) * 3; g.location = (.62, .15, .02); g.rotation_euler.z = -.3; A = alien(); B = [alien(), alien()]; B[0]['root'].scale = B[1]['root'].scale = (.55,) * 3; N = [note(.9, None, c, i % 2 == 0) for i, c in enumerate(('#ffe27a', '#ff8ab0', '#8ad8ff', '#a8f09a', '#ffb05a'))]; h, hm = heart(.34); cam = Cam(36)
    def f(t, D):
        pl.rotation_euler.z = -t * 3.5; a.rotation_euler.z = -.42
        for i, (q, x, y) in enumerate(((A, -.12, .25), (B[0], -.72, .0), (B[1], .30, -.42))): w = t * 2 * pi * 1.0 + i * .6; q['root'].location = (x, y, .10 * abs(math.sin(w))); q['body'].rotation_euler.y = .13 * math.sin(w); q['body'].scale = (1, 1, 1 - .06 * abs(math.cos(w))); q['head'].rotation_euler = (0, .16 * math.sin(w + .5), .15 * math.sin(t * 2)); [setattr(r, 'rotation_euler', (-.9 - .5 * math.sin(w + j * pi), 0, 0)) for j, r in enumerate(q['arms'])]; ablink(q, t, (.9 + i * .3, 2.6 + i * .2))
        [(setattr(o, 'location', (.62 + .45 * math.sin(i * 2 + t * 1.5), .3, .45 + 1.4 * ((t * .45 + i / 5) % 1))), setattr(o, 'scale', (math.sin(pi * ((t * .45 + i / 5) % 1)) + .001,) * 3)) for i, o in enumerate(N)]; u = ease((t - 1.7) / .25); b = beatk(t / .8); h.location = (-.12, .1, 1.72); h.scale = (u * (1 + .22 * b + .3 * math.sin(pi * u)) + .001,) * 3; em(hm, 1 + b); cam.put(lerp((.3, -3.3, 1.0), (0, -3.0, .95), ease(t / D)), (.0, .2, .92), None, .004, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
