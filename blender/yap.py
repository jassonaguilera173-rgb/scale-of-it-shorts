"""Episode: The Money at the Bottom of the Ocean (Yap's stone money, true story).  Usage: python yap.py SHOT OUT_DIR [first] [last] [step] [--draft]
A living culture: ordinary clothes, no costumes. The biggest stone (12 ft) is NOT the sunken one. Metres."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from island import palm as _palm
from giant import elephant
FPS = 24
SHOTS = {'bottom': 3.15, 'counts': 2.6, 'look': 1.9, 'island': 2.4, 'disks': 3.05, 'hole': 1.35, 'biggest': 2.5, 'weigh': 2.5, 'sea': 2.75, 'miles': 1.9, 'pocket': 1.75, 'yours': 3.05, 'stays': 1.65, 'recall': 1.4, 'slips': 3.8, 'splash': .8, 'gone': .8, 'agree': 2.45, 'trade': 1.7, 'silly': .9, 'bank': 1.2, 'vault': 1.7, 'cta': 3.75}
FAST = {'splash'}
def palm(*a): g = _palm(*a); g.location = (0, 0, 0); return g
def put(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw; return p
F_ = {'dad': dict(skin='#a8693f', hair='#1a1210', shirt='#2f9fb8', pants='#d8b878', shoes='#6a4a30', style='short'), 'mom': dict(skin='#b0724a', hair='#1a1210', shirt='#e8674a', pants='#3a5a8a', shoes='#6a4a30', style='bun'), 'kid': dict(skin='#a8693f', hair='#1a1210', shirt='#ffc83a', pants='#3a8a5a', shoes='#6a4a30', style='curly', scale=.66, head=1.45), 'pop': dict(skin='#9a6038', hair='#e8e8ec', shirt='#7ab85a', pants='#6a6a7a', shoes='#6a4a30', style='short', stache='#e8e8ec'), 'ann': dict(skin='#b87a50', hair='#1a1210', shirt='#9a6ad0', pants='#e8dcc0', shoes='#6a4a30', style='long')}
def who(k, face='happy'): p = person(face=face, **F_[k]); lids(p); stand(p); return p
def stone(r=.8, th=.20, moss=.0, seed=1, parent=None):
    """Rai: a limestone disk with a hole, standing upright, centre at the origin, face towards -Y."""
    R = random.Random(seed); g = empty(parent=parent, name='rai'); n, hr = 96, .15; rim = [1 + .035 * noise.noise(Vector((2.2 * math.cos(a), 2.2 * math.sin(a), seed * 3))) for a in np.linspace(0, 2 * pi, n, endpoint=False)]; prof = [(hr, -.34), (hr + .03, -.44), (.40, -.50), (.44, -.45), (.66, -.47), (.70, -.42), (.90, -.38), (.975, -.25), (1, 0), (.975, .25), (.90, .38), (.70, .42), (.40, .50), (hr + .03, .44), (hr, .34)]; V, F = [], []
    for i in range(n):
        a = 2 * pi * i / n
        for q, y in prof: k = r * q * lerp(1, rim[i], _ss(.2, 1, q)); V.append((k * math.cos(a), y * th + .012 * r * noise.noise(Vector((q * 5 * math.cos(a), q * 5 * math.sin(a), y + seed))), k * math.sin(a)))
    m = len(prof); F = [(i * m + j, ((i + 1) % n) * m + j, ((i + 1) % n) * m + (j + 1) % m, i * m + (j + 1) % m) for i in range(n) for j in range(m)]; me = bpy.data.meshes.new('rai'); me.from_pydata(V, [], F); me.materials.append(mat('rai', '#cfc4b0', .9, bump=.9, bump_scale=7 / max(r, .3) ** .5, vary=.28)); o = bpy.data.objects.new('rai', me); bpy.context.collection.objects.link(o); o.parent = g; [setattr(p, 'use_smooth', True) for p in me.polygons]
    if moss:
        mm = mat('moss', '#8fa468', 1, bump=1, bump_scale=18, vary=.3)
        for i in range(int(9 * moss)):
            a = R.uniform(.3, pi - .3); q = R.uniform(.80, .98); [ball((r * R.uniform(.04, .08), th * .05, r * R.uniform(.03, .05)), (r * (q * math.cos(a) + R.uniform(-.07, .07)), -th * lerp(.42, .24, _ss(.88, 1, q)), r * (q * math.sin(a) + R.uniform(-.04, .04))), mm, g, seg=14) for _ in range(5)]
    return g
def sandm(): return mat('ysand', '#f4dfa8', .95, bump=.5, bump_scale=14, vary=.1)
def daylight(mood='day'):
    if mood == 'day': sky('#2f86e8', '#9ad4ff', '#f0faff', 1.0); return sun((math.radians(46), math.radians(-24), math.radians(-28)), 4.2, '#fff0d0', .02)
    sky('#4a5ac0', '#ff9a6a', '#ffd88a', .85); area((1.5, -3, 2), (0, 0, .8), 2, 40, '#ffd8b0'); return sun((math.radians(66), 0, math.radians(-38)), 3.6, '#ffc07a', .03)
def palms(spots): P = [Copies(palm(5, 1)), Copies(palm(5, 2, '#5cae40'))]; [P[i % 2].add((x, y, 0), a, s) for i, (x, y, a, s) in enumerate(spots)]
def seaplane(z=-.30, y0=8, col='#12a8c8'): box((400, 300, .1), (0, y0 + 150, z), mat('ysea', col, .10, coat=.7, bump=.4, bump_scale=2, vary=.12))
def shore(mood='day', tr=True):
    """Beach with the sea behind."""
    L = daylight(mood); surface(lambda a, b: .05 * noise.noise(Vector((a * .5, b * .5, 0))) - .13 * max(0, b - 3.0), np.linspace(-14, 14, 80), np.linspace(-5, 9, 60), sandm()); seaplane(-.26, 4, '#12a8c8' if mood == 'day' else '#3a7ab0'); tube([(a, 4.75 + .22 * math.sin(a * 1.1) + .10 * math.sin(a * 2.7), -.20) for a in np.linspace(-16, 16, 70)], .08, mat('foam', '#ffffff', .8, emit=.3)); [ball((r, r * .4, h), (x, 150, -2), mat('isle', '#3f8f5a', .95, vary=.2), seg=32) for x, r, h in ((-45, 34, 9), (50, 26, 7))]; tr and palms(((-2.5, 2.8, .2, 1.0), (2.7, 3.2, 3.0, .92), (-4.6, 4.0, .6, 1.1), (5.0, 3.6, 2.6, 1.05))); return L
def village(mood='day', near=True):
    """Grassy clearing with a stone path, palms and a hill behind."""
    L = daylight(mood); gr = mat('ygr', '#62b03e', .95, bump=1, bump_scale=4, vary=.3); surface(lambda a, b: .05 * noise.noise(Vector((a * .5, b * .5, 0))) - .02, np.linspace(-20, 20, 90), np.linspace(-6, 44, 90), gr); pa = mat('ypath', '#d8c8a0', .95, bump=.7, bump_scale=6, vary=.15); R = random.Random(3); [ball((.34 * R.uniform(.7, 1.2), .26 * R.uniform(.8, 1.2), .05), (.25 * math.sin(y * .5) + R.uniform(-.5, .5), y, .02), pa, seg=14) for y in np.arange(-2.5, 20, .30) for _ in range(2)]; [ball((r, r * .5, h), (x, 62, -2), mat('hill_', '#3f8f4a', .95, bump=.6, bump_scale=.6, vary=.3), seg=36) for x, r, h in ((-24, 26, 13), (14, 30, 17), (44, 20, 9))]; palms(((-3.2, 5.5, .3, 1.15), (3.4, 6.5, 2.8, 1.2), (-5.2, 9, .8, 1.3), (5.8, 10, 2.4, 1.25), (-2.9, 13, .2, 1.3), (3.0, 15, 3.1, 1.35), (-8, 14, 1, 1.4), (8.5, 15, 2, 1.4))); bl = leafm = mat('bush', '#3f8a34', .95, bump=1, bump_scale=8, vary=.35); [ball((R.uniform(.5, 1), .6, R.uniform(.35, .7)), (q * R.uniform(3.6, 7), y, .2), bl, seg=20) for y in np.arange(4, 18, 1.2) for q in (1, -1)]; return L
def stones_row(skip=(), n=5): [setattr(stone(r, .22 * r + .05, .7, i + 2), 'location', (x, y, r * .94)) for i, (x, y, r) in enumerate(((-1.5, 2.6, .70), (1.55, 3.2, .85), (-1.75, 4.6, .9), (1.75, 5.4, .7), (-1.9, 7.0, .8), (1.95, 7.8, .95))[:n + 1]) if i not in skip]
def bubble(loc, w=1.0, h=.66, tail=(-.3, -.6)):
    """Thought bubble facing the camera."""
    g = empty(loc); m = mat('bubw', '#ffffff', .6, emit=.55); b = blob([((x * w, 0, z * h), (r * w, .05, r * h * 1.25)) for x, z, r in ((-.42, 0, .30), (0, .10, .40), (.42, 0, .30), (.2, -.18, .34), (-.2, -.18, .34))], .018, 4, 'bb'); b.data.materials.append(m); b.parent = g; [nosh(ball((r, .03, r), (tail[0] * k, 0, tail[1] * k), m, g, seg=20)) for k, r in ((.86, .07), (1.08, .045))]; nosh(b); return g
def popin(g, t, a, s=1): k = ease((t - a) / .22); g.scale = (max(.001, s * k * (1 + .22 * math.sin(pi * k))),) * 3

# ---------- under the sea ----------
def fish(col='#ffb020', st='#ffffff', s=1): g = empty(name='fish'); g.scale = (s,) * 3; m = mat('fi' + col, col, .35, coat=.5); b = blob([((0, 0, 0), (.13, .05, .085)), ((.08, 0, 0), (.08, .035, .05))], .008, 5, 'fi'); b.data.materials.append(m); b.parent = g; tl = empty((.15, 0, 0), g); [ball((.05, .010, .035), (.035, 0, q * .03), m, tl, (0, q * -.7, 0), seg=14) for q in (1, -1)]; [ball((.018, .054, .075), (x, 0, 0), mat('fs' + st, st, .4), g, seg=16) for x in (-.02, .06)]; ball((.06, .010, .035), (.01, 0, .085), m, g, seg=14); [(ball(.020, (-.085, q * .038, .018), mat('fw', '#ffffff', .2, coat=1), g, seg=14), ball(.011, (-.096, q * .052, .018), mat('ek', '#0c0d12', .05, coat=1), g, seg=12)) for q in (1, -1)]; return dict(root=g, tail=tl)
def deep(dark=1.0):
    """Sandy sea floor: blue haze, light shafts, coral. Returns an update function."""
    sky('#4fc8f0', '#1a86c8', '#0c4a86', .9 * dark); sun((math.radians(24), math.radians(12), 0), 3.0 * dark, '#bfefff', .05); surface(lambda a, b: .14 * noise.noise(Vector((a * .5, b * .5, 0))) + .02 * math.sin(b * 9 + 2 * math.sin(a * 1.3)), np.linspace(-12, 12, 130), np.linspace(-4, 22, 140), mat('ufl', '#c8c090', .95, bump=.4, bump_scale=12, vary=.12)); V = [veil((0, y, 3), (40, 12), '#1a78b8', .55, .9, (1, 1.4), emit=.55) for y in (7, 11, 16)]; R = random.Random(7); C_ = ('#ff6a8a', '#ffb03a', '#b06ae8', '#ff8a5a', '#5ae0c0')
    for x, y, s in ((-1.7, 1.9, 1), (1.75, 1.5, .9), (-1.2, .1, .5), (2.4, 3.6, 1.3), (-2.9, 3.6, 1.4), (1.25, -.1, .45)):
        m = mat('cor%d' % (R.randrange(5)), C_[R.randrange(5)], .7, bump=.5, bump_scale=14); k = R.randrange(3)
        if k == 0: [tube([(x, y, 0), (x + .22 * s * math.cos(a), y + .15 * s * math.sin(a), .35 * s), (x + .34 * s * math.cos(a + .3), y + .2 * s * math.sin(a), .7 * s)], .045 * s, m, None, [1.3, 1, .7]) for a in np.arange(0, 6.2, .8)]
        elif k == 1: [ball(.17 * s * R.uniform(.6, 1.1), (x + R.uniform(-.25, .25) * s, y + R.uniform(-.2, .2) * s, .1 * s + .15 * s * R.random()), m, seg=20) for _ in range(8)]
        else: [cyl(.05 * s, .5 * s * R.uniform(.5, 1), (x + .12 * s * math.cos(i * 1.1), y + .1 * s * math.sin(i * 1.1), .2 * s), m, .08 * s) for i in range(6)]
    RY = []
    for i in range(5): a = nosh(box((.5 + .2 * (i % 2), .01, 9), (-2 + i * 1.05, 3.6 + .5 * (i % 3), 3.6), soft('#d0f4ff', .035, .6), (0, .22, 0))); a.visible_glossy = False; RY.append(a)
    BB = [nosh(ball(R.uniform(.012, .035), (0, 0, -9), glass('bub', '#e8fbff', 1.1), seg=12)) for _ in range(26)]; B = [(R.uniform(-1.8, 1.8), R.uniform(-.8, 3), R.random(), R.uniform(.5, 1)) for _ in BB]; W = [[tube([(x, y, 0), (x, y, .01)], .01, mat('kelp', '#3f9a4a', .8)), x, y] for x, y in ()]
    def up(t): [setattr(o.location, 'x', -2 + i * 1.05 + .14 * math.sin(t * .8 + i * 2)) for i, o in enumerate(RY)]; [setattr(o, 'location', (x + .05 * math.sin(t * 4 + q * 9), y, 4 * ((t * .35 * v + q) % 1))) for o, (x, y, q, v) in zip(BB, B)]
    return up
def school(n=7, seed=3): R = random.Random(seed); return [(fish(*(('#ffb020', '#ffffff'), ('#3a8af0', '#ffe24a'), ('#ff5a6a', '#ffffff'))[i % 3], 1.1), R.uniform(0, 5), R.uniform(.2, 2.6), R.uniform(.6, 2.3), (1, -1)[i % 2] * R.uniform(.45, .8)) for i in range(n)]
def swim(S, t):
    for i, (f, x, y, z, v) in enumerate(S): xx = (x + v * t) % 5 - 2.5; f['root'].location = (xx, y, z + .06 * math.sin(t * 2 + i)); f['root'].rotation_euler = (0, 0, (pi if v > 0 else 0) + .12 * math.sin(t * 7 + i)); f['tail'].rotation_euler.z = .5 * math.sin(t * 13 + i)
def sunk(s=1.0, moss=.5): g = stone(1.0, .26, moss, 4); g.location = (.0, 1.15, .86); g.rotation_euler = (-.16, .06, -.10); ball((1.15, .6, .16), (0, 1.1, -.02), mat('ufl', '#c8c090', .95, bump=.4, bump_scale=12, vary=.12)); return g
def s_bottom():
    """The family's fortune, at the bottom of the ocean."""
    up = deep(); sunk(); S = school(9); area((-1.5, -2.5, 3.2), (0, 1, .9), 1.5, 90, '#d8f6ff'); cam = Cam(31)
    def f(t, D): up(t); swim(S, t); cam.put(lerp((.5, -2.1, 2.6), (.05, -2.3, 1.15), ease(t / D)), lerp((.1, 1.2, 1.6), (0, 1.1, 1.05), ease(t / D)), None, .012, t * .7)
    return f
