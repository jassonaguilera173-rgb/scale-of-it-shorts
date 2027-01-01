"""Episode: A Bear Almost Started World War Three.  Usage: python bear.py SHOT OUT_DIR [first] [last] [step] [--draft]
Night, October 1962. Bear, jets and trucks face -Y at yaw 0; people face +Y. The bear is never hurt and nothing explodes."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
FPS = 24
SHOTS = {'cockpit': 2.1, 'roll': 1.75, 'reveal': 1.55, 'world': 3.6, 'phone': 3.05, 'base': 2.85, 'guard': 1.6, 'shadow': 1.9, 'alarm': 1.35, 'region': 1.9, 'panel': 3.45, 'red': 1.55, 'sprint': 3.05, 'engine': 1.2, 'torch': 2.65, 'legs': .9, 'furry': .9, 'truck': 2.0, 'drive': 2.2, 'stop': .85, 'nose': .65, 'noidea': 1.6, 'desk': 2.4, 'notbear': 1.85, 'cta': 3.4}
FAST = {'roll', 'sprint', 'truck', 'drive', 'stop', 'red', 'alarm'}
# ---------- cast ----------
COATC, TANC = rgb('#3a2418')[:3], rgb('#c08a52')[:3]
def bhead(root, loc, dens=1.0):
    h = empty(loc, root, 'bhead'); m = blob([((0, 0, 0), (.30, .28, .26)), ((0, -.24, -.07), (.15, .19, .12)), ((.13, -.08, -.08), (.14, .15, .13)), ((-.13, -.08, -.08), (.14, .15, .13)), ((.22, .04, .22), (.095, .06, .095)), ((-.22, .04, .22), (.095, .06, .095))], .014, 5, 'bhm')
    E_ = lambda c: min(math.dist(c, (s * .125, -.245, .065)) for s in (1, -1)); col = lambda c: _mix(COATC, TANC, _ss(-.24, -.31, c.y)); ln = lambda c: 0 if E_(c) < .055 or math.dist(c, (0, -.42, -.03)) < .06 else lerp(.75, .22, _ss(-.2, -.32, c.y)) * min(1, .4 + 6 * (E_(c) - .055)); fur(m, int(4200 * dens), .085, col, ln, 24, 2); m.parent = h; N_ = mat('bnose', '#120c0b', .2, coat=.9); ball((.065, .045, .045), (0, -.425, -.02), N_, h)
    K = mat('beye', '#140c08', .05, coat=1); W = mat('beyw', '#f6f1e6', .2, coat=.6); S = mat('bspk', '#ffffff', .2, emit=5); ey = []
    for s in (1, -1): e = empty((s * .125, -.245, .065), h); ball((.052, .035, .056), (0, 0, 0), W, e, seg=24); p = empty((0, 0, 0), e); ball((.038, .022, .043), (0, -.022, 0), K, p, seg=24); ball(.010, (.012, -.042, .016), S, p, seg=10); ey.append((e, p))
    lip = mat('blip', '#2a0f0c', .6); mo = tube([(-.06, -.395, -.11), (-.03, -.42, -.13), (0, -.425, -.10), (.03, -.42, -.13), (.06, -.395, -.11)], .009, lip, h, [.5, 1, 1, 1, .5]); br = [tube([(s * .07, -.262, .145), (s * .125, -.25, .165), (s * .18, -.215, .148)], .014, mat('bbrow', '#1c0f08', .9), h, [.7, 1, .6]) for s in (1, -1)]; tg = ball((.035, .03, .055), (0, -.40, -.15), mat('tongue', '#e0706a', .35, sss=.4), h); tg.hide_render = True
    return h, ey, br, tg
def bear(stand=False, dens=1.0):
    """Black bear. Sitting about 1.25 tall, or on four legs about 1.1 at the shoulder."""
    root = empty(name='bear'); cf = lambda c: COATC; arms = []
    if not stand:
        b = blob([((0, .08, .34), (.42, .38, .36)), ((0, .04, .66), (.33, .29, .33)), ((0, 0, .90), (.22, .2, .16)), ((.30, -.26, .12), (.15, .30, .13)), ((-.30, -.26, .12), (.15, .30, .13))], .022, 6, 'bb'); fur(b, int(6500 * dens), .10, lambda c: _mix(COATC, TANC, .8 * _ss(.15, .09, math.hypot(c.x, (c.z - .74) * .8)) * _ss(-.1, -.2, c.y)), lambda c: .8, 24); b.parent = root; P = mat('bpad', '#8a5a40', .7)
        for s in (1, -1): ball((.095, .03, .10), (s * .30, -.565, .13), P, root); [ball((.03, .02, .035), (s * .30 + x, -.555, .24 - abs(x) * .3), P, root, seg=12) for x in (-.07, 0, .07)]
        for s in (1, -1): a = empty((s * .28, -.04, .80), root, 'barm'); g = blob([((s * .03, -.01, -.12), (.10, .11, .19)), ((s * .03, -.05, -.34), (.085, .09, .17)), ((s * .03, -.09, -.48), (.085, .10, .07))], .018, 5, 'ba'); fur(g, int(1300 * dens), .08, cf, lambda c: .8, 24, 4); g.parent = a; arms.append(a)
        hl = (0, -.06, 1.16)
    else:
        b = blob([((0, .05, .72), (.34, .62, .32)), ((0, .48, .74), (.34, .34, .34)), ((0, -.38, .78), (.32, .32, .33)), ((0, -.66, .90), (.22, .26, .22)), ((0, .86, .76), (.08, .07, .07))], .024, 6, 'bb'); fur(b, int(7000 * dens), .10, cf, lambda c: .85, 24); b.parent = root
        for s, y in ((1, -.42), (-1, -.42), (1, .52), (-1, .52)): a = empty((s * .21, y, .62), root, 'bleg'); g = blob([((0, 0, -.06), (.14, .17, .2)), ((0, -.01, -.32), (.105, .115, .2)), ((0, -.06, -.55), (.115, .16, .07))], .018, 5, 'bl'); fur(g, int(1200 * dens), .075, cf, lambda c: .7, 24, 5); g.parent = a; arms.append(a)
        hl = (0, -.92, 1.02)
    h, ey, br, tg = bhead(root, hl, dens); return dict(root=root, head=h, eyes=ey, brows=br, tongue=tg, arms=arms, legs=arms)
def look(b, t, x=0, z=0, blinks=(), up=0):
    k = max([max(0, 1 - abs(t - q) / .1) for q in blinks] + [0]); [(setattr(e, 'scale', (1, 1, max(.08, 1 - k))), setattr(p, 'location', (.016 * x, 0, .016 * z))) for e, p in b['eyes']]; [setattr(o.location, 'z', .03 * up) for o in b['brows']]
def amble(b, t, f=1.1, a=.4): w = 2 * pi * f * t; [setattr(l, 'rotation_euler', (a * math.sin(w + q), 0, 0)) for l, q in zip(b['legs'], (0, pi, pi * .8, pi * 1.8))]; b['root'].rotation_euler.y = .03 * math.sin(w); b['head'].rotation_euler.x = .06 * math.sin(2 * w)
def soldier(kind='guard', face='wow', **kw):
    """guard: olive uniform and white helmet. pilot: orange suit, white flight helmet. officer: blue uniform and peaked cap."""
    c = dict(guard=dict(shirt='#6f7f4a', pants='#5a683c', shoes='#1c1a18'), pilot=dict(shirt='#ff7a2c', pants='#ff7a2c', shoes='#22242a'), officer=dict(shirt='#3f62a8', pants='#2f4a80', shoes='#15161a', collar='#dfe8f6'))[kind]; p = person(**{**c, **dict(skin='#e0a882', hair='#3a2418', style='short', face=face, scale=.95, head=1.32), **kw}); lids(p); stand(p); h = p['head']
    if kind == 'guard': m = mat('mp', '#f4f4ee', .25, coat=.8); ball((.20, .205, .15), (0, -.005, .245), m, h); cyl(.212, .018, (0, .005, .235), m, parent=h); box((.13, .01, .05), (0, .205, .29), mat('mpb', '#2f5fb0', .5), parent=h); box((.26, .02, .05), (0, .115, .33), mat('vest', '#3f4a2c', .8), parent=p['body'])
    if kind == 'pilot': m = mat('fh', '#f6f6f2', .2, coat=1); o = ball((.205, .205, .20), (0, -.035, .205), m, h); [ball((.05, .07, .08), (s * .175, .01, .15), m, h) for s in (1, -1)]; v = blob([((x, .135 - abs(x) * .35, .31), (.05, .045, .035)) for x in (-.11, -.06, 0, .06, .11)], .012, 3, 'vis'); v.data.materials.append(mat('visor', '#1c2a4a', .05, coat=1)); v.parent = h; box((.36, .03, .05), (0, .11, .30), mat('harn', '#2a3038', .7), parent=p['body']); [box((.04, .03, .42), (s * .09, .115, .30), mat('harn', '#2a3038', .7), parent=p['body']) for s in (1, -1)]
    if kind == 'officer': m = mat('cap', '#2f4a80', .7); cyl(.19, .07, (0, -.01, .27), m, parent=h); cyl(.20, .05, (0, .0, .335), m, .235, h); ball((.13, .11, .014), (0, .165, .24), mat('peak', '#0e0f14', .15, coat=1), h, (-.25, 0, 0)); ball((.03, .015, .03), (0, .205, .33), mat('badge', '#ffc93a', .2, 1), h)
    return p
def jet(s=1.0, no='12'):
    """Silver delta-wing interceptor, 14 long, nose towards -Y. Returns root, canopy pivot, flame material, flames."""
    g = empty(name='jet'); g.scale = (s,) * 3; M = mat('jsil', '#dfe5ea', .28, .55, coat=.4); D = mat('jdk', '#3a424c', .35, .6); R_ = mat('jred', '#e8323c', .35, coat=.5); f = lathe([(.36, -5.9), (.52, -5.0), (.68, -4.0), (.80, -2.8), (.88, -1.4), (.92, .4), (.92, 2.6), (.88, 4.4), (.78, 5.8), (.70, 6.3)], M, (0, 0, 1.9), g, 64); f.rotation_euler = (-pi / 2, 0, 0); f.scale = (1, 1.06, 1); sp = blob([((0, y, 2.55), (.46, 1.3, q)) for y, q in ((-2.2, .46), (-.6, .50), (1.0, .40), (2.6, .26))] + [((s_ * .78, y, 1.85), (.32, 1.2, .46)) for s_ in (1, -1) for y in (-.9, .4)], .09, 8, 'spine'); sp.data.materials.append(M); sp.parent = g; ball((.50, .95, .10), (0, -3.05, 2.64), mat('ckp', '#20262e', .6), g); cyl(.36, 2.1, (0, -6.9, 1.9), mat('jnose', '#15181e', .35, coat=.5), .03, g, (pi / 2, 0, 0)); cyl(.02, .9, (0, -8.3, 1.9), M, .01, g, (pi / 2, 0, 0))
    me = bpy.data.meshes.new('wing'); V = []; [V.extend([(s_ * .5, -2.2, z), (s_ * 4.9, 4.6, z * .9 + .16), (s_ * 4.9, 5.2, z * .9 + .16), (s_ * .5, 5.4, z)]) for s_ in (1, -1) for z in (1.62, 1.74)]; F = []
    for k in (0, 8): F += [(k, k + 1, k + 2, k + 3), (k + 4, k + 7, k + 6, k + 5), (k, k + 4, k + 5, k + 1), (k + 1, k + 5, k + 6, k + 2), (k + 2, k + 6, k + 7, k + 3)]
    me.from_pydata(V, [], F); me.materials.append(M); o = bpy.data.objects.new('wing', me); bpy.context.collection.objects.link(o); o.parent = g; me = bpy.data.meshes.new('fin'); me.from_pydata([(x, y, z) for x in (-.07, .07) for y, z in ((2.2, 2.6), (4.9, 5.0), (6.1, 5.0), (6.2, 2.5))], [], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3)]); me.materials.append(R_); o = bpy.data.objects.new('fin', me); bpy.context.collection.objects.link(o); o.parent = g
    for s_ in (1, -1): cyl(.35, .05, (s_ * .80, -2.34, 1.9), D, parent=g, rot=(pi / 2, 0, 0)); text('USAF', .42, (s_ * 1.0, 1.6, 2.25), mat('jtx', '#1f3f8a', .5), (pi / 2, 0, s_ * pi / 2), g, .01)
    text(no, .5, (-.48, -4.1, 2.12), mat('jtx', '#1f3f8a', .5), (pi / 2, 0, -pi / 2 + .15), g, .01); lathe([(.72, 0), (.66, .55), (.60, .55), (.62, .05), (0, .02)], D, (0, 6.3, 1.9), g, 40).rotation_euler = (-pi / 2, 0, 0); fm = mat('jfl', '#ff9a3a', .4, emit=0); [ball((.56, .06, .56), (0, 6.55, 1.9), fm, g)]; K = mat('jty', '#17181b', .8); [(cyl(.05, 1.3, (x, y, .85), D, parent=g), cyl(.34, .18, (x, y, .34), K, parent=g, rot=(0, pi / 2, 0))) for x, y in ((0, -4.0), (1.5, 2.2), (-1.5, 2.2))]
    c = empty((0, -2.3, 2.62), g, 'can'); G = mat('jgl', '#7fb8d8', .05, coat=1); cb = blob([((0, -1.0, .0), (.42, .85, .42)), ((0, -.5, .04), (.44, .7, .46))], .05, 5, 'canb'); cb.data.materials.append(G); cb.parent = c; ll = mat('jll', '#fff3c8', .3, emit=14); ball(.11, (0, -4.25, 1.15), ll, g); N_ = [(mat('nav%d' % i, k, .3, emit=8), ball(.09, (x, 5.0, 1.95), mat('nav%d' % i, k, .3, emit=8), g, seg=12)) for i, (k, x) in enumerate((('#ff3020', -4.9), ('#35ff6a', 4.9)))]; return g, c, fm
def truck(lights=True):
    """Olive pickup, 4.4 long, nose towards -Y."""
    g = empty(name='truck'); P = mat('tr', '#6f8a3c', .35, coat=.6); K = mat('ctyre', '#1a1a1a', .85); G = mat('cglass', '#8fc4de', .05, coat=1); o = blob([((0, -1.5, .80), (.84, .75, .34)), ((0, -.9, .85), (.88, .8, .38)), ((0, 1.0, .78), (.90, 1.35, .32)), ((0, .0, .80), (.90, .8, .36))], .06, 5, 'trb'); o.data.materials.append(P); o.parent = g; [box(q, l, P, parent=g, bevel=.05) for q, l in (((.12, 2.2, .45), (.84, 1.25, 1.15)), ((.12, 2.2, .45), (-.84, 1.25, 1.15)), ((1.7, .12, .45), (0, 2.3, 1.15)), ((1.62, 1.15, .10), (0, -.15, 1.98)))]; [box((.09, .09, .85), (x, y, 1.55), P, parent=g) for x in (-.74, .74) for y in (-.66, .36)]; box((1.45, .04, .62), (0, .38, 1.60), G, parent=g)
    [(cyl(.42, .28, (x, y, .42), K, parent=g, rot=(0, pi / 2, 0)), cyl(.2, .30, (x, y, .42), mat('chub', '#d9dde0', .3, .8), parent=g, rot=(0, pi / 2, 0))) for x in (-.82, .82) for y in (-1.4, 1.35)]; L_ = mat('thl', '#fff2c0', .2, emit=14); [ball((.16, .08, .16), (s * .58, -2.2, .88), L_, g) for s in (1, -1)]; box((1.8, .14, .2), (0, -2.28, .52), mat('bump', '#e8ecef', .25, .8), parent=g, bevel=.04); ball((.13, .13, .16), (0, 0, 2.12), mat('bcn', '#ff3020', .2, emit=8), g); return g
# ---------- places ----------
def night(k=1.5, moon_=True): sky('#14245c', '#2f55a8', '#7f9fd8', .62 * k, stars=1); sun((.75, 0, .55), 1.9 * k, '#bcd0ff', .03); moon_ and nosh(ball(9, (-52, 230, 112), mat('moonm', '#fff6d8', .9, emit=2.2), seg=40))
def fence(y=0, x0=-9, x1=9, h=2.4):
    """Chain-link fence with barbed wire along x."""
    P = mat('fp', '#b8c2cc', .4, .6); [cyl(.045, h, (x0 + i * 2.25, y, h / 2), P) for i in range(int((x1 - x0) / 2.25) + 1)]; [cyl(.025, x1 - x0, ((x0 + x1) / 2, y, z), P, rot=(0, pi / 2, 0)) for z in (h, .08)]; n = int((x1 - x0) / .20); W = []; sz = .007; vs, fs = [], []
    for i in range(-int(h / .2), n + 1):
        for s in (1, -1):
            a = x0 + i * .2 + (0 if s > 0 else h); b = a + s * h; z0, z1 = 0, h
            if min(a, b) < x0 or max(a, b) > x1: continue
            k = len(vs); vs += [(a - sz, y, z0), (a + sz, y, z0), (b + sz, y, z1), (b - sz, y, z1), (a, y - sz, z0), (a, y + sz, z0), (b, y + sz, z1), (b, y - sz, z1)]; fs += [(k, k + 1, k + 2, k + 3), (k + 4, k + 5, k + 6, k + 7)]
    me = bpy.data.meshes.new('link'); me.from_pydata(vs, [], fs); me.materials.append(P); o = bpy.data.objects.new('link', me); bpy.context.collection.objects.link(o)
def ground(col='#4f7f4a', size=300, z=0): m = mat('ng', col, .95, bump=.9, bump_scale=2.5, vary=.3); box((size, size, .1), (0, 60, z - .05), m); return m
def pines(n=60, y0=12, y1=60, seed=2, gap=0):
    m = mat('pine', '#2f6a4a', .9, bump=1, bump_scale=5, vary=.3); g = empty((0, 0, 0)); [cyl(1.5 - i * .36, 1.9, (0, 0, 1.6 + i * 1.15), m, .05, g) for i in range(4)]; cyl(.16, 1.2, (0, 0, .5), mat('bark', '#5a4030', .9), parent=g); P = Copies(g); R = random.Random(seed); [P.add((R.uniform(-45, 45), R.uniform(y0, y1), 0), R.uniform(0, 6), R.uniform(.8, 1.7)) for _ in range(n)]
def runway():
    """Concrete strip along Y with edge lights and a hangar row."""
    night(1.5); box((26, 400, .1), (0, 120, -.05), mat('rw', '#6f7a8c', .55, bump=.3, bump_scale=3, vary=.12, coat=.25)); ground('#3f6a4c', 500, -.06); boxes([((.5, 6, .012), (0, -20 + i * 13, .006)) for i in range(20)], mat('rwl', '#fffdf0', .6)); boxes([((.35, 400, .012), (s * 12, 120, .006)) for s in (1, -1)], mat('rwl', '#fffdf0', .6)); B = mat('rwb', '#7fd0ff', .3, emit=12); [ball(.16, (s * 12.6, -14 + i * 9, .18), B, seg=12) for s in (1, -1) for i in range(22)]
    H = mat('hng', '#8a98b0', .6, .2, bump=.2, bump_scale=2); W = mat('hwl', '#ffcf7a', .4, emit=4); [(cyl(8, 16, (s * 27, 30 + i * 24, 0), H, rot=(pi / 2, 0, 0)), box((9, .2, 5.2), (s * 27, 21.9 + i * 24, 2.6), W)) for s in (1, -1) for i in range(3)]; pines(60, 110, 150, 4)
def tower(x, y, s=1):
    """Wooden watchtower with a searchlight."""
    g = empty((x, y, 0)); g.scale = (s,) * 3; W = mat('twd', '#a87848', .8, bump=.5, bump_scale=6, vary=.2); [tube([(a * 1.5, b * 1.5, 0), (a * 1.1, b * 1.1, 6)], .13, W, g) for a in (1, -1) for b in (1, -1)]; [box((2.6, .08, .12), (0, b * 1.3, z), W, (0, q, 0), g) for b in (1, -1) for z, q in ((2, .5), (4, -.5))]; box((3, 3, .2), (0, 0, 6), W, parent=g); box((3, .1, 1), (0, -1.45, 6.6), W, parent=g); [box((.14, .14, 2.4), (a * 1.35, b * 1.35, 7.2), W, parent=g) for a in (1, -1) for b in (1, -1)]; cyl(2.5, 1.2, (0, 0, 8.9), mat('trf', '#5a3f38', .8), .1, g); L_ = empty((0, -1.6, 7.4), g); cyl(.45, .5, (0, 0, 0), mat('slb', '#3a424c', .4, .5), parent=L_, rot=(pi / 2, 0, 0)); ball((.40, .08, .40), (0, -.26, 0), mat('sll', '#fff8d8', .2, emit=25), L_); return g, L_
def beam(a, b, r0=.3, r1=2.0, col='#fff2c0', k=.35):
    """Visible light shaft from a to b."""
    m = bpy.data.materials.new('beam'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new; o = N('ShaderNodeOutputMaterial'); mx = N('ShaderNodeMixShader'); tr = N('ShaderNodeBsdfTransparent'); e = N('ShaderNodeEmission'); e.inputs[0].default_value = rgb(col); e.inputs[1].default_value = .9; lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; r = N('ShaderNodeMapRange'); r.inputs[1].default_value = .1; r.inputs[2].default_value = .9; r.inputs[3].default_value = k; r.inputs[4].default_value = 0; L(lw.outputs['Facing'], r.inputs[0]); L(r.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(e.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0]); a, b = Vector(a), Vector(b); c = cyl(r0, 1, (0, 0, 0), m, r1); nosh(c)
    def put(a, b): a, b = Vector(a), Vector(b); d = b - a; c.location = (a + b) / 2; c.rotation_mode = 'QUATERNION'; c.rotation_quaternion = d.to_track_quat('Z', 'Y'); c.scale = (1, 1, d.length)
    put(a, b); return put
def office(col='#4f7f86', lamp=True):
    sky(*NIGHT, .8); W = mat('ow', col, .9, bump=.12, bump_scale=18); box((8, .1, 5), (0, 1.5, 2.5), W); box((8, 6, .1), (0, 0, -.05), checker('of', '#e8dfc8', '#7a8a86', 2.2, .3, .3)); area((-1.8, -2.6, 2.8), (0, .4, 1), 1.7, 95, '#ffe6c0'); area((2.2, -1.6, 2.2), (0, .8, 1), 1.2, 30, '#a8c8ff'); box((1.9, .06, 1.25), (-.1, 1.44, 2.15), mat('frm', '#e8dcc0', .5), bevel=.02); box((1.78, .07, 1.13), (-.1, 1.43, 2.15), mat('nwin', '#1c357a', .1, coat=1, emit=.25)); [box((.05, .10, 1.2), (x, 1.40, 2.15), mat('frm', '#e8dcc0', .5)) for x in (-.1,)]; box((1.8, .10, .05), (-.1, 1.40, 2.15), mat('frm', '#e8dcc0', .5))
def desk(y=.55, z=.78, w=1.7): d = mat('odesk', '#b87a42', .4, bump=.25, bump_scale=6, vary=.15, coat=.3); box((w, .75, .06), (0, y, z), d, bevel=.015); [box((.42, .68, z), (s * (w / 2 - .24), y, z / 2), d, bevel=.01) for s in (1, -1)]
def phone(loc, s=1.0):
    g = empty(loc); g.scale = (s,) * 3; R_ = mat('ph', '#e8202c', .15, coat=1); o = blob([((0, 0, .05), (.15, .13, .05)), ((0, .02, .11), (.10, .09, .06))], .012, 5, 'phb'); o.data.materials.append(R_); o.parent = g; cyl(.062, .012, (0, -.075, .118), mat('dial', '#f6f2e6', .3), parent=g, rot=(.75, 0, 0)); [ball(.009, (.042 * math.cos(a), -.082 + .030 * math.sin(a), .122 + .029 * math.sin(a)), mat('dh', '#22242a', .5), g, seg=8) for a in [i * 2 * pi / 10 for i in range(10)]]; h = empty((0, .03, .19), g); o = blob([((-.14, -.01, -.015), (.045, .05, .04)), ((.14, -.01, -.015), (.045, .05, .04))] + [((x, 0, .02), (.05, .026, .022)) for x in (-.10, -.05, 0, .05, .10)], .011, 4, 'hs'); o.data.materials.append(R_); o.parent = h; return g, h
# ---------- shots ----------
def jseat(p, j, c): p['root'].parent = j; p['root'].location = (0, -3.0, 1.22); p['root'].rotation_euler.z = pi; p['root'].scale = (1.25,) * 3; sit(p); c.location = (0, -2.3, 2.62)
def s_cockpit():
    """A pilot in the open cockpit, red light sweeping over them."""
    night(1.7); ground('#6f7a8c'); j, c, fm = jet(); p = soldier('pilot'); jseat(p, j, c); R_ = spot((-6, -9, 6), (0, -3, 3), 2500, '#ff3a2a', .9, .3); area((2.5, -7.5, 4.6), (0, -3.2, 3.2), 1.6, 260, '#ffe8c8'); pines(40, 22, 50); [ball(.16, (x, 16, .3), mat('rwb', '#7fd0ff', .3, emit=12), seg=12) for x in range(-14, 15, 4)]; cam = Cam(40, 9)
    def f(t, D): R_.data.energy = 2600 * max(0, math.sin(t * 8)) ** 2; c.rotation_euler.x = -1.15 * (1 - ease((t - 1.2) / .7)); p['head'].rotation_euler = (-.05, .03 * math.sin(t * 20), .55 * math.sin(t * 3.4)); [arm(p, i, 1.1 + .15 * math.sin(t * 11 + i * 2), .05, .6) for i in (0, 1)]; blink_p(p, t, (.8,)); j.location.z = .012 * math.sin(t * 50); cam.put(lerp((2.0, -8.2, 4.3), (1.1, -7.3, 4.0), ease(t / D)), (0, -3.0, 3.28), (0, -3.2, 3.3), .02, t * 3)
    return f
def twojets(): runway(); return [jet(1, '12'), jet(1, '27')]
def s_roll():
    """Two jets roll towards us."""
    J = twojets(); [(em(j[2], 26), pt((0, 7.2, 1.9), 900, '#ff8a3a', .5, j[0])) for j in J]; P = [soldier('pilot') for _ in J]; [jseat(p, j[0], j[1]) for p, j in zip(P, J)]; area((6, -16, 6), (0, -2, 2), 4, 900, '#dfe8ff'); R_ = spot((-14, -4, 12), (0, 6, 0), 9000, '#ff3a2a', 1.0, .4); cam = Cam(27)
    def f(t, D): y = 16 - 7.5 * t; J[0][0].location = (-3.4, y, .02 * math.sin(t * 40)); J[1][0].location = (4.6, y + 13, .02 * math.sin(t * 43)); R_.data.energy = 9000 * max(0, math.sin(t * 8)) ** 2; cam.put((1.5, -6.5 - .8 * t, 1.1), (-.9, 8, 3.4), None, .06, t * 5)
    return f
def spotset(stand=False):
    night(1.3); ground('#5a8a4e'); fence(1.9); pines(70, 7, 40); return bear(stand)
def s_reveal():
    """Click: a searchlight, and a bear scratching its belly."""
    b = spotset(); S = spot((-3.5, -7, 7.5), (0, 0, .5), 0, '#fff2cc', .36, .15); cam = Cam(36); F = area((2, -4, 2), (0, 0, .8), 1.4, 40, '#cfe0ff')
    def f(t, D): S.data.energy = 3600 if t > .08 else 0; b['arms'][0].rotation_euler = (-1.05, .55 + .25 * math.sin(t * 16), 0); b['arms'][1].rotation_euler = (-.5, 0, 0); b['head'].rotation_euler = (.05, .16 * ease((t - .5) / .25), .10 * math.sin(t * 4)); look(b, t, 0, 0, (.35, .55, 1.25), 1); cam.put(lerp((.3, -4.4, 1.15), (.15, -3.6, 1.05), ease(t / D)), (0, 0, .80), None, .01, t)
    return f
def s_world():
    """Two sides of one small planet, each with a row of missiles standing ready."""
    stars(k=1.0); E, o = globe(1.35, .4, .3, 0); E.location = (0, .3, .55); sun((.9, 0, .4), 4.0, '#fff0d6', .012); sun((1.1, 0, -1.2), 1.2, '#8fc0ff', .1); SI = []
    def side(s, col):
        m = mat('pl' + col, col, .4, coat=.5); box((1.05, 1.1, .16), (s * .80, -1.5, -1.25), m, bevel=.05); wh = mat('mw', '#f4f6fa', .3, coat=.5); G = []
        for i in range(3): g = empty((s * (.46 + i * .34), -1.5, -1.17)); cyl(.075, .5, (0, 0, .25), wh, parent=g); cyl(.075, .18, (0, 0, .59), m, .005, g); cyl(.078, .05, (0, 0, .38), m, parent=g); [box((.10, .012, .12), (.09 * math.cos(a), .09 * math.sin(a), .07), m, (0, 0, a), g) for a in (.8, 2.37, 3.94, 5.5)]; G.append(g)
        return G
    A = side(-1, '#2f7fe8'); B = side(1, '#e8323c'); W = mat('wt', '#ffffff', .4, emit=.6); text('USA', .17, (-.80, -2.085, -1.25), W, parent=None); text('USSR', .17, (.80, -2.085, -1.25), W); area((0, -5, 1), (0, -1.5, -1), 2, 90, '#ffffff'); rb = mat('rim', '#ff3b30', .4, emit=5); R_ = nosh(_torus(1.5, .012, (0, .3, .55), rb, None, (pi / 2, 0, 0))); cam = Cam(31)
    def f(t, D):
        E.rotation_euler = (.55, 0, -.3 - .55 * t / D * 2); [[setattr(g, 'scale', (1, 1, max(.01, ease((t - .25 - i * .18 - k * .09) / .2)))) for i, g in enumerate(q)] for k, q in enumerate((A, B))]; sh = .010 * ease((t - 2) / .5); [[setattr(g.location, 'y', -1.5 + sh * math.sin(t * 60 + i)) for i, g in enumerate(q)] for q in (A, B)]; k = .5 + .5 * math.sin(t * 7); em(rb, 5 * k * (t > 1.9)); R_.scale = (1 + .05 * k,) * 3; cam.put(lerp((.3, -7.6, .5), (-.1, -6.6, .3), ease(t / D)), (0, 0, -.08), None, .01, t)
    return f
def s_phone():
    """A red telephone. An officer who really doesn't want it to ring."""
    office(); desk(); g, h = phone((.18, .32, .81), 1.25); p = soldier('officer', 'sad'); p['root'].location = (-.02, 1.08, 0); p['root'].rotation_euler.z = pi; mg = mug(); mg.location = (-.52, .35, .81); dr = ball((.016, .012, .024), (0, 0, 0), mat('swt', '#8fd8ff', .05, coat=1, emit=.4), p['head']); cam = Cam(38, 6)
    def f(t, D): p['head'].rotation_euler = (-.20, .03 * math.sin(t * 2), -.15 + .45 * ease((t - 1.3) / .2) - .45 * ease((t - 2.1) / .2)); [arm(p, i, .85, .05, .75 + .05 * math.sin(t * 24 + i) * (i == 0)) for i in (0, 1)]; blink_p(p, t, (.5, 1.5, 2.6)); dr.location = (.10, .150, .24 - .12 * ((t * .45) % 1)); cam.put(lerp((.3, -2.0, 1.45), (.16, -1.45, 1.28), ease(t / D)), (.04, .6, 1.12), (.1, .4, 1), .006, t)
    return f
