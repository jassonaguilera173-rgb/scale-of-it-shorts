"""Episode: A 12-Year-Old Dug a Sea Monster Out of a Cliff (Mary Anning, 1811).  Usage: python mary.py SHOT OUT_DIR [first] [last] [step] [--draft]
People face +Y at yaw 0 (pi = towards the camera). Cliff face at about y 1.6, looking +Y. The lightning strike is shown only from far away, with nobody in the picture."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from kit2 import surface, forest, water_mat
from penguin import paint, board
from bees import face_
from eiffel import tophat, flatcap
from tooth import glints, burst, gold, place, hnd, fill, coinp
from mathutils import Matrix
FPS = 24
SHOTS = {'dig': 2.35, 'bones': 1.5, 'long': 1.65, 'nobody': 2.4, 'mary': 3.35, 'tree': 3.15, 'lived': 1.05, 'chair': 2.15, 'broke': 1.7, 'hunt': 2.4, 'stone': 1.5, 'sell': 1.05, 'brother': 2.55, 'four': 1.35, 'rest': 2.6, 'swim': 2.2, 'giant': 2.25, 'sold': 2.5, 'nostop': 1.35, 'plesio': 2.15, 'ptero': 1.35, 'statue': 3.05, 'cta': 3.55}
FAST = {'dig', 'rest', 'tree', 'ptero', 'nostop', 'swim', 'giant', 'plesio'}
BONE, ROCK = '#f0e0b4', '#5f6b7c'
# ---------- cast ----------
def skirt(p, col, L=.62, r=.31): b = p['body']; M = mat('sk' + col, col, .85, sheen=.4, bump=.3, bump_scale=50); o = lathe([(.150, .06), (.172, .0), (r * .78, -L * .45), (r, -L), (r - .02, -L), (.14, .0)], M, parent=b, seg=40); o.scale = (1, .85, 1); return o
def mary(face='happy', s=.78):
    """Twelve, straw bonnet, green dress, hammer."""
    p = person(skin='#f2c8a8', hair='#5a3420', shirt='#3f8a5a', pants='#e8e0d0', shoes='#4a3424', style='long', face=face, scale=s, head=1.40); lids(p); stand(p); h, b = p['head'], p['body']; skirt(p, '#3f8a5a'); A = mat('apr', '#f6efe0', .9, sheen=.3); o = lathe([(.0, 0)] * 0 + [(.176, .0), (.252, -.28), (.300, -.50), (.296, -.50), (.17, .0)], A, parent=b, seg=40); o.scale = (.80, .90, 1); o.location.y = .020; S = mat('shw', '#c8503a', .9, sheen=.5); _torus(.135, .045, (0, -.01, .50), S, b).scale = (1.25, .95, 1.3); [tube([(q * .05, .10, .48), (q * .03, .128, .38), (q * .05, .125, .28)], .026, S, b, [1, .9, .5]) for q in (1, -1)]
    m = mat('strw', '#f0d48a', .8, bump=.7, bump_scale=60); ball((.198, .180, .190), (0, -.060, .210), m, h); br = _torus(.190, .030, (0, .03, .225), m, h, (pi / 2 - .22, 0, 0)); br.scale = (1.06, 1.08, 1.5); R = mat('rib', '#c8503a', .6); _torus(.186, .012, (0, -.035, .235), R, h, (pi / 2 - .22, 0, 0)); [tube([(q * .175, .03, .12), (q * .13, .09, .0), (q * .02, .11, -.03)], .010, R, h) for q in (1, -1)]; return p
def joe(face='happy', s=.86): p = person(skin='#f0c4a0', hair='#6a3e22', shirt='#8a6a48', pants='#4f5a6a', shoes='#3a2a1e', style='short', face=face, scale=s, head=1.34, collar='#f6efe0'); lids(p); stand(p); flatcap(p, '#6a7078'); return p
def gent(i, face='wow'): c = ('#2f3a5a', '#5a3a3a', '#3a4a3a')[i % 3]; p = person(skin=('#f0c6a4', '#e8b890', '#f2ccb0')[i % 3], hair=('#8a8a8a', '#3a2418', '#c8a060')[i % 3], shirt=c, pants='#d8ccb0', shoes='#1a1a1e', style='short', face=face, scale=1.04, head=1.28, stache=(None, '#3a2418', None)[i % 3], collar='#ffffff', glasses=i % 3 == 0); lids(p); stand(p); tophat(p, c, ('#c8a03a', '#d8282c', '#e8e0d0')[i % 3], .24); W = mat('tl' + c, c, .8, sheen=.4); [tube([(q * .07, -.10, .0), (q * .09, -.13, -.22), (q * .08, -.12, -.42)], .055, W, p['body'], [1, 1, .5]) for q in (1, -1)]; return p
def hammer(par=None, s=1.0): g = empty(parent=par); g.scale = (s,) * 3; cyl(.016, .36, (0, 0, .10), mat('hmw', '#a8743a', .6), parent=g); H = mat('hmh', '#6a727c', .3, .85); box((.15, .055, .055), (0, 0, .29), H, parent=g, bevel=.01); cyl(.026, .09, (-.11, 0, .29), H, .004, g, (0, -pi / 2, 0)); return g
def strike(p, t, f=2.2, i=1, ham=None):
    """Swing the hammer; returns 0..1 closeness to the hit."""
    q = (t * f) % 1; k = ease(q / .55) if q < .55 else 1 - ease((q - .55) / .16); arm(p, i, 1.0 + 1.5 * k, -.05, .25 + .7 * k)
    if ham: m = p['elbows'][i].matrix_world if not bpy.context.view_layer.update() else None; ham.matrix_world = Matrix.Translation(m @ Vector((0, .01, -.27))) @ (m.to_3x3().normalized().to_4x4()) @ Matrix.Rotation(-pi / 2, 4, 'X')
    return math.exp(-(((q - .71) % 1) * 9))
# ---------- fossils ----------
def skel(par=None, L=5.2):
    """Ichthyosaur skeleton lying along +x (snout at 0), relief towards -y. Returns group and (object, x) pairs for reveals."""
    g = empty(parent=par); M = mat('bone', BONE, .7, bump=.35, bump_scale=14, vary=.15, emit=.06); D = mat('sock', '#3a3228', .9); P = []; add = lambda o, x: (P.append((o, x)), o)[1]
    add(blob([((.10 + .11 * i, 0, .0), (.10, .050 + .004 * i, .032 + .007 * i)) for i in range(8)] + [((.98, 0, .06), (.22, .12, .19)), ((1.12, .0, .0), (.14, .11, .17))], .014, 4, 'skl'), .5).data.materials.append(M); P[-1][0].parent = g
    add(blob([((.12 + .11 * i, .01, -.085 - .004 * i), (.10, .040, .022 + .003 * i)) for i in range(9)] + [((1.10, .01, -.13), (.14, .07, .06))], .014, 4, 'jaw'), .5).data.materials.append(M); P[-1][0].parent = g
    add(ball((.155, .05, .155), (.94, -.085, .085), D, g, seg=28), .5); add(_torus(.118, .030, (.94, -.125, .085), M, g, (pi / 2, 0, 0)), .5); [add(box((.045, .03, .035), (.94 + .118 * math.cos(a), -.150, .085 + .118 * math.sin(a)), M, (0, -a, 0), g, .006), .5) for a in [i * pi / 7 for i in range(14)]]
    [add(cyl(.015, .065, (.10 + .052 * i, -.045, -.045), M, .003, g, (pi * (i % 2), 0, 0)), .5) for i in range(13)]
    yz = lambda x: -.02 + .16 * math.sin(pi * (x - 1.2) / 3.4) if x < 4.6 else -.02 - .75 * (x - 4.6) ** 1.15
    for i in range(46): x = 1.28 + (L - 1.28) * (i / 45) ** 1.02; r = .085 * (1 - .72 * (i / 45)) + .008; add(ball((r * .62, r * .9, r), (x, -.03, yz(x)), M, g, seg=16), x)
    for i in range(19): x = 1.45 + .125 * i; l = .55 * math.sin(pi * (i + 2.2) / 21.5) ** .8; z = yz(x); add(tube([(x, -.05, z - .03), (x + .05, -.12 - .10 * l, z - l * .35), (x + .14, -.12, z - l * .8), (x + .24, -.04, z - l)], .020, M, g, [1.1, 1, .9, .5]), x + .03)
    for i in range(20): x = 1.45 + .125 * i; z = yz(x); add(tube([(x, -.03, z + .05), (x + .05, -.03, z + .15)], .017, M, g, [1, .7]), x + .03)
    def paddle(x, z, a, n, s):
        for c in range(n):
            for k in range(4):
                u, v = c * .088 * s, (k - 1.5) * .070 * s * (1 - c / n * .75); q = (.040 - .0025 * c) * s; add(ball((q, .026, q * .85), (x + u * math.cos(a) - v * math.sin(a), -.10, z + u * math.sin(a) + v * math.cos(a)), M, g, seg=12), x)
    paddle(1.55, -.40, -1.15, 8, 1.0); paddle(3.55, -.28, -1.25, 6, .7); [add(tube([(4.62 + .06 * i, -.03, yz(4.62 + .06 * i) + .05), (4.80 + .05 * i, -.03, yz(4.62 + .06 * i) + .35 - .03 * i)], .012, M, g, [1, .5]), 4.7 + .06 * i) for i in range(7)]
    return g, P
def reveal(P, x, L=5.2): [setattr(o, 'hide_render', q > x) for o, q in P]
def ammon(par=None, loc=(0, 0, 0), r=.12, col='#d8a860', rot=(0, 0, 0)):
    """Ammonite, flat face towards -y."""
    g = empty(loc, par); g.rotation_euler = rot; M = mat('amm' + col, col, .35, bump=.4, bump_scale=30, coat=.5, vary=.2); pts = [(r * .92 * math.exp(-.105 * a) * math.cos(a), 0, r * .92 * math.exp(-.105 * a) * math.sin(a)) for a in np.linspace(0, 6 * pi, 90)]; tube(pts, r * .27, M, g, [math.exp(-.105 * a) for a in np.linspace(0, 6 * pi, 90)]); [tube([(r * (e * .92 - .25 * e) * math.cos(a), -r * .10 * e, r * (e * .92 - .25 * e) * math.sin(a)), (r * .92 * e * math.cos(a), -r * .285 * e, r * .92 * e * math.sin(a)), (r * 1.17 * e * math.cos(a), -r * .06, r * 1.17 * e * math.sin(a))], r * .028 * (.4 + e), M, g) for a in np.arange(0, 4 * pi, .26) for e in [math.exp(-.105 * a)]]; return g
# ---------- places ----------
def light(k='day'): c = dict(day=('#3a86d8', '#9ccdf2', '#f2f7fb'), gold=('#5a7fc8', '#ffc69a', '#ffe8c8'), grey=('#6f8aa8', '#b8c8d8', '#e8eef2'))[k]; sky(*c, .95); sun(dict(day=(.85, 0, .55), gold=(1.05, 0, .75), grey=(.7, 0, .4))[k], dict(day=4.3, gold=4.2, grey=2.4)[k], dict(day='#fff0d4', gold='#ffc488', grey='#f0f4ff')[k], .012 if k != 'grey' else .15)
def cliff(k='day', slab=True, sea=True):
    """Blue-grey layered cliff, shingle beach, sea off to the right."""
    light(k); A, B, S = rgb('#6c7a90')[:3], rgb('#a8a08c')[:3], rgb('#86b05a')[:3]
    n, m = 200, 130; X = np.linspace(-13, 5.2, n); Z = np.linspace(-.3, 9.2, m); V = []
    for z in Z:
        for x in X: fl = .42; s = z / fl; st = math.floor(s); w = _ss(.72, 1, s - st); y = 1.62 + .17 * (st + w) + .30 * noise.noise(Vector((x * .5, z * .3, 2))) * _ss(1.5, 4, abs(x) + max(0, z - 3.4)) + .05 * noise.noise(Vector((x * 2.4, z * 2.4, st))) + 5 * _ss(3.2, 5.2, x) ** 2; V.append((x, y if z < 8.9 else y + 2, z))
    me = bpy.data.meshes.new('clf'); me.from_pydata(V, [], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)]); o = bpy.data.objects.new('clf', me); bpy.context.collection.objects.link(o); paint(o, lambda c: _mix(_mix(A, B, .9 * (math.floor(c.z / .42 + .15 * noise.noise(Vector((c.x * .5, 0, c.z)))) % 2) * .8 + .5 * noise.noise(Vector((c.x * 2, c.z * 5, 1)))), S, _ss(8.0, 8.6, c.z + .5 * noise.noise(Vector((c.x, 0, 5))))), 'clfm', .92)
    nt = o.data.materials[0].node_tree; b = nt.nodes.new('ShaderNodeBump'); nn = nt.nodes.new('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value = 5; nn.inputs['Detail'].default_value = 7; b.inputs['Strength'].default_value = .5; nt.links.new(nn.outputs[0], b.inputs['Height']); nt.links.new(b.outputs[0], nt.nodes['Principled BSDF'].inputs['Normal'])
    beach(sea)
    if slab: box((6, .30, 3.0), (0, 1.72, 1.2), mat('slb', ROCK, .9, bump=.9, bump_scale=3, vary=.25), bevel=.1) if slab == 2 else None
    return o
def beach(sea=True):
    surface(lambda x, y: .05 * noise.noise(Vector((x * .8, y * .8, 1))) - .55 * _ss(3.0, 7.5, x), np.linspace(-14, 12, 130), np.linspace(-6, 30, 130), mat('bch', '#d8c49c', .95, bump=.7, bump_scale=9, vary=.3), 'bch'); R = random.Random(4); M = [mat('pb%d' % i, c, .8, bump=.5, bump_scale=6, vary=.2) for i, c in enumerate(('#8a94a0', '#a89c88', '#6a7484', '#c8bca4'))]; [ball((r, r * .8, r * .55), (x, y, r * .15), M[i % 4], seg=14, rot=(0, 0, R.uniform(0, 3))) for i in range(110) for x, y, r in [(R.uniform(-5, 3.6), R.uniform(-2.2, 6), R.choice((.04, .06, .09, .14)) * R.uniform(.7, 1.4))] if not (abs(x) < 1.3 and y < 1.1 and r > .07)]
    if sea: w, mp = water_mat('#2f88a8', 1.2, .5, .2, .12, 'sea'); box((120, 300, .02), (64.2, 100, -.18), w); box((400, 200, .02), (0, 190, -.22), w); F = mat('fom', '#ffffff', .8, emit=.2); [tube([(4.2 + .35 * math.sin(i * 1.3 + k) + k * .9, -4 + 1.5 * i, -.14) for i in range(20)], .05 - .012 * k, F).scale for k in range(3)]
def tilt(g, a=.62, at=(-1.75, 1.33, .55), s=.80): g.location = at; g.rotation_euler = (0, -a, 0); g.scale = (s,) * 3
def slabm(g): o = blob([((x, .22, -.05 + z), (.62, .20, .52)) for x in np.arange(0, 5.6, .45) for z in ((-.1,) if x < 1.2 or x > 4.5 else (-.25, .15))], .06, 6, 'slb'); o.data.materials.append(mat('slb', '#4f5a6c', .92, bump=.9, bump_scale=4, vary=.25)); o.parent = g; return o
def room(warm=True):
    """Small cottage by candlelight."""
    sky('#1a2238', '#2a3450', '#3a4460', .5); W = mat('ctw', '#d8c4a0', .95, bump=.5, bump_scale=4, vary=.15); box((6, .12, 3.4), (0, 1.7, 1.7), W); box((6, 6, .08), (0, -.6, -.04), mat('ctf', '#8a6644', .8, bump=.5, bump_scale=6, vary=.25)); B = mat('ctb', '#5a3c26', .8, bump=.5, bump_scale=8); [box((.14, .10, 3.4), (x, 1.62, 1.7), B) for x in (-1.55, 1.55)]; box((6, .12, .14), (0, 1.60, 2.55), B); box((.95, .06, .85), (.55, 1.62, 1.75), B); box((.82, .05, .72), (.55, 1.61, 1.75), mat('ngw', '#3a5a90', .1, coat=1, emit=.7)); box((.04, .06, .72), (.55, 1.59, 1.75), B); box((.82, .06, .04), (.55, 1.59, 1.75), B)
def candle(loc): x, y, z = loc; cyl(.030, .14, (x, y, z + .07), mat('wax', '#fff4d8', .5, emit=.25)); cyl(.07, .015, (x, y, z + .005), mat('pwt2', '#8a8a86', .4, .7)); f = ball((.016, .016, .038), (x, y, z + .18), mat('cfl2', '#ffb83a', .5, emit=14), seg=12); nosh(f); return pt((x, y - .1, z + .28), 26, '#ffb870', .12), f
def flick(L, t, e=26): l, f = L; k = 1 + .10 * math.sin(t * 17) + .07 * math.sin(t * 29); l.data.energy = e * k; f.scale = (1, 1, k)
def deep():
    """Warm ancient sea."""
    sky('#1ca0d0', '#2f9ad0', '#0f6aa8', .95); sun((.35, .2, 0), 3.4, '#e8fbff', .08); o = surface(lambda x, y: .5 * noise.noise(Vector((x * .25, y * .25, 3))) - 1.1, np.linspace(-22, 22, 110), np.linspace(-6, 40, 120), mat('dps', '#8ab8a8', .95, bump=.6, bump_scale=6), 'dps'); box((400, 200, .1), (0, 130, -1.3), mat('dpf', '#4a98b8', .95)); m = mat('bb3', '#e8fbff', .05, coat=1, emit=.5); R = random.Random(5); W = [mat('wd%d' % i, c, .7, sss=.2) for i, c in enumerate(('#3a9a5a', '#5ab06a', '#2f7a5a'))]; [tube([(x, y, -1.1), (x + .15, y, -.4), (x - .1, y, .3), (x + .12, y, .9 + h)], .06, W[i % 3], taper=[1, 1, .8, .3]) for i, (x, y, h) in enumerate([(s * R.uniform(1.6, 6), R.uniform(2, 10), R.uniform(-.5, .8)) for s in (1, -1) for _ in range(12)])]; [ammon(None, (x, y, z), .2, '#ff9a5a', (0, 0, .3)) for x, y, z in ((1.5, 3.5, 2.5), (-1.9, 4.5, 2.9))]
    fs = [(ball((.10, .03, .05), (0, 0, -9), mat('fsh', '#ffd03a', .3, coat=.8), seg=14), R.uniform(-3, 3), R.uniform(2, 5), R.uniform(-.2, 2.4)) for _ in range(16)]; return [(nosh(ball(R.uniform(.015, .045), (0, 0, -9), m, seg=10)), R.uniform(-1.8, 1.8), R.uniform(-.8, 3), R.uniform(0, 4), R.uniform(.4, .9)) for _ in range(30)], fs
def drift(A, t): B, F = A; [setattr(o, 'location', (x + .05 * math.sin(t * 3 + z * 4), y, -.8 + (z + v * t) % 4)) for o, x, y, z, v in B]; [setattr(o, 'location', ((x + .8 * t + 3) % 6 - 3, y, z + .08 * math.sin(t * 3 + x))) for o, x, y, z in F]
def ichthy(s=1.0):
    """Alive. Head towards +x; tail wags sideways."""
    g = empty(); g.scale = (s,) * 3; M = mat('ich', '#3f6f9a', .25, coat=.9, bump=.15, bump_scale=8); BL = mat('icb2', '#dcebf2', .3, coat=.8); o = blob([((.0 + .16 * i, 0, .02 * i), (.22, .05 + .30 * math.sin(pi * min(1, (i + 1.2) / 13)) ** .8, .06 + .36 * math.sin(pi * min(1, (i + 1.2) / 13)) ** .8)) for i in range(12)] + [((1.95, 0, .12), (.26, .20, .22))] + [((2.15 + .10 * i, 0, .07 - .006 * i), (.11, .085 - .008 * i, .075 - .008 * i)) for i in range(8)], .035, 6, 'icb'); o.parent = g; paint(o, lambda c: _mix(rgb('#dcebf2')[:3], rgb('#3a6a9a')[:3], _ss(-.10, .08, c.z + .04 * noise.noise(Vector((c.x * 5, c.y * 5, 1))))), 'icm', .25)
    tl = empty((.05, 0, .0), g); tl2 = empty((-.35, 0, 0), tl); o = blob([((-.12 * i, 0, -.01 * i), (.14, .09 - .012 * i, .13 - .02 * i)) for i in range(5)], .025, 5, 'itl'); o.data.materials.append(M); o.parent = tl; [ball((.10, .022, .34), (-.22, 0, q * .24), M, tl2, (0, q * .62, 0), 24) for q in (1, -1)]; ball((.20, .03, .20), (1.05, 0, .48), M, g, (0, -.5, 0), 24); pd = []
    for q in (1, -1):
        a = empty((1.45, q * .26, -.12), g); ball((.13, .34, .030), (-.06, q * .24, -.04), M, a, (0, 0, q * .5), 24); pd.append((a, q)); b = empty((.45, q * .18, -.12), g); ball((.07, .18, .022), (-.04, q * .12, -.02), M, b, (0, 0, q * .6), 20); pd.append((b, q)); e = empty((1.98, q * .175, .17), g); ball((.115, .050, .115), (0, 0, 0), mat('iey', '#fff2b8', .1, coat=1), e, seg=26); ball((.066, .030, .070), (.012, q * .036, 0), mat('bek', '#0a0a0e', .05, coat=1), e, seg=20); ball(.018, (.035, q * .066, .035), mat('bes', '#ffffff', .2, emit=5), e, seg=10)
        tube([(1.95, q * .175, .0), (2.25, q * .085, .025), (2.70, q * .045, .01)], .008, mat('imo', '#1a2a3a', .6), g); [cyl(.012, .035, (2.25 + .06 * i, q * .075 - q * .0035 * i, .015), BL, .002, g, (pi, 0, 0)) for i in range(7)]
    return dict(g=g, t=tl, t2=tl2, p=pd)
def swim(c, t, f=6): c['t'].rotation_euler.z = .30 * math.sin(t * f); c['t2'].rotation_euler.z = .55 * math.sin(t * f - .9); [setattr(a, 'rotation_euler', (q * .25 * math.sin(t * f * .5), 0, 0)) for a, q in c['p']]
# ---------- shots ----------
def pop_dust(D, c, t, hits):
    for i, o in enumerate(D): h = [x for x in hits if x <= t]; u = t - h[-1] if h else 9; a = i * 2.4; o.location = (c[0] + .32 * math.cos(a) * ease(u / .4), c[1] - .15 * ease(u / .4), c[2] + .28 * math.sin(a) * ease(u / .4) + .05) if u < .45 else (0, 0, -9); o.scale = (.09 * max(.01, math.sin(pi * min(1, u / .45))),) * 3
def dust(n=8): M = soft('#d8d0c0', .6, .3); return [nosh(ball(1, (0, 0, -9), M, seg=14)) for _ in range(n)]
def s_dig():
    """Hook: that is an eye."""
    cliff(); g, P = skel(); tilt(g, .16, (-.95, 1.20, 1.02), .98); slabm(g); reveal(P, 2.6); p = mary('wow'); H = hammer(); D = dust(); CH = [ball(R_, (0, 0, -9), mat('chp', ROCK, .9), seg=8) for R_ in (.03, .02, .035, .025, .02, .03)]; fill((0, .6, 1.1), 110, -3.4, 2); cam = Cam(36)
    def f(t, D_):
        place(p, .62, .62, .42); k = strike(p, t, 2.0, 1, H); arm(p, 0, 1.35, -.1, .2); p['head'].rotation_euler = (.05 - .1 * k, 0, 0); bpy.context.view_layer.update(); hits = [.355 + .5 * i for i in range(6)]; pop_dust(D, (.28, 1.0, 1.42), t, hits); h = [x for x in hits if x <= t]; u = t - h[-1] if h else 9
        for i, o in enumerate(CH): a = i * 1.1; o.location = (.28 + .9 * math.cos(a) * u, 1.0 - .9 * u, 1.42 + 1.1 * abs(math.sin(a)) * u + .6 * u - 4.5 * u * u) if u < .45 else (0, 0, -9)
        if t > 1.5: y = ease((t - 1.5) / .2); p['root'].rotation_euler.z = .42 + (pi - .5) * y; p['head'].rotation_euler = (.05, 0, 0)
        blink_p(p, t, (.6, 1.9)); cam.put(lerp((-.05, -3.4, 1.35), (.08, -3.9, 1.35), ease(t / D_)), lerp((.10, 1, 1.18), (.12, 1, 1.22), ease(t / D_)), None, .006 + .012 * k, t)
    return f
def s_bones():
    """Along the spine."""
    cliff('gold'); g, P = skel(); tilt(g, .16, (-.95, 1.20, 1.02), .98); slabm(g); L = pt((0, 0, 1.6), 60, '#ffe0b0', .3); cam = Cam(44)
    def f(t, D): x = lerp(-.1, 3.5, ease(t / D)); z = 1.02 + .16 * x + .2; L.location = (x - .4, -.2, z + .5); cam.put((x - .35, -1.05, z + .25), (x + .10, 1.2, z - .10), None, .006, t)
    return f
def s_long():
    """Seventeen feet."""
    cliff(); g, P = skel(); tilt(g, .92, (-1.35, 1.12, .85), .90); slabm(g); p = mary('happy'); place(p, .62, .25, pi - .3); M = mat('dim', '#ffffff', .5, emit=1.2); d = empty((0, 0, 0), g); ln = box((1, .012, .024), (.5, 0, 0), M, parent=d); d.location = (0, -.35, .62); en = [box((.024, .012, .20), (x, -.35, .62), M, parent=g) for x in (0, 5.2)]; tt = text('17 FEET', .34, (2.5, -.37, .86), M, (pi / 2, 0, 0), g, .012); fill((0, 0, 1.6), 150, -4.4, 2.6); cam = Cam(34)
    def f(t, D): k = ease(t / .6); d.scale = (max(.001, 5.2 * k), 1, 1); en[1].scale = (max(.001, ease((t - .5) / .1)),) * 3; tt.scale = (max(.001, ease((t - .5) / .15) * (1 + .3 * math.exp(-max(0, t - .65) * 9))),) * 3; arm(p, 0, .15, .1, .2); arm(p, 0, 2.2, -.55, .1); p['head'].rotation_euler = (.22, 0, -.1); blink_p(p, t, (.8,)); cam.put(lerp((.2, -5.9, 1.7), (.1, -6.2, 1.9), ease(t / D)), (.12, 1, 2.12), None, .006, t)
    return f
def s_nobody():
    """Experts."""
    cliff('grey'); g, P = skel(); tilt(g, .10, (-1.05, 1.15, 1.35), .98); slabm(g); G = [gent(i, ('wow', 'sad', 'wow')[i]) for i in range(3)]; [place(q, x, y, a) for q, x, y, a in zip(G, (-.78, .02, .80), (.15, -.10, .15), (pi - .2, pi, pi + .2))]; Q = [text('?', .34, (0, 0, -9), mat('qm', '#ffdc3a', .4, emit=1.3), (pi / 2, 0, 0), None, .02) for _ in range(3)]; mg = empty(); _torus(.10, .014, (0, 0, 0), gold(), mg, (pi / 2, 0, 0)); cyl(.012, .16, (0, 0, -.19), mat('hmw', '#a8743a', .6), parent=mg); fill((0, 0, 1.3), 110, -3.6, 2); cam = Cam(38)
    def f(t, D):
        for i, (q, o) in enumerate(zip(G, Q)): w = t * 5 + i * 2; arm(q, 1 if i != 2 else 0, 2.35, -.12 + .05 * math.sin(w * 2), 1.15) if i != 1 else arm(q, 1, 1.25, -.10, 1.55); q['head'].rotation_euler = (0, .12 * math.sin(t * 2.2 + i * 2), .35 * math.sin(t * 1.8 + i * 2)); blink_p(q, t, (.5 + .3 * i, 1.7)); k = ease((t - .55 - .25 * i) / .15); x, y, z = q['root'].location; o.location = (x + .0, y - .1, 2.22 + .03 * math.sin(t * 4 + i)); o.scale = (max(.001, k),) * 3; o.rotation_euler.y = .15 * math.sin(t * 3 + i)
        mg.location = hnd(G[1], 1) + Vector((.02, -.05, .22)); cam.put(lerp((.2, -4.9, 1.5), (.0, -4.3, 1.55), ease(t / D)), (.0, 0, 1.42), None, .006, t)
    return f
def s_mary():
    """Never ordinary."""
    cliff('gold'); p = mary('happy', .82); H = hammer(None, 1.1); bk = empty(); lathe([(.0, 0), (.13, 0), (.17, .16), (.16, .16), (.12, .01), (0, .01)], mat('bkt2', '#b8864a', .9, bump=.9, bump_scale=50), parent=bk); tube([(-.16, 0, .15), (-.10, 0, .30), (.10, 0, .30), (.16, 0, .15)], .010, mat('bkt2', '#b8864a', .9, bump=.9, bump_scale=50), bk); ammon(bk, (.03, -.02, .17), .08, '#d8a860', (.5, .3, .2)); ammon(bk, (-.06, .03, .17), .06, '#a8b0c0', (.8, .1, -.4)); gl = []; W = mat('gul', '#ffffff', .6)
    for i in range(3): b = empty(); ball((.14, .05, .045), (0, 0, 0), W, b, seg=14); w = [empty((0, q * .03, .01), b) for q in (1, -1)]; [ball((.06, .22, .010), (-.02, q * .2, 0), W, a, seg=14) for a, q in zip(w, (1, -1))]; gl.append((b, w))
    fill((0, 0, 1.1), 100, -3.4, 1.8); cam = Cam(38)
    def f(t, D):
        k = ease((t - .0) / 1.0); place(p, lerp(.9, .0, k), .2, pi + lerp(-1.1, 0, ease((t - .75) / .3)), 0); dz = walk(p, t, 2.0, .5 * (1 - ease((t - .9) / .2)), False); p['root'].location.z = dz * (t < 1); arm(p, 1, 2.55, -.40, .15); arm(p, 0, .15, .18, .3); h = hnd(p, 1); H.location = h + Vector((.0, -.02, .0)); H.rotation_euler = (.1, .25, 0); bk.location = hnd(p, 0) + Vector((.02, 0, -.32)); bk.rotation_euler.y = .08 * math.sin(t * 5); p['head'].rotation_euler = (.03, -.10 * ease((t - 1.5) / .3), 0); blink_p(p, t, (.6, 1.6, 2.7))
        for i, (b, w) in enumerate(gl): b.location = (-3 + 1.1 * t + 1.3 * i, 7 + i, 4.6 + .5 * i + .1 * math.sin(t * 2 + i)); [setattr(a, 'rotation_euler', (q * .5 * math.sin(t * 7 + i), 0, 0)) for a, q in zip(w, (1, -1))]
        cam.put(lerp((.35, -4.6, 1.0), (.0, -3.2, 1.15), ease(t / D)), (.04, .2, .98), None, .006, t)
    return f
def s_tree():
    """A tree on a hill, far away, and one bolt. Nobody in the picture."""
    sky('#2a3350', '#4a5474', '#7a8098', .8); sun((.8, 0, .6), .9, '#b8c8f0', .1); surface(lambda x, y: 1.1 * math.exp(-((x - .2) ** 2 + (y - 9) ** 2) / 26) + .05 * noise.noise(Vector((x, y, 1))) - .2, np.linspace(-20, 20, 130), np.linspace(-5, 40, 130), mat('hl', '#4f7a4a', .95, bump=.8, bump_scale=3, vary=.3), 'hl'); box((300, 200, .1), (0, 130, -.25), mat('hf', '#48704a', .95)); tr = tree((.2, 9, .75), 4.6, None, 5, '#4a7a3a'); M = mat('dcl', '#4a5268', 1.0, sss=.3); C = [cloud((-6 + 3.1 * i, 15 + (i % 2) * 3, 8.2 + .5 * (i % 3)), 3.4, M, i) for i in range(5)]; R = random.Random(3); BM = mat('blt', '#e8f0ff', .5, emit=30); pts = [(.2 + R.uniform(-.35, .35) * (1 - i / 9) - .0, 8.9, 8.4 - .43 * i) for i in range(10)]; bolt = [tube(pts, .05, BM), tube([pts[3], (pts[3][0] + .6, 8.9, pts[3][2] - .5), (pts[3][0] + .8, 8.9, pts[3][2] - 1.1)], .028, BM), tube([pts[5], (pts[5][0] - .5, 8.9, pts[5][2] - .4), (pts[5][0] - .9, 8.9, pts[5][2] - .8)], .024, BM)]; L = pt((.2, 7.2, 6), 0, '#cfe0ff', 1.0); rm = mat('rnn', '#c8d8f0', .3, emit=.5); RN = [(nosh(ball((.006, .006, .10), (0, 0, -9), rm, seg=6)), R.uniform(-2.5, 2.5), R.uniform(-1, 5), R.uniform(0, 5)) for _ in range(90)]; cam = Cam(40)
    def f(t, D):
        fl = max(math.exp(-max(0, t - 1.32) * 9) * (t >= 1.32), .7 * math.exp(-max(0, t - 1.58) * 10) * (t >= 1.58)); [setattr(o, 'hide_render', fl < .12) for o in bolt]; L.data.energy = 9000 * fl; bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = .8 + 1.3 * fl; [setattr(o.location, 'x', -6 + 3.1 * i + .25 * t) for i, o in enumerate(C)]; tr.rotation_euler = (0, .02 * math.sin(t * 4) + .03 * fl * math.sin(t * 50), 0); [setattr(o, 'location', (x, y, (z - 7 * t) % 5)) for o, x, y, z in RN]; cam.put(lerp((.0, -4.4, 1.4), (.1, -3.2, 1.5), ease(t / D)), (.2, 9, 3.6), None, .008 + .05 * fl, t)
    return f
def s_lived():
    """Safe, by candlelight."""
    room(); cr = empty((0, .5, 0)); W = mat('crd', '#a06a3a', .6, bump=.4, bump_scale=8); [box((1.10, .04, .30), (0, q * .24, .42), W, (q * -.15, 0, 0), cr, .015) for q in (1, -1)]; [box((.04, .50, .36), (q * .55, 0, .44), W, (0, q * .12, 0), cr, .015) for q in (1, -1)]; box((1.06, .44, .04), (0, 0, .30), W, parent=cr); [box((1.12, .045, .03), (0, q * .265, .565), mat('ctb', '#5a3c26', .8, bump=.5, bump_scale=8), parent=cr, bevel=.01) for q in (1, -1)]; [tube([(x, -.34, .10), (x, 0, .02), (x, .34, .10)], .03, W, cr) for x in (-.36, .36)]; [box((.05, .30, .16), (x, 0, .20), W, parent=cr) for x in (-.36, .36)]; B = blob([((x, -.05, .60), (.16, .17, .10)) for x in (-.05, .12, .3)], .025, 4, 'bbl'); B.data.materials.append(mat('bbk', '#f6efe0', .95, sheen=.6, bump=.4, bump_scale=14)); B.parent = cr; h = empty((-.30, -.06, .68), cr); h.rotation_euler = (-.25, 0, .1); ball((.165, .15, .155), (0, 0, 0), mat('bsk', '#f4ccb0', .5, sss=.3), h); pu, ey = face_(h, .155, .0); ball((.175, .15, .165), (0, .035, .025), mat('bcp', '#fff6e4', .9, sheen=.5), h); [ball((.022, .010, .016), (q * .095, -.125, -.03), mat('cheek', '#e2806a', .8), h, seg=12) for q in (1, -1)]; box((.5, .4, .7), (.95, 1.1, .35), mat('ctb', '#5a3c26', .8, bump=.5, bump_scale=8), bevel=.02); L = candle((.95, .95, .70)); fill((0, .2, .7), 60, -2.6, 1.4, '#ffdcb0'); ha = ball((.035, .03, .035), (-.08, -.2, .70), mat('bsk', '#f4ccb0', .5, sss=.3), cr, seg=14); cam = Cam(42)
    def f(t, D): flick(L, t); k = ease((t - .12) / .2); [setattr(e, 'scale', (1, 1, max(.08, k))) for e in ey]; cr.rotation_euler.y = .05 * math.sin(t * 3.5); ha.location.z = .70 + .05 * k + .03 * math.sin(t * 9); cam.put(lerp((-.1, -2.5, 1.25), (-.12, -2.1, 1.15), ease(t / D)), (-.05, .4, .70), None, .004, t)
    return f
def chair(loc, yaw=0): g = empty(loc); g.rotation_euler.z = yaw; W = mat('chw', '#7a5232', .7, bump=.4, bump_scale=9); box((.50, .48, .05), (0, 0, .48), W, parent=g, bevel=.015); [box((.05, .05, .48), (x, y, .24), W, parent=g, bevel=.01) for x in (-.21, .21) for y in (-.2, .2)]; [box((.05, .05, .62), (x, .21, .80), W, parent=g, bevel=.01) for x in (-.21, .21)]; [box((.44, .03, .08), (0, .21, z), W, parent=g, bevel=.01) for z in (.72, .88, 1.04)]; return g
def s_chair():
    """Dad's chair."""
    room(); chair((.32, .75, 0), -.35); hp = dict(head=empty((.32, .70, .22))); K = mat('fc#3a4a6a', '#3a4a6a', .9, bump=.4, bump_scale=70); cyl(.13, .10, (.32, .72, .56), K, .12); cyl(.21, .014, (.32, .72, .512), K); cyl(.133, .03, (.32, .72, .53), mat('hb', '#1a1a22', .7)); p = mary('sad'); place(p, -.48, .45, pi - .25); q = joe('sad'); place(q, -.98, .75, pi - .4); box((.5, .4, .7), (1.15, 1.2, .35), mat('ctb', '#5a3c26', .8, bump=.5, bump_scale=8), bevel=.02); L = candle((1.15, 1.1, .70)); fill((0, .4, .9), 75, -3.0, 1.6, '#ffdcb0'); cam = Cam(40)
    def f(t, D): flick(L, t, 34); p['head'].rotation_euler = (-.12, 0, .55 * ease((t - .2) / .4)); q['head'].rotation_euler = (-.16, 0, .35); [arm(p, i, .45, -.18, .9) for i in (0, 1)]; blink_p(p, t, (.9, 1.8)); blink_p(q, t, (.5, 1.5)); cam.put(lerp((-.1, -3.6, 1.25), (-.15, -3.1, 1.15), ease(t / D)), (-.15, .5, .85), None, .004, t)
    return f