def s_counts():
    """It still counts as money: a proud family, a thought of the stone."""
    shore(); P = [who('dad'), who('mom'), who('kid')]; b = bubble((.10, .9, 2.55), 1.25, .9, (-.25, -.72)); s = stone(.27, .07, .6, 4, b); s.location = (-.22, -.10, .03); ck = [box((.045, .03, l), loc, mat('okg', '#2fb04a', .5, emit=.4), (0, a, 0), b, .01) for l, loc, a in ((.16, (.22, -.10, -.02), -.75), (.34, (.37, -.10, .06), .6))]; cam = Cam(33)
    def f(t, D):
        for i, (p, x, y, yw) in enumerate(zip(P, (-.52, .50, .0), (.95, 1.0, .35), (pi + .15, pi - .15, pi))): put(p, x, y, yw, .03 + .03 * abs(math.sin(t * 5 + i)) * (t > 1.2)); arm(p, 0, .9 if i < 2 else 2.5, -.1 if i < 2 else -.4, 1.6 if i < 2 else .2); arm(p, 1, .9 if i < 2 else 2.5, -.1 if i < 2 else -.4 + .2 * math.sin(t * 9), 1.6 if i < 2 else .2); blink_p(p, t, (.6 + .3 * i, 2.0)); p['head'].rotation_euler.y = .06 * math.sin(t * 3 + i)
        popin(b, t, .25); u = ease((t - 1.25) / .2); [setattr(o, 'hide_render', u < .05) for o in ck]; s.rotation_euler.z = .5 * math.sin(t * 1.6); cam.put(lerp((.15, -3.0, 1.55), (.05, -3.4, 1.6), ease(t / D)), (0, .8, 1.52), None, .004, t)
    return f
