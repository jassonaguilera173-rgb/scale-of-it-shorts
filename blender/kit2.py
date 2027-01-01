"""More characters and props for the 3D stories, in metres: people, boats, barges, a drilling rig, a whirlpool, instanced trees."""
from kit import *
from kit import _new, _ss, _mix, _obj, _copy, _face
pi = math.pi

def person(skin='#c98a62', hair='#2a1710', top='#d8433b', pants='#33507a', face='happy', hat=None, beard=None, long_hair=False, dress=None, vest=None, scale=1.3, children=False):
    """Cartoon person about 1.6 m tall facing +Y. Returns root, head, arms [L, R], legs [L, R] (pivots; positive x-rotation swings forward).
    hat: None, 'straw', 'hard', 'lamp' (hard hat with a lit lamp), 'army'. dress: colour, replaces top and trousers."""
    root = empty(name='person'); root.scale = (scale,) * 3; sk = mat('skin', skin, .5, sss=.25); cl = mat('top', dress or top, .85, sheen=.5, bump=.3, bump_scale=60); pt = mat('pants', pants, .9, bump=.3, bump_scale=70, sheen=.3); hr = mat('hair', hair, .4, bump=.7, bump_scale=45)
    shoe = mat('shoe', '#3b2a20' if not dress else '#ffffff', .6); legs, arms = [], []
    for s in (1, -1):
        g = empty((s * .068, 0, .42), root, 'leg'); legs.append(g)
        tube([(0, 0, 0), (0, .012, -.18), (0, 0, -.36)], .058 if not dress else .044, pt if not dress else sk, g, [1.05, 1, .85]); ball((.052, .092, .042), (0, .03, -.38), shoe, g)
    if dress: lathe([(0, .30), (.215, .30), (.20, .36), (.15, .55), (.115, .72), (.12, .80), (.07, .86), (0, .87)], cl, parent=root).scale.y = .85
    else:
        o = lathe([(0, .38), (.11, .38), (.135, .42), (.14, .52), (.145, .68), (.14, .78), (.08, .855), (0, .87)], cl, parent=root); o.scale.y = .8
        b = lathe([(0, .36), (.10, .36), (.135, .39), (.139, .45), (0, .46)], pt, parent=root); b.scale.y = .82
        if vest: v = lathe([(.143, .46), (.152, .52), (.156, .68), (.15, .77), (.11, .82)], mat('vest', vest, .8, emit=.15), parent=root); v.scale.y = .82; w = lathe([(.158, .56), (.16, .60)], mat('refl', '#fdfbe8', .3, emit=.6), parent=root); w.scale.y = .82
    for s in (1, -1):
        a = empty((s * .125, 0, .785), root, 'arm'); arms.append(a)
        tube([(0, 0, 0), (s * .06, .01, -.12), (s * .07, .05, -.29)], .036, sk, a); tube([(0, 0, 0), (s * .055, .01, -.10)] if dress else [(0, 0, 0), (s * .058, .01, -.12), (s * .068, .03, -.21)], .055, cl, a, [.95, 1] if dress else [1, .95, .9]); ball(.044, (s * .07, .06, -.32), sk, a)
    h = empty((0, 0, .9), root, 'phead'); cyl(.045, .1, (0, 0, -.01), sk, parent=h); ball((.155, .16, .17), (0, .01, .16), sk, h); [ball((.022, .03, .036), (s * .153, .0, .145), sk, h) for s in (1, -1)]; _face(h, sk, face)
    if long_hair:
        b = blob([((0, -.055, .19), (.178, .172, .172)), ((0, -.005, .285), (.15, .15, .062)), ((0, -.10, .06), (.17, .11, .17)), ((.125, -.03, .05), (.05, .09, .15)), ((-.125, -.03, .05), (.05, .09, .15))], .012, 6, 'bob')
        if long_hair == 'curly': d = b.modifiers.new('d', 'DISPLACE'); tx = bpy.data.textures.new('curl', 'CLOUDS'); tx.noise_scale = .045; d.texture = tx; d.strength = .075
        b.data.materials.append(hr); b.parent = h
    elif hair: b = blob([((0, -.045, .205), (.165, .15, .155)), ((0, .01, .285), (.145, .14, .06)), ((0, -.09, .12), (.13, .08, .1))], .012, 5, 'short'); b.data.materials.append(hr); b.parent = h
    if beard: bm = mat('beard', beard, .8, bump=.8, bump_scale=40); b = blob([((0, .09, .035), (.105, .085, .055)), ((.095, .06, .075), (.045, .07, .06)), ((-.095, .06, .075), (.045, .07, .06))], .01, 4, 'beard'); b.data.materials.append(bm); b.parent = h
    if hat == 'straw': S = mat('straw', '#e6c46a', .9, bump=1, bump_scale=60); lathe([(0, .40), (.09, .395), (.13, .36), (.155, .27), (.29, .245), (.30, .252), (.16, .29)], S, parent=h); lathe([(.150, .285), (.163, .283), (.152, .325), (.142, .327)], mat('band', '#b8352e', .7), parent=h)
    if hat in ('hard', 'lamp', 'army'):
        S = mat('hat', {'hard': '#ff8c1a', 'lamp': '#ffd21f', 'army': '#5a6b3a'}[hat], .35, coat=.3 if hat != 'army' else 0); lathe([(0, .385), (.09, .37), (.15, .31), (.178, .22), (.20, .205), (.20, .197), (.17, .2)], S, parent=h)
        if hat != 'army': box((.03, .30, .02), (0, 0, .378), S, parent=h, bevel=.008)
        if hat == 'lamp': cyl(.034, .04, (0, .185, .27), mat('lampb', '#333333', .4), parent=h, rot=(pi / 2, 0, 0)); ball((.028, .014, .028), (0, .208, .27), mat('lampl', '#fff3c4', .2, emit=14), h)
    return dict(root=root, head=h, arms=arms, legs=legs)