def s_broke():
    """One coin."""
    room(); W = mat('tbl', '#8a5c36', .6, bump=.4, bump_scale=8, vary=.2); box((1.5, .8, .06), (0, .4, .74), W, bevel=.02); [box((.07, .07, .72), (x, y, .36), W) for x in (-.66, .66) for y in (.1, .7)]; p = mary('sad'); place(p, .0, .98, pi, .10); J = mat('jar', '#c8703a', .4, coat=.5); j = empty((-.02, .28, .86)); lathe([(0, 0), (.085, 0), (.11, .10), (.07, .17), (.08, .20), (.06, .20), (.05, .16), (.09, .09), (.06, .01), (0, .01)], J, (0, 0, -.09), j); cn = coinp(.085); BW = lathe([(0, 0), (.06, 0), (.13, .06), (.12, .06), (.05, .012), (0, .012)], mat('bwl2', '#e8e0cc', .5), (-.46, .30, .77)); L = candle((.50, .45, .77)); fill((0, .3, .9), 70, -2.8, 1.5, '#ffdcb0'); ds = dust(4); cam = Cam(44)
    def f(t, D):
        flick(L, t, 30); k = ease((t - .1) / .3); j.rotation_euler = (0, 2.5 * k, 0); j.location.z = .87 + .16 * k + .02 * math.sin(t * 30) * (k >= 1) * (t < .9); h = Vector((.06, .26, .98)); u = max(0, t - .65); q = min(1, u / .22); cn.location = (.10 + .14 * ease(u / .5), .22, max(.80, .98 - .2 * q) + .03 * abs(math.sin(u * 16)) * math.exp(-u * 4)); cn.rotation_euler = (1.45 * ease((u - .2) / .4), 0, 9 * u * math.exp(-u * 1.5)); cn.scale = (.085 * (u > 0) + .0001,) * 3; arm(p, 0, 1.25, -.25, .4); arm(p, 1, .8, .0, .9); p['head'].rotation_euler = (-.30, 0, .05); blink_p(p, t, (.5, 1.25)); cam.put(lerp((.05, -2.6, 1.5), (.05, -2.2, 1.4), ease(t / D)), (.03, .5, .96), None, .004, t)
    return f
