"""Episode: An Exploding Egg Changed Your Kitchen Forever (Percy Spencer, 1940s, true story).  Usage: python egg.py SHOT OUT_DIR [first] [last] [step] [--draft]
People face +Y at yaw 0. It is a colleague, not Percy, who gets the egg in the face."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from funeral import suit
FPS = 24
SHOTS = {'blast': 3.8, 'today': 3.1, 'snack': 1.7, 'radar': 4.6, 'school': 2.35, 'stand': 3.75, 'melt': 2.7, 'others': 3.35, 'popcorn': 1.8, 'egg': 1.85, 'first': 3.75, 'tall': 1.6, 'weighs': 3.05, 'costs': 1.95, 'micro': 1.45, 'bonus': 2.15, 'two': .9, 'weird': 2.85, 'cta': 4.4}
FAST = {'blast', 'popcorn', 'egg', 'two', 'cta'}
def put(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw; return p
def percy(face='happy'): p = person(face=face, skin='#f0c4a0', hair='#6a5a4a', shirt='#6a5038', pants='#54402c', shoes='#2a1c12', style='short', glasses=True); lids(p); stand(p); return suit(p, '#7a5c3e', '#2f6fb0')
def colleague(face='wow'): p = person(face=face, skin='#f4cba8', hair='#c8702a', shirt='#f4f6fa', pants='#3a4458', shoes='#1a1410', style='short'); lids(p); stand(p); t = mat('ctie', '#c0302a', .6); box((.042, .012, .30), (0, .128, .33), t, (-.05, 0, 0), p['body'], .006); box((.05, .018, .035), (0, .118, .49), t, parent=p['body'], bevel=.008); [tube([(q * .085, .118, .05), (q * .10, .112, .28), (q * .075, .07, .50)], .010, mat('brc', '#3a4458', .7), p['body']) for q in (1, -1)]; return p
def other(i, face='happy'): C_ = [dict(skin='#8a5636', hair='#1a1210', shirt='#dfe6ee', pants='#4a4038', style='short'), dict(skin='#eebd94', hair='#3a2418', shirt='#a8c0d8', pants='#3a3440', style='bun'), dict(skin='#e0a882', hair='#2a1a14', shirt='#e8dcc0', pants='#3a4a3a', style='short', stache='#2a1a14')][i]; p = person(face=face, shoes='#1a1410', **C_); lids(p); stand(p); return p

def metal(): return mat('gmet', '#7f9a92', .45, .35, bump=.1, bump_scale=40, vary=.06)
def dial(x, z, g, r=.075, y=-.01):
    cyl(r, .03, (x, y, z), mat('dlr', '#22262c', .4, .5), parent=g, rot=(pi / 2, 0, 0)); cyl(r * .86, .01, (x, y - .016, z), mat('dlf', '#fff4d8', .5, emit=.45), parent=g, rot=(pi / 2, 0, 0)); e = empty((x, y - .026, z), g); box((r * .09, .006, r * .75), (0, 0, r * .28), mat('needr', '#e0281e', .5), parent=e); return e
def radarset(loc=(0, 1.2, 0), yaw=0):
    """Grey 1940s radar cabinet with dials, a green scope and a horn pointing at the camera. Returns root, needles, glow."""
    g = empty(loc); g.rotation_euler.z = yaw; m = metal(); box((1.25, .7, 2.0), (0, .36, 1.0), m, parent=g, bevel=.03); box((1.15, .02, .58), (0, 0, 1.62), mat('pnl', '#4f655e', .5, .3), parent=g, bevel=.01); N = [dial(x, z, g) for x in (-.43, -.20) for z in (1.75, 1.50)]; cyl(.19, .04, (.28, -.01, 1.62), mat('dlr', '#22262c', .4, .5), parent=g, rot=(pi / 2, 0, 0)); cyl(.165, .012, (.28, -.032, 1.62), mat('scop', '#0c3a22', .15, coat=.8, emit=.4), parent=g, rot=(pi / 2, 0, 0)); sw = empty((.28, -.042, 1.62), g); box((.008, .004, .15), (0, 0, .075), mat('swp', '#6affa0', .4, emit=5), parent=sw); [ball((.012, .004, .012), (.28 + x, -.042, 1.62 + z), mat('swp', '#6affa0', .4, emit=5), g, seg=10) for x, z in ((.06, .07), (-.08, .02), (.03, -.09))]; [cyl(.018, .03, (-.50 + .10 * i, -.01, 1.27), mat('kn%d' % (i % 3), ('#e0281e', '#ffc22e', '#22262c')[i % 3], .4), parent=g, rot=(pi / 2, 0, 0)) for i in range(11)]
    hn = lathe([(.05, 0), (.06, .06), (.17, .26), (.18, .27), (.165, .27), (.05, .07), (0, .07)], mat('cop', '#d8824a', .25, .9), parent=g, seg=4); hn.rotation_euler = (pi / 2, pi / 4 * 0, 0); hn.location = (0, .0, .98); gl = soft('#ffb040', .25, 2.2); core = ball((.06, .02, .06), (0, -.07, .98), mat('hcore', '#ffdc90', .4, emit=2), g); return g, N, sw
def waves_(n=4, col='#ffb84a'):
    m = mat('wav', col, .4, emit=3.5); W = [_torus(.12, .006, (0, 0, -9), m, None, (pi / 2, 0, 0)) for _ in range(n)]; [nosh(o) for o in W]
    def go(t, a, b, r=1.0, on=1):
        for i, o in enumerate(W): u = (t * .9 + i / n) % 1; o.location = Vector(a).lerp(Vector(b), u) if on else (0, 0, -9); k = r * (.6 + 1.3 * u) * (1 if u < .85 else max(.01, (1 - u) / .15)); o.scale = (k, k, k)
    return go
def labroom():
    sky('#cfd8e8', '#e8eef4', '#ffffff', .35); box((9, .1, 4.4), (0, 2.4, 2.2), mat('rwl', '#c8b070', .9)); box((9, .08, 1.1), (0, 2.34, .55), mat('rwd', '#5a7a6a', .7)); box((9, 8, .1), (0, -1, -.05), checker('rfl', '#d8d0bc', '#8a9a90', 1.8)); wn = mat('wngl', '#bfe4ff', .2, emit=1.1); w = mat('bwh', '#ffffff', .6)
    for x in (-2.2, 2.2): box((1.3, .06, 1.2), (x, 2.33, 2.1), wn); [box(s, (x + dx, 2.30, 2.1 + dz), w) for s, dx, dz in (((.05, .06, 1.2), 0, 0), ((1.3, .06, .05), 0, 0), ((1.42, .08, .08), 0, .62), ((1.42, .08, .08), 0, -.62))]
    area((-2.0, -2.6, 3.0), (0, 0, 1), 1.8, 150, '#fff0dc'); area((2.4, -1.8, 2.2), (0, 0, 1), 1.2, 45, '#dcebff')
def bench(y=.1, w=1.7, z=.88): wd = mat('bnch', '#9a6a3e', .5, coat=.25, bump=.3, bump_scale=6, vary=.12); box((w, .62, .06), (0, y, z), wd, bevel=.012); [box((.07, .07, z), (x, y + dy, z / 2), wd) for x in (-w / 2 + .08, w / 2 - .08) for dy in (-.24, .24)]
def eggm(s=1.0, parent=None): g = empty(parent=parent, name='egg'); g.scale = (s,) * 3; lathe([(0, 0), (.035, .004), (.058, .030), (.064, .060), (.055, .100), (.034, .135), (0, .150)], mat('eggs', '#fbeedd', .45, sss=.3, coat=.15), parent=g, seg=40); return g
def splat(parent):
    """Egg on a face: parented to a head that looks along +Y."""
    w, y = mat('eggw', '#fffdf4', .12, coat=1, sss=.3), mat('eggy', '#ffb81e', .12, coat=1, sss=.2); g = empty(parent=parent); b = blob([((x, .150 - 1.1 * x * x, z), (rx, .016, rz)) for x, z, rx, rz in ((-.03, .255, .075, .038), (.06, .235, .055, .035), (.10, .17, .030, .050), (-.11, .19, .028, .055), (-.06, .07, .045, .022), (.03, .055, .05, .020))], .008, 5, 'spl'); b.data.materials.append(w); b.parent = g; ball((.036, .020, .032), (.045, .165, .255), y, g, seg=24); [tube([(x, .168 - abs(x) * .3, z), (x, .176 - abs(x) * .3, z - l)], .009, m, g, [1, 1.3]) for x, z, l, m in ((.055, .245, .05, y), (-.05, .24, .035, w), (.11, .15, .06, w))]; ball((.05, .05, .018), (-.02, .03, .345), w, g, seg=20); ball((.026, .026, .016), (-.02, .05, .358), y, g, seg=18); return g
def burst(at, n=46, seed=2):
    R = random.Random(seed); M = [mat('eggs', '#fbeedd', .45, sss=.3, coat=.15), mat('eggy', '#ffb81e', .12, coat=1, sss=.2), mat('eggw', '#fffdf4', .12, coat=1, sss=.3)]; P = []
    for i in range(n): a, b, v = R.uniform(0, 6.28), R.uniform(.1, 1.4), R.uniform(.9, 2.6); r = R.uniform(.008, .026); P.append((ball((r, r * .7, r), (0, 0, -9), M[i % 3], seg=10), Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))) * v))
    fl = ball(.16, (0, 0, -9), mat('flsh', '#fff6d0', .5, emit=9), seg=20); nosh(fl)
    def go(u):
        for o, v in P: o.location = Vector(at) + v * u - Vector((0, 0, 4.9 * u * u)) if u > 0 else (0, 0, -9)
        fl.location = at if 0 < u < .10 else (0, 0, -9); fl.scale = (1 + 9 * max(0, u),) * 3
    return go
def s_blast():
    """The egg swells, trembles, and goes."""
    labroom(); radarset((-.95, 1.55, 0), .35); bench(-.05); g, N, sw = radarset((1.15, 1.55, 0), -.35); e = eggm(1.7); st = lathe([(.05, 0), (.045, .03), (.06, .06), (.07, .07), (.06, .065), (.03, .03)], mat('cop', '#d8824a', .25, .9), (0, -.12, .91), seg=36); wv = waves_(); p = colleague('wow'); s = splat(p['head']); go = burst((0, -.12, 1.08)); k2 = percy('wow'); cam = Cam(36)
    def f(t, D):
        b = 1.52; u = t - b; q = max(0, min(1, t / b)); e.location = (.006 * math.sin(t * 90) * q, -.12, .945) if u < 0 else (0, 0, -9); e.scale = (1.7 * (1 + .22 * q * q * (1 + .3 * math.sin(t * 26))), 1.7 * (1 + .22 * q * q), 1.7 * (1 + .06 * q)); go(u); wv(t, (.75, .6, 1.05), (.08, -.05, 1.03), .6, u < 0); s.scale = (1,) * 3 if u > .05 else (.001,) * 3; s.location.y = 0
        r = ease(u / .12) * (1 - .55 * ease((u - .25) / .5)); put(p, .0, .72 - .03 * (u < 0), pi); p['body'].rotation_euler.x = -.30 * (1 - ease(u / .12)) + .22 * r; p['head'].rotation_euler = (-.06 * (1 - r) - .22 * r, 0, .10 * math.sin(t * 3)); w = ease((u - .9) / .3); [arm(p, j, lerp(.7, 1.0, r), lerp(.0, .55, r), lerp(.5, 1.0, r)) for j in (0, 1)]; blink_p(p, t, (.5, b + .06, b + .12, b + 1.0, b + 1.15, b + 1.3)); put(k2, -.78, 1.05, pi - .25); [arm(k2, j, .5 + .9 * r, .1, .9 + .6 * r) for j in (0, 1)]; k2['head'].rotation_euler.z = -.3; blink_p(k2, t, (1.0, 2.8)); [setattr(n.rotation_euler, 'y', -.8 + 1.6 * q + .2 * math.sin(t * 20 + i)) for i, n in enumerate(N)]; sw.rotation_euler.y = t * 3
        z = ease(t / 1.4); cam.put(lerp((.12, -2.1, 1.32), (.02, -1.75, 1.34), z), (0, .2, 1.24), None, .003 + .035 * math.exp(-max(0, u) * 6) * (u > 0), t * 5)
    return f

# ---------- today ----------
def kitchen_():
    sky('#cfe0f0', '#e8eef4', '#ffffff', .4); box((8, .1, 4), (0, 1.5, 2), mat('kw2', '#f4e4cc', .9)); tl = mat('ktl', '#7ac8c0', .2, coat=.6); [box((.19, .02, .19), (x, 1.44, z), tl, bevel=.004) for x in np.arange(-2.2, 2.3, .2) for z in (1.06, 1.26, 1.46)]; box((8, 7, .1), (0, -1, -.05), checker('kf2', '#f4f0e4', '#d8b488', 1.9)); cb = mat('kcb', '#3f6f9a', .5, coat=.2); [(box((.74, .6, .84), (x, 1.15, .44), cb, bevel=.02), cyl(.014, .14, (x + .26, .83, .66), mat('tin', '#d8dde4', .2, .95))) for x in np.arange(-2.25, 2.3, .75)]; box((6, .68, .06), (0, 1.13, .90), mat('kct', '#f8f6f0', .25, coat=.5), bevel=.01); [(box((.74, .36, .70), (x, 1.28, 2.05), cb, bevel=.02)) for x in np.arange(-2.25, 2.3, .75)]; area((-1.8, -2.4, 3.0), (0, 0, 1), 1.8, 135, '#fff0dc'); area((2.2, -1.6, 2.0), (0, 0, 1), 1.0, 34, '#dcebff')
def microwave(loc=(0, 1.0, .93), s=1.0):
    """Modern microwave. Returns root, door, plate, light, clock text."""
    g = empty(loc); g.scale = (s,) * 3; st = mat('mwb', '#2a2e36', .3, .4, coat=.5); wh = mat('mwi', '#f4f4f0', .5); box((.62, .40, .02), (0, .0, .01), st, parent=g); box((.62, .40, .02), (0, 0, .35), st, parent=g); box((.02, .40, .34), (-.30, 0, .18), st, parent=g); box((.18, .40, .34), (.22, 0, .18), st, parent=g, bevel=.008); box((.62, .02, .34), (0, .19, .18), st, parent=g); box((.43, .36, .008), (-.08, 0, .026), wh, parent=g); box((.43, .008, .32), (-.08, .172, .18), wh, parent=g); box((.008, .36, .32), (-.285, 0, .18), wh, parent=g); box((.008, .36, .32), (.125, 0, .18), wh, parent=g); pl = empty((-.08, -.0, .04), g); cyl(.15, .010, (0, 0, 0), glass('mpl', '#dff4f4', 1.2), parent=pl); d = empty((-.30, -.205, .18), g); [box(z, l, st, parent=d, bevel=.004) for z, l in (((.43, .022, .05), (.215, 0, .145)), ((.43, .022, .05), (.215, 0, -.145)), ((.05, .022, .34), (.025, 0, 0)), ((.05, .022, .34), (.405, 0, 0)))]; nosh(box((.34, .006, .25), (.215, 0, 0), glass('mgl', '#c8d4dc', 1.05), parent=d)); box((.014, .03, .22), (.415, -.028, 0), mat('tin', '#d8dde4', .2, .95), parent=d, bevel=.005); box((.13, .006, .05), (.22, -.202, .29), mat('mlc', '#04140e', .2), parent=g); tx = text('0:30', .042, (.22, -.207, .29), mat('mlt', '#5affc8', .4, emit=3), parent=g, depth=.001); [cyl(.014, .006, (.18 + .04 * (i % 3), -.202, .23 - .04 * (i // 3)), mat('mbt', '#8a94a0', .5), parent=g, rot=(pi / 2, 0, 0)) for i in range(12)]; l = pt((-.08, -.02, .30), 0, '#ffe0a0', .05, g); return g, d, pl, l, tx
def bag(parent=None):
    g = empty(parent=parent, name='bag'); r, w = mat('bgs', '#e0322e', .7), mat('bagm', '#fff8ea', .8)
    for i in range(7): x = -.084 + .028 * i; h = .20 - 14 * abs(x) ** 3.2; box((.0285, .125 - 6 * x * x, h), (x, 0, .012 + h / 2), r if i % 2 == 0 else w, parent=g, bevel=.006)
    box((.13, .05, .03), (0, 0, .222), w, (0, .05, 0), g, .008); [(box((.10, .004, .055), (0, q * .066, .11), w, parent=g, bevel=.01), text('POP', .040, (0, q * .070, .11), r, parent=g, depth=.002).__setattr__('rotation_euler', (pi / 2, 0, 0 if q < 0 else pi))) for q in (-1, 1)]; return g
def popc(seed=0):
    R = random.Random(seed); b = blob([((R.uniform(-.018, .018), R.uniform(-.018, .018), R.uniform(-.014, .018)), (R.uniform(.013, .021),) * 3) for _ in range(6)], .005, 3, 'pc'); b.data.materials.append(mat('pcm', '#fff4d0', .7, sss=.4)); g = empty(); b.parent = g; ball((.010, .010, .007), (0, 0, -.014), mat('pcy', '#e8a830', .6), g, seg=10); return g
def teen(face='happy'): p = person(face=face, skin='#c98a62', hair='#1c120e', shirt='#ffb81e', pants='#3f5f9a', shoes='#ffffff', style='curly', hood=True, scale=.80, head=1.40); lids(p); stand(p); return p
def s_today():
    """And one day you'll have this machine in your kitchen."""
    kitchen_(); g, d, pl, l, tx = microwave((.0, .95, .93), 1.25); b = bag(pl); b.scale = (1.1,) * 3; p = teen(); cam = Cam(33)
    def f(t, D): l.data.energy = 9; pl.rotation_euler.z = t * 1.4; put(p, -.50, .18, pi + .1 - 1.1 * (1 - ease((t - .8) / .4))); k = ease((t - .9) / .3); arm(p, 0, 1.0 * k + .3, .55 * k, .35 + .2 * k); arm(p, 1, .15, .1, .3); p['head'].rotation_euler = (0, .07 * math.sin(t * 4), .15 * math.sin(t * 2)); blink_p(p, t, (1.1, 2.4)); e = ease(t / D); cam.put(lerp((.05, -2.6, 1.35), (.12, -1.75, 1.25), e), lerp((-.20, .5, 1.12), (-.14, .6, 1.10), e), None, .004, t)
    return f
