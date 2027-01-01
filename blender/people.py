"""Posable cartoon people for 3D stories. person() is about 1.8 units (metres) tall, stands on z = 0 and faces +Y, like child() in kit.py.
Rigs: root, body (lean), head, arms / elbows (left first, x > 0), legs / knees. Rotations about x: positive swings an arm or leg forward."""
from kit import *
from kit import _new, _face, _obj
pi = math.pi

def hair_style(h, style, color):
    if style == 'bald': return
    hr = mat('hair', color, .6, bump=.7, bump_scale=45); cap = [((0, -.035, .20), (.176, .165, .155)), ((0, -.02, .285), (.15, .15, .06))]
    if style == 'short': parts = cap + [((.04, .10, .30), (.10, .05, .035)), ((-.05, .10, .305), (.09, .05, .035))]
    elif style == 'messy':
        R = random.Random(3); parts = cap + [((R.uniform(-.13, .13), R.uniform(-.12, .13), R.uniform(.27, .33)), (.040, .042, .042)) for _ in range(30)]
    elif style == 'long': parts = cap + [((0, -.10, .08), (.17, .11, .2)), ((.14, -.02, .06), (.045, .09, .2)), ((-.14, -.02, .06), (.045, .09, .2)), ((.05, .11, .30), (.10, .05, .03)), ((-.06, .10, .30), (.09, .05, .03))]
    elif style == 'bun': parts = cap + [((0, -.06, .37), (.075, .075, .065)), ((0, .09, .30), (.13, .05, .03))]
    elif style == 'curly':
        R = random.Random(5); parts = [((.19 * math.cos(a) * math.cos(b), -.03 + .17 * math.sin(a) * math.cos(b) - .02, .19 + .19 * math.sin(b)), (.065,) * 3) for a, b in ((R.uniform(0, 2 * pi), R.uniform(.05, 1.5)) for _ in range(60)) if not (math.sin(a) > .35 and b < .85)] + cap
    o = blob(parts, .012, 4, 'hair'); o.data.materials.append(hr); o.parent = h
    return o

def beard(h, color, size=1.0):
    """Beard hung from the chin; scale the returned object's z to grow it."""
    o = blob([((0, .115, .055), (.095, .055, .05)), ((.08, .085, .085), (.045, .05, .06)), ((-.08, .085, .085), (.045, .05, .06)), ((0, .12, -.02), (.08, .05, .075)), ((0, .12, -.10), (.05, .04, .08))], .011, 4, 'beard')
    o.data.materials.append(mat('beard', color, .6, bump=.9, bump_scale=60)); o.parent = h; o.scale = (1, 1, size); return o