def s_hunt():
    """Two kids and a basket."""
    cliff(); p, q = mary('happy'), joe('happy'); H = hammer(); bk = empty(); lathe([(.0, 0), (.13, 0), (.17, .16), (.16, .16), (.12, .01), (0, .01)], mat('bkt2', '#b8864a', .9, bump=.9, bump_scale=50), parent=bk); tube([(-.16, 0, .15), (-.10, 0, .30), (.10, 0, .30), (.16, 0, .15)], .010, mat('bkt2', '#b8864a', .9, bump=.9, bump_scale=50), bk); am = ammon(None, (.10, -.25, .04), .13, '#d8a860', (-1.2, 0, 0)); G = glints(8); fill((0, 0, 1.0), 100, -3.6, 2); cam = Cam(36)
    def f(t, D):
        x = lerp(-1.7, -.05, min(1, t / 1.35)); m = t < 1.35; place(p, x - .05, .05, pi + 1.15 * (1 - .6 * ease((t - 1.35) / .2)), walk(p, t, 2.0, .5, False) if m else 0); m or stand(p); place(q, x - .75, .55, pi + 1.0, walk(q, t + .2, 2.0, .5) if m else 0); m or stand(q); k = ease((t - 1.4) / .3); p['body'].rotation_euler.x = -.45 * k; p['head'].rotation_euler = (-.12 * k, 0, 0); arm(p, 1, .25 + .5 * k, .05, .2); arm(p, 0, .25 + .95 * k, .1, .1); H.location = hnd(p, 1) + Vector((0, 0, -.05)); H.rotation_euler = (.0, 1.9, 0); bk.location = hnd(q, 1) + Vector((.0, -.02, -.32)); burst(G, (.10, -.3, .1), t, 1.55, .3, .6); blink_p(p, t, (.5, 1.9)); blink_p(q, t, (.9, 2.1)); cam.put(lerp((.3, -4.7, 1.2), (-.1, -4.2, 1.0), ease(t / D)), (-.18, .2, .88), None, .006, t)
    return f
