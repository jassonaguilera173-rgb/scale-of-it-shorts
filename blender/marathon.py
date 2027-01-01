"""Episode: He Finished the Olympic Marathon First. In a Car.  Usage: python marathon.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. The 1904 race outside St. Louis: dust, heat, and four runners. People are treated with respect; the events are the joke."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit2
kit2.GREY_, kit2.TAN, kit2.IVORY = (.10, .075, .06), (.34, .17, .07), (.72, .58, .40)
from people import *
from people import _torus
from octopus import world, pt, see_through, pane, blinkk
from pizza import text
from island import inst
from snore import Zs
FPS = 24
SHOTS = {'tape': 2.75, 'ride': 2.6, 'line': 3.5, 'heat': 3.0, 'water': 4.35, 'dog': 3.15, 'ninth': 1.4, 'apples': 3.0, 'nap': 1.15, 'fourth': 1.4, 'dose': 3.75, 'wobble': 2.3, 'carried': 2.05, 'broke': 2.1, 'hop': 2.45, 'moral': 2.75, 'cta': 4.1}
FAST = {'tape', 'dog', 'hop', 'ride'}
RR = lambda s: random.Random(s)
def day(): sky('#3a86dc', '#a8d0ee', '#f6ecd2', .95); sun((.70, .2, -.6), 5.4, '#ffe9c0', .015); bpy.context.scene.view_settings.exposure = .92
# ---------- runners ----------
def bib(p, n): box((.20, .012, .16), (0, .112, .30), mat('bib', '#ffffff', .8), (-.06, 0, 0), p['body'], .004); text(str(n), .125, (0, .121, .30), mat('ink', '#1f2a36', .6), (pi / 2, 0, pi), p['body'], .001)
def shorts(p, col, long=False):
    m = mat('short' + col, col, .85, sheen=.3); ball((.178, .128, .105), (0, 0, -.045), m, p['body']); [tube([(0, 0, .03), (0, .005, -.14), (0, .0, -.27 - .10 * long)], .096, m, l, [1.02, 1.0, 1.04]) for l in p['legs']]
def racer(i, face='happy'):
    """0 Lorz, 1 Taunyane, 2 Carvajal, 3 Hicks, 4+ others."""
    d = [dict(skin='#f0c6a4', hair='#6a4020', shirt='#f4f0e6', style='short'), dict(skin='#5f3a22', hair='#15100d', shirt='#e9c23a', style='curly'), dict(skin='#c98a62', hair='#1a1210', shirt='#f0ead8', style='bald', stache='#1a1210'), dict(skin='#eab894', hair='#8a5a2a', shirt='#d8dfe6', style='short', stache='#8a5a2a'), dict(skin='#f3cdb0', hair='#c8752c', shirt='#7fb8d8', style='messy'), dict(skin='#e0a882', hair='#3a2418', shirt='#d98a7a', style='short')][i % 6]
    p = person(pants=d['skin'], shoes=('#3a2a20', '#5a3d28', '#2a2320', '#3a2a20')[i % 4], sleeves=False, face=face, **d); lids(p); shorts(p, ('#2f4f8a', '#3f6a4a', '#8a7a5a', '#7a2f36', '#4a4a52', '#5a6a8a')[i % 6], i == 2); bib(p, (31, 35, 3, 20, 7, 12)[i % 6])
    if i == 2: b = ball((.20, .20, .055), (0, -.01, .300), mat('beret', '#2f3f5c', .9, sheen=.5, bump=.3), p['head'], (-.10, .10, 0)); ball((.165, .165, .10), (0, -.03, .225), mat('hair', '#1a1210', .6), p['head']); ball(.018, (0, -.01, .36), mat('beret', '#2f3f5c', .9), p['head'], seg=12)
    return p
def jog(p, t, f=1.45, i=0, a=.72):
    """Run cycle; returns the bounce."""
    w = 2 * pi * f * t + i
    for j, q in ((0, 0), (1, pi)): p['legs'][j].rotation_euler = (a * math.sin(w + q) + .10, 0, 0); p['knees'][j].rotation_euler = (-(.25 + 1.15 * max(0, math.cos(w + q))), 0, 0); arm(p, j, -.65 * a * math.sin(w + q) + .15, .10, 1.45)
    p['body'].rotation_euler = (-.10, 0, .10 * math.sin(w)); return .06 * abs(math.sin(w + .6))
def official(i=0, face='happy'):
    p = person(**[dict(skin='#eab894', hair='#d9d5cc', shirt='#3a4250', pants='#2b2f38', stache='#d9d5cc'), dict(skin='#f0c6a4', hair='#3a2418', shirt='#8a6a44', pants='#4a4038', stache='#3a2418'), dict(skin='#e0a882', hair='#8a5a2a', shirt='#4a5a46', pants='#3a3a32')][i % 3], style='short', face=face, collar='#ffffff', shoes='#22201e'); lids(p); h = p['head']; s = mat('straw', '#e9cf8a', .7, bump=.3, bump_scale=60); cyl(.235, .018, (0, -.01, .285), s, parent=h); cyl(.150, .10, (0, -.01, .335), s, parent=h); cyl(.153, .032, (0, -.01, .31), mat('hband%d' % i, ('#b5342a', '#2f4f8a', '#2b2f38')[i % 3], .6), parent=h); ball((.045, .018, .024), (.0, .118, .475), mat('bow%d' % i, ('#b5342a', '#2f4f8a', '#7a2f36')[i % 3], .6), p['body']); return p
def mutt(s=.62): d = kit2.dog(True, 22, .85); d['root'].scale = (s,) * 3; return d
def gallop(d, t, f=2.6):
    w = 2 * pi * f * t; [setattr(o.rotation_euler, 'x', .75 * math.sin(w + q)) for o, q in zip(d['legs'], (0, .5, pi, pi + .5))]; d['root'].rotation_euler.x = .07 * math.sin(w + 1); d['tail'].rotation_euler = (.3, .6 * math.sin(t * 20), 0); [setattr(e.rotation_euler, 'y', s * (.35 + .35 * math.sin(w))) for e, s in zip(d['ears'], (-1, 1))]; return .09 * max(0, math.sin(w))
# ---------- the car ----------
class Car:
    """1904 open touring car; nose to -Y. Root at ground level."""
    def __init__(s):
        s.g = g = empty(name='car'); R, B, K, L = mat('car_r', '#b8322a', .25, coat=.9), mat('brass', '#e0ad3a', .18, .95), mat('ctyre', '#e9e2d2', .8), mat('leather', '#4a2a1c', .5, bump=.3, bump_scale=20); s.b = b = empty((0, 0, .72), g); box((1.05, 2.9, .12), (0, 0, 0), mat('chas', '#2b2024', .5), parent=b, bevel=.03); s.hood = hd = empty((0, -.78, .10), b); box((.72, .74, .46), (0, -.37, .23), R, parent=hd, bevel=.07); box((.76, .07, .52), (0, -1.55, .30), B, parent=b, bevel=.03); [cyl(.012, .40, (-.27 + i * .09, -1.59, .30), mat('grl', '#5a4012', .4, .8), parent=b) for i in range(7)]
        box((1.06, .08, .52), (0, -.72, .34), R, parent=b, bevel=.03)
        for y, h in ((.10, .36), (1.02, .42)): box((1.10, .62, h), (0, y, .06 + h / 2), R, parent=b, bevel=.06); box((1.02, .54, .14), (0, y - .02, .06 + h + .05), L, parent=b, bevel=.06); box((1.06, .15, .50), (0, y + .30, .30 + h), L, (.16, 0, 0), b, .06)
        s.w = []
        for x in (-.66, .66):
            for y, r in ((-1.12, .40), (1.05, .42)):
                o = empty((x, y, r), g); s.w.append((o, r)); _torus(r - .035, .045, (0, 0, 0), K, o, (0, pi / 2, 0)); _torus(r - .085, .018, (0, 0, 0), R, o, (0, pi / 2, 0)); cyl(.065, .13, (0, 0, 0), B, parent=o, rot=(0, pi / 2, 0)); [cyl(.013, 2 * r - .12, (0, 0, 0), mat('spoke', '#e0b45a', .5), parent=o, rot=(a, 0, 0)) for a in (k * pi / 6 for k in range(6))]
            fm = mat('car_r', '#b8322a', .25, coat=.9); tube([(x, -1.58, .58), (x, -1.38, .84), (x, -1.0, .90), (x, -.62, .62)], .05, fm, g, [.8, 1, 1, .8]); tube([(x, .60, .60), (x, .82, .88), (x, 1.2, .92), (x, 1.55, .66)], .05, fm, g, [.8, 1, 1, .8])
        for x in (-.44, .44): o = cyl(.115, .12, (x, -1.60, .52), B, .09, b, (pi / 2, 0, 0)); cyl(.095, .01, (x, -1.665, .52), mat('hl', '#fff6d8', .1, emit=1.2), parent=b, rot=(pi / 2, 0, 0))
        st = empty((.24, -.42, .62), b); st.rotation_euler = (-.65, 0, 0); _torus(.165, .016, (0, 0, .0), mat('whl', '#2b2024', .4), st); cyl(.014, .5, (0, 0, -.25), B, parent=st); [box((.32, .018, .012), (0, 0, 0), B, (0, 0, a), st) for a in (0, pi / 2)]; s.st = st; s.driver = None
    def drive(s): p = s.driver = person(skin='#e0a882', hair='#3a2418', shirt='#d9cba8', pants='#8a7a5a', shoes='#3a2418', style='short', stache='#3a2418', cap='#d9cba8'); lids(p); g, gl = mat('gfr', '#8a6a2a', .25, .9), mat('ggl', '#2b4a55', .05, coat=1); [(_torus(.045, .010, (q * .06, .155, .155), g, p['head'], (pi / 2, 0, -q * .3)), ball((.040, .012, .040), (q * .06, .155, .155), gl, p['head'], (0, 0, -q * .3), seg=20)) for q in (1, -1)]; p['root'].parent = s.b; p['root'].location = (.24, .14, -.34); p['root'].rotation_euler.z = pi; sit(p, .06, -1.3, 1.45); [arm(p, i, 1.05, -.02, .45) for i in (0, 1)]; return p
    def roll(s, d, t, k=1.0): [setattr(o.rotation_euler, 'x', d / r) for o, r in s.w]; s.b.location.z = .72 + .018 * k * math.sin(t * 22); s.b.rotation_euler = (.012 * k * math.sin(t * 17), .018 * k * math.sin(t * 13), 0)
def dustm(c='#e2c99c'): m = mat('dust' + c, c, 1, sss=.4, emit=.05); see_through(m, m.node_tree.nodes['Principled BSDF'].outputs[0], .35 if c[1] == '4' else .68); bpy.context.scene.cycles.transparent_max_bounces = 24; return m
class Dust:
    def __init__(s, n=26, seed=1, c='#e2c99c'): R = RR(seed); n *= 2; m = dustm(c); s.o = [(ball(1, (0, 0, -99), m, seg=16), R.random(), R.uniform(-1, 1), R.uniform(.6, 1.4)) for _ in range(n)]
    def put(s, t, at, d=(0, 1, 0), far=3.0, wide=.7, size=.32, rate=1.1, k=1.0):
        for o, q, w, v in s.o: a = (t * rate + q) % 1; o.location = Vector(at) + Vector(d) * far * a + Vector((w * wide * (.5 + a), 0, (.04 + .30 * a * v))) if abs(d[1]) > .5 else Vector(at) + Vector(d) * far * a + Vector((0, w * wide * (.5 + a), (.04 + .30 * a * v))); o.scale = (max(.001, .62 * size * v * (.35 + a) * (1 - a) * 1.6 * k),) * 3
# ---------- places ----------
def merge(g):
    """Join an empty's mesh children into one object at the same place (fast to copy hundreds of times)."""
    import bmesh
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new(); ms = []
    for c in list(g.children):
        me = bpy.data.meshes.new_from_object(c.evaluated_get(dg)); me.transform(g.matrix_world.inverted() @ c.matrix_world); q = me.materials[0]; q in ms or ms.append(q); i = ms.index(q); [setattr(f, 'material_index', i) for f in me.polygons]; bm.from_mesh(me); bpy.data.objects.remove(c)
    me = bpy.data.meshes.new('merged'); bm.to_mesh(me); [me.materials.append(m) for m in ms]; [setattr(f, 'use_smooth', True) for f in me.polygons]; o = bpy.data.objects.new('merged', me); bpy.context.collection.objects.link(o); o.location = g.location; return o
