"""Episode: This Tree Owns Itself.  Usage: python oak.py SHOT OUT_DIR [first] [last] [step] [--draft]
The oak stands at the origin with its face towards -Y. People face +Y. One street corner in 1832, 1942, 1946 and today."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
FPS = 24
SHOTS = {'sign': 1.8, 'wink': 1.05, 'town': 3.3, 'past': 2.4, 'worry': 2.3, 'old': 3.55, 'deed': 2.6, 'itself': 1.05, 'ring': 2.55, 'judge': 1.7, 'court': 1.95, 'papers': 1.85, 'along': 2.0, 'sway': 1.5, 'fall': 2.05, 'empty': 1.45, 'acorn': 2.85, 'plant': 2.95, 'kid': 2.0, 'grow': 2.55, 'cta': 4.5}
FAST = {'sway', 'fall', 'papers', 'judge', 'along', 'grow'}
# ---------- the oak ----------
def leafmat(name, a, b):
    m, nt, p = new_(name); oi = nt.nodes.new('ShaderNodeNewGeometry'); r = nt.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].color = rgb(a); e[1].color = rgb(b); nt.links.new(oi.outputs['Random Per Island'], r.inputs[0]); nt.links.new(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .6; p.inputs['Subsurface Weight'].default_value = .0; return m
def leaves(cl, n, size, m, parent, seed=1):
    """n little leaf diamonds on the outside of the (centre, radius) clusters, one mesh."""
    R = np.random.default_rng(seed); w = np.array([r * r for _, r in cl]); k = R.choice(len(cl), n, p=w / w.sum()); C = np.array([c for c, _ in cl])[k]; rr = np.array([r for _, r in cl])[k][:, None]; d = R.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); P = C + d * rr * R.uniform(.92, 1.14, (n, 1)); t = np.cross(d, R.normal(size=(n, 3))); t /= np.linalg.norm(t, axis=1, keepdims=True); u = np.cross(d, t) + d * R.uniform(-.3, .9, (n, 1)); s = size * R.uniform(.6, 1.3, (n, 1)); V = np.stack([P - u * s, P + t * s * .55, P + u * s, P - t * s * .55], 1).reshape(-1, 3); me = bpy.data.meshes.new('leaves'); me.from_pydata(V.tolist(), [], [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)]); me.materials.append(m); o = bpy.data.objects.new('leaves', me); bpy.context.collection.objects.link(o); o.parent = parent; return o
class Oak:
    """About 8 tall at size 1. arms: two branch pivots. mood(): happy, sad, o. Young trees use big=False (thin trunk, same face)."""
    def __init__(s, size=1.0, cols=('#3f8a2c', '#86c440'), young=False, n=15000):
        s.root = empty(name='oak'); s.root.scale = (size,) * 3; s.t = empty(parent=s.root, name='lean'); B = mat('bark', '#8a6240', .95, bump=1, bump_scale=7, vary=.45); k = .62 if young else 1; R = random.Random(3)
        o = blob([((0, 0, .5 + i * .42), (.62 * k * (1.22 - .08 * i), .58 * k * (1.22 - .08 * i), .5)) for i in range(8)] + [((.85 * k * math.cos(a), .85 * k * math.sin(a), .12), (.38 * k, .34 * k, .22)) for a in (.2, 1.3, 2.4, 3.5, 4.4, 5.4)] + [((.55 * k * math.cos(a), .55 * k * math.sin(a), .34), (.34 * k, .32 * k, .36)) for a in (.2, 1.3, 2.4, 3.5, 4.4, 5.4)], .08, 4, 'trunk'); o.data.materials.append(B); o.parent = s.t
        for a, h, l in ((.4, 3.3, 2.1), (2.6, 3.4, 2.1), (1.5, 3.5, 1.7), (4.0, 3.6, 1.3), (5.5, 3.7, 1.4)): tube([(0, 0, h - .5), (.45 * l * math.cos(a), .45 * l * math.sin(a), h + .35 * l), (l * math.cos(a), l * math.sin(a), h + .75 * l)], .26 * k, B, s.t, [1.2, .8, .4])
        cl = [((0, 0, 6.2), 1.75), ((1.7, .2, 5.3), 1.35), ((-1.7, .2, 5.3), 1.35), ((.9, .3, 6.9), 1.2), ((-.9, .3, 6.9), 1.2), ((0, 1.5, 5.6), 1.4), ((2.5, .4, 4.7), .95), ((-2.5, .4, 4.7), .95), ((.9, -.9, 5.6), 1.1), ((-.9, -.9, 5.6), 1.1), ((0, .2, 7.6), .95), ((1.6, 1.3, 6.0), 1.1), ((-1.6, 1.3, 6.0), 1.1)]; s.crown = empty(parent=s.t); IN = mat('leafin', cols[0], .9, vary=.3, bump_scale=2); [ball(r * .93, c, IN, s.crown, seg=24) for c, r in cl]; LM = leafmat('leafc', *cols); leaves(cl, n, .15, LM, s.crown)
        s.arms = []
        for q in (1, -1): a = empty((q * .50 * k, -.12, 2.9), s.t, 'oarm'); ball(.15 * k * 1.25 + .05, (0, 0, 0), B, a, seg=24); tube([(0, 0, 0), (q * .50, -.05, -.02), (q * 1.0, -.12, .16)], .15 * k + .03, B, a, [1.25, .85, .6]); h = empty((q * 1.0, -.12, .16), a); [tube([(0, 0, 0), (q * .15, -.03, z), (q * .28, -.06, z * 1.9)], .05, B, h, [1, .8, .4]) for z in (-.08, .05, .17)]; leaves([((q * .25, .02, .12), .22)], 130, .11, LM, h, 5 + q); a['h'] = 1; s.arms.append((a, h))
        y = -.66 * k - .02; s.f = empty((0, y, 2.15), s.t); W = mat('oew', '#fffdf2', .15, coat=1); K = mat('oek', '#1c120a', .06, coat=1); SP = mat('osp', '#ffffff', .2, emit=5); D = mat('omo', '#3a1d10', .8); BR = mat('obr', '#5f4026', .95, bump=1, bump_scale=9); s.eyes, s.lids, s.br = [], [], []
        for q in (1, -1):
            e = empty((q * .24 * (k + .15), .0, .22), s.f); ball((.175, .11, .20), (0, 0, 0), W, e, seg=36); p = empty(parent=e); ball((.095, .045, .115), (0, -.085, 0), K, p, seg=28); ball((.028, .014, .034), (.03, -.128, .042), SP, p, seg=12); s.eyes.append(p); l = ball((.19, .125, .215), (0, 0, 0), B, e, seg=28); l.hide_render = True; s.lids.append(l); b = tube([(q * -.17, -.08, 0), (0, -.14, .05), (q * .19, -.06, -.02)], .05, BR, e, [.7, 1.1, .6]); b.location.z = .26; s.br.append((b, q))
        ball((.13, .16, .11), (0, -.06, .0), B, s.f, seg=24); s.m = {}; w = .22
        s.m['happy'] = [tube([(-w, .02, -.20), (-w * .5, -.07, -.30), (0, -.10, -.33), (w * .5, -.07, -.30), (w, .02, -.20)], .034, D, s.f, [.5, 1, 1.1, 1, .5])]; s.m['sad'] = [tube([(-w * .8, .0, -.33), (0, -.09, -.25), (w * .8, .0, -.33)], .034, D, s.f, [.5, 1.1, .5])]; s.m['o'] = [ball((.10, .05, .13), (0, -.06, -.30), D, s.f, seg=24)]; s.mood('happy')
    def mood(s, m): [setattr(o, 'hide_render', k != m) for k, v in s.m.items() for o in v]; [(setattr(b.rotation_euler, 'y', q * (.35 if m == 'sad' else -.05)), setattr(b.location, 'z', .26 + .06 * (m == 'o'))) for b, q in s.br]
    def live(s, t, look=(0, 0), blinks=(), wink=-9, wind=.03):
        for i, (p, l) in enumerate(zip(s.eyes, s.lids)): k = max([max(0, 1 - abs(t - b) / .1) for b in blinks] + [0] + [ease((t - wink) / .08) * (1 - ease((t - wink - .4) / .1)) if i == 1 else 0]); p.location = (.055 * look[0], 0, .06 * look[1]); l.hide_render = k < .1; [setattr(c, 'hide_render', k > .6) for c in p.children]; l.scale = (1, 1, max(.05, k)); l.location.z = .2 * (1 - k)
        s.crown.rotation_euler = (wind * .6 * math.sin(t * 1.9), wind * math.sin(t * 2.3), 0)
    def arm(s, i, up=0, fwd=0): a, h = s.arms[i]; q = 1 if i == 0 else -1; a.rotation_euler = (0, -q * up, -q * fwd)
    def hand(s, i): bpy.context.view_layer.update(); return s.arms[i][1].matrix_world @ Vector((.15 * (1 if i == 0 else -1), -.08, .1))
def deed(par=None, s=1.0):
    g = empty(parent=par); g.scale = (s,) * 3; P = mat('parch', '#f7e3b0', .8, bump=.3, bump_scale=6, vary=.1); box((.62, .012, .80), (0, 0, 0), P, parent=g, bevel=.004); [cyl(.045, .68, (0, -.01, z), P, parent=g, rot=(0, pi / 2, 0)) for z in (.41, -.41)]; K = mat('ink', '#4a2a18', .8); text('DEED', .14, (0, -.012, .24), K, (pi / 2, 0, 0), g, .002); text('OWNER:', .065, (0, -.012, .08), K, (pi / 2, 0, 0), g, .002); text('THE TREE', .095, (0, -.012, -.04), K, (pi / 2, 0, 0), g, .002); [box((.42, .004, .010), (0, -.010, -.15 - i * .05), K, parent=g) for i in range(2)]; ball((.05, .016, .05), (.19, -.014, -.30), mat('seal', '#d8282c', .35, coat=.5), g, seg=20); return g
# ---------- people ----------
def colonel(face='happy', old=False):
    p = person(skin='#e8b894', hair='#f0eee8' if old else '#7a5a3c', shirt='#2f4f8a', pants='#efe6d0', shoes='#1c1a18', style='long' if old else 'short', face=face, scale=1.0, head=1.28, collar='#ffffff', stache='#f0eee8' if old else '#7a5a3c'); lids(p); stand(p); c = p['shirt']; lathe([(.175, .06), (.19, -.14), (.225, -.42), (.21, -.42), (.17, 0)], c, parent=p['body']).scale.y = .78; G = mat('gold', '#ffc93a', .25, .9); [ball((.014, .01, .014), (s * .05, .118, .12 + .09 * i), G, p['body'], seg=10) for s in (1, -1) for i in range(4)]; [ball((.075, .07, .028), (s * .17, 0, .50), G, p['body'], seg=20) for s in (1, -1)]; H = mat('hatm', '#22252c', .6); cyl(.155, .22, (0, -.02, .40), H, .165, p['head']); cyl(.25, .018, (0, -.01, .285), H, parent=p['head']); cyl(.16, .04, (0, -.02, .315), mat('hband', '#c8402f', .6), parent=p['head']); return p
def folk(i, face='happy', **kw):
    c = [dict(skin='#8a5a3c', hair='#15100e', shirt='#c8483c', style='curly'), dict(skin='#e0a882', hair='#b5502a', shirt='#3f8f7a', style='bun'), dict(skin='#c98a62', hair='#2a1710', shirt='#e0a02c', style='short'), dict(skin='#f0c8a0', hair='#d8b060', shirt='#7a5ac0', style='long'), dict(skin='#6a4228', hair='#d8d8dc', shirt='#4f7fb8', style='short', glasses=True)][i % 5]; p = person(**{**c, **dict(pants='#4a4a58', face=face, scale=.97, head=1.3), **kw}); lids(p); stand(p); return p
def hat(p, col='#7a5638', k=1): H = mat('fh' + col, col, .8, sheen=.3); g = empty((0, -.01, .27), p['head']); cyl(.17, .13, (0, 0, .09), H, .145, g); cyl(.26, .016, (0, 0, .02), H, parent=g); cyl(.173, .03, (0, 0, .045), mat('hb2', '#2a2018', .7), .168, g); return g
# ---------- places ----------
def manor(x, y, rot=0, wall='#fbf7ec'):
    """White house with columns."""
    g = empty((x, y, 0)); g.rotation_euler.z = rot; W = mat('mnw', wall, .7); D = mat('mnd', '#2f5a46', .5); R_ = mat('mnr', '#5b5f68', .8, bump=.5, bump_scale=5); box((11, 7, 6.4), (0, 0, 3.2), W, parent=g); box((11.8, 3, .35), (0, -4.6, 6.2), W, parent=g); [cyl(.28, 6, (-5.2 + i * 2.08, -5.7, 3.1), W, .24, g) for i in range(6)]; box((12, 3.2, .3), (0, -4.6, .12), W, parent=g); me = bpy.data.meshes.new('roof'); me.from_pydata([(-6.3, -6.3, 6.35), (6.3, -6.3, 6.35), (6.3, 3.9, 6.35), (-6.3, 3.9, 6.35), (-3.5, -1.2, 9.2), (3.5, -1.2, 9.2)], [], [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)]); me.materials.append(R_); o = bpy.data.objects.new('roof', me); bpy.context.collection.objects.link(o); o.parent = g; G = mat('mng', '#3a5a78', .1, coat=1)
    for i in range(5):
        for z in (1.9, 4.7): box((1.0, .1, 1.7), (-4.2 + i * 2.1, -3.55, z), D if i == 2 and z < 2 else G, parent=g); [box((.24, .12, 1.75), (-4.2 + i * 2.1 + s * .65, -3.55, z), D, parent=g) for s in (1, -1)] if not (i == 2 and z < 2) else None
    return g
def corner(era='now', light='day', far=True):
    """The plot on its corner: lawn mound under the tree, a street on two sides."""
    L = {'day': (DAY, .95, 5.0, '#fff1d6', (.80, 0, .60)), 'gold': (('#4f8fd8', '#ffd09a', '#ffe8c4'), .95, 4.6, '#ffd090', (1.05, 0, 1.0)), 'storm': (('#33456a', '#6a7f9c', '#a8b8c4'), .9, 1.6, '#c8d8f0', (.7, 0, .5))}[light]; sky(*L[0], L[1]); sun(L[4], L[2], L[3], .012); box((500, 500, .1), (0, 60, -.12), mat('lawnf', '#67ad3e', .95, bump=.8, bump_scale=.9, vary=.35)); bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=24, location=(0, .3, -2.15)); o = bpy.context.object; o.scale = (6.2, 5.4, 2.2); o.data.materials.append(mat('lawnm', '#6fbb40', .9, bump=1, bump_scale=1.4, vary=.35)); bpy.ops.object.shade_smooth()
    R = random.Random(4); road = mat('dirt', '#c09a6a', .95, bump=.8, bump_scale=1.5, vary=.3) if era == 'old' else mat('brickr', '#a8604a', .85, bump=1, bump_scale=5, vary=.35); box((200, 5.6, .1), (0, -9.0, -.085), road); box((5.6, 200, .1), (-10.5, 60, -.08), road)
    if era == 'old': W = mat('rail', '#a07a50', .9, bump=.6, bump_scale=6, vary=.3); [(cyl(.09, 1.3, (-7 + i * 2.6, 9, .55), W), [cyl(.055, 2.7, (-5.7 + i * 2.6, 9, z), W, rot=(0, pi / 2 + R.uniform(-.03, .03), 0)) for z in (.45, .9)]) for i in range(14)]
    else: K = mat('kerb', '#d3cabb', .8); box((200, 1.3, .16), (0, -5.5, -.04), K, bevel=.03); box((1.3, 200, .16), (-7.0, 95, -.04), K, bevel=.03)
    g = empty(); manor(9, 30, .0); house((-22, 26, 0), ('#f4d9a6', '#e9c8a0')[era == 'old'], '#8e3f34', g, seed=3); far and [house((x, y, 0), w, r, g, seed=i) for i, (x, y, w, r) in enumerate(((26, 42, '#a8cfd6', '#4b5563'), (-4, 52, '#dfe5cd', '#6b4a38')))] if era != 'old' else None; T = forest([(R.uniform(-60, 60), R.uniform(44, 90), 0) for _ in range(46)] + [(-15, 15, 0), (18, 17, 0), (21, 26, 0), (-3, 38, 0), (-28, 36, 0)], 9, ('#4f9a34', '#6ab83e', '#3f8a30')); F = [fern(i, c) for i, c in enumerate(('#58a834', '#7cc048'))]
    for _ in range(46): a = R.uniform(0, 2 * pi); q = R.uniform(1.6, 5.6); x, y = q * math.cos(a), q * .87 * math.sin(a) + .3; (y > -1.4 or abs(x) > 2.0) and inst(F[_ % 2], (x, y, mound(x, y) - .03), R.uniform(0, 6), R.uniform(.35, .8))
def mound(x, y): q = 1 - (x / 6.2) ** 2 - ((y - .3) / 5.4) ** 2; return max(-.06, -2.15 + 2.2 * math.sqrt(max(0, q)))
def posts(k=1):
    """Stone posts with a chain in a circle: eight feet of its own land."""
    S = mat('gran', '#c9c6bf', .8, bump=.5, bump_scale=12, vary=.2); C_ = mat('chain', '#4a5058', .4, .7); P = []; r = 3.0
    for i in range(10): a = 2 * pi * i / 10 - pi / 2 + .31; x, y = r * math.cos(a), r * math.sin(a); g = empty((x, y, mound(x, y))); box((.22, .22, .95), (0, 0, .42), S, parent=g, bevel=.03); ball((.13, .13, .10), (0, 0, .92), S, g, seg=16); P.append((g, a))
    CH = []
    for i in range(10): a, b = P[i][0].location, P[(i + 1) % 10][0].location; CH.append(tube([tuple(a + Vector((0, 0, .72))), tuple((a + b) / 2 + Vector((0, 0, .45))), tuple(b + Vector((0, 0, .72)))], .03, C_))
    return P, CH
def fill(at=(0, -1, 2), e=260, x=-4): area((at[0] + x, at[1] - 6, at[2] + 3), at, 3, e, '#fff0dc')
def car40(col='#2f4f6a'):
    c = carm(col); [ball((.34, .62, .36), (s * .86, y, .48), mat('cpaint' + col, col, .25, coat=1), c) for s in (1, -1) for y in (-1.25, 1.25)]; return c
def sign(par, lines, loc, s=1, col='#fbf3dc'): g = empty(loc, par); W = mat('swd', '#8a5f38', .8, bump=.5, bump_scale=7); cyl(.05 * s, 1.3 * s, (0, .03, .35 * s), W, parent=g); box((1.35 * s, .05, .24 * s * len(lines) + .12 * s), (0, 0, .95 * s), mat('sbd' + col, col, .7, bump=.2, bump_scale=8), parent=g, bevel=.02); [text(l, .19 * s, (0, -.03, (.95 + .12 * (len(lines) - 1) - i * .24) * s), mat('sink', '#3a2416', .7), (pi / 2, 0, 0), g, .004) for i, l in enumerate(lines)]; return g
# ---------- shots ----------
def s_sign():
    """A smug oak behind its own chain, with a sign."""
    corner(); o = Oak(); posts(); sign(None, ('THIS IS MINE.', 'SIGNED, THE TREE'), (1.25, -2.3, .10), 1.15); fill(); cam = Cam(30)
    def f(t, D): o.live(t, (.4 * math.sin(t * 2), -.2), (.9,)); o.arm(0, -.35 + .1 * math.sin(t * 5), .2); o.arm(1, -.9, .5); cam.put(lerp((1.2, -12.5, 1.6), (.8, -8.4, 1.9), ease(t / D)), lerp((0, 0, 3.4), (.15, 0, 2.5), ease(t / D)), None, .01, t)
    return f
def s_wink():
    """Except the tree."""
    corner(); o = Oak(); fill((0, -.6, 2.3), 130, -3); cam = Cam(40)
    def f(t, D): o.live(t, (.1, 0), (), .30); o.arm(0, .5 + .1 * math.sin(t * 9), .9); o.arm(1, -.5, .3); [setattr(b.location, 'z', .26 + .07 * ease(t / .25)) for b, q in o.br]; cam.put(lerp((.5, -5.2, 2.2), (.2, -4.2, 2.3), ease(t / D)), (0, 0, 2.45), None, .008, t)
    return f
def s_town():
    """Athens, Georgia, from above, coming down to the corner."""
    corner(); o = Oak(); posts(); c = car40('#e0452e'); sign(None, ('ATHENS,', 'GEORGIA'), (2.9, -5.2, .0), 1.5, '#3f8f5a'); [setattr(m.node_tree.nodes['Principled BSDF'].inputs['Base Color'], 'default_value', rgb('#ffffff')) for m in bpy.data.materials if m.name.startswith('sink')]; fill((1, -4, 2), 500); cam = Cam(27)
    def f(t, D): o.live(t, (0, -.3), (1.4,)); c.location = (16 - 7 * t, -9.9, -.03); c.rotation_euler.z = -pi / 2; e = ease(t / D); cam.put(lerp((9, -30, 17), (2.6, -16.5, 3.4), e), lerp((0, 6, 1.0), (.9, 0, 2.7), e), None, .02, t)
    return f
def s_past():
    """1832: the Colonel reads in its shade."""
    corner('old'); o = Oak(); p = colonel(); W = mat('bench', '#b0814e', .7, bump=.4, bump_scale=8); z = mound(-1.0, -1.9); [box((1.5, .13, .05), (-.95, -1.75 - i * .15, z + .46), W, bevel=.01) for i in range(3)]; [box((.07, .4, .46), (-.95 + s * .62, -1.9, z + .22), W) for s in (1, -1)]; p['root'].location = (-.95, -1.88, z - .32); p['root'].rotation_euler.z = pi; sit(p, .1); b = empty(); [box((.17, .23, .02), (s * .086, 0, 0), mat('pg', '#fff8e4', .8), (0, s * -.22, 0), b) for s in (1, -1)]; box((.37, .25, .01), (0, 0, -.022), mat('bkc', '#8a2f28', .6), parent=b); fill((-.4, -2, 1.6), 200); cam = Cam(32)
    def f(t, D): o.live(t, (-.4, -.9), (1.2,)); o.arm(1, -.25 + .04 * math.sin(t * 2), .9); o.arm(0, -.5, .2); [arm(p, i, 1.05, -.12, .7) for i in (0, 1)]; b.location = (-.95, -2.32, z + 1.02); b.rotation_euler = (.8, 0, 0); p['head'].rotation_euler = (-.20 + .50 * ease((t - 1.3) / .4), 0, .0); blink_p(p, t, (.7, 1.9)); cam.put(lerp((.9, -8.6, 1.9), (.3, -6.6, 1.9), ease(t / D)), (-.25, -.8, 1.95), None, .008, t)
    return f
def s_worry():
    """He pictures an axe."""
    corner('old'); o = Oak(); p = colonel('sad'); z = mound(-.9, -2.9); p['root'].location = (-.72, -2.9, z); p['root'].rotation_euler.z = pi - .25; W = mat('thk', '#ffffff', .6, emit=.55); B = blob([((x, 0, zz), (r, .14, r * .8)) for x, zz, r in ((0, 0, .52), (.45, .05, .40), (-.45, .05, .40), (.22, .26, .36), (-.22, .26, .36), (.2, -.24, .34), (-.2, -.24, .34))], .03, 4, 'th'); B.data.materials.append(W); g = empty(); B.parent = g; S = [ball(r, (0, 0, 0), W, seg=20) for r in (.05, .085, .12)]; bk = mat('bark2', '#8a6240', .9, bump=1, bump_scale=9); cyl(.20, .20, (.12, -.18, -.20), bk, .17, g); cyl(.172, .012, (.12, -.18, -.095), mat('cut', '#f0d0a0', .7), parent=g); ax = empty((.12, -.24, -.08), g); cyl(.02, .62, (0, 0, .30), mat('axh', '#c9853f', .6), parent=ax); blob_ = blob([((.07, 0, .05), (.09, .03, .07)), ((.15, 0, .05), (.04, .02, .12))], .012, 3, 'axb'); blob_.data.materials.append(mat('axm', '#dfe6ec', .2, .9)); blob_.parent = ax; fill((-.2, -3, 1.9), 210); cam = Cam(36)
    def f(t, D):
        o.live(t, (-.5, -.6), (.8,)); o.mood('happy' if t < .9 else 'sad'); o.arm(0, -.6); o.arm(1, -.7, .2); arm(p, 0, 2.05, -.35, 1.55); arm(p, 1, .55, .1, 1.3); p['head'].rotation_euler = (.12, 0, .2 * math.sin(t * 2)); blink_p(p, t, (.6, 1.7)); H = Vector((-.72, -3.0, z + 1.75))
        for i, q in enumerate(S): k = ease((t - .15 - i * .1) / .15); q.location = H + Vector((.16 + .05 * i, 0, .38 + .15 * i)); q.scale = (max(.001, k),) * 3
        k = ease((t - .45) / .22); g.location = H + Vector((.42, .0, 1.30 + .02 * math.sin(t * 3))); g.scale = (max(.001, k) * .92,) * 3; ax.rotation_euler = (0, -.55 + .9 * abs(math.sin(t * 5)) * 0 + .35 * math.sin(t * 7), 0); cam.put(lerp((.5, -7.9, 1.9), (.3, -6.9, 2.0), ease(t / D)), (-.05, -2, 2.15), None, .007, t)
    return f
def s_old():
    """Years later, white haired, hand on the bark."""
    corner('old', 'gold'); o = Oak(1, ('#8a8a2c', '#e0a838')); p = colonel('sad', True); z = mound(-1.15, -1.1); p['root'].location = (-1.30, -1.15, z); p['root'].rotation_euler.z = -.95; R = random.Random(2); LM = leafmat('fall', '#c8782c', '#f0c040'); LF = []
    for i in range(26): l = leaves([((0, 0, 0), .001)], 1, .10, LM, None, i); LF.append((l, R.uniform(-3.5, 3.5), R.uniform(-4, .5), R.uniform(0, 6)))
    fill((-.4, -1.6, 1.8), 190, -4); cam = Cam(33)
    def f(t, D):
        o.live(t, (-.7, -.7), (1.1, 2.6)); o.mood('happy' if t > 1.9 else 'sad'); o.arm(1, lerp(-.5, -.78, ease((t - 1.6) / .6)), .55); o.arm(0, -.6); arm(p, 0, 1.45, -.1, .1); arm(p, 1, .25, .1, .2); p['head'].rotation_euler = (.22, 0, -.1); p['body'].rotation_euler.x = -.10; blink_p(p, t, (.9, 2.3))
        for i, (l, x, y, q) in enumerate(LF): u = (t * .22 + q / 6) % 1; l.location = (x + .5 * math.sin(u * 9 + q), y, 5.2 * (1 - u)); l.rotation_euler = (t * 2 + q, t * 1.4, q)
        cam.put(lerp((-1.2, -6.4, 1.7), (.6, -9.0, 2.2), ease(t / D)), lerp((-.7, -.6, 1.75), (-.2, 0, 2.9), ease(t / D)), None, .008, t)
    return f
def s_deed():
    """He unrolls a deed."""
    corner('old'); o = Oak(); p = colonel(); z = mound(-.5, -3); p['root'].location = (-.55, -3.0, z); p['root'].rotation_euler.z = pi + .1; d = deed(None, .95); fill((-.2, -3, 1.9), 220); cam = Cam(36)
    def f(t, D): k = ease((t - .3) / .35); o.live(t, (-.3, -.7), (.7, 2.1)); o.mood('o' if t > .6 else 'happy'); o.arm(0, -.3 + .5 * ease((t - .7) / .3), .3); o.arm(1, -.6); [arm(p, i, lerp(.7, 1.30, k), -.20, .15) for i in (0, 1)]; p['head'].rotation_euler = (.05, 0, .25 * math.sin(t * 3)); d.location = (-.50, -3.60, z + lerp(.9, 1.02, k)); d.rotation_euler = (.0, .03 * math.sin(t * 4), .1); d.scale = (.80, .80, max(.06, .80 * k)); blink_p(p, t, (.5, 1.6)); cam.put(lerp((.6, -8.0, 1.9), (.15, -6.6, 1.9), ease(t / D)), (-.1, -2, 1.95), None, .007, t)
    return f
def s_itself():
    """The tree reads its own deed."""
    corner('old'); o = Oak(); d = deed(None, 1.35); fill((0, -.6, 2.3), 140, -3); cam = Cam(36)
    def f(t, D): o.mood('o' if t < .5 else 'happy'); o.live(t, (.75, -.35), (.5,)); o.arm(0, -.15, 1.15); o.arm(1, lerp(-.5, .9, ease((t - .5) / .25)), .5); h = o.hand(0); d.location = h + Vector((-.05, -.42, .10)); d.rotation_euler = (0, .05 * math.sin(t * 7), -.1); cam.put(lerp((.5, -6.4, 2.2), (.3, -5.5, 2.3), ease(t / D)), (.25, 0, 2.55), None, .008, t)
    return f
def s_ring():
    """Eight feet on every side: the circle draws itself and the posts pop up."""
    corner('old'); o = Oak(); P, CH = posts(); G = mat('glow', '#ffd23a', .4, emit=6); r = 2.44 * 1.0; N = 72; seg = [nosh(ball((.14, .05, .03), (3.0 * math.cos(a), 3.0 * math.sin(a), mound(3.0 * math.cos(a), 3.0 * math.sin(a)) + .03), G, None, (0, 0, a + pi / 2), 10)) for a in [-pi / 2 + 2 * pi * i / N for i in range(N)]]; W = mat('wht', '#ffffff', .4, emit=.8); tx = empty(); box((1.7, .05, .62), (0, 0, 0), mat('tag', '#e8323c', .5, emit=.25), parent=tx, bevel=.1); text('8 FEET', .36, (0, -.04, -.01), W, (pi / 2, 0, 0), tx, .006); fill((0, -3, 2), 420); cam = Cam(30)
    def f(t, D):
        u = ease((t - .1) / .9); [setattr(s_, 'hide_render', i / N > u) for i, s_ in enumerate(seg)]; em(G, 6 + 3 * math.sin(t * 9))
        for i, (g, a) in enumerate(P): k = (t - .75 - i * .07) / .2; g.scale = (1, 1, max(.001, ease(k) * (1 + .25 * math.exp(-max(0, k - 1) * 2) * math.sin(k * 7)))); CH[i].hide_render = t < 1.5 + i * .03
        k = ease((t - .5) / .2); tx.location = (1.1, -3.6, 1.55 + .05 * math.sin(t * 4)); tx.scale = (max(.001, k),) * 3; o.live(t, (.5 * math.cos(t * 5), -.8), (1.5,)); o.arm(0, .3 + .25 * math.sin(t * 8), .3); o.arm(1, .3 - .25 * math.sin(t * 8), .3); cam.put(lerp((4, -13, 7.5), (1.5, -12.0, 5.0), ease(t / D)), (0, 0, 2.3), None, .01, t)
    return f
def courtroom():
    sky('#8fb0d0', '#dfe8f0', '#fff0d8', .7); W = mat('cw', '#c9a070', .6, bump=.2, bump_scale=4, vary=.1); box((16, .2, 9), (0, 3, 4.5), mat('cwl', '#e8dcc0', .9)); box((16, .12, 2.6), (0, 2.86, 1.3), W); box((16, 14, .1), (0, -3, -.05), checker('cf', '#f2e8d4', '#8a5a44', 1.1, .25, .4)); area((-4, -5, 5), (0, 0, 2), 2.6, 420, '#fff0d8'); area((4, -3, 4), (0, 0, 2), 2, 130, '#dfe8ff'); [(cyl(.34, 9, (x, 2.5, 4.5), mat('ccol', '#fbf7ec', .5), .30), cyl(.5, .3, (x, 2.5, .15), mat('ccol', '#fbf7ec', .5))) for x in (-3.4, 3.4)]; return W
def s_judge():
    """Is that legal? No."""
    W = courtroom(); D = mat('cdk', '#7a4a28', .35, bump=.25, bump_scale=5, coat=.4, vary=.15); box((3.0, 1.1, 1.55), (0, 1.0, .78), D, bevel=.05); box((3.3, 1.35, .12), (0, .95, 1.60), D, bevel=.03); ball((.36, .04, .36), (0, .42, .85), mat('gold', '#ffc93a', .25, .9)); p = person(skin='#c98a62', hair='#f4f2ee', shirt='#1c1a22', pants='#1c1a22', style='curly', face='sad', glasses=True, collar='#ffffff', scale=1.1, head=1.4); lids(p); stand(p); p['root'].location = (0, 1.75, .55); p['root'].rotation_euler.z = pi; G = empty(); hw = mat('gvl', '#a8642c', .3, coat=.5); cyl(.022, .36, (0, 0, .0), hw, parent=G, rot=(pi / 2, 0, 0)); cyl(.075, .22, (0, -.2, 0), hw, parent=G, rot=(0, 0, 0)); [cyl(.083, .03, (0, -.2, z), mat('gold', '#ffc93a', .25, .9), parent=G) for z in (.07, -.07)]; cyl(.13, .04, (-.42, .62, 1.68), hw); cam = Cam(36)
    def f(t, D):
        hit = 1.05; k = ease((t - .75) / .2) * (1 - ease((t - .97) / .08)); arm(p, 0, .95 + 1.0 * k, .05, .45 + .2 * k); arm(p, 1, .85, .05, .7); bpy.context.view_layer.update(); h = p['elbows'][0].matrix_world @ Vector((0, .02, -.27)); G.location = h + Vector((0, -.05, .03)); G.rotation_euler = (-.55 * k, 0, .0); p['head'].rotation_euler = (-.06, 0, .42 * math.sin((t - .55) * 11) * (t > .55)); blink_p(p, t, (.4,)); cam.put(lerp((.35, -4.0, 2.0), (.15, -3.1, 1.95), ease(t / D)), (0, 1, 1.98), None, .006 + .03 * math.exp(-max(0, t - hit) * 9) * (t > hit), t)
    return f
def s_court():
    """The defendant barely fits."""
    W = courtroom(); o = Oak(.60, n=9000); o.root.location = (0, .7, .42); D = mat('cdk', '#7a4a28', .35, bump=.25, bump_scale=5, coat=.4, vary=.15); box((1.9, 1.5, .14), (0, .55, .42), D, bevel=.03); [box((.14, .14, .42), (x, y, .2), D) for x in (-.8, .8) for y in (-.05, 1.15)]; box((1.9, .12, 1.5), (0, 1.35, 1.1), D, bevel=.03); T = mat('tie', '#d8282c', .6, sheen=.4); tg = blob([((0, -.60, 1.14), (.07, .05, .05)), ((0, -.62, 1.00), (.055, .03, .10)), ((0, -.63, .86), (.085, .03, .10)), ((0, -.62, .76), (.05, .03, .05))], .015, 3, 'tie'); tg.data.materials.append(T); tg.parent = o.t; tg.scale = (1.5, 1.05, 1.5); tg.location = (0, -.07, -.38); L = [folk(1), folk(4)]; [(setattr(p['root'], 'location', (x, .2, 0)), setattr(p['root'].rotation_euler, 'z', pi - x * .25)) for p, x in zip(L, (-1.75, 1.75))]; cam = Cam(31)
    def f(t, D): k = ease((t - .5) / .25); o.mood('sad' if t > .4 else 'o'); o.live(t, (.5 * math.sin(t * 4), .1), (.35, 1.4)); o.arm(0, .25 * k - .3, .35); o.arm(1, .25 * k - .3, .35); o.t.location.z = .05 * k * math.sin(pi * min(1, max(0, (t - .5) / .6))); [(setattr(p['head'], 'rotation_euler', (.10, 0, (.5 if i else -.5))), blink_p(p, t, (.8 + i * .3,))) for i, p in enumerate(L)]; cam.put(lerp((.4, -7.4, 1.9), (.2, -6.4, 2.0), ease(t / D)), (0, .5, 2.35), None, .007, t)
    return f
def s_papers():
    """Nobody can find the paperwork."""
    sky(*NIGHT, .7); box((12, .1, 7), (0, 2.6, 3.5), mat('aw', '#5a7a74', .9)); box((12, 10, .1), (0, 0, -.05), mat('af2', '#9a6a40', .5, bump=.3, bump_scale=4, vary=.2)); area((-2.4, -4, 3.6), (0, .4, 1), 2, 240, '#ffe8c0'); area((2.4, -2, 2.4), (0, .4, 1), 1.4, 70, '#cfe0ff'); C_ = mat('cabm', '#7f8f8a', .4, .3, coat=.3); D = mat('cabn', '#94a59f', .35, .3, coat=.3); W = mat('pap', '#fffdf2', .85); R = random.Random(6)
    for i in range(7): x = -2.55 + i * .85; box((.80, .7, 3.4), (x, 2.15, 1.7), C_, bevel=.02); [(box((.70, .04, .58), (x, 1.79 - (.42 if (i * 3 + k) % 7 == 0 else 0), .38 + k * .66), D, bevel=.02), box((.20, .03, .04), (x, 1.76 - (.42 if (i * 3 + k) % 7 == 0 else 0), .46 + k * .66), mat('hnd', '#e8ecef', .2, .9))) for k in range(5)]
    boxes([((.30, .22, .006), (x, y, .004 + .0016 * (i % 9) + max(0, .62 - .5 * math.hypot(x, y - .5)) * R.random())) for i, (x, y) in enumerate((R.gauss(0, 1.0), R.gauss(.4, .75)) for _ in range(420))], W); p = folk(4, 'wow', shirt='#e8dcc0'); p['root'].location = (0, .75, .0); p['root'].rotation_euler.z = pi; F = []
    for i in range(46): o = box((.30, .005, .22), (0, 0, -9), W); F.append((o, R.uniform(0, 1), R.choice((1, -1)), R.uniform(.4, 1.6), R.uniform(2.2, 3.6)))
    cam = Cam(32)
    def f(t, D):
        for i in (0, 1): arm(p, i, 1.5 + 1.0 * math.sin(t * 13 + i * pi), .1, .5)
        p['head'].rotation_euler = (-.1 + .15 * math.sin(t * 13), 0, .5 * math.sin(t * 6.5)); blink_p(p, t, (.9,))
        for i, (o, q, s, vx, vz) in enumerate(F): u = ((t + 1) * .9 + q) % 1 * 1.35; o.location = (s * (.25 + vx * u), .35 - .5 * u * (i % 3), .9 + vz * u - 2.6 * u * u); o.rotation_euler = (4 * u + i, 3 * u, i)
        cam.put(lerp((.3, -4.6, 1.8), (.15, -3.9, 1.6), ease(t / D)), (0, .6, 1.30), None, .01, t * 2)
    return f
def s_along():
    """The town tips its hat."""
    corner('brick'); o = Oak(); posts(); L = [folk(0), folk(2), folk(3)]; hs = [hat(L[0], '#7a5638'), hat(L[1], '#3a4250')]; fill((0, -4.5, 1.6), 380); cam = Cam(30)
    def f(t, D):
        for i, p in enumerate(L): s = (1, -1, 1)[i]; x = (-2.3, 2.5, -3.9)[i] + s * 1.15 * t; dz = walk(p, t + i * .2, 1.9, .45); p['root'].location = (x, (-5.3, -5.75, -5.5)[i], .04 + dz); p['root'].rotation_euler.z = -s * pi / 2; k = ease((t - .35 - i * .25) / .25) * (1 - ease((t - 1.25 - i * .25) / .25)); p['head'].rotation_euler = (0, 0, s * .8 * k)
        for i, h in enumerate(hs): k = ease((t - .35 - i * .25) / .25) * (1 - ease((t - 1.25 - i * .25) / .25)); h.location = (0, -.01 + .10 * k, .27 + .17 * k); h.rotation_euler.x = -.5 * k; arm(L[i], 0 if i == 0 else 1, lerp(.2, 2.35, k), -.12, lerp(.3, 1.0, k))
        arm(L[2], 0, 2.4 + .3 * math.sin(t * 12), -.4, .2); o.live(t, (.5 * math.sin(t * 2), -.8), (1.0,)); o.arm(0, .7 + .3 * math.sin(t * 9), .4); o.arm(1, -.5); cam.put(lerp((.6, -14.0, 2.1), (.2, -12.4, 2.0), ease(t / D)), (0, -2, 2.75), None, .008, t)
    return f
def storm_rain(n=420):
    m = mat('rain', '#cfe0f0', .3, emit=.5); R = random.Random(5); vs, fs = [], []
    for _ in range(n): x, y, z = R.uniform(-7, 7), R.uniform(-9, 2), R.uniform(0, 9); k = len(vs); vs += [(x, y, z), (x + .012, y, z), (x + .18, y, z + .5), (x + .168, y, z + .5)]; fs.append((k, k + 1, k + 2, k + 3))
    me = bpy.data.meshes.new('rain'); me.from_pydata(vs, [], fs); me.materials.append(m); o = []
    for i in (0, 1): q = bpy.data.objects.new('rain', me); bpy.context.collection.objects.link(q); q.visible_shadow = False; o.append(q)
    def put(t): u = (t * 1.6) % 1; [setattr(q, 'location', (-3.2 * (u - i), 0, -9 * (u - i) if i == 0 else 9 - 9 * u)) for i, q in enumerate(o)]
    return put
def s_sway():
    """1942. An old tree in a gale."""
    corner('brick', 'storm'); o = Oak(1, ('#4a6a2c', '#98a83c')); posts(); c = car40(); c.location = (4.5, -9.6, -.03); c.rotation_euler.z = -pi / 2; rn = storm_rain(); fill((0, -1, 2.4), 420); cam = Cam(30)
    def f(t, D): q = math.sin(t * 5) * .05 + .03 * t; o.t.rotation_euler = (0, q, 0); o.crown.rotation_euler = (0, 0, 0); o.mood('o' if math.sin(t * 5) > .2 else 'sad'); o.live(t, (.4, .1), (.6,), wind=.0); o.crown.rotation_euler = (.03 * math.sin(t * 13), .10 * math.sin(t * 7), 0); o.arm(0, .5 + .5 * math.sin(t * 11), .2); o.arm(1, .5 + .5 * math.cos(t * 11), .2); rn(t); cam.put(lerp((1.0, -12.5, 1.9), (.6, -11.0, 2.0), ease(t / D)), (.1, 0, 3.0), None, .05, t * 4)
    return f
def s_fall():
    """It goes over."""
    corner('brick', 'storm'); o = Oak(1, ('#4a6a2c', '#98a83c')); rn = storm_rain(); fill((0, -1, 2.4), 420); m = soft('#d0c4b0', .32, .2); DU = [nosh(ball(.8, (0, 0, -9), m, seg=20)) for _ in range(16)]; dt = mat('soil', '#5a3a22', .95, bump=1, bump_scale=5); pit = ball((1.25, 1.1, .12), (0, 0, .03), dt); rt = blob([((0, 0, -.1), (.9, .8, .35))] + [((.9 * math.cos(a), .8 * math.sin(a), -.15), (.28, .28, .22)) for a in range(7)], .07, 2, 'rootb'); rt.data.materials.append(dt); rt.parent = o.t; cam = Cam(28)
    def f(t, D):
        u = max(0, min(1, (t - .25) / .95)); a = 1.42 * u ** 2.4; b = t - 1.2; a += -.06 * math.exp(-max(0, b) * 5) * abs(math.sin(b * 12)) * (b > 0); o.t.rotation_euler = (0, a, 0); o.t.location = (.5 * u, 0, .35 * u); o.mood('o' if b < .1 else 'sad'); o.live(t, (.6 * (b < 0), 0), (1.75,) if b > 0 else (), wind=0); o.arm(0, .9 * (1 - u)); o.arm(1, .9 * (1 - u) + .2 * math.sin(t * 20) * (b < 0)); rn(t)
        for i, q in enumerate(DU): k = max(0, b); q.location = (1.2 + i * .42 + .8 * k * math.sin(i * 5), -.9 - .7 * k * (i % 3), .4 + 1.1 * k * (i % 4) / 3) if b > 0 else (0, 0, -9); q.scale = (.3 + 1.6 * min(1, k * 2.2) * max(.01, 1 - k * .55),) * 3
        cam.put(lerp((1.6, -12.5, 2.2), (3.6, -14.5, 2.4), ease(t / D)), lerp((.4, 0, 3.0), (3.4, 0, 2.0), ease(t / 1.2)), None, .03 + .22 * math.exp(-max(0, b) * 6) * (b > 0), t * 7)
    return f
def s_empty():
    """An empty circle, and nobody knows whose it is."""
    corner('brick'); posts(); dt = mat('soil', '#6a4528', .95, bump=1, bump_scale=5); ball((1.2, 1.05, .12), (0, 0, .03), dt); L = [folk(0, 'sad'), folk(1, 'sad'), folk(4, 'sad')]; hat(L[0], '#7a5638'); q_ = empty(); Y = mat('qm', '#ffd21f', .4, emit=.8); text('?', 1.5, (0, 0, 0), Y, (pi / 2, 0, 0), q_, .08); fill((0, -4, 1.6), 330); [(setattr(p['root'], 'location', (x, y, mound(x, y))), setattr(p['root'].rotation_euler, 'z', math.atan2(x, -y) * 1 + pi - .0)) for p, (x, y) in zip(L, ((-1.45, .9), (1.5, .8), (.1, 1.75)))]; cam = Cam(33)
    def f(t, D):
        for i, p in enumerate(L): arm(p, 0, 2.15, -.15, 1.55 + .15 * math.sin(t * 14 + i)); arm(p, 1, .2, .1, .3); p['head'].rotation_euler = (-.16, .12 * math.sin(t * 3 + i), .3 * math.sin(t * 3 + i * 2)); blink_p(p, t, (.4 + .3 * i,))
        k = ease((t - .25) / .2); q_.location = (0, -.2, 1.15 + .06 * math.sin(t * 5)); q_.scale = (max(.001, k) * .8,) * 3; q_.rotation_euler.z = .4 * math.sin(t * 4); cam.put(lerp((.5, -8.0, 2.5), (.2, -7.0, 2.3), ease(t / D)), (0, 0, 1.35), None, .008, t)
    return f
def s_acorn():
    """An acorn in a pot: sprout, seedling, little tree with a face."""
    sky(*DAY, .95); sun((.85, 0, .6), 4.6, '#fff0d0', .01); W = mat('psh', '#b0814e', .6, bump=.4, bump_scale=7, vary=.2); box((4, 1.3, .1), (0, 0, -.05), W, bevel=.02); box((8, .1, 5), (0, 2.2, 1), mat('pwl', '#8fc4b8', .9, bump=.2, bump_scale=10)); [box((.95, .06, 1.5), (x, 2.1, 1.35), mat('pwn', '#dff0ff', .2, emit=.9), bevel=.02) for x in (-.52, .52)]; [box(q, l, mat('pwf', '#fffaf0', .5)) for q, l in (((2.2, .1, .1), (0, 2.06, .55)), ((2.2, .1, .1), (0, 2.06, 2.15)), ((.1, .1, 1.6), (0, 2.06, 1.35)))]; area((-1.8, -3, 2), (0, 0, .5), 1.5, 65, '#fff0dc'); lathe([(0, 0), (.27, 0), (.36, .44), (.40, .44), (.40, .52), (.34, .52), (.33, .44), (0, .44)], mat('pot', '#d0643c', .7, bump=.15, bump_scale=14)); ball((.335, .335, .05), (0, 0, .45), mat('soil', '#5a3a22', .95, bump=1, bump_scale=14)); ac = empty(); ball((.085, .085, .11), (0, 0, 0), mat('acn', '#b8782c', .3, coat=.7), ac); ball((.097, .097, .06), (0, 0, .065), mat('acc', '#6a4526', .9, bump=1, bump_scale=40), ac); cyl(.012, .05, (0, 0, .14), mat('acc', '#6a4526', .9), parent=ac); o = Oak(.17, ('#5fb03a', '#a8dc58'), True, 5000); cn = empty((1.0, .1, 0)); lathe([(0, 0), (.24, 0), (.26, .42), (.24, .42), (.22, .02), (0, .02)], mat('can', '#3f8fd0', .3, .3, coat=.6), parent=cn); tube([(-.22, 0, .1), (-.42, 0, .26), (-.55, 0, .44)], .035, mat('can', '#3f8fd0', .3, .3, coat=.6), cn, [1.2, 1, 1]); cam = Cam(38, 7)
    def f(t, D): d = ease(t / .45); ac.location = (0, 0, lerp(1.35, .50, d * d)) if t < .6 else (0, 0, lerp(.50, .36, ease((t - .6) / .25))); ac.rotation_euler.y = (1 - d) * 1.2; k = ease((t - .95) / 1.1); w = 1 + .12 * math.sin((t - 2.0) * 16) * math.exp(-max(0, t - 2.0) * 5) * (t > 2.0); o.root.location = (0, 0, .46); o.root.scale = (.17 * k * w + .0005, .17 * k * w + .0005, .17 * k / w + .0005); o.root.rotation_euler.z = 2.2 * (1 - k); o.live(t, (.3 * math.sin(t * 5), .3), (2.25,)); o.mood('o' if t < 2.3 else 'happy'); o.arm(0, .5 * math.sin(t * 9), .1); o.arm(1, .5 * math.cos(t * 9), .1); cam.put(lerp((.4, -2.7, .85), (.15, -3.5, 1.10), ease((t - .8) / 1.4)), lerp((0, 0, .62), (0, 0, .98), ease((t - .8) / 1.4)), (0, -.1, .8), .006, t)
    return f
def s_plant():
    """1946. Neighbours lower the young tree into the same circle."""
    corner('brick'); posts(); ball((.9, .8, .10), (0, 0, .03), mat('soil', '#6a4528', .95, bump=1, bump_scale=5)); o = Oak(.25, ('#5fb03a', '#a8dc58'), True, 7000); L = [folk(0), folk(1), folk(2), folk(3)]; hat(L[0], '#7a5638'); hat(L[2], '#3a4250'); P = ((-1.0, .25), (1.0, .25), (-1.75, 1.1), (1.75, 1.1)); sv = empty(parent=L[2]['elbows'][0]); cyl(.02, 1.1, (0, 0, -.5), mat('axh', '#c9853f', .6), parent=sv); box((.2, .03, .28), (0, 0, -1.1), mat('axm', '#aab4bc', .3, .9), parent=sv, bevel=.02); fill((0, -4, 1.6), 330); cam = Cam(33)
    def f(t, D):
        k = ease(t / .9); o.root.location = (0, 0, lerp(.75, .05, k)); b = max(0, t - .9); o.root.scale = (.25 * (1 + .1 * math.exp(-b * 6) * math.sin(b * 18)),) * 2 + (.25 * (1 - .1 * math.exp(-b * 6) * math.sin(b * 18)),); o.live(t, (.5 * math.sin(t * 3), .4), (1.2, 2.4)); o.arm(0, .6 * ease((t - 1.3) / .2) + .3 * math.sin(t * 10) * (t > 1.3), .1); o.arm(1, -.2, .1); o.mood('happy' if t > 1 else 'o')
        for i, (p, (x, y)) in enumerate(zip(L, P)):
            p['root'].location = (x, y, mound(x, y)); p['root'].rotation_euler.z = (pi / 2 + .5) * (-1 if x < 0 else 1) + (0 if i < 2 else (-.45 if x < 0 else .45)); u = ease((t - 1.25 - i * .08) / .25)
            if i < 2: [arm(p, j, lerp(lerp(1.1, .75, k), 1.35 + .35 * math.sin(t * 18 + i), u), -.15 * (1 - u), .3) for j in (0, 1)]; p['body'].rotation_euler.x = lerp(-.1, -.45, k) * (1 - u)
            elif i == 2: arm(p, 0, .15, .15, .1); arm(p, 1, 2.5 * u, -.4 * u, .2)
            else: [arm(p, j, 1.3 + .3 * u * math.sin(t * 18), -.1, .5) for j in (0, 1)]
            p['head'].rotation_euler = (-.12 * (1 - u), 0, 0); blink_p(p, t, (.5 + .3 * i, 2.2))
        cam.put(lerp((.6, -8.2, 2.2), (.2, -7.2, 2.0), ease(t / D)), (0, 0, 1.45), None, .008, t)
    return f
def s_kid():
    """The heir."""
    corner('now'); posts(); o = Oak(.36, ('#5fb03a', '#a8dc58'), True, 8000); d = deed(None, .55); fill((0, -1, 1.2), 210, -3); cam = Cam(38)
    def f(t, D): o.live(t, (.7 if t < .9 else 0, -.3 if t < .9 else .1), (.9, 1.6)); o.mood('o' if t < .9 else 'happy'); o.arm(0, .0, 1.0); o.arm(1, lerp(-.4, 1.0 + .25 * math.sin(t * 13), ease((t - .9) / .2)), .2); o.root.location.z = .06 + .10 * abs(math.sin((t - .9) * 8)) * (t > .9) * math.exp(-max(0, t - .9) * 1.5); h = o.hand(0); d.location = h + Vector((-.02, -.24, .05)); d.rotation_euler = (0, .06 * math.sin(t * 8), -.1); cam.put(lerp((.5, -5.6, 1.3), (.2, -4.9, 1.35), ease(t / D)), (.05, 0, 1.28), None, .006, t)
    return f
def s_grow():
    """Decades pass; people keep walking around it."""
    corner('now'); posts(); o = Oak(.36, ('#4f9a30', '#98d04c')); L = [folk(i, scale=.95) for i in range(5)]; kid_ = folk(3, scale=.62); w = empty(); lathe([(0, 0), (.13, 0), (.14, .22), (.12, .22), (0, .02)], mat('can', '#3f8fd0', .3, .3, coat=.6), parent=w); tube([(0, .12, .06), (0, .24, .15), (0, .32, .25)], .02, mat('can', '#3f8fd0', .3, .3, coat=.6), w); fill((0, -4, 2), 420); cam = Cam(30)
    def f(t, D):
        k = ease(t / (D - .3)); s = lerp(.36, 1.0, k); o.root.scale = (s * (1 + .015 * math.sin(t * 15)),) * 3; o.live(t, (.5 * math.sin(t * 4), -.5), (.8, 1.7)); o.arm(0, .2 * math.sin(t * 7)); o.arm(1, .2 * math.cos(t * 7))
        for i, p in enumerate(L): q = (1, -1, 1, -1, 1)[i]; x = ((-9 + i * 3.2) if q > 0 else (10 - i * 2.4)) + q * 3.0 * t; dz = walk(p, t + i * .3, 3.4, .55); p['root'].location = (x, -5.2 - .28 * i, .04 + dz); p['root'].rotation_euler.z = -q * pi / 2
        p = kid_; p['root'].location = (-1.35, -1.9, mound(-1.35, -1.9)); p['root'].rotation_euler.z = -.6; arm(p, 0, 1.25, -.05, .2); arm(p, 1, .9, 0, .4); bpy.context.view_layer.update(); w.location = p['elbows'][0].matrix_world @ Vector((0, .04, -.36)); w.rotation_euler = (-.5 + .15 * math.sin(t * 6), 0, -.6); cam.put(lerp((.8, -9.5, 1.7), (.3, -14.5, 2.4), k), lerp((0, 0, 1.6), (0, 0, 3.3), k), None, .008, t)
    return f
def s_cta():
    """It tries to press the button with a twig."""
    corner('now'); o = Oak(); ph = empty((1.0, -3.1, 2.15)); K = mat('phb', '#1a1c24', .3, coat=.6); box((1.0, .08, 1.9), (0, 0, 0), K, parent=ph, bevel=.08); box((.90, .02, 1.76), (0, -.04, 0), mat('phs', '#f4f7fb', .3, emit=.5), parent=ph); box((.80, .02, .80), (0, -.05, .36), mat('phv', '#6fc4f0', .4, emit=.3), parent=ph, bevel=.03); ball((.22, .02, .20), (0, -.06, .46), mat('phl', '#5fb03a', .6, emit=.2), ph); box((.07, .02, .26), (0, -.06, .18), mat('phk', '#8a6240', .7), parent=ph); bm = mat('phr', '#e8202c', .35, coat=.5, emit=.3); bt = box((.78, .05, .26), (0, -.06, -.36), bm, parent=ph, bevel=.06); text('SUBSCRIBE', .115, (0, -.09, -.36), mat('wht', '#ffffff', .4, emit=.8), (pi / 2, 0, 0), ph, .003); S = mat('swd', '#8a5f38', .8, bump=.5, bump_scale=7); cyl(.06, 1.5, (1.0, -3.02, .55), S); fill((.3, -2.6, 2.3), 260, -4); cam = Cam(33)
    def f(t, D):
        pk = [max(0, 1 - abs(t - a) / .16) for a in (.9, 1.5, 2.05)]; k = max(pk); sad = t > 2.4; o.mood('sad' if sad and t < 3.5 else 'happy'); o.live(t, (.6, -.1) if not sad else (-.1, .0), (.5, 2.5, 3.4)); o.arm(0, -.12 + .15 * k - .1 * math.sin(t * 9) * (not sad), 1.25 + .12 * k); z = ease((t - 2.4) / .3); o.arm(1, lerp(-.6, .35 + .12 * math.sin(t * 6), z), .5 * z); ph.rotation_euler = (.03 * k, .02 * math.sin(t * 30) * k, -.10); o.t.rotation_euler = (.0, .03 * math.sin(t * 2), 0); cam.put(lerp((.5, -9.2, 2.2), (.4, -8.2, 2.3), ease(t / D)), (.15, -1, 2.55), None, .007, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
