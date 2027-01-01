"""Episode: 80 Soldiers Went to War. 81 Came Back.  Usage: python army.py SHOT OUT_DIR [first] [last] [step] [--draft]
Liechtenstein, 1866. People face +Y at yaw 0 (pi = towards the camera)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from kit2 import surface, forest, Copies
from penguin import paint, board, castle
from tooth import star5, glints, burst, gold
FPS = 24
SHOTS = {'return': 3.0, 'again': 2.2, 'tiny': 1.65, 'sends': 2.15, 'pass': 2.65, 'freeze': 1.1, 'guns': 1.35, 'enemy': 1.75, 'view': 2.55, 'home': 2.0, 'town': 1.7, 'count': 2.4, 'extra': 1.0, 'legend': 3.0, 'friend': 1.0, 'austrian': 1.65, 'italian': 2.15, 'argue': 1.9, 'hats': 2.0, 'farm': 2.3, 'never': 1.6, 'score': 2.3, 'plus': .85, 'cta': 4.35}
FAST = {'return', 'again', 'sends', 'home', 'town', 'count'}
SK = ('#eab592', '#d99a72', '#f2c6a4', '#e0a882', '#c98a62'); HR = ('#8a5a30', '#2a1a12', '#d8b060', '#a8502c', '#4a3020')
# ---------- people ----------
def shako(par, col='#26365c', band='#d8282c', s=1.0):
    g = empty((0, -.005, .245), par); g.scale = (1.13 * s, 1.17 * s, 1.08 * s); K = mat('sk' + col, col, .7, sheen=.4); cyl(.172, .20, (0, 0, .10), K, .155, g); cyl(.158, .012, (0, 0, .205), mat('skt', '#15151c', .35, coat=.5), parent=g); cyl(.176, .035, (0, 0, .02), mat('skb' + band, band, .6), parent=g); ball((.14, .11, .012), (0, .15, .0), mat('skt', '#15151c', .35, coat=.5), g, (-.25, 0, 0), 24); ball((.035, .014, .035), (0, .172, .11), gold(), g, seg=16); ball((.022, .022, .05), (0, .135, .235), mat('skb' + band, band, .6), g, seg=16); return g
def trim(p, belt='#f4f2ea', cuffs='#d8282c'):
    b = p['body']; G = gold(); W = mat('blt' + belt, belt, .6); [ball(.012, (q * .05, .122, .12 + .095 * i), G, b, seg=10) for i in range(4) for q in (1, -1)]; tube([(.15, .05, .46), (.06, .128, .30), (-.10, .122, .10), (-.16, .06, .03)], .016, W, b); [ball((.07, .065, .024), (s * .165, 0, .530), mat('blc' + cuffs, cuffs, .7), b, (0, s * .25, 0), 18) for s in (1, -1)]; [cyl(.050, .05, (0, 0, -.19), mat('blc' + cuffs, cuffs, .7), parent=e) for e in p['elbows']]
def man(i=0, face='happy', hat=True, **kw): p = person(**{**dict(skin=SK[i % 5], hair=HR[i % 5], shirt='#34507f', pants='#6f7c8c', shoes='#17171c', style='short', face=face, scale=(1, .95, 1.03, .98)[i % 4], head=1.30, collar='#d8282c', stache=HR[i % 5] if i % 3 != 2 else None), **kw}); lids(p); stand(p); trim(p); p['hat'] = shako(p['head']) if hat else None; return p
def pal(face='happy', coat='#f6f0e0', hat=None, **kw):
    """Number eighty-one: cream coat, green scarf, curls."""
    p = person(**{**dict(skin='#d99a72', hair='#1c1410', shirt=coat, pants='#4f6a9a', shoes='#5a3a22', style='curly', face=face, scale=1.02, head=1.34, stache='#1c1410'), **kw}); lids(p); stand(p); b = p['body']; S = mat('scf', '#22a866', .8, sheen=.5, bump=.3, bump_scale=50); _torus(.105, .038, (0, .005, .535), S, b).scale = (1.05, .95, 1); ball((.05, .025, .14), (.07, .125, .40), S, b, (.1, .1, 0), 20); G = gold(); [ball(.012, (-.05, .122, .10 + .09 * i), G, b, seg=10) for i in range(4)]; return p
def villager(i, face='happy', **kw): C = (('#d8563a', '#4a3a5a', 'long'), ('#e8b730', '#5a4a3a', 'short'), ('#4f9a6a', '#3a4a6a', 'bun'), ('#8a5ab8', '#4a4038', 'messy'))[i % 4]; p = person(**{**dict(skin=SK[(i * 2 + 1) % 5], hair=HR[(i + 1) % 5], shirt=C[0], pants=C[1], shoes='#3a2a1c', style=C[2], face=face, scale=(.95, 1, .93, .98)[i % 4], head=1.34, collar='#fbfaf4'), **kw}); lids(p); stand(p); return p
def place(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler = (0, 0, yaw)
def hnd(p, i, d=.27): bpy.context.view_layer.update(); return p['elbows'][i].matrix_world @ Vector((0, .01, -d))
def rifle(par=None): g = empty(parent=par); W = mat('rfw', '#8a5430', .5, coat=.3); tube([(0, 0, 0), (0, .01, .25), (0, 0, .45), (0, 0, .95)], .020, W, g, [1.9, 1.2, 1, .8]); cyl(.011, 1.25, (0, .016, .72), mat('rfm', '#8a949c', .25, .9), parent=g); return g
def shoulder(p): r = rifle(p['body']); r.location = (.155, .07, .20); r.rotation_euler = (.30, .10, 0); arm(p, 0, .35, .02, 1.75); return r
def march(p, t, f=1.9, ph=0, gun=True): d = walk(p, t + ph, f, .48); gun and arm(p, 0, .35, .02, 1.75); p['root'].location.z = d; p['head'].rotation_euler.y = .04 * math.sin(pi * f * (t + ph))
def raise_(p, i, k=1, w=0): arm(p, i, lerp(.1, 2.75, k), lerp(.08, -.12, k) + w, lerp(.15, .2, k))
def fill(at, e, dy=-4, size=2.0, c='#fff0dc'): x, y, z = at; return area((x - 1.9, y + dy, z + 1.7), at, size, e, c)
# ---------- places ----------
def alps(y0=55, h=34, seed=1, snow=.45, rock='#7f8fa8', base='#5f9a52'):
    n1 = lambda x, y, s, k: noise.noise(Vector((x * s + seed * 7.3, y * s, k)))
    def f(x, y): r = 1 - abs(n1(x, y, .022, 1)) * 2.1; r2 = 1 - abs(n1(x, y, .06, 5)) * 2; e = _ss(y0, y0 + 45, y); return h * e * (.35 + .75 * max(0, r) ** 2 + .28 * max(0, r2) ** 2 + .05 * n1(x, y, .25, 3)) - 1.5
    o = surface(f, np.linspace(-130, 130, 190), np.linspace(y0, y0 + 110, 90), mat('alp', rock, .9), 'alps'); A, B, S = rgb(base)[:3], rgb(rock)[:3], (.95, .97, 1); paint(o, lambda c: _mix(_mix(A, B, _ss(.16, .34, c.z / h + .08 * n1(c.x, c.y, .2, 9))), S, _ss(snow, snow + .10, c.z / h + .16 * n1(c.x, c.y, .12, 4))), 'alpm', .9); return o
def day(k='day'): c = dict(day=('#2f84dc', '#8fc8f4', '#eef6ff'), gold=('#4f78c0', '#ffb98a', '#ffe0b0'), cold=('#5a9ad8', '#b8d8f0', '#f4faff'))[k]; sky(*c, .95); sun(dict(day=(.80, 0, .6), gold=(1.12, 0, .9), cold=(.85, 0, -.6))[k], dict(day=4.4, gold=4.2, cold=3.4)[k], dict(day='#fff0d0', gold='#ffbe78', cold='#fff6e8')[k], .012)
def meadow(road=True, flowers=True):
    box((260, 200, .1), (0, 60, -.05), mat('mdw', '#6cb844', .95, bump=.9, bump_scale=3, vary=.3)); road and box((3.6, 200, .06), (0, 60, -.015), mat('rd', '#d8bc8a', .95, bump=.6, bump_scale=5, vary=.2)); R = random.Random(3)
    if flowers: [[ball(.045, (s * R.uniform(2.0, 7), R.uniform(-3, 22), .06), m, seg=8) for s in (1, -1) for _ in range(24)] for m in (mat('fl1', '#ffffff', .7), mat('fl2', '#ffd23a', .7), mat('fl3', '#e85a8a', .7))]
def village(y=18, castle_=True):
    g = empty(); [house((x, y + d, 0), w, r, g, seed=i, w=6.5, d=7, h=4.4) for i, (x, d, w, r) in enumerate(((-8.5, 0, '#fbf2dc', '#a8482e'), (8.5, 2, '#f6dca8', '#8a3f2e'), (-9.5, 12, '#f0c8b0', '#9a4a34'), (9.5, 14, '#e8efdc', '#a8482e')))]; W = mat('chw', '#fdf8ea', .8); box((3.4, 3.4, 9), (-3.4, y + 24, 4.5), W); cyl(2.6, 5, (-3.4, y + 24, 11.5), mat('chr', '#a8482e', .7), .02, rot=(0, 0, pi / 4)); cyl(.8, .1, (-3.4, y + 22.3, 7.4), mat('chc', '#fff6d8', .5), rot=(pi / 2, 0, 0)); box((.1, .12, .6), (-3.4, y + 22.2, 7.6), mat('ink', '#22222a', .6))
    if castle_: ball((16, 12, 15), (13, y + 42, -2), mat('hl', '#4f9a4a', .95, bump=1, bump_scale=.6, vary=.3)); K = mat('cst', '#e8dcc4', .9, bump=.5, bump_scale=2); R_ = mat('chr', '#a8482e', .7); [box((a, b, h), (13 + x, y + 41, 12.4 + h / 2), K) for x, a, b, h in ((0, 7, 4, 3.4), (-2.6, 2.2, 3, 4.6))]; cyl(1.5, 6, (3.2 + 13, y + 41, 15), K); cyl(1.9, 2.2, (3.2 + 13, y + 41, 19.1), R_, .05); o = cyl(3.0, 1.9, (13.6, y + 41, 16.7), R_, .9, rot=(0, 0, pi / 4)); flag((3.2 + 13, y + 41, 20), 2.4)
def flag(loc, s=1.0, par=None, wave=True):
    """Blue over red with a small gold crown shape."""
    g = empty(loc, par); g.scale = (s,) * 3; cyl(.02, 1.1, (0, 0, .55), mat('fpl', '#e8e0d0', .5), parent=g); [box((.66, .012, .2), (.34, 0, .96 - .2 * i), mat('fg%d' % i, c, .8), parent=g) for i, c in enumerate(('#1f4fb8', '#d8202c'))]; [ball((.022, .012, .03), (.16 + .035 * i, -.006, .965 + .010 * (i % 2)), gold(), g, seg=10) for i in range(3)]; return g
def column(n, x=(-.95, -.32, .32, .95), gap=1.15):
    """Marching crowd of soldiers as cheap copies; returns the protos and a parent to move."""
    P = [man(i) for i in range(3)]; [shoulder(p) for p in P]; C = [Copies(p['root']) for p in P]; par = empty(); [C[(i * 2 + i // 4) % 3].add((x[i % 4], (i // 4) * gap, 0), pi, 1, par) for i in range(n)]; return P, par
def snowfield():
    o = surface(lambda x, y: .35 * noise.noise(Vector((x * .25, y * .25, 0))) + .9 * _ss(2, -14, y) * 0 - .05 - 5 * _ss(4.5, 12, y) + .25 * noise.noise(Vector((x * .8, y * .8, 4))) * _ss(.8, 2.5, abs(x)), np.linspace(-26, 26, 140), np.linspace(-9, 30, 110), mat('snw', '#f2f7ff', .7, bump=.3, bump_scale=8, sss=.0)); R = random.Random(5); K = mat('rck', '#8a94a4', .9, bump=1, bump_scale=3, vary=.3); [(ball((a, a * .8, a * .9), (x, y, .0), K, seg=24, rot=(x, y, 0)), ball((a * .9, a * .75, a * .4), (x, y, a * .62), mat('snw', '#f2f7ff', .7), seg=24)) for x, y, a in ((-2.6, 2.2, .7), (2.9, 1.6, .9), (-3.6, .6, .5), (3.6, 3.6, .8))]; return o
def flakes(n=70, seed=2, box_=((-2.2, 2.2), (-2, 3), (0, 4))): R = random.Random(seed); m = mat('flk', '#ffffff', .6, emit=.6); return [(nosh(ball(R.uniform(.010, .022), (0, 0, -9), m, seg=8)), R.uniform(*box_[0]), R.uniform(*box_[1]), R.uniform(0, 4), R.uniform(.7, 1.4)) for _ in range(n)]
def snowing(F, t): [setattr(o, 'location', (x + .2 * math.sin(t * 2 + z * 5) - .25 * t, y, (z - t * v) % 4)) for o, x, y, z, v in F]
# ---------- shots ----------
def s_return():
    """Hook: here they come. Start counting."""
    day(); alps(); meadow(); P, par = column(80); forest([(s * (5.5 + 2.2 * (i % 3)), 7 + i * 4.5, 0) for s in (1, -1) for i in range(9)], 6, ('#3f8a3a', '#4f9f42', '#5aa83a')); q = pal(); place(q, .32, 0, pi); q['root'].parent = par; q['root'].location = (.0, 20 * 1.15, 0); cam = Cam(36)
    def f(t, D): [march(p, t, 1.9, .04 * i) for i, p in enumerate(P)]; march(q, t, 1.9, 0, False); par.location.y = 3.2 - 1.45 * t; cam.put(lerp((1.3, -4.6, 1.25), (.5, -5.2, 3.5), ease(t / D)), lerp((0, 3, 1.35), (0, 8, 1.0), ease(t / D)), None, .012, t)
    return f
def s_again():
    """Past they go. And one who does not match."""
    day(); alps(); meadow(); P, par = column(32); q = pal(); q['root'].parent = par; q['root'].location = (-.5, 9.5 * 1.15, 0); q['root'].rotation_euler.z = pi; fill((0, 0, 1.2), 90, -4); cam = Cam(40)
    def f(t, D): [march(p, t, 1.9, .04 * i) for i, p in enumerate(P)]; par.location.y = -8.0 - .9 * t + 2.3 * ease(0); march(q, t, 1.9, 0, False); w = ease((t - 1.0) / .25); raise_(q, 0, w, .22 * math.sin(t * 13) * w); q['head'].rotation_euler.z = .1; blink_p(q, t, (1.7,)); cam.put(lerp((-2.6, -3.2, 1.6), (-1.5, -1.7, 1.5), ease((t - .2) / 1.2)), lerp((.3, 0, 1.0), (-.5, 1.5, 1.3), ease(t / 1.2)), None, .012, t)
    return f
def s_tiny():
    """A very small country, held up to a very large map."""
    sky('#6fb8e8', '#bfe4f8', '#f4faff', .9); sun((.7, 0, .5), 3.6, '#fff2dc', .02); box((40, 40, .1), (0, 5, -.45), mat('sea', '#3f9ad8', .25, coat=.5)); G = mat('lnd', '#7fc25a', .9, bump=.6, bump_scale=3, vary=.2); o = blob([((x, y, -.28), (a, b, .28)) for x, y, a, b in ((-1.5, .4, 1.5, 1.5), (1.4, .9, 1.7, 1.6), (0, 2.6, 2.0, 1.4), (-.2, -.5, 1.1, .8), (.9, -1.5, .55, 1.1))], .06, 4, 'eu'); o.data.materials.append(G); R = random.Random(3); K = mat('mnt', '#8f9cb0', .9, bump=.8, bump_scale=6); S = mat('mns', '#ffffff', .8); [(cyl(r, r * 1.5, (x, y, r * .7), K, .01), cyl(r * .50, r * .70, (x, y, r * 1.13), S, .008)) for x, y, r in [(R.uniform(-1.3, 1.5), R.uniform(-.3, .9), R.uniform(.12, .24)) for _ in range(20)] if abs(x) > .20 or abs(y - .05) > .25]; c = ball((.10, .16, .05), (0, .0, .03), mat('lie', '#ff3f4a', .4, emit=.4), seg=30); fl = flag((0, 0, .05), .62); t_ = text('LIECHTENSTEIN', .135, (0, -.05, .90), mat('tyt', '#ffffff', .5, emit=.9), (pi / 2 - .35, 0, 0), None, .01); cam = Cam(40)
    def f(t, D): k = ease((t - .25) / .25); fl.scale = (.62 * max(.001, k * (1 + .3 * math.exp(-max(0, t - .5) * 8) * math.sin(max(0, t - .5) * 25))),) * 3; u = ease((t - .55) / .2); t_.scale = (max(.001, u),) * 3; cam.put(lerp((.5, -4.6, 4.2), (.05, -2.6, 1.35), ease(t / D)), lerp((0, .5, 0), (0, .0, .50), ease(t / D)), None, .004, t)
    return f
def s_sends():
    """Off to war, with sandwiches."""
    day(); alps(70); meadow(); village(14); P, par = column(24); V = [villager(i, 'happy') for i in range(6)]; [place(v, s * 1.62, .1 + 1.3 * (i // 2), pi + s * .9) for i, v in enumerate(V) for s in ((1, -1)[i % 2],)]; flag((-2.9, 3.2, 0), 2.6); fill((0, 0, 1.2), 90, -4); cam = Cam(36)
    def f(t, D): [march(p, t, 1.9, .04 * i) for i, p in enumerate(P)]; par.location.y = 2.6 - 1.45 * t; [(raise_(v, i % 2, 1, .22 * math.sin(t * 11 + i)), blink_p(v, t, (.4 + .2 * i,))) for i, v in enumerate(V)]; cam.put(lerp((.9, -5.8, 2.3), (.2, -5.3, 1.9), ease(t / D)), lerp((0, 3, 2.3), (0, 3, 1.9), ease(t / D)), None, .008, t)
    return f
def s_pass():
    """A cold place to stand."""
    day('cold'); alps(26, 30, 3, .36, '#7f90ac', '#c4d2e4'); snowfield(); P = [man(i, ('happy', 'wow', 'sad')[i]) for i in range(3)]; L = []
    for i in range(9): p = clone_p(P[i % 3]) if i > 2 else P[i]; place(p, (i - 4) * .72, 1.5 + .5 * (i % 2) + .12 * abs(i - 4), .15 * (i - 4) * .3, .0); L.append(p)
    for p in L: r = rifle(); r.parent = p['root']; r.location = (.30, .10, .0)
    flag((-3.3, 2.6, 0), 2.0); F = flakes(110, 2, ((-3.5, 3.5), (-3, 5), (0, 4))); cam = Cam(36)
    def f(t, D): snowing(F, t); [(arm(p, 0, .95, .15, .5), arm(p, 1, .2, .1, .3), setattr(p['head'], 'rotation_euler', (0, 0, .5 * math.sin(t * 1.5 + i)))) for i, p in enumerate(L)]; cam.put(lerp((-2.2, -3.0, 1.7), (1.2, -5.2, 3.0), ease(t / D)), lerp((-.5, 2, 1.5), (0, 6, 2.3), ease(t / D)), None, .008, t)
    return f
def icicles(par, pts, s=1.0): I = mat('ice', '#bfe8ff', .05, coat=1, emit=.25); [cyl(.003, .05 * s * (1 + .5 * (i % 2)), (x, y, z - .025 * s * (1 + .5 * (i % 2))), I, .011 * s, par) for i, (x, y, z) in enumerate(pts)]
def s_freeze():
    """Brrrr."""
    day('cold'); alps(26, 30, 3, .36, '#7f90ac', '#c4d2e4'); snowfield(); p = man(3, 'sad', stache='#eef6ff', skin='#c8b4c8'); place(p, 0, 0, pi); icicles(p['head'], [(x, .165, .085) for x in (-.05, -.025, 0, .025, .05)], .9); icicles(p['hat'], [(x, .24 - abs(x) * .6, -.02) for x in (-.09, -.05, 0, .05, .09)], 1.2); ball((.15, .15, .05), (0, 0, .215), mat('snw', '#f2f7ff', .7), p['hat'], seg=24); F = flakes(80, 4, ((-1.3, 1.3), (-1.4, 2), (0, 4))); fill((0, 0, 1.5), 60, -2.6, 1.4); cam = Cam(46)
    def f(t, D): snowing(F, t); s = .012 * math.sin(t * 75); p['root'].location.x = s; [arm(p, i, .85, -.30, 1.75) for i in (0, 1)]; p['head'].rotation_euler = (.04 * math.sin(t * 60), .03 * math.sin(t * 68), .0); blink_p(p, t, (.3, .5, .85)); cam.put(lerp((.05, -2.0, 1.6), (0, -1.7, 1.58), t / D), (0, 0, 1.45), None, .004, t)
    return f
def s_guns():
    """Click. Nothing."""
    day('cold'); alps(26, 30, 3, .36, '#7f90ac', '#c4d2e4'); snowfield(); p = man(1, 'wow'); place(p, 0, .15, pi); g = empty(); r = rifle(g); r.rotation_euler = (0, pi / 2, 0); r.location = (-.62, 0, 0); I = mat('icb', '#bfe8ff', .06, coat=1, emit=.12); I.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .5; box((.58, .20, .24), (.12, 0, .01), I, parent=g, bevel=.05); icicles(g, [(x, -.05, -.09) for x in (-.1, -.03, .05, .13, .22, .30, .36)], 2.0); F = flakes(70, 6, ((-1.3, 1.3), (-1.4, 2), (0, 4))); fill((0, 0, 1.5), 60, -2.6, 1.4); cam = Cam(44)
    def f(t, D): snowing(F, t); [arm(p, i, 1.1, .05, .75) for i in (0, 1)]; k = .02 * math.sin(t * 50) * (.25 < t < .6) + .02 * math.sin(t * 50) * (.8 < t < 1.1); g.location = (.0, -.30, 1.13 + k); g.rotation_euler = (0, .08 * math.sin(t * 5), 0); p['head'].rotation_euler = (lerp(-.30, 0, ease((t - 1.05) / .15)), 0, 0); blink_p(p, t, (.7, 1.2)); cam.put(lerp((.1, -2.4, 1.55), (.0, -2.05, 1.5), ease(t / D)), (0, 0, 1.36), None, .004, t)
    return f
def marmot(s=1.0): g = empty(); g.scale = (s,) * 3; o = blob([((0, 0, .22), (.13, .12, .20)), ((0, -.02, .46), (.11, .11, .11)), ((0, -.11, .43), (.06, .06, .05)), ((.06, 0, .56), (.03, .02, .03)), ((-.06, 0, .56), (.03, .02, .03)), ((.07, -.12, .28), (.03, .05, .03)), ((-.07, -.12, .28), (.03, .05, .03)), ((.07, -.08, .03), (.05, .08, .03)), ((-.07, -.08, .03), (.05, .08, .03))], .014, 4, 'mm'); paint(o, lambda c: _mix(rgb('#a8764a')[:3], rgb('#f0dcb8')[:3], _ss(-.03, -.10, c.y)), 'mmm', .9); o.parent = g; K = mat('bek', '#0a0a0e', .05, coat=1); [ball((.016, .010, .020), (q * .05, -.105, .49), K, g, seg=14) for q in (1, -1)]; ball((.018, .012, .012), (0, -.168, .45), K, g, seg=12); box((.03, .01, .035), (0, -.155, .395), mat('tth', '#fffdf4', .3), parent=g); return g
def s_enemy():
    """Through the spyglass: one marmot."""
    day('cold'); alps(26, 30, 3, .36, '#7f90ac', '#c4d2e4'); snowfield(); m = marmot(1.25); m.location = (0, 1.2, .0); F = flakes(40, 7, ((-1.3, 1.3), (-1, 2), (0, 4))); fill((0, 1.2, .5), 60, -2.6, 1.4); K = mat('blk', '#07080a', 1.0); rg = empty(); ring = lathe([(.285, 0), (.285, .01), (3, .01), (3, 0)], K, parent=rg, seg=80); _torus(.287, .010, (0, 0, .0), mat('brs', '#d8a040', .25, .9), rg); [setattr(o, 'visible_shadow', False) for o in rg.children]; cam = Cam(40)
    def f(t, D): snowing(F, t); k = ease((t - .25) / .5); a = lerp((1.3, 1.2, .95), (0, 1.2, .48), k); l = Vector((.3, -2.2, 1.0)); cam.put(l, Vector(a) + Vector((.03 * math.sin(t * 7), 0, .02 * math.sin(t * 9))), None, .01, t); d = (Vector(a) - l).normalized(); rg.location = l + d * 1.0; rg.rotation_euler = cam.o.rotation_quaternion.to_euler(); h = ease((t - 1.15) / .12); m.scale = (1.25, 1.25, 1.25 * (1 + .05 * math.sin(t * 8))); m.rotation_euler.z = .5 * (1 - ease((t - .9) / .12))
    return f
def s_view():
    """Mostly, this."""
    day('gold'); alps(30, 32, 6, .34, '#8a86a8'); snowfield(); W = mat('bnw', '#a8703c', .6, bump=.3, bump_scale=6); box((3.0, .42, .07), (0, 1.0, .50), W, bevel=.02); box((3.0, .07, .32), (0, .80, .90), W, bevel=.02); [box((.1, .4, .5), (x, 1.0, .25), W) for x in (-1.2, 1.2)]; P = [man(i) for i in range(4)]
    for i, p in enumerate(P): place(p, (i - 1.5) * .70, 1.0, 0, .54 - .86 * (1, .95, 1.03, .98)[i % 4] + .10); sit(p, .06, -1.5, 1.5)
    from kit3 import spot; fill((0, 0, 1.4), 70, -3.5, 2, '#ffd8b0'); ch = empty(); cyl(.15, .10, (0, 0, 0), mat('chs', '#ffcf4a', .5), parent=ch); cam = Cam(36)
    def f(t, D): [(setattr(p['legs'][i % 2], 'rotation_euler', (1.5 + .18 * math.sin(t * 4 + i), 0, 0)), setattr(p['head'], 'rotation_euler', (.02, .18 * (1 if i in (0, 2) else -1) * ease((t - .5) / .8), .0))) for i, p in enumerate(P)]; k = ease((t - .9) / .4); arm(P[0], 0, 1.5 * k, .35, .5); arm(P[1], 1, 1.2 * k, .25, .7); ch.location = (-.70, 1.35, 1.12 + .1 * math.sin(pi * k)); cam.put(lerp((.5, -1.9, 1.7), (.0, -3.3, 2.0), ease(t / D)), lerp((0, 3, 1.55), (0, 8, 3.1), ease(t / D)), None, .006, t)
    return f
def s_home():
    """Down the mountain, one pair of boots too many."""
    day(); alps(40); meadow(); P, par = column(48, (-.8, -.27, .27, .8), 1.05); par.rotation_euler.z = 0; q = pal(); q['root'].parent = par; q['root'].location = (.27, 12 * 1.05, 0); q['root'].rotation_euler.z = pi; forest([(s * (4.5 + 2.5 * (i % 2)), 4 + i * 4.5, 0) for s in (1, -1) for i in range(8)], 5.5, ('#3f8a3a', '#4f9f42', '#5aa83a')); cam = Cam(40)
    def f(t, D): [march(p, t, 1.9, .04 * i) for i, p in enumerate(P)]; march(q, t, 1.9, 0, False); par.location.y = 1.5 - 1.45 * t; cam.put(lerp((-.9, -2.6, .55), (-.6, -3.0, 1.5), ease(t / D)), lerp((0, 2, .9), (0, 4, 1.25), ease(t / D)), None, .014, t)
    return f
def s_town():
    """Everybody out."""
    day(); alps(70); meadow(); village(12); V = [villager(i, ('happy', 'wow')[i % 2]) for i in range(4)]; V += [clone_p(V[i % 4]) for i in range(8)]; H = [villager(1, scale=.66, head=1.5), villager(0, scale=.62, head=1.5)]; X = [(-1.3 + .85 * (i % 4) + .3 * (i // 4 % 2), 2.2 + 1.3 * (i // 4)) for i in range(12)]; fill((0, 0, 1.2), 100, -4.4); cam = Cam(36)
    def f(t, D):
        for i, p in enumerate(V): x, y = X[i]; d = walk(p, t + .13 * i, 3.4, .8, False); place(p, x, y - 2.6 * t + .2 * math.sin(i), pi, d + .05 * abs(math.sin(t * 11 + i))); [raise_(p, j, 1, .25 * math.sin(t * 12 + i + j)) for j in (0, 1)]
        for i, p in enumerate(H): d = walk(p, t + .2 * i, 4.2, .85, False); place(p, (-.45, .6)[i], 1.2 - 2.7 * t, pi, d); [raise_(p, j, 1, .25 * math.sin(t * 13 + i + j)) for j in (0, 1)]
        cam.put(lerp((.5, -6.0, 1.3), (.2, -6.6, 2.0), ease(t / D)), lerp((0, 1, 1.3), (0, 0, 1.5), ease(t / D)), None, .012, t)
    return f
def s_count():
    """...seventy-nine. Eighty."""
    day(); alps(70); meadow(); village(14, False); P = [man(i) for i in range(5)]; q = pal(); L = P + [q]; [place(p, (i - 2) * .78, .9, pi) for i, p in enumerate(L)]; [shoulder(p) for p in P]; m = villager(1, 'happy', glasses=True, shirt='#2f3a4a', hair='#d8d4cc', stache='#d8d4cc'); ch = empty(parent=m['body']); tube([(.13, .03, .46), (.08, .125, .30), (0, .135, .24), (-.08, .125, .30), (-.13, .03, .46)], .016, gold(), ch); star5(ch, (0, .14, .20), .05, gold()); fill((0, 0, 1.2), 110, -4.0); N = [text(s, .30, (0, 0, -9), mat('nm', '#ffffff', .5, emit=1.0), (pi / 2, 0, 0), None, .012) for s in ('77', '78', '79', '80')]; T = (.15, .60, 1.14, 1.82); cam = Cam(40)
    def f(t, D):
        n = max([0] + [i for i in range(4) if t >= T[i] - .12]); xs = [(i - 1) * .78 for i in range(4)]; x = lerp(xs[max(0, n - 1)], xs[n], ease((t - T[n] + .12) / .22)) if n else xs[0]; place(m, x - .62, -.15, pi - 2.25 + pi, walk(m, t * (1 if any(abs(t - q_) < .15 for q_ in T) else 0), 3, .4, False)); m['root'].rotation_euler.z = -.45; b = math.exp(-max(0, t - T[n]) * 8); arm(m, 0, 1.45 + .25 * b, .05, .1); arm(m, 1, .5, .1, 1.2); m['head'].rotation_euler = (.0, 0, -.1)
        for i, (o, t0) in enumerate(zip(N, T)): k = ease((t - t0) / .1); o.location = (xs[i], .7, 2.28) if k > 0 else (0, 0, -9); o.scale = (k * (1 + .4 * math.exp(-max(0, t - t0) * 9)) + .001,) * 3
        [blink_p(p, t, (.5 + .3 * i,)) for i, p in enumerate(L)]; raise_(q, 1, 0); cam.put(lerp((-.9, -3.6, 1.6), (.35, -3.3, 1.6), ease(t / D)), lerp((-.9, .5, 1.45), (.45, .5, 1.45), ease(t / D)), None, .006, t)
    return f
def s_extra():
    """Eighty-one?"""
    day(); alps(70); meadow(); village(14, False); P = [man(i, 'happy') for i in range(2)]; q = pal(); [place(p, x, .5, pi + y) for p, x, y in ((P[0], -.72, .0), (q, 0, 0), (P[1], .74, 0))]; n = text('81?', .34, (0, .3, 2.25), mat('nm2', '#ffe23a', .5, emit=1.0), (pi / 2, 0, 0), None, .012); fill((0, 0, 1.4), 90, -3.0, 1.6); cam = Cam(44)
    def f(t, D): k = ease(t / .1); n.scale = (k * (1 + .5 * math.exp(-t * 9)) + .001,) * 3; w = ease((t - .2) / .2); raise_(q, 0, w, .25 * math.sin(t * 15) * w); q['head'].rotation_euler = (0, .10 * math.sin(t * 9), 0); [setattr(p['head'], 'rotation_euler', (0, 0, s * .65 * ease((t - .15) / .15))) for p, s in zip(P, (1, -1))]; blink_p(q, t, (.5,)); [blink_p(p, t, (.35,)) for p in P]; cam.put(lerp((.05, -2.7, 1.6), (0, -2.0, 1.62), ease(t / .5)), (0, .4, 1.55), None, .004, t)
    return f
def s_legend():
    """A storybook: nobody missing."""
    sky('#3f5aa8', '#8a7ac8', '#f0b8a0', .9); expo(.75); box((6, 5, .1), (0, 0, -.05), mat('dsk', '#8a5430', .4, bump=.3, bump_scale=4, vary=.2, coat=.3)); C_ = mat('cov', '#9a2430', .6); PG = mat('pag', '#fff4d8', .9); box((2.3, 1.7, .08), (0, 0, .05), C_, bevel=.03); [box((1.06, 1.56, .10), (s * .55, 0, .12), PG, bevel=.03) for s in (1, -1)]; I = mat('ink', '#4a3424', .8); [box((.7 - .12 * (i % 3 == 2), .03, .004), (s * .55, -.35 - .10 * i, .172), I) for i in range(4) for s in (1, -1)]; stg = empty((0, .25, .17)); stg.scale = (.42,) * 3; M = mat('pop', '#8fb8e0', .9); [cyl(a, h, (x, .9, h / 2), mat('pp%d' % i, c, .9), .01, stg, (0, 0, pi / 4)) for i, (x, a, h, c) in enumerate(((-1.1, .9, 1.9, '#7f9ac8'), (.9, 1.0, 2.3, '#8fa8d4'), (0, .8, 1.5, '#a0b8dc')))]; [cyl(.28, .5, (x, .88, z), mat('pps', '#ffffff', .9), .01, stg, (0, 0, pi / 4)) for x, z in ((-1.1, 1.68), (.9, 2.10), (0, 1.28))]; P = [man(i) for i in range(5)]; HN = []
    for i, p in enumerate(P): p['root'].parent = stg; place(p, (i - 2) * .52, .1 + .12 * (i % 2), pi); HN.append(p['hat'])
    fl = flag((-1.55, .2, 0), 1.9, stg); pt((-.9, -1.0, 1.6), 38, '#ffd09a', .3); area((.8, -1.8, 2.2), (0, 0, .5), 1, 70, '#ffe8c8'); G = glints(16, r=.008); cam = Cam(42)
    def f(t, D): k = ease((t - .15) / .5); stg.scale = (.42, .42, .42 * max(.02, k * (1 + .15 * math.exp(-max(0, t - .65) * 6) * math.sin(max(0, t - .65) * 18)))); h = ease((t - 1.6) / .2); [(raise_(p, 0, h, .15 * math.sin(t * 10 + i) * h), raise_(p, 1, h, .15 * math.sin(t * 10 + i) * h), setattr(p['root'].location, 'z', .10 * abs(math.sin(t * 8 + i)) * h)) for i, p in enumerate(P)]; burst(G, (0, .1, .95), t, 1.7, .6, .9); cam.put(lerp((.5, -2.6, 2.3), (.05, -2.15, 1.15), ease(t / D)), lerp((0, 0, .3), (0, .2, .62), ease(t / D)), None, .004, t)
    return f
def s_friend():
    """Arm round the shoulder."""
    day('gold'); alps(40); meadow(False); a, q = man(2), pal(); place(a, -.26, 0, pi + .12); place(q, .26, .0, pi - .12); fill((0, 0, 1.4), 90, -3.0, 1.6, '#ffe4c0'); G = glints(10); cam = Cam(46)
    def f(t, D): arm(a, 1, 1.0, .95, .5); arm(q, 0, 1.0, .95, .5); b = .03 * math.sin(t * 9); a['body'].rotation_euler.y = b; q['body'].rotation_euler.y = b; a['head'].rotation_euler = (0, -.12 + b, -.0); q['head'].rotation_euler = (0, .12 + b, .0); w = ease((t - .1) / .2); raise_(q, 1, w, .2 * math.sin(t * 14) * w); arm(a, 0, .1, .1, .2); [blink_p(p, t, (.6,)) for p in (a, q)]; cam.put(lerp((.05, -3.3, 1.6), (0, -2.9, 1.6), t / D), (0, 0, 1.45), None, .004, t)
    return f
def backdrop(c1, c2): sky('#ffffff', '#ffffff', '#ffffff', .55); S = mat('bk1', c1, .9); box((8, .1, 8), (0, 1.6, 3), S); box((8, 6, .1), (0, -1.3, -.05), mat('bk2', c2, .8)); area((-1.9, -3.2, 3.2), (0, 0, 1.2), 1.6, 190, '#fff0dc'); area((2.4, -2, 2.4), (0, 0, 1.2), 1.2, 60, '#dce8ff')
def officer(): q = pal('happy', '#fbfaf4', style='short'); g = shako(q['head'], '#1c1c22', '#ffd23a'); ball((.05, .05, .13), (0, .02, .31), mat('plm', '#2f8f4a', .9, sheen=.6), g, seg=18); return q
def s_austrian():
    """Suspect one: a proper salute."""
    backdrop('#e8b83a', '#c8922a'); q = officer(); place(q, 0, .1, pi); b = board([('MAYBE', .8), ('AUSTRIAN?', 1.0)], (1.25, .58), (0, .9, 2.80), '#fff8e8', 0, .18, '#8a2a20', '#8a2a20'); cam = Cam(42)
    def f(t, D): k = ease(t / .18); q['root'].location.z = .5 * (1 - k); s = ease((t - .45) / .12); arm(q, 0, 2.12 * s + .05, lerp(.08, -.12, s), 1.62 * s + .1); arm(q, 1, .02, .04, .05); q['head'].rotation_euler = (.03, 0, 0); blink_p(q, t, (.35, 1.2)); cam.put(lerp((.15, -4.2, 1.65), (.0, -3.8, 1.65), ease(t / D)), (0, 0, 1.58), None, .004, t)
    return f
def italian(): q = pal('happy', '#2f4f8a'); g = empty((0, -.01, .25), q['head']); K = mat('bhk', '#1a1c22', .5, coat=.3); cyl(.27, .016, (0, 0, .0), K, parent=g); ball((.165, .17, .12), (0, 0, .02), K, g, seg=26); R = random.Random(4); F = mat('fea', '#1f6a4a', .7, sheen=.8); [tube([(-.14, 0, .06), (-.24 - .03 * i, -.02 + .03 * (i % 3), .12 + .02 * i), (-.34, .02 * (i % 4), .02 - .05 * i)], .020, F, g, [.6, 1.4, .3]) for i in range(5)]; g.rotation_euler = (0, .12, 0); return q
def s_italian():
    """Suspect two: done with all of it."""
    backdrop('#3fa88a', '#2f8a70'); q = italian(); place(q, 0, .1, pi); b = board([('MAYBE', .8), ('ITALIAN?', 1.0)], (1.25, .58), (0, .9, 2.80), '#fff8e8', 0, .18, '#1f5a3a', '#1f5a3a'); r = rifle(); pl = empty(parent=q['elbows'][1]); cyl(.10, .012, (0, 0, 0), mat('plt', '#ffffff', .2, coat=1), parent=pl); ng = mat('spg', '#ffe08a', .4, coat=.4); R = random.Random(2); [_torus(R.uniform(.03, .065), .008, (R.uniform(-.02, .02), R.uniform(-.02, .02), .02 + .006 * i), ng, pl, (R.uniform(-.3, .3), R.uniform(-.3, .3), 0)) for i in range(8)]; [ball(.018, (.03 * math.cos(i * 2), .03 * math.sin(i * 2), .075), mat('tms', '#d8302a', .4), pl, seg=12) for i in range(3)]; cam = Cam(42)
    def f(t, D): k = ease(t / .18); q['root'].location.z = .5 * (1 - k); u = max(0, t - .75); th = ease((t - .5) / .25); arm(q, 0, lerp(1.0, .6, th), lerp(.1, 1.3, th), lerp(.7, .2, th)); h = hnd(q, 0) if t < .75 else Vector((-.62, -.2, 1.0)); r.location = h + Vector((-.9 * u, 0, -.45 + .9 * u - 2.8 * u * u)); r.rotation_euler = (0, -3.5 * u, 0); p2 = ease((t - 1.1) / .25); arm(q, 1, 1.1 * p2, .10, 1.0 * p2); pl.location = (0, .03, -.32); pl.scale = (max(.001, p2),) * 3; pl.rotation_euler = (-2.1 * p2, 0, 0); q['head'].rotation_euler = (.0, .10 * math.sin(t * 6) * p2, -.2 * th * (1 - p2)); blink_p(q, t, (.5, 1.3, 1.9)); cam.put(lerp((-.15, -4.2, 1.65), (.0, -3.8, 1.65), ease(t / D)), (0, 0, 1.58), None, .004, t)
    return f
def s_argue():
    """Two historians, one book, no agreement."""
    sky('#5a4a4a', '#7a6050', '#9a7a5a', .7); expo(.65); W = mat('lbw', '#7a4a2c', .5, bump=.3, bump_scale=5, coat=.2); box((7, .1, 5), (0, 1.7, 2.5), W); [box((7, .4, .06), (0, 1.5, .55 + .62 * i), W) for i in range(6)]; R = random.Random(1); CL = ('#a8302e', '#2f5f9a', '#2f8a5a', '#d8a030', '#6a3f8a', '#e8dcc0'); x = -2.4; B = [[] for _ in CL]
    for i in range(6):
        x = -2.4
        while x < 2.4: w = R.uniform(.05, .11); h = R.uniform(.34, .5); B[R.randrange(6)].append(((w * .92, .26, h), (x + w / 2, 1.42, .58 + .62 * i + h / 2))); x += w
    [boxes(b, mat('bk%d' % i, c, .7)) for i, (b, c) in enumerate(zip(B, CL))]; box((7, 7, .1), (0, -1, -.05), mat('lbf', '#8a3f34', .9)); D = mat('odesk', '#a8683a', .4, bump=.25, bump_scale=6, coat=.3); box((1.7, .7, .07), (0, -.05, .82), D, bevel=.02); box((1.5, .5, .8), (0, 0, .40), D); box((.50, .36, .06), (0, -.12, .89), mat('pag', '#fff4d8', .9), bevel=.02); a = villager(0, 'sad', glasses=True, shirt='#7a5a8a', hair='#e8e4dc', style='bun'); b = villager(1, 'sad', glasses=True, shirt='#5a7a4a', hair='#c8c4bc', stache='#c8c4bc', style='short'); place(a, -.52, .42, pi + .75); place(b, .52, .42, pi - .75); area((-1.4, -2.8, 2.9), (0, 0, 1.2), 1.4, 120, '#ffe2b8'); area((1.8, -1.6, 2.6), (0, .3, 1.3), 1, 45, '#ffd0a0'); cam = Cam(40)
    def f(t, D): w = math.sin(t * 9); arm(a, 0, 1.45 + .18 * w * (w > 0), .1, .25); arm(a, 1, .5, .2, 1.2); arm(b, 1, 1.45 + .18 * -w * (w < 0), .1, .25); arm(b, 0, .5, .2, 1.2); a['body'].rotation_euler.x = -.14 - .08 * max(0, w); b['body'].rotation_euler.x = -.14 - .08 * max(0, -w); a['head'].rotation_euler = (.06 * max(0, w), 0, .10); b['head'].rotation_euler = (.06 * max(0, -w), 0, -.10); blink_p(a, t, (.5, 1.3)); blink_p(b, t, (.8, 1.5)); cam.put(lerp((.3, -3.3, 1.75), (.0, -2.8, 1.65), ease(t / D)), (0, .2, 1.38), None, .006, t)
    return f
def s_hats():
    """One by one, the hats go on the pegs."""
    sky('#9fd0f0', '#d0e8f8', '#fff6e4', .7); W = mat('hlw', '#f4e4c0', .9, bump=.15, bump_scale=12); box((7, .1, 5), (0, .9, 2.5), W); w = mat('bnw', '#a8703c', .6, bump=.3, bump_scale=6); box((7, .06, 1.0), (0, .84, .5), w); box((3.4, .07, .22), (0, .84, 1.92), w, bevel=.02); [cyl(.02, .18, (x, .74, 1.94), w, rot=(pi / 2, 0, 0)) for x in (-1.2, -.6, 0, .6, 1.2)]; box((7, 7, .1), (0, -2, -.05), mat('bf', '#b0744a', .5, bump=.25, bump_scale=5, vary=.2)); board([('ARMY CLOSED', .9), ('THANKS, EVERYONE', .55)], (1.75, .50), (0, .80, 2.55), '#26365c', 0, .17); H = []
    for x in (-1.2, -.6, 0, .6): g = empty((x, .66, 1.86)); shako(g, s=1.15).location = (0, 0, 0); H.append(g)
    p = man(2, 'happy', True); q = pal(); area((-1.8, -2.8, 3.2), (0, .5, 1.4), 1.6, 130, '#fff0dc'); cam = Cam(36)
    for h in H: h.rotation_euler.x = 0; h.children[0].rotation_euler.z = pi
    def f(t, D): k = ease((t - .5) / .4); place(p, .62 - .0, lerp(-.45, .12, ease(t / .5)), -.0, 0); walk(p, min(t, .5), 2, .4, False); a = ease((t - .1) / .3); [arm(p, i, lerp(.2, 2.3, a) * (1 - .9 * ease((t - 1.05) / .3)) + .1, .0, .2) for i in (0, 1)]; p['hat'].hide_render = False; on = t < .55; [setattr(o, 'hide_render', not on) for o in p['hat'].children]; [setattr(o, 'hide_render', on) for o in H[3].children_recursive]; kk = ease((t - .55) / .35); H[3].location = lerp((.62, .0, 2.05), (.6, .66, 1.86), kk); H[3].rotation_euler.y = .2 * math.exp(-max(0, t - .9) * 5) * math.sin(max(0, t - .9) * 16); tr = ease((t - 1.35) / .3); p['root'].rotation_euler.z = -pi * tr * .8; place(q, -.75, -.35, pi - .5); w_ = ease((t - .7) / .25); raise_(q, 1, w_, .2 * math.sin(t * 12) * w_); q['head'].rotation_euler.z = -.2; blink_p(q, t, (.5, 1.4)); cam.put(lerp((-.3, -4.0, 1.7), (.1, -3.4, 1.7), ease(t / D)), (0, .3, 1.55), None, .004, t)
    return f
def s_farm():
    """Back to work, all eighty-one."""
    day(); alps(60); box((260, 200, .1), (0, 60, -.05), mat('mdw', '#6cb844', .95, bump=.9, bump_scale=3, vary=.3)); S = mat('soil', '#8a5a34', .95, bump=1, bump_scale=6, vary=.3); [box((9, .5, .16), (0, y, .02), S, bevel=.07) for y in (-.2, 1.0, 2.2, 3.4, 4.6)]; village(22); CB = []; G = mat('cbg', '#7fc85a', .7, bump=.5, bump_scale=10); G2 = mat('cbg2', '#a8e07a', .7)
    c = empty(); [ball((.13, .03, .11), (.09 * math.cos(a), .09 * math.sin(a), .10), G, c, (.5, 0, a + pi / 2), 16) for a in [i * 2 * pi / 6 for i in range(6)]]; ball(.10, (0, 0, .11), G2, c, seg=18); C = Copies(c); [C.add((-3.6 + .6 * i, y, .10), i * 1.3, 1.25) for i in range(13) for y in (-.2, 1.0, 2.2, 3.4, 4.6)]; P = [man(0, hat=False), man(2, hat=False), pal()]; X = ((-.85, .42), (.95, 1.62), (.05, .38)); HO = []
    for p, (x, y) in zip(P, X): place(p, x, y, pi); h = empty(); cyl(.016, 1.3, (0, 0, .35), mat('pole', '#c8a860', .7), parent=h); box((.17, .10, .02), (0, -.05, -.30), mat('hoe', '#8a949c', .3, .8), parent=h); HO.append(h)
    fill((0, 0, 1.2), 110, -4.2); cam = Cam(38)
    def f(t, D):
        for i, (p, h) in enumerate(zip(P, HO)): w = math.sin(t * 6 + i * 1.5); [arm(p, j, 1.0 + .35 * w, .0, .6) for j in (0, 1)]; p['body'].rotation_euler.x = -.12 + .10 * w; x, y, _ = p['root'].location; h.location = (x, y - .48, .62 + .22 * w); h.rotation_euler = (-.55 - .25 * w, 0, 0); p['head'].rotation_euler = (.12 - .1 * w, 0, 0); blink_p(p, t, (.5 + .3 * i, 1.6))
        cam.put(lerp((.5, -4.4, 1.5), (.0, -5.0, 2.0), ease(t / D)), lerp((0, 1, 1.15), (0, 2, 1.45), ease(t / D)), None, .006, t)
    return f
def s_never():
    """The last hat found a new job."""
    day(); alps(60); box((260, 200, .1), (0, 60, -.05), mat('mdw', '#6cb844', .95, bump=.9, bump_scale=3, vary=.3)); W = mat('bnw', '#a8703c', .6, bump=.3, bump_scale=6); [box((.12, .1, 1.0), (x, .2, .5), W, bevel=.02) for x in (-1.2, 0, 1.2)]; [box((3.2, .06, .12), (0, .2, z), W, bevel=.02) for z in (.42, .80)]; g = empty((0, .2, 1.0)); g.scale = (1.6,) * 3; K = mat('sk#26365c', '#26365c', .7); lathe([(0, 0), (.155, 0), (.172, .20), (.160, .20), (.145, .02), (0, .02)], K, parent=g, seg=48); _torus(.166, .016, (0, 0, .17), mat('skb#d8282c', '#d8282c', .6), g); ball((.035, .014, .035), (0, -.170, .10), gold(), g, seg=16); ball((.145, .145, .03), (0, 0, .18), mat('soil', '#6a4228', .95), g); ST = []
    from bees import bloom, butterfly, flap
    R = random.Random(2); cols = ('#ff5a7a', '#ffd23a', '#ffffff', '#9a7af0', '#ff8a3a'); S = mat('stm', '#4a9a3a', .7)
    for i in range(7): a = i * 2 * pi / 7; h = .16 + .06 * (i % 3); q = empty((.08 * math.cos(a), .08 * math.sin(a), .18), g); q.rotation_euler = (.35 * -math.sin(a), .35 * math.cos(a), 0); tube([(0, 0, 0), (0, 0, h)], .008, S, q); bloom(.055, cols[i % 5], parent=q, loc=(0, 0, h), face=(pi / 2 - .5, 0, 0), petals=7); ST.append(q)
    b = butterfly(.16); fill((0, 0, 1.2), 70, -2.8, 1.4); cam = Cam(44)
    def f(t, D): [setattr(q, 'scale', (max(.01, ease((t - .05 * i) / .4)),) * 3) for i, q in enumerate(ST)]; k = ease(t / 1.1); (flap(b, t, lerp((-.9, -.4, 1.5), (-.15, .0, 1.95), k), .4), setattr(b['root'].rotation_euler, 'x', -.9)); cam.put(lerp((.2, -2.5, 1.55), (0, -2.1, 1.5), ease(t / D)), (0, .2, 1.38), None, .004, t)
    return f
def s_score():
    """Final score."""
    day('gold'); alps(60); meadow(False); B = mat('sbd', '#1f3a2c', .6); F = mat('sbf', '#e8dcc0', .6); box((2.5, .10, 1.75), (0, .9, 1.75), F, bevel=.04); box((2.34, .12, 1.59), (0, .88, 1.75), B, bevel=.02); [cyl(.05, 1.2, (x, .95, .5), F) for x in (-.9, .9)]; W = mat('wht', '#ffffff', .4, emit=.8); Y = mat('ylw', '#ffd83a', .4, emit=1.0); text('SENT', .17, (-.62, .80, 2.28), W); text('LOST', .17, (.62, .80, 2.28), W); a = text('80', .62, (-.62, .80, 1.78), Y, depth=.01); b = text('0', .62, (.62, .80, 1.78), Y, depth=.01); text('FINAL SCORE', .15, (0, .80, 1.17), W); P = [man(i) for i in range(2)]; [place(p, x, .25, pi) for p, x in zip(P, (-1.22, 1.22))]; fill((0, 0, 1.4), 110, -3.8); G = glints(20, r=.02); cam = Cam(36)
    def f(t, D): k = ease((t - .3) / .12); u = ease((t - .8) / .12); a.scale = (k * (1 + .5 * math.exp(-max(0, t - .4) * 8)) + .001,) * 3; b.scale = (u * (1 + .5 * math.exp(-max(0, t - .9) * 8)) + .001,) * 3; w = ease((t - 1.0) / .2); [(raise_(p, i, w, .15 * math.sin(t * 11 + i) * w), setattr(p['root'].location, 'z', .10 * abs(math.sin(t * 8 + i)) * w), blink_p(p, t, (.6, 1.7))) for i, p in enumerate(P)]; burst(G, (.62, .7, 1.8), t, .9, .9, .9); cam.put(lerp((.2, -5.2, 1.7), (.0, -4.8, 1.65), ease(t / D)), (0, .5, 1.55), None, .005, t)
    return f
def s_plus():
    """Plus one."""
    day('gold'); alps(60); meadow(False); q = pal(); place(q, 0, 0, pi); m = empty(parent=q['body']); ball((.045, .012, .06), (-.09, .125, .40), mat('rbn', '#1f4fb8', .7), m, seg=16); cyl(.05, .016, (-.09, .135, .31), gold(), parent=m, rot=(pi / 2, 0, 0)); n = text('+1', .46, (.0, .0, 2.42), mat('ylo', '#ff8a1a', .4, emit=.9), (pi / 2, 0, 0), None, .015); G = glints(20, r=.012); fill((0, 0, 1.4), 90, -3.0, 1.6, '#ffe4c0'); cam = Cam(46)
    def f(t, D): k = ease(t / .1); n.scale = (k * (1 + .6 * math.exp(-t * 9)) + .001,) * 3; w = ease(t / .15); [raise_(q, i, w, .2 * math.sin(t * 14 + i) * w) for i in (0, 1)]; q['root'].location.z = .08 * abs(math.sin(t * 9)); burst(G, (0, .1, 1.8), t, .05, .9, .75); q['head'].rotation_euler.y = .06 * math.sin(t * 9); cam.put(lerp((.05, -3.5, 1.7), (0, -3.1, 1.7), t / D), (0, 0, 1.72), None, .006, t)
    return f
def s_cta():
    """Shove up. There is always room."""
    day(); alps(50); meadow(False); W = mat('bnw', '#a8703c', .6, bump=.3, bump_scale=6); box((3.0, .42, .07), (0, .5, .50), W, bevel=.02); box((3.0, .07, .30), (0, .74, .92), W, bevel=.02); [box((.1, .4, .5), (x, .5, .25), W) for x in (-1.2, 1.2)]; P = [man(0), pal(), man(1)]; S = (1, 1.02, .95); [(sit(p, .06, -1.5, 1.5)) for p in P]; bt = empty((.0, -.15, .24)); box((1.16, .09, .32), (0, 0, 0), mat('phr', '#e8202c', .35, coat=.5, emit=.3), parent=bt, bevel=.12); text('SUBSCRIBE', .165, (0, -.05, -.003), mat('wht', '#ffffff', .4, emit=.8), (pi / 2, 0, 0), bt, .005); r_ = board([('YOU', 1.0)], (.34, .20), (.66, .28, .68), '#ffd23a', 0, .13, '#2a2622', '#ffffff'); mm = marmot(.8); mm.location = (-1.25, -.35, 0); mm.rotation_euler.z = .3; fill((0, 0, 1.2), 150, -3.8, 2.2); G = glints(14, r=.014); cam = Cam(38)
    def f(t, D):
        k = ease((t - 1.35) / .35); k2 = ease((t - 1.25) / .35); X = (lerp(-.62, -1.0, k2), lerp(.02, -.48, k), lerp(.66, .04, ease((t - 1.45) / .35)))
        for i, p in enumerate(P): place(p, X[i], .48, pi, .54 - .86 * S[i] + .10 + .05 * math.sin(pi * (k if 0 < k < 1 else 0))); [arm(p, j, .55, .05, .7) for j in (0, 1)]; p['head'].rotation_euler = (.0, .06 * math.sin(t * 3 + i), lerp(0, .35, k) * (t < 2.9)); blink_p(p, t, (.5 + .25 * i, 2.0 + .3 * i, 3.6))
        w = ease((t - 1.9) / .25); arm(P[2], 1, lerp(.55, .75, w), lerp(.05, .75, w), lerp(.7, .4, w) + .25 * math.sin(t * 12) * w * (t < 3.0)); v = ease((t - 2.9) / .2); raise_(P[1], 0, v, .2 * math.sin(t * 12) * v) if t > 2.9 else None; r_.scale = (max(.001, ease((t - 1.9) / .15)),) * 3; burst(G, (.66, .2, .8), t, 1.95, .45, .7); b = math.exp(-max(0, t - .45) * 4) * math.sin(max(0, t - .45) * 18); bt.scale = (1 + .07 * b,) * 3; mm.rotation_euler.z = .3 + .2 * math.sin(t * 3)
        cam.put(lerp((.3, -4.5, 1.35), (.0, -4.3, 1.3), ease(t / D)), (-.1, .3, 1.05), None, .005, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