def person(skin='#e0a882', hair='#3a2418', shirt='#e8b730', pants='#34507a', shoes='#f2f2f2', style='short', face='happy', scale=1.0, sleeves=True, stache=None, cap=None, glasses=False, collar=None, hood=False, head=1.28):
    root = empty(name='person'); root.scale = (scale,) * 3
    sk = mat('skin', skin, .5, sss=.25); sh = mat('shirt', shirt, .85, sheen=.5, bump=.3, bump_scale=60); pa = mat('pants', pants, .9, sheen=.3, bump=.3, bump_scale=70); so = mat('shoe', shoes, .5); sole = mat('sole', '#ffffff', .7)
    legs, knees, arms, elbows = [], [], [], []
    for s in (1, -1):
        l = empty((s * .088, 0, .86), root, 'leg'); legs.append(l); tube([(0, 0, .02), (0, .005, -.2), (0, 0, -.41)], .078, pa, l, [1.12, 1, .86])
        k = empty((0, 0, -.41), l, 'knee'); knees.append(k); tube([(0, 0, .02), (0, -.005, -.2), (0, 0, -.37)], .066, pa, k, [1, .95, .92])
        ball((.066, .125, .05), (0, .045, -.40), so, k); ball((.07, .13, .02), (0, .045, -.435), sole, k)
    body = empty((0, 0, .86), root, 'body')
    t = blob([((0, 0, .0), (.165, .115, .10)), ((0, 0, .16), (.158, .108, .16)), ((0, 0, .26), (.168, .110, .17)), ((0, 0, .08), (.162, .110, .15)), ((0, 0, .36), (.185, .115, .16)), ((.14, 0, .46), (.07, .075, .06)), ((-.14, 0, .46), (.07, .075, .06)), ((0, 0, .50), (.09, .08, .05))], .013, 6, 'torso'); t.data.materials.append(sh); t.parent = body
    ball((.168, .118, .075), (0, 0, -.035), pa, body); cyl(.168, .035, (0, 0, .035), mat('belt', '#3a2a1c', .5), parent=body).scale = (1, .70, 1)
    if collar: [box((.09, .02, .05), (s * .055, .085, .545), mat('collar', collar, .7), (-.5, 0, s * -.5), body, .008) for s in (1, -1)]
    if hood: o = blob([((0, -.09, .52), (.13, .07, .08)), ((.09, -.03, .53), (.05, .07, .05)), ((-.09, -.03, .53), (.05, .07, .05))], .013, 5, 'hood'); o.data.materials.append(sh); o.parent = body; [tube([(s * .04, .10, .50), (s * .045, .122, .42), (s * .04, .125, .36)], .006, sole, body) for s in (1, -1)]
    for s in (1, -1):
        a = empty((s * .195, 0, .47), body, 'arm'); arms.append(a); tube([(0, 0, .01), (s * .025, 0, -.13), (s * .03, 0, -.27)], .058, sh, a, [1.05, 1, .86])
        e = empty((s * .03, 0, -.27), a, 'elbow'); elbows.append(e); m = sh if sleeves else sk; tube([(0, 0, .02), (0, .0, -.12), (0, .0, -.215)], .047, m, e, [1.05, 1, .9]); ball((.043, .05, .058), (0, .008, -.265), sk, e); ball((.017, .022, .032), (-s * .036, .03, -.25), sk, e)
    h = empty((0, 0, .545), body, 'head'); h.scale = (head,) * 3; cyl(.052, .12, (0, 0, .0), sk, parent=h); ball((.152, .158, .172), (0, .012, .165), sk, h); _face(h, sk, face)
    [ball((.02, .035, .045), (s * .155, .0, .155), sk, h) for s in (1, -1)]; hair_style(h, style, hair)
    if stache: tube([(-.062, .150, .080), (-.028, .172, .097), (0, .176, .094), (.028, .172, .097), (.062, .150, .080)], .015, mat('stache', stache, .7, bump=.8, bump_scale=80), h, [.35, 1, .85, 1, .35])
    if cap: c = mat('cap', cap, .75, bump=.2, bump_scale=60); o = ball((.182, .185, .13), (0, -.01, .245), c, h); ball((.12, .13, .014), (0, .185, .262), c, h, (-.12, 0, 0))
    if glasses:
        g = mat('frame', '#20242a', .3); [_torus(.043, .0055, (s * .06, .178, .158), g, h, (pi / 2, 0, -s * .22)) for s in (1, -1)]; tube([(-.018, .19, .162), (0, .194, .166), (.018, .19, .162)], .0055, g, h)
    return dict(root=root, body=body, head=h, arms=arms, elbows=elbows, legs=legs, knees=knees, skin=sk, shirt=sh)

def _torus(R, r, loc, m, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=40, minor_segments=10, location=loc, rotation=rot); return _obj(m, parent=parent, smooth=True)

def arm(p, i, up=0, out=0, bend=0, twist=0):
    """Arm i (0 has x > 0). up: 0 hangs, 1.57 points forward, 3 overhead. out: away from the body. bend: elbow."""
    s = 1 if i == 0 else -1; p['arms'][i].rotation_euler = (up, -s * out, s * twist); p['elbows'][i].rotation_euler = (bend, 0, 0)

def stand(p):
    for i in (0, 1): p['legs'][i].rotation_euler = (0, 0, 0); p['knees'][i].rotation_euler = (0, 0, 0); arm(p, i, .05, .08, .15)

