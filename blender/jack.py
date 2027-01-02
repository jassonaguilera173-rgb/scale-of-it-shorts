"""Episode: Jack Planted the Wrong Beans.  Usage: python jack.py SHOT OUT_DIR [first] [last] [step] [--draft]
People face +Y at yaw 0 (pi = towards the camera). One unit is about a metre; the garden bed is at (.45, .7)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from kit2 import forest, Copies
from penguin import board
from bees import grass_, hills_, daylight, bloom, stem
from tooth import glints, burst, place, hnd, fill
FPS = 24
SHOTS = {'giant': 3.208, 'empty': 1.583, 'plant': 2.042, 'packet': 2.125, 'sprout': 1.167, 'go': 1.292, 'three': 1.667, 'race': 2.417, 'sister': 2.167, 'roof': 1.583, 'lunch': 2.208, 'shirt': 2.292, 'nobody': 2.375, 'month': 2.167, 'stops': 1.25, 'tall': 2.917, 'up': 1, 'down': 1.458, 'ask': 1.875, 'works': 2.375, 'rope': 2.333, 'sand': 2.167, 'cta': 3.333}
FAST = {'sprout', 'go', 'month', 'race', 'packet'}
# ---------- cast ----------
def jack(face='happy', s=.76): p = person(skin='#f0c09a', hair='#c8622a', shirt='#3aa85a', pants='#8a5a34', shoes='#5a3a24', style='messy', face=face, scale=s, head=1.45); lids(p); stand(p); return p
def sis(face='wow', s=.62): p = person(skin='#f0c09a', hair='#c8622a', shirt='#ffc83a', pants='#e85a7a', shoes='#ffffff', style='bun', face=face, scale=s, head=1.5); lids(p); stand(p); return p
def giant(face='happy', s=1.0, shirt='#c8503a'):
    p = person(skin='#e8a888', hair='#8a3a1a', shirt=shirt, pants='#3a4a7a', shoes='#4a2e1e', style='short', face=face, scale=s, head=1.22); beard(p['head'], '#a8481e', 1.15); lids(p); stand(p); S = mat('susp', '#f0d8a0', .7); b = p['body']; [tube([(q * .085, .118, .02), (q * .095, .135, .22), (q * .10, .10, .42), (q * .10, .0, .53)], .016, S, b) for q in (1, -1)]; p['arms'][0].scale = p['arms'][1].scale = (1.25, 1.25, 1.05); p['body'].scale = (1.18, 1.15, 1.0); return p
# ---------- bamboo ----------
class Bam:
    """One culm that grows. set(H) makes it H tall."""
    def __init__(s, loc=(0, 0, 0), H=3, r=.07, seg=.42, leaf=.45, seed=1, lean=0, leaves_=True):
        R = random.Random(seed); s.g = empty(loc); s.g.rotation_euler = (0, lean, 0); s.seg = seg; A = mat('bma', '#6cc03c', .35, coat=.5, vary=.12); B = mat('bmb', '#d8f0a0', .5); L = mat('bml', '#4fae30', .7, sheen=.3); L2 = mat('bml2', '#86d048', .7, sheen=.3); s.S = []; n = int(H / seg) + 1; lf = None
        if leaves_:
            lf = empty()
            for i in range(9): a = R.uniform(-.9, .9); e = empty((0, 0, 0), lf); e.rotation_euler = (R.uniform(-.5, .5), a + .9, R.uniform(-.6, .6)); ball((.022, .006, .17), (0, 0, .30 + .05 * (i % 3)), (L, L2)[i % 2], e, seg=10)
            tube([(0, 0, 0), (.14, 0, .09), (.26, 0, .12)], .010, A, lf); lf = Copies(lf)
        q0 = empty(); cyl(1, 1, (0, 0, .5), A, .97, q0); _torus(1.02, .16, (0, 0, .985), B, q0).scale.z = r / seg; q0 = Copies(q0)
        for i in range(n):
            k = 1 - .45 * i / n; e = q0.add((0, 0, i * seg), 0, 1, s.g); q = []
            if lf and i > n * .25:
                for _ in range(2): x = lf.add((0, 0, (i + .97) * seg), R.uniform(0, 6.28), 1, s.g); q.append((x, leaf / .45 * R.uniform(.7, 1.2)))
            s.S.append((e, q, r * k))
        s.t = empty(parent=s.g); SH = mat('bms', '#c8a058', .7, bump=.3, bump_scale=30); cyl(r * 1.15, r * 5, (0, 0, r * 2.2), SH, .004, s.t); [ball((r * .30, r * .12, r * 1.9), (r * .85 * math.cos(a), r * .85 * math.sin(a), r * (1.6 + .5 * j)), L2, s.t, (0, .35 * math.cos(a), 0), 12) for j, a in enumerate((.3, 2.4, 4.4))]; s.r = r
    def set(s, H):
        for i, (e, q, rk) in enumerate(s.S): u = (H - i * s.seg) / s.seg; e.scale = (rk, rk, s.seg * max(.0001, min(1, u))); e.hide_render = u <= 0; v = max(0, min(1, (u - 2.0) / 2.5)); [setattr(x, 'scale', (k * v + .0001,) * 3) for x, k in q]
        s.t.location.z = max(0, H - s.r * .6)
def grove(x=.45, y=.7, H=3, n=3, r=.06, seed=2, seg=.42, leaf=.45): R = random.Random(seed); return [(Bam((x + R.uniform(-.35, .35), y + R.uniform(.05, .4), 0), H, r * .7, seg, leaf, seed + i, R.uniform(-.05, .05)), R.uniform(.45, .8)) for i in range(n)]
# ---------- places ----------
def cottage(x=-2.3, y=5.2, yaw=.25, s=.40): W = empty(); W.scale = (s,) * 3; return house((x / s, y / s, 0), '#ffe8b8', '#c8503a', W, seed=4, rot=yaw)
def bed(x=.45, y=.7, r=.75): ball((r, r * .7, .07), (x, y, .0), mat('sol', '#7a4a2a', .98, bump=1, bump_scale=14, vary=.3), seg=40); S = mat('stn', '#d8d4cc', .8, bump=.5, bump_scale=10); q = empty(); ball((.10, .09, .07), (0, 0, 0), S, q, seg=14); q = Copies(q); [q.add((x + r * 1.02 * math.cos(a), y + r * .72 * math.sin(a), .03), a * 3) for a in np.linspace(0, 2 * pi, 20, endpoint=False)]
def garden(k='day', house_=True, flowers=True, fence_=True):
    daylight(k); grass_(); hills_(); R = random.Random(5); forest([(s * R.uniform(8, 24), R.uniform(16, 46), 0) for s in (1, -1) for _ in range(10)], 5.5); house_ and cottage(); W = mat('pkt', '#fffaf0', .7)
    if fence_: pk = empty(); box((.10, .04, .62), (0, 0, .31), W, parent=pk, bevel=.015); cyl(.07, .10, (0, 0, .66), W, .0, pk); pk = Copies(pk); [pk.add((-5 + .30 * i, 3.1, 0)) for i in range(40)]; [box((12, .03, .07), (1, 3.07, z), W) for z in (.22, .48)]
    if flowers:
        FL = [Copies(stem(0, 0, .42, .11, c)[0]) for c in ('#ff6a9a', '#ffffff', '#ffd23a', '#a87af0')]; [R.choice(FL).add((R.uniform(-3.2, 3.6), R.uniform(2.3, 2.9), 0), 0, R.uniform(.7, 1.25)) for _ in range(26)]
    bed()
def clouds(z=-.45, n=16, seed=3, span=5.5, hole=None):
    M = cloud_mat(); R = random.Random(seed); [cloud((R.uniform(-span, span), R.uniform(-1.5, 9), z + R.uniform(-.25, .05)), R.uniform(1.3, 2.2), M, seed + i) for i in range(n)]; return M
def loft(seed=3, door=True):
    """The giant's cloud, with a front door standing on it."""
    sky('#2f7be0', '#7fc0f8', '#e4f4ff', .85); sun((.85, 0, .6), 4.0, '#fff0d8', .015); M = clouds(seed=seed); ball((9, 9, .5), (0, 3, -.52), M, seg=60); [cloud((R_ * 14, 30 + 5 * i, -3 + 5 * i % 9), 6, M, 40 + i) for i, R_ in enumerate((-1, .8, -.3, 1.3))]
    if door: g = empty((.95, 2.0, 0)); g.rotation_euler.z = -.25; W = mat('pkt', '#fffaf0', .7); box((1.25, .16, 2.5), (0, .02, 1.25), W, parent=g, bevel=.03); box((1.0, .18, 2.3), (0, 0, 1.15), mat('gdr', '#e8433a', .5, bump=.15, bump_scale=5, coat=.3), parent=g, bevel=.02); [box((.36, .03, .8), (q * .23, -.09, z), mat('gd2', '#c8322e', .5), parent=g, bevel=.02) for q in (1, -1) for z in (.65, 1.7)]; ball(.055, (-.40, -.13, 1.15), mat('bgh', '#ffc93a', .3, .6), g); text('GIANT', .17, (0, -.11, 2.23), W, (pi / 2, 0, 0), g, .01); box((.9, .5, .03), (0, -.45, .04), mat('wel', '#a8743a', .95, bump=1, bump_scale=40), parent=g); return g
