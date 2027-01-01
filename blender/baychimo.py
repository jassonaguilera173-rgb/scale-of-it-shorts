"""Episode: This Ship Sailed With No Crew for 38 Years (the Baychimo, true story).  Usage: python baychimo.py SHOT OUT_DIR [first] [last] [step] [--draft]
The ship's bow points to +X; people face +Y at yaw 0. She drifts and freezes, she never steams along."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from frog import flakes
FPS = 24
SHOTS = {'wheel': 2.9, 'fog': 1.9, 'sunk': 2.65, 'alaska': 3.5, 'furs': 2.55, 'camp': 2.1, 'blizzard': 1.5, 'gone': 2.25, 'hunter': 1.7, 'saw': 3.45, 'grab': 1.55, 'leave': 2.65, 'again': 1.85, 'again2': 1.45, 'aboard': 1.35, 'trapped': 4.2, 'captain': 3.1, 'no': 1.75, 'last': 2.45, 'years': 2.7, 'never': 1.7, 'cta': 3.75}
FAST = {'blizzard', 'no'}
def put(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw; return p
def snowm(): return mat('snw', '#f4f8ff', .8, sss=.25, bump=.6, bump_scale=3)

# ---------- the ship ----------
def hw(x): u = abs(x) / 5; return .95 * max(0, 1 - u ** (3.0 if x > 0 else 4.5)) ** .8
def dk(x): return 1.05 + .42 * max(0, x / 5) ** 2.2 + .16 * max(0, -x / 5) ** 2.2
def ship(ice=1.0):
    """The Baychimo: small cargo steamer, 10 long, waterline at z = 0. No lights, no people, snow on top."""
    g = empty(name='ship'); bk = mat('shbk', '#2a2e36', .6, .2, bump=.3, bump_scale=6, vary=.35); rd = mat('shrd', '#9a3a2c', .7, bump=.3, bump_scale=6, vary=.3); wh = mat('shwh', '#e8e6de', .6, bump=.2, bump_scale=8, vary=.12); wd = mat('shwd', '#8a6a4a', .8, bump=.4, bump_scale=10, vary=.2); rs = mat('shrs', '#a8582a', .9, vary=.3); gl = mat('shgl', '#1a2630', .1, coat=1); sn = snowm()
    X = np.linspace(-5, 5, 61); Z = (-.9, -.5, .0, .22, .24, .6, 1.0); V, F, MI = [], [], []
    for q in (1, -1):
        o = len(V)
        for x in X:
            for k, z in enumerate(Z): f = (z + .9) / 1.9; zz = z if k < 6 else dk(x) + .14; b = hw(x * (1 - .05 * (1 - f))) * (.42 + .58 * min(1, f * 1.35) ** .6); V.append((x + .22 * (x > 4) * f, q * b, zz))
        m = len(Z)
        for i in range(60):
            for k in range(m - 1): a = o + i * m + k; c = (a, a + m, a + m + 1, a + 1); F.append(c if q < 0 else c[::-1]); MI.append(1 if k < 2 else 2 if k == 3 else 0)
    me = bpy.data.meshes.new('hull'); me.from_pydata(V, [], F); [me.materials.append(m) for m in (bk, rd, wh)]; o = bpy.data.objects.new('hull', me); bpy.context.collection.objects.link(o); o.parent = g
    for p, i in zip(me.polygons, MI): p.material_index = i; p.use_smooth = True
    V = [(x + .22 * (x > 4), q * hw(x) * .97, dk(x)) for x in X for q in (1, -1)]; me = bpy.data.meshes.new('deck'); me.from_pydata(V, [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(60)]); me.materials.append(sn if ice > .5 else wd); o = bpy.data.objects.new('deck', me); bpy.context.collection.objects.link(o); o.parent = g
    def blk(x, y, z, a, b, h, m=wh): box((a, b, h), (x, y, z + h / 2), m, parent=g, bevel=.02); ice and box((a * 1.02, b * 1.02, .07), (x, y, z + h + .02), sn, parent=g, bevel=.03)
    blk(-.5, 0, 1.05, 2.1, 1.45, .55); blk(-.25, 0, 1.62, 1.3, 1.2, .48); blk(.15, 0, 2.12, .55, 1.25, .44); blk(-4.0, 0, 1.1, 1.0, 1.1, .42); blk(4.15, 0, 1.28, .7, .7, .30)
    for q in (1, -1): [cyl(.055, .02, (-1.3 + .32 * i, q * .735, 1.36), gl, parent=g, rot=(pi / 2, 0, 0)) for i in range(6)]; [box((.16, .02, .16), (-.7 + .28 * i, q * .61, 1.90), gl, parent=g) for i in range(4)]; [box((.12, .02, .20), (.0 + .15 * i, q * .63, 2.38), gl, parent=g) for i in range(3)]; [cyl(.05, .02, (x, q * hw(x) * 1.0, .72), gl, parent=g, rot=(pi / 2, 0, 0)) for x in (-3.4, -2.8, 2.2, 2.8)]; lb = ball((.42, .14, .13), (-.9, q * .66, 2.3), wh, g, seg=24); ball((.40, .13, .05), (-.9, q * .66, 2.40), sn, g, seg=20); [tube([(-.9 + d, q * .56, 1.7), (-.9 + d, q * .58, 2.45), (-.9 + d, q * .68, 2.52)], .014, bk, g) for d in (-.28, .28)]
    [box((.02, .20, .20), (.43, y, 2.36), gl, parent=g) for y in (-.45, -.22, 0, .22, .45)]; cyl(.26, 1.25, (-.75, 0, 2.7), mat('fun', '#c89a4a', .6, vary=.2), .24, g); cyl(.265, .26, (-.75, 0, 3.2), bk, .255, g); ball((.25, .25, .05), (-.75, 0, 3.34), sn, g, seg=20)
    for x, h in ((2.1, 3.4), (-2.5, 3.0)): cyl(.06, h, (x, 0, 1.05 + h / 2), mat('mst', '#b08a5a', .7), .035, g); [tube([(x, 0, 1.4), (x + d, 0, 2.5)], .03, mat('mst', '#b08a5a', .7), g) for d in (-.95, .95)]; [tube([(x, 0, 1.0 + h * .96), (x + d, q * .7, 1.1)], .008, bk, g) for d in (-.3, .3) for q in (1, -1)]
    tube([(2.1, 0, 4.25), (-2.5, 0, 3.85)], .006, bk, g); tube([(2.1, 0, 4.25), (5.05, 0, 1.7)], .008, bk, g); [blk(x, 0, 1.06, .8, .8, .16, wd) for x in (1.5, 2.8, -1.95, -3.05)]
    R = random.Random(2); [ball((.05 + .05 * R.random(), .012, .16 * R.uniform(.5, 1.4)), (x, q * (hw(x) * .985 + .004), .75), rs, g, seg=10) for q in (1, -1) for x in [R.uniform(-3.8, 3.4) for _ in range(13)]]
    for q in (1, -1):
        for i, c in enumerate('BAYCHIMO' if q < 0 else 'OMIHCYAB'): x = 2.75 + .19 * i; s = math.atan((hw(x - .05) - hw(x + .05)) / .1); text(c, .24, (x, q * (hw(x * .997) + .03), 1.16 + .012 * i), wh, (pi / 2, 0, s if q < 0 else pi - s), g, .006)
    if ice:
        im = mat('icic', '#d8f0ff', .1, coat=.8, emit=.2)
        for q in (1, -1): [cyl(.022, l, (x, q * (hw(x) + .02), dk(x) + .10 - l / 2), im, .002, g, (pi, 0, 0)) for x in np.arange(-4.2, 4.4, .13) if not 2.62 < x < 4.22 for l in [R.uniform(.08, .36)]]; tube([(x, q * (hw(x) + .01), dk(x) + .16) for x in np.linspace(-4.8, 4.7, 40)], .05, sn, g)
    return g

# ---------- the sea ----------
LOOK = dict(day=('#3f86d8', '#a8d0f4', '#f0f6ff', .9, (48, -20, -30), 3.8, '#fff2dc'), dusk=('#4a4a9a', '#ff9a7a', '#ffd8a0', .8, (74, 0, -50), 3.2, '#ffb47a'), grey=('#8a98a8', '#b8c4d0', '#d8e0e8', .85, (40, 0, -20), 1.3, '#e8f0ff'), dark=('#2a3444', '#4a5668', '#6a7688', .6, (40, 0, -20), .8, '#c8d8ff'))
def arctic(look='day', open_=1.0, solid=False, clear=None, seed=3, n=150):
    """Icy sea. open_: how much dark water shows; solid: pack ice all over; clear(x, y): keep floes away."""
    if look == 'aurora': stars(k=1.2, glow='#1a3a5a', base='#060c20'); A = Aurora(k=1.3, low='#3dff9a', high='#6a5aff'); A.put(0); sun((math.radians(50), 0, math.radians(-30)), 1.6, '#a8ffd8', .05)
    else: s = LOOK[look]; sky(*s[:4]); sun(tuple(math.radians(a) for a in s[4]), s[5], s[6], .03 if look != 'grey' else .6); A = None
    sn = snowm(); box((400, 400, .1), (0, 120, -.10), mat('asea', {'dusk': '#2a4a7a', 'dark': '#16283a', 'aurora': '#0c2a3c', 'grey': '#3a5668'}.get(look, '#1a5a80'), .08, coat=.6, bump=.3, bump_scale=1.5)); R = random.Random(seed); side = mat('fside', '#9ad4f0', .3, coat=.4, emit=.1)
    if solid: surface(lambda x, y: .06 + .10 * noise.noise(Vector((x * .5, y * .5, 1))) + .03 * noise.noise(Vector((x * 2, y * 2, 4))), np.linspace(-26, 26, 110), np.linspace(-9, 46, 110), sn)
    else:
        P = []
        for k in range(4): m = 11; A_ = [2 * pi * i / m + R.uniform(-.2, .2) for i in range(m)]; r = [R.uniform(.75, 1.15) for _ in A_]; V = [(q * c * math.cos(a), q * c * math.sin(a), z) for q, z in ((.96, -.10), (1, .02), (1, .10), (.90, .17)) for a, c in zip(A_, r)] + [(0, 0, .18)]; F = [(j * m + i, j * m + (i + 1) % m, (j + 1) * m + (i + 1) % m, (j + 1) * m + i) for j in range(3) for i in range(m)] + [(3 * m + i, 3 * m + (i + 1) % m, 4 * m) for i in range(m)]; me = bpy.data.meshes.new('floe'); me.from_pydata(V, [], F); me.materials.append(side); me.materials.append(sn); [setattr(p, 'material_index', int(i >= 2 * m)) for i, p in enumerate(me.polygons)]; o = bpy.data.objects.new('floe', me); bpy.context.collection.objects.link(o); g = empty(); o.parent = g; P.append(Copies(g))
        for _ in range(n):
            y = -4 + 50 * R.random() ** 1.5; x = R.uniform(-1, 1) * (5 + y * .7); s = R.uniform(.35, 1.5) * (1 + y * .03)
            if clear and clear(x, y, s): continue
            R.choice(P).add((x, y, 0), R.uniform(0, 6), s)
    bl = Copies(box((.5, .4, .3), (0, 0, 0), mat('rdg', '#d8ecfa', .5, sss=.3, coat=.2), bevel=.04)); [setattr(bl.add((x, y, .12), 0, s), 'rotation_euler', (R.uniform(-.7, .7), R.uniform(-.7, .7), R.uniform(0, 3))) for x, y, s in [(R.uniform(-20, 20), R.uniform(12, 30), R.uniform(.6, 2.6)) for _ in range(70 if solid else 24)]]
    mt = mat('amt', {'aurora': '#1a2a48', 'dark': '#5a6a80'}.get(look, '#c8dcf0'), .9, bump=1, bump_scale=.1, vary=.15); [lathe([(0, h), (r * .3, h * .7), (r * .65, h * .25), (r, 0)], mt, (x, 95, -1), seg=28) for x, h, r in ((-42, 13, 30), (-12, 9, 26), (20, 15, 34), (52, 10, 30))] if look not in ('grey', 'dark') else None; return A
def mists(n=3, y=(3, 9), col='#eef4fa', a=.8, size=(26, 9)): return [veil((0, lerp(y[0], y[1], i / max(1, n - 1)), 2.4), size, col, a, .9, (1, 1.6), emit=.35) for i in range(n)]
def drift(V, t, v=.1): [setattr(mp.inputs['Location'], 'default_value', (v * t * (i + 1), 0, 0)) for i, (o, mp, _) in enumerate(V)]
def rock(g, t, a=1): g.rotation_euler.x = .025 * a * math.sin(t * 1.3); g.rotation_euler.y = .012 * a * math.sin(t * .9); g.location.z = .04 * a * math.sin(t * 1.1)

# ---------- people ----------
def parka(p, col='#8a5a34', fur='#e8d8c0', hood=True):
    b = blob([((0, 0, .05), (.215, .16, .17)), ((0, 0, .24), (.205, .155, .2)), ((0, 0, .38), (.215, .155, .16)), ((0, 0, -.14), (.22, .165, .12))], .014, 5, 'parka'); b.data.materials.append(mat('prk' + col, col, .9, sheen=.5, bump=.4, bump_scale=40)); b.parent = p['body']; fm = mat('fur' + fur, fur, 1, sheen=1, bump=1, bump_scale=35)
    for i in (0, 1): _torus(.058, .026, (0, 0, -.20), fm, p['elbows'][i]); tube([(0, 0, .02), ((1, -1)[i] * .025, 0, -.13), ((1, -1)[i] * .03, 0, -.27)], .072, mat('prk' + col, col, .9, sheen=.5), p['arms'][i], [1.05, 1, .95]); tube([(0, 0, .02), (0, 0, -.19)], .062, mat('prk' + col, col, .9, sheen=.5), p['elbows'][i]); ball((.058, .062, .070), (0, .008, -.265), mat('mit', '#4a3424', .9, sheen=.4), p['elbows'][i], seg=20)
    o = _torus(1, .17, (0, 0, -.235), fm, p['body']); o.scale = (.215, .16, .3)
    if hood: h = blob([((0, -.05, .17), (.215, .185, .215))], .012, 3, 'hood_'); h.data.materials.append(mat('prk' + col, col, .9, sheen=.5)); h.parent = p['head']; r = _torus(1, .20, (0, .060, .165), fm, p['head'], (pi / 2, 0, 0)); r.scale = (.182, .195, .20); [setattr(v.co, 'z', v.co.z) for v in r.data.vertices]
    return p
def toque(p, col='#c0392e'): m = mat('tq' + col, col, .95, sheen=.6, bump=1, bump_scale=60); g = empty((0, .0, .225), p['head']); g.scale = (1.12, 1.17, 1.16); lathe([(0, .17), (.07, .162), (.135, .12), (.178, .03), (.186, 0)], m, parent=g, seg=40); _torus(.182, .028, (0, 0, .005), m, g); ball(.045, (0, 0, .19), mat('tqp', '#f4ecdc', 1, sheen=1), g, seg=14); return p
CR = (dict(skin='#eebd94', hair='#8a4a24', shirt='#2f5f8a', pants='#3a3a44', stache='#8a4a24'), dict(skin='#e0a882', hair='#2a1a14', shirt='#6a7a3a', pants='#4a3a34'), dict(skin='#f4cba8', hair='#c8a060', shirt='#8a3a34', pants='#34404a'))
def crew(i=0, face='happy'): p = person(face=face, shoes='#2a1c14', style='short', **CR[i]); lids(p); stand(p); parka(p, ('#3a5a7a', '#6a6a3a', '#7a3a34')[i], '#c8b494', False); toque(p, ('#c0392e', '#e0a52a', '#3f8fd0')[i]); return p
def hunter(face='happy'): p = person(face=face, skin='#b87a52', hair='#1a1210', shirt='#8a5a34', pants='#5a4030', shoes='#3a2818', style='short'); lids(p); stand(p); return parka(p)
def bale(col='#7a4e2c', parent=None): g = empty(parent=parent); b = blob([((0, 0, .11), (.22, .15, .11)), ((.05, .02, .14), (.16, .13, .09))], .012, 3, 'bale'); b.data.materials.append(mat('fb' + col, col, 1, sheen=1, bump=1, bump_scale=30, vary=.3)); b.parent = g; [_torus(1, .07, (x, 0, .11), mat('rope', '#d8c08a', .9), g, (0, pi / 2, 0)).__setattr__('scale', (.118, .156, .14)) for x in (-.09, .09)]; return g
def hut(loc=(0, 0, 0), yaw=0):
    g = empty(loc); g.rotation_euler.z = yaw; wd = mat('hwd', '#8a6444', .85, bump=.5, bump_scale=6, vary=.25); [box((1.9, .05, .16), (0, -.7, .09 + .165 * i), wd, parent=g, bevel=.01) for i in range(8)]; box((1.9, 1.4, 1.3), (0, .02, .66), wd, parent=g); rf = [box((2.1, .95, .07), (0, q * .40, 1.55), wd, (q * -.52, 0, 0), g) for q in (1, -1)]; [box((2.14, .97, .10), (0, q * .40, 1.62), snowm(), (q * -.52, 0, 0), g, .04) for q in (1, -1)]; V = [(x, y, z) for x in (-.95, .95) for y, z in ((-.7, 1.3), (.7, 1.3), (0, 1.74))]; me = bpy.data.meshes.new('gb'); me.from_pydata(V, [], [(0, 1, 2), (3, 5, 4)]); me.materials.append(wd); o = bpy.data.objects.new('gb', me); bpy.context.collection.objects.link(o); o.parent = g; d = empty((.02, -.74, .03), g); box((.52, .05, 1.05), (.26, 0, .53), mat('hdr', '#a8482e', .7, bump=.3, bump_scale=8), parent=d, bevel=.01); ball(.025, (.44, -.04, .52), mat('knb', '#d8b84a', .3, .8), d, seg=12); box((.36, .03, .34), (-.5, -.74, .80), mat('hwn', '#ffc86a', .3, emit=2.2), parent=g); [box(s, (-.5 + x, -.76, .80 + z), wd, parent=g) for s, x, z in (((.40, .03, .03), 0, .18), ((.40, .03, .03), 0, -.18), ((.03, .03, .38), .19, 0), ((.03, .03, .38), -.19, 0), ((.02, .03, .34), 0, 0))]; cyl(.06, .6, (.6, .3, 1.95), mat('stv', '#3a3a40', .5, .6), parent=g); return g, d
def chim(t, S, at): [(setattr(o, 'location', (at[0] + .5 * u + .05 * math.sin(t * 3 + i), at[1], at[2] + 1.3 * u)), setattr(o, 'scale', ((.4 + 1.6 * u) * (1 if u < .9 else .01),) * 3)) for i, o in enumerate(S) for u in [(t * .35 + i / len(S)) % 1]]
def smoke(n=7): m = soft('#f0f2f6', .5, .3); return [nosh(ball(.12, (0, 0, -9), m, seg=14)) for _ in range(n)]
def wheelhouse(storm=False):
    """Inside the empty bridge: frosted windows, ship's wheel, telegraph."""
    sky(*(('#3a4656', '#5a6878', '#7a8898', .6) if storm else ('#5a98d8', '#b8d8f4', '#f4faff', 1.0))); wd = mat('whw', '#7a4a2a', .5, coat=.3, bump=.3, bump_scale=6, vary=.2); wp = mat('whp', '#d8d8cc', .7, vary=.1); br = mat('bras', '#e0a63a', .28, .6, emit=.06); box((4, .1, 1.05), (0, 1.5, .52), wd); box((4, .1, .9), (0, 1.5, 2.75), wp); [box((.12, .12, 1.4), (x, 1.5, 1.7), wd) for x in (-1.5, -.75, 0, .75, 1.5)]; box((4, .16, .07), (0, 1.47, 1.07), wd); box((4, .16, .07), (0, 1.47, 2.30), wd); box((5, 4, .1), (0, 0, -.05), mat('whf', '#8a6444', .8, bump=.4, bump_scale=6, vary=.2)); [box((.1, 4, 3.3), (q * 1.65, 0, 1.6), wp) for q in (1, -1)]
    fr = clear_('#e8f6ff'); [[ball((.24, .02, .20), (x + dx, 1.47, z), fr, seg=24) for dx, z in ((-.28, 1.16), (.28, 1.14), (-.27, 2.2), (.28, 2.22))] for x in (-1.12, -.37, .37, 1.12)]; im = mat('icic', '#d8f0ff', .1, coat=.8, emit=.2); R = random.Random(2); [cyl(.016, l, (x, 1.38, 2.29 - l / 2), im, .002, rot=(pi, 0, 0)) for x in np.arange(-1.45, 1.5, .11) for l in [R.uniform(.05, .24)]]
    st = empty((0, .75, 0)); cyl(.10, .95, (0, .10, .47), wd, .08, st); w = empty((0, -.03, 1.10), st); _torus(.40, .032, (0, 0, 0), wd, w, (pi / 2, 0, 0)); _torus(.30, .012, (0, -.02, 0), br, w, (pi / 2, 0, 0)); cyl(.08, .10, (0, 0, 0), br, parent=w, rot=(pi / 2, 0, 0)); [(tube([(0, 0, 0), (.57 * math.sin(a), 0, .57 * math.cos(a))], .020, wd, w), ball((.03, .03, .03), (.57 * math.sin(a), 0, .57 * math.cos(a)), wd, w, seg=12)) for a in np.arange(0, 2 * pi, pi / 4)]; tg = empty((.95, .9, 0)); cyl(.05, 1.0, (0, 0, .5), br, parent=tg); cyl(.17, .09, (0, 0, 1.1), br, parent=tg, rot=(pi / 2, 0, 0)); cyl(.145, .01, (0, -.05, 1.1), mat('tgf', '#f8f4e4', .5), parent=tg, rot=(pi / 2, 0, 0)); text('STOP', .06, (0, -.06, 1.12), mat('ink', '#22242c', .6), parent=tg, depth=.002); [ball((.5, .35, .06), (x, y, .0), snowm(), seg=24) for x, y in ((-.9, .9), (.6, .3), (-.2, 1.3))]; return w
