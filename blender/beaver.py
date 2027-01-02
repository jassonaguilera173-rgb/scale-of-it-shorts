"""Episode: Idaho Threw 76 Beavers Out of an Airplane.  Usage: python beaver.py SHOT OUT_DIR [first] [last] [step] [--draft]
Everybody faces +Y at rest and is turned to the camera at -Y. Every beaver we show is fine."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from octopus import pt, see_through, pane
from pizza import text
from beards import hnd, cam_face
from vampire import grid
from kit2 import water_mat
FPS = 24
SHOTS = {'fall': 1.9, 'relax': 1.9, 'approve': 1.65, 'idaho': 1.65, 'herd': 3.5, 'deep': 1.5, 'mules': 2.95, 'elmo': 2.85, 'chutes': 3.6, 'build': 2.15, 'pops': 2.15, 'gero': 3.1, 'drop': .55, 'pop': .7, 'waddle': 1.05, 'up': 1.2, 'pair': 2.15, 'jump': 2.25, 'safe': 2.25, 'check': 2.2, 'homes': 2.4, 'move': 3.6, 'cta': 4.0}
FAST = {'fall', 'drop', 'pop', 'pops', 'up', 'build', 'approve'}
RR = lambda s: random.Random(s)
# ---------- cast ----------
def beaver(s=1.0, col='#8a5230', gog=False, old=False, scarf=None):
    """A chunky upright beaver, about 0.8 tall at s = 1."""
    f = mat('bv' + col, col, .9, sheen=.6, bump=1.1, bump_scale=38, vary=.25); b = mat('bvb', '#d9ab78', .9, sheen=.5, bump=.9, bump_scale=38); dk = mat('bvd', '#4a2c20', .7, bump=.5, bump_scale=30); root = empty(name='beaver'); root.scale = (s,) * 3; body = empty((0, 0, .10), root)
    o = blob([((0, 0, .17), (.215, .195, .20)), ((0, .01, .34), (.165, .15, .15)), ((0, -.05, .12), (.20, .19, .13))], .016, 6, 'bb'); o.data.materials.append(f); o.parent = body; ball((.155, .10, .175), (0, .115, .19), b, body)
    h = empty((0, .03, .46), body); o = blob([((0, 0, .11), (.155, .145, .135)), ((0, .09, .07), (.105, .09, .08)), ((.09, .05, .06), (.06, .06, .055)), ((-.09, .05, .06), (.06, .06, .055))], .012, 6, 'bh'); o.data.materials.append(f); o.parent = h; [ball((.060, .055, .045), (q * .043, .150, .055), b, h) for q in (1, -1)]; ball((.036, .028, .026), (0, .190, .095), mat('nos', '#1c1214', .25, coat=.8), h); tw = mat('bvt', '#ffc88a' if not old else '#f0a860', .3, coat=.6); [box((.033, .014, .058), (q * .018, .168, -.005), tw, (.12, 0, 0), h, .005) for q in (1, -1)]
    E = []
    for q in (1, -1): e = empty((q * .070, .118, .150), h); ball((.036, .026, .043), (0, 0, 0), mat('eyew', '#ffffff', .15, coat=1), e, (0, 0, -q * .35), 24); ball((.022, .015, .029), (q * .002, .018, 0), mat('pupil', '#15121a', .1, coat=1), e, (0, 0, -q * .35), 20); ball(.008, (q * .004 + .008, .032, .012), mat('wht', '#ffffff', .6, emit=.4), e, seg=10); E.append(e); ball((.042, .022, .042), (q * .128, -.03, .215), f, h); ball((.026, .014, .026), (q * .130, -.010, .215), b, h, seg=16); tube([(q * .035, .150, .208), (q * .075, .135, .218), (q * .108, .105, .208)], .009, dk, h, [.6, 1, .6]); [tube([(q * .06, .17, .05 + .012 * k), (q * .17, .15, .045 + .03 * k)], .0022, mat('whk', '#f8f0e4', .6), h) for k in (-1, 0, 1)]
    if old: [ball((.030, .016, .014), (q * .075, .140, .212), mat('gry', '#e8e0d4', .9), h) for q in (1, -1)]; ball((.07, .03, .03), (0, .165, .022), mat('gry', '#e8e0d4', .9), h)
    if gog: lt = mat('gogl', '#5a3420', .6); [(_torus(.052, .012, (q * .072, .150, .152), lt, h, (pi / 2, 0, -q * .4))) for q in (1, -1)]; [ball((.047, .008, .047), (q * .073, .152, .152), pane(.75, (.8, .95, 1, 1)), h, (0, 0, -q * .4), 20) for q in (1, -1)]; t = _torus(.158, .014, (0, -.01, .155), lt, h); t.scale = (1, 1, 1.2)
    arms, elb = [], []
    for q in (1, -1): a = empty((q * .150, .05, .345), body); arms.append(a); tube([(0, 0, .01), (q * .012, 0, -.07), (q * .012, 0, -.13)], .046, f, a, [1.1, 1, .8]); e = empty((q * .012, 0, -.13), a); elb.append(e); tube([(0, 0, .01), (0, 0, -.09)], .036, f, e); ball((.036, .030, .040), (0, .006, -.115), dk, e, seg=20)
    F = []
    for q in (1, -1): l = empty((q * .115, .03, 0), root); F.append(l); ball((.075, .12, .035), (0, .06, .035), dk, l); [ball((.018, .03, .016), (k * .038, .17 - abs(k) * .012, .03), dk, l, seg=12) for k in (-1, 0, 1)]
    t = empty((0, -.17, .10), body); ta = ball((.135, .25, .024), (0, -.22, -.04), mat('btail', '#3a2a2c', .7, bump=2.2, bump_scale=60), t, (.18, 0, 0))
    if scarf: c = mat('sc' + scarf, scarf, .9, sheen=.6, bump=.4, bump_scale=40); k = _torus(.125, .035, (0, .02, .435), c, body); ball((.04, .03, .03), (.05, .145, .42), c, body); tl = ball((.035, .018, .09), (.07, .150, .34), c, body, (0, -.2, 0))
    p = dict(root=root, body=body, head=h, arms=arms, elbows=elb, feet=F, tail=t, eyes=E); rest(p); return p
def rest(p, t=0): p['body'].rotation_euler = (0, 0, 0); p['body'].location.z = .10; p['head'].rotation_euler = (0, 0, 0); [arm(p, i, .85, -.15, 1.0) for i in (0, 1)]; [setattr(f, 'location', (q * .115, .03, 0)) for f, q in zip(p['feet'], (1, -1))]; p['tail'].rotation_euler = (.08 * math.sin(t * 5), 0, 0)
def paw(p, i): return hnd(p, i, (0, .02, -.14))
def waddle(p, t, f=2.4):
    rest(p); w = 2 * pi * f / 2 * t; p['body'].rotation_euler = (0, .16 * math.sin(w), .12 * math.sin(w)); p['head'].rotation_euler = (0, -.10 * math.sin(w), 0); p['tail'].rotation_euler = (0, 0, .35 * math.sin(w + .8)); [setattr(l, 'location', (q * .115, .03 + .09 * math.sin(w + k), .05 * max(0, math.cos(w + k)))) for l, q, k in zip(p['feet'], (1, -1), (0, pi))]; [arm(p, i, .5 + .35 * math.sin(w + i * pi), .25, .6) for i in (0, 1)]; return .02 * abs(math.sin(w))
def wink(p, t, *ts): k = max([max(0, 1 - abs(t - b) / .09) for b in ts] + [0]); [setattr(e, 'scale', (1, 1, 1 - .9 * k)) for e in p['eyes']]
def squint(p, k): [setattr(e, 'scale', (1, 1, 1 - .9 * k)) for e in p['eyes']]
def put(p, x, y, z=0, yaw=0): p['root'].location = (x, y, z); p['root'].rotation_euler = (0, 0, pi + yaw)
def elmo(face='happy'):
    p = person(skin='#eab894', hair='#8a5a34', shirt='#b8452f', pants='#4a5a6a', shoes='#5a3a24', style='short', face=face, scale=1.06, stache='#8a5a34', collar='#b8452f'); lids(p); m = mat('hatr', '#7a7a4a', .8, sheen=.4, bump=.2); h = p['head']; o = cyl(.30, .016, (0, 0, .262), m, parent=h); o.scale.y = 1.05; cyl(.165, .13, (0, -.01, .33), m, .145, h); _torus(.163, .016, (0, -.01, .285), mat('hband', '#4a2f1c', .6), h); ck = mat('chk3', '#7a2a1c', .9); [box((.016, .004, .40), (x, .124, .22), ck, (-.03, 0, 0), p['body']) for x in (-.09, .09)]; cyl(.03, .008, (.085, .122, .36), mat('badge', '#f0c02a', .25, .9), parent=p['body'], rot=(pi / 2, 0, 0)); return p
# ---------- props ----------
ST = (('#fdf6e4', '#ff9a3a'), ('#fdf6e4', '#e8543f'), ('#fdf6e4', '#4f9fd8'), ('#fdf6e4', '#f0c02a'))
def chute(r=1.0, i=0, drop=1.5, parent=None, detail=1):
    """Canopy whose lines meet at the origin."""
    g = empty(parent=parent); n = 12; ms = [mat('ch%d%d' % (i % 4, k), c, .85, sheen=.5, sss=.25, emit=.10) for k, c in enumerate(ST[i % 4])]; nu, nv = n * (6 if detail else 3) + 1, 9 if detail else 6; V = []
    for j in range(nv):
        for a in range(nu): th = a / (nu - 1) * 2 * pi; u = j / (nv - 1); b = abs(math.sin(th * n / 2)); q = r * math.sin(u * 1.45) * (1 + .05 * b * u); V.append((q * math.cos(th), q * math.sin(th), drop + r * .74 * math.cos(u * 1.45) - .09 * r + .07 * r * b * (u > .95)))
    me = bpy.data.meshes.new('can'); me.from_pydata(V, [], [(j * nu + a, j * nu + a + 1, (j + 1) * nu + a + 1, (j + 1) * nu + a) for j in range(nv - 1) for a in range(nu - 1)]); [me.materials.append(m) for m in ms]; per = (nu - 1) // n; [(setattr(f, 'material_index', (k % (nu - 1)) // per % 2), setattr(f, 'use_smooth', True)) for k, f in enumerate(me.polygons)]; o = bpy.data.objects.new('can', me); bpy.context.collection.objects.link(o); o.parent = g; ln = mat('lin', '#f4ecd8', .8); [tube([(0, 0, 0), (r * .99 * math.cos(a), r * .99 * math.sin(a), drop + .03 * r)], .006 if detail else .010, ln, g) for a in (k * 2 * pi / (n if detail else 6) for k in range(n if detail else 6))]; return g
def crate(s=1.0, parent=None):
    """Two halves hinged along the bottom; open(g, a) swings them apart."""
    g = empty(parent=parent); g.scale = (s,) * 3; w, d, h, k = .46, .56, .46, .03; H = []; pl = [mat('plk%d' % i, c, .8, bump=.5, bump_scale=10, vary=.2) for i, c in enumerate(('#c99558', '#b9834a', '#d6a468'))]
    for q in (1, -1):
        e = empty((0, 0, 0), g); H.append(e); [box((k, d, h / 3 - .006), (q * (w - k / 2), 0, h / 6 + i * h / 3), pl[i], parent=e, bevel=.004) for i in range(3)]; [box((w - k, k, h / 3 - .006), (q * (w - k) / 2, r * (d / 2 - k / 2), h / 6 + i * h / 3), pl[(i + 1) % 3], parent=e, bevel=.004) for i in range(3) for r in (1, -1)]; box((w, d, k), (q * w / 2, 0, k / 2), pl[1], parent=e); [box((.05, k * 1.4, h), (q * (w - .05), r * (d / 2 + .002), h / 2), pl[2], parent=e, bevel=.004) for r in (1, -1)]; [ball(.010, (q * (w - .05), -(d / 2 + .024), z), mat('nail', '#4a4f58', .3, .9), e, seg=8) for z in (.07, .23, .39)]
    g['h'] = 1; return g, H
def opn(H, a): [setattr(e.rotation_euler, 'y', q * a) for e, q in zip(H, (1, -1))]
def label(g, s='BEAVER', s2='THIS WAY UP'): text(s, .115, (0, -.300, .28), mat('ink', '#1d2440', .8), parent=g, depth=.002); text(s2, .055, (0, -.300, .15), mat('redt', '#d8322a', .6), parent=g, depth=.002)
class Aero:
    """Small 1940s cargo plane, nose toward +Y."""
    def __init__(s, k=1.0):
        g = s.g = empty(); g.scale = (k,) * 3; a, r = mat('alu', '#dfe6ec', .25, .7, bump=.1), mat('red', '#e0452e', .35, coat=.5); dk = mat('glz', '#2a4a66', .1, coat=1); o = lathe([(0, 2.3), (.20, 2.2), (.42, 1.9), (.55, 1.3), (.58, .4), (.55, -.6), (.36, -1.8), (.16, -2.7), (0, -2.8)], a, parent=g); o.rotation_euler = (-pi / 2, 0, 0); st = lathe([(.585, .5), (.590, .3), (.59, 0), (.575, -.3)], r, parent=g); st.rotation_euler = (-pi / 2, 0, 0)
        box((7.0, .95, .10), (0, .55, .48), a, parent=g, bevel=.04); [box((.9, .96, .105), (q * 3.05, .55, .48), r, parent=g, bevel=.04) for q in (1, -1)]; box((2.3, .55, .07), (0, -2.35, .12), a, parent=g, bevel=.03); [box((.07, .62, .85), (q * 1.1, -2.42, .35), r, parent=g, bevel=.03) for q in (1, -1)]; [box((.40, .05, .24), (q * .22, 1.72, .36), dk, (-.75, 0, q * .25), g, .02) for q in (1, -1)]; [ball((.03, .13, .12), (q * .56, .95 - .42 * i, .12), dk, g, seg=18) for q in (1, -1) for i in range(4)]; s.P = []
        for q in (1, -1): e = ball((.22, .62, .22), (q * 1.55, .85, .40), a, g); c = empty((q * 1.55, 1.50, .40), g); ball((.09, .14, .09), (0, 0, 0), r, c, seg=18); [box((.085, .02, .95), (0, .02, 0), mat('prp', '#2a2d33', .5), (0, b, 0), c, .01) for b in (0, pi / 2)]; s.P.append(c)
        box((.04, .72, .66), (-.565, -.35, -.02), mat('dor', '#1d2228', .9), parent=g); text('IDAHO', .30, (-.60, -1.25, .05), mat('ink', '#1d2440', .8), (pi / 2, 0, -pi / 2), g, .004)
    def spin(s, t): [setattr(c.rotation_euler, 'y', t * 41) for c in s.P]
# ---------- places ----------
def day(low='#eaf2ee'): sky('#2f86e0', '#9fd2f6', low, .95); sun((.85, .15, -.6), 4.6, '#fff0d0', .02); bpy.context.scene.view_settings.exposure = .62
def pines(L, seed=1):
    R = RR(seed); tk = mat('ptk', '#6a4630', .9); M = [mat('pn%d' % i, c, .95, bump=1.4, bump_scale=7, vary=.2) for i, c in enumerate(('#2f6f46', '#3f8450', '#28603f'))]; B = []
    for m in M:
        g = [cyl(.5 - .12 * i, .75, (0, 0, .75 + .42 * i), m, .03) for i in range(4)] + [cyl(.09, .5, (0, 0, .2), tk)]; [setattr(o, 'hide_render', False) for o in g]; B.append(g)
    for x, y, s in L:
        g = empty((x, y, 0)); g.scale = (s, s, s * R.uniform(.9, 1.25)); g.rotation_euler.z = R.uniform(0, 6)
        for o in B[R.randrange(3)]: c = o.copy(); bpy.context.collection.objects.link(c); c.parent = g
    [setattr(o, 'location', (0, 0, -99)) for g in B for o in g]
def peaks(y=60, seed=2, n=7, k=1.0, z=0):
    R = RR(seed); rk, sn = mat('pk', '#7a8fa8', .95, bump=1.2, bump_scale=1.5, vary=.25), mat('snw', '#ffffff', .8)
    for i in range(n): x = (i - (n - 1) / 2) * 13 * k + R.uniform(-3, 3); h, w = R.uniform(13, 21) * k, R.uniform(9, 13) * k; yy = y + R.uniform(-6, 8); cyl(w, h, (x, yy, h / 2 + z), rk, .05, rot=(0, 0, R.uniform(0, 6))); cyl(w * .345, h * .34, (x, yy, h * .835 + z), sn, .05, rot=(0, 0, R.uniform(0, 6)))
def puffy(L): m = cloud_mat(); return [cloud(l, s, m, i) for i, (l, s) in enumerate(L)]
def meadow(stream=True, tr=True, seed=3):
    day(); box((240, 200, .2), (0, 90, -.1), mat('mdw', '#86c256', .95, vary=.35, bump=.6, bump_scale=4)); peaks(); R = RR(seed); tr and pines([(s * R.uniform(3.2, 13), R.uniform(8, 30), R.uniform(1.0, 1.9)) for s in (1, -1) for _ in range(20)], seed); puffy((((-20, 80, 30), 6), ((16, 85, 36), 7)))
    if stream:
        wm = water_mat('#2f9fc8', 1.2, .4, .1, .08, 'strm'); wm = wm[0] if isinstance(wm, tuple) else wm; cx = lambda v: 1.9 - 2.6 * v + .9 * math.sin(v * 7); grid(lambda u, v: (cx(v) + (u - .5) * (1.5 + 1.0 * v), 2.6 + 26 * v, .012), 2, 40, wm); [ball((R.uniform(.12, .28), R.uniform(.1, .2), R.uniform(.08, .15)), (cx(v) + s * (.80 + .5 * v), 2.6 + 26 * v, .03), mat('rk%d' % (i % 2), ('#a8a49c', '#8a8a90')[i % 2], .9, bump=.6), seg=16) for i, v in enumerate(k / 26 for k in range(26)) for s in (1, -1) if v < .5]
    C = ('#ff6a8a', '#ffd23f', '#ffffff', '#b07af0'); [(tube([(x, y, 0), (x, y, .16)], .006, mat('stm', '#4f9a3f', .9)), ball((.034, .034, .022), (x, y, .17), mat('fw' + C[i % 4], C[i % 4], .8), seg=10)) for i, (x, y) in enumerate((R.uniform(-3, 3), R.uniform(1.6, 7)) for _ in range(46)) if stream is False or x < .7]
def office():
    sky('#8fb8d8', '#e8ddc4', '#a88a60', .6); w = mat('ofw', '#d9b98a', .9, bump=.3, bump_scale=3); box((8, .2, 5), (0, 3.4, 2.5), w); [box((.02, .22, 5), (-3.9 + .6 * i, 3.39, 2.5), mat('ofg', '#b8925f', .9)) for i in range(14)]; box((8, 8, .1), (0, 1, -.05), mat('off', '#8a5a34', .6, bump=.2, coat=.2)); wt = mat('trim', '#fffaf0', .5); box((1.5, .08, 1.25), (-.95, 3.27, 2.15), wt); box((1.36, .08, 1.11), (-.95, 3.25, 2.15), mat('skw', '#9fd8f8', .5, emit=1.1)); cyl(.40, .02, (-1.2, 3.20, 1.78), mat('pk2', '#6f8aa8', .9), .0, None, (pi / 2, 0, 0)) and None; [box((.05, .1, 1.11), (-.95, 3.22, 2.15), wt), box((1.36, .1, .05), (-.95, 3.22, 2.15), wt)]
    m = empty((1.05, 3.26, 2.1)); box((1.15, .05, 1.35), (0, 0, 0), mat('mapb', '#f2e4bc', .8), parent=m); v = [(-.32, -.5), (.38, -.5), (.38, -.12), (.15, -.05), (.02, .12), (-.12, .2), (-.12, .55), (-.24, .55), (-.24, .1), (-.32, -.05)]; me = bpy.data.meshes.new('id'); me.from_pydata([(x * 1.1, -.035, z * 1.1) for x, z in v], [], [tuple(range(len(v)))]); me.materials.append(mat('idg', '#6fae5a', .8)); o = bpy.data.objects.new('id', me); bpy.context.collection.objects.link(o); o.parent = m; ball(.035, (.02, -.05, -.05), mat('pin', '#ff2f2a', .3, emit=.5, coat=1), m, seg=14)
    area((1.4, -2, 3.0), (0, 1.5, 1.2), 1.8, 190, '#fff0d8'); area((-2.4, .4, 2.4), (0, 2, 1.2), 1.4, 80, '#cfe4ff'); bpy.context.scene.view_settings.exposure = .55
def desk(y=1.5, z=.95, w=2.3): wt = mat('dskw', '#7a4a2a', .5, bump=.2, coat=.3); box((w, .85, .07), (0, y, z - .035), wt, bevel=.015); box((w - .1, .05, z - .07), (0, y - .36, z / 2), wt, bevel=.01); return wt
# ---------- shots ----------
def sky_(low=True): day('#dfeeff'); box((600, 600, 1), (0, 200, -46), mat('far', '#7fb85a', .95, vary=.5, bump_scale=.12)); peaks(90, 4, 9, 1.6, -46); return puffy((((-10, 34, -6), 5), ((12, 40, 5), 6), ((3, 60, -12), 9), ((-20, 70, 10), 8), ((6, 22, -11), 4)))
def s_fall():
    C = sky_(); A = Aero(.9); g, H = crate(1.25); opn(H, .03); p = beaver(1.25, gog=True, old=True); R = RR(2); S = [(tube([(0, 0, -.5), (0, 0, .5)], .012, mat('spd', '#ffffff', .5, emit=.9)), R.uniform(-1.6, 1.6), R.uniform(1.6, 5), R.random()) for _ in range(20)]; cam = Cam(31)
    def f(t, T):
        A.spin(t); A.g.location = (1.1 - .9 * t, 8.0, 4.2 + .5 * t); A.g.rotation_euler = (.05, .12, 1.25); k = min(1, t / .25); tw = .28 * math.sin(t * 5); g.location = (.04 * math.sin(t * 9), 3.0, lerp(2.4, .55, k) + .08 * math.sin(t * 7)); g.rotation_euler = (.10 + .05 * math.sin(t * 6), tw, .25 * math.sin(t * 2.5)); rest(p); p['root'].location = g.matrix_world @ Vector((0, 0, .02)) if t > .01 else g.location; bpy.context.view_layer.update(); p['root'].matrix_world = g.matrix_world @ Matrix.Translation((0, 0, .02)) @ Matrix.Rotation(pi, 4, 'Z'); [arm(p, i, 2.9 + .15 * math.sin(t * 30 + i), -.55, .2) for i in (0, 1)]; p['head'].rotation_euler = (.12, .1 * math.sin(t * 8), .25 * math.sin(t * 4)); wink(p, t, .9)
        for o, x, y, q in S: a = (q + t * 2.2) % 1; o.location = (x, y, -2 + 6 * a)
        cam.put(lerp((.3, -1.5, .95), (.05, -.9, .80), ease(t / T)), lerp((.05, 3, 1.35), (0, 3, 1.05), ease(t / .6)), None, .02, t)
    return f
from mathutils import Matrix
def hang(g, H, p, c, x, y, z, t, ph=0, s=1.0, a=.16):
    """Crate with its beaver, swinging under the canopy; c hangs at the rim of the box."""
    w = a * math.sin(t * 2.1 + ph); M = Matrix.Translation((x, y, z + 2.0 * s)) @ Matrix.Rotation(w, 4, 'Y') @ Matrix.Translation((0, 0, -2.0 * s)) @ Matrix.Rotation(.15 * math.sin(t + ph), 4, 'Z'); g.matrix_world = M @ Matrix.Scale(s, 4)
    if p: p['root'].matrix_world = M @ Matrix.Translation((0, .0, .03 * s)) @ Matrix.Rotation(pi, 4, 'Z') @ Matrix.Scale(s * .92, 4)
    if c: c.matrix_world = M @ Matrix.Translation((0, 0, .46 * s)) @ Matrix.Scale(s, 4)
def s_relax():
    """Thumbs up from the patient."""
    sky_(); g, H = crate(); p = beaver(gog=True, old=True); c = chute(1.25, 0, 1.55); cam = Cam(32)
    def f(t, T):
        z = .55 - .16 * t; hang(g, H, p, c, 0, 3.0, z, t, .5, 1.15, .11); k = ease((t - .05) / .3); bpy.context.view_layer.update(); c.matrix_world = c.matrix_world @ Matrix.Diagonal((k * (1 + .12 * math.exp(-max(0, t - .3) * 6) * math.sin((t - .3) * 20)) + .05,) * 2 + (1, 1)); rest(p, t); arm(p, 0, lerp(.9, 2.5, ease((t - .6) / .25)), -.55 - .15 * math.sin(t * 9), .3); arm(p, 1, 1.1, -.1, .9); p['head'].rotation_euler = (.03, .10 * math.sin(t * 3), .12 * math.sin(t * 2)); wink(p, t, 1.2); cam.put(lerp((.15, -2.3, .9), (.02, -2.0, 1.0), ease(t / T)), lerp((0, 3, 1.75), (0, 3, 1.50), ease(t / T)), None, .008, t)
    return f
def s_approve():
    """Stamp."""
    office(); desk(1.45, .95, 3); pa = empty((0, 1.28, .962)); pa.rotation_euler.z = -.06; box((.74, .92, .006), (0, 0, 0), mat('ppr', '#fffdf4', .8), parent=pa); ik = mat('ink', '#1d2440', .8); fl = (0, 0, 0); text('DROP BEAVERS', .088, (0, .33, .005), ik, fl, pa, .001); text('FROM PLANE?', .088, (0, .215, .005), ik, fl, pa, .001); [box((.56, .012, .002), (0, .11 - .065 * i, .005), mat('inkl', '#a89f8c', .9), parent=pa) for i in range(3)]; ap = empty((.0, -.24, .007), pa); ap.rotation_euler.z = .16; rd = mat('redt', '#e0322a', .6, emit=.1); text('APPROVED', .125, (0, 0, 0), rd, fl, ap, .001); [box(s, c, rd, parent=ap) for s, c in (((.72, .016, .003), (0, .085, 0)), ((.72, .016, .003), (0, -.085, 0)), ((.016, .185, .003), (.355, 0, 0)), ((.016, .185, .003), (-.355, 0, 0)))]; st = empty(); wd = mat('stpw', '#8a3a24', .35, coat=.5); box((.74, .20, .07), (0, 0, .035), wd, parent=st, bevel=.015); cyl(.035, .16, (0, 0, .14), wd, parent=st); ball((.065, .065, .055), (0, 0, .24), wd, st); sl = tube([(.0, -.0, .24), (.18, -.35, .42), (.3, -1.0, .6)], .075, mat('slv', '#3f6f9a', .8, sheen=.4), st); ball((.085, .075, .065), (.02, -.03, .27), mat('skin', '#e0a882', .5, sss=.25), st); cam = Cam(34)
    def f(t, T): d = ease(t / .42) if t < .42 else 1 - ease((t - .58) / .4); d = d ** 2; bpy.context.view_layer.update(); b = ap.matrix_world.translation; st.location = (b.x + .35 * (1 - d), b.y - .18 * (1 - d), .97 + .62 * (1 - d)); st.rotation_euler = (.3 * (1 - d), 0, .10); [setattr(o, 'hide_render', t < .44) for o in ap.children]; sh = .02 * (.42 < t < .58); cam.put(lerp((.15, .15, 2.15), (.0, .35, 2.1), ease(t / T)), (0, 1.27, .95), None, .004 + sh, t)
    return f
def s_idaho():
    meadow(); g = empty((0, 3.0, 0)); wd = mat('sgn', '#9a6a3c', .8, bump=.4, vary=.2); [box((.13, .13, 1.7), (q * .72, .05, .85), wd, parent=g, bevel=.02) for q in (1, -1)]; box((1.95, .10, .95), (0, 0, 1.45), wd, parent=g, bevel=.04); wt = mat('wht', '#ffffff', .6, emit=.4); text('IDAHO', .40, (0, -.055, 1.60), wt, parent=g, depth=.012); text('1948', .28, (0, -.055, 1.20), mat('brY', '#ffd23f', .5, emit=.5), parent=g, depth=.012); p = beaver(1.0); cam = Cam(31)
    def f(t, T): k = ease((t - .35) / .3); rest(p, t); put(p, .55, 3.02, 1.88 - .62 * (1 - k), .15); [arm(p, i, 1.2, .05, .6) for i in (0, 1)]; p['head'].rotation_euler = (.05, .1 * math.sin(t * 5), -.3 * math.sin(t * 3)); wink(p, t, 1.0); cam.put(lerp((.5, -1.9, 1.1), (.1, -1.2, 1.35), ease(t / T)), lerp((0, 3, 2.1), (0, 3, 1.62), ease(t / T)), None, .008, t)
    return f
def crowd(n, f, s=.8, seed=4): R = RR(seed); C = ('#8a5230', '#7a4628', '#9a6238', '#6f4026'); P = [beaver(s * R.uniform(.88, 1.1), C[i % 4], scarf=(None, '#e0453a', None, '#3f7fd0', None, '#ffc83a')[i % 6]) for i in range(n)]; return P
def s_herd():
    """Seventy-six tenants, one orchard."""
    meadow(False, False); hs = empty((-2.1, 8.5, 0)); box((3.2, 2.6, 2.2), (0, 0, 1.1), mat('hsw', '#f2e4c4', .9), parent=hs); [box((2.2, 3.1, .14), (q * .85, 0, 2.75), mat('hsr', '#b8452f', .8, bump=1, bump_scale=8), (0, q * .72, 0), hs) for q in (1, -1)]; box((.6, .06, 1.3), (0, -1.32, .65), mat('hdr', '#3f6f5a', .6), parent=hs); [box((.6, .06, .6), (q * 1.0, -1.32, 1.25), mat('hwnd', '#7fb4d8', .15, coat=.5), parent=hs) for q in (1, -1)]; bk, lf = mat('abk', '#8a6242', .9), mat('alf', '#6fae45', .95, bump=1.5, bump_scale=5); R = RR(3); TR = []
    for x, y in ((1.25, 4.6), (2.9, 7.0), (-3.1, 5.6)): g = empty((x, y, 0)); cyl(.13, .55, (0, 0, .95), bk, parent=g); ball((.75, .7, .62), (0, 0, 1.7), lf, g); [ball(.06, (.7 * math.cos(a) * .9, -.55 + .1 * math.sin(a * 3), 1.65 + .35 * math.sin(a)), mat('apl', '#f0322a', .3, coat=.6), g, seg=12) for a in (i * .9 for i in range(7))]; TR.append(g); cyl(.15, .45, (x, y, .22), bk, .07); cyl(.07, .25, (x, y, .58), mat('cutw', '#f0cf98', .8), .13)
    P = crowd(13, None); L = [(-.85, 2.6, .5), (.10, 2.2, -.1), (.95, 2.9, -.5), (-.35, 3.4, .2), (.55, 3.8, -.3), (-1.3, 3.9, .6), (1.75, 4.1, -.8), (-.75, 4.7, .3), (.25, 5.0, 0), (-1.9, 5.2, .5), (2.2, 5.4, -.5), (.75, 6.0, -.2), (-.5, 6.3, .2)]; lg = [cyl(.05, .55, (0, 0, -9), mat('lgg', '#a87848', .9, bump=.5), rot=(0, pi / 2, 0)) for _ in range(5)]; cam = Cam(31)
    def f(t, T):
        for i, p in enumerate(P):
            x, y, w = L[i]; k = ease((t - .10 * i) / .25); ju = .07 * abs(math.sin(t * 6 + i * 1.3)); rest(p, t + i); put(p, x, y, -.9 * (1 - k) + (ju if i % 3 == 0 else 0), w + .15 * math.sin(t * 2 + i)); p['head'].rotation_euler = (.06 * math.sin(t * 16 + i) if i < 5 else 0, 0, .3 * math.sin(t * 2.5 + i)); wink(p, t, .5 + .2 * i, 2.1 + .1 * i)
            if i < 5: [arm(p, j, 1.15, -.1, .95) for j in (0, 1)]; c = (paw(p, 0) + paw(p, 1)) / 2; lg[i].location = c + Vector((0, -.03, .03)); lg[i].rotation_euler = (0, pi / 2, w + .1 * math.sin(t * 9 + i))
        for i, g in enumerate(TR): q = ease((t - 1.0 - .7 * i) / .6) ** 2; g.rotation_euler = (.0, (1, 1, -1)[i] * 1.45 * q + .02 * math.sin(t * 20) * (q == 0), 0); g.location.z = .55 * q * 0
        cam.put(lerp((.4, -1.7, 1.2), (.05, -2.3, 2.0), ease(t / T)), lerp((0, 3, .75), (0, 3.9, .85), ease(t / T)), None, .009, t)
    return f
def s_deep():
    """Way, way out there."""
    meadow(True, True, 5); pines([(s * (2.4 + .5 * i), 5 + 2.1 * i, 1.5) for s in (1, -1) for i in range(5)], 8); ar = empty((0, 9, 3.3)); y = mat('brY', '#ffd23f', .5, emit=.9); tube([(0, 0, 1.3), (0, 0, .3)], .11, y, ar); cyl(.30, .42, (0, 0, .05), y, .0, ar, (pi, 0, 0)); cam = Cam(30)
    def f(t, T): k = ease(t / T); ar.location = (-.6, 16, 3.3 + .35 * abs(math.sin(t * 6))); ar.scale = (1.5,) * 3; cam.put(lerp((.3, -3.5, 1.3), (-.1, 2.2, 3.0), k), lerp((0, 14, 3.4), (-.3, 18, 3.8), k), None, .010, t)
    return f
def mule():
    g = empty(); m, d = mat('mul', '#9a7a62', .9, sheen=.4, bump=.5, bump_scale=30), mat('muld', '#4a3830', .9); ball((.27, .62, .30), (0, 0, 1.02), m, g); L = []
    for a in (.15, -.15):
        for b in (.42, -.42): l = empty((a, b, .95), g); tube([(0, 0, 0), (0, 0, -.5), (0, .01, -.88)], .075, m, l, [1.3, .8, .7]); ball((.07, .085, .05), (0, .02, -.90), d, l, seg=14); L.append(l)
    n = empty((0, .50, 1.12), g); tube([(0, -.05, -.05), (0, .20, .25), (0, .30, .45)], .14, m, n, [1.35, 1, .9]); ball((.11, .25, .12), (0, .46, .44), m, n, (-.45, 0, 0)); ball((.10, .09, .09), (0, .64, .33), mat('mulm', '#e8d8c4', .9), n); [(tube([(q * .06, .28, .52), (q * .10, .24, .78)], .035, m, n, [1, .4]), ball((.022, .03, .03), (q * .095, .50, .50), mat('pupil', '#15121a', .1, coat=1), n, seg=12)) for q in (1, -1)]; tube([(0, -.60, 1.10), (0, -.74, .85), (0, -.72, .55)], .035, d, g); return g, L, n
def s_mules():
    """Hot, slow and bumpy."""
    day('#fff0c8'); box((240, 200, .2), (0, 90, -.1), mat('dry', '#d9b878', .95, vary=.35, bump=1, bump_scale=3)); peaks(60, 6); pines([(s * R_, y, 1.3) for s, R_, y in ((1, 4.5, 12), (-1, 5, 14), (1, 7, 18), (-1, 8, 20), (1, 3.6, 22))], 4); S = ball(2.6, (-9, 70, 27), mat('sunb', '#ffd028', .6, emit=3)); M = [mule() for _ in range(2)]; e = elmo('sad'); BX = []
    for i in range(2):
        for q in (1, -1): g, H = crate(.62); p = beaver(.60); BX.append((g, p, i, q))
    dr = mat('swt', '#8fdcff', .1, coat=1, emit=.3); D = [(ball((.016, .016, .026), (0, 0, -9), dr, seg=10), i % 4, .25 * (i // 4)) for i in range(8)]; cam = Cam(31)
    def f(t, T):
        for i, (g, L, n) in enumerate(M):
            x = 1.15 + 1.75 * i - .34 * t; y = 3.4 + .25 * i; w = t * 5 + i * 1.3; g.location = (x, y, .03 * abs(math.sin(w))); g.rotation_euler = (.02 * math.sin(w), .03 * math.sin(w * .5), pi / 2 + .25); n.rotation_euler = (-.25 + .08 * math.sin(w), 0, 0); [setattr(l.rotation_euler, 'x', .32 * math.sin(w + k)) for l, k in zip(L, (0, pi, pi, 0))]
        bpy.context.view_layer.update()
        for j, (g, p, i, q) in enumerate(BX): m = M[i][0].matrix_world; g.matrix_world = m @ Matrix.Translation((q * .36, .28 * (1 if 0 else 0), .98)) @ Matrix.Rotation(pi / 2, 4, 'Z') @ Matrix.Scale(.62, 4); rest(p); p['root'].matrix_world = m @ Matrix.Translation((q * .36, 0, 1.0 + .02 * abs(math.sin(t * 9 + j)))) @ Matrix.Rotation(pi / 2 * 1 if q > 0 else pi / 2, 4, 'Z') @ Matrix.Scale(.60, 4); p['root'].rotation_euler.z = pi + .1; p['head'].rotation_euler = (-.20 + .05 * math.sin(t * 7 + j), .14, .1 * math.sin(t * 2 + j)); squint(p, .55)
        bpy.context.view_layer.update()
        for o, j, q in D: u = (t * 1.1 + q + j * .17) % 1; o.location = BX[j][1]['head'].matrix_world @ Vector((.16 + .05 * u, .10, .22 - .30 * u)) ; o.scale = (1.3 * math.sin(pi * u) + .001,) * 3
        dz = walk(e, t, 1.2, .4); e['root'].location = (-.62 - .34 * t + .0, 2.9, dz); e['root'].rotation_euler.z = pi / 2 + .45; e['head'].rotation_euler = (-.2, 0, -.3); arm(e, 0, 1.1, .05, .5); blink_p(e, t, (.8, 2)); cam.put((lerp(.05, -.25, t / T), -1.5, 1.35), (lerp(.15, -.15, t / T), 3.2, 1.05), None, .010, t)
    return f
def s_elmo():
    office(); desk(); e = elmo('happy'); g = empty(); text('ELMO HETER', .105, (0, -.030, .065), mat('wht', '#ffffff', .6, emit=.4), parent=g, depth=.003); box((.86, .05, .17), (0, 0, .065), mat('npl', '#2f5a3f', .5), parent=g, bevel=.01); g.location = (0, 1.10, .95); b = empty(); c = cloud_mat(); [ball(r, (x, 0, z), c, b) for r, x, z in ((.34, 0, 0), (.27, -.30, -.03), (.27, .30, -.03), (.24, .15, .17), (.24, -.16, .17), (.22, .2, -.18), (.22, -.2, -.18))]; q = chute(.25, 0, .34, b); q.location = (0, -.38, -.20); q.scale = (1, .3, 1); D = [ball(r, (0, 0, -9), c) for r in (.05, .08)]; pn = cyl(.010, .17, (0, 0, 0), mat('pcl', '#ffc83a', .5)); cam = Cam(33)
    def f(t, T): stand(e); cam_face(e, .0, 2.2, 0, 0); k = ease((t - 1.5) / .3); e['head'].rotation_euler = (.16 * k, .10 * math.sin(t * 2.5), .28 * k - .0); arm(e, 1, lerp(.9, 1.35, k), -.18, lerp(.8, 1.6, k)); arm(e, 0, .8, -.05, .9); blink_p(e, t, (.6, 1.45, 2.3)); pn.location = hnd(e, 1) + Vector((0, -.05, .05)); pn.rotation_euler = (.5, .3, 0); b.location = (.44, 2.1, 2.50 + .02 * math.sin(t * 3)); b.scale = (max(.001, k),) * 3; [(setattr(o, 'location', l), setattr(o, 'scale', (max(.001, ease((t - 1.4 - .1 * i) / .15)),) * 3)) for i, (o, l) in enumerate(zip(D, ((.20, 2.05, 1.98), (.28, 2.08, 2.12))))]; cam.put(lerp((.25, -.9, 1.5), (.05, -.6, 1.72), ease(t / T)), lerp((0, 2.1, 1.38), (.05, 2.1, 1.66), ease(t / T)), None, .006, t)
    return f
def s_chutes():
    """A hangar full of perfectly good parachutes and no war."""
    sky('#8fb8d8', '#e8ddc4', '#a88a60', .6); m = mat('hgw', '#8a9a8a', .7, bump=.5, bump_scale=2); o = lathe([(0, 9), (4.2, 9), (4.2, -6)], m, seg=48); o.rotation_euler = (-pi / 2, 0, 0); o.location = (0, 0, .2); box((12, 20, .1), (0, 2, -.05), mat('hgf', '#a89a84', .6, bump=.2)); [_torus(4.12, .07, (0, y, .2), mat('rib', '#5a6a5f', .6), None, (pi / 2, 0, 0)) for y in (2, 4, 6, 8)]; area((0, -1, 3.6), (0, 3.5, .8), 2.4, 330, '#fff0d8'); area((-2.6, 2, 3), (0, 4, .8), 1.5, 110, '#cfe4ff'); bpy.context.scene.view_settings.exposure = .6; R = RR(6); CL = [mat('ch%d1' % i, ST[i][1], .85, sheen=.5, sss=.25, emit=.10) for i in range(4)] + [mat('ch00', '#fdf6e4', .85, sheen=.5, sss=.25, emit=.10)]; sh = mat('rackw', '#9a7a4a', .8)
    for s in (1, -1):
        for lv in range(3): box((1.0, 5.6, .05), (s * 2.15, 4.9, .25 + .72 * lv), sh); [(ball((.24, .22, .17), (s * (2.05 + .1 * (j % 2)), 2.6 + j * .62, .44 + .72 * lv), CL[R.randrange(5)], seg=22), box((.50, .05, .36), (s * 2.07, 2.6 + j * .62, .44 + .72 * lv), mat('strp', '#5a4a34', .8), bevel=.01)) for j in range(8)]
    hp = [ball((R.uniform(.26, .42), R.uniform(.24, .36), R.uniform(.14, .22)), (R.uniform(-.95, .95), R.uniform(3.5, 5.6), R.uniform(.1, .55)), CL[R.randrange(5)], rot=(R.uniform(-.4, .4), R.uniform(-.4, .4), R.uniform(0, 3)), seg=24) for _ in range(30)]; e = elmo('wow'); c = chute(1.35, 0, 1.0); sg = empty((0, 6.4, 3.05)); box((2.5, .06, .50), (0, 0, 0), mat('sgd', '#3f4f3a', .7), parent=sg, bevel=.02); text('WAR LEFTOVERS', .255, (0, -.04, 0), mat('wht', '#ffffff', .6, emit=.4), parent=sg, depth=.004); cam = Cam(30)
    def f(t, T):
        stand(e); k = ease((t - 1.35) / .5); cam_face(e, 0, 2.9, .0, 0); w = .05 * math.sin(t * 5) * k
        if t < 1.35: [arm(e, i, .9, .35 + .1 * math.sin(t * 5), .5) for i in (0, 1)]; e['head'].rotation_euler = (.1, 0, .55 * math.sin(t * 3.2))
        else: [arm(e, i, lerp(.9, 2.75, k), -.30, .15) for i in (0, 1)]; e['head'].rotation_euler = (.25 * k, 0, 0)
        c.location = (0, 2.88, 1.72 + .05 * math.sin(t * 5)); c.scale = (max(.001, k),) * 3; c.rotation_euler = (0, w * 2, t * .2); c.hide_render = t < 1.35; blink_p(e, t, (.7, 1.9, 3.0)); cam.put(lerp((.3, -2.0, 1.35), (.0, -2.5, 1.85), ease(t / T)), lerp((0, 3.4, 1.45), (0, 3.4, 1.95), ease((t - .9) / 1.2)), None, .008, t)
    return f
def s_build():
    """Nine nails, one thumb."""
    meadow(False); wt = desk(2.1, .80, 1.9); g, H = crate(1.1); g.location = (.12, 2.1, .80); opn(H, .0); e = elmo('happy'); hm = empty(); cyl(.016, .30, (0, 0, -.02), mat('hmw', '#c99558', .6), parent=hm); box((.06, .17, .06), (0, 0, .14), mat('hms', '#8a929c', .25, .9), parent=hm, bevel=.008); p = beaver(.9); cv = [ball((.03, .012, .005), (.7 - .1 * i, 1.85 + .03 * (i % 3), .808), mat('cutw', '#f0cf98', .8), rot=(0, 0, i), seg=8) for i in range(9)]; sp = mat('spk', '#fff6c0', .5, emit=8); SP = [box((.006, .006, .14), (0, 0, 0), sp, (0, a, 0)) for a in (0, .8, 1.57, 2.4)]; cam = Cam(32)
    def f(t, T): stand(e); cam_face(e, -.15, 2.75, 0, -.05); w = abs(math.sin(t * 7.5)); arm(e, 0, lerp(1.25, 2.1, w), -.10, .55); arm(e, 1, 1.05, -.15, .9); e['head'].rotation_euler = (-.28, 0, .05); blink_p(e, t, (.7, 1.5)); bpy.context.view_layer.update(); hm.matrix_world = e['elbows'][0].matrix_world @ Matrix.Translation((0, .12, -.29)) @ Matrix.Rotation(-pi / 2, 4, 'X'); [(setattr(o, 'location', (-.30, 2.02, 1.34)), setattr(o, 'scale', (1, 1, 1 if w < .25 else .001))) for o in SP]; rest(p, t); put(p, .78, 3.0, .0 + .42, -.25); p['head'].rotation_euler = (-.1, 0, .2 * math.sin(t * 3)); [arm(p, i, 1.3, 0, .6) for i in (0, 1)]; wink(p, t, 1.1); cam.put(lerp((.3, -.9, 1.6), (.02, -.55, 1.6), ease(t / T)), (.05, 2.3, 1.22), None, .006 + .008 * (w < .2), t)
    return f
def land(t0, h0=2.6): return lambda t: max(0, h0 * (1 - (t / t0))) if t < t0 else 0
def s_pops():
    """Empty test run."""
    meadow(); g, H = crate(1.3); label(g); c = chute(1.35, 0, 1.45); e = elmo('wow'); D = [(ball(1, (0, 0, -9), mat('dust', '#e8dcb8', 1, sss=.3), seg=12), a * .7) for a in range(9)]; cam = Cam(32)
    def f(t, T):
        z = max(0, 2.3 * (1 - t / .75)); hit = t - .75; g.location = (0, 3.2, z); g.rotation_euler = (0, .08 * math.sin(t * 6) * (hit < 0), .12); opn(H, 1.35 * ease((hit - .05) / .22) + .08 * math.exp(-max(0, hit - .25) * 6) * math.sin(max(0, hit - .25) * 22)); k = ease(hit / .9); c.location = (.9 * k, 3.25 + .5 * k, z + .58 - .5 * k); c.rotation_euler = (0, 1.25 * k, 0); c.scale = (1, 1, 1 - .45 * k); stand(e); cam_face(e, -1.15, 4.1, 0, .35); [arm(e, i, lerp(.5, 2.7, ease((hit - .15) / .2)), -.35, .2) for i in (0, 1)]; e['root'].location.z = .12 * abs(math.sin(t * 9)) * (hit > .3); e['head'].rotation_euler = (.15 * (hit < 0), 0, 0); [(setattr(o, 'location', (math.cos(a) * (.5 + .8 * ease(hit / .5)), 3.2 + math.sin(a) * .5, .1 + .1 * hit)), setattr(o, 'scale', (max(.001, .10 * math.sin(pi * min(1, max(0, hit) / .6))),) * 3)) for o, a in D]; cam.put(lerp((.35, -1.6, 1.25), (.03, -1.1, 1.3), ease(t / T)), lerp((-.1, 3.2, 1.45), (-.15, 3.2, .85), ease(t / .9)), None, .01 + .03 * (0 < hit < .12), t)
    return f
def s_gero():
    """Senior test pilot."""
    meadow(False); p = beaver(1.55, gog=True, old=True, scarf='#e0453a'); fr = empty((0, 2.9, 0)); g, H = crate(1.2); g.location = (0, 3.0, 0); pl = empty((0, 2.50, .34)); box((1.45, .03, .28), (0, 0, 0), mat('npl', '#2f5a3f', .5), parent=pl, bevel=.02); text('GERONIMO', .205, (0, -.02, 0), mat('wht', '#ffffff', .6, emit=.4), parent=pl, depth=.004); fl = [kit_flag(x) for x in (-1.25, 1.25)]; cam = Cam(33)
    def f(t, T): rest(p, t); put(p, 0, 3.05, .55, 0); k = ease((t - 2.1) / .25); arm(p, 0, lerp(.9, 2.35, k), lerp(-.1, -.05, k), lerp(1.0, 1.2, k)); arm(p, 1, .9, .15, 1.2); p['head'].rotation_euler = (.06, .05 * math.sin(t * 2), .25 * math.sin(t * 1.6) * (1 - k)); wink(p, t, .6, 1.9); u = ease((t - 1.9) / .2); pl.scale = (max(.001, u),) * 3; [setattr(o.rotation_euler, 'z', .2 * math.sin(t * 4 + i)) for i, o in enumerate(fl)]; cam.put(lerp((.35, -1.3, .9), (.0, -.35, 1.30), ease(t / T)), lerp((0, 3, .95), (0, 3, 1.20), ease(t / T)), None, .006, t)
    return f
def kit_flag(x): g = empty((x, 4.0, 0)); cyl(.025, 2.2, (0, 0, 1.1), mat('pole', '#f4f0e6', .4), parent=g); f = empty((0, 0, 1.95), g); grid(lambda u, v: (u * .62, .05 * math.sin(u * 7), v * .38 - .19), 14, 2, mat('flgo', '#ff9a3a', .8), f); return f
def s_drop():
    sky_(); g, H = crate(1.2); p = beaver(1.1, gog=True, old=True, scarf='#e0453a'); c = chute(1.3, 0, 1.5); cam = Cam(32)
    def f(t, T): hang(g, H, p, c, 0, 3.0, 1.6 - 3.0 * t, t, 1.5, 1.15, .12); rest(p); [arm(p, i, 2.8, -.5, .2) for i in (0, 1)]; cam.put((.1, -2.0, 1.0), (0, 3, 1.35), None, .012, t)
    return f
def s_pop():
    meadow(); g, H = crate(1.3); p = beaver(1.2, gog=True, old=True, scarf='#e0453a'); cam = Cam(33)
    def f(t, T): z = .5 * (1 - min(1, t / .1)); g.location = (0, 2.9, z); k = ease((t - .10) / .18); opn(H, 1.38 * k); rest(p, t); put(p, 0, 2.95, z + .05 + .18 * math.sin(pi * min(1, max(0, t - .12) / .35)), .1); [arm(p, i, lerp(1.0, 2.6, k), -.55, .2) for i in (0, 1)]; cam.put(lerp((.2, -.9, 1.1), (.05, -.7, 1.0), ease(t / T)), (0, 2.9, .66), None, .01 + .03 * (t < .2), t)
    return f
def s_waddle():
    """Nailed it."""
    meadow(); g, H = crate(1.3); g.location = (.35, 3.9, 0); opn(H, 1.38); p = beaver(1.2, gog=True, old=True, scarf='#e0453a'); cam = Cam(33)
    def f(t, T): z = waddle(p, t, 3.0); put(p, .15 - .28 * t, 3.3 - .95 * t, z, .2); p['head'].rotation_euler.x = .10; wink(p, t, .5); cam.put(lerp((.2, -.5, .75), (.02, -.55, .75), ease(t / T)), lerp((.1, 3.2, .62), (-.05, 2.6, .62), ease(t / T)), None, .01, t)
    return f
def s_up():
    meadow(False); box((3.4, 60, .03), (0, 30, .01), mat('dirt', '#cfae7a', .95, vary=.25, bump=.6)); A = Aero(.95); [A.__setattr__('w', 0)]; cam = Cam(30)
    def f(t, T): A.spin(t); k = t / T; A.g.location = (.1, 11.5 - 7.0 * k, 1.0 + 3.1 * ease(k) ** 1.3); A.g.rotation_euler = (.20 * ease(k * 1.5), .05 * math.sin(t * 4), pi + .12); cam.put((.5, -1.5, .7), lerp((0, 9, 1.6), (.1, 5, 3.4), ease(k)), None, .016, t)
    return f
def s_pair():
    """Strangers on a plane."""
    sky('#9fd2f6', '#dff0fa', '#b8c4cc', .6); a = mat('inn', '#a8b8b0', .5, .3, bump=.2); box((6, .1, 4), (0, 3.9, 1.6), a); [_torus(.42, .05, (x, 3.84, 1.75), mat('rim', '#6a7a74', .4, .6), None, (pi / 2, 0, 0)) for x in (-1.05, 1.05)]; [cyl(.40, .06, (x, 3.85, 1.75), mat('skw', '#9fd8f8', .5, emit=1.2), rot=(pi / 2, 0, 0)) for x in (-1.05, 1.05)]; cl = [ball((.16, .02, .07), (0, 3.80, 1.7), mat('wht2', '#ffffff', .8, emit=.5), seg=14) for _ in range(4)]; [box((.09, .12, 4), (x, 3.82, 1.6), mat('rib', '#5a6a5f', .6)) for x in (-2, 0, 2)]; box((6, 5, .1), (0, 2, -.05), mat('fl2', '#6f7a78', .6)); area((.8, -2, 3), (0, 2.5, .9), 1.8, 190, '#fff0d8'); bpy.context.scene.view_settings.exposure = .6; g, H = crate(1.5); g.location = (0, 2.9, 0); text('76 BEAVERS', .11, (0, -.300, .30), mat('ink', '#1d2440', .8), parent=g, depth=.002) if 0 else label(g, 'TWO BEAVERS', 'THIS WAY UP'); p, q = beaver(1.12, '#8a5230', scarf='#3f7fd0'), beaver(1.06, '#9a6238', scarf='#ffc83a'); cam = Cam(33)
    def f(t, T):
        j = .012 * math.sin(t * 27); g.location.z = j
        for o, x, s, ph in ((p, -.34, 1, 0), (q, .34, -1, 1)): rest(o, t); put(o, x, 2.95, .10 + j, 0); look = ease((t - .55 - .25 * ph) / .15) * (1 - ease((t - 1.35 - .1 * ph) / .15)); o['head'].rotation_euler = (.0, 0, s * .85 * look); [arm(o, i, 1.35, 0, .55) for i in (0, 1)]; wink(o, t, .45 + .2 * ph, 1.55 + .2 * ph)
        for i, o in enumerate(cl): u = (t * .9 + i * .5) % 1; o.location = ((-1.05, 1.05)[i % 2] + .28 - .56 * u, 3.805, 1.66 + .09 * (i // 2)); o.scale = (.001 + math.sin(pi * u),) * 3
        cam.put(lerp((.25, -1.0, 1.55), (.02, -.55, 1.4), ease(t / T)), (0, 2.9, 1.0), None, .008, t)
    return f
def s_jump():
    """Cleared for landing."""
    sky_(); A = Aero(1.0); L = [(-.05, 3.2, .4, 1.0), (-1.55, 5.6, 1.6, 1.0), (1.55, 5.4, .2, 1.0), (.55, 8.5, 2.9, 1.0), (-1.5, 9.5, -.9, 1.0), (2.9, 10.5, 2.6, 1.0), (-3.6, 12, 2.9, 1.0), (1.4, 13, -1.6, 1.0), (-.8, 15, 4.6, 1.0), (4.2, 16, .2, 1.0), (-4.6, 17, -.6, 1.0), (2.2, 19, 6.0, 1.0)]; X = []
    for i, l in enumerate(L): g, H = crate(); ps = [beaver(.62, ('#8a5230', '#9a6238')[k], gog=True) for k in (0, 1)] if i < 3 else []; X.append((g, H, ps, chute(1.2, i, 1.5, None, i < 4), l))
    cam = Cam(30)
    def f(t, T):
        A.spin(t); A.g.location = (3.2 - 1.6 * t, 20, 9.6); A.g.rotation_euler = (0, .1, 1.35)
        for i, (g, H, ps, c, (x, y, z, s)) in enumerate(X):
            hang(g, H, None, c, x + .1 * math.sin(t + i), y, z + .55 - .5 * t, t, i * 1.1, s, .13); bpy.context.view_layer.update()
            for k, p in enumerate(ps): rest(p, t); p['root'].matrix_world = g.matrix_world @ Matrix.Translation(((-.2, .2)[k], 0, .12)) @ Matrix.Rotation(pi, 4, 'Z') @ Matrix.Scale(.66, 4); arm(p, k, 2.6, -.5 - .2 * math.sin(t * 9 + i), .2); arm(p, 1 - k, 1.3, 0, .5); wink(p, t, .6 + .3 * k + .2 * i)
        cam.put(lerp((.2, -2.0, .6), (.0, -2.5, 1.0), ease(t / T)), lerp((0, 4, 1.3), (0, 5, 1.9), ease(t / T)), None, .010, t)
    return f
def s_safe():
    meadow(); B = []
    for x, y, w in ((-1.5, 4.6, .3), (1.5, 5.2, -.2), (.1, 7.2, .1), (-2.9, 8.2, .5), (3.0, 9, -.4)): g, H = crate(1.1); g.location = (x, y, 0); g.rotation_euler.z = w; opn(H, 1.38); B.append(g); c = chute(1.1, int(x * 2) % 4, 1.3, None, False); c.location = (x + .9, y + .7, .05); c.rotation_euler = (0, 1.3, w); c.scale = (1, 1, .5)
    P = crowd(9, None, .95, 6); L = [(-.75, 2.5, .4), (.15, 2.2, 0), (.95, 2.7, -.4), (-.35, 3.3, .2), (.65, 3.6, -.2), (-1.35, 3.5, .5), (-.2, 4.6, 0), (1.0, 4.7, -.3), (-.9, 5.4, .3)]; cam = Cam(31)
    def f(t, T):
        for i, p in enumerate(P):
            x, y, w = L[i]
            if i % 3 == 0: z = waddle(p, t + i, 2.6); put(p, x, y + .7 - .35 * t, z, w)
            else: rest(p, t); hop = abs(math.sin(t * 6.5 + i)); put(p, x, y, .16 * hop, w); [arm(p, j, 2.5, -.5 - .15 * math.sin(t * 11 + i), .2) for j in (0, 1)]
            wink(p, t, .5 + .17 * i)
        cam.put(lerp((.35, -1.4, 1.0), (.05, -1.9, 1.5), ease(t / T)), lerp((0, 3, .75), (0, 3.6, .85), ease(t / T)), None, .009, t)
    return f
def reeds(L, seed=2): R = RR(seed); m, b = mat('reed', '#5f9a3a', .9), mat('cat', '#7a4a2a', .9); [(tube([(x, y, 0), (x + R.uniform(-.06, .06), y, h)], .012, m, None, [1, .6]), ball((.026, .026, .09), (x, y, h), b, seg=12) if R.random() < .5 else None, tube([(x, y, 0), (x + R.uniform(.1, .25) * R.choice((1, -1)), y, h * .7)], .014, m, None, [1, .2])) for x, y, h in ((x, y, R.uniform(.6, 1.15)) for x, y in L)]
def s_check():
    """Official beaver inspection, one year later."""
    meadow(False); a, b = elmo('wow'), person(skin='#8a5636', hair='#1a1210', shirt='#7a8a4a', pants='#5a5a48', shoes='#3a2c20', style='bun', face='wow', glasses=True, scale=1.02); lids(b); R = RR(3); reeds([(R.uniform(-1.6, 1.6), R.uniform(1.75, 2.15)) for _ in range(44)]); bn = empty(); k = mat('bino', '#22262c', .4, coat=.3); [(cyl(.050, .14, (q * .058, 0, 0), k, .040, bn, (pi / 2, 0, 0)), cyl(.046, .012, (q * .058, -.072, 0), mat('lns', '#5fb8e8', .05, coat=1, emit=.3), parent=bn, rot=(pi / 2, 0, 0))) for q in (1, -1)]; cb = empty(); box((.28, .02, .36), (0, 0, 0), mat('clp', '#9a6a3c', .7), parent=cb); box((.25, .012, .31), (0, -.014, -.01), mat('ppr', '#fffdf4', .8), parent=cb); g_ = mat('tik', '#2faa4a', .6, emit=.2); TK = [tube([(-.09, -.024, .08 - .09 * i), (-.07, -.024, .055 - .09 * i), (-.03, -.024, .105 - .09 * i)], .008, g_, cb) for i in range(3)]; [box((.11, .004, .012), (.045, -.022, .08 - .09 * i), mat('inkl', '#a89f8c', .9), parent=cb) for i in range(3)]; cam = Cam(33)
    def f(t, T): up = ease(t / .4); [(stand(p), cam_face(p, x, 2.7, -.75 + .42 * up - .0, yw), blink_p(p, t, (.9 + x, 1.9))) for p, x, yw in ((a, -.40, -.05), (b, .46, .1))]; [arm(a, i, 1.35, -.30, 1.45) for i in (0, 1)]; a['head'].rotation_euler = (0, 0, .25 * math.sin(t * 2.6)); bpy.context.view_layer.update(); M = a['head'].matrix_world; bn.matrix_world = M @ Matrix.Translation((0, .26, .155)) @ Matrix.Rotation(pi, 4, 'Z'); arm(b, 0, 1.05, .05, 1.0); arm(b, 1, 1.15, -.15 + .08 * math.sin(t * 15), 1.1); b['head'].rotation_euler = (-.12, 0, -.1); cb.location = hnd(b, 0) + Vector((.10, -.06, .12)); cb.rotation_euler = (-.1, 0, .1); [setattr(o, 'scale', (max(.001, ease((t - .7 - .35 * i) / .12)),) * 3) for i, o in enumerate(TK)]; cam.put(lerp((.25, -.9, 1.25), (.02, -.6, 1.25), ease(t / T)), (.03, 2.6, 1.08), None, .006, t)
    return f
def lodge(x=0, y=5.2, s=1.0):
    g = empty((x, y, 0)); g.scale = (s,) * 3; R = RR(5); M = [mat('stk%d' % i, c, .9, bump=.5, bump_scale=14) for i, c in enumerate(('#8a6238', '#a87c48', '#6f4c2a', '#b98e58'))]; ball((1.15, 1.0, 1.0), (0, 0, -.05), mat('mud', '#6a4a30', .95, bump=1), g)
    for i in range(170): a, e = R.uniform(0, 2 * pi), R.uniform(.05, 1.4); d = Vector((1.15 * math.cos(e) * math.cos(a), 1.0 * math.cos(e) * math.sin(a), 1.0 * math.sin(e))); o = cyl(R.uniform(.022, .05), R.uniform(.5, 1.0), d * 1.02, M[i % 4], parent=g); v = Vector((-d.x, -d.y, 1.15 * (1.2 - d.z))).normalized() + Vector((R.uniform(-.55, .55), R.uniform(-.55, .55), 0)); o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler()
    D = empty((0, -1.03, 0), g); box((.50, .10, .66), (0, 0, .33), mat('ldr', '#e0452e', .6), parent=D, bevel=.06); ball(.028, (.17, -.07, .33), mat('goldx', '#f0b429', .22, .95), D, seg=12); box((.62, .08, .76), (0, .03, .37), M[3], parent=D, bevel=.06); [(box((.34, .06, .30), (q * .62, -.88, .55), M[3], (0, 0, q * .5), g, .03), box((.27, .07, .23), (q * .625, -.895, .55), mat('wlit', '#ffd98a', .5, emit=1.2), (0, 0, q * .5), g, .02)) for q in (1, -1)]; cyl(.10, .35, (.35, .1, 1.05), mat('chmn', '#8a8a90', .9), parent=g); return g
def pond():
    meadow(False, True, 7); wm = water_mat('#2f9fc8', 1.0, .35, .1, .06, 'pnd'); wm = wm[0] if isinstance(wm, tuple) else wm; o = cyl(3.6, .03, (.2, 5.0, .012), wm); o.scale = (1.15, .95, 1); R = RR(4); [ball((R.uniform(.12, .25), R.uniform(.1, .2), R.uniform(.07, .14)), (.2 + 4.1 * math.cos(a), 5.0 + 3.4 * math.sin(a), .03), mat('rk%d' % (i % 2), ('#a8a49c', '#8a8a90')[i % 2], .9, bump=.6), seg=14) for i, a in enumerate(k * 2 * pi / 46 for k in range(46)) if math.sin(a) > -.75]
def s_homes():
    """Waterfront property."""
    pond(); lodge(0, 5.6, 1.25); P = [beaver(.95, scarf='#e0453a'), beaver(.9, '#9a6238', scarf='#ffc83a'), beaver(.5, '#9a6238'), beaver(.5)]; isl = ball((1.9, 1.2, .16), (0, 4.5, 0), mat('mudb', '#8a6a44', .95, bump=.8)); mb = empty((1.25, 3.95, .1)); cyl(.03, .6, (0, 0, .3), mat('plk1', '#b9834a', .8), parent=mb); box((.20, .34, .18), (0, 0, .66), mat('mbx', '#3f7fd0', .5), parent=mb, bevel=.05); fl = box((.012, .10, .12), (.11, -.05, .78), mat('redt', '#e0322a', .6, emit=.1), parent=mb); sm = mat('smk', '#ffffff', 1, sss=.4); S = [(ball(1, (0, 0, -9), sm, seg=14), i / 6) for i in range(6)]; cam = Cam(31)
    def f(t, T):
        for i, (p, x, y, w) in enumerate(zip(P, (-.62, .52, -.18, .10), (3.95, 3.95, 3.65, 3.6), (.15, -.15, .1, -.1))): rest(p, t); hop = abs(math.sin(t * 6 + i)) * (i > 1); put(p, x, y, .14 + .12 * hop, w); arm(p, i % 2, 2.5, -.45 - .2 * math.sin(t * 9 + i), .2); wink(p, t, .6 + .3 * i); p['head'].rotation_euler.z = .1 * math.sin(t * 3 + i)
        for o, q in S: u = (q + t * .45) % 1; o.location = (.44 + .25 * u, 5.7, 1.5 + 1.1 * u); o.scale = (.06 + .12 * u * (1 - u ** 4),) * 3
        cam.put(lerp((.5, -2.1, 1.35), (.05, -1.3, 1.25), ease(t / T)), (.02, 4.3, .88), None, .008, t)
    return f
def mbox(s, n, loc, rot=0): g = empty(loc); g.rotation_euler.z = rot; box((s, s * .8, s * .7), (0, 0, s * .35), mat('card', '#c99a62', .85), parent=g, bevel=.01); box((s * .18, s * .81, s * .705), (0, 0, s * .352), mat('tape', '#e8cf9a', .5), parent=g); text(n, s * .19, (0, -s * .41, s * .32), mat('ink', '#1d2440', .8), parent=g, depth=.002); return g
def s_move():
    """He has not unpacked the kitchen."""
    pond(); lodge(.9, 6.0, 1.15); ball((3.2, 1.9, .14), (0, 3.9, 0), mat('mudb', '#8a6a44', .95, bump=.8)); p = beaver(1.35, scarf='#e0453a'); A = mbox(.62, 'STICKS', (-.72, 3.5, .1), .15); mbox(.52, 'MORE STICKS', (-.70, 3.5, .535), -.1); C = mbox(.62, 'LOGS', (.95, 3.7, .1), -.2); c = chute(1.0, 0, 1.2); c.location = (1.3, 5.0, .9); c.rotation_euler = (0, 1.1, .4); c.scale = (1, 1, .45); mg = mug(); cam = Cam(33)
    def f(t, T): rest(p, t); put(p, .10, 3.1, .13, .0); sg = .5 + .5 * math.sin(t * 2.6); p['body'].scale = (1, 1, 1 + .03 * sg); k = ease((t - 1.2) / .3); arm(p, 0, 1.15, -.10, 1.15); arm(p, 1, lerp(.8, 1.9, k), lerp(0, -.05, k), lerp(.9, 1.35, k)); p['head'].rotation_euler = (-.10 + .06 * sg, lerp(0, .15, k), .2 * math.sin(t * 1.7)); squint(p, .35 if t < 2.6 else .1); wink(p, t, .8, 1.9) if t > 2.6 else None; mg.location = paw(p, 0) + Vector((.0, -.07, .0)); mg.rotation_euler = (0, 0, 0); cam.put(lerp((.3, -1.3, 1.15), (.0, -.65, 1.05), ease(t / T)), (.05, 3.2, .78), None, .006, t)
    return f
def s_cta():
    """The parachute has the last word."""
    meadow(); p = beaver(1.35, gog=True, old=True, scarf='#e0453a'); c = chute(1.25, 0, 1.3); g, H = crate(1.1); g.location = (.95, 4.0, 0); g.rotation_euler.z = -.3; opn(H, 1.38); cam = Cam(33)
    def f(t, T): rest(p, t); put(p, 0, 3.0, .05 * abs(math.sin(t * 6)) * (t < 2.3), 0); arm(p, 0, 2.5, -.45 - .22 * math.sin(t * 9), .2); arm(p, 1, .9, .1, 1.1); k = ease((t - 2.35) / .8) ** 1.5; c.location = (-.12 * math.sin(t * 3), 3.05, lerp(3.2, .18, k)); c.scale = (lerp(1, .78, k), lerp(1, .78, k), lerp(1, .80, k)); c.rotation_euler = (0, .12 * math.sin(t * 3), 0); p['head'].rotation_euler = (.28 * ease((t - 2.0) / .2) * (1 - k), .08 * math.sin(t * 3), 0); wink(p, t, .7, 1.7); cam.put(lerp((.3, -1.3, 1.0), (.02, -1.05, 1.0), ease(t / T)), lerp((0, 3, .80), (0, 3, .92), ease(t / T)), None, .007, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