def candy(melt=0, parent=None):
    g = empty(parent=parent, name='candy'); c = mat('choc', '#5a2e16', .25, coat=.6, sss=.1); w = mat('cwr', '#e0322e', .35, .3); f = mat('foil', '#dfe4ea', .2, .95); box((.15, .05, .20), (0, 0, .0), w, parent=g, bevel=.008); box((.156, .054, .03), (0, 0, .105), f, parent=g, bevel=.004); text('NUTTY', .038, (0, -.028, 0), mat('cwt', '#ffe27a', .6), parent=g, depth=.002); b = blob([((x, 0, .16 + .02 * (i % 2) - .03 * melt * (i % 2)), (.038, .026, .05)) for i, x in enumerate((-.05, -.017, .017, .05))], .008, 4, 'cc'); b.data.materials.append(c); b.parent = g; return g
def s_snack():
    """One ruined snack."""
    labroom(); p = percy('sad'); g = candy(1); c = mat('choc', '#5a2e16', .25, coat=.6, sss=.1); D_ = [tube([(x, -.03, .14), (x, -.032, .04), (x, -.03, -.02)], .014, c, g, [1.2, 1, 1.5]) for x in (-.05, .0, .045)]; dr = [ball((.012, .012, .018), (0, 0, -9), c, seg=12) for _ in range(3)]; cam = Cam(40, 6)
    def f(t, D): put(p, 0, .35, pi); arm(p, 0, 1.25, -.28, .75); arm(p, 1, .1, .1, .2); g.location = (.02, -.22, 1.20); g.scale = (1.25,) * 3; g.rotation_euler = (0, .10 * math.sin(t * 3), 0); [setattr(o.scale, 'z', .5 + .9 * ease(t / 1.4 - .1 * i)) for i, o in enumerate(D_)]; [setattr(o, 'location', (x, -.27, 1.17 - 1.9 * ((t + i * .4) % 1.1) ** 2)) for i, (o, x) in enumerate(zip(dr, (-.05, .03, .08)))]; p['head'].rotation_euler = (.16, .10, .05); blink_p(p, t, (.5, .7)); cam.put(lerp((.1, -1.7, 1.38), (.02, -1.5, 1.36), ease(t / D)), (.02, 0, 1.33), None, .003, t)
    return f
