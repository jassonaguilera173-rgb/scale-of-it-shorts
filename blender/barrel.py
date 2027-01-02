"""Episode: She Turned 63. Then She Went Over Niagara Falls (Annie Edson Taylor, 24 October 1901).  Usage: python barrel.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. Falls: the river comes from +Y at z = 0, goes over a curved lip near y = 0 and lands at z = -51, in front of it (-Y)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import kit
kit.ORANGE, kit.DARK, kit.CREAM = (.34, .35, .39), (.07, .07, .09), (.90, .89, .86)   # Annie's cat is a grey tabby
from people import *
from people import _torus
from kit import _new as new_
from octopus import world, pt, see_through, blinkk
from island import Sea, coast, bob
from pizza import text
FPS = 24
SHOTS = {'inside': 2.8, 'rapids': 1.85, 'brink': 1.6, 'school': 2.85, 'purse': 2.45, 'order': 1.7, 'parts': 3.3, 'nobody': 2.75, 'catin': 2.15, 'catout': 1.3, 'turn': 2.05, 'pump': 2.55, 'drift': 2.1, 'edge': 1.75, 'drop': 2.85, 'open': 3.1, 'advice': 2.7, 'cake': 2.8, 'cta': 4.2}
FAST = {'rapids', 'brink', 'edge', 'drop', 'open', 'order'}
H = 51
# ---------- falls ----------
def lip(s): return 62 * s, 26 * (1 - s * s) ** .8 - 14 * abs(s) ** 3
def water(name='falls'):
    """Blue-green river that turns to white streaks as it drops. uv.x runs along the lip, uv.y down the flow."""
    m, nt, p = new_(name); N = nt.nodes.new; L = nt.links.new; uv = N('ShaderNodeAttribute'); uv.attribute_name = 'flow'; mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, .13, 1); L(uv.outputs['Vector'], mp.inputs[0]); nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .75; nz.inputs['Detail'].default_value = 8; nz.inputs['Roughness'].default_value = .62; L(mp.outputs[0], nz.inputs['Vector'])
    w = N('ShaderNodeAttribute'); w.attribute_name = 'white'; ad = N('ShaderNodeMath'); ad.operation = 'ADD'; L(nz.outputs[0], ad.inputs[0]); L(w.outputs['Fac'], ad.inputs[1]); r = N('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .50; e[0].color = rgb('#1f7f86'); e[1].position = .86; e[1].color = (.93, .97, 1, 1); x = e.new(.66); x.color = rgb('#5fb9b6'); L(ad.outputs[0], r.inputs[0]); L(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .35; b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = .6; b.inputs['Distance'].default_value = .5; L(nz.outputs[0], b.inputs['Height']); L(b.outputs[0], p.inputs['Normal']); return m, mp
class Falls:
    def __init__(s, up=150, nx=260, ny=170):
        bpy.context.scene.cycles.transparent_max_bounces = 32; S = np.linspace(-1, 1, nx); D = np.concatenate([-np.linspace(1, 0, ny // 2) ** 2.2 * up, np.linspace(0, 1, ny // 2 + 1)[1:] * (H + 8)]); X0, Y0 = np.array([lip(q) for q in S]).T; co = []; fl = []; wh = []; R = np.random.default_rng(2); rag = np.interp(np.arange(nx), np.arange(0, nx, 5), R.normal(0, 1, len(np.arange(0, nx, 5))))
        for d in D:
            if d <= 0: y = Y0 - d; z = np.full(nx, -.0) + .18 * np.sin(X0 * .5 + d * .7) * min(1, -d / 6); w = -.10 + .16 * np.exp(d / 5) * (rag > .3); sp = X0 * (1 + .25 * min(1, -d / up))
            else: a = min(d / 5, 1) ; out = 1.9 * a ** .6 + .030 * d; y = Y0 - out - .35 * rag * min(1, d / 6); z = np.full(nx, -(d * (.30 + .70 * a) if d < 5 else d)); w = np.full(nx, min(.23, .0 + d * .022)) + .03 * rag; sp = X0
            co.append(np.stack([sp, y, z], 1)); fl.append(np.stack([X0, np.full(nx, d), 0 * X0], 1)); wh.append(w)
        co, fl, wh = (np.concatenate(q).astype('f') for q in (co, fl, wh)); n2 = len(D); idx = np.arange(n2 * nx).reshape(n2, nx); F = np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], -1).reshape(-1, 4); me = bpy.data.meshes.new('falls'); me.from_pydata(co.tolist(), [], F.tolist()); me.polygons.foreach_set('use_smooth', [True] * len(F)); me.attributes.new('flow', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', fl.ravel()); me.attributes.new('white', 'FLOAT', 'POINT').data.foreach_set('value', wh); m, s.mp = water(); me.materials.append(m); o = bpy.data.objects.new('falls', me); bpy.context.collection.objects.link(o)
        rk = mat('cliff', '#6b6256', .95, bump=1, bump_scale=.5, vary=.4); haze(m, rgb('#dcecf5'), .0016); haze(rk, rgb('#dcecf5'), .002); R = random.Random(4)
        for q in (1, -1):
            for i in range(9): b = ball((R.uniform(10, 16), R.uniform(9, 15), 27), (q * (72 + i * 13), -18 - i * 9 + R.uniform(-4, 4), -H + 24.5), rk, seg=32); dd = b.modifiers.new('d', 'DISPLACE'); tx = bpy.data.textures.new('ct', 'CLOUDS'); tx.noise_scale = 5; dd.texture = tx; dd.strength = 6
            box((120, 220, 6), (q * 132, 55, -2.6), mat('bank', '#5f8f3a', .95, vary=.3, bump_scale=.3))
        s.pool = Sea(.5, '#3fa79f', '#1a6a70', far=500, n=200); s.pool.o.location = (0, -40, -H); s.mist = []
        for i in range(15): a = -1 + 2 * (i % 8) / 7 if i < 8 else R.uniform(-.8, .8); x, y = lip(a * .85); s.mist.append((mistcard(i), (x, y - 15 - (i % 3) * 6, -H), R.uniform(13, 21), R.uniform(0, 6)))
        from kit2 import forest
        forest([(q * (66 + R.uniform(0, 50)), R.uniform(0, 110), .3) for q in (1, -1) for _ in range(60)], 9, ('#c9742a', '#d9a03a', '#5f8f3a')); coast(190, '#7f7a3a', '#dcecf5')
    def put(s, t, cam, v=15):
        s.mp.inputs['Location'].default_value = (0, -v * t * .13, 0); s.pool.put(t, 2); X = s.pool.X; Y = s.pool.Y - 40; S = np.clip(X / 62, -1, 1); d = (26 * (1 - S * S) ** .8 - 14 * np.abs(S) ** 3) - Y; s.pool.ca.data.foreach_set('value', np.where(np.abs(X) < 75, np.exp(-np.maximum(0, d - 3) / 16) * .62, .12 * np.exp(-np.maximum(0, d) / 50)))
        for (o, n), p, r, a in s.mist: k = (t * .22 + a) % 1; q = r * (1 + .5 * k); o.location = (p[0], p[1], p[2] + q * .80); o.scale = (q,) * 3; o.rotation_euler = (pi / 2, 0, math.atan2(cam[1] - p[1], cam[0] - p[0]) + pi / 2); n.inputs['Location'].default_value = (a, t * .3, a * 3)
def mistcard(i=0, dens=.55, col='#f4fafd'):
    """Soft cloud on a card that always faces the camera: cheap spray."""
    bpy.ops.mesh.primitive_plane_add(size=2); o = bpy.context.object; m = bpy.data.materials.new('mist'); m.use_nodes = True; nt = m.node_tree; N = nt.nodes.new; L = nt.links.new; em = N('ShaderNodeEmission'); em.inputs[0].default_value = rgb(col); em.inputs[1].default_value = 1.15; mx = see_through(m, em.outputs[0], 1); tc = N('ShaderNodeTexCoord'); ln = N('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; L(tc.outputs['Object'], ln.inputs[0]); mp = N('ShaderNodeMapping'); L(tc.outputs['Object'], mp.inputs[0]); nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 6; L(mp.outputs[0], nz.inputs['Vector'])
    fa = N('ShaderNodeMapRange'); fa.interpolation_type = 'SMOOTHSTEP'; fa.inputs[1].default_value = .15; fa.inputs[2].default_value = .98; fa.inputs[3].default_value = 1; fa.inputs[4].default_value = 0; L(ln.outputs['Value'], fa.inputs[0]); nr = N('ShaderNodeMapRange'); nr.inputs[1].default_value = .35; nr.inputs[2].default_value = .7; L(nz.outputs[0], nr.inputs[0]); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L(fa.outputs[0], mu.inputs[0]); L(nr.outputs[0], mu.inputs[1]); iv = N('ShaderNodeMath'); iv.operation = 'MULTIPLY_ADD'; iv.inputs[1].default_value = -dens; iv.inputs[2].default_value = 1; L(mu.outputs[0], iv.inputs[0]); L(iv.outputs[0], mx.inputs[0]); o.data.materials.append(m); o.visible_shadow = False; return o, mp
def shore(y=42, n=70, seed=3):
    from kit2 import forest
    R = random.Random(seed); box((400, 40, 3), (0, y + 19, -.4), mat('sh', '#7f8a3e', .95, vary=.3, bump_scale=.3)); forest([(R.uniform(-60, 60), y + R.uniform(1, 16), .9) for _ in range(n)], 8, ('#c9742a', '#d9a03a', '#6f8f3a')); coast(170, '#8a8a4a', '#dcecf5')
def day(): sky('#2f7fd8', '#86bff0', '#e4f0f8', .95); sun((.75, .15, -.35), 5.2, '#fff0d4', .015); bpy.context.scene.view_settings.exposure = .95
def day2(): sky('#2f7fd8', '#86bff0', '#e4f0f8', .95); sun((.80, 0, .55), 5.4, '#fff0d4', .012); bpy.context.scene.view_settings.exposure = 1.0
# ---------- barrel ----------
WOOD = ['#a8692f', '#9a5d28', '#b87838', '#8f5524']
def barrel(lid=True, h=1.35, r=.42, parent=None):
    """Oak barrel standing on z = 0. Returns root and the lid (hinge-free, lift it)."""
    g = empty(parent=parent, name='barrel'); P = [(r * (.84 + .20 * math.sin(pi * u) ** .8), h * u) for u in [i / 12 for i in range(13)]]; n = 20; W = [mat('oak%d' % i, c, .6, bump=.6, bump_scale=18, vary=.2, coat=.1) for i, c in enumerate(WOOD)]; vs, fs, mi = [], [], []
    for i in range(n):
        a0, a1 = 2 * pi * (i + .04) / n, 2 * pi * (i + .96) / n; b = len(vs)
        for q, z in P: vs += [(q * math.cos(a0), q * math.sin(a0), z), (q * 1.012 * math.cos((a0 + a1) / 2), q * 1.012 * math.sin((a0 + a1) / 2), z), (q * math.cos(a1), q * math.sin(a1), z)]
        for k in range(len(P) - 1):
            for c in (0, 1): fs.append((b + k * 3 + c, b + k * 3 + c + 1, b + k * 3 + c + 4, b + k * 3 + c + 3)); mi.append(i % 4)
    me = bpy.data.meshes.new('staves'); me.from_pydata(vs, [], fs); [me.materials.append(w) for w in W]; me.polygons.foreach_set('material_index', mi); me.polygons.foreach_set('use_smooth', [True] * len(fs)); o = bpy.data.objects.new('staves', me); bpy.context.collection.objects.link(o); o.parent = g; lathe([(q * .975, z) for q, z in P], mat('dark', '#3a2212', .9), parent=g); cyl(P[0][0] * .96, .03, (0, 0, .03), W[0], parent=g); ir = mat('iron', '#3b4149', .35, .85, bump=.3, bump_scale=20)
    for u in (.07, .24, .76, .93): q = r * (.84 + .20 * math.sin(pi * u) ** .8); lathe([(q * 1.005, h * u - .028), (q * 1.045, h * u - .028), (q * 1.045, h * u + .028), (q * 1.005, h * u + .028)], ir, parent=g)
    L = None
    if lid: L = empty((0, 0, h - .02), g); cyl(r * .83, .04, (0, 0, 0), W[2], parent=L); box((r * 1.5, .10, .03), (0, 0, .03), W[0], parent=L, bevel=.006); cyl(.03, .03, (.14, .16, .03), mat('cork', '#c9a06a', .9), parent=L)
    return g, L
# ---------- people ----------
def annie(face='happy', hat=True, party=False, plaster=False):
    p = person(skin='#f0c9ac', hair='#d4d2d0', shirt='#6a2f72', pants='#6a2f72', shoes='#2a1c18', style='bun', face=face, collar='#ffffff'); lids(p); m = mat('dress', '#6a2f72', .85, sheen=.5, bump=.3, bump_scale=60); sk = lathe([(0, .02), (.37, .02), (.38, .05), (.31, .35), (.22, .68), (.165, .88), (.14, .92)], m, parent=p['root'])
    for v in sk.data.vertices: a = math.atan2(v.co.y, v.co.x); f = 1 + .05 * math.sin(a * 11) * max(0, 1 - v.co.z / .8); v.co.x *= f; v.co.y *= f * .9
    lace = mat('lace', '#f6efe2', .8); hm_ = _torus(.376, .012, (0, 0, .045), lace, p['root']); hm_.scale = (1, .9, 1); p['hem'] = hm_; cyl(.178, .05, (0, 0, .055), mat('sash', '#3a1a40', .5), parent=p['body']).scale = (1, .72, 1); [ball((.085, .085, .10), (0, 0, -.03), m, a) for a in p['arms']]; [cyl(.054, .03, (0, 0, -.205), lace, parent=e) for e in p['elbows']]; ball(.022, (0, .118, .50), mat('brooch', '#ffc02e', .2, 1), p['body']); p['skirt'] = sk; h = p['head']
    if hat:
        hm = mat('hatm', '#2f1a36', .7, sheen=.4); g = empty((0, -.01, .315), h); g.rotation_euler = (.10, .08, 0); cyl(.27, .016, (0, 0, 0), hm, parent=g); cyl(.15, .10, (0, 0, .05), hm, .125, g); cyl(.153, .03, (0, 0, .02), mat('band', '#e0a83a', .5), parent=g); [ball((.035, .035, .03), (.10 + .03 * i, .10 - .04 * i, .03), mat('fl%d' % i, c, .6), g, seg=16) for i, c in enumerate(('#e8503a', '#ffd23a', '#f2f2f2'))]; tube([(-.12, .05, .03), (-.19, -.03, .16), (-.16, -.13, .24)], .022, mat('fea', '#f2f2f2', .8, bump=.5), g, [.5, 1.3, .2]); p['hat'] = g
    if party: g = empty((0, -.01, .30), h); cyl(.10, .24, (0, 0, .12), mat('ph', '#ff4f7a', .5), .004, g); [_torus(.10 * (1 - z / .24) + .004, .008, (0, 0, z), mat('ph2', '#ffe14a', .5), g) for z in (.03, .10, .17)]; ball(.03, (0, 0, .25), mat('pom', '#ffffff', .9), g); g.rotation_euler = (.12, -.1, 0)
    if plaster: [box((.062, .008, .018), (-.055, .135, .262), mat('pls', '#ffe2c0', .7), (.5, r, .35), h, .004) for r in (.6, -.6)]
    return p
def man(i=0, face='happy', **k): p = person(**{**[dict(shirt='#3a4a5c', pants='#2b2a30', hair='#3a2418', skin='#e0a882', stache='#3a2418'), dict(shirt='#8a4a2a', pants='#3a3a42', hair='#c8752c', skin='#f0c6a4'), dict(shirt='#5a6a4a', pants='#2b2f3a', hair='#1a1210', skin='#a8683c')][i % 3], 'face': face, **k}); lids(p); stand(p); h = p['head']; c = mat('bowler', '#2b2622', .7, sheen=.3); cyl(.215, .016, (0, -.01, .285), c, parent=h); ball((.158, .158, .12), (0, -.01, .30), c, h); return p
def heartp(s=.2, parent=None):
    m = mat('hp', '#e8324a', .8, sheen=.6, bump=.3, bump_scale=40); o = blob([((.20 * s, 0, .14 * s), (.28 * s, .17 * s, .28 * s)), ((-.20 * s, 0, .14 * s), (.28 * s, .17 * s, .28 * s)), ((0, 0, -.08 * s), (.28 * s, .15 * s, .22 * s)), ((0, 0, -.27 * s), (.14 * s, .11 * s, .2 * s))], .045 * s, 12, 'hp'); o.data.materials.append(m); o.parent = parent; return o
def puss(density=.7):
    c = kit.cat(22, density); c['root'].scale = (.36,) * 3; return c
# ---------- river bank ----------
def bank(falls=True, seed=3):
    """Grass, autumn trees and the river behind."""
    day2(); R = random.Random(seed); g = mat('grass', '#6f9a3e', .95, bump=.8, bump_scale=14, vary=.3); box((60, 14, .4), (0, 2, -.2), g); S = Sea(.10, '#3f9fa4', '#1f6a78', n=160); S.o.location = (0, 60, -.7); shore(62); lf = ['#d9742a', '#e0a83a', '#b8452a', '#7f9a3a']; [tree((x, y, 0), R.uniform(4, 6), None, i, lf[i % 4]) for i, (x, y) in enumerate(((-4.6, 6), (4.9, 7), (-7.5, 4), (8, 5)))]; bm = mat('tuft', '#86b04a', .9); boxes([((.009, .009, R.uniform(.05, .13)), (R.uniform(-6, 6), R.uniform(-4, 6), .04)) for _ in range(900)], bm); lm = [mat('lf%d' % i, c, .8) for i, c in enumerate(lf[:3])]; [ball((.06, .04, .008), (R.uniform(-5, 5), R.uniform(-3.5, 5), .02), lm[i % 3], rot=(R.uniform(-.3, .3), 0, R.uniform(0, 3)), seg=8) for i in range(90)]; area((-3, -5, 3), (0, 0, .8), 2.5, 170, '#e6f0ff'); return S
# ---------- shots ----------
def s_inside():
    """In the dark with a cupcake, a pillow and second thoughts."""
    world('#2a1a10', .35); W = [mat('in%d' % i, c, .7, bump=.7, bump_scale=14, vary=.25) for i, c in enumerate(WOOD)]; n = 22; B = empty()
    for i in range(n): a = 2 * pi * i / n; box((.155, .04, 3), (.56 * math.cos(a), .56 * math.sin(a), .2), W[i % 4], (0, 0, a + pi / 2), B, .006) if not -2.25 < a - 2 * pi < -.9 else None
    mt = mat('tick', '#eceadf', .9, bump=.4, bump_scale=30); [cyl(.075, 1.6, (.44 * math.cos(a), .44 * math.sin(a), .1), mt if i % 2 else mat('tk2', '#9fb4cf', .9), parent=B) for i, a in enumerate([.1 + k * .245 for k in range(13)])]
    p = annie('wow', hat=False, party=True); p['root'].parent = B; p['root'].location = (0, .10, -1.10); p['root'].rotation_euler.z = pi; p['skirt'].hide_render = True; hp = heartp(.40, p['body']); hp.location = (.06, .24, .24); hp.rotation_euler = (0, .25, 0); ck = empty(parent=B); cyl(.05, .06, (0, 0, 0), mat('cup', '#3fa7ff', .6), .065, ck); ball((.072, .072, .045), (0, 0, .045), mat('ice', '#ff9ac0', .5), ck); cyl(.008, .09, (0, 0, .12), mat('cd', '#ffffff', .5), parent=ck); fl = ball((.012, .012, .026), (0, 0, .187), mat('flm', '#ffb640', emit=22), ck); l = pt((0, -.03, .20), 11, '#ffb765', .04, ck); pt((.25, -1.3, .9), 14, '#8fb8ff', .3); pt((-.4, -1.2, .1), 4, '#ffc890', .3); cam = Cam(30, 5)
    def f(t, D):
        r = .09 * math.sin(t * 2.6); j = .018 * math.sin(t * 15) * max(0, math.sin(t * 2.6)); B.rotation_euler = (.04 * math.sin(t * 3.3), r, 0); B.location = (0, 0, j); ck.location = (-.17, -.33 + .01 * math.sin(t * 5), -.05 + .4 * j); ck.rotation_euler = (0, -r * 1.2, 0); fl.scale = (1, 1, 1 + .25 * math.sin(t * 31)); l.data.energy = 11 * (1 + .12 * math.sin(t * 27) + .08 * math.sin(t * 41)); arm(p, 1, .0, 0, 0); arm(p, 0, .75, .25, 1.55); arm(p, 1, .85, .15, 1.25); p['head'].rotation_euler = (-.12 + .1 * math.sin(t * 2), -r, .35 * math.sin(t * 2.1) * (t < 2.0)); blink_p(p, t, (.6, 1.5, 2.2)); cam.put(lerp((.12, -1.75, .22), (.02, -1.50, .18), ease(t / D)), (-.01, 0, .06), (0, -.15, .15), .02, t * 2)
    return f
def rapids(S, t, seed=1):
    """Extra white water: streaks and standing waves."""
    X, Y = S.X + 6.5 * t, S.Y; f = .30 * np.maximum(0, np.sin(.9 * X + 1.3 * np.sin(.35 * Y + seed)) * np.sin(.55 * Y - .3 * X)) + .10; S.ca.data.foreach_set('value', f)
class Spray:
    def __init__(s, n=60, seed=1, r=(.02, .07)):
        R = random.Random(seed); m = mat('spray', '#f2fbff', .4, emit=.15); s.p = [(ball(R.uniform(*r), (0, 0, 0), m, seg=8), R.random(), R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(1.2, 3.2), R.uniform(.5, 1)) for _ in range(n)]
    def put(s, t, at, spread=.9, v=1.0, rate=1.6, drift=(-1.5, 0)):
        for o, a, x, y, u, k in s.p: q = (t * rate * k + a) % 1; o.location = (at[0] + x * spread * (1 + q) + drift[0] * q, at[1] + y * spread * (1 + q) + drift[1] * q, at[2] + u * v * q - 3.4 * v * q * q); o.scale = (1 - .7 * q,) * 3
def s_rapids():
    """The barrel, side on, tumbling down the river."""
    day2(); S = Sea(.30, '#3fa3a6', '#16606e', n=260); shore(); g, L = barrel(); g2 = empty(); g.parent = g2; g.location.z = -.67; sp = Spray(70); rk = mat('rk', '#5a544c', .9, bump=1, bump_scale=2, vary=.3); K = [(ball((R_ * 1.3, R_, R_ * .8), (0, 0, 0), rk, seg=24), x, y) for x, y, R_ in ((3, 3.2, .8), (11, 2.2, .6), (17, 4, 1.0), (7, -3.0, .5))]; cam = Cam(32)
    def f(t, D):
        S.put(t * 1.3, 5); rapids(S, t); h = float(S.h(np.array([0.]), np.array([0.]), t * 1.3, 5)[0]); g2.location = (.2 * math.sin(t * 2), 0, h + .18); g2.rotation_euler = (1.25 + .35 * math.sin(t * 2.7), .35 * math.sin(t * 3.4), .9 * t - .8); sp.put(t, (.2, -.1, h)); [setattr(o, 'location', (x - 6.5 * t, y, -.1)) for o, x, y in K]; cam.put(lerp((2.2, -5.4, 1.5), (-.6, -4.6, 1.1), ease(t / D)), (.05, 0, .25 + .5 * h), None, .10, t * 2)
    return f
def adrift(g2, t, sp=None): g2.rotation_euler = (pi / 2 + .25 * math.sin(t * 2.3), .2 * math.sin(t * 3), .5 * t)
def s_brink():
    """Niagara. The barrel is the speck."""
    day(); F = Falls(); g, L = barrel(); g2 = empty(); g.parent = g2; g.location.z = -.67; g2.scale = (3.6,) * 3; cam = Cam(25)
    def f(t, D):
        e = ease(t / D); c = lerp((24, -36, 12), (13, -22, 6), e); F.put(t, c); x, y = lip(.0); g2.location = (x + 1, y + 9 - 5 * t, .2); adrift(g2, t); cam.put(c, lerp((2, 22, -9), (1, 24, -6), e), None, .15, t)
    return f
def s_school():
    """A schoolroom in 1901."""
    world('#ffe8c8', .55); box((12, .2, 5), (0, 2.2, 2.5), mat('plas', '#e6d3a8', .9, vary=.05)); box((12, 10, .1), (0, -2, -.05), mat('flr', '#8a5a34', .5, bump=.4, bump_scale=3, vary=.2)); box((12, .24, 1.0), (0, 2.16, .5), mat('wain', '#7a4a2a', .6, vary=.1), bevel=.01); box((3.5, .08, 1.65), (-.25, 2.05, 1.95), mat('fr', '#6a3f20', .5), bevel=.02); box((3.3, .03, 1.45), (-.25, 2.0, 1.95), mat('bb', '#1f3d34', .8, vary=.1, bump_scale=3)); ch = mat('chalk', '#f6f6ee', .9, emit=.35); text('1901', .50, (.55, 1.97, 2.25), ch); text('63 - 1 = 62', .22, (.55, 1.97, 1.72), ch); box((1.5, .7, .06), (-1.7, 1.05, .82), mat('dk', '#8a5228', .4, bump=.3, bump_scale=6), bevel=.015); [box((.07, .07, .8), (-1.7 + x, 1.05 + y, .4), mat('dl', '#6a3c1c', .5)) for x in (-.65, .65) for y in (-.27, .27)]; ball(.06, (-1.9, .95, .91), mat('apple', '#d8262f', .25, coat=.8)); [box((.26, .34, .05), (-1.4, 1.05, .875 + i * .05), mat('bk%d' % i, c, .7), (0, 0, i * .2), bevel=.006) for i, c in enumerate(('#2f5f9a', '#c8452a', '#e0a83a'))]; area((3.5, -1.5, 3.2), (0, 1, 1), 2, 210, '#fff0d0'); area((-3, -4, 2.5), (0, 1, 1), 2, 80, '#d6e6ff')
    p = annie(hat=False); p['root'].location = (-.55, 1.25, 0); stand(p); ptr = empty((0, .02, -.29), p['elbows'][1]); cyl(.010, .95, (0, .40, -.10), mat('pt', '#c98a4a', .5), parent=ptr, rot=(-pi / 2 + .2, 0, 0)); C = [child(1.05, face=None, skin=s, hair=h, dress=d, bow=b) for s, h, d, b in (('#e0a882', '#3a2418', '#3f78b8', True), ('#f0c6a4', '#c8752c', '#d8863a', False))]; [setattr(c['root'], 'location', q) for c, q in zip(C, ((-.75, -1.3, -.30), (.62, -1.15, -.34)))]; cam = Cam(33, 9)
    def f(t, D):
        p['root'].rotation_euler.z = pi + .25; arm(p, 1, 1.9 + .10 * math.sin(t * 5), -.75, .1); arm(p, 0, .5, .3, 1.3); p['head'].rotation_euler = (.0, 0, .30 * math.sin(t * 2.4)); blink_p(p, t, (.7, 2.1)); C[0]['root'].rotation_euler.z = .1 * math.sin(t * 2); C[1]['arms'][0].rotation_euler = (2.9 * ease((t - 1.1) / .25), 0, 0); e = ease(t / D); cam.put(lerp((.5, -4.9, 1.75), (.15, -3.9, 1.65), e), lerp((0, 1.2, 1.35), (-.1, 1.2, 1.42), e), (-.5, 1.2, 1.4), .015, t)
    return f
def s_purse():
    """She turns her purse over. One coin, one moth."""
    world('#ffe2bc', .5); box((8, .2, 5), (0, 1.9, 2.0), mat('wp', '#4f7f78', .9, vary=.06)); [box((.10, .22, 5), (-3.6 + i * .6, 1.88, 2.0), mat('wp2', '#5f9088', .9)) for i in range(13)]; box((3, 1.3, .07), (0, .1, .80), mat('tb', '#8a5228', .35, bump=.3, bump_scale=5, coat=.3), bevel=.02); fr = box((.9, .05, .7), (-.95, 1.77, 2.1), mat('gf', '#c9962e', .3, .8), bevel=.03); box((.74, .06, .54), (-.95, 1.75, 2.1), mat('pic', '#9fc4d6', .6)); area((2.2, -2.2, 2.8), (0, .2, 1.1), 1.4, 90, '#ffe9c8'); area((-2.4, -2, 1.8), (0, .3, 1.1), 1, 34, '#cfe2ff'); p = annie('sad', hat=True); p['root'].location = (0, .72, -.02); p['root'].rotation_euler.z = pi; g = empty(); m = mat('purse', '#8a2f2a', .6, bump=.3, bump_scale=30); o = blob([((0, 0, .09), (.13, .06, .08)), ((.06, 0, .05), (.09, .055, .06)), ((-.06, 0, .05), (.09, .055, .06))], .012, 6, 'purse'); o.data.materials.append(m); o.parent = g; gm = mat('gd', '#ffc02e', .2, 1); tube([(-.11, 0, -.01), (-.11, .045, -.012), (.11, .045, -.012), (.11, 0, -.01), (.11, -.045, -.012), (-.11, -.045, -.012), (-.11, 0, -.01)], .009, gm, g); cn = cyl(.045, .010, (0, 0, 0), gm); mo = empty(); mw = mat('moth', '#e9dcc0', .8); ball((.012, .03, .012), (0, 0, 0), mw, mo, seg=12); wg = [empty(parent=mo) for _ in (0, 1)]; [ball((.035, .026, .003), (s * .035, 0, 0), mw, w, seg=12) for s, w in zip((1, -1), wg)]; cam = Cam(38, 5)
    def f(t, D):
        sh = math.sin(t * 24) * (.3 < t < 1.0) * .022; g.location = (-.02, .16, 1.24 + sh); g.rotation_euler = (pi - .15, .12 * math.sin(t * 7), 0); [arm(p, i, 1.30 + sh * 2, -.10, .55) for i in (0, 1)]; q = max(0, t - .85); z = 1.20 - 4.5 * q * q; b = .26; zf = .845
        if z < zf: u = q - .281; z = zf + max(0, .10 * math.sin(min(pi, u * 11))) + .035 * max(0, math.sin(min(pi, max(0, u - .29) * 16)))
        cn.hide_render = q <= 0; cn.location = (.0 + .05 * q, .05 - .1 * min(q, .8), z); w = max(0, 1 - q / 1.3); cn.rotation_euler = (1.5 * w, 9 * q * w, 0); k = max(0, t - 1.15); mo.hide_render = k <= 0; [setattr(c, 'hide_render', k <= 0) for c in mo.children_recursive]; mo.location = (.08 + .10 * math.sin(k * 5), .0, 1.18 + .36 * k); mo.rotation_euler = (.6, 0, .5 * math.sin(k * 4)); wg[0].rotation_euler.y = -.9 * math.sin(k * 42); wg[1].rotation_euler.y = .9 * math.sin(k * 42)
        p['head'].rotation_euler = (lerp(-.40, .05, ease((t - 1.35) / .3)), 0, .18 * math.sin(k * 5)); blink_p(p, t, (.6, 1.6)); e = ease(t / D); cam.put(lerp((.25, -1.95, 1.62), (.10, -1.65, 1.50), e), (0, .3, 1.28), (0, .2, 1.3), .008, t)
    return f
def s_order():
    """It rolls in and stands up. She approves."""
    day2(); box((40, 40, .2), (0, 8, -.1), mat('dirt', '#b08a58', .95, bump=.7, bump_scale=5, vary=.2)); pl = [mat('pl%d' % i, c, .8, bump=.6, bump_scale=8, vary=.2) for i, c in enumerate(('#9a4a34', '#8a402c', '#a8543a'))]; [box((.34, .1, 4.2), (-4.2 + i * .35, 3.0, 2.1), pl[i % 3], bevel=.01) for i in range(25)]; box((1.8, .14, .55), (.1, 2.9, 2.95), mat('sg', '#f2e4c0', .7), bevel=.02); text('BARRELS', .30, (.1, 2.81, 2.95), mat('st', '#3a1c10', .6)); S = [barrel()[0] for _ in range(3)]; [setattr(b, 'location', q) for b, q in zip(S, ((1.7, 2.3, 0), (2.4, 2.0, 0), (-2.2, 2.3, 0)))]; area((-2.5, -4, 3), (0, 0, 1), 2, 120, '#e6f0ff'); p = annie('happy'); p['root'].location = (-.55, .2, 0); g, L = barrel(); g2 = empty(); g.parent = g2; cam = Cam(33)
    def f(t, D):
        k = ease(t / .6); u = ease((t - .55) / .3); g2.location = (lerp(3.6, .55, k), .15, .44 * (1 - u)); g2.rotation_euler = (0, 0, 0); g.location = (0, 0, 0); a = (1 - k) * 7; g2.rotation_euler = (lerp(-pi / 2, 0, u), 0, 0); g.rotation_euler = (0, 0, -a); b = .05 * math.sin(min(pi, max(0, t - .85) * 14)); g2.location.z += b; stand(p); p['root'].rotation_euler.z = pi - .5; w = ease((t - .95) / .2); arm(p, 0, 1.0 * w + .1 * math.sin(t * 18) * w, .25 * w, .3); arm(p, 1, .3, .6, 1.2); p['head'].rotation_euler = (-.1 * w, 0, -.35 + .5 * w); blink_p(p, t, (.4, 1.3)); cam.put(lerp((.5, -5.0, 1.5), (.2, -4.4, 1.45), ease(t / D)), (0, .2, 1.12), None, .02 + .03 * (.84 < t < .95), t * 3)
    return f
def s_parts():
    """Oak, iron, a mattress, and a heart-shaped pillow."""
    world('#ffe9c4', .7); cyl(30, .1, (0, 0, -.05), mat('fl', '#f2c879', .8)); box((60, .2, 30), (0, 9, 10), mat('bk', '#f2b85f', .9)); area((-2.5, -4, 4.5), (0, 0, .8), 2.2, 290, '#fff4e0'); area((3, -2.5, 1.8), (0, 0, .7), 1.5, 70, '#ffd6a8'); g, L = barrel(); hp_ = [c for c in g.children if c.name.startswith('lathe')][1:]; z0 = [0] * len(hp_); m = mat('mt', '#f2f0e6', .9, bump=.4, bump_scale=30); ms = empty(); [cyl(.095, 1.0, (-.38 + i * .19, 0, .5), m if i % 2 else mat('mt2', '#7f9fc8', .9), parent=ms) for i in range(5)]; [cyl(.10, .02, (-.38 + i * .19, 0, z), mat('mt3', '#d0cabb', .9), parent=ms) for i in range(5) for z in (.0, 1.0)]; hp = heartp(.62); cam = Cam(33)
    def f(t, D):
        st = ease(t / .18) * (1 + .12 * math.sin(min(pi, max(0, t - .1) * 12))); g.scale = (st,) * 3 if st > .01 else (.01,) * 3; g.rotation_euler.z = .35 * t
        for i, h in enumerate(hp_): k = ease((t - .42 - i * .06) / .22); h.location.z = (1 - k) * (2.4 - i * .2); h.hide_render = t < .40 + i * .06
        k = ease((t - 1.05) / .3); q = ease((t - 1.62) / .3); L.location = (0, 0, 1.33 + .95 * ease((t - .85) / .3) - .95 * ease((t - 2.85) / .25)); L.rotation_euler.y = .3 * (L.location.z - 1.33); dn = ease((t - 1.62) / .35); ms.hide_render = False; ms.location = (lerp(-2.6, 0, k), 0, lerp(1.55, .22, dn) + (1 - k) * .5); ms.rotation_euler = (0, 0, .35 * t); ms.scale = (.80 * k + .01,) * 3
        a = ease((t - 2.08) / .25); b = ease((t - 2.65) / .25); hp.location = (0, lerp(-.55, -.1, b), lerp(1.75, 1.0, b)); hp.scale = (max(.01, a * (1 + .15 * math.sin(min(pi, max(0, t - 2.2) * 9)))),) * 3; hp.rotation_euler = (.0, .12 * math.sin(t * 5), .2 * math.sin(t * 3)); cam.put(lerp((.35, -3.9, 1.75), (.15, -3.5, 1.6), ease(t / D)), (0, 0, 1.05), None, .012, t)
    return f
def s_nobody():
    """From the gorge: a wall of water, and somebody else's barrel."""
    day(); F = Falls(); W = [mat('ok%d' % i, c, .7, bump=.5, bump_scale=10, vary=.2) for i, c in enumerate(WOOD)]; R = random.Random(8); P = [(box((.20, 1.5, .05), (0, 0, 0), W[i % 4], bevel=.006), R.uniform(-2.0, 2.4), R.uniform(-2, 3.5), R.uniform(0, 3), R.uniform(0, 6)) for i in range(13)]; hp = _torus(.55, .05, (0, 0, 0), mat('irn', '#3b4149', .35, .85)); z = -H; cam = Cam(22)
    def f(t, D):
        c = (3.0 - .5 * t, -74 + .9 * t, z + 1.3); F.put(t, c); w = lambda x, y: z + float(F.pool.h(np.array([x]), np.array([y + 40.]), t, 2)[0])
        for i, (o, x, y, a, h) in enumerate(P): X, Y = 1.6 + x, -69 + y; o.location = (X + .2 * math.sin(t + h), Y, w(X, Y) + .04); o.rotation_euler = (.15 * math.sin(t * 2 + h), .15 * math.cos(t * 2 + a), a + .2 * t)
        hp.location = (1.5, -70.2, w(1.5, -70.2) + .15); hp.rotation_euler = (.9 + .1 * math.sin(t * 2), .2, .4); cam.put(c, lerp((1.5, 0, z + 20), (1.2, 0, z + 27), ease(t / D)), None, .08, t)
    return f
