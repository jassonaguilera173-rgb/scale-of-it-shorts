"""Episode: She Mailed Her Snowman to the South Pole.  Usage: python snowman.py SHOT OUT_DIR [first] [last] [step] [--draft]
Gus the snowman faces -Y at yaw 0. People face +Y at yaw 0. No penguins: none live at the South Pole itself."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
FPS = 24
SHOTS = {'pole': 3.4, 'step': 3.35, 'yard': 2.95, 'melt': 1.45, 'freezer': 2.4, 'mom': 1.75, 'globe': 3.9, 'flat': 4.15, 'sunbath': 4.35, 'mail': 1.2, 'truck': .6, 'ship': .6, 'plane': .8, 'short': 1.85, 'write': 1.35, 'never': 1.35, 'face': 1.1, 'off': 2.5, 'carrot': 1.55, 'hi': 2.6, 'keep': 1.2, 'cta': 3.4}
FAST = {'truck', 'ship', 'plane', 'step'}
PSKY = ('#2f74d0', '#9cc8f2', '#f2f8ff')
KID = dict(skin='#b87a52', hair='#1c120e', shirt='#ffc22e', pants='#3a5a9a', shoes='#e0407a', style='long', scale=.66, head=1.45)
BIG = dict(skin='#b87a52', hair='#1c120e', shirt='#e0382e', pants='#22304a', shoes='#3a3f4a', style='long', scale=.98, head=1.30)
MOM = dict(skin='#b87a52', hair='#1c120e', shirt='#4fb0a8', pants='#4a4a60', shoes='#d8c8b0', style='bun', scale=.98, head=1.28)
def put(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw; return p
def beanie(h, col='#ffc22e', pom='#ffffff', z=.235, r=.178):
    g = empty((0, -.015, z), h, 'beanie'); m = mat('knit' + col, col, .95, sheen=.7, bump=1, bump_scale=70); lathe([(0, .17), (.07, .162), (.135, .12), (r, .03), (r + .008, 0)], m, parent=g, seg=48); _torus(r + .002, .026, (0, 0, .005), mat('knitb' + pom, pom, .95, sheen=.7, bump=1, bump_scale=70), g); ball(.05, (0, 0, .19), mat('pom', pom, 1, bump=1, bump_scale=60), g); return g
def hat_(p, col='#3f8fe0'): b = beanie(p['head'], col, z=.240); b.scale = (1.09, 1.20, 1.06); b.location.y = .0; return b
def kid(face='happy', coat=True): p = person(face=face, **KID); lids(p); stand(p); coat and hat_(p); return p
def big(face='happy'):
    """Nora grown up: red parka with a furry hood, and the same blue hat."""
    p = person(face=face, **BIG); lids(p); stand(p); hat_(p); b = blob([((0, 0, .05), (.20, .15, .16)), ((0, 0, .22), (.20, .15, .2)), ((0, 0, .38), (.215, .15, .16)), ((0, -.10, .52), (.17, .10, .10))], .014, 5, 'parka'); b.data.materials.append(p['shirt']); b.parent = p['body']; fm = mat('furh', '#e8d8b8', 1, bump=1, bump_scale=50, sheen=.8); [ball(.045, (.165 * math.cos(a), -.01 - .07 * abs(math.sin(a)) * (math.sin(a) < 0) + .09 * (math.sin(a) > 0) * math.sin(a), .535 + .02 * math.cos(a * 5)), fm, p['body'], seg=14) for a in np.arange(0, 6.28, .33)]; box((.012, .012, .42), (0, .155, .24), mat('zip', '#ffd23a', .4), parent=p['body']); gl = mat('mitt', '#22304a', .9, sheen=.5); [ball((.055, .06, .07), (0, .008, -.27), gl, e) for e in p['elbows']]; return p
def snowmat(): return mat('snowb', '#f6faff', .75, sss=.35, bump=.7, bump_scale=9)
def carrot(L=.24, r=.030, col='#ff8a1e'): g = empty(name='carrot'); lathe([(0, 0), (r, .012), (r * .9, L * .3), (r * .6, L * .65), (r * .25, L * .93), (0, L)], mat('car' + col, col, .5, bump=.5, bump_scale=30, vary=.1), parent=g, seg=28).rotation_euler = (pi / 2, 0, 0); return g
def gus(nose=1.0, hat=True, happy=True):
    """Snowman, 1.35 tall. Returns root, head, nose, arms, scarf tail."""
    g = empty(name='gus'); s = snowmat(); k = mat('coal', '#15161a', .6, bump=.6, bump_scale=40); body = empty(parent=g)
    for z, r in ((.30, .36), (.76, .27)): b = blob([((0, 0, z), (r, r, r * .92)), ((r * .3, -r * .3, z + .02), (r * .78, r * .78, r * .8)), ((-r * .3, r * .2, z - .03), (r * .8, r * .8, r * .8))], .03, 6, 'sb'); b.data.materials.append(s); b.parent = body
    h = empty((0, 0, 1.10), body, 'ghead'); ball((.205, .20, .195), (0, 0, 0), s, h); [ball((.033, .020, .039), (q * .074, -.180, .032), k, h, (0, 0, q * .35)) for q in (1, -1)]; [ball((.009, .006, .012), (q * .074 + .009, -.199, .046), mat('spark', '#ffffff', .2, emit=1.2), h) for q in (1, -1)]; [ball(.0135, (.105 * math.sin(a), -.185 + .03 * abs(math.sin(a)), -.055 - (.045 * math.cos(a) - .03) * (1 if happy else -1)), k, h, seg=12) for a in np.linspace(-1.1, 1.1, 7)]; [ball((.030, .01, .018), (q * .125, -.155, -.025), mat('gch', '#f2a0a8', .8), h, (0, 0, q * .6)) for q in (1, -1)]
    n = empty((0, -.19, .0), h); c = carrot(.24 * nose, .030 * (.6 + .4 * nose)); c.parent = n; [ball(.024, (0, -.262 - .005 * i, .86 - .13 * i), k, body, seg=14) for i in range(3)]
    if hat: beanie(h, '#3f8fe0', '#ffffff', .112, .176).rotation_euler = (-.16, 0, 0)
    sc = mat('scarf', '#e0322e', .95, sheen=.6, bump=.8, bump_scale=60); _torus(.165, .045, (0, 0, .935), sc, body); tl = empty((.10, -.17, .93), body); box((.085, .025, .34), (0, 0, -.17), sc, parent=tl, bevel=.01); [box((.018, .018, .05), (-.03 + i * .02, 0, -.36), sc, parent=tl) for i in range(4)]; wd = mat('stick', '#5a3a22', .9, bump=.9, bump_scale=30); A = []
    for q in (1, -1): a = empty((q * .24, 0, .84), body); tube([(0, 0, 0), (q * .17, -.02, .05), (q * .36, -.04, .16)], .014, wd, a, [1.2, 1, .7]); [tube([(q * .33, -.04, .145), (q * (.40 + .03 * j), -.04 - .01 * j, .15 + .05 * j)], .008, wd, a, [1, .6]) for j in (0, 1, 2)]; A.append(a)
    return dict(root=g, body=body, head=h, nose=n, arms=A, tail=tl)
def flakes(n=90, seed=3, span=(3, -2, 8), size=(.006, .016)): m = mat('flake', '#ffffff', .6, emit=.6); R = random.Random(seed); return [(ball(R.uniform(*size), (0, 0, 0), m, seg=6), R.uniform(-span[0], span[0]), R.uniform(span[1], span[2]), R.random(), R.uniform(.6, 1.3)) for _ in range(n)]
def fall(F, t, H=4, wx=.3, v=.16): [setattr(o, 'location', ((x + wx * t * k + .15 * math.sin(t * 1.3 + q * 9) + 3) % 6 - 3, y, H * (1 - (t * v * k + q) % 1))) for o, x, y, q, k in F]

# ---------- the South Pole ----------
def station(loc, yaw=0):
    g = empty(loc); g.rotation_euler.z = yaw; w = mat('stw', '#5f7f98', .6, .2, vary=.08); d = mat('std', '#2f4458', .6); gl = mat('stg', '#ffe2a0', .2, emit=1.6); [box((9, 3.4, 2.2), (x, 0, 3.0), w, parent=g, bevel=.12) for x in (-5.2, 5.2)]; box((3, 2.6, 1.7), (0, 0, 2.9), d, parent=g, bevel=.1); [cyl(.16, 2.0, (x, y, 1.0), d, parent=g) for x in (-8.8, -5.2, -1.6, 1.6, 5.2, 8.8) for y in (-1.2, 1.2)]; [box((.8, .06, .55), (x + o, -1.72, 3.35), gl, parent=g, bevel=.03) for x in (-5.2, 5.2) for o in (-3.2, -1.6, 0, 1.6, 3.2)]; [box((9.2, .05, .12), (x, -1.73, 2.5), mat('str', '#e0382e', .5), parent=g) for x in (-5.2, 5.2)]; ball((1.1, 1.1, 1.0), (6.4, 0, 4.3), mat('dome', '#f2f4f8', .5), g); box((1.6, 1.4, .10), (0, -2.2, 2.0), d, parent=g); [box((1.4, .35, .08), (0, -3.0 - i * .35, 1.8 - i * .26), d, parent=g) for i in range(7)]; cyl(.05, 2.4, (-6, 0, 5.2), d, parent=g); return g
def polemark(loc):
    """Striped pole with a mirror ball and a ring of plain coloured flags."""
    g = empty(loc); r, w = mat('pr', '#e0322e', .4, coat=.5), mat('pw', '#ffffff', .4, coat=.5); [cyl(.055, .13, (0, 0, .065 + i * .13), (r, w)[i % 2], parent=g) for i in range(8)]; ball(.14, (0, 0, 1.16), mat('mirror', '#f4f8ff', .03, 1), g); return g
def pflags(loc, n=9, R_=3.2):
    F = []; c = ('#e0322e', '#2f7fe0', '#ffc22e', '#3fb56a', '#ff8a2a', '#8a5fd0')
    for i in range(n): a = lerp(.25, pi - .25, i / (n - 1)); g = empty((loc[0] + R_ * math.cos(a), loc[1] + R_ * .8 * math.sin(a), loc[2])); cyl(.018, 1.9, (0, 0, .95), mat('fpole', '#d8dde4', .4, .7), parent=g); f = empty((0, 0, 1.68), g); m = mat('flag%d' % (i % 6), c[i % 6], .8, sheen=.3); m2 = mat('pw', '#ffffff', .4); P = [box((.13, .01, .34), (.07 + .125 * j, 0, 0), (m, m2)[j == 2], parent=f) for j in range(4)]; F.append((P, i))
    def wave(t): [(setattr(b.location, 'y', .035 * (j + 1) * math.sin(t * 9 - j * 1.1 + i)), setattr(b.rotation_euler, 'z', .25 * math.cos(t * 9 - j * 1.1 + i))) for P, i in F for j, b in enumerate(P)]
    return wave
def antarctica(st=True, warm=False):
    sky(*PSKY, 1.0); sun((1.12, 0, .75), 4.2, '#fff0d4', .015); sun((1.0, 0, -.9), 1.0, '#9cc4ff', .3); surface(lambda x, y: .09 * noise.noise(Vector((x * .35, y * 1.3, 0))) + .03 * noise.noise(Vector((x * 1.4, y * 4, 3))) + .0, [x * .55 - 22 for x in range(81)], [y * .5 - 6 for y in range(110)], mat('psnow', '#eaf2fc', .6, sss=.2, bump=.5, bump_scale=5, coat=.15)); box((900, 900, .1), (0, 440, -.16), mat('pfar', '#e2edfa', .8)); return station((1.5, 30, 0), .08) if st else None
def dust(n=60, seed=6): return flakes(n, seed, (3, -2.0, 7), (.004, .010))
def skiplane(loc=(0, 0, 0), yaw=0, scale=1.0):
    """Red and white polar plane on skis, nose towards -X. Returns root, propellers, door."""
    g = empty(loc); g.rotation_euler.z = yaw; g.scale = (scale,) * 3; w, r, k = mat('plw', '#f4f6fa', .3, coat=.6), mat('plr', '#e0382e', .3, coat=.6), mat('plk', '#23303e', .1, coat=1); f = blob([((-3.4, 0, 1.75), (.9, .62, .62)), ((-2, 0, 1.9), (1.7, .82, .85)), ((0, 0, 1.9), (2.2, .82, .85)), ((2, 0, 2.0), (1.8, .72, .74)), ((3.9, 0, 2.3), (1.6, .36, .36))], .08, 6, 'fus'); f.data.materials.append(w); f.parent = g; b = blob([((-2, 0, 1.66), (1.75, .84, .60)), ((0, 0, 1.66), (2.25, .84, .60)), ((2, 0, 1.82), (1.8, .74, .55))], .08, 5, 'belly'); b.data.materials.append(r); b.parent = g
    box((1.3, 10.5, .16), (-.7, 0, 2.85), w, parent=g, bevel=.06); box((.9, 3.6, .12), (4.9, 0, 2.5), r, parent=g, bevel=.05); box((1.1, .12, 1.7), (4.9, 0, 3.2), r, (0, .25, 0), g, .05); box((.5, 1.25, .36), (-3.15, 0, 2.28), k, (0, -.35, 0), g, .1); [ball((.16, .05, .18), (x, s * .80, 2.15), k, g) for x in (-1.9, -1.2, -.5, .9, 1.6) for s in (1, -1)]; P = []
    for s in (1, -1): cyl(.30, 1.5, (-1.2, s * 2.3, 2.62), r, .22, g, (0, pi / 2, 0)); q = empty((-2.02, s * 2.3, 2.62), g); [box((.04, .12, 1.7), (0, 0, 0), mat('prop', '#2a2f38', .4), (a, 0, 0), q, .02) for a in (0, pi / 2)]; ball(.13, (-.02, 0, 0), w, q); P.append(q)
    [(box((1.9, .32, .07), (x, y, .10), r, parent=g, bevel=.03), cyl(.05, 1.0, (x, y, .6), k, parent=g)) for x, y in ((-3, 0), (.3, .8), (.3, -.8))]; d = box((.62, .05, 1.15), (.2, -.82, 1.72), k, parent=g, bevel=.03); [box((.55, .26, .05), (.2, -1.0 - i * .26, 1.05 - i * .30), mat('plst', '#c8ccd4', .4, .6), parent=g) for i in range(4)]; return g, P, d
def s_pole():
    """Gus alone at the bottom of the world."""
    antarctica(); G = gus(); G['root'].rotation_euler.z = .12; polemark((.95, .9, 0)); wv = pflags((.2, 2.0, 0)); F = dust(); cam = Cam(26)
    def f(t, D):
        wv(t); fall(F, t, 3, 1.6, .05); G['tail'].rotation_euler = (-.25 - .2 * math.sin(t * 7), .5 + .25 * math.sin(t * 6), .3); G['head'].rotation_euler = (0, .04 * math.sin(t * 1.5), .10 * math.sin(t * .9)); e = ease(t / 3.0); cam.put(lerp((-.30, -1.45, 1.22), (-.45, -4.9, 1.55), e), lerp((0, 0, 1.10), (.15, 2, 1.55), e), None, .006, t)
    return f
def s_step():
    """A plane has landed behind him and someone climbs down."""
    antarctica(False); G = gus(); G['root'].rotation_euler.z = .25; G['root'].location = (-.60, 0, 0); pl, P, d = skiplane((2.3, 9.0, 0), .0, 1.0); p = big(); F = dust(90); polemark((-1.5, 1.2, 0)); st = station((-14, 42, 0), .2); cam = Cam(33, 5.6)
    def f(t, D):
        fall(F, t, 3, 2.4, .05); [setattr(q.rotation_euler, 'x', t * (14 - 3.2 * t)) for q in P]; k = ease((t - .2) / 1.0); w = max(0, t - 1.2); z = lerp(1.14, .05, k); put(p, lerp(2.5, 1.35, min(1, w / 2.2)), lerp(8.0, 6.9, k) - 1.15 * w, pi + .35 * (w > 0), z)
        if w > 0: p['root'].location.z += walk(p, t, 1.9, .5)
        else: stand(p)
        G['tail'].rotation_euler = (-.3, .5 + .3 * math.sin(t * 7), .3); G['head'].rotation_euler = (0, 0, .5 * ease((t - 1.3) / .7)); e = ease(t / D); cam.put(lerp((-.1, -3.3, 1.35), (.05, -2.9, 1.3), e), (.15, 3, 1.28), lerp((-.6, -.2, 1.1), (1.3, 6, 1.1), ease((t - .3) / .6)), .006, t)
    return f

# ---------- home ----------
def yardset():
    """Back garden in a thaw: patches of snow on green grass."""
    sky(*DAY, .95); sun((.75, 0, .6), 5, '#fff0cc', .01); sun((.9, 0, -.9), 1.0, '#dce8ff', .2); surface(lambda x, y: .03 * noise.noise(Vector((x, y, 0))), [x * .4 - 10 for x in range(51)], [y * .4 - 4 for y in range(50)], mat('ygr', '#6fbf3e', .95, bump=1, bump_scale=4, vary=.35)); s = snowmat(); R = random.Random(4); [blob([((R.uniform(-.3, .3), R.uniform(-.2, .2), 0), (R.uniform(.25, .5), R.uniform(.2, .4), .07)) for _ in range(4)], .03, 4, 'patch').__setattr__('location', (x, y, 0)) for x, y in ((-1.6, 1.5), (1.5, 2.4), (-.9, 4), (2.6, 4.6), (-2.8, 3.4), (.5, 5.5))]; [o.data.materials.append(s) for o in bpy.data.objects if o.name.startswith('patch')]
    g = empty(); house((-3.5, 13, 0), '#f2c98a', '#5a6a80', g, seed=2); house((6.5, 15, 0), '#a8cfd6', '#6b4a38', g, seed=5); [tree((x, y, 0), h, g, i, '#5aa33a') for i, (x, y, h) in enumerate(((3.0, 9, 5), (-8.5, 11, 6)))]; fw = mat('fence', '#f8f4ea', .6); [box((.13, .03, .85), (-7 + i * .22, 7.4, .42), fw, bevel=.01) for i in range(66)]; [box((15, .03, .09), (0, 7.43, z), fw) for z in (.3, .62)]
def puddle(r=.6): m = mat('puddle', '#9cc4dc', .03, coat=1); o = lathe([(0, .012), (r * .8, .010), (r, 0)], m, seg=64); [setattr(v, 'co', Vector((v.co.x * (1 + .12 * math.sin(3 * math.atan2(v.co.y, v.co.x)) + .07 * math.sin(7 * math.atan2(v.co.y, v.co.x))), v.co.y * (1 + .1 * math.sin(4 * math.atan2(v.co.y, v.co.x))), v.co.z + .012))) for v in o.data.vertices]; return o
def drips(n=16, seed=3): m = mat('drip', '#bfe4fa', .05, coat=1, emit=.25); R = random.Random(seed); return [(ball((.011, .011, .017), (0, 0, -9), m, seg=10), R.uniform(0, 6.28), R.choice(((.20, 1.0), (.27, .70), (.36, .26))), R.random()) for _ in range(n)]
def dripgo(D_, t, x=0, y=0, s=1):
    for o, a, (r, z), q in D_: u = (t * .9 + q) % 1; h = z * s - 2.2 * max(0, u - .35) ** 2 - .06 * u; o.location = (x + r * math.cos(a), y - abs(r * math.sin(a)) - .01, h) if h > .02 else (0, 0, -9)
def s_yard():
    """Twenty years ago: a girl, a hot sun and a very wet snowman."""
    yardset(); G = gus(happy=False); G['root'].location = (.38, 0, 0); p = kid('sad'); D_ = drips(20); pd = puddle(.55); pd.location = (.38, -.05, 0); cam = Cam(29)
    def f(t, D):
        k = t / D; G['body'].scale = (1.02 + .04 * k, 1.02 + .04 * k, 1 - .07 * k); G['body'].rotation_euler = (.05, .06 + .03 * k, 0); [setattr(a, 'rotation_euler', (0, (1, -1)[i] * (.45 + .15 * k), 0)) for i, a in enumerate(G['arms'])]; dripgo(D_, t, .38); pd.scale = (1 + .2 * k,) * 2 + (1,); u = .12 * math.sin(t * 9); put(p, -.42, .02, -pi / 2 - .35 + pi * 0 - .0); arm(p, 0, 1.5 + u, .1, .5); arm(p, 1, 1.35 - u, .1, .6); p['head'].rotation_euler = (-.05, .08 * math.sin(t * 3), -.55); blink_p(p, t, (.9, 2.1)); e = ease(t / D); cam.put(lerp((.1, -3.3, 1.1), (.05, -2.75, 1.05), e), (0, .5, .98), None, .005, t)
    return f
def s_melt():
    """Close on his face: the carrot droops, drops fall."""
    yardset(); G = gus(happy=False); D_ = drips(26, 5); cam = Cam(40, 7)
    def f(t, D): k = ease(t / D); G['nose'].rotation_euler = (.75 * k, 0, 0); G['head'].rotation_euler = (.06 * k, .10 * k, 0); G['head'].scale = (1 + .03 * k, 1, 1 - .05 * k); dripgo(D_, t * 1.2); [setattr(o.location, 'z', o.location.z) for o, *_ in D_]; cam.put(lerp((.35, -1.35, 1.12), (.22, -1.15, 1.10), k), (0, 0, 1.07), (0, -.2, 1.1), .003, t)
    return f
def kitchen3():
    sky('#cfe0f0', '#e8eef4', '#ffffff', .45); W = mat('kwall', '#ffd98a', .9); box((7, .1, 3.4), (0, 1.3, 1.7), W); m = checker('kfl', '#f4f4f0', '#5fb0c8', 2.2); box((7, 6, .1), (0, -1, -.05), m); cb = mat('cab', '#f2f4f0', .4, coat=.3); tp = mat('ctop', '#8a5a34', .4, coat=.3, vary=.1); [box((.72, .6, .84), (x, .95, .42), cb, bevel=.015) for x in (1.05, 1.80, -1.45, -2.2)]; [box((1.5, .66, .05), (x, .93, .87), tp, bevel=.01) for x in (1.42, -1.83)]; [box((.72, .35, .62), (x, 1.08, 1.85), cb, bevel=.015) for x in (1.05, 1.80, -1.45, -2.2)]; [box((.12, .02, .02), (x, .63, .72), mat('hndl', '#c8a050', .3, .9)) for x in (1.05, 1.80, -1.45, -2.2)]; area((-1.6, -2.6, 2.9), (0, 0, 1), 1.6, 130, '#fff2dc'); area((2.2, -2.2, 1.8), (0, .5, 1), 1.0, 30, '#dcebff')
def fridge(loc=(0, .55, 0)):
    """Big freezer with one door hinged on the right. Returns root, door pivot."""
    g = empty(loc); w = mat('frw', '#e8404a', .25, coat=.8); wi = mat('fri', '#f4faff', .35, emit=.25); [box(s, l, w, parent=g, bevel=.02) for s, l in (((.05, .7, 1.86), (-.47, 0, .95)), ((.05, .7, 1.86), (.47, 0, .95)), ((.99, .7, .05), (0, 0, 1.88)), ((.99, .7, .06), (0, 0, .03)), ((.99, .04, 1.86), (0, .33, .95)))]; box((.90, .02, 1.78), (0, .30, .95), wi, parent=g); [box((.02, .6, 1.78), (x, 0, .95), wi, parent=g) for x in (-.44, .44)]; d = empty((.49, -.36, 0), g); box((.98, .07, 1.84), (-.49, 0, .95), w, parent=d, bevel=.03); box((.03, .05, .5), (-.90, -.07, 1.05), mat('hndl2', '#e8ecf0', .2, .9), parent=d, bevel=.01); mg = [('#ffc22e', -.3, 1.4), ('#3fb56a', -.55, 1.55), ('#3f8fe0', -.42, 1.2)]; [cyl(.03, .015, (x, -.042, z), mat('mag' + c, c, .4), parent=d, rot=(pi / 2, 0, 0)) for c, x, z in mg]; box((.16, .004, .2), (-.42, -.038, 1.38), mat('paper', '#ffffff', .8), parent=d); pt((0, -.05, 1.75), 9, '#bfe4ff', .15, g); return g, d
def mist(n=14, seed=4): m = soft('#eaf6ff', .16, .5); R = random.Random(seed); return [(ball(R.uniform(.10, .2), (0, 0, -9), m, seg=18), R.uniform(-.4, .4), R.random(), R.uniform(.2, 1.3)) for _ in range(n)]
def mistgo(M, t, y=.1, k=1): [(setattr(o, 'location', (x * (1 + .5 * u), y - .8 * u, z * (1 - .8 * u) + .06)), setattr(o, 'scale', (max(.001, k * math.sin(pi * u) * 1.4),) * 3)) for o, x, q, z in M for u in [(t * .55 + q) % 1]]
def peas(loc, c='#3fb56a', s='PEAS', rot=0, parent=None): g = empty(loc, parent); g.rotation_euler.z = rot; box((.22, .09, .15), (0, 0, .075), mat('pk' + c, c, .5, coat=.3), parent=g, bevel=.02); text(s, .055, (0, -.047, .08), mat('pw', '#ffffff', .4), parent=g, depth=.001); return g
def s_freezer():
    """Gus, shoved in with the frozen peas; the door swings shut."""
    kitchen3(); g, d = fridge(); G = gus(); G['root'].parent = g; G['root'].location = (0, .02, .07); G['root'].scale = (1.02, .78, 1.10); [setattr(a, 'rotation_euler', (0, (-1, 1)[i] * .95, 0)) for i, a in enumerate(G['arms'])]; peas((-.28, -.16, .07), parent=g); peas((.27, -.18, .07), '#ff8a2a', 'FRIES', parent=g); p = kid('happy'); M = mist(); cam = Cam(28)
    def f(t, D):
        mistgo(M, t, .15); k = ease((t - 1.35) / .55); d.rotation_euler.z = lerp(1.85, .12, k); x = lerp(-.52, -.60, k); put(p, x, -.42, -.55 - .2 * k); push = ease(t / .6); [arm(p, j, 1.45 - .25 * (1 - push), .0, .25 + .2 * (1 - push)) for j in (0, 1)]; G['body'].rotation_euler.y = .05 * math.sin(t * 12) * (1 - push); G['head'].rotation_euler = (0, .08, -.3); 
        if t > 1.35: arm(p, 0, 1.4, .1, .2); arm(p, 1, .2, .1, .2)
        p['head'].rotation_euler = (-.08, 0, -.2); blink_p(p, t, (1.2,)); e = ease(t / D); cam.put(lerp((-.15, -3.0, 1.18), (.0, -2.75, 1.15), e), (0, .2, 1.0), None, .004, t)
    return f
def s_mom():
    """Mom opens the freezer. Mom closes her eyes."""
    kitchen3(); g, d = fridge(); G = gus(); G['root'].parent = g; G['root'].location = (0, .02, .07); G['root'].scale = (1.02, .78, 1.10); [setattr(a, 'rotation_euler', (0, (-1, 1)[i] * .95, 0)) for i, a in enumerate(G['arms'])]; pz = peas((.0, .0, 1.34), parent=g); peas((.27, -.18, .07), '#ff8a2a', 'FRIES', parent=g); m = person(face='wow', **MOM); lids(m); stand(m); k_ = kid('happy', False); M = mist(); cam = Cam(28)
    def f(t, D):
        mistgo(M, t, .15); d.rotation_euler.z = lerp(.1, 1.9, ease(t / .35)); put(m, -.74, -.30, lerp(-.9, -pi + .25, ease((t - .75) / .3))); arm(m, 0, lerp(1.3, .5, ease((t - .3) / .3)), .55, lerp(.2, 1.7, ease((t - .3) / .3)), .7); arm(m, 1, .5, .55, 1.7, .7); m['head'].rotation_euler = (.05, 0, .1 * math.sin(t * 8) * (t > .8)); blink_p(m, t, (.5, 1.25, 1.4)); put(k_, .62, -.62, pi - .5); h = ease((t - .8) / .25); [arm(k_, j, .5 * h, .5 * h + .08, 1.5 * h + .15, -.5 * h) for j in (0, 1)]; G['head'].rotation_euler = (0, 0, .25 * math.sin(t * 2.5)); blink_p(k_, t, (1.0,)); cam.put(lerp((.05, -3.15, 1.25), (.0, -2.95, 1.2), ease(t / D)), (0, .2, 1.02), None, .004, t)
    return f
def room():
    sky('#20305a', '#3a4a78', '#5a6a98', .4); box((6, .1, 3.4), (0, 1.5, 1.7), mat('nw', '#8f86d8', .9)); box((6, 6, .1), (0, 0, -.05), mat('nf', '#c89a68', .5, vary=.1, bump=.15, bump_scale=5)); wt = mat('bdt', '#ffffff', .5); box((1.05, .06, 1.15), (.75, 1.44, 1.95), wt, bevel=.01); wp = box((.93, .07, 1.03), (.75, 1.435, 1.95), mat('nsky', '#1a2a5c', .2, coat=.5, emit=.3)); [box(s, l, wt) for s, l in (((.04, .08, 1.05), (.75, 1.43, 1.95)), ((.95, .08, .04), (.75, 1.43, 1.95)))]; box((1.5, .75, .05), (0, .15, .60), mat('dk', '#e8b878', .4, coat=.3), bevel=.015); [box((.06, .06, .6), (x, y, .3), mat('dk', '#e8b878', .4)) for x in (-.7, .7) for y in (-.16, .46)]; l = empty((-.58, .30, .63)); cyl(.07, .02, (0, 0, .01), mat('lb', '#e0407a', .4), parent=l); cyl(.010, .34, (0, 0, .18), mat('lb', '#e0407a', .4), parent=l); cyl(.12, .12, (0, 0, .40), mat('shade', '#ffe2a0', .6, emit=2.2), .07, l); pt((-.5, -.1, 1.25), 24, '#ffd08a', .12); area((1.2, -2.2, 2.3), (0, 0, .9), 1.2, 42, '#ffe8d0'); return l
def s_globe():
    """She spins the globe, then finds the very bottom."""
    room(); g, o = globe(.30, .3, .6, 0); ho = empty((.10, .05, 1.08)); g.parent = ho; br = mat('gbr', '#d8a83a', .25, .95); cyl(.13, .03, (.10, .05, .64), br); cyl(.018, .16, (.10, .05, .71), br); ring = _torus(.345, .012, (.10, .05, 1.08), br, None, (pi / 2, 0, 0)); p = kid('wow', False); pin = empty((0, 0, 0)); ball(.022, (0, -.06, 0), mat('pinr', '#ff3a3a', .2, coat=.8, emit=.5), pin); cyl(.004, .06, (0, -.03, 0), mat('needle', '#d8dde2', .2, 1), parent=pin, rot=(pi / 2, 0, 0)); cam = Cam(34, 7); from mathutils import Quaternion; q1 = Quaternion((1, 0, 0), math.radians(-78)) @ Quaternion((0, 0, 1), .4)
    def f(t, D):
        k = ease((t - 1.5) / .9); g.rotation_mode = 'QUATERNION'; q0 = Quaternion((0, 1, 0), .3) @ Quaternion((0, 0, 1), 7.5 * (1 - math.exp(-t * 1.1)) + .6); g.rotation_quaternion = q0.slerp(q1, k); put(p, -.34, .52, pi + .25 - .0, .10); arm(p, 0, 1.35 + .1 * math.sin(t * 5) * (t < 1.2), -.1, .35); arm(p, 1, 1.0, .05, .9); pk = ease((t - 2.55) / .15); pin.location = (.10, -.27 - .25 * (1 - pk), 1.06); pin.scale = (max(.001, pk),) * 3; p['head'].rotation_euler = (.08, .05 * math.sin(t * 2), -.25 - .1 * k); u = ease((t - 2.9) / .3); arm(p, 1, lerp(1.0, 2.7, u), lerp(.05, -.4, u), lerp(.9, .2, u)); blink_p(p, t, (.8, 2.3, 3.3)); e = ease(t / 2.6); cam.put(lerp((.05, -2.2, 1.18), (.05, -1.55, 1.10), e), lerp((-.05, .2, 1.05), (.0, .2, 1.08), e), (.1, -.2, 1.05), .004, t)
    return f
def thermo(loc, lo=-80, hi=60, H=1.25):
    """Big outdoor thermometer. Returns set(F)."""
    g = empty(loc); W = mat('tw', '#fffaf0', .5); cyl(.05, loc[2], (0, .05, -loc[2] / 2), mat('tpost', '#8a5a34', .7), parent=g); box((.46, .07, H + .30), (0, 0, H / 2), mat('tbk', '#2f6fd0', .4, coat=.5), parent=g, bevel=.05); box((.38, .075, H + .21), (0, -.006, H / 2), W, parent=g, bevel=.04); ik = mat('ti', '#23262c', .6); z = lambda F: .10 + (F - lo) / (hi - lo) * (H - .12)
    for F in range(lo, hi + 1, 20): box((.06, .004, .008), (.095, -.046, z(F)), ik, parent=g); text(str(F), .066, (-.105, -.046, z(F)), mat('t0', '#2f6fd0', .5) if F <= 0 else ik, parent=g, depth=.001)
    cyl(.028, H, (0, -.05, H / 2), mat('tg', '#e4eef8', .05, coat=1), parent=g); m = mat('merc', '#ff2a2a', .2, coat=.6, emit=.7); ball(.062, (0, -.055, -.0), m, g); c = cyl(.019, 1, (0, 0, .5), m); cp = empty((0, -.068, 0), g); c.parent = cp
    def st(F): cp.scale.z = z(F)
    return st
def s_flat():
    """The Pole: one building, endless white, and a thermometer with a lot of room below zero."""
    antarctica(); st = thermo((.30, .2, .72)); wv = pflags((-.6, 4.5, 0), 9, 4.0); polemark((-.75, 1.6, 0)); F = dust(120); cam = Cam(27)
    def f(t, D): wv(t); fall(F, t, 3, 2.6, .05); st(lerp(41, -57, ease((t - .9) / 1.9))); e = ease(t / 3.0); cam.put(lerp((-.6, -5.6, 2.8), (.0, -2.5, 1.45), e), lerp((.3, 8, 1.9), (.18, 0, 1.34), e), None, .006, t)
    return f
def lounger(loc, yaw=0):
    g = empty(loc); g.rotation_euler.z = yaw; w = mat('lw', '#ffffff', .4); s = [mat('ls%d' % i, c, .8) for i, c in enumerate(('#ff8a2a', '#fff4e0'))]; [box((.52, .11, .03), (0, -.62 + i * .125, .30), s[i % 2], parent=g, bevel=.01) for i in range(7)]; b = empty((0, .22, .30), g); b.rotation_euler.x = -.62; [box((.52, .03, .11), (0, 0, .06 + i * .125), s[i % 2], parent=b, bevel=.01) for i in range(6)]; [cyl(.018, .32, (x, y, .15), w, parent=g) for x in (-.24, .24) for y in (-.58, .18)]; return g
def shades(h, y=-.19, z=.045, s=1.0): g = empty((0, y, z), h); k = mat('shd', '#101216', .05, coat=1); [ball((.056 * s, .014, .042 * s), (q * .070 * s, 0, 0), k, g) for q in (1, -1)]; box((.05 * s, .012, .012), (0, -.002, .012), k, parent=g); return g
def s_sunbath():
    """The hottest day on record: ten degrees. Gus is delighted."""
    antarctica(); st = thermo((.72, .9, .35)); lounger((-.25, .35, 0), .25); G = gus(); G['root'].location = (-.25, .28, .16); G['root'].rotation_euler = (-.28, 0, .25); G['root'].scale = (.92,) * 3; sh = shades(G['head']); pa = empty((-1.0, 1.0, 0)); cyl(.022, 2.2, (0, 0, 1.1), mat('lw', '#ffffff', .4), parent=pa); [lathe([(0, .42), (.5, .26), (.95, 0)], mat('ps%d' % 0, '#ff5a6a', .8), (0, 0, 1.95), pa, 40)]; dr = empty((.34, -.05, .0)); cyl(.10, .30, (0, 0, .15), mat('icb', '#bfe4fa', .1, coat=1), parent=dr); lathe([(.03, 0), (.055, .15), (.05, .15), (.027, .01)], glass('gls', '#ffffff', 1.1), (0, 0, .31), dr); cyl(.045, .09, (0, 0, .37), mat('jui', '#ff9a2a', .1, coat=.5, emit=.2), .05, dr); cyl(.006, .22, (.02, 0, .44), mat('straw', '#e0322e', .4), parent=dr, rot=(0, .2, 0)); F = dust(50); cam = Cam(28)
    def f(t, D):
        fall(F, t, 3, .8, .04); st(lerp(-57, 9.9, ease((t - .25) / 1.9))); k = ease((t - .5) / .35); sh.location.z = lerp(.30, .045, k); [setattr(a, 'rotation_euler', (0, (-1, 1)[i] * (.55 * ease((t - .9) / .4) + .05 * math.sin(t * 3)), 0)) for i, a in enumerate(G['arms'])]; G['head'].rotation_euler = (0, .10 * math.sin(t * 2.4), 0); G['tail'].rotation_euler = (0, .1 * math.sin(t * 2), 0); e = ease(t / D); cam.put(lerp((-.15, -3.2, 1.35), (.15, -3.7, 1.3), e), lerp((-.15, .4, .98), (.0, .6, 1.05), e), None, .005, t)
    return f

# ---------- the post ----------
def crate(w=.95, h=.72, parent=None):
    """Open wooden crate with a stamp and THIS WAY UP."""
    g = empty(parent=parent, name='crate'); m = mat('cr', '#d8a868', .8, bump=.5, bump_scale=10, vary=.15); [box((w, .03, h / 4 - .012), (0, y, h / 8 + i * h / 4), m, parent=g, bevel=.006) for y in (-w / 2, w / 2) for i in range(4)]; [box((.03, w, h / 4 - .012), (x, 0, h / 8 + i * h / 4), m, parent=g, bevel=.006) for x in (-w / 2, w / 2) for i in range(4)]; [box((.07, .05, h), (x, y, h / 2), m, parent=g, bevel=.006) for x in (-w / 2, w / 2) for y in (-w / 2, w / 2)]; box((w, w, .03), (0, 0, .015), m, parent=g); ic = mat('cubes', '#cfeaff', .1, coat=1, sss=.2); R = random.Random(3); [box((.11, .11, .11), (R.uniform(-w / 2 + .09, w / 2 - .09), R.uniform(-w / 2 + .09, w / 2 - .09), h - .10), ic, (R.random(), R.random(), R.random()), g, .012) for _ in range(40)]; box((.56, .006, .22), (-.12, -w / 2 - .020, h * .56), mat('paper', '#ffffff', .8), parent=g); ik = mat('ink', '#23262c', .7); text('TO: SOUTH POLE', .056, (-.12, -w / 2 - .024, h * .60), ik, parent=g, depth=.001); text('FROM: NORA', .045, (-.12, -w / 2 - .024, h * .50), ik, parent=g, depth=.001); [box((.10, .006, .12), (.27, -w / 2 - .020, h * (.72 - .22 * i)), mat('stmp%d' % i, c, .6), parent=g) for i, c in enumerate(('#e0322e', '#3f8fe0'))]; return g
def crated(happy=True):
    c = crate(); G = gus(happy=happy); G['root'].parent = c; G['root'].location = (0, 0, .03); [setattr(a, 'rotation_euler', (0, (-1, 1)[i] * .55, 0)) for i, a in enumerate(G['arms'])]; return c, G
def s_mail():
    yardset(); c, G = crated(); c.location = (.22, .1, 0); p = kid('happy'); st = empty((.33, -.42, .5)); cam = Cam(29)
    def f(t, D): put(p, -.52, -.12, -1.0 - .0); k = math.exp(-max(0, t - .35) * 6) * math.sin(max(0, t - .35) * 25) * (t > .35); arm(p, 0, lerp(2.3, 1.15, ease((t - .1) / .25)), .0, .3); arm(p, 1, .2, .1, .3); c.scale = (1 + .03 * k, 1 + .03 * k, 1 - .03 * k); G['head'].rotation_euler = (0, .05 * k, .35); G['arms'][0].rotation_euler.y = -.5 + .25 * math.sin(t * 13); p['head'].rotation_euler = (.0, 0, -.5); cam.put(lerp((.05, -3.0, 1.15), (.0, -2.7, 1.1), t / D), (0, .2, .95), None, .004, t)
    return f
def s_truck():
    sky(*DAY, .95); sun((.8, 0, .6), 5, '#fff0cc', .01); box((300, 6, .1), (0, 0, -.05), mat('asph', '#5a5f68', .9, bump=.3, bump_scale=8)); g = empty(); L = mat('lane', '#ffffff', .7); [box((1.6, .14, .012), (-60 + i * 4, -2.2, .005), L, parent=g) for i in range(40)]; box((300, 90, .1), (0, 48, -.08), mat('grs', '#74c043', .95, bump=1, bump_scale=3, vary=.3)); P = Copies(tree((0, 0, 0), 5, None, 3, '#4c9434')); R = random.Random(3); T = [P.add((-60 + i * 4.5 + R.uniform(-1, 1), R.uniform(6, 20), 0), R.uniform(0, 6), R.uniform(.7, 1.4), g) for i in range(40)]; k = empty(); r, w, b = mat('tr', '#2f8fe0', .25, coat=1), mat('trw', '#f4f6fa', .4), mat('trk', '#1a1c20', .8); box((1.5, 1.72, .95), (-1.95, 0, 1.0), r, parent=k, bevel=.16); box((1.12, 1.60, .86), (-1.75, 0, 1.78), r, parent=k, bevel=.14); gl = mat('cgl', '#16242e', .05, coat=1); box((.62, 1.63, .48), (-1.72, 0, 1.82), gl, parent=k, bevel=.05); box((.06, 1.3, .48), (-2.30, 0, 1.82), gl, parent=k, bevel=.02); [ball((.05, .13, .13), (-2.70, y, 1.0), mat('hl', '#fff4c8', .2, emit=3), k) for y in (-.6, .6)]; box((.12, 1.8, .2), (-2.68, 0, .62), w, parent=k, bevel=.04); box((3.3, 1.7, .14), (.75, 0, .78), w, parent=k, bevel=.03); [box((3.3, .06, .22), (.75, y, .95), r, parent=k, bevel=.02) for y in (-.83, .83)]; W = [cyl(.42, .28, (x, y, .42), b, parent=k, rot=(pi / 2, 0, 0)) for x in (-1.85, .1, 1.7) for y in (-.78, .78)]; cr, G = crated(); cr.parent = k; cr.location = (.75, -.05, .86); cr.scale = (1.35,) * 3; cam = Cam(30)
    def f(t, D): g.location.x = 13 * t; z = .04 * math.sin(t * 40); k.location.z = z; k.rotation_euler.y = .012 * math.sin(t * 31); G['tail'].rotation_euler = (0, 1.4 + .2 * math.sin(t * 30), 0); G['head'].rotation_euler = (0, -.08, .3); cam.put(lerp((.2, -7.6, 1.6), (-.6, -7.6, 1.6), t / D), (-.25, 0, 1.55), None, .02, t * 6)
    return f
def s_ship():
    sky(*DAY, .95); sun((.8, 0, .6), 5, '#fff0cc', .01); sea = Sea(.28, '#1c86c8', '#0a3f78'); g = empty(); b = steamer(g, 24, '#e0382e', ('#ffc22e', 1)); b.rotation_euler.z = -pi / 2; cr, G = crated(); cr.parent = g; cr.location = (-7.2, -.6, 2.7); cr.scale = (4.2,) * 3; fl = [cloud((x, 120, z), 12, cloud_mat(), i) for i, (x, z) in enumerate(((-30, 30), (22, 42)))]; cam = Cam(30)
    def f(t, D): sea.put(t * 1.5, 3); g.location = (0, 0, .15 * math.sin(t * 6)); g.rotation_euler = (.10 * math.sin(t * 7), .09 * math.cos(t * 6), 0); G['tail'].rotation_euler = (0, 1.3 + .2 * math.sin(t * 25), 0); cam.put(lerp((-8.5, -24, 5), (-7.5, -23, 4.6), t / D), (-4.6, 0, 5.2), None, .03, t * 4)
    return f
def s_plane():
    sky(*DAY, .95); sun((.7, 0, .6), 5, '#fff0cc', .01); g, P, d = skiplane(); cr, G = crated(); cr.parent = g; cr.location = (-.6, 0, 2.95); cr.scale = (1.7,) * 3; cm = cloud_mat(); C_ = [(cloud((0, 0, 0), s, cm, i), x, y, z) for i, (x, y, z, s) in enumerate(((-12, 14, -3, 4), (4, 20, 6, 5), (16, 10, -5, 4), (-4, 8, -5.5, 3.4), (26, 16, 2, 5)))]; cam = Cam(30)
    def f(t, D): [setattr(q.rotation_euler, 'x', t * 47) for q in P]; [setattr(c, 'location', (x + 15 * t, y, z)) for c, x, y, z in C_]; g.rotation_euler = (.05 * math.sin(t * 5), .05, .12); g.location.z = .1 * math.sin(t * 7); G['tail'].rotation_euler = (0, 1.5 + .2 * math.sin(t * 30), 0); G['head'].rotation_euler = (0, -.1, .3); cam.put(lerp((-2.5, -11.5, 2.4), (-1.5, -10.8, 2.2), t / D), (.2, 0, 3.1), None, .03, t * 5)
    return f
def crew(face='happy', **kw): p = person(face=face, **{**dict(skin='#f0c9a4', hair='#a85a2a', shirt='#ff8a2a', pants='#22304a', shoes='#3a3f4a', style='short', scale=1.0), **kw}); lids(p); stand(p); hat_(p, '#3fb56a'); return p
def s_short():
    """At the Pole, somebody checks: two inches gone."""
    antarctica(); G = gus(); G['root'].location = (.25, .1, 0); G['body'].scale = (1.03, 1.03, .95); p = crew(); p['beard'] = beard(p['head'], '#a85a2a'); ym = mat('ystick', '#ffd23a', .5); rl = empty((.80, .05, 0)); box((.10, .02, 1.75), (0, 0, .875), ym, parent=rl, bevel=.004); [box((.05 if i % 5 else .085, .004, .008), (.0, -.012, .05 + i * .05), mat('ink', '#23262c', .7), parent=rl) for i in range(34)]; top = 1.10 + .285; rd = mat('lred', '#d01818', .5); bl = mat('lblu', '#2f7fe0', .5, emit=.3); [box((.78, .012, .014), (.42, -.20, z), m) for z, m in ((1.50, rd), (1.385, bl))]; text('-2 IN', .19, (.34, -.22, 1.63), rd, depth=.006); op = crate(); op.location = (-1.3, 1.5, 0); F = dust(60); cam = Cam(30)
    def f(t, D): fall(F, t, 3, 1.6, .05); put(p, -.55, .25, pi + .55); k = ease((t - .3) / .3); arm(p, 0, 1.3 * k + .2, -.1, .4); arm(p, 1, .3, .1, 1.2); p['head'].rotation_euler = (.1, 0, -.5); blink_p(p, t, (.6, 1.5)); G['head'].rotation_euler = (0, .05 * math.sin(t * 3), .25); G['tail'].rotation_euler = (-.2, .4 + .2 * math.sin(t * 7), .2); cam.put(lerp((.1, -3.0, 1.35), (.12, -2.7, 1.32), ease(t / D)), (.12, 0, 1.12), None, .004, t)
    return f
def letter(parent=None): g = empty(parent=parent, name='letter'); box((.17, .11, .008), (0, 0, 0), mat('env', '#fffaf0', .8), parent=g, bevel=.002); box((.022, .026, .002), (.065, .032, .005), mat('stmp0', '#e0322e', .6), parent=g); e = mat('envl', '#c8b898', .8); [tube([(-.083, .053, .0055), (0, -.01, .006), (.083, .053, .0055)], .0012, e, g)]; return g
def s_write():
    """Winter after winter she writes; she grows, the letters keep going out."""
    room(); A = [kid('happy', False), person(face='happy', **{**KID, 'scale': .82, 'head': 1.36, 'shirt': '#3fb5a0'}), person(face='happy', **{**BIG, 'shirt': '#8a5fd0'})]; lids(A[1]); lids(A[2]); pp = box((.22, .30, .003), (.02, -.02, .628), mat('paper', '#ffffff', .8), (0, 0, .1)); pn = empty(); cyl(.008, .15, (0, 0, .075), mat('pen', '#3f8fe0', .4), parent=pn); L = [letter() for _ in range(9)]; cam = Cam(33)
    def f(t, D):
        i = min(2, int(t / .45)); u = t - .45 * i
        for j, p in enumerate(A): put(p, -.02, .68, pi, (.02, -.10, -.18)[j] if j == i else -40)
        p = A[i]; q = .05 * math.sin(t * 30); arm(p, 0, .95, .0, .55 + q, .35 + q); arm(p, 1, .95, .0, .55, .35); p['head'].rotation_euler = (.24, .05 * math.sin(t * 8), 0); bpy.context.view_layer.update(); h = p['elbows'][0].matrix_world @ Vector((0, .0, -.30)); pn.location = h; pn.rotation_euler = (-.4, .3 + q, 0)
        for k, o in enumerate(L): o.location = (.50 + .008 * (k % 3), .10 - .01 * (k % 2), .635 + .010 * k) if k < 3 * (i + 1) - 1 else (0, 0, -9); o.rotation_euler.z = .15 * math.sin(k * 2.1)
        cam.put((.05, -1.95, 1.35), (.02, .3, .98), None, .004, t)
    return f
def mailpile(seed=5, n=60):
    R = random.Random(seed); P = Copies(letter()); I = []
    for i in range(n): a = R.uniform(0, 6.28); r = R.uniform(.38, .95); e = P.add((r * math.cos(a), r * math.sin(a) * .8, .03 + .16 * max(0, 1 - (r - .38) / .5) * R.random() + .02), 0, 1.25); e.rotation_euler = (R.uniform(-.3, .3), R.uniform(-.3, .3), R.uniform(0, 6)); I.append(e)
    return I
def s_never():
    antarctica(); G = gus(.9); mailpile(); wv = pflags((.2, 3.0, 0)); L = letter(); L.scale = (1.4,) * 3; F = dust(80); cam = Cam(28)
    def f(t, D): wv(t); fall(F, t, 3, 2.0, .05); k = min(1, t / .8); L.location = (.9 * (1 - k) + .18, -.42 + .1 * (1 - k), .18 + 1.5 * (1 - k)); L.rotation_euler = (.3 + 2 * (1 - k), .5 * math.sin(t * 8) * (1 - k), .4); G['tail'].rotation_euler = (-.2, .4 + .3 * math.sin(t * 7), .2); cam.put(lerp((-.3, -3.4, 1.35), (-.2, -3.0, 1.3), t / D), (0, .2, .92), None, .004, t)
    return f
def s_face():
    """He's a snowman. (Stare.)"""
    antarctica(); G = gus(.8); lt = letter(); lt.scale = (1.3,) * 3; lt.parent = G['head']; lt.location = (.03, -.03, .285); lt.rotation_euler = (.1, .12, .3); cam = Cam(45, 7)
    def f(t, D): G['tail'].rotation_euler = (-.2, .4 + .2 * math.sin(t * 7), .2); e = t / D; cam.put(lerp((0, -1.75, 1.16), (0, -1.45, 1.15), e), (0, 0, 1.12), (0, -.2, 1.1), .002, t)
    return f