def clear_(col): from frog import clear; return clear(col, .55, .15, .35)
def s_wheel():
    """Nobody at the wheel, and it turns."""
    w = wheelhouse(); area((-1.0, -1.2, 2.8), (0, .8, 1), 1.4, 46, '#dcecff'); area((.6, 3.0, 2.2), (0, .6, .9), 1.4, 90, '#fff4e0'); cam = Cam(31)
    def f(t, D): w.rotation_euler.y = .55 * math.sin(t * 1.5) + .25 * math.sin(t * .7); r = .035 * math.sin(t * 1.3); cam.put(lerp((.45, -2.3, 1.5), (-.05, -1.45, 1.42), ease(t / D)), (0, .8, 1.32), None, .004, t, r)
    return f
def s_fog():
    """She comes back out of the fog."""
    arctic('grey', clear=lambda x, y, s: abs(x) < 1.7 + s and y < 20); g = ship(); g.rotation_euler.z = -pi / 2 + .18; V = mists(4, (3.5, 11), a=.9); cam = Cam(33)
    def f(t, D): k = t / D; rock(g, t); g.location = (.2, lerp(13.5, 7.6, ease(.15 + k * .85)), g.location.z); drift(V, t); [setattr(s, 'default_value', a * (1 - .5 * k)) for (o, mp, s), a in zip(V, (.5, .65, .8, .9))]; cam.put((-.6, -4.2, 1.1), (.1, 4, 2.0), None, .012, t)
    return f