def s_base():
    """The base at Duluth, midnight."""
    night(1.5); ground('#5a8a5a'); fence(0, -16, 16, 2.6); pines(90, 30, 70); g, L_ = tower(-4.2, 7); box((9, 6, 3.2), (6.5, 14, 1.6), mat('barr', '#c8b890', .8, bump=.2, bump_scale=4)); box((9.6, 7, .3), (6.5, 14, 3.3), mat('barr2', '#5a4a44', .8)); W = mat('hwl', '#ffcf7a', .4, emit=5); [box((1.1, .1, 1), (3.5 + i * 2, 10.95, 1.9), W) for i in range(4)]; sg = mat('sgn', '#f4f6f0', .5, emit=.25); box((3.5, .08, 1.3), (1.0, -.12, 1.6), sg, bevel=.03); text('DULUTH', .52, (1.0, -.17, 1.80), mat('sgt', '#1f3f8a', .5)); text('AIR BASE, 1962', .27, (1.0, -.17, 1.28), mat('sgt', '#1f3f8a', .5)); put = beam((-4.2, 5, 7.4), (4, -6, 0), .4, 1.6, k=.4); S = spot((-4.2, 5, 7.4), (4, -6, 0), 5000, '#fff2cc', .28, .3); area((-3, -10, 4), (1, 0, 1.6), 3, 260, '#dfe8ff'); cam = Cam(27)
    def f(t, D): a = (-4.2, 5.2, 7.4); b = (1 + 7 * math.sin(t * 1.3 - .8), -5, 0); put(a, b); aim(S, a, b); L_.rotation_euler = (-.5, 0, math.atan2(b[0] + 4.2, 10.2)); cam.put(lerp((1.5, -15, 2.6), (.6, -11.5, 2.0), ease(t / D)), lerp((-.6, 4, 5.2), (-.2, 4, 4.0), ease(t / D)), None, .01, t)
    return f