# ---------- shots ----------
def s_giant():
    """A giant waits on his doorstep."""
    loft(); p = giant(); st = box((1.0, .5, .42), (-.28, .42, .21), mat('cb', '#c8894a', .7, bump=.3, bump_scale=6), bevel=.04); fl = empty(); S = mat('stm', '#4a9a3a', .7); [(tube([(0, 0, -.12), (x, 0, .16)], .007, S, fl), bloom(.065, c, parent=fl, loc=(x, -.02, .17), face=(pi / 2 - .3, 0, 0), petals=7)) for x, c in ((-.06, '#ffd23a'), (.0, '#ff6a9a'), (.06, '#ffffff'))]; fill((0, -1, 1.2), 90); cam = Cam(36); w = cyl(.16, .02, (-.98, .25, .62), mat('pkt', '#fffaf0', .7)); box((.05, .05, .6), (-.98, .27, .3), mat('cb', '#c8894a', .7)); box((.34, .24, .22), (-.98, .25, .72), mat('mlb', '#3a8ae8', .4, coat=.3), bevel=.05)
    def f(t, D): place(p, -.28, .42, pi, 0); sit(p); p['root'].location.z = -.42; l = ease((t - .9) / .3) * (1 - ease((t - 2.0) / .3)); p['head'].rotation_euler = (-.12 - .25 * l, .04 * math.sin(t * 2), .45 * math.sin(t * 1.3) * (1 - l)); arm(p, 0, .75, -.05, 1.0); arm(p, 1, .7 + .1 * math.sin(t * 9) * l, .0, .9); fl.location = hnd(p, 0) + Vector((0, -.05, .05)); [setattr(k, 'rotation_euler', (k.rotation_euler.x, 0, 0)) for k in p['knees']]; blink_p(p, t, (.8, 1.7, 2.6)); cam.put(lerp((.25, -4.1, 1.35), (.05, -3.5, 1.3), ease(t / D)), (.05, .4, 1.05), None, .004, t)
    return f
