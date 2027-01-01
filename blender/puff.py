"""Episode: Her Pet Cloud Got Too Big to Keep.  Usage: python puff.py SHOT OUT_DIR [first] [last] [step] [--draft]
June is a girl in a yellow raincoat; Puff is a cloud with a face that faces -Y at yaw 0. Metres."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
import kit2
from giant import elephant
from hole import street_set
FPS = 24
SHOTS = {'storm': 3.0, 'drag': 3.1, 'found': 2.85, 'home': 2.2, 'named': 1.45, 'kettle': 2.05, 'kitchen': 2.2, 'house': 2.4, 'weigh': 4.35, 'air': 4.0, 'scared': 1.5, 'bolt': 3.5, 'know': 1.9, 'farm': 4.25, 'letgo': 2.2, 'cry': 2.2, 'rain': 2.45, 'cta': 3.8}
FAST = {'storm', 'drag', 'home', 'kitchen', 'house', 'bolt', 'know', 'cry', 'rain', 'farm'}
COAT = '#ffc61a'

# ---------- characters ----------
def june(face='happy', **kw):
    p = person(**{**dict(skin='#b9784f', hair='#1d1310', shirt=COAT, pants='#3f6fb5', shoes='#e0322b', style='bun', face=face, scale=.70, head=1.45, hood=True), **kw}); lids(p); stand(p)
    lathe([(.17, .10), (.175, .02), (.205, -.12), (.235, -.22), (.225, -.225), (.16, 0)], p['shirt'], parent=p['body']).scale.y = .8
    for k in p['knees']: cyl(.082, .20, (0, 0, -.28), mat('boot', '#e0322b', .3, coat=.5), .088, k)
    return p
class Puff:
    """A cloud about 1 unit wide with a face. size() scales it, dark() turns it into a storm, face() sets the mood."""
    def __init__(s, seed=1, size=1.0, voxel=.017):
        R = random.Random(seed); s.root = empty(name='puff'); s.g = empty(parent=s.root); core = [((0, 0, .0), .25), ((.23, .0, -.05), .19), ((-.24, .0, -.06), .18), ((.40, .03, -.10), .115), ((-.41, .03, -.10), .11), ((.13, .03, .15), .18), ((-.13, .04, .17), .17), ((.0, .1, .22), .16)]
        ps = [(c, (r, r * .92, r)) for c, r in core]
        for c, r in core:
            for _ in range(11):
                a, b = R.uniform(0, 2 * pi), R.uniform(-.25, 1.4); d = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))); q = Vector(c) + d * r * .86
                if q.y < -.12 and abs(q.x) < .24 and -.16 < q.z < .17: continue
                ps.append((tuple(q), (r * R.uniform(.26, .44),) * 3))
        ps = [((x, y, max(z, -.20 + rr[2] * .55)), rr) for (x, y, z), rr in ps]; o = blob(ps, voxel, 2, 'puff'); s.m = mat('puff', '#ffffff', 1.0, bump=.35, bump_scale=16, sss=.45, emit=.13); o.data.materials.append(s.m); o.parent = s.g; s.body = o
        bpy.context.view_layer.update()
        def on(x, z, d=0): ok, p, n, _ = o.ray_cast(Vector((x, -2, z)), Vector((0, 1, 0))); return Vector((x, (p.y if ok else -.25) - d, z))
        K = mat('pk', '#0d1018', .08, coat=1); W = mat('pw', '#ffffff', .2, emit=5); B = mat('pbr', '#4a5568', .8); C = mat('pch', '#ff8fa3', .8, sss=.3); M = mat('pmo', '#3a1420', .5); s.eyes, s.brow, s.mouth = [], [], {}
        for q in (1, -1):
            e = empty(on(q * .095, .025, .0), s.g); ball((.030, .016, .044), (0, 0, 0), K, e, seg=28); ball((.0105, .006, .014), (.009, -.014, .017), W, e, seg=12); ball((.005, .004, .006), (-.010, -.014, -.014), W, e, seg=8); s.eyes.append(e); ball((.030, .008, .017), on(q * .165, -.040, .001), C, s.g, seg=20)
            b = empty(on(q * .095, .095, .012), s.g); tube([(-.030, 0, 0), (0, -.003, .007), (.030, 0, 0)], .0068, B, b, [.5, 1, .5]); s.brow.append(b)
        t = lambda pts: tube([on(x, z, .004) for x, z in pts], .0072, M, s.g, [.6, 1, 1, 1, .6]); s.mouth['happy'] = [t([(-.042, -.040), (-.022, -.056), (0, -.061), (.022, -.056), (.042, -.040)])]; s.mouth['sad'] = [t([(-.036, -.066), (-.018, -.053), (0, -.049), (.018, -.053), (.036, -.066)])]; s.mouth['o'] = [ball((.024, .010, .031), on(0, -.060, .002), M, s.g, seg=24)]; s.mouth['wave'] = [t([(-.045, -.055), (-.022, -.046), (0, -.058), (.022, -.046), (.045, -.056)])]
        s.size(size); s.face('happy')
    def size(s, k): s.root.scale = (k,) * 3
    def face(s, mood, t=0, blinks=(), look=(0, 0)):
        k = max([max(0, 1 - abs(t - b) / .1) for b in blinks] + [0]); [setattr(o, 'hide_render', m != mood) for m, v in s.mouth.items() for o in v]; w = {'happy': 1, 'sad': .92, 'o': 1.18, 'wave': 1.1}[mood]; sl = {'happy': 0, 'sad': .42, 'o': .30, 'wave': .5}[mood]
        for e, b, q in zip(s.eyes, s.brow, (1, -1)): e.scale = (w, 1, max(.08, w * (1 - k))); e.rotation_euler = (look[1] * .2, 0, look[0] * .3); b.rotation_euler = (0, q * sl, 0); b.scale = (1, 1, 1 if mood != 'happy' else .9)
    def dark(s, k, glow=0):
        p = s.m.node_tree.nodes['Principled BSDF']; c = _mix(rgb('#ffffff')[:3], rgb('#4c586b')[:3], k); p.inputs['Base Color'].default_value = tuple(c) + (1,); p.inputs['Emission Color'].default_value = tuple(_mix(c, (.75, .82, 1), glow)) + (1,); p.inputs['Emission Strength'].default_value = lerp(.13, .05, k) + 1.3 * glow
    def puls(s, t, a=.02): s.g.scale = (1 + a * math.sin(t * 2.3), 1, 1 + a * math.sin(t * 2.3 + 1.6))
class Leash:
    def __init__(s, r=.011, n=7, col='#e0322b'): s.n = n; s.o = tube([(0, 0, i) for i in range(n)], r, mat('leash', col, .5), None)
    def put(s, a, b, sag=.1, wob=0, t=0):
        a, b = Vector(a), Vector(b)
        for i, q in enumerate(s.o.data.splines[0].bezier_points): u = i / (s.n - 1); c = a.lerp(b, u); c.z -= 4 * sag * u * (1 - u); c.x += wob * math.sin(pi * u) * math.sin(t * 9 + u * 7); q.co = c
def hand(p, i, d=.28): bpy.context.view_layer.update(); return p['elbows'][i].matrix_world @ Vector((0, .01, -d))
def under(c, k=.16): bpy.context.view_layer.update(); return c.g.matrix_world @ Vector((.05, -.05, -k))

class Rain:
    """n falling streaks inside box w x d around c, between z0 and z1."""
    def __init__(s, n, c, w, d, z0, z1, L=.28, r=.005, v=9, seed=1, col='#cfe6ff', slant=0.0):
        g = np.random.default_rng(seed); s.p = np.stack([c[0] + g.uniform(-w / 2, w / 2, n), c[1] + g.uniform(-d / 2, d / 2, n), g.uniform(0, 1, n)], 1); s.v = v * g.uniform(.85, 1.15, n); s.z0, s.z1, s.L, s.sl = z0, z1, L, slant; s.q = np.array([(-r, 0, 0), (r, 0, 0), (r * .4, 0, L), (-r * .4, 0, L)]); s.q[2:, 0] += slant * L
        me = bpy.data.meshes.new('rain'); me.from_pydata(np.zeros((n * 4, 3)).tolist(), [], [tuple(range(4 * i, 4 * i + 4)) for i in range(n)]); me.materials.append(mat('drop', col, .2, emit=.55)); s.me = me; s.o = nosh(bpy.data.objects.new('rain', me)); bpy.context.collection.objects.link(s.o)
    def put(s, t, k=1.0):
        h = s.z1 - s.z0; z = (s.p[:, 2] * h - s.v * t) % h; P = np.stack([s.p[:, 0] + s.sl * z, s.p[:, 1], s.z0 + z], 1); P[int(len(P) * k):] = (0, 0, -90); s.me.vertices.foreach_set('co', (P[:, None] + s.q[None]).astype('f').ravel()); s.me.update()

def bolt(a, b, seed=1, r=.05, m=None):
    """Jagged lightning from a to b with two branches."""
    R = random.Random(seed); m = m or mat('bolt', '#dfe9ff', .3, emit=45); g = empty(name='bolt'); a, b = Vector(a), Vector(b); L = (b - a).length
    def zig(a, b, n, r): pts = [a.lerp(b, i / n) + (Vector((R.uniform(-1, 1), R.uniform(-.3, .3), R.uniform(-.3, .3))) * L * .055 if 0 < i < n else Vector()) for i in range(n + 1)]; o = tube(pts, r, m, g, [1 - .5 * i / n for i in range(n + 1)]); [(setattr(q, 'handle_left_type', 'VECTOR'), setattr(q, 'handle_right_type', 'VECTOR')) for q in o.data.splines[0].bezier_points]; return pts
    P = zig(a, b, 9, r); zig(P[3], P[3] + Vector((L * .22, 0, -L * .22)), 4, r * .5); zig(P[5], P[5] + Vector((-L * .2, 0, -L * .18)), 4, r * .45); return g
def flash(t, *at): return max([0] + [math.exp(-(t - a) * 9) * (1 if (t - a) * 24 % 3 < 2 else .45) for a in at if t >= a])
def sway(c, t, x, y, z, a=.1): c.root.location = (x + a * math.sin(t * 1.3), y, z + a * .7 * math.sin(t * 1.9)); c.puls(t)

# ---------- places ----------
STORM = ('#3f5f8f', '#8fb0cc', '#ffe6bd')
def street(sky_=DAY, e=5, k=.95): sky(*sky_, k); S = sun((.80, 0, .60), e, '#fff1d6', .01); street_set(5, False); [box((20, 160, .1), (s * 16.6, 30, .05), mat('lawn2', '#6ab83c', .9, bump=.9, bump_scale=3, vary=.3)) for s in (1, -1)]; return S
def walkbits():
    """Bus stop on the right-hand pavement: pole with a sign, bench, hedge."""
    P = mat('pole', '#3a4654', .4, .5); cyl(.035, 2.5, (1.15, 1.0, 1.25), P); box((.55, .05, .55), (1.15, .97, 2.3), mat('sign', '#2f7fe0', .35, coat=.5), bevel=.04); box((.34, .03, .18), (1.15, .93, 2.33), mat('swhite', '#ffffff', .4), bevel=.03); [ball((.045, .02, .045), (1.15 + x, .93, 2.20), mat('swhite', '#ffffff', .4), seg=14) for x in (-.11, .11)]
    W = mat('bench', '#c9853f', .6, bump=.4, bump_scale=8, vary=.2); [box((1.5, .11, .04), (-.05, .95 + i * .13, .42), W, bevel=.01) for i in range(3)]; [box((1.5, .03, .11), (-.05, 1.33, .60 + i * .15), W, (-.12, 0, 0), bevel=.01) for i in range(2)]; [box((.05, .4, .42), (x, 1.1, .21), P, bevel=.01) for x in (-.65, .55)]
def pavement():
    """Close set for child-height scenes: pavement across the picture, garden, houses behind."""
    sky(*DAY, .95); sun((.80, 0, .65), 5, '#fff1d6', .01); box((60, 3.0, .1), (0, .3, -.05), mat('pave', '#d3cabb', .85, bump=.3, bump_scale=7, vary=.08)); boxes([((.02, 3.0, .004), (-12 + i * 1.2, .3, .001)) for i in range(21)], mat('gap', '#9b9285', .9)); box((60, 4, .1), (0, -3.2, -.16), mat('road', '#50545c', .85, bump=.4, bump_scale=9, vary=.15)); box((60, 40, .1), (0, 21.8, -.04), mat('lawn2', '#6ab83c', .9, bump=.9, bump_scale=3, vary=.3))
    R = random.Random(5); H = mat('hedge', '#4b9636', .9, bump=1, bump_scale=6, vary=.4); b = blob([((x * .42, 2.35 + R.uniform(-.06, .06), .30), (.34, .30, R.uniform(.34, .42))) for x in range(-24, 25)], .05, 1, 'hedge'); d = b.modifiers.new('d', 'DISPLACE'); tx = bpy.data.textures.new('h', 'CLOUDS'); tx.noise_scale = .12; d.texture = tx; d.strength = .14; b.data.materials.append(H)
    g = empty(); [house((x, 15, 0), w, r, g, seed=i + 2) for i, (x, w, r) in enumerate(((-16, '#e9a48d', '#4b5563'), (-5, '#f4d9a6', '#8e3f34'), (6.5, '#a8cfd6', '#6b4a38'), (17, '#dfe5cd', '#8e3f34')))]; [tree((x, 8 + i % 2 * 2, 0), 5 + i % 3 * .6, g, i, ('#5aa33a', '#6ab83e')[i % 2]) for i, x in enumerate((-10.5, -1.5, 3.4, 11.5))]
def kitchen():
    sky(*DAY, 1.0); sun((.95, 0, .5), 4.2, '#ffeccc', .01); area((-.6, -2.2, 2.3), (0, .6, .9), 1.8, 60, '#fff0dc'); W = mat('kw', '#8fc9c4', .9, bump=.15, bump_scale=20); wt = mat('kt', '#fbf7ee', .5); F = checker('kf', '#f6ecd8', '#e08a5a', 2.6, .3, .3); box((6, 5, .1), (0, 0, -.05), F); [setattr(box(s, l, W), 'visible_shadow', False) for s, l in (((6, .1, 1.05), (0, 1.55, .52)), ((6, .1, 3.2), (0, 1.55, 3.75)), ((2.1, .1, 1.3), (-1.95, 1.55, 1.6)), ((2.3, .1, 1.3), (1.85, 1.55, 1.6)), ((.1, 5, 5.4), (-2.0, 0, 2.7)), ((.1, 5, 5.4), (2.05, 0, 2.7)))]
    [box(s, l, wt, bevel=.01) for s, l in (((1.75, .14, .07), (-.1, 1.52, 1.02)), ((1.75, .14, .07), (-.1, 1.52, 2.16)), ((.07, .14, 1.2), (-.95, 1.52, 1.6)), ((.07, .14, 1.2), (.72, 1.52, 1.6)), ((.04, .08, 1.2), (-.1, 1.52, 1.6)), ((1.6, .08, .04), (-.1, 1.52, 1.6)))]
    C = mat('cab', '#f2b84b', .45, coat=.3); D = mat('cabd', '#ffc95f', .4, coat=.3); box((4.1, .6, .80), (0, 1.22, .40), C, bevel=.02); box((4.2, .66, .05), (0, 1.20, .83), mat('ctop', '#fff6e6', .25, coat=.5), bevel=.01); [(box((.58, .02, .64), (-1.7 + i * .66, .91, .42), D, bevel=.02), ball(.018, (-1.48 + i * .66, .89, .60), mat('knob', '#7a4a24', .3), seg=12)) for i in range(6)]
    box((.62, .52, .03), (.55, 1.18, .865), mat('hob', '#15181e', .15, coat=1), bevel=.01); [_torus(.09, .008, (.55 + x, 1.15, .885), mat('ring', '#ff5a2a', .4, emit=4 if x < 0 else 0)) for x in (-.14, .14)]; sh = mat('shelf', '#a8683a', .6, bump=.3, bump_scale=9); box((.9, .22, .035), (1.45, 1.42, 1.62), sh, bevel=.008); [cyl(.06, .14, (1.15 + i * .2, 1.42, 1.71), mat('jar%d' % i, c, .35, coat=.5)) for i, c in enumerate(('#e0452e', '#3f8fe0', '#5aa33a', '#b06be0'))]
    g = empty(); box((60, 30, .1), (0, 17, -.3), mat('lawn2', '#6ab83c', .9, bump=.9, bump_scale=3, vary=.3)); tree((-1.6, 9, -.3), 5, g, 3, '#5aa33a'); house((3, 22, -.3), '#e9a48d', '#4b5563', g, seed=4)
def kettle(loc):
    g = empty(loc); m = mat('kettle', '#e0322b', .2, .1, coat=1); lathe([(0, 0), (.115, 0), (.13, .03), (.125, .10), (.085, .165), (.05, .18), (0, .185)], m, parent=g); ball(.018, (0, 0, .20), mat('kb', '#20242a', .3), g); tube([(.10, 0, .07), (.16, 0, .11), (.195, 0, .17)], .022, m, g, [1.3, 1, .75]); tube([(-.09, 0, .15), (-.09, 0, .25), (.0, 0, .295), (.08, 0, .25), (.07, 0, .16)], .011, mat('kb', '#20242a', .3), g); return g, Vector(loc) + Vector((.20, 0, .18))

class Corn:
    """A dry cornfield on brown soil with a track down the middle; wet(k) turns it green and tall."""
    def __init__(s, rows=26, track=1.1, n=2200, seed=3, hz='#ffe9c4'):
        R = random.Random(seed); s.st = mat('stalk', '#c9a25a', .8); s.lf = mat('cleaf', '#d6b26a', .75, sss=.15); s.P = []; s.so = mat('soil', '#b98a58', .95, bump=1, bump_scale=3, vary=.3); box((260, 260, .1), (0, 90, -.05), s.so); cob = mat('cob', '#ffcf3a', .5, bump=.8, bump_scale=60)
        for k in range(3):
            g = empty(); h = 1.55 + .12 * k; tube([(0, 0, 0), (.02, .01, h * .5), (0, 0, h)], .017, s.st, g, [1.2, 1, .5]); Q = random.Random(k)
            for i in range(8): a = i * 2.4 + Q.uniform(-.3, .3); z = h * (.18 + .095 * i); L = .46 - .025 * i; d = Vector((math.cos(a), math.sin(a), 0)); w = Vector((-d.y, d.x, 0)) * .035; vs = []; [vs.extend([Vector((0, 0, z)) + d * L * u + Vector((0, 0, L * (.9 * u - 1.35 * u * u))) + w * q * math.sin(pi * min(1, .12 + .88 * u)) for q in (-1, 1)]) for u in (0, .2, .4, .6, .8, 1)]; me = bpy.data.meshes.new('lf'); me.from_pydata(vs, [], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(5)]); me.materials.append(s.lf); o = bpy.data.objects.new('lf', me); bpy.context.collection.objects.link(o); o.parent = g
            [tube([(0, 0, h), (.07 * math.cos(a), .07 * math.sin(a), h + .14)], .006, s.lf, g) for a in (0, 1.6, 3.1, 4.7)]; ball((.03, .03, .09), (.04, -.02, h * .55), cob, g, (0, .3, 0), 14); s.P.append(Copies(g))
        s.I = []
        for i in range(n):
            row = (i % 2 * 2 - 1); x = row * (track + .62 * (abs(R.gauss(0, 1)) * 9 // 1)) + R.uniform(-.08, .08); y = -3 + 62 * R.random() ** 1.5; s.I.append((s.P[i % 3].add((x, y, 0), R.uniform(0, 6), 1), R.uniform(.82, 1.12), R.uniform(0, .5)))
        s.wet(0)
    def wet(s, k, t=0):
        for m, a, b in ((s.st, '#c9a25a', '#5f9a34'), (s.lf, '#dbb96f', '#4fae34'), (s.so, '#c0905c', '#6b4528')):
            nt = m.node_tree; c = tuple(_mix(rgb(a)[:3], rgb(b)[:3], k)); ra = [n for n in nt.nodes if n.type == 'VALTORGB']
            if ra: e = ra[0].color_ramp.elements; e[0].color = tuple(x * .72 for x in c) + (1,); e[1].color = tuple(min(1, x * 1.25) for x in c) + (1,)
            else: nt.nodes['Principled BSDF'].inputs['Base Color'].default_value = c + (1,)
        for e, q, o in s.I: u = ease((k - o * .6) / .4); z = q * (.80 + .30 * u + .06 * math.sin(pi * u)); e.scale = (q * (.9 + .2 * u), q * (.9 + .2 * u), z); e.rotation_euler.x = .03 * math.sin(t * 2.2 + o * 30)
def farmhouse(x=-7, y=36):
    g = empty(); house((x, y, 0), '#fbf6ea', '#8e3f34', g, seed=7); b = empty((x + 15, y + 4, 0), g); R_ = mat('barn', '#c0392b', .8, bump=.3, bump_scale=4, vary=.15); W = mat('btrim', '#fbf6ea', .6); box((8, 10, 5), (0, 0, 2.5), R_, parent=b); F = mat('broof', '#5b6470', .7)
    [box((5.1, 10.8, .2), (s * 2.1, 0, 6.35), F, (0, s * .62, 0), b) for s in (1, -1)]; me = bpy.data.meshes.new('gb'); me.from_pydata([(-4, -5, 5), (4, -5, 5), (0, -5, 7.8)], [], [(0, 1, 2)]); me.materials.append(R_); o = bpy.data.objects.new('gb', me); bpy.context.collection.objects.link(o); o.parent = b; box((3, .1, 3.2), (0, -5.05, 1.6), W, parent=b); box((2.7, .1, 2.9), (0, -5.1, 1.5), R_, parent=b); cyl(1.6, 9, (7, 3, 4.5), mat('silo', '#cfd6da', .4, .5), parent=b); ball((1.6, 1.6, 1.2), (7, 3, 9), F, b); return g
def grandpa(face='wow'): p = kit2.person('#b9784f', '#d9d9dc', '#4f7fc0', '#3a5a8c', face, 'straw', '#e6e6e8', scale=1.12); return p

# ---------- shots ----------
def s_storm():
    """A thunderstorm the size of a house on a red leash, and a very small girl."""
    S = street(STORM, 3.6, 1.0); p = june('wow'); p['root'].location = (.0, -.1, 0); p['root'].rotation_euler.z = pi - .2; c = Puff(1, 10.5); c.root.rotation_euler.x = .34; l = Leash(.014); R_ = Rain(1500, (0, 7), 11, 7, 0, 7, .5, .009, 12, slant=.06); L = pt((0, 2, 6), 0, '#cfdcff', .6); B = [bolt((-3.2, 7.5, 6.2), (-4.4, 9, .2), 2, .05), bolt((3.1, 7.5, 6.4), (4.9, 10, .2), 5, .05)]; area((-2, -4, 2.2), (0, 0, .7), 1.6, 90, '#ffeed2'); cam = Cam(21)
    def f(t, D):
        k = flash(t, .18, 1.55); sway(c, t, 0, 7.5, 7.6 + .2 * t, .15); c.dark(.72, .55 * k); c.face('wave' if t > .5 else 'o', t, (1.1, 2.4)); R_.put(t); L.data.energy = 2600 * k; [setattr(b, 'location', (0, 0, 0 if (i == 0 and .18 <= t < .40) or (i == 1 and 1.55 <= t < 1.80) else -99)) for i, b in enumerate(B)]
        j = .03 * math.sin(t * 15); arm(p, 0, 2.75 + j, .05, .15); arm(p, 1, 2.75 - j, .05, .15); p['body'].rotation_euler.x = -.10; p['head'].rotation_euler = (.30, 0, .25 * math.sin(t * 2)); blink_p(p, t, (.9, 2.2)); h = hand(p, 1); l.put(h, under(c, .17), .05, .05, t)
        e = ease(t / D); cam.put(lerp((.5, -3.4, .62), (.35, -2.7, .55), e), lerp((0, 3, 2.75), (0, 3, 2.9), e), None, .03 + .08 * k, t * 2)
    return f
def s_drag():
    """It pulls her down the street on her heels."""
    S = street(STORM, 3.6, 1.0); p = june('wow'); c = Puff(1, 9); c.root.rotation_euler = (.30, 0, 0); l = Leash(.013); R_ = Rain(900, (0, 2), 8, 10, 0, 7, .5, .007, 12, slant=.1); L = pt((0, -1, 5), 0, '#cfdcff', .6); D_ = mat('spl', '#dff0ff', .1, emit=.3); sp = [(ball(.016, (0, 0, -9), D_, seg=8), q % 2, (q * .37) % 1) for q in range(22)]; area((-2, -6, 2.2), (0, -2, .7), 1.6, 110, '#ffeed2'); cam = Cam(27)
    def f(t, D):
        y = 2.2 + 1.5 * t + .25 * math.sin(t * 3); k = flash(t, 1.9); up = .22 * max(0, math.sin((t - 1.5) * 3.2)) * (t > 1.5); sway(c, t, .3, y + 6.0, 6.2, .2); c.dark(.72, .5 * k); c.face('o', t, (.8, 2.1)); R_.o.location.y = y; R_.put(t); L.location.y = y; L.data.energy = 2200 * k
        p['root'].location = (.0, y, up); p['root'].rotation_euler = (.0, 0, pi); w = math.sin(t * 24); p['body'].rotation_euler.x = .28; [setattr(p['legs'][i], 'rotation_euler', (.55 + .25 * s * math.sin(t * 13) * (up > .02), 0, 0)) for i, s in ((0, 1), (1, -1))]; [arm(p, i, 3.3 + .03 * w, .06, .05) for i in (0, 1)]; p['head'].rotation_euler = (.05, .08 * w * .5, .12 * math.sin(t * 5)); blink_p(p, t, (.5, 1.9)); l.put(hand(p, 0), under(c, .17), .0, .03, t)
        for o, s, a in sp: u = (t * 2.3 + a) % 1; o.location = ((s - .5) * .22 + (a - .5) * .7 * u, y - .3 - .7 * u, .02 + 1.2 * u * (1 - u) * (.3 + a * .6)) if up < .02 else (0, 0, -9)
        cam.put((.45, y - 3.3, .95), (.05, y + .8, 1.55), None, .03 + .06 * k, t * 2)
    return f
def s_found():
    """Bus stop. A cloud the size of a pillow is asleep on the bench."""
    pavement(); walkbits(); c = Puff(1, .46, .02); p = june('wow'); cam = Cam(36, 6); area((-1.5, -2.5, 1.7), (0, .8, .6), 1.4, 45, '#fff0dc')
    def f(t, D):
        k = ease((t - .9) / .5); c.root.location = (-.05, 1.05, .555 + .16 * ease((t - 1.5) / .6) + .012 * math.sin(t * 3)); c.root.rotation_euler.z = -.45 * ease((t - 1.5) / .5); c.puls(t, .035); c.face('happy', t, tuple(np.arange(0, 1.25, .06)) + (2.2,)); x = lerp(-1.35, -.72, ease(t / .8)); dz = walk(p, t, 1.8, .4 * (t < .8)); p['root'].location = (x, .55, dz * (t < .8)); p['root'].rotation_euler.z = -pi / 2 - .45 - .1; p['body'].rotation_euler.x = -.26 * k; p['head'].rotation_euler = (-.10 * k, 0, 0); arm(p, 1, .1 + .9 * ease((t - 1.3) / .5), .1, .35); blink_p(p, t, (1.1, 2.3))
        e = ease(t / D); cam.put(lerp((.75, -2.7, 1.05), (.45, -2.05, .98), e), lerp((-.25, 1, .82), (-.25, 1, .78), e), (-.2, .8, .7), .008, t)
    return f
def s_home():
    """She walks home; it bobs along behind."""
    pavement(); c = Puff(1, .60, .02); p = june('happy'); area((0, -3, 1.9), (0, .5, .7), 1.6, 45, '#fff0dc'); cam = Cam(36, 6)
    def f(t, D):
        x = -1.2 + 1.05 * t; dz = walk(p, t, 2.5, .5); p['root'].location = (x + .36, .3, dz); p['root'].rotation_euler.z = -pi / 2 - .30; b = ease((t - .9) / .4); p['head'].rotation_euler = (.0, 0, -.55 * (1 - 0) * math.sin(pi * max(0, min(1, (t - .8) / 1.2)))); c.root.location = (x - .48, .32, .92 + .09 * abs(math.sin(t * 5.5))); c.root.rotation_euler = (0, .10 * math.cos(t * 5.5), .55); c.puls(t, .04); c.face('happy', t, (.7, 1.8)); blink_p(p, t, (1.3,)); cam.put((x + .05, -2.75, .95), (x + .0, .4, .78), None, .008, t)
    return f
def s_named():
    """Nose to nose. Puff."""
    pavement(); c = Puff(1, .62, .017); p = june('happy'); area((-.8, -1.7, 1.5), (0, .3, .9), .8, 18, '#fff0dc'); cam = Cam(44, 4)
    def f(t, D):
        k = ease((t - .25) / .3); h = .05 * abs(math.sin(t * 9)) * (t > .5); p['root'].location = (-.30, .35, h); p['root'].rotation_euler.z = -pi / 2 - .55; c.root.location = (.30, .30, 1.02 + .5 * h + .015 * math.sin(t * 4)); c.root.rotation_euler.z = -.60; c.size(.62 * (1 + .08 * k * math.exp(-max(0, t - .5) * 3))); c.puls(t, .03); c.face('o' if t < .45 else 'happy', t, (.9,)); arm(p, 0, 1.5, -.25, .5); arm(p, 1, 1.55, -.1, .4); p['head'].rotation_euler = (.06, .14 * math.sin(t * 6), 0); blink_p(p, t, (.35,)); e = ease(t / D); cam.put(lerp((.16, -2.05, 1.05), (.14, -1.8, 1.05), e), (.10, .3, .93), (0, .2, 1), .005, t)
    return f
def s_kettle():
    """It drinks the steam and swells."""
    kitchen(); k_, tip = kettle((.41, 1.15, .885)); c = Puff(1, .62, .017); p = june('happy'); p['root'].location = (-.24, .50, 0); p['root'].rotation_euler.z = -1.95; m = soft('#ffffff', .75, .5); S = [nosh(ball(.05, (0, 0, -9), m, seg=16)) for _ in range(12)]; cam = Cam(35, 7)
    def f(t, D):
        g = ease((t - .35) / 1.3); s = lerp(.62, 1.05, g) * (1 + .03 * math.sin(t * 14) * g); c.size(s); P = Vector((.62 + .03 * math.sin(t * 2), .92, 1.52 + .10 * g)); c.root.location = P; c.root.rotation_euler = (.18, 0, -.25); c.puls(t, .03); c.face('o' if t < 1.55 else 'happy', t, (.2, 1.7)); k_.rotation_euler = (0, .02 * math.sin(t * 40), 0); mo = P + Vector((0, -.27 * s, -.06 * s))
        for i, o in enumerate(S): u = (t * 1.6 + i / 12) % 1; q = lerp(tuple(tip), tuple(mo), u); o.location = (q[0] + .05 * math.sin(u * 9 + i) * (1 - u), q[1], q[2]); o.scale = ((.35 + 1.3 * math.sin(pi * u)),) * 3
        arm(p, 0, 1.9 + .3 * math.sin(t * 8), .5, .5); arm(p, 1, 1.7 - .3 * math.sin(t * 8), .4, .6); p['head'].rotation_euler = (.28, 0, -.1); blink_p(p, t, (.8,)); e = ease(t / D); cam.put(lerp((.16, -2.15, 1.35), (.16, -2.4, 1.42), e), lerp((.18, 1, 1.15), (.18, 1, 1.22), e), (.2, .9, 1.2), .006, t)
    return f
def s_kitchen():
    """Raining indoors: Puff squashed against the ceiling, June under an umbrella."""
    kitchen(); c = Puff(1, 2.5); c.root.scale = (2.7, 2.1, 2.3); p = june('wow'); p['root'].location = (-.12, .0, 0); p['root'].rotation_euler.z = pi - .15; R_ = Rain(700, (0, .3), 3.2, 2.2, 0, 2.3, .16, .0035, 5); w, mp = water_mat('#7fb7c9', 3, .5, .03, .03); box((4, 3.4, .03), (0, -.3, .015), w); u = empty(parent=p['elbows'][1]); u.location = (0, .01, -.27); um = mat('umb', '#e8433b', .5, coat=.3); um2 = mat('umb2', '#ffffff', .5)
    U = empty((0, 0, 0)); cyl(.008, .75, (0, 0, .30), mat('stick', '#3a2a1c', .5), parent=U); lathe([(0, .70), (.14, .68), (.30, .61), (.42, .50), (.44, .44), (.425, .445), (.29, .595), (0, .685)], um, parent=U, seg=32); dk = [(rduck()[0], x) for x in (-.62, .62)]; cam = Cam(29, 9); area((.2, -2.6, .9), (0, .5, 1.2), 1.2, 30, '#dfeaff')
    def f(t, D):
        c.root.location = (.05 * math.sin(t * 2), 1.0 - .2, 2.52 + .03 * math.sin(t * 2.4)); c.root.rotation_euler.x = .28; c.dark(.30); c.puls(t, .012); c.face('wave', t, (.5, 1.6), (.4 * math.sin(t * 3), 0)); R_.put(t); mp.inputs['Location'].default_value = (t * .3, t * .5, t); arm(p, 1, 1.75, -.1, 1.0); arm(p, 0, .1, .35, .2); h = hand(p, 1); U.location = h + Vector((0, 0, -.14)); U.rotation_euler = (-.05, .06 * math.sin(t * 3), 0); p['head'].rotation_euler = (.16, 0, -.25 + .5 * ease((t - .8) / .4)); blink_p(p, t, (.3, 1.4))
        for d, x in dk: d.location = (x + .05 * math.sin(t * 1.5 + x), -.55 + .1 * x + .12 * t, .035 + .01 * math.sin(t * 5 + x * 3)); d.scale = (.8,) * 3; d.rotation_euler = (.06 * math.sin(t * 4), 0, .5 * x + .3 * t)
        e = ease(t / D); cam.put(lerp((.25, -3.1, 1.0), (.15, -2.75, 1.05), e), (0, .3, 1.36), (0, 0, 1), .006, t)
    return f
def s_house():
    """Sunday: it swells past the roofs."""
    street(DAY, 4.6); p = june('wow'); p['root'].rotation_euler.z = -.25; p['root'].location = (.5, -.6, 0); c = Puff(1, 4); l = Leash(.014); car_ = carm('#3f8fe0'); car_.location = (-3.0, 7, 0); area((2, -4, 2), (.4, -.6, .8), 1.6, 70, '#fff0dc'); cam = Cam(23)
    def f(t, D):
        k = ease(t / 1.9); s = lerp(4.0, 17, k) * (1 + .04 * math.sin(t * 12) * (1 - k)); c.size(s); c.root.rotation_euler.x = .22; sway(c, t, 0, 15, lerp(6.5, 13.0, k), .1); c.face('happy' if t > 1.2 else 'o', t, (1.6,)); arm(p, 1, 2.5, .1, .2); arm(p, 0, .2 + .9 * k, .5, .3); p['head'].rotation_euler = (.35 * k, 0, 0); l.put(hand(p, 1), under(c, .19), .4, .05, t); e = ease(t / D); cam.put(lerp((.9, -3.6, 1.3), (1.1, -4.6, 1.0), e), lerp((.2, 5, 3.0), (.1, 5, 4.3), e), None, .02, t)
    return f
def scale_set():
    """A meadow with a giant seesaw. Returns the plank pivot."""
    sky(*DAY, .95); sun((.80, 0, .6), 4.8, '#fff1d6', .01); g = empty(); box((900, 900, .1), (0, 300, -.05), mat('mead', '#74bb43', .95, bump=.8, bump_scale=.6, vary=.25)); R = random.Random(4); hl = mat('hill', '#5f9f4a', .95, vary=.2, bump_scale=.05); haze(hl, rgb('#cfe4f6'), .0016); [ball((R.uniform(70, 130), 50, R.uniform(18, 38)), (x, 230 + R.uniform(0, 60), 0), hl, seg=32) for x in range(-300, 301, 75)]; forest([(R.uniform(-90, 90), R.uniform(55, 150), 0) for _ in range(70)], 9)
    cyl(3.2, 5.6, (0, 0, 2.8), mat('piv', '#e0452e', .35, coat=.5), .5, rot=(0, 0, 0)); pv = empty((0, 0, 5.7)); box((32, 12, .7), (0, 0, 0), mat('plank', '#d99a50', .6, bump=.5, bump_scale=1, vary=.2), parent=pv, bevel=.1); [box((.5, 12.1, .75), (x, 0, 0), mat('pst', '#ffffff', .5), parent=pv, bevel=.05) for x in (-15.7, 15.7)]; return pv
def s_weigh():
    """Puff balances a hundred elephants (about five tons each)."""
    pv = scale_set(); c = Puff(1, 15); c.root.parent = pv; E = elephant()[0]; P = Copies(E); I = []
    n = 0
    for lay, (nx, ny) in enumerate(((5, 7), (4, 6), (4, 5), (3, 4), (3, 3))):
        for i in range(nx):
            for j in range(ny):
                if n < 100: I.append((P.add((8.7 + (i - (nx - 1) / 2) * 2.35, (j - (ny - 1) / 2) * 1.6, 0), .15 * ((i * 7 + j * 3) % 5 - 2), .62, pv), .35 + lay * 1.87, n)); n += 1
    c.root.rotation_euler.z = -.45; area((-10, -50, 30), (0, 0, 8), 20, 9000, '#fff0dc'); cam = Cam(33)
    def f(t, D):
        for o, z, i in I: u = (t - .35 - i * .019) / .35; o.location.z = z + 26 * max(0, 1 - max(0, u)) ** 2 + (.25 * math.exp(-max(0, u - 1) * 6) * abs(math.sin((u - 1) * 9)) if u > 1 else 0); o.hide_render = u <= 0
        k = ease((t - .5) / 2.2); pv.rotation_euler.y = lerp(-.20, 0, k) + .012 * math.sin(t * 5) * math.exp(-max(0, t - 2.7)); c.root.location = (-8.4, -.5, 3.7 + .12 * math.sin(t * 2)); c.puls(t); c.face('o' if 1.0 < t < 2.6 else 'happy', t, (.5, 3.2), (.6, 0)); e = ease(t / D); cam.put(lerp((-31, -40, 11), (-25, -42, 12), e), lerp((-.8, 0, 6.5), (-.6, 0, 6.5), e), None, .1, t)
    return f
def s_air():
    """Swap the elephants for the air underneath it: the air is heavier, so the cloud goes up."""
    pv = scale_set(); c = Puff(1, 15); c.root.parent = pv; m, nt, p_ = new_('airm'); p_.inputs['Base Color'].default_value = rgb('#58b8ff'); p_.inputs['Alpha'].default_value = .50; p_.inputs['Roughness'].default_value = .15; p_.inputs['Emission Color'].default_value = rgb('#58b8ff'); p_.inputs['Emission Strength'].default_value = .35; A = box((11, 9, 9), (8.9, 0, 4.9), m, parent=pv, bevel=.5); A.visible_shadow = False; w = mat('tx', '#ffffff', .5, emit=1.0); c.root.rotation_euler.z = -.45; T = text('AIR', 4.2, (8.9, -4.7, 5.2), w, (pi / 2, 0, 0), pv, .12); R = random.Random(2); D_ = [(ball(.16, (0, 0, 0), w, pv, seg=8), R.uniform(4, 14), R.uniform(-4, 4), R.uniform(0, 1)) for _ in range(34)]; area((-10, -50, 30), (0, 0, 8), 20, 9000, '#fff0dc'); cam = Cam(33)
    def f(t, D):
        u = (t - .15) / .45; A.location.z = T.location.z = 4.9 + 24 * max(0, 1 - max(0, u)) ** 2; T.location.z += .3; k = ease((t - .6) / .7); q = max(0, t - .6); pv.rotation_euler.y = .23 * k + .05 * math.exp(-q * 2.5) * math.sin(q * 9) * (t > .6); fl = ease((t - 1.3) / 2.2); c.root.location = (-8.4 + 1.5 * fl, -.5, 3.7 + 5.5 * fl + .25 * math.sin(t * 2)); c.root.rotation_euler.y = -.23 * k * fl; c.puls(t, .03); c.face('o' if .6 < t < 1.5 else 'happy', t, (2.3, 3.3))
        for o, x, y, a in D_: o.location = (x, y, A.location.z - 4 + 8 * ((a + t * .25) % 1))
        e = ease(t / D); cam.put(lerp((-25, -42, 12), (-22, -47, 14), e), lerp((-.6, 0, 6.5), (-.6, 0, 8.5), e), None, .1, t)
    return f
def s_scared():
    """A balloon pops. Puff's face falls and the white drains out of it."""
    street(('#4f86c6', '#9cc4e6', '#ffeccb'), 4); c = Puff(1, 9); c.root.rotation_euler.x = .12; b = ball((.42, .42, .5), (0, 0, 0), mat('bal', '#ff3f6e', .2, coat=.8, sss=.2)); s_ = tube([(0, 0, -.5), (.05, 0, -1.2), (-.05, 0, -2)], .012, mat('str', '#ffffff', .6), b); R = random.Random(1); Q = [(box((.12, .02, .1), (0, 0, -99), mat('bal', '#ff3f6e', .4)), Vector((R.uniform(-1, 1), R.uniform(-1, .3), R.uniform(-.6, 1)))) for _ in range(12)]; area((-4, -6, 9), (0, 9, 7), 4, 500, '#fff0dc'); cam = Cam(33)
    def f(t, D):
        u = t - .38; pos = Vector((1.3 - .3 * t, 5.5, 5.9 + 1.2 * min(t, .38))); b.location = pos if u < 0 else (0, 0, -99); [setattr(o, 'location', pos + d * 3.0 * min(u, .5) - Vector((0, 0, 4 * u * u)) if 0 < u < .8 else (0, 0, -99)) for o, d in Q]; [setattr(o, 'rotation_euler', (t * 9 + i, t * 7, i)) for i, (o, _) in enumerate(Q)]; j = .10 * math.sin(t * 40) * (u > 0); c.root.location = (j, 11, 6.9 + .3 * math.exp(-max(0, u) * 5) * (u > 0)); c.dark(.72 * ease((u - .1) / .8)); c.face('happy' if u < 0 else 'o' if u < .5 else 'wave', t, (.1,), (.5 * (u < 0), 0)); e = ease(t / D); cam.put(lerp((.3, -3, 3.6), (.1, -1, 4.2), e), (0, 11, 6.3), None, .02 + .1 * (u > 0) * math.exp(-max(0, u) * 4), t * 3)
    return f
