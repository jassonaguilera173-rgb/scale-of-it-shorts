"""Episode: A Ghost Pirate Lost His Treasure. The Island Moved. (made up, on a true fact).  Usage: python pirate.py SHOT OUT_DIR [first] [last] [step] [--draft]
People face +Y at yaw 0, so yaw pi looks at the camera. The sea is behind (+Y)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from frog import clear
from island import palm as _palm
FPS = 24
def palm(*a): g = _palm(*a); g.location = (0, 0, 0); return g
SHOTS = {'holes': 2.65, 'seventy': 2.45, 'careful': 1.75, 'bury': 3.8, 'stars': 2.35, 'dies': 1.3, 'annoying': .8, 'back': 1.65, 'dig': 1.2, 'nothing': 1.6, 'kid': 2.5, 'sir': 1.9, 'plate': 3.05, 'slide': 3.0, 'nails': 3.05, 'adds': 2.1, 'look': 2.3, 'walk': 2.8, 'clunk': .95, 'split': 1.85, 'cta': 3.35}
FAST = {'holes', 'dig', 'dies', 'clunk', 'nothing'}
def put(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw; return p

# ---------- cast ----------
def tricorn(h):
    m = mat('hatm', '#2a2430', .8, sheen=.4); g = empty((0, -.01, .245), h, 'tri'); lathe([(0, .16), (.08, .155), (.14, .11), (.155, .0)], m, parent=g, seg=40); n = 72; V = []; rs = (.145, .20, .25, .29, .31)
    for r in rs:
        for i in range(n): a = 2 * pi * i / n; c = .5 + .5 * math.cos(3 * (a - pi / 2)); k = (r - .145) / .165; f = 1 - c; V.append((r * math.cos(a) * (1 - .38 * k * f), r * math.sin(a) * (1 - .38 * k * f), .005 + .20 * k * f + .02 * k))
    me = bpy.data.meshes.new('brim'); me.from_pydata(V, [], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(4) for i in range(n)]); me.materials.append(m); [setattr(q, 'use_smooth', True) for q in me.polygons]; o = bpy.data.objects.new('brim', me); bpy.context.collection.objects.link(o); o.parent = g; tube([tuple(v) for v in V[-n:]] + [tuple(V[-n])], .009, mat('trim', '#ffc83a', .35, .4, emit=.1), g); w = mat('skul', '#fff8ec', .5, emit=.2); ball((.040, .016, .036), (0, .170, .085), w, g, seg=20); box((.036, .02, .022), (0, .170, .052), w, parent=g, bevel=.005); [ball((.010, .008, .012), (q * .014, .186, .084), mat('skh', '#1a1420', .8), g, seg=10) for q in (1, -1)]; g.rotation_euler.x = -.04; return g
def bones(face='happy', ghost=True):
    """Captain Bones: red coat, black beard, tricorn. As a ghost he is see-through and has no feet."""
    p = person(face=face, skin='#e8b48a', hair='#1c1614', shirt='#f4ecdc', pants='#3a3444', shoes='#1a1410', style='long', scale=1.0, head=1.30); lids(p); stand(p); beard(p['head'], '#1c1614', .9); tricorn(p['head']); ct = mat('coat', '#b8282e', .75, sheen=.5); gd = mat('trim', '#ffc83a', .35, .4, emit=.1)
    for q in (1, -1):
        b = blob([((q * .125, .0, .05), (.085, .135, .17)), ((q * .125, .0, .30), (.085, .130, .22)), ((q * .13, -.01, -.16), (.10, .135, .16)), ((q * .06, -.09, .1), (.12, .05, .36))], .013, 5, 'coatb'); b.data.materials.append(ct); b.parent = p['body']; [ball((.014, .010, .014), (q * .062, .128, z), gd, p['body'], seg=12) for z in (.38, .27, .16, .05)]
        for e in (p['arms'][0 if q > 0 else 1],): tube([(0, 0, .02), (q * .025, 0, -.13), (q * .03, 0, -.27)], .066, ct, e, [1.1, 1, .95])
        e = p['elbows'][0 if q > 0 else 1]; tube([(0, 0, .02), (0, 0, -.12), (0, 0, -.19)], .056, ct, e, [1.05, 1, 1.25]); _torus(.062, .012, (0, 0, -.19), gd, e)
    if ghost:
        [[bpy.data.objects.remove(o) for o in list(l.children_recursive)] for l in p['legs']]; sk = mat('pants', '#3a3444', .9); t = lathe([(.0, .02), (.15, .02), (.165, -.10), (.15, -.28), (.11, -.46), (.06, -.62), (.0, -.74)], sk, parent=p['body'], seg=40); t.name = 'tail'; p['tail'] = t; p['rest'] = [v.co.copy() for v in t.data.vertices]; C = {}
        for o in p['root'].children_recursive:
            if o.type not in ('MESH', 'CURVE') or o in p['lids']: continue
            for i, m in enumerate(o.data.materials):
                n = m.name.split('.')[0]
                if n in ('skin', 'shirt', 'pants', 'belt', 'hair', 'beard', 'coat', 'hatm', 'trim'):
                    if n not in C: b = m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value; d = {'hair': '#3a5a78', 'beard': '#3a5a78', 'hatm': '#3f5f88', 'pants': '#5a90b0'}.get(n); c = rgb(d) if d else tuple(b); C[n] = clear('#ffffff', .40, .92, .55); k = tuple(x * .55 + y * .45 for x, y in zip(c, rgb('#9fe8ff'))); [setattr(nd.inputs[0], 'default_value', k) for nd in C[n].node_tree.nodes if nd.type in ('BSDF_DIFFUSE', 'EMISSION')]
                    o.data.materials[i] = C[n]
        for l in p['lids']: l.data.materials.clear(); l.data.materials.append(mat('glid', '#c8d8d8', .6, emit=.3))
        p['glow'] = pt((0, 0, .3), 1.5, '#7ae8ff', .3, p['body'])
    return p
def haunt(p, t, x, y, yaw=pi, z=.12):
    """Ghost float with a waving tail."""
    put(p, x, y, yaw, z + .05 * math.sin(t * 2.6)); me = p['tail'].data
    for v, r in zip(me.vertices, p['rest']): k = max(0, -r.z) / .74; v.co = (r.x + .16 * k * k * math.sin(t * 4 - k * 3), r.y - .22 * k * k + .06 * k * math.sin(t * 3 - k * 3), r.z)
    me.update()
def kid(face='happy'): p = person(face=face, skin='#a86a44', hair='#1c120e', shirt='#ffd23a', pants='#2a9a9a', shoes='#ff6a3a', style='short', cap='#ff6a3a', scale=.68, head=1.45); lids(p); stand(p); return p
def detector(): g = empty(name='det'); m = mat('dtm', '#3a404a', .35, .4); tube([(0, 0, .10), (0, .25, -.18), (0, .55, -.52)], .014, m, g); box((.05, .12, .05), (0, .08, .06), mat('dtb', '#ff8a2e', .4, coat=.4), parent=g, bevel=.01); _torus(.13, .020, (0, .62, -.56), mat('dtb', '#ff8a2e', .4, coat=.4), g); cyl(.03, .02, (0, .62, -.56), m, parent=g); l = ball(.014, (0, .05, .09), mat('dtl', '#4aff7a', .3, emit=3), g, seg=10); return g
def shovel(parent=None): g = empty(parent=parent, name='shov'); wd, ir = mat('shw', '#9a6a3a', .6), mat('shi', '#8a929c', .35, .8); tube([(0, 0, .45), (0, 0, -.45)], .016, wd, g); tube([(-.06, 0, .47), (.06, 0, .47)], .018, wd, g); o = blob([((0, .0, -.56), (.10, .012, .12)), ((0, .0, -.64), (.065, .012, .08))], .008, 3, 'bld'); o.data.materials.append(ir); o.parent = g; return g
def chest(loc=(0, 0, 0), s=1.0, parent=None, full=True):
    """Treasure chest facing -Y. Returns root, lid hinge (rotate x negative to open)."""
    g = empty(loc, parent); g.scale = (s,) * 3; wd = mat('chw', '#8a4f24', .55, coat=.2, bump=.5, bump_scale=8, vary=.2); gd = mat('chg', '#ffc22e', .3, .5, emit=.15); [box(a, b, wd, parent=g, bevel=.01) for a, b in (((.72, .03, .36), (0, -.22, .18)), ((.72, .03, .36), (0, .22, .18)), ((.03, .44, .36), (.345, 0, .18)), ((.03, .44, .36), (-.345, 0, .18)), ((.70, .44, .03), (0, 0, .015)))]; [box((.05, .48, .37), (x, 0, .183), gd, parent=g, bevel=.006) for x in ()]; [box((.05, .012, .37), (x, -.24, .183), gd, parent=g, bevel=.004) for x in (-.25, .25)]; l = empty((0, .22, .36), g); V = [(x, -.22 + .235 * math.cos(a), .005 + .17 * math.sin(a)) for x in (-.37, .37) for a in np.linspace(0, pi, 15)]; me = bpy.data.meshes.new('lid'); me.from_pydata(V, [], [(i, i + 1, 16 + i, 15 + i) for i in range(14)] + [tuple(range(15)), tuple(range(29, 14, -1))]); me.materials.append(wd); o = bpy.data.objects.new('lid', me); bpy.context.collection.objects.link(o); o.parent = l
    for x in (-.25, .25): tube([(x, -.22 + .243 * math.cos(a), .005 + .178 * math.sin(a)) for a in np.linspace(0, pi, 13)], .016, gd, l)
    box((.10, .03, .12), (0, -.245, .33), gd, parent=g, bevel=.01); ball((.014, .01, .018), (0, -.263, .33), mat('skh', '#1a1420', .8), g, seg=10)
    if full: R = random.Random(3); ball((.33, .20, .12), (0, 0, .28), gd, g, seg=32); C_ = Copies(coin()); [setattr(C_.add((R.uniform(-.29, .29), R.uniform(-.17, .17), .36 + .03 * R.random()), 0, 1, g), 'rotation_euler', (R.uniform(-.9, .9), R.uniform(-.9, .9), 0)) for _ in range(70)]; [ball(.03, (x, y, .41), mat('gem' + c, c, .08, coat=1, emit=.4), g, seg=8) for x, y, c in ((-.16, -.08, '#e0285a'), (.12, .05, '#2a8aff'), (.03, -.11, '#3ad07a'))]
    return g, l
def coin(r=.045): g = empty(name='coin'); m = mat('chg', '#ffc22e', .3, .5, emit=.15); cyl(r, .010, (0, 0, 0), m, parent=g); cyl(r * .72, .013, (0, 0, 0), mat('chg2', '#ffd868', .3, .5, emit=.15), parent=g); return g

# ---------- places ----------
def sandm(): return mat('psand', '#ecd09a', .95, bump=.6, bump_scale=14, vary=.08)
def dent(H, x, y):
    z = .04 * math.sin(x * .9) * math.cos(y * .7)
    for a, b, r, d in H:
        q = math.hypot(x - a, y - b) / r
        if q < 2.2: z += -d * (1 - _ss(.55, 1.0, q)) + .22 * d * math.exp(-((q - 1.25) / .28) ** 2)
    return z
def beach(H=(), x=(-7, 7), y=(-4, 9), n=(190, 170), mood='day', palms=True):
    """Hawaiian beach with holes H = [(x, y, radius, depth)]."""
    if mood == 'day': sky('#2f86e8', '#9ad4ff', '#f0faff', 1.0); sun((math.radians(46), math.radians(-24), math.radians(-28)), 4.4, '#fff0d0', .02)
    elif mood == 'dusk': sky('#4a5ac0', '#ff9a6a', '#ffd88a', .85); sun((math.radians(68), 0, math.radians(-38)), 3.8, '#ffc07a', .03); area((1.5, -3, 2), (0, 0, .8), 2, 40, '#ffd8b0')
    else: stars(k=1.5, glow='#2a4a8a', base='#0a1434'); sun((math.radians(40), math.radians(-20), math.radians(-25)), 1.5, '#b8ccff', .03); area((1.5, -3, 2), (0, 0, .8), 2, 120, '#c8d8ff')
    s = surface(lambda a, b: dent(H, a, b) - .14 * max(0, b - 6.5), np.linspace(*x, n[0]), np.linspace(*y, n[1]), sandm()); nm = mood == 'night'; w = mat('psea', {'day': '#12a8c8', 'dusk': '#3a7ab0', 'night': '#123a6a'}[mood], .10, coat=.7, bump=.4, bump_scale=2, vary=.12); box((240, 120, .1), (0, 68, -.30), w); fo = mat('foam', '#ffffff', .8, emit=.1 if nm else .3); tube([(a, 8.0 + .25 * math.sin(a * 1.1) + .12 * math.sin(a * 2.7), -.24) for a in np.linspace(-20, 20, 70)], .09, fo).scale.z = 1
    gm = mat('pmtn', {'day': '#3f8f4a', 'dusk': '#4a6a5a', 'night': '#16303a'}[mood], .9, bump=1, bump_scale=.25, vary=.35); [surface(lambda u, v, c=c, h=h, r=r, k=k: -1 + h * max(0, 1 - math.hypot(u - c, (v - 60) * 1.2) / r) ** 1.1 * (1 + .25 * math.sin(math.atan2(v - 60, u - c) * 11 + k)), np.linspace(c - r, c + r, 90), np.linspace(40, 62, 30), gm) for c, h, r, k in ((-26, 17, 26, 0), (-4, 9, 15, 2))]
    if palms: P = [Copies(palm(5, 1)), Copies(palm(5, 2, '#5cae40'))]; [P[i % 2].add((a, b, -.05), r, k) for i, (a, b, r, k) in enumerate(((-3.0, 4.2, 2.8, .85), (3.4, 5.0, .3, 1.0), (-4.6, 6.4, 2.2, 1.0), (5.2, 3.2, .1, .8)))]
    return s
def clods(n=30, seed=3, col='#dcb87a'):
    R = random.Random(seed); m = mat('clod', col, .95); I = [(ball(R.uniform(.018, .05), (0, 0, -9), m, seg=8), R.uniform(-.6, .9), R.uniform(-.5, .3), R.uniform(1.6, 3.2), R.uniform(0, .12)) for _ in range(n)]
    def go(u, at, sx=1): [setattr(o, 'location', Vector(at) + Vector((sx * vx * (u - d), vy * (u - d), vz * (u - d) - 4.9 * (u - d) ** 2)) if 0 < u - d < 1.2 else (0, 0, -9)) for o, vx, vy, vz, d in I]
    return go
def digpose(p, sh, c):
    """Dig cycle: c 0..1, down then up and over the shoulder."""
    u = .5 - .5 * math.cos(2 * pi * c); [arm(p, j, lerp(.75, 1.75, u) + (.15 if j else 0), -.12, lerp(.35, .75, u)) for j in (0, 1)]; p['body'].rotation_euler.x = lerp(-.38, .05, u); sh.parent = p['body']; sh.location = (.0, lerp(.42, .36, u), lerp(-.02, .45, u)); sh.rotation_euler = (lerp(.25, -.5, u), lerp(.15, .9, u), 0); return u
HO = [(-.0, .3, .46, .5)] + [(R_.uniform(-4.6, 4.6), R_.uniform(-2.3, 6.0), .36, .34) for R_ in [random.Random(12)] for _ in range(400)]
def holes40():
    o = [HO[0]]
    for h in HO[1:]:
        if len(o) < 40 and all(math.hypot(h[0] - q[0], h[1] - q[1]) > .88 for q in o): o.append(h)
    return o
def s_holes():
    """Forty holes, and a ghost still digging."""
    H = holes40(); beach(H, (-5.5, 5.5), (-3.5, 8.5), (230, 250)); p = bones('sad'); sh = shovel(); go = clods(34); cam = Cam(30)
    def f(t, D): c = (t / .85) % 1; haunt(p, t, 0, .62, pi, -.02); digpose(p, sh, c); u = (c - .38) * .85; go(u, (0, .35, .25)); p['head'].rotation_euler = (-.1, .05 * math.sin(t * 7), .15 * math.sin(t * 2)); blink_p(p, t, (.8, 1.9)); e = ease(t / D); cam.put(lerp((.3, -3.6, 2.2), (.1, -5.6, 5.4), e), lerp((0, .6, .8), (0, 1.2, .1), e), None, .006, t)
    return f
def block(hole=-1.35, hw=.42, x0=-4.5, x1=4.5, parent=None):
    """Ground cut open: face at y = -.6, with a hole and layers."""
    L = ((0, .35, '#ecd09a'), (.35, .95, '#d0a464'), (.95, 1.8, '#a8743f'), (1.8, 4.5, '#7a5030'))
    for i, (a, b, c) in enumerate(L):
        m = mat('str%d' % i, c, .95, bump=.8, bump_scale=6, vary=.15); S = [(x0, hole - hw), (hole + hw, x1)] if b <= 1.0 and hw else [(x0, x1)]; [box((q - w, 4.2, b - a), ((w + q) / 2, 1.5, -(a + b) / 2), m, parent=parent) for w, q in S]
        if hw and b <= 1.0: box((hw * 2, 3.4, b - a), (hole, 1.92, -(a + b) / 2), mat('strd%d' % i, '#8a6a3e', .95), parent=parent)
    R = random.Random(5); rk = mat('strk', '#8a8478', .8, bump=.5, bump_scale=5); [ball((a, .07, a * .7), (R.uniform(x0, x1), -.60, -R.uniform(.5, 3.2)), rk, parent, seg=14) for a in [R.uniform(.05, .13) for _ in range(34)]]
def arrowline(a, b, z, y, m, r=.018): g = empty((0, y, z)); tube([(a, 0, 0), (b, 0, 0)], r, m, g); [cyl(.06, .14, (x, 0, 0), m, .002, g, (0, q * pi / 2, 0)) for x, q in ((a, -1), (b, 1))]; return g
def cutsky(): sky('#2f86e8', '#9ad4ff', '#f0faff', 1.0); sun((math.radians(46), math.radians(-24), math.radians(-28)), 4.0, '#fff0d0', .02); w = mat('psea', '#12a8c8', .10, coat=.7, bump=.4, bump_scale=2, vary=.12); box((160, 80, .1), (0, 44, -.25), w); area((0, -5, -.5), (0, 0, -1), 3, 130, '#fff0dc')
def s_seventy():
    """A cut through the beach: he is here, the gold is there."""
    cutsky(); block(-1.05); p = bones('sad'); sh = shovel(); go = clods(26); cav = ball((.52, .10, .40), (1.05, -.58, -1.12), mat('cav', '#3a2414', .95), seg=32); g, l = chest((1.05, -.60, -1.36), .95); nosh(ball(.62, (1.05, -.75, -1.05), soft('#ffd25a', .14, .6), seg=24)); pt((1.05, -1.3, -.9), 12, '#ffd88a', .1); ar = arrowline(-1.05, 1.05, .30, -.75, mat('arw', '#ff3a2e', .4, emit=.9)); tx = text('70 FEET', .36, (0, -.78, .52), mat('arw', '#ff3a2e', .4, emit=.9), depth=.02); P = [Copies(palm(5, 1)), Copies(palm(5, 2, '#5cae40'))]; [P[i % 2].add((a, b, -.02), r, k) for i, (a, b, r, k) in enumerate(((2.3, 2.2, .3, .75), (-2.4, 2.8, 2.8, .7)))]; cam = Cam(33)
    def f(t, D): c = (t / .85) % 1; haunt(p, t, -1.05, .15, pi, -.80); digpose(p, sh, c); go((c - .38) * .85, (-1.05, -.1, .05), -1); blink_p(p, t, (.9,)); k = ease((t - .75) / .5); ar.scale = (max(.001, k), 1, 1); ar.location.x = -1.05 * (1 - k); u = ease((t - 1.1) / .2); tx.scale = (max(.001, u * (1 + .3 * math.sin(pi * u))),) * 3; l.rotation_euler.x = -.9 * ease((t - 1.3) / .3); e = ease(t / 1.2); cam.put(lerp((-.95, -4.0, .8), (0, -6.7, .5), e), lerp((-.95, 0, .3), (0, 0, -.12), e), None, .004, t)
    return f
def pmap(parent=None):
    g = empty(parent=parent); pp = mat('pmp', '#ecd8a4', .85, vary=.15, bump=.3, bump_scale=10); n = 24; me = bpy.data.meshes.new('mp'); me.from_pydata([(x, y, .05 * math.sin(x * 3) * math.cos(y * 2) + .10 * max(0, abs(x) - .62) * 3) for y in np.linspace(-.55, .55, n) for x in np.linspace(-.8, .8, n)], [], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)]); me.materials.append(pp); [setattr(q, 'use_smooth', True) for q in me.polygons]; o = bpy.data.objects.new('mp', me); bpy.context.collection.objects.link(o); o.parent = g; Z = lambda x, y: .05 * math.sin(x * 3) * math.cos(y * 2) + .10 * max(0, abs(x) - .62) * 3 + .006; bk, rd = mat('mink', '#4a2e1a', .8), mat('mred', '#d0281e', .6); tube([((.42 + .06 * math.sin(3 * a) + .03 * math.sin(7 * a)) * math.cos(a) - .05, (.32 + .05 * math.cos(4 * a)) * math.sin(a), Z((.42) * math.cos(a), .32 * math.sin(a))) for a in np.linspace(0, 2 * pi, 60)], .008, bk, g); X = (.12, .02); [tube([(X[0] - .06, X[1] - .06 * q, Z(*X) + .004), (X[0] + .06, X[1] + .06 * q, Z(*X) + .004)], .013, rd, g) for q in (1, -1)]; S_ = ((-.62, .42), (.60, .44), (.62, -.40), (-.60, -.42))
    for a, b in S_: [tube([(a + .05 * math.cos(c), b + .05 * math.sin(c), Z(a, b) + .003), (a - .05 * math.cos(c), b - .05 * math.sin(c), Z(a, b) + .003)], .006, bk, g) for c in (0, pi / 4, pi / 2, 3 * pi / 4)]; [tube([(a + (X[0] - a) * (i + .15) / 9, b + (X[1] - b) * (i + .15) / 9, Z(a + (X[0] - a) * i / 9, b + (X[1] - b) * i / 9) + .004), (a + (X[0] - a) * (i + .6) / 9, b + (X[1] - b) * (i + .6) / 9, Z(a + (X[0] - a) * i / 9, b + (X[1] - b) * i / 9) + .004)], .005, rd, g) for i in range(1, 8)]
    for x, y in ((-.28, .10), (-.18, -.10), (.02, .18)): tube([(x, y - .04, Z(x, y)), (x, y + .03, Z(x, y))], .006, bk, g); [tube([(x, y + .03, Z(x, y)), (x + .035 * math.cos(c), y + .03 + .03 * math.sin(c), Z(x, y))], .005, bk, g) for c in (.3, 1.5, 2.8)]
    return g, Z
def sextant(parent=None):
    g = empty(parent=parent, name='sex'); m = mat('bras', '#e0a63a', .28, .6, emit=.08); tube([(0, 0, .10), (-.09, 0, -.08)], .009, m, g); tube([(0, 0, .10), (.09, 0, -.08)], .009, m, g); tube([(.20 * math.sin(a), 0, .10 - .20 * math.cos(a)) for a in np.linspace(-.5, .5, 12)], .011, m, g); tube([(0, 0, .10), (.03, -.01, -.10)], .007, m, g); cyl(.018, .12, (-.02, -.01, .05), m, parent=g, rot=(pi / 2, 0, 0)); ball(.016, (0, 0, .10), m, g, seg=12); return g
def s_careful():
    """The careful map: star lines, measurements, one red X."""
    sky('#2a1a10', '#4a2e1a', '#6a4426', .5); wd = mat('mtbl', '#6a3c20', .5, coat=.3, bump=.4, bump_scale=5, vary=.2); box((6, 6, .1), (0, 0, -.10), wd); g, Z = pmap(); sx = sextant(); sx.location = (-.52, -.42, .09); sx.rotation_euler = (pi / 2 - .05, 0, .5); sx.scale = (1.5,) * 3; lathe([(0, 0), (.045, 0), (.05, .10), (.02, .11), (0, .11)], mat('cndl', '#fff4dc', .5, sss=.5), (.66, .50, -.05), seg=24); fl = ball((.018, .018, .04), (.66, .50, .11), mat('flm', '#ffb040', .4, emit=14), seg=14); l = pt((.60, .42, .35), 9, '#ffb060', .05); area((-1.5, -1.8, 2.6), (0, 0, 0), 1.4, 46, '#ffd8a8'); cp = empty((.12, .02, .05)); m = mat('bras', '#e0a63a', .28, .6, emit=.08); L_ = [empty((0, 0, .5), cp) for _ in range(2)]; [cyl(.012, .5, (0, 0, -.25), m, .003, e, smooth=True).__setattr__('rotation_euler', (pi, 0, 0)) for e in L_]; ball(.03, (0, 0, .5), m, cp, seg=16); cam = Cam(36)
    def f(t, D): a = t * 2.4; cp.rotation_euler.z = a; L_[0].rotation_euler.y = -.0; L_[1].rotation_euler.y = .42; fl.scale = (1, 1, 1 + .2 * math.sin(t * 22)); l.data.energy = 9 + 1.5 * math.sin(t * 19); cam.put(lerp((.35, -1.5, 1.25), (.08, -1.05, 1.55), ease(t / D)), (.02, .02, 0), None, .002, t)
    return f

# ---------- three hundred years ago ----------
def galleon(loc, s=.5, yaw=.5): g = sailship(); g.location = loc; g.scale = (s,) * 3; g.rotation_euler.z = yaw; return g
def s_bury():
    """He buries his gold on a Hawaiian beach at sunset."""
    beach([(.28, -.25, .62, .55)], (-5.5, 5.5), (-3.5, 8.5), (170, 170), 'dusk'); S = galleon((4.5, 34, 0), .55, .6); p = bones('happy', False); sh = shovel(); g, l = chest((.28, -.25, .5), .95); go = clods(30); mound = ball((.56, .50, .01), (.28, -.25, .0), sandm(), seg=40); cam = Cam(32)
    def f(t, D):
        S.rotation_euler.x = .03 * math.sin(t * 1.5); k = ease((t - .35) / .5); g.location.z = lerp(.42, -.46, k); g.rotation_euler.y = .10 * math.sin(t * 9) * (1 - k); l.rotation_euler.x = -1.0 * (1 - ease(t / .3)); put(p, .28, .62, pi)
        if t < 1.0: [arm(p, j, 1.0, -.1, .35) for j in (0, 1)]; p['body'].rotation_euler.x = -.35 * k; sh.location = (0, 0, -9); sh.parent = None
        else: c = ((t - 1.0) / .7) % 1; digpose(p, sh, c); go((c - .3) * .7, (.28, .1, .35), -.7)
        m = ease((t - 1.3) / 2.0); mound.scale = (.2 + .8 * m, .2 + .8 * m, 1 + 15 * m); mound.location.z = lerp(-.5, .0, m); p['head'].rotation_euler = (.18, .05 * math.sin(t * 5), 0); blink_p(p, t, (.8, 2.2, 3.2)); e = ease(t / D); cam.put(lerp((.5, -3.0, 1.75), (.0, -3.9, 1.7), e), lerp((.2, .2, .65), (.1, .6, 1.0), e), None, .004, t)
    return f
STAR = ((-1.5, 9, 6.2), (.3, 9, 7.3), (1.9, 9, 6.0))
def starset():
    m = mat('bstar', '#fff4c8', .3, emit=9); O = []
    for s in STAR: g = empty(s); [nosh(ball((.30, .02, .035), (0, 0, 0), m, g, (0, a, 0), 12)) for a in (0, pi / 2)]; [nosh(ball((.16, .02, .03), (0, 0, 0), m, g, (0, a, 0), 12)) for a in (pi / 4, -pi / 4)]; O.append(g)
    return O
def s_stars():
    """He measures the exact spot by the stars."""
    beach((), mood='night', n=(70, 60)); O = starset(); p = bones('happy', False); sx = sextant(); ln = mat('sln', '#ffe27a', .4, emit=3); X = (0, -.35, .04); D_ = [[nosh(ball(.028, tuple(Vector(s).lerp(Vector(X), (i + .5) / 26)), ln, seg=8)) for i in range(26)] for s in STAR]; xm = mat('mred', '#ff3a2e', .6, emit=.8); xg = empty(X); [box((.62, .09, .03), (0, 0, 0), xm, (0, 0, a), xg, .01) for a in (pi / 4, -pi / 4)]; cam = Cam(29)
    def f(t, D): put(p, -.0, .35, pi); hold(p, 0, sx, 1.45, 1.05, -.30, 0, 0, .0, -.33); sx.scale = (1.4,) * 3; arm(p, 1, .6, .0, 1.3); p['head'].rotation_euler = (-.12, .05 * math.sin(t * 4), .12 * math.sin(t * 2)); blink_p(p, t, (1.0,)); [[setattr(o, 'scale', (max(.001, ease((t - .25 - .25 * j - i * .022) / .12)),) * 3) for i, o in enumerate(d)] for j, d in enumerate(D_)]; [setattr(o, 'scale', (1 + .2 * math.sin(t * 6 + i * 2),) * 3) for i, o in enumerate(O)]; u = ease((t - 1.35) / .2); xg.scale = (max(.001, u * (1 + .4 * math.sin(pi * u))),) * 3; cam.put(lerp((.2, -4.6, .9), (0, -5.4, 1.1), ease(t / D)), (0, 2, 2.15), None, .003, t)
    return f
def grave(parent=None): g = empty(parent=parent); st = mat('grv', '#a8aeb4', .85, bump=.7, bump_scale=10, vary=.15); b = blob([box((.58, .14, .62), (0, 0, .29), None), cyl(.29, .14, (0, 0, .60), None, rot=(pi / 2, 0, 0))], .012, 4, 'gs'); b.data.materials.clear(); b.data.materials.append(st); b.parent = g; d = mat('grd', '#4a5058', .9); text('CAPTAIN', .115, (0, -.078, .66), d, parent=g, depth=.004); text('BONES', .14, (0, -.078, .50), d, parent=g, depth=.004); text('OOPS', .09, (0, -.078, .34), d, parent=g, depth=.004); h = empty((0, 0, .68), g); tricorn(h); h.scale = (1.35,) * 3; h.rotation_euler = (0, .18, pi); h.location = (.04, 0, .60); return g, h
def s_dies():
    """Then he dies. The stone drops in, the hat lands on it."""
    beach((), mood='dusk', n=(70, 60)); g, h = grave(); g.scale = (1.25,) * 3; go = clods(26); fl = [ball((.05, .05, .012), (x, -.35 + .05 * (i % 2), .05), mat('pet' + c, c, .6), seg=12) for i, (x, c) in enumerate(((-.3, '#ff6a9a'), (-.15, '#ffd23a'), (.0, '#ff6a9a'), (.18, '#ffffff'), (.32, '#ffd23a')))]; cam = Cam(36)
    def f(t, D): u = max(0, min(1, (t - .05) / .28)); g.location = (0, .3, 2.6 * (1 - u * u)); g.rotation_euler.x = .05 * math.exp(-max(0, t - .33) * 7) * math.sin(t * 40); go(t - .33, (0, .2, .05)); v = max(0, min(1, (t - .45) / .32)); h.location = (.04, 0, .60 + 1.6 * (1 - v * v)); h.rotation_euler.y = .18 + 1.5 * (1 - v); cam.put(lerp((.15, -2.9, 1.0), (0, -2.6, .95), ease(t / D)), (0, .3, .78), None, .003 + .03 * math.exp(-abs(t - .33) * 8) * (t > .33), t * 4)
    return f
def s_annoying():
    """Annoying."""
    beach((), mood='dusk', n=(70, 60)); g, h = grave(); g.scale = (1.25,) * 3; g.location = (0, .3, 0); h.hide_render = True; [setattr(o, 'hide_render', True) for o in h.children_recursive]; p = bones('sad'); cam = Cam(36)
    def f(t, D): k = ease(t / .3); haunt(p, t, 0, .62, pi, lerp(-1.3, .42, k)); [arm(p, j, .78, -.38, 1.75, .9) for j in (0, 1)]; p['head'].rotation_euler = (0, .10, .22 * math.sin(t * 6)); blink_p(p, t, (.45,)); cam.put((.05, -2.7, 1.25), (0, .4, 1.12), None, .003, t)
    return f
def s_back():
    """The ghost is back, and checks the stars."""
    beach([(1.0, 1.8, .4, .35), (-1.2, 2.4, .4, .35)], mood='night', n=(120, 110)); O = starset(); p = bones('happy'); sx = sextant(); cam = Cam(31)
    def f(t, D): haunt(p, t, 0, .3, pi, .10); hold(p, 0, sx, 1.45, 1.05, -.30, 0, 0, 0, -.33); sx.scale = (1.4,) * 3; k = ease((t - .8) / .25); arm(p, 1, lerp(.4, 1.55, k), lerp(.1, .25, k), lerp(.5, .05, k)); p['head'].rotation_euler = (-.10 + .12 * k, 0, .25 * math.sin(t * 2.5) * (1 - k)); blink_p(p, t, (.7,)); [setattr(o, 'scale', (1 + .2 * math.sin(t * 6 + i * 2),) * 3) for i, o in enumerate(O)]; cam.put(lerp((.3, -3.6, 1.1), (0, -3.1, 1.2), ease(t / D)), (0, .6, 1.45), None, .003, t)
    return f
def s_dig():
    """He digs. Nothing."""
    beach([(0, .05, .52, .6), (1.6, 1.5, .4, .35), (-1.5, 1.9, .4, .35)], (-5.5, 5.5), (-3.5, 8.5), (170, 170)); p = bones('happy'); sh = shovel(); go = clods(50); cam = Cam(35)
    def f(t, D): c = (t / .6) % 1; haunt(p, t, 0, .55, pi, -.15); digpose(p, sh, c); go((c - .32) * .6, (0, .1, .25)); p['head'].rotation_euler = (.1, .06 * math.sin(t * 9), 0); cam.put(lerp((.35, -2.8, 1.5), (.1, -2.5, 1.35), ease(t / D)), (0, .3, .88), None, .006, t * 2)
    return f
def s_nothing():
    """Seen from the bottom of the empty hole."""
    sky('#2f86e8', '#9ad4ff', '#f0faff', 1.0); sun((math.radians(20), math.radians(-14), 0), 3.6, '#fff0d0', .02); m = mat('pitw', '#c89a5a', .95, bump=1, bump_scale=4, vary=.2); o = lathe([(.62, 0), (.60, .5), (.66, 1.0), (.72, 1.35), (.95, 1.48), (1.5, 1.46), (3, 1.4)], m, seg=72); [setattr(v, 'co', v.co * (1 + .06 * noise.noise(v.co * 3))) for v in o.data.vertices]; p = bones('sad'); pt((0, 0, .9), 5, '#a8e8ff', .2); cam = Cam(24)
    def f(t, D): k = ease(t / .3); p['root'].rotation_euler = (-1.12, 0, pi); p['root'].location = (0, 1.55 - .0, 1.35 + .25 * (1 - k)); p['root'].location = (.0, 1.52 + .35 * (1 - k), .80); p['head'].rotation_euler = (.20, .16 * math.sin(t * 2.6), .28 * math.sin(t * 3.4)); [arm(p, j, 1.15, .95 + .06 * math.sin(t * 5), .35) for j in (0, 1)]; blink_p(p, t, (.55, .75, 1.3)); cam.put((.0, -.05, .05), (.0, .13, 1.6), None, .004, t)
    return f
def s_kid():
    """A kid with a metal detector has been watching."""
    beach([(1.5, 2.2, .4, .35), (-1.7, 2.8, .4, .35), (.9, 3.9, .4, .35), (2.6, 3.3, .4, .35)], (-5.5, 5.5), (-3.5, 8.5), (150, 150)); k_ = kid(); d = detector(); p = bones('sad'); sh = shovel(); go = clods(22); pc = empty(); pm = mat('pop', '#ff5a8a', .3, coat=.5, sss=.3); blob_ = blob([((0, 0, .09), (.035, .018, .04)), ((0, 0, .15), (.035, .018, .04))], .005, 4, 'pops'); blob_.data.materials.append(pm); blob_.parent = pc; box((.014, .006, .09), (0, 0, .02), mat('stk', '#e8d0a0', .7), parent=pc); cam = Cam(34)
    def f(t, D):
        put(k_, .18, .2, pi + .05); hold(k_, 1, d, .55, .55, .05, 0, 0, .02, -.26); d.rotation_euler.z = 0; u = .5 + .5 * math.sin(t * 5); hold(k_, 0, pc, lerp(1.0, 1.12, u), lerp(1.55, 1.75, u), -.45, 0, 0, .0, -.30); pc.scale = (1.3,) * 3; lk = ease((t - .35) / .3) * (1 - ease((t - 1.6) / .3)); k_['head'].rotation_euler = (0, .08 * math.sin(t * 3), .65 * lk); blink_p(k_, t, (.3, 1.5, 2.1)); c = (t / .8) % 1; haunt(p, t, -1.15, 3.4, pi - .2, 0); digpose(p, sh, c); go((c - .38) * .8, (-1.15, 3.1, .2)); cam.put(lerp((.3, -2.3, 1.15), (.1, -2.7, 1.2), ease(t / D)), lerp((.15, .3, .95), (0, .5, .95), ease(t / D)), None, .004, t)
    return f
def s_sir():
    """Sir? The island moved."""
    beach([(-.55, .5, .46, .5), (1.6, 2.6, .4, .35), (-2.0, 2.8, .4, .35)], (-5.5, 5.5), (-3.5, 8.5), (150, 150)); k_ = kid(); p = bones('wow'); sh = shovel(); cam = Cam(34)
    def f(t, D): put(k_, .48, .35, pi - .75); w = .05 * math.sin(t * 9); arm(k_, 1, 1.5 + w, .35, .15); arm(k_, 0, .15, .1, .3); k_['head'].rotation_euler = (-.14, 0, -.1); blink_p(k_, t, (.5, 1.5)); u = ease((t - .55) / .25); haunt(p, t, -.42, .78, pi + lerp(.1, .55, u), -.02 + .10 * u); [arm(p, j, lerp(.9, .55, u), lerp(-.1, .4, u), lerp(.5, 1.3, u)) for j in (0, 1)]; p['head'].rotation_euler = (.10 * u, .14 * math.sin(t * 2), .25 * u); blink_p(p, t, (.45, 1.05, 1.2)); sh.location = (-.95, .55, .42); sh.rotation_euler = (.1, -.22, .2); cam.put(lerp((.2, -2.9, 1.3), (.05, -2.5, 1.28), ease(t / D)), (.0, .5, 1.08), None, .004, t)
    return f

# ---------- the plate ----------
def earthcut():
    """Sea, island, plate and hot mantle in a cut-open block; everything on the plate hangs from the returned root."""
    sky('#2a6ad0', '#8ac8ff', '#e8f6ff', .9); sun((math.radians(44), math.radians(-24), math.radians(-28)), 4.0, '#fff0d0', .02); area((1, -7, 0), (0, 0, -1), 4, 260, '#fff0dc'); g = empty(); m = mat('mant', '#ff5a1a', .6, emit=1.5, vary=.5, bump_scale=1.1); box((20, 4.4, 3.2), (0, 2, -3.6), m); mg = [tube([(x, -.22, -4.6), (x + .5, -.24, -3.4), (x - .2, -.22, -2.5)], .09, mat('mant2', '#ffc04a', .5, emit=3)) for x in (-2.5, -.6, 1.2, 2.8)]; pl = mat('plt', '#6a5a50', .9, bump=1, bump_scale=3, vary=.3); p2 = mat('plt2', '#8a7462', .9, bump=1, bump_scale=3, vary=.25); box((26, 4.4, .75), (0, 2, -1.63), pl, parent=g); box((26, 4.42, .34), (0, 2, -1.10), p2, parent=g); R = random.Random(3); ck = mat('crk', '#3a2e28', .95); [tube([(x, -.215, -.95), (x + .07, -.215, -1.3), (x - .05, -.215, -1.9)], .016, ck, g) for x in np.arange(-11, 11, 1.7)]
    sea = clear('#2a9ae0', .55, .8, .2); box((26, 4.4, .95), (0, 2, -.46), sea); rk = mat('irk', '#7a5a40', .9, bump=1, bump_scale=3, vary=.25); lathe([(0, .0), (.9, -.02), (1.5, -.35), (2.1, -.95), (0, -.95)], rk, (0, 1.9, .03), g, 64); sd = ball((1.25, 1.1, .16), (0, 1.9, .05), sandm(), g, seg=48); gm = mat('ign', '#4a9a44', .9, bump=1, bump_scale=3, vary=.3); v = lathe([(0, .62), (.12, .70), (.2, .68), (.5, .30), (.95, .05), (0, .0)], gm, (.15, 2.2, .08), g, 48); P = [Copies(palm(5, 1)), Copies(palm(5, 2, '#5cae40'))]; [P[i % 2].add((a, b, .14), r, k, g) for i, (a, b, r, k) in enumerate(((-.75, 1.5, 2.8, .19), (.85, 1.5, .3, .20), (-.45, 2.3, 2, .20), (.75, 2.2, 0, .18), (-.95, 1.9, 2.5, .15)))]; return g, mg
def bigarrow(loc, s=1, col='#ffe02e'): g = empty(loc); m = mat('bga' + col, col, .4, emit=.8); box((1.0, .05, .20), (.25, 0, 0), m, parent=g, bevel=.01); me = bpy.data.meshes.new('ah'); me.from_pydata([(-.25, -.025, .28), (-.25, -.025, -.28), (-.68, -.025, 0), (-.25, .025, .28), (-.25, .025, -.28), (-.68, .025, 0)], [], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (2, 1, 4, 5), (1, 0, 3, 4)]); me.materials.append(m); o = bpy.data.objects.new('ah', me); bpy.context.collection.objects.link(o); o.parent = g; g.scale = (s,) * 3; return g
def s_plate():
    """Hawaii rides on a giant plate of rock."""
    g, mg = earthcut(); p, k_ = bones('wow'), kid('happy'); [setattr(q['root'], 'scale', (s,) * 3) for q, s in ((p, .34), (k_, .24))]; [setattr(q['root'], 'parent', g) for q in (p, k_)]; A = bigarrow((1.2, -.35, -1.45), 1.0); cam = Cam(33)
    def f(t, D): g.location.x = .55 - .36 * t; haunt(p, t, -.22, .95, pi, .22); put(k_, .24, .92, pi, .20); [arm(p, j, 1.2 + .2 * math.sin(t * 8 + j), .5, .5) for j in (0, 1)]; arm(k_, 0, 2.6, -.4 + .2 * math.sin(t * 8), .1); A.location.x = 1.1 - .36 * t; u = ease((t - 1.4) / .2); A.scale = (max(.001, u * (1 + .3 * math.sin(pi * u))),) * 3; [setattr(o.location, 'x', .25 * math.sin(t * 1.3 + i)) for i, o in enumerate(mg)]; e = ease(t / 1.6); cam.put(lerp((.3, -3.0, 1.2), (0, -7.6, .9), e), lerp((.45, 1.2, .55), (0, 1, -.75), e), None, .004, t)
    return f
def s_slide():
    """A few inches every year, against a ruler that stays put."""
    g, mg = earthcut(); rl = empty((0, -.34, -.60)); box((3.4, .03, .46), (0, 0, 0), mat('rulr', '#ffd23a', .5), parent=rl, bevel=.008); ik = mat('ink', '#22242c', .6); [box((.016, .01, .18 if i % 2 == 0 else .10), (-1.5 + .25 * i, -.018, .13 if i % 2 == 0 else .17), ik, parent=rl) for i in range(13)]; [text(str(6 - i), .15, (-1.5 + .5 * i, -.02, -.10), ik, parent=rl, depth=.003) for i in range(7)]; text('INCHES', .085, (1.30, -.02, -.19), ik, parent=rl, depth=.003); fg = empty((0, -.40, -.34), g); cyl(.018, .74, (0, 0, .36), mat('bst', '#ffffff', .5), parent=fg); cyl(.05, .12, (0, 0, -.02), mat('mred', '#ff3a2e', .6, emit=.4), .002, fg, (pi, 0, 0)); box((.40, .012, .24), (.20, 0, .60), mat('mred', '#ff3a2e', .6, emit=.4), parent=fg); yr = text('1 YEAR', .085, (.21, -.01, .575), mat('bst', '#ffffff', .5), parent=fg, depth=.002); cam = Cam(36)
    def f(t, D): k = ease((t - .2) / 2.2); g.location.x = 1.5 - 1.5 * k; cam.put(lerp((.5, -4.6, .9), (0, -4.3, .75), ease(t / D)), lerp((.4, 1, .05), (.1, 1, -.02), ease(t / D)), None, .003, t)
    return f
def hand_(m, nm, L=5):
    """Big cartoon hand seen from the back, fingers up. Returns root, nails."""
    g = empty(); b = blob([((0, 0, 0), (.42, .17, .42)), ((0, 0, -.35), (.30, .16, .35)), ((0, .0, .25), (.40, .15, .2))], .03, 6, 'palm_'); b.data.materials.append(m); b.parent = g; N = []
    for x, h, r, a in ((-.33, .62, .100, .16), (-.11, .80, .108, .05), (.12, .76, .108, -.05), (.34, .58, .095, -.17), (-.56, .05, .115, .75)):
        e = empty((x * .92, -.01, .28 if h > .1 else -.05), g); e.rotation_euler.y = -a; l = h if h > .1 else .50; tube([(0, 0, -.1), (0, -.02, l * .5), (0, 0, l)], r, m, e, [1.08, 1, .92]); ball(r * .92, (0, 0, l), m, e, seg=24); n = empty((0, -r * .72, l - .03), e); o = blob([((0, 0, .03), (r * .66, .025, .10)), ((0, .0, .09), (r * .62, .02, .07))], .010, 3, 'nail'); o.data.materials.append(nm); o.parent = n; N.append(n)
    return g, N
def s_nails():
    """About as fast as your fingernails grow."""
    sky('#3a8ae0', '#a8d8ff', '#f4faff', .7); box((9, .1, 9), (0, 2.5, 0), mat('hbg', '#2fb0b0', .9)); m, nm = mat('hsk', '#d89a70', .5, sss=.25), mat('hnl', '#ffe0d8', .2, coat=.7); g, N = hand_(m, nm); cu = lathe([(.34, -.55), (.40, -.60), (.42, -1.6), (.0, -1.6)], mat('hsl', '#ffd23a', .85, sheen=.4), parent=g, seg=40); cu.scale.y = .62; cf = mat('cflg', '#ffffff', .6); area((-2.2, -3, 2.6), (0, 0, .2), 1.8, 190, '#fff0dc'); area((2.4, -2, 0), (0, 0, .2), 1.2, 60, '#dcf0ff'); cal = empty((.0, 1.6, 1.52)); cam = Cam(36)
    def f(t, D): k = ease((t - .5) / 2.2); g.rotation_euler = (0, .05 * math.sin(t * 2), .18 * math.sin(t * 1.3)); g.location.z = -.25; [setattr(n, 'scale', (1, 1, 1 + 2.6 * k * (1 + .12 * math.sin(i * 2)))) for i, n in enumerate(N)]; cam.put(lerp((.2, -4.0, .5), (0, -3.5, .65), ease(t / D)), (0, 0, lerp(.28, .42, ease(t / D))), None, .003, t)
    return f
def s_adds():
    """Three hundred years in two seconds: the star stays, the gold slides away."""
    cutsky(); g = empty(); block(0, 0, -9, 9, g); cav = ball((.52, .10, .40), (0, -.58, -1.12), mat('cav', '#3a2414', .95), g, seg=32); c, l = chest((0, -.60, -1.36), .95, g); nosh(ball(.62, (0, -.75, -1.05), soft('#ffd25a', .14, .6), g, seg=24)); pt((0, -1.3, -.9), 12, '#ffd88a', .1, g); P = [Copies(palm(5, 1)), Copies(palm(5, 2, '#5cae40'))]; [P[i % 2].add((a, b, -.02), r, k, g) for i, (a, b, r, k) in enumerate(((1.6, 1.6, .3, .62), (-1.7, 2.2, 2.8, .6), (4.0, 1.9, .5, .6), (-4.4, 1.8, 2.8, .66)))]; bm = mat('bmm', '#ffe27a', .4, emit=2.2); st = empty((1.2, -.5, 2.35)); [nosh(ball((.34, .03, .05), (0, 0, 0), mat('bstar', '#fff4c8', .3, emit=6), st, (0, a, 0), 14)) for a in (0, pi / 2, pi / 4, -pi / 4)]; D_ = [nosh(ball(.035, (1.2, -.66, 2.1 - .17 * i), bm, seg=10)) for i in range(13)]; xg = empty((1.2, -.66, .03)); [box((.46, .06, .07), (0, 0, 0), mat('mred', '#ff3a2e', .6, emit=.8), (0, a, 0), xg, .01) for a in (pi / 4, -pi / 4)]; cam = Cam(34)
    def f(t, D): k = ease((t - .15) / 1.6); g.location.x = 1.2 - 2.4 * k; st.scale = (1 + .15 * math.sin(t * 8),) * 3; [setattr(o.scale, 'x', 1) for o in D_]; cam.put(lerp((.1, -6.4, .8), (0, -6.2, .7), ease(t / D)), (0, 0, .22), None, .003, t)
    return f
def s_look():
    """The ghost looks at his fingernails."""
    beach([(1.5, 2.6, .4, .35), (-1.7, 2.8, .4, .35)], (-5.5, 5.5), (-3.5, 8.5), (130, 130)); p = bones('sad'); k_ = kid(); nm = mat('gnl', '#f4ffff', .3, emit=.9); [[ball((.010, .008, .034), (-q * .02 + .016 * j, .034, -.315), nm, p['elbows'][i], seg=12) for j in (-1, 0, 1, 2)] for i, q in ((0, 1), (1, -1))]; cam = Cam(40)
    def f(t, D): haunt(p, t, -.05, .25, pi, .0); k = ease((t - .15) / .3); [arm(p, j, 1.15 * k + .1, -.12 * k, 1.35 * k + .2, .25) for j in (0, 1)]; sw = ease((t - 1.0) / .2) - ease((t - 1.6) / .2); p['head'].rotation_euler = (.26 * k * (1 - ease((t - 1.75) / .25)), .05 * math.sin(t * 2), .24 * math.sin(t * 3.2) * (t < 1.7)); blink_p(p, t, (.7, 1.3, 1.85, 2.0)); put(k_, .78, .95, pi + .35); k_['head'].rotation_euler.z = .35; blink_p(k_, t, (1.1,)); cam.put(lerp((.15, -2.1, 1.4), (0, -1.75, 1.42), ease(t / D)), (.02, .3, 1.28), None, .003, t)
    return f
def s_walk():
    """Seventy feet northwest, sweeping the detector."""
    beach([(1.9, .9, .4, .35), (2.6, 2.2, .4, .35), (1.3, 2.4, .4, .35), (3.3, 1.0, .4, .35)], (-6.5, 5.5), (-3.5, 8.5), (150, 140)); k_ = kid(); d = detector(); p = bones('happy'); st = mat('fst', '#c8a468', .95); F_ = [ball((.05, .085, .012), (1.35 - .30 * i, .35 + .10 * (i % 2), .02), st, rot=(0, 0, pi / 2), seg=12) for i in range(11)]; R_ = [nosh(_torus(.16, .010, (0, 0, -9), mat('rng2', '#4aff7a', .4, emit=3))) for _ in range(3)]; sg = empty((-1.9, 1.6, 0)); cyl(.03, 1.3, (0, 0, .65), mat('bst2', '#8a5a34', .7), parent=sg); box((.62, .04, .26), (0, -.03, 1.15), mat('sgb', '#a86a3a', .7, bump=.3, bump_scale=8), (0, .06, 0), sg, .01); text('NW', .17, (.05, -.06, 1.09), mat('bst', '#ffffff', .5), parent=sg, depth=.004); cam = Cam(32)
    def f(t, D):
        v = min(t, 2.35); x = 1.25 - 1.05 * v; z = walk(k_, v if t < 2.35 else 0, 2.1, .5); put(k_, x, .2, pi / 2 + .35, z); hold(k_, 0, d, .75, .45, .15, 0, 0, .02, -.26); d.rotation_euler.z = .55 * math.sin(t * 5); k_['head'].rotation_euler = (.15, 0, 0); blink_p(k_, t, (.8, 1.9)); haunt(p, t, x + 1.15, .85, pi / 2 + .5, .0); [arm(p, j, 1.1 + .15 * math.sin(t * 5 + j), -.1, 1.2) for j in (0, 1)]; [setattr(o, 'location', (o.location.x, o.location.y, .02 if o.location.x > x + .1 else -.3)) for o in F_]
        for i, o in enumerate(R_): u = (t * 2.2 + i / 3) % 1; q = .6 + 1.5 * u; o.location = (x - .52, .02, .06) if t > 1.6 else (0, 0, -9); o.scale = (q, q, 1 - u)
        cam.put((x * .55 + .35, lerp(-3.7, -3.1, ease(t / D)), 1.55), (x * .55 + .1, .4, .85), None, .004, t)
    return f
def s_clunk():
    """Clunk."""
    beach([(0, -.1, .75, .62)], (-3.5, 3.5), (-3.0, 6.0), (150, 170)); g, l = chest((0, -.12, -.62), 1.0); gl = nosh(ball(.55, (0, -.2, .0), soft('#ffd25a', .22, .8), seg=24)); lt = pt((0, -.35, .35), 0, '#ffd88a', .1); sh = shovel(); sh.rotation_euler = (-.12, .18, 0); go = clods(24); Rr = random.Random(4); C_ = Copies(coin()); I = [(C_.add((0, 0, -9)), Rr.uniform(-.9, .9), Rr.uniform(-.7, .5), Rr.uniform(2.0, 3.4)) for _ in range(34)]; cam = Cam(36)
    def f(t, D):
        u = max(0, min(1, t / .16)); sh.location = (.12, -.1, lerp(1.5, .62, u * u) + 1.8 * ease((t - .30) / .25)); go(t - .16, (0, -.1, -.1)); k = ease((t - .32) / .2); l.rotation_euler.x = -1.9 * k; gl.scale = (k + .001,) * 3; lt.data.energy = 6 * k
        for e, a, b, c in I: v = t - .36; e.location = (a * v, -.15 + b * v, -.15 + c * v - 4.9 * v * v) if v > 0 else (0, 0, -9); e.rotation_euler = (v * 9 + a, v * 7, 0)
        cam.put(lerp((.2, -2.3, 2.1), (0, -2.0, 1.8), ease(t / D)), (0, -.05, -.10), None, .003 + .04 * math.exp(-abs(t - .16) * 9) * (t > .16), t * 5)
    return f
def pile(loc, n=70, r=.36, h=.34, seed=1):
    R = random.Random(seed); gd = mat('chg', '#ffc22e', .3, .5, emit=.15); g = empty(loc); lathe([(0, h), (r * .35, h * .75), (r * .75, h * .3), (r, 0)], gd, parent=g, seg=32); C_ = Copies(coin()); [setattr(C_.add((q * math.cos(a), q * math.sin(a), h * max(0, 1 - q / r) ** .9 + .015), 0, 1, g), 'rotation_euler', (R.uniform(-.7, .7), R.uniform(-.7, .7), 0)) for q, a in [(r * 1.1 * math.sqrt(R.random()), R.uniform(0, 6.28)) for _ in range(n)]]; return g
def s_split():
    """Fifty-fifty."""
    beach((), n=(70, 60)); p, k_ = bones('happy'), kid('happy'); g, l = chest((.02, .55, 0), .85, None, False); l.rotation_euler.x = -1.9; A, B = pile((-.55, -.12, .0), seed=1), pile((.55, -.12, .0), seed=2); tx = [text('50', .24, (x, -.50, .03), mat('mred', '#ff3a2e', .6, emit=.6), rot=(pi / 2 - .5, 0, 0), depth=.02) for x in (-.55, .55)]; cn = coin(.07); cam = Cam(33)
    def f(t, D): haunt(p, t, -.55, .45, pi + .18, .0); put(k_, .58, .45, pi - .18, .07 * abs(math.sin(t * 8))); [arm(p, j, 1.0 + .8 * abs(math.sin(t * 4 + j)), .1, .7) for j in (0, 1)]; [arm(k_, j, 2.5, -.25 + .2 * math.sin(t * 9 + j), .25) for j in (0, 1)]; [setattr(q['head'], 'rotation_euler', (.06, .10 * math.sin(t * 5 + i), (-.3, .3)[i])) for i, q in enumerate((p, k_))]; blink_p(p, t, (.6, 1.5)); blink_p(k_, t, (.9,)); u = (t * 1.3) % 1; cn.location = (lerp(-.3, .3, u) * (1 if int(t * 1.3) % 2 == 0 else -1), .0, 1.0 + .5 * 4 * u * (1 - u) * .8); cn.rotation_euler = (t * 14, .3, 0); [setattr(o, 'scale', (max(.001, ease((t - .2 - .15 * i) / .2)),) * 3) for i, o in enumerate(tx)]; cam.put(lerp((.15, -3.3, 1.35), (0, -2.9, 1.25), ease(t / D)), (0, .3, .84), None, .004, t)
    return f
def s_cta():
    """Maybe the map is lost: the two of them puzzle over it, then turn it the right way up and wave."""
    beach((), n=(70, 60)); p, k_ = bones('happy'), kid('happy'); mg = empty(); g, Z = pmap(mg); g.rotation_euler.x = pi / 2 - .15; g.scale = (.50,) * 3; c, l = chest((-1.0, 1.3, 0), .9); l.rotation_euler.x = -1.9; ch = mat('crb', '#ff5a3a', .4, coat=.5); cb = empty((0, -.9, .06)); ball((.11, .08, .055), (0, 0, 0), ch, cb, seg=24); [(ball(.018, (q * .04, -.05, .075), mat('deye', '#0a0a0c', .06, coat=1), cb, seg=10), ball((.045, .03, .035), (q * .15, -.05, .05), ch, cb, seg=14), [tube([(q * .08, .02 * j, .0), (q * .15, .03 * j, .02), (q * .18, .035 * j, -.05)], .010, ch, cb) for j in (-1, 0, 1)]) for q in (1, -1)]; cam = Cam(34)
    def f(t, D): haunt(p, t, -.42, .45, pi + .12, .0); put(k_, .50, .42, pi - .12); tn = ease((t - .9) / .35); mg.location = (.03, .02, .70); mg.rotation_euler = (0, pi * (1 - tn), 0); u = ease((t - 1.5) / .3); arm(p, 1, lerp(1.0, 2.75, u), lerp(-.1, -.45 + .22 * math.sin(t * 9), u), lerp(.6, .2, u)); arm(p, 0, 1.0, -.15, .5); arm(k_, 0, lerp(1.2, 2.75, u), lerp(-.1, -.45 + .22 * math.sin(t * 9 + 1), u), lerp(.5, .2, u)); arm(k_, 1, 1.5, -.15, .3); [setattr(q['head'], 'rotation_euler', (.20 * (1 - u), (.16 if i else -.16) * (1 - tn) + .08 * math.sin(t * 4 + i) * u, (.25 if i else -.25) * (1 - u))) for i, q in enumerate((p, k_))]; blink_p(p, t, (.5, 1.4, 2.6)); blink_p(k_, t, (.8, 2.0)); cb.location.x = .9 - .45 * t; cb.location.z = .06 + .012 * abs(math.sin(t * 24)); cam.put(lerp((.15, -3.2, 1.35), (0, -2.9, 1.28), ease(t / D)), (0, .3, .98), None, .004, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