def s_stone():
    """Tap. Tap. Crack."""
    light(); beach(False); N = mat('ndl', '#7a8494', .85, bump=.8, bump_scale=8, vary=.2); rk = empty((0, 0, .17)); hv = []
    for q in (1, -1): a = empty(parent=rk); o = blob([((q * .02, .0 + (.055 if q > 0 else -.055), .0), (.24, .07, .18))], .02, 2, 'ndh'); o.data.materials.append(N); o.parent = a; hv.append(a)
    am = ammon(rk, (0, -.035, .01), .135, '#e0a84a'); H = hammer(None, 1.3); G = glints(18); fill((0, 0, .3), 30, -1.8, 1.0); cam = Cam(44)
    def f(t, D): u = max(0, t - .62); hv[1].location = (0, -.28 * ease(u / .35), -.06 * ease(u / .35)); hv[1].rotation_euler.x = 1.35 * ease(u / .35); q = (t / .31) % 1 if t < .62 else 0; z = .22 * math.sin(pi * q) if t < .62 else .6 * ease(u / .3); H.location = (.28 + .5 * ease(u / .4), -.02, .33 + z); H.rotation_euler = (0, -1.25 + .5 * (z / .22 if t < .62 else 1), 0); am.rotation_euler.y = .1 * math.sin(t * 2); burst(G, (0, -.05, .2), t, .64, .35, .6); cam.put(lerp((.05, -1.35, .62), (.0, -1.0, .45), ease(t / D)), (.0, 0, .18), None, .004 + .03 * math.exp(-u * 9) * (u > 0), t)
    return f