def s_off():
    """Twenty years on: boots on the ice."""
    antarctica(False); pl, P, d = skiplane((.3, 3.6, 0), .0); p = big(); F = dust(110); c = carrot(.26, .032); [ball((.012, .05, .012), (.012 * (i - 1), .04, 0), mat('leafc', '#3fa53a', .7), c, (.3 * (i - 1), 0, .4 * (i - 1))) for i in range(3)]; cam = Cam(28)
    def f(t, D):
        fall(F, t, 3, 2.4, .05); [setattr(q.rotation_euler, 'x', t * 20) for q in P]; k = min(1, max(0, (t - .15) / 1.15)); s = abs(math.sin(k * 4 * pi)); w = max(0, t - 1.35); put(p, .5, lerp(2.55, 1.35, k) - 1.15 * w, pi, lerp(1.08, .05, k) + .03 * s); [setattr(p['legs'][j], 'rotation_euler', ((.45 * math.sin(k * 4 * pi + j * pi)) * (k < 1), 0, 0)) for j in (0, 1)]; [setattr(p['knees'][j], 'rotation_euler', (-.5 * max(0, math.sin(k * 4 * pi + j * pi)) * (k < 1), 0, 0)) for j in (0, 1)]
        if w > 0: p['root'].location.z += walk(p, t, 1.7, .45)
        arm(p, 1, .1, .1, .2); hold(p, 0, c, .9, .7, .0, .1, .6, -.04, -.30); p['head'].rotation_euler = (-.03, 0, .1 * math.sin(t * 2)); blink_p(p, t, (.9, 2.0)); e = ease(t / D); cam.put(lerp((.2, -3.0, 1.5), (.3, -3.4, 1.25), e), lerp((.4, 2, 1.75), (.45, 1, 1.35), e), None, .006, t)
    return f