def s_empty():
    """His boots over the edge; far below, no beanstalk."""
    daylight(); grass_('#6ab83c'); R = random.Random(3); forest([(R.uniform(-22, 22), R.uniform(-8, 40), 0) for _ in range(46)], 5); house((0, 12, 0), '#ffe8b8', '#c8503a', None, seed=4, rot=.3); ball((3.2, 2.4, .1), (7, 5, 0), mat('sol', '#7a4a2a', .98, bump=1, bump_scale=3)); box((2.4, 90, .12), (-7, 10, 0), mat('pth', '#e0c088', .95), (0, 0, .25)); M = cloud_mat(); [cloud((x, y, z), s, M, i) for i, (x, y, z, s) in enumerate(((-3.0, -9.6, 27.6, 1.6), (3.0, -9.6, 27.5, 1.6), (0, -11.2, 27.4, 1.8), (-3.1, -6.0, 26.5, 1.4), (3.2, -5.6, 26.6, 1.4)))]; B = mat('gbt', '#5a3820', .6, coat=.3); P = mat('gpt', '#3a4a7a', .9, sheen=.3); G = []
    for q in (1, -1): g = empty((q * .55, -8.9, 27.9)); tube([(0, -1.0, .2), (0, -.1, .15), (0, .45, -.25)], .21, P, g, [1.15, 1, .9]); _torus(.20, .05, (0, .45, -.25), mat('gsl', '#e8d8b8', .7), g, (pi / 4, 0, 0)); ball((.25, .48, .22), (0, .85, -.45), B, g); ball((.26, .50, .07), (0, .85, -.62), mat('gsl', '#e8d8b8', .7), g); G.append((g, q))
    cam = Cam(26)
    def f(t, D): [setattr(g, 'rotation_euler', (.16 * math.sin(t * 3.4 + (q > 0) * 2), 0, q * .05)) for g, q in G]; cam.put((0, -10.0, lerp(31.0, 30.2, ease(t / D))), (0, 1.5 - .8 * ease(t / D), 8), None, .01, t)
    return f
def s_plant():
    """Jack plants three beans."""
    garden(); p = jack(); B = mat('ben', '#a8d84a', .4, coat=.4); bn = [ball((.032, .024, .045), (0, 0, -9), B, seg=16) for _ in range(3)]; cn = empty((-.35, .35, 0)); cyl(.12, .2, (0, 0, .1), mat('can', '#4aa8e8', .3, .3, coat=.4), .11, cn); tube([(.10, 0, .08), (.24, 0, .24)], .02, mat('can', '#4aa8e8', .3, .3), cn); _torus(.09, .012, (-.05, 0, .24), mat('can', '#4aa8e8', .3, .3), cn, (pi / 2, 0, 0)); fill((.4, -.6, .8), 60); G = glints(10); cam = Cam(40)
    def f(t, D):
        place(p, .45, 1.15, pi); p['body'].rotation_euler.x = -.28; arm(p, 0, .95 + .1 * math.sin(t * 9), -.15, .5); arm(p, 1, .5, .1, .7); h = hnd(p, 0, .3); p['head'].rotation_euler = (-.28 + .5 * ease((t - 1.45) / .2), 0, 0); blink_p(p, t, (.9,))
        for i, o in enumerate(bn): u = t - .25 - .32 * i; z = h.z - .02 - 4 * max(0, u) ** 2; o.location = (h.x - .02 + .05 * i * (u > 0), h.y - .02, z) if z > .05 else (0, 0, -9)
        burst(G, (.3, .6, .15), t, 1.3, .3, .5); cam.put(lerp((.7, -3.0, 1.2), (.55, -2.6, 1.1), ease(t / D)), (.42, .8, .72), None, .004, t)
    return f
def s_packet():
    """The packet turns round: bamboo."""
    garden(); p = jack('wow'); place(p, .45, 1.3, pi); g = empty(); g.scale = (.78,) * 3; box((.62, .05, .84), (0, 0, 0), mat('pkg', '#fff0c8', .7), parent=g, bevel=.02)
    for q, tx, c, c2 in ((-1, 'BEANS', '#3aa85a', '#ffffff'), (1, 'BAMBOO', '#e8433a', '#ffffff')):
        k = empty(parent=g); k.rotation_euler.z = 0 if q < 0 else pi; box((.56, .02, .20), (0, -.025, .26), mat('pkb' + c, c, .6), parent=k); text(tx, .135 if q < 0 else .115, (0, -.040, .26), mat('pkt2', c2, .5, emit=.3), (pi / 2, 0, 0), k, .004); M = mat('pkp', '#5aba3a', .5, coat=.3)
        if q < 0: [ball((.055, .03, .085), (x, -.03, z), M, k, (0, .5, 0), 18) for x, z in ((-.12, -.05), (.03, -.12), (.14, -.0), (-.05, -.26), (.12, -.24))]
        else: [(cyl(.030, .13, (x, -.035, -.30 + .14 * i), M, parent=k), _torus(.031, .007, (x, -.035, -.235 + .14 * i), mat('bmb', '#d8f0a0', .5), k)) for x in (-.14, .0, .14) for i in range(3)]
    fill((.4, -.8, 1.3), 70); G = glints(12, '#ff6a5a'); cam = Cam(42)
    def f(t, D): k = ease((t - 1.1) / .25); [arm(p, i, 1.25, -.12, .55) for i in (0, 1)]; h = (hnd(p, 0) + hnd(p, 1)) / 2; g.location = (h.x, h.y - .12, h.z - .24); g.rotation_euler = (-.08, 0, pi * k + .05 * math.sin(t * 5)); p['head'].rotation_euler = (-.05, .12 * k, 0); blink_p(p, t, (.7, 1.2)); cam.put(lerp((.55, -2.4, 1.25), (.47, -2.0, 1.2), ease(t / D)), (.45, .8, 1.0), None, .004 + .01 * (.0 > t), t)
    return f
def s_sprout():
    """Pop."""
    garden(); b = Bam((.45, .7, .0), 1.2, .075, .22, .3); G = mat('sol', '#7a4a2a', .98); R = random.Random(2); C = [(ball(.018 * R.uniform(.7, 1.5), (0, 0, -9), G, seg=8), R.uniform(0, 6.28), R.uniform(.5, 1), R.uniform(.9, 1.7)) for _ in range(26)]; fill((.4, -.6, .5), 45, -3); cam = Cam(44)
    def f(t, D):
        H = .30 * ease((t - .25) / .14) + .55 * max(0, t - .45) ** 1.3; b.set(max(.001, H)); b.t.location.z = H - .36 * (1 - ease((t - .25) / .14)) - .05; b.g.rotation_euler.y = .10 * math.sin((t - .3) * 26) * math.exp(-max(0, t - .3) * 5)
        for o, a, r, v in C: u = t - .27; z = .05 + v * 1.3 * u - 4.5 * u * u; o.location = (.45 + .5 * r * u * math.cos(a), .7 + .5 * r * u * math.sin(a), z) if u > 0 and z > 0 else (0, 0, -9)
        cam.put(lerp((.75, -1.5, .45), (.6, -1.5, .62), ease(t / D)), (.45, .7, .25 + .22 * ease(t / D)), None, .004, t)
    return f