def s_look():
    """To understand that, look at the money: a kid with a magnifying glass and a stone."""
    village(); stones_row((0, 1)); s = stone(.85, .24, .8, 5); s.location = (-.28, 1.1, .80); s.rotation_euler.z = .25; p = who('kid', 'wow'); g = empty(); _torus(.13, .018, (0, 0, .20), mat('mgr', '#e0a63a', .3, .7), g, (pi / 2, 0, 0)); cyl(.018, .20, (0, 0, -.02), mat('mgh', '#6a3a24', .5), parent=g); nosh(ball((.125, .012, .125), (0, 0, .20), glass('mgl', '#e8fbff', 1.25), g)); cam = Cam(33)
    def f(t, D): put(p, .52, .45, .75, .02); hold(p, 1, g, 1.45, .55, .1); arm(p, 0, .6, .1, .8); p['head'].rotation_euler = (0, .1 * math.sin(t * 3), .25 + .25 * math.sin(t * 1.5)); blink_p(p, t, (1.2,)); cam.put(lerp((.2, -3.2, 1.5), (.1, -2.0, 1.1), ease(t / D)), lerp((.0, 1.0, 1.2), (.05, .8, .92), ease(t / D)), None, .004, t)
    return f
def isle(r=3.2, seed=2, flat=False):
    """Green island with a reef ring, top view scale model."""
    g = empty(); R = random.Random(seed); f = lambda x, y: (lambda a, q: q / (r * (1 + .28 * noise.noise(Vector((1.3 * math.cos(a), 1.3 * math.sin(a), seed))) + .10 * noise.noise(Vector((4 * math.cos(a), 4 * math.sin(a), seed))))))(math.atan2(y, x), math.hypot(x, y)); xs = np.linspace(-1.7 * r, 1.7 * r, 120)
    def h(x, y): k = f(x, y); return -.16 + .22 * (1 - _ss(.95, 1.25, k)) + .05 * (1 - _ss(.86, .97, k)) + (1 - _ss(.1, .85, k)) * r * .17 * (1 + .7 * noise.noise(Vector((x * 1.2 / r * 3, y * 1.2 / r * 3, 4))))
    o = surface(h, xs, xs, mat('isand', '#f2dca0', .95, bump=.4, bump_scale=10)); o.data.materials.append(mat('igrn', '#4fa03a', .95, bump=1, bump_scale=5, vary=.35)); [setattr(p, 'material_index', int(f(p.center[0], p.center[1]) < .84)) for p in o.data.polygons]; o.parent = g; ball((r * 1.62, r * 1.5, .05), (0, 0, -.06), mat('lag', '#3fd0d0', .12, coat=.8), g); return g, f
def s_island():
    """The island of Yap, in the Pacific."""
    daylight(); box((600, 600, .1), (0, 100, -.12), mat('ysea2', '#0f7ab8', .12, coat=.7, bump=.35, bump_scale=1.2, vary=.1)); g, f_ = isle(3.0); P = [Copies(palm(5, 1)), Copies(palm(5, 2, '#5cae40'))]; R = random.Random(5); n = 0
    while n < 46:
        x, y = R.uniform(-3.2, 3.2), R.uniform(-3.2, 3.2)
        if .55 < f_(x, y) < .88: P[n % 2].add((x, y, .10), R.uniform(0, 6), R.uniform(.10, .16)); n += 1
    bush = Copies(ball((.20, .20, .15), (0, 0, 0), mat('bush', '#3f8a34', .95, bump=1, bump_scale=8, vary=.35), seg=16)); k = 0
    while k < 90:
        x, y = R.uniform(-2.6, 2.6), R.uniform(-2.6, 2.6)
        if f_(x, y) < .62: bush.add((x, y, .30 + .28 * (1 - f_(x, y))), 0, R.uniform(.6, 1.5)); k += 1
    t_ = text('YAP', 1.25, (0, 1.6, 2.35), mat('t47', '#ffffff', .4, emit=.9), depth=.08); cl = [nosh(blob([((-.5, 0, 0), (.5, .3, .22)), ((.1, 0, .1), (.6, .35, .32)), ((.7, 0, 0), (.45, .3, .2))], .04, 3, 'cld')) for _ in range(3)]; [c.data.materials.append(mat('cldm', '#ffffff', .9, emit=.35)) for c in cl]; cam = Cam(31)
    def f(t, D): a = -.25 + .18 * t; k = ease(t / D); cam.put((lerp(9.5, 8.3, k) * math.sin(a), -lerp(9.5, 8.3, k) * math.cos(a), lerp(7.4, 5.8, k)), (0, 0, .75), None, .01, t); popin(t_, t, .1); t_.rotation_euler = (pi / 2, 0, a); [setattr(c, 'location', (-4 + 3.6 * i + .25 * t, 2.8 - 1.5 * (i % 2), 2.6 + .5 * i)) for i, c in enumerate(cl)]
    return f
