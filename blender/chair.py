"""Episode: He Dropped His Only Way Down (Larry Walters, 1982).  Usage: python chair.py SHOT OUT_DIR [first] [last] [step] [--draft]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from kitten import car, grass
FPS = 24
SHOTS = {'hook': 5.76, 'truck': 2.72, 'dream': 2.92, 'tie': 2.95, 'pack': 4.1, 'launch': 4.25, 'up': 2.7, 'cold': 4.0, 'planes': 3.0, 'sink': 3.45, 'dark': 2.43, 'arrest': 5.9, 'knot': 4.18, 'cta': 2.62}
FAST = {'launch', 'cta', 'dark'}
CALM = {'launch': [(0, 2.6)], 'cta': [(0, 1.5)], 'dark': [(1.3, 9)]}
LAWN = {'tie', 'pack', 'knot', 'cta'}
DAY = ('#1f6fd6', '#6fb3f0', '#dcefff')
LARRY = dict(shirt='#c8452f', pants='#3f5f8f', hair='#5a3820', stache='#5a3820', collar='#e8583f', skin='#e8b08c')

def larry(mood='happy', **kw):
    p = person(face=mood, **{**LARRY, **kw}); lids(p); return p

def lawn_chair():
    """Folding aluminium chair, seat top at z = .42, facing +Y."""
    g = empty(name='chair'); A = mat('alu', '#d5dade', .22, .95); G = mat('web1', '#2f9e5b', .7, bump=.4, bump_scale=120); W = mat('web2', '#f5f2e6', .7, bump=.4, bump_scale=120)
    for s in (1, -1):
        x = s * .30; tube([(x, .27, .0), (x, .10, .22), (x, -.16, .40)], .014, A, g); tube([(x, -.27, .0), (x, -.05, .22), (x, .26, .41)], .014, A, g); tube([(x, -.16, .40), (x, .26, .41)], .014, A, g)
        tube([(x, -.18, .38), (x, -.27, .72), (x, -.33, 1.05)], .014, A, g); tube([(x, .25, .41), (x, .24, .63), (x, .12, .655), (x, -.25, .66)], .012, A, g); box((.055, .40, .025), (x, .01, .67), mat('armrest', '#f5f2e6', .5), parent=g, bevel=.01)
    tube([(-.3, -.33, 1.05), (.3, -.33, 1.05)], .014, A, g); tube([(-.3, .26, .41), (.3, .26, .41)], .014, A, g); tube([(-.3, -.27, 0), (.3, -.27, 0)], .012, A, g); tube([(-.3, .27, 0), (.3, .27, 0)], .012, A, g)
    for i in range(6): box((.066, .43, .006), (-.235 + i * .094, .05, .418), (G, W)[i % 2], parent=g); box((.066, .006, .64), (-.235 + i * .094, -.262, .73), (G, W)[i % 2], (.21, 0, 0), g)
    for i in range(4): box((.6, .05, .006), (0, -.1 + i * .1, .423), (G, W)[i % 2], parent=g)
    for i in range(6): box((.6, .006, .05), (0, -.200 - i * .021, .47 + i * .10), (G, W)[i % 2], (.21, 0, 0), g)
    return g

def gun(parent=None):
    """Chunky toy-like pellet pistol, barrel along +Y."""
    g = empty(parent=parent, name='gun'); B = mat('gunm', '#23272e', .3, .6); W = mat('grip', '#8a4b22', .5); box((.032, .25, .045), (0, .09, .03), B, parent=g, bevel=.008); cyl(.011, .06, (0, .235, .035), B, parent=g, rot=(pi / 2, 0, 0)); box((.03, .06, .13), (0, -.01, -.045), W, (.25, 0, 0), g, .01); _torus(.026, .005, (0, .055, -.012), B, g, (0, pi / 2, 0)); return g

CARRY = [('#fbf4e4', 5), ('#ff6b57', 2), ('#ffd23f', 2), ('#7cc6f2', 2)]
class Balloons:
    """42 weather balloons in tiers above a point; every balloon can grow, sway or pop."""
    def __init__(s, parent, n=42, z=2.80, r=.46, seed=4):
        R = random.Random(seed); s.g = empty((0, 0, 0), parent, 'balloons'); ms = []
        for c, k in CARRY: m = mat('bal', c, .18, coat=.6, sss=.35); ms += [m] * k
        base = {}
        for m in dict.fromkeys(ms):
            o = lathe([(0, -1.18), (.05, -1.17), (.035, -1.10), (.30, -.96), (.66, -.66), (.90, -.24), (.96, .12), (.86, .50), (.60, .80), (.28, .97), (0, 1.02)], m, (0, 0, -500), seg=40); base[m] = o.data
        st = mat('string', '#f7f4ea', .8); s.items = []; P = []
        tiers = [(3, .55), (7, 1.05), (9, 1.35), (9, 1.35), (7, 1.05), (5, .68), (2, .25)]; k = 0
        for j, (q, rad) in enumerate(tiers):
            for i in range(q):
                if k >= n: break
                a = 2 * pi * (i + .5 * (j % 2)) / q + R.uniform(-.12, .12); P.append((rad * math.cos(a), rad * math.sin(a) * .85, z + j * .74 + R.uniform(-.1, .1))); k += 1
        for i, p in enumerate(P):
            o = bpy.data.objects.new('bal', base[ms[(i * 7 + i // 5) % len(ms)]]); bpy.context.collection.objects.link(o); o.parent = s.g; o.location = p; q = r * R.uniform(.9, 1.1); o.scale = (q,) * 3; o.rotation_euler = (p[1] * -.18, p[0] * .18, R.uniform(0, 6))
            t = tube([(0, 0, 1.92), (p[0] * .6, p[1] * .6, 1.92 + (p[2] - 1.92) * .45), (p[0], p[1], p[2] - 1.15 * q)], .0045, st, s.g); s.items.append((o, t, p, q, R.uniform(0, 6)))
        for x in (.30, -.30): [tube([(x, y, .66), (x * .62, y * .62, 1.25), (0, 0, 1.93)], .006, st, s.g) for y in (.2, -.26)]
    def sway(s, t, a=.03):
        for o, l, p, q, ph in s.items: o.location = (p[0] + a * math.sin(t * 1.7 + ph), p[1] + a * math.cos(t * 1.3 + ph), p[2] + a * .6 * math.sin(t * 2.1 + ph))
    def size(s, i, k):
        o, l, p, q, _ = s.items[i]; o.hide_render = l.hide_render = k <= .02; o.scale = (q * max(k, .02),) * 3

def ride(mood='happy', **kw):
    """Larry in the chair under his balloons. Move g."""
    g = empty(name='ride'); c = lawn_chair(); c.parent = g; p = larry(mood, **kw); p['root'].parent = g; p['root'].location = (0, -.04, -.33); sit(p, .10, -1.45, 1.5); p['body'].rotation_euler.x = -.10
    jug = cyl(.07, .2, (-.40, -.05, .50), mat('jug', '#bfe3f7', .2, coat=.5), .06, g); return g, p, c

class Pops:
    """Little burst of scraps where a balloon was."""
    def __init__(s, parent, at, seed=1, col='#fbf4e4'):
        R = random.Random(seed); m = mat('scrap', col, .5); s.p = [(box((R.uniform(.05, .14), .01, R.uniform(.04, .1)), (0, 0, 0), m, parent=parent), Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized() * R.uniform(1.5, 3.6), R.uniform(0, 6)) for _ in range(16)]; s.at = Vector(at)
    def at_t(s, x):
        for o, v, r in s.p: o.hide_render = not 0 <= x < .8; o.location = s.at + v * (1 - math.exp(-max(0, x) * 5)) * .32 + Vector((0, 0, -2.2 * x * x)); o.rotation_euler = (r + x * 9, r * 2 + x * 7, 0)

def clouds_below(z=-16, n=70, spread=120, seed=2, gap=0, haze_=.004, y0=-20):
    """A sea of clouds with land far under it."""
    R = random.Random(seed); m = cloud_mat(); base = [cloud((0, 0, -900), 6, m, i) for i in range(5)]; hz = rgb('#cfe6fb'); haze(m, hz, haze_, 1.0); out = []
    for i in range(n):
        x, y = R.uniform(-spread, spread), y0 + (R.random() ** 1.5) * spread * 2.4
        if gap and math.hypot(x, y) < gap: continue
        o = bpy.data.objects.new('cl', R.choice(base).data); [setattr(o.modifiers.new('d', 'DISPLACE'), 'strength', 0)]; o.modifiers.clear(); bpy.context.collection.objects.link(o); q = R.uniform(.9, 2.4) * (1 + max(0, y) / 160); o.scale = (q * R.uniform(1, 1.6), q, q * .6); o.location = (x, y, z + R.uniform(-3, 2)); o.rotation_euler.z = R.uniform(0, 6); out.append(o)
    g, nt, p = new_('land'); tc = nt.nodes.new('ShaderNodeTexCoord'); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = .035; nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .004; nt.links.new(tc.outputs['Object'], vo.inputs['Vector']); nt.links.new(tc.outputs['Object'], nz.inputs['Vector'])
    r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements; e[0].color = rgb('#7fae4e'); e[1].position = .35; e[1].color = rgb('#c9b878'); [setattr(e.new(q), 'color', rgb(c)) for q, c in ((.55, '#5f9a45'), (.75, '#a9a58f'), (.88, '#8dbb5a'))]
    s = nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(vo.outputs['Color'], s.inputs[0]); nt.links.new(s.outputs[0], r.inputs[0]); sea = nt.nodes.new('ShaderNodeMix'); sea.data_type = 'RGBA'; st = nt.nodes.new('ShaderNodeMapRange'); st.inputs[1].default_value = .52; st.inputs[2].default_value = .53; nt.links.new(nz.outputs[0], st.inputs[0]); nt.links.new(st.outputs[0], sea.inputs[0]); nt.links.new(r.outputs[0], sea.inputs[6]); sea.inputs[7].default_value = rgb('#1f78b8'); nt.links.new(sea.outputs[2], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .8
    haze(g, hz, .0016); box((6000, 6000, 1), (0, 1500, z - 330), g); return out
from kit import _new as new_

def frost(p):   # cold, bluish cheeks and nose
    b = p['skin'].node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = rgb('#d9b4ac')

def s_hook():
    """Three miles up. He shivers, reaches, and the gun slides off his lap and drops away."""
    sky('#0f4fb0', '#4f9fea', '#d5ecff', .95); clouds_below(-20, 80); g, p, c = ride('wow'); frost(p); b = Balloons(g); G = gun(); sun((.75, 0, .5), 5, '#fff3dc', .01); area((-2, 3, 1.5), (0, 0, .8), 2, 70, '#dbeaff'); cam = Cam(30, 5)
    g.rotation_euler.z = pi - .25
    def f(t, D):
        b.sway(t); g.rotation_euler = (.03 * math.sin(t * 1.4), .035 * math.sin(t * 1.1), pi - .25 + .06 * math.sin(t * .8)); g.location.z = .06 * math.sin(t * 1.6); sh = .012 * math.sin(t * 60) * (t < 2.9)
        x = t - 3.15; q = ease(x / .45); M = g.matrix_basis
        hold = lerp((.05, .30, .60), (.42, .52, .50), q)
        fall = max(0, x - .42); L = M @ Vector(hold); G.location = L + Vector((-.15 * fall, -.35 * fall, -4.9 * fall * fall)); G.rotation_euler = (fall * 7, -.3 * q + fall * 5, g.rotation_euler.z + .9 + fall * 3)
        gr = ease((x - .30) / .22) - .35 * ease((x - 1.4) / .5); arm(p, 0, .85 + sh + .45 * gr, .1 + .25 * gr, .75 - .6 * gr); arm(p, 1, .85 - sh + .25 * gr, .1, .8 - .3 * gr)
        p['head'].rotation_euler = (-.10 - .62 * gr + sh, sh, -.35 * gr + .25 * math.sin(t * 1.5) * (1 - gr)); p['body'].rotation_euler = (-.10 - .30 * gr, 0, 0); blink_p(p, t, (1.1, 2.4, 5.0))
        [setattr(p['legs'][i], 'rotation_euler', (1.5 + .08 * math.sin(t * 5 + i * 2), 0, (-.1, .1)[i])) for i in (0, 1)]
        e = ease(t / 2.9); d = ease((x - .15) / .7); k = ease((x - 1.2) / 1.2); loc = lerp(lerp((1.0, -6.7, .5), (.35, -3.3, 1.05), e), (.9, -2.6, 2.6), d); at = lerp(lerp((0, 0, 1.75), (0, 0, .80), e), (.05, -.3, .0), d)
        cam.put(lerp(loc, (.7, -2.1, 3.3), k), lerp(at, (.05, -.35, -.4), k), (0, -.2, .7), .03, t)
    return f

def suburb(n=4, cars=True):
    from hole import street_set
    return street_set(n)

def truck(col='#2f78d6'):
    """Pickup-style delivery truck, front along -Y, driver at x = +.42."""
    e = empty(name='truck'); P = mat('tp', col, .25, .2, coat=1); W = mat('tw', '#f4f1e8', .5, coat=.3); K = mat('tk', '#15171a', .8); C = mat('chrome', '#d8dde2', .12, 1); G = mat('tg', '#101a24', .05, coat=1)
    box((2.1, 1.5, .85), (0, -2.35, 1.05), P, parent=e, bevel=.14); [box((.10, 1.35, 1.0), (s * 1.0, -1.0, 1.05), P, parent=e, bevel=.03) for s in (1, -1)]; box((2.1, .10, 2.0), (0, -.28, 1.6), P, parent=e, bevel=.03); box((2.1, 1.55, .12), (0, -.95, 2.62), P, parent=e, bevel=.05)
    [box((.09, .10, 1.1), (s * .99, y, 2.05), P, (r, 0, 0), e, .02) for s in (1, -1) for y, r in ((-1.62, -.12), (-.33, 0))]; box((1.9, 1.3, .1), (0, -.95, .75), K, parent=e); box((1.8, .3, .75), (0, -.45, 1.25), mat('seat', '#8a5a34', .7), parent=e, bevel=.08)
    box((2.3, 4.4, 2.5), (0, 2.1, 2.0), W, parent=e, bevel=.05); [box((2.34, 4.3, .22), (0, 2.1, z), P, parent=e, bevel=.02) for z in (1.35, 1.75)]; box((1.5, .08, .5), (0, -3.10, 1.0), C, parent=e, bevel=.03); box((2.2, .18, .22), (0, -3.18, .58), C, parent=e, bevel=.05)
    [cyl(.15, .06, (s * .86, -3.11, 1.08), mat('hl', '#fff6dd', .1, emit=1.5), parent=e, rot=(pi / 2, 0, 0)) for s in (1, -1)]; wh = []
    for y in (-2.3, 2.6):
        for s in (1, -1): w = empty((s * .98, y, .48), e); cyl(.48, .32, (0, 0, 0), K, parent=w, rot=(0, pi / 2, 0)); cyl(.25, .34, (0, 0, 0), C, parent=w, rot=(0, pi / 2, 0)); [box((.36, .07, .07), (0, .15 * math.cos(a), .15 * math.sin(a)), K, parent=w) for a in (0, 1.57, 3.14, 4.71)]; wh.append(w)
    st = _torus(.21, .02, (.42, -1.38, 1.62), K, e, (1.1, 0, 0)); return e, wh

def s_truck():
    sky(*DAY, .95); suburb(5); tr, wh = truck(); p = larry(cap='#2f8f5b'); p['root'].parent = tr; p['root'].location = (.42, -.62, .62); p['root'].rotation_euler.z = pi; sit(p); car((2.4, 14, 0), '#f2c12e', None, 0); car((-7.5, 2, 0), '#e0322b', None, 0)
    sun((.80, 0, .55), 5, '#fff1d6', .01); area((-1, -9, 5), (0, 0, 1), 4, 260, '#dbeaff'); cam = Cam(29, 6)
    def f(t, D):
        y = lerp(9.5, 1.6, t / D); tr.location = (-.6, y, .02 * math.sin(t * 17)); [setattr(w, 'rotation_euler', (y / .48, 0, 0)) for w in wh]; arm(p, 0, 1.15 + .05 * math.sin(t * 5), .0, .35); arm(p, 1, 1.15 - .05 * math.sin(t * 5), 0, .35)
        u = ease((t - .9) / .7); p['head'].rotation_euler = (.42 * u, 0, .35 * u); blink_p(p, t, (.6,)); e = ease(t / D); cam.put(lerp((2.6, -7.4, 1.1), (1.9, -6.6, 1.5), e), lerp((-.4, 6, 2.0), (-.2, 0, 1.75), e), (-.4, y - 2, 1.9), .03, t)
    return f

def s_dream():
    """Close on Larry at the wheel, looking up; one balloon drifts past in the sky behind him."""
    sky(*DAY, 1.0); tr, wh = truck(); p = larry(cap='#2f8f5b'); p['root'].parent = tr; p['root'].location = (.42, -.62, .62); p['root'].rotation_euler.z = pi; sit(p); g = empty(); R = random.Random(3); T = [tree((-9 - 3 * (i % 2), -14 + i * 5.5, 0), 6 + i % 3, g, i, '#5a9c34') for i in range(12)]; box((60, 200, .1), (0, 0, -.05), mat('gr', '#6fa84a', .9, vary=.2, bump_scale=.6))
    m = mat('bal', '#ff5a47', .2, coat=.6, sss=.3); b = lathe([(0, -1.18), (.05, -1.17), (.30, -.96), (.66, -.66), (.90, -.24), (.96, .12), (.86, .50), (.60, .80), (.28, .97), (0, 1.02)], m); b.scale = (.34,) * 3; s_ = tube([(0, 0, -1.1), (.15, 0, -2.0), (-.05, 0, -3.0)], .015, mat('str', '#ffffff', .6), b)
    sun((.85, 0, 1.2), 4.8, '#fff1d6', .01); area((3.4, -2.6, 2.4), (.4, -.8, 1.9), 1.5, 60, '#fff0dc'); cam = Cam(38, 3.2)
    def f(t, D):
        tr.location.z = .012 * math.sin(t * 15); g.location.y = 7 * t; arm(p, 0, 1.15, 0, .35); arm(p, 1, 1.15, 0, .35); u = ease((t - .25) / .7); p['head'].rotation_euler = (.12 + .36 * u, 0, .75 * u); blink_p(p, t, (.15, 1.9)); b.location = (-1.6, lerp(-3.6, -2.0, t / D), lerp(2.6, 3.9, t / D)); b.rotation_euler = (.1 * math.sin(t * 2), .1 * math.cos(t * 2), 0)
        cam.put(lerp((3.5, -2.9, 2.05), (2.9, -2.5, 2.1), ease(t / D)), lerp((.2, -.9, 2.05), (.1, -1.1, 2.25), ease(t / D)), (.45, -.8, 2.1), .012, t)
    return f

def yard():
    """Backyard with a bungalow behind, a fence and a stake for the rope at (.9, .4)."""
    from hole import ground_ring, blades
    lawn = ground_ring(.02, mat('grass', '#5aa336', .85, vary=.3, bump_scale=1.5, bump=.4), 20); blades(lawn, 34000); g = empty(); house((-3.2, 10.5, 0), '#f3d9a0', '#a8523a', g, seed=6); house((9.5, 13, 0), '#b9d3c0', '#5a5048', g, seed=9)
    W = mat('plank', '#b98552', .8, bump=.5, bump_scale=12, vary=.2); boxes([((.28, .04, 1.5 + .03 * math.sin(i * 5)), (-9 + i * .30, 5.4, .75)) for i in range(62)], W); boxes([((19, .06, .1), (0, 5.45, .4)), ((19, .06, .1), (0, 5.45, 1.2))], W)
    tree((4.4, 7.6, 0), 6.2, g, 3, '#5a9c34'); tree((-6.8, 7.2, 0), 5.4, g, 5, '#6aa838'); R = random.Random(8)
    G = mat('grill', '#c0392b', .3, coat=.6); ball((.34, .34, .26), (-2.5, 3.2, .85), G); [cyl(.02, .7, (-2.5 + .2 * math.cos(a), 3.2 + .2 * math.sin(a), .35), mat('gl', '#2b2f33', .4, .8)) for a in (0, 2.1, 4.2)]
    box((.09, .09, .38), (.95, .35, .16), mat('stake', '#8a5a30', .9, bump=.5), bevel=.01); return g

def rope(a, b, sag=.0, r=.013):
    return tube([a, lerp(a, b, .5)[:2] + (lerp(a, b, .5)[2] - sag,), b], r, mat('rope', '#e6c98a', .9, bump=.6, bump_scale=90))

def s_tie():
    """Forty-two balloons swell one after another over the chair while Larry holds it down."""
    sky(*DAY, .95); yard(); g = empty(); c = lawn_chair(); c.parent = g; b = Balloons(g); g.rotation_euler.z = pi; p = larry(cap=None); p['root'].location = (.72, .05, 0); p['root'].rotation_euler.z = pi - .5; rope((.95, .35, .3), (.1, .1, .1), .05)
    sun((.80, 0, .6), 5, '#fff1d6', .01); area((-3, -7, 5), (0, 0, 2), 4, 260, '#dbeaff'); cam = Cam(25, 6)
    def f(t, D):
        for i in range(42): x = (t - .02 - i * .050) / .28; k = 0 if x <= 0 else 1 - math.exp(-x * 5) * math.cos(x * 9); b.size(i, k)
        n = min(1, t / 2.2); b.sway(t, .03); g.location.z = .10 * n + .03 * math.sin(t * 6) * n; stand(p); arm(p, 0, 1.2, -.1, .35); arm(p, 1, 2.5 + .25 * math.sin(t * 8), .35, .3); p['head'].rotation_euler = (.42, 0, -.2 + .3 * math.sin(t * 2)); blink_p(p, t, (1.4,)); p['body'].rotation_euler.x = .04 * math.sin(t * 8)
        e = ease(t / D); cam.put(lerp((.4, -4.4, 1.0), (.2, -9.4, 2.0), e), lerp((.1, 0, 1.6), (.1, 0, 3.05), e), (0, 0, 1.3), .02, t)
    return f

def s_pack():
    """Close: Larry settles into the chair, shows the pellet gun, and pops one balloon to test it."""
    sky(*DAY, .95); yard(); g, p, c = ride('happy'); b = Balloons(g); g.rotation_euler.z = pi + .12; G = gun(p['elbows'][1]); G.location = (0, .02, -.30); G.rotation_euler = (-pi / 2, 0, 0); P = Pops(g, b.items[1][2], col='#ff6b57'); rope((.95, .35, .3), (.1, .1, .1), .05); sun((.80, 0, .6), 5, '#fff1d6', .01); area((-1.6, -3, 2.2), (0, 0, 1), 1.6, 60, '#fff0e0'); cam = Cam(35, 4)
    def f(t, D):
        b.sway(t); g.location.z = .12 + .02 * math.sin(t * 3); up = ease((t - .5) / .4); aim = ease((t - 1.7) / .5) - ease((t - 3.1) / .5); s = 1 if t < 2.55 else 0; b.size(1, s); P.at_t(t - 2.55); kick = math.exp(-max(0, t - 2.55) * 12) * (t > 2.55)
        arm(p, 0, .8, .12, .7); arm(p, 1, .75 + .55 * up + 1.2 * aim + .2 * kick, .12, .9 - .3 * up - .4 * aim); p['head'].rotation_euler = (.55 * aim - .05, .08 * math.sin(t * 3), -.12 * up + .1 * aim); blink_p(p, t, (.3, 1.3, 2.58, 3.6)); [setattr(p['knees'][i], 'rotation_euler', (-1.45 + .14 * math.sin(t * 5 + i * 3), 0, 0)) for i in (0, 1)]
        e = ease(t / D); w = ease((t - 1.6) / .6) - ease((t - 3.2) / .6) * .5; cam.put(lerp(lerp((.2, -2.7, 1.15), (.0, -2.3, 1.2), e), (.1, -5.0, 1.3), w), lerp((0, 0, .95), (0, 0, 1.75), w), (0, -.2, 1.0), .012, t)
    return f

def s_launch():
    """Tethered just above the roof, all calm. Then the rope snaps."""
    sky(*DAY, .95); g_ = yard(); g, p, c = ride('happy'); b = Balloons(g); r1 = None; m = mat('rope', '#e6c98a', .9); cu = tube([(.95, .35, .3), (.7, .2, 1.8), (.0, 0, 3.6)], .022, m); lo = tube([(.95, .35, .3), (.7, .2, 1.8), (.0, 0, 3.6)], .022, m)
    sun((.80, 0, .6), 5, '#fff1d6', .01); area((-4, -9, 6), (0, 0, 3), 5, 420, '#dbeaff'); cam = Cam(24, 8); fr = mat('fray', '#fff0c0', .8)
    def f(t, D):
        b.sway(t, .04); x = t - 2.85; z = 3.5 + .10 * math.sin(t * 2.2) - .12 * ease((t - 2.4) / .4) if x < 0 else 3.4 + 5.0 * x * x + 2.0 * x; g.location = (0, 0, z); g.rotation_euler = (-.05 * math.sin(t * 1.5), .05 * math.sin(t * 1.8) + (.12 * math.sin(x * 14) * math.exp(-x * 2) if x > 0 else 0), pi - .15 + .1 * math.sin(t))
        A = Vector((.95, .35, .3)); B = Vector((0, 0, z)); mid = A.lerp(B, .45)
        pu, pl = cu.data.splines[0].bezier_points, lo.data.splines[0].bezier_points
        if x < 0: w = .02 * math.sin(t * 40) * ease((t - 2.2) / .5); P1 = [mid, mid.lerp(B, .5) + Vector((w, 0, 0)), B]; P2 = [A, A.lerp(mid, .5) + Vector((w, 0, 0)), mid]
        else: whip = math.exp(-x * 1.4); P1 = [B + Vector((.5 * math.sin(x * 11) * whip, 0, -1.7)), B + Vector((-.25 * math.sin(x * 11) * whip, 0, -.8)), B]; q = min(1, x / .55); P2 = [A, A + Vector((.35 * math.sin(x * 9), -.1, 1.0 * (1 - q) + .03)), A + Vector((lerp(-.4, .75, q), -.3 * q, 1.75 * (1 - q * q) + .03))]
        for q_, P_ in ((pu, P1), (pl, P2)):
            for k, v in zip(q_, P_): k.co = v
        s = ease(x / .12); arm(p, 0, .8 + 1.6 * s, .1 + .4 * s, .7 - .4 * s); arm(p, 1, lerp(2.5 + .3 * math.sin(t * 7), 2.6, s) if t < 2.3 or s else .9, .3 + .3 * s, .3); p['head'].rotation_euler = (-.25 - .2 * s, 0, .15 * math.sin(t * 2)); blink_p(p, t, (.8, 2.0))
        e = ease(t / 2.6); u = max(0, x); cam.put(lerp((.7, -9.6, 1.9), (.3, -7.9, 2.2), e), (0, 0, lerp(4.3, 4.7, e) + min(8, 2.6 * u * u)), (0, 0, 3.5), .02 + .06 * (x > 0) * math.exp(-u * 3), t * (1 + 3 * (0 < x < .5)))
    return f

def s_up():
    """From above: the chair climbs through the clouds while the ground drops away."""
    sky('#1458b8', '#5aa6ec', '#d5ecff', .95); cl = clouds_below(-26, 90, 90, 5, gap=9); m = cl[0].data.materials[0]; near = [cloud((x, y, 0), s, m, 20 + i) for i, (x, y, s) in enumerate(((-3.4, 2.5, 1.5), (3.6, 1.0, 1.3), (-3.0, -2.4, 1.1), (3.4, 4.5, 1.8)))]
    g, p, c = ride('wow'); b = Balloons(g); g.rotation_euler.z = pi - .3; sun((.7, 0, .5), 5, '#fff3dc', .01); area((-2, -4, 3), (0, 0, 1), 2, 120, '#dbeaff'); cam = Cam(24, 8); z0 = [6, 13, 20, 28]
    def f(t, D):
        b.sway(t * 2, .05); g.rotation_euler = (.05 * math.sin(t * 5), .06 * math.sin(t * 4), pi - .3 + .2 * t); [setattr(o.location, 'z', z - 13 * t) for o, z in zip(near, z0)]; [setattr(o.location, 'z', o.location.z) for o in cl[:1]]
        arm(p, 0, .75, .12, .7); arm(p, 1, .75, .12, .7); p['head'].rotation_euler = (-.5, 0, .35 * math.sin(t * 3)); blink_p(p, t, (1.5,)); [setattr(p['legs'][i], 'rotation_euler', (1.4 + .22 * math.sin(t * 11 + i * 2.6), 0, 0)) for i in (0, 1)]
        e = ease(t / D); cam.put(lerp((2.6, -5.2, 5.2), (1.5, -7.6, 3.0), e), lerp((0, 0, .5), (0, 0, 1.5), e), (0, 0, 1), .06, t * 2)
    return f

def s_cold():
    """Shivering, he shoots balloons one, two, three; then the gun slides away."""
    sky('#0b459f', '#4590de', '#cfe8ff', .95); clouds_below(-22, 80, seed=9); g, p, c = ride('wow'); frost(p); b = Balloons(g); hit = [(1, .55), (0, .95), (5, 1.3)]; P = [Pops(g, b.items[i][2], i + 2) for i, _ in hit]; G = gun(); g.rotation_euler.z = pi + .45; ice = mat('ice', '#e8f6ff', .1, coat=1); [cyl(.006, .06, (x, .30, .37), ice, .0, g, (pi, 0, 0)) for x in (-.2, -.08, .03, .15, .24)]
    sun((.75, 0, -.4), 5, '#f4f6ff', .01); area((2, -3, 1.5), (0, 0, .9), 1.6, 70, '#cfe2ff'); cam = Cam(30, 5)
    def f(t, D):
        b.sway(t); sh = .02 * math.sin(t * 62); g.rotation_euler = (.03 * math.sin(t * 1.4), .04 * math.sin(t * 1.2), pi + .45); [b.size(i, 1 if t < h else 0) for i, h in hit]; [q.at_t(t - h) for q, (_, h) in zip(P, hit)]; dn = ease((t - 1.45) / .35); x = t - 1.95; q = ease(x / .4); fall = max(0, x - .36); kick = sum(math.exp(-(t - h) * 14) for _, h in hit if t > h)
        arm(p, 1, 2.45 - 1.6 * dn + .2 * kick + sh, .12, .25 + .5 * dn); arm(p, 0, .8 - sh + .55 * q, .12 + .2 * q, .8 - .6 * q); bpy.context.view_layer.update()
        if t < 1.72: M = p['elbows'][1].matrix_world @ Vector((0, .02, -.30)); G.location = M; G.rotation_euler = (2.45 + .25 - pi / 2 + .2 * kick, 0, g.rotation_euler.z)
        else: G.location = g.matrix_world @ Vector(lerp((-.08, .28, .60), (.50, .40, .47), q)) + Vector((0, -.3 * fall, -4.9 * fall * fall)); G.rotation_euler = (fall * 6, -.4 * q + fall * 4, g.rotation_euler.z + 1.2)
        gr = ease((x - .25) / .25); p['head'].rotation_euler = (.5 * (1 - dn) - .1 - .55 * gr + sh, sh, -.4 * gr); p['body'].rotation_euler.x = -.1 - .3 * gr; blink_p(p, t, (.57, .97, 1.32, 3.2)); e = ease((t - 1.3) / .7)
        cam.put(lerp((-1.6, -4.3, .5), (-1.5, -2.8, 1.5), e), lerp((0, 0, 1.6), (0, -.1, .72), e), (0, -.1, .8), .025, t)
    return f

def airliner(col='#d9363e'):
    """Airliner about 40 m long, nose along -X."""
    g = empty(name='jet'); W = mat('jet', '#f6f7f9', .25, coat=.8); C = mat('jet2', col, .3, coat=.6); D = mat('jwin', '#12202e', .05, coat=1); E = mat('eng', '#aeb6bd', .25, .9)
    b = lathe([(0, -20), (.55, -19.6), (1.15, -18.6), (1.75, -16.8), (2.0, -14.5), (2.0, 8), (1.75, 12), (1.1, 16.5), (.4, 19.5), (0, 20)], W, parent=g, seg=48); b.rotation_euler = (0, pi / 2, 0)
    boxes([((.42, .03, .5), (-13 + i * 1.02, s * 1.985, .45)) for i in range(25) for s in (1, -1)], D, g); box((30, 4.03, .22), (-.5, 0, -.25), C, parent=g, bevel=.05); [box((1.1, .06, .55), (-18.0, s * .98, .75), D, (0, .2, s * -.38), g, .02) for s in (1, -1)]; box((.10, 1.3, .5), (-18.55, 0, .82), D, (0, .75, 0), g, .02)
    def fin(pts, m, th=.35):
        n = len(pts); vs = [(x, y - th / 2 * (m is C), z - th / 2 * (m is not C)) for x, y, z in pts] + [(x, y + th / 2 * (m is C), z + th / 2 * (m is not C)) for x, y, z in pts]; me = bpy.data.meshes.new('fin'); me.from_pydata(vs, [], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]); me.materials.append(m); o = bpy.data.objects.new('fin', me); bpy.context.collection.objects.link(o); o.parent = g
    for s in (1, -1): fin([(-4, s * 1.7, -.8), (3, s * 1.7, -.8), (9.5, s * 17, .7), (7.2, s * 17, .7)], W); fin([(15, s * .7, .5), (18, s * .5, .5), (20, s * 6, .9), (18.6, s * 6, .9)], W, .2); c = lathe([(.0, -1.9), (.8, -1.9), (1.0, -1.5), (.95, 1), (.5, 2.0), (0, 2.0)], E, parent=g); c.rotation_euler = (0, pi / 2, 0); c.location = (-1.5, s * 6, -1.7)
    fin([(12, 0, 1.4), (18.5, 0, 1.2), (21, 0, 7.5), (18.4, 0, 7.5)], C, .3); return g

def s_planes():
    """Larry waves; one airliner crosses close behind him and another comes over the top."""
    sky('#0f4fb0', '#4f9fea', '#d5ecff', .95); clouds_below(-24, 80, seed=12); g, p, c = ride('happy'); frost(p); b = Balloons(g); g.rotation_euler.z = pi + .1; j = airliner(); k = airliner('#2f78d6'); k.scale = (.8,) * 3; sun((.75, 0, .5), 5, '#fff3dc', .01); area((-2, -5, 2), (0, 0, 1), 2, 130, '#fff0e0'); cam = Cam(26, 11)
    def f(t, D):
        b.sway(t, .05); g.rotation_euler = (0, .10 * math.sin(t * 2.5), pi + .1); j.location = (lerp(40, -34, t / D), 30, lerp(.5, 1.5, t / D)); j.rotation_euler.x = .10; k.location = (lerp(-48, 30, t / D), 75, 21); k.rotation_euler = (0, 0, pi + .1)
        u = ease((t - 1.5) / .3); arm(p, 0, .8, .12, .7); arm(p, 1, lerp(.8, 2.9, u), -(.50 * u + .22 * math.sin(t * 11) * u), lerp(.6, .1, u)); q = ease((t - .5) / .5) - ease((t - 1.5) / .3); p['head'].rotation_euler = (.0, 0, -1.0 * q); blink_p(p, t, (.4, 1.6)); e = ease(t / D); cam.put(lerp((.8, -6.4, 1.0), (.2, -5.2, 1.3), e), lerp((.1, 0, 1.35), (0, 0, 1.4), e), (0, 0, 1), .03, t)
    return f

DUSK = ('#1d2f6b', '#8a5fa0', '#ffb27a')
def town(lit=True):
    """Evening street with poles and wires at x = 0, wires at z = 7.6 along Y, houses both sides and city lights behind."""
    from hole import street_set
    g = street_set(5); P = mat('pole', '#5d4a38', .9, bump=.6, bump_scale=8); Wm = mat('wire', '#15171a', .6); I = mat('ins', '#cfe0e8', .15, coat=1); ys = (-12, 6, 24, 42); hs = []
    for y in ys: cyl(.14, 9.2, (4.7, y, 4.6), P, .11); box((2.6, .14, .16), (4.7, y, 8.5), P); [cyl(.05, .16, (4.7 + x, y, 8.66), I) for x in (-1.15, -.45, .45, 1.15)]; cyl(.28, .8, (4.7, y - .32, 7.4), mat('trans', '#8d979e', .4, .7))
    W = []
    for x in (-1.15, -.45, .45, 1.15):
        for a, b in zip(ys, ys[1:]): W.append(tube([(4.7 + x, a, 8.74), (4.7 + x, (a + b) / 2, 8.2), (4.7 + x, b, 8.74)], .022, Wm))
    far = windows_mat('far', '#3a3f5e', '#ffd48a', (.5, .4), .55, 3.0); R = random.Random(4); boxes([((R.uniform(6, 12), 8, h), (x, 95 + R.uniform(0, 20), h / 2)) for x, h in ((-44 + i * 7, R.uniform(8, 34)) for i in range(14))], far)
    lamps = mat('lampb', '#ffdf9a', .3, emit=14); [(cyl(.05, 5, (-4.9, y, 2.5), Wm), ball(.2, (-4.5, y, 5.0), lamps), tube([(-4.9, y, 4.9), (-4.7, y, 5.15), (-4.5, y, 5.1)], .03, Wm)) for y in (0, 12, 24, 36)]; return g

def lights(k):
    """Every window and street lamp in town at brightness k."""
    for m in bpy.data.materials:
        if m.name.startswith(('lit', 'lampb')): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = k * (14 if m.name.startswith('lampb') else 4.5)
        if m.name.startswith('far'): m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value = tuple(x * k for x in rgb('#ffd48a')[:3]) + (1,)

def s_sink():
    """Evening. Half the balloons are limp; the chair drifts down toward the wires."""
    sky(*DUSK, .75); town(); g, p, c = ride('wow'); b = Balloons(g); R = random.Random(2); limp = [R.uniform(.45, .95) for _ in range(42)]; gone = {0, 1, 5, 9, 17, 23, 30}; sun((1.15, 0, -.7), 3.6, '#ffb27a', .02); area((0, -9, 9), (4, 4, 9), 4, 420, '#c9b8ff'); cam = Cam(24, 8)
    def f(t, D):
        [b.size(i, 0 if i in gone else limp[i] * (1 - .08 * t / D)) for i in range(42)]; b.sway(t, .05); k = t / D; g.location = (lerp(2.6, 4.7, k), lerp(-3, -1.5, k), lerp(14.5, 8.75, k ** 1.15)); g.rotation_euler = (.04 * math.sin(t * 2), .08 * math.sin(t * 2.4), pi - .3)
        up = ease((t - 2.2) / .5); arm(p, 0, .8 + .6 * up, .12 + .4 * up, .7 - .3 * up); arm(p, 1, .8 + .6 * up, .12 + .4 * up, .7 - .3 * up); p['head'].rotation_euler = (-.55, 0, .2 * math.sin(t * 2)); blink_p(p, t, (1.0, 2.1)); [setattr(p['legs'][i], 'rotation_euler', (1.5 + .35 * up + .12 * math.sin(t * 9 + i * 3) * up, 0, 0)) for i in (0, 1)]
        e = ease(k); cam.put(lerp((1.0, -13.5, 9.5), (2.8, -9.8, 6.4), e), lerp((2.9, 0, 13.2), (4.5, 0, 8.9), e), (3.8, -2, 10), .03, t)
    return f

def s_dark():
    """The strings drape over the wires, sparks jump, and the town goes dark block by block."""
    sky(*DUSK, .5); town(); g, p, c = ride('wow'); b = Balloons(g); R = random.Random(2); [b.size(i, 0 if i % 3 == 0 else R.uniform(.35, .7)) for i in range(42)]; b.g.rotation_euler = (.5, .5, 0); g.rotation_euler.z = pi - .3; sp = mat('spark', '#bfe6ff', .3, emit=60); S = [(ball(R.uniform(.02, .05), (0, 0, 0), sp, seg=8), Vector((R.gauss(0, 1.8), R.gauss(0, 1.8), R.uniform(.5, 4))), R.uniform(0, .5)) for _ in range(46)]; fl = bpy.data.lights.new('fl', 'POINT'); fl.color = rgb('#bfe0ff')[:3]; fl.shadow_soft_size = .3; fo = bpy.data.objects.new('fl', fl); bpy.context.collection.objects.link(fo); fo.location = (4.9, -1.2, 8.7)
    s1 = sun((1.15, 0, -.7), 1.6, '#c78aa0', .02); area((0, -9, 9), (4, 4, 8), 4, 160, '#8f9be0'); cam = Cam(24, 8)
    def f(t, D):
        for o, v, d in S: x = t - .08 - d; o.hide_render = not 0 < x < .7; o.location = Vector((4.8, -1.4, 8.4)) + v * x + Vector((0, 0, -4.9 * x * x)); o.scale = (max(.05, 1 - x / .7),) * 3
        fl.energy = 2600 * max(0, math.sin(t * 47)) * (t < .55); lights(1.0 if t < .35 or .45 < t < .6 or .68 < t < .74 else 0); w = math.exp(-t * 1.4); g.location = (4.7, -1.5, 7.9 + .12 * w * math.sin(t * 9)); g.rotation_euler = (.12 * w * math.sin(t * 7), .16 * w * math.sin(t * 6) + .06, pi - .3)
        arm(p, 0, 1.6 - .8 * ease((t - 1) / .4), .5, .3); arm(p, 1, 1.6 - .8 * ease((t - 1) / .4), .5, .3); p['head'].rotation_euler = (-.2, 0, .55 * math.sin((t - 1) * 3.4) * (t > 1)); blink_p(p, t, (.1, 1.2, 1.9)); e = ease(t / D); cam.put(lerp((2.6, -7.2, 7.4), (1.6, -13.5, 7.0), e), lerp((4.6, 0, 8.7), (3.2, 0, 7.2), e), (4.6, -1.5, 8.5), .02 + .1 * math.exp(-t * 5), t * 5)
    return f

def cop(**kw):
    p = person(shirt='#26407a', pants='#1c2a4a', shoes='#15171a', cap='#1c2a4a', collar='#26407a', **kw); lids(p); ball((.03, .012, .036), (.075, .118, .40), mat('badge', '#ffc02e', .2, 1), p['body']); return p

def s_arrest():
    """Two officers and Larry by a patrol car. One flips through a rule book, shrugs; the other scratches his head."""
    sky('#3a5fb0', '#c99ac0', '#ffd0a0', .9); from hole import street_set; street_set(3); p = larry('happy'); A = cop(face='wow', hair='#1c120c', skin='#8a5636', stache='#1c120c'); B = cop(face='sad', hair='#a8622a', skin='#f0c6a4'); p['root'].location = (0, 0, 0); A['root'].location = (-.82, .12, 0); B['root'].location = (.80, .10, 0); p['root'].rotation_euler.z = pi; A['root'].rotation_euler.z = pi - .45; B['root'].rotation_euler.z = pi + .5; stand(p); stand(A); stand(B)
    c = car((.3, 3.4, 0), '#f4f4f4', None, pi / 2); box((1.86, 1.6, .5), (0, 0, .68), mat('pd', '#15171a', .2, coat=1), parent=c, bevel=.03); L1 = mat('red', '#ff2a2a', .2, emit=8); L2 = mat('blu', '#2a5aff', .2, emit=8); box((.5, .22, .16), (.32, .1, 1.62), L1, parent=c, bevel=.03); box((.5, .22, .16), (-.32, .1, 1.62), L2, parent=c, bevel=.03)
    bk = empty(parent=A['body']); bk.location = (.02, .38, .30); bk.rotation_euler = (.9, 0, 0); pg = mat('page', '#fffdf2', .8); cv = mat('cover', '#a83232', .5); [box((.15, .20, .02), (s * .077, 0, 0), pg, (0, -s * .15, 0), bk, .004) for s in (1, -1)]; [box((.16, .22, .008), (s * .08, 0, -.015), cv, (0, -s * .15, 0), bk) for s in (1, -1)]; leaf = empty(parent=bk); box((.15, .19, .004), (.075, 0, .012), pg, parent=leaf)
    cuffs = [_torus(.05, .011, (0, 0, -.22), mat('cuff', '#d8dde2', .15, 1), e) for e in p['elbows']]
    G = lawn_chair(); G.location = (-1.35, 1.5, 0); G.rotation_euler = (0, 0, 2.6); sun((.9, 0, .6), 4.2, '#ffd9b0', .02); area((-1.5, -4.5, 2.6), (0, 0, 1.2), 2, 130, '#fff0e4'); cam = Cam(33, 4)
    def f(t, D):
        k = (math.sin(t * 9) > 0); L1.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 14 * k; L2.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 14 * (not k)
        n = ease((t - 1.5) / .3); arm(p, 0, .75 * n + .05, .06 - .30 * n, .15 + .75 * n); arm(p, 1, .75 * n + .05, .06 - .30 * n, .15 + .75 * n); [setattr(q, 'hide_render', t < 1.75) for q in cuffs]; p['head'].rotation_euler = (0, .06 * math.sin(t * 2.2), .38 * math.sin(t * 1.35)); blink_p(p, t, (.7, 2.3, 4.4)); p['root'].location.z = .0
        arm(A, 0, .95, -.12, 1.0); arm(A, 1, .95, -.12, 1.0); leaf.rotation_euler.y = -(((t * 1.6) % 1) ** 1.5) * 2.8; A['head'].rotation_euler = (-.42, 0, .15 * math.sin(t * 5)); u = ease((t - 4.4) / .3); A['head'].rotation_euler = lerp((-.42, 0, .15 * math.sin(t * 5)), (-.0, .15, -.25), u); blink_p(A, t, (1.2, 3.1, 4.5)); blink_p(B, t, (.9, 2.9, 5.0))
        s = ease((t - 3.0) / .35); arm(B, 0, .05 + 2.7 * s, .08 + .45 * s, .15 + 1.75 * s + .15 * math.sin(t * 16) * s); arm(B, 1, .05, .10, .2); B['head'].rotation_euler = (-.08, .16 * s, .30 + .1 * math.sin(t * 3)); e = ease(t / D); cam.put(lerp((-.5, -3.4, 1.35), (.25, -4.1, 1.5), e), lerp((0, 0, 1.28), (0, 0, 1.18), e), (0, 0, 1.5), .012, t)
    return f

def s_knot():
    """Back in the yard: Larry ties the chair down with far too much rope and gives it a proud tug."""
    sky(*DAY, .95); yard(); g = empty((0, .9, .35)); c = lawn_chair(); c.parent = g; b = Balloons(g); g.rotation_euler.z = pi + .2; p = larry('happy'); p['root'].location = (.62, -.62, 0); p['root'].rotation_euler.z = pi - .4; m = mat('rope', '#e6c98a', .9, bump=.6, bump_scale=90); box((.22, .22, .6), (-.35, -.25, .26), mat('stake', '#8a5a30', .9, bump=.5), bevel=.02); [_torus(.155 + .012 * (i % 2), .022, (-.35, -.25, .14 + i * .04), m, None, (.05 * math.sin(i * 3), .06 * math.cos(i * 2), 0)) for i in range(9)]; T = tube([(-.35, -.25, .42), (-.2, .3, .8), (0, .9, .5)], .02, m); K = blob([((0, 0, 0), (.09, .07, .07)), ((.07, .02, .05), (.05, .05, .05)), ((-.06, 0, .06), (.05, .05, .05)), ((.02, -.05, .03), (.06, .04, .05))], .012, 3, 'knot'); K.data.materials.append(m); K.location = (-.35, -.42, .34)
    W = tube([(-.35, -.42, .34), (.0, -.6, .6), (.35, -.75, .9)], .02, m); sun((.80, 0, .6), 5, '#fff1d6', .01); area((-1.8, -4, 2.6), (0, 0, 1), 2, 110, '#fff0e0'); cam = Cam(28, 5)
    def f(t, D):
        b.sway(t); g.location.z = .55 + .05 * math.sin(t * 2.4); T.data.splines[0].bezier_points[2].co = (0, .9, g.location.z + .05); pull = max(0, math.sin((t - .2) * 5.2)) * (t < 2.2); stand(p); u = ease((t - 2.45) / .4); p['body'].rotation_euler = (-.18 * (1 - u) + .20 * pull, 0, -.25 * (1 - u)); a0 = .95 + .35 * pull
        arm(p, 0, lerp(a0, .35, u), lerp(-.1, .75, u), lerp(.5, 1.75, u)); arm(p, 1, lerp(a0, 1.9, u), lerp(-.1, .2, u), lerp(.5, 1.0, u)); bpy.context.view_layer.update(); h = p['elbows'][0].matrix_world @ Vector((0, .02, -.26)); W.data.splines[0].bezier_points[2].co = h if u < .3 else lerp(tuple(h), (.25, -.7, .05), 1); W.data.splines[0].bezier_points[1].co = lerp(tuple(Vector((-.35, -.42, .34)).lerp(h, .5) - Vector((0, 0, .06 * (1 - pull)))), (0, -.62, .08), ease((u - .3) / .2)); K.scale = (1 + .1 * pull,) * 3
        p['head'].rotation_euler = (lerp(-.35, .02, u), .1 * u, lerp(.35, .25, u)); blink_p(p, t, (.8, 2.5, 3.7)); e = ease(t / D); cam.put(lerp((-.1, -3.6, 1.0), (.1, -5.6, 1.4), e), lerp((.05, -.2, .95), (.1, 0, 1.75), e), (.2, -.5, 1.0), .012, t)
    return f

def s_cta():
    """Larry waves from the tied chair. The knot slides open and up he goes, back to where the video starts."""
    sky(*DAY, .95); yard(); g, p, c = ride('happy'); b = Balloons(g); m = mat('rope', '#e6c98a', .9); T = tube([(.95, .35, .3), (.5, .2, .5), (.1, 0, .7)], .02, m); sun((.80, 0, .6), 5, '#fff1d6', .01); area((-1.8, -4, 2.6), (0, 0, 1), 2, 110, '#fff0e0'); cam = Cam(28, 5)
    def f(t, D):
        b.sway(t); x = t - 1.75; z = .5 + .04 * math.sin(t * 2.6) + (4.6 * x * x if x > 0 else 0); g.location.z = z; g.rotation_euler = (0, .05 * math.sin(t * 2) + .12 * math.sin(max(0, x) * 12), pi + .1); q = T.data.splines[0].bezier_points; fr = max(0, x)
        q[0].co = (.95 - .25 * min(1, fr * 5), .35, .3 + 4.4 * fr * fr); q[1].co = lerp((.55, .2, .4), (.45 + .3 * math.sin(fr * 12), .1, z - .9), ease(fr * 4)); q[2].co = (0, 0, z + .05)
        w = 1 - ease(x / .15); arm(p, 0, .8 + (1 - w) * 1.0, .12 + .3 * (1 - w), .7); arm(p, 1, lerp(1.9, 2.9, w), -(.50 + .22 * math.sin(t * 11)) * w, .1); p['head'].rotation_euler = (.0 - .5 * (1 - w), .10 * math.sin(t * 4) * w, 0); blink_p(p, t, (.6, 1.72)); e = ease(t / 1.6); cam.put(lerp((.1, -4.2, 1.25), (.1, -4.9, 1.35), e), (0, 0, lerp(1.45, 1.75, e) + max(0, x) * .8), (0, 0, 1.3), .012, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, CALM, {s: 4 for s in LAWN})