def torchlight(p, i=0):
    g = empty((0, .05, -.27), p['elbows'][i]); cyl(.028, .20, (0, 0, -.10), mat('tch', '#ffb02e', .4, coat=.4), .045, g, (pi, 0, 0)); ball((.04, .04, .015), (0, 0, -.205), mat('tcl', '#fff8d8', .2, emit=30), g); return g
def s_guard():
    """A guard squints into the dark."""
    night(1.5); ground('#5a8a5a'); pines(70, 9, 40); g, L_ = tower(4.5, 9, .8); p = soldier('guard'); p['root'].rotation_euler.z = pi - .2; T = torchlight(p, 1); put = beam((0, 0, 0), (1, -1, 1), .05, .6, k=.45); area((-1.8, -3, 2.3), (0, 0, 1.3), 1.4, 85, '#ffe6c8'); cam = Cam(40, 6)
    def f(t, D):
        k = ease((t - .7) / .22); arm(p, 1, 1.35, .15 - .25 * k, .25); arm(p, 0, .15 + .0 * k, .1, .3); p['head'].rotation_euler = (-.03, .10 * k, lerp(-.35, .35, k)); p['root'].location.y = -.12 * k; blink_p(p, t, (.45, 1.3)); bpy.context.view_layer.update(); a = T.matrix_world @ Vector((0, 0, -.21)); d = (T.matrix_world.to_3x3() @ Vector((0, .05, -1))).normalized(); put(a, a + d * 5); cam.put(lerp((.9, -3.1, 1.6), (.7, -2.5, 1.55), ease(t / D)), (0, 0, 1.38), (0, 0, 1.5), .008, t)
    return f
