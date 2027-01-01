"""Episode: He Flew to the Wrong Country. By Accident?  Usage: python pilot.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. The plane's nose points to -Y of its own frame; yaw -pi/2 flies left across the picture, +pi/2 flies right."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from kit2 import water_mat, sailship
from octopus import world, pt, see_through, blinkk
from pizza import text
from island import inst
FPS = 24
SHOTS = {'land': 2.15, 'claim': 2.3, 'doubt': 2.15, 'dream': 3.8, 'bought': 4.05, 'no': 1.85, 'leaves': 4.95, 'other': 1.5, 'ocean': 1.2, 'leak': 2.55, 'hole': 2.45, 'ireland': 3.15, 'compass': 1.5, 'deck': 2.5, 'parade': 2.0, 'shrug': 1.6, 'needle': 2.35, 'cta': 3.1}
FAST = {'land', 'other', 'hole', 'parade'}
R_ = lambda s: random.Random(s)
def day(warm=False): sky('#2f7fd8', '#8cc4f2', '#e9f3fa', .95) if not warm else sky('#3a6fc0', '#ffb98a', '#ffe3b8', .95); sun((.75, .15, -.55), 5.0, '#fff0d4' if not warm else '#ffc88a', .015); bpy.context.scene.view_settings.exposure = .9
# ---------- characters ----------
def doug(face='happy', goggles=True):
    """Leather jacket, leather flying cap, goggles pushed up."""
    p = person(skin='#efc3a0', hair='#5a3a20', shirt='#7a4a28', pants='#8a8468', shoes='#3a2418', style='bald', face=face, collar='#e9dcc0'); lids(p); h = p['head']; L = mat('cap', '#6b3f22', .5, bump=.3, bump_scale=40); o = blob([((0, -.03, .22), (.172, .165, .135)), ((.145, -.02, .12), (.035, .06, .085)), ((-.145, -.02, .12), (.035, .06, .085)), ((0, -.09, .10), (.14, .09, .12))], .012, 5, 'cap'); o.data.materials.append(L); o.parent = h; ball((.10, .03, .022), (0, .118, .275), mat('fringe', '#5a3a20', .7), h)
    if goggles: g, gl = mat('gfr', '#c9962e', .25, .9), mat('ggl', '#2b4a55', .05, coat=1); [(_torus(.042, .010, (s * .055, .135, .315), g, h, (1.05, 0, -s * .25)), ball((.038, .010, .038), (s * .055, .132, .315), gl, h, (-.5, 0, -s * .25), seg=24)) for s in (1, -1)]
    return p
def official(i, face='sad'):
    p = person(**[dict(skin='#f0c6a4', hair='#b5562a', shirt='#2f3f5c', pants='#232c3c', cap='#2f3f5c', stache='#b5562a'), dict(skin='#f3cdb0', hair='#8a8a8a', shirt='#4a5a46', pants='#3a3a32', style='short', glasses=True), dict(skin='#e8b892', hair='#3a2418', shirt='#8a6a44', pants='#4a4038', cap='#6a5a44')][i], face=face, collar='#ffffff', shoes='#22201e'); lids(p); return p
def folded(p): arm(p, 0, .95, -.55, 1.15, .5); arm(p, 1, .85, -.55, 1.25, .5)
def sheep(seed=0, goggles=False):
    R = R_(seed); w = blob([((0, 0, .62), (.28, .42, .25))] + [((.27 * math.cos(a) * math.cos(b), .42 * math.sin(a) * math.cos(b), .62 + .25 * math.sin(b)), (.10,) * 3) for a, b in ((R.uniform(0, 2 * pi), R.uniform(-.7, 1.5)) for _ in range(54))], .03, 3, 'wool'); w.data.materials.append(mat('wool', '#f4efe2', .95, bump=.8, bump_scale=14, sss=.15)); g = empty(name='sheep'); w.parent = g; k = mat('sface', '#2b2826', .6); [cyl(.045, .40, (x, y, .20), k, parent=g) for x in (-.14, .14) for y in (-.24, .24)]; h = empty((0, .42, .82), g); ball((.105, .155, .125), (0, .09, 0), k, h, (-.35, 0, 0), seg=32); [ball((.095, .03, .04), (s * .14, .03, .05), k, h, (0, s * .35, 0), seg=16) for s in (1, -1)]; ball((.10, .09, .07), (0, .0, .11), mat('wool', '#f4efe2', .95), h, seg=24); wh, bk = mat('ew', '#ffffff', .12, coat=1), mat('eb', '#0a0a0a', .1, coat=1); [(ball(.034, (s * .065, .175, .045), wh, h, seg=16), ball(.019, (s * .070, .203, .045), bk, h, seg=12)) for s in (1, -1)]
    if goggles: gg = mat('gfr', '#c9962e', .25, .9); [_torus(.045, .011, (s * .065, .19, .045), gg, h, (pi / 2, 0, -s * .3)) for s in (1, -1)]
    return g, h
# ---------- the plane ----------
class Plane:
    """Small high-wing cabin monoplane, much repaired. cut: side panel left out so we can see in."""
    def __init__(s, pilot='happy', cut=False, spin=True, woolly=False, patches=True):
        s.g = g = empty(name='plane'); B, C, D, K = mat('pbody', '#3f8fb8', .45, coat=.3, bump=.15, bump_scale=5), mat('pwing', '#f6d68a', .7, bump=.25, bump_scale=6), mat('pdark', '#2b2e33', .5), mat('ptyre', '#1b1b1b', .9); W = mat('pstrut', '#c9d2d8', .3, .8); wd = mat('pwood', '#9a6534', .5, bump=.2)
        box((1.1, 1.9, .05), (0, 0, .0), wd, parent=g); [box((.05, 1.9, .72), (x, 0, .36), B, parent=g, bevel=.015) for x in ((-.55, .55) if not cut else (-.55,))]
        if cut: box((.05, 1.9, .10), (.55, 0, .02), B, parent=g, bevel=.015); box((.05, .22, .72), (.55, -.84, .36), B, parent=g); box((.05, .22, .72), (.55, .84, .36), B, parent=g)
        [box((.05, .07, .80), (x, y, 1.12), B, parent=g) for x in (-.55, .55) for y in (-.92, .30, .92)]; box((1.1, .05, 1.5), (0, .95, .75), B, parent=g)
        for a, b in (((0, 1.0, .74), 0), ): ball(.01, a, B, g, seg=8)
        t = bpy.data.meshes.new('tail'); n = [(.55, .95, 0), (.55, .95, 1.45), (-.55, .95, 1.45), (-.55, .95, 0), (.07, 4.3, .62), (.07, 4.3, .95), (-.07, 4.3, .95), (-.07, 4.3, .62)]; t.from_pydata(n, [], [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0), (4, 7, 6, 5)]); t.materials.append(B); o = bpy.data.objects.new('tail', t); bpy.context.collection.objects.link(o); o.parent = g
        co = lathe([(0, 1.05), (.30, 1.05), (.47, .95), (.56, .3), (.56, 0), (0, 0)], B, (0, -.95, .42), g); co.rotation_euler = (pi / 2, 0, 0); _torus(.44, .07, (0, -1.98, .42), mat('pcowl', '#e0a63a', .3, .7), g, (pi / 2, 0, 0)); [cyl(.085, .34, (.40 * math.cos(a), -1.78, .42 + .40 * math.sin(a)), D, parent=g, rot=(0, pi / 2 - a, 0)) for a in (i * 2 * pi / 7 for i in range(7))]
        box((8.6, 1.55, .15), (0, -.1, 1.60), C, parent=g, bevel=.07); [(ball((.3, .77, .075), (x, -.1, 1.60), C, g), tube([(x * .36, -.5, 1.52), (x * .13, -.5, .05)], .035, W, g), tube([(x * .36, .4, 1.52), (x * .13, .5, .05)], .035, W, g)) for x in (-4.3, 4.3)]
        box((2.7, .75, .07), (0, 4.0, .84), C, parent=g, bevel=.03); fin = mat('pfin', '#e4572e', .5); box((.07, .75, 1.0), (0, 4.15, 1.35), fin, parent=g, bevel=.03); s.w = []
        for x in (-.85, .85): tube([(x * .6, -.6, .02), (x, -.75, -.90)], .045, W, g); tube([(x * .6, .3, .02), (x, -.75, -.90)], .035, W, g); o = cyl(.36, .17, (x, -.75, -.94), K, parent=g, rot=(0, pi / 2, 0)); cyl(.17, .19, (x, -.75, -.94), C, parent=g, rot=(0, pi / 2, 0)); s.w.append(o)
        cyl(.10, .06, (0, 4.0, .30), K, parent=g, rot=(0, pi / 2, 0)); tube([(0, 3.9, .7), (0, 4.0, .30)], .03, W, g)
        s.q = empty((0, -2.10, .42), g); ball((.10, .13, .10), (0, 0, 0), mat('pcowl', '#e0a63a', .3, .7), s.q); s.b = box((.15, .05, 2.0), (0, 0, 0), wd, parent=s.q, bevel=.02); dm = mat('pdisc', '#f3ead2', .6); see_through(dm, dm.node_tree.nodes['Principled BSDF'].outputs[0], .84); s.d = cyl(1.0, .01, (0, -2.12, .42), dm, parent=g, rot=(pi / 2, 0, 0)); s.d.visible_shadow = False; s.spin = spin
        if patches: [box((.012, w, h), (x, y, z), mat('patch%d' % i, c, .8), (r, 0, 0), g) for i, (x, y, z, w, h, r, c) in enumerate(((.58, -.55, .30, .34, .26, .15, '#d9c48a'), (-.58, -.3, .3, .36, .26, .1, '#d9c48a'), (.415, 1.75, .74, .40, .28, .0, '#c98a4b'), (-.415, 1.9, .72, .40, .28, .0, '#c98a4b')))]
        box((.5, .45, .06), (0, .10, .22), D, parent=g, bevel=.02); box((.5, .07, .55), (0, .34, .48), D, parent=g, bevel=.02); box((1.0, .06, .32), (0, -.88, .86), D, parent=g); [cyl(.06, .02, (x, -.84, .90), mat('dial', '#fff6dc', .3, emit=.3), parent=g, rot=(pi / 2, 0, 0)) for x in (-.3, -.1, .1, .3)]
        pt((.42, -.75, 1.32), 16, '#fff2dc', .12, g); pt((.95, -.9, 1.15), 22, '#fff2dc', .2, g); s.p = None
        if pilot: s.p = p = doug(pilot); p['root'].parent = g; p['root'].location = (0, .05, -.60); p['root'].rotation_euler = (0, 0, pi); sit(p, .05, -1.35, 1.5); [arm(p, i, 1.1, .0, .55) for i in (0, 1)]
        s.sh = None
        if woolly: s.sh, s.shh = sheep(3, True); s.sh.parent = g; s.sh.scale = (.8,) * 3; s.sh.location = (.05, .66, .05); s.sh.rotation_euler = (0, 0, -pi / 2)
    def put(s, t, loc, yaw=0, bank=0, pitch=0, roll=0):
        s.g.location = loc; s.g.rotation_euler = (pitch, bank, yaw); s.q.rotation_euler.y = t * 41 if s.spin else .5; s.d.hide_render = not s.spin; s.b.hide_render = False; [setattr(o.rotation_euler, 'x', roll) for o in s.w]
GZ = 1.30   # height of the plane's root when its wheels are on the ground
# ---------- places ----------
def hills(y=60, n=9, seed=1, cols=('#4f9a3f', '#62ad48', '#3f8a44')):
    R = R_(seed); [ball((R.uniform(18, 34), R.uniform(12, 20), R.uniform(5, 11)), (-90 + i * 180 / (n - 1), y + R.uniform(-6, 25), -1.5), mat('hill%d' % (i % 3), cols[i % 3], .95, vary=.25, bump_scale=.3)) for i in range(n)]
def grass(col='#5fae3f', size=160): m = mat('grass' + col, col, .95, vary=.3, bump=.5, bump_scale=6); box((size, size, .2), (0, size * .3, -.1), m); R = R_(5); g = mat('tuft', '#4a9434', .9); P = [blob([((.05 * q, 0, .10), (.03, .03, .12)) for q in (-1, 0, 1)], .02, 2, 'tuft')]; P[0].data.materials.append(g); P[0].location = (0, 0, -50); [inst(P[0], (R.uniform(-9, 9), R.uniform(-4, 26), 0), R.uniform(0, 6), R.uniform(.5, 1.2)) for _ in range(110)]
def wall(a, b, seed=0):
    R = R_(seed); a, b = Vector(a), Vector(b); n = int((b - a).length / .36); d = (b - a) / n; its = [((R.uniform(.30, .42), R.uniform(.28, .4), R.uniform(.20, .30)), tuple(a + d * (i + .5 * (j % 2)) + Vector((0, R.uniform(-.04, .04), .12 + j * .23)))) for i in range(n) for j in range(3)]; boxes(its, mat('stone', '#a9a497', .95, bump=.8, bump_scale=5, vary=.35))
def cottage(x, y, yaw=0, s=1.0):
    g = empty((x, y, 0)); g.rotation_euler.z = yaw; g.scale = (s,) * 3; box((5, 3.4, 2.5), (0, 0, 1.25), mat('lime', '#fbf7ec', .9), parent=g, bevel=.05); th = mat('thatch', '#c79a4a', .95, bump=1, bump_scale=9, vary=.3); [box((5.5, 2.5, .28), (0, q * .95, 3.15), th, (-q * .72, 0, 0), g, .1) for q in (1, -1)]; rd = mat('door', '#d23b2e', .5); box((.85, .06, 1.8), (0, -1.72, .9), rd, parent=g); [box((.7, .06, .7), (q * 1.55, -1.72, 1.4), mat('win', '#35505e', .1, coat=1), parent=g) for q in (1, -1)]; box((.6, .6, 1.2), (1.9, 0, 4.0), mat('stone', '#a9a497', .95), parent=g); return g
def signpost(loc, rows, yaw=0, h=2.1):
    """rows: (text, direction -1 left / +1 right, colour)."""
    g = empty(loc); g.rotation_euler.z = yaw; w = mat('post', '#8a5a30', .7, bump=.3); cyl(.055, h, (0, 0, h / 2), w, parent=g); ink = mat('ink', '#1f2a36', .6)
    for i, (s, q, c) in enumerate(rows):
        L = .135 * len(s) + .35; z = h - .22 - i * .42; x = q * (L / 2 - .25); m = mat('board' + c, c, .6); me = bpy.data.meshes.new('b'); v = [(-L / 2, -.17), (L / 2 - .16, -.17), (L / 2, 0), (L / 2 - .16, .17), (-L / 2, .17)]; v = [(a * q, b) for a, b in v]; me.from_pydata([(a, y, b) for y in (-.03, .03) for a, b in v], [], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5)] + [(k, (k + 1) % 5, 5 + (k + 1) % 5, 5 + k) for k in range(5)]); me.materials.append(m); o = bpy.data.objects.new('board', me); bpy.context.collection.objects.link(o); o.parent = g; o.location = (x, -.08, z); text(s, .19, (x - q * .06, -.115, z), ink, parent=g, depth=.001)
    return g
def erin(seed=1): day(); grass(); hills(); wall((-30, 15, 0), (-3.5, 17, 0), 1); wall((4, 17, 0), (30, 14, 0), 2); cottage(-7.5, 24, .25); cottage(9.5, 30, -.3, .95)
def skyline(y=130, n=30, seed=4):
    R = R_(seed); m = [mat('sk%d' % i, c, .9) for i, c in enumerate(('#a9bdd0', '#b9c6d2', '#9fb3c9'))]
    for i in range(n): x = -75 + i * 150 / n; h = R.uniform(9, 24); box((R.uniform(4, 7), 5, h), (x, y + R.uniform(0, 12), h / 2), m[i % 3])
    for x, h in ((-12, 46), (9, 38)): box((8, 6, h * .7), (x, y - 3, h * .35), m[1]); box((5, 5, h * .9), (x, y - 3, h * .45), m[1]); cyl(1.6, h * .2, (x, y - 3, h * .98), m[1], .1)
def nyfield(): day(); grass('#8fb050'); box((140, 7, .04), (0, 9, .01), mat('run', '#c9b48a', .95, vary=.2)); skyline(); hg = mat('hang', '#c9d2d8', .5, .3); o = lathe([(0, 0), (5, 0), (5, 12), (0, 12)], hg, (13, 34, 0)); o.rotation_euler = (-pi / 2, 0, -.15); [inst(tree((0, 0, -60), 5, None, i), (x, y, 0), i) for i, (x, y) in enumerate(((-16, 38), (-22, 44), (-9, 46), (3, 48), (24, 50)))]
def sea(z=-60, col='#1c7fa8'): box((1600, 1600, 1), (0, 300, z), water_mat(col, .03, .5, 4, .12, 'sea')[0])
def clouds(spots, seed=0): m = cloud_mat(); return [cloud(l, s, m, i + seed) for i, (l, s) in enumerate(spots)]
def compass(parent=None, r=.5):
    """Brass compass facing -Y. Returns root, needle (turns about Y; 0 points to N)."""
    g = empty(parent=parent, name='compass'); br = mat('brass', '#d9a63a', .22, .95); o = lathe([(0, -.10), (1.08, -.10), (1.12, -.04), (1.12, .05), (1.04, .08), (1.0, .03), (0, .03)], br, parent=g); o.rotation_euler = (pi / 2, 0, 0); f = cyl(1.0, .01, (0, -.035, 0), mat('cface', '#fff8e2', .5, emit=.1), parent=g, rot=(pi / 2, 0, 0)); ink, rd = mat('ink', '#1f2a36', .6), mat('cred', '#e0362c', .4, coat=.4)
    for a, s in enumerate('NESW'): x, z = math.sin(a * pi / 2) * .74, math.cos(a * pi / 2) * .74; text(s, .30, (x, -.05, z), rd if s == 'N' else ink, parent=g, depth=.003)
    [box((.018, .01, .09), (math.sin(a) * .93, -.045, math.cos(a) * .93), ink, (0, a, 0), g) for a in (i * pi / 8 for i in range(16))]; n = empty((0, -.09, 0), g)
    for q, m in ((1, rd), (-1, mat('cwh', '#4a6a80', .4, coat=.4))): me = bpy.data.meshes.new('n'); me.from_pydata([(-.09, 0, 0), (.09, 0, 0), (0, 0, q * .60), (0, -.05, 0)], [], [(0, 3, 2), (3, 1, 2), (0, 2, 1)]); me.materials.append(m); o = bpy.data.objects.new('n', me); bpy.context.collection.objects.link(o); o.parent = n
    ball(.07, (0, -.04, 0), br, n); cyl(.13, .22, (0, 0, 1.22), br, parent=g); _torus(.17, .035, (0, 0, 1.45), br, g, (pi / 2, 0, 0)); g.scale = (r,) * 3; return g, n
def atlantic(w=2.3, parent=None):
    """Wall map of the North Atlantic facing -Y. Returns root and a function that turns lon, lat into a place on it."""
    import json, numpy as np, cv2
    x0, x1, y0, y1 = -86, 4, 32, 62; W, H = 1800, int(1800 * 30 / (90 * .68)); A = np.zeros((H, W, 3), 'uint8'); A[:] = (216, 176, 120); P = lambda q: np.array([[(a - x0) / (x1 - x0) * W, (y1 - b) / (y1 - y0) * H] for a, b in q], 'int32')
    for ft in json.load(open(os.environ.get('LAND', os.path.expanduser('~/.cache/land/land.json'))))['features']:
        q = ft['geometry']
        for poly in (q['coordinates'] if q['type'] == 'MultiPolygon' else [q['coordinates']]): r = P([c[:2] for c in poly[0]]); cv2.fillPoly(A, [r], (128, 196, 226)); cv2.polylines(A, [r], True, (60, 90, 120), 4)
    for lon in range(-80, 1, 10): cv2.line(A, tuple(P([(lon, 62)])[0]), tuple(P([(lon, 32)])[0]), (196, 160, 110), 2)
    f = f'/tmp/atl{os.getpid()}.png'; cv2.imwrite(f, A); im = bpy.data.images.load(f); im.pack(); os.remove(f); h = w * H / W; g = empty(parent=parent); me = bpy.data.meshes.new('map'); me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new()
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = c
    m = mat('map', '#ffffff', .8); t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = im; m.node_tree.links.new(t.outputs[0], m.node_tree.nodes['Principled BSDF'].inputs['Base Color']); me.materials.append(m); o = bpy.data.objects.new('map', me); bpy.context.collection.objects.link(o); o.parent = g; fr = mat('mfr', '#7a4a24', .5); [box(s, l, fr, parent=g) for s, l in (((w + .1, .05, .06), (0, 0, h / 2 + .02)), ((w + .1, .05, .06), (0, 0, -h / 2 - .02)), ((.06, .05, h), (-w / 2 - .02, 0, 0)), ((.06, .05, h), (w / 2 + .02, 0, 0)))]
    return g, lambda lon, lat: Vector(((lon - x0) / (x1 - x0) * w - w / 2, -.02, h / 2 - (y1 - lat) / (y1 - y0) * h))
# ---------- shots ----------
def s_land():
    erin(); P = Plane('wow'); S = [(sheep(i), x, y, q) for i, (x, y, q) in enumerate(((-1.5, 4.6, -1), (1.7, 6.0, 1), (-2.6, 9, -1), (2.6, 10.5, 1)))]; D = [ball(.3, (0, 0, -99), mat('dust', '#e6dcc0', 1, sss=.4), seg=16) for _ in range(10)]; cam = Cam(30)
    def f(t, L):
        k = t / L; y = lerp(34, 7.6, 1 - (1 - k) ** 1.7); td = .75; z = GZ + max(0, 3.4 * (1 - ease(t / td))) + (.55 * abs(math.sin((t - td) * 5.2)) * math.exp(-(t - td) * 2.2) if t > td else 0); P.put(t, (.1 - .8 * (1 - k), y, z), 0, .10 * math.sin(t * 5) * (1 - k), .05 * math.sin(t * 7) * (1 - k), t * 30); P.p['head'].rotation_euler = (.1, .1 * math.sin(t * 8), 0)
        for (g, h), x, yy, q in S: j = max(0, t - .25 - (10.5 - yy) * .03); g.location = (x + q * min(1.6, j * 1.5), yy, .45 * abs(math.sin(j * 9)) * (j < 1.1)); g.rotation_euler = (0, 0, -q * pi / 2 if j > 0 else pi); h.rotation_euler.x = .2 * math.sin(t * 9 + x)
        for i, o in enumerate(D): a = t - td - i * .05; o.hide_render = a <= 0 or a > .8; a = max(0, a); o.location = ((i % 2 * 2 - 1) * .85, y + 1 + i * .25 + a * 3, .2 + a * .5); o.scale = (.5 + a * 2,) * 3
        cam.put(lerp((2.2, -3.2, 1.35), (1.3, -1.9, 1.7), ease(k)), lerp((0, 10, 2.6), (0, 7, 1.9), ease(k)), None, .03, t * 2)
    return f
def s_claim():
    """He points west. The sign disagrees."""
    erin(); P = Plane('happy', spin=False); signpost((.76, -1.35, 0), [('DUBLIN', -1, '#fff6dc')], .05, 1.55); g, h = sheep(1); g.location = (1.25, -1.6, 0); cam = Cam(31, 4)
    def f(t, L):
        P.put(t, (0, 0, GZ), -pi / 2); p = P.p; u = ease((t - .35) / .3); p['root'].rotation_euler.z = pi + .55; p['head'].rotation_euler = (.0, .07 * math.sin(t * 5), .65); arm(p, 1, lerp(1.0, 1.75, u), lerp(.1, .55, u), lerp(.6, .05, u) + .08 * math.sin(t * 9) * u); blink_p(p, t, (.3, 1.5)); g.rotation_euler.z = .6; h.rotation_euler = (.1 * math.sin(t * 7), 0, .5 - .5 * ease((t - 1.1) / .3)); cam.put(lerp((.35, -4.6, 2.1), (.25, -3.7, 2.15), ease(t / L)), lerp((.15, 0, 2.05), (.12, 0, 2.1), ease(t / L)), (0, -.5, 2.1), .012, t)
    return f
def s_doubt():
    """Three officials and a sheep do not buy it."""
    erin(); O = [official(i) for i in range(3)]; g, h = sheep(2); cam = Cam(42, 3)
    for i, p in enumerate(O): stand(p); p['root'].location = ((-.62, 0, .62)[i], (.15, .35, .1)[i], 0); p['root'].rotation_euler.z = pi + (-.2, 0, .2)[i]; folded(p)
    g.location = (.05, -.45, 0); g.rotation_euler.z = pi
    def f(t, L):
        for i, p in enumerate(O): p['head'].rotation_euler = (.0, (.16, -.14, .15)[i] * ease((t - .35 - i * .22) / .2), .05 * math.sin(t * 2 + i)); blink_p(p, t, (.9 + i * .33,)); p['body'].rotation_euler.x = -.05 * ease((t - .9) / .4)
        h.rotation_euler = (.06 * math.sin(t * 11), .25 * ease((t - 1.2) / .2), 0); cam.put(lerp((.15, -4.6, 1.55), (0, -3.9, 1.5), ease(t / L)), (0, .1, 1.25), (0, 0, 1.4), .008, t)
    return f
def s_dream():
    """A wall map, a red line, and years of wanting."""
    world('#ffe2bd', .5); bpy.context.scene.view_settings.exposure = .9; wd = mat('wallw', '#b98a58', .8, bump=.3, vary=.15); [box((6, .05, .22), (0, .03, .11 + i * .225), wd) for i in range(15)]; box((6, 5, .05), (0, -2, 0), mat('fl', '#8a6540', .7, bump=.3)); M, at = atlantic(1.66); M.location = (.0, -.03, 1.95); rd = mat('red', '#e0362c', .5, emit=.25); a, b = at(-74, 40.7), at(-7, 53.2); pts = [a.lerp(b, k / 30) + Vector((0, -.012, .20 * math.sin(pi * k / 30))) for k in range(31)]; B = [ball(.013, M.location + q, rd, seg=12) for q in pts]; ink = mat('ink', '#1f2a36', .6); text('NEW YORK', .075, M.location + a + Vector((.17, -.02, -.09)), ink, depth=.001); text('IRELAND', .075, M.location + b + Vector((-.06, -.02, .10)), ink, depth=.001); [ball(.032, M.location + q + Vector((0, -.02, 0)), rd, seg=20) for q in (a, b)]; p = doug(); tp = empty(); ball(.001, (0, 0, 0), rd, tp, seg=8); wg = mat('tw', '#f6d68a', .6); bd = mat('tb', '#3f8fb8', .5); tp.scale = (1.05,) * 3; box((.20, .05, .012), (0, -.01, .03), wg, parent=tp); box((.035, .16, .035), (0, .02, 0), bd, parent=tp); box((.08, .03, .01), (0, .09, .01), wg, parent=tp); box((.01, .03, .05), (0, .09, .03), mat('tf', '#e4572e', .5), parent=tp); area((-1.6, -2.6, 3.2), (0, 0, 1.6), 1.2, 95, '#fff0d6'); area((2, -2.2, 1.6), (0, 0, 1.3), 1.2, 30, '#ffd0a0'); cam = Cam(38, 5)
    def f(t, L):
        k = ease((t - .9) / 2.3); stand(p); p['root'].location = (-.42, -.62, -.42); p['root'].rotation_euler.z = -.55 + .15 * k; q = a.lerp(b, k) + Vector((0, -.07, .20 * math.sin(pi * k) + .03)) + M.location; tp.location = q; sl = math.atan2(b.z - a.z + .2 * pi * math.cos(pi * k), b.x - a.x); tp.rotation_euler = (0, -sl, pi / 2); [setattr(o, 'hide_render', i / 30 > k) for i, o in enumerate(B)]; tn = ease((t - 2.9) / .35); p['head'].rotation_euler = (.12, .06 * math.sin(t * 2), -.35 + 1.0 * 0 - .2 * k + 2.6 * 0); p['root'].rotation_euler.z += (pi - .1) * tn * 1.0; arm(p, 0, .25, .1, .4); arm(p, 1, .3 + .8 * tn, .1, .6 + .9 * tn); p['head'].rotation_euler.z = lerp(-.35, .25, tn); blink_p(p, t, (3.4,)); cam.put(lerp((.35, -3.6, 1.5), (.08, -3.05, 1.55), ease(t / L)), lerp((.0, 0, 1.55), (.0, 0, 1.52), ease(t / L)), (0, -.3, 1.6), .006, t)
    return f
def s_bought():
    """$310. One careful owner. A panel drops off."""
    day(); grass('#8fb050'); hills(70, 7, 3, ('#8a9a5a', '#9aa862', '#7f9254')); bn = mat('barn', '#b5402e', .8, bump=.3, vary=.15); wt = mat('bwht', '#fff6ea', .7); box((11, 7, 5), (.5, 9, 2.5), bn); [box((11.6, 4.9, .25), (.5, 9 + q * 2.0, 6.1), mat('broof', '#5a5f66', .7), (-q * .62, 0, 0)) for q in (1, -1)]; box((4, .1, 3.4), (.5, 5.45, 1.7), mat('bdk', '#2a1a14', .9)); [box(s, l, wt) for s, l in (((.2, .14, 3.5), (-1.5, 5.42, 1.75)), ((.2, .14, 3.5), (2.5, 5.42, 1.75)), ((4.2, .14, .2), (.5, 5.42, 3.5)))]; P = Plane(None, spin=False); T = empty((.62, .22, .55), P.g); T.rotation_euler = (0, 0, pi / 2); tg = empty(parent=T); box((.95, .02, .48), (0, 0, -.35), mat('tag', '#fff3c9', .7), parent=tg, bevel=.01); text('$310', .30, (0, -.02, -.36), mat('tagi', '#d2302a', .6), parent=tg, depth=.002); [tube([(q * .3, 0, -.12), (0, .0, .1)], .008, mat('str', '#8a6a44', .8), tg) for q in (1, -1)]; pn = box((.5, .03, .42), (0, 0, 0), mat('panel', '#c98a4b', .4, .5), bevel=.01); p = doug(); cam = Cam(32, 6)
    def f(t, L):
        P.put(t, (.1, 1.2, GZ), -pi / 2); tg.rotation_euler.y = .18 * math.sin(t * 3.2) * math.exp(-t * .4); stand(p); p['root'].location = (1.28, -.75, 0); p['root'].rotation_euler.z = pi - .25; pr = ease(t / .4); arm(p, 0, .5, .55, 1.5); arm(p, 1, .3, 1.35, .15); fl = max(0, t - 2.15); fell = min(1.38, 4.9 * fl * fl); z = 1.62 - fell; hit = fl > .53; pn.location = (-1.0, .62 - .1 * fell, max(.03, z)); pn.rotation_euler = (min(1.5, fl * 2.8) if fl else 0, .15 * min(1, fl * 3), 0); P.g.rotation_euler.y = .02 * math.sin(t * 20) * math.exp(-max(0, fl - .5) * 6) * hit
        tr = ease((t - 2.75) / .2); bk = ease((t - 3.4) / .2); p['head'].rotation_euler = (.05 - .12 * tr * (1 - bk), .05 * math.sin(t * 3), .85 * tr * (1 - bk) * -1 + .1); blink_p(p, t, (.7, 1.9, 3.5)); cam.put(lerp((.9, -6.6, 1.75), (.35, -5.4, 1.75), ease(t / L)), lerp((.3, 1, 1.75), (.25, .6, 1.55), ease(t / L)), (.6, -.3, 1.5), .012, t)
    return f
def s_no():
    """Stamp."""
    world('#ffe6c4', .55); bpy.context.scene.view_settings.exposure = .85; box((4, 3, .1), (0, 0, -.05), mat('desk', '#7a4526', .3, bump=.2, coat=.4, vary=.2)); box((.86, 1.16, .006), (0, 0, .004), mat('pap', '#fffaf0', .8)); ink = mat('ink', '#1f2a36', .6); R0 = (0, 0, 0); text('MAY I FLY', .105, (0, .44, .008), ink, R0, depth=.001); text('ACROSS THE OCEAN?', .062, (0, .32, .008), ink, R0, depth=.001); [box((R_(i).uniform(.45, .66), .010, .001), (-.02, .20 - i * .055, .008), mat('ln', '#9aa4ae', .8)) for i in range(4)]; rd = mat('nored', '#d8231c', .6, emit=.15); N = empty((.02, -.24, .009)); N.rotation_euler.z = .16; text('NO', .34, (0, 0, 0), rd, R0, parent=N, depth=.0015); [box(s, l, rd, parent=N) for s, l in (((.68, .022, .002), (0, .19, 0)), ((.68, .022, .002), (0, -.19, 0)), ((.022, .40, .002), (-.34, 0, 0)), ((.022, .40, .002), (.34, 0, 0)))]; S = empty(); wd = mat('swood', '#b5642e', .35, coat=.5); box((.74, .46, .07), (0, 0, .04), wd, parent=S, bevel=.02); lathe([(0, .07), (.10, .07), (.06, .16), (.055, .26), (.11, .34), (.10, .42), (0, .45)], wd, parent=S); g, n = compass(r=.13); g.rotation_euler = (-pi / 2, 0, .4); g.location = (.62, .30, .03); cyl(.16, .04, (-.62, -.35, .02), mat('pad', '#3a3a3a', .6)); area((-1.2, .8, 2.2), (0, 0, 0), .9, 52, '#fff0d8'); area((1.4, -1, 1.4), (0, 0, 0), .9, 15, '#bcd4ff'); cam = Cam(40, 5)
    def f(t, L):
        d = ease((t - .25) / .5); hit = 1.0; z = .62 if t < .78 else lerp(.62, .0, min(1, ((t - .78) / (hit - .78)) ** 2)); up = ease((t - 1.2) / .28); S.location = (.02 + .9 * up, -.24 + .1 * up, z + .55 * up); S.rotation_euler = (0, .2 * up, .16); N.scale = (1, 1, 1) if t > hit else (.001,) * 3; n.rotation_euler.y = .3 * math.sin(t * 6); sh = .03 * math.exp(-max(0, t - hit) * 14) * (t > hit); cam.put(Vector((.12, -1.15, 1.70)).lerp(Vector((.03, -.95, 1.45)), ease(t / L)) + Vector((0, 0, sh)), (0, -.03, 0), (0, -.1, 0), .004, t)
    return f
def s_leaves():
    """Floyd Bennett Field, the sign says California."""
    nyfield(); P = Plane('happy'); signpost((1.0, 3.6, 0), [('CALIFORNIA', -1, '#ffd23f')], 0, 3.7); D = [ball(.3, (0, 0, -99), mat('dust', '#e6dcc0', 1, sss=.4), seg=16) for _ in range(14)]; cam = Cam(30)
    def f(t, L):
        k = max(0, t - .7); x = 3.6 - .9 * k - 1.25 * k * k * .9; up = max(0, t - 3.0); z = GZ + .9 * up * up; P.put(t, (x, 8.4, z), -pi / 2 - .0, 0, -.16 * ease((t - 2.9) / .5) + .008 * math.sin(t * 30) * (up == 0), -x * 2.7); p = P.p; wv = 1 - ease((t - 2.2) / .4); p['head'].rotation_euler = (.05, 0, .8 * wv); arm(p, 1, lerp(1.1, 1.5, wv), .05, lerp(.4, 1.05 + .4 * math.sin(t * 9), wv)); blink_p(p, t, (.9, 2.0))
        for i, o in enumerate(D): a = (t * 1.3 + i / 14) % 1; o.hide_render = up > .2 or t < .5; o.location = (x + 1 + a * 4, 8.2 + .5 * math.sin(i * 3), .1 + a * .8); o.scale = (.3 + a * 1.4,) * 3
        cx = lerp(.5, x + .7, ease((t - 1.3) / 1.5)); cam.put((cx, -.9 - .5 * t, 1.5), (cx - .15, 8, lerp(2.1, 3.6, ease((t - 2.7) / 1.6))), None, .02, t)
    return f
def s_other():
    """Above the clouds, a hard right turn."""
    day(); sea(-50); clouds([((-3.5, 6, -2.6), 2.2), ((3.5, 9, -2.9), 2.6), ((0, 14, -4), 3.4), ((-9, 22, -3), 4), ((9, 26, -2), 4), ((0, 40, -5), 7), ((-16, 50, -2), 7), ((18, 55, -2), 8)]); signpost((0, 5.2, -3.4), [('CALIFORNIA', -1, '#ffd23f'), ('IRELAND', 1, '#8fe08a')], 0, 2.1).scale = (1.75,) * 3; P = Plane('happy'); cam = Cam(28)
    def f(t, L):
        k = ease((t - .25) / .85); a = -pi / 2 + pi * k; x = -1.3 * math.cos(pi * k) * 0 + lerp(.5, -1.1, ease(t / .6)) + 4.2 * ease((t - .7) / .9); y = 9.5 - 3.2 * math.sin(pi * k) * .5; P.put(t, (x, y, 1.3 + .25 * math.sin(t * 3)), a, -.75 * math.sin(pi * k), 0); P.p['head'].rotation_euler.z = .5; cam.put(lerp((0, -4.4, 1.0), (.5, -3.8, .8), ease(t / L)), lerp((-.1, 8, .7), (.5, 8, .8), ease((t - .6) / .8)), None, .02, t)
    return f
def s_ocean():
    """A very small plane and a very big ocean."""
    day(); sea(-26); C = clouds([((-8, 30, 2), 5), ((10, 44, 5), 7), ((-3, 70, 1), 9), ((4, 8, -7), 2.2), ((-5, 14, -8), 3)]); P = Plane('happy'); cam = Cam(30)
    def f(t, L):
        P.put(t, (-1.6 + 2.2 * t, 11, 1.2 + .2 * math.sin(t * 2)), pi / 2 - .15, .05 * math.sin(t * 2), .02); P.p['head'].rotation_euler.z = -.4; cam.put((1.0 + t * 1.3, -2.0, 3.4), (.2 + t * 1.3, 11, .2), None, .03, t)
    return f
def drips(): m = mat('fuel', '#ffb02e', .08, coat=1, emit=.35); return m
def cabin(): day(); sea(-40); C = clouds([((-6, 24, -3), 4.5), ((7, 30, 1), 5), ((0, 50, -6), 8)]); P = Plane('wow', cut=True); area((-.6, -3.2, 2.2), (0, 0, .8), 1.4, 70, '#fff4e0'); m = drips(); pud = box((1.02, 1.62, 1), (0, 0, 0), m, parent=P.g); pipe = mat('pipe', '#b5793a', .25, .9); tube([(.20, -.86, .70), (.20, -.62, .70), (.20, -.58, .62)], .035, pipe, P.g); D = [ball((.022, .022, .035), (0, 0, 0), m, P.g, seg=12) for _ in range(8)]; return P, pud, D, C
def leakf(P, pud, D, C, t, h, run=1.0):
    pud.scale = (1, 1, 1); pud.dimensions = (1.02, 1.62, max(.004, h)); pud.location = (0, 0, .03 + h / 2)
    for i, o in enumerate(D): a = (t * 2.2 + i / 8) % 1; o.location = (.20, -.57, .60 - .55 * a * a); o.hide_render = run <= 0 or .60 - .55 * a * a < h + .04
    for i, c in enumerate(C): c.location.x += 0; c.location.x = ((-6, 7, 0)[i] + 3.0 * t)
def s_leak():
    """The cabin in cutaway: fuel around the shoes."""
    P, pud, D, C = cabin(); cam = Cam(36, 8)
    def f(t, L):
        P.put(t, (0, 0, .03 * math.sin(t * 3)), -pi / 2, .02 * math.sin(t * 2), .015 * math.sin(t * 2.6)); leakf(P, pud, D, C, t, .03 + .11 * ease(t / L)); p = P.p; dn = ease((t - .6) / .25); p['head'].rotation_euler = (-.35 * dn, .08 * math.sin(t * 6) * dn, .75 - .35 * dn + .45 * ease((t - 1.8) / .2)); u = ease((t - 1.0) / .3); [setattr(p['knees'][i].rotation_euler, 'x', -1.35 + .75 * u + .05 * math.sin(t * 14 + i * 3) * u) for i in (0, 1)]; arm(p, 1, 1.1, .05, .6); blink_p(p, t, (.5, 1.7, 1.95)); cam.put(lerp((-.15, -4.1, .95), (-.18, -3.3, .80), ease(t / L)), lerp((-.15, 0, .78), (-.18, 0, .62), ease(t / L)), (-.2, -.3, .7), .01, t)
    return f
def s_hole():
    """Screwdriver, floor, hole, and a golden line of fuel over the sea."""
    P, pud, D, C = cabin(); sd = empty(parent=P.g); cyl(.035, .16, (0, 0, .20), mat('sdh', '#e0362c', .3, coat=.6), parent=sd); cyl(.011, .28, (0, 0, .0), mat('sds', '#d9e0e6', .2, .9), parent=sd); m = drips(); st = [ball((.03, .03, .10), (0, 0, 0), m, P.g, seg=12) for _ in range(26)]; cam = Cam(34, 8)
    def f(t, L):
        P.put(t, (0, 0, .03 * math.sin(t * 3)), -pi / 2, .02 * math.sin(t * 2), .015 * math.sin(t * 2.6)); hit = .75; op = max(0, t - hit - .1); leakf(P, pud, D, C, t, max(.006, .14 * (1 - ease(op / 1.3)))); p = P.p; w = [0, 1][t > .45]; d = .34 * (1 - ease((t - .1) / .12)) if t < .3 else .34 * ease((t - .32) / .2) * (1 - ease((t - .62) / .13)); up = ease((t - 1.15) / .25); sd.location = (.30, -.10 - .1 * up, .02 + d + .5 * up); sd.rotation_euler = (.0, .15 * up, 0); ln = 1 - ease((t - 1.2) / .3); p['body'].rotation_euler.x = -.30 * ln; p['head'].rotation_euler = (-.35 * ln + .08, 0, .5 + .3 * (1 - ln)); arm(p, 1, lerp(1.35, .55, ln) - .5 * d * ln, .12, lerp(.9, .1, ln)); [setattr(p['knees'][i].rotation_euler, 'x', lerp(-.7, -1.35, ease((t - 1.4) / .5))) for i in (0, 1)]; blink_p(p, t, (.74, 1.9))
        for i, o in enumerate(st): a = (t * 1.5 + i / 26) % 1; o.location = (.30, -.10 + 2.0 * a ** 1.6, -.05 - 2.6 * a ** 1.3); o.rotation_euler.x = -.5 - .3 * a; o.hide_render = op <= 0 or a > op * 1.5 or t > L + 1; o.scale = (1 - .5 * a,) * 3
        cam.put(lerp((-.1, -3.5, .55), (.1, -4.2, .25), ease((t - .6) / .8)), lerp((-.15, 0, .55), (.1, 0, .15), ease((t - .6) / .8)), (-.1, -.3, .4), .012, t)
    return f
def s_ireland():
    """Wheels down. Green everywhere. A welcoming committee with wool."""
    erin(); P = Plane('happy', spin=False); S = [sheep(i) for i in range(5)]; F = [(-2.0, -1.2, -.6), (-1.0, -2.1, -.2), (1.3, -1.7, .5), (2.1, -.6, 1.2), (.3, -2.6, .15)]; cottage(3.5, 15, -.2, .9); p = P.p; cam = Cam(32)
    def f(t, L):
        x = 3.5 * (1 - ease(t / 1.1)); P.spin = t < .9; P.put(t, (.2 + x, 2.2, GZ), -pi / 2, 0, .05 * math.exp(-max(0, t - 1.0) * 5) * math.sin((t - 1.0) * 14) * (t > 1.0), -x * 2.7); u = ease((t - 1.3) / .3); p['root'].rotation_euler.z = pi + .5 * u; p['head'].rotation_euler = (.05, .1 * math.sin(t * 3), .75 * u - .5 * ease((t - 2.0) / .2) + .5 * ease((t - 2.6) / .2)); arm(p, 1, lerp(1.1, 1.5, u), .05, lerp(.4, 1.05 + .4 * math.sin(t * 9), u)); blink_p(p, t, (1.2, 2.3))
        for i, ((g, h), (a, b, c)) in enumerate(zip(S, F)): g.location = (a, b, .10 * abs(math.sin(t * 8 + i)) * (t < .9)); g.rotation_euler.z = c; h.rotation_euler = (.08 * math.sin(t * 8 + i), .2 * math.sin(t * 1.5 + i) * (t > 1.2), 0)
        cam.put(lerp((-.6, -7.2, 1.5), (.0, -5.7, 1.75), ease(t / L)), lerp((0, 2, 2.3), (.0, 1.5, 2.0), ease(t / L)), None, .012, t)
    return f
def s_compass():
    """It was the compass, officer."""
    erin(); p = doug('happy'); g, n = compass(r=.125); cam = Cam(44, 3.5)
    def f(t, L):
        stand(p); p['root'].rotation_euler.z = pi + .1; arm(p, 0, .55, .45, 1.9); arm(p, 1, 1.05, -.05, .75); p['head'].rotation_euler = (.02, -.12 * ease((t - .4) / .2), -.1 + .35 * ease((t - .8) / .2)); blink_p(p, t, (.45, 1.2)); bpy.context.view_layer.update(); h = p['elbows'][1].matrix_world @ Vector((0, .05, -.30)); g.location = h + Vector((0, -.03, .10)); g.rotation_euler = (0, .06 * math.sin(t * 8), .0); n.rotation_euler.y = t * 15; cam.put(lerp((.12, -2.7, 1.52), (.12, -2.25, 1.50), ease(t / L)), (.12, 0, 1.44), (0, -.3, 1.45), .006, t)
    return f
def s_deck():
    """Fourteen days without flying, spent on a deck chair."""
    day(); sea(-9, '#1c86ae'); dk = mat('dk', '#d9a566', .6, bump=.25, vary=.2); [box((.19, 7, .08), (-3 + i * .2, 1.0, -.04), dk) for i in range(31)]; wt = mat('rail', '#ffffff', .35, coat=.3); [cyl(.03, 1.05, (-3 + i * .75, 3.2, .52), wt) for i in range(9)]; [tube([(-3.2, 3.2, z), (3.2, 3.2, z)], .028, wt) for z in (.4, .72, 1.05)]; lr = _torus(.30, .085, (-.95, 3.1, .78), mat('ring_', '#ff5a36', .5), None, (pi / 2, 0, 0)); box((1.72, .04, .78), (.35, 3.1, 1.72), mat('sgn', '#fffdf4', .7), bevel=.02); rd = mat('nored', '#d8231c', .6, emit=.1); [cyl(.025, .6, (x, 3.14, 1.15), wt) for x in (-.35, 1.05)]; text('NO FLYING', .235, (.35, 3.07, 1.89), rd, depth=.002); cd = text('14 DAYS', .225, (.35, 3.07, 1.57), mat('ink', '#1f2a36', .6), depth=.002); ch = empty((0, .55, 0)); cv = mat('canv', '#ff8a3a', .8); w2 = mat('chw', '#9a6534', .5); box((.62, .95, .04), (0, .10, .42), cv, (-.10, 0, 0), ch); box((.62, .05, .98), (0, .78, .82), cv, (-.5, 0, 0), ch); [tube([(x, -.55, 0), (x, .98, 1.25)], .025, w2, ch) for x in (-.34, .34)]; [tube([(x, .9, 0), (x, -.45, .46)], .025, w2, ch) for x in (-.34, .34)]; p = doug('happy'); p['root'].parent = ch; p['root'].location = (0, .38, -.38); p['root'].rotation_euler.z = pi; dr = empty(); cyl(.035, .13, (0, 0, 0), mat('juice', '#ffb52e', .1, coat=1, emit=.2), .045, dr); tube([(0, 0, .04), (.02, 0, .12), (.05, 0, .15)], .006, mat('straw', '#e0362c', .5), dr); cam = Cam(36, 7); gull = []
    def f(t, L):
        sit(p, .10, -.35, 1.35); p['body'].rotation_euler.x = .48; p['head'].rotation_euler = (-.32, .05 * math.sin(t * 3), .1); u = ease((t - .9) / .35) * (1 - ease((t - 1.9) / .3)); arm(p, 0, 2.3, .55, 1.7); arm(p, 1, 1.0 + .1 * u, .12, .9 + .55 * u); [setattr(p['knees'][i].rotation_euler, 'x', -.35 + .12 * math.sin(t * 5 + i * 1.6)) for i in (0, 1)]; blink_p(p, t, (.6, 1.0, 1.7)); bpy.context.view_layer.update(); dr.location = p['elbows'][1].matrix_world @ Vector((0, .05, -.30)) + Vector((0, 0, .06)); s = .02 * math.sin(t * 1.3); cam.put(lerp((.35, -3.4, 1.35), (.15, -2.8, 1.45), ease(t / L)), lerp((.12, 1, 1.05), (.12, 1, 1.12), ease(t / L)), (0, .8, 1.1), .008, t, s)
    return f
def convertible():
    g = empty(name='conv'); m = mat('conv', '#f2e6c4', .2, coat=1); K = mat('ctyre', '#1a1a1a', .85); ch = mat('chr', '#dfe6ea', .12, .95); b = blob([((0, y, .68), (.62, .7, .30)) for y in (-1.7, -1.0, -.3)] + [((0, y, .66), (.80, .8, .33)) for y in (.3, 1.2, 1.8)], .06, 6, 'conv'); b.data.materials.append(m); b.parent = g
    for x in (-.82, .82):
        for y in (-1.5, 1.45): cyl(.38, .22, (x, y, .38), K, parent=g, rot=(0, pi / 2, 0)); cyl(.20, .24, (x, y, .38), mat('wht', '#ffffff', .5), parent=g, rot=(0, pi / 2, 0)); f = ball((.20, .58, .22), (x, y, .74), m, g)
    box((.5, .12, .55), (0, -2.35, .70), ch, parent=g, bevel=.08); [ball((.14, .16, .14), (q * .52, -2.1, .92), ch, g) for q in (1, -1)]; [ball((.11, .05, .11), (q * .52, -2.24, .92), mat('hl', '#fff6d8', .1, emit=2), g) for q in (1, -1)]; box((1.9, .1, .12), (0, -2.5, .42), ch, parent=g, bevel=.04); box((1.25, .04, .42), (0, -.25, 1.18), pane_(), (.3, 0, 0), g); [box((1.3, .05, .04), (0, -.18, 1.40), ch, parent=g)]; return g
def pane_(): from octopus import pane; return pane(.85)
def confetti(n=170, seed=3):
    R = R_(seed); c = [mat('cf%d' % i, q, .7, emit=.15) for i, q in enumerate(('#ffd23f', '#ff5a5a', '#4fb8ff', '#ffffff', '#7ad04a'))]; return [(box((.07, .004, .045), (0, 0, 0), c[i % 5]), R.uniform(-3.5, 3.5), R.uniform(-2.5, 9), R.uniform(0, 7), R.uniform(0, 6), R.uniform(.7, 1.3)) for i in range(n)]
def flutter(C, t):
    for o, x, y, z, a, v in C: o.location = (x + .25 * math.sin(t * 2 * v + a), y, (z - 1.3 * v * t) % 7); o.rotation_euler = (t * 5 * v + a, a, t * 3 + a)
def broadway():
    """Brick canyon with flags and a crowd on both sides."""
    day(); R = R_(6); box((60, 120, .1), (0, 40, -.05), mat('road', '#8a8f96', .9, vary=.1)); wn = mat('bw', '#3b5468', .2, coat=.6); W = []
    for q in (1, -1):
        y = -4
        while y < 75: w, h = R.uniform(6, 10), R.uniform(12, 30); c = R.choice(('#c98a5a', '#b5623e', '#d9c19a', '#a9b4bd', '#e0b890')); box((8, w, h), (q * 9.2, y + w / 2, h / 2), mat('bd' + c, c, .9, vary=.1)); W += [((.1, .9, 1.3), (q * 5.17, y + 1 + j * 1.6, 2.6 + k * 2.4)) for j in range(int((w - 1) / 1.6)) for k in range(int((h - 2) / 2.4)) if y < 45]; y += w
    boxes(W, wn); skl = mat('sk1', '#b9c6d2', .9); box((9, 6, 50), (0, 95, 25), skl); cyl(1.6, 12, (0, 95, 55), skl, .1)
    P = []
    for i in range(7): c = [('#d8433b', '#f0c6a4', '#3a2418'), ('#2f6fd0', '#8a5636', '#1a1210'), ('#ffc02e', '#e0a882', '#8a5a2a'), ('#39a86b', '#c98a62', '#2a1710'), ('#8a5ac0', '#f3cdb0', '#c8752c'), ('#f2f2f2', '#6b4226', '#1a1210'), ('#e07a3a', '#efc3a0', '#5a3a20')][i]; p = person(shirt=c[0], skin=c[1], hair=c[2], style=('short', 'bun', 'messy', 'long')[i % 4]); stand(p); [arm(p, k, 2.9, -.45, .2) for k in (0, 1)]; P.append(p)
    L = []
    for q in (1, -1):
        for k in range(15): p = clone_p(P[(k * 3 + (q > 0)) % 7]); p['root'].location = (q * (3.05 + .55 * (k % 2)), .5 + k * .85, 0); p['root'].rotation_euler.z = q * pi / 2 + (.5 if q > 0 else -.5); L.append(p)
    [setattr(p['root'], 'location', (0, -60, 0)) for p in P]; return L
def s_parade():
    L = broadway(); g = convertible(); p = doug(); p['root'].parent = g; C = confetti(); cam = Cam(32)
    def f(t, D):
        y = 7.6 - 2.1 * t; g.location = (0, y, 0); g.rotation_euler = (.006 * math.sin(t * 15), 0, 0); stand(p); p['root'].location = (0, .55, .42); p['root'].rotation_euler.z = pi; arm(p, 0, 2.75, -(.25 + .22 * math.sin(t * 9)), .35); arm(p, 1, 2.75, -(.25 + .22 * math.sin(t * 9 + 1.5)), .35); p['head'].rotation_euler = (.05, 0, .5 * math.sin(t * 2.4)); blink_p(p, t, (.8, 1.6)); [setattr(q['root'].location, 'z', .16 * abs(math.sin(t * 8 + i * 1.7))) for i, q in enumerate(L)]; flutter(C, t); cam.put(lerp((.9, -2.6, 1.15), (.4, -2.3, 1.35), ease(t / D)), lerp((0, 7, 2.3), (0, 5, 2.0), ease(t / D)), None, .02, t)
    return f
def s_shrug():
    """He never admits a thing. He does shrug."""
    L = broadway(); p = doug(); C = confetti(120, 5); cam = Cam(46, 2.5)
    def f(t, D):
        stand(p); p['root'].rotation_euler.z = pi; u = ease((t - .25) / .25) * (1 - .75 * ease((t - 1.1) / .25)); [arm(p, i, .25 + .25 * u, .12 + .45 * u, .4 + 1.1 * u) for i in (0, 1)]; p['body'].location.z = .86 + .02 * u; p['head'].rotation_euler = (.03, .20 * u, .0); p['head'].location.z = .545 - .03 * u; [setattr(q['root'].location, 'z', .16 * abs(math.sin(t * 8 + i * 1.7))) for i, q in enumerate(L)]; flutter(C, t); blink_p(p, t, ()); k = ease((t - 1.05) / .08) * (1 - ease((t - 1.38) / .08)); o = p['lids'][0]; o.hide_render = k < .15; o.scale.z = max(.05, k); o.location.z = .155 + .046 * (1 - k); cam.put(lerp((.05, -2.25, 1.55), (.0, -1.75, 1.55), ease(t / D)), (0, 0, 1.46), (0, -.15, 1.5), .006, t)
    return f
def s_needle():
    """The needle thinks about west, then picks its own way."""
    day(); sea(-30); clouds([((-5, 20, 1), 4), ((6, 26, 4), 5), ((0, 40, -3), 8), ((3, 12, -5), 3)]); g, n = compass(r=.62); pl = Plane('happy'); pl.g.scale = (.16,) * 3; cam = Cam(36, 8)
    def f(t, L):
        g.location = (0, 0, .05 + .02 * math.sin(t * 2)); g.rotation_euler = (.04, .03 * math.sin(t * 2.4), .10 * math.sin(t * 1.2)); q = max(0, t - .95); a = -pi / 2 + .05 * math.sin(t * 20) if t < .95 else pi / 2 - pi * math.exp(-q * 5.5) * math.cos(q * 8); n.rotation_euler.y = a; u = ease((t - 1.1) / 1.2); pl.put(t, (-1.3 + 2.6 * u, -.35, .92 + .1 * math.sin(pi * u)), pi / 2, 0, -.12); cam.put(lerp((.2, -3.5, .25), (0, -2.9, .2), ease(t / L)), (0, 0, .18), (0, 0, .1), .006, t)
    return f
def s_cta():
    """Sunset, a wave, and a passenger."""
    day(True); sea(-22, '#2a7aa0'); C = clouds([((-7, 30, 0), 4.5), ((8, 40, 4), 6), ((0, 60, -2), 9), ((-4, 12, -5), 2.5)]); P = Plane('happy', woolly=True); area((1.5, -4, 3), (0, 3, 1), 2, 190, '#ffe0b8'); cam = Cam(38)
    def f(t, L):
        for i, c in enumerate(C): c.location.x = (-7, 8, 0, -4)[i] + 2.2 * t
        P.put(t, (.45, 3.4, .1 + .10 * math.sin(t * 2.2)), -pi / 2 + .12, .05 * math.sin(t * 1.7), .02 * math.sin(t * 2)); p = P.p; p['root'].rotation_euler.z = pi + .5; p['head'].rotation_euler = (.05, .08 * math.sin(t * 3), .75); arm(p, 1, 1.5, .05, 1.05 + .4 * math.sin(t * 9)); blink_p(p, t, (.9, 2.3)); u = ease((t - .9) / .25); P.sh.location.z = lerp(-.45, .20, u); P.shh.rotation_euler = (.08 * math.sin(t * 9), .15 * math.sin(t * 2.5), 0); cam.put(lerp((-.1, -3.6, 1.0), (.0, -1.2, 1.2), ease(t / L)), lerp((-.1, 3, 1.0), (.38, 3, 1.12), ease(t / L)), None, .02, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