def s_sunk():
    """The crew, hats in hand, sure she is gone."""
    arctic('grey', solid=True); P = [crew(i, 'sad') for i in range(3)]; ho = ball((1.15, .6, .02), (0, .35, .16), mat('hole_', '#123a52', .06, coat=1), seg=48); R = random.Random(3); [box((.35, .28, .12), (1.25 * math.cos(a), .35 + .68 * math.sin(a), .17), mat('rdg', '#d8ecfa', .5, sss=.3, coat=.2), (R.uniform(-.3, .3), R.uniform(-.3, .3), R.uniform(0, 3)), None, .03) for a in np.arange(0, 6.2, .42)]; fl = flakes(70, ((-3, 3), (-.6, 5), 4)); bu = [ball(.05, (0, 0, -9), glass('bub', '#e8fbff', 1.1), seg=14) for _ in range(5)]; rg = empty(); _torus(.20, .055, (0, 0, 0), mat('lbr', '#f4f0e8', .6), rg, (0, 0, 0)); [box((.13, .12, .12), (.20 * math.cos(a), .20 * math.sin(a), 0), mat('lbo', '#e0482e', .6), (0, 0, a), rg, .03) for a in (0, pi / 2, pi, -pi / 2)]; cam = Cam(33)
    def f(t, D): fl(t, .5); [(put(p, x, y, pi, .12), [arm(p, j, .75, -.28, .95, .3) for j in (0, 1)], setattr(p['head'], 'rotation_euler', (.30, .06 * math.sin(t * 1.5 + i), (-.1, 0, .1)[i] * 3)), blink_p(p, t, (.6 + i * .5, 2.1))) for i, (p, x, y) in enumerate(zip(P, (-.62, .02, .66), (1.15, 1.35, 1.1)))]; rg.location = (.15 + .05 * math.sin(t), .2, .20 + .02 * math.sin(t * 2)); rg.rotation_euler = (.1, .05 * math.sin(t * 2), t * .3); [setattr(o, 'location', (-.5 + .2 * i, .35, .18 + .05 * ((t * 1.2 + i * .2) % 1))) for i, o in enumerate(bu)]; cam.put(lerp((.25, -2.9, 1.5), (0, -2.5, 1.5), ease(t / D)), (0, .7, 1.0), None, .004, t)
    return f
