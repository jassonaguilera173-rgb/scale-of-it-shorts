"""Episode: He Found Where All the Lost Socks Go.  Usage: python socks.py SHOT OUT_DIR [first] [last] [step] [--draft]
Socks face -Y at yaw 0. People face +Y at yaw 0."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
FPS = 24
SHOTS = {'cheer': 3.3, 'crown': 2.85, 'lucky': 2.75, 'reach': 2.45, 'crawl': .9, 'country': 2.2, 'houses': 1.15, 'trees': 1.6, 'missing': 3.15, 'survey': 4.15, 'lifetime': 2.7, 'nine': 1.45, 'his': 3.1, 'feet': 2.25, 'beg': 1.65, 'toes': 1.95, 'law': 2.35, 'match': 1.85, 'school': 3.4, 'every': 3.0, 'cta': 3.35}
FAST = {'crawl', 'his', 'cheer', 'match', 'school'}
def put(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw; return p
OM = dict(skin='#8a5636', hair='#17100c', shirt='#ff7a2e', pants='#3f5f9a', style='curly', hood=True, scale=.66, head=1.45)
def omar(face='happy', bare=True, shoes='#e0322e', nine=True):
    p = person(face=face, shoes=OM['skin'] if bare else shoes, **OM); lids(p); stand(p)
    if bare: [m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].__setattr__('default_value', rgb(OM['skin'])) for m in bpy.data.materials if m.name.startswith('sole')]; [ball((.020 - .002 * abs(j), .026, .018), (j * .024, .165 - .010 * abs(j), -.418), p['skin'], k, seg=14) for k in p['knees'] for j in (-2, -1, 0, 1, 2)]
    nine and text('9', .15, (0, .137, .27), mat('nine', '#ffffff', .7), (pi / 2, 0, pi), p['body'], .012); return p
# base, stripe, cuff/heel/toe, stripes
KINDS = [('#ffd23a', '#e0322e', '#e0322e', 4), ('#4fa8f0', '#ffffff', '#1f5fb0', 5), ('#f4f4f0', '#3fae5a', '#3fae5a', 3), ('#ff6fa8', '#ffd0e4', '#c8387a', 6), ('#7a5ac8', '#ffc22e', '#ffc22e', 4), ('#3fb89a', '#f8f4e0', '#1f7a6a', 5), ('#ff8a3a', '#5a2a1a', '#5a2a1a', 3), ('#5a6270', '#c8d0d8', '#e0322e', 2)]
def sock(k=0, face='happy', arms=True, s=1.0, parent=None):
    """A standing sock, .52 tall. Returns root, arms, eyes."""
    a, b, c, ns = KINDS[k % len(KINDS)]; kn = dict(rough=.95, sheen=.7, bump=.9, bump_scale=75); M = [mat('sk' + q, q, **kn) for q in (a, b, c)] + [mat('skin_', '#3a2a30', .95)]; g = empty(name='sock', parent=parent); g.scale = (s,) * 3
    P = [(-.215, .070, .010, 2), (-.212, .070, .040, 2), (-.195, .071, .060, 2), (-.165, .073, .070, 2), (-.150, .074, .072, 0), (-.09, .076, .074, 0), (-.03, .080, .077, 0), (.02, .092, .084, 2), (.035, .125, .084, 2), (.034, .160, .078, 0), (.026, .20, .074, 0)]
    for i in range(ns * 2 + 1): P.append((.02 - .01 * math.sin(i), .215 + .215 * i / (ns * 2 + 1), .074 + .002 * (i % 2), (i + 1) % 2 if i % 2 == 0 else 0))
    P += [(.015, .432, .076, 2), (.015, .436, .083, 2), (.015, .505, .085, 2), (.015, .518, .080, 2), (.015, .512, .068, 3), (.015, .44, .060, 3), (.015, .435, .004, 3)]; V, F, mi, n = [], [], [], 32
    for i, (y, z, r, m) in enumerate(P):
        p0, p1 = P[max(0, i - 1)], P[min(len(P) - 1, i + 1)]; ty, tz = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(ty, tz) or 1; ny, nz = tz / L, -ty / L
        if i < 4: ny, nz = 0, -1
        if z > .18: ny, nz = 1, 0
        for j in range(n): q = 2 * pi * j / n; V.append((r * math.cos(q) * (1.0 if z < .2 else 1.08), y + ny * r * math.sin(q), max(.002, z + nz * r * math.sin(q))))
        if i: F += [((i - 1) * n + j, (i - 1) * n + (j + 1) % n, i * n + (j + 1) % n, i * n + j) for j in range(n)]; mi += [m] * n
    F.append(tuple(range(n))); mi.append(2); me = bpy.data.meshes.new('sock'); me.from_pydata(V, [], F); [me.materials.append(m) for m in M]; [setattr(f, 'material_index', m) for f, m in zip(me.polygons, mi)]; o = bpy.data.objects.new('sock', me); bpy.context.collection.objects.link(o); o.parent = g
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); bpy.ops.object.shade_smooth_by_angle(angle=1.0)
    E, A = [], []
    if face:
        w, kk = mat('eyew', '#ffffff', .15, coat=1), mat('coal', '#15161a', .05, coat=1); f = empty((0, -.060, .335), g); E.append(f)
        for q in (1, -1): ball((.030, .016, .034), (q * .033, -.002, .018), w, f, seg=24); ball((.0165, .008, .020), (q * .030, -.0155, .016 - .006 * (face == 'sad')), kk, f, seg=18); ball((.005, .003, .006), (q * .030 + .006, -.0235, .024), mat('spark', '#ffffff', .2, emit=1.2), f, seg=10); ball((.014, .005, .009), (q * .060, .008, -.018), mat('gch', '#f2808a', .8), f, seg=12)
        y = -.022; d = {'happy': [(-.020, y, -.026), (0, y - .002, -.040), (.020, y, -.026)], 'sad': [(-.018, y, -.042), (0, y - .002, -.030), (.018, y, -.042)]}.get(face); d and tube(d, .0042, kk, f, [.7, 1, .7]); face == 'wow' and ball((.014, .006, .019), (0, y, -.034), mat('mth', '#5a1a20', .6), f, seg=16)
        if face == 'sad': [tube([(q * .012, -.018, .060), (q * .050, -.008, .050)], .0038, kk, f) for q in (1, -1)]
    if arms:
        for q in (1, -1): r = empty((q * .078, -.005, .285), g); tube([(0, 0, 0), (q * .045, -.01, .0), (q * .085, -.015, .035)], .0125, M[0], r, [1.1, 1, .9]); ball(.020, (q * .09, -.016, .042), M[2], r, seg=14); A.append(r)
    return dict(root=g, arms=A, face=E)
def sputs(s, x, y, yaw=0, z=0): s['root'].location = (x, y, z); s['root'].rotation_euler.z = yaw; return s
def wave(s, t, q=0, a=1.0): [setattr(r, 'rotation_euler', (0, -v * (.3 + .55 * a * (1 + math.sin(t * 9 + q + i))), 0)) for i, (r, v) in enumerate(zip(s['arms'], (1, -1)))]
def herd(face='happy', kinds=range(8), arms=True): return [Copies(sock(k, face, arms)['root']) for k in kinds]
def jumpers(H, X, yaw=None, at=(0, 0), seed=1, s=(.92, 1.12)):
    R = random.Random(seed); I = [(H[R.randrange(len(H))].add((x, y, z), math.atan2(at[0] - x, -(at[1] - y)) + R.uniform(-.15, .15) if yaw is None else yaw + R.uniform(-.2, .2), R.uniform(*s)), x, y, z, R.uniform(0, 6)) for x, y, z in X]
    def go(t, k=1, f=8): [(setattr(e, 'location', (x, y, z + k * .16 * abs(math.sin(t * f * .55 + q)))), setattr(e.rotation_euler, 'y', k * .12 * math.sin(t * f + q))) for e, x, y, z, q in I]
    go.I = I; return go
def basket(parent=None, s=1.0, col='#f4f6fa'):
    g = empty(parent=parent, name='bask'); g.scale = (s,) * 3; m = mat('bk' + col, col, .4, coat=.3); lathe([(.30, 0), (.38, .40), (.41, .42), (.41, .45), (.37, .45), (.285, .02), (0, .02)], m, parent=g, seg=48); h = mat('bkh', '#7f98b0', .8); [box((.05, .02, .045), ((.315 + .019 * j) * math.cos(a), (.315 + .019 * j) * math.sin(a), .07 + .085 * j), h, (0, 0, a + pi / 2), g) for j in range(4) for a in np.arange(0, 6.2, .35)]; return g
def pin(parent=None, col='#e8b860'): g = empty(parent=parent, name='pin'); m = mat('pin' + col, col, .6); [box((.016, .022, .12), (q * .010, 0, .06), m, (0, q * .05, 0), g, .003) for q in (1, -1)]; _torus(.014, .004, (0, 0, .075), mat('tin', '#d8dde4', .2, .95), g, (pi / 2, 0, 0)); return g
def crown(r=.155):
    """Gold ring with clothes pegs for points."""
    g = empty(name='crown'); au = mat('gold', '#ffc22e', .22, .9); lathe([(r, 0), (r * 1.04, .005), (r * 1.06, .05), (r * 1.02, .055), (r * .98, .05), (r * .96, .005), (r, 0)], au, parent=g, seg=48)
    for i in range(8): a = i * pi / 4 + pi / 8; p = pin(g, '#ffce5a'); p.location = (r * 1.02 * math.cos(a), r * 1.02 * math.sin(a), .035); p.rotation_euler.z = a + pi / 2; ball(.014, (r * 1.02 * math.cos(a), r * 1.02 * math.sin(a), .165), mat('gem%d' % (i % 3), ('#e0322e', '#2f8fe0', '#3fae5a')[i % 3], .1, coat=1), g, seg=16)
    return g
def wear(p): c = crown(.158); c.parent = p['head']; c.location = (0, 0, .285); c.rotation_euler.x = -.06; c.scale = (1.02, 1.02, .85); return c

# ---------- sock country ----------
def bigsock(k, h=3.4, door=True):
    """A sock as a house: door in the heel, windows, chimney."""
    g = empty(name='shouse'); s = sock(k, None, False); s['root'].parent = g; q = h / .52; s['root'].scale = (q,) * 3; w = mat('dwh', '#fff4e0', .6); wn = mat('win', '#ffe08a', .3, emit=1.2); y = -.058 * q; box((.085 * q, .02, .010 * q), (0, y - .05, .30 * q), w, parent=g); [ball((.024 * q, .05, .024 * q), (0, y - .03, z * q), wn, g) for z in (.255, .375)]; [_torus(.024 * q, .005 * q, (0, y - .05, z * q), w, g, (pi / 2, 0, 0)) for z in (.255, .375)]
    for ob in [o for o in g.children if o.name.startswith('box')]: ob.hide_render = True
    d = mat('door%d' % k, KINDS[(k + 3) % 8][2], .6); box((.062 * q, .06, .088 * q), (0, -.222 * q, .046 * q), d, parent=g, bevel=.03); ball((.031 * q, .03, .031 * q), (0, -.222 * q, .088 * q), d, g); ball(.006 * q, (.02 * q, -.222 * q - .05, .045 * q), mat('gold', '#ffc22e', .22, .9), g); cyl(.016 * q, .10 * q, (.045 * q, .03 * q, .535 * q), mat('chim', '#b8583a', .9, bump=.5), parent=g); return g
def socktree(h=2.6, seed=0):
    """Trunk with socks for leaves."""
    g = empty(name='stree'); R = random.Random(seed); bk = mat('bark', '#8a5f3a', .9, bump=.8, bump_scale=10); tube([(0, 0, 0), (.05, 0, h * .3), (0, 0, h * .62)], .09 * h / 2, bk, g, [1.5, 1, .7]); [tube([(0, 0, h * .42), (.4 * h * .5 * math.cos(a), .4 * h * .5 * math.sin(a), h * .62), (.62 * h * .5 * math.cos(a), .62 * h * .5 * math.sin(a), h * .68)], .03 * h / 2, bk, g, [1.2, 1, .5]) for a in np.arange(0, 6.2, 1.05)]; S = [Copies(sock(k, None, False)['root']) for k in (0, 1, 3, 4, 5, 6)]; I = []
    for i in range(64): a, b = i * 2.4, math.acos(1 - 1.55 * (i + .5) / 64); r = h * .34 * R.uniform(.85, 1.08); e = S[i % 6].add((r * math.sin(b) * math.cos(a), r * math.sin(b) * math.sin(a), h * .74 + r * .78 * math.cos(b) + .18), R.uniform(0, 6), R.uniform(.8, 1.05), g); e.rotation_euler.x = pi + R.uniform(-.35, .35); I.append((e, e.rotation_euler.x, R.uniform(0, 6)))
    def go(t): [setattr(e.rotation_euler, 'x', x + .13 * math.sin(t * 3 + q)) for e, x, q in I]
    return g, go
def flower(R, C_, x, y): C_[R.randrange(len(C_))].add((x, y, ground(x, y)), R.uniform(0, 6), R.uniform(.7, 1.3))
def ground(x, y): return .22 * math.sin(x * .42 + .5) * math.sin(y * .33 - .9) * min(1, max(0, (y - 2.5) / 4)) + .9 * max(0, (y - 13) / 12) ** 1.5
def land(houses=True, trees=True, n=0, seed=4):
    """Knitted hills under a bright sky."""
    sky('#3f9fe8', '#a8dcf8', '#f4fbff', .95); sun((.8, 0, .55), 4.6, '#fff0cc', .01); sun((1.0, 0, -.7), 1.4, '#ffe8d4', .3); m, nt, p = new_('knitg'); nc = nt.nodes.new('ShaderNodeNewGeometry'); w = nt.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = 2.4; w.inputs['Distortion'].default_value = 3.0; w.inputs['Detail'].default_value = 1; nt.links.new(nc.outputs['Position'], w.inputs['Vector']); rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = rgb('#5fbf4a'); rp.color_ramp.elements[1].color = rgb('#86d860'); nt.links.new(w.outputs[0], rp.inputs[0]); nt.links.new(rp.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .95; bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .5; nt.links.new(w.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], p.inputs['Normal'])
    surface(lambda x, y: ground(x, y) - .012, np.linspace(-26, 26, 90), np.linspace(-8, 34, 80), m); R = random.Random(seed); FL = []
    for c in ('#ff5a8a', '#ffd23a', '#5ab4ff', '#ff8a3a'): g = empty(); b = mat('btn' + c, c, .3, coat=.6); tube([(0, 0, 0), (0, 0, .16)], .008, mat('stem', '#3a8a3a', .8), g); d = empty((0, 0, .18), g); d.rotation_euler.x = 1.0; lathe([(0, .004), (.045, .004), (.055, .014), (.065, .012), (.065, -.004), (0, -.006)], b, parent=d, seg=28); [ball(.0075, (x, y, .005), mat('bhol', '#4a3038', .8), d, seg=8) for x in (-.014, .014) for y in (-.014, .014)]; FL.append(Copies(g))
    for _ in range(90): x, y = R.uniform(-7, 7), R.uniform(.6, 14); abs(x) > 1.2 + .1 * y and flower(R, FL, x, y)
    cm = cloud_mat(); [cloud((x, 30, z), s, cm, i) for i, (x, z, s) in enumerate(((-7, 12, 1.6), (5, 14.5, 1.9), (11, 10.5, 1.4)))]; G = []
    if houses:
        for k, x, y, h in ((3, -3.6, 9.5, 3.6), (1, 3.5, 10.5, 4.0), (4, -7.2, 14, 4.4), (0, .3, 17, 4.2), (5, 7.6, 15, 4.3), (6, -3.2, 20, 4.6), (2, 4.6, 21, 4.6)): o = bigsock(k, h); o.location = (x, y, ground(x, y) - .03); o.rotation_euler.z = math.atan2(x, y + 3) * -.5
    if trees:
        for i, (x, y, h) in enumerate(((5.9, 7.4, 2.6), (-6.2, 8.2, 2.8), (1.9, 13.2, 2.8))): g, go = socktree(h, i); g.location = (x, y, ground(x, y)); G.append(go)
    return lambda t: [go(t) for go in G]
def confetti(n=70, span=(2.4, -1, 3), H=3.4):
    cols = ('#ff5a5a', '#ffd23a', '#5ac8ff', '#7ae05a', '#ff8ae0'); R = random.Random(6); CF = [(box((.045, .003, .028), (0, 0, -9), mat('cf%d' % (i % 5), cols[i % 5], .6)), R.uniform(-span[0], span[0]), R.uniform(span[1], span[2]), R.random(), R.uniform(0, 6)) for i in range(n)]
    def go(t):
        for o, x, y, q, r in CF: v = (t * .3 + q) % 1; o.location = (x + .2 * math.sin(t * 3 + r), y, H * (1 - v)); o.rotation_euler = (t * 5 + r, t * 4, r)
    return go
def dais(): b = basket(None, 1.15, '#ffd23a'); b.rotation_euler.x = pi; b.location = (0, .0, .517); return b
def s_cheer():
    """Ten thousand socks cheer one small king."""
    tr = land(); dais(); p = omar(); wear(p); R = random.Random(3); X = [(x, y, ground(x, y)) for x, y in ((R.uniform(-1, 1) * (2.0 + .42 * i ** .5), .75 + i * .026 + R.uniform(-.1, .1)) for i in range(430)) if abs(x) > .0 or y > 1]; go = jumpers(herd(), X, 0); f2 = jumpers(herd(kinds=(0, 3, 1, 5)), [(s * (.85 + .42 * j), -.05 - .30 * j, 0) for s in (1, -1) for j in range(3)], None, (0, 1.0), 2); cf = confetti(); cam = Cam(27)
    def f(t, D):
        tr(t); go(t); f2(t); cf(t); j = abs(math.sin(t * 5)); put(p, 0, 0, pi, .517 + .05 * j); [arm(p, k, 2.45 + .2 * math.sin(t * 10 + k), -.55, .3) for k in (0, 1)]; blink_p(p, t, (.9, 2.2)); e = ease(t / 2.9); cam.put(lerp((0, -1.9, 1.5), (.25, -3.6, 2.45), e), lerp((0, 0, 1.45), (0, 2.2, 1.2), e), None, .008, t)
    return f
def s_crown():
    """The crown comes down."""
    tr = land(trees=False); p = omar('happy'); c = crown(.17 * .66 * 1.45); dais(); S = [sock(k) for k in (0, 3)]; st = [basket(None, .9) for _ in S]; go = jumpers(herd(), [(x, y, ground(x, y)) for x in np.arange(-3.2, 3.3, .42) for y in (1.3, 1.8, 2.3, 2.9, 3.6)], 0); cf = confetti(50); cam = Cam(38)
    def f(t, D):
        k = ease((t - .5) / .9); put(p, 0, 0, pi, .2); go(t, .35 + .65 * ease((t - 1.4) / .3)); cf(t)
        for q, s, b in zip((1, -1), S, st): b.location = (q * .46, -.05, 0); s['root'].scale = (1.45,) * 3; sputs(s, q * .50, -.06, -q * .55, lerp(.62, .50, k)); s['arms'][0 if q < 0 else 1].rotation_euler = (0, -(-q) * (.9 - .5 * k), 0); s['arms'][1 if q < 0 else 0].rotation_euler = (0, -q * .6, 0)
        z = lerp(1.74, 1.415, k); c.location = (0, 0.006, z); c.rotation_euler = (.06, 0, .3 * (1 - k)); p['head'].rotation_euler = (.16 * (1 - k), 0, 0); u = ease((t - 1.6) / .3); [arm(p, j, lerp(.1, 2.3, u), lerp(.1, -.6, u), .3) for j in (0, 1)]; u and setattr(p['root'].location, 'z', .2 + .04 * abs(math.sin(t * 9)) * u); c.location.z = z + (p['root'].location.z - .2); blink_p(p, t, (1.3, 2.3)); e = ease(t / D); cam.put(lerp((.1, -2.0, 1.55), (-.05, -1.75, 1.42), e), (0, 0, 1.26), None, .005, t)
    return f

# ---------- the laundry room ----------
def laundry():
    sky('#cfe0f0', '#e8eef4', '#ffffff', .4); box((8, .1, 4), (0, 1.6, 2), mat('lrw', '#f2c46a', .9)); box((8, 7, .1), (0, -1, -.05), checker('lrf', '#ffffff', '#6fb4c8', 2.2)); box((8, .06, .16), (0, 1.53, .08), mat('wsk', '#ffffff', .6)); sh = mat('lsh', '#ffffff', .6); box((3.2, .32, .05), (0, 1.40, 1.90), sh, bevel=.01); [(box((.20, .14, .32), (x, 1.38, 2.09), mat('bx' + c, c, .5), bevel=.02), box((.14, .01, .12), (x, 1.305, 2.11), sh)) for x, c in ((-.85, '#e0382e'), (-.58, '#2f8fe0'), (.95, '#3fae5a'))]; [cyl(.085, .24, (x, 1.38, 2.045), mat('bt' + c, c, .25, coat=.6), parent=None) for x, c in ((.1, '#7a5ac8'), (.36, '#ff8a3a'))]; area((-1.8, -2.4, 3.0), (0, 0, .8), 1.8, 130, '#fff0dc'); area((2.2, -1.6, 2.0), (0, 0, .8), 1.0, 30, '#dcebff')
def dryer(loc=(0, 1.0, 0), open_=1.0, glow=True):
    """Front loader. Returns root, door pivot, light in the drum."""
    g = empty(loc, name='dryer'); w = mat('dw', '#f8fafc', .25, coat=.8); gy = mat('dg', '#aab6c2', .25, .8); R_ = .27; bm = mat('dk_', '#2a3038', .4, .6); z = .52
    V, F, n = [], [], 48
    for i in range(n): a = 2 * pi * i / n; c, s = math.cos(a), math.sin(a); q = min(.42 / max(1e-6, abs(c)), .46 / max(1e-6, abs(s))); V += [(R_ * c, -.36, z + R_ * s), (q * c, -.36, z + q * s)]
    F = [(2 * i, 2 * i + 1, 2 * ((i + 1) % n) + 1, 2 * ((i + 1) % n)) for i in range(n)]; me = bpy.data.meshes.new('fr'); me.from_pydata(V, [], F); me.materials.append(w); o = bpy.data.objects.new('fr', me); bpy.context.collection.objects.link(o); o.parent = g
    [box(s, l, w, parent=g, bevel=.01) for s, l in (((.03, .74, 1.0), (-.425, 0, .5)), ((.03, .74, 1.0), (.425, 0, .5)), ((.86, .74, .03), (0, 0, 1.0)))]; box((.86, .05, .16), (0, -.35, 1.06), w, parent=g, bevel=.02); cyl(.045, .04, (.28, -.385, 1.06), gy, parent=g, rot=(pi / 2, 0, 0)); box((.26, .012, .07), (-.18, -.377, 1.06), mat('lcd', '#0c2a2a', .2, emit=.1), parent=g); text('0:00', .05, (-.18, -.386, 1.06), mat('lcdt', '#5affc8', .4, emit=2), parent=g, depth=.002); _torus(R_, .022, (0, -.365, z), gy, g, (pi / 2, 0, 0)); o = lathe([(R_, 0), (R_, .62), (R_ * .9, .68), (0, .70)], mat('drum', '#98a4b0', .3, .8), parent=g); o.location = (0, -.36, z); o.rotation_euler.x = -pi / 2
    for i in range(3): a = i * 2.1 + .5; box((.03, .5, .04), ((R_ - .02) * math.cos(a), -.03, z + (R_ - .02) * math.sin(a)), gy, (0, -a + pi / 2, 0), g, .01)
    d = empty((-R_ - .03, -.385, z), g); _torus(R_ - .01, .035, (R_ + .03, 0, 0), w, d, (pi / 2, 0, 0)); gl = ball((R_ - .03, .05, R_ - .03), (R_ + .03, -.01, 0), glass('dgl', '#dceef4', 1.1), d); nosh(gl); d.rotation_euler.z = -1.9 * open_; l = pt((0, .1, z), 9 if glow else 0, '#bfffb0', .1, g); return g, d, l
def s_lucky():
    """One lucky sock, and no sign of the other."""
    laundry(); dryer((.52, 1.0, 0), 1.0); b = basket(); b.location = (-.66, .25, 0); R = random.Random(3); cl = [blob([((R.uniform(-.2, .2), R.uniform(-.2, .2), R.uniform(0, .08)), (.14, .12, .06)) for _ in range(3)], .018, 5, 'cl') for _ in range(4)]; [(o.data.materials.append(mat('clo%d' % i, c, .95, sheen=.5, bump=.5, bump_scale=30)), setattr(o, 'parent', b), setattr(o, 'location', (0, 0, .33 + .05 * i)), setattr(o, 'rotation_euler', (0, 0, i * 1.5))) for i, (o, c) in enumerate(zip(cl, ('#4fa8f0', '#ffffff', '#e0708a', '#6fae5a')))]; p = omar('sad', True); s = sock(0, None, False, .85); q = text('?', .22, (0, 0, 0), mat('qm', '#e0322e', .5, emit=.6), depth=.012); cam = Cam(33)
    def f(t, D):
        put(p, -.10, .12, pi - .05); s['root'].parent = p['elbows'][0]; w = math.sin(t * 7); arm(p, 0, 1.15 + .1 * w, .45, .55); s['root'].location = (0, .05, -.30); s['root'].rotation_euler = (-2.3, 0, pi + .15 * w); u = ease((t - 1.0) / .3); arm(p, 1, 2.3 * u + .1, -.15 * u + .1, 1.75 * u + .1 + .12 * math.sin(t * 14) * u); p['head'].rotation_euler = (-.05, .12 * u, -.45 * ease((t - .3) / .4) + .75 * ease((t - 1.5) / .5)); k = ease((t - 1.1) / .2); q.location = (-.30, .1, 1.50 + .03 * math.sin(t * 5)); q.scale = (max(.001, k * (1 + .2 * math.sin(pi * k))),) * 3; blink_p(p, t, (.8, 2.2)); e = ease(t / D); cam.put(lerp((.0, -2.5, 1.25), (.10, -2.1, 1.15), e), (.03, .2, .88), None, .004, t)
    return f
def s_reach():
    """From inside the drum: a small hand, and a breeze."""
    sky('#cfe0f0', '#e8eef4', '#ffffff', .35); box((8, .1, 5), (0, -3.2, 1.5), mat('lrw', '#f2c46a', .9)); dm = mat('drum', '#98a4b0', .3, .8); z = .95; R_ = .46; o = lathe([(R_, 0), (R_, 2.6)], dm); o.location = (0, 0, z); o.rotation_euler.x = -pi / 2; _torus(R_, .05, (0, 0, z), mat('dw', '#f8fafc', .25, coat=.8), None, (pi / 2, 0, 0)); [box((.05, 2.0, .06), ((R_ - .03) * math.cos(a), 1.0, z + (R_ - .03) * math.sin(a)), mat('dg', '#aab6c2', .25, .8), (0, -a + pi / 2, 0), None, .015) for a in (-.9, 1.9, 3.9)]; p = omar('wow'); area((-1.4, -1.6, 2.6), (0, -.3, 1), 1.4, 70, '#fff0dc'); pt((.0, 1.3, 1.25), 45, '#e8ffd0', .3); R = random.Random(2); lf = [(ball((.010, .010, .007), (0, 0, -9), mat('lint%d' % (i % 3), ('#ffffff', '#ffd23a', '#ff8ab0')[i % 3], .9, emit=.3), seg=8), R.uniform(-.34, .34), R.uniform(-.34, .34), R.random(), R.uniform(.7, 1.3)) for i in range(46)]; cam = Cam(25, 8)
    def f(t, D):
        k = ease(t / .9); b = ease((t - 1.15) / .3); put(p, .0, lerp(-.55, -.16, k), 0, .03); p['root'].scale = (.70,) * 3; arm(p, 0, 1.62, -.10, .05 + .25 * math.sin(t * 5) * (1 - b)); arm(p, 1, 1.35, .15, .5); p['body'].rotation_euler.x = -.14; p['head'].rotation_euler = (-.02 + .10 * b, .05 * math.sin(t * 9) * b, .06 * math.sin(t * 3)); blink_p(p, t, (.6, 1.25, 1.42))
        for o, x, zz, q, v in lf: u = (t * 1.1 * v + q) % 1; o.location = (x * (.6 + .5 * u), 1.7 - 2.3 * u, z + zz * (.6 + .5 * u)) if b > .05 else (0, 0, -9)
        e = ease(t / D); cam.put(lerp((.05, 1.55, 1.02), (.0, 1.25, 1.0), e), (0, -.4, 1.0), (0, -.15, 1.0), .004 + .006 * b, t)
    return f
def s_crawl():
    """Two feet, then none."""
    laundry(); g, d, l = dryer((0, .9, 0), 1.0); p = omar(); cam = Cam(36)
    def f(t, D):
        k = ease(t / .8); p['root'].rotation_euler = (-pi / 2 - .05, 0, 0); p['root'].location = (0, lerp(-.30, .95, k ** 1.3), .47 + .0); [setattr(p['legs'][i], 'rotation_euler', (.35 * math.sin(t * 26 + i * pi), 0, 0)) for i in (0, 1)]; [setattr(p['knees'][i], 'rotation_euler', (-.5 - .4 * math.sin(t * 26 + i * pi), 0, 0)) for i in (0, 1)]; [arm(p, i, 2.9, .05, .1) for i in (0, 1)]; p['root'].scale = (.60,) * 3; l.data.energy = 9 + 50 * ease((t - .55) / .25); cam.put((.55, -2.0, 1.05), (0, .5, .60), None, .008, t * 2)
    return f
def portal(loc, yaw=0):
    """A round dryer door in a knitted hill."""
    g = empty(loc); g.rotation_euler.z = yaw; ball((1.7, 1.2, 1.45), (0, .85, 0), bpy.data.materials['knitg'] if 'knitg' in bpy.data.materials else mat('gr_', '#68b53a'), g); _torus(.46, .07, (0, -.30, .58), mat('dw', '#f8fafc', .25, coat=.8), g, (pi / 2, 0, 0)); ball((.45, .06, .45), (0, -.28, .58), mat('ptl', '#fff8d8', .5, emit=1.6), g); return g
def s_country():
    """A whole country."""
    tr = land(); p = omar('wow'); H = herd(); R = random.Random(5); go = jumpers(H, [(x, y, ground(x, y)) for x, y in ((R.uniform(-4.5, 4.5), R.uniform(3.0, 12)) for _ in range(70))], None, (0, -2), 4); cam = Cam(25)
    def f(t, D): tr(t); go(t, .6); k = ease((t - .5) / .5); put(p, -.42, lerp(-.3, .25, ease(t / .7)), -.18); walk(p, min(t, .7)) if t < .7 else stand(p); [arm(p, j, .5 * k, .55 * k, .5 * k) for j in (0, 1)] if t > .7 else None; p['head'].rotation_euler = (.10 * k, 0, -.85 * k + .35 * ease((t - 1.3) / .4)); e = ease(t / D); cam.put(lerp((.15, -2.3, 1.35), (.35, -3.0, 2.3), e), lerp((-.1, 3, 1.15), (.1, 6, 1.25), e), None, .006, t)
    return f
def s_houses():
    """Sock houses."""
    tr = land(houses=False, trees=False); hs = [(3, -1.55, 3.6, 3.0), (1, 1.5, 3.9, 3.3), (4, -.2, 7.6, 4.0), (6, 3.6, 7, 3.6), (5, -3.8, 7.5, 3.8)]; 
    for k, x, y, h in hs: o = bigsock(k, h); o.location = (x, y, ground(x, y) - .03); o.rotation_euler.z = -x * .10
    S = [sock(k) for k in (0, 5, 2)]; cam = Cam(29)
    def f(t, D): [(sputs(s, x, y, 0, ground(x, y) + .08 * abs(math.sin(t * 7 + i))), wave(s, t, i)) for i, (s, x, y) in enumerate(zip(S, (-.75, .62, -.05), (.9, 1.1, 2.0)))]; e = ease(t / D); cam.put(lerp((-.5, -2.2, 1.0), (.35, -2.2, 1.35), e), lerp((-.3, 3, 1.15), (.15, 3, 1.25), e), None, .005, t)
    return f
def s_trees():
    """Sock trees."""
    tr = land(trees=False); g, go = socktree(2.5, 1); g.location = (.1, 1.2, 0); g2, go2 = socktree(2.4, 2); g2.location = (-2.5, 4.2, 0); S = [sock(k) for k in (3, 1)]; fl = sock(0, None, False); cam = Cam(31)
    def f(t, D): go(t); go2(t); [(sputs(s, x, .35, 0, .10 * abs(math.sin(t * 8 + i))), wave(s, t, i)) for i, (s, x) in enumerate(zip(S, (-.50, .58)))]; u = max(0, t - .5); z = 1.25 - .6 * u - .5 * u * u; fl['root'].location = (.05 + .10 * math.sin(t * 5), .25, max(.0, z)); fl['root'].rotation_euler = (pi * (1 - ease((z - 0) / -.01)) if 0 else pi * ease(z / .35), .2 * math.sin(t * 5), 0); e = ease(t / D); cam.put(lerp((.5, -2.7, .95), (-.15, -2.4, 1.1), e), (0, .9, 1.22), None, .005, t)
    return f
def frame_(k, parent=None):
    g = empty(parent=parent, name='frame'); wd = mat('frw', '#c8842e', .4, coat=.4); box((.20, .012, .24), (0, 0, 0), mat('mt', '#fff8ea', .8), parent=g); [box(s, l, wd, parent=g, bevel=.004) for s, l in (((.024, .03, .26), (-.10, 0, 0)), ((.024, .03, .26), (.10, 0, 0)), ((.22, .03, .024), (0, 0, .12)), ((.22, .03, .024), (0, 0, -.12)))]; s = sock(k, 'happy', False, .36)['root']; s.parent = g; s.location = (.0, -.008, -.095); s.scale = (.36, .08, .36); return g
def s_missing():
    """Each one holds a picture of somebody."""
    tr = land(trees=False); K = (3, 1, 5); S = [sock(k, 'sad') for k in K]; F = [frame_(k) for k in K]; go = jumpers(herd('sad', (0, 2, 4, 6)), [(x, y, ground(x, y)) for x, y in ((-1.5, 1.9), (-.8, 2.5), (.2, 2.2), (1.0, 2.6), (1.7, 2.0), (-2.2, 3.0), (2.4, 3.2))], 0, seed=3); dr = [ball((.010, .008, .014), (0, 0, -9), mat('tear', '#7fd0ff', .05, coat=1, emit=.3), seg=12) for _ in S]; cam = Cam(36)
    def f(t, D):
        go(t, 0)
        for i, (s, fr, d) in enumerate(zip(S, F, dr)):
            x = (i - 1) * .50; b = .012 * math.sin(t * 2.4 + i); sputs(s, x, 0, -x * .25, 0); s['root'].scale = (1.2, 1.2, 1.2 + b * 2); s['face'][0].rotation_euler = (.16 + .05 * math.sin(t * 2 + i), 0, .05 * math.sin(t * 1.4 + i)); [setattr(a, 'rotation_euler', (0, v * .35, -v * .95)) for a, v in zip(s['arms'], (1, -1))]; fr.location = (x * .93, -.245, .215 + b); fr.scale = (.92,) * 3; fr.rotation_euler = (-.16, .06 * math.sin(t * 2 + i), -x * .2); u = (t * .8 + i * .37) % 1; d.location = (x * .97 + .045, -.118 - .01 * u, .40 - .13 * u); d.scale = (1, 1, 1) if u < .9 else (.01,) * 3
        e = ease(t / D); cam.put(lerp((-.55, -1.75, .85), (.35, -1.75, .80), e), lerp((-.18, 0, .20), (.10, 0, .20), e), None, .004, t)
    return f

# ---------- the numbers ----------
def s_survey():
    """Fifteen a year, one peg at a time."""
    sky('#3f9fe8', '#a8dcf8', '#f4fbff', .95); sun((.8, 0, .55), 4.6, '#fff0cc', .01); sun((1.0, 0, -.7), 1.4, '#ffe8d4', .3); box((60, 60, .1), (0, 20, -.05), mat('grass', '#68b53a', .9, bump=.9, bump_scale=3, vary=.35)); [house((x, 15, 0), c, r, None, w=7, d=7, h=4.6, seed=i) for i, (x, c, r) in enumerate(((-5.5, '#f2d48a', '#b8583a'), (5.2, '#a8c8e0', '#5a6a80')))]; wd = mat('post', '#ffffff', .6); [cyl(.045, 2.9, (x, 0, 1.45), wd) for x in (-1.12, 1.12)]; S = []; rp = mat('rope', '#f4f0e0', .9)
    for r in range(3):
        z = 2.45 - r * .78; tube([(-1.12, 0, z), (0, 0, z - .05), (1.12, 0, z)], .010, rp)
        for i in range(5): x = (i - 2) * .40; n = r * 5 + i; zz = z - .05 * (1 - (x / 1.12) ** 2); s = sock([0, 1, 3, 4, 5, 6, 2, 7][n * 3 % 8], 'happy', False); pn = pin(); pn.location = (x, 0, zz + .06); pn.rotation_euler.y = pi; S.append((s, x, zz, n))
    b = empty((0, -.02, 2.86)); box((1.25, .05, .40), (0, 0, 0), mat('bd', '#ffffff', .6), parent=b, bevel=.03); text('1 YEAR', .27, (0, -.03, 0), mat('ink', '#2a1c14', .7), parent=b, depth=.008); cam = Cam(33)
    def f(t, D):
        for s, x, z, n in S:
            u = t - (.30 + .155 * n + .9 * (n >= 15)); sw = .10 * math.sin(t * 3 + n); r = s['root']
            if u < 0: r.location = (x, 0, z - .50 + 0); r.rotation_euler = (0, sw, 0); r.location = (x - .5 * math.sin(sw), 0, z - .5)
            else: r.location = (x + 1.6 * u * (1 if n % 2 else .6), -1.2 * u, z - .5 + 2.6 * u - .3 * u * u); r.rotation_euler = (5 * u, 6 * u, 3 * u); r.hide_render = u > 1.2; [setattr(o, 'hide_render', u > 1.2) for o in r.children_recursive]
        e = ease(t / D); cam.put(lerp((.1, -4.5, 1.5), (-.05, -4.9, 1.55), e), (0, 0, 1.50), None, .005, t)
    return f
def s_lifetime():
    """Twelve hundred: a hill of socks."""
    tr = land(houses=True, trees=False); S = [Copies(sock(k, None, False)['root']) for k in range(8)]; R = random.Random(2); I = []
    for i in range(1200):
        h = (i / 1200) ** .8; r = 2.3 * (1 - h) ** .75 + .12; a = i * 2.39996; q = r * math.sqrt(R.uniform(.55, 1)); I.append((S[i % 8].add((0, 0, -9), 0, R.uniform(.9, 1.15)), q * math.cos(a), 2.2 + q * math.sin(a) * .8, h * 2.5, 1.7 * i / 1200, tuple(R.uniform(-1.5, 1.5) for _ in range(3))))
    top = sock(0, 'happy'); fl = empty(parent=top['root']); fl.location = (.10, -.02, .30); cyl(.008, .55, (0, 0, .2), mat('post', '#ffffff', .6), parent=fl); box((.44, .01, .22), (.23, 0, .36), mat('fgg', '#e0322e', .8), parent=fl); text('1,200', .13, (.235, -.008, .36), mat('fgw', '#ffffff', .7), parent=fl, depth=.003); cam = Cam(29)
    def f(t, D):
        for e, x, y, z, t0, r in I: u = (t - t0) / .28; e.location = (x, y, z + 2.2 * (1 - min(1, u)) ** 1) if u > 0 else (0, 0, -9); e.rotation_euler = (r[0], r[1], r[2] + 2 * (1 - min(1, max(0, u))))
        k = ease((t - 1.75) / .25); sputs(top, 0, 1.9, 0, 2.42 + .06 * abs(math.sin(t * 7))); top['root'].scale = (max(.001, 1.5 * k),) * 3; wave(top, t); e = ease(t / D); cam.put(lerp((.6, -3.6, 1.1), (-.2, -4.6, 1.7), e), lerp((0, 2, .9), (0, 2, 1.60), e), None, .006, t)
    return f
def s_nine():
    """Omar is nine."""
    tr = land(trees=False); p = omar('wow'); go = jumpers(herd(), [(x, y, ground(x, y)) for x in np.arange(-3.2, 3.3, .46) for y in (1.0, 1.5, 2.1, 2.8)], 0); S = [sock(k) for k in (3, 5)]; cam = Cam(36)
    def f(t, D): go(t, .5); put(p, 0, 0, pi); k = ease((t - .2) / .25); arm(p, 0, .72 * k, .1, 1.35 * k, .62 * k); arm(p, 1, .1, .1, .2); p['head'].rotation_euler = (0, .10 * math.sin(t * 5), -.2 + .4 * ease((t - .6) / .4)); [(sputs(s, x, -.18, -x * .4, .1 * abs(math.sin(t * 7 + i))), wave(s, t, i)) for i, (s, x) in enumerate(zip(S, (-.46, .46)))]; blink_p(p, t, (.55,)); cam.put(lerp((.15, -2.1, 1.15), (0, -1.75, 1.1), ease(t / D)), (0, 0, .86), None, .005, t)
    return f
def s_his():
    """One hundred and thirty-five of them fall in."""
    tr = land(); p = omar('wow'); H = herd(); R = random.Random(8); I = []
    for i in range(135): r, c = divmod(i, 9); x = (c - 4) * .36; y = .85 + r * .42; I.append((H[(c + r * 3) % 8].add((0, 0, -9), 0, 1.0), x, y, .05 + 2.1 * i / 135, R.choice((-1, 1)), R.uniform(0, 6)))
    cam = Cam(28)
    def f(t, D):
        for e, x, y, t0, s, q in I:
            u = min(1, (t - t0) / .55); e.location = (x + s * 3.2 * (1 - u), y + 1.0 * (1 - u), ground(x, y) + .55 * abs(math.sin(u * 2 * pi)) * (1 - .4 * u) + (.08 * abs(math.sin(t * 7 + q)) if u >= 1 else 0)) if u > 0 else (0, 0, -9); e.rotation_euler.z = -s * 1.2 * (1 - u)
        put(p, .0, -.35, pi + .5 * math.sin(t * 2.2)); [arm(p, j, .4 + .3 * math.sin(t * 5 + j), .6, .9) for j in (0, 1)]; p['head'].rotation_euler = (0, 0, .6 * math.sin(t * 2.6)); blink_p(p, t, (.9, 2.1)); e = ease(t / 2.7); cam.put(lerp((0, -2.8, 1.35), (.3, -4.2, 3.5), e), lerp((0, 0, .9), (0, 2.6, .55), e), None, .006, t)
    return f
def s_feet():
    """They remember. Oh, they remember."""
    tr = land(trees=False); p = omar('sad'); K = (0, 3, 1, 5); S = [sock(k, 'wow') for k in K]; g1 = soft('#a8d83a', .16, .5); P = [(ball(.07, (0, 0, -9), g1, seg=14), i / 10, i * 1.9) for i in range(10)]; go = jumpers(herd(), [(x, y, ground(x, y)) for x in np.arange(-3.2, 3.3, .5) for y in (1.5, 2.1, 2.8)], 0); cam = Cam(34)
    def f(t, D):
        go(t, .2); put(p, .30, .25, pi + .25); [arm(p, j, .15, .1, .2) for j in (0, 1)]; u = ease((t - .6) / .3); arm(p, 1, 2.3 * u + .1, -.15 * u + .1, 1.75 * u + .1); p['head'].rotation_euler = (-.28, 0, -.1); p['legs'][0].rotation_euler.x = .12 * max(0, math.sin(t * 6)); blink_p(p, t, (.5, 1.5))
        for i, s in enumerate(S): x = (-.72, -.40, -.16, .66)[i]; y = (-.22, -.05, -.38, -.35)[i]; k = ease((t - .75 - .22 * i) / .3); sputs(s, x, y, (1 if x < .3 else -1) * .5, 0); s['root'].rotation_euler.x = (1.35 * k if i in (0, 2) else -.30 * k); s['root'].rotation_euler.x *= 1 if i not in (0, 2) else -1; s['root'].location.y += .30 * k * (i in (0, 2)) * 0; wave(s, t * (1 - k) + 1, i, 1.5)
        for o, a, x in P: v = (t * .55 + a) % 1; o.location = (.28 + .20 * math.sin(x + v * 4), .0 + .12 * math.cos(x), .06 + .55 * v); o.scale = ((.5 + 1.3 * v) * (1 - v) * 1.4 + .001,) * 3
        e = ease(t / D); cam.put(lerp((.05, -2.0, .85), (.0, -2.25, .95), e), lerp((.02, 0, .50), (.02, 0, .62), e), None, .004, t)
    return f
def s_beg():
    """Stay. Please stay."""
    tr = land(trees=False); p = omar('sad'); wear(p); K = (0, 3, 1, 5, 4, 2); S = [sock(k, 'sad') for k in K]; go = jumpers(herd('sad', (1, 3, 5, 6)), [(x, y, ground(x, y)) for x in np.arange(-3.2, 3.3, .46) for y in (1.0, 1.5, 2.1)], 0); cam = Cam(34)
    def f(t, D):
        go(t, .15); put(p, 0, .1, pi); [arm(p, j, .35, .42, .5) for j in (0, 1)]; p['head'].rotation_euler = (-.30, 0, .25 * math.sin(t * 2.2)); blink_p(p, t, (.7,)); w = math.sin(t * 10)
        for i, s in enumerate(S): x, y, a, l = ((-.21, .02, .9, .30), (.21, .02, -.9, -.30), (-.10, -.26, .3, .1), (.13, -.27, -.3, -.1), (-.50, -.16, .7, .2), (.50, -.15, -.7, -.2))[i]; sputs(s, x, y, a, 0); s['root'].rotation_euler.y = l * .5 + .05 * w * (1 if i % 2 else -1); s['root'].location.z = .04 * abs(math.sin(t * 9 + i)) * (i > 3); wave(s, t, i, 1.2); s['face'][0].rotation_euler.x = -.25
        cam.put(lerp((.1, -2.25, 1.05), (0, -1.95, .98), ease(t / D)), (0, 0, .72), None, .004, t)
    return f
def s_toes():
    """Bare toes, thinking it over."""
    land(houses=False, trees=False); sk = mat('skin', '#8a5636', .5, sss=.25); nl = mat('nail', '#d8a88a', .3, coat=.5); pa = mat('pants', '#3f5f9a', .9, sheen=.3, bump=.3, bump_scale=70); FT, T = [], []
    for q in (1, -1):
        g = empty((q * .17, 0, 0)); b = blob([((0, 0, .075), (.085, .11, .075)), ((0, -.15, .055), (.098, .14, .055)), ((q * .01, -.26, .045), (.108, .085, .045)), ((0, .02, .16), (.062, .07, .12))], .010, 7, 'foot'); b.data.materials.append(sk); b.parent = g; tube([(0, .03, .18), (0, .03, .42), (0, .02, .8)], .095, pa, g, [1.05, 1, 1.1]); FT.append(g)
        for j in range(5): r = .036 if j == 0 else .027 - .0015 * j; x = -q * (.078 - .041 * j - (.006 if j else 0)); y = -.358 + .014 * j ** 1.55; h = empty((x, y, .040), g); ball((r, r * 1.35, r * .95), (0, -r * .6, 0), sk, h, seg=24); ball((r * .62, r * .5, r * .2), (0, -r * 1.25, r * .66), nl, h, (.45, 0, 0), 16); T.append((h, j, q))
    S = [sock(k, 'sad') for k in (0, 3)]; cam = Cam(36)
    def f(t, D):
        for h, j, q in T: h.rotation_euler.x = -.42 * max(0, math.sin(t * 7 - j * .7 + (q < 0) * 1.5))
        for i, (s, x) in enumerate(zip(S, (-.46, .47))): sputs(s, x, .06, (1 if x < 0 else -1) * .45, .0); wave(s, t, i, .5); s['face'][0].rotation_euler.x = .15 * math.sin(t * 3)
        e = ease(t / D); cam.put(lerp((.05, -1.8, .95), (0, -1.55, .80), e), (0, -.05, .22), None, .003, t)
    return f
def scroll(txt):
    g = empty(name='scroll'); pm = mat('parch', '#fbe8bc', .8, vary=.06); sh = empty(parent=g); box((.56, .008, .62), (0, 0, -.31), pm, parent=sh); ik = mat('ink', '#4a2014', .8); [text(l, s, (0, -.008, z), ik, parent=sh, depth=.002) for l, s, z in txt]; rd = mat('rod', '#8a4a22', .4, coat=.4); a, b = empty(parent=g), empty(parent=g)
    for r in (a, b): cyl(.030, .58, (0, 0, 0), pm, parent=r, rot=(0, pi / 2, 0)); cyl(.014, .70, (0, 0, 0), rd, parent=r, rot=(0, pi / 2, 0)); [ball(.026, (x, 0, 0), mat('gold', '#ffc22e', .22, .9), r) for x in (-.36, .36)]
    def put_(k): sh.scale = (1, 1, max(.01, k)); b.location.z = -.62 * k
    return g, put_
def s_law():
    """One royal law."""
    tr = land(trees=False); dais(); p = omar('happy'); wear(p); S = [sock(k) for k in (0, 3)]; g, un = scroll([('ROYAL LAW', .085, -.13), ('NOBODY', .105, -.28), ('HAS TO', .105, -.40), ('MATCH', .105, -.52)]); go = jumpers(herd(), [(x, y, ground(x, y)) for x in np.arange(-3.4, 3.5, .46) for y in (1.1, 1.6, 2.2, 2.9, 3.6)], 0); cam = Cam(33)
    def f(t, D):
        k = ease((t - .35) / .5); go(t, .3 + .7 * ease((t - 1.6) / .4)); put(p, 0, 0, pi, .517); [arm(p, j, 1.25, -.02, .35) for j in (0, 1)]; g.location = (0, -.40, 1.17); un(k); p['head'].rotation_euler = (-.06, .05 * math.sin(t * 5), .12 * math.sin(t * 2)); blink_p(p, t, (.5, 1.7)); [(sputs(s, x, -.25, -x * .4, .1 * abs(math.sin(t * 7 + i))), wave(s, t, i)) for i, (s, x) in enumerate(zip(S, (-.72, .72)))]; e = ease(t / D); cam.put(lerp((.15, -2.75, 1.45), (0, -2.35, 1.3), e), (0, 0, 1.08), None, .004, t)
    return f
def s_match():
    """Odd pairs, dancing."""
    tr = land(); P = [(0, 1), (3, 5), (4, 2), (6, 7), (1, 3)]; S = [(sock(a), sock(b), empty()) for a, b in P]; X = [(0, -.1), (-.78, .7), (.80, .75), (-.35, 1.7), (.62, 2.0)]; ht = mat('heart', '#ff3a6a', .3, coat=.6, emit=.4); HT = []
    for a, b, g in S: a['root'].parent = g; b['root'].parent = g; h = empty(); blob([((q * .030, 0, .012), (.040, .022, .036)) for q in (1, -1)] + [((0, 0, -.022), (.034, .020, .034)), ((0, 0, -.045), (.016, .014, .020))], .007, 4, 'ht').data.materials.append(ht); o = [o for o in bpy.data.objects if o.name.startswith('ht')][-1]; o.parent = h; HT.append(h)
    cf = confetti(60); cam = Cam(31)
    def f(t, D):
        tr(t); cf(t)
        for i, ((a, b, g), (x, y), h) in enumerate(zip(S, X, HT)): g.location = (x, y, ground(x, y) + .10 * abs(math.sin(t * 8 + i))); g.scale = (1.25,) * 3; g.rotation_euler.z = .9 * math.sin(t * 4 + i * 1.3); sputs(a, -.15, 0, .5); sputs(b, .15, 0, -.5); [wave(s, t, i, 1.1) for s in (a, b)]; a['root'].rotation_euler.y = .14 * math.sin(t * 8 + i); b['root'].rotation_euler.y = .14 * math.sin(t * 8 + i); u = (t * .9 + i * .23) % 1; h.location = (x + .05 * math.sin(t * 5 + i), y, .80 + .5 * u); h.scale = (1.4 * math.sin(pi * u) + .001,) * 3
        e = ease(t / D); cam.put(lerp((-.25, -2.2, 1.15), (.2, -2.7, 1.5), e), (0, .5, .62), None, .006, t)
    return f

# ---------- school ----------
def odd(p, faces=True):
    """Two different long socks over the shins, with faces."""
    for k, c in zip(p['knees'], (0, 3)):
        a, b, d, _ = KINDS[c]; kn = dict(rough=.95, sheen=.7, bump=.9, bump_scale=75); [cyl(.084, .041, (0, -.004, -.355 + .040 * i), mat('sk' + (a, b)[i % 2], (a, b)[i % 2], **kn), parent=k) for i in range(7)]; _torus(.080, .016, (0, -.004, -.075), mat('sk' + d, d, **kn), k)
        if faces: w, kk = mat('eyew', '#ffffff', .15, coat=1), mat('coal', '#15161a', .05, coat=1); [(ball((.027, .014, .032), (q * .030, .078, -.19), w, k, seg=20), ball((.014, .008, .018), (q * .028, .090, -.19), kk, k, seg=14)) for q in (1, -1)]; tube([(-.018, .083, -.245), (0, .086, -.256), (.018, .083, -.245)], .004, kk, k)
def pack(p, socks=True):
    m = mat('pk', '#2f8f7a', .8, sheen=.3, bump=.3, bump_scale=60); b = blob([((0, -.17, .26), (.15, .09, .18)), ((0, -.19, .16), (.15, .10, .12)), ((0, -.16, .38), (.13, .08, .10))], .013, 6, 'pack'); b.data.materials.append(m); b.parent = p['body']; box((.20, .04, .13), (0, -.285, .17), mat('pk2', '#ffc22e', .8), parent=p['body'], bevel=.02); [tube([(q * .11, -.10, .48), (q * .115, .06, .50), (q * .12, .125, .36), (q * .13, .05, .18), (q * .12, -.1, .14)], .018, mat('pk2', '#ffc22e', .8), p['body']) for q in (1, -1)]; S = []
    if socks:
        for k, x, y, z, a in ((1, -.15, -.19, .10, -.35), (4, .0, -.22, .17, 0), (5, .15, -.19, .11, .35)): s = sock(k, 'happy', True, .95); s['root'].parent = p['body']; s['root'].location = (x, y, z); s['root'].rotation_euler = (0, a, 0); S.append(s)
    return S
def street(back=False):
    sky('#3f9fe8', '#a8dcf8', '#f4fbff', .95); sun((.8, 0, .55), 4.6, '#fff0cc', .01); sun((1.0, 0, -.7), 1.4, '#ffe8d4', .3); box((80, 80, .1), (0, 20, -.07), mat('grass', '#68b53a', .9, bump=.9, bump_scale=3, vary=.35)); box((2.4, 60, .1), (0, 12, -.05), mat('path', '#e8dcc4', .9, bump=.3, bump_scale=6)); [box((2.4, .03, .11), (0, y, -.05), mat('pathl', '#c8b898', .9)) for y in range(-10, 16)]; br = mat('sbric', '#d8683a', .9, bump=.5, bump_scale=6, vary=.12); w = mat('bwh', '#ffffff', .6); box((15, 5, 5), (0, 17, 2.5), br); box((15.4, 5.4, .35), (0, 17, 5.1), w, bevel=.05); box((4.2, .6, 6.6), (0, 14.4, 3.3), br); me = bpy.data.meshes.new('gb'); me.from_pydata([(-2.3, 14.0, 6.5), (2.3, 14.0, 6.5), (0, 14.0, 8.0), (-2.3, 15, 6.5), (2.3, 15, 6.5), (0, 15, 8.0)], [], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)]); me.materials.append(w); o = bpy.data.objects.new('gb', me); bpy.context.collection.objects.link(o); wn = mat('fwin', '#bfe4ff', .1, coat=1); [(box((1.3, .1, 1.3), (x, 14.48, z), wn), box((1.5, .08, .1), (x, 14.44, z - .7), w)) for x in (-6.2, -4.2, 4.2, 6.2) for z in (1.5, 3.7)]; [box((.9, .1, 2.3), (x, 14.07, 1.15), mat('sdr', '#2f5f9a', .5), bevel=.02) for x in (-.48, .48)]; box((3.4, .08, .75), (0, 14.05, 4.4), w, bevel=.03); text('SCHOOL', .52, (0, 13.99, 4.4), mat('sct', '#2f5f9a', .6), depth=.02); ball((.5, .08, .5), (0, 14.06, 5.75), w); [box((.04, .03, l), (q * .09, 13.96, 5.75 + l * .35), mat('ink', '#2a1c14', .7), (0, q, 0)) for q, l in ((1, .28), (-.5, .36))]; T = Copies(tree((0, 0, 0), 5, None, 3, '#4c9434')); [T.add((x, y, 0), x, s) for x, y, s in ((-4.5, 7, .8), (4.8, 8, .9), (-6.5, 11, 1.0), (7, 11.5, 1.0))]
KIDS = [dict(skin='#f0c9a4', hair='#a85a2a', shirt='#4fa8f0', pants='#3a3040', style='long'), dict(skin='#e0a882', hair='#3a2418', shirt='#3fae5a', pants='#5a4a3a', style='short'), dict(skin='#c98a62', hair='#1c120e', shirt='#e0507a', pants='#34507a', style='bun')]
def s_school():
    """Two different socks, all the way down the street."""
    street(); p = omar('happy', False); odd(p); pack(p, False); K = [person(face=f, scale=.66, head=1.45, **k) for f, k in zip(('wow', 'happy', 'happy'), KIDS)]; [stand(k) for k in K]; cam = Cam(32)
    def f(t, D):
        y = 3.0 - 1.05 * t; z = walk(p, t, 2.0, .5); put(p, 0, y, pi, z * .66 + .03); p['head'].rotation_euler = (0, .07 * math.sin(t * 6), .12 * math.sin(t * 2)); blink_p(p, t, (.8, 2.2))
        for i, (k, x, yy) in enumerate(zip(K, (-1.5, 1.55, 1.9), (2.6, 1.9, 3.8))): put(k, x, yy, math.atan2(-(0 - x), (y - 1 - yy))); arm(k, i % 2, 2.5 + .2 * math.sin(t * 10), -.4, .3); k['head'].rotation_euler = (-.18, 0, 0)
        e = ease(t / D); cam.put((lerp(.5, .1, e), y - lerp(2.1, 2.5, e), lerp(.42, .95, e)), (0, y, lerp(.45, .78, e)), None, .006, t)
    return f
def s_every():
    """From behind: nobody left behind."""
    street(); p = omar('happy', False); odd(p, False); S = pack(p); cam = Cam(33)
    def f(t, D):
        y = .5 + .95 * t; z = walk(p, t, 2.0, .45); put(p, 0, y, 0, z * .66 + .03); p['head'].rotation_euler = (0, .06 * math.sin(t * 6), .25 * math.sin(t * 2)); [(wave(s, t, i * 1.5, 1.2), setattr(s['root'].location, 'z', (.12, .17, .13)[i] + .03 * abs(math.sin(t * 7 + i)))) for i, s in enumerate(S)]; e = ease(t / D); cam.put((lerp(.35, -.1, e), y - lerp(1.8, 2.4, e), lerp(1.25, 1.3, e)), (0, y, lerp(.86, .92, e)), None, .005, t)
    return f
def s_cta():
    """Check the dryer."""
    laundry(); g, d, l = dryer((0, .9, 0), 0); K = (3, 0, 1, 5); S = [sock(k) for k in K]; A = [sock(4), sock(6)]; cam = Cam(36)
    def f(t, D):
        k = ease((t - .35) / .4); d.rotation_euler.z = -2.0 * k; l.data.energy = 14
        for i, s in enumerate(S): x, z = ((-.125, .33), (.02, .30), (.15, .34), (.02, .36))[i]; u = ease((t - .55 - .12 * i) / .3); s['root'].scale = (.78,) * 3; sputs(s, x, lerp(1.1, (.52, .48, .53, .70)[i], u), 0, z + .025 * abs(math.sin(t * 8 + i * 1.2)) + (.07 if i == 3 else 0)); wave(s, t, i * 1.7, 1.1)
        for i, (s, x) in enumerate(zip(A, (-.50, .46))): u = ease((t - 1.5 - .3 * i) / .35); sputs(s, x * (.4 + .6 * u), .18 - .0 * u, -x * .5, .35 * math.sin(pi * u) + .06 * abs(math.sin(t * 8 + i)) * u); s['root'].scale = (max(.001, .95 * min(1, u * 3)),) * 3; wave(s, t, i)
        e = ease(t / D); cam.put(lerp((.25, -2.1, .95), (.0, -1.75, .85), e), (0, .5, .56), None, .004, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