def run(p, t, f=2.6, amp=.85, ph=0):
    """Swing arms and legs; returns the bounce height."""
    w = 2 * pi * f * .5 * t + ph; a = amp * math.sin(w)
    p['legs'][0].rotation_euler.x = a; p['legs'][1].rotation_euler.x = -a; p['arms'][0].rotation_euler = (.5 - a * 1.1, 0, .1); p['arms'][1].rotation_euler = (.5 + a * 1.1, 0, -.1); return .09 * abs(math.cos(w))

def cheer(p, t, ph=0, base=0):
    z = .16 * abs(math.sin(5.4 * t + ph)); p['root'].location.z = base + z
    for a, s in zip(p['arms'], (1, -1)): a.rotation_euler = (0, -s * (2.55 + .2 * math.sin(9 * t + ph)), 0)
    p['head'].rotation_euler = (.12, .1 * math.sin(4 * t + ph), 0)

class Copies:
    """Cheap repeats of any object tree as collection instances."""
    def __init__(s, root):
        s.c = bpy.data.collections.new('proto')
        def mv(o):
            for u in list(o.users_collection): u.objects.unlink(o)
            s.c.objects.link(o); [mv(q) for q in o.children]
        mv(root)
    def add(s, loc, yaw=0, size=1, parent=None):
        e = bpy.data.objects.new('i', None); e.instance_type = 'COLLECTION'; e.instance_collection = s.c; bpy.context.collection.objects.link(e); e.location = loc; e.rotation_euler.z = yaw; e.scale = (size,) * 3; e.parent = parent; return e

def forest(spots, h=7, leafs=('#4f8f2f', '#6aa838', '#3f7a2c'), seed=1):
    """spots: [(x, y, z)]. Three tree shapes, repeated."""
    R = random.Random(seed); P = [Copies(tree((0, 0, 0), h, None, seed + i, c)) for i, c in enumerate(leafs)]
    return [R.choice(P).add(p, R.uniform(0, 6), R.uniform(.7, 1.25)) for p in spots]

def surface(f, xs, ys, m, name='surf'):
    """Smooth height field z = f(x, y)."""
    n = len(xs); me = bpy.data.meshes.new(name); me.from_pydata([(x, y, f(x, y)) for y in ys for x in xs], [], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(len(ys) - 1) for i in range(n - 1)])
    me.materials.append(m); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); [setattr(p, 'use_smooth', True) for p in me.polygons]; return o

def disc(f, r0, r1, m, rings=70, seg=160, power=2.0, name='disc'):
    """Polar height field z = f(r, a) from radius r0 to r1, finer near the middle."""
    vs, fs = [], []
    for j in range(rings):
        r = r0 + (r1 - r0) * (j / (rings - 1)) ** power
        for i in range(seg): a = 2 * pi * i / seg; vs.append((r * math.cos(a), r * math.sin(a), f(r, a)))
    for j in range(rings - 1):
        for i in range(seg): q = (i + 1) % seg; fs.append((j * seg + i, (j + 1) * seg + i, (j + 1) * seg + q, j * seg + q))
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); [setattr(p, 'use_smooth', True) for p in me.polygons]; return o