def s_bolt():
    """Lightning. June dives for the kerb, a letterbox is toast."""
    street(STORM, 3.0, .9); c = Puff(1, 11); c.root.rotation_euler.x = .25; B = bolt((1.0, 8, 6.3), (1.55, 2.2, 1.05), 3, .045); B2 = bolt((-2.5, 9, 6.3), (-4.5, 13, 0), 7, .05); L = pt((1.2, 1.4, 2.4), 0, '#cfdcff', .3); p = june('wow'); mb = empty((1.55, 2.2, 0)); W = mat('mbp', '#8a5a30', .8); box((.09, .09, .95), (0, 0, .47), W, parent=mb); M = mat('mbx', '#2f7fe0', .3, .2, coat=.6); box((.26, .44, .2), (0, 0, 1.02), M, parent=mb, bevel=.03); q_ = cyl(.13, .44, (0, 0, 1.12), M, parent=mb, rot=(pi / 2, 0, 0)); sm = soft('#4a4f5a', .8, .05); S = [nosh(ball(.14, (0, 0, -9), sm, seg=16)) for _ in range(9)]; sk = mat('spark', '#fff0b0', .3, emit=18); R = random.Random(3); K = [(ball(.018, (0, 0, -9), sk, seg=6), Vector((R.uniform(-1, 1), R.uniform(-1, .4), R.uniform(.3, 1.3)))) for _ in range(40)]; R_ = Rain(1300, (0, 5), 11, 9, 0, 6.5, .45, .007, 12, slant=.06); l = Leash(.013); area((-2, -4, 2.2), (0, 0, .7), 1.6, 80, '#ffeed2'); cam = Cam(25)
    def f(t, D):
        T0 = .40; k = flash(t, T0, .62, 2.35); sway(c, t, 0, 9.5, 7.8, .1); c.dark(.8, .6 * k); c.face('o' if t < 2.9 else 'sad', t, (1.9, 2.8)); B.location.z = 0 if T0 <= t < .58 or .62 <= t < .78 else -99; B2.location.z = 0 if 2.35 <= t < 2.58 else -99; L.data.energy = 1500 * k; R_.put(t); u = t - T0
        g = M.node_tree.nodes['Principled BSDF']; g.inputs['Base Color'].default_value = rgb('#2f7fe0') if u < 0 else rgb('#1a1c20'); g.inputs['Emission Color'].default_value = (1, .35, .05, 1); g.inputs['Emission Strength'].default_value = 5 * math.exp(-max(0, u) * 1.2) if u > 0 else 0; mb.rotation_euler.y = .3 * ease(u / .15) if u > 0 else 0
        for i, (o, v) in enumerate(K): o.location = Vector((1.55, 2.2, 1.1)) + v * 2.6 * u - Vector((0, 0, 4.9 * u * u)) if 0 < u < .9 else (0, 0, -9)
        for i, o in enumerate(S): w = (u * .55 + i / 9) % 1; o.location = (1.62 + .2 * math.sin(i * 2 + t), 2.2, 1.2 + 1.7 * w) if u > .25 and u * .55 > w * .7 else (0, 0, -9); o.scale = (.5 + 1.6 * w,) * 3
        d = ease(u / .28) if u > 0 else 0; h = .35 * math.sin(pi * min(1, max(0, u / .35))); p['root'].location = (lerp(.55, -.45, d), lerp(1.2, .35, d), h - .30 * ease((u - .3) / .2)); p['root'].rotation_euler.z = pi + lerp(-.3, .25, d); cr = ease((u - .28) / .2); [setattr(p['legs'][i], 'rotation_euler', (1.25 * cr + .5 * (1 - cr) * d * (1 - 2 * i), 0, 0)) for i in (0, 1)]; [setattr(p['knees'][i], 'rotation_euler', (-1.9 * cr, 0, 0)) for i in (0, 1)]; [arm(p, i, lerp(2.3 if i else .3, 2.5, d), .15, lerp(.2, 1.5, d)) for i in (0, 1)]; p['head'].rotation_euler = (-.15 * d + .35 * ease((u - 1.5) / .4), 0, .35 * ease((u - 1.4) / .4)); blink_p(p, t, (.42, .5, .58, .66, 2.0, 2.36)); l.put(hand(p, 1), under(c, .17), .25, .05, t)
        e = ease(t / D); cam.put(lerp((.35, -3.5, 1.15), (.1, -3.1, .95), e), lerp((.25, 3, 2.35), (.0, 3, 2.3), e), None, .02 + .12 * k, t * 3)
    return f