def corn(spots, seed=1):
    m = mat('corn', '#7fa23a', .8, vary=.3, sss=.1); y_ = mat('tass', '#e0c26a', .8); R = RR(seed); P = []
    for k in range(3):
        g = empty((0, 0, -60)); cyl(.018, 1.7, (0, 0, .85), m, parent=g)
        for i in range(8): a = i * 2.4 + k; z = .35 + i * .17; me = bpy.data.meshes.new('lf'); c, s = math.cos(a), math.sin(a); L = .62; v = [(q * L * c - w * s, q * L * s + w * c, z + .42 * q - .62 * q * q) for q, h in ((0, .03), (.35, .05), (.7, .035), (1, .0)) for w in (-h, h)]; me.from_pydata(v, [], [(j, j + 1, j + 3, j + 2) for j in (0, 2, 4)]); me.materials.append(m); o = bpy.data.objects.new('lf', me); bpy.context.collection.objects.link(o); o.parent = g
        ball((.03, .03, .13), (0, 0, 1.78), y_, g, seg=10); P.append(merge(g))
    for i, (x, y) in enumerate(spots): inst(P[i % 3], (x, y, 0), R.uniform(0, 6), R.uniform(.85, 1.12))
def fence(x, y0, y1): w = mat('fence', '#a88a60', .9, bump=.5, vary=.3); n = int((y1 - y0) / 2.2) + 1; [cyl(.06, 1.15, (x, y0 + i * 2.2, .57), w) for i in range(n)]; [box((.05, y1 - y0, .11), (x, (y0 + y1) / 2, z), w) for z in (.45, .88)]
def road(field=True, seed=2, trees_=True):
    """Dusty country road running away along +Y."""
    day(); box((240, 260, .2), (0, 90, -.1), mat('dry', '#c9b25a', .95, vary=.35, bump=.5, bump_scale=5)); box((4.6, 240, .04), (0, 90, .01), mat('dirt', '#dcb989', .95, vary=.2, bump=.4, bump_scale=4)); [box((.35, 240, .012), (x, 90, .034), mat('rut', '#c39d6a', .95, vary=.3)) for x in (-.75, .75)]; R = RR(seed); [ball((R.uniform(22, 40), 16, R.uniform(4, 8)), (-90 + i * 26, 95 + R.uniform(-8, 20), -1.5), mat('hill%d' % (i % 2), ('#a8a850', '#8f9f4a')[i % 2], .95, vary=.25, bump_scale=.3)) for i in range(8)]
    if field: corn([(q * (4.0 + .75 * i), -1 + j * .8) for q in (1, -1) for i in range(4) for j in range(28)], seed)
    else: fence(-3.4, -2, 30); fence(3.4, -2, 30)
    if trees_: [tree((x, y, 0), h, None, i, '#5f8a34') for i, (x, y, h) in enumerate(((-9, 30, 7), (10, 36, 8), (-14, 44, 8), (15, 50, 9), (3, 70, 8), (-4.5, 62, 7)))]
