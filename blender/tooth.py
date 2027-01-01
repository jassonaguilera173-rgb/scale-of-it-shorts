"""Episode: He Swallowed His Tooth. She Went In After It.  Usage: python tooth.py SHOT OUT_DIR [first] [last] [step] [--draft]
Everyone faces +Y at yaw 0 (pi = towards the camera). The insides are soft pink cartoon tunnels, clean on purpose."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from kit2 import surface, water_mat
from penguin import board
FPS = 24
SHOTS = {'hang': 3.15, 'paid': 2.25, 'night': 2.05, 'list': 2.35, 'empty': 2.05, 'note': 2.25, 'rules': 1.85, 'breath': 1.4, 'dive': 1.35, 'throat': 1.0, 'stomach': 1.5, 'acid': 3.35, 'notooth': 1.0, 'gut': 1.55, 'twenty': 1.6, 'squeeze': 1.35, 'shiny': 2.25, 'grab': 1.35, 'oneway': 2.4, 'notshow': 2.05, 'coin': 2.1, 'chew': 2.5, 'cta': 4.1}
FAST = {'dive', 'throat', 'stomach', 'gut', 'grab', 'night'}
PINK = '#ff97a8'
# ---------- people ----------
def star5(par, loc, r, m, d=.3):
    """Five-pointed star in the XZ plane."""
    g = empty(loc, par); [tube([(0, 0, 0), (r * .55 * math.sin(a), 0, r * .55 * math.cos(a)), (r * math.sin(a), 0, r * math.cos(a))], r * .30, m, g, [1.3, .8, .12]) for a in [2 * pi * i / 5 for i in range(5)]]; g.scale.y = d * 2; return g
def gold(): return mat('tgold', '#ffc93a', .25, .5, coat=.4, emit=.35)
def fairy(face='happy', s=.9):
    p = person(skin='#d99a6c', hair='#ff7ab8', shirt='#8a5ae0', pants='#f0e4ff', shoes='#ffd023', style='bun', face=face, scale=s, head=1.45); lids(p); stand(p); b, h = p['body'], p['head']
    for i, (r, z, c) in enumerate(((.33, -.13, '#c9a4ff'), (.30, -.09, '#b184f8'), (.26, -.05, '#9a68ee'))): lathe([(.15, .03), (r * .75, z * .5 + .01), (r, z), (r - .01, z - .012), (r * .72, z * .5 - .01), (.14, .0)], mat('tutu%d' % i, c, .8, sheen=.7), parent=b, seg=48)
    W = mat('fwing', '#dff2ff', .12, coat=1, emit=.35); W.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .62; wg = []
    for q in (1, -1):
        for L_, z, r in ((.50, .40, .45), (.34, .26, -.35)): w = empty((q * .05, -.13, z), b); o = ball((L_ / 2, .010, L_ * .30), (q * L_ * .52, 0, 0), W, w, (0, -q * r, 0), 28); nosh(o); wg.append((w, q))
    tube([(-.135, .085, .275), (-.07, .135, .315), (0, .150, .33), (.07, .135, .315), (.135, .085, .275)], .009, gold(), h); star5(h, (0, .155, .355), .050, gold())
    p['wings'] = wg; p['cheeks'] = [ball((.07, .055, .06), (q * .088, .100, .085), p['skin'], h, seg=24) for q in (1, -1)]; [setattr(o, 'scale', (.01,) * 3) for o in p['cheeks']]; return p
def goggles(p):
    h = empty(parent=p['head']); Y = mat('gog', '#21c0c8', .3, coat=.6); [_torus(.052, .013, (q * .062, .172, .158), Y, h, (pi / 2, 0, -q * .25)) for q in (1, -1)]; o = _torus(.170, .012, (0, .0, .158), mat('gst', '#20323c', .6), h); o.scale.y = 1.0; L = mat('glens', '#bff4ff', .05, coat=1, emit=.1); L.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .18; [nosh(ball((.050, .010, .050), (q * .062, .180, .158), L, h, (0, 0, -q * .25), 24)) for q in (1, -1)]; p['gog'] = h; return h
def gogs(p, k): p['gog'].location = (0, .012 * (1 - k), .125 * (1 - k)); p['gog'].rotation_euler.x = -.28 * (1 - k) * -1
def flutter(p, t, f=11): [setattr(w, 'rotation_euler', (0, 0, -q * (.35 + .45 * math.sin(t * 2 * pi * f / 2)))) for w, q in p['wings']]
def puffc(p, k): [setattr(o, 'scale', (max(.01, k),) * 3) for o in p['cheeks']]
def place(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler = (0, 0, yaw)
def hnd(p, i, d=.27): bpy.context.view_layer.update(); return p['elbows'][i].matrix_world @ Vector((0, .01, -d))
def wand(s=1.0): g = empty(); g.scale = (s,) * 3; cyl(.011, .42, (0, 0, .21), mat('wnd', '#ffffff', .3, coat=.6), parent=g); g2 = star5(g, (0, 0, .47), .085, mat('wst', '#ffd23a', .3, emit=1.2)); return g, g2
def kid(face='happy', s=.70): p = person(skin='#f0c6a0', hair='#7a4a24', shirt='#4fb0e8', pants='#4fb0e8', shoes='#f0c6a0', style='messy', face=face, scale=s, head=1.42); lids(p); stand(p); return p
def shut(p): [(setattr(o, 'hide_render', False), setattr(o, 'scale', (1.05, 1.65, 1.02)), setattr(o.location, 'z', .155)) for o in p['lids']]
def toothp(s=.2, par=None):
    """A clean little molar."""
    g = empty(parent=par); g.scale = (s,) * 3; o = blob([((0, 0, .30), (.42, .34, .30)), ((.20, 0, .48), (.20, .26, .16)), ((-.20, 0, .48), (.20, .26, .16)), ((.22, 0, -.10), (.13, .15, .34)), ((-.22, 0, -.10), (.13, .15, .34))], .03, 5, 'tooth'); o.data.materials.append(mat('tth', '#fffdf4', .12, coat=1, emit=.25)); o.parent = g; return g
def coinp(s=.2, par=None): g = empty(parent=par); g.scale = (s,) * 3; G = gold(); cyl(.5, .09, (0, 0, 0), G, parent=g, rot=(pi / 2, 0, 0)); [_torus(.45, .03, (0, y, 0), G, g, (pi / 2, 0, 0)) for y in (-.045, .045)]; star5(g, (0, -.05, 0), .26, mat('cst', '#fff0a8', .3, emit=.5), .1); return g
def glints(n=12, col='#fff2b0', r=.014): m = mat('gln', col, .3, emit=3.5); return [nosh(ball(r, (0, 0, -99), m, seg=8)) for _ in range(n)]
def burst(G, c, t, t0, s=.5, life=.6, grav=0):
    for i, o in enumerate(G): q = (t - t0) / life; a = 2.4 * i; o.location = Vector(c) + Vector((math.cos(a), -.2, math.sin(a))) * s * (.6 + .4 * (i % 3) / 2) * ease(q) - Vector((0, 0, grav * q * q)) if 0 < q < 1 else (0, 0, -99); o.scale = (max(.01, 1 - q),) * 3
def fill(at, e, dy=-4, size=2.0, c='#fff0dc'): x, y, z = at; return area((x - 1.9, y + dy, z + 1.7), at, size, e, c)
# ---------- insides ----------
def pinkm(c=PINK): return mat('pnk' + c, c, .35, coat=.5, emit=.12, bump=.15, bump_scale=6)
def gut(P, L, r=1.0, n=220, k=40, fold=.10, w=2.2, col=PINK, sq=None):
    """Tunnel around path P(s), s from L[0] to L[1]. Returns an update function for squeezing."""
    ss = np.linspace(L[0], L[1], n); A = np.linspace(0, 2 * pi, k, endpoint=False)
    def V(sq):
        out = np.zeros((n, k, 3), 'f')
        for i, s in enumerate(ss): c = P(s); R = r * (1 - fold * (.5 + .5 * math.cos(w * 2 * pi * s / 2)) ** 3) * (sq(s) if sq else 1); R = R * (1 + .025 * np.sin(3 * A + s)); out[i, :, 0] = c[0] + R * np.cos(A); out[i, :, 1] = s; out[i, :, 2] = c[2] + R * np.sin(A)
        return out.reshape(-1, 3)
    me = bpy.data.meshes.new('gut'); me.from_pydata(V(sq).tolist(), [], [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(n - 1) for j in range(k)]); me.materials.append(pinkm(col)); [setattr(p, 'use_smooth', True) for p in me.polygons]; o = bpy.data.objects.new('gut', me); bpy.context.collection.objects.link(o)
    def up(sq): me.vertices.foreach_set('co', V(sq).ravel()); me.update()
    return o, up
def inside(): sky('#5a1c34', '#7a2a44', '#8a3450', .55); expo(.7)
def food(kind, par=None, s=1.0):
    g = empty(parent=par); g.scale = (s,) * 3
    if kind == 'pizza': me = bpy.data.meshes.new('pz'); me.from_pydata([(0, -.5, 0), (.34, .42, 0), (-.34, .42, 0), (0, -.5, .06), (.34, .42, .06), (-.34, .42, .06)], [], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]); me.materials.append(mat('chz', '#ffc640', .5)); o = bpy.data.objects.new('pz', me); bpy.context.collection.objects.link(o); o.parent = g; tube([(-.36, .44, .04), (0, .48, .05), (.36, .44, .04)], .075, mat('crs', '#c8843a', .8), g); [cyl(.075, .03, (x, y, .07), mat('pep', '#c8302a', .5), parent=g) for x, y in ((.02, -.12), (.14, .2), (-.14, .22))]
    if kind == 'broc': S = mat('brs', '#8ac85a', .7); tube([(0, 0, -.3), (0, 0, .1)], .09, S, g); o = blob([((.18 * math.cos(a) * q, .18 * math.sin(a) * q, .2 + .08 * (1 - q)), (.13,) * 3) for a in [i * pi / 3 for i in range(6)] for q in (1, .2)], .025, 1, 'br'); o.data.materials.append(mat('brc', '#2f9a3a', .9, bump=1, bump_scale=30)); o.parent = g
    if kind == 'loop': _torus(.16, .07, (0, 0, 0), mat('lp', '#ff8a2a', .6, bump=.3), g)
    return g
class Stomach:
    """Big pink room with a fizzing green pool at z = 0."""
    def __init__(s, seed=1):
        inside(); N, K = 90, 130; vs = []
        for i in range(N):
            f = pi * i / (N - 1)
            for j in range(K): a = 2 * pi * j / K; r = 1 + .035 * math.sin(9 * a + 2.0 * math.sin(3 * f)) * math.sin(f) ** 2; vs.append((3.3 * r * math.sin(f) * math.cos(a), 1.2 + 5.9 * r * math.sin(f) * math.sin(a), 1.6 + 3.3 * r * math.cos(f)))
        me = bpy.data.meshes.new('st'); me.from_pydata(vs, [], [(i * K + j, i * K + (j + 1) % K, (i + 1) * K + (j + 1) % K, (i + 1) * K + j) for i in range(N - 1) for j in range(K)]); me.materials.append(pinkm()); [setattr(p, 'use_smooth', True) for p in me.polygons]; o = bpy.data.objects.new('st', me); bpy.context.collection.objects.link(o)
        _torus(.62, .20, (0, 1.2, 4.72), pinkm('#ff7a92'), None); cyl(.6, .05, (0, 1.2, 4.80), mat('hole', '#5a1426', .9))
        m, s.mp = water_mat('#7fe02a', 2.2, .7, .08, .08, 'acid'); b = m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = rgb('#8cf02a'); b.inputs['Emission Strength'].default_value = .55; box((8, 13, .02), (0, 1.2, 0), m)
        R = random.Random(seed); B = mat('bub', '#c8ff6a', .06, coat=1, emit=.5); s.b = [(ball(1, (0, 0, -9), B, seg=20), R.uniform(-2.2, 2.2), R.uniform(-1.4, 3.6), R.uniform(.05, .17), R.uniform(0, 3), R.uniform(.7, 1.3)) for _ in range(46)]
        s.f = [(food(k, None, z), x, y, a) for k, x, y, z, a in (('pizza', -1.25, 1.5, .9, .6), ('broc', 1.3, 1.9, .9, 1), ('loop', .75, .35, .9, 2), ('loop', 1.05, .7, .9, 3), ('loop', -.8, .25, .9, 4))]
        area((-1.3, -2.6, 3.2), (0, .5, 1.4), 2, 230, '#fff0e0'); area((0, 1.2, .25), (0, 1.2, 3), 3.5, 60, '#b8ff5a'); area((2, 2.5, 3.6), (0, 1, 1), 1.5, 60, '#ffc8d8')
    def up(s, t):
        s.mp.inputs['Location'].default_value = (.15 * t, .1 * t, .35 * t)
        for o, x, y, r, ph, f in s.b: q = (t * f + ph) % 1.0; o.location = (x, y, -.02 + .03 * q); g = r * ease(q / .7) * (1 if q < .9 else .01); o.scale = (max(.001, g),) * 3
        for g, x, y, a in s.f: g.location = (x, y, .05 + .03 * math.sin(t * 2.5 + a)); g.rotation_euler = (.12 * math.sin(t * 2 + a), .12 * math.cos(t * 1.7 + a), a + .2 * t)
# ---------- outside ----------
def nightsky(): sky('#131f58', '#2f4aa0', '#8a8fd0', .9, stars=1); sun((.7, 0, .6), 1.6, '#bcd0ff', .03)
def moon(loc, r): return nosh(ball(r, loc, mat('moonm', '#fff6d8', .9, emit=2.2), seg=40))
def bedroom(day=False):
    """Bed along x with its head at the left; window behind."""
    (sky('#3f92e0', '#9ccff4', '#f6ead8', .9) if day else nightsky()); W = mat('bw', '#f4cf7a' if day else '#6f86d0', .9, bump=.1, bump_scale=20); T = mat('bt', '#fffaf0', .5); [box(a, b, W) for a, b in (((7, .1, 1.35), (0, 1.6, .675)), ((7, .1, 2), (0, 1.6, 3.85)), ((2.9, .1, 1.5), (-2.1, 1.6, 2.1)), ((2.9, .1, 1.5), (2.45, 1.6, 2.1)))]; box((7, 7, .1), (0, 0, -.05), mat('bf', '#b0744a', .5, bump=.25, bump_scale=5, vary=.2)); [box(a, b, T, bevel=.01) for a, b in (((1.8, .16, .08), (.17, 1.56, 1.34)), ((1.8, .16, .08), (.17, 1.56, 2.86)), ((.08, .15, 1.44), (-.66, 1.56, 2.1)), ((.08, .15, 1.44), (1.0, 1.56, 2.1)), ((.05, .08, 1.5), (.17, 1.58, 2.1)), ((1.58, .07, .05), (.17, 1.58, 2.1)))]
    S = mat('bsw', '#ffe08a', .6, emit=.15 if day else .5); R = random.Random(4); [star5(None, (x, 1.52, z), .09, S, .2) for x, z in ((-1.5, 2.5), (-1.1, 3.0), (-2.0, 1.9), (1.6, 2.7), (2.0, 2.1), (1.4, 1.8), (-.4, 3.2), (.7, 3.2))]
    w = mat('bdw', '#e8a85a', .5, bump=.3, bump_scale=6, coat=.3); box((2.2, 1.3, .22), (.05, .35, .22), w, bevel=.03); box((.09, 1.36, 1.05), (-1.08, .35, .55), w, bevel=.05); box((.09, 1.36, .6), (1.18, .35, .35), w, bevel=.05); m = blob([((.05 + x, .35 + y, .42), (.62, .5, .13)) for x in (-.5, 0, .5) for y in (-.2, .2)], .04, 3, 'mtt'); m.data.materials.append(mat('mts', '#f6f8ff', .9, sheen=.4)); o = ball((.24, .36, .11), (-.78, .42, .60), mat('pil', '#ffffff', .9, sheen=.4)); day or moon((1.1, 40, 17.5), 3.6)
    if day: sun((.95, 0, .5), 2.6, '#ffe8c0', .012); expo(-.1)
    area((-1.6, -2.6, 2.5), (-.3, .2, .6), 1.6, 34 if day else 48, '#fff0dc' if day else '#ffd9a8')
def sleeper(mouth=False):
    """The kid on his back in bed, face turned a little to the camera."""
    g = empty((.34, .42, .66)); g.rotation_euler = (pi / 2, 0, -pi / 2); p = kid('wow'); p['root'].parent = g; p['root'].rotation_euler.z = -.60; shut(p); mouth and ball((.040, .016, .046), (0, .150, .068), mat('mth', '#4a1420', .6), p['head'], seg=24); q = blob([((.22 + x, .42 + y, .60), (.45, .36, .19)) for x in (-.22, .1, .45) for y in (-.16, .16)], .035, 4, 'qlt'); q.data.materials.append(mat('qlt', '#e8554d', .9, bump=.5, bump_scale=14, sheen=.5)); return p, g
def snooze(p, t): p['head'].rotation_euler = (-.05 + .03 * math.sin(t * 2.4), 0, 0); p['body'].scale = (1, 1 + .05 * math.sin(t * 2.4), 1)
# ---------- shots ----------
def s_hang():
    """Hook: one strand of spaghetti between her and the pool."""
    S = Stomach(); v = empty((0, .3, 4.7)); sp = tube([(.02, 0, .1), (-.03, 0, -.9), (.03, 0, -1.5), (0, .07, -2.10)], .032, mat('spg', '#ffe08a', .4, coat=.5, emit=.1), v); p = fairy('wow', .95); goggles(p); gogs(p, 0); p['root'].parent = v; p['root'].location = (0, .10, -3.75); p['root'].rotation_euler.z = pi; cam = Cam(36)
    def f(t, D):
        S.up(t); v.rotation_euler = (.03 * math.sin(t * 2.1), .17 * math.sin(t * 2.6), .25 * math.sin(t * 1.3)); drop = .28 * ease((t - 1.55) / .10) + .03 * math.exp(-max(0, t - 1.65) * 5) * math.sin((t - 1.65) * 22) * (t > 1.65); v.location.z = 4.7 - drop; [arm(p, i, 2.95, -.10, .12) for i in (0, 1)]
        for i, s in ((0, 1), (1, -1)): a = .5 * math.sin(t * 9 + i * pi); p['legs'][i].rotation_euler = (.35 + a, 0, 0); p['knees'][i].rotation_euler = (-.7 - .4 * math.sin(t * 9 + i * pi), 0, 0)
        p['head'].rotation_euler = (lerp(-.42, .05, ease((t - 2.3) / .3)), 0, .15 * math.sin(t * 2)); flutter(p, t, 3); blink_p(p, t, (.9, 2.6)); cam.put(lerp((.5, -3.5, .75), (.1, -2.9, 1.5), ease(t / D)), lerp((0, .3, 1.45), (0, .3, 1.75), ease(t / D)), None, .01, t)
    return f
def s_paid():
    """Straight to camera: one tiny coin."""
    S = Stomach(2); v = empty((0, .3, 4.45)); tube([(.02, 0, .1), (.0, 0, -.6), (.20, .05, -1.2), (.265, .09, -1.66), (.27, .09, -1.95)], .032, mat('spg', '#ffe08a', .4, coat=.5, emit=.1), v); p = fairy('sad', .95); goggles(p); gogs(p, 0); p['root'].parent = v; p['root'].location = (.06, .10, -3.45); p['root'].rotation_euler.z = pi; c = coinp(.13, p['elbows'][0]); c.location = (0, .05, -.36); cam = Cam(44)
    def f(t, D): S.up(t + 4); v.rotation_euler = (0, .05 * math.sin(t * 2.6), .1 * math.sin(t * 1.3)); arm(p, 1, 2.95, -.10, .12); k = ease((t - .15) / .3); arm(p, 0, .9 * k, .30, 1.25 * k); c.rotation_euler = (-2.1, .0, 0); [setattr(p['knees'][i], 'rotation_euler', (-.5 - .2 * math.sin(t * 4 + i), 0, 0)) for i in (0, 1)]; p['head'].rotation_euler = (.05, .10 * math.sin(pi * ease((t - .9) / .9)), lerp(-.45, .0, ease((t - .55) / .25))); flutter(p, t, 3); blink_p(p, t, (.55, 1.35, 1.6)); cam.put(lerp((.05, -2.3, 2.35), (.0, -1.9, 2.4), ease(t / D)), (.0, .3, 2.22), None, .006, t)
    return f
def s_night():
    """Over the rooftops."""
    nightsky(); moon((-16, 120, 48), 9); box((200, 200, .1), (0, 60, -.05), mat('ng', '#3f6f58', .95, bump=.6, bump_scale=3, vary=.3)); g = empty(); C = (('#8a7ac0', '#4a3f7a'), ('#c89a9a', '#6a3f5a'), ('#7aa0c8', '#34507a'), ('#c8b08a', '#5a4050')); [house(((i - 2) * 11 + (j % 2) * 5, 14 + j * 17, 0), *C[(i + j) % 4], g, seed=i + j * 5) for i in range(5) for j in range(3)]; p = fairy('happy', .95); w, st = wand(); pt((0, 0, 0), 0, '#ffffff'); L = pt((0, 0, 0), 60, '#ffe6a0', .2); G = glints(40, r=.03); fl = fill((0, 2, 5), 240, -5); cam = Cam(36)
    def pos(t): return Vector((lerp(-2.0, 1.2, ease(t / 2.05)), lerp(-.5, 5.5, t / 2.05), 5.5 + .8 * math.sin(t * 2.4) - .9 * t))
    def f(t, D):
        q = pos(t); place(p, q.x, q.y, -.55 + .2 * t, q.z); p['root'].rotation_euler.x = -.85; arm(p, 1, 2.6, .05, .1); arm(p, 0, .1, .2, .2); [setattr(p['legs'][i], 'rotation_euler', (-.1 + .15 * math.sin(t * 9 + i * pi), 0, 0)) for i in (0, 1)]; p['head'].rotation_euler = (.6, 0, 0); flutter(p, t); h = hnd(p, 1); w.location = h; w.rotation_euler = (-1.0, 0, -.4); L.location = h + Vector((0, -.3, .4))
        for i, o in enumerate(G): a = t - (i % 20) * .045 - .02 * (i // 20); o.location = pos(a) + Vector((.25 * math.sin(i * 7.1), .25 * math.cos(i * 3.3), .5 + .25 * math.sin(i * 5.7) - .5 * (t - a) ** 2)); o.scale = (max(.05, 1 - (t - a)),) * 3
        cam.put(lerp((.9, -6.2, 6.6), (.6, -3.6, 5.9), ease(t / D)), lerp((-.5, 2, 5.9), (.6, 6, 4.3), ease(t / D)), None, .02, t)
    return f
def s_list():
    """Three little boxes to tick."""
    nightsky(); moon((9, 60, 9.5), 7); M = cloud_mat(); [cloud((x, 9 + i, z), 1.8, M, i) for i, (x, z) in enumerate(((-3.2, -1.6), (2.8, -2.0), (0, -2.6)))]; p = fairy('happy', .95); place(p, 0, .5, pi, -.05); q = empty(); q.location = (0, -.05, .72); box((.86, .03, 1.02), (0, .02, 0), mat('clb', '#c8823a', .6), parent=q, bevel=.03); box((.76, .02, .88), (0, 0, -.02), mat('clp', '#fffdf2', .8), parent=q, bevel=.01); box((.26, .05, .08), (0, -.01, .48), mat('clm', '#b8c0c8', .25, .8), parent=q, bevel=.02); I = mat('ink', '#2a2a4a', .8); TK = mat('tkm', '#22b84a', .5, emit=.3); K = []
    for i, w in enumerate(('1 KID', '1 TOOTH', '1 COIN')): z = .24 - .27 * i; box((.13, .012, .13), (-.27, -.012, z), I, parent=q, bevel=.01); box((.10, .016, .10), (-.27, -.014, z), mat('clp', '#fffdf2', .8), parent=q); text(w, .115, (-.15, -.014, z), I, (pi / 2, 0, 0), q, .002, 'LEFT'); c = empty((-.27, -.03, z), q); tube([(-.05, 0, .01), (-.01, 0, -.045), (.075, 0, .08)], .018, TK, c, [.7, 1, .8]); K.append(c)
    fill((0, 0, 1.1), 70, -3, 1.8); G = glints(12); cam = Cam(38)
    def f(t, D):
        z = .04 * math.sin(t * 4); p['root'].location.z = -.05 + z; q.location.z = .72 + z; q.rotation_euler = (0, .02 * math.sin(t * 3), 0); [arm(p, i, .85, .10, .75) for i in (0, 1)]; flutter(p, t); p['head'].rotation_euler = (-.12 * (t < 1.7), .08 * math.sin(t * 4), 0); blink_p(p, t, (.3, 1.9))
        for i, c in enumerate(K): k = ease((t - (.12, .78, 1.42)[i]) / .12); c.scale = (max(.001, k * (1 + .6 * (1 - k))),) * 3
        burst(G, (.1, -.15, .40 + z), t, 1.45, .6); cam.put(lerp((.15, -2.9, 1.15), (.0, -2.5, 1.10), ease(t / D)), (0, 0, .98), None, .006, t)
    return f
def tpillow(): g = empty((-.13, -.06, .55)); o = blob([((.26, 0, .04), (.24, .17, .07)), ((.26, 0, .04), (.20, .20, .07))], .02, 4, 'tp'); o.data.materials.append(mat('tpl', '#8fd8f0', .9, sheen=.5)); o.parent = g; t = toothp(.11, g); t.location = (.26, -.03, .125); t.rotation_euler = (-pi / 2 + .5, 0, 0); return g
def s_empty():
    """She lifts the little pillow. No tooth."""
    bedroom(); k_, g = sleeper(); p = fairy('happy', .36); P = tpillow(); n = box((.17, .12, .006), (.13, -.10, .566), mat('npp', '#fff8d8', .8, emit=.1), (0, 0, .2)); text('OOPS', .035, (.13, -.10, .571), mat('ink', '#2a2a4a', .8), (0, 0, .2), None, .001); G = glints(8, r=.006); cam = Cam(44)
    def f(t, D): snooze(k_, t); k = ease((t - .25) / .35); P.rotation_euler = (0, -1.15 * k, 0); place(p, -.22, .10, pi - .75, .54 + .01 * math.sin(t * 6)); arm(p, 0, lerp(.7, 1.9, k), -.05, .3); arm(p, 1, lerp(.7, 1.2, k), .0, .3); p['head'].rotation_euler = (-.30, .12 * math.sin(t * 3), lerp(-.1, .45, ease((t - .9) / .3))); flutter(p, t); blink_p(p, t, (.75, 1.3)); cam.put(lerp((.15, -1.75, 1.15), (.05, -1.45, 1.05), ease(t / D)), (-.02, 0, .70), None, .004, t)
    return f
def paper(lines, s=1.0, tc='#2a4ab0'): return board(lines, (.62, .46), (0, 0, 0), '#fff8dc', 0, .12, tc, '#f0dca0')
def hold(p, o, d=.40, z=1.02, up=1.15, bend=.45, out=.12): x, y, zz = p['root'].location; yaw = p['root'].rotation_euler.z; o.location = (x - d * math.sin(yaw), y + d * math.cos(yaw), z + zz); o.rotation_euler = (0, 0, yaw - pi); [arm(p, i, up, out, bend) for i in (0, 1)]
def s_note():
    """The confession."""
    bedroom(); p = fairy('wow', .95); place(p, 0, .1, pi, .1); n = paper([('SORRY.', 1.0), ('I SWALLOWED', .62), ('IT.', .62)]); fill((0, -.2, 1.4), 60, -2.8, 1.6, '#ffe8c8'); cam = Cam(40)
    def f(t, D): k = ease((t - 1.25) / .3); hold(p, n, .44, 1.02 - .03 * k); p['head'].rotation_euler = (lerp(-.26, .02, k), lerp(.06 * math.sin(t * 5), .14, k), 0); flutter(p, t); blink_p(p, t, (1.25, 1.75, 1.95)); cam.put(lerp((.05, -2.9, 1.5), (0, -2.15, 1.50), ease(t / D)), (0, 0, lerp(1.30, 1.34, ease(t / D))), None, .006, t)
    return f
def s_rules():
    """Goggles down. Gloves on."""
    bedroom(); k_, g = sleeper(); p = fairy('happy', .46); goggles(p); G = glints(10, r=.008); fill((-.1, -.1, .9), 16, -1.6, 1.0); cam = Cam(46)
    def f(t, D): snooze(k_, t); place(p, -.05, -.05, pi + .12, .545); k = ease((t - .95) / .16); gogs(p, k); u = ease((t - .55) / .3) * (1 - ease((t - 1.3) / .25)); arm(p, 0, lerp(.35, 2.35, u), lerp(.45, -.15, u), lerp(1.3, 1.45, u)); arm(p, 1, lerp(.35, 2.35, u), lerp(.45, -.15, u), lerp(1.3, 1.45, u)); p['head'].rotation_euler = (.03 - .12 * math.exp(-max(0, t - 1.1) * 9) * (t > 1.1), lerp(0, .0, k), -.15 * (1 - k)); flutter(p, t); blink_p(p, t, (.4, 1.15)); burst(G, (-.05, -.25, 1.22), t, 1.1, .25, .5); cam.put(lerp((.1, -1.75, 1.15), (-.02, -1.35, 1.12), ease(t / D)), (-.05, 0, 1.0), None, .004, t)
    return f
def s_breath():
    """In... and hold."""
    bedroom(); k_, g = sleeper(); p = fairy('happy', .46); goggles(p); gogs(p, 1); fill((-.1, -.1, .9), 16, -1.6, 1.0); cam = Cam(52)
    def f(t, D): snooze(k_, t); place(p, -.05, -.05, pi, .545); k = ease((t - .1) / .75); puffc(p, ease((t - .75) / .2)); p['body'].scale = (1 + .12 * k, 1 + .16 * k, 1 + .03 * k); p['body'].rotation_euler.x = -.10 * k; [arm(p, i, .3 - .3 * k, lerp(.1, .75, k), .5) for i in (0, 1)]; p['head'].rotation_euler = (lerp(0, .22, k) - .24 * ease((t - .85) / .15), .03 * math.sin(t * 50) * (t > 1.0), 0); flutter(p, t, 11 + 4 * k); cam.put(lerp((.0, -1.45, 1.17), (-.03, -1.15, 1.16), ease(t / D)), (-.05, 0, 1.10), None, .003 + .006 * (t > 1), t)
    return f
def s_dive():
    """Hup."""
    bedroom(); k_, g = sleeper(True); p = fairy('happy', .34); goggles(p); gogs(p, 1); puffc(p, 1); G = glints(40, r=.007); E = glints(14, r=.012); fill((-.5, -.1, .9), 16, -1.5, 1.0); cam = Cam(44); bpy.context.view_layer.update(); M = k_['head'].matrix_world @ Vector((0, .18, .07)); A = Vector((.28, -.05, .84))
    def pos(t): k = max(0, min(1, (t - .30) / .55)); return A.lerp(M, k) + Vector((0, -.10 * math.sin(pi * k), (.30 * math.sin(pi * k)) - .05 * ease(t / .25) * (k == 0)))
    def f(t, D):
        snooze(k_, 0); k = max(0, min(1, (t - .30) / .55)); q = pos(t); s = .34 * (1 - .82 * ease((k - .25) / .75)); p['root'].scale = (s if t < .86 else .0001,) * 3; yaw = pi / 2; p['root'].location = q; p['root'].rotation_euler = (0, 0, yaw); d = (pos(t + .02) - pos(t - .02)); p['root'].rotation_euler = (0, -0, yaw) if k == 0 else (-lerp(.3, 2.6, k), 0, yaw); [arm(p, i, lerp(.3, 2.9, ease(k / .2)), -.1, .1) for i in (0, 1)]; flutter(p, t)
        for i, o in enumerate(G): a = t - (i % 20) * .02; o.location = pos(a) + Vector((.05 * math.sin(i * 7), .05 * math.cos(i * 3), .05 * math.sin(i * 5))) if .3 < a and t - a < .5 and a < .9 else (0, 0, -99); o.scale = (max(.05, 1 - 2.2 * (t - a)),) * 3
        burst(E, M, t, .87, .22, .45); cam.put(lerp((.05, -2.05, 1.35), (-.50, -1.25, 1.12), ease((t - .3) / .7)), lerp((-.10, 0, .98), (-.62, .2, .82), ease((t - .3) / .6)), None, .004, t)
    return f
ZERO = lambda s: (0, s, 0)
def s_throat():
    """Best slide in the house."""
    inside(); o, up = gut(ZERO, (-6, 34), 1.15, 420, 44, .16, 1.0); p = fairy('wow', .95); goggles(p); gogs(p, 1); area((-.5, -2.6, .8), (0, 0, 0), .8, 42, '#fff0e0'); area((0, 9, 0), (0, 0, 0), 1, 45, '#ffb0c0'); cam = Cam(30)
    def f(t, D): o.location.y = (t * 15) % 2.0 - 2; y = lerp(1.6, .5, t / D); place(p, .12 * math.sin(t * 7), y, pi, -.72 + .06 * math.sin(t * 9)); p['root'].rotation_euler.x = .18; [(setattr(p['legs'][i], 'rotation_euler', (1.15 + .15 * math.sin(t * 20 + i * 2), 0, (-.35, .35)[i])), setattr(p['knees'][i], 'rotation_euler', (-.35, 0, 0)), arm(p, i, 2.7 + .2 * math.sin(t * 22 + i * 2), -.35, .2)) for i in (0, 1)]; p['head'].rotation_euler = (.05, .08 * math.sin(t * 9), 0); flutter(p, t); cam.put((.1, -2.7, .25), (0, 0, .10), None, .03, t, .25 * math.sin(t * 3))
    return f
def s_stomach():
    """Out of the top, brakes on."""
    S = Stomach(3); p = fairy('wow', .80); goggles(p); gogs(p, 1); cam = Cam(30)
    def f(t, D): S.up(t + 2); k = ease(t / .5); q = max(0, t - .5); z = lerp(4.6, .55, k) - .22 * math.exp(-q * 4) * math.sin(q * 11) * (q > 0) + .03 * math.sin(t * 5); place(p, .04 * math.sin(t * 5), lerp(1.2, .6, k), pi, z); a = .6 * math.sin(t * 24) * math.exp(-q * 2); [(arm(p, i, 1.2 + (a if i else -a), .55, .2), setattr(p['legs'][i], 'rotation_euler', (.7 * (1 - ease(q / .8)) + (a if i else -a) * .4, 0, 0)), setattr(p['knees'][i], 'rotation_euler', (-.9 + .4 * ease(q / .8), 0, 0))) for i in (0, 1)]; p['head'].rotation_euler = (-.30 * ease(q / .3), 0, 0); flutter(p, t, 15); cam.put(lerp((.4, -2.9, 1.3), (.2, -2.5, 1.55), ease(t / D)), lerp((0, .8, 2.4), (0, .7, 1.25), ease(t / .6)), None, .01, t)
    return f
def s_acid():
    """She tests it with her wand. She used to have a wand."""
    S = Stomach(4); p = fairy('wow', .95); goggles(p); gogs(p, 0); w, st = wand(1.1); SM = soft('#d8ff9a', .55, .5); PU = [nosh(ball(1, (0, 0, -9), SM, seg=20)) for _ in range(12)]; fill((0, 0, 1.6), 45, -2.0, 1.2); cam = Cam(40); ROD = w.children[0]
    def f(t, D):
        S.up(t + 3); z = .42 + .03 * math.sin(t * 5); place(p, -.12, .35, pi + .25, z); flutter(p, t); dip = ease((t - .35) / .4) * (1 - ease((t - 1.45) / .35)); rise = ease((t - 1.45) / .35); arm(p, 0, lerp(lerp(1.2, .55, dip), 1.25, rise), .05, lerp(lerp(.6, .1, dip), .85, rise)); arm(p, 1, .25, .45, .8); h = hnd(p, 0); d = Vector((.15, -.25, -1)).lerp(Vector((.0, -.15, 1)), rise) if t > .3 else Vector((.1, -.5, .2)).lerp(Vector((.15, -.25, -1)), ease(t / .3)); w.location = h; w.rotation_euler = d.normalized().to_track_quat('Z', 'Y').to_euler(); gone = ease((t - .8) / .5); st.scale = (max(.001, 1 - gone), .6 * max(.001, 1 - gone), max(.001, 1 - gone)); ROD.scale.z = 1 - .55 * gone; ROD.location.z = .21 * (1 - .55 * gone)
        for i, o in enumerate(PU): q = (t - .8 - i * .07) / .8; o.location = (h.x + .10 + .10 * math.sin(i * 4), h.y - .15, .1 + 1.0 * q) if 0 < q < 1 else (0, 0, -9); o.scale = (.05 + .15 * q,) * 3
        p['head'].rotation_euler = (lerp(-.38, -.05, rise), .0, lerp(.25, lerp(.25, -.25, ease((t - 2.35) / .25)), rise)); [setattr(p['knees'][i], 'rotation_euler', (-.6 - .5 * ease((t - .9) / .3), 0, 0)) for i in (0, 1)]; blink_p(p, t, (1.9, 2.1, 2.9)); cam.put(lerp((.35, -2.7, 1.45), (.1, -2.2, 1.70), ease(t / D)), lerp((0, .3, .95), (0, .3, 1.50), ease((t - 1.0) / 1.2)), None, .008, t)
    return f
def s_notooth():
    """Broccoli, though."""
    S = Stomach(5); p = fairy('sad', .95); goggles(p); gogs(p, 1); b = food('broc', None, .75); fill((0, 0, 1.6), 45, -2.0, 1.2); cam = Cam(44)
    def f(t, D): S.up(t + 6); place(p, 0, .35, pi, .40 + .03 * math.sin(t * 5)); flutter(p, t); k = ease(t / .2); arm(p, 0, lerp(.4, 1.35, k), .35, .95); arm(p, 1, .55, .55, 1.3); h = hnd(p, 0); b.location = h + Vector((0, -.05, .22)); b.rotation_euler = (0, .2 * math.sin(t * 6), t); p['head'].rotation_euler = (0, .0, .28 * math.sin(pi * 2 * ease((t - .2) / .75))); blink_p(p, t, (.55,)); cam.put(lerp((.1, -2.3, 1.75), (.05, -2.05, 1.75), t / D), (.03, .3, 1.55), None, .006, t)
    return f
WIND = lambda s: (1.5 * math.sin(s * .42), s, .9 * math.sin(s * .31 + 1))
def s_gut():
    """A flying tour."""
    inside(); gut(WIND, (-8, 34), 1.15, 420, 44, .15, 1.4, '#ffa2a0'); p = fairy('happy', .80); goggles(p); gogs(p, 1); L1 = area((0, 0, 0), (0, 1, 0), .8, 40, '#fff0e0'); L2 = area((0, 0, 0), (0, 1, 0), .8, 26, '#ffc0d0'); cam = Cam(28)
    def f(t, D): s = 1 + 11 * t; a = Vector(WIND(s)); b = Vector(WIND(s + 2.6)); d = Vector(WIND(s + .6)) - a; yaw = -math.atan2(d.x, d.y); p['root'].location = a + Vector((0, -.5, -.35)); p['root'].rotation_euler = (-1.05, 0, yaw); arm(p, 0, 2.75, .22, .1); arm(p, 1, 2.75, .22, .1); [setattr(p['legs'][i], 'rotation_euler', (-.1 + .25 * math.sin(t * 22 + i * pi), 0, 0)) for i in (0, 1)]; p['head'].rotation_euler = (.85, .1 * math.sin(t * 5), 0); flutter(p, t); aim(L1, b + Vector((-.4, .3, .5)), a); aim(L2, a + Vector((0, -3, .2)), a + Vector((0, -6, 0))); cam.put(b + Vector((.15, 0, .10)), a + Vector((0, .2, .05)), None, .02, t, .12 * math.sin(t * 4))
    return f
def s_twenty():
    """Uncoiled, next to the kid it belongs to."""
    expo(.55); sky('#2f9ae8', '#8ad0f8', '#e8f6ff', 1.0); sun((.7, 0, .5), 4.0, '#fff4dc', .02); box((60, 60, .1), (0, 10, -.05), mat('stf', '#f8e0a0', .9)); M = mat('hose', '#ff94a4', .35, coat=.6, emit=.1); k = kid('wow', .68); place(k, -.62, 0, pi - .5); T = 6.1; co = [(.62 + (.42 - .01 * i / 4) * math.cos(i * .35), .25 + .42 * math.sin(i * .35), .10 + .0035 * i) for i in range(50)]; tube(co, .105, M); rig = empty((.55, 0, .15)); o = tube([(.06 * math.sin(i * .9), 0, T * i / 24) for i in range(25)], .115, M, rig); [_torus(.118, .018, (.06 * math.sin(z * 3.54), 0, z), mat('hsr', '#ff6f88', .4, coat=.5), rig) for z in [i * .22 for i in range(1, 27)]]; R_ = mat('rul', '#ffe25a', .6); K = mat('ruk', '#2a2a34', .6); ru = empty((1.02, .05, 0)); box((.22, .05, T + .1), (0, 0, T / 2), R_, parent=ru, bevel=.01); [box((.10 if i % 5 else .18, .06, .025), (-.02, -.003, i * .3048), K, parent=ru) for i in range(1, 21)]; [text('%d ft' % n, .30, (-.98, -.1, n * .3048 - .05), mat('lbl', '#ffffff', .5, emit=.6), (pi / 2, 0, 0), ru, .01) for n in (5, 10, 15)]; tx = text('20 FEET', .50, (-.95, -.1, 6.55), mat('lbl2', '#ffe25a', .5, emit=.9), (pi / 2, 0, 0), ru, .02); fill((0, 0, 2.5), 160, -6, 3); cam = Cam(36)
    def f(t, D): u = ease(t / .75); rig.scale = (1, 1, max(.02, u)); ru.scale = (1, 1, max(.02, u)); k['head'].rotation_euler = (.55 * u, 0, -.3); [arm(k, i, .3 + .5 * u, .3, .5) for i in (0, 1)]; tx.scale = (max(.001, ease((t - .65) / .15)),) * 3; cam.put(lerp((.1, -5.2, 1.5), (.2, -7.9, 2.7), u), lerp((.1, 0, 1.3), (.2, 0, 3.5), u), None, .006, t)
    return f
def s_squeeze():
    """Less room than advertised."""
    inside(); o, up = gut(ZERO, (-5, 14), 1.15, 260, 52, .13, 1.4, '#ffa2a0'); p = fairy('wow', .95); goggles(p); gogs(p, 1); area((-.4, -2.3, .6), (0, 0, 0), .7, 34, '#fff0e0'); area((0, 5, 0), (0, 0, 0), 1, 30, '#ffb0c0'); cam = Cam(34)
    def f(t, D): k = ease((t - .15) / .30) * (1 - .35 * ease((t - .75) / .15) * (1 - ease((t - .9) / .15))); up(lambda s: 1 - .60 * k * math.exp(-((s - .55) / .75) ** 2)); place(p, 0, .5, pi, -.98 + .05 * k); p['root'].scale = (.95 * (1 - .22 * k), .95, .95 * (1 - .10 * k)); [arm(p, i, .5 + .5 * k, .5 * (1 - k), 1.1 + .5 * k) for i in (0, 1)]; puffc(p, .9 * k); p['head'].rotation_euler = (.05, .05 * math.sin(t * 40) * k, 0); p['head'].scale = (1.45 * (1 + .10 * k), 1.45, 1.45 * (1 - .05 * k)); flutter(p, t, 4); blink_p(p, t, (.45, 1.1)); cam.put(lerp((.05, -2.5, .2), (0, -2.0, .22), ease(t / D)), (0, .3, .12), None, .006 + .012 * k, t)
    return f
def rays(par, n=8, r=.5): m = mat('ray', '#fff6c8', .3, emit=4); g = empty(parent=par); [tube([(r * .3 * math.cos(a), 0, r * .3 * math.sin(a)), (r * (1 if i % 2 else .6) * math.cos(a), 0, r * (1 if i % 2 else .6) * math.sin(a))], r * .035, m, g, [1, .1]) for i, a in enumerate([2 * pi * i / n for i in range(n)])]; return g
def s_shiny():
    """A glint around the bend."""
    inside(); P = lambda s: (0, s, 0); gut(P, (-5, 16), 1.2, 300, 48, .15, 1.4, '#ffa2a0'); ball(1.6, (0, 15.5, 0), pinkm('#ffa2a0')); p = fairy('happy', .95); goggles(p); gogs(p, 1); T = toothp(.42); T.location = (.28, 6.0, -.55); ry = rays(None, 8, .75); L = pt((.28, 5.6, -.2), 30, '#fff0b0', .2); area((-.3, -2.4, .7), (0, 0, 0), .7, 40, '#fff0e0'); cam = Cam(32)
    def f(t, D): g = .55 + .45 * abs(math.sin(t * 4.5)); ry.location = (.32, 5.7, -.40); ry.scale = (g,) * 3; ry.rotation_euler.y = t * .8; L.data.energy = 30 + 50 * g; a = ease((t - .55) / .25); place(p, -.38, .25, lerp(pi - .15, .05, ease((t - .35) / .35)), -.98 + .04 * math.sin(t * 5)); arm(p, 0, 1.55 * a, .05, .05); arm(p, 1, .4, .3, .8); p['head'].rotation_euler = (0, 0, -.25 * a); flutter(p, t, 5); k = ease((t - 1.1) / .9); cam.put(lerp((.10, -2.5, .25), (.20, -.5, .05), k), lerp((0, 1, -.05), (.25, 5, -.42), ease((t - .5) / .8)), None, .008, t)
    return f
def s_grab():
    """Got it!"""
    inside(); gut(ZERO, (-5, 16), 1.2, 300, 48, .15, 1.4, '#ffa2a0'); p = fairy('happy', .95); goggles(p); gogs(p, 0); T = toothp(.36); ry = rays(None, 10, .55); G = glints(18); area((-.4, -2.3, .6), (0, 0, 0), .7, 40, '#fff0e0'); area((0, 5, 0), (0, 0, 0), 1, 30, '#ffb0c0'); L = pt((0, -.1, .8), 14, '#fff0b0', .2); cam = Cam(33)
    def f(t, D): k = ease((t - .12) / .22); b = math.exp(-max(0, t - .34) * 6) * math.sin(max(0, t - .34) * 20); place(p, 0, .5, pi + .15 * math.sin(t * 5), lerp(-1.15, -1.02, k) + .05 * b); [arm(p, i, lerp(1.1, 2.75, k), lerp(-.1, -.02, k), .15) for i in (0, 1)]; T.location = lerp((0, .0, -.25), (0, .28, .80), k); T.rotation_euler = (0, .15 * math.sin(t * 6), .3 * math.sin(t * 4)); ry.location = (0, .50, .86); ry.scale = (max(.001, k * (1 + .15 * math.sin(t * 9))),) * 3; ry.rotation_euler.y = t; burst(G, (0, .1, .85), t, .32, .8, .7); [setattr(p['knees'][i], 'rotation_euler', (-.8 * k * (i == 0), 0, 0)) for i in (0, 1)]; p['head'].rotation_euler = (.12, 0, 0); flutter(p, t, 9); blink_p(p, t, (.9,)); cam.put(lerp((.05, -2.3, .15), (0, -2.55, .15), ease(t / .5)), (0, .3, .06), None, .008, t)
    return f
def s_oneway():
    """Smile. Look. Oh."""
    inside(); gut(ZERO, (-5, 16), 1.25, 300, 48, .13, 1.4, '#ffa2a0'); H, W_ = fairy('happy', .95), fairy('wow', .95); X = empty((.34, .1, .70)); X.scale = (.82,) * 3; box((.72, .08, .40), (0, 0, 0), mat('exg', '#12a050', .5, emit=.9), parent=X, bevel=.03); wm = mat('exw', '#ffffff', .4, emit=1.6); text('EXIT', .17, (-.0, -.045, .07), wm, (pi / 2, 0, 0), X, .004); tube([(-.18, -.05, -.10), (.14, -.05, -.10)], .016, wm, X); tube([(.08, -.05, -.04), (.17, -.05, -.10), (.08, -.05, -.16)], .016, wm, X); [cyl(.01, .5, (x, 0, .42), mat('exc', '#8a9098', .3, .8), parent=X) for x in (-.25, .25)]; T = toothp(.28); [goggles(p) for p in (H, W_)]; area((-.4, -2.4, .6), (0, 0, 0), .7, 42, '#fff0e0'); area((0, 5, 0), (0, 0, 0), 1, 30, '#ffb0c0'); pt((.44, -.2, .55), 5, '#5affa0', .2); cam = Cam(33)
    def f(t, D):
        sw = t > .80
        for p, on in ((H, not sw), (W_, sw)): place(p, -.20, .4, pi + .1, -1.02 + .03 * math.sin(t * 4)); p['root'].scale = ((.95 if on else .0001),) * 3; gogs(p, 0); [arm(p, i, .95, -.12, 1.1) for i in (0, 1)]; lk = ease((t - .45) / .25); bk = ease((t - 1.75) / .2); p['head'].rotation_euler = (lerp(0, .22, lk * (1 - bk)), .0, lerp(0, .60, lk * (1 - bk))); flutter(p, t, 5); blink_p(p, t, (.8, 1.45, 1.75, 2.1))
        T.location = (-.20, -.06, -.12 + .03 * math.sin(t * 4)); T.rotation_euler = (0, .1, .2); cam.put(lerp((.05, -2.7, .15), (.0, -2.15, .22), ease(t / D)), lerp((0, .3, .10), (.0, .3, .20), ease(t / D)), None, .006, t)
    return f
def s_notshow():
    """Please stand by."""
    sky('#ffffff', '#ffffff', '#ffffff', .8); C = ('#f2f2f2', '#ffd52a', '#2ac8e0', '#3ac85a', '#e04ac8', '#e8382f', '#2f5ae0'); [box((.36, .1, 4.4), ((i - 3) * .36, .6, 1.3), mat('cb%d' % i, c, .6, emit=.35)) for i, c in enumerate(C)]; box((4, 2.4, .3), (0, .0, -.20), mat('tbl', '#3a3f5a', .5, coat=.3), bevel=.05); b = board([('WE INTERRUPT', .74), ('THIS TRIP', 1.0)], (1.28, .62), (0, .12, 1.42), '#1f2440', 0, .17, '#ffffff', '#ffd52a'); d = rduck()[0]; d.location = (0, -.25, .02); d.scale = (1.55,) * 3; fill((0, 0, .8), 120, -3.4, 2); cam = Cam(36)
    def f(t, D): d.rotation_euler = (0, .08 * math.sin(t * 7), .35 * math.sin(t * 2.2)); q = (t * 1.4) % 1; d.location.z = .02 + .10 * math.sin(pi * min(1, q / .35)) * (q < .35); b.rotation_euler.y = .015 * math.sin(t * 5); cam.put(lerp((0, -3.1, 1.15), (0, -2.8, 1.12), ease(t / D)), (0, 0, .95), None, .004, t)
    return f
def waker(face='happy'): p = kid(face, .72); place(p, -.20, .28, pi, .52 - .86 * .72 + .08); sit(p, .12, -.25, 1.42); q = blob([((-.2 + x, -.12 + y, .58), (.28, .30, .15)) for x in (-.22, 0, .22) for y in (-.18, .10)], .03, 4, 'qlt'); q.data.materials.append(mat('qlt', '#e8554d', .9, bump=.5, bump_scale=14, sheen=.5)); return p
def s_coin():
    """Morning. A coin!"""
    bedroom(True); p = waker(); c = coinp(.20); G = glints(14, r=.010); cam = Cam(44)
    def f(t, D): k = ease((t - .45) / .3); arm(p, 0, lerp(.7, 1.75, k), -.05, lerp(.9, .65, k)); arm(p, 1, lerp(.7, 1.1, k), .15, 1.1); h = hnd(p, 0); c.location = h + Vector((.0, -.03, .10)); c.rotation_euler = (0, 0, .5 * math.sin(t * 5)); p['head'].rotation_euler = (.05, .06 * math.sin(t * 4), .28 * k); burst(G, c.location, t, .75, .32, .7); blink_p(p, t, (.2, 1.4)); p['root'].location.z = .52 - .86 * .72 + .08 + .02 * abs(math.sin(t * 7)) * k; cam.put(lerp((.15, -2.1, 1.25), (0, -1.75, 1.20), ease(t / D)), (-.12, .1, .98), None, .005, t)
    return f
def s_chew():
    """And some advice."""
    bedroom(True); p = waker('wow'); n = paper([('NEXT TIME,', .78), ('CHEW.', 1.15)], tc='#8a3ae0'); n.scale = (.72,) * 3; tt = toothp(.06); tt.location = (0, 0, -9); cam = Cam(44)
    def f(t, D): k = ease((t - 1.45) / .25); x, y, z = p['root'].location; [arm(p, i, 1.15, .02, .55) for i in (0, 1)]; n.location = (x, y - .36, .86 + .01 * math.sin(t * 3)); p['head'].rotation_euler = (lerp(-.22, .05, k), lerp(0, .12, k), 0); blink_p(p, t, (.5, 1.5, 2.0)); cam.put(lerp((-.1, -2.0, 1.25), (-.2, -1.55, 1.14), ease(t / D)), (-.2, .1, 1.0), None, .005, t)
    return f
def s_cta():
    """Bubble bath. She's earned it."""
    sky('#bfe6f4', '#dff4fa', '#ffffff', .8); M = checker('tile', rgb('#9fe0e0'), rgb('#ffffff'), 2.2) if 0 else mat('tl', '#9adcd8', .25, coat=.6); G_ = mat('grt', '#f4fbfa', .8); box((8, .1, 6), (0, 1.5, 3), M); boxes([((8, .02, .025), (0, 1.445, z * .42)) for z in range(1, 14)] + [((.025, .02, 6), ((x - 7) * .42, 1.445, 3)) for x in range(15)], G_); box((8, 7, .1), (0, -1.5, -.05), mat('bfl', '#e8c89a', .5, bump=.2, bump_scale=5, vary=.15)); tb = lathe([(0, .12), (.60, .14), (.80, .40), (.88, .82), (.95, .84), (.95, .90), (.84, .90), (.76, .45), (0, .22)], mat('tub', '#ffffff', .12, coat=1), (0, .2, 0), seg=72); tb.scale = (1.12, .72, 1); [ball((.09, .09, .10), (x, y, .07), gold(), seg=20) for x in (-.55, .55) for y in (-.05, .5)]
    F = mat('foam', '#ffffff', .25, sss=.3, coat=.5, emit=.12); R = random.Random(2); [ball(r, (x, y, .86 + r * .35), F, seg=18) for x, y, r in [(R.uniform(-.88, .88), R.uniform(-.28, .66), R.uniform(.07, .17)) for _ in range(95)] if (x / .95) ** 2 + ((y - .2) / .58) ** 2 < 1]; p = fairy('happy', .95); place(p, -.12, .28, pi, .02); d = rduck()[0]; d.scale = (.85,) * 3; T = toothp(.17); T.location = (-.86, .05, 1.02); bt = empty((0, -.50, .50)); box((1.16, .09, .34), (0, 0, 0), mat('phr', '#e8202c', .35, coat=.5, emit=.3), parent=bt, bevel=.12); text('SUBSCRIBE', .165, (0, -.05, -.003), mat('wht', '#ffffff', .4, emit=.8), (pi / 2, 0, 0), bt, .005)
    B = mat('bbl', '#e8fbff', .03, coat=1); B.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .35; BB = [(nosh(ball(R.uniform(.03, .08), (0, 0, -9), B, seg=20)), R.uniform(-.9, .9), R.uniform(0, 3), R.uniform(.25, .5)) for _ in range(14)]; br = empty(); cyl(.016, .42, (0, 0, .0), mat('brh', '#d8984a', .5), parent=br); box((.07, .07, .16), (0, .03, .26), mat('brb', '#ffffff', .9), parent=br, bevel=.02); ball((.15, .15, .09), (0, 0, .395), F, p['head'], seg=24); ball((.10, .10, .08), (.05, .02, .46), F, p['head'], seg=24); fill((0, 0, 1.2), 190, -3.6, 2.2); cam = Cam(38)
    def f(t, D):
        p['root'].location.z = .02 + .01 * math.sin(t * 3); s = ease((t - 2.1) / .3); arm(p, 0, lerp(1.35, 2.5, s), lerp(.1, -.35, s) + .2 * math.sin(t * 11) * s, .3); arm(p, 1, 1.55 + .15 * math.sin(t * 12), -.1, 1.2); h = hnd(p, 1); br.location = h; br.rotation_euler = (.3, .5 + .2 * math.sin(t * 12), 0); p['head'].rotation_euler = (.04, .07 * math.sin(t * 3), lerp(-.2, .05, s)); flutter(p, t, 4); blink_p(p, t, (.6, 1.3, 2.6, 3.5)); d.location = (.60, -.02, .95 + .02 * math.sin(t * 4)); d.rotation_euler = (0, .1 * math.sin(t * 3), -.4); b = math.exp(-max(0, t - .5) * 4) * math.sin(max(0, t - .5) * 18); bt.scale = (1 + .07 * b,) * 3
        for o, x, ph, v in BB: q = ((t * v + ph) % 1.5) / 1.5; o.location = (x + .06 * math.sin(t * 3 + ph * 5), .0, 1.0 + 1.5 * q); o.scale = (min(1, q * 6) * (q < .95) + .01,) * 3
        cam.put(lerp((.25, -4.2, 1.35), (.05, -3.6, 1.30), ease(t / D)), (0, 0, 1.08), None, .005, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