def s_go():
    """Look at it go."""
    garden(); b = Bam((.45, .7, 0), 3.0, .075, .30, .42); p = jack('wow'); place(p, -.35, .8, pi + .9); fill((0, -.6, 1.2), 70); cam = Cam(33)
    def f(t, D): H = .45 + 1.9 * ease(t / 1.6); b.set(H); b.g.rotation_euler.y = .02 * math.sin(t * 20); p['head'].rotation_euler = (-.2 + .75 * ease(t / 1.4), 0, .1); k = ease((t - .3) / .25); [arm(p, i, lerp(.2, 2.2, k), lerp(.1, -.6, k), .3) for i in (0, 1)]; p['root'].location.y = .8 + .15 * k; blink_p(p, t, (.35, 1.1)); cam.put(lerp((.3, -3.3, 1.0), (.15, -4.1, 1.3), ease(t / D)), (.08, .7, lerp(.75, 1.25, ease(t / D))), None, .006, t)
    return f
def s_three():
    """Three feet in a day, next to a ruler, sun racing over."""
    garden(); b = Bam((.55, .7, 0), 1.6, .075, .24, .32); g = empty((.05, .55, 0)); box((.20, .04, 1.1), (0, 0, .55), mat('tpe', '#ffd21e', .5), parent=g, bevel=.01); K = mat('tpk', '#1a1a20', .6); [box((.10 if i % 4 else .17, .045, .012), (0, -.002, .0762 * i * 1.0 + .0), K, parent=g) for i in range(1, 14)]; [text('%d FT' % i, .085, (.0, -.024, .305 * i + .03), K, (pi / 2, 0, 0), g, .003) for i in (1, 2, 3)]; sn = ball(.13, (0, 0, 0), mat('snn', '#ffe04a', .4, emit=3.5), seg=24); ck = jack(s=.6); place(ck, -.75, 1.35, pi + .5); fill((.3, -.6, .8), 60, -3); cam = Cam(38)
    def f(t, D): k = ease(t / (.8 * D)); b.set(.04 + .90 * k); a = pi * (1 - min(1, t / (.9 * D))); sn.location = (.35 + 1.15 * math.cos(a), 2.2, 1.45 + .75 * math.sin(a)); ck['head'].rotation_euler = (-.3 + .35 * k, 0, 0); arm(ck, 0, .4, .1, .4); arm(ck, 1, 1.3 * ease((t - 1.5) / .2) + .2, -.1, .6); blink_p(ck, t, (.6, 1.4)); cam.put(lerp((.5, -2.9, .95), (.3, -2.6, .98), ease(t / D)), (.2, .7, .92), None, .003, t)
    return f
def s_race():
    """Nothing grows faster."""
    garden(); W = mat('cb', '#c8894a', .7, bump=.3, bump_scale=6); box((2.2, .6, .08), (.1, .1, .52), W, bevel=.02); [box((.08, .5, .5), (x, .1, .25), W) for x in (-.9, 1.1)]; X = (-.62, .10, .82); PT = [(lathe([(0, 0), (.12, 0), (.16, .22), (.14, .22), (.13, .18), (0, .18)], mat('pt' + c, c, .5, coat=.4), (x, .1, .56)), None) for x, c in zip(X, ('#ffb03a', '#4aa8e8', '#ff5a7a'))]; S = mat('stm', '#4a9a3a', .7); L = mat('crl', '#6aba3a', .7); c_ = empty((X[0], .1, .74)); tube([(0, 0, 0), (0, 0, .5)], .018, S, c_); [ball((.16, .03, .03), (q * .12, 0, .14 + .12 * i), L, c_, (0, -q * .6, 0), 14) for i, q in enumerate((1, -1, 1))]; ball((.04, .04, .10), (0, 0, .52), mat('corn', '#ffd23a', .5, bump=.6, bump_scale=60), c_, seg=16); s_ = empty((X[1], .1, .74)); tube([(0, 0, 0), (0, 0, .5)], .018, S, s_); bloom(.17, '#ffc81e', '#6a3a1a', s_, (0, -.03, .54), (pi / 2 - .1, 0, 0), 12); [ball((.10, .03, .05), (q * .08, 0, .2 + .1 * (q > 0)), L, s_, (0, -q * .5, 0), 14) for q in (1, -1)]; b = Bam((X[2], .1, .74), 2.6, .05, .22, .28); [board([(n, 1.0)], (.50, .12), (x, -.25, .46), '#ffffff', 0, .078, '#3a2a1a', '#ffc93a') for n, x in zip(('CORN', 'SUNFLOWER', 'BAMBOO'), X)]; fill((.1, -.9, 1.3), 75); cam = Cam(36)
    def f(t, D): k = t / D; c_.scale = (.35 + .18 * k,) * 3; s_.scale = (.40 + .2 * k,) * 3; b.set(.10 + 1.55 * ease(t / 1.4) ** .9); b.g.rotation_euler.y = .02 * math.sin(t * 22); [setattr(o, 'rotation_euler', (0, .12 * ease((t - .7) / .3) + .03 * math.sin(t * 5), 0)) for o in (c_, s_)]; cam.put(lerp((.3, -3.0, 1.2), (.1, -3.2, 1.35), ease(t / D)), (.1, .1, 1.22), None, .005, t)
    return f