def s_disks():
    """Money made of stone: giant disks along the path."""
    village(); stones_row(); s = stone(1.0, .27, .7, 9); s.location = (.62, 1.5, .94); s.rotation_euler.z = -.22; p = who('mom'); cam = Cam(31)
    def f(t, D): put(p, -.55, .9, pi - .35 - .5 * (1 - ease((t - .6) / .4)), .02); k = ease((t - .5) / .3); arm(p, 0, .1 + 1.45 * k, .25, .1); arm(p, 1, .15, .1, .25); p['head'].rotation_euler.z = -.3; blink_p(p, t, (.9, 2.3)); cam.put(lerp((.0, -2.0, 1.2), (.15, -3.5, 1.75), ease(t / D)), lerp((.35, 1.4, 1.1), (.05, 2.4, 1.28), ease(t / D)), None, .005, t)
    return f
def s_hole():
    """A hole in the middle, with a kid looking through."""
    village(); s = stone(1.55, .34, .7, 12); s.location = (0, 1.0, 1.02); p = who('kid', 'happy'); s.rotation_euler.z = .0; cam = Cam(36)
    def f(t, D): k = ease((t - .15) / .3); put(p, lerp(-.5, 0, k), 1.55, pi, lerp(-.20, .02, k) + .0); p['root'].location.z = lerp(-.2, .0, k); p['head'].rotation_euler.y = .18 * math.sin(t * 5); blink_p(p, t, (.85,)); cam.put(lerp((.1, -1.6, 1.15), (0, -1.15, 1.06), ease(t / D)), (0, 1, 1.03), None, .004, t)
    return f
def s_biggest():
    """The biggest: about twelve feet across, next to a grown-up."""
    village(); s = stone(1.83, .45, 1.0, 21); s.location = (.15, 2.0, 1.76); p = who('dad', 'wow'); wh = mat('t47', '#ffffff', .4, emit=.9); g = empty((.15, 1.35, 4.02)); bar = box((1, .03, .045), (0, 0, 0), wh, parent=g); E_ = [box((.045, .03, .30), (0, 0, 0), wh, parent=g) for _ in (0, 1)]; tx = text('12 FT', .50, (.15, 1.35, 4.22), wh, depth=.02); cam = Cam(31)
    def f(t, D): put(p, -.75, .75, pi - .9 + .5 * math.sin(t), .02); p['head'].rotation_euler = (-.35 * ease(t / .5), 0, -.2); [arm(p, j, 1.8, -.15, 1.8, .5) for j in (0, 1)]; blink_p(p, t, (1.3,)); k = ease((t - .9) / .5); bar.scale.x = max(.001, 3.66 * k); [setattr(o.location, 'x', q * 1.83 * k) for o, q in zip(E_, (1, -1))]; popin(tx, t, 1.1); cam.put(lerp((-.1, -3.2, 1.3), (.1, -5.3, 2.2), ease(t / D)), lerp((-.2, 1.2, 1.5), (.1, 1.8, 2.45), ease(t / D)), None, .005, t)
    return f
def s_weigh():
    """Over four tons: it balances an elephant on a seesaw."""
    village(); wd = mat('ssw', '#c87a3a', .6, bump=.4, bump_scale=6, vary=.15); b = empty((0, 2.4, .95)); box((6.2, 1.2, .16), (0, 0, 0), wd, parent=b, bevel=.04); cyl(.55, 1.2, (0, 2.4, .42), mat('ssb', '#e0483a', .5), .18, rot=(pi / 2, 0, 0)); s = stone(1.15, .55, .7, 21, b); s.location = (1.95, 0, 1.18); e = elephant(); e = e['root'] if isinstance(e, dict) else e[0] if isinstance(e, tuple) else e; bpy.context.view_layer.update(); P = [o.matrix_world @ Vector(c) for o in [e] + list(e.children_recursive) if o.type == 'MESH' for c in o.bound_box]; lo = [min(p[i] for p in P) for i in range(3)]; hi = [max(p[i] for p in P) for i in range(3)]; print('ELE', lo, hi); k0 = 2.1 / (hi[2] - lo[2]); w = empty(parent=b); e.parent = w; e.location = (-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2]); w.scale = (k0,) * 3; w.location = (-1.85, 0, .08); w.rotation_euler.z = ELE_YAW; tx = text('4+ TONS', .55, (.0, 1.6, 4.35), mat('t47', '#ffffff', .4, emit=.9), depth=.02); cam = Cam(30)
    def f(t, D): q = max(0, t - .35); a = .03 - .25 * math.exp(-q * 2.2) * math.cos(q * 7); b.rotation_euler.y = a; popin(tx, t, 1.3); cam.put(lerp((.1, -7.4, 2.2), (0, -8.2, 2.4), ease(t / D)), (0, 2.4, 2.20), None, .006 + .02 * math.exp(-q * 4) * (q > 0), t * 3)
    return f
ELE_YAW = 0
def canoe():
    """Outrigger sailing canoe, bow to +X, 7 long, waterline at z = 0."""
    g = empty(name='canoe'); wd = mat('cwd', '#8a4a2a', .6, bump=.3, bump_scale=8, vary=.2); lt = mat('clt', '#d8a868', .7, bump=.3, bump_scale=8); V, F = [], []; X = np.linspace(-3.5, 3.5, 41)
    for x in X: u = abs(x) / 3.5; w = .36 * (1 - u ** 2.6) + .02; top = .42 + .62 * u ** 4; V += [(x, -w, top), (x, -w * .8, .05), (x, 0, -.28 + .5 * u ** 3), (x, w * .8, .05), (x, w, top)]
    F = [(i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5) for i in range(40) for j in range(4)]; me = bpy.data.meshes.new('hl'); me.from_pydata(V, [], F); me.materials.append(wd); o = bpy.data.objects.new('hl', me); bpy.context.collection.objects.link(o); o.parent = g; m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .05; [setattr(p, 'use_smooth', True) for p in me.polygons]; [tube([(x, q * (.36 * (1 - (abs(x) / 3.5) ** 2.6) + .03), .42 + .62 * (abs(x) / 3.5) ** 4) for x in X], .035, lt, g) for q in (1, -1)]
    tube([(-2.2, 2.0, .12), (-1, 2.0, -.02), (1, 2.0, -.02), (2.2, 2.0, .12)], .13, wd, g, [.5, 1, 1, .5]); [tube([(x, -.5, .50), (x, .8, .56), (x, 2.0, .08)], .045, lt, g) for x in (-.9, .9)]; [box((.16, 1.5, .03), (-.95 + .19 * i, .25, .54), lt, parent=g, bevel=.008) for i in range(11)]; tube([(1.0, 0, .4), (.3, 0, 4.0)], .05, lt, g); sl = mat('csl', '#f4e4c0', .9, bump=.3, bump_scale=10, sss=.2); A, B, C_ = Vector((2.9, 0, .95)), Vector((-.9, 0, 5.2)), Vector((-2.6, 0, 1.5)); n = 14; V, F = [], []
    for i in range(n + 1):
        for j in range(n + 1): u, v = i / n, j / n; p = A.lerp(B, u).lerp(A.lerp(C_, u), v); V.append((p.x, p.y - .55 * math.sin(pi * v) * math.sin(pi * min(1, u)) ** .7 if u > 0 else 0, p.z))
    F = [(i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j) for i in range(n) for j in range(n)]; me = bpy.data.meshes.new('sl'); me.from_pydata(V, [], F); me.materials.append(sl); o = bpy.data.objects.new('sl', me); bpy.context.collection.objects.link(o); o.parent = g; [setattr(p, 'use_smooth', True) for p in me.polygons]; tube([A, B], .05, lt, g); tube([A, C_], .05, lt, g); return g
