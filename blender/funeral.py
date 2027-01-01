"""Episode: They Held a Funeral for 29,000 Pizzas (Michigan, 1973, true story).  Usage: python funeral.py SHOT OUT_DIR [first] [last] [step] [--draft]
People face +Y at yaw 0. Pit: |x| < 3.4, y 1.2 to 8.5. The lab mice are never shown dead."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
FPS = 24
SHOTS = {'speech': 2.95, 'crowd': 2.05, 'reveal': 3.0, 'works': 2.2, 'mario': 2.8, 'phone': 1.55, 'can': 2.8, 'mice': 2.35, 'blind': 1.2, 'recall': 3.05, 'bye': 2.45, 'tip': 2.4, 'flowers': 1.5, 'redwhite': 2.55, 'lunch': 2.5, 'fine': 2.5, 'else_': 3.1, 'party': 3.7, 'cta': 3.75}
FAST = {'tip', 'phone', 'recall', 'party'}
def put(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw; return p
def suit(p, c='#2a3040', tie='#c0302a', shirt='#ffffff'):
    m = mat('suit' + c, c, .8, sheen=.35, bump=.3, bump_scale=70); b = blob([((s * .10, .0, z), (.085, .125, .12)) for s in (1, -1) for z in (-.02, .10, .22, .34, .44)] + [((0, -.03, z), (.17, .10, .14)) for z in (.0, .15, .3, .42)], .013, 5, 'suit'); b.data.materials.append(m); b.parent = p['body']; b.scale = (1.05, 1.02, 1); p['shirt'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = rgb(c); box((.085, .01, .30), (0, .112, .36), mat('wshirt', shirt, .7), (-.06, 0, 0), p['body'], .01); t = mat('tie' + tie, tie, .6); box((.040, .012, .26), (0, .124, .33), t, (-.05, 0, 0), p['body'], .006); box((.05, .018, .035), (0, .116, .48), t, parent=p['body'], bevel=.008); return p
def chef(p):
    w = mat('chefw', '#ffffff', .85, sheen=.3, bump=.2, bump_scale=40); g = empty((0, -.025, .335), p['head'], 'toque'); cyl(.155, .13, (0, 0, .04), w, .160, g); b = blob([((.085 * math.cos(a), .085 * math.sin(a), .16), (.105, .105, .085)) for a in np.arange(0, 6.2, .9)], .014, 4, 'puff'); b.data.materials.append(w); b.parent = g; ap = blob([((0, .075, z), (.145, .062, .1)) for z in (-.10, .0, .1, .2, .3, .38)], .013, 4, 'apron'); ap.data.materials.append(w); ap.parent = p['body']; return p
MAR = dict(skin='#e2a47c', hair='#1a1210', shirt='#e0483a', pants='#3a3f4a', shoes='#2a2018', style='short', stache='#1a1210')
def mario(face='happy', black=False): p = person(face=face, **{**MAR, **({'pants': '#1a1c22'} if black else {})}); lids(p); stand(p); return suit(p, '#1a1c22', '#c0302a') if black else chef(p)
def governor(face='happy'): p = person(face=face, skin='#f0c9a4', hair='#c8ccd2', shirt='#3a4f7a', pants='#2f4068', shoes='#1a1410', style='short', glasses=True); lids(p); stand(p); return suit(p, '#34508a', '#ffc22e')
CAST = [dict(skin='#8a5636', hair='#1a1210', shirt='#5a3a7a', pants='#2a2c34', style='curly'), dict(skin='#f0c9a4', hair='#a85a2a', shirt='#2f6f5a', pants='#3a3040', style='long', scale=.96), dict(skin='#e0a882', hair='#5a3018', shirt='#8a4a2a', pants='#2a2c34', style='short', stache='#5a3018'), dict(skin='#c98a62', hair='#1c120e', shirt='#c87a1e', pants='#4a3a2a', style='long', scale=.95), dict(skin='#f4d0b0', hair='#e8c060', shirt='#4a6fa0', pants='#2f3a52', style='short'), dict(skin='#f0c9a4', hair='#d8d8dc', shirt='#6a3048', pants='#3a3440', style='bun', glasses=True, scale=.93)]
def folks(pose, face='happy', only=range(6)):
    P = []
    for i in only: p = person(face=face, **CAST[i]); stand(p); pose(p, i); P.append(Copies(p['root']))
    return P
PZ = 0
def pizza(r=.30, seed=0, mush=True, box_=False):
    """A frozen pizza with pepperoni, mushrooms and green pepper."""
    g = empty(name='pizza'); R = random.Random(seed); lathe([(0, 0), (r, 0), (r * 1.03, r * .06), (r, r * .13), (r * .90, r * .10), (0, r * .07)], mat('crust', '#e8a850', .8, bump=.6, bump_scale=25, vary=.2), parent=g, seg=40); cyl(r * .90, r * .03, (0, 0, r * .085), mat('sauce', '#c8281a', .4, coat=.3), parent=g); b = lathe([(0, r * .118), (r * .5, r * .118), (r * .84, r * .105), (r * .86, r * .08)], mat('cheese', '#ffcf5a', .35, coat=.3, sss=.15, bump=.5, bump_scale=14, vary=.1), parent=g, seg=40); [setattr(v, 'co', Vector((v.co.x * (1 + .05 * math.sin(7 * math.atan2(v.co.y, v.co.x) + seed)), v.co.y * (1 + .05 * math.sin(7 * math.atan2(v.co.y, v.co.x) + seed)), v.co.z))) for v in b.data.vertices]; pp = mat('pepp', '#b8281e', .35, coat=.4); ms = mat('mushs', '#f4e8d4', .6); mb = mat('mushb', '#a88460', .7); gp = mat('gpep', '#4fa83a', .35, coat=.3)
    for i in range(7): a = 2 * pi * i / 7 + R.uniform(-.2, .2); q = r * (.58 if i % 7 else .1) * R.uniform(.85, 1.1); cyl(r * .125, r * .03, (q * math.cos(a), q * math.sin(a), r * .135), pp, parent=g)
    if mush:
        for i in range(6): a = 2 * pi * i / 6 + .5 + R.uniform(-.2, .2); q = r * R.uniform(.30, .66); m = empty((q * math.cos(a), q * math.sin(a), r * .15), g); m.rotation_euler.z = R.uniform(0, 6); ball((r * .10, r * .06, r * .018), (0, r * .03, 0), ms, m, seg=14); ball((r * .11, r * .03, r * .014), (0, r * .075, 0), mb, m, seg=14); box((r * .055, r * .10, r * .028), (0, -r * .03, 0), ms, parent=m, bevel=r * .01)
    for i in range(5): a = R.uniform(0, 6); q = r * R.uniform(.25, .7); _torus(r * .06, r * .014, (q * math.cos(a), q * math.sin(a), r * .135), gp, g)
    return g

# ---------- the farm ----------
def inpit(x, y): return abs(x) < 3.4 and 1.2 < y < 8.5
def farm(level=-.55, n=430, seed=3, warm=True):
    """Field with the pit. level: how high the pizzas stand in it (None: empty). Returns pizza makers."""
    sky(*DAY, .95); sun((.8, 0, .55), 4.8, '#fff0cc', .01); sun((1.0, 0, -.7), 1.5, '#ffe8d4', .3); gr = mat('grass', '#68b53a', .9, bump=.9, bump_scale=3, vary=.35); dirt = mat('dirt', '#7a5236', .95, bump=1, bump_scale=3, vary=.3); [box(s, l, gr) for s, l in (((60, 21.2, .3), (0, -9.4, -.15)), ((60, 80, .3), (0, 48.5, -.15)), ((26.6, 7.4, .3), (-16.7, 4.85, -.15)), ((26.6, 7.4, .3), (16.7, 4.85, -.15)))]; [box(s, l, dirt) for s, l in (((7.2, .3, 3.2), (0, 1.05, -1.75)), ((7.2, .3, 3.2), (0, 8.65, -1.75)), ((.3, 7.6, 3.2), (-3.55, 4.85, -1.75)), ((.3, 7.6, 3.2), (3.55, 4.85, -1.75)), ((7.2, 7.6, .2), (0, 4.85, -3.3)))]; R = random.Random(seed)
    rim = [blob([((R.uniform(-.5, .5), R.uniform(-.3, .3), R.uniform(0, .12)), (R.uniform(.3, .6), R.uniform(.25, .4), R.uniform(.12, .28))) for _ in range(4)], .06, 3, 'rim') for _ in range(5)]; [o.data.materials.append(dirt) for o in rim]; RC = [Copies(o) for o in rim]; [RC[i % 5].add((x, y, -.03), R.uniform(0, 6), R.uniform(.7, 1.1)) for i, (x, y) in enumerate([(s * 3.9, 1 + j * .95) for s in (1, -1) for j in range(9)] + [(-3.6 + j * .9, 9.0) for j in range(9)])]
    P = [Copies(pizza(.30, s)) for s in range(4)]
    if level is not None:
        box((6.8, 7.3, .1), (0, 4.85, level - .30), mat('psub', '#c88a3a', .9, vary=.4, bump_scale=6))
        for i in range(n): e = P[i % 4].add((R.uniform(-3.15, 3.15), R.uniform(1.45, 8.3), level - .22 + .42 * R.random() ** 1.3 + .18 * math.exp(-((i % 97) / 40))), 0, R.uniform(.95, 1.15)); e.rotation_euler = (R.gauss(0, .30), R.gauss(0, .30), R.uniform(0, 6))
    br = mat('barn', '#b8352a', .8, bump=.4, bump_scale=4, vary=.12); bw = mat('bwh', '#f8f4ea', .6); rf = mat('brf', '#5a5f68', .6); g = empty((-7.5, 27, 0)); box((9, 11, 5.4), (0, 0, 2.7), br, parent=g); me = bpy.data.meshes.new('gb'); me.from_pydata([(-4.5, -5.5, 5.4), (-3, -5.5, 8), (0, -5.5, 9.4), (3, -5.5, 8), (4.5, -5.5, 5.4)], [], [(0, 1, 2, 3, 4)]); me.materials.append(br); o = bpy.data.objects.new('gb', me); bpy.context.collection.objects.link(o); o.parent = g
    for (x0, z0), (x1, z1) in (((-4.9, 5.2), (-3, 8.05)), ((-3, 8.05), (0, 9.5)), ((0, 9.5), (3, 8.05)), ((3, 8.05), (4.9, 5.2))): box((math.hypot(x1 - x0, z1 - z0) + .1, 11.8, .2), ((x0 + x1) / 2, 0, (z0 + z1) / 2), rf, (0, -math.atan2(z1 - z0, x1 - x0), 0), g)
    box((3.4, .1, 3.8), (0, -5.55, 1.9), bw, parent=g); box((3.1, .12, 3.5), (0, -5.57, 1.85), br, parent=g); [box((.22, .14, 4.6), (0, -5.6, 1.85), bw, (0, a, 0), g) for a in (.72, -.72)]; box((1.3, .12, 1.3), (0, -5.55, 6.6), bw, parent=g); box((1.05, .14, 1.05), (0, -5.56, 6.6), mat('bdk', '#2a1a18', .8), parent=g); cyl(1.7, 10, (-14.2, 29, 5), mat('silo', '#dfe4ea', .4, .4)); ball((1.7, 1.7, 1.3), (-14.2, 29, 10), mat('silo2', '#8fa4b8', .4, .5)); T = Copies(tree((0, 0, 0), 6, None, 3, '#4c9434')); [T.add((x, y, 0), x, s) for x, y, s in ((8, 30, 1.0), (14, 34, 1.3), (20, 30, 1.0), (4, 40, 1.2), (-22, 36, 1.3))]; ck = mat('corn', '#c8b048', .9, bump=1, bump_scale=3, vary=.35); box((40, 14, .9), (22, 46, .4), ck); return P
def crowd(P, X, seed=2, cheer=0):
    R = random.Random(seed); I = [(P[i % len(P)].add((x, y, 0), math.atan2(0 - x, 4.8 - y) * -1 + R.uniform(-.15, .15), R.uniform(.97, 1.05)), x, y, R.uniform(0, 6)) for i, (x, y) in enumerate(X)]
    def go(t, k=1): [setattr(e, 'location', (x, y, k * .18 * abs(math.sin(t * 6.5 + q)))) for e, x, y, q in I]
    return go
RING = [(s * (4.9 + .9 * (j % 2)), 1.2 + .78 * j) for s in (1, -1) for j in range(10)] + [(-4.4 + .8 * i, 9.9 + .8 * (i % 2)) for i in range(12)]
def podium(loc):
    g = empty(loc); w = mat('podw', '#7a4a2a', .4, coat=.4, bump=.2, bump_scale=8, vary=.15); box((.62, .42, 1.02), (0, 0, .51), w, parent=g, bevel=.03); box((.74, .52, .06), (0, 0, 1.05), w, (-.12, 0, 0), g, .02); cyl(.19, .02, (0, -.22, .62), mat('seal', '#ffc22e', .3, .8), parent=g, rot=(pi / 2, 0, 0)); cyl(.14, .025, (0, -.222, .62), mat('seal2', '#2f5a9a', .5), parent=g, rot=(pi / 2, 0, 0)); tube([(.0, .0, 1.06), (.0, -.06, 1.20), (0, .02, 1.32)], .010, mat('micr', '#2a2c32', .3, .8), g); ball((.028, .028, .042), (0, .03, 1.35), mat('mich', '#1a1c20', .6, .4, bump=.6, bump_scale=90), g); return g
def s_speech():
    """The governor, very serious, in front of something orange."""
    farm(-.35); gv = governor('sad'); podium((0, -.35, 0)); go = crowd(folks(lambda p, i: None, 'sad', range(4)), RING); pp = empty(); box((.24, .002, .17), (0, 0, 0), mat('paper', '#ffffff', .8), parent=pp); cam = Cam(30)
    def f(t, D):
        put(gv, 0, .12, pi, .05); u = ease((t - .9) / .25) * (1 - ease((t - 2.3) / .3)); [arm(gv, j, .95, .05, .65, .15) for j in (0, 1)]; arm(gv, 0, lerp(.95, 1.9, u), lerp(.05, -.75, u), lerp(.65, .5 + .15 * math.sin(t * 9), u)); gv['head'].rotation_euler = (.08 * math.sin(t * 5.2), 0, .22 * math.sin(t * 1.7)); gv['body'].rotation_euler.x = -.06; pp.location = (0, -.38, 1.10); pp.rotation_euler = (pi / 2 - .15, 0, 0); pp.location = (0, -.30, 1.11); blink_p(gv, t, (.6, 1.7, 2.6)); e = ease(t / 2.9); cam.put(lerp((.15, -2.15, 1.62), (.35, -3.9, 2.15), e), lerp((0, .1, 1.50), (0, 2, 1.15), e), None, .005, t)
    return f
def s_crowd():
    """Hundreds came, hats off."""
    farm(-.35); R = random.Random(5); X = [(-6.5 + (i % 14) * 1.0 + R.uniform(-.25, .25), 9.8 + (i // 14) * 1.15 + R.uniform(-.2, .2)) for i in range(98)]; P = folks(lambda p, i: [arm(p, j, .62, .0, 1.15, .75) for j in (0, 1)], 'sad'); go = crowd(P, X); cam = Cam(30); hk = person(face='sad', **CAST[4]); hk['root'].location.z = -40
    def f(t, D): e = ease(t / D); cam.put(lerp((-2.6, 2.6, 2.1), (2.0, 2.0, 2.9), e), lerp((-2.0, 11, 1.2), (1.2, 12, .9), e), None, .006, t)
    return f
def s_reveal():
    """The grave: nothing but pizza."""
    farm(-.35, 520); go = crowd(folks(lambda p, i: [arm(p, j, .62, .0, 1.15, .75) for j in (0, 1)], 'sad', range(4)), RING); gv = governor('sad'); podium((0, -.35, 0)); cam = Cam(27)
    def f(t, D): put(gv, 0, .12, 0 if t > 0 else 0, .05); e = ease(t / 2.3); cam.put(lerp((.3, .9, .55), (.3, -3.6, 7.2), e), lerp((.1, 3.0, -.45), (0, 5.0, -.3), e), None, .006, t)
    return f

# ---------- the factory ----------
def dough_line(n=12, gap=.78):
    g = empty(); P = [pizza(.27, s) for s in range(n)]; [setattr(p, 'parent', g) for p in P]; st = mat('steel', '#c8d0d8', .25, .9); blt = mat('belt2', '#2f5a6a', .6); box((9, .72, .05), (0, 0, .86), blt); [box((9, .05, .12), (0, y, .85), st, bevel=.01) for y in (-.40, .40)]; [cyl(.04, .82, (x, y, .41), st) for x in np.arange(-4, 4.1, 1.3) for y in (-.3, .3)]; rl = [cyl(.05, .72, (x, 0, .80), st, rot=(pi / 2, 0, 0)) for x in np.arange(-4, 4.1, .4)]
    def go(t, v=.9): [setattr(p, 'location', ((i * gap + t * v) % (n * gap) - n * gap / 2, 0, .89)) for i, p in enumerate(P)]
    return go
def plant():
    sky('#cfe0f0', '#e8eef4', '#ffffff', .5); m, nt, p = new_('tile'); g = nt.nodes.new('ShaderNodeNewGeometry'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (pi / 2, 0, 0); b = nt.nodes.new('ShaderNodeTexBrick'); b.offset = 0; b.inputs['Color1'].default_value = rgb('#dff0e8'); b.inputs['Color2'].default_value = rgb('#d2e8de'); b.inputs['Mortar'].default_value = rgb('#a8c8bc'); b.inputs['Scale'].default_value = 1.0; b.inputs['Brick Width'].default_value = .22; b.inputs['Row Height'].default_value = .22; b.inputs['Mortar Size'].default_value = .006; nt.links.new(g.outputs['Position'], mp.inputs[0]); nt.links.new(mp.outputs[0], b.inputs['Vector']); nt.links.new(b.outputs['Color'], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .25; box((10, .1, 4), (0, 2.0, 2), m); box((10, 8, .1), (0, -1, -.05), checker('pf', '#f4efe2', '#c8503a', 1.8)); box((2.3, .06, .52), (0, 1.92, 2.62), mat('sgr', '#c8281a', .5), bevel=.03); text("FABBRINI'S", .24, (0, 1.87, 2.68), mat('sgw2', '#fff4d8', .5, emit=.4), depth=.01); text('FROZEN PIZZA', .10, (0, 1.87, 2.49), mat('sgw2', '#fff4d8', .5, emit=.4), depth=.006); area((-2, -3, 3.4), (0, 0, 1), 2, 210, '#fff4e4'); area((2.6, -2, 2), (0, 0, 1), 1.2, 50, '#dcebff')
def canmodel(r=.16, h=.30, label='MUSHROOMS', bad=False):
    g = empty(name='can'); st = mat('tin', '#d8dde4', .18, .95); cyl(r, h, (0, 0, h / 2), st, parent=g); [_torus(r, r * .05, (0, 0, z), st, g) for z in (.0 + r * .04, h - r * .04)]; cyl(r * 1.01, h * .80, (0, 0, h / 2), mat('lblg', '#3f8f5a', .5), parent=g); cyl(r * 1.013, h * .34, (0, 0, h * .52), mat('lblc', '#fff4d8', .6), parent=g); text(label, r * .26, (0, -r * 1.03, h * .52), mat('ink', '#2a1c14', .7), parent=g, depth=.002); return g
def shroom(s=1.0, face=True, parent=None):
    """Button mushroom with a face, towards -Y."""
    g = empty(parent=parent, name='shroom'); g.scale = (s,) * 3; lathe([(0, 0), (.05, 0), (.058, .04), (.045, .11), (.05, .16), (0, .16)], mat('shst', '#fff6e4', .6, sss=.2), parent=g); lathe([(0, .285), (.06, .278), (.115, .235), (.135, .175), (.12, .145), (.05, .155), (0, .155)], mat('shcp', '#d8b088', .5, sss=.2, coat=.2, vary=.1), parent=g)
    if face: k = mat('coal', '#15161a', .1, coat=1); [ball((.010, .007, .014), (q * .022, -.050, .085), k, g, seg=14) for q in (1, -1)]; tube([(-.014, -.055, .055), (0, -.058, .048), (.014, -.055, .055)], .0028, k, g); [ball((.008, .004, .005), (q * .036, -.040, .065), mat('gch', '#f2a0a8', .8), g, seg=10) for q in (1, -1)]
    return g
def truck2(col='#e0483a', load=True):
    """Dump truck, nose towards +Y... built nose towards -Y. Returns root, bed pivot."""
    g = empty(name='dump'); r, k, w = mat('dt' + col, col, .25, coat=1), mat('dtk', '#1a1c20', .8), mat('dtw', '#f4f6fa', .4); box((1.9, 1.5, 1.0), (0, -2.3, 1.15), r, parent=g, bevel=.16); box((1.75, 1.15, .85), (0, -2.05, 1.95), r, parent=g, bevel=.14); gl = mat('cgl', '#16242e', .05, coat=1); box((1.45, .05, .5), (0, -2.63, 1.98), gl, parent=g, bevel=.02); box((1.79, .65, .46), (0, -2.05, 2.0), gl, parent=g, bevel=.04); box((2.0, .14, .22), (0, -3.08, .72), w, parent=g, bevel=.04); box((1.0, .05, .40), (0, -3.06, 1.15), mat('grl', '#c8d0d8', .2, .9), parent=g, bevel=.02); [ball((.13, .06, .13), (x, -3.05, 1.15), mat('hl', '#fff4c8', .2, emit=3), g) for x in (-.72, .72)]; box((.9, 5.2, .22), (0, -.2, .72), k, parent=g); [cyl(.46, .32, (x, y, .46), k, parent=g, rot=(0, pi / 2, 0)) for x in (-.85, .85) for y in (-2.25, .6, 1.65)]; [cyl(.20, .34, (x, y, .46), w, parent=g, rot=(0, pi / 2, 0)) for x in (-.85, .85) for y in (-2.25, .6, 1.65)]
    b = empty((0, 2.2, .95), g); box((1.95, 3.7, .10), (0, -1.85, 0), r, parent=b, bevel=.02); [box((.08, 3.7, .85), (x, -1.85, .42), r, parent=b, bevel=.02) for x in (-.95, .95)]; box((1.95, .08, 1.0), (0, -3.68, .5), r, parent=b, bevel=.02); [box((.11, .09, .85), (s * .96, -3.4 + i * .8, .42), w, parent=b) for s in (1, -1) for i in range(5)]; return g, b
def s_works():
    """1973: one small factory, one red truck."""
    sky(*DAY, .95); sun((.8, 0, .6), 5, '#fff0cc', .01); box((120, 80, .1), (0, 20, -.05), mat('grass', '#68b53a', .9, bump=.9, bump_scale=3, vary=.35)); box((120, 7, .12), (0, 2.2, -.04), mat('asph', '#5a5f68', .9, bump=.3, bump_scale=8)); br = mat('bric', '#c8704a', .9, bump=.5, bump_scale=6, vary=.15); box((13, 8, 4.6), (0, 13, 2.3), br); box((13.4, 8.4, .35), (0, 13, 4.7), mat('bwh', '#f8f4ea', .6), bevel=.05); wn = mat('fwin', '#ffe2a0', .3, emit=1.4); [box((1.5, .1, 1.3), (x, 8.98, 2.3), wn) for x in (-5, -2.8, 2.8, 5)]; [box(s, (x + dx, 8.92, 2.3 + dz), mat('bwh', '#f8f4ea', .6)) for x in (-5, -2.8, 2.8, 5) for s, dx, dz in (((.08, .1, 1.3), 0, 0), ((1.5, .1, .08), 0, 0), ((1.7, .1, .1), 0, .7), ((1.7, .1, .1), 0, -.7))]; box((1.7, .1, 2.6), (0, 8.96, 1.3), mat('fdr', '#2f6f5a', .5), bevel=.03); g = empty((0, 8.7, 5.6)); pz = pizza(1.35, 2); pz.parent = g; pz.rotation_euler.x = pi / 2 + .0; pz.rotation_euler = (pi / 2, 0, 0); box((4.6, .15, .85), (0, 8.85, 3.95), mat('sgr', '#c8281a', .5), bevel=.04); text("FABBRINI'S", .56, (0, 8.74, 3.95), mat('sgw2', '#fff4d8', .5, emit=.4), depth=.02); tk, b = truck2(); tk.rotation_euler.z = -pi / 2; T = Copies(tree((0, 0, 0), 6, None, 3, '#4c9434')); [T.add((x, y, 0), x, s) for x, y, s in ((-9.5, 15, 1.0), (10, 16, 1.2), (4, 24, 1.3), (-5, 25, 1.2))]; text('MICHIGAN, 1973', .62, (0, 8.0, 8.0), mat('ttl', '#ffffff', .5, emit=1.0), depth=.05); cam = Cam(27)
    def f(t, D): tk.location = (8.5 - 5.2 * t, 2.2, .03 * abs(math.sin(t * 30))); g.rotation_euler = (0, t * .5, 0); cam.put(lerp((.8, -5.5, 1.9), (.2, -4.6, 2.1), ease(t / D)), (0, 9, 4.0), None, .006, t)
    return f
def s_mario():
    """Mario at the line, tossing mushrooms on."""
    plant(); go = dough_line(); p = mario(); ms = mat('mushs', '#f4e8d4', .6); M = [(ball((.028, .028, .010), (0, 0, -9), ms, seg=12), i / 14, random.Random(i).uniform(-.18, .18)) for i in range(14)]; cn = canmodel(.13, .26); cn.location = (.72, .10, .89); cam = Cam(31)
    def f(t, D):
        go(t); put(p, 0, .78, pi, .05); w = t * 5.2; arm(p, 0, 1.15 + .35 * math.sin(w), -.05, .55); arm(p, 1, 1.1, .1, .5 + .1 * math.sin(w)); p['head'].rotation_euler = (.14 - .1 * math.sin(w * .5), .05 * math.sin(w), .12 * math.sin(t * 2)); blink_p(p, t, (.8, 2.0)); bpy.context.view_layer.update(); h = p['elbows'][0].matrix_world @ Vector((0, 0, -.30))
        for o, q, x in M: u = (t * 1.6 + q) % 1; o.location = (-.22 + x, .42 - .5 * u, 1.55 - .62 * u * u + .12 * u) if u < .97 else (0, 0, -9)
        e = ease(t / D); cam.put(lerp((.6, -2.7, 1.55), (.1, -2.35, 1.6), e), lerp((.1, .6, 1.28), (0, .6, 1.38), e), None, .004, t)
    return f
def s_phone():
    """The phone rings."""
    plant(); r = mat('phr', '#e0322e', .2, coat=1); k = mat('phk', '#1a1c20', .3); g = empty((-.30, .35, .92)); box((1.5, .6, .06), (0, .35, .88), mat('dk', '#a8683a', .4, coat=.3), bevel=.015); blob([((0, 0, .06), (.15, .13, .07)), ((0, .03, .12), (.10, .07, .05))], .012, 4, 'ph').data.materials.append(r); ph = [o for o in bpy.data.objects if o.name.startswith('ph')][-1]; ph.parent = g; dl = cyl(.072, .02, (0, -.09, .11), mat('dial', '#fff4e0', .3, coat=.5), parent=g, rot=(.75, 0, 0)); [cyl(.0105, .006, (.046 * math.cos(a), -.104 + .046 * math.sin(a) * math.cos(.75), .122 + .046 * math.sin(a) * math.sin(.75)), k, parent=g, rot=(.75, 0, 0)) for a in np.arange(.3, 6.0, .6)]; hs = empty((0, .03, .19), g); tube([(-.15, 0, -.025), (-.10, 0, .012), (0, 0, .022), (.10, 0, .012), (.15, 0, -.025)], .022, r, hs); [ball((.042, .042, .026), (x, 0, -.030), r, hs) for x in (-.145, .145)]; p = mario('wow'); ln = mat('ringl', '#ffd23a', .4, emit=3); L = [tube([(.0, 0, .26), (.0, 0, .36)], .008, ln, g) for _ in range(5)]; [setattr(o.rotation_euler, 'y', a) for o, a in zip(L, (-.9, -.45, 0, .45, .9))]; cam = Cam(35, 7)
    def f(t, D):
        on = (t % .62) < .42; s = .012 * math.sin(t * 130) * on; g.location = (-.24 + s, .30, .91); hs.location.z = .19 + .02 * abs(math.sin(t * 60)) * on; hs.rotation_euler.y = .12 * math.sin(t * 90) * on; [setattr(o, 'hide_render', not on or int(t * 16) % 2 == 0) for o in L]; put(p, .22, 1.15, pi + .25, .05); [arm(p, j, .9, .1, .8) for j in (0, 1)]; p['head'].rotation_euler = (.18, 0, .15); k_ = ease((t - .95) / .3); arm(p, 0, lerp(.9, 1.2, k_), -.1, lerp(.8, .3, k_)); blink_p(p, t, (.7,)); cam.put(lerp((-.25, -1.7, 1.42), (-.1, -1.45, 1.40), ease(t / D)), (-.03, .5, 1.22), (-.24, .2, 1.05), .006, t)
    return f
def s_can():
    """One can of mushrooms, suddenly very suspicious."""
    plant(); box((2.2, 1.0, .06), (0, .3, .88), mat('ctop2', '#dfe4ea', .2, .6), bevel=.015); go = None; C_ = [canmodel(.17, .36) for _ in range(5)]; [setattr(c, 'location', (x, y, .91)) for c, x, y in zip(C_, (0, -.48, .48, -.26, .26), (.05, .42, .42, .75, .75))]; gs = soft('#8fe04a', .13, .9); S = [(ball(.06, (0, 0, -9), gs, seg=14), i / 9, i * 2.1) for i in range(9)]; gl = pt((0, -.35, 1.2), 0, '#8fff4a', .1); q = text('?', .30, (0, -.05, 1.55), mat('qm', '#e0322e', .5, emit=.6), depth=.012); p = mario('wow'); cam = Cam(36, 6)
    def f(t, D):
        k = ease((t - .9) / .5); gl.data.energy = 7 * k; C_[0].rotation_euler = (0, .03 * math.sin(t * 30) * k, .15 * math.sin(t * 2)); u = ease((t - 1.5) / .2); q.scale = (max(.001, u * (1 + .2 * math.sin(pi * u))),) * 3; q.rotation_euler = (pi / 2, .15 * math.sin(t * 4), 0)
        for o, a, x in S: v = (t * .45 + a) % 1; o.location = (.16 * math.sin(x + v * 3), .05 + .1 * math.cos(x), 1.28 + .5 * v) if k > .1 else (0, 0, -9); o.scale = (k * (.4 + 1.2 * v) * (1 - v) * 1.3 + .001,) * 3
        put(p, .42 if 0 else -.05, 1.5, pi, .0); p['head'].rotation_euler = (.16, 0, .1 * math.sin(t * 3)); [arm(p, j, 1.55, -.28, 1.75) for j in (0, 1)]; blink_p(p, t, (1.2, 2.2)); e = ease(t / D); cam.put(lerp((.3, -1.95, 1.35), (.0, -1.50, 1.28), e), (0, .2, 1.24), (0, -.1, 1.1), .004, t)
    return f

# ---------- the lab ----------
def lab():
    sky('#cfe0f0', '#e8eef4', '#ffffff', .4); box((8, .1, 4), (0, 1.7, 2), mat('lw', '#8fc8d8', .9)); box((8, 7, .1), (0, -1, -.05), mat('lf', '#c8d4dc', .4)); box((2.8, .9, .07), (0, .2, .88), mat('lbt', '#f4f8fa', .25, coat=.4), bevel=.015); box((2.6, .7, .8), (0, .28, .42), mat('lbb', '#5f8fa8', .5), bevel=.02); sh = mat('lsh', '#f8f4ea', .6); box((2.6, .28, .05), (0, 1.5, 1.95), sh, bevel=.01); cs = ('#ff5a6a', '#ffc22e', '#4fc07a', '#5a9af0', '#b07af0')
    for i in range(6): x = -1.05 + i * .42; c = cs[i % 5]; lathe([(0, 0), (.09, 0), (.095, .02), (.035, .16), (.035, .24), (.045, .25)], glass('fl', '#f4fcff', 1.2), (x, 1.47, 1.98), seg=32); lathe([(0, .008), (.085, .008), (.055, .095), (0, .095)], mat('liq' + c, c, .1, coat=.5, emit=.35), (x, 1.47, 1.98), seg=32)
    return area((-1.6, -2.2, 2.8), (0, 0, 1), 1.4, 120, '#fff4e4'), area((2.0, -1.8, 1.8), (0, 0, 1), 1.0, 40, '#dcebff')
def mouse(col='#f4f2ee', s=1.0):
    """White lab mouse sitting up, facing -Y. Returns root, head, arms, tail."""
    g = empty(name='mouse'); g.scale = (s,) * 3; m = mat('mfur' + col, col, 1, sheen=.9, bump=1, bump_scale=120); pk = mat('mpk', '#f2a8b0', .6, sss=.3); k = mat('coal', '#15161a', .05, coat=1); b = blob([((0, .02, .09), (.085, .085, .095)), ((0, -.005, .17), (.062, .060, .075))], .008, 5, 'mb'); b.data.materials.append(m); b.parent = g; h = empty((0, -.02, .245), g); hb = blob([((0, 0, .01), (.066, .064, .060)), ((0, -.055, -.008), (.036, .042, .032))], .006, 5, 'mh'); hb.data.materials.append(m); hb.parent = h; [(ball((.048, .012, .050), (q * .062, .02, .070), m, h, (0, 0, q * .3)), ball((.036, .010, .038), (q * .062, .012, .070), pk, h, (0, 0, q * .3))) for q in (1, -1)]; [ball((.0135, .010, .017), (q * .034, -.050, .024), k, h) for q in (1, -1)]; [ball((.004, .003, .005), (q * .034 + .004, -.060, .031), mat('spark', '#ffffff', .2, emit=1.2), h, seg=10) for q in (1, -1)]; ball((.010, .009, .008), (0, -.098, -.002), pk, h, seg=14); [tube([(q * .018, -.085, -.010), (q * .06, -.090, -.005 + .016 * i), (q * .095, -.075, -.01 + .03 * i)], .0009, mat('wh', '#ffffff', .5), h) for q in (1, -1) for i in (-1, 0, 1)]; A = []
    for q in (1, -1): a = empty((q * .048, -.035, .175), g); tube([(0, 0, 0), (q * .006, -.03, -.03), (-q * .006, -.060, -.025)], .012, m, a, [1.1, 1, .8]); ball(.010, (-q * .008, -.066, -.024), pk, a, seg=12); A.append(a)
    [ball((.024, .045, .014), (q * .045, -.055, .012), pk, g, seg=16) for q in (1, -1)]; tl = tube([(0, .09, .03), (.08, .13, .015), (.17, .08, .015), (.24, .12, .03), (.28, .08, .07)], .009, pk, g, [1.2, 1, .9, .7, .4]); return dict(root=g, head=h, arms=A)
def slice_(r=.34):
    """One wedge of pizza, tip towards -Y."""
    g = empty(name='slice'); a0, a1 = -pi / 2 - .36, -pi / 2 + .36; n = 12
    def wedge(r0, r1, z0, z1, m, a=(a0, a1)):
        V = [(r0 * math.cos(q), r0 * math.sin(q), z) for z in (z0, z1) for q in np.linspace(*a, n)] + [(r1 * math.cos(q), r1 * math.sin(q), z) for z in (z0, z1) for q in np.linspace(*a, n)]; F = []
        for i in range(n - 1): F += [(i, i + 1, 2 * n + i + 1, 2 * n + i), (n + i, 3 * n + i, 3 * n + i + 1, n + i + 1), (2 * n + i, 2 * n + i + 1, 3 * n + i + 1, 3 * n + i), (i, n + i, n + i + 1, i + 1)]
        F += [(0, 2 * n, 3 * n, n), (n - 1, 2 * n - 1, 4 * n - 1, 3 * n - 1)]; me = bpy.data.meshes.new('wd'); me.from_pydata(V, [], F); me.materials.append(m); o = bpy.data.objects.new('wd', me); bpy.context.collection.objects.link(o); o.parent = g; return o
    cr = mat('crust', '#e8a850', .8, bump=.6, bump_scale=25, vary=.2); wedge(.01, r, 0, .022, cr); wedge(.015, r * .9, .022, .030, mat('sauce', '#c8281a', .4, coat=.3)); wedge(.02, r * .87, .030, .040, mat('cheese', '#ffcf5a', .35, coat=.3, sss=.15, bump=.5, bump_scale=14, vary=.1)); tube([(r * math.cos(q), r * math.sin(q), .025) for q in np.linspace(a0, a1, 8)], .026, cr, g); pp = mat('pepp', '#b8281e', .35, coat=.4); [cyl(.040, .008, (x, y, .044), pp, parent=g) for x, y in ((-.03, -.24), (.05, -.18))]; ms = mat('mushs', '#f4e8d4', .6); [ball((.028, .018, .007), (x, y, .046), ms, g, seg=14) for x, y in ((.0, -.12), (.055, -.27))]; [setattr(c, 'location', c.location + Vector((0, r * .5, 0))) for c in g.children]; return g
def labcoat(p): w = mat('labw', '#ffffff', .85, sheen=.3); b = blob([((s * .10, .0, z), (.095, .13, .12)) for s in (1, -1) for z in (-.22, -.1, .02, .14, .26, .36, .44)] + [((0, -.03, z), (.18, .105, .14)) for z in (-.15, .0, .15, .3, .42)], .014, 5, 'coat'); b.data.materials.append(w); b.parent = p['body']; p['shirt'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = rgb('#ffffff'); return p
def sci(face='happy'): p = person(face=face, skin='#8a5636', hair='#1a1210', shirt='#ffffff', pants='#3a4a66', shoes='#2a2018', style='bun', glasses=True); lids(p); stand(p); return labcoat(p)
def s_mice():
    """Two mice meet a slice."""
    lab(); a, b = mouse('#f4f2ee', 1.5), mouse('#c8b8a8', 1.35); s = slice_(.42); s.location = (0, -.02, .93); s.rotation_euler = (0, 0, 0); p = sci(); cam = Cam(38, 6)
    def f(t, D):
        k = ease(t / .6); a['root'].location = (-.30 - .25 * (1 - k), -.02, .915); b['root'].location = (.30 + .25 * (1 - k), -.02, .915); a['root'].rotation_euler.z = .55; b['root'].rotation_euler.z = -.55; n = .10 * math.sin(t * 22); a['head'].rotation_euler = (.20 + n * .5, 0, .2 * math.sin(t * 2)); b['head'].rotation_euler = (.15 - n * .5, 0, -.2 * math.sin(t * 2.4)); [setattr(x, 'rotation_euler', (.35 * math.sin(t * 18 + i), 0, 0)) for m in (a, b) for i, x in enumerate(m['arms'])]; j = ease((t - 1.3) / .2) * (1 - ease((t - 1.6) / .2)); a['root'].location.z += .06 * j; b['root'].location.z += .06 * ease((t - 1.5) / .2) * (1 - ease((t - 1.8) / .2)); put(p, .12, 1.0, pi, -.02); arm(p, 0, .9, .1, 1.2); arm(p, 1, .9, .1, 1.2); p['head'].rotation_euler = (.25, 0, 0); blink_p(p, t, (1.1,)); e = ease(t / D); cam.put(lerp((.15, -1.75, 1.42), (.0, -1.45, 1.35), e), (0, .1, 1.16), (0, -.05, 1.1), .003, t)
    return f
def s_blind():
    """A blind comes down. The lights go low. Nobody says anything."""
    l1, l2 = lab(); fr = mat('blf', '#c8d0d8', .3, .8); bl = mat('blnd', '#3a5f8a', .8); [box((.05, .05, .36), (x, -.30, 1.06), fr) for x in (-.62, .62)]; box((1.3, .08, .07), (0, -.30, 1.25), fr, bevel=.02); pv = empty((0, -.30, 1.23)); [box((1.2, .012, .090), (0, 0, -.04 - i * .080), bl, (.25, 0, 0), pv, .004) for i in range(4)]; p, m = sci('sad'), mario('sad'); s = slice_(.42); s.location = (0, .05, .93); cam = Cam(33)
    def f(t, D):
        k = ease(t / .45); pv.scale = (1, 1, max(.04, k)); q = 1 - .72 * ease((t - .35) / .3); l1.data.energy = 120 * q; l2.data.energy = 40 * q; put(p, -.48, 1.0, pi - .3); put(m, .50, 1.05, pi + .3); [x['head'].__setattr__('rotation_euler', (.12 + .28 * ease((t - .5) / .3), 0, 0)) for x in (p, m)]; [arm(x, j, .62, .0, 1.15, .75) for x in (p, m) for j in (0, 1)]; cam.put(lerp((0, -2.3, 1.5), (0, -2.5, 1.5), t / D), (0, .3, 1.38), None, .003, t)
    return f
def s_recall():
    """Every pizza comes home: boxes pour back from all over the map into one pile."""
    plant(); p = mario('sad'); R = random.Random(4); bx = empty(); bm, bw, br_ = mat('pbx', '#f4ead4', .7), mat('pbx2', '#c8281a', .6), None; box((.56, .56, .06), (0, 0, 0), bm, parent=bx, bevel=.006); cyl(.20, .005, (0, 0, .032), bw, parent=bx); cyl(.15, .006, (0, 0, .033), mat('pbx3', '#ffcf5a', .6), parent=bx); box((.57, .02, .04), (0, -.275, 0), bw, parent=bx); P = Copies(bx); I = []
    for i in range(150): c = i % 10; x = (-1.5 + .62 * (c % 3) - .1) if c < 5 else (.42 + .62 * (c % 3)); y = .55 + .62 * (c // 5 * 0 + (c % 2)); I.append((P.add((0, 0, -9), 0), x + R.uniform(-.03, .03), y + R.uniform(-.03, .03), .06 + .064 * (i // 10), .02 + 2.3 * i / 150, R.choice((-1, 1)), R.uniform(0, .15)))
    h = empty(); tube([(0, 0, -.09), (.03, 0, 0), (0, 0, .09)], .018, mat('phr', '#e0322e', .2, coat=1), h); cam = Cam(28)
    def f(t, D):
        for e, x, y, z, t0, s, r in I: u = min(1, (t - t0) / .5); e.location = (x + s * 3.4 * (1 - u), y - 1.0 * (1 - u), z + 2.6 * (1 - u) * (1 + u) * .8) if u > 0 else (0, 0, -9); e.rotation_euler = (2.5 * (1 - u), 2 * s * (1 - u), r)
        put(p, -.02, -.35, pi); arm(p, 0, 1.9, .05, 1.55, .2); arm(p, 1, .5 + .3 * math.sin(t * 6), .35, .9); p['head'].rotation_euler = (.05, .12, .3 * math.sin(t * 2.6)); bpy.context.view_layer.update(); h.location = p['elbows'][0].matrix_world @ Vector((0, 0, -.28)); h.rotation_euler = (.2, 0, .2); blink_p(p, t, (.7, 1.8, 2.7)); e = ease(t / D); cam.put(lerp((.0, -3.2, 1.45), (0, -3.9, 1.6), e), (0, .2, 1.18), None, .005, t)
    return f
def s_bye():
    """Black suit, hat on heart, a line of trucks behind."""
    farm(None); p = mario('sad', True); H = brim(p, '#1a1c22', '#c0302a', .24); H.parent = None; T = [truck2(c) for c in ('#e0483a', '#3f7fc0', '#e0a02a')]; P = [pizza(.3, i) for i in range(2)]; C_ = [Copies(x) for x in P]; R = random.Random(3); [C_[i % 2].add((R.uniform(-.7, .7), -3.3 + 3.0 * R.random(), .15 + .9 * R.random()), R.uniform(0, 6), 1, b) for g, b in T for i in range(40)]; cam = Cam(29)
    def f(t, D):
        put(p, -.15, -.6, pi); arm(p, 0, .62, .0, 1.15, .75); arm(p, 1, .1, .1, .2); H.location = (-.13, -.90, 1.02); H.rotation_euler = (pi / 2 - .2, 0, .1); H.scale = (.85,) * 3; k = ease((t - .7) / .5); p['head'].rotation_euler = (.28 * k, 0, 0); blink_p(p, t, (.5, 1.5, 2.1))
        for i, (g, b) in enumerate(T): g.location = (2.4 + i * 3.4 - 1.4 * t + 1.2, 12.0 + 1.2 * i, .03 * abs(math.sin(t * 24 + i))); g.rotation_euler.z = -pi / 2
        e = ease(t / D); cam.put(lerp((.15, -3.2, 1.5), (.3, -3.7, 1.6), e), lerp((.0, 0, 1.38), (.15, 2, 1.45), e), None, .005, t)
    return f
def s_tip():
    """The bed goes up and the pizzas go down."""
    P = farm(-.95, 300); g, b = truck2(); g.location = (.2, 10.9, 0); g.rotation_euler.z = pi; go = crowd(folks(lambda p, i: [arm(p, j, .62, .0, 1.15, .75) for j in (0, 1)], 'sad', range(3)), [q for q in RING if q[1] < 8.5]); R = random.Random(7); N = 260; I = [(P[i % 4].add((0, 0, -9)), R.uniform(-.75, .75), R.random(), .25 + 1.9 * i / N, R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(-.95, -.45), R.uniform(2.6, 7.6), R.uniform(0, 6)) for i in range(N)]; cam = Cam(28)
    def f(t, D):
        a = .95 * ease(t / 1.1); b.rotation_euler.x = -a; bpy.context.view_layer.update(); M = b.matrix_world
        for e, x, d, t0, rx, ry, zl, yl, r in I:
            u = t - t0
            if u < 0: s = -3.3 * (.1 + .9 * d); e.location = M @ Vector((x, s * .95, .15 + .6 * ((d * 7.3) % 1))); e.rotation_euler = (-a * 0 + a, 0, r)
            else:
                lip = M @ Vector((x, .1, .15)); v = 1.9 + .8 * ((d * 5.1) % 1); y = lip.y - v * u * 1.35; z = lip.z - .4 * u - 4.9 * u * u; x2 = lip.x + rx * .9 * u
                if z < zl: uf = (-.4 + math.sqrt(.16 + 19.6 * max(0, lip.z - zl))) / 9.8; y = lip.y - v * uf * 1.35 - .25 * min(1, (u - uf) * 3); x2 = lip.x + rx * .9 * uf + rx * .4 * min(1, (u - uf) * 3); z = zl; q = min(1, (u - uf) * 5); e.rotation_euler = (lerp(rx * 4 * uf, rx * .3, q), lerp(ry * 5 * uf, ry * .3, q), r)
                else: e.rotation_euler = (rx * 4 * u, ry * 5 * u, r)
                e.location = (x2, y, z)
        e_ = ease(t / D); cam.put(lerp((-2.9, -2.6, 3.0), (-2.2, -2.0, 2.4), e_), lerp((.2, 8, 1.3), (.1, 6.5, .4), e_), None, .015, t * 3)
    return f
def carn(col, s=1.0):
    """Carnation on a stem."""
    g = empty(name='carn'); R = random.Random(3); m = mat('petal' + col, col, .7, sheen=.5, sss=.2); vs, fs = [], []
    for i in range(70):
        a, b = R.uniform(0, 6.28), R.uniform(.1, 1.5); d = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))); c = d * .055; t1 = d.cross(Vector((0, 0, 1))).normalized(); t2 = d.cross(t1); n = len(vs); w = .034; vs += [tuple(c * .3), tuple(c + t1 * w + t2 * w * R.uniform(-.5, .5)), tuple(c * 1.25 + t2 * w * .4), tuple(c - t1 * w + t2 * w * R.uniform(-.5, .5))]; fs.append((n, n + 1, n + 2, n + 3))
    me = bpy.data.meshes.new('pet'); me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new('pet', me); bpy.context.collection.objects.link(o); o.parent = g; ball((.02, .02, .03), (0, 0, -.01), mat('sepal', '#4f8f3a', .7), g, seg=14); tube([(0, 0, 0), (.005, 0, -.14), (0, .01, -.30)], .006, mat('sepal', '#4f8f3a', .7), g); [ball((.045, .010, .004), (q * .04, 0, -.13 - .05 * (q > 0)), mat('sepal', '#4f8f3a', .7), g, (0, -q * .5, 0), 12) for q in (1, -1)]; g.scale = (s,) * 3; return g
def bouquet(n=12):
    g = empty(name='bouq'); R = random.Random(2); A = [Copies(carn(c, 1.35)) for c in ('#e0202a', '#ffffff')]
    for i in range(n): a = i * 2.4; r = .14 * math.sqrt(i / n); e = A[i % 2].add((r * math.cos(a), r * math.sin(a), .22 - .5 * r), 0, 1, g); e.rotation_euler = (-r * 2.2 * math.sin(a), r * 2.2 * math.cos(a), 0)
    lathe([(.025, -.22), (.05, -.10), (.13, .08), (.155, .12)], mat('wrap', '#fff4e0', .7, sheen=.2), parent=g); return g
def s_flowers():
    """He kneels and lays them down."""
    farm(-.25); p = mario('sad', True); q = bouquet(); R = random.Random(3); A = [Copies(carn(c, 1.35)) for c in ('#e0202a', '#ffffff')]; 
    for i in range(46): e = A[i % 2].add((R.uniform(-2.6, 2.6), R.uniform(1.5, 4), .05), 0, 1); e.rotation_euler = (1.35, 0, R.uniform(0, 6))
    go = crowd(folks(lambda p, i: None, 'sad', range(3)), RING[:20]); cam = Cam(31)
    def f(t, D): k = ease(t / .9); put(p, -.35, .95, -.35, lerp(-.02, -.30, k)); p['body'].rotation_euler.x = -.30 - .35 * k; [setattr(p['legs'][j], 'rotation_euler', ((1.45, .2)[j] * k, 0, 0)) for j in (0, 1)]; [setattr(p['knees'][j], 'rotation_euler', ((-1.5, -1.3)[j] * k, 0, 0)) for j in (0, 1)]; [arm(p, j, 1.75, -.14, .15) for j in (0, 1)]; bpy.context.view_layer.update(); h = [p['elbows'][j].matrix_world @ Vector((0, 0, -.29)) for j in (0, 1)]; q.location = (h[0] + h[1]) / 2 + Vector((.04, .05, .02)); q.rotation_euler = (-1.1, 0, -.35); cam.put(lerp((1.55, -1.3, 1.75), (1.35, -.9, 1.45), k), (-.05, 1.5, .55), None, .005, t)
    return f
def s_redwhite():
    """Red for the sauce. White for the cheese."""
    farm(-.25); g = empty((0, 1.9, .30)); g.rotation_euler.x = .95; z = pizza(.62, 1); z.parent = g; R = random.Random(5); A = [Copies(carn(c, 1.5)) for c in ('#e0202a', '#ffffff')]; F = []
    for c in (0, 1):
        for i in range(15): a = 2 * pi * (i + .5 * c) / 15; r = .80 + .17 * c; e = A[c].add((r * math.cos(a), r * math.sin(a), .10), 0, .01, g); F.append((e, (.25 if c == 0 else 1.35) + .045 * i))
    cam = Cam(37)
    def f(t, D): [setattr(e, 'scale', (max(.001, k * (1 + .3 * math.sin(pi * k))),) * 3) for e, t0 in F for k in [ease((t - t0) / .16)]]; z.rotation_euler.z = .12 * t; e = ease(t / D); cam.put(lerp((.15, -2.1, 2.05), (.0, -1.7, 1.95), e), (0, 1.9, .42), None, .003, t)
    return f
def s_lunch():
    """Lunch is served. It is pizza."""
    farm(-.25); p = mario('happy', True); chef(p)['root']; tr = empty(); cyl(.36, .015, (0, 0, 0), mat('tray', '#d8dde4', .15, .95), parent=tr); pz = pizza(.32, 2); pz.parent = tr; pz.location.z = .012; sl = []; P = []
    for i in (0, 4, 3): q = person(face='happy', **CAST[i]); lids(q); stand(q); P.append(q); s = slice_(.34); sl.append(s)
    go = crowd(folks(lambda p, i: (arm(p, 0, 1.35, .0, .9), arm(p, 1, .1, .1, .2)), 'happy', range(3)), RING[3:20] + RING[20:]); cam = Cam(28); X = [(.62, -.35, pi - .5), (-.85, .25, pi + .6), (1.05, .55, pi - .7)]
    def f(t, D):
        go(t, .4); put(p, -.15, -.15, pi); hold(p, 0, tr, 1.15, .42, -.15, .2, 0, .12, -.30); arm(p, 1, 1.15, -.1, .42, .2); p['head'].rotation_euler = (.0, .06 * math.sin(t * 4), .15 * math.sin(t * 3)); blink_p(p, t, (.7, 1.9)); tr.scale = (1.1,) * 3
        for i, (q, (x, y, a), s) in enumerate(zip(P, X, sl)): put(q, x, y, a); b = .5 + .5 * math.sin(t * 5 + i * 2); hold(q, 0 if i != 0 else 1, s, 1.0 + .30 * b, 1.0 + .35 * b, .0, .25, .25, .08, -.30); s.scale = (.95,) * 3; s.rotation_euler.z = 0; q['head'].rotation_euler = (.06 * math.sin(t * 9 + i), 0, .1); blink_p(q, t, (.5 + .4 * i, 2.0))
        e = ease(t / D); cam.put(lerp((.05, -2.7, 1.55), (.05, -3.5, 1.7), e), lerp((0, 0, 1.28), (0, 1, 1.22), e), None, .005, t)
    return f
def stamp(word, col):
    g = empty(name='stamp'); box((.20 + .145 * len(word), .006, .36), (0, .012, 0), mat('stbg', '#ffffff', .7, emit=.2), parent=g, bevel=.004); m = mat('stm' + col, col, .6, emit=.25); w = .20 + .145 * len(word); [box((w, .012, .03), (0, 0, z), m, parent=g, bevel=.008) for z in (.17, -.17)]; [box((.03, .012, .37), (x, 0, 0), m, parent=g, bevel=.008) for x in (-w / 2, w / 2)]; text(word, .27, (0, -.008, 0), m, parent=g, depth=.010); return g
def s_fine():
    """The mushrooms: cleared of all charges."""
    lab(); c = canmodel(.24, .46); c.location = (0, .05, .915); S = [shroom(1.0 + .1 * (i % 2)) for i in range(5)]; st = stamp('SAFE', '#1f9a4a'); cols = ('#ff5a5a', '#ffd23a', '#5ac8ff', '#7ae05a'); R = random.Random(3); CF = [(box((.03, .003, .02), (0, 0, -9), mat('cf%d' % (i % 4), cols[i % 4], .6)), R.uniform(-1, 1), R.uniform(.5, 1), R.uniform(0, 6)) for i in range(60)]; p = sci('happy'); cam = Cam(36)
    def f(t, D):
        for i, s in enumerate(S): a = ease((t - .55 - .1 * i) / .25); j = abs(math.sin(t * 7 + i * 1.1)) * (t > 1.0); s.location = ((i - 2) * .30, -.12 + .10 * abs(i - 2) * 0 - (.0 if i != 2 else .16), .92 + .10 * j - .0) if i != 9 else 0; s.scale = (max(.001, a * 1.15),) * 3; s.rotation_euler = (0, .18 * math.sin(t * 7 + i), 0)
        k = ease((t - 1.15) / .12); st.location = (.33, -.34, 1.27); st.scale = (lerp(2.4, .62, k),) * 3 if t > 1.15 else (.001,) * 3; st.rotation_euler = (0, -.14, 0)
        for o, x, v, r in CF: u = t - 1.25; o.location = (x * (.2 + 1.5 * min(1, u * 1.2)), .1, 1.2 + 2.2 * v * u - 2.2 * u * u) if u > 0 else (0, 0, -9); o.rotation_euler = (t * 6 + r, t * 5, r)
        put(p, .0, 1.05, pi); u = ease((t - 1.3) / .25); [arm(p, j, lerp(.6, 2.7, u), -.45 * u, .25) for j in (0, 1)]; blink_p(p, t, (.8, 1.9)); e = ease(t / D); cam.put(lerp((.1, -1.9, 1.35), (.0, -2.15, 1.4), e), (0, .1, 1.24), None, .003 + .02 * math.exp(-max(0, t - 1.25) * 7) * (t > 1.25), t * 5)
    return f
def s_else_():
    """Report: it was something else entirely. Shrug."""
    lab(); p, m = sci('wow'), mario('wow'); cb = empty(); box((.34, .02, .46), (0, 0, 0), mat('clip', '#a8683a', .6), parent=cb, bevel=.01); box((.30, .006, .40), (0, -.012, -.01), mat('paper', '#ffffff', .8), parent=cb); box((.12, .03, .04), (0, -.015, .21), mat('tin', '#d8dde4', .18, .95), parent=cb, bevel=.008); ik = mat('ink', '#2a2a2e', .8); text('CAUSE:', .055, (0, -.018, .12), ik, parent=cb, depth=.001); text('NOT', .085, (0, -.018, .03), mat('redk', '#d0202a', .6), parent=cb, depth=.001); text('PIZZA', .085, (0, -.018, -.07), mat('redk', '#d0202a', .6), parent=cb, depth=.001); cam = Cam(31)
    def f(t, D):
        put(p, -.36, .05 - .75, pi + .15); put(m, .42, -.62, pi - .2); k = ease((t - .2) / .3); arm(p, 0, .7 + .45 * k, -.35, .95, .1); arm(p, 1, .9, -.05, .9, .3); bpy.context.view_layer.update(); cb.location = (-.33 + .02 * math.sin(t * 2), -1.08, lerp(.85, 1.10, k)); cb.rotation_euler = (-.12, .03 * math.sin(t * 3), .05); u = ease((t - 1.5) / .25); [arm(m, j, .55 * u + .1, .52 * u + .08, 1.4 * u + .2, -.5 * u) for j in (0, 1)]; m['head'].rotation_euler = (-.05, .20 * u, -.35 * (1 - u) + .1 * math.sin(t * 3)); p['head'].rotation_euler = (.06, 0, .30 * ease((t - 1.3) / .3)); blink_p(p, t, (.9, 2.3)); blink_p(m, t, (.6, 1.4, 2.6)); e = ease(t / D); cam.put(lerp((-.1, -2.9, 1.45), (.0, -3.3, 1.5), e), lerp((-.1, -.4, 1.25), (.02, -.4, 1.22), e), None, .004, t)
    return f
def s_party():
    """A good party, all things considered."""
    farm(-.25); cheer = lambda p, i: ([arm(p, j, 2.6, (-.4, -.55)[j], .25) for j in (0, 1)]); go = crowd(folks(cheer, 'happy', range(5)), RING + [(-2.6, 9.6), (2.2, 9.7)]); p, g = mario('happy', True), governor('happy'); B = []; cols = ('#ff5a5a', '#ffd23a', '#5ac8ff', '#7ae05a', '#ff8ae0'); R = random.Random(4)
    for i in range(16): b = empty(); ball((.26, .26, .32), (0, 0, 0), mat('bal%d' % (i % 5), cols[i % 5], .15, coat=1, sss=.2), b, seg=28); tube([(0, 0, -.32), (.02, 0, -.7), (-.02, 0, -1.2)], .005, mat('strg', '#ffffff', .6), b); B.append((b, R.uniform(-5, 5), R.uniform(2, 9), R.uniform(2.0, 3.6), R.uniform(0, 6)))
    L = [((-4.6 + i * .77), i) for i in range(13)]; [_ for _ in [tube([(x0, 1.1, 3.1 - .0), (x0 + 2.5, 1.1, 2.75), (x0 + 5, 1.1, 3.1)], .010, mat('strg', '#ffffff', .6)) for x0 in (-5, 0)]]; fl = []
    for i in range(20): x = -4.75 + i * .5; u = ((x + 5) % 5) / 5; me = bpy.data.meshes.new('bn'); me.from_pydata([(-.17, 0, 0), (.17, 0, 0), (0, 0, -.34)], [], [(0, 1, 2)]); me.materials.append(mat('bnt%d' % (i % 5), cols[i % 5], .7)); o = bpy.data.objects.new('bn', me); bpy.context.collection.objects.link(o); o.location = (x, 1.1, 3.1 - 1.4 * u * (1 - u)); fl.append(o)
    CF = [(box((.05, .003, .03), (0, 0, -9), mat('cf%d' % (i % 5), cols[i % 5], .6)), R.uniform(-3, 3), R.uniform(-1, 5), R.random(), R.uniform(0, 6)) for i in range(90)]; cam = Cam(27)
    def f(t, D):
        go(t); [(setattr(b, 'location', (x + .1 * math.sin(t * 1.5 + q), y, z + .25 * t + .05 * math.sin(t * 2 + q))), setattr(b, 'rotation_euler', (0, .1 * math.sin(t * 1.5 + q), 0))) for b, x, y, z, q in B]; [setattr(o.rotation_euler, 'x', .3 * math.sin(t * 5 + i)) for i, o in enumerate(fl)]; w = t * 7
        for i, (q, x) in enumerate(((p, -.42), (g, .42))): s = math.sin(w + i * pi); put(q, x, -.1, pi + .25 * s, .07 * abs(math.sin(w + i))); [arm(q, j, 1.9 + .5 * math.sin(w + j * pi + i), -.55, .5) for j in (0, 1)]; [setattr(q['legs'][j], 'rotation_euler', (.30 * max(0, math.sin(w + j * pi)), 0, 0)) for j in (0, 1)]; [setattr(q['knees'][j], 'rotation_euler', (-.55 * max(0, math.sin(w + j * pi)), 0, 0)) for j in (0, 1)]; q['head'].rotation_euler = (0, .15 * s, 0); blink_p(q, t, (.9 + .3 * i, 2.4))
        for o, x, y, q, r in CF: v = (t * .3 + q) % 1; o.location = (x + .2 * math.sin(t * 3 + r), y, 4.2 * (1 - v)); o.rotation_euler = (t * 5 + r, t * 4, r)
        e = ease(t / D); cam.put(lerp((.0, -2.9, 1.5), (.0, -4.3, 2.3), e), lerp((0, 0, 1.3), (0, 2, 1.45), e), None, .006, t)
    return f
def s_cta():
    """Mushrooms, unharmed."""
    plant(); go = dough_line(12, .80); [setattr(o, 'hide_render', False) for o in []]; S = [shroom(1.0, True) for _ in range(5)]; c = canmodel(.21, .40); [s.__setattr__('scale', (1.5,) * 3) for s in S]; big = shroom(1.0); g = empty(); sh = mat('shd', '#101216', .05, coat=1); gs = empty((0, -.058, .088), big); [ball((.021, .007, .016), (q * .025, 0, 0), sh, gs) for q in (1, -1)]; box((.02, .005, .005), (0, -.002, .004), sh, parent=gs); cam = Cam(36)
    def f(t, D):
        go(t, .0 + .25); c.location = (.40, .12, .90); z0 = .955; w = t * 6.5; big.location = (0, -.20, z0 + .03 * abs(math.sin(w))); big.scale = (2.1,) * 3; big.rotation_euler = (0, .12 * math.sin(w), 0); k = ease((t - 1.5) / .25); gs.location.z = lerp(.30, .088, k); gs.scale = (1,) * 3 if t > 1.3 else (.001,) * 3
        for i, s in enumerate(S): x = (-.62, -.36, .30, .60, -.10)[i]; y = (.05, .12, -.05, .02, .30)[i]; s.location = (x, y, z0 + .06 * abs(math.sin(w + i * .9))) if i != 2 else (.40, .12, 1.20 + .07 * max(0, math.sin(w * .5))); s.rotation_euler = (0, .2 * math.sin(w + i), 0)
        e = ease(t / D); cam.put(lerp((.12, -1.75, 1.38), (.0, -2.1, 1.45), e), (0, .0, 1.24), None, .003, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