def s_sister():
    """Monday: taller than his sister."""
    garden(); b = Bam((.55, .7, 0), 2.0, .075, .28, .36); q = sis(); p = jack(); place(q, .05, .55, pi); place(p, -.72, .9, pi - .5); bk = mat('bk1', '#e8433a', .5); hd = box((.44, .22, .02), (0, 0, -9), mat('bk1', '#3a7ae8', .5), bevel=.01); fill((0, -.7, 1.0), 65); day = board([('MONDAY', 1.0)], (.66, .17), (-.55, 2.2, 1.95), '#ffffff', 0, .125, '#e8433a', '#ffc93a'); cam = Cam(36)
    def f(t, D): b.set(.80 + .62 * ease((t - .25) / 1.2)); k = ease((t - .9) / .25); hd.location = (.18, .55, 1.17); q['head'].rotation_euler = (.0, -.12 * k, -.5 * k); arm(q, 0, .1, .05, .1); arm(q, 1, .1, .05, .1); q['root'].location.z = .05 * abs(math.sin(t * 12)) * k; hd.location.z += q['root'].location.z; arm(p, 0, .2, .1, .3); arm(p, 1, 1.5, -.1, .2); p['head'].rotation_euler = (0, 0, .1); blink_p(p, t, (.7,)); blink_p(q, t, (1.0, 1.15)); cam.put(lerp((.2, -3.6, 1.1), (.0, -3.2, 1.1), ease(t / D)), (-.02, .7, 1.02), None, .003, t)
    return f
def s_roof():
    """Wednesday: over the roof."""
    garden(); b = Bam((.55, .9, 0), 5.2, .085, .42, .6); N = grove(.6, .95, 4.2, 3, .08, 3, .42, .5); p = jack('wow'); q = sis(); place(p, -.45, .2, .25); place(q, -.98, .35, .0); fill((0, -1, 1.5), 80); day = board([('WEDNESDAY', 1.0)], (1.5, .32), (-.95, 2.6, 3.35), '#ffffff', 0, .22, '#e8433a', '#ffc93a'); cam = Cam(28)
    def f(t, D): k = ease(t / 1.6); H = 1.9 + 2.3 * k; b.set(H); [c.set(H * h) for c, h in N]; b.g.rotation_euler.y = .012 * math.sin(t * 8); [setattr(x['head'], 'rotation_euler', (-.1 + .5 * k, 0, -.3)) for x in (p, q)]; arm(p, 1, .2 + 2.1 * ease((t - .6) / .25), -.1, .1); arm(p, 0, .1, .1, .2); [arm(q, i, .3, .15, .5) for i in (0, 1)]; cam.put(lerp((.2, -4.6, 1.5), (.1, -5.4, 1.75), ease(t / D)), (-.15, .9, lerp(1.7, 2.15, k)), None, .004, t)
    return f
def sandw(s=1.0, par=None): g = empty(parent=par); g.scale = (s,) * 3; B = mat('brd', '#f0c88a', .8, bump=.3, bump_scale=30); C = mat('brc', '#b8743a', .8); [(box((.24, .22, .035), (0, 0, z), B, parent=g, bevel=.014), box((.25, .23, .025), (0, 0, z), C, parent=g, bevel=.012)) for z in (.02, .12)]; box((.25, .23, .016), (0, 0, .05), mat('ham', '#ff8a8a', .5), parent=g, bevel=.006); box((.26, .24, .014), (0, 0, .07), mat('chs', '#ffd23a', .5), (0, 0, .2), g, .006); ball((.14, .13, .018), (0, 0, .09), mat('ltc', '#6ad04a', .6, bump=.6, bump_scale=30), g, seg=20); return g
def s_lunch():
    """Jack packs a lunch."""
    garden(); p = jack(); W = mat('cb', '#c8894a', .7, bump=.3, bump_scale=6); box((1.5, .6, .06), (.45, .55, .62), W, bevel=.02); [box((.07, .07, .6), (.45 + x, .55 + y, .3), W) for x in (.65, -.65) for y in (.22, -.22)]; bx = empty((.15, .48, .65)); R_ = mat('lbx', '#e8433a', .35, coat=.5); box((.42, .26, .05), (0, 0, .025), R_, parent=bx, bevel=.01); [box((.42, .02, .18), (0, y, .09), R_, parent=bx) for y in (.12, -.12)]; [box((.02, .26, .18), (x, 0, .09), R_, parent=bx) for x in (.2, -.2)]; ld = empty((0, .13, .18), bx); box((.42, .26, .04), (0, -.13, .02), R_, parent=ld, bevel=.012); sw = sandw(.8); ap = ball(.06, (.85, .45, .71), mat('app', '#e82a3a', .25, coat=.7), seg=24); fill((.4, -.6, 1.2), 60); b = Bam((1.15, 1.9, 0), 4, .08, .42, .6); b.set(3.9); cam = Cam(42)
    def f(t, D): place(p, .40, 1.0, pi); k = ease((t - .15) / .5); sw.location = lerp((.62, .48, .68 + .0), (.15, .48, .70), k); sw.location.z += .28 * math.sin(pi * k); arm(p, 0, 1.0 + .2 * math.sin(pi * k), .1 * (1 - k) + .05, .5); arm(p, 1, .95, -.25 + .3 * k, .5); ld.rotation_euler.x = -1.7 * (1 - ease((t - .85) / .15)); p['head'].rotation_euler = (-.22 + .25 * ease((t - 1.0) / .15), 0, .2 * (1 - k)); blink_p(p, t, (.75,)); cam.put(lerp((.6, -2.4, 1.35), (.45, -2.15, 1.3), ease(t / D)), (.42, .7, .95), None, .003, t)
    return f