def paddler(k, parent, loc, yaw): p = person(**F_[k]); stand(p); p['root'].parent = parent; p['root'].location = loc; p['root'].rotation_euler.z = yaw; return p
class Sea:
    """Rolling blue water around the camera target."""
    def __init__(s, a=.12, col='#0f8ab8', x=(-40, 40), y=(-7, 90), n=(170, 190)): s.a = a; ys = np.linspace(0, 1, n[1]) ** 2.0 * (y[1] - y[0]) + y[0]; s.o = surface(lambda a, b: 0, np.linspace(*x, n[0]), ys, mat('rsea', col, .10, coat=.7, bump=.35, bump_scale=2.5, vary=.1)); s.X = np.array([v.co[:] for v in s.o.data.vertices])
    def h(s, x, y, t): return s.a * (np.sin(x * .9 + t * 1.7) + .7 * np.sin(x * .5 - y * .8 + t * 1.3) + .45 * np.sin(x * 1.9 + y * 1.3 + t * 2.3))
    def put(s, t): P = s.X.copy(); P[:, 2] = s.h(P[:, 0], P[:, 1], t); s.o.data.vertices.foreach_set('co', P.ravel()); s.o.data.update()
def ride(g, S, x, y, t, yaw): g.location = (x, y, float(S.h(x, y, t))); g.rotation_euler = (.35 * float(S.h(x, y + 1, t) - S.h(x, y - 1, t)), -.5 * float(S.h(x + 1, y, t) - S.h(x - 1, y, t)) / 1.0, yaw)
def s_sea():
    """They came by sea: a canoe tows a stone on a raft."""
    daylight(); S = Sea(.09); c = canoe(); paddler('dad', c, (-2.0, 0, .15), -pi / 2); paddler('ann', c, (1.2, -.30, .22), -pi / 2); rf = empty(); [cyl(.11, 2.5, (0, -.9 + .23 * i, 0), mat('bam', '#c8b05a', .6, bump=.3, bump_scale=8, vary=.15), parent=rf, rot=(0, pi / 2, 0)) for i in range(9)]; s = stone(.95, .26, 0, 4, rf); s.location = (0, 0, 1.02); [tube([(q * .55, r * .3, .1), (q * .3, 0, .9)], .05, mat('clt', '#d8a868', .7), rf) for q in (1, -1) for r in (1, -1)]; [ball((r, r * .4, h), (x, 150, -2), mat('isle', '#3f8f5a', .95, vary=.2), seg=32) for x, r, h in ((-50, 30, 9),)]; fo = mat('foam', '#ffffff', .8, emit=.3); W = [ball((.16, .07, .04), (0, 0, -9), fo, seg=10) for _ in range(40)]; rp = [ball(.022, (0, 0, 0), mat('rope', '#d8c08a', .9), seg=8) for _ in range(26)]; cam = Cam(31)
    def f(t, D):
        S.put(t); x = -.2 + .55 * t; ride(c, S, x + 1.0, 5.2, t, .12); ride(rf, S, x - 4.0, 4.2, t, .15); c['k'] = 0
        a, b = Vector((x - 2.35, 4.85, c.location.z + .75)), Vector((x - 2.8, 4.4, rf.location.z + .12)); [setattr(o, 'location', a.lerp(b, i / 25)) for i, o in enumerate(rp)]
        for i, o in enumerate(W): u = (i * .137 + t * .5) % 1; q = i % 2; bx = (x + 4.3, x - 2.7)[q]; xx = bx - 3.5 * u; yy = (5.5, 4.35)[q] - .3 - .7 * u; o.location = (xx, yy, float(S.h(xx, yy, t)) + .01); o.scale = (1.4 - u,) * 3
        cam.put(lerp((-2.2, -5.6, 2.2), (-.2, -6.4, 2.5), ease(t / D)), lerp((-3.0, 4, 1.4), (-.6, 5, 2.15), ease(t / D)), None, .01, t)
    return f
def s_miles():
    """250 miles of sea between two islands, seen from above."""
    daylight(); box((600, 600, .1), (0, 100, -.12), mat('ysea2', '#0f7ab8', .12, coat=.7, bump=.35, bump_scale=1.2, vary=.1)); A, B = Vector((-1.5, -2.6, 0)), Vector((1.35, 3.1, 0)); g, _ = isle(.62, 5); g.location = A; h, _ = isle(.85, 2); h.location = B; wh = mat('t47', '#ffffff', .4, emit=.9); ds = [box((.16, .05, .03), (0, 0, -9), wh) for _ in range(22)]; c = canoe(); c.scale = (.13,) * 3; s = stone(.95, .26, 0, 4, c); s.location = (-4.6, 0, .9); tx = text('250 MILES', .56, (0, 0, .9), wh, depth=.03); bd = [text(q, .42, (0, 0, .8), wh, depth=.02) for q in ('YAP', 'PALAU')]; [setattr(o, 'visible_glossy', False) for o in bd + [tx]]; [setattr(o, 'visible_shadow', False) for o in bd + [tx]]; cam = Cam(31)
    def f(t, D):
        k = .06 + .80 * ease((t + .1) / D); mid = lambda u: A.lerp(B, u) + Vector((.55 * math.sin(pi * u), -.25 * math.sin(pi * u), 0)); p = mid(k); q = mid(min(1, k + .02)); ang = math.atan2(q.y - p.y, q.x - p.x); c.location = p + Vector((0, 0, .02)); c.rotation_euler = (.05 * math.sin(t * 6), .05 * math.sin(t * 5), ang)
        for i, o in enumerate(ds): u = (i + .5) / 22; w = mid(u); v = mid(u + .01); o.location = (w.x, w.y, .03) if .12 < u < k - .05 else (0, 0, -9); o.rotation_euler.z = math.atan2(v.y - w.y, v.x - w.x)
        cp = Vector((0, -6.6, 8.2)); cam.put(cp, (0, .25, .2), None, .006, t); ro = (Vector((0, .25, .2)) - cp).to_track_quat('-Z', 'Y').to_euler(); popin(tx, t, .25); tx.rotation_euler = ro; tx.location = (-.55, 1.35, .75)
        for o, l in zip(bd, ((1.35, 4.15, .55), (-1.5, -3.95, .4))): o.rotation_euler = ro; o.location = l
    return f