def s_shadow():
    """On the other side of the fence, something big is climbing."""
    night(1.5); ground('#4a7a52'); fence(0, -9, 9, 2.6); pines(80, 9, 40); b = bear(False, .6); b['root'].scale = (1.2,) * 3; K = mat('sil', '#070b18', 1.0)
    def dark(x):
        if getattr(x.data, 'materials', None) is not None: n = max(1, len(x.data.materials)); x.data.materials.clear(); [x.data.materials.append(K) for _ in range(n)]
        [dark(c) for c in x.children]
    dark(b['root']); gl = mat('geye', '#fff2a0', .3, emit=12); [ball((.030, .02, .034), (s * .125, -.29, .065), gl, b['head'], seg=14) for s in (1, -1)]; [setattr(x, 'hide_render', True) for e, p in b['eyes'] for x in (*e.children, *p.children)]; fg = soft('#a8c0e8', .55, .35); M = [nosh(ball((2.2, .8, .7), (-5 + i * 2.1, 2.6, .5), fg, seg=24)) for i in range(6)]; B_ = spot((2.5, 9, 4.5), (0, 0, 1.3), 2600, '#a8c8ff', 1.0, .5); cam = Cam(34)
    def f(t, D):
        k = ease(t / 1.5); b['root'].location = (.5, .62, .25 + .40 * k + .04 * math.sin(t * 9)); b['root'].rotation_euler = (.0, .07 * math.sin(t * 7), 0); [setattr(a, 'rotation_euler', (-.5, q * (2.35 + .22 * math.sin(t * 7 + q)), 0)) for a, q in zip(b['arms'], (-1, 1))]; b['head'].rotation_euler = (0, 0, .5 * math.sin(t * 2.2)); [setattr(o.location, 'x', -5 + i * 2.1 + .4 * t) for i, o in enumerate(M)]; cam.put(lerp((-.6, -6.2, 1.2), (-.2, -4.9, 1.4), ease(t / D)), (0, 0, 1.45), None, .02, t * 2)
    return f