def s_sell():
    """Curiosities."""
    cliff('day'); W = mat('tbl', '#8a5c36', .6, bump=.4, bump_scale=8, vary=.2); box((1.15, .5, .05), (-.12, -.15, .62), W, bevel=.015); [box((.05, .05, .6), (x, y, .3), W) for x in (-.62, .38) for y in (-.35, .05)]; [ammon(None, (x, -.18, .645 + r), r, c, (-.2, 0, .1)) for x, r, c in ((-.55, .09, '#d8a860'), (-.33, .07, '#a8b0c0'), (-.12, .10, '#c87a4a'))]; board([('CURIOSITIES', 1.0)], (.86, .17), (-.12, -.42, .42), '#f6efe0', 0, .10, '#5a3a22', '#8a5c36'); p = mary('happy'); place(p, -.38, .28, pi + .35); g = gent(1, 'happy'); place(g, .78, .10, pi - .9); c = coinp(.09); G = glints(10); fill((0, 0, 1.1), 90, -3.2, 1.8); cam = Cam(40)
    def f(t, D): k = ease(t / .4); arm(g, 1, 1.35, .0, .15); arm(p, 0, 1.15 * k, -.1, .1); h = lerp(hnd(g, 1), hnd(p, 0), k); c.location = Vector(h) + Vector((0, -.05, .04 + .2 * math.sin(pi * k))); c.rotation_euler.z = 8 * t; burst(G, (.05, -.05, 1.0), t, .42, .3, .5); blink_p(p, t, (.7,)); cam.put(lerp((.15, -3.9, 1.3), (.1, -3.6, 1.25), t / D), (.10, 0, 1.0), None, .005, t)
    return f