def s_carrot():
    """The carrot, orange as anything against all that white."""
    antarctica(False); p = big(); c = carrot(.34, .042); [tube([(0, .0, 0), (.018 * (i - 2), .07, .01 * abs(i - 2)), (.05 * (i - 2), .16, .02)], .008, mat('leafc', '#3fa53a', .7), c, [1.2, 1, .5]) for i in range(5)]; G = gus(.45); G['root'].location = (.0, 9, 0); F = dust(60); cam = Cam(38, 5)
    def f(t, D): fall(F, t, 3, 1.5, .05); put(p, -.12, .42, pi); k = ease(t / .5); arm(p, 0, .5 + .45 * k, -.05, .75, .0); arm(p, 1, .1, .1, .2); bpy.context.view_layer.update(); h = p['elbows'][0].matrix_world @ Vector((0, .02, -.31)); c.location = h; c.rotation_euler = (-.45, .1 * math.sin(t * 3), .95); p['head'].rotation_euler = (.05, 0, 0); blink_p(p, t, (.9,)); cam.put(lerp((-.25, -1.55, 1.25), (-.22, -1.35, 1.22), ease(t / D)), (-.15, .2, 1.22), lerp((-.2, -.2, 1.1), (-.15, .3, 1.35), ease((t - .8) / .3)), .004, t)
    return f