def s_shirt():
    """A clean shirt and a comb."""
    loft(5); p = giant(shirt='#ffffff'); g = empty((1.02, .9, 0)); g.rotation_euler.z = -.5; F = mat('bgh', '#ffc93a', .3, .6); box((.78, .07, 1.7), (0, 0, 1.0), F, parent=g, bevel=.04); box((.64, .08, 1.54), (0, -.005, 1.0), mat('mir', '#b8dcf4', .08, .9, coat=1), parent=g); bt = empty((0, .15, .505), p['body']); R_ = mat('bow', '#e8433a', .6); [cyl(.050, .09, (q * .05, .0, 0), R_, .012, bt, (0, -q * pi / 2, 0)) for q in (1, -1)]; ball(.022, (0, .01, 0), R_, bt); cb = empty(); K = mat('cmb', '#3a2a5a', .4, coat=.4); box((.20, .02, .03), (0, 0, 0), K, parent=cb); [box((.008, .02, .05), (-.09 + .018 * i, 0, -.035), K, parent=cb) for i in range(11)]; fill((0, -1, 1.5), 90); G = glints(10); cam = Cam(40)
    def f(t, D): place(p, -.12, .5, pi + .25); a = .12 * math.sin(t * 9); arm(p, 1, 2.45 + a, -.25, 1.15); arm(p, 0, .75, -.25, 1.3); cb.location = hnd(p, 1, .32); cb.rotation_euler = (.3, .5 + a, 0); p['head'].rotation_euler = (.0, .10 * math.sin(t * 3), .28 * ease((t - .2) / .3) - .3 * ease((t - 1.6) / .2)); blink_p(p, t, (.6, 1.6)); burst(G, (-.1, .1, 1.7), t, 1.75, .6, .6); cam.put(lerp((.3, -3.6, 1.45), (.1, -3.2, 1.45), ease(t / D)), (.1, .4, 1.28), None, .003, t)
    return f
def dine(seed=6): W = mat('cb', '#c8894a', .7, bump=.3, bump_scale=6, coat=.2); box((1.9, .9, .07), (0, .1, .74), W, bevel=.02); [box((.09, .09, .74), (x, .1 + y, .37), W) for x in (.82, -.82) for y in (.34, -.34)]; box((.9, .95, .012), (0, .1, .782), mat('tcl', '#ff8a9a', .9), bevel=.0); PL = mat('plt', '#ffffff', .2, coat=.7); [(cyl(.20, .02, (x, .0, .79), PL), cyl(.13, .024, (x, .0, .79), mat('plb', '#8ac8ff', .3, coat=.5))) for x in (-.58, .58)]; v = empty((0, .15, .785)); lathe([(.0, 0), (.05, 0), (.065, .08), (.03, .18), (.04, .20), (.02, .17)], mat('vas', '#3a8ae8', .3, coat=.6), parent=v); stem_ = bloom(.08, '#ffd23a', parent=v, loc=(0, -.02, .36), face=(pi / 2 - .3, 0, 0), petals=8); tube([(0, 0, .1), (0, 0, .36)], .008, mat('stm', '#4a9a3a', .7), v); return v
def chair_(x, y, yaw=0): g = empty((x, y, 0)); g.rotation_euler.z = yaw; W = mat('chr', '#3a9a8a', .6, coat=.2); box((.46, .44, .05), (0, 0, .46), W, parent=g, bevel=.02); [box((.05, .05, .46), (a, b, .23), W, parent=g) for a in (.19, -.19) for b in (.18, -.18)]; [box((.05, .05, .62), (a, .20, .76), W, parent=g) for a in (.19, -.19)]; [box((.40, .03, .10), (0, .20, z), W, parent=g, bevel=.01) for z in (.72, .98)]; return g
def s_nobody():
    """A table for two."""
    loft(7, False); dine(); p = giant('sad', shirt='#ffffff'); chair_(-.58, .85); chair_(.62, .85); W = mat('web', '#ffffff', .6, emit=.3); [tube([(.44, .99, .98), (.44 + .24 * math.cos(a), .97, .98 - .24 * math.sin(a))], .004, W) for a in np.linspace(.1, 1.45, 5)]; [tube([(.44 + r * math.cos(a), .97, .98 - r * math.sin(a)) for a in np.linspace(.1, 1.45, 8)], .003, W) for r in (.08, .14, .20)]; fill((0, -1, 1.3), 90); cam = Cam(38)
    def f(t, D): place(p, -.58, .78, pi - .1); sit(p); p['root'].location.z = -.36; arm(p, 0, .8, -.1, 1.2); arm(p, 1, .75, .0, 1.0); k = ease((t - .4) / .35); p['head'].rotation_euler = (-.05 - .15 * ease((t - 1.1) / .3), 0, .65 * k); blink_p(p, t, (.9, 1.5)); cam.put(lerp((.2, -3.5, 1.55), (.05, -3.9, 1.6), ease(t / D)), (.02, .5, 1.05), None, .003, t)
    return f
def tower(H=30.5, n=4): b = Bam((.55, .9, 0), H, .16, 1.15, 1.3, 1); N = [(Bam((.55 + x, .9 + y, 0), H * h, .12, 1.15, 1.2, 5 + i), h) for i, (x, y, h) in enumerate(((-.6, .5, .55), (.6, .6, .66), (.1, 1.0, .45), (-.95, .9, .35))[:n])]; return b, N
def s_month():
    """Up, up, up."""
    garden(); b, N = tower(); M = cloud_mat(); [cloud((x, y, z), s, M, i) for i, (x, y, z, s) in enumerate(((-5, 9, 17, 2.2), (6, 12, 22, 2.6), (-4, 10, 27, 2.0), (5, 9, 30, 2.2)))]; cam = Cam(26)
    def f(t, D): k = min(1, t / (.92 * D)); k = k * k * (3 - 2 * k); H = 5 + 25.5 * k; b.set(H); [c.set(min(H * .9, 30.5 * h)) for c, h in N]; b.g.rotation_euler.y = .006 * math.sin(t * 9); z = H - 1.6; cam.put((lerp(.9, -1.6, k), -7.5 - 1.5 * k, z - .8), (.55, .9, z + .2), None, .01, t)
    return f