def magnetron(parent=None):
    g = empty(parent=parent, name='mag'); c = mat('cop', '#d8824a', .25, .9); lathe([(0, 0), (.10, 0), (.11, .02), (.11, .10), (.10, .12), (0, .12)], c, parent=g, seg=48); [box((.27, .27, .006), (0, 0, .02 + .016 * i), mat('fin', '#c8d0d8', .3, .9), parent=g) for i in range(6)]; cyl(.035, .10, (0, 0, .17), glass('tubg', '#fff0e0', 1.2), parent=g); ball((.018, .018, .035), (0, 0, .17), mat('filam', '#ffae40', .4, emit=12), g); cyl(.03, .05, (0, 0, -.03), mat('dlr', '#22262c', .4, .5), parent=g); return g
def s_radar():
    """Percy Spencer builds radar equipment."""
    labroom(); S = [radarset((-1.15, 1.75, 0), .3), radarset((1.15, 1.75, 0), -.3)]; bench(-.05); p = percy(); m = magnetron(); m.location = (.02, -.10, .96); m.scale = (1.15,) * 3; dr = empty(); cyl(.016, .12, (0, 0, .02), mat('scd', '#e0322e', .3, coat=.5), parent=dr); cyl(.005, .12, (0, 0, -.09), mat('tin', '#d8dde4', .2, .95), parent=dr); [(magnetron().__setattr__('location', (x, -.02, .94))) for x in (-.52, .58)]; l = pt((.02, -.25, 1.2), 2, '#ffb060', .05); cam = Cam(32)
    def f(t, D):
        w = math.sin(t * 6); put(p, .0, .62, pi); hold(p, 0, dr, 1.25, .35, -.25, 0, 0, .03, -.33); dr.rotation_euler.z = t * 9; arm(p, 1, 1.15, -.20, .45 + .04 * w); k = ease((t - 2.2) / .35); p['head'].rotation_euler = (.24 * (1 - k), .05 * math.sin(t * 3), .05 * math.sin(t * 2)); blink_p(p, t, (.9, 2.3, 3.6)); l.data.energy = 2 + 1.5 * abs(w)
        for g, N, sw in S: [setattr(n.rotation_euler, 'y', .8 * math.sin(t * 2 + i * 2)) for i, n in enumerate(N)]; sw.rotation_euler.y = t * 2.6
        e = ease(t / D); cam.put(lerp((.5, -1.9, 1.35), (-.1, -2.5, 1.5), e), lerp((.05, 0, 1.12), (0, .3, 1.25), e), None, .004, t)
    return f