def s_alaska():
    """Alaska, 1931: the Baychimo under way through the floes."""
    arctic('day', clear=lambda x, y, s: abs(y - 6) < 1.5 + s); g = ship(0); S = smoke(9); cam = Cam(32)
    def f(t, D): rock(g, t); x = -2.2 + .55 * t; g.location = (x, 6, g.location.z); g.rotation_euler.z = -.42; [(setattr(o, 'location', (x - .7 - 2.2 * u, 6.3 + .3 * u, 3.5 + 1.1 * u)), setattr(o, 'scale', ((1 + 3.2 * u) * (1 if u < .92 else .01),) * 3)) for i, o in enumerate(S) for u in [(t * .4 + i / 9) % 1]]; cam.put(lerp((1.2, -6.5, 2.6), (.4, -5.2, 2.2), ease(t / D)), lerp((-.9, 6, 2.1), (0, 6, 2.1), ease(t / D)), None, .008, t)
    return f
def s_furs():
    """Full of furs, and stuck in the ice."""
    arctic('day', solid=True); g = ship(); g.location = (.6, 4.8, -.12); g.rotation_euler = (.05, 0, -.55); C_ = [Copies(bale(c)) for c in ('#7a4e2c', '#c8b090', '#3a2c26', '#a8703c')]; R = random.Random(2); [C_[i % 4].add((x, y, z), a, 1.25) for i, (x, y, z, a) in enumerate([(-1.0 + .5 * i, .9, .12, .2 * (i % 3)) for i in range(4)] + [(-.75 + .5 * i, .9, .40, -.1) for i in range(3)] + [(-.5 + .5 * i, .9, .68, .1) for i in range(2)] + [(-.25, .9, .96, 0)])]; p = crew(0); p2 = crew(1); ic = [cyl(.14, .8, (0, 0, 0), mat('rdg', '#d8ecfa', .5, sss=.3, coat=.2), 0, None, (R.uniform(-.5, .5), R.uniform(-.5, .5), 0)) for _ in range(14)]; cam = Cam(33)
    def f(t, D):
        put(p, .78, .55, pi - .5, .12); arm(p, 0, 1.4, .8, .2); arm(p, 1, .8, -.1, 1.9, .9); blink_p(p, t, (.8, 2.0)); p['head'].rotation_euler.z = .2 * math.sin(t * 2); put(p2, -1.3, 1.2, pi + .7, .12); [arm(p2, j, 1.2, -.12, .5) for j in (0, 1)]; k = ease((t - 1.4) / .5); [setattr(o, 'location', (-2.9 + .48 * i, 3.1 + .25 * abs(i - 7), -.6 + .8 * k)) for i, o in enumerate(ic)]; e = ease(t / D); cam.put(lerp((.2, -2.4, 1.1), (-.1, -4.4, 1.9), e), lerp((-.2, .9, .8), (.1, 3, 1.75), e), None, .005, t)
    return f
def s_camp():
    """The crew camps nearby."""
    arctic('dusk', solid=True); g = ship(); g.scale = (.6,) * 3; g.location = (2.4, 15, -.05); g.rotation_euler.z = -.5; h, d = hut((-.45, 1.9, .06), .18); S = smoke(7); P = [crew(i) for i in range(3)]; fm = [mat('flm%d' % i, c, .4, emit=e) for i, (c, e) in enumerate((('#ff7a1e', 7), ('#ffc040', 11)))]; F_ = [ball((.05, .05, .12), (0, 0, 0), fm[i % 2], seg=12) for i in range(6)]; [cyl(.03, .4, (.35, .15, .12), mat('log', '#6b4a30', .9), rot=(pi / 2, 0, a)) for a in (.3, 1.4, 2.5)]; l = pt((.35, .0, .45), 26, '#ff9a4a', .1); cam = Cam(32)
    def f(t, D): chim(t, S, (.1, 2.2, 2.35)); [(setattr(o, 'location', (.35 + .05 * math.cos(i), .15 + .05 * math.sin(i), .20 + .05 * math.sin(t * 14 + i))), setattr(o, 'scale', (1, 1, 1 + .4 * math.sin(t * 17 + i * 2)))) for i, o in enumerate(F_)]; l.data.energy = 26 + 6 * math.sin(t * 21); [(put(p, x, y, yw, .1), [arm(p, j, 1.15 + .06 * math.sin(t * 6 + j + i), -.14, .35) for j in (0, 1)], blink_p(p, t, (.5 + .4 * i, 1.7))) for i, (p, x, y, yw) in enumerate(zip(P, (-.25, .40, 1.0), (.40, .80, .35), (pi + .5, pi, pi - .6)))]; cam.put(lerp((.3, -3.1, 1.35), (.15, -2.8, 1.35), ease(t / D)), (.2, .8, 1.02), None, .004, t)
    return f