def s_know():
    """She looks up at it. It looks back at her."""
    street(('#4f7ab0', '#9dbdd8', '#ffe3b8'), 4); c = Puff(1, 6.5); c.root.rotation_euler = (.2, 0, .1); p = june('sad'); p['root'].location = (-.34, -.2, 0); p['root'].rotation_euler.z = -2.0; R_ = Rain(260, (0, 1.5), 5, 4, 0, 4.5, .3, .005, 8); l = Leash(.010); area((-1.2, -2.3, 1.6), (-.3, -.2, .9), 1, 42, '#ffeed2'); cam = Cam(31, 7); td = mat('tear', '#8fd0ff', .05, coat=1, emit=.3); T = [ball((.05, .05, .09), (0, 0, -9), td, seg=14) for _ in range(2)]
    def f(t, D):
        sway(c, t, .9, 6.5, 3.75, .06); c.dark(.45); c.face('sad', t, (.9,), (-.7, .2)); R_.put(t, .8); k = ease((t - .3) / .5); arm(p, 1, .9, .0, 1.1); arm(p, 0, .9 + .2 * k, -.05, 1.1); p['head'].rotation_euler = (.30 * k - .05, 0, 0); p['body'].rotation_euler.x = .02; blink_p(p, t, (1.05,)); bpy.context.view_layer.update(); l.put(hand(p, 1), under(c, .17), .3, .02, t)
        for o, e_, a in zip(T, c.eyes, (.0, .55)): u = (t * .8 + a) % 1; o.location = e_.matrix_world.translation + Vector((0, -.25, -.25 - 1.6 * u * u)); o.scale = (min(1, u * 4),) * 3
        e = ease(t / D); cam.put(lerp((.45, -2.5, 1.0), (.30, -2.2, 1.02), e), lerp((.10, 2, 1.55), (.06, 2, 1.5), e), (-.3, -.2, 1), .006, t)
    return f