def s_pocket():
    """You don't put that in your pocket."""
    village(); stones_row((0, 1, 2)); s = stone(1.05, .30, .6, 9); p = who('pop', 'sad'); SW = [ball((.014, .010, .024), (0, 0, -9), mat('swt', '#9ae0ff', .1, coat=1, emit=.3), seg=10) for _ in range(5)]; cam = Cam(33)
    def f(t, D): j = .012 * math.sin(t * 34) * (t > .3); s.location = (.50 + j, .95, 1.0); s.rotation_euler = (0, .03 * math.sin(t * 7), .95); put(p, -.42, .80, pi - .55 + .0, .02); p['body'].rotation_euler.y = .12 + .03 * math.sin(t * 20); arm(p, 0, 1.25, .25, .35 + .1 * math.sin(t * 9)); arm(p, 1, 1.15, -.25, .55 + .1 * math.sin(t * 9)); p['head'].rotation_euler = (.10, -.1, .25 - .5 * ease((t - 1.1) / .2)); blink_p(p, t, (.5, 1.3)); [setattr(o, 'location', (-.42 + (1, -1)[i % 2] * (.16 + .35 * u), .70, 1.62 + .35 * u - .8 * u * u)) for i, o in enumerate(SW) for u in [(t * 1.6 + i * .2) % 1]]; cam.put(lerp((.1, -2.5, 1.3), (.1, -2.9, 1.3), ease(t / D)), (.02, .8, 1.10), None, .004, t)
    return f
def crowd(P, t, spots):
    for i, (p, (x, y, yw)) in enumerate(zip(P, spots)): put(p, x, y, yw, .02); blink_p(p, t, (.5 + .37 * i, 1.9 + .3 * i)); p['head'].rotation_euler.y = .05 * math.sin(t * 2.6 + i)
def s_yours():
    """You just tell everybody: that one's yours now."""
    village(); stones_row((0, 1, 2, 3)); s = stone(.95, .27, .7, 9); s.location = (.0, 1.7, .90); tg = empty((0, 1.48, 1.28)); tb = box((.78, .03, .30), (0, 0, 0), mat('tag', '#fff6dc', .8), parent=tg, bevel=.03); a = text('MINE', .17, (0, -.022, -.06), mat('ink2', '#1a4a7a', .6), parent=tg, depth=.004); b = text('YOURS', .17, (0, .022, -.06), mat('ink3', '#c0392e', .6), (pi / 2, 0, pi), tg, .004); P = [who(k) for k in ('pop', 'ann', 'dad', 'kid')]; cam = Cam(32)
    def f(t, D):
        crowd(P, t, ((-.62, .75, pi - .55), (.62, .85, pi + .5), (-1.15, 1.75, pi - .5), (.95, .1, pi + .9))); k = ease((t - .25) / .25); arm(P[0], 0, 1.5 * k + .1, -.2 + .5 * k, .1); arm(P[0], 1, .3, .1, .4); u = ease((t - 1.75) / .3); tg.rotation_euler.z = pi * u; q = ease((t - 2.0) / .25); [arm(P[1], j, lerp(.2, 2.5, q), -.4 + .15 * math.sin(t * 11), lerp(.4, .2, q)) for j in (0, 1)]; P[1]['root'].location.z = .02 + .10 * abs(math.sin(t * 8)) * q; [arm(P[i], j, lerp(.2, 1.35, q), -.28 + .12 * math.sin(t * 22), .75) for i in (2, 3) for j in (0, 1)]; cam.put(lerp((.1, -3.1, 1.55), (.0, -2.8, 1.45), ease(t / D)), (0, 1, 1.15), None, .004, t)
    return f