def sunny(loc=(0, 40, 14), r=3): y_ = mat('sunb', '#ffd23f', .5, emit=2.2); g = empty(loc); ball(r, (0, 0, 0), y_, g); return g
def arch(y=8, t='FINISH'): w = mat('arw', '#fffaf0', .6); [box((.3, .3, 3.9), (x, y, 1.95), w, bevel=.03) for x in (-2.7, 2.7)]; box((5.9, .14, .95), (0, y, 3.75), mat('banr', '#b5342a', .6), bevel=.03); text(t, .68, (0, y - .09, 3.74), mat('wtt', '#ffffff', .6, emit=.25), depth=.006); return w
def stadium(people_=True, seed=3, y0=8):
    """Track, finish arch, and two stands of spectators."""
    day(); box((200, 200, .2), (0, 60, -.1), mat('infield', '#8fae4a', .95, vary=.3, bump=.4, bump_scale=5)); box((5.6, 120, .04), (0, 40, .01), mat('track', '#c98a5a', .95, vary=.15, bump=.3, bump_scale=6)); ln = mat('lane', '#fff6e6', .8); [box((.07, 120, .01), (x, 40, .035), ln) for x in (-2.7, 0, 2.7)]; wd = mat('stand', '#c9a878', .8, bump=.3); [box((.9, 34, .45 + i * .45), (q * (4.1 + i * .9), 16, (.45 + i * .45) / 2), wd) for q in (1, -1) for i in range(5)]; [box((.08, 34, .5), (q * 3.55, 16, .7), mat('rail', '#ffffff', .6)) for q in (1, -1)]; [(cyl(.05, 3.6, (q * 8.6, 4 + i * 6, 4.0), ln), box((.9, .03, .55), (q * 8.6 + .46, 4 + i * 6, 5.5), mat('flag%d' % (i % 3), ('#b5342a', '#2f5fa8', '#ffd23f')[i % 3], .7))) for q in (1, -1) for i in range(5)]
    L = []
    if people_:
        P = []; C = [('#f4f0e6', '#f0c6a4', '#3a2418'), ('#8a6a44', '#8a5636', '#1a1210'), ('#c98a8a', '#e0a882', '#8a5a2a'), ('#4f6f9a', '#c98a62', '#2a1710'), ('#d9c19a', '#f3cdb0', '#c8752c'), ('#5a7a5a', '#6b4226', '#1a1210')]
        for i, c in enumerate(C): p = person(shirt=c[0], skin=c[1], hair=c[2], style=('short', 'bun', 'long')[i % 3]); stand(p); s = mat('straw', '#e9cf8a', .7); (i % 2 == 0) and (cyl(.23, .018, (0, -.01, .285), s, parent=p['head']), cyl(.15, .10, (0, -.01, .335), s, parent=p['head'])); [arm(p, k, 2.85, -.40, .2) for k in ((0, 1) if i % 3 else (0,))]; P.append(p)
        R = RR(seed)
        for q in (1, -1):
            for r in range(4):
                for k in range(13): p = clone_p(P[R.randrange(6)]); p['root'].location = (q * (4.1 + r * .9), 10.5 + k * 1.5 + R.uniform(-.3, .3), .45 + r * .45); p['root'].rotation_euler.z = q * pi / 2 + q * .55; L.append((p, p['root'].location.z, R.uniform(0, 6)))
        [setattr(p['root'], 'location', (0, -90, 0)) for p in P]
    return L
def bounce(L, t, a=.14): [setattr(p['root'].location, 'z', z + a * abs(math.sin(t * 7 + q))) for p, z, q in L]
def card(n, col='#b5342a'): g = empty(); box((.62, .03, .72), (0, 0, 0), mat('paper', '#fffdf4', .8), parent=g, bevel=.01); text(n, .52, (0, -.02, .0), mat('cd' + col, col, .6), parent=g, depth=.003); cyl(.018, .75, (0, .02, -.68), mat('stick', '#b98a58', .7), parent=g); return g
# ---------- shots ----------
def s_tape():
    L = stadium(); arch(7.5); p = racer(0); tp = mat('tape', '#ffffff', .6, emit=.25); A = [tube([(q * 2.6, 4.2, 1.25), (q * 1.4, 4.2, 1.24), (q * .02, 4.2, 1.25)], .022, tp) for q in (1, -1)]; B = [tube([(q * .1, 0, 0), (q * .5, .35, .10), (q * .75, .75, -.05), (q * 1.1, 1.1, .10), (q * 1.3, 1.5, -.02)], .022, tp) for q in (1, -1)]; O = [official(0), official(1)]; D = Dust(14, 2, '#d9a878'); cam = Cam(33)
    def f(t, T):
        y = 9.6 - 4.1 * t; hit = (9.6 - 4.25) / 4.1; br = t > hit; z = jog(p, t, 1.5); p['root'].location = (0, y, .03 + z); p['root'].rotation_euler.z = pi; u = ease((t - hit + .25) / .25); [arm(p, i, lerp(.2, 2.75, u), lerp(.1, -.48, u), lerp(1.4, .15, u)) for i in (0, 1)] if u > 0 else None; p['head'].rotation_euler = (.12 * u, 0, 0); blink_p(p, t, (.6, 1.9)); [setattr(o, 'hide_render', br) for o in A]; [(setattr(o, 'hide_render', not br), setattr(o, 'location', (0, y + .1, 1.27 + z))) for o in B]; bounce(L, t, .18); D.put(t, (0, y + .2, 0), size=.22, far=2)
        for i, q in enumerate(O): stand(q); q['root'].location = ((-1.9, 1.95)[i], (3.6, 3.9)[i], .03); q['root'].rotation_euler.z = pi + (.8, -.8)[i]; [arm(q, j, 1.2, -.1, 1.1, .45 - .3 * abs(math.sin(t * 11))) for j in (0, 1)]; q['head'].rotation_euler.z = (.2, -.2)[i]; blink_p(q, t, (1.2 + i * .3,))
        cam.put(lerp((.9, -1.6, 1.0), (.25, -3.4, 1.35), ease(t / T)), lerp((0, 7, 1.9), (0, 4, 1.55), ease(t / T)), None, .02, t * 2)
    return f