def s_catin():
    """The test pilot."""
    S = bank(); g, L = barrel(); c = puss(1.0); c['root'].location = (0, 0, .98); m = man(1); m['root'].location = (.80, .35, 0); m['root'].rotation_euler.z = pi * .78; cam = Cam(40, 7)
    def f(t, D):
        S.put(t, 1); k = ease((t - 1.35) / .35); c['head'].rotation_euler = (-.1 * ease((t - 1.3) / .2), 0, .6 * math.sin(t * 2.6) * (t < 1.25)); kit.blink(c, t, (.5, 1.25)); c['tail'].rotation_euler.z = .2 * math.sin(t * 4); c['root'].location.z = 1.13 - .6 * k; L.location = (lerp(.50, 0, k), lerp(.1, 0, k), lerp(1.95, 1.33, k)); L.rotation_euler = (0, lerp(-.55, 0, k), 0); arm(m, 0, .2, .1, .2); arm(m, 1, lerp(1.95, 1.35, k), -.15, .3); m['head'].rotation_euler = (-.15, 0, .2); blink_p(m, t, (.9,)); e = ease(t / D); cam.put(lerp((-.75, -3.2, 1.95), (-.35, -2.7, 1.75), e), lerp((.10, 0, 1.28), (.08, 0, 1.30), e), (0, -.1, 1.3), .010, t)
    return f
