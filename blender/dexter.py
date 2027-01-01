"""Episode: He Took Terrible Advice and Got Rich (Timothy Dexter, 1700s, true story).  Usage: python dexter.py SHOT OUT_DIR [first] [last] [step] [--draft]
People face +Y at yaw 0. Cats face -Y. No amounts of money are shown: none are documented. Dexter is lucky, not admirable."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from kit2 import sailship
from island import palm as _palm
def palm(*a): g = _palm(*a); g.location = (0, 0, 0); return g
from funeral import mouse
FPS = 24
SHOTS = {'coal': 3.1, 'rich': 1.55, 'rivals': 2.6, 'advice': 1.9, 'yes': 1.1, 'beach': 3.4, 'ladle': 2.5, 'sold': .8, 'mittens': 3.2, 'siberia': 2.85, 'cats': 1.5, 'rats': 1.85, 'sold2': .75, 'laugh': 2.5, 'arrive': 2.45, 'strike': 2.85, 'book': 2.5, 'commas': 3.45, 'moral': 2.8, 'cta': 3.2}
FAST = {'rich', 'rats', 'cats', 'commas', 'sold', 'sold2', 'strike'}
def put(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw; return p
def gent(coat='#2f5fb0', trim='#ffc22e', waist='#fff0d0', hat='#22242c', wig='#f2f0ea', skin='#f2c4a0', face='happy', stache=None, breech='#f0e4c8', scale=1.0):
    """A man in a 1700s coat, wig and three-cornered hat."""
    p = person(skin=skin, hair=wig, shirt=coat, pants=breech, shoes='#1a1410', style='messy', face=face, stache=stache, scale=scale); lids(p); stand(p); cm = mat('gc' + coat, coat, .8, sheen=.45, bump=.3, bump_scale=70); tm = mat('gt' + trim, trim, .4, .5); wm = mat('gw' + waist, waist, .7, sheen=.2); V, F, n, m = [], [], 40, 9
    for j in range(m):
        q = j / (m - 1); z = .10 - .55 * q; rx, ry = .180 + .085 * q, .125 + .085 * q
        for i in range(n): a = pi / 2 + .30 + .10 * q + (2 * pi - .60 - .20 * q) * i / (n - 1); f = 1 + .035 * q * math.sin(a * 9); V.append((rx * f * math.cos(a), ry * f * math.sin(a), z))
    F = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)]; me = bpy.data.meshes.new('skirt'); me.from_pydata(V, [], F); me.materials.append(cm); o = bpy.data.objects.new('skirt', me); bpy.context.collection.objects.link(o); o.parent = p['body']; [setattr(f, 'use_smooth', True) for f in me.polygons]; s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .014
    for i in (0, n - 1): tube([Vector(V[j * n + i]) for j in range(0, m, 2)], .010, tm, p['body'])
    b = blob([((0, .045, z), (.105, .085, .10)) for z in (.02, .14, .26, .36)], .013, 5, 'vest'); b.data.materials.append(wm); b.parent = p['body']; [ball(.0125, (0, .134 - .002 * abs(i - 2), .06 + .075 * i), tm, p['body'], seg=12) for i in range(5)]; [tube([(q * .075, .100, .47), (q * .100, .112, .30), (q * .095, .108, .08)], .012, tm, p['body']) for q in (1, -1)]; wh = mat('lace', '#ffffff', .8, sheen=.3); [ball((.045 - .006 * i, .020, .028), (0, .112 + .008 * i, .46 - .035 * i), wh, p['body'], seg=16) for i in range(3)]; [cyl(.056, .045, (0, 0, -.205), wh, .062, e) for e in p['elbows']]; [cyl(.061, .022, (0, 0, -.175), tm, parent=e) for e in p['elbows']]
    for k in p['knees']: tube([(0, 0, -.02), (0, -.004, -.2), (0, 0, -.37)], .0685, mat('stock', '#ffffff', .8, sheen=.3), k, [1, .95, .92]); cyl(.078, .03, (0, 0, -.03), mat('br_', breech, .8), parent=k); box((.05, .012, .035), (0, .152, -.375), tm, (.5, 0, 0), k, .004)
    h = empty((0, -.010, .275), p['head'], 'tri'); hm = mat('hat' + hat, hat, .85, sheen=.3); ball((.150, .155, .105), (0, 0, .01), hm, h); V, F, n, m = [], [], 72, 5
    for j in range(m):
        q = j / (m - 1)
        for i in range(n): a = 2 * pi * i / n; w = (.5 + .5 * math.cos(3 * (a - pi / 2))) ** 1.3; r = .150 + (.050 + .085 * w) * q; z = -.01 + (.125 * (1 - w) + .030 * w) * q ** 1.2; V.append((r * math.cos(a), r * math.sin(a), z))
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)]; me = bpy.data.meshes.new('brm'); me.from_pydata(V, [], F); me.materials.append(hm); o = bpy.data.objects.new('brm', me); bpy.context.collection.objects.link(o); o.parent = h; [setattr(f, 'use_smooth', True) for f in me.polygons]; s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .012; cu = bpy.data.curves.new('rim', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .0075; sp = cu.splines.new('POLY'); sp.points.add(n - 1); sp.use_cyclic_u = True; [setattr(pt_, 'co', (*V[(m - 1) * n + i], 1)) for i, pt_ in enumerate(sp.points)]; cu.materials.append(tm); o = bpy.data.objects.new('rim', cu); bpy.context.collection.objects.link(o); o.parent = h; tail = ball((.035, .05, .09), (0, -.17, .03), mat('wigt', wig, .9), p['head']); box((.11, .02, .035), (0, -.185, .08), mat('bow_', '#22242c', .6), parent=p['head']); return p
def dexter(face='happy'): return gent(face=face)
RIV = [dict(coat='#a8324a', trim='#e8d8b0', hat='#3a2230', wig='#8a5a3a', stache='#5a3018', breech='#3a3440'), dict(coat='#3f7a4a', trim='#e8d8b0', hat='#2a3a2a', wig='#e8e4da', breech='#d8c8a0'), dict(coat='#8a6a2a', trim='#3a2a1a', hat='#4a3a22', wig='#3a2a20', breech='#5a4a3a')]
def rivals(face='happy', n=3): return [gent(face=face, **r) for r in RIV[:n]]
TOWN = [dict(skin='#f0c9a4', hair='#a85a2a', shirt='#8a7a5a', pants='#4a4038', shoes='#2a2018', style='short', cap='#5a5046'), dict(skin='#e8b890', hair='#3a2418', shirt='#5a6a7a', pants='#3a3430', shoes='#2a2018', style='short', stache='#3a2418'), dict(skin='#f4d0b0', hair='#c8a060', shirt='#7a4a5a', pants='#5a4a50', shoes='#2a2018', style='bun'), dict(skin='#e0a882', hair='#5a3018', shirt='#6a7a4a', pants='#4a4038', shoes='#2a2018', style='long')]
def town(i, face='happy', soot=False):
    p = person(face=face, **TOWN[i % 4]); lids(p); stand(p); soot and [ball((.028, .008, .018), (x, y, z), mat('soot', '#2a2622', 1), p['head'], (0, 0, r), 14) for x, y, z, r in ((.085, .140, .11, -.5), (-.05, .158, .225, .3))]; return p
def cat_(col='#e08a3a', s=1.0, belly='#fff0dc'):
    """Simple stray cat on four legs, facing -Y. Returns root, head, legs, tail."""
    g = empty(name='cat_'); g.scale = (s,) * 3; m = mat('cf' + col, col, 1, sheen=.8, bump=1, bump_scale=90); w = mat('cb' + belly, belly, 1, sheen=.8, bump=1, bump_scale=90); k = mat('coal_', '#15161a', .05, coat=1); b = blob([((0, y, .21), (.072, .09, .078)) for y in (-.10, 0, .10)], .010, 5, 'cb'); b.data.materials.append(m); b.parent = g; h = empty((0, -.19, .31), g); hb = blob([((0, 0, 0), (.082, .070, .070)), ((.022, -.055, -.022), (.030, .026, .024)), ((-.022, -.055, -.022), (.030, .026, .024))], .007, 5, 'ch'); hb.data.materials.append(m); hb.parent = h; [lathe([(.034, 0), (.022, .04), (0, .075)], m, (q * .050, .01, .045), h, 16) for q in (1, -1)]; [(ball((.021, .012, .025), (q * .034, -.060, .016), mat('ceye', '#ffe27a', .1, coat=1), h, seg=18), ball((.010, .006, .019), (q * .034, -.070, .016), k, h, seg=14)) for q in (1, -1)]; ball((.010, .008, .007), (0, -.083, -.010), mat('mpk', '#f2a8b0', .6), h, seg=12); [tube([(q * .03, -.075, -.022), (q * .09, -.075, -.018 + .02 * i)], .0012, mat('wh', '#ffffff', .5), h) for q in (1, -1) for i in (-1, 0, 1)]; L = []
    for x, y in ((.045, -.13), (-.045, -.13), (.045, .13), (-.045, .13)): e = empty((x, y, .17), g); tube([(0, 0, .02), (0, 0, -.14)], .026, m, e, [1.2, .9]); ball((.028, .036, .018), (0, -.012, -.152), w, e, seg=14); L.append(e)
    t = empty((0, .17, .24), g); tube([(0, 0, 0), (0, .09, .03), (0, .13, .13), (0, .10, .22)], .020, m, t, [1, 1, .95, .7]); return dict(root=g, head=h, legs=L, tail=t)
def trot(c, t, f=14, a=.6): [setattr(l.rotation_euler, 'x', a * math.sin(t * f + (0, pi, pi, 0)[i])) for i, l in enumerate(c['legs'])]; c['tail'].rotation_euler = (0, .25 * math.sin(t * 6), 0)
CATS = ('#e08a3a', '#5a5f6a', '#f4efe6', '#2a2a30', '#c8a070')
def lumps(n, f, size=(.05, .10), seed=1, col='#24262c'):
    """Coal: faceted black lumps at f(random) positions."""
    R = random.Random(seed); m = mat('coalk' + col, col, .35, coat=.5, bump=.8, bump_scale=18); C_ = []
    for k in range(4): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1); o = bpy.context.object; [setattr(v, 'co', v.co * R.uniform(.7, 1.15)) for v in o.data.vertices]; o.data.materials.append(m); g = empty(); o.parent = g; C_.append(Copies(g))
    out = []
    for i in range(n): e = C_[i % 4].add(f(R, i), R.uniform(0, 6), R.uniform(*size)); e.rotation_euler = tuple(R.uniform(0, 6) for _ in range(3)); out.append(e)
    return out
def heap(x, y, r, h): return lambda R, i: (lambda a, q: (x + r * q * math.cos(a), y + r * q * math.sin(a), h * (1 - q) * .97 + .02))(R.uniform(0, 6.28), math.sqrt(R.random()))
def cone(x, y, r, h): lathe([(r, 0), (r * .5, h * .5), (0, h * .97)], mat('coalb', '#1c1e22', .6, bump=1, bump_scale=8), (x, y, 0), seg=40)
def coins(n, span, top=3.2, seed=4):
    R = random.Random(seed); au = mat('gold', '#ffc22e', .2, .95); C_ = [(cyl(.055, .012, (0, 0, -9), au), R.uniform(-span, span), R.uniform(-.5, .6), R.random(), R.uniform(0, 6), R.uniform(.8, 1.2)) for _ in range(n)]
    def go(t, on=1, v=1.0): [(setattr(o, 'location', (x, y, top * (1 - (t * v * w + q) % 1)) if on else (0, 0, -9)), setattr(o, 'rotation_euler', (t * 9 + r, t * 7, r))) for o, x, y, q, r, w in C_]
    return go
def day(strength=4.6): sky(*DAY, .95); sun((.8, 0, .55), strength, '#fff0cc', .01); sun((1.0, 0, -.7), 1.5, '#ffe8d4', .3)
def brickrow(n=7, y=13, seed=3, cols=('#b8604a', '#d8b080', '#8a9aa8', '#c88a5a', '#e0d0b0')):
    R = random.Random(seed); w = mat('bwh', '#ffffff', .6); rf = mat('slr', '#4a5462', .7); wn = mat('hwn', '#ffe2a0', .3, emit=.9)
    for i in range(n):
        x = (i - (n - 1) / 2) * 2.7; h = R.uniform(3.2, 4.6); yy = y + R.uniform(-.3, .3); box((2.6, 3, h), (x, yy, h / 2), mat('hb%d' % (i % 5), cols[i % 5], .9, bump=.5, bump_scale=6, vary=.1)); me = bpy.data.meshes.new('gb'); a, b = x - 1.4, x + 1.4; me.from_pydata([(a, yy - 1.7, h), (b, yy - 1.7, h), (x, yy - 1.7, h + 1.5), (a, yy + 1.7, h), (b, yy + 1.7, h), (x, yy + 1.7, h + 1.5)], [], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)]); me.materials.append(rf); o = bpy.data.objects.new('gb', me); bpy.context.collection.objects.link(o)
        for dx in (-.65, .65):
            for z in (1.0, 2.5): box((.62, .06, .80), (x + dx, yy - 1.50, z + .3), w); box((.50, .07, .68), (x + dx, yy - 1.52, z + .3), wn)
def harbor(gold=True):
    """New England wharf: planks, water, brick houses, one ship."""
    day(); box((90, 60, .1), (0, 20, -.55), mat('hsea', '#2a86b8', .1, coat=.8, bump=.4, bump_scale=3, vary=.12)); pl = mat('plk', '#b08050', .8, bump=.5, bump_scale=5, vary=.2); [box((13, .46, .12), (0, -2.8 + .48 * i, -.06), pl) for i in range(14)]; [cyl(.13, 1.3, (x, 3.85, -.1), mat('pile', '#7a5232', .9, bump=.8), parent=None) for x in (-4.5, -2.4, 2.4, 4.5)]; box((60, 3, .9), (0, 20.5, -.2), mat('quay', '#a8a090', .9, bump=.6, bump_scale=2)); brickrow(9, 21.5); s = sailship(); s.location = (0, 9.0, -.5); s.rotation_euler.z = pi / 2 - .15; s.scale = (.62,) * 3; return s
def colliery(strike_=False):
    """An English coal port: wheel tower, heaps, soot, grey-gold light."""
    sky('#7fa8c8', '#d8d0c0', '#f4e4c8', .9); sun((.85, 0, .6), 3.9, '#ffe8c4', .01); sun((1.0, 0, -.7), 1.5, '#ffe8d4', .3); box((90, 80, .1), (0, 25, -.05), mat('cob', '#8a8478', .9, bump=.7, bump_scale=6, vary=.2)); tw = mat('twd', '#5a4030', .8, bump=.5)
    for x, y in ((-3.6, 13), (5.0, 17)):
        [tube([(x + sx * 1.3, y + sy * 1.0, 0), (x + sx * .4, y + sy * .4, 5.4)], .11, tw) for sx in (1, -1) for sy in (1, -1)]; [box((2.4 - .8 * i, .10, .14), (x, y - .95 + .2 * i, 1.4 + 1.5 * i), tw) for i in range(3)]; w = _torus(.85, .06, (x, y - .1, 5.9), mat('whl', '#3a3e46', .5, .6), None, (pi / 2, 0, 0)); [box((.05, .05, 1.65), (x, y - .1, 5.9), mat('whl', '#3a3e46', .5, .6), (0, a, 0)) for a in (0, pi / 3, 2 * pi / 3)]
    brickrow(8, 23, 5, ('#a8604a', '#8a6a5a', '#b87a58', '#7a6a62', '#98705a')); [cyl(.45, 8, (x, 26, 4), mat('chy_', '#8a4a38', .9, bump=.5), .3) for x in (-7.5, 1.5, 8.2)]; cm = mat('smk', '#b8b0a8', 1, sss=.3); [cloud((x + .5 * i, 26, 8.6 + 1.0 * i), .5 + .2 * i, cm, i) for x in (-7.5, 1.5, 8.2) for i in range(2) if not strike_]
def sign(txt, size=.16, w=1.2, h=.42, col='#fff4dc', ink='#2a1c14', z=1.05, post=True, parent=None):
    g = empty(parent=parent, name='sign'); post and cyl(.035, z, (0, .03, z / 2), mat('pst', '#7a5232', .8, bump=.5), parent=g); box((w, .05, h), (0, 0, z), mat('sgn' + col, col, .7), parent=g, bevel=.02); L = txt.split('|'); [text(l, size, (0, -.03, z + (len(L) - 1) * size * .62 - i * size * 1.24), mat('ink' + ink, ink, .7), parent=g, depth=.005) for i, l in enumerate(L)]; return g

# ---------- shots ----------
def s_coal():
    """Selling coal, surrounded by coal."""
    colliery(); cone(-2.2, 3.2, 1.9, 1.7); cone(2.4, 3.8, 2.2, 2.1); cone(.2, 6.5, 2.4, 2.2); lumps(330, heap(-2.2, 3.2, 2.0, 1.75), (.07, .14), 1); lumps(380, heap(2.4, 3.8, 2.3, 2.15), (.07, .15), 2); lumps(280, heap(.2, 6.5, 2.5, 2.25), (.08, .15), 3); d = dexter(); box((1.5, .55, .07), (0, -.35, .78), mat('stl', '#a8703a', .7, bump=.5, bump_scale=6), bevel=.01); [box((.07, .07, .76), (x, y, .38), mat('stl2', '#7a4a26', .8)) for x in (-.68, .68) for y in (-.55, -.15)]; lumps(26, lambda R, i: (-.42 + R.uniform(-.2, .2), -.35 + R.uniform(-.16, .16), .87 + .10 * R.random()), (.05, .08), 5); s = sign('COAL', .24, 1.15, .36, '#ffc22e', '#2a1c14', 0, False); s.location = (0, -.66, .55); T = [town(0, 'wow', True), town(1, 'sad', True)]; L = lumps(3, lambda R, i: (0, 0, -9), (.09, .09), 7); cam = Cam(30)
    def f(t, D):
        put(d, .12, .15, pi, .0); arm(d, 0, 1.45 + .15 * math.sin(t * 5), .35, .45 + .2 * math.sin(t * 5)); arm(d, 1, 1.0, .15, .9); d['head'].rotation_euler = (-.04, .07 * math.sin(t * 4.5), .25 * math.sin(t * 2)); blink_p(d, t, (.8, 2.2)); bpy.context.view_layer.update(); L[0].location = d['elbows'][0].matrix_world @ Vector((0, .03, -.35))
        for i, (p, x, y, a) in enumerate(zip(T, (-1.05, 1.15), (-.1, .05), (pi + .75, pi - .75))): put(p, x, y, a); arm(p, i, 1.0, 0, .9); arm(p, 1 - i, .2, .1, .3); p['head'].rotation_euler = (0, .10 * math.sin(t * 2 + i), (.9, -.9)[i] * (.3 + .3 * math.sin(t * 1.6 + i))); blink_p(p, t, (.5 + i * .4, 1.9)); bpy.context.view_layer.update(); L[i + 1].location = p['elbows'][i].matrix_world @ Vector((0, .05, -.32))
        e = ease(t / 2.9); cam.put(lerp((.1, -2.3, 1.55), (.3, -4.1, 2.1), e), lerp((.08, 0, 1.28), (0, 1, 1.22), e), None, .005, t)
    return f
def s_rich():
    """And about to be rich."""
    colliery(); cone(.2, 4.5, 2.4, 2.2); lumps(300, heap(.2, 4.5, 2.5, 2.25), (.08, .15), 3); d = dexter(); go = coins(70, 1.2); cam = Cam(33)
    def f(t, D): go(t, t > .1, .8); k = ease((t - .15) / .25); put(d, 0, 0, pi, .06 * abs(math.sin(t * 9)) * k); [arm(d, j, lerp(.2, 2.45, k), lerp(.1, -.55, k), .3) for j in (0, 1)]; d['head'].rotation_euler = (-.10 * k, .08 * math.sin(t * 9), 0); blink_p(d, t, (.9,)); cam.put(lerp((.1, -2.3, 1.5), (0, -2.0, 1.45), ease(t / D)), (0, 0, 1.28), None, .006, t)
    return f
def s_rivals():
    """Three rivals, whispering."""
    harbor(); P = rivals(); d = dexter('wow'); cam = Cam(31)
    def f(t, D):
        for i, (p, x, y, a) in enumerate(zip(P, (-.62, -.02, .58), (.1, .35, .1), (pi + .45, pi, pi - .45))): put(p, x, y, a, .012 * abs(math.sin(t * 13 + i))); arm(p, 0, .3, .1, .6); arm(p, 1, .3, .1, .6); p['head'].rotation_euler = (.10 + .05 * math.sin(t * 12 + i), .06 * math.sin(t * 3 + i), ((.5, .0, -.5)[i]) * (1 if t < 1.5 else .2)); blink_p(p, t, (.6 + .3 * i, 1.9))
        arm(P[0], 0, 1.9, -.10, 1.7); arm(P[2], 1, 2.0, .05, 1.75); u = ease((t - 1.4) / .3); arm(P[1], 0, 1.0 * u + .2, .1, 1.5 * u + .4, .5 * u); put(d, 1.5, 2.2, pi + .5); d['head'].rotation_euler = (0, .1, .3); e = ease(t / D); cam.put(lerp((-.35, -2.7, 1.5), (.3, -2.5, 1.5), e), (0, .2, 1.27), None, .004, t)
    return f
def s_advice():
    """Terrible advice, delivered with a straight face."""
    harbor(); P = rivals(n=2); d = dexter('wow'); cam = Cam(31)
    def f(t, D):
        put(d, .05, .2, pi, 0); k = ease((t - .9) / .3); [arm(d, j, .1 + .9 * k, .1, .2 + 1.4 * k, .4 * k) for j in (0, 1)]; d['head'].rotation_euler = (-.03, .0, .55 * math.sin(t * 4.5) * (1 - k)); blink_p(d, t, (.5, 1.4))
        for i, (p, x) in enumerate(zip(P, (-.74, .84))): put(p, x, .05, pi + (1.0, -1.0)[i]); arm(p, i, 2.0, .05, .9, .0); arm(p, 1 - i, 1.1 + .25 * math.sin(t * 8 + i), .1, .6); p['head'].rotation_euler = (.06 * math.sin(t * 11 + i), 0, (.3, -.3)[i]); blink_p(p, t, (.8,))
        cam.put(lerp((0, -2.7, 1.5), (.05, -2.3, 1.48), ease(t / D)), (.04, .1, 1.27), None, .004, t)
    return f
def s_yes():
    """He takes it."""
    harbor(); d = dexter(); b = text('!', .34, (.42, 0, 1.95), mat('exc', '#ffc22e', .4, emit=1.0), depth=.03); cam = Cam(36)
    def f(t, D): k = ease((t - .15) / .2); put(d, 0, 0, pi, .09 * math.sin(pi * min(1, max(0, (t - .15) / .3)))); arm(d, 0, 2.3 * k + .1, -.15, .9 * k + .2, 0); arm(d, 1, .3, .30 * k + .1, 1.2 * k + .1, -.5 * k); d['head'].rotation_euler = (.16 * math.sin(t * 15) * (t > .45), 0, 0); b.scale = (max(.001, k * (1 + .4 * math.sin(pi * k))),) * 3; b.rotation_euler = (pi / 2, .12 * math.sin(t * 9), 0); blink_p(d, t, (.7,)); cam.put(lerp((0, -2.0, 1.48), (0, -1.75, 1.45), ease(t / D)), (0, 0, 1.38), None, .004, t)
    return f
def pan(parent=None):
    """A brass bed warmer: round lidded pan on a long handle (handle along +Z, pan at the bottom)."""
    g = empty(parent=parent, name='pan'); br = mat('brass', '#e8a83a', .22, .95); wd = mat('hndl', '#6a3a1e', .5, coat=.3); o = lathe([(0, -.05), (.12, -.045), (.16, -.01), (.16, .02), (0, .03)], br, parent=g, seg=48); o.rotation_euler.x = pi / 2; o.location = (0, 0, 0); _torus(.16, .009, (0, 0, 0), br, g, (pi / 2, 0, 0)); [ball((.012, .012, .012), (.085 * math.cos(a), -.042, .085 * math.sin(a)), mat('hole_', '#4a2a12', .8), g, seg=10) for a in np.arange(0, 6.2, .785)]; cyl(.018, .16, (0, 0, .22), br, parent=g); cyl(.017, .85, (0, 0, .68), wd, .014, g); ball(.024, (0, 0, 1.11), br, g, seg=14); return g
def carib(stall=True):
    sky('#2f9ae8', '#a8e0f4', '#f4fcff', .95); sun((.7, 0, .5), 4.9, '#fff0cc', .01); sun((1.0, 0, -.7), 1.5, '#ffe8d4', .3); box((90, 60, .1), (0, 36, -.12), mat('csea', '#18b0c8', .08, coat=.8, bump=.35, bump_scale=3, vary=.15)); box((90, 24, .1), (0, -6, -.05), mat('csd', '#f2dca0', .95, bump=.5, bump_scale=8, vary=.1)); P = [Copies(palm(5, 1)), Copies(palm(5, 2, '#5cae40'))]; [P[i % 2].add((x, y, -.02), a, s) for i, (x, y, a, s) in enumerate(((-2.5, 3.0, 2.6, .78), (2.8, 3.4, .2, .85), (-4.4, 4.8, 3.0, .9), (4.9, 5, .5, .8)))]; s = sailship(); s.location = (.8, 17, -.3); s.rotation_euler.z = pi / 2 + .3; s.scale = (.6,) * 3; ball((7, 3, 1.9), (-11, 48, 0), mat('isl_', '#4f9a4a', .9, bump=1, bump_scale=2, vary=.3)); return s
ISL = [dict(skin='#7a4a30', hair='#1a1210', shirt='#ffffff', pants='#3a6a9a', shoes='#4a3020', style='curly', cap=None), dict(skin='#a86a44', hair='#1a1210', shirt='#e8b730', pants='#5a4a3a', shoes='#4a3020', style='short', stache='#1a1210'), dict(skin='#c98a62', hair='#1c120e', shirt='#d8503a', pants='#3a3a4a', shoes='#4a3020', style='bun')]
def shopper(i, face='happy'): p = person(face=face, **ISL[i % 3]); lids(p); stand(p); return p
def s_beach():
    """Bed warmers, on a beach."""
    carib(); d = dexter(); R = random.Random(3); C_ = Copies(pan()); [C_.add((x, y, .80 + R.uniform(-.1, .1)), 0, 1).__setattr__('rotation_euler', (pi + R.uniform(-.2, .2), R.uniform(-.25, .25), R.uniform(-.5, .5))) for x, y in ()]
    wd = mat('crt', '#b8824a', .8, bump=.5, bump_scale=6, vary=.15); 
    for x, y in ((-1.05, .9), (1.1, .8), (-1.9, 1.6), (1.95, 1.7)):
        [box((.66, .05, .12), (x, y + dy, .07 + .14 * i), wd) for i in range(4) for dy in (-.3, .3)]; [box((.05, .6, .12), (x + dx, y, .07 + .14 * i), wd) for i in range(4) for dx in (-.32, .32)]
        for i in range(7): e = C_.add((x + R.uniform(-.2, .2), y + R.uniform(-.18, .18), 1.22 + R.uniform(-.12, .16)), 0, 1); e.rotation_euler = (pi + R.uniform(-.22, .22), R.uniform(-.28, .28), R.uniform(-.7, .7))
    sg = sign('BED|WARMERS', .17, 1.1, .50, '#ffc22e'); sg.location = (.66, -.22, 0); sg.scale = (.8,) * 3; P = [shopper(0, 'wow'), shopper(1, 'wow')]; w = pan(); sw = [ball((.008, .007, .013), (0, 0, -9), mat('tear', '#7fd0ff', .05, coat=1, emit=.3), d['head'], seg=10) for _ in range(3)]; th = text('95°', .01, (0, 0, -9), mat('x_', '#ffffff')); cam = Cam(29)
    def f(t, D):
        put(d, -.02, .1, pi, 0); hold(d, 0, w, 1.35 + .12 * math.sin(t * 5), .5, .15, 0, .12 * math.sin(t * 5), .03, -.30); w.scale = (.85,) * 3; u = ease((t - 1.8) / .3); arm(d, 1, 2.2 * u + .2, -.12 * u, 1.75 * u + .2); d['head'].rotation_euler = (-.04, .05 * math.sin(t * 4), .2 * math.sin(t * 2.3)); blink_p(d, t, (.9, 2.1, 3.0)); [o.__setattr__('location', ((-.11, .02, .12)[i], .145, .27 - .15 * ((t * .9 + i / 3) % 1))) for i, o in enumerate(sw)]
        for i, (p, x, y) in enumerate(zip(P, (-.95, 1.55), (.05, .9))): put(p, x, y, pi + (.8, -.9)[i]); arm(p, 0, .1, .1, .2); arm(p, 1, .1, .1, .2); arm(p, 1 - i, 2.2, -.12, 1.75); p['head'].rotation_euler = (.0, .15 * math.sin(t * 2 + i), (.2, -.2)[i]); blink_p(p, t, (.6 + .5 * i, 2.4))
        e = ease(t / D); cam.put(lerp((.0, -2.6, 1.45), (.1, -3.7, 1.8), e), lerp((0, 0, 1.28), (.05, .5, 1.18), e), None, .005, t)
    return f
def s_ladle():
    """A bed warmer makes a perfect ladle."""
    carib(); wd = mat('barl', '#9a6234', .7, bump=.5, bump_scale=8, vary=.2); hp = mat('hoop', '#4a4e56', .4, .8); ml = mat('mola', '#5a2208', .06, coat=1, sss=.2); lathe([(.50, 0), (.60, .35), (.56, .74), (.52, .74), (.50, .5)], wd, (0, -.1, 0)); [_torus(r, .014, (0, -.1, z), hp) for r, z in ((.545, .12), (.60, .36), (.575, .62))]; cyl(.52, .02, (0, -.1, .60), ml); w = pan(); st = tube([(0, 0, 0), (.01, 0, -.2), (0, 0, -.45)], .035, ml, None, [1.2, .6, .8]); st2 = ball((.15, .05, .05), (0, 0, 0), ml); P = [shopper(1), shopper(2)]; d = dexter('wow'); cam = Cam(33)
    def f(t, D):
        k = ease(t / .5) - .35 * ease((t - .5) / .5); z = lerp(1.05, .58, ease(t / .45)) + .50 * ease((t - .6) / .55); w.location = (.02, -.15, z); tl = .9 * ease((t - 1.2) / .35); w.rotation_euler = (-.20 - .5 * tl, .05 * math.sin(t * 3), 0); s = ease((t - .9) / .2); st.location = (.02, -.30, z - .10); st.scale = (1, 1, max(.01, (z - .68) / .45) * s) ; st.hide_render = s < .05; st2.location = (.02, -.21, z - .02); st2.scale = (s + .001,) * 3
        put(P[0], -.05, .62, pi, .0); [arm(P[0], j, 1.28 + .25 * (z - .8), -.12, .45) for j in (0, 1)]; P[0]['head'].rotation_euler = (.22, 0, .05 * math.sin(t * 3)); put(P[1], .85, .55, pi - .5); u = ease((t - 1.2) / .25); [arm(P[1], j, 2.4 * u + .1, -.5 * u, .3) for j in (0, 1)]; put(d, -.95, .75, pi + .5); [arm(d, j, .2 + .9 * u, .2 * u, .3 + 1.0 * u) for j in (0, 1)]; [blink_p(p, t, (.7 + .2 * i, 2.0)) for i, p in enumerate((*P, d))]; e = ease(t / D); cam.put(lerp((.15, -2.6, 1.75), (.05, -2.35, 1.6), e), (0, 0, 1.08), None, .004, t)
    return f
def stampbig(word='SOLD OUT', col='#d0281e', w=1.5): g = empty(name='stamp'); m = mat('stm' + col, col, .6, emit=.3); box((w, .008, .46), (0, .014, 0), mat('stbg', '#fff8ea', .7, emit=.1), parent=g, bevel=.004); [box((w, .012, .04), (0, 0, z), m, parent=g, bevel=.008) for z in (.22, -.22)]; [box((.04, .012, .48), (x, 0, 0), m, parent=g, bevel=.008) for x in (-w / 2, w / 2)]; text(word, .27, (0, -.008, 0), m, parent=g, depth=.010); return g
def s_sold():
    """Sold out."""
    carib(); wd = mat('crt', '#b8824a', .8, bump=.5, bump_scale=6, vary=.15); d = dexter(); g = stampbig(); go = coins(40, 1.1)
    for x, y in ((-.95, .9), (1.0, .8)): [box((.66, .05, .12), (x, y + dy, .07 + .14 * i), wd) for i in range(4) for dy in (-.3, .3)]; [box((.05, .6, .12), (x + dx, y, .07 + .14 * i), wd) for i in range(4) for dx in (-.32, .32)]
    cam = Cam(33)
    def f(t, D): k = ease(t / .14); g.location = (0, -.55, .92); g.scale = (lerp(2.6, .92, k),) * 3; g.rotation_euler = (0, -.12, 0); go(t, t > .1, .9); put(d, 0, .15, pi, .06 * abs(math.sin(t * 9))); [arm(d, j, 2.45, -.55, .3) for j in (0, 1)]; cam.put((0, -2.5, 1.42), (0, 0, 1.22), None, .004 + .03 * math.exp(-t * 7), t * 5)
    return f
def mitten(col='#e0322e', s=1.0, parent=None):
    """Wool mitten, cuff down, palm to -Y."""
    g = empty(parent=parent, name='mitt'); g.scale = (s,) * 3; m = mat('wool' + col, col, .95, sheen=.8, bump=1, bump_scale=70); w = mat('woolw', '#fff6ea', .95, sheen=.8, bump=1, bump_scale=70); b = blob([((0, 0, z), (r, .035, .05)) for z, r in ((.05, .055), (.10, .065), (.15, .066), (.19, .054))] + [((.070, 0, .10), (.026, .026, .040)), ((.085, 0, .135), (.022, .024, .032))], .008, 5, 'mit'); b.data.materials.append(m); b.parent = g; cyl(.056, .055, (0, 0, .01), w, parent=g).scale = (1, .68, 1); return g
def s_mittens():
    """Wool mittens, in the sun."""
    carib(); d = dexter(); [(setattr(m, 'rotation_euler', (pi, 0, 0)), setattr(m, 'location', (0, .0, -.20))) for e in d['elbows'] for m in (mitten('#e0322e', 1.25, e),)]; ln = mat('rope', '#f4f0e0', .9); tube([(-2.0, 1.5, 1.95), (0, 1.5, 1.80), (2.0, 1.5, 1.95)], .010, ln); M = []; cs = ('#e0322e', '#3f8fe0', '#3fae5a', '#ffb81e', '#b05ac8')
    for i in range(11): x = -1.75 + i * .35; m = mitten(cs[i % 5], 1.35); m.location = (x, 1.5, 1.80 + .15 * (x / 2) ** 2 - .0); m.rotation_euler = (pi, 0, 0); M.append(m)
    sg = sign('WOOL|MITTENS', .17, 1.0, .50, '#ffc22e'); sg.location = (.64, -.20, 0); sg.scale = (.8,) * 3; P = [shopper(0, 'wow'), shopper(2, 'wow')]; S = ball(.55, (2.6, 24, 9.2), mat('sunb', '#ffe27a', .5, emit=6)); sw = [ball((.009, .008, .015), (0, 0, -9), mat('tear', '#7fd0ff', .05, coat=1, emit=.3), d['head'], seg=10) for _ in range(5)]; cam = Cam(31)
    def f(t, D):
        put(d, -.02, .1, pi, 0); w = math.sin(t * 7); [arm(d, j, 2.0 + .15 * w * (1, -1)[j], -.45, .65) for j in (0, 1)]; d['head'].rotation_euler = (-.05, .06 * math.sin(t * 3.5), .15 * math.sin(t * 2)); blink_p(d, t, (.8, 1.9, 2.8)); [setattr(m.rotation_euler, 'y', .12 * math.sin(t * 3 + i)) for i, m in enumerate(M)]; [setattr(o, 'location', ((-.12, -.05, .03, .09, .13)[i], .15, .28 - .20 * ((t * 1.0 + i * .23) % 1))) for i, o in enumerate(sw)]
        for i, (p, x, y) in enumerate(zip(P, (-.95, 1.55), (.15, .8))): put(p, x, y, pi + (.7, -.8)[i]); [arm(p, j, .45, .5, .7) for j in (0, 1)]; p['head'].rotation_euler = (0, .15, .3 * math.sin(t * 2.4 + i)); blink_p(p, t, (1.1 + .4 * i,))
        e = ease(t / D); cam.put(lerp((.0, -2.3, 1.45), (.05, -3.4, 1.65), e), lerp((0, 0, 1.33), (.05, .3, 1.24), e), None, .005, t)
    return f
def s_siberia():
    """Siberia is delighted."""
    sky('#5a8ac8', '#c8dcf0', '#f4f8ff', .9); sun((1.0, 0, .6), 3.6, '#fff0dc', .01); sun((1.0, 0, -.8), 1.3, '#dce8ff', .3); box((90, 90, .1), (0, 30, -.05), mat('snow_', '#f4f8ff', .8, sss=.3, bump=.5, bump_scale=2, vary=.05)); T = Copies(pine(5)); R = random.Random(2); [T.add((x, y, 0), x, s) for x, y, s in ((-4, 9, 1), (-6, 12, 1.3), (4.5, 10, 1.1), (7, 13, 1.4), (-2.2, 14, 1.1), (2.6, 15, 1.2), (0, 18, 1.5), (-9, 15, 1.4))]; lg = mat('logc', '#7a5232', .9, bump=.9, bump_scale=6); [cyl(.20, 4.2, (1.2, 7.2, .2 + .36 * i), lg, parent=None, rot=(0, pi / 2, 0)) for i in range(7)]; [box((4.9, 1.9, .2), (1.2, 7.3 + q * .8, 3.2), mat('snow_', '#f4f8ff', .8), (q * -.6, 0, 0)) for q in (1, -1)]; box((.8, .1, 1.5), (.4, 6.95, .8), mat('ldr', '#3f6fa8', .6)); box((.6, .1, .6), (2.1, 6.95, 1.5), mat('hwn', '#ffe2a0', .3, emit=2)); P = []; cs = ('#e0322e', '#3f8fe0', '#ffb81e')
    for i, (sk, hr, sh, st) in enumerate((('#f2c4a0', '#8a5a30', '#5a4a3a', '#8a5a30'), ('#f0c090', '#2a1a14', '#7a3a3a', None), ('#f4d0b0', '#c89a50', '#3a5a6a', None))): p = person(skin=sk, hair=hr, shirt=sh, pants='#3a3430', shoes='#4a3420', style='short' if i != 1 else 'long', stache=st, scale=(1, .93, .97)[i], face='happy'); lids(p); stand(p); fm = mat('fur_', '#a88a68', 1, bump=1, bump_scale=40, sheen=.8); b = blob([((.16 * math.cos(a), .155 * math.sin(a), .255), (.05, .05, .05)) for a in np.arange(0, 6.28, .4)] + [((0, 0, .32), (.14, .14, .07))] + [((q * .165, .0, .16), (.035, .05, .08)) for q in (1, -1)], .014, 4, 'usha'); b.data.materials.append(fm); b.parent = p['head']; c = blob([((.13 * math.cos(a), .105 * math.sin(a), .50), (.05, .045, .045)) for a in np.arange(0, 6.28, .5)], .013, 4, 'colr'); c.data.materials.append(fm); c.parent = p['body']; [(setattr(m, 'rotation_euler', (pi, 0, 0)), setattr(m, 'location', (0, 0, -.20))) for e in p['elbows'] for m in (mitten(cs[i], 1.25, e),)]; P.append(p)
    from snowman import flakes, fall; F = flakes(90, 3, (3, -1.6, 7)); cam = Cam(31)
    def f(t, D):
        fall(F, t); w = t * 8
        for i, (p, x, y) in enumerate(zip(P, (0, -.78, .78), (0, .35, .35))): put(p, x, y, pi + (0, .25, -.25)[i], .05 * abs(math.sin(w * .5 + i))); [arm(p, j, 2.05 + .25 * math.sin(w + i + j * pi), -.50, .55) for j in (0, 1)]; p['head'].rotation_euler = (0, .07 * math.sin(w * .5 + i), .1 * math.sin(t * 2 + i)); blink_p(p, t, (.7 + .4 * i, 2.2))
        e = ease(t / D); cam.put(lerp((.1, -2.2, 1.45), (0, -3.2, 1.6), e), lerp((0, 0, 1.38), (0, .5, 1.26), e), None, .005, t)
    return f
def s_cats():
    """A shipment of strays."""
    harbor(); d = dexter(); wd = mat('crt', '#b8824a', .8, bump=.5, bump_scale=6, vary=.15); C_ = [Copies(cat_(c)['root']) for c in CATS]; R = random.Random(6); I = [(C_[i % 5].add((0, 0, 0), R.uniform(-.7, .7), R.uniform(.9, 1.2)), x, y, z, R.uniform(0, 6)) for i, (x, y, z) in enumerate([(-1.0, .1, .5), (1.05, .15, .5), (-1.3, .9, .98), (1.35, 1.0, .98), (-.55, -.45, 0), (.60, -.5, 0), (.15, -.62, 0), (-1.1, -.5, 0), (1.15, -.55, 0), (-.9, 1.4, .98), (.9, 1.5, .98), (-1.8, .2, 0), (1.9, .2, 0), (0, 1.6, .5)])]; [box((.85, .7, .48), (x, y, z), wd, bevel=.02) for x, y, z in ((-1.0, .25, .24), (1.05, .3, .24), (-1.2, 1.1, .24), (-1.2, 1.1, .73), (1.2, 1.2, .24), (1.2, 1.2, .73), (0, 1.7, .24))]; top = cat_('#e08a3a', .95); top['root'].parent = d['head']; top['root'].location = (0, .02, .375); top['root'].rotation_euler.z = pi; top['root'].scale = (.62,) * 3; cam = Cam(31)
    def f(t, D): [(setattr(e, 'location', (x, y, z + .07 * abs(math.sin(t * 6 + q)))), ) for e, x, y, z, q in I]; put(d, 0, .15, pi); k = ease((t - .2) / .3); [arm(d, j, .6 * k + .2, .75 * k, .7) for j in (0, 1)]; d['head'].rotation_euler = (0, .07 * math.sin(t * 5), 0); top['tail'].rotation_euler.y = .4 * math.sin(t * 6); blink_p(d, t, (.8,)); cam.put(lerp((.1, -2.3, 1.35), (0, -2.9, 1.45), ease(t / D)), (0, 0, 1.12), None, .005, t)
    return f
def s_rats():
    """The rats see the cats."""
    carib(); wd = mat('barl', '#9a6234', .7, bump=.5, bump_scale=8, vary=.2); [lathe([(.28, 0), (.34, .25), (.32, .55), (0, .55)], wd, (x, y, 0)) for x, y in ((-1.4, 1.2), (-1.0, 1.7), (1.5, 1.4))]; RT = [mouse(c, 1.15) for c in ('#8a8078', '#6a625c', '#a08a78', '#7a7068', '#8a8078')]; CT = [cat_(c, 1.35) for c in ('#e08a3a', '#5a5f6a', '#f4efe6', '#2a2a30')]; cam = Cam(31)
    def f(t, D):
        for i, m in enumerate(RT): r = m['root']; x = .95 - 1.1 * max(0, t - .35) * 1.9 - .36 * i; r.location = (x, -.35 + .22 * (i % 3), .10 * abs(math.sin(t * 17 + i)) * (t > .35)); r.rotation_euler = (.25 * (t > .35), 0, (-pi / 2 + .45) if t > .4 else .7); [setattr(a, 'rotation_euler', (-1.5 * (t > .2), 0, 0)) for a in m['arms']]; m['head'].rotation_euler = (-.15, 0, .2 * math.sin(t * 11))
        for i, c in enumerate(CT): x = 2.5 + .62 * i - 2.1 * max(0, t - .1) * .98; c['root'].location = (x, -.15 + .30 * (i % 2), .11 * abs(math.sin(t * 9 + i))); c['root'].rotation_euler = (.10 * math.sin(t * 18 + i), 0, -pi / 2 + .40); trot(c, t + i, 20, .85)
        e = ease(t / D); cam.put(lerp((.3, -2.9, .9), (-.15, -3.1, 1.0), e), (lerp(.25, -.15, e), 0, .50), None, .010, t * 2)
    return f
def s_sold2():
    """Sold."""
    carib(); c = cat_('#e08a3a', 2.4); g = stampbig('SOLD', '#1f9a4a', 1.05); go = coins(30, 1.0); cam = Cam(36)
    def f(t, D): k = ease(t / .13); c['root'].location = (0, .2, .04 * abs(math.sin(t * 8))); c['head'].rotation_euler = (-.05, .12 * math.sin(t * 6), 0); c['tail'].rotation_euler = (0, .4 * math.sin(t * 7), 0); g.location = (0, -.62, .22); g.scale = (lerp(2.6, .75, k),) * 3; g.rotation_euler = (0, .08, 0); go(t, t > .1, .9); cam.put((.1, -2.3, .85), (0, 0, .58), None, .004 + .03 * math.exp(-t * 7), t * 5)
    return f
def s_laugh():
    """Coal. To Newcastle. They can hardly stand."""
    harbor(); P = rivals(); g, o = None, None; sg = sign('COAL TO|NEWCASTLE', .17, 1.35, .52, '#fff4dc', '#2a1c14', 0, False); cam = Cam(30)
    def f(t, D):
        for i, (p, x, y, a) in enumerate(zip(P, (-.66, .0, .66), (.1, .35, .1), (pi + .2, pi, pi - .2))): w = math.sin(t * 15 + i * 2); put(p, x, y, a, .02 * abs(w)); p['body'].rotation_euler.x = (-.10 if i != 1 else .12) + .07 * w; p['head'].rotation_euler = (-.30 + .1 * w, .12 * math.sin(t * 5 + i), 0); [arm(p, j, .75 + .08 * w, .0, 1.55, .7) for j in (0, 1)]; blink_p(p, t, [.25 + .5 * q + .13 * i for q in range(5)])
        arm(P[1], 0, 1.5, -.05, .35); arm(P[1], 1, 1.5, -.05, .35); k = ease((t - .25) / .25); sg.location = (0, -.40, .92); sg.scale = (max(.001, k * (1 + .15 * math.sin(pi * k))) * .9,) * 3; sg.rotation_euler = (-.05, .04 * math.sin(t * 15), 0); e = ease(t / D); cam.put(lerp((.15, -3.0, 1.45), (-.05, -2.6, 1.42), e), (0, .1, 1.18), None, .005, t)
    return f
def s_arrive():
    """Newcastle. Strangely quiet."""
    colliery(True); s = sign('NEWCASTLE', .25, 1.75, .46, '#fff4dc', '#2a1c14', 1.55); s.location = (-.45, .9, 0); d = dexter('wow'); ct = empty(); wd = mat('crtw', '#8a5a34', .8, bump=.5, bump_scale=6, vary=.15); box((1.0, 1.1, .08), (0, 0, .42), wd, parent=ct); [box(z, l, wd, parent=ct) for z, l in (((1.0, .06, .36), (0, -.55, .62)), ((1.0, .06, .36), (0, .55, .62)), ((.06, 1.1, .36), (-.5, 0, .62)), ((.06, 1.1, .36), (.5, 0, .62)))]; [(_torus(.34, .035, (x, 0, .35), mat('whl2', '#5a3a22', .7), ct, (0, pi / 2, 0)), [box((.03, .03, .64), (x, 0, .35), mat('whl2', '#5a3a22', .7), (a, 0, 0), ct) for a in (0, pi / 3, 2 * pi / 3)]) for x in (-.56, .56)]; [setattr(e, 'parent', ct) for e in lumps(120, lambda R, i: (R.uniform(-.42, .42), R.uniform(-.47, .47), .62 + .36 * R.random() * (1 - abs(R.uniform(-.5, .5)))), (.07, .13), 4)]; [tube([(x, .5, .5), (x * .8, 1.25, .82)], .025, wd, ct) for x in (-.4, .4)]; R = random.Random(4); dl = [(ball((.03, .03, .03), (0, 0, 0), mat('tumb', '#b89a5a', 1)), ) for _ in range(0)]; cam = Cam(29)
    def f(t, D):
        x = lerp(2.6, .55, ease(t / 1.4)); w = t < 1.35; put(d, x + .55, .25, pi / 2 + .0 if 0 else -pi / 2 * -1, 0); walk(d, t, 2.0, .45) if w else stand(d); d['root'].rotation_euler.z = pi / 2; [arm(d, j, .75, .05, .55) for j in (0, 1)] if w else None; ct.location = (x - .75, .25, .015 * abs(math.sin(t * 20)) * w); ct.rotation_euler.z = -pi / 2 + pi
        k = ease((t - 1.45) / .3); d['root'].rotation_euler.z = lerp(pi / 2, pi + .15, k); (not w) and arm(d, 0, 2.25 * k, -.12 * k, 1.75 * k); d['head'].rotation_euler = (0, .12 * k, k * .7 * math.sin((t - 1.5) * 4)); blink_p(d, t, (.9, 1.9)); e = ease(t / D); cam.put(lerp((.3, -3.3, 1.35), (.15, -3.9, 1.6), e), (.12, .4, 1.15), None, .005, t)
    return f
def s_strike():
    """The miners are on strike, so the whole town wants his coal."""
    colliery(True); M = [town(0, 'sad', True), town(1, 'sad', True)]; S = [sign('STRIKE', .20, .95, .36, '#fff4dc', '#d0281e', 1.25), sign('NO|COAL', .19, .78, .50, '#fff4dc', '#2a1c14', 1.25)]; d = dexter(); cone(0, .9, .85, .8); lumps(130, heap(0, .9, .9, .85), (.07, .13), 4); B = [town(2, 'happy'), town(3, 'happy'), town(1, 'happy'), town(0, 'happy')]; go = coins(70, 1.5); tp = Copies(town(3)['root']); cam = Cam(29)
    def f(t, D):
        k = ease((t - 1.15) / .3)
        for i, (p, s, x) in enumerate(zip(M, S, (-.62, .62))): xx = x * (1 + 1.6 * k); put(p, xx, -.35 + .9 * k, pi, .03 * abs(math.sin(t * 7 + i))); arm(p, i, 1.6 + .12 * math.sin(t * 7 + i), .05, .9); arm(p, 1 - i, .2, .1, .3); s.location = (xx * .80 + (.02, -.02)[i], -.72 + .9 * k, .86 + .07 * math.sin(t * 7 + i)); p['head'].rotation_euler = (.05, .05 * math.sin(t * 5), 0); blink_p(p, t, (.6 + .2 * i,))
        put(d, 0, 1.5, pi, lerp(-.2, .25, k)); [arm(d, j, lerp(.3, 2.45, k), lerp(.1, -.55, k), .3) for j in (0, 1)]; d['head'].rotation_euler = (-.06, .08 * math.sin(t * 9) * k, 0); blink_p(d, t, (1.7, 2.5)); go(t, t > 1.35, .8)
        for i, p in enumerate(B): x = (-.95, 1.0, -.50, .55)[i]; y = (.25, .3, -.25, -.3)[i]; u = ease((t - 1.25 - .08 * i) / .5); put(p, lerp(x * 4.2, x, u), y, pi + (-.9, .9, -.7, .7)[i] * 1.6, .06 * abs(math.sin(t * 10 + i))); [arm(p, j, 1.9 + .3 * math.sin(t * 10 + i + j), -.1, .4) for j in (0, 1)]; p['root'].location.z = -9 if u <= 0 else p['root'].location.z
        e = ease(t / D); cam.put(lerp((.05, -3.5, 1.5), (0, -3.9, 2.0), ease((t - .9) / .8)), lerp((0, 0, 1.38), (0, .6, 1.18), ease((t - .9) / .8)), None, .006, t)
    return f
def study():
    sky('#cfd8e8', '#e8eef4', '#ffffff', .35); box((8, .1, 5), (0, 1.9, 2), mat('swl', '#3f6a5a', .9)); box((8, .08, .9), (0, 1.84, .45), mat('wsc', '#fff4e0', .6)); box((8, 7, .1), (0, -1, -.05), mat('sfl', '#8a5630', .5, coat=.2, bump=.2, bump_scale=5, vary=.15)); cs = ('#a8324a', '#2f5fb0', '#3f7a4a', '#c88a2a', '#5a3a6a'); R = random.Random(2); sh = mat('shf', '#6a3f22', .6)
    for z in (1.35, 1.95, 2.55): box((3.4, .32, .05), (0, 1.70, z), sh); x = -1.6; 
    for z in (1.35, 1.95, 2.55):
        x = -1.6
        while x < 1.55: w, h = R.uniform(.05, .10), R.uniform(.32, .48); box((w, .22, h), (x + w / 2, 1.68, z + .03 + h / 2), mat('bk%d' % R.randrange(5), cs[R.randrange(5)], .7), bevel=.006); x += w + .004
    area((-1.8, -2.2, 2.8), (0, 0, 1), 1.6, 125, '#fff0dc'); area((2.2, -1.6, 2.0), (0, 0, 1), 1.0, 30, '#dcebff')
def s_book():
    """A whole book, not one comma."""
    study(); d = dexter(); g = empty(); cv = mat('bcv', '#a8324a', .6); pg = mat('bpg', '#fff8e6', .8); ik = mat('ink', '#2a1c14', .8)
    for q in (1, -1): h = empty(parent=g); h.rotation_euler.z = q * .16; box((.66, .03, .92), (q * .33, .02, 0), cv, parent=h, bevel=.01); box((.62, .04, .86), (q * .315, -.01, 0), pg, parent=h, bevel=.008); L = (('NO COMMAS', 'AND NO', 'PERIODS SO', 'IT JUST', 'KEEPS GOING', 'AND GOING'), ('AND GOING', 'AND GOING', 'AND GOING', 'AND GOING', 'AND GOING', 'AND GOING'))[q > 0]; [text(l, .078, (q * .315, -.033, .34 - .13 * i), ik, parent=h, depth=.001) for i, l in enumerate(L)]
    qp = empty(); tube([(0, 0, 0), (.02, 0, .15), (.08, 0, .36)], .008, mat('qst', '#fff4e0', .6), qp); ft = ball((.045, .008, .15), (.06, 0, .27), mat('qft', '#ffffff', .8, sheen=.4), qp, (0, .22, 0)); cam = Cam(33)
    def f(t, D): put(d, 0, .55, pi); g.location = (0, -.05, .98 + .01 * math.sin(t * 3)); g.rotation_euler = (-.12, .02 * math.sin(t * 2), 0); arm(d, 0, 1.1, .05, .45); hold(d, 1, qp, 1.75 + .12 * math.sin(t * 11), .7, .30, 0, .2, .04, -.30); d['head'].rotation_euler = (.02, .05 * math.sin(t * 4), .12 * math.sin(t * 2)); blink_p(d, t, (.8, 1.9)); e = ease(t / D); cam.put(lerp((.1, -2.8, 1.5), (0, -2.0, 1.25), e), lerp((0, .2, 1.28), (0, .1, 1.12), e), None, .004, t)
    return f
def s_commas():
    """One page of spare commas and periods."""
    study(); d = dexter(); g = empty((0, -.1, .98)); pg = mat('bpg', '#fff8e6', .8); ik = mat('ink', '#2a1c14', .6); box((1.02, .03, 1.16), (0, .02, 0), mat('bcv', '#a8324a', .6), parent=g, bevel=.01); box((.96, .03, 1.10), (0, 0, 0), pg, parent=g, bevel=.008); g.rotation_euler.x = -.10; R = random.Random(7); I = []
    def mark(k):
        h = empty(); 
        if k == 0: ball((.032, .014, .032), (0, 0, 0), ik, h, seg=18); tube([(.016, 0, -.01), (.022, 0, -.045), (-.012, 0, -.085)], .014, ik, h, [1, .8, .25])
        elif k == 1: ball((.034, .014, .034), (0, 0, 0), ik, h, seg=18)
        else: ball((.026, .014, .026), (0, 0, -.045), ik, h, seg=16); tube([(0, 0, .0), (0, 0, .11)], .018, ik, h, [.6, 1.3])
        return h
    C_ = [Copies(mark(k)) for k in (0, 1, 2)]; 
    for i in range(70): r, c = divmod(i, 10); I.append((C_[(i * 7 + r) % 3 if i % 4 else 0].add((0, 0, -9), 0, 1, g), -.405 + .09 * c, -.018, .45 - .145 * r, .25 + 1.9 * R.random(), R.uniform(-1, 1)))
    cam = Cam(33)
    def f(t, D):
        for e, x, y, z, t0, r in I: u = (t - t0) / .45; e.location = (x + r * .5 * (1 - min(1, u)), y - 1.3 * (1 - min(1, u)) ** 1.5, z + 1.1 * (1 - min(1, u)) ** 1.2) if u > 0 else (0, 0, -9); e.rotation_euler = (0, 5 * r * (1 - min(1, max(0, u))), 0); s = 1 + .35 * math.sin(pi * min(1, max(0, (u - 1) / .4))); e.scale = (s,) * 3
        put(d, 0, .55, pi); w = math.sin(t * 13); k = 1 - ease((t - 2.5) / .3); arm(d, 1, 2.15 + .25 * w * k, -.25, .75 + .2 * w * k); arm(d, 0, 1.25, .05, .45); d['head'].rotation_euler = (.03, .07 * math.sin(t * 6), .1 * math.sin(t * 2)); blink_p(d, t, (.9, 2.1, 3.1)); e_ = ease(t / D); cam.put(lerp((.05, -2.3, 1.35), (0, -2.55, 1.35), e_), (0, .1, 1.18), None, .004, t)
    return f
def s_moral():
    """On a heap of gold. The rivals have stopped laughing."""
    harbor(); au = mat('gold', '#ffc22e', .2, .95); cn = Copies(cyl(.085, .018, (0, 0, 0), au)); R = random.Random(5); lathe([(1.15, 0), (.6, .36), (0, .58)], mat('gold2', '#e0a01e', .35, .9, bump=1, bump_scale=20), (0, .5, 0))
    for i in range(520): a, q = R.uniform(0, 6.28), math.sqrt(R.random()); e = cn.add((1.18 * q * math.cos(a), .5 + 1.18 * q * math.sin(a), .58 * (1 - q) + .03 * R.random() + .02), 0, 1); e.rotation_euler = (R.gauss(0, .5), R.gauss(0, .5), R.uniform(0, 6))
    d = dexter(); P = rivals('wow', 2); c = cat_('#e08a3a', 1.0); w = pan(); w.location = (.62, .35, .25); w.rotation_euler = (-.3, .5, 0); go = coins(24, 1.1, 3.4); cam = Cam(30)
    def f(t, D):
        put(d, 0, .48, pi, -.30); sit(d, .12, -1.35, 1.35); [arm(d, j, .65, .55, 1.0) for j in (0, 1)]; u = ease((t - 1.5) / .3); arm(d, 0, lerp(.65, 2.3, u), lerp(.55, -.4, u), lerp(1.0, .4, u)); d['head'].rotation_euler = (-.05, .08 * math.sin(t * 3.5), 0); blink_p(d, t, (.7, 1.9)); c['root'].location = (-.36, .02, .30); c['root'].rotation_euler.z = -.3; c['tail'].rotation_euler.y = .35 * math.sin(t * 4); c['head'].rotation_euler = (0, .1 * math.sin(t * 2), .2); go(t, 1, .35)
        for i, (p, x) in enumerate(zip(P, (-1.28, 1.28))): put(p, x, .15, pi + (.75, -.75)[i]); [arm(p, j, 2.15, -.12, 1.75) for j in (0, 1)]; p['head'].rotation_euler = (.0, .08 * math.sin(t * 2 + i), (.35, -.35)[i]); blink_p(p, t, (.5 + .5 * i, 2.2))
        e = ease(t / D); cam.put(lerp((.15, -3.0, 1.45), (0, -3.5, 1.55), e), (0, .3, 1.02), None, .004, t)
    return f
def s_cta():
    """Next cargo."""
    s = harbor(); d = dexter(); cm = [cat_(c, 1.0) for c in ('#5a5f6a', '#f4efe6')]; sg = sign('NEXT:|ICE TO|ANTARCTICA', .15, 1.15, .66, '#ffc22e', '#2a1c14', 0, False); m = mitten('#3f8fe0', 1.25, d['elbows'][1]); m.rotation_euler = (pi, 0, 0); m.location = (0, 0, -.20); cam = Cam(31)
    def f(t, D):
        s.location.x = -.3 * t; put(d, 0, .15, pi, .03 * abs(math.sin(t * 6))); k = ease((t - .1) / .3); arm(d, 0, 1.15, .0, .55); arm(d, 1, 2.3 + .2 * math.sin(t * 11), -.5, .4); sg.location = (.10, -.42, .78 + .03 * abs(math.sin(t * 6))); sg.rotation_euler = (-.05, .03 * math.sin(t * 4), 0); d['head'].rotation_euler = (-.03, .08 * math.sin(t * 5), .1 * math.sin(t * 2)); blink_p(d, t, (.8, 1.8, 2.7)); [(setattr(c['root'], 'location', (x, -.25, .03 * abs(math.sin(t * 7 + i)))), setattr(c['root'].rotation_euler, 'z', -x * .3), setattr(c['tail'].rotation_euler, 'y', .4 * math.sin(t * 5 + i)), setattr(c['head'].rotation_euler, 'y', .12 * math.sin(t * 3 + i))) for i, (c, x) in enumerate(zip(cm, (-.66, .70)))]
        e = ease(t / D); cam.put(lerp((.1, -2.9, 1.4), (0, -2.6, 1.4), e), (0, 0, 1.14), None, .004, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