def s_blizzard():
    """A blizzard hits."""
    arctic('dark', solid=True); g = ship(); g.scale = (.6,) * 3; g.location = (1.6, 11, -.05); g.rotation_euler.z = -.5; h, d = hut((-.45, 1.9, .06), .18); R = random.Random(4); m = mat('flk', '#ffffff', .8, emit=.7); o_ = ball((.11, .012, .012), (0, 0, 0), m, seg=8); C_ = Copies(o_); I = [(C_.add((0, 0, 0), 0, R.uniform(.5, 1.5)), R.uniform(0, 8), R.uniform(-1.2, 5), R.uniform(0, 3.6), R.uniform(8, 13)) for _ in range(420)]; V = mists(3, (.6, 8), '#c8d4e0', .8, (20, 8)); l = pt((-1.1, .9, .9), 8, '#ffb45a', .1); cam = Cam(32)
    def f(t, D): [setattr(e, 'location', ((x - v * t) % 8 - 4, y, (z - .8 * t) % 3.6)) for e, x, y, z, v in I]; [setattr(e.rotation_euler, 'y', -.1) for e, *_ in I]; drift(V, t, 1.4); [setattr(s, 'default_value', a * (.4 + .6 * ease(t / 1.0))) for (o, mp, s), a in zip(V, (.35, .7, 1.2))]; cam.put((.25, -3.1, 1.35), (.15, .8, 1.10), None, .03, t * 6)
    return f
def s_gone():
    """It clears, and the ship is gone."""
    arctic('day', solid=True); h, d = hut((-.75, 1.7, .06), .30); ball((3.2, 1.0, .02), (1.9, 11.5, .17), mat('hole_', '#123a52', .06, coat=1), seg=48); P = [crew(i, 'wow') for i in range(3)]; dr = [ball((.9, .5, .25), (x, y, .1), snowm(), seg=24) for x, y in ((-1.5, 1.0), (-.1, 1.3), (1.6, 2.4))]; cam = Cam(32)
    def f(t, D):
        k = ease((t - .1) / .2); d.rotation_euler.z = -1.9 * k
        for i, (p, x, y) in enumerate(zip(P, (.05, .62, -.52), (.55, .9, .15))): u = ease((t - .15 - .12 * i) / .3); put(p, lerp(-.5, x, u), lerp(1.0, y, u), pi - .0, .1 + .05 * abs(math.sin(u * 9)) * (u < 1)); tn = ease((t - .9) / .3); p['root'].rotation_euler.z = pi - lerp(0, 2.5, tn) * (1 if i != 2 else 1); [arm(p, j, lerp(.2, 2.1, ease((t - 1.2) / .25)), -.10, lerp(.4, 1.75, ease((t - 1.2) / .25))) for j in (0, 1)]; blink_p(p, t, (.7 + .1 * i,))
        e = ease((t - .8) / 1.0); cam.put(lerp((.2, -2.8, 1.35), (.25, -3.6, 2.1), e), lerp((0, .8, 1.02), (.5, 4, 1.35), e), None, .004, t)
    return f
def sled(parent=None): g = empty(parent=parent); wd = mat('sld', '#b08a5a', .7, bump=.3, bump_scale=8); [tube([(-.9, q * .22, .04), (.6, q * .22, .04), (.85, q * .22, .14), (.95, q * .22, .30)], .022, wd, g) for q in (1, -1)]; [box((.07, .5, .025), (-.75 + .22 * i, 0, .16), wd, parent=g) for i in range(7)]; [tube([(-.8, q * .22, .05), (-.95, q * .22, .75)], .018, wd, g) for q in (1, -1)]; tube([(-.95, -.22, .75), (-.95, .22, .75)], .018, wd, g); b = bale('#a8703c', g); b.location = (-.1, 0, .18); b = bale('#c8b090', g); b.location = (.3, 0, .18); return g
def s_hunter():
    """A hunter shows up."""
    arctic('day', solid=True); H = hunter(); s = sled(); rp = tube([(0, 0, 0), (-.5, 0, -.15)], .008, mat('rope', '#d8c08a', .9)); C = [crew(0, 'wow'), crew(1, 'happy')]; cam = Cam(33)
    def f(t, D): x = 1.9 - 1.35 * min(t, 1.35) ; z = walk(H, min(t, 1.35), 1.7, .5); put(H, x, .6, pi / 2 + .45, .1 + z); arm(H, 1, .5, .05, .6); k = ease((t - .7) / .3); arm(H, 0, lerp(.2, 2.7, k), lerp(.1, -.35 + .2 * math.sin(t * 9), k), .2); blink_p(H, t, (.9,)); s.location = (x + 1.35, .95, .1); s.rotation_euler.z = pi + .12; rp.location = (x + .55, .85, .5); [(put(p, a, b, pi + yw, .1), setattr(p['head'], 'rotation_euler', (0, 0, hz)), [arm(p, j, .3, .1, .5) for j in (0, 1)], blink_p(p, t, (.5,))) for p, a, b, yw, hz in zip(C, (-.72, -1.35), (.9, 1.5), (.55, .6), (.1, .1))]; cam.put(lerp((.5, -3.0, 1.35), (.05, -2.8, 1.35), ease(t / D)), (.1, .7, 1.05), None, .004, t)
    return f
def s_saw():
    """I saw your ship, forty-five miles away."""
    arctic('day', solid=True); H = hunter(); C = [crew(0, 'wow'), crew(2, 'wow')]; g = ship(); g.scale = (.125,) * 3; bu = empty((.0, .55, 2.36)); bm = mat('bubw', '#ffffff', .6, emit=.55); b = blob([((x, 0, z), (r, .05, r * .8)) for x, z, r in ((-.62, 0, .40), (0, .10, .52), (.62, 0, .40), (.25, -.18, .42), (-.25, -.18, .42))], .02, 4, 'bub_'); b.data.materials.append(bm); b.parent = bu; [ball((r, .03, r), (x, 0, z), bm, bu, seg=20) for x, z, r in ((.60, -.50, .08), (.56, -.62, .05))]; g.parent = bu; g.location = (-.03, -.22, -.06); tx = text('45 MILES', .24, (0, -.24, -.31), mat('ink2', '#1a4a7a', .6), parent=bu, depth=.006); cam = Cam(33)
    def f(t, D): put(H, .48, .45, pi - .35, .1); u = ease((t - .5) / .3); arm(H, 0, lerp(.3, 1.45, u), lerp(.1, .85, u), .15); arm(H, 1, .8 + .1 * math.sin(t * 7), -.1, 1.0); H['head'].rotation_euler = (-.03, .05 * math.sin(t * 6), .25 * math.sin(t * 2)); blink_p(H, t, (.6, 1.9, 2.9)); [(put(p, a, c, pi + yw, .1), setattr(p['head'], 'rotation_euler', (-.05, 0, .1)), [arm(p, j, lerp(.3, 1.9, ease((t - 2.4) / .25)), -.12, lerp(.5, 1.8, ease((t - 2.4) / .25))) for j in (0, 1)], blink_p(p, t, (1.0 + .3 * i, 2.5))) for i, (p, a, c, yw) in enumerate(zip(C, (-.35, -.95), (.85, .55), (.35, .6)))]; k = ease((t - .9) / .25); bu.scale = (max(.001, k * (1 + .2 * math.sin(pi * k))),) * 3; g.rotation_euler = (.05 * math.sin(t * 2), 0, -.35); v = ease((t - 1.45) / .2); tx.scale = (max(.001, v),) * 3; cam.put(lerp((.15, -2.9, 1.5), (0, -3.1, 1.6), ease(t / D)), (0, .6, lerp(1.2, 1.5, ease(t / 1.2))), None, .004, t)
    return f