def s_school():
    """A schoolroom, with one empty desk."""
    sky('#cfe0f0', '#e8eef4', '#ffffff', .35); box((9, .1, 4), (0, 2.2, 2), mat('scw', '#e8d8b0', .9)); box((9, 8, .1), (0, -1, -.05), mat('sfl', '#8a5630', .5, coat=.2, bump=.2, bump_scale=5, vary=.15)); box((2.6, .06, 1.2), (0, 2.12, 1.75), mat('bfr', '#8a5a34', .6), bevel=.02); box((2.46, .03, 1.06), (0, 2.08, 1.75), mat('bbd', '#1f5a44', .85, vary=.15)); ch = mat('chk', '#ffffff', .95, emit=.35); text('GRAMMAR SCHOOL', .20, (0, 2.06, 1.95), ch, depth=.003); text('WHERE IS PERCY?', .15, (0, 2.06, 1.60), ch, depth=.003); wd, ir = mat('dsk', '#b87840', .45, coat=.3, bump=.2, bump_scale=6), mat('iro', '#2a2c32', .5, .5)
    def desk(x, y): box((.62, .44, .05), (x, y, .62), wd, (-.10, 0, 0), None, .01); box((.58, .40, .10), (x, y + .01, .55), wd, bevel=.01); [tube([(x + q * .26, y - .05, .52), (x + q * .26, y + .05, .28), (x + q * .26, y - .10, .02)], .016, ir) for q in (1, -1)]; box((.46, .34, .04), (x, y + .55, .40), wd, bevel=.01); box((.46, .04, .30), (x, y + .72, .66), wd, (-.12, 0, 0), None, .01); [tube([(x + q * .18, y + .55, .39), (x + q * .2, y + .55, .02)], .015, ir) for q in (1, -1)]
    [desk(x, y) for x in (-.95, 0, .95) for y in (-.1, 1.0)]; K = [dict(skin='#f0c9a4', hair='#c87a3a', shirt='#8a5a4a', pants='#4a4038', style='short'), dict(skin='#f4d0b0', hair='#5a3018', shirt='#5a7a9a', pants='#4a4038', style='long'), dict(skin='#e0a882', hair='#2a1a14', shirt='#7a8a5a', pants='#4a4038', style='bun'), dict(skin='#eebd94', hair='#e0b050', shirt='#a86a7a', pants='#4a4038', style='short')]; P = [person(scale=.62, head=1.45, face='happy', shoes='#2a1c12', **k) for k in K]; [(sit(p), put(p, x, y + .52, pi, -.10), [arm(p, j, .9, .0, .7) for j in (0, 1)]) for p, (x, y) in zip(P, ((-.95, -.1), (.95, -.1), (-.95, 1.0), (.95, 1.0)))]; spt = spot((.0, -1.2, 3.0), (0, .2, .6), 140, '#fff0c8', .34, .1); area((-1.8, -2.4, 3.0), (0, 0, 1), 1.8, 90, '#fff0dc'); cam = Cam(33)
    def f(t, D): [setattr(p['head'], 'rotation_euler', (.06, 0, (1, -1, 1, -1)[i] * -(.75 * ease((t - .4) / .4)))) for i, p in enumerate(P)]; cam.put(lerp((.3, -3.1, 1.75), (0, -2.5, 1.55), ease(t / D)), (0, .6, .95), None, .004, t)
    return f