def s_alarm():
    """Slam."""
    night(1.5); ground('#5a8a5a'); pines(60, 10, 40); p = soldier('guard'); W = mat('alb', '#ffd21f', .5, coat=.3); box((.10, .12, 1.3), (.42, -.25, .65), mat('tpole', '#3a424c', .5)); box((.34, .16, .40), (.42, -.28, 1.38), W, bevel=.03); text('ALARM', .085, (.42, -.368, 1.52), mat('alt', '#15161a', .5)); bt = cyl(.085, .07, (.42, -.38, 1.34), mat('red', '#ff2a20', .25, coat=.8, emit=.6), rot=(pi / 2, 0, 0)); sr = empty((.42, -.25, 1.72)); cyl(.10, .06, (0, 0, -.06), mat('tpole', '#3a424c', .5), parent=sr); sm = mat('sir', '#ff3020', .15, coat=1, emit=1); ball((.10, .10, .13), (0, 0, .05), sm, sr); R_ = pt((.42, -.4, 1.85), 0, '#ff3a2a', .1); S2 = spot((.42, -.3, 1.8), (0, 0, 1.5), 0, '#ff3a2a', 1.2, .1); area((-1.8, -3, 2.3), (0, 0, 1.3), 1.4, 75, '#ffe6c8'); cam = Cam(36, 7)
    def f(t, D): k = ease((t - .12) / .14) ; on = t > .25; p['root'].location = (-.10, -.04, 0); p['root'].rotation_euler.z = pi + 1.25; arm(p, 0, lerp(2.6, 1.66, k), .0, .05); arm(p, 1, .4, .2, .6); p['head'].rotation_euler = (-.03, 0, -.35 + .5 * ease((t - .5) / .2)); bt.location.y = -.38 + .03 * k; r = max(0, math.sin((t - .25) * 14)) * on; em(sm, 1 + 18 * r); R_.data.energy = 70 * r; aim(S2, (.42, -.3, 1.8), (.42 + 3 * math.cos(t * 14), -.3 + 3 * math.sin(t * 14), 1.5)); S2.data.energy = 400 * on; blink_p(p, t, (.9,)); cam.put(lerp((.3, -3.0, 1.55), (.12, -2.5, 1.5), ease(t / .3)), (.06, -.1, 1.32), (.1, -.2, 1.4), .01 + .05 * math.exp(-max(0, t - .25) * 8) * on, t * 4)
    return f
def s_region():
    """One base after another lights up across a table map."""
    sky(*NIGHT, .9); box((9, 9, .1), (0, 0, -.5), mat('tbk', '#1c2b52', .8)); m = mat('mpg', '#3f8a63', .8, bump=.6, bump_scale=3, vary=.25); w = mat('mpw', '#2f7fd6', .2, coat=.8); box((4.4, 5.6, .2), (0, 0, -.16), m, bevel=.05); o = blob([((-.35 + .33 * i, .55 + .10 * math.sin(i * 1.3) + .17 * i, -.055), (.34, .22 + .05 * (i % 2), .035)) for i in range(6)], .03, 3, 'lake'); o.data.materials.append(w); ln = mat('mpl', '#f4f0dc', .6); tube([(-.45, .45, -.05), (-.55, -.2, -.05), (-.25, -.9, -.05), (.05, -1.6, -.05), (.0, -2.7, -.05)], .012, ln); W = mat('wt', '#ffffff', .5, emit=.5); text('MINNESOTA', .15, (-1.0, -.40, -.05), W, (0, 0, 0)); text('WISCONSIN', .15, (.85, -.75, -.05), W, (0, 0, 0)); B = []; rg = mat('ringr', '#ff4a3a', .4, emit=7)
    for i, (x, y) in enumerate(((-.50, .62), (-1.3, .35), (-1.55, -1.1), (-.55, -1.25), (.55, .15), (1.35, -.25), (.50, -1.45), (1.45, -1.6))): g = empty((x, y, -.05)); [box(q, l, mat('bs', '#f4f1e6', .5), parent=g, bevel=.01) for q, l in (((.20, .14, .10), (0, 0, .05)), ((.05, .05, .26), (.06, .03, .13)))]; lm = mat('bl%d' % i, '#ff3020', .3, emit=0); ball(.045, (.06, .03, .29), lm, g, seg=16); B.append((g, lm, nosh(_torus(1, .035, (0, 0, -60), rg)), .05 + .16 * i))
    area((-2, -3, 4), (0, 0, 0), 2, 190, '#ffe6c8'); cam = Cam(33)
    def f(t, D):
        for g, lm, r, t0 in B: u = t - t0; em(lm, 0 if u < 0 else 14 * (.45 + .55 * math.sin(u * 13) ** 2)); v = (u * 1.5) % 1; r.location = g.location + Vector((0, 0, .03)) if u > 0 else (0, 0, -60); r.scale = (.06 + .42 * v, .06 + .42 * v, max(.01, 1 - v))
        cam.put(lerp((-.3, -3.0, 3.6), (.1, -3.6, 4.4), ease(t / D)), lerp((-.3, .0, 0), (.0, -.35, 0), ease(t / D)), None, .01, t)
    return f