def s_grab():
    """They grab the best furs."""
    arctic('day', solid=True); g = ship(); g.location = (1.2, 4.2, -.12); g.rotation_euler.z = -.35; P = [crew(i) for i in range(3)]; B = [bale(c) for c in ('#7a4e2c', '#c8b090', '#a8703c')]; B2 = [bale(c) for c in ('#3a2c26', '#7a4e2c', '#c8b090')]; cam = Cam(33)
    def f(t, D):
        for i, p in enumerate(P): x = 1.6 - .95 * i - 1.25 * t + .9; z = walk(p, t + i * .3, 2.3, .55); put(p, x, .35 + .35 * i, pi / 2 + .35, .1 + z); [arm(p, j, 1.15, -.18, .5) for j in (0, 1)]; B[i].parent = B2[i].parent = p['body']; B[i].location = (0, .40, .10); B2[i].location = (0, .38, .34); [setattr(b, 'rotation_euler', (.05 * math.sin(t * 12 + i), 0, 0)) for b in (B[i], B2[i])]; blink_p(p, t, (.5 + .2 * i,))
        cam.put(lerp((.3, -3.4, 1.4), (0, -3.0, 1.35), ease(t / D)), (0, 1.0, 1.15), None, .005, t)
    return f
def s_leave():
    """And leave her for the ice to finish off."""
    arctic('dusk', solid=True); g = ship(); g.location = (.3, 7, -.12); g.rotation_euler = (.10, 0, -.45); P = [crew(i, 'sad') for i in range(3)]; s = sled(); R = random.Random(4); ic = [(cyl(R.uniform(.14, .3), R.uniform(.9, 1.7), (0, 0, 0), mat('rdg', '#d8ecfa', .5, sss=.3, coat=.2), 0, None, (R.uniform(-.5, .5), R.uniform(-.5, .5), 0), False), -3.6 + .45 * i) for i in range(18)]; cam = Cam(32)
    def f(t, D):
        for i, p in enumerate(P): z = walk(p, t + .3 * i, 1.6, .42); put(p, -.7 + .55 * i - .10 * t, 1.6 - .55 * t + .3 * (i % 2), pi + .1, .1 + z); p['head'].rotation_euler.z = (1.1 if i == 1 else 0) * (ease((t - .6) / .3) - ease((t - 1.9) / .3)); blink_p(p, t, (.7 + .3 * i, 2.2))
        s.location = (1.25 - .1 * t, 2.6 - .55 * t, .1); s.rotation_euler.z = -pi / 2; k = ease(t / D); [setattr(o, 'location', (x, 5.0 + .25 * math.sin(i * 1.3), -.7 + 1.1 * k)) for i, (o, x) in enumerate(ic)]; g.rotation_euler.x = .06 + .07 * k; cam.put(lerp((.3, -3.2, 1.5), (0, -4.0, 1.9), k), (0, 4, 1.75), None, .005, t)
    return f
def s_again():
    """It doesn't: people see her again."""
    arctic('dusk', clear=lambda x, y, s: abs(y - 8) < 1.7 + s); g = ship(); H = hunter('wow'); ld = ball((3, 1.2, .5), (-.4, .3, -.28), snowm(), seg=40); cam = Cam(33)
    def f(t, D): rock(g, t); g.location = (1.2 - .5 * t, 8, g.location.z); g.rotation_euler.z = -.25; put(H, -.45, .35, .15, .16); k = ease((t - .5) / .3); arm(H, 0, lerp(.3, 1.5, k), lerp(.1, .15, k), .1); arm(H, 1, 1.9, .1, 1.9); H['head'].rotation_euler.z = -.15; cam.put(lerp((.2, -3.0, 1.5), (.1, -2.7, 1.5), ease(t / D)), (.15, 4, 1.72), None, .005, t)
    return f
def s_again2():
    """And again, under the northern lights."""
    A = arctic('aurora', clear=lambda x, y, s: abs(y - 7) < 1.7 + s); g = ship(); area((3, -3, 5), (0, 7, 1), 4, 160, '#a8ffd8'); cam = Cam(31)
    def f(t, D): A.put(t); rock(g, t, 1.4); g.location = (-1.0 + .5 * t, 7, g.location.z); g.rotation_euler.z = .35; cam.put(lerp((.3, -4.4, 1.3), (.0, -3.9, 1.3), ease(t / D)), (0, 7, 2.9), None, .008, t)
    return f
def s_aboard():
    """Some climb aboard."""
    arctic('day', clear=lambda x, y, s: abs(y - 2.6) < 1.4 + s); g = ship(); g.location = (-1.0, 2.9, 0); g.scale = (1.5,) * 3; rp = mat('rope', '#d8c08a', .9); y = 2.9 - 1.5 * .97; [tube([(x, y - .05, 1.85), (x, y - .10, .1)], .016, rp) for x in (-.18, .18)]; [tube([(-.19, y - .08, .25 + .24 * i), (.19, y - .08, .25 + .24 * i)], .020, mat('rng_', '#9a7248', .8)) for i in range(7)]; P = [crew(0), hunter(), crew(2)]; ball((2.2, 1.2, .3), (.2, .6, -.15), snowm(), seg=40); cam = Cam(33)
    def f(t, D):
        for i, (p, z0) in enumerate(((P[0], .92), (P[1], .10))): c = t * 5 + i * 1.5; z = z0 + .36 * t; put(p, .0, y - .34, 0, z); [arm(p, j, 2.5 + .3 * math.sin(c + j * pi), -.10, .25) for j in (0, 1)]; [(setattr(p['legs'][j], 'rotation_euler', (.75 + .4 * math.sin(c + j * pi), 0, 0)), setattr(p['knees'][j], 'rotation_euler', (-1.1 - .4 * math.sin(c + j * pi), 0, 0))) for j in (0, 1)]
        put(P[2], .75, .75, .5, .12); arm(P[2], 0, 1.0, .1, .4); arm(P[2], 1, 2.4, .1, .1); P[2]['head'].rotation_euler.x = -.3; cam.put(lerp((.9, -2.9, 1.1), (.5, -3.1, 1.6), ease(t / D)), (.05, 1.3, 1.35), None, .005, t)
    return f