def pocketbar(p): g = candy(0, p['body']); g.scale = (.55,) * 3; g.location = (-.085, .150, .30); g.rotation_euler = (-.05, 0, pi); return g
def s_stand():
    """The story goes: standing by a radar machine."""
    labroom(); g, N, sw = radarset((.55, 1.15, 0), -.35); wv = waves_(5); p = percy(); pocketbar(p); q = colleague('happy'); cam = Cam(31)
    def f(t, D): put(p, -.42, .15, pi + .45); arm(p, 0, .1, .1, .25); hold_ = 1.05 + .05 * math.sin(t * 3); arm(p, 1, hold_, .05, 1.1); p['head'].rotation_euler = (.03, .04 * math.sin(t * 3), .25 * math.sin(t * 1.5)); blink_p(p, t, (.9, 2.3, 3.3)); wv(t, (.42, .82, 1.0), (-.28, .05, 1.10), .75, t > .9); [setattr(n.rotation_euler, 'y', .8 * math.sin(t * 3 + i * 2)) for i, n in enumerate(N)]; sw.rotation_euler.y = t * 2.6; put(q, 1.6, 2.0, pi + .6); e = ease(t / D); cam.put(lerp((.35, -3.0, 1.45), (-.05, -2.5, 1.42), e), (.02, .3, 1.18), None, .004, t)
    return f
def s_melt():
    """The candy bar melts through the pocket."""
    labroom(); g, N, sw = radarset((.75, 1.35, 0), -.35); wv = waves_(4); p = percy('wow'); b = pocketbar(p); c = mat('choc', '#5a2e16', .25, coat=.6, sss=.1); st = blob([((x, 0, z), (rx, .012, rz)) for x, z, rx, rz in ((0, 0, .055, .05), (-.03, -.05, .025, .05), (.03, -.07, .022, .06), (.0, -.03, .05, .04))], .006, 4, 'stn'); st.data.materials.append(c); sg = empty((-.085, .158, .27), p['body']); st.parent = sg; cam = Cam(40)
    def f(t, D): k = ease((t - .1) / 1.1); sg.scale = (max(.001, k), 1, max(.001, k * 1.25)); b.scale = (.55, .55, .55 * (1 - .35 * k)); put(p, 0, .2, pi); u = ease((t - 1.3) / .25); [arm(p, j, .1 + .95 * u, .1 + .25 * u, .25 + 1.1 * u) for j in (0, 1)]; p['head'].rotation_euler = (.34 * ease((t - 1.0) / .25), 0, -.12 * u); wv(t, (.55, .9, 1.0), (.10, .05, 1.14), .6, t < 1.6); blink_p(p, t, (1.1, 1.7, 1.85)); e = ease((t - .9) / 1.0); cam.put(lerp((.15, -1.15, 1.20), (0, -2.0, 1.38), e), lerp((.06, .1, 1.15), (0, .1, 1.28), e), None, .003, t)
    return f
def s_others():
    """The others felt the heat and walked on."""
    labroom(); g, N, sw = radarset((0, 1.75, 0), 0); wv = waves_(4); P = [other(0), other(1), other(2)]; p = percy('wow'); cam = Cam(30)
    def f(t, D):
        wv(t, (0, 1.4, 1.0), (0, .3, 1.15), .9); [setattr(n.rotation_euler, 'y', .8 * math.sin(t * 3 + i * 2)) for i, n in enumerate(N)]; sw.rotation_euler.y = t * 2.6
        for i, q in enumerate(P): x = -1.5 + .78 * i + 1.0 * t; z = walk(q, t + i * .3, 1.9, .42); put(q, x, .55 - .15 * (i % 2), -pi / 2 - .35, z); q['head'].rotation_euler = (0, 0, .45 * math.sin(t * 2 + i) * (t < 1.4)); fan = (i == 1 and t < 1.6); fan and arm(q, 0, 1.9, -.05, 1.4 + .3 * math.sin(t * 18)); blink_p(q, t, (.7 + i * .2,))
        k = ease((t - 1.75) / .4); put(p, lerp(-1.9, -.10, k), .05, pi - .0 - .4 * (1 - k)); u = ease((t - 2.3) / .25); arm(p, 0, 2.0 * u + .1, -.10, 1.85 * u + .2); arm(p, 1, .7 * u + .1, .1, 1.7 * u + .2, .6 * u); p['head'].rotation_euler = (.03, -.16 * u, .12 * math.sin(t * 2)); blink_p(p, t, (2.5,)); e = ease((t - 1.5) / 1.2); cam.put(lerp((.1, -3.2, 1.45), (-.02, -2.35, 1.45), e), (-.02, .2, 1.22), None, .004, t)
    return f
def s_popcorn():
    """Pop."""
    labroom(); radarset((1.0, 1.75, 0), -.3); bench(-.05); p = percy('wow'); bw = lathe([(.0, 0), (.09, 0), (.17, .09), (.18, .10), (.165, .10), (.085, .015), (0, .015)], mat('bowl', '#3f8fe0', .25, coat=.8), (0, -.12, .91), seg=48); K = [ball((.012, .010, .013), (0, 0, 0), mat('kern', '#f0a820', .35, coat=.5), seg=10) for _ in range(26)]; R = random.Random(5); [setattr(o, 'location', (.10 * math.sqrt(R.random()) * math.cos(a), -.12 + .10 * math.sqrt(R.random()) * math.sin(a), .94)) for o in K for a in [R.uniform(0, 6.28)]]; C_ = [Copies(popc(s)) for s in range(3)]; I = [(C_[i % 3].add((0, 0, -9), 0, R.uniform(1.1, 1.7)), .75 + .9 * R.random() ** 1.3, R.uniform(-.95, .95), R.uniform(-.7, .25), R.uniform(1.6, 3.6), R.uniform(0, 6)) for i in range(110)]; cam = Cam(34)
    def f(t, D):
        for e, t0, vx, vy, vz, r in I: u = t - t0; e.location = (vx * u, -.12 + vy * u, max(.935, .96 + vz * u - 4.9 * u * u)) if u > 0 else (0, 0, -9); e.rotation_euler = (r + 9 * u, r + 7 * u, 0) if u > 0 else (0, 0, 0)
        k = ease((t - .8) / .2); put(p, 0, .72, pi, .04 * abs(math.sin(t * 9)) * k); p['body'].rotation_euler.x = -.14 * (1 - k); p['head'].rotation_euler = (.12 * (1 - k) - .08 * k, .08 * math.sin(t * 8) * k, 0); [arm(p, j, .8 + 1.4 * k, .1 - .6 * k, .7 - .2 * k) for j in (0, 1)]; blink_p(p, t, (.5,)); [setattr(o.location, 'x', o.location.x + .002 * math.sin(t * 70 + i)) for i, o in enumerate(K)]; cam.put(lerp((.1, -2.0, 1.45), (0, -2.2, 1.45), ease(t / D)), (0, 0, 1.22), None, .004 + .006 * k, t * 3)
    return f