def s_hi():
    """Face to face. She swaps the shrivelled old nose for the new one."""
    antarctica(); G = gus(1.0); G['root'].location = (.36, .1, 0); G['root'].rotation_euler.z = -.62; old = G['nose'].children[0]; on = carrot(.10, .020, '#b8622a'); on.parent = G['nose']; p = big(); c = carrot(.30, .036); mailpile(8, 26); wv = pflags((0, 4, 0)); F = dust(60); cam = Cam(31, 6.3); G['nose'].rotation_euler.x = .2
    def f(t, D):
        wv(t); fall(F, t, 3, 1.4, .05); put(p, -.44, -.02, -pi / 2 - .45, -.12); k = ease((t - .75) / .45) * (1 - ease((t - 1.55) / .4)); done = t > 1.3; arm(p, 1 if False else 0, .1, .1, .2); arm(p, 0, .5 + .95 * k, -.05, .5 - .2 * k, .0); arm(p, 1, .1, .1, .2); old.scale = (1.2,) * 3 if done else (.001,) * 3; on.scale = (.001,) * 3 if t > .95 else (1,) * 3; bpy.context.view_layer.update(); h = p['elbows'][0].matrix_world @ Vector((0, .02, -.31)); c.location = h if not done else (0, 0, -9); c.rotation_euler = (0, 0, pi / 2 + .3); q = math.exp(-max(0, t - 1.3) * 6) * math.sin(max(0, t - 1.3) * 22) * done; G['head'].rotation_euler = (.06 * q, .05 * q, .0); p['head'].rotation_euler = (.12, 0, -.15); blink_p(p, t, (.5, 1.9)); G['tail'].rotation_euler = (-.2, .4 + .2 * math.sin(t * 7), .2); e = ease(t / D); cam.put(lerp((-.05, -2.5, 1.28), (.0, -2.05, 1.25), e), (-.02, 0, 1.12), (.2, -.1, 1.15), .004, t)
    return f