def s_panel():
    """Two lamps in Wisconsin. The wrong one lights."""
    office('#5a7a68'); C_ = mat('pn', '#d8d2bc', .4, .1, coat=.4); D_ = mat('pn2', '#3a464c', .4, .3); box((2.1, .5, 1.75), (.12, 1.15, .88), C_, bevel=.04); L_ = []
    for x, s, col in ((-.33, 'INTRUDER', '#ffd21f'), (.57, 'WAR', '#ff2a20')): box((.76, .05, .72), (x, .90, 1.28), D_, bevel=.03); m = mat('lamp' + s, col, .2, coat=.8, emit=.08); ball((.20, .12, .20), (x, .87, 1.36), m); _torus(.215, .025, (x, .87, 1.36), mat('chr', '#e8ecef', .2, 1), None, (pi / 2, 0, 0)); text(s, .115, (x, .865, 1.02), mat('wt', '#ffffff', .5, emit=.6)); L_.append(m)
    [ball(.028, (-.66 + i * .14, .885, .72), mat('kn%d' % (i % 3), ('#e8ecef', '#5fd08a', '#ff9a3a')[i % 3], .3, emit=.3)) for i in range(12)]; p = soldier('guard', 'wow', skin='#8a5a3c', hair='#15100e'); R_ = pt((.57, .5, 1.4), 0, '#ff3a2a', .1); cam = Cam(36, 8)
    def f(t, D): on = t > 1.55; r = (.35 + .65 * (math.sin((t - 1.55) * 13) > -.2)) * on; em(L_[1], .08 + 14 * r); R_.data.energy = 55 * r; em(L_[0], .1); k = ease((t - 1.6) / .18); p['root'].location = (-.60 - .08 * k, .05, 0); p['root'].rotation_euler.z = lerp(-.55, -1.5, ease((t - 2.3) / .35)); [arm(p, i, .5 + 1.3 * k, -.15 * k + .05, .5 + .7 * k) for i in (0, 1)]; p['head'].rotation_euler = (.04, 0, -.15); cam.put(lerp((.3, -3.1, 1.5), (.22, -2.5, 1.45), ease((t - .3) / 2.4)), (.04, .9, 1.22), (.2, .8, 1.3), .007 + .012 * on, t * 2)
    return f
def s_red():
    """Siren on a pole, red light over sleeping huts; hut lights snap on."""
    night(1.45); ground('#5a8a5a'); pines(70, 34, 60); P = mat('tpole', '#8a949e', .4, .5); cyl(.07, 5, (.9, 0, 2.5), P); hn = [lathe([(.09, 0), (.13, .3), (.42, .72), (.40, .72), (.10, .30)], mat('horn', '#ffb02e', .35, coat=.5), (.9, 0, 4.7), None, 36) for _ in (0, 1)]; [setattr(h, 'rotation_euler', (pi / 2 + .05, 0, s)) for h, s in zip(hn, (-.5, 1.0))]; sm = mat('sir', '#ff3020', .15, coat=1, emit=1); ball((.2, .2, .26), (.9, 0, 5.25), sm); W = mat('hwl', '#ffcf7a', .4, emit=0); H = mat('hut', '#a8b0a0', .6, .2); [(cyl(2.4, 8, (-7 + i * 6.3, 15, 0), H, rot=(pi / 2, 0, 0)), box((1.0, .1, 1.9), (-7 + i * 6.3, 10.95, .95), W), [box((.7, .1, .6), (-7 + i * 6.3 + s * 1.3, 10.95, 1.15), W) for s in (1, -1)]) for i in range(4)]; S = [spot((.9, 0, 5.25), (0, 9, 1), 5200, '#ff3a2a', .9, .2) for _ in (0, 1)]; B = [beam((.9, 0, 5.25), (5, 0, 5), .12, 1.5, '#ff5a4a', .42) for _ in (0, 1)]; area((-3, -7, 4), (.8, 0, 4.4), 2, 260, '#dfe8ff'); cam = Cam(28)
    def f(t, D):
        for i in (0, 1): a = t * 7 + i * pi; d = (.9 + 9 * math.cos(a), 9 * math.sin(a), 4.2); aim(S[i], (.9, 0, 5.25), (.9 + 9 * math.cos(a), 9 * math.sin(a), .5)); B[i]((.9, 0, 5.25), d)
        em(sm, 10 + 8 * math.sin(t * 14)); em(W, 7 if t > .55 else 0); [setattr(h, 'scale', (1 + .03 * math.sin(t * 60),) * 3) for h in hn]; cam.put(lerp((-.8, -8.6, 2.2), (-.3, -7.4, 2.0), ease(t / D)), (.35, 3, 3.9), None, .03, t * 4)
    return f
def s_sprint():
    """Pilots run for their jets."""
    J = twojets(); J[0][0].location = (-4.5, 21, 0); J[1][0].location = (5.5, 24, 0); [setattr(j[1], 'rotation_euler', (-1.1, 0, 0)) for j in J]; P = [soldier('pilot', skin=s) for s in ('#e0a882', '#8a5a3c', '#c98a62')]; A = area((0, 0, 4), (0, 6, 1), 2.5, 300, '#ffe6c8'); R_ = spot((-14, -4, 12), (0, 12, 0), 9000, '#ff3a2a', 1.1, .4); cam = Cam(29)
    def f(t, D):
        y = 4.2 * t
        for i, (p, x, dy) in enumerate(zip(P, (-.95, .85, .05), (0, .7, 2.3))): dz = walk(p, t + i * .13, 5.0, .95, False); p['root'].location = (x, y + dy, dz + .06 * abs(math.sin((t + i * .13) * 15.7))); p['root'].rotation_euler.z = (.06, -.05, 0)[i]; p['body'].rotation_euler.x = -.20; [arm(p, k, 1.0 * math.sin((t + i * .13) * 15.7 + k * pi), .1, 1.3) for k in (0, 1)]
        A.location = (-2.5, y - 4, 3.2); R_.data.energy = 9000 * max(0, math.sin(t * 8)) ** 2; cam.put((.5, y - 4.0, 1.25), (0, y + 5, 1.7), None, .05, t * 5)
    return f
def s_engine():
    """The engine lights."""
    runway(); j, c, fm = jet(1, '12'); j.rotation_euler.z = .0; L_ = pt((0, 8, 1.9), 0, '#ff8a3a', .4); fl = [nosh(ball((.5 - i * .09, 1.1, .5 - i * .09), (0, 7.4 + i * .75, 1.9), soft(('#ffe0a0', '#ffb04a', '#ff7a2a')[i], .8, 5 - i), seg=32)) for i in range(3)]; area((-4, 12, 4), (0, 6, 2), 2, 260, '#cfe0ff'); cam = Cam(36)
    def f(t, D):
        k = ease((t - .3) / .35); q = k * (1 + .12 * math.sin(t * 60)); em(fm, 30 * q); L_.data.energy = 1500 * q; [setattr(o, 'scale', (q + .001, q * (1 + .1 * math.sin(t * 47 + i)) + .001, q + .001)) for i, o in enumerate(fl)]; cam.put(lerp((3.6, 13.5, 2.0), (2.9, 12.2, 1.9), ease(t / D)), (.0, 6.6, 2.15), None, .015 + .035 * k, t * 6)
    return f