def swirl_mat(deep='#06303a', mid='#1f8f96', foam='#f4fffb', hole=9, reach=70, twist=3.2, foam_amt=.5):
    """Whirlpool water: foam streaks stretched along a spiral, dark towards the middle. Spin it by rotating the object."""
    m, nt, p = _new('swirl'); N = nt.nodes.new; L = nt.links.new
    tc = N('ShaderNodeTexCoord'); sep = N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'], sep.inputs[0]); fl = N('ShaderNodeCombineXYZ'); L(sep.outputs[0], fl.inputs[0]); L(sep.outputs[1], fl.inputs[1])
    ln = N('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; L(fl.outputs[0], ln.inputs[0]); r = ln.outputs['Value']
    def M(op, a, b=None):
        q = N('ShaderNodeMath'); q.operation = op
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): q.inputs[i].default_value = v
            else: L(v, q.inputs[i])
        return q.outputs[0]
    lr = M('LOGARITHM', M('MAXIMUM', r, .5), math.e); rot = N('ShaderNodeVectorRotate'); rot.rotation_type = 'Z_AXIS'; nm = N('ShaderNodeVectorMath'); nm.operation = 'NORMALIZE'; L(fl.outputs[0], nm.inputs[0]); L(nm.outputs[0], rot.inputs['Vector']); L(M('MULTIPLY', lr, twist), rot.inputs['Angle'])
    s2 = N('ShaderNodeSeparateXYZ'); L(rot.outputs[0], s2.inputs[0])
    def streak(k, z, detail):
        c = N('ShaderNodeCombineXYZ'); L(M('MULTIPLY', s2.outputs[0], k), c.inputs[0]); L(M('MULTIPLY', s2.outputs[1], k), c.inputs[1]); L(M('MULTIPLY', lr, z), c.inputs[2]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1; n.inputs['Detail'].default_value = detail; n.inputs['Distortion'].default_value = .3; L(c.outputs[0], n.inputs['Vector']); return n.outputs[0]
    n1, n2 = streak(5, 1.1, 7), streak(16, 3.0, 5); mixn = M('ADD', M('MULTIPLY', n1, .7), M('MULTIPLY', n2, .3))
    base = N('ShaderNodeValToRGB'); L(M('DIVIDE', r, reach), base.inputs[0]); e = base.color_ramp.elements; e[0].position = hole / reach * .35; e[0].color = (.0015, .008, .012, 1); e[1].position = .95; e[1].color = rgb(mid); x = e.new(hole / reach * 1.8); x.color = rgb(deep)
    fr = N('ShaderNodeMapRange'); fr.inputs[1].default_value = .50 + (1 - foam_amt) * .1; fr.inputs[2].default_value = .64 + (1 - foam_amt) * .08; L(mixn, fr.inputs[0]); near = N('ShaderNodeMapRange'); near.inputs[1].default_value = hole * .4; near.inputs[2].default_value = hole * 1.3; L(r, near.inputs[0]); far = N('ShaderNodeMapRange'); far.inputs[1].default_value = reach * .35; far.inputs[2].default_value = reach * 1.15; far.inputs[3].default_value = 1; far.inputs[4].default_value = .12; L(r, far.inputs[0])
    fac = M('MULTIPLY', M('MULTIPLY', fr.outputs[0], near.outputs[0]), far.outputs[0]); mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; L(fac, mx.inputs[0]); L(base.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = rgb(foam); L(mx.outputs[2], p.inputs['Base Color'])
    ro = N('ShaderNodeMapRange'); ro.inputs[3].default_value = .10; ro.inputs[4].default_value = .8; L(fac, ro.inputs[0]); L(ro.outputs[0], p.inputs['Roughness']); b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = .9; b.inputs['Distance'].default_value = .8; L(mixn, b.inputs['Height']); L(b.outputs[0], p.inputs['Normal']); return m

def water_mat(col='#1c7f8f', scale=.5, bump=.5, dist=.25, rough=.08, name='lake'):
    """Open water with small waves; move the 'flow' node to animate. Returns material, mapping node."""
    m, nt, p = _new(name); N = nt.nodes.new; tc = N('ShaderNodeNewGeometry'); mp = N('ShaderNodeMapping'); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 6; b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = dist
    nt.links.new(tc.outputs['Position'], mp.inputs[0]); nt.links.new(mp.outputs[0], n.inputs['Vector']); nt.links.new(n.outputs[0], b.inputs['Height']); nt.links.new(b.outputs[0], p.inputs['Normal']); p.inputs['Base Color'].default_value = rgb(col); p.inputs['Roughness'].default_value = rough; return m, mp

def falls_mat(name='falls', stretch=.07, scale=.9, base='#3aa3a8', foam=.42):
    """White streaky falling water. Animate mapping.inputs['Location'].z."""
    m, nt, p = _new(name); N = nt.nodes.new; L = nt.links.new; g = N('ShaderNodeNewGeometry'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 1, stretch); L(g.outputs['Position'], mp.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 8; L(mp.outputs[0], n.inputs['Vector']); r = N('ShaderNodeValToRGB'); L(n.outputs[0], r.inputs[0]); e = r.color_ramp.elements; e[0].position = foam - .1; e[0].color = rgb(base); e[1].position = foam + .13; e[1].color = (.95, 1, 1, 1); L(r.outputs[0], p.inputs['Base Color']); b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = 1; b.inputs['Distance'].default_value = .6; L(n.outputs[0], b.inputs['Height']); L(b.outputs[0], p.inputs['Normal']); p.inputs['Roughness'].default_value = .35; return m, mp

# ---------- boats and machines ----------
def boat(col='#c8362f', L=3.6, parent=None):
    """Small open fishing boat, bow towards +Y, floor near z=0."""
    g = empty(parent=parent, name='boat'); vs, fs, n, k = [], [], 17, 9
    for i in range(n):
        u = i / (n - 1); y = (u - .5) * L; w = .66 * (1 - max(0, (u - .55) / .45) ** 2.2) + .02; top = .42 + .18 * max(0, u - .5) ** 1.5 * 2
        for j in range(k): a = pi * j / (k - 1); vs.append((-w * math.cos(a), y, top - (top + .12) * math.sin(a) ** .55))
    for i in range(n - 1):
        for j in range(k - 1): a = i * k + j; fs.append((a, a + k, a + k + 1, a + 1))
    fs.append(tuple(range(k))); me = bpy.data.meshes.new('hull'); me.from_pydata(vs, [], fs); me.materials.append(mat('hull', col, .3, coat=.5)); o = bpy.data.objects.new('hull', me); bpy.context.collection.objects.link(o); o.parent = g; s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .05; s.offset = 0; [setattr(p, 'use_smooth', True) for p in me.polygons]
    W = mat('plank', '#d9b27a', .6, bump=.3, bump_scale=8); [box((1.2 if y < .6 else .95, .3, .05), (0, y, .30), W, parent=g, bevel=.01) for y in (-.95, .15)]
    lathe([(0, .17), (.56, .17), (.56, .15), (0, .15)], W, parent=g).scale = (1, L * .8, 1)
    tr = mat('whitet', '#fbf6ea', .5)
    for s in (0, k - 1): tube([Vector(vs[i * k + s]) + Vector((0, 0, .01)) for i in range(0, n, 2)], .035, tr, g)
    M = mat('motor', '#2b3036', .35, coat=.3); box((.26, .3, .4), (0, -L / 2 - .12, .62), M, parent=g, bevel=.06); box((.1, .12, .8), (0, -L / 2 - .1, .1), M, parent=g); tube([(0, -L / 2 + .05, .62), (0, -L / 2 + .55, .72)], .025, M, g); return g

def barge(col='#a5482f', parent=None):
    """Flat cargo barge 20 x 7 m, along Y."""
    g = empty(parent=parent, name='barge'); box((7, 20, 2.2), (0, 0, .7), mat('steel', col, .55, .2, bump=.5, bump_scale=1.2, vary=.25), parent=g, bevel=.25); box((6.2, 18, .3), (0, 0, 1.75), mat('deck', '#6d6a62', .8, vary=.2), parent=g)
    C = [mat('load%d' % i, c, .7, bump=.3, bump_scale=2) for i, c in enumerate(('#e0a02e', '#3f7fae', '#d9d2c0', '#57924a'))]; R = random.Random(hash(col) % 99)
    for y in (-6, -2, 2, 6):
        for x in (-1.5, 1.5):
            if R.random() < .75: h = R.uniform(1, 2.1); box((2.5, 3.2, h), (x, y, 1.9 + h / 2), R.choice(C), parent=g, bevel=.08)
    for s in (1, -1): [cyl(.28, .5, (s * 3, y, 2), mat('bol', '#22262a', .5), parent=g) for y in (-9, 9)]
    return g

def tug(parent=None):
    g = empty(parent=parent, name='tug'); H = mat('tugh', '#1f3f66', .35, coat=.4); W = mat('tugw', '#fbf6ea', .5); blob_ = blob([((0, 0, .5), (2.4, 5, 1.6)), ((0, 3, 1.0), (1.9, 3, 1.5))], .16, 4, 'tugh'); blob_.data.materials.append(H); blob_.parent = g
    tube([(2.2, -2.6, 1.7), (2.35, 1, 1.9), (0, 6, 2.6), (-2.35, 1, 1.9), (-2.2, -2.6, 1.7)], .22, mat('fender', '#1a1a1a', .9), g); box((2.8, 3.6, 2.2), (0, .2, 2.7), W, parent=g, bevel=.12); box((2.2, 2.0, 1.7), (0, .8, 4.5), W, parent=g, bevel=.12); box((2.3, 1.6, .7), (0, .8, 4.75), mat('tglass', '#0f2230', .05, coat=1), parent=g, bevel=.05); box((2.6, 2.4, .16), (0, .8, 5.4), mat('troof', '#e0322b', .4), parent=g, bevel=.05); cyl(.5, 2, (0, -1.4, 4.7), mat('funnel', '#e0322b', .4), .42, g); cyl(.52, .4, (0, -1.4, 5.3), mat('fband', '#1a1a1a', .5), .5, g); return g

def rig_tower(parent=None):
    """Lake drilling platform: deck on legs and a lattice derrick. Deck at z=5, top at about 32. Returns root, deck group (tilt it)."""
    g = empty(parent=parent, name='drill'); S = mat('rsteel', '#e8b020', .45, .2, vary=.15, bump_scale=.6); D = mat('rdeck', '#7a8288', .7, .2, vary=.15); T = mat('rtower', '#e23b2e', .45, .15); its = []
    boxes([((.8, .8, 14), (x, y, -2)) for x in (-6, 6) for y in (-5, 5)], S, g); box((15, 13, .8), (0, 0, 5), D, parent=g, bevel=.1)
    [tube([(x, -6.3, 6.4), (x + 3.5, -6.3, 6.4)], .06, S, g) for x in (-7, -3.5, 0, 3.5)]; [box((.08, .08, 1.1), (x, -6.3, 5.9), S, parent=g) for x in (-7, -3.5, 0, 3.5, 7)]
    w = lambda z: 2.6 - 1.7 * (z - 5.4) / 26; zs = [5.4 + 26 * i / 8 for i in range(9)]
    for z0, z1 in zip(zs, zs[1:]):
        a, b = w(z0), w(z1)
        for x, y in ((1, 1), (1, -1), (-1, -1), (-1, 1)): tube([(x * a, y * a, z0), (x * b, y * b, z1)], .17, T, g)
        for (x, y), (u, v) in (((1, 1), (1, -1)), ((1, -1), (-1, -1)), ((-1, -1), (-1, 1)), ((-1, 1), (1, 1))): tube([(x * a, y * a, z0), (u * b, v * b, z1)], .09, T, g); tube([(x * b, y * b, z1), (u * b, v * b, z1)], .09, T, g)
    box((2.4, 2.4, .5), (0, 0, 31.6), S, parent=g, bevel=.06); cyl(.22, 40, (0, 0, 10), mat('pipe', '#c8ccd0', .3, .9), parent=g); box((4, 3, 2.6), (-5, 3.6, 6.7), mat('cabin', '#f4f0e4', .6), parent=g, bevel=.1); box((2, .1, 1), (-5, 2.08, 7), mat('cwin', '#10222e', .05, coat=1), parent=g); [cyl(.9, 2.2, (4.5, y, 6.5), mat('tank', '#3f7fae', .4), parent=g) for y in (1.5, 4)]; return g

# ---------- scruffy dog ----------
TAN, GREY_, IVORY = (.50, .25, .09), (.20, .095, .04), (.90, .82, .68)
def _dogcol(c, k=0):
    n = noise.noise(Vector((c.x * 5, c.y * 5, c.z * 5))); return _mix(TAN, GREY_, _ss(-.1, .45, n + k))

def dog_head(root, loc, children=26, density=1.0):
    """Shaggy terrier head facing -Y: long muzzle, moustache, eyebrows, floppy ears (ears: pivots to swing)."""
    head = empty(loc, root, 'dhead'); EY = (.105, -.198, .055)
    hm = blob([((0, 0, .02), (.235, .235, .22)), ((0, -.20, -.06), (.115, .17, .095)), ((.06, -.28, -.085), (.07, .085, .06)), ((-.06, -.28, -.085), (.07, .085, .06)), ((0, -.22, -.14), (.08, .13, .045)), ((.1, -.1, -.05), (.12, .12, .12)), ((-.1, -.1, -.05), (.12, .12, .12))], .012, 5, 'dhm')
    ring = lambda c: min(math.dist(c, (s * EY[0], EY[1], EY[2])) for s in (1, -1))
    def col(c):
        muz = _ss(-.20, -.27, c.y) * .9; blaze = _ss(.06, .02, abs(c.x)) * _ss(.0, .05, c.z); chin = _ss(-.08, -.13, c.z); return _mix(_mix(_dogcol(c), IVORY, max(muz, blaze, chin)), (.05, .025, .015), _ss(.085, .068, ring(c)) * .85)
    def ln(c):
        r = ring(c)
        if r < .066 or math.dist(c, (0, -.375, -.035)) < .052: return 0
        brow = _ss(.09, .12, c.z) * _ss(-.08, -.16, c.y); mst = _ss(-.05, -.10, c.z) * _ss(-.18, -.26, c.y); bridge = _ss(.07, .03, abs(c.x)) * _ss(-.16, -.24, c.y) * _ss(-.06, -.02, c.z); return max(.15, .62 + .38 * max(brow, mst) - .5 * bridge) * min(1, .3 + (r - .066) * 7)
    fur(hm, int(4200 * density), .125, col, ln, children, 2); hm.parent = head; hv = [o for o in hm.children]
    nose = mat('nose', '#120c0b', .22, coat=.8); ball((.045, .034, .034), (0, -.378, -.03), nose, head); dark = mat('mouth', '#2a0f0c', .6); tg = ball((.036, .05, .012), (0, -.30, -.165), mat('tongue', '#e0706a', .35, sss=.4), head, rot=(.5, 0, 0)); eyes, lids, ears = [], [], []; lm = mat('dlid', '#6b3c1a', .8)
    for s in (1, -1):
        r, l = eye(head, (s * EY[0], EY[1], EY[2]), .062, '#8a4a18', '#5a2c0e'); r.rotation_euler = (0, 0, s * .2); l.data.materials[0] = lm; eyes.append(r); lids.append(l)
        p = empty((s * .17, .02, .16), head, 'dear'); g = blob([((s * .05, 0, .01), (.07, .055, .05)), ((s * .095, -.02, -.08), (.05, .075, .10)), ((s * .10, -.03, -.17), (.04, .065, .07))], .012, 5, 'dearm'); fur(g, int(900 * density), .10, lambda c: _mix(GREY_, TAN, _ss(-.2, .5, noise.noise(c * 9))), lambda c: .8, children, 4); g.parent = p; ears.append(p)
    return head, lids, eyes, ears, tg

def dog(stand=False, children=26, density=1.0):
    """Scruffy dog facing -Y, about 1.3 units tall sitting. Returns root, head, tail, lids, eyes, ears, legs (standing only), tongue."""
    root = empty(name='dog'); col = lambda c: _mix(_dogcol(c), IVORY, max(_ss(.16, .09, abs(c.x)) * _ss(.05, -.12, c.y) * _ss(.25, .35, c.z), _ss(.14, .09, c.z)) if not stand else max(_ss(.47, .40, c.z), _ss(-.28, -.36, c.y) * _ss(.72, .62, c.z)))
    if not stand:
        body = blob([((0, .16, .26), (.25, .29, .25)), ((0, .04, .48), (.18, .20, .32)), ((0, -.05, .72), (.13, .13, .18)), ((.10, -.15, .30), (.06, .07, .31)), ((-.10, -.15, .30), (.06, .07, .31)), ((.10, -.22, .05), (.08, .11, .055)), ((-.10, -.22, .05), (.08, .11, .055)), ((.21, .06, .2), (.12, .21, .19)), ((-.21, .06, .2), (.12, .21, .19)), ((.24, -.13, .05), (.08, .15, .052)), ((-.24, -.13, .05), (.08, .15, .052))], .016, 9, 'dbody')
        fur(body, int(6000 * density), .12, col, lambda c: .25 + .75 * _ss(.05, .3, c.z), children); body.parent = root; legs = []; hl = (0, -.10, .98); tl = (0, .38, .10)
    else:
        body = blob([((0, .02, .56), (.17, .36, .155)), ((0, -.22, .57), (.165, .17, .18)), ((0, .26, .56), (.17, .17, .165)), ((0, -.36, .74), (.115, .13, .17))], .016, 9, 'dbody'); fur(body, int(5200 * density), .12, col, lambda c: .9, children, 5); body.parent = root; legs = []; first = None
        for y, s in ((-.27, 1), (-.27, -1), (.29, 1), (.29, -1)):
            p = empty((s * .10, y, .48), root, 'dleg'); legs.append(p)
            if first is None: g = first = blob([((0, 0, -.05), (.075, .09, .13)), ((0, 0, -.25), (.05, .055, .18)), ((0, -.035, -.425), (.065, .09, .05))], .014, 8, 'dlegm'); fur(g, int(1000 * density), .085, lambda c: _mix(_dogcol(c), IVORY, _ss(-.24, -.32, c.z)), lambda c: .8 if c.z > -.3 else .45, children, 6)
            else: g = _copy(first)
            g.parent = p
        hl = (0, -.50, .98); tl = (0, .42, .64)
    head, lids, eyes, ears, tg = dog_head(root, hl, children, density); tr = empty(tl, root, 'dtail')
    t = to_mesh(tube([(0, 0, 0), (0, .16, .06), (0, .26, .20), (0, .24, .36)], .045, None, tr, [1.1, 1, .9, .6])); fur(t, int(1000 * density), .13, lambda c: _mix(TAN, IVORY, _ss(.22, .34, c.z)), lambda c: 1, children, 3)
    return dict(root=root, head=head, tail=tr, lids=lids, eyes=eyes, ears=ears, legs=legs, tongue=tg)

class World:
    """Everything except a fixed-size animal, built in metres and scaled around it. h = the animal's real height in metres."""
    def __init__(s, h, tall=1.25): s.tall = tall; s.g = empty(name='world'); s.set(h)
    def set(s, h): s.k = s.tall / h; s.g.scale = (s.k,) * 3
    def add(s, *obs):
        for o in obs: o.parent = s.g
        return obs[0]
    def cam(s, c, loc, at, focus=None, *a): c.put(Vector(loc) * s.k, Vector(at) * s.k, None if focus is None else Vector(focus) * s.k, *a)

def scarf(p, col='#e0222a', tail=True):
    """Red scarf around a person's neck, or around a dog's (pass its dict)."""
    m = mat('scarf', col, .9, bump=.6, bump_scale=70, sheen=.5); dogm = 'ears' in p; r = p['root']
    if dogm: z, y, R_, t = (.80 if not p['legs'] else .80), (-.07 if not p['legs'] else -.42), .19, .052
    else: z, y, R_, t = .85, 0, .085, .042
    c = empty((0, y, z), r, 'scarf'); tube([(R_ * math.cos(a), R_ * .95 * math.sin(a), .012 * math.sin(3 * a)) for a in [2 * pi * i / 12 for i in range(13)]], t, m, c); f = empty((R_ * .5, -R_ * .9 if dogm else R_ * .9, -.01), c, 'flap')
    if tail: s = -1 if dogm else 1; o = tube([(0, 0, 0), (.02, s * .05, -.10), (.03, s * .06, -.24)], t * .95, m, f, [1, 1.05, 1.15]); o.scale.y = .55
    return f

def sailship(parent=None, L=16):
    """Small wooden sailing ship, bow towards -Y, waterline at z=0. Returns root, sails pivots."""
    g = empty(parent=parent, name='ship'); W = mat('hullw', '#7a4a26', .6, bump=.6, bump_scale=2.5, vary=.25); T = mat('trimw', '#c98d4a', .55); vs, fs = [], []; n, k = 21, 11
    for i in range(n):
        u = i / (n - 1) * 2 - 1; w = 2.3 * (1 - abs(u) ** 2.6) ** .8 + .04; top = 1.5 + 1.4 * u * u; bot = -.8 + .9 * abs(u) ** 3
        for j in range(k): a = pi * j / (k - 1); vs.append((-w * math.cos(a), u * L / 2 * (1 + .06 * (1 - math.sin(a))), top + (bot - top) * math.sin(a) ** .6))
    for i in range(n - 1):
        for j in range(k - 1): a = i * k + j; fs.append((a, a + 1, a + k + 1, a + k))
    me = bpy.data.meshes.new('hull'); me.from_pydata(vs, [], fs); me.materials.append(W); o = bpy.data.objects.new('hull', me); bpy.context.collection.objects.link(o); o.parent = g; [setattr(p, 'use_smooth', True) for p in me.polygons]; q = o.modifiers.new('s', 'SOLIDIFY'); q.thickness = .14
    for s in (0, k - 1): tube([vs[i * k + s] for i in range(0, n, 2)], .12, T, g)
    box((3.6, L * .78, .12), (0, 0, 1.2), T, parent=g); box((3.4, 2.6, 1.1), (0, L * .36, 2.1), W, parent=g, bevel=.1); S = mat('sail', '#fff3da', .9, bump=.25, bump_scale=2, sheen=.3); R_ = mat('sailr', '#d8433b', .9)
    for y, H in ((-2.6, 10), (2.4, 11.5)):
        cyl(.16, H, (0, y, H / 2 + 1), W, .09, g)
        for z, w, h in ((3.2, 5.6, 3.6), (7.1, 4.2, 2.7)):
            o = surface(lambda a, b: -.9 * (1 - (2 * a / w) ** 2) * math.sin(pi * min(1, max(0, b / h)) * .9 + .15), [w * (i / 12 - .5) for i in range(13)], [h * i / 10 for i in range(11)], R_ if (y > 0 and z > 7) else S, 'sail'); o.rotation_euler.x = pi / 2; o.location = (0, y - .2, z); o.parent = g; o.scale.z = -1; tube([(-w / 2 - .2, y - .2, z + h), (w / 2 + .2, y - .2, z + h)], .07, W, g)
    tube([(0, -L / 2, 2.8), (0, -L / 2 - 3, 4)], .09, W, g); return g

def steamer(parent=None, L=40, col='#22262b', fun=('#e0452e', 3)):
    g = empty(parent=parent, name='steam'); b = blob([((0, y, .8), (3.2, 7, 2.2)) for y in (-L * .32, -L * .1, L * .12, L * .32)], .3, 4, 'sh'); b.data.materials.append(mat('shull', col, .5)); b.parent = g; W = mat('swhite', '#fbf6ea', .5); box((4.6, L * .62, 1.8), (0, 0, 3.5), W, parent=g, bevel=.15); box((3.6, L * .42, 1.5), (0, 0, 5.1), W, parent=g, bevel=.15); wn = mat('swin', '#1a2a38', .1, coat=1); [box((4.7, .7, .6), (0, -L * .27 + i * 1.6, 3.7), wn, parent=g) for i in range(int(L * .54 / 1.6))]
    for i in range(fun[1]): y = (i - (fun[1] - 1) / 2) * 5; cyl(.85, 4.6, (0, y, 7.8), mat('sfun', fun[0], .45), parent=g); cyl(.88, .9, (0, y, 9.8), mat('sfunb', '#15171a', .5), parent=g)
    return g

def biplane(parent=None):
    """Early biplane, nose towards -Y, 10 m wingspan. Returns root, propeller."""
    g = empty(parent=parent, name='plane'); C = mat('canvas', '#fff0cf', .8, bump=.2, bump_scale=6); W = mat('strut', '#9a6534', .5); R_ = mat('pred', '#d8433b', .6)
    for z in (0, 1.7): box((10, 1.7, .09), (0, 0, z), C, parent=g, bevel=.04)
    for x in (-4.4, -2.6, -.9, .9, 2.6, 4.4): [cyl(.045, 1.7, (x, y, .85), W, parent=g) for y in (-.7, .7)]
    for a, b in ((-4.4, -2.6), (2.6, 4.4), (-2.6, -.9), (.9, 2.6)): tube([(a, -.7, 0), (b, -.7, 1.7)], .015, W, g)
    for x in (-.5, .5): tube([(x, .6, .2), (x * .7, 3.6, .9)], .05, W, g); tube([(x, .6, 1.6), (x * .7, 3.6, 1.2)], .05, W, g); tube([(x, -.6, .2), (x * .6, -2.9, .5)], .05, W, g); tube([(x * 1.5, -1.6, -.75), (x * 1.5, 1.6, -.75)], .05, W, g); tube([(x * 1.5, -.8, -.75), (x, -.5, 0)], .04, W, g); tube([(x * 1.5, .8, -.75), (x, .5, 0)], .04, W, g)
    box((3.4, .9, .07), (0, -2.9, .5), C, parent=g, bevel=.03); box((.07, 1.1, 1.7), (0, 3.7, 1.0), R_, parent=g, bevel=.03); p = person('#f0c9a4', '#5a3a20', '#6b4a2a', '#3a3a3a', 'happy', scale=1.1); p['root'].parent = g; p['root'].location = (-.3, -.5, .05); p['root'].rotation_euler = (1.2, 0, pi); q = empty((1.6, 1.0, .9), g, 'prop'); box((.16, .05, 2.4), (0, 0, 0), W, parent=q); return g, q

def carm(col='#e0452e', parent=None):
    """Friendly rounded car, 4 m long along Y, nose towards -Y."""
    g = empty(parent=parent, name='car'); P = mat('cpaint' + col, col, .25, coat=1); b = blob([((0, y, .62), (.88, 1.1, .36)) for y in (-1.15, 0, 1.15)] + [((0, .2, 1.05), (.72, 1.15, .42))], .06, 6, 'car'); b.data.materials.append(P); b.parent = g; G = mat('cglass', '#16242e', .05, coat=1); w = blob([((0, .2, 1.10), (.735, 1.02, .30))], .06, 3, 'cw'); w.data.materials.append(G); w.parent = g; K = mat('ctyre', '#1a1a1a', .85)
    for x in (-.8, .8):
        for y in (-1.25, 1.25): cyl(.34, .24, (x, y, .34), K, parent=g, rot=(0, pi / 2, 0)); cyl(.17, .26, (x, y, .34), mat('chub', '#d9dde0', .3, .8), parent=g, rot=(0, pi / 2, 0))
    [ball((.13, .06, .1), (s * .55, -2.12, .68), mat('clamp', '#fff6d8', .2, emit=1.5), g) for s in (1, -1)]; [ball((.12, .05, .08), (s * .58, 2.14, .7), mat('ctail', '#ff3020', .3, emit=1), g) for s in (1, -1)]; return g