def s_egg():
    """Boom."""
    labroom(); radarset((1.0, 1.75, 0), -.3); bench(-.05); p, q = colleague('wow'), percy('wow'); s = splat(p['head']); kt = lathe([(.10, 0), (.13, .02), (.14, .12), (.12, .17), (.11, .165), (.12, .11), (.10, .02)], mat('cop', '#d8824a', .25, .9), (0, -.12, .91), seg=40); e = eggm(1.3); go = burst((0, -.12, 1.10), 60, 4); cam = Cam(36)
    def f(t, D): b = 1.02; u = t - b; e.location = (0, -.12, .97 + .01 * abs(math.sin(t * 40))) if u < 0 else (0, 0, -9); kt.rotation_euler = (0, .03 * math.sin(t * 50) * (u < 0), 0); go(u); s.scale = (1,) * 3 if u > .04 else (.001,) * 3; r = ease(u / .10) * (1 - .5 * ease((u - .2) / .4)); put(p, .18, .62, pi); p['body'].rotation_euler.x = -.34 * (1 - ease(u / .1)) + .2 * r; p['head'].rotation_euler = (.10 - .32 * r, 0, 0); [arm(p, j, .6 + .4 * r, .6 * r, .5 + .5 * r) for j in (0, 1)]; blink_p(p, t, (.4, b + .06, b + .12)); put(q, -.58, .85, pi - .3); [arm(q, j, .3 + 1.6 * r, .1 - .3 * r, .5 + 1.2 * r) for j in (0, 1)]; cam.put((.05, -1.95, 1.42), (-.04, .1, 1.24), None, .003 + .035 * math.exp(-max(0, u) * 6) * (u > 0), t * 5)
    return f

# ---------- 1947 ----------
def bigoven(loc=(0, 1.0, 0)):
    """The first one: six feet of steel. Returns root, door."""
    g = empty(loc); m = mat('bov', '#c8d0d6', .28, .75, vary=.05); k = mat('dlr', '#22262c', .4, .5); box((.95, .8, 1.80), (0, .4, .92), m, parent=g, bevel=.03); [box((.97, .02, .012), (0, -.005, z), k, parent=g) for z in (.62, 1.42)]; box((.62, .03, .52), (0, -.02, 1.02), mat('bovd', '#dfe6ea', .25, .8), parent=g, bevel=.02); box((.44, .012, .34), (0, -.04, 1.04), mat('bovw', '#12181c', .1, coat=1), parent=g, bevel=.01); box((.03, .05, .34), (.27, -.06, 1.02), k, parent=g, bevel=.01); N = [dial(x, 1.60, g, .07) for x in (-.30, -.10)]; cyl(.04, .05, (.14, -.02, 1.60), mat('redb', '#e0281e', .3, coat=.6), parent=g, rot=(pi / 2, 0, 0)); cyl(.04, .05, (.30, -.02, 1.60), mat('grnb', '#3fae5a', .3, coat=.6), parent=g, rot=(pi / 2, 0, 0)); [box((.6, .02, .02), (0, -.01, .20 + .07 * i), k, parent=g) for i in range(5)]; [tube([(x, .55, 1.80), (x, .55, 2.3), (x * .6, .7, 2.9), (x * .6, .7, 4)], .05, mat('cop', '#d8824a', .25, .9), g) for x in (-.25, .25)]; return g
def showroom():
    sky('#cfd8e8', '#e8eef4', '#ffffff', .35); box((9, .1, 5), (0, 2.6, 2.4), mat('shw', '#2f6a8a', .8)); box((9, 8, .1), (0, -1, -.05), checker('shf2', '#f4f0e4', '#c8503a', 1.4)); [box((.5, .12, 5), (x, 2.5, 2.4), mat('shp', '#f4e4c0', .6), bevel=.03) for x in (-2.0, 2.0)]; area((-2.0, -2.6, 3.0), (0, 0, 1), 1.8, 150, '#fff0dc'); area((2.4, -1.8, 2.2), (0, 0, 1), 1.2, 45, '#dcebff')
def s_first():
    """1947: the first one goes on sale."""
    showroom(); g = bigoven(); R_ = mat('ribn', '#e0281e', .35, sheen=.3); rb = empty((0, .955, 1.0)); box((.98, .012, .10), (0, 0, 0), R_, parent=rb); box((.10, .012, 1.82), (0, -.004, -.08), R_, parent=rb); bw = empty((0, -.03, 0), rb); [ball((.13, .035, .075), (q * .12, 0, .03), R_, bw, (0, -q * .35, 0)) for q in (1, -1)]; ball(.045, (0, -.02, 0), R_, bw); [box((.06, .01, .24), (q * .07, 0, -.13), R_, (0, -q * .3, 0), bw) for q in (1, -1)]; tx = empty((0, 1.2, 2.5)); text('1947', .55, (0, 0, 0), mat('t47', '#ffd23a', .4, emit=1.2), parent=tx, depth=.04); P = [other(1, 'wow'), other(2, 'wow'), other(0, 'wow')]; p = percy(); cam = Cam(29)
    def f(t, D):
        k = ease((t - 1.5) / .3); rb.scale = (1 + .6 * k,) * 3; rb.location = (0, .955 - .8 * k, 1.0 + 1.2 * k - 3.4 * k * k); rb.hide_render = k > .98; [setattr(o, 'hide_render', k > .98) for o in rb.children_recursive]; u = ease((t - .15) / .25); tx.scale = (max(.001, u * (1 + .2 * math.sin(pi * u))),) * 3
        put(p, -.86, .55, pi + .15); arm(p, 0, 1.4, .75, .3); arm(p, 1, .2, .1, .3); blink_p(p, t, (.9, 2.6)); p['head'].rotation_euler = (0, .05 * math.sin(t * 4), 0)
        for i, (q, x, y) in enumerate(zip(P, (.95, 1.4, -1.45), (.3, .8, .1))): put(q, x, y, pi + (-.9, -.9, .9)[i], .05 * abs(math.sin(t * 7 + i)) * (t > 1.6)); v = ease((t - 1.7) / .2); [arm(q, j, .3 + 1.7 * v, -.1, .6 + .6 * v) for j in (0, 1)]; q['head'].rotation_euler = (-.12, 0, 0)
        e = ease(t / D); cam.put(lerp((.3, -4.2, 1.6), (-.05, -3.7, 1.65), e), (0, .8, 1.35), None, .004, t)
    return f