def s_ride():
    """Some miles earlier: feet up, hat off, waving at the scenery."""
    road(); C = Car(); d = C.drive(); p = racer(0); p['root'].parent = C.b; p['root'].location = (-.30, 1.10, -.12); p['root'].rotation_euler.z = pi; D = Dust(34, 4); cam = Cam(34)
    def f(t, T):
        y = 9.0 - 1.6 * t; C.g.location = (0, y, .03); C.roll(-t * 6.5, t); sit(p, .10, -.45, 1.55); arm(p, 0, 2.35, .50, 1.6); u = ease((t - .5) / .25); arm(p, 1, lerp(.5, 2.8, u), lerp(.2, -.35 - .25 * math.sin(t * 9), u), .25); p['body'].rotation_euler.x = .22; p['head'].rotation_euler = (-.10, .06 * math.sin(t * 4), .25 * math.sin(t * 1.8)); blink_p(p, t, (.8, 1.9)); d['head'].rotation_euler = (0, .04 * math.sin(t * 17), -.2); C.st.rotation_euler.y = .1 * math.sin(t * 5); D.put(t, (0, y + 1.5, 0), far=5, wide=1.0, size=.55); cam.put(lerp((-2.1, 2.6, 2.45), (-1.7, .9, 2.3), ease(t / T)), lerp((.0, y + .3, 1.45), (.0, y + .3, 1.5), ease(t / T)), None, .04, t * 4)
    return f
def s_line():
    """Four men on one start line."""
    L = stadium(); arch(9.5, 'START'); P = [racer(i) for i in (2, 1, 3, 0)]; a = ball(.055, (0, 0, 0), mat('apple', '#d8342a', .25, coat=.6)); cam = Cam(36, 8)
    def f(t, T):
        x = lerp(-1.25, 1.35, ease((t - .3) / (T - .7)))
        for i, p in enumerate(P): stand(p); p['root'].location = (-1.35 + i * .9, 5.0, .03); p['root'].rotation_euler.z = pi; n = math.sin(t * 5 + i * 1.3); arm(p, 0, .15, .12, 1.0 + .2 * n); arm(p, 1, .15, .12, 1.0 - .2 * n); p['root'].location.z += .02 * abs(n); blink_p(p, t, (.5 + i * .6, 2.6 + i * .15))
        arm(P[0], 1, 1.1, -.1, 1.75, -.3); bpy.context.view_layer.update(); a.location = P[0]['elbows'][1].matrix_world @ Vector((0, .05, -.33)); P[0]['head'].rotation_euler = (-.12, .1 * math.sin(t * 4), .2); P[1]['head'].rotation_euler = (.0, 0, .4 * ease((t - .9) / .2) - .4 * ease((t - 1.9) / .2)); P[2]['body'].rotation_euler.y = .05 * math.sin(t * 2.5); P[2]['head'].rotation_euler = (.0, -.10 * math.sin(t * 2.5), 0); P[3]['head'].rotation_euler = (.0, .12, .5 * ease((t - 2.1) / .2)); arm(P[3], 1, lerp(.15, .95, ease((t - 2.2) / .2)), .1, lerp(1.0, 2.1, ease((t - 2.2) / .2)), -.2); bounce(L, t, .08); cam.put((x, 2.15, 1.52), (x * .98, 5, 1.38), (x, 5, 1.4), .008, t)
    return f
def s_heat():
    """90 degrees, and no shade for miles."""
    road(False, trees_=False); S = sunny((3.2, 42, 15.5), 3.3); P = [racer(i, 'sad') for i in (3, 4, 1)]; T_ = empty((-.92, 3.1, 0)); cyl(.06, 1.3, (0, 0, .65), mat('fence', '#a88a60', .9), parent=T_); box((.62, .07, 1.75), (0, 0, 2.05), mat('tbd', '#fffdf4', .6), parent=T_, bevel=.05); rd = mat('tred', '#e0322a', .3, coat=.6, emit=.2); gl = mat('tgl', '#dfe6ea', .3); ball(.13, (0, -.06, 1.42), rd, T_, seg=32); cyl(.048, 1.18, (0, -.05, 2.05), gl, parent=T_); m = cyl(.038, 1, (0, -.065, 1.9), rd, parent=T_); [box((.13, .01, .015), (.15, -.045, 1.62 + i * .125), mat('ink', '#1f2a36', .6), parent=T_) for i in range(9)]; text('90', .17, (-.18, -.05, 2.40), mat('tredt', '#e0322a', .6), parent=T_, depth=.002); dm = mat('sweat', '#a8e0ff', .05, coat=1); W = [(ball((.014, .014, .022), (0, 0, -9), dm, seg=10), i % 3, RR(i).uniform(-1, 1), RR(i + 50).random()) for i in range(21)]; D = Dust(22, 5); cam = Cam(34)
    def f(t, T):
        h = .05 + 1.02 * ease((t - .9) / 1.1); m.dimensions.z = h; m.location.z = 1.46 + h / 2; S.scale = (1 + .04 * math.sin(t * 6),) * 3
        for i, p in enumerate(P): y = (5.6, 6.9, 8.2)[i] - .9 * t; x = (.38, 1.15, .02)[i]; z = jog(p, t, 1.15, i * 1.7, .5); p['root'].location = (x, y, .03 + z); p['root'].rotation_euler.z = pi; p['body'].rotation_euler.x = -.22; p['head'].rotation_euler = (-.05, .18 * math.sin(t * 3 + i), 0); blink_p(p, t, (.7 + i * .3, 2.0 + i * .2))
        bpy.context.view_layer.update()
        for o, i, s, q in W: a = (t * 1.6 + q) % 1; o.location = P[i]['head'].matrix_world @ Vector((s * .2, .05, .28)) + Vector((s * .35 * a, 0, .25 * a - .9 * a * a))
        D.put(t, (.4, 8 - .9 * t, 0), size=.28, far=4, wide=1.4); cam.put(lerp((.1, -2.9, 1.5), (0, -2.1, 1.6), ease(t / T)), lerp((.0, 8, 2.7), (.0, 8, 2.2), ease(t / T)), None, .015, t)
    return f