def farm_light(k=.95): sky('#2f7fd6', '#8cc0ee', '#ffeac6', k); sun((.85, 0, .55), 5.0, '#fff0d0', .01)
def s_farm():
    """Down the dusty track between rows of dead corn, towing half a sky."""
    farm_light(); C = Corn(); farmhouse(); c = Puff(1, 26); c.root.rotation_euler.x = .20; p = june('happy'); l = Leash(.014); du = soft('#d9b27e', .6, .15); S = [nosh(ball(.10, (0, 0, -9), du, seg=12)) for _ in range(14)]; g = grandpa('wow'); g['root'].location = (1.0, 15, 0); g['root'].rotation_euler.z = pi; area((-2, -6, 3), (0, -1, .8), 2, 120, '#fff0dc'); cam = Cam(25)
    def f(t, D):
        y = 8.2 - 1.25 * t; dz = walk(p, t, 2.3, .5); p['root'].location = (.0, y, dz); p['root'].rotation_euler.z = pi; arm(p, 1, 2.75 + .08 * math.sin(t * 7), .08, .1); p['head'].rotation_euler = (.02, .05 * math.sin(t * 7), .12 * math.sin(t * 1.7)); sway(c, t, 0, y + 24, 16.5, .15); c.dark(.22); c.face('happy', t, (.9, 2.6)); C.wet(0, t); l.put(hand(p, 1), under(c, .18), .5, .06, t); blink_p(p, t, (1.2, 2.9)); [arm_(g, t) for _ in (0,)]
        for i, o in enumerate(S): u = (t * 1.1 + i / 14) % 1; o.location = ((i % 3 - 1) * .18, y + .3 + 1.1 * u, .05 + .28 * u); o.scale = (.3 + 2.0 * u,) * 3
        e = ease(t / D); cam.put((lerp(.9, .35, e), y - 3.9, lerp(1.5, .95, e)), (0, y + 3, lerp(2.5, 2.6, e)), None, .02, t)
    return f