def s_stops():
    """The tip strains, and stops."""
    sky('#2f7be0', '#7fc0f8', '#e4f4ff', .9); sun((.85, 0, .6), 4.4, '#fff0d8', .015); M = cloud_mat(); [cloud((x, y, z), s, M, i) for i, (x, y, z, s) in enumerate(((-.9, 3.0, 5.0, 1.7), (1.2, 3.3, 5.1, 1.8), (0, 2.6, 5.5, 1.7), (-5, 20, 1, 4), (6, 24, -2, 4)))]; b = Bam((0, 0, -3), 6.4, .15, .8, 1.0); G = glints(8, '#c8f08a', .03); fill((0, -1.5, 1.5), 90, -4); cam = Cam(34)
    def f(t, D): k = ease(t / .45); s = math.sin(t * 42) * (.35 < t < .95); b.set(4.6 + .85 * k + .05 * s * .5); b.g.rotation_euler.y = .012 * s + .0; d = ease((t - .98) / .25); b.t.rotation_euler.y = .75 * d + .15 * math.sin((t - 1.2) * 12) * d * math.exp(-max(0, t - 1.2) * 4); b.t.scale = (1 + .15 * d, 1, 1 - .12 * d); burst(G, (0, -.2, 2.5), t, .97, .7, .5); cam.put((.5, -6.2, 1.6), (.0, 0, 2.35), None, .004 + .01 * (.35 < t < .95), t)
    return f
def s_tall():
    """The whole thing, and the gap."""
    garden(fence_=True, flowers=False); b, N = tower(); b.set(30.5); [c.set(30.5 * h) for c, h in N]; M = cloud_mat(); [cloud((.5 + x, 2 + y, 38.5 + z), s, M, i) for i, (x, y, z, s) in enumerate(((-4.5, 0, 0, 3.4), (4.5, .5, .3, 3.4), (0, .8, -.2, 3.8), (-1.5, 3, .6, 3.5), (2, 3, .8, 3.5)))]; p = giant('wow', 4.2); place(p, .5, 3.2, pi, 36.6); nolegs(p); [arm(p, i, 1.0, -.1, .7) for i in (0, 1)]; p['head'].rotation_euler.x = -.35; p['body'].rotation_euler.x = -.25; j = jack(); place(j, -.9, -.6, 0); j['head'].rotation_euler.x = .5; cam = Cam(25)
    def f(t, D): b.g.rotation_euler.y = .004 * math.sin(t * 2); k = ease(t / 1.7); cam.put(lerp((3.5, -25, 11), (2.5, -35, 15), k), (.5, 1, lerp(17, 21.5, k)), None, .01, t)
    return f
def s_up():
    """From above: Jack looks up."""
    garden(); b, N = tower(20, 2); b.set(4.2); [c.set(3.2) for c, h in N]; p = jack('wow'); q = sis(); fill((-.4, -.6, 2), 80); cam = Cam(30)
    def f(t, D): place(p, -.35, -.35, pi - .1); place(q, -.98, .05, pi - .15); k = ease(t / .4); [setattr(x['head'], 'rotation_euler', (-.1 + .75 * k, 0, 0)) for x in (p, q)]; arm(p, 1, 2.1, -.25, 1.5); arm(p, 0, .1, .1, .2); [arm(q, i, .2, .1, .3) for i in (0, 1)]; blink_p(p, t, (.8,)); cam.put(lerp((-.2, -2.6, 4.2), (-.2, -2.3, 3.8), ease(t / D)), (-.35, .15, .85), None, .004, t)
    return f
def nolegs(p): [setattr(o, 'hide_render', True) for l in p['legs'] for o in l.children_recursive]
def peek(face, shirt='#ffffff'):
    """The giant leaning over the edge of his cloud, seen from just below."""
    sky('#2f7be0', '#7fc0f8', '#e4f4ff', .9); sun((.75, 0, .5), 3.8, '#fff0d8', .02); M = cloud_mat(); [cloud((x, y, z), s, M, i + 3) for i, (x, y, z, s) in enumerate(((-.95, -.05, -.18, .75), (.95, -.05, -.18, .75), (0, -.02, -.30, .8), (-1.6, .5, .05, 1.0), (1.6, .5, .05, 1.0), (0, .4, -.35, 1.0), (-3, 12, 3, 2.5), (3.5, 14, 1, 2.5)))]; p = giant(face, shirt=shirt); place(p, 0, .75, pi, -.92); nolegs(p); p['body'].rotation_euler.x = -.42; return p
def s_down():
    """The giant looks down."""
    p = peek('wow'); fill((0, -1.5, .5), 90, -3); tip = Bam((.95, -.6, -3.2), 3, .07, .42, .5); tip.set(2.1); cam = Cam(38)
    def f(t, D): k = ease(t / .4); p['root'].location.z = lerp(-1.6, -.92, k); [arm(p, i, 1.0, -.15, .8) for i in (0, 1)]; p['head'].rotation_euler = (-.10 - .12 * k, .05 * math.sin(t * 3), .12); blink_p(p, t, (.75,)); cam.put(lerp((.12, -2.7, -.25), (.05, -2.35, -.20), ease(t / D)), (0, 0, .46), None, .004, t)
    return f
def s_ask():
    """Jack shouts up."""
    garden(); b, N = tower(20, 3); b.set(20); [c.set(20 * h) for c, h in N]; p = jack(); q = sis(); fill((-.4, -.8, 1.2), 70); cam = Cam(32); mo = mat('amouth', '#4a1020', .5); m = ball((.045, .02, .04), (0, .158, .088), mo, p['head'], seg=20)
    def f(t, D): place(p, -.30, -.1, pi - .15); place(q, -.95, .15, pi + .2); o = t < 1.5; m.scale = (1, 1, .5 + .9 * abs(math.sin(t * 12))) if o else (.6, .5, .3); p['head'].rotation_euler = (.38 + .05 * math.sin(t * 12) * o, 0, .1); [arm(p, i, 2.0, -.12, 1.35) for i in (0, 1)]; q['head'].rotation_euler = (.30, 0, 0); [arm(q, i, .3, .15, .6) for i in (0, 1)]; blink_p(p, t, (.9, 1.7)); blink_p(q, t, (.6,)); cam.put(lerp((-.1, -3.2, .42), (-.2, -2.9, .45), ease(t / D)), (-.35, .2, 1.05), None, .004, t)
    return f