def s_catout():
    """Soaked, unhurt, unimpressed."""
    S = bank(); g, L = barrel(); g.rotation_euler = (pi / 2 - .0, 0, .5); g.location = (.75, .9, .42); L.location = (.9, -.0, 1.5); L.hide_render = True; [setattr(o, 'hide_render', True) for o in L.children]; c = puss(1.0); c['root'].location = (-.05, -.1, 0); sp = Spray(60, 3, (.010, .024)); pd = cyl(.40, .01, (-.05, -.1, .003), mat('pud', '#5f8a5a', .04, coat=1)); cam = Cam(42, 6)
    def f(t, D):
        S.put(t, 1); w = ease(t / .1) * (1 - ease((t - .62) / .15)); c['root'].rotation_euler = (0, .16 * math.sin(t * 46) * w, 0); c['head'].rotation_euler = (0, .35 * math.sin(t * 46 + 1) * w, 0); kit.blink(c, t, (.10, .25, .40, .55)) if t < .7 else [setattr(l.rotation_euler, 'x', kit.LID + .42) for l in c['lids']]; sp.put(t, (-.05, -.15, .30), .22, .55, 2.6, (0, 0)) if t < .85 else [setattr(o, 'hide_render', True) for o, *_ in sp.p]; cam.put(lerp((.25, -2.1, .62), (.05, -1.75, .55), ease(t / D)), (.0, 0, .30), (-.05, -.2, .35), .008, t)
    return f