def arm_(g, t, k=1): g['arms'][0].rotation_euler = (0, -(2.5 + .25 * math.sin(t * 8)) * k, 0); g['arms'][1].rotation_euler = (.1, .1, 0)
def s_letgo():
    """The red leash slips out of her hand and goes up."""
    farm_light(); C = Corn(n=1500, track=1.3); c = Puff(1, 20); c.root.rotation_euler.x = .25; p = june('sad'); p['root'].location = (-.15, 1.0, 0); p['root'].rotation_euler.z = -.45; l = Leash(.012); area((-1.6, -2.5, 2.4), (-.1, 1, .9), 1.4, 65, '#fff0dc'); cam = Cam(27, 9); h0 = [None]
    def f(t, D):
        u = t - .75; C.wet(0, t); c.root.location = (1.0, 19, 12.5 + 1.1 * max(0, u) ** 1.5); c.puls(t); c.dark(.30); c.face('sad' if t < 1.5 else 'happy', t, (1.5,)); op = ease(u / .3); arm(p, 1, 2.55 - .15 * op, .05, .15 + .1 * op); arm(p, 0, .1 + .4 * op, .1, .3); p['head'].rotation_euler = (.38, 0, 0); blink_p(p, t, (.55, 1.9)); h = hand(p, 1)
        if u < 0 or h0[0] is None: h0[0] = h.copy() if u < 0 else h
        a = h if u < 0 else h + Vector((.15 * math.sin(u * 5), 0, 1.5 * u * u + .9 * u)); l.put(a, under(c, .18), .35 + .2 * max(0, u), .07 + .1 * max(0, u), t); e = ease(t / D); cam.put(lerp((.6, -1.9, .95), (.75, -2.4, .75), e), lerp((.15, 2, 1.75), (.2, 2, 2.6), e), (0, 1, 1), .006, t)
    return f