def bush(x, y, s=1, seed=0): R = random.Random(seed); o = blob([((x + R.uniform(-.5, .5) * s, y + R.uniform(-.25, .25) * s, R.uniform(.2, .62) * s), (.34 * s,) * 3) for _ in range(12)], .05 * s, 1, 'bush'); o.data.materials.append(mat('bush', '#3f8a4a', .9, bump=1, bump_scale=8, vary=.4)); d = o.modifiers.new('d', 'DISPLACE'); tx = bpy.data.textures.new('b', 'CLOUDS'); tx.noise_scale = .12; d.texture = tx; d.strength = .16; return o
def s_torch():
    """Flashlights close in on a shaking bush."""
    night(1.4); ground('#5a8a5a'); fence(3.2); pines(60, 10, 40); B = bush(.1, 1.2, 1.35, 3); P = [soldier('guard'), soldier('guard', skin='#8a5a3c', hair='#15100e')]; T = [torchlight(p, 1 - i) for i, p in enumerate(P)]; BM = [beam((0, 0, 0), (1, 1, 1), .05, .26, k=.32) for _ in P]; S = spot((-2, -5, 4), (.1, 1, .6), 900, '#fff2cc', .5, .2); area((-2.6, -4, 2.8), (0, -.4, 1.2), 1.6, 110, '#ffe6c8'); cam = Cam(31)
    def f(t, D):
        sh = .03 * math.sin(t * 38) * (.4 + .6 * (math.sin(t * 5) > 0)); B.location = (sh, 0, abs(sh)); B.rotation_euler.y = sh * .8; bpy.context.view_layer.update()
        for i, p in enumerate(P):
            s = (-1, 1)[i]; w = ease(t / 1.9); p['root'].location = (s * lerp(1.35, .88, w), lerp(-1.3, -.35, w), walk(p, t, 1.5, .28, False) * .6); p['root'].rotation_euler.z = -s * -.0 + s * .42; p['body'].rotation_euler.x = -.18; arm(p, 1 - i, 1.25, .0, .22); arm(p, i, .5, .2, .7); bpy.context.view_layer.update(); a = T[i].matrix_world @ Vector((0, 0, -.21)); BM[i](a, (.1 + sh * 3 + .2 * s, .75, .62))
        cam.put(lerp((.3, -5.6, 1.9), (.1, -4.6, 1.6), ease(t / D)), (.02, .4, 1.0), None, .012, t * 2)
    return f
def s_legs():
    """Four legs."""
    b = spotset(True); spot((-3.5, -5, 4.5), (0, 0, .4), 2400, '#fff2cc', .5, .15); area((1.5, -4, 1), (0, 0, .4), 1, 40, '#cfe0ff'); cam = Cam(38)
    def f(t, D): b['root'].location = (.12 - .35 * t, .1, 0); b['root'].rotation_euler.z = -pi / 2 ; amble(b, t, 1.0, .32); b['root'].rotation_euler.z = -pi / 2 + .25; cam.put(lerp((1.0, -3.4, .42), (-.7, -3.3, .42), t / D), (lerp(.5, -.35, t / D), 0, .42), None, .006, t)
    return f
def s_furry():
    """Very furry."""
    b = spotset(); spot((-2.5, -5, 3.5), (0, 0, 1), 1900, '#fff2cc', .5, .15); area((1.5, -3, 1.4), (0, 0, 1.1), 1, 30, '#cfe0ff'); cam = Cam(50)
    def f(t, D): b['head'].rotation_euler = (.03, .22 * ease((t - .15) / .2), 0); look(b, t, 0, 0, (.12, .62), 1.2); b['tongue'].hide_render = t < .3; cam.put(lerp((.15, -2.6, 1.15), (.05, -2.0, 1.12), ease(t / D)), (0, -.1, 1.14), None, .005, t)
    return f
def s_truck():
    """An officer leaps in and the truck takes off."""
    runway(); g = truck(); g.location = (.3, 5, 0); p = soldier('officer'); A = area((-4, -2, 4), (0, 4, 1), 2.5, 380, '#ffe6c8'); S = [spot((0, 0, 0), (0, 0, 0), 1400, '#fff2c0', .7, .1) for _ in (0, 1)]; B = [beam((0, 0, 0), (0, 0, 1), .14, .9, k=.35) for _ in (0, 1)]; m = soft('#c8d0e0', .5, .25); DU = [nosh(ball(.35, (0, 0, -9), m, seg=16)) for _ in range(10)]; cam = Cam(29)
    def f(t, D):
        go = max(0, t - .85); gy = 5 - 3.2 * go * go - 1.2 * go; g.location = (.3, gy, .03 * math.sin(t * 40) * (go > 0)); g.rotation_euler = (-.05 * min(1, go * 4), .03 * math.sin(t * 17) * (go > 0), 0)
        if t < .72: k = t / .72; dz = walk(p, t, 5, .9); p['root'].location = (lerp(-2.4, -.45, k), lerp(3.2, 4.85, k), dz + .75 * ease((k - .6) / .4)); p['root'].rotation_euler.z = -.95
        else: sit(p); p['root'].location = (.3 - .38, gy - .05 + .25, .33); p['root'].rotation_euler.z = pi; [arm(p, i, 1.15, -.05, .35) for i in (0, 1)]; p['head'].rotation_euler = (0, 0, 0)
        for i, s in enumerate((1, -1)): a = Vector((.3 + s * .58, gy - 2.3, .88)); b = a + Vector((0, -7, -.55)); aim(S[i], a, b); B[i](a, b)
        for i, o in enumerate(DU): u = (go * 1.6 - i * .1) % 1 if go > i * .06 else -1; o.location = (.3 + (.9 if i % 2 else -.9) + .2 * math.sin(i * 7), gy + 2.1 + 1.6 * u, .3 + .5 * u) if u > 0 else (0, 0, -9); o.scale = (.3 + 1.6 * max(0, u),) * 3
        cam.put((-2.4, -3.2 + .0 * t, 1.5), (lerp(-.5, .2, ease(t / .8)), lerp(4.5, gy, .7), 1.25), None, .03 + .03 * (go > 0), t * 4)
    return f
def s_drive():
    """Flat out towards two rolling jets, seen from behind the truck."""
    J = twojets(); g = truck(); p = soldier('officer'); p['root'].parent = g; p['root'].location = (-.38, .2, .33); p['root'].rotation_euler.z = pi; sit(p); [arm(p, i, 1.15, -.05, .35) for i in (0, 1)]; A = area((0, 0, 4), (0, 4, 1), 2.5, 380, '#ffe6c8'); [pt((0, 7.2, 1.9), 900, '#ff8a3a', .5, j[0]) for j in J]; Pl = [soldier('pilot') for _ in J]; [jseat(q, j[0], j[1]) for q, j in zip(Pl, J)]; cam = Cam(27)
    def f(t, D): y = 9 * t; g.location = (.5 + .25 * math.sin(t * 5), y, .04 * math.sin(t * 33)); g.rotation_euler = (.0, .03 * math.sin(t * 19), pi + .06 * math.cos(t * 5)); J[0][0].location = (-3.3, 44 - 4 * t, 0); J[1][0].location = (4.8, 52 - 4 * t, 0); A.location = (-3, y - 5, 4.5); cam.put((1.7, y - 6.6, 2.3), (.1, y + 8, 2.0), None, .07, t * 6)
    return f
def s_stop():
    """Stop!"""
    runway(); J = [jet(1, '12')]; j, c, fm = J[0]; q = soldier('pilot'); jseat(q, j, c); g = truck(); g.location = (.6, -3.6, 0); g.rotation_euler.z = pi / 2 + .1; p = soldier('officer', 'wow'); p['root'].rotation_euler.z = pi - .1; area((-3, -11, 3.5), (0, -6, 1.5), 2, 330, '#ffe6c8'); L_ = spot((0, 4, 2), (0, -6, 1.2), 2600, '#fff3c8', .6, .2); cam = Cam(29)
    def f(t, D): k = ease(t / .75); j.location = (-.2, lerp(15.5, 8.6, k), .03 * math.sin(t * 40) * (1 - k)); j.rotation_euler.x = -.025 * math.sin(pi * max(0, min(1, (t - .55) / .4))); p['root'].location = (-.1, -5.6, 0.06 * abs(math.sin(t * 12))); arm(p, 0, 2.3, -.85 - .2 * math.sin(t * 16), .1); arm(p, 1, 2.3, -.85 + .2 * math.sin(t * 16), .1); p['head'].rotation_euler = (.04, 0, .1 * math.sin(t * 9)); blink_p(p, t, (.8,)); cam.put(lerp((.5, -10.6, 1.25), (.2, -9.7, 1.3), ease(t / D)), (-.05, -3, 2.05), None, .03, t * 5)
    return f