def s_tall():
    """Six feet tall."""
    showroom(); bigoven((.28, 1.0, 0)); rl = empty((-.38, .92, 0)); box((.13, .03, 1.86), (0, 0, .93), mat('rulr', '#ffd23a', .5), parent=rl, bevel=.004); ik = mat('ink', '#22242c', .6); [(box((.05 if i % 2 else .09, .008, .010), (.02 if i % 2 == 0 else .04, -.018, .152 * i + .02), ik, parent=rl)) for i in range(13)]; [text(str(i), .06, (-.035, -.02, .304 * i + .045), ik, parent=rl, depth=.002) for i in range(1, 7)]; p = teen('wow'); p2 = percy('wow'); put(p, 0, 0, 0, -20); cam = Cam(31)
    def f(t, D): k = ease(t / .5); rl.scale = (1, 1, max(.01, k)); put(p2, -.80, .45, pi + .5); arm(p2, 0, 2.5, .2, .1); arm(p2, 1, .2, .1, .3); p2['head'].rotation_euler = (-.18, 0, .25); blink_p(p2, t, (.9,)); cam.put(lerp((-.1, -3.0, .9), (-.1, -3.1, 1.7), ease(t / 1.1)), lerp((-.1, .8, .7), (-.1, .8, 1.30), ease(t / 1.1)), None, .004, t)
    return f
def s_weighs():
    """Seven hundred and fifty pounds on a scale."""
    showroom(); sc = empty((0, 1.0, 0)); box((1.3, 1.15, .14), (0, .38, .12), mat('scl', '#e0322e', .35, coat=.6), parent=sc, bevel=.03); g = bigoven((0, 1.0, .19)); d = empty((.0, .30, .0)); cyl(.34, .08, (0, .0, .44), mat('scl', '#e0322e', .35, coat=.6), parent=d, rot=(pi / 2, 0, 0)); cyl(.30, .02, (0, -.045, .44), mat('clf', '#fffdf4', .5, emit=.12), parent=d, rot=(pi / 2, 0, 0)); box((.12, .07, .2), (0, .02, .08), mat('scl', '#e0322e', .35, coat=.6), parent=d); ik = mat('ink', '#22242c', .6); [box((.012, .008, .05), (.25 * math.sin(a), -.058, .44 + .25 * math.cos(a)), ik, (0, a, 0), d) for a in np.arange(-2.2, 2.3, .44)]; text('750', .11, (0, -.06, .30), ik, parent=d, depth=.003); nd = empty((0, -.066, .44), d); box((.018, .008, .23), (0, 0, .09), mat('needr', '#e0281e', .5), parent=nd); M = [other(0, 'sad'), other(2, 'sad')]; cam = Cam(31)
    def f(t, D):
        k = ease((t - .25) / .25); z = .19 + .55 * (1 - k) ; g.location.z = z if t > .05 else z; sq = .03 * math.exp(-max(0, t - .5) * 5) * math.sin(t * 30) * (t > .5); sc.location.z = -.03 * k + sq; nd.rotation_euler.y = -2.2 + 4.1 * ease((t - .5) / .5) + .18 * math.sin(t * 16) * math.exp(-max(0, t - 1.0) * 2.5) * (t > .9)
        for i, (q, x) in enumerate(zip(M, (-.86, .86))): put(q, x, .75, pi + (1.1, -1.1)[i], 0); w = ease((t - 1.3) / .3); [arm(q, j, lerp(1.2, .15, w), .1, lerp(.4, .3, w)) for j in (0, 1)]; q['body'].rotation_euler.x = -.34 * w + .03 * math.sin(t * 9 + i) * w; q['head'].rotation_euler = (.2 * w, 0, (-.5, .5)[i] * 0); blink_p(q, t, (.8, 1.5, 2.2))
        e = ease(t / D); cam.put(lerp((.2, -3.4, 1.5), (0, -3.0, 1.35), e), (0, .8, 1.06), None, .004 + .02 * math.exp(-max(0, t - .5) * 6) * (t > .5), t * 4)
    return f
def s_costs():
    """Five thousand dollars."""
    showroom(); bigoven(); tg = empty((0, .80, 1.52)); tg.rotation_euler.y = .1; box((.98, .02, .42), (.0, 0, -.28), mat('tgc', '#fff4d8', .7), parent=tg, bevel=.03); tube([(0, 0, .12), (.02, 0, 0), (0, 0, -.10)], .008, mat('strg', '#ffffff', .6), tg); text('$5,000', .25, (0, -.018, -.28), mat('tgr', '#d0281e', .6), parent=tg, depth=.006); P = [other(1, 'wow'), other(2, 'wow')]; cam = Cam(32)
    def f(t, D): k = ease((t - .1) / .2); tg.scale = (max(.001, k * (1 + .2 * math.sin(pi * k))),) * 3; tg.rotation_euler.y = .10 + .22 * math.sin(t * 6) * math.exp(-t * 1.2); [(put(q, x, .35, pi + a), [arm(q, j, 2.1, -.12, 1.75) for j in (0, 1)], setattr(q['head'], 'rotation_euler', (0, .1 * math.sin(t * 3 + i), 0)), blink_p(q, t, (.7 + .3 * i, 1.5))) for i, (q, x, a) in enumerate(zip(P, (-.78, .80), (.3, -.3)))]; cam.put(lerp((.15, -2.9, 1.5), (0, -2.55, 1.45), ease(t / D)), (0, .6, 1.28), None, .004, t)
    return f
def s_micro():
    """It's the microwave."""
    kitchen_(); g, d, pl, l, tx = microwave((0, .92, .93), 1.45); b = bag(pl); b.scale = (1.15,) * 3; cam = Cam(36)
    def f(t, D): u = ease(t / .22); g.scale = (1.45 * (1 + .18 * math.sin(pi * u)), 1.45 * (1 + .18 * math.sin(pi * u)), 1.45 * lerp(1.6, 1, u)); l.data.energy = 12; pl.rotation_euler.z = t * 1.6; cam.put(lerp((.25, -1.6, 1.35), (.05, -1.15, 1.28), ease(t / D)), (0, .7, 1.14), None, .003, t)
    return f