def s_brother():
    """Joseph finds a face."""
    cliff(); g, P = skel(); tilt(g, .06, (-.95, 1.16, .92), 1.0); o = slabm(g); reveal(P, .6); q = joe('wow'); H = hammer(); H.location = (.25, .1, .05); H.rotation_euler = (0, 1.5, .4); D = dust(); bl = empty((0, 0, 0), g); BR = [ball((.34, .10, .24), (.15 + .24 * i, -.10, (.05, -.08, .08, -.02, .06)[i]), mat('slb', '#4f5a6c', .92, bump=.9, bump_scale=4, vary=.25), g, seg=20) for i in range(5)]; G = glints(14); fill((0, .5, 1.1), 110, -3.4, 2); cam = Cam(38)
    def f(t, D_):
        u = max(0, t - .55)
        for i, b in enumerate(BR): v = max(0, u - .07 * i); b.location = (.15 + .24 * i, -.10 - .9 * v, (.05, -.08, .08, -.02, .06)[i] - 4.5 * v * v); b.rotation_euler = (4 * v, 2 * v, 0); b.hide_render = v > .6
        place(q, .62, .55, .55 if t < 1.1 else lerp(.55, pi - .2, ease((t - 1.1) / .25))); [arm(q, i, 1.45 - .2 * ease(u / .2), .0, .15) for i in (0, 1)] if t < 1.1 else [arm(q, 0, 2.3, -.15, .9), arm(q, 1, 1.5, .55, .1)]; pop_dust(D, (-.35, .95, .95), t, [.56, .85]); burst(G, (-.05, .9, 1.05), t, .9, .5, .7); blink_p(q, t, (1.3, 2.1)); cam.put(lerp((.25, -3.9, 1.15), (-.05, -3.2, 1.1), ease(t / D_)), lerp((.25, 1, 1.0), (.0, 1, 1.02), ease(t / D_)), None, .006 + .03 * math.exp(-u * 6) * (u > 0), t)
    return f
def s_four():
    """Four feet, almost a whole Mary."""
    cliff(); g, P = skel(); tilt(g, .0, (-.70, 1.10, .95), 1.0); slabm(g); reveal(P, .6); M = mat('dim', '#ffffff', .5, emit=1.2); d = empty((0, -.30, .45), g); box((1, .012, .020), (.5, 0, 0), M, parent=d); en = [box((.020, .012, .14), (x, -.30, .45), M, parent=g) for x in (0, 1.25)]; tt = text('4 FEET', .22, (.62, -.32, .62), M, (pi / 2, 0, 0), g, .010); fill((0, .5, 1.1), 90, -3.0, 1.8); p = mary('wow'); place(p, .92, .45, pi - .5); cam = Cam(42)
    def f(t, D): k = ease(t / .45); d.scale = (max(.001, 1.25 * k), 1, 1); en[1].scale = (max(.001, ease((t - .38) / .1)),) * 3; tt.scale = (max(.001, ease((t - .35) / .15) * (1 + .3 * math.exp(-max(0, t - .5) * 9))),) * 3; [arm(p, i, .9, -.1, 1.9) for i in (0, 1)]; p['head'].rotation_euler = (0, 0, .5 * (1 - ease((t - .6) / .2)) * -1); blink_p(p, t, (.9,)); cam.put(lerp((.28, -3.5, 1.25), (.25, -3.1, 1.2), ease(t / D)), (.26, 1, 1.12), None, .005, t)
    return f
def s_rest():
    """Month after month."""
    cliff('gold'); g, P = skel(); tilt(g, .92, (-1.35, 1.12, .85), .90); slabm(g); p = mary('happy'); H = hammer(); D = dust(); ld = mat('ldr', '#b8864a', .7); fill((0, 0, 1.6), 150, -4.4, 2.6); S = bpy.context.scene; cam = Cam(36); [tube([(x - .2, .55, 0), (x + 1.55, .85, 3.3)], .03, ld) for x in (.35, .75)]; [tube([(.35 - .2 + 1.75 * k, .55 + .3 * k, 3.3 * k), (.75 - .2 + 1.75 * k, .55 + .3 * k, 3.3 * k)], .022, ld) for k in np.arange(.06, 1, .085)]
    def f(t, D_):
        k = min(1, max(0, (t - .15) / 2.1)); x = lerp(1.2, 5.25, k); reveal(P, x); u = lerp(.0, .62, k); place(p, .28 + 1.75 * u, .32 + .3 * u, .25, 3.3 * u + .06); [(setattr(p['legs'][i], 'rotation_euler', (.35 + .35 * math.sin(t * 9 + i * pi), 0, 0)), setattr(p['knees'][i], 'rotation_euler', (-.6 - .3 * math.sin(t * 9 + i * pi), 0, 0))) for i in (0, 1)]; strike(p, t, 3.2, 1, H); arm(p, 0, 1.8, 0, .2); w = g.matrix_world @ Vector((x, -.15, 0)); pop_dust(D, (w.x, w.y, w.z), t, [.15 + .31 * i for i in range(8)]); cam.put(lerp((-.2, -4.6, 1.4), (.1, -6.0, 1.9), ease(t / D_)), lerp((-.1, 1, 1.5), (.12, 1, 2.10), ease(t / D_)), None, .010, t)
    return f
def s_swim():
    """One ichthyosaur, in working order."""
    A = deep(); c = ichthy(.95); L = pt((0, -2, 2), 120, '#e0f8ff', .8); cam = Cam(34)
    def f(t, D): drift(A, t); swim(c, t); k = ease(t / D); c['g'].location = lerp((-3.6, 3.2, 1.3), (-.75, .2, .75), ease(t / 1.9)); c['g'].rotation_euler = (.10 * math.sin(t * 2), .08, -.45 + .05 * math.sin(t * 6)); cam.put(lerp((.6, -3.6, 1.0), (.35, -3.9, .95), k), (.05, 0, .95), None, .010, t)
    return f
def s_giant():
    """Next to a person, for scale."""
    A = deep(); c = ichthy(1.28); g = person(skin='#c98a62', hair='#1a1210', shirt='#ff7a2a', pants='#22242c', shoes='#ffd02a', style='short', face='wow', scale=.80, head=1.3); lids(g); stand(g); gl = mat('mskg', '#bfe8ff', .05, coat=1); gl.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .35; ball((.12, .05, .075), (0, .165, .16), gl, g['head']); _torus(.10, .014, (0, .175, .16), mat('msk', '#ffd02a', .4), g['head'], (pi / 2, 0, 0)).scale = (1.2, .8, 1); tube([(.14, .10, .08), (.19, .05, .2), (.18, .0, .40)], .018, mat('msk', '#ffd02a', .4), g['head']); pt((0, -2.5, 2.4), 150, '#e0f8ff', .8); cam = Cam(30)
    def f(t, D): drift(A, t); swim(c, t, 5); c['g'].location = lerp((-1.95, 1.1, 1.55), (-1.45, .9, 1.5), t / D); c['g'].rotation_euler = (.05 * math.sin(t * 2), .05, -.30); place(g, .42, -.35, pi, -.45 + .04 * math.sin(t * 3)); [setattr(g['legs'][i], 'rotation_euler', (.3 * math.sin(t * 7 + i * pi), 0, 0)) for i in (0, 1)]; k = ease((t - .5) / .3); arm(g, 1, .5 + .9 * k, .6, .3); arm(g, 0, .6, .7 + .1 * math.sin(t * 6), .3); g['head'].rotation_euler = (.25, 0, .5 * (1 - ease((t - 1.3) / .2))); blink_p(g, t, (1.0, 1.9)); cam.put(lerp((.2, -4.9, .9), (.0, -5.4, .95), ease(t / D)), (.0, 0, 1.10), None, .010, t)
    return f