def s_trapped():
    """Trapped on her for ten days by a storm."""
    w = wheelhouse(True); w.parent.location = (1.05, 1.0, 0); P = [crew(0, 'sad'), hunter('sad'), crew(2, 'sad')]; R = random.Random(4); C_ = Copies(ball((.05, .012, .012), (0, 0, 0), mat('flk', '#ffffff', .8, emit=.9), seg=8)); I = [(C_.add((0, 0, 0), 0, R.uniform(.5, 1.5)), R.uniform(0, 5), R.uniform(1.7, 4), R.uniform(0, 2), R.uniform(5, 9)) for _ in range(160)]; ln = empty((0, .32, .0)); br = mat('bras', '#e0a63a', .28, .6, emit=.06); cyl(.09, .03, (0, 0, .03), br, parent=ln); cyl(.06, .16, (0, 0, .13), glass('lng', '#ffe8c0', 1.1), parent=ln); cyl(.08, .03, (0, 0, .23), br, parent=ln); ball((.022, .022, .045), (0, 0, .13), mat('flm', '#ffb040', .4, emit=16), ln, seg=12); l = pt((0, .1, .42), 30, '#ffa04a', .08); bd = empty((-.85, 1.40, 1.60)); box((.72, .04, .62), (0, 0, 0), mat('brd_', '#4a3424', .8), parent=bd, bevel=.01); ch = mat('chk', '#ffffff', .95, emit=.5); M = [box((.022, .01, .17), (-.26 + .05 * (i % 5) + (.28 if i > 4 else 0), -.03, -.02), ch, (0, .05 if i % 5 < 4 else 0, 0), bd) for i in range(10)]; [setattr(M[i], 'rotation_euler', (0, 1.05, 0)) for i in (4, 9)]; [(setattr(M[i], 'location', (-.185 + (.28 if i > 4 else 0), -.032, -.02)), setattr(M[i], 'scale', (1, 1, 1.35))) for i in (4, 9)]; text('DAYS', .11, (0, -.03, .17), ch, parent=bd, depth=.002); cam = Cam(32)
    def f(t, D):
        r = .05 * math.sin(t * 1.9); w.rotation_euler.y = .6 * math.sin(t * 2.2); [setattr(e, 'location', ((x - v * t) % 5 - 2.5, y, .9 + (z - .6 * t) % 2)) for e, x, y, z, v in I]; l.data.energy = 30 + 6 * math.sin(t * 17); [setattr(o, 'hide_render', t < .5 + .26 * i) for i, o in enumerate(M)]
        for i, (p, x, y, yw) in enumerate(zip(P, (-.66, .0, .66), (.55, .95, .55), (pi + .6, pi, pi - .6))): sit(p, .25, -1.9, 1.7); put(p, x, y, yw, -.62); s = .014 * math.sin(t * 50 + i); p['body'].location.x = s; [arm(p, j, 1.05, -.30, 1.15, .5) for j in (0, 1)]; p['head'].rotation_euler = (.12, 0, .2 * math.sin(t * 1.2 + i * 2)); blink_p(p, t, (.6 + .5 * i, 2.4 + .3 * i, 3.5))
        cam.put(lerp((.15, -2.3, 1.3), (-.1, -2.0, 1.25), ease(t / D)), (-.02, .7, .98), None, .006, t, r)
    return f
def tug_(): g = empty(); rd = mat('tgr', '#c0402e', .55, coat=.2, vary=.15); wh = mat('shwh', '#e8e6de', .6); b = blob([((0, 0, .12), (1.15, .42, .34)), ((.8, 0, .26), (.5, .28, .3)), ((-.7, 0, .18), (.45, .36, .28))], .03, 5, 'tg'); b.data.materials.append(rd); b.parent = g; box((1.7, .62, .05), (0, 0, .46), mat('shwd', '#8a6a4a', .8), parent=g, bevel=.01); box((.52, .46, .58), (.05, 0, .78), wh, parent=g, bevel=.03); box((.62, .56, .06), (.05, 0, 1.10), rd, parent=g, bevel=.02); [box((.14, .01, .16), (x, -.235, .86), mat('shgl', '#1a2630', .1, coat=1), parent=g) for x in (-.06, .16)]; cyl(.10, .5, (-.4, 0, .85), mat('shbk', '#2a2e36', .6), parent=g); [_torus(.10, .04, (x, -.43, .30), mat('tyre', '#1a1a1c', .8), g, (pi / 2, 0, 0)) for x in (-.6, -.2, .2, .6)]; return g
def capt(face='happy'): p = crew(1, face); return p
def s_captain():
    """1939: a captain tries to bring her home."""
    arctic('day', clear=lambda x, y, s: y < 9 and abs(x) < 6.5); g = ship(); T = tug_(); T.scale = (1.25,) * 3; p = capt(); S = smoke(7); cu = None; rp = [ball(.028, (0, 0, 0), mat('rope', '#d8c08a', .9), seg=8) for _ in range(40)]; tx = text('1939', 1.1, (-2.3, 9, 5.0), mat('t47', '#ffffff', .4, emit=.9), depth=.03); cam = Cam(32)
    def f(t, D):
        rock(g, t); x = -.12 * t; g.location = (2.0 + x, 6.2, g.location.z); g.rotation_euler.z = pi + .30; T.location = (-1.3 + x - .05 * t, 2.6, .04 * math.sin(t * 3)); T.rotation_euler = (0, .05 * math.sin(t * 4), pi - .25); put(p, -.95 + x, 2.45, pi - .2, .56); p['root'].scale = (.62,) * 3; k = ease((t - .7) / .3); arm(p, 0, lerp(.4, 2.6, k), lerp(.1, -.3 + .2 * math.sin(t * 8), k), .15); arm(p, 1, .9, 0, .8); blink_p(p, t, (.6, 1.8)); a, b = Vector((-.45 + x, 2.8, .62)), Vector((-2.75 + x + .0, 5.0, 1.45)); b = Vector((g.location.x - 4.7 * math.cos(.30), 6.2 - 4.7 * math.sin(.30), 1.40)); [setattr(o, 'location', a.lerp(b, i / 39) - Vector((0, 0, .5 * math.sin(pi * i / 39) * (1.2 - .9 * ease(t / 2))))) for i, o in enumerate(rp)]; [(setattr(o, 'location', (-.85 + x + 1.0 * u, 2.75, 1.5 + 1.0 * u)), setattr(o, 'scale', ((.6 + 2 * u) * (1 if u < .9 else .01),) * 3)) for i, o in enumerate(S) for u in [(t * .5 + i / 7) % 1]]; u = ease((t - .1) / .25); tx.scale = (max(.001, u),) * 3; cam.put(lerp((-.9, -3.2, 1.9), (-.5, -4.8, 2.1), ease(t / D)), lerp((-1.0, 3, 1.35), (-.5, 5, 1.95), ease(t / D)), None, .008, t)
    return f