def s_turn():
    """Her turn. She looks at the barrel. The barrel looks back."""
    S = bank(); g, L = barrel(); g.location = (.62, .25, 0); p = annie('wow'); p['root'].location = (-.48, .15, 0); c = puss(.6); c['root'].location = (.62, .25, 1.37); cam = Cam(36, 8)
    def f(t, D):
        S.put(t, 1); stand(p); p['root'].rotation_euler.z = pi - .15; k = ease((t - .35) / .25) * (1 - ease((t - 1.25) / .2)); p['head'].rotation_euler = (.12 * k, 0, -.95 * k); arm(p, 0, .75, -.1, 1.9); arm(p, 1, .75, -.1, 1.9); p['body'].location.z = .86 - .012 * abs(math.sin(t * 11)) * (t > 1.3); blink_p(p, t, (.25, 1.3, 1.5)); c['head'].rotation_euler = (0, 0, -.75 * ease((t - .6) / .2)); kit.blink(c, t, (1.0,)); cam.put(lerp((.1, -4.1, 1.7), (.05, -3.6, 1.6), ease(t / D)), (.05, 0, 1.15), (0, .1, 1.4), .012, t)
    return f
def s_pump():
    """A bicycle pump and a cork."""
    S = bank(); g, L = barrel(); g.location = (.55, .3, 0); m = man(0, 'happy'); m['root'].location = (-.52, .35, 0); st = mat('stl', '#c9d2d8', .2, .9); bl = mat('blk', '#22262b', .5); P = empty((-.50, -.02, 0)); cyl(.038, .62, (0, 0, .33), st, parent=P); cyl(.05, .03, (0, 0, .03), bl, parent=P); box((.30, .09, .02), (0, 0, .012), bl, parent=P, bevel=.006); R_ = empty(parent=P); cyl(.010, .55, (0, 0, .27), st, parent=R_); box((.36, .045, .045), (0, 0, .55), mat('hd', '#8a4a24', .5), parent=R_, bevel=.015); tube([(-.50, -.05, .06), (-.25, -.35, .05), (.10, -.25, .55), (.42, -.05, 1.25), (.60, .12, 1.42), (.66, .28, 1.38)], .016, bl); q2 = man(2, 'wow'); q2['root'].location = (1.12, 1.0, 0); q2['root'].rotation_euler.z = pi * .75; cam = Cam(34, 9)
    def f(t, D):
        S.put(t, 1); w = .5 + .5 * math.cos(t * 9.5); R_.location.z = .12 + .36 * w; stand(m); m['root'].rotation_euler.z = pi; b = lerp(.72, .22, w); m['body'].rotation_euler.x = -b; m['root'].location.z = -.04 * (1 - w); [arm(m, i, lerp(.95, 1.05, w), -.12, .25) for i in (0, 1)]; m['head'].rotation_euler = (b * .7, 0, .2 * math.sin(t * 2)); blink_p(m, t, (.8, 1.9)); s = 1 + .025 * (1 - w); g.scale = (s, s, 1 - .008 * (1 - w)); arm(q2, 0, 2.5, .5, 1.9); arm(q2, 1, .3, .1, .3); q2['head'].rotation_euler = (0, 0, .2); blink_p(q2, t, (1.2,)); cam.put(lerp((.5, -4.5, 1.9), (.15, -3.9, 1.6), ease(t / D)), (.10, .1, .98), None, .012, t)
    return f