def s_cry():
    """Rain. The whole field stands up green."""
    farm_light(1.0); C = Corn(n=2400, track=.9); farmhouse(); c = Puff(1, 30); c.root.rotation_euler.x = .18; R_ = Rain(3200, (0, 16), 24, 30, 0, 11, .5, .008, 13); g = grandpa('happy'); g['root'].location = (0, 3.2, 0); g['root'].rotation_euler.z = pi; area((-3, -6, 4), (0, 3, 1.2), 2, 190, '#fff0dc'); cam = Cam(26)
    def f(t, D):
        C.wet(ease((t - .15) / 1.7), t); sway(c, t, 0, 30, 18.5, .15); c.dark(.42); c.face('sad', t, (1.2,)); R_.put(t, min(1, .15 + t * 1.5)); g['root'].rotation_euler.z = pi; cheer(g, t); g['head'].rotation_euler.x = .30; e = ease(t / D); cam.put(lerp((.3, -2.0, 1.3), (.1, -3.2, 2.5), e), lerp((0, 8, 3.0), (0, 10, 3.9), e), None, .02, t)
    return f
def rainbow(y=60, r=34, x=0):
    for i, c in enumerate(('#ff4b4b', '#ff9a3a', '#ffe14a', '#4fd06a', '#4aa3ff', '#9a6bff')):
        m = bpy.data.materials.new('rb'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); o_ = nt.nodes.new('ShaderNodeOutputMaterial'); mx = nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .42; a = nt.nodes.new('ShaderNodeBsdfTransparent'); b = nt.nodes.new('ShaderNodeEmission'); b.inputs[0].default_value = rgb(c); b.inputs[1].default_value = 1.0; nt.links.new(a.outputs[0], mx.inputs[1]); nt.links.new(b.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o_.inputs[0]); R1, R2 = r - i * 1.1, r - (i + 1) * 1.1
        vs = [(x + q * math.cos(pi * j / 60), y, q * math.sin(pi * j / 60)) for j in range(61) for q in (R1, R2)]; me = bpy.data.meshes.new('rb'); me.from_pydata(vs, [], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(60)]); me.materials.append(m); nosh(bpy.data.objects.new('rb', me)); bpy.context.collection.objects.link(bpy.data.objects['rb'] if i == 0 else bpy.data.objects[f'rb.{i:03d}'])