def s_water():
    """One well. Thirty-two thirsty people."""
    road(False, seed=5); st = mat('wstone', '#a9a497', .95, bump=.8, bump_scale=4, vary=.35); w = empty((-.55, 3.6, 0)); lathe([(.50, 0), (.62, 0), (.62, .78), (.50, .78), (.50, .1)], st, parent=w); [cyl(.045, 1.35, (x, 0, 1.4), mat('fence', '#a88a60', .9), parent=w) for x in (-.56, .56)]; rf = mat('wrf', '#8a4a34', .8, bump=.5); [box((1.45, .72, .05), (0, q * .28, 2.22), rf, (-q * .62, 0, 0), w) for q in (1, -1)]; cyl(.05, 1.1, (0, 0, 1.72), mat('fence', '#a88a60', .9), parent=w, rot=(0, pi / 2, 0)); bk = empty((0, 0, 1.0), w); lathe([(0, 0), (.11, 0), (.145, .24), (.13, .24), (.10, .03), (0, .03)], mat('bkt', '#b98a58', .7, bump=.4), parent=bk); cyl(.125, .01, (0, 0, .20), mat('wat', '#5fc4ee', .05, coat=1), parent=bk); rp = cyl(.010, 1, (0, 0, 1.4), mat('rope_', '#e0cf9a', .9), parent=w); sg = empty((-.55, 2.92, .48)); box((.92, .04, .34), (0, 0, 0), mat('paper', '#fffdf4', .8), parent=sg, bevel=.01); text('WATER', .20, (0, -.025, 0), mat('sgb', '#2f6fc0', .6), parent=sg, depth=.002); P = [racer(i, 'sad') for i in (4, 1, 3, 5, 0)]; Q = [(P[0], 0)]; L = []
    for k in range(31): p = P[k % 5] if k < 5 else clone_p(P[(k * 3) % 5]); L.append(p)
    cam = Cam(34)
    def f(t, T):
        for k, p in enumerate(L):
            a = k * .62; x = .45 + .42 * math.sin(a * .75) + .035 * k; y = 3.3 + k * .74; k < 5 and (stand(p), [arm(p, j, .15, .1, .2) for j in (0, 1)]); p['root'].location = (x, y, .03 + .015 * abs(math.sin(t * 3 + k))); p['root'].rotation_euler.z = (pi / 2 - .1) if k == 0 else pi + .25 * math.sin(k * 1.7); p['root'].rotation_euler.y = .05 * math.sin(t * 2 + k * 1.3)
        p = L[0]; u = ease((t - .5) / .6); arm(p, 0, .95, .0, .5); arm(p, 1, .95, .0, .5); p['body'].rotation_euler.x = -.25; [blink_p(q, t, (.8 + i * .5, 3.0 + i * .2)) for i, q in enumerate(P)]; [setattr(q['head'], 'rotation_euler', (0, .1 * math.sin(t * 2 + i), .45 * math.sin(t * 1.4 + i * 2))) for i, q in enumerate(P[1:])]; z = lerp(.55, 1.05, u); bk.location.z = z; rp.scale.z = 1.70 - z - .2; rp.location.z = (1.70 + z + .2) / 2; e = ease(t / T); cam.put(lerp((-.35, .55, 1.35), (.2, -2.9, 3.6), e), lerp((-.45, 3.6, 1.05), (.75, 9.5, .55), e), None, .012, t)
    return f
def s_dog():
    """A mile off course, through the corn."""
    road(); corn([(x * .62 - 3.2, 9 + j * .7) for x in range(11) for j in range(8) if abs(x * .62 - 3.2) > .55], 9); p = racer(1, 'wow'); d = mutt(.68); D = Dust(20, 6); R = RR(3); K = [(ball((.05, .012, .02), (0, 0, -9), mat('corn', '#7fa23a', .8), seg=8), R.uniform(-1, 1), R.random(), R.uniform(.5, 1.5)) for _ in range(26)]; cam = Cam(33)
    def f(t, T):
        y = 12.0 - 2.9 * t; x = .55 * math.sin(t * 1.9); z = jog(p, t, 1.9, 0, .85); p['root'].location = (x, y, .03 + z); p['root'].rotation_euler.z = pi + .25 * math.cos(t * 1.9); lk = ease((t - .9) / .2) * (1 - ease((t - 1.6) / .2)); p['head'].rotation_euler = (.03, 0, .9 * lk); blink_p(p, t, (.7, 2.1)); yd = y + .95 + .15 * math.sin(t * 3); xd = .55 * math.sin((t - .35) * 1.9) + .62; d['root'].location = (xd, yd, .04 + gallop(d, t)); d['root'].rotation_euler.z = -.2 * math.cos(t * 1.9); d['head'].rotation_euler = (.1 * math.sin(t * 30), 0, 0); d['tongue'].location.x = .02 * math.sin(t * 20); D.put(t, (x, y + .5, 0), size=.24, far=2.5)
        for o, s, q, v in K: a = (t * 1.2 + q) % 1; o.location = (x + s * (.4 + a), y + 1.0 + a, .5 + v * a * 1.6 - 1.6 * a * a); o.rotation_euler = (a * 12, a * 9, s); o.hide_render = y < 7.5
        cam.put((lerp(.7, .3, t / T), y - lerp(4.6, 3.3, ease(t / T)), lerp(.8, 1.0, t / T)), (x * .6 + .12, y + .4, 1.0), None, .04, t * 4)
    return f
def finish(n, i, face='happy', extra=None):
    L = stadium(); arch(8.5); p = racer(i, face); o = official(1); c = card(n); cam = Cam(36)
    def g(t, T):
        y = 7.2 - 1.9 * t; z = jog(p, t, 1.35, 0, .6); p['root'].location = (-.45, y, .03 + z); p['root'].rotation_euler.z = pi; blink_p(p, t, (.5, 1.0)); stand(o); o['root'].location = (.60, 4.6, .03); o['root'].rotation_euler.z = pi - .25; u = ease((t - .1) / .2); arm(o, 1, lerp(.3, 2.2, u), -.1, .6); o['head'].rotation_euler.z = -.4; blink_p(o, t, (.8,)); bpy.context.view_layer.update(); c.location = o['elbows'][1].matrix_world @ Vector((0, .03, -.28)) + Vector((-.02, -.05, .72)); c.rotation_euler = (0, .06 * math.sin(t * 7), 0); bounce(L, t, .12); cam.put(lerp((.15, .1, 1.45), (.12, -.3, 1.45), t / T), (.12, 5, 1.5), None, .012, t * 2); extra and extra(t, T, p, y)
    return g
def s_ninth():
    d = mutt(.68); b = [None]
    def ex(t, T, p, y): d['root'].location = (-1.15, y + .35, .04 + gallop(d, t, 2.2) * .6); d['root'].rotation_euler.z = 0; d['head'].rotation_euler = (-.1, .15 * math.sin(t * 6), .5); arm(p, 0, .6, .2, .9)
    return finish('9', 1, 'happy', ex)