def s_nose():
    """The needle on the nose, a hand's width from his cap."""
    runway(); j, c, fm = jet(1, '12'); j.location = (0, 0, 0); q = soldier('pilot'); jseat(q, j, c); p = soldier('officer', 'wow'); p['root'].rotation_euler.z = pi / 2 - pi; p['root'].location = (.02, -9.15, .12); p['root'].rotation_euler.z = 0; area((4, -12, 3.5), (0, -8.5, 1.6), 1.6, 210, '#ffe6c8'); cam = Cam(38)
    def f(t, D): d = .10 * math.exp(-t * 5) * math.cos(t * 16); j.location.y = .05 + d; arm(p, 0, 1.9, .4, .3); arm(p, 1, 1.9, .4, .3); p['root'].location.y = -9.15; p['body'].rotation_euler.x = .10; p['head'].rotation_euler = (.05 - .1 * ease((t - .4) / .2), 0, 0); cam.put(lerp((6.2, -9.4, 1.8), (5.6, -9.2, 1.8), ease(t / D)), (0, -7.9, 1.72), None, .006, t)
    return f
def s_noidea():
    """Meanwhile."""
    b = spotset(); spot((-3.5, -6, 5), (0, 0, .6), 2600, '#fff2cc', .5, .15); area((2, -4, 2), (0, 0, .8), 1.4, 45, '#cfe0ff'); bk = empty(); BR = mat('berry', '#5a3fd0', .25, coat=.7, emit=.12); lathe([(0, 0), (.16, 0), (.20, .20), (.19, .20), (.15, .02), (0, .02)], mat('pail', '#c8d0d8', .3, .8), parent=bk, seg=32); R = random.Random(1); [ball(.035, (R.uniform(-.13, .13), R.uniform(-.13, .13), .17 + R.uniform(0, .05)), BR, bk, seg=10) for _ in range(40)]; bk.location = (.02, -.50, .14); fb = ball(.045, (0, 0, -9), BR, seg=12); cam = Cam(36)
    def f(t, D): u = (t * 1.35) % 1; k = math.sin(pi * u); b['arms'][0].rotation_euler = (-.75 - 1.15 * k, -.28, 0); b['arms'][1].rotation_euler = (-.75, .25, 0); b['head'].rotation_euler = (.10 - .05 * k, 0, .08 * math.sin(t * 9)); b['head'].location.z = 1.16 + .012 * math.sin(t * 24); look(b, t, 0, -.4, (.7,), .6); bpy.context.view_layer.update(); fb.location = b['arms'][0].matrix_world @ Vector((.03, -.14, -.52)) if u < .55 else (0, 0, -9); cam.put(lerp((.35, -3.9, 1.15), (.15, -3.2, 1.0), ease(t / D)), (0, 0, .78), None, .006, t)
    return f
def s_desk():
    """A bad day at work."""
    office('#6a7a9a'); desk(); p = soldier('guard', 'sad'); p['root'].location = (0, 1.05, -.22); p['root'].rotation_euler.z = pi; W = mat('pap', '#fffdf2', .8); R = random.Random(4); [[box((.30, .22, .008), (x + R.uniform(-.02, .02), .5 + R.uniform(-.02, .02), .815 + i * .011), W, (0, 0, R.uniform(-.2, .2))) for i in range(n)] for x, n in ((-.60, 38), (.58, 24))]; mg = mug(); mg.location = (.25, .35, .81); mg.rotation_euler = (0, 1.5, .4); mg.location.z = .86; cf = blob([((.12 + .05 * i, .32, .812), (.07, .06 - .006 * i, .006)) for i in range(-3, 3)], .012, 3, 'cof'); cf.data.materials.append(mat('coffee', '#4a2410', .1, coat=1)); box((.34, .22, .012), (-.1, .30, .815), W, (0, 0, .1)); text('INCIDENT REPORT', .03, (-.1, .36, .823), mat('alt', '#15161a', .5), (0, 0, .1)); text('IT WAS A BEAR', .036, (-.095, .29, .823), mat('ink', '#d02a20', .5), (0, 0, .1)); cam = Cam(38, 7)
    def f(t, D): k = ease((t - .9) / .35); [arm(p, i, lerp(.85, 1.25, k), .18, lerp(.75, 1.45, k)) for i in (0, 1)]; p['body'].rotation_euler.x = -.08 - .06 * k; p['head'].rotation_euler = (-.04 - .05 * k, 0, .08 * math.sin(t * 5)); blink_p(p, t, (.5, 1.6)); cam.put(lerp((.25, -1.9, 1.75), (.1, -1.45, 1.5), ease(t / D)), (0, .55, 1.03), (0, .6, 1), .006, t)
    return f
def s_notbear():
    """Every light on the base, and every face, on one bear."""
    night(1.3); ground('#5a8a4e'); fence(3.4); pines(70, 9, 40); b = bear(True); P = [soldier(k, 'wow', skin=s) for k, s in (('guard', '#e0a882'), ('pilot', '#8a5a3c'), ('officer', '#c98a62'), ('guard', '#8a5a3c'))]; X = ((-1.55, 1.3), (-.75, 2.0), (.85, 2.0), (1.6, 1.25)); S = [spot((x, 2.2, 3.4), (0, -.4, .6), 900, '#fff2cc', .55, .1) for x in (-2.6, 2.6)]; S3 = spot((-2, -6, 5), (0, -.3, .6), 2000, '#fff2cc', .5, .15); area((2, -5, 2.5), (0, 1, 1), 1.6, 90, '#ffe6c8'); cam = Cam(32)
    def f(t, D):
        y = .5 - .45 * t; b['root'].location = (0, y, 0); amble(b, t, .9, .28); b['head'].rotation_euler = (.22, 0, .16 * math.sin(t * 3)); look(b, t, .9 * math.sin(t * 3.5), 0, (.6, 1.4), 1.2)
        for i, (p, (x, yy)) in enumerate(zip(P, X)): p['root'].location = (x, yy, 0); p['root'].rotation_euler.z = math.atan2(x, yy - y) + pi ; p['root'].rotation_euler.z = pi - math.atan2(x, yy - y + .6); blink_p(p, t, (.3 + i * .37,)); p['head'].rotation_euler = (-.10, .08 * math.sin(t * 2 + i), 0)
        cam.put(lerp((.3, -5.6, 1.5), (.1, -4.9, 1.35), ease(t / D)), (0, .6, .98), None, .008, t)
    return f
def s_cta():
    """The bear keeps the helmet."""
    b = spotset(); spot((-3.5, -6, 5), (0, 0, .6), 2500, '#fff2cc', .55, .15); area((2, -4, 2), (0, 0, .8), 1.4, 50, '#cfe0ff'); m = mat('mp', '#f4f4ee', .25, coat=.8); H = empty((0, .02, .20), b['head']); ball((.25, .25, .17), (0, 0, .02), m, H); cyl(.275, .02, (0, -.01, .0), m, parent=H); box((.16, .012, .06), (0, -.245, .06), mat('mpb', '#2f5fb0', .5), parent=H); cam = Cam(37)
    def f(t, D): k = ease((t - .25) / .3); b['arms'][1].rotation_euler = (-.3, 0, 0); b['arms'][0].rotation_euler = (lerp(-.3, -.5, k), lerp(0, -2.3 + .30 * math.sin(t * 9) * (t < 3.1), k), 0); H.rotation_euler = (.0, .10 + .03 * math.sin(t * 9), 0); b['head'].rotation_euler = (.03, .10 * math.sin(t * 2.5), .05 * math.sin(t * 1.7)); look(b, t, 0, 0, (.8, 2.0, 3.3), 1); b['tongue'].hide_render = t < 1.2; cam.put(lerp((.3, -4.0, 1.15), (.1, -3.4, 1.1), ease(t / D)), (0, 0, .88), None, .006, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