def s_rain():
    """June and Grandpa side by side in the rain, looking up."""
    farm_light(1.0); C = Corn(n=2000, track=1.5); C.wet(1); rainbow(70, 30, 3); c = Puff(1, 17); c.root.rotation_euler = (.16, 0, 0); R_ = Rain(900, (0, 5), 12, 12, 0, 9, .35, .005, 10); p = june('happy'); p['root'].location = (-.42, .5, 0); p['root'].rotation_euler.z = pi - .2; g = grandpa('happy'); g['root'].location = (.42, .6, 0); g['root'].rotation_euler.z = pi + .15; area((-2, -3, 2.4), (0, .5, 1), 1.6, 80, '#fff0dc'); cam = Cam(28)
    def f(t, D):
        C.wet(1, t); sway(c, t, 0, 24, 13.0, .12); c.dark(.10); c.face('happy', t, (.7, 1.9)); R_.put(t, .8); stand(p); arm(p, 0, 2.7, -.45 - .15 * math.sin(t * 6), .2); arm(p, 1, .3, .5, .2); p['head'].rotation_euler = (.12, .06 * math.sin(t * 5), 0); g['arms'][1].rotation_euler = (.25, .55, 0); g['arms'][0].rotation_euler = (0, -2.3 - .15 * math.sin(t * 5), 0); g['head'].rotation_euler = (.10, 0, .25 * math.sin(t * 2)); blink_p(p, t, (1.0, 2.1)); p['root'].location.z = .05 * abs(math.sin(t * 6)); e = ease(t / D); cam.put(lerp((.1, -3.4, 1.25), (.0, -3.9, 1.35), e), lerp((0, 3, 2.05), (0, 3, 2.25), e), None, .01, t)
    return f