def s_drift():
    """Twenty quiet minutes, seen from above."""
    day2(); S = Sea(.10, '#3a9aa0', '#1a6674', n=240); g, L = barrel(); g2 = empty(); g.parent = g2; g.location.z = -.67; R = random.Random(2); lf = [mat('lf%d' % i, c, .8) for i, c in enumerate(('#d9742a', '#e0a83a', '#b8452a'))]; lv = [(ball((.12, .08, .012), (0, 0, 0), lf[i % 3], seg=8), R.uniform(-9, 9), R.uniform(-4, 8), R.uniform(0, 6)) for i in range(60)]; shore(30, 60); cam = Cam(28)
    def f(t, D):
        S.put(t, 1.2); g2.location = (0, 0, .10 + .05 * math.sin(t * 2)); g2.rotation_euler = (pi / 2 + .05 * math.sin(t * 2), .06 * math.sin(t * 1.6), .5 + .35 * t)
        for o, x, y, a in lv: X = (x - 1.0 * t + 9) % 18 - 9; o.location = (X, y, .06 + .03 * math.sin(t * 2 + a)); o.rotation_euler.z = a + .5 * t
        cam.put(lerp((.3, -3.3, 1.5), (1.0, -4.8, 2.5), ease(t / D)), lerp((0, 0, .35), (0, .5, .45), ease(t / D)), None, .05, t)
    return f