def appletree(x, y): tree((x, y, 0), 4.6, None, 11, '#5f8a34'); R = RR(8); m = mat('apple', '#d8342a', .25, coat=.6); [ball(.075, (x + R.uniform(-.95, .95), y - R.uniform(.45, 1.0), R.uniform(2.3, 3.6)), m, seg=16) for _ in range(20)]; return m
def apple(rot=False): g = empty(); ball((.075, .075, .07), (0, 0, 0), mat('applr' if rot else 'apple', '#8a5a2a' if rot else '#d8342a', .3, coat=.5, vary=.3 if rot else 0), g, seg=24); cyl(.006, .05, (0, 0, .085), mat('stick', '#5a3d28', .7), parent=g); ball((.03, .008, .015), (.03, 0, .10), mat('mint', '#4fae4a', .6), g, (0, -.5, 0), seg=10); return g
def s_apples():
    """Free apples. Then a worm says hello."""
    road(False, seed=7); appletree(-.1, 4.1); p = racer(2); A = apple(); B = apple(True); wm = mat('worm', '#8fd05a', .4, coat=.4); W = empty(parent=B); [ball(.020, (-.02, -.05 - .006 * i, .03 + .022 * i), wm, W, seg=14) for i in range(4)]; ek = mat('ad', '#0a0a0a', .1); [ball(.005, (-.02 + s * .009, -.086, .102), ek, W, seg=8) for s in (1, -1)]; gr = mat('sick', '#a8c060', .6, sss=.2); [inst_(x, y) for x, y in ((-.8, 2.6), (.75, 2.5), (.5, 2.2), (-.5, 2.1))]; cam = Cam(38, 6); base = tuple(p['skin'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value); sk = p['skin'].node_tree.nodes['Principled BSDF'].inputs['Base Color']; fixed = not sk.is_linked
    def f(t, T):
        stand(p); p['root'].location = (0, 2.7, 0); p['root'].rotation_euler.z = pi; bad = t > 1.75; A.hide_render = B.hide_render = False; ch = max(0, math.sin(t * 15)) * (t < 1.5); up = 1 - ease((t - 1.5) / .25) * .55; arm(p, 1, 1.15, -.1, 1.75 * up, -.35); arm(p, 0, .5, .3, 1.4); bpy.context.view_layer.update(); h = p['elbows'][1].matrix_world @ Vector((0, .06, -.34)); A.location = h if not bad else (0, 0, -9); B.location = h if bad else (0, 0, -9); B.rotation_euler.z = .1; W.scale = (1, 1, max(.01, ease((t - 1.85) / .2) * (1 + .15 * math.sin(t * 14)))); p['head'].rotation_euler = (-.05 * ch - .18 * bad, .08 * math.sin(t * 5), .15 + .05 * bad); g = ease((t - 2.1) / .5); fixed and setattr(sk, 'default_value', tuple(x * (1 - .75 * g) + y * .75 * g for x, y in zip(base, rgb('#a8c060')))); blink_p(p, t, (.6, 1.95, 2.1, 2.7)); cam.put(lerp((.3, -.9, 1.5), (.02, .35, 1.48), ease(t / T)), lerp((0, 2.8, 1.65), (0, 2.8, 1.42), ease(t / T)), (0, 2.5, 1.4), .008, t)
    return f
def inst_(x, y): a = apple(True); a.location = (x, y, .07); a.rotation_euler = (.5, .4, x * 5); return a
def s_nap():
    road(False, seed=7); appletree(-.3, 4.1); p = racer(2); Z = Zs(4, .20); S = [ball((.050, .034, .056), (q * .062, .140, .155), p['skin'], p['head'], (0, 0, -q * .3), seg=28) for q in (1, -1)]; [tube([(q * .026, .176, .146), (q * .062, .178, .134), (q * .098, .160, .146)], .006, mat('lash', '#2a1a14', .7), p['head']) for q in (1, -1)]; [inst_(x, y) for x, y in ((-.7, 2.3), (.9, 2.2), (.6, 2.0))]; cam = Cam(36)
    def f(t, T):
        k = .5 + .5 * math.sin(t * 4); p['root'].location = (.05, 3.55, -.60); p['root'].rotation_euler.z = pi - .15; sit(p, .12, -.25, 1.50); p['body'].rotation_euler.x = .42; p['head'].rotation_euler = (-.12, .25, 0); [arm(p, i, .55, .05, 1.45, (.45, -.45)[i]) for i in (0, 1)]; p['body'].scale = (1, 1 + .06 * k, 1); Z.put(t + 2, (.25, 3.2, 1.15), .6, .9); cam.put(lerp((.5, -.2, 1.25), (.35, .1, 1.2), t / T), (.05, 3.3, .88), None, .008, t)
    return f
def s_fourth():
    def ex(t, T, p, y): u = ease((t - .15) / .2); arm(p, 0, lerp(.2, 2.9, u), lerp(.1, -.45, u), .5); arm(p, 1, lerp(.2, 2.9, u), lerp(.1, -.45, u), .5); p['head'].rotation_euler = (.15 * u, .1, 0)
    return finish('4', 2, 'happy', ex)
def bottle(): g = empty(); lathe([(0, 0), (.055, 0), (.06, .02), (.06, .13), (.022, .18), (.022, .22), (0, .22)], mat('bott', '#6a3a8a', .1, coat=1), parent=g); box((.085, .01, .085), (0, -.058, .075), mat('paper', '#fffdf4', .8), parent=g); text('RAT', .034, (0, -.066, .092), mat('sgi', '#b5342a', .6), parent=g, depth=.0006); text('POISON', .018, (0, -.066, .058), mat('ink', '#1f2a36', .6), parent=g, depth=.0006); cyl(.024, .035, (0, 0, .232), mat('cork', '#c9a06a', .9), parent=g); return g
def s_dose():
    """His own team. His own team!"""
    road(); p = racer(3, 'sad'); O = [official(0), official(1)]; b = bottle(); b.scale = (2.0,) * 3; sp = empty(); m = mat('silver', '#d5dde4', .2, .9); ball((.045, .07, .018), (0, 0, 0), m, sp, seg=24); cyl(.009, .30, (0, .21, .01), m, parent=sp, rot=(pi / 2 - .03, 0, 0)); lq = ball((.036, .056, .012), (0, 0, .012), mat('liq', '#8fe05a', .1, coat=1, emit=.5), sp, seg=20); D = Dust(18, 7); cam = Cam(37)
    def f(t, T):
        y0 = 7.6 - 1.0 * t; z = jog(p, t, 1.2, 0, .5); p['root'].location = (0, y0, .03 + z); p['root'].rotation_euler.z = pi; op = ease((t - 1.2) / .3) * (1 - ease((t - 2.3) / .2)); p['head'].rotation_euler = (.05 + .15 * op, .12 * math.sin(t * 2.5), 0); blink_p(p, t, (.6, 2.25, 2.4, 3.3))
        for i, q in enumerate(O): zz = jog(q, t, 1.35, i * 2 + 1, .55); q['root'].location = ((-.66, .70)[i], y0 + (.10, .05)[i], .03 + zz); q['root'].rotation_euler.z = pi + (.45, -.45)[i]; q['head'].rotation_euler.z = (.35, -.35)[i]; blink_p(q, t, (1.0 + i * .4, 2.8))
        u = ease((t - .9) / .35); arm(O[1], 1, 1.25, .0, lerp(1.1, .25, u), -.15); arm(O[0], 1, 1.15, .0, .9, -.1); arm(O[0], 0, .6, .1, 1.0); bpy.context.view_layer.update(); hp = p['head'].matrix_world @ Vector((0, .22, .06)); h1 = O[1]['elbows'][1].matrix_world @ Vector((0, .03, -.29)); dv = lerp((.30, -.18, -.12), (.03, -.02, .0), ease((t - 1.1) / .4)); bk = ease((t - 2.2) / .3); tip = Vector(hp) + Vector(dv) + Vector((.25, -.1, -.05)) * bk; sp.location = tip; v = (h1 - tip); sp.rotation_mode = 'QUATERNION'; sp.rotation_quaternion = v.to_track_quat('Y', 'Z'); lq.hide_render = t > 2.2; b.location = O[0]['elbows'][1].matrix_world @ Vector((0, .03, -.30)) + Vector((-.10, -.05, -.18)); b.rotation_euler = (0, .08 * math.sin(t * 8), .15); D.put(t, (0, y0 + .6, 0), size=.26, far=3, wide=1.2); e = ease(t / T); cam.put((lerp(-.25, .05, e), y0 - lerp(4.1, 3.5, e), 1.5), (.0, y0, lerp(1.30, 1.38, e)), None, .02, t * 3)
    return f
def s_wobble():
    """Seeing stars, and two of everything."""
    road(); p = racer(3, 'wow'); O = [official(0, 'sad'), official(1, 'sad')]; from mayor import star; S = [star(.085, (0, 0, 0), mat('stary', '#ffd23f', .4, emit=.8), None, .018) for _ in range(6)]; D = Dust(18, 8); cam = Cam(35)
    def f(t, T):
        y = 7.0 - .8 * t; x = .32 * math.sin(t * 3.2); z = jog(p, t, .95, 0, .45); p['root'].location = (x, y, .03 + z); p['root'].rotation_euler = (0, -.22 * math.cos(t * 3.2), pi + .3 * math.sin(t * 2.1)); [arm(p, i, .9 + .5 * math.sin(t * 5 + i * 2), .5, .4) for i in (0, 1)]; p['head'].rotation_euler = (.12 * math.sin(t * 4), .32 * math.sin(t * 3.2 + 1), 0); blink_p(p, t, (.5, .72, 1.5)); bpy.context.view_layer.update(); hp = p['head'].matrix_world @ Vector((0, 0, .42))
        for i, o in enumerate(S): a = t * 4.5 + i * pi / 3; o.location = hp + Vector((.34 * math.cos(a), .34 * math.sin(a), .03 * math.sin(a * 2))); o.rotation_euler.z = a * .5
        for i, q in enumerate(O): zz = jog(q, t, 1.2, i * 2 + 1, .5); q['root'].location = ((-.95, .98)[i] + .5 * x, y + .25, .03 + zz); q['root'].rotation_euler.z = pi + (.5, -.5)[i]; arm(q, i ^ 1, 1.35, -.05, .3); arm(q, i, 1.2, .0, .5); blink_p(q, t, (1.0 + .3 * i,))
        D.put(t, (x, y + .6, 0), size=.26, far=3, wide=1.2); cam.put((lerp(.3, 0, t / T), y - lerp(4.2, 3.5, t / T), 1.5), (x * .5, y, 1.33), None, .02, t * 3, .06 * math.sin(t * 2.4))
    return f
def s_carried():
    """Held up by two men, legs still running."""
    L = stadium(); arch(8.5); p = racer(3, 'sad'); O = [official(0), official(1)]; cam = Cam(36)
    def f(t, T):
        y = 7.6 - 1.25 * t; jog(p, t, 1.7, 0, .75); p['root'].location = (0, y, .36 + .03 * math.sin(t * 9)); p['root'].rotation_euler.z = pi; p['body'].rotation_euler.x = -.05; [arm(p, i, .25, 1.30, .9) for i in (0, 1)]; p['head'].rotation_euler = (-.10, .25 * math.sin(t * 3), 0); blink_p(p, t, (.4, .9, 1.6))
        for i, q in enumerate(O): z = walk(q, t * 1.0 + i * .2, 1.9, .5, False); q['root'].location = ((-.58, .58)[i], y + .03, .05 + z); q['root'].rotation_euler.z = pi; arm(q, i, .3, .55, .35); arm(q, 1 - i, 1.05, -.2, .75, (-.3, .3)[1 - i]); q['head'].rotation_euler.z = (.25, -.25)[i]; blink_p(q, t, (.7 + .4 * i,))
        bounce(L, t, .2); cam.put(lerp((.4, .6, 1.35), (.1, .3, 1.45), ease(t / T)), (0, y, 1.42), None, .02, t * 2)
    return f
def s_broke():
    """Bang."""
    road(False, seed=8); C = Car(); d = C.drive(); p = racer(0, 'wow'); p['root'].parent = C.b; p['root'].location = (-.28, 1.10, -.12); p['root'].rotation_euler.z = pi; sm = [Dust(26, 3, '#4a4a50'), Dust(14, 9, '#e6e6ea')]; W = C.w[0][0]; cam = Cam(34)
    def f(t, T):
        bang = .45; a = max(0, t - bang); y = 5.2 - 1.5 * min(t, bang + .25); C.g.location = (.1, y, .03); C.roll(-min(t, bang + .2) * 5, t, 1.2 if a == 0 else .8 * math.exp(-a * 2)); C.hood.rotation_euler.x = 1.0 * ease(a / .12) * (1 - .12 * math.sin(a * 14) * math.exp(-a * 3)); sit(p, .10, -1.1, 1.5); hop = .16 * math.sin(min(pi, a * 14)) * (a > 0); p['root'].location.z = -.12 + hop; [arm(p, i, lerp(.5, 1.6, ease(a / .1)) * (1 - .5 * ease((a - .6) / .3)), .3, lerp(1.2, .6, ease(a / .1))) for i in (0, 1)]; p['head'].rotation_euler = (-.05, .1 * math.sin(t * 5), -.35 * ease((a - .8) / .2)); d['head'].rotation_euler = (-.1, 0, -.3 * ease((a - .5) / .2)); blink_p(p, t, (.47, 1.5)); roll = max(0, a - .35); W.location = (-.66 - 1.0 * roll, -1.12 - 1.1 * roll, .40); W.rotation_euler = (-roll * 5, 0, -.7 * ease(roll / .3)); tl = ease((a - .35) / .2); C.g.rotation_euler = (.05 * tl, -.10 * tl, 0)
        for s, k in zip(sm, (1.0, .7)): s.put(t, (.1, y - 1.1, 1.2), (0, .25, 1), 2.6, .75, .52, 1.0, k if a > 0 else 0)
        cam.put(lerp((-2.0, -1.0, 2.0), (-1.7, -.5, 2.0), ease(t / T)), (-.05, y, 1.45), None, .02 + .08 * math.exp(-a * 7) * (a > 0), t * 4)
    return f
def s_hop():
    """Out he pops. Off he trots."""
    road(False, seed=8); C = Car(); d = C.drive(); C.g.location = (1.0, 6.4, .03); C.g.rotation_euler = (0, .07, .12); C.hood.rotation_euler.x = .9; p = racer(0); sm = Dust(18, 3, '#4a4a50'); D = Dust(14, 5); cam = Cam(33)
    def f(t, T):
        sm.put(t, (.95, 5.2, 1.2), (0, .25, 1), 2.6, .75, .6, .9); j = min(1, t / .62); C.roll(0, t, 0)
        if t < .62: p['root'].location = lerp((.75, 7.2, .72), (-.35, 6.0, .03), j); p['root'].location.z += 1.15 * math.sin(pi * j) * .8; [setattr(l, 'rotation_euler', (1.1 * (1 - j) + .3, 0, 0)) for l in p['legs']]; [setattr(k, 'rotation_euler', (-1.5 * (1 - j) - .2, 0, 0)) for k in p['knees']]; [arm(p, i, 1.2, .9, .3) for i in (0, 1)]; p['root'].rotation_euler.z = pi - .3
        else: q = t - .62; z = jog(p, q, 1.4, 0, .68); p['root'].location = (-.35 + .12 * q, 6.0 - 2.1 * q, .03 + z); p['root'].rotation_euler.z = pi; u = ease((q - .55) / .2) * (1 - ease((q - 1.2) / .2)); p['head'].rotation_euler = (.03, .08 * math.sin(t * 6), 0); u and arm(p, 0, lerp(.2, 2.75, u), lerp(.1, -.35 - .2 * math.sin(t * 12), u), .3)
        blink_p(p, t, (.66, 1.5)); stand_ = ease((t - .5) / .3); d['head'].rotation_euler = (0, .05, -.8 * stand_); D.put(max(0, t - .62), (p['root'].location.x, p['root'].location.y + .4, 0), size=.22 * (t > .62), far=2); cam.put(lerp((.35, -.6, 1.35), (.15, -1.6, 1.3), ease(t / T)), (.12, lerp(6, 4.5, t / T), 1.28), None, .025, t * 3)
    return f
def s_moral():
    """Gold for the man who ran it. A steering wheel for the man who didn't."""
    stadium(False); L = []; arch(9.0); W = mat('pod', '#fffaf0', .5, coat=.2); gd = mat('gold', '#ffc62e', .2, .9); box((1.0, .9, .72), (-.55, 4.2, .38), W, bevel=.03); text('1', .42, (-.55, 3.73, .38), gd, depth=.01); a = racer(3); b = racer(0); o = official(0, 'sad'); cp = empty(); lathe([(0, 0), (.07, 0), (.07, .02), (.02, .04), (.02, .09), (.09, .15), (.11, .27), (.10, .27), (.08, .16), (0, .11)], gd, parent=cp); [_torus(.05, .011, (s * .115, 0, .20), gd, cp, (pi / 2, 0, 0)) for s in (1, -1)]; st = empty(); _torus(.20, .020, (0, 0, 0), mat('whl', '#2b2024', .4), st, (pi / 2, 0, 0)); [box((.38, .014, .022), (0, 0, 0), mat('brass', '#e0ad3a', .18, .95), (0, q, 0), st) for q in (0, pi / 2)]; ball(.04, (0, -.01, 0), mat('brass', '#e0ad3a', .18, .95), st); cam = Cam(36)
    def f(t, T):
        stand(a); a['root'].location = (-.55, 4.2, .74); a['root'].rotation_euler.z = pi; arm(a, 1, 2.75, -.35, .15); arm(a, 0, .3, .1, .5); a['body'].rotation_euler.y = .06 * math.sin(t * 2.5); a['head'].rotation_euler = (.03, -.1 * math.sin(t * 2.5), 0); blink_p(a, t, (.7, 1.8)); stand(b); b['root'].location = (.52, 3.75, .03); b['root'].rotation_euler.z = pi; [arm(b, i, .62, -.02, 1.00, (.20, -.20)[i]) for i in (0, 1)]; s = ease((t - 1.5) / .2); b['head'].rotation_euler = (-.12 * s, .12 * s, -.55 * ease((t - .7) / .2) * (1 - s)); blink_p(b, t, (1.1, 2.0, 2.2)); stand(o); o['root'].location = (1.18, 4.45, .03); o['root'].rotation_euler.z = pi - .5; arm(o, 0, .2, .1, .3); arm(o, 1, .9, .0, 1.0); o['head'].rotation_euler = (-.05, .16 * math.sin(t * 7) * (t > 1.4), -.35); blink_p(o, t, (.9, 1.9)); bpy.context.view_layer.update(); cp.location = a['elbows'][1].matrix_world @ Vector((0, 0, -.30)); h = [b['elbows'][i].matrix_world @ Vector((0, .05, -.29)) for i in (0, 1)]; st.location = (h[0] + h[1]) / 2 + Vector((0, -.05, .02)); st.rotation_euler.y = .25 * math.sin(t * 5); cam.put(lerp((.2, -.9, 1.5), (.18, -.35, 1.5), ease(t / T)), lerp((.15, 4, 1.45), (.18, 4, 1.42), ease(t / T)), None, .01, t)
    return f
def s_cta():
    """Everyone leaves the road."""
    road(False, seed=9, trees_=True); C = Car(); d_ = C.drive(); P = [racer(i) for i in (1, 2, 3)]; d = mutt(.68); D = Dust(40, 5); h = racer(0); h['root'].parent = C.b; h['root'].location = (-.28, 1.10, -.10); h['root'].rotation_euler.z = pi; cam = Cam(33)
    def f(t, T):
        y = 11.5 - 1.35 * t; C.g.location = (.55 + .25 * math.sin(t * 1.2), y, .03); C.g.rotation_euler.z = .12 * math.cos(t * 1.2); C.roll(-t * 4.5, t); sit(h, .1, -.9, 1.5); arm(h, 0, .5, .3, .9); arm(h, 1, 2.8, -.35 - .22 * math.sin(t * 8), .2); h['head'].rotation_euler.y = .1 * math.sin(t * 4); blink_p(h, t, (1.1, 2.9))
        for i, p in enumerate(P): z = jog(p, t, 1.4, i * 2.1, .68); p['root'].location = ((-1.0, -.15, -1.75)[i] + .12 * math.sin(t * 1.5 + i), y - (2.3, 1.9, .5)[i], .03 + z); p['root'].rotation_euler.z = pi; p['head'].rotation_euler = (0, .06 * math.sin(t * 5 + i), .1 * math.sin(t * 2 + i)); blink_p(p, t, (.8 + i * .5, 2.4 + i * .3)); (i == 0) and arm(p, 0, 2.75, -.35 - .2 * math.sin(t * 9), .2)
        d['root'].location = (-.62, y - 3.1, .04 + gallop(d, t, 2.0) * .8); d['root'].rotation_euler.z = .1 * math.sin(t * 2); d['head'].rotation_euler = (.05, .12 * math.sin(t * 4), .1); D.put(t, (0, y + 1.2, 0), far=5, wide=1.8, size=.5); cam.put(lerp((.5, 2.4, 1.3), (-.3, -.2, 1.6), ease(t / T)), (-.45, y - 1.0, lerp(1.25, 1.2, t / T)), None, .025, t * 3)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