def halo(loc, r):
    """The ring of light that ice crystals make around a low Sun."""
    g = empty(loc); ball(r * .11, (0, 0, 0), mat('hsun', '#fff6d8', .5, emit=18), g); [nosh(_torus(r * k, r * .035, (0, 0, 0), soft(c, .55, 1.2), g, (pi / 2, 0, 0))) for k, c in ((1, '#ffdf9a'), (1.04, '#bfe0ff'))]; [ball((r * .07, r * .02, r * .09), (s * r, 0, 0), soft('#fff0c8', .8, 4), g) for s in (1, -1)]; return g
def s_keep():
    """Side by side under a halo."""
    antarctica(False); halo((0, 300, 62), 44); G = gus(1.1); G['root'].location = (.30, 0, 0); G['root'].rotation_euler.z = pi + .1; p = big(); wv = pflags((0, 5, 0), 9, 4.5); F = dust(60); cam = Cam(28)
    def f(t, D): wv(t); fall(F, t, 3, 1.4, .05); put(p, -.34, .0, -.08, -.02); arm(p, 0, .5, .95, .5, 0); arm(p, 1, .1, .08, .15); p['head'].rotation_euler = (0, .22, 0); G['head'].rotation_euler = (0, -.10, 0); cam.put(lerp((.0, -3.2, 1.1), (.0, -3.7, 1.15), ease(t / D)), (0, 1, 1.45), None, .004, t)
    return f