def s_edge():
    """The river runs out."""
    day(); F = Falls(); g, L = barrel(); g2 = empty(); g.parent = g2; g.location.z = -.67; sp = Spray(60, 5, (.03, .09)); cam = Cam(20)
    def f(t, D):
        x, y = lip(0); q = ease(t / 1.45); Y = y + lerp(13, .3, t / 1.45) if t < 1.45 else y + .3 - 5 * (t - 1.45); over = max(0, t - 1.38); g2.location = (.0, Y, .25 - 7 * over * over); g2.rotation_euler = (pi / 2 - .1 * math.sin(t * 4) + 1.1 * ease(over / .35), .1 * math.sin(t * 5), .25 * math.sin(t * 2)); sp.put(t, tuple(g2.location), .8, .7, 1.8, (0, -2)); c = lerp((5.5, y - 11, 3.4), (3.0, y - 7.5, 2.0), q); F.put(t, c, 11); cam.put(c, lerp((.2, y + 6, .2), (0, y - .5, -.9), q), None, .10, t * 2)
    return f
def s_drop():
    """A hundred and sixty-seven feet, straight down. The time it takes is close to the real one."""
    day(); F = Falls(); g, L = barrel(); g2 = empty(); g.parent = g2; g.location.z = -.67; sp = Spray(90, 7, (.03, .10)); cam = Cam(21); x, y0 = lip(0); P = [mistcard(40 + i, .8) for i in range(3)]
    def f(t, D):
        k = max(0, t - .12); z = -7.0 * k * k - .2; y = y0 - 1.6 - 2.3 * k; z = max(z, -H + .5); g2.location = (0, y - .7, z); g2.rotation_euler = (pi / 2 + 2.0 * k, .5 * math.sin(k * 2), .7 * k); hit = ease((t - 2.55) / .28); c = (1.8 - .4 * k, y - 3.9 - .2 * k, z + 2.1 + .5 * k); F.put(t, c, 17); sp.put(t, (0, y - .3, z + 1.2), 1.2, 1.5, 1.7, (0, 0)); cam.put(c, (0, y, z - 1.1 - .5 * k), None, .10 + .06 * k, t * 3)
        for i, (o, n) in enumerate(P): o.location = Vector(c).lerp(Vector((0, y, z)), .35 + .2 * i); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (Vector(c) - o.location).to_track_quat('Z', 'Y'); o.scale = (max(.001, hit * (2.2 + i)),) * 3; n.inputs['Location'].default_value = (i, t, 0)
    return f