def s_works():
    """That's not how it works."""
    p = peek('wow'); fill((0, -1.5, .5), 90, -3); cam = Cam(40)
    def f(t, D): w = math.sin(t * 9); [arm(p, i, 1.35 + .2 * w * (1 if i else -1), .35, .9) for i in (0, 1)]; p['head'].rotation_euler = (-.20 + .05 * math.sin(t * 13), .06 * w, .28 * math.sin(t * 7.5)); blink_p(p, t, (.5, 1.2)); cam.put(lerp((.1, -2.5, -.22), (.0, -2.2, -.18), ease(t / D)), (0, 0, .48), None, .006, t)
    return f
def basket(): g = empty(); W = mat('bkw', '#d89a4a', .9, bump=1, bump_scale=40, vary=.2); lathe([(0, 0), (.18, 0), (.25, .22), (.235, .22), (.17, .02), (0, .02)], W, parent=g); _torus(.245, .022, (0, 0, .22), W, g); tube([(-.24, 0, .22), (-.18, 0, .46), (0, 0, .56), (.18, 0, .46), (.24, 0, .22)], .016, W, g); rp = mat('rop', '#f0d8a0', .9, bump=.8, bump_scale=60); tube([(0, 0, .55), (0, 0, 14)], .018, rp, g); _torus(.04, .016, (0, 0, .57), rp, g, (pi / 2, 0, 0)); box((.34, .28, .01), (0, 0, .19), mat('ckd', '#ffffff', .9), (0, 0, .5), g); return g
def s_rope():
    """A basket comes down."""
    garden(); b, N = tower(20, 3); b.set(20); [c.set(20 * h) for c, h in N]; p = jack(); q = sis('happy'); g = basket(); fill((-.2, -.8, 1.3), 75); cam = Cam(30)
    def f(t, D): place(p, -.62, .0, pi + .55); place(q, -1.15, .35, pi + .5); z = lerp(3.6, .95, ease(t / 1.6)); g.location = (.08 + .06 * math.sin(t * 2.6), -.1, z); g.rotation_euler = (0, .05 * math.sin(t * 2.6), .3); k = ease((t - .7) / .4); p['head'].rotation_euler = (.5 * (1 - ease((t - .6) / .9)), 0, .35); q['head'].rotation_euler = (.5 * (1 - ease((t - .6) / .9)), 0, .3); [arm(p, i, .3 + .9 * k, -.05, .5) for i in (0, 1)]; [arm(q, i, .3 + 2.1 * k, .1 - .6 * k, .3) for i in (0, 1)]; q['root'].location.z = .08 * abs(math.sin(t * 9)) * k; blink_p(p, t, (1.1,)); cam.put(lerp((.1, -4.2, 1.0), (-.15, -3.7, 1.15), ease(t / D)), (-.28, 0, lerp(1.5, 1.12, ease(t / 1.6))), None, .004, t)
    return f
def s_sand():
    """A sandwich goes up."""
    garden(); b, N = tower(20, 3); b.set(20); [c.set(20 * h) for c, h in N]; p = jack(); g = basket(); sw = sandw(1.15); fill((-.2, -.8, 1.3), 75); cam = Cam(34)
    def f(t, D): place(p, -.55, .0, pi + .6); k = ease((t - .1) / .5); u = max(0, t - .95); z = .80 + 1.5 * u * u; g.location = (.12, -.1, z); g.rotation_euler = (0, .03 * math.sin(t * 4), .3); sw.location = lerp((-.28, -.28, .92), (.12, -.1, z + .20), k); sw.location.z += .20 * math.sin(pi * k); sw.rotation_euler = (.12, -.2, .5); w = ease((t - .9) / .2); [arm(p, i, 1.15 + (1.2 + .2 * math.sin(t * 12)) * w * (i == 1), -.05 - .35 * w * (i == 1), .4) for i in (0, 1)]; p['head'].rotation_euler = (.45 * ease((t - 1.1) / .5), 0, .35); blink_p(p, t, (.7, 1.6)); cam.put(lerp((.15, -3.3, 1.05), (-.05, -3.5, 1.1), ease(t / D)), (-.18, 0, 1.08 + .25 * ease((t - 1.1) / .8)), None, .004, t)
    return f
def s_cta():
    """A very small sandwich, a very happy giant."""
    loft(9, False); v = dine(); p = giant(shirt='#ffffff'); chair_(0, .90); v.location.x = .62; sw = sandw(.42); sw.location = (-.20, -.16, .80); bt = empty((0, .15, .505), p['body']); R_ = mat('bow', '#e8433a', .6); [cyl(.050, .09, (q * .05, .0, 0), R_, .012, bt, (0, -q * pi / 2, 0)) for q in (1, -1)]; ball(.022, (0, .01, 0), R_, bt); pl = cyl(.24, .02, (-.20, -.16, .79), mat('plt', '#ffffff', .2, coat=.7)); b = Bam((-.80, .95, -.3), 2.4, .06, .30, .36); fill((0, -1, 1.4), 95); G = glints(10); cam = Cam(38)
    def f(t, D): place(p, 0, .80, pi); sit(p); p['root'].location.z = -.36; arm(p, 0, .85, -.1, 1.0); a = .2 * math.sin(t * 9); arm(p, 1, 2.5, -.45 + a, .3); k = ease((t - 1.9) / .25); p['head'].rotation_euler = (.02, .06 * math.sin(t * 3), .45 * k); b.set(.25 + 1.55 * ease((t - 1.6) / 1.2)); b.g.rotation_euler.y = .03 * math.sin(t * 14) * (t > 1.6); blink_p(p, t, (.7, 1.8, 2.7)); cam.put(lerp((.15, -3.6, 1.5), (-.02, -3.1, 1.45), ease(t / D)), (-.08, .4, 1.14), None, .004, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