def s_sold():
    """Twenty-three pounds."""
    light(); box((120, 120, .1), (0, 40, -.05), mat('cob', '#a8a094', .9, bump=1.0, bump_scale=5, vary=.3)); g = empty(); [house((x, 9, 0), w, r, g, seed=i) for i, (x, w, r) in enumerate(((-4.4, '#f0e4d0', '#6a5a5a'), (4.2, '#e8c8b0', '#5a6a7a')))]; W = mat('crt', '#b8864a', .7, bump=.4, bump_scale=7, vary=.2); cr = empty((0, 1.5, .0)); box((3.0, .9, .9), (0, 0, .95), W, parent=cr, bevel=.02); [box((3.06, .03, .10), (0, -.46, z), mat('crt2', '#8a5c36', .7), parent=cr) for z in (.62, 1.28)]; [cyl(.38, .08, (x, y, .38), mat('whl', '#6a4428', .7), parent=cr, rot=(pi / 2, 0, 0)) for x in (-1.0, 1.0) for y in (-.5, .5)]; text('THIS WAY UP', .20, (0, -.47, .95), mat('npk2', '#3a2212', .8), (pi / 2, 0, 0), cr, .003); p = mary('happy'); place(p, -.55, .10, pi + .25); q = gent(2, 'happy'); place(q, .62, .25, pi - .35); C = [coinp(.14) for _ in range(23)]; tt = text('£23', .50, (.0, -.55, 1.62), mat('prc', '#ffdc3a', .35, .2, emit=.9), (pi / 2, 0, 0), None, .03); G = glints(22); tb = box((.5, .4, .42), (.02, -.30, .21), mat('crt2', '#8a5c36', .7), bevel=.02); fill((0, 0, 1.1), 100, -3.4, 2); cam = Cam(38)
    def f(t, D):
        for i, c in enumerate(C): u = t - .1 - .05 * i; z = .44 + .030 * (i // 3); c.rotation_euler = (pi / 2, 0, 0); c.location = (-.13 + .15 * (i % 3), -.32, max(z, z + 1.2 - 6 * u * u - .5 * u)) if u > 0 else (0, 0, -9)
        k = ease((t - 1.45) / .15); tt.scale = (.001,) * 3; burst(G, (.02, -.5, .8), t, 1.5, .7, .7); arm(q, 1, 1.1, .0, .5); arm(p, 1, .15 + 2.2 * k, .1 - .35 * k, .2); arm(p, 0, .7, .0, .9); p['head'].rotation_euler = (-.1 * (1 - k), 0, -.3 * (1 - k)); blink_p(p, t, (.6, 1.8)); blink_p(q, t, (1.0, 2.2)); cam.put(lerp((.2, -4.9, 1.25), (.0, -4.2, 1.2), ease(t / D)), (.02, 0, 1.08), None, .005, t)
    return f
def s_nostop():
    """Clink. Clink. Clink."""
    cliff('grey'); p = mary('happy'); H = hammer(None, 1.1); D = dust(10); fill((0, .5, 1.0), 110, -3.2, 2); R = random.Random(2); M = mat('rnn', '#c8d8f0', .3, emit=.3); RN = [(nosh(ball((.005, .005, .06), (0, 0, -9), M, seg=6)), R.uniform(-1.8, 1.8), R.uniform(-1.5, 1), R.uniform(0, 3.5)) for _ in range(60)]; CH = [ball(r, (0, 0, -9), mat('chp', ROCK, .9), seg=8) for r in (.03, .02, .035, .025, .02, .03)]; cam = Cam(44)
    def f(t, D_):
        place(p, .05, .62, pi / 2 * 3 + .35 - pi * 0 - pi * .0); p['root'].rotation_euler.z = -.95; k = strike(p, t, 3.0, 1, H); arm(p, 0, 1.3, .0, .3); hits = [.237 + .333 * i for i in range(5)]; pop_dust(D, (.55, 1.1, 1.05), t, hits); h = [x for x in hits if x <= t]; u = t - h[-1] if h else 9; [setattr(o, 'location', (.5 - .9 * u * math.cos(i), 1.0 - 1.1 * u, 1.05 + 1.3 * abs(math.sin(i * 1.7)) * u - 4 * u * u) if u < .33 else (0, 0, -9)) for i, o in enumerate(CH)]; [setattr(o, 'location', (x, y, (z - 6 * t) % 3.5)) for o, x, y, z in RN]; blink_p(p, t, (.24, .9)); cam.put(lerp((.5, -2.6, 1.1), (.35, -2.3, 1.05), t / D_), (.15, .7, .90), None, .006 + .015 * k, t)
    return f
def s_plesio():
    """A very long neck."""
    A = deep(); g = empty(); M = mat('plb', '#3aa07a', .25, coat=.9, bump=.15, bump_scale=8); o = blob([((.0, 0, 0), (.62, .46, .32)), ((-.45, 0, -.02), (.40, .30, .22)), ((-.85, 0, -.03), (.26, .13, .12)), ((-1.15, 0, -.03), (.2, .07, .07)), ((.5, 0, .03), (.34, .30, .24))], .035, 5, 'plb'); paint(o, lambda c: _mix(rgb('#e8f0c8')[:3], rgb('#2f9474')[:3], _ss(-.14, .02, c.z + .05 * noise.noise(Vector((c.x * 5, c.y * 5, 1))))), 'plm', .25); o.parent = g; NK = [ball(.185 - .0032 * i, (0, 0, 0), M, g, seg=22) for i in range(37)]; h = empty(parent=g); ball((.19, .135, .125), (.06, 0, .02), M, h, seg=28); ball((.11, .085, .060), (.20, 0, -.015), M, h, seg=22)
    for q in (1, -1): e = empty((.10, q * .105, .065), h); ball((.052, .026, .056), (0, 0, 0), mat('bew', '#ffffff', .12, coat=1), e, seg=18); ball((.030, .016, .035), (.008, q * .018, 0), mat('bek', '#0a0a0e', .05, coat=1), e, seg=14); tube([(.10, q * .105, -.02), (.22, q * .075, -.03), (.30, q * .02, -.02)], .006, mat('imo', '#1a2a3a', .6), h)
    F = []
    for x, s in ((.42, 1.0), (-.48, .85)):
        for q in (1, -1): a = empty((x, q * .34, -.08), g); ball((.15 * s, .50 * s, .035), (-.14, q * .42 * s, 0), M, a, (0, 0, q * .35), 26); F.append((a, q, x))
    pt((.5, -2.5, 2.6), 150, '#e0f8ff', .8); cam = Cam(32)
    def f(t, D):
        drift(A, t); g.location = lerp((-1.9, 2.0, .35), (-.50, .9, .40), ease(t / D)); g.rotation_euler = (.0, -.10, -.35); k = ease(t / 1.3)
        for i, o in enumerate(NK): u = i / 36; o.location = (.66 + 1.25 * u - .35 * u * u * k, .10 * math.sin(t * 2.5 - u * 3) * u, .10 + (.25 + 1.35 * k) * u ** 1.3)
        h.location = NK[-1].location + Vector((.03, 0, .03)); h.rotation_euler = (0, .25, -.5 * ease((t - 1.2) / .3) + .1 * math.sin(t * 2)); [setattr(a, 'rotation_euler', (q * (.15 + .45 * math.sin(t * 3.6 + (x < 0) * 1.4)), 0, 0)) for a, q, x in F]; cam.put(lerp((.5, -4.6, 1.0), (.35, -4.9, 1.1), ease(t / D)), (.15, 0, 1.15), None, .010, t)
    return f
def s_ptero():
    """And one for the sky."""
    light('gold'); w, mp = water_mat('#2f88a8', .5, .5, .3, .12, 'sea'); box((600, 600, .1), (0, 200, -3), w); [ball((a, 9, h), (x, y, -3), mat('isl%d' % i, c, .95, bump=.6, bump_scale=.5, vary=.3), seg=32) for i, (x, y, a, h, c) in enumerate(((-24, 70, 16, 7, '#7a9a7a'), (26, 90, 22, 10, '#8aa88a')))]; g = empty(); M = mat('ptb', '#c8643a', .5, bump=.3, bump_scale=20, coat=.2); WM = mat('ptw', '#f0a860', .6, sss=.3, emit=.1); o = blob([((0, 0, 0), (.15, .34, .15)), ((0, -.30, .07), (.10, .14, .10)), ((0, .32, -.03), (.08, .16, .07))], .022, 5, 'ptb'); o.data.materials.append(M); o.parent = g; tube([(0, .4, -.03), (0, .8, .0), (0, 1.2, .08)], .026, M, g, [1, .7, .4]); ball((.07, .10, .012), (0, 1.25, .09), WM, g); h = empty((0, -.46, .16), g); ball((.13, .16, .13), (0, 0, 0), M, h); ball((.075, .22, .085), (0, -.24, -.02), mat('ptk', '#ffc83a', .35, coat=.5), h); ball((.06, .17, .03), (0, -.20, -.10), mat('ptk2', '#e09a2a', .35, coat=.5), h, (.18, 0, 0)); [(ball((.03, .045, .045), (q * .105, -.06, .05), mat('bew', '#ffffff', .12, coat=1), h, seg=18), ball((.016, .028, .028), (q * .125, -.075, .05), mat('bek', '#0a0a0e', .05, coat=1), h, seg=14)) for q in (1, -1)]; A = []
    for q in (1, -1):
        a = empty((q * .10, -.10, .06), g); b = empty((q * .62, 0, 0), a); A.append((a, b, q))
        for par, V in ((a, [(0, -.04, 0), (q * .62, -.10, 0), (q * .62, .42, 0), (0, .36, 0)]), (b, [(0, -.10, 0), (q * .95, .30, 0), (q * .45, .36, 0), (0, .42, 0)])): me = bpy.data.meshes.new('pw'); me.from_pydata(V, [], [(0, 1, 2, 3)]); o = bpy.data.objects.new('pw', me); bpy.context.collection.objects.link(o); o.parent = par; me.materials.append(WM); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .014
        tube([(0, -.04, 0), (q * .62, -.10, 0)], .030, M, a); tube([(0, -.10, 0), (q * .95, .30, 0)], .022, M, b, [1, .4]); [cyl(.010, .07, (q * (.02 + .03 * i), -.15, 0), M, .002, b, (pi / 2, 0, 0)) for i in range(3)]
    MC = cloud_mat(); [cloud((x, y, z), s, MC, i) for i, (x, y, z, s) in enumerate(((-9, 40, 9, 5), (10, 50, 14, 6)))]; cam = Cam(34)
    def f(t, D): w_ = math.sin(t * 9); g.location = (lerp(-.9, .15, ease(t / D)), lerp(3.2, .2, ease(t / D)), 1.3 - .10 * w_ + .2 * ease(t / D)); g.rotation_euler = (-.12, -.15 * (1 - ease(t / D)), .25 * (1 - ease(t / D))); [(setattr(a, 'rotation_euler', (0, -q * .55 * w_, 0)), setattr(b, 'rotation_euler', (0, -q * .45 * math.sin(t * 9 - .9), 0))) for a, b, q in A]; h.rotation_euler = (.05, 0, .1 * math.sin(t * 3)); cam.put((.0, -4.0, 1.0), (.0, 0, 1.38), None, .012, t)
    return f
def s_statue():
    """Lyme Regis, today."""
    light('day'); box((60, 8, .1), (0, 1.5, -.05), mat('prm', '#d8cdb8', .9, bump=.4, bump_scale=6, vary=.15)); w, mp = water_mat('#2f88a8', .8, .5, .2, .12, 'sea'); box((400, 300, .1), (0, 155, -1.2), w); R_ = mat('ral2', '#3a6a9a', .4); [cyl(.03, 1.0, (x, 4.6, .5), R_) for x in np.arange(-6, 6.1, .8)]; [box((12.4, .05, .05), (0, 4.6, z), R_) for z in (.55, 1.0)]; [ball((a, 9, h), (x, y, -1), mat('clh%d' % i, c, .95, bump=.6, bump_scale=.6, vary=.3), seg=36) for i, (x, y, a, h, c) in enumerate(((-26, 66, 20, 11, '#8a9a7a'), (-44, 90, 26, 15, '#9aa88a')))]; pl = mat('pln', '#9aa4b0', .6, bump=.4, bump_scale=8); box((1.1, .9, .22), (0, .8, .11), pl, bevel=.02); box((.85, .70, .55), (0, .8, .50), pl, bevel=.02); board([('MARY ANNING', 1.0)], (.66, .16), (0, .43, .52), '#8a6a3a', 0, .088, '#fff2c8', '#c8a050'); p = mary('happy', .86); place(p, 0, .8, pi + .15, .775); H = hammer(None, 1.15); arm(p, 1, .35, .22, .55); arm(p, 0, .40, .12, .80); [setattr(p['legs'][i], 'rotation_euler', ((.35, -.3)[i], 0, 0)) for i in (0, 1)]; H.location = hnd(p, 1) + Vector((0, -.02, -.05)); H.rotation_euler = (.9, 0, .15); a = ammon(None, tuple(hnd(p, 0) + Vector((0, -.05, .09))), .10, '#d8a860'); BZ = mat('brz', '#9a6a38', .32, .85, bump=.15, bump_scale=30, coat=.3, vary=.25); [o.data.materials.clear() or o.data.materials.append(BZ) for r in (p['root'], H, a) for o in r.children_recursive if getattr(o.data, 'materials', None) is not None]; [setattr(o, 'hide_render', True) for o in p['lids']]
    K = [person(skin=s, hair=h, shirt=c, pants=q, style=st, face='happy', scale=.74, head=1.4) for s, h, c, q, st in (('#8a5a3a', '#14100c', '#ff5a4a', '#3a5a9a', 'curly'), ('#f0c6a0', '#e8c04a', '#4ab8ff', '#e0708a', 'bun'))]; [(lids(k), stand(k), place(k, x, .05, a_)) for k, x, a_ in zip(K, (-.78, .80), (-.35, .35))]; fill((0, .5, 1.4), 120, -3.6, 2); G = glints(14); cam = Cam(36)
    def f(t, D):
        for i, k in enumerate(K): u = ease((t - 1.5 - .15 * i) / .3); k['root'].rotation_euler.z = lerp((-.55, .55)[i], (pi + .2, pi * 1 - .2)[i] - (2 * pi if i == 0 else 0), u); arm(k, i, 1.4 * (1 - u) + .15, -.1, .15); arm(k, 1 - i, .15 + 2.3 * u, .1 - .45 * u + .22 * math.sin(t * 14 + i) * u, .2); k['head'].rotation_euler = (.30 * (1 - u), 0, 0); k['root'].location.z = .08 * abs(math.sin(t * 8 + i)) * u; blink_p(k, t, (2.1 + .3 * i, 2.8))
        burst(G, (0, .3, 2.2), t, .6, .6, .9); cam.put(lerp((.3, -3.6, .8), (.0, -4.5, 1.2), ease(t / D)), lerp((.0, .6, 1.55), (.0, .6, 1.22), ease(t / D)), None, .006, t)
    return f
def s_cta():
    """Look down."""
    light('gold'); beach(False); w, mp = water_mat('#2f88a8', 1.0, .5, .2, .12, 'sea'); box((400, 300, .02), (0, 158, -.02), w); [tube([(-12 + 1.3 * i, 7.9 + .25 * math.sin(i * 1.7 + k) + .7 * k, .02) for i in range(20)], .05 - .01 * k, mat('fom', '#ffffff', .8, emit=.2)) for k in range(2)]; p = mary('happy'); H = hammer(); g, P = skel(); g.scale = (.62,) * 3; sb = board([('SUBSCRIBE', 1.0)], (1.05, .25), (.0, .5, 1.66), '#e8202c', 0, .16, '#ffffff', '#ffffff'); [cyl(.02, 1.6, (x, .55, .8), mat('hmw', '#a8743a', .6)) for x in (-.42, .42)]; mo = blob([((x, 0, 0), (.24, .20, .13)) for x in (-.5, -.25, 0, .25, .5)], .03, 4, 'mnd'); mo.data.materials.append(mat('bch', '#d8c49c', .95, bump=.7, bump_scale=9, vary=.3)); D_ = dust(10); fill((0, 0, .9), 100, -3.2, 1.8, '#ffe8c8'); cam = Cam(38)
    def f(t, D):
        k = ease((t - 1.55) / .45); g.location = (.02, -.52, -.30 + .44 * k); g.rotation_euler = (-.25, -.22 - .12 * k, .0); reveal(P, 1.3); mo.location = (.35, -.50, -.06 + .05 * k); mo.scale = (1, 1, .4 + .7 * k); pop_dust(D_, (.35, -.6, .1), t, [1.55, 1.9]); w_ = 1 - ease((t - 1.3) / .2); place(p, -.52, .0, pi + .1); arm(p, 1, .15 + 2.4 * w_, .1 - .5 * w_ + .25 * math.sin(t * 14) * w_, .2); j = ease((t - 1.9) / .2); arm(p, 0, .25 + .95 * j, -.25 * j + .08, .2 + .2 * j); H.location = hnd(p, 1) + Vector((0, -.02, 0)) if w_ < .01 and False else (-.95, .1, .06); H.rotation_euler = (0, 1.5, .5); p['head'].rotation_euler = (-.22 * j * (1 - ease((t - 2.8) / .2)), 0, -.45 * j * (1 - ease((t - 2.8) / .2))); blink_p(p, t, (.6, 1.4, 2.8)); sb.rotation_euler.y = .05 * math.exp(-t * 1.5) * math.sin(t * 14); cam.put(lerp((.2, -4.3, 1.15), (.0, -3.9, 1.05), ease(t / D)), (.0, 0, .92), None, .005, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