def s_open():
    """Lid off. She is still in one piece."""
    day2(); S = Sea(.10, '#4fb0aa', '#1f7a80', n=170); S.o.location = (0, 8, -.25); rk = mat('rk', '#6b6358', .9, bump=1, bump_scale=2.5, vary=.35); R = random.Random(5); [ball((R.uniform(.5, 1.1), R.uniform(.4, .9), R.uniform(.2, .45)), (R.uniform(-4, 4), R.uniform(-1.2, 1.6), -.22), rk, rot=(0, 0, R.uniform(0, 3)), seg=32) for _ in range(26)]; M = [mistcard(i, .6) for i in range(6)]; wl, mp = water('bgfalls'); me = bpy.data.meshes.new('bg'); me.from_pydata([(-60, 55, -1), (60, 55, -1), (60, 50, 46), (-60, 50, 46)], [], [(0, 1, 2, 3)]); me.attributes.new('flow', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', [-60, 47, 0, 60, 47, 0, 60, 0, 0, -60, 0, 0]); me.attributes.new('white', 'FLOAT', 'POINT').data.foreach_set('value', [.3, .3, .12, .12]); me.materials.append(wl); haze(wl, rgb('#e8f3f8'), .012); o = bpy.data.objects.new('bg', me); bpy.context.collection.objects.link(o)
    g, L = barrel(); g.location = (.05, .1, .02); g.rotation_euler = (.0, .07, 0); p = annie('happy', hat=False, plaster=True); [setattr(q, 'scale', (.001,) * 3) for q in [p['skirt'], p['hem']] + list(p['legs'])]; p['root'].rotation_euler.z = pi; m = man(1, 'wow'); m['root'].location = (1.0, .45, .05); m['root'].rotation_euler.z = pi * .72; area((-2.5, -4, 3), (0, 0, 1.2), 2, 150, '#eaf3ff'); cam = Cam(36, 8)
    for a, s, x in ((0, .2, 0),): pass
    def f(t, D):
        S.put(t, .6); mp.inputs['Location'].default_value = (0, -15 * t * .13, 0); k = ease((t - .25) / .25); L.location = (lerp(0, 1.5, k), lerp(0, .9, k), 1.33 + 1.6 * math.sin(pi * .75 * k)); L.rotation_euler = (0, 2.2 * k, 0); up = ease((t - .55) / .35); ov = .06 * math.sin(min(pi, max(0, t - .9) * 8)); p['root'].location = (.05, .1, lerp(-.55, .18, up) + ov); [setattr(q, 'scale', (max(.001, min(1, (up - .55) * 4)),) * 3) for q in p['elbows']]; w = ease((t - .95) / .2); arm(p, 0, lerp(.3, 2.75, w), lerp(0, -.5 - .15 * math.sin(t * 11), w), lerp(1.2, .15, w)); arm(p, 1, .55, .55, 1.0); tch = ease((t - 1.75) / .2) * (1 - ease((t - 2.7) / .2)); arm(p, 1, lerp(.55, 1.55, tch), lerp(.55, -.25, tch), lerp(1.0, 2.15, tch)); p['head'].rotation_euler = (.05, .10 * tch, .15 * math.sin(t * 2.5)); blink_p(p, t, (1.1, 1.75, 2.5)); arm(m, 0, 2.6 * w, -.3, .6); arm(m, 1, 2.6 * w, -.3, .6); m['head'].rotation_euler = (.05, 0, .25); blink_p(m, t, (1.4,))
        e = ease((t - 1.3) / .8); c = lerp((.25, -3.9, 1.95), (-.05, -2.65, 1.85), e); cam.put(c, lerp((.15, 0, 1.25), (.0, 0, 1.50), e), (.05, -.1, 1.6), .012, t)
        for i, (q, n) in enumerate(M): q.location = (-5 + i * 2.1, 6 + (i % 2) * 4, 1.0 + .3 * math.sin(t + i)); q.rotation_euler = (pi / 2, 0, 0); q.scale = (3.4,) * 3; n.inputs['Location'].default_value = (i * 3, t * .25, 0)
    return f
def s_advice():
    """Reporters lean in. She shakes her head."""
    S = bank(seed=6); p = annie('sad', plaster=True); p['root'].location = (0, .35, 0); M = [man(i, 'wow') for i in range(3)]
    for m, (x, y, yaw) in zip(M, ((-.86, -.12, -.95), (.86, -.05, .95), (1.25, .75, 1.6))): m['root'].location = (x, y, 0); m['root'].rotation_euler.z = yaw
    np_ = [box((.20, .012, .26), (0, .10, -.30), mat('pad', '#fffdf2', .8), (-.6, 0, 0), m['elbows'][1]) for m in M]; cam = Cam(36, 7)
    def f(t, D):
        S.put(t, 1); stand(p); p['root'].rotation_euler.z = pi; w = ease((t - 1.35) / .2); arm(p, 1, .35, .55, 1.25); arm(p, 0, lerp(.3, 1.75, w), lerp(.5, .05, w), lerp(1.2, 1.15, w), .28 * math.sin(t * 13) * w); p['head'].rotation_euler = (-.03, 0, .38 * math.sin(t * 9) * w + .25 * math.sin(t * 2.4) * (1 - w)); blink_p(p, t, (.5, 1.35))
        for i, m in enumerate(M): arm(m, 1, .95, .05, 1.0); arm(m, 0, 1.0 + .06 * math.sin(t * 26 + i), .0, 1.0, -.3); m['body'].rotation_euler.x = -.10; m['head'].rotation_euler = (-.15 + .25 * ease((t - 1.5 - i * .1) / .15), 0, .1 * math.sin(t * 3 + i)); blink_p(m, t, (.9 + .3 * i,))
        cam.put(lerp((.15, -4.5, 1.75), (.0, -3.7, 1.65), ease(t / D)), lerp((0, .2, 1.25), (0, .2, 1.36), ease(t / D)), (0, .3, 1.5), .012, t)
    return f
def s_cake():
    """Safer: a cake. It is shaped like a barrel."""
    S = bank(seed=9); p = annie('happy', hat=False, party=True, plaster=True); p['root'].location = (0, .78, 0); tb = mat('cloth', '#f6f2ea', .9, sheen=.3); cyl(.80, .05, (0, 0, .80), tb); lathe([(.80, .80), (.84, .55), (.88, .35)], tb); g = empty((0, 0, .83)); cm = mat('choc', '#8a5028', .5, vary=.12, coat=.2); lathe([(0, 0), (.20, 0), (.245, .15), (.245, .22), (.20, .37), (0, .37)], cm, parent=g); wi = mat('wicing', '#fff4ec', .4, coat=.3); [_torus(q, .016, (0, 0, z), wi, g) for q, z in ((.222, .06), (.25, .185), (.222, .31))]; [ball(.022, (.19 * math.cos(a), .19 * math.sin(a), .375), wi, g, seg=12) for a in [i * 2 * pi / 16 for i in range(16)]]; cyl(.34, .012, (0, 0, -.003), mat('pltt', '#dfe6ea', .15, .5), parent=g); nm = mat('num', '#ff4f7a', .4, coat=.5, emit=.25); text('63', .20, (0, -.02, .50), nm, parent=g, depth=.012); fl = [ball((.012, .012, .028), (x, -.02, .625), mat('flm', '#ffb640', emit=18), g, seg=12) for x in (-.065, .065)]; l = pt((0, -.1, .68), 3, '#ffb765', .05, g); c = puss(.8); c['root'].location = (-.62, -.05, .83); c['root'].rotation_euler.z = .5; B = [(ball((.03, .02, .002), (0, 0, 0), mat('cf%d' % (i % 5), ('#ff4f7a', '#ffe14a', '#3fa7ff', '#39d06a', '#ffffff')[i % 5], .6), seg=8), random.Random(i)) for i in range(70)]; B = [(o, r.uniform(-1.4, 1.4), r.uniform(-.9, 1.4), r.uniform(0, 1), r.uniform(1, 5)) for o, r in B]; bc = ('#ff4f7a', '#ffe14a', '#3fa7ff'); tube([(-2.6, 1.9, 2.75), (0, 1.9, 2.35), (2.6, 1.9, 2.75)], .01, tb); [cyl(.13, .006, (-2.2 + i * .44, 1.9, 2.25 + .36 * ((-2.2 + i * .44) / 2.6) ** 2), mat('bt%d' % i, bc[i % 3], .7), rot=(pi / 2, 0, 0)) for i in range(11)]; cam = Cam(38, 7)
    def f(t, D):
        S.put(t, 1); stand(p); p['root'].rotation_euler.z = pi; b = ease((t - 1.45) / .25) * (1 - ease((t - 1.95) / .2)); p['body'].rotation_euler.x = -.22 * b; out = t > 1.75; [setattr(o, 'hide_render', out) for o in fl]; l.data.energy = 0 if out else 3 * (1 + .15 * math.sin(t * 29)); [setattr(o, 'scale', (1, 1, 1 + .25 * math.sin(t * 31 + i))) for i, o in enumerate(fl)]; ch = ease((t - 1.95) / .2); [arm(p, i, lerp(.8, 2.75, ch), lerp(.1, -.5, ch), lerp(1.3, .15, ch)) for i in (0, 1)]; p['head'].rotation_euler = (-.1 * b, .08 * math.sin(t * 3), 0); blink_p(p, t, (.6, 1.6)); c['head'].rotation_euler = (0, 0, .4 * math.sin(t * 2)); kit.blink(c, t, (1.0, 2.2))
        for o, x, y, a, u in B: q = t - 1.85 - .2 * a; o.hide_render = q < 0; q = max(0, q); o.location = (x + .1 * math.sin(q * 6 + u), y, 2.9 - .9 * q - a * .9); o.rotation_euler = (q * u * 2, q * u, u)
        cam.put(lerp((.3, -3.3, 1.75), (.05, -2.8, 1.60), ease(t / D)), (0, .2, 1.32), (0, .2, 1.3), .01, t)
    return f
def s_cta():
    """The cat has found the barrel again. Annie says no."""
    S = bank(seed=3); g, L = barrel(); g.location = (.50, .2, 0); p = annie('happy', plaster=True); p['root'].location = (-.55, .25, 0); c = puss(1.0); L.location = (.72, .55, .55 - .0); L.rotation_euler = (1.25, 0, .5); L.parent = None; L.location = (1.18, .45, .38); cam = Cam(36, 8)
    def f(t, D):
        S.put(t, 1); stand(p); p['root'].rotation_euler.z = pi - .1; c['root'].location = (.50, .18, 1.0); q = ease((t - 2.45) / .25); w = 1 - q; arm(p, 1, lerp(.4, 2.75, w), lerp(.55, -.5 - .16 * math.sin(t * 10), w), lerp(1.2, .15, w)); arm(p, 0, lerp(.15, 1.5, q), .05 * q, .5 * q, .30 * math.sin(t * 14) * q); p['head'].rotation_euler = (.0, 0, -.75 * ease((t - 2.2) / .2) + .18 * math.sin(t * 12) * q); blink_p(p, t, (.7, 2.2, 3.5)); dk = ease((t - 1.4) / .4); c['head'].rotation_euler = (.0, 0, .45 * math.sin(t * 2) * (t < 1.9) + .75 * ease((t - 2.6) / .2)); c['root'].location.z = 1.14 - .26 * ease((t - 3.3) / .5); kit.blink(c, t, (1.0, 2.9)); cam.put(lerp((.15, -4.1, 1.75), (.05, -3.5, 1.65), ease(t / D)), (.0, 0, 1.18), (0, .1, 1.4), .012, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