def s_stays():
    """The stone stays put while days go by."""
    L = village(); stones_row((0, 1)); s = stone(1.05, .29, .9, 9); s.location = (.0, 1.5, .98); bg = [n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'][0]; h = empty(); b = ball((.07, .10, .06), (0, 0, .05), mat('hen', '#ffffff', .9, sheen=.5), h); ball(.045, (0, -.09, .12), mat('hen', '#ffffff', .9, sheen=.5), h); ball((.012, .03, .03), (0, -.09, .17), mat('cmb', '#e0322e', .6), h); cyl(.014, .04, (0, -.145, .12), mat('bk', '#ffb02a', .5), .002, h, (pi / 2, 0, 0)); ball((.02, .05, .06), (0, .10, .10), mat('hen', '#ffffff', .9, sheen=.5), h); h.scale = (1.5,) * 3; cam = Cam(33)
    def f(t, D): a = t / D * 2 * 2 * pi; d = .5 + .5 * math.cos(a); L.data.energy = .25 + 4 * d; L.rotation_euler = (math.radians(46), math.radians(-60 * math.sin(a)), math.radians(-28)); bg.inputs[1].default_value = .12 + .9 * d; L.data.color = (1, lerp(.55, .9, d), lerp(.5, .75, d)); h.location = (-1.3 + 1.6 * t, .55, .02 + .03 * abs(math.sin(t * 14))); h.rotation_euler.z = pi / 2; cam.put(lerp((.1, -2.6, 1.3), (.1, -2.45, 1.25), ease(t / D)), (0, 1.3, 1.02), None, .003, t)
    return f
def s_recall():
    """And everyone remembers: the same stone over every head."""
    village(); P = [who(k) for k in ('dad', 'mom', 'pop')]; B = []
    for x in (-.62, 0, .62): b = bubble((x, 1.0, 2.14), .37, .40, (0, -.34)); s = stone(.15, .04, .0, 9, b); s.location = (0, -.07, .02); B.append((b, s))
    cam = Cam(33)
    def f(t, D): crowd(P, t, ((-.62, 1.05, pi + .1), (.0, 1.0, pi), (.62, 1.05, pi - .1))); [(popin(b, t, .08 + .16 * i), setattr(s.rotation_euler, 'z', .5 * math.sin(t * 3))) for i, (b, s) in enumerate(B)]; [arm(p, 1 if i == 2 else 0, 1.7, -.06, 2.0) for i, p in enumerate(P)]; [arm(p, 0 if i == 2 else 1, .15, .1, .3) for i, p in enumerate(P)]; cam.put(lerp((.05, -3.1, 1.6), (0, -2.9, 1.6), ease(t / D)), (0, 1, 1.48), None, .004, t)
    return f
def stormy(a=.28): sky('#4a5a78', '#8a9ab8', '#c8d0dc', .9); sun((.8, 0, .5), 1.8, '#dfe8ff', .2); return Sea(a, '#1a6a8a')
def s_slips():
    """A big one slips off a canoe on the way home."""
    S = stormy(.20); c = canoe(); A = paddler('dad', c, (-2.1, 0, .15), -pi / 2); B = paddler('ann', c, (1.45, -.30, .22), -pi / 2); s = stone(1.0, .27, 0, 4, c); fo = mat('foam', '#ffffff', .8, emit=.3); R = random.Random(3); W = [(ball((.20, .10, .04), (0, 0, -9), fo, seg=10), R.uniform(-6, 6), R.uniform(1, 9)) for _ in range(46)]; rp = [tube([(-.35, -.3, .55), (0, -.1, 2.35), (.35, .9, .55)], .025, mat('rope', '#d8c08a', .9), c)]; cam = Cam(31)
    def f(t, D):
        S.put(t * 1.25); tt = t * 1.25; ride(c, S, .15 * t, 4.2, tt, .10); k = ease((t - 1.7) / 1.5); q = k * k; c.rotation_euler.x += .22 * q; s.location = (0, lerp(.25, -.95, k), lerp(1.50, 1.18, q)); s.rotation_euler = (lerp(0, .95, q), .06 * math.sin(t * 6), 0); rp[0].hide_render = t > 1.75
        for i, p in enumerate((A, B)): u = ease((t - 1.9) / .3); [arm(p, j, lerp(.5, 2.5, u), lerp(.1, -.4, u) + .2 * u * math.sin(t * 14), lerp(.8, .2, u)) for j in (0, 1)]; p['root'].rotation_euler.z = -pi / 2 + (pi * .55 if i == 1 else -.3) * u * (-1 if i == 1 else 1)
        for i, (o, x, y) in enumerate(W): o.location = (x - .25 * t, y, float(S.h(x - .25 * t, y, tt)) + .01)
        cam.put(lerp((.3, -4.6, 2.0), (.1, -3.3, 2.0), ease(t / D)), lerp((0, 4.2, 2.2), (0, 4.0, 1.85), ease(t / D)), None, .012, t * 1.4)
    return f
def s_splash():
    """Splash!"""
    S = stormy(.16); c = canoe(); A = paddler('dad', c, (-2.1, 0, .15), -.6); B = paddler('ann', c, (1.45, -.30, .22), pi + .6); s = stone(1.0, .27, 0, 4); w = mat('spl', '#eafaff', .1, coat=1, emit=.35); R = random.Random(5); D_ = [(ball(R.uniform(.03, .11), (0, 0, -9), w, seg=12), R.uniform(0, 2 * pi), R.uniform(.6, 2.2), R.uniform(3.0, 6.4)) for _ in range(150)]; CR = [nosh(_torus(1, .07, (0, 0, -9), mat('foam', '#ffffff', .8, emit=.3))) for _ in range(3)]; cam = Cam(31)
    def f(t, D):
        S.put(3 + t); ride(c, S, 0, 4.4, 3 + t, .10); c.rotation_euler.x += .20 * math.cos(t * 6) * math.exp(-t * 2); [arm(p, j, 2.5, -.4, .2) for p in (A, B) for j in (0, 1)]; z = .55 - 3.4 * t - 2 * t * t; s.location = (0, 2.75, z); s.rotation_euler = (1.0 + .6 * t, 0, 0); q = t - .06
        for o, a, r, v in D_: o.location = (r * (.35 + q) * math.cos(a), 2.6 + .6 * r * (.35 + q) * math.sin(a), .1 + v * q - 5.2 * q * q) if q > 0 else (0, 0, -9)
        for i, o in enumerate(CR): u = q - .12 * i; o.location = (0, 2.7, .10) if u > 0 else (0, 0, -9); o.scale = (.5 + 2.6 * u, .4 + 1.9 * u, 1)
        cam.put((.1, -3.3, 1.9), (0, 3.6, 1.45), None, .02 + .03 * math.exp(-t * 4), t * 4)
    return f
def s_gone():
    """Gone: it sinks away into the blue."""
    up = deep(.8); s = stone(1.0, .27, 0, 4); S = school(5, 8); BB = [nosh(ball(.03 + .012 * (i % 4), (0, 0, -9), glass('bub', '#e8fbff', 1.1), seg=12)) for i in range(26)]; cam = Cam(31)
    def f(t, D): up(t); swim(S, t); z = lerp(3.3, .95, ease(.15 + .85 * t / D)); s.location = (.1 * math.sin(t * 4), 1.15, z); s.rotation_euler = (-.5 * (1 - t / D) - .16, .3 * math.sin(t * 3), -.1); [setattr(o, 'location', (.9 * math.sin(i * 2.4), 1.0 + .3 * math.cos(i * 1.7), z + .7 + 1.6 * ((t * 1.2 + i * .13) % 1))) for i, o in enumerate(BB)]; cam.put((.1, -2.9, 1.5), (0, 1.1, lerp(2.1, 1.45, ease(t / D))), None, .006, t)
    return f
def s_agree():
    """Everybody agrees it is still down there."""
    shore(); P = [who(k) for k in ('dad', 'ann', 'pop', 'kid')]; b = bubble((.25, 1.6, 2.72), 1.25, .85, (.0, -.70)); ub = box((.90, .012, .40), (0, -.055, 0), mat('ubl', '#1a86c8', .5, emit=.5), parent=b, bevel=.10); s = stone(.15, .05, .4, 4, b); s.location = (.0, -.11, -.03); s.rotation_euler.y = .15; fl = fish('#ffb020', '#ffffff', .8); fl['root'].parent = b; cam = Cam(32)
    def f(t, D):
        crowd(P, t, ((-.66, .9, pi + .35), (.58, .95, pi - .4), (-.05, 1.5, pi), (.05, .15, pi + .2))); nod = .16 * max(0, math.sin(t * 7)) * (t > .5); [setattr(p['head'].rotation_euler, 'x', nod) for p in P]; k = ease((t - .3) / .25); arm(P[0], 1, 2.6 * k, .15, .1); arm(P[1], 0, 2.6 * k, .15, .1); [arm(P[i], j, .95, -.1, 1.6) for i in (2,) for j in (0, 1)]; arm(P[3], 1, 2.6 * k, -.35, .1); popin(b, t, .15); fl['root'].location = (.30 - .25 * t, -.12, .10); fl['tail'].rotation_euler.z = .5 * math.sin(t * 13); cam.put(lerp((.1, -3.3, 1.55), (.05, -3.0, 1.6), ease(t / D)), (.02, 1, 1.56), None, .004, t)
    return f
def coconut(parent=None): g = empty(parent=parent); ball((.10, .10, .105), (0, 0, 0), mat('coc', '#7a4e2c', .95, bump=1, bump_scale=30, vary=.2), g); [ball(.013, (.03 * math.cos(a), -.092, .03 + .03 * math.sin(a)), mat('ck', '#2a1810', .9), g, seg=10) for a in (1.57, 3.6, 5.8)]; return g
def basket(parent=None): g = empty(parent=parent); w = mat('bsk', '#c89a5a', .9, bump=1, bump_scale=20); lathe([(0, 0), (.20, .0), (.26, .18), (.245, .18), (.19, .02), (0, .02)], w, parent=g, seg=40); [_torus(.215 + .012 * i, .012, (0, 0, .03 + .038 * i), w, g) for i in range(5)]; [setattr(coconut(g), 'location', l) for l in ((.09, 0, .20), (-.09, .03, .20), (0, -.08, .24))]; return g
def s_trade():
    """So they keep trading with it."""
    shore(); a, b = who('pop'), who('mom'); k_ = basket(); bb = bubble((.0, 1.7, 2.62), .85, .66, (0, -.5)); s = stone(.20, .055, .4, 4, bb); s.location = (0, -.09, .02); cam = Cam(33)
    def f(t, D): put(a, -.55, .8, pi / 2 * -1 + .25 + 0, .02); put(b, .55, .8, pi / 2 - .25, .02); u = ease((t - .25) / .6); k_.location = (lerp(-.17, .17, u), .72, 1.02 + .06 * math.sin(pi * u)); [arm(a, j, lerp(1.15, .9, u), -.1, lerp(.45, .6, u)) for j in (0, 1)]; [arm(b, j, lerp(.9, 1.15, u), -.1, lerp(.6, .45, u)) for j in (0, 1)]; [(setattr(p['head'], 'rotation_euler', (.1 * max(0, math.sin(t * 7)) * (t > .9), 0, q * .35)), blink_p(p, t, (.6, 1.3))) for p, q in ((a, -1), (b, 1))]; popin(bb, t, .1); s.rotation_euler.z = t * 2; cam.put(lerp((.1, -2.8, 1.5), (0, -2.6, 1.5), ease(t / D)), (0, .9, 1.48), None, .004, t)
    return f
def s_silly():
    """A fish by the sunken stone looks at you."""
    up = deep(); sunk(); F = fish('#ffb020', '#ffffff', 3.2); area((-1.2, -2.5, 2.2), (0, .5, 1), 1.2, 60, '#d8f6ff'); cam = Cam(33)
    def f(t, D): up(t); F['root'].location = (.05, .15, 1.12 + .03 * math.sin(t * 4)); k = ease((t - .12) / .25); F['root'].rotation_euler = (0, .1 * math.sin(t * 5), lerp(0, 1.15, k)); F['tail'].rotation_euler.z = .5 * math.sin(t * 13); cam.put((.05, -1.9, 1.15), (.02, .5, 1.10), None, .005, t)
    return f
def s_bank():
    """Your bank app: just a number."""
    sky('#3a4a88', '#6a7ac0', '#a8b4e8', .7); box((8, .1, 6), (0, 2.4, 2), mat('bkw', '#4a5ab0', .9)); area((-1.6, -2.4, 2.6), (0, .5, 1.1), 1.4, 70, '#fff0dc'); p = person(skin='#e0b090', hair='#5a3a24', shirt='#f0f0f4', pants='#3a4a6a', face='happy', style='long'); lids(p); stand(p); g = empty((.02, -.05, 1.22)); box((.62, .05, 1.16), (0, 0, 0), mat('phb', '#16181e', .2, coat=.8), parent=g, bevel=.07); box((.56, .012, 1.06), (0, -.026, 0), mat('phs', '#f4f8ff', .3, emit=.7), parent=g, bevel=.05); box((.56, .014, .22), (0, -.027, .40), mat('phh', '#2f6fe0', .4, emit=.5), parent=g); k = mat('ink2', '#1a2a4a', .6); text('MY BANK', .085, (0, -.038, .375), mat('wht_', '#ffffff', .5, emit=.6), parent=g, depth=.002); text('BALANCE', .055, (0, -.036, .17), k, parent=g, depth=.002); n = text('$250.00', .125, (0, -.036, .01), k, parent=g, depth=.002); [(box((.42, .006, .05), (0, -.034, -.16 - .11 * i), mat('phr', '#cfdcf4', .5, emit=.3), parent=g, bevel=.01)) for i in range(3)]; cam = Cam(34)
    def f(t, D): put(p, .0, .75, pi, .02); u = ease(t / .2); g.location = (.16, -.05, lerp(.4, 1.02, u)); g.rotation_euler = (-.10, .03 * math.sin(t * 3), -.12); put(p, -.38, .75, pi - .25, .02); arm(p, 0, 1.2, .1, .3); arm(p, 1, .3, .1, .4); p['head'].rotation_euler.z = -.25; blink_p(p, t, (.6,)); cam.put(lerp((.05, -2.3, 1.35), (.10, -1.9, 1.25), ease(t / D)), (.02, .3, 1.22), None, .004, t)
    return f
def s_vault():
    """When did you last see that money? An empty vault and a moth."""
    sky('#5a6a8a', '#8a98b8', '#c0c8dc', 1.0); st = mat('vst', '#8a94a4', .3, .8, bump=.1, bump_scale=6); dk = mat('vdk', '#6a7488', .6, .1); box((3.2, .1, 3.4), (0, 3.2, 1.7), dk); [box((.1, 3.4, 3.4), (q * 1.45, 1.6, 1.7), dk) for q in (1, -1)]; box((3.2, 4, .1), (0, 1.5, -.05), mat('vfl', '#6a7280', .3, .5)); box((3.2, 3.4, .1), (0, 1.6, 3.0), dk); [box((.9, .5, .04), (q * .95, 2.5, z), st, bevel=.01) for q in (1, -1) for z in (.5, 1.0, 1.5, 2.0)]; fr = _torus(1.25, .14, (0, .0, 1.3), st, None, (pi / 2, 0, 0)); W = []
    for s, l in (((1.6, .12, 6), (-2.1, 0, 1.3)), ((1.6, .12, 6), (2.1, 0, 1.3)), ((6, .12, 2), (0, 0, 3.6)), ((6, .12, .3), (0, 0, -.05))): box(s, l, mat('vwl', '#c8ccd4', .7))
    hg = empty((1.25, -.05, 1.3)); d = empty((-1.2, -.12, 0), hg); cyl(1.18, .22, (0, 0, 0), st, parent=d, rot=(pi / 2, 0, 0)); [cyl(.05, .26, (1.02 * math.cos(a), 0, 1.02 * math.sin(a)), dk, parent=d, rot=(pi / 2, 0, 0)) for a in np.arange(0, 6.2, .52)]; area((0, 1.2, 2.9), (0, 1.8, 0), 1.2, 170, '#fff0d0'); area((-1.5, -3.0, 2.8), (0, 0, 1.2), 1.5, 190, '#e8f0ff'); p = person(skin='#e0b090', hair='#5a3a24', shirt='#f0f0f4', pants='#3a4a6a', face='wow', style='long'); lids(p); stand(p); mo = empty(); mo.scale = (2.2,) * 3; mw = mat('moth', '#e8d8b0', .9, sheen=.6); ball((.014, .03, .014), (0, 0, 0), mw, mo, seg=12); MW = [empty((0, 0, 0), mo) for _ in (0, 1)]; [ball((.045, .035, .004), (q * .05, 0, 0), mw, e, seg=14) for q, e in zip((1, -1), MW)]; cam = Cam(32)
    def f(t, D): hg.rotation_euler.z = -1.9 * ease((t + .15) / .6); put(p, -.42, -.55, lerp(0, pi + .0, ease((t - .8) / .35)), .02); u = ease((t - 1.05) / .25); [arm(p, j, lerp(.3, .95, u), lerp(.1, .55, u), lerp(.3, .9, u)) for j in (0, 1)]; blink_p(p, t, (1.35,)); mo.location = (.25 + .25 * math.sin(t * 2.6), .8 - .7 * t * .6, 1.35 + .18 * math.sin(t * 5)); [setattr(e.rotation_euler, 'y', q * -.9 * math.sin(t * 34)) for q, e in zip((1, -1), MW)]; cam.put(lerp((.15, -3.9, 1.5), (.05, -3.3, 1.45), ease(t / D)), (.05, .6, 1.32), None, .005, t)
    return f
def s_cta():
    """The family and their path of stones wave; the kid gives a pebble coin."""
    village(); stones_row((0, 1)); s = stone(1.0, .28, .8, 9); s.location = (0, 2.3, .94); P = [who('dad'), who('mom'), who('kid')]; c = stone(.13, .035, 0, 3); cam = Cam(33)
    def f(t, D):
        crowd(P, t, ((-.60, 1.05, pi + .15), (.60, 1.05, pi - .15), (0, .45, pi))); arm(P[0], 1, 2.6, -.38 + .22 * math.sin(t * 9), .2); arm(P[0], 0, .15, .1, .3); arm(P[1], 0, 2.6, -.38 + .22 * math.sin(t * 9 + 1), .2); arm(P[1], 1, .15, .1, .3); u = ease((t - 1.4) / .35); hold(P[2], 0, c, lerp(.6, 1.45, u), lerp(1.2, .10, u), -.12, y=-.02, z=-.36); arm(P[2], 1, .9, -.1, 1.5); P[2]['root'].location.z = .02 + .05 * abs(math.sin(t * 7)) * u; cam.put(lerp((.1, -3.0, 1.5), (.02, -2.6, 1.35), ease(t / D)), (0, 1, 1.12), None, .004, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