def s_cta():
    """Stay cool: two loungers, two pairs of shades."""
    antarctica(); [lounger((x, .35, 0), a) for x, a in ((-.48, .12), (.50, -.12))]; G = gus(1.1); G['root'].location = (-.48, .28, .16); G['root'].rotation_euler = (-.28, 0, .12); G['root'].scale = (.92,) * 3; sh = shades(G['head']); p = big(); s2 = shades(p['head'], .185, .158, .92); wv = pflags((0, 3.6, 0)); F = dust(50); cam = Cam(28)
    def f(t, D):
        wv(t); fall(F, t, 3, .9, .04); sit(p, .08, -.25, 1.25); put(p, .50, .30, pi - .12, -.42); p['body'].rotation_euler.x = .32; k = ease((t - .5) / .3); sh.location.z = lerp(.32, .045, k); k2 = ease((t - .8) / .3); s2.location.z = lerp(.40, .158, k2); u = ease((t - 1.4) / .3); arm(p, 1, .5 + 1.5 * u, .25 * (1 - u) - .1 * u, .6 + .1 * math.sin(t * 8) * u); arm(p, 0, .4, .2, .5); G['arms'][1 if False else 0].rotation_euler = (0, -.5 * u + .15 * math.sin(t * 8) * u, 0); G['head'].rotation_euler = (0, .06 * math.sin(t * 3), .25 * ease((t - 2.2) / .3)); p['head'].rotation_euler = (-.15, 0, .3 * ease((t - 2.2) / .3)); e = ease(t / D); cam.put(lerp((0, -2.9, 1.25), (0, -3.2, 1.3), e), lerp((0, .4, .92), (0, .8, 1.08), e), None, .005, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