def s_cta():
    """A tap on the shoulder: a new one, the size of a pillow."""
    farm_light(1.0); C = Corn(n=1700, track=1.5); C.wet(1); rainbow(70, 30, -4); c = Puff(1, 14); c.root.rotation_euler.x = .12; b = Puff(4, .46, .02); p = june('happy'); p['root'].location = (-.18, .4, 0); area((-1.6, -2.8, 2.0), (0, .4, .9), 1.4, 60, '#fff0dc'); cam = Cam(34, 9)
    def f(t, D):
        C.wet(1, t); sway(c, t, -1.5, 30, 12.2, .12); c.face('happy', t, (.6, 2.4)); k = ease((t - .7) / .7); n = ease((t - 1.75) / .25); tap = .05 * math.sin((t - 1.3) * 16) * (1.3 < t < 1.75); b.root.location = (lerp(1.3, .44, k) - tap, .30, 1.02 + .05 * math.sin(t * 4) + .05 * abs(math.sin(t * 8)) * (t > 2.4)); b.root.rotation_euler = (0, -.1 * math.sin(t * 4), lerp(-.9, -.35, k)); b.puls(t, .04); b.face('o' if 1.7 < t < 2.3 else 'happy', t, (1.0, 2.6, 3.3)); p['root'].rotation_euler.z = pi - .1 + .62 * n; w = 1 - n; arm(p, 0, lerp(2.7, .15, n), -(.40 + .22 * math.sin(t * 9)) * w, .2); arm(p, 1, lerp(.1, 1.25, ease((t - 2.1) / .35)), .05, lerp(.2, .5, n)); p['head'].rotation_euler = (.03, .07 * math.sin(t * 5), .30 * n); blink_p(p, t, (.4, 1.8, 3.0)); p['root'].location.z = .07 * abs(math.sin(t * 8)) * (t > 2.5); e = ease(t / D); cam.put(lerp((.1, -2.6, 1.05), (.12, -2.2, 1.02), e), lerp((.08, 1, 1.12), (.10, 1, 1.02), e), (0, .3, 1), .006, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {'*': 4})