def bill(parent=None):
    g = empty(parent=parent, name='bill'); box((.34, .004, .15), (0, 0, 0), mat('bil', '#8fbf8a', .8), parent=g); box((.31, .006, .12), (0, 0, 0), mat('bil2', '#dff0d4', .8), parent=g); cyl(.045, .009, (0, 0, 0), mat('bil', '#8fbf8a', .8), parent=g, rot=(pi / 2, 0, 0)); [text('$1', .045, (x, -.006, z), mat('bil3', '#2f6a3a', .7), parent=g, depth=.001) for x, z in ((-.12, .025), (.12, .025), (-.12, -.035), (.12, -.035))]; text('1', .06, (0, -.007, 0), mat('bil3', '#2f6a3a', .7), parent=g, depth=.001); return g
def s_bonus():
    """Hands out, waiting for a fortune."""
    labroom(); p = percy('happy'); ps = empty((.62, 2.20, 2.12)); box((.9, .03, 1.1), (0, 0, 0), mat('pfr', '#8a5a34', .5), parent=ps, bevel=.02); box((.78, .035, .98), (0, 0, 0), mat('ppr', '#fff8e6', .8), parent=ps); text('PATENT', .15, (0, -.022, .33), mat('ink', '#22242c', .6), parent=ps, depth=.003); [box((.5, .006, .014), (0, -.02, .15 - .08 * i), mat('gln', '#a8a8a8', .8), parent=ps) for i in range(4)]; cyl(.08, .012, (.2, -.022, -.33), mat('gold', '#ffc22e', .3, .8), parent=ps, rot=(pi / 2, 0, 0)); cam = Cam(33)
    def f(t, D): k = ease((t - .5) / .35); put(p, 0, .25, pi, .02 * abs(math.sin(t * 8))); [arm(p, j, 1.0 * k + .1, -.10 * k, .75 * k + .2) for j in (0, 1)]; p['head'].rotation_euler = (-.05 - .1 * k, .06 * math.sin(t * 5), .1 * math.sin(t * 2)); blink_p(p, t, (.7, 1.7)); cam.put(lerp((.1, -2.5, 1.5), (0, -2.1, 1.45), ease(t / D)), (0, .2, 1.3), None, .004, t)
    return f
def s_two():
    """Two dollars."""
    labroom(); p = percy('sad'); B = [bill(), bill()]; cam = Cam(34)
    def f(t, D): put(p, 0, .25, pi); [arm(p, j, 1.1, -.10, .55) for j in (0, 1)]; p['head'].rotation_euler = (.16, 0, 0); blink_p(p, t, (.62, .78)); [(setattr(b, 'location', (x + .05 * math.sin(t * 7 + i), -.26, lerp(1.95, 1.10 + .02 * i, ease((t - .12 * i) / .45)))), setattr(b, 'rotation_euler', (-.25, .25 * math.sin(t * 8 + i) * (1 - ease((t - .3) / .3)) + (.14, -.12)[i], 0))) for i, (b, x) in enumerate(zip(B, (-.15, .17)))]; cam.put((0, -1.95, 1.42), (0, .1, 1.28), None, .003, t)
    return f
def s_weird():
    """Something weird happens. Ask why."""
    kitchen_(); g, d, pl, l, tx = microwave((.38, .98, .93), 1.25); b = bag(pl); b.scale = (1.1,) * 3; p = teen('wow'); q = text('WHY?', .34, (0, 0, 0), mat('qm', '#ffd23a', .4, emit=1.1), depth=.03); R = random.Random(3); C_ = [Copies(popc(s)) for s in range(3)]; I = [(C_[i % 3].add((0, 0, -9), 0, 1.3), i / 16, R.uniform(-.25, .25), R.uniform(0, 6)) for i in range(16)]; cam = Cam(33)
    def f(t, D): l.data.energy = 9; pl.rotation_euler.z = t * 1.4; [(setattr(e, 'location', (.20 + x + .1 * math.sin(t * 2 + r), .45, 1.15 + .7 * ((t * .45 + a) % 1))), setattr(e, 'rotation_euler', (t * 2 + r, t * 3, 0)), setattr(e, 'scale', (1.5 * math.sin(pi * ((t * .45 + a) % 1)) + .001,) * 3)) for e, a, x, r in I]; put(p, -.30, .05, pi - .25); u = ease((t - 1.3) / .3); arm(p, 0, 2.05 * u + .15, -.08, 1.8 * u + .2); arm(p, 1, .7 * u + .1, .1, 1.7 * u + .2, .6 * u); p['head'].rotation_euler = (-.10, -.14 * u, -.35 + .3 * u); blink_p(p, t, (.8, 1.7)); k = ease((t - 2.05) / .18); q.location = (0, -.2, 1.78); q.scale = (max(.001, k * (1 + .3 * math.sin(pi * k))),) * 3; cam.put(lerp((.15, -2.6, 1.35), (0, -2.35, 1.35), ease(t / D)), (.02, .3, 1.20), None, .004, t)
    return f
def s_cta():
    """Less time than popcorn."""
    kitchen_(); g, d, pl, l, tx = microwave((0, .92, .93), 1.45); b = bag(pl); R = random.Random(9); C_ = [Copies(popc(s)) for s in range(3)]; I = [(C_[i % 3].add((0, 0, -9), 0, R.uniform(1.2, 1.9)), 2.9 + 1.3 * R.random(), R.uniform(-.7, .7), R.uniform(-1.5, -.4), R.uniform(1.2, 3.2), R.uniform(0, 6)) for i in range(150)]; cam = Cam(36)
    def f(t, D):
        n = max(0, 30 - int(t * 10)); tx.data.body = f'0:{n:02d}'; l.data.energy = 12; pl.rotation_euler.z = t * 1.3 * (t < 2.85) + 3.7 * (t >= 2.85); k = min(1, t / 2.8); b.scale = (1.0 + .18 * k + .02 * math.sin(t * 40) * (t < 2.9), 1.0 + .35 * k, .95 + .30 * k + .03 * abs(math.sin(t * 23))); o = ease((t - 2.85) / .2); d.rotation_euler.z = -2.0 * o; g.location.x = .004 * math.sin(t * 60) * (t < 2.85)
        for e, t0, vx, vy, vz, r in I: u = t - t0; z = 1.18 + vz * u - 4.9 * u * u; e.location = (-.10 + vx * u, .70 + vy * u, z if (.55 < .70 + vy * u and z > .95) or .70 + vy * u < .78 else max(.95, z)) if u > 0 else (0, 0, -9); e.rotation_euler = (r + 9 * u, r, 0)
        cam.put(lerp((.15, -1.15, 1.30), (.0, -1.45, 1.35), ease(t / D)), (0, .7, 1.14), None, .003 + .008 * o, t * 2)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