def sit(p, spread=.08, knee=-1.5, hip=1.5):
    """Bend for a seat: put the root so that z + .86 * scale is just above the seat."""
    for i, s in ((0, 1), (1, -1)): p['legs'][i].rotation_euler = (hip, 0, -s * spread); p['knees'][i].rotation_euler = (knee, 0, 0)

def walk(p, t, f=1.7, a=.55, arms=True):
    """Walk cycle; returns how far the hips drop. Move the root by about 1.35 m per second at f = 1.7."""
    w = 2 * pi * f / 2 * t
    for i, q in ((0, 0), (1, pi)):
        p['legs'][i].rotation_euler = (a * math.sin(w + q), 0, 0); p['knees'][i].rotation_euler = (-(.12 + .75 * max(0, math.cos(w + q)) ** 1.5), 0, 0)
        if arms: arm(p, i, -.75 * a * math.sin(w + q), .07, .35)
    return -.028 * abs(math.sin(w))

def lids(p):
    """Eyelids for blinking: two skin half-shells, hidden until blink_p() closes them."""
    out = []
    for s in (1, -1): o = ball((.039, .021, .046), (s * .06, .1475, .155), p['skin'], p['head'], (0, 0, -s * .3), seg=24); o.scale.z = .01; out.append(o)
    p['lids'] = out; return out

def blink_p(p, t, times):
    k = max([max(0, 1 - abs(t - b) / .09) for b in times] + [0])
    for o in p['lids']: o.hide_render = k < .15; o.scale = (1, 1, max(.05, k)); o.location.z = .155 + .046 * (1 - k)

def text(s, size, loc, m, rot=(pi / 2, 0, 0), parent=None, depth=.004, align='CENTER'):
    import os
    cu = bpy.data.curves.new('text', 'FONT'); cu.body = s; cu.size = size; cu.extrude = depth; cu.bevel_depth = size * .030; cu.bevel_resolution = 1; cu.align_x = align; cu.align_y = 'CENTER'
    try: cu.font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Montserrat.ttf'), check_existing=True)
    except RuntimeError: pass
    o = bpy.data.objects.new('text', cu); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; o.parent = parent; cu.materials.append(m); return o

def cloud(loc, size, m, seed=0, parent=None):
    R = random.Random(seed); ps = [((R.uniform(-1, 1) * size, R.uniform(-.45, .45) * size, R.uniform(-.05, .22) * size * (1 - abs(q) * .3)), (size * R.uniform(.26, .5),) * 3) for q in [R.uniform(-1, 1) for _ in range(11)]]
    o = blob(ps, size * .07, 4, 'cloud'); d = o.modifiers.new('d', 'DISPLACE'); tx = bpy.data.textures.new('ct', 'CLOUDS'); tx.noise_scale = size * .22; d.texture = tx; d.strength = size * .16
    o.data.materials.append(m); o.location = loc; o.scale.z = .62; o.parent = parent; return o

def cloud_mat(): return mat('cloud', '#ffffff', 1.0, sss=.6, emit=.12)

def clone_p(p):
    """Copy of a posed person that shares all meshes."""
    m = {}
    def cp(o):
        n = o.copy(); m[o] = n; bpy.context.collection.objects.link(n)
        for c in o.children: d = cp(c); d.parent = n
        return n
    cp(p['root']); f = lambda v: [m[x] for x in v] if isinstance(v, list) else m.get(v, v) if isinstance(v, bpy.types.Object) else v
    return {k: f(v) for k, v in p.items()}

def mug(parent=None, col='#4aa3e0'):
    g = empty(parent=parent, name='mug'); m = mat('mug', col, .3, coat=.6); lathe([(0, -.05), (.04, -.05), (.042, .05), (.036, .05), (.034, -.04), (0, -.04)], m, parent=g, seg=32); _torus(.026, .006, (.05, 0, 0), m, g, (pi / 2, 0, 0)); return g