def s_no():
    """The ice says no: the rope snaps, slabs rise."""
    arctic('dusk', clear=lambda x, y, s: False, n=200); g = ship(); g.location = (1.2, 6.4, 0); g.rotation_euler.z = pi + .25; R = random.Random(6); im = mat('rdg', '#d8ecfa', .5, sss=.3, coat=.2); ic = [(box((R.uniform(.5, 1.0), R.uniform(.2, .4), R.uniform(1.2, 2.2)), (0, 0, -9), im, (R.uniform(-.35, .35), R.uniform(-.4, .4), R.uniform(-.4, .4)), None, .05), -3.6 + .55 * i + R.uniform(-.1, .1), 3.6 + R.uniform(-.4, .7), R.uniform(0, .5)) for i in range(15)]; rp = [ball(.035, (0, 0, 0), mat('rope', '#d8c08a', .9), seg=8) for _ in range(44)]; p = capt('wow'); ld = ball((1.5, .9, .5), (-.7, .3, -.28), snowm(), seg=40); cam = Cam(33)
    def f(t, D):
        for o, x, y, d in ic: k = ease((t - .15 - d) / .35); o.location = (x, y, lerp(-1.4, .42, k) + .05 * math.sin(k * 9) * (k < 1))
        g.rotation_euler.x = .07 * ease(t / .6); q = t - .55; a, b = Vector((-.45, .45, 1.1)), Vector((-3.0, 5.0, 1.4)) if 0 else Vector((1.2 - 4.7 * math.cos(.25), 6.4 - 4.7 * math.sin(.25), 1.4))
        for i, o in enumerate(rp): s = i / 43; w = a.lerp(b, s); v = max(0, q); e = (s - .5); o.location = w if q < 0 else w + Vector((.5 * math.sin(s * 14 + v * 8) * min(1, v * 3), e * 2.0 * v, 1.2 * v * (1 - abs(e)) - 3.5 * v * v)); o.location.z = max(-.2, o.location.z)
        fl = ease(q / .15); put(p, -.7, .35, .12, .14); [arm(p, j, lerp(1.2, 2.3, fl), lerp(-.1, .35, fl), .3) for j in (0, 1)]; p['body'].rotation_euler.x = .18 * fl * math.exp(-max(0, q) * 2); cam.put(lerp((.2, -3.0, 1.7), (.1, -2.8, 1.7), ease(t / D)), (.05, 4, 1.6), None, .004 + .03 * math.exp(-max(0, q) * 4) * (q > 0), t * 5)
    return f
def s_last():
    """Her last sighting, 1969: locked in the pack, far from anyone."""
    arctic('day', solid=True); g = ship(); g.location = (.2, 8.5, -.15); g.rotation_euler = (.09, .02, -.5); tx = text('1969', 1.3, (0, 11, 5.0), mat('t47', '#ffffff', .4, emit=.9), depth=.04); [ball((a * 1.6, a, a * .4), (x, y, .05), snowm(), seg=24) for x, y, a in ((-2.6, 6.2, 1.1), (1.9, 6.6, 1.2), (.2, 6.1, .9), (3.8, 7.6, 1.2))]; fl = flakes(60, ((-4, 4), (-2, 6), 5)); cam = Cam(33)
    def f(t, D): fl(t, .6); u = ease((t - 1.1) / .25); tx.scale = (max(.001, u * (1 + .2 * math.sin(pi * u))),) * 3; cam.put(lerp((1.8, -4.4, 3.4), (.2, -3.6, 2.6), ease(t / D)), (0, 8, 2.15), None, .012, t)
    return f
def s_years():
    """Thirty-eight years with no one at the wheel."""
    w = wheelhouse(); area((-1.0, -1.2, 2.8), (0, .8, 1), 1.4, 40, '#dcecff'); k_ = area((.6, 3.0, 2.2), (0, .6, .9), 1.4, 90, '#fff4e0'); sn = snowm(); ball((.30, .05, .05), (0, .70, 1.53), sn, w.parent, seg=20).hide_render = True; bg = [n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'][0]; P = [ball((.9, .5, .01), (x, y, .0), sn, seg=32) for x, y in ((-.8, .7), (.7, .5), (0, 1.2))]; cam = Cam(33)
    def f(t, D): d = .5 + .5 * math.cos(t * 9); bg.inputs[1].default_value = .25 + .85 * d; k_.data.energy = 20 + 90 * d; w.rotation_euler.y = 1.2 * math.sin(t * 2.2); [setattr(o, 'scale', (1, 1, 1 + 26 * t / D)) for o in P]; cam.put(lerp((-.3, -1.5, 1.35), (.15, -2.3, 1.5), ease(t / D)), (0, .8, 1.25), None, .004, t, .03 * math.sin(t * 1.3))
    return f
def s_never():
    """Nobody has ever found her: open water, fog, one life ring."""
    arctic('grey', n=120, clear=lambda x, y, s: y < 3.5 and abs(x) < 1.2 + s); V = mists(4, (5, 16), a=.9); rg = empty(); _torus(.34, .09, (0, 0, 0), mat('lbr', '#f4f0e8', .6), rg); [box((.20, .20, .19), (.34 * math.cos(a), .34 * math.sin(a), 0), mat('lbo', '#e0482e', .6), (0, 0, a), rg, .05) for a in (0, pi / 2, pi, -pi / 2)]; cam = Cam(34)
    def f(t, D): drift(V, t); rg.location = (0, 1.0, .02 + .03 * math.sin(t * 2)); rg.rotation_euler = (.12 + .08 * math.sin(t * 2), .08 * math.cos(t * 1.7), t * .25); cam.put(lerp((.2, -2.6, 1.3), (0, -3.2, 1.7), ease(t / D)), lerp((0, 1.2, .35), (0, 3, .9), ease(t / D)), None, .008, t)
    return f
def s_cta():
    """A hunter and a sailor keep watch with a telescope and a radio."""
    arctic('day', clear=lambda x, y, s: y < 2.2); ball((4, 1.5, .6), (0, .3, -.45), snowm(), seg=48); H, p = hunter(), crew(0); tl = empty((-.02, .25, 0)); br = mat('bras', '#e0a63a', .28, .6, emit=.06); tb = empty((0, 0, 1.18), tl); cyl(.05, .62, (0, .05, 0), br, .065, tb, (pi / 2, 0, 0)); cyl(.06, .05, (0, -.28, 0), mat('shbk', '#2a2e36', .6), parent=tb, rot=(pi / 2, 0, 0)); [tube([(0, 0, 1.14), (.24 * math.cos(a), .22 * math.sin(a), .12)], .016, mat('mst', '#b08a5a', .7), tl) for a in (.5, 2.6, 4.7)]; rd = empty((.0, -.42, .14)); box((.42, .22, .30), (0, 0, .15), mat('rad', '#a8482e', .5, coat=.3), parent=rd, bevel=.03); cyl(.09, .02, (-.08, -.11, .16), mat('spk', '#e8d8b0', .7), parent=rd, rot=(pi / 2, 0, 0)); cyl(.03, .03, (.12, -.12, .20), br, parent=rd, rot=(pi / 2, 0, 0)); tube([(.16, 0, .30), (.24, 0, .85)], .008, mat('tin', '#d8dde4', .2, .95), rd); W = [nosh(_torus(.12, .010, (0, 0, -9), mat('rngw', '#ffe27a', .4, emit=2), None, (pi / 2, 0, 0))) for _ in range(3)]; cam = Cam(34)
    def f(t, D):
        sw = .5 * math.sin(t * 1.3); tb.rotation_euler.z = sw * (1 - ease((t - 1.5) / .3)); put(H, -.52, .42, pi + .25, .14); put(p, .52, .42, pi - .2, .14); u = ease((t - 1.5) / .3); arm(H, 0, 1.5, .2, .4); arm(H, 1, lerp(1.9, 2.7, u), lerp(-.05, -.4 + .22 * math.sin(t * 9), u), lerp(1.9, .2, u)); arm(p, 0, lerp(.5, 2.7, u), lerp(.1, -.4 + .22 * math.sin(t * 9 + 1), u), .2); arm(p, 1, .8, -.1, 1.2); [(setattr(q['head'], 'rotation_euler', (0, .07 * math.sin(t * 4 + i), (.25, -.25)[i] * (1 - u))), blink_p(q, t, (.7 + .4 * i, 2.3 + .3 * i))) for i, q in enumerate((H, p))]
        for i, o in enumerate(W): v = (t * 1.1 + i / 3) % 1; o.location = (-.08, -.56, .30); s = .7 + 1.8 * v; o.scale = (s, s, 1 - v)
        cam.put(lerp((.2, -2.9, 1.45), (0, -2.7, 1.35), ease(t / D)), (.05, .6, 1.12), None, .004, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
