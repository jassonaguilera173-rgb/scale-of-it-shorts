"""Episode: He Wished for a Million Dollars. In Pennies.  Usage: python pennies.py SHOT OUT_DIR [first] [last] [step] [--draft]
Ray, the clerk and the genie all face +Y at yaw 0 (pi = towards the camera). Coins are drawn far bigger than life so they read on a phone."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from kit2 import surface, forest
from people import beard
from penguin import paint, board
from bees import face_
from tooth import glints, burst, gold, place, hnd, fill
from lemon import mural
FPS = 24
SHOTS = {'bury': 3.292, 'asked': 2.542, 'lamp': 2.417, 'rub': 1.042, 'genie': 1.25, 'wish': 1.917, 'coins': 1.25, 'whatever': 1, 'plink': 1.958, 'all': 1.417, 'mountain': 3.458, 'tons': 2.75, 'stack': 3.583, 'bank': 1.208, 'count': 1.208, 'years': 3.958, 'worst': 1.292, 'mint': 4.167, 'lost': 2.375, 'change': 1.833, 'cta': 3.292}
FAST = {'bury', 'all', 'plink', 'mint', 'bank'}
# ---------- coins ----------
COP = ('#d07a3c', '#b8622c', '#e09450')
def cop(i): return mat('cop%d' % i, COP[i % 3], .34, .45, coat=.35, emit=.10)
def coins(P, N, r=.14, th=.16, seed=1, par=None, seg=16):
    """One mesh per shade holding every coin in P, each facing along its normal in N."""
    P, N = np.asarray(P, float), np.asarray(N, float); N = N / np.linalg.norm(N, axis=1, keepdims=True); R = np.random.RandomState(seed); A = np.where(np.abs(N[:, [2]]) > .9, [[1., 0, 0]], [[0, 0, 1.]]); U = np.cross(N, A); U /= np.linalg.norm(U, axis=1, keepdims=True); V = np.cross(N, U); a = np.linspace(0, 2 * pi, seg, endpoint=False); c, s = np.cos(a), np.sin(a); h = th * r
    prof = [(.0, -h), (.95, -h), (1., -h * .7), (1., h * .7), (.95, h), (.80, h), (.76, h * .55), (.0, h * .55)]; L = np.array([[(0, 0, z)] if q == 0 else [(q * r * c[j], q * r * s[j], z) for j in range(seg)] for q, z in prof], dtype=object); loc = np.array([v for ring in L for v in ring], float); n = len(loc); F = []; st = [0]; [st.append(st[-1] + len(x)) for x in L]
    for k in range(7):
        for j in range(seg):
            b = (j + 1) % seg; F.append((st[k], st[k + 1] + b, st[k + 1] + j) if k == 0 else (st[k] + j, st[k] + b, st[k + 1]) if k == 6 else (st[k] + j, st[k] + b, st[k + 1] + b, st[k + 1] + j))
    sh = R.randint(0, 3, len(P)); O = []
    for i in range(3):
        I = np.where(sh == i)[0]
        if not len(I): continue
        X = P[I][:, None, :] + loc[None, :, [0]] * U[I][:, None, :] + loc[None, :, [1]] * V[I][:, None, :] + loc[None, :, [2]] * N[I][:, None, :]; me = bpy.data.meshes.new('coins'); me.from_pydata(X.reshape(-1, 3).tolist(), [], [tuple(v + n * k for v in f) for k in range(len(I)) for f in F]); me.materials.append(cop(i)); o = bpy.data.objects.new('coins', me); bpy.context.collection.objects.link(o); o.parent = par; O.append(o)
    return O
def penny(r=.14, par=None, i=0, star=False):
    g = empty(parent=par); coins([(0, 0, 0)], [(0, 0, 1)], r, seed=(1, 5, 0)[i % 3], par=g, seg=40)
    if star: from tooth import star5; s = star5(g, (0, 0, r * .10), r * .48, cop(2)); s.rotation_euler.x = pi / 2
    return g
def heap(H, R_, n, r=.14, seed=1, par=None, sq=1.0, pw=1.5):
    """A rounded hill of pennies, standing on z = 0 of its own rig. Returns (rig, height function)."""
    g = empty(parent=par); hf = lambda x, y: H * max(-.1, 1 - (math.hypot(x, y / sq) / R_) ** pw) * (1 + .10 * noise.noise(Vector((x * 1.3 / max(.3, R_ * .3), y * 1.3 / max(.3, R_ * .3), seed)))); o = surface(hf, np.linspace(-R_ * 1.03, R_ * 1.03, 70), np.linspace(-R_ * sq * 1.03, R_ * sq * 1.03, 70), mat('hpb', '#8a4420', .6, .3), 'heap'); o.parent = g; rn = random.Random(seed); P, N = [], []
    while len(P) < n:
        x, y = rn.uniform(-R_, R_), rn.uniform(-R_ * sq, R_ * sq); z = hf(x, y)
        if z < 0: continue
        e = .05 * R_; nx, ny = (hf(x - e, y) - hf(x + e, y)) / (2 * e), (hf(x, y - e) - hf(x, y + e)) / (2 * e); P.append((x, y, z + r * .12)); N.append((nx + rn.gauss(0, .32), ny + rn.gauss(0, .32), 1))
    coins(P, N, r, seed=seed, par=g, seg=12); return g, hf
class Rain:
    """Blocks of tumbling coins that fall for ever."""
    def __init__(s, w, d, h, n, r=.14, v=9, c=(0, 0), seed=1, k=3):
        R = random.Random(seed); s.h, s.v, s.B = h, v, []
        for b in range(k): g = empty(); coins([(c[0] + R.uniform(-w, w), c[1] + R.uniform(-d, d), R.uniform(0, h)) for _ in range(n // k)], [(R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1) + .01) for _ in range(n // k)], r, seed=b, par=g, seg=12); s.B.append((g, 1 + .22 * b))
    def fall(s, t, t0=0, top=12):
        for b, (g, _) in enumerate(s.B):
            z = top + b * s.h - s.v * (t - t0)
            while z < -s.h: z += len(s.B) * s.h
            g.location = (0, 0, z)
# ---------- cast ----------
def ray(face='happy', s=.98): p = person(skin='#eebc94', hair='#5a3418', shirt='#2f8fe0', pants='#3a4258', shoes='#f4f4f4', style='messy', face=face, scale=s, head=1.34); lids(p); stand(p); return p
def clerk(face='happy'): p = person(skin='#8a5a3c', hair='#1c1412', shirt='#f4f0e4', pants='#3a3a4a', shoes='#22222a', style='bun', face=face, scale=.96, head=1.32, glasses=True, collar='#ffffff'); lids(p); stand(p); V = mat('vst', '#2f8a5a', .8, sheen=.4); o = lathe([(.172, .02), (.186, .18), (.196, .36), (.19, .44), (.18, .44), (.17, .1)], V, parent=p['body'], seg=40); o.scale = (1.02, .70, 1); return p
def genie(s=1.0):
    """Purple, polite, and an accountant at heart. Root is the tip of the tail."""
    M = mat('gni', '#8a4ae0', .42, coat=.4, sheen=.3, emit=.10); G = gold(); root = empty(name='genie'); root.scale = (s,) * 3; b = empty(parent=root); i_ = empty(parent=b); i_.rotation_euler.z = pi
    o = blob([((0, 0, 1.12), (.27, .17, .20)), ((0, 0, .96), (.22, .15, .20)), ((0, -.02, .80), (.19, .15, .15)), ((.20, 0, 1.18), (.09, .09, .08)), ((-.20, 0, 1.18), (.09, .09, .08))], .018, 6, 'gnb'); o.data.materials.append(M); o.parent = i_; tl = tube([(0, 0, .80), (.02, .0, .58), (-.10, .02, .36), (.07, .0, .16), (0, 0, .0)], .165, M, i_, [1.0, .86, .60, .34, .04]); sa = _torus(.185, .035, (0, 0, .72), mat('gns', '#ff5a7a', .6, sheen=.5), i_); sa.scale = (1, .82, 1.1)
    h = empty((0, 0, 1.52), i_); ball((.205, .195, .215), (0, 0, 0), M, h, seg=40); pu, ey = face_(h, .20, .0); [ball((.035, .03, .06), (q * .205, 0, .0), M, h, seg=16) for q in (1, -1)]; [_torus(.026, .007, (q * .215, 0, -.07), G, h, (0, pi / 2, 0)) for q in (1, -1)]; ball((.032, .03, .07), (0, -.165, -.215), mat('gnh', '#2a1440', .7), h, (.3, 0, 0), 16)
    V = mat('vsr', '#2fd07a', .12, coat=1, emit=.25); V.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .75; _torus(.192, .024, (0, .01, .095), mat('vsb', '#1e6a44', .6), h, (.14, 0, 0)); br_ = ball((.185, .175, .014), (0, -.20, .100), V, h, (.28, 0, 0), 28); ball((.060, .060, .075), (0, .03, .255), mat('gnh', '#2a1440', .7), h, seg=18); _torus(.042, .015, (0, .03, .205), G, h); ball((.045, .05, .05), (.0, .05, .335), mat('gnh', '#2a1440', .7), h, seg=16); K = mat('gfr', '#20182a', .3); [_torus(.070, .007, (q * .084, -.185, .025), K, h, (pi / 2, 0, q * .3)) for q in (1, -1)]; A, E_ = [], []
    for q in (1, -1): a = empty((q * .275, 0, 1.20), b); A.append(a); tube([(0, 0, .02), (q * .03, 0, -.12), (q * .03, 0, -.25)], .062, M, a, [1.15, 1, .9]); e = empty((q * .03, 0, -.25), a); E_.append(e); tube([(0, 0, .02), (0, 0, -.12), (0, 0, -.21)], .050, M, e, [1.05, 1, .85]); cyl(.056, .06, (0, 0, -.18), G, parent=e); ball((.048, .052, .062), (0, .006, -.262), M, e, seg=20)
    return dict(root=root, body=b, head=h, arms=A, elbows=E_, pup=pu, eyes=ey, tail=tl)
def gput(g, t, x, y, z, yaw=pi, bl=()): g['root'].location = (x, y, z + .035 * math.sin(t * 3.2)); g['root'].rotation_euler = (0, .03 * math.sin(t * 2.3), yaw); k = max([max(0, 1 - abs(t - b) / .09) for b in bl] + [0]); [setattr(e, 'scale', (1, 1, max(.08, 1 - k))) for e in g['eyes']]
def lamp_(s=1.0, par=None): g = empty(parent=par); g.scale = (s,) * 3; G = gold(); o = lathe([(0, .0), (.11, .0), (.10, .025), (.045, .05), (.06, .065), (.17, .12), (.185, .165), (.13, .215), (.06, .235), (.05, .25), (.065, .262), (.03, .30), (.018, .315), (.026, .335), (0, .355)], G, parent=g); o.scale.y = .72; tube([(.15, 0, .15), (.25, 0, .16), (.31, 0, .215), (.36, 0, .225)], .042, G, g, [1.1, .85, .6, .65]); _torus(.065, .014, (-.215, 0, .165), G, g, (pi / 2, 0, 0)); return g
def puffs(n=9, col='#c8a0ff', r=.2): M = mat('pfs' + col, col, 1.0, sss=.3, emit=.35); return [nosh(ball(r, (0, 0, -99), M, seg=18)) for _ in range(n)]
def smoke_(P, t, c, t0, s=.5, life=.8): [(setattr(o, 'location', Vector(c) + Vector((math.cos(2.4 * i) * s * ease(q) * (.5 + .5 * (i % 3) / 2), -.05 + .2 * math.sin(2.4 * i), s * .5 * math.sin(2.4 * i) * ease(q) + .5 * s * q)) if 0 < q < 1 else (0, 0, -99)), setattr(o, 'scale', (max(.01, (.35 + .9 * ease(q * 2)) * (1 - q ** 2)),) * 3)) for i, o in enumerate(P) for q in [(t - t0) / life - .04 * (i % 4)]]
def bill(par=None, s=1.0): g = empty(parent=par); g.scale = (s,) * 3; box((.34, .012, .15), (0, 0, 0), mat('bll', '#8ac88a', .8, emit=.08), parent=g); box((.30, .014, .11), (0, 0, 0), mat('bl2', '#c4e8b8', .8, emit=.08), parent=g); text('$1', .085, (0, -.010, 0), mat('bl3', '#2a6a3a', .7), (pi / 2, 0, 0), g, .002); return g
# ---------- places ----------
def yard(k='day', hs=True, x=2.3, y=12):
    sky(*DAY, .95); sun((.80, 0, .62), 4.4, '#fff0d0', .012); box((240, 240, .1), (0, 70, -.05), mat('mdw', '#62b040', .95, bump=.9, bump_scale=3, vary=.3)); g = empty()
    if hs: house((x, y, 0), '#f4d27a', '#4a6a9a', g, seed=4)
    forest([(-7.5, 9, 0), (7.6, 10, 0), (10, 15, 0), (-11, 16, 0), (-4, 22, 0), (5, 24, 0)], 6, ('#4f9a3a', '#5aae40', '#3f8a34')); W = mat('pkt', '#ffffff', .6); [box((.11, .05, .8), (q * (5.2 + .32 * i), 3.2, .4), W, bevel=.02) for q in (1, -1) for i in range(22)]; [box((7.2, .04, .08), (q * 8.6, 3.24, z), W) for q in (1, -1) for z in (.25, .58)]; M = cloud_mat(); [cloud(l, s, M, i) for i, (l, s) in enumerate((((-9, 34, 14), 3.4), ((8, 38, 17), 4), ((1, 45, 23), 4.4)))]; return g
def bankroom():
    expo(.25); sky('#3a4a6a', '#5a6a8a', '#6a7a9a', .7); W = mat('bkw', '#e8dcc0', .8, bump=.1); box((9, .1, 5), (0, 2.2, 2.5), W); box((9, .08, 1.0), (0, 2.14, .5), mat('bkg', '#2f6a5a', .6, coat=.2)); [cyl(.20, 3.6, (q * 1.75, 1.95, 1.8), mat('bkp', '#f8f2e4', .5)) for q in (1, -1)]; box((9, 9, .05), (0, -1.5, -.025), checker('bkf', '#f0e8d8', '#b89a7a', 1.6)); C = mat('bkc', '#8a5230', .45, bump=.25, bump_scale=6, coat=.35, vary=.15); box((2.9, .62, 1.0), (0, .62, .50), C, bevel=.02); box((3.1, .78, .07), (0, .60, 1.03), mat('bkt', '#3a2a24', .2, coat=.8), bevel=.02); [box((.62, .03, .66), (-1.02 + 1.02 * i, .30, .50), mat('bkc2', '#a4683e', .45, coat=.35), bevel=.02) for i in range(3)]
    B = board([('BANK', 1.0)], (1.3, .36), (0, 2.05, 2.62), '#2f6a5a', 0, .25, '#ffe08a'); area((1.9, -3.4, 3.2), (0, .5, 1.1), 2.6, 130, '#fff0dc'); area((-2.4, -2.2, 2.6), (0, 1, 1), 2.0, 45, '#cfe0ff'); return B
# ---------- shots ----------
def s_bury():
    """Hook: a house goes under."""
    yard(x=0, y=6.5); g, hf = heap(11, 9.5, 9000, .20, 3, sq=.80, pw=1.9); g.location = (0, 5.2, 0); R1 = Rain(6.0, 2.5, 12, 1500, .18, 15, (0, 1.0), 2); p = ray('wow'); cam = Cam(32); bx = []
    def f(t, D): k = max(0, min(1, (t - .1) / 2.6)) ** .85; g.location.z = -11.0 + 10.6 * k; R1.fall(t, -.25, 7); place(p, -1.9, -1.6 - 1.5 * ease((t - 1.5) / 1.5), pi + 2.75 * (1 - ease((t - 1.4) / .3)), .05 * abs(math.sin(t * 12)) * (t > 1.5)); [arm(p, i, 2.6 + .2 * math.sin(t * 16 + i), -.25, .2) for i in (0, 1)]; t > 1.5 and [setattr(p['legs'][i], 'rotation_euler', (.6 * math.sin(t * 13 + pi * i), 0, 0)) for i in (0, 1)]; blink_p(p, t, (2.2,)); cam.put(lerp((1.2, -9.5, 1.9), (.4, -11.5, 2.4), ease(t / D)), (.0, 4, lerp(3.6, 4.1, ease(t / D))), None, .05, t, .01 * math.sin(t * 17))
    return f
def s_asked():
    """Technically."""
    yard(hs=False); g, hf = heap(1.5, 4.2, 5200, .115, 5, sq=.8); g.location = (-.1, .9, 0); p = ray('sad'); place(p, -.45, .25, pi, .18); q = genie(.95); cam = Cam(40); S = []
    def f(t, D): arm(p, 0, .9, .5, .9); arm(p, 1, .9, .5, .9); p['head'].rotation_euler = (-.10, 0, .55 * ease((t - .5) / .3) * 1); gput(q, t, .58, .25, .78, pi - .30, (.7, 1.9)); k = ease((t - .6) / .25) * (1 - ease((t - 1.9) / .3)); [arm(q, i, .35 + .55 * k, .35 + .55 * k, .8 + .6 * k) for i in (0, 1)]; q['head'].rotation_euler = (0, .16 * k, -.35); blink_p(p, t, (.35, 1.5, 1.7)); cam.put(lerp((.15, -3.9, 1.9), (.05, -3.3, 1.9), ease(t / D)), (.05, .2, 1.62), None, .005, t)
    return f
def s_lamp():
    """Earlier. Something shiny in the flower bed."""
    yard(); p = ray(); l = lamp_(1.3); l.location = (.55, -1.0, .0); l.rotation_euler = (.0, -.25, .3); box((.9, .5, .10), (.55, -.95, .0), mat('dirt', '#6a4526', .95, bump=1, bump_scale=8), bevel=.04); G = glints(8); cam = Cam(36); D_ = mat('dpt', '#ffffff', .8); Y = mat('dpy', '#ffc81e', .7); [(cyl(.012, .22, (x, y, .11), mat('stem', '#3f8a34', .8)), [ball((.045, .018, .045), (x + .05 * math.cos(a), y - .01, .24 + .05 * math.sin(a)), D_, seg=10) for a in np.linspace(0, 5.2, 6)], ball((.03, .02, .03), (x, y - .02, .24), Y, seg=10)) for x, y in ((.12, -.9), (.98, -.85), (1.2, -.6), (-.1, -.5))]
    def f(t, D): k = min(1, t / 1.1); x = lerp(-1.7, .05, k); z = walk(p, t) if k < 1 else 0; place(p, x, -.45, lerp(-pi / 2, -pi + .5, ease((t - 1.0) / .25)) if 1 else 0, z); k2 = ease((t - 1.15) / .3); k > .99 and (stand(p), arm(p, 0, .3, .12, .5), arm(p, 1, 1.2 * k2, .2, .5)); p['body'].rotation_euler.x = .0 - .25 * k2; p['head'].rotation_euler = (-.30 * k2, 0, 0); blink_p(p, t, (1.35, 1.55)); burst(G, (.6, -1.15, .35), t, .9, .35, .7); cam.put(lerp((.3, -5.0, 1.3), (.35, -3.9, 1.15), ease(t / D)), (.15, -.5, lerp(1.05, .88, ease(t / D))), None, .005, t)
    return f
def s_rub():
    """Rub, rub."""
    yard(); p = ray(); place(p, 0, 0, pi); l = lamp_(.80); S = puffs(7, '#c8a0ff', .07); G = glints(8); cam = Cam(50)
    def f(t, D): w = math.sin(t * 20); arm(p, 0, 1.05, -.15, .75); arm(p, 1, 1.15 + .05 * w, -.30 + .14 * w, .80); l.location = (-.02, -.44, 1.02 + .012 * abs(w)); l.rotation_euler = (0, .06 * w, .1); p['head'].rotation_euler = (-.24, 0, 0); blink_p(p, t, (.3,)); smoke_(S, t, (.28, -.44, 1.22), .45, .18, .9); burst(G, (0, -.55, 1.15), t, .15, .4, .7); cam.put(lerp((.10, -2.9, 1.5), (.05, -2.5, 1.45), t / D), (.06, 0, 1.28), None, .01, t)
    return f
def s_genie():
    """Poof."""
    yard(); p = ray('wow'); place(p, -.58, .1, pi + .75); l = lamp_(1.25); l.location = (.33, -.15, .0); q = genie(1.12); S = puffs(16, '#c8a0ff', .26); G = glints(16); cam = Cam(38)
    def f(t, D): k = ease((t - .12) / .4); o = 1 + .25 * math.exp(-max(0, t - .5) * 6) * math.sin((t - .5) * 22); gput(q, t, .78 - .05 * k, -.15, .28, pi - .25, (1.2,)); q['root'].scale = (1.12 * max(.02, k) / math.sqrt(o), 1.12 * max(.02, k) / math.sqrt(o), 1.12 * max(.02, k) * o); k2 = ease((t - .55) / .25); [arm(q, i, .3 + .2 * k2, lerp(.1, 1.35, k2), .2) for i in (0, 1)]; smoke_(S, t, (.80, -.1, .75), .0, .75, .9); burst(G, (.85, -.4, 1.5), t, .45, .9, .7); [arm(p, i, .9, .55, 1.4) for i in (0, 1)]; p['body'].rotation_euler.x = .12 * k; p['head'].rotation_euler = (.12, 0, 0); blink_p(p, t, (.9,)); cam.put(lerp((.15, -4.4, 1.45), (.1, -4.0, 1.5), ease(t / D)), (.10, 0, 1.22), None, .02 + .03 * math.exp(-abs(t - .2) * 8), t)
    return f
def s_wish():
    """One wish. A million dollars."""
    yard(); p = ray(); place(p, -.48, .05, pi + .6); l = lamp_(1.25); l.location = (.18, -.05, 0); q = genie(1.0); cam = Cam(42)
    def f(t, D): gput(q, t, .58, -.05, .30, pi - .45, (.9,)); a = ease((t - .05) / .2) * (1 - ease((t - .75) / .2)); arm(q, 1, lerp(.4, 1.9, a), lerp(.25, .0, a), lerp(.9, .6, a)); arm(q, 0, .4, .3, .9); b = ease((t - .85) / .2); j = .10 * abs(math.sin((t - .9) * 8)) * b; p['root'].location.z = j; [arm(p, i, lerp(.1, 2.7, b), lerp(.1, -.55, b), lerp(.2, .25, b)) for i in (0, 1)]; p['head'].rotation_euler = (.10 * b, 0, .15); q['head'].rotation_euler = (0, .12 * a, -.15); blink_p(p, t, (.5,)); cam.put(lerp((.05, -4.2, 1.4), (.0, -3.8, 1.4), ease(t / D)), (.05, 0, 1.22), None, .005, t)
    return f
def s_coins():
    """Cash or coins?"""
    yard(); q = genie(1.1); cam = Cam(46); b = bill(None, 1.25); c = penny(.13, None, 0, True)
    def f(t, D): gput(q, t, 0, 0, .1, pi, (1.0,)); k = ease((t - .05) / .2); j = ease((t - .45) / .2); arm(q, 1, lerp(.3, 1.2, k), -.55, .75); arm(q, 0, lerp(.3, 1.2, j), -.55, .75); b.location = hnd(q, 1, .30) + Vector((0, -.05, .10)); b.rotation_euler = (0, .1 * math.sin(t * 6), .1); c.location = hnd(q, 0, .30) + Vector((0, -.05, .14 + .02)); c.rotation_euler = (pi / 2, 0, 2.5 * t * j); q['head'].rotation_euler = (0, lerp(.16, -.16, j), 0); cam.put(lerp((.04, -3.4, 1.72), (.04, -3.1, 1.70), t / D), (0, 0, 1.50), None, .004, t)
    return f
def s_whatever():
    """Three famous last syllables."""
    yard(); p = ray(); place(p, .0, 0, pi); cam = Cam(48)
    def f(t, D): w = ease((t - .08) / .18); arm(p, 0, lerp(.3, 1.3, w), .45 + .45 * math.sin(t * 13) * w, 1.1); arm(p, 1, .15, .2, .4); p['head'].rotation_euler = (.14 * w, .10 * math.sin(t * 7), .25 * w); blink_p(p, t, (.45, .6)); cam.put(lerp((.05, -2.6, 1.5), (0, -2.35, 1.5), t / D), (0.04, 0, 1.36), None, .004, t)
    return f
def s_plink():
    """One. Then another."""
    yard(); p = ray(); place(p, 0, 0, pi); C = [penny(.11, None, i) for i in range(2)]; cam = Cam(44); G = glints(8)
    def f(t, D):
        for c, t0, sx in zip(C, (.42, 1.25), (1, -1)):
            u = t - t0; z0 = 1.90
            if u < 0: c.location = (0.0, -.10, z0 + 4.5 * (-u) * (1 + 1.2 * -u)); c.rotation_euler = (u * 14, 0, 0)
            else: c.location = (sx * .9 * u, -.10 - .5 * u, max(.03, z0 + 2.0 * u - 4.9 * u * u)); c.rotation_euler = (u * 16, u * 5, 0)
        h = max(math.exp(-(t - a) * 9) * (t > a) for a in (.42, 1.25)); p['head'].location.z = .545 - .035 * h; lk = ease((t - .65) / .2) * (1 - ease((t - 1.1) / .1)); up = ease((t - 1.45) / .25); p['head'].rotation_euler = (-.25 * lk + .42 * up - .1 * h, 0, .35 * lk); arm(p, 0, .15 + 2.3 * ease((t - .5) / .2) * (1 - ease((t - 1.0) / .2)), -.1, .9); blink_p(p, t, (.42, 1.25)); burst(G, (0, -.2, 1.95), t, .42, .3, .35); cam.put(lerp((.05, -3.3, 1.5), (.0, -2.9, 1.5), ease(t / D)), (0, 0, 1.36), None, .004, t)
    return f
def s_all():
    """All of them."""
    yard(); p = ray('wow'); g, hf = heap(1.1, 3.6, 4200, .115, 7, sq=.8); R1 = Rain(2.2, 1.2, 6, 700, .11, 8, (0, .5), 4); place(p, 0, 0, pi); cam = Cam(36)
    def f(t, D): g.location = (0, .4, -1.2 + .85 * ease(t / 1.9)); R1.fall(t, -.1, 3.2); [arm(p, i, 2.7, -.55, 1.5) for i in (0, 1)]; p['body'].rotation_euler.x = -.10 + .03 * math.sin(t * 20); p['head'].rotation_euler = (-.12, 0, .12 * math.sin(t * 9)); blink_p(p, t, (.3, .9, 1.4)); cam.put(lerp((.1, -4.0, 1.5), (.0, -4.6, 1.7), ease(t / D)), (0, 0, 1.25), None, .04, t)
    return f
def s_mountain():
    """A hundred million."""
    yard(); g, hf = heap(11.5, 13, 9000, .26, 9, sq=.7, pw=1.35); g.location = (0, 9.5, 0); R1 = Rain(5, 3, 16, 900, .24, 15, (0, 7), 6); p = ray(); place(p, .0, -2.8, .0); q = genie(1.0); cam = Cam(30)
    def f(t, D): g.location.z = -3.5 + 3.5 * ease(t / 2.4); R1.fall(t, -.5, 14); [arm(p, i, .12, .10, .2) for i in (0, 1)]; arm(p, 0, .12 + 2.1 * ease((t - .9) / .3), -.15, 1.6); p['head'].rotation_euler = (.42, 0, 0); gput(q, t, 1.05, -2.7, .35, .25); arm(q, 1, .4 + 1.3 * ease((t - .5) / .3), .3, .3); arm(q, 0, .3, .3, .8); cam.put(lerp((.5, -7.6, 1.2), (.3, -8.6, 1.0), ease(t / D)), (.3, 2, lerp(2.6, 4.3, ease(t / D))), None, .008, t)
    return f
def s_tons():
    """On the scales."""
    yard(hs=False); S = mat('scl', '#e8eef4', .35, coat=.6); R_ = mat('scr', '#e8402a', .4, coat=.5); box((4.4, 2.6, .5), (0, 1.0, .25), S, bevel=.08); pl = empty(); box((4.0, 2.3, .16), (0, 1.0, .0), R_, parent=pl, bevel=.05); g, hf = heap(2.9, 1.95, 4200, .15, 11, pl, .55, 2.4); g.location = (0, 1.0, .08); d = empty((0, -.42, 1.02)); o = cyl(.80, .12, (0, 0, 0), S, parent=d, rot=(pi / 2, 0, 0)); cyl(.70, .13, (0, -.008, 0), mat('dlf', '#fffdf4', .5), parent=d, rot=(pi / 2, 0, 0)); K = mat('dlk', '#2a2a34', .6); [box((.022, .02, .09 if i % 2 == 0 else .05), (.58 * math.sin(a), -.085, .58 * math.cos(a)), K, (0, a, 0), d) for i, a in enumerate(np.linspace(-2.3, 2.3, 13))]; text('TONS', .12, (0, -.09, -.36), K, parent=d); n = empty((0, -.10, 0), d); box((.035, .02, .50), (0, 0, .20), R_, parent=n, bevel=.008); cyl(.055, .04, (0, 0, 0), K, parent=n, rot=(pi / 2, 0, 0)); p = ray('wow'); place(p, -1.55, -.5, pi + .5); q = genie(.95); cam = Cam(36); G = glints(14)
    def f(t, D): k = ease((t - .15) / .9); w = math.exp(-max(0, t - 1.05) * 4) * math.sin(max(0, t - 1.05) * 26) * (t > 1.05); pl.location.z = .62 - .14 * k + .02 * w; n.rotation_euler.y = lerp(-2.3, 2.2, k) + .16 * w + .03 * math.sin(t * 40) * k; [arm(p, i, .9, .6, 1.5) for i in (0, 1)]; p['head'].rotation_euler = (.15, 0, .25); gput(q, t, 1.45, -.5, .25, pi - .45, (1.6,)); arm(q, 1, 1.2, .5, .3); arm(q, 0, .3, .3, .9); blink_p(p, t, (1.1, 2.0)); burst(G, (0, -.6, 1.05), t, 1.05, 1.1, .6); cam.put(lerp((.15, -7.4, 1.7), (.0, -6.7, 1.7), ease(t / D)), (-.02, 0, 1.55), None, .006 + .03 * abs(w), t)
    return f
def s_stack():
    """One stack, straight up."""
    sky('#3a7ad0', '#5a98e0', '#8ac0f0', .75); sun((.9, 0, .5), 3.6, '#fff0dc', .02); A, B, C_, D0 = [rgb(c)[:3] for c in ('#a8dcff', '#3f8fe8', '#0e2a78', '#02040f')]; zf = lambda z: _mix(_mix(_mix(A, B, _ss(0, 16, z)), C_, _ss(14, 34, z)), D0, _ss(30, 46, z)); mural(lambda u, v: zf(v * 45 + 40), 60, 90, (0, 26, 40), (6, 220), 1.0, 'up'); R = random.Random(3); SM = mat('str', '#ffffff', .5, emit=5); [nosh(ball(R.uniform(.03, .075), (R.uniform(-13, 13), 25, z), SM, seg=8)) for z in [R.uniform(38, 74) for _ in range(150)]]; box((60, 40, .1), (0, 6, -.05), mat('mdw', '#62b040', .95, bump=.9, bump_scale=3, vary=.3)); n = 620; coins([(R.gauss(0, .025), R.gauss(0, .025), .05 + .098 * i) for i in range(n)], [(R.gauss(0, .015), R.gauss(0, .015), 1) for _ in range(n)], .46, .105, 4, seg=32); H = .098 * n + .05
    M = cloud_mat(); [cloud((x, y, z), s, M, i) for i, (x, y, z, s) in enumerate(((-2.6, 2.5, 11, 1.5), (2.7, 3, 14.5, 1.7), (-2.4, 4, 19, 1.9), (2.2, -.8, 21, 1.1)))]; L = mat('edg', '#7af0ff', .4, emit=3.0); [nosh(box((.5, .03, .05), (-6 + .85 * i, 1.2, 47), L)) for i in range(15)]; board([('EDGE OF SPACE', 1.0)], (2.0, .34), (.12, -.66, 47.55), '#10204a', 0, .22, '#c8f8ff', '#7af0ff'); p = ray(); place(p, .95, -.2, -.2 + 0, 0); q = genie(1.1); nosh(ball(.9, (-4.2, 20, 62), mat('mn', '#f0ecd8', .9, emit=.8, bump=.6, bump_scale=3))); cam = Cam(32)
    def f(t, D): k = ease((t - .25) / (D - .9)); z = lerp(1.3, H - .1, k); p['head'].rotation_euler = (.45, 0, 0); arm(p, 0, .1, .1, .2); arm(p, 1, 2.2, -.2, 1.5); gput(q, t, 1.0, -.1, H - .75, pi - .4, (D - .5,)); arm(q, 1, 1.3, .6, .2); arm(q, 0, .4, .3, .9); cam.put((.35, lerp(-5.4, -5.0, k), z - .2 - 1.3 * math.sin(pi * k)), (.25, 0, z + .25 + .9 * math.sin(pi * k)), None, .008, t)
    return f
def barrow(par=None):
    g = empty(parent=par); R_ = mat('brr', '#e8402a', .4, coat=.5); box((.62, .80, .06), (0, 0, .42), R_, parent=g, bevel=.02); [box((.05, .84, .30), (q * .33, 0, .55), R_, (0, q * .25, 0), g, .02) for q in (1, -1)]; [box((.66, .05, .30), (0, q * .42, .55), R_, (-q * .25, 0, 0), g, .02) for q in (1, -1)]; W = mat('brw', '#2a2a30', .7); w = empty((0, .55, .17), g); _torus(.13, .045, (0, 0, 0), W, w, (0, pi / 2, 0)); cyl(.07, .05, (0, 0, 0), gold(), parent=w, rot=(0, pi / 2, 0)); [tube([(q * .22, .55, .18), (q * .25, 0, .38), (q * .27, -.55, .58), (q * .27, -.88, .74)], .022, mat('brh', '#b8894a', .6), g) for q in (1, -1)]; [tube([(q * .26, -.3, .46), (q * .28, -.38, .03)], .02, W, g) for q in (1, -1)]; h, _ = heap(.42, .42, 420, .055, 13, g, 1.1, 2.0); h.location = (0, 0, .55); return g, w
def s_bank():
    """Delivery."""
    bankroom(); c = clerk(); place(c, 0, 1.20, pi); p = ray('happy'); g, w = barrow(); R = random.Random(5); F = [penny(.055, None, i) for i in range(14)]; V = [(R.uniform(-.5, .5), R.uniform(-.2, 1.2), R.uniform(1.6, 2.8)) for _ in F]; cam = Cam(38)
    def f(t, D): k = 1 - (1 - min(1, t / .85)) ** 1.6; x = lerp(-3.4, -.55, k); b = math.exp(-max(0, t - .85) * 6) * (t > .85); g.location = (x + .15, -.35, .02 * abs(math.sin(t * 18)) * (k < 1)); g.rotation_euler = (-.14 * (k < 1) - .0 + .22 * b, 0, -pi / 2); w.rotation_euler.x = -x * 7; z = walk(p, t, 2.6) if k < 1 else 0; k >= 1 and stand(p); place(p, x - .82, -.35, -pi / 2 - .9 * ease((t - 1.3) / .3), z); [arm(p, i, .75, .05, .15) for i in (0, 1)]; k >= 1 and arm(p, 1, .75 + .4 * ease((t - 1.3) / .2), .1, .6); [setattr(o, 'location', (x + .15 + vx * u, -.35 - .2 * u, max(.03, .85 + vz * u - 4.9 * u * u)) if u > 0 else (0, 0, -9)) or setattr(o, 'rotation_euler', (u * 11, u * 7, 0)) for o, (vy, vx, vz) in zip(F, V) for u in [t - .85]]; [arm(c, i, .6, .05, .9) for i in (0, 1)]; c['head'].rotation_euler = (-.05 - .16 * ease((t - 1.1) / .2), 0, .30 * (1 - 0)); blink_p(c, t, (1.2, 1.4)); blink_p(p, t, (1.5,)); cam.put(lerp((.15, -4.9, 1.65), (.0, -4.5, 1.6), ease(t / D)), (-.35, .3, 1.28), None, .008 + .03 * b, t)
    return f
def s_count():
    """One."""
    bankroom(); c = clerk(); place(c, 0, 1.06, pi); m = penny(.085, None, 0, True); g, _ = heap(.50, .55, 900, .05, 15, None, .5, 1.8); g.location = (-.62, .58, 1.06); cam = Cam(48)
    def f(t, D): k = ease((t - .2) / .3); arm(c, 0, lerp(.9, 1.45, k), -.12, .85); arm(c, 1, .85, .1, .6); m.location = hnd(c, 0, .31) + Vector((0, -.04, .06)); m.rotation_euler = (pi / 2, 0, .5 * math.sin(t * 5)); c['head'].rotation_euler = (-.08, .10 * math.sin(t * 2), .28); blink_p(c, t, (.6, 1.2)); cam.put(lerp((.05, -2.0, 1.72), (.02, -1.7, 1.70), ease(t / D)), (.0, .8, 1.46), None, .004, t)
    return f
def s_years():
    """One a second. Year one, two, three."""
    bankroom(); c = clerk(); place(c, .30, 1.10, pi); P = []
    for i, face in enumerate(('happy', 'sad', 'sad')):
        p = ray(face); i and beard(p['head'], '#5a3418' if i == 1 else '#8a6a50', .9 + .5 * i); P.append(p)
    B = [board([('YEAR', .55), (str(i + 1), 1.35)], (.62, .66), (1.02, 2.0, 1.95), '#ffffff', 0, .26, '#e8402a', '#e8402a') for i in range(3)]; H = [heap(.72 - .02 * i, .60, 1000, .05, 15 + i, None, .5, 1.8)[0] for i in range(3)]; ST = []
    for i in range(3): g = empty(); R = random.Random(i); [coins([(.98 + .135 * a - 1.0 * 0, .48 + .13 * b, 1.08 + .0155 * j) for j in range((6, 22, 40)[i])], [(R.gauss(0, .03), R.gauss(0, .03), 1)] * (6, 22, 40)[i], .058, seed=a + b, par=g, seg=18) for a in range((1, 2, 3)[i]) for b in range((1, 2, 2)[i])]; ST.append(g)
    cam = Cam(38); WB = tube([(0, 0, 0), (.1, 0, -.1)], .001, mat('wb', '#ffffff', .8))
    def f(t, D):
        n = min(2, int(t / (D / 3))); u = t - n * D / 3
        for L in (B, H, ST, [p['root'] for p in P]): [[setattr(o, 'hide_render', i != n) for o in g.children_recursive] for i, g in enumerate(L)]
        B[n].scale = (1 + .25 * math.exp(-u * 9),) * 3; [setattr(h, 'location', (-.45, .56, 1.06)) for h in H]; w = t * 22; arm(c, 0, .95 + .15 * math.sin(w), .15 * math.sin(w), .7); arm(c, 1, .95 - .15 * math.sin(w), .15 + .2 * math.cos(w), .7); c['head'].rotation_euler = (-.20, 0, .25 * math.sin(w * .5)); blink_p(c, t, (.5, 1.5, 2.5)); p = P[n]; place(p, -.88, -.25, pi + .5); n == 0 and [arm(p, i, .7, -.2, 1.5) for i in (0, 1)]; n == 1 and (arm(p, 0, 1.3, -.35, 1.9), arm(p, 1, .9, -.1, 1.2)); n == 2 and [arm(p, i, .1, .05, .1) for i in (0, 1)]; p['head'].rotation_euler = ((-.02, -.05, -.34)[n], (0, .22, .12)[n] + .02 * math.sin(t * 3), (.3, 0, 0)[n]); p['body'].rotation_euler.x = (0, 0, -.16)[n]; n < 2 and blink_p(p, t, (.6, 1.3)); n == 2 and blink_p(p, t, (t,)); cam.put(lerp((-.02, -5.2, 1.7), (-.05, -4.8, 1.68), ease(t / D)), (0, .3, 1.42), None, .004, t)
    return f
def s_worst():
    """He has done the sums."""
    yard(hs=False); q = genie(1.1); g, hf = heap(1.0, 3.4, 3200, .115, 21, None, .7); g.location = (0, 1.5, 0); k_ = empty(); box((.26, .05, .36), (0, 0, 0), mat('clc', '#2a2a38', .4, coat=.5), parent=k_, bevel=.02); box((.21, .03, .08), (0, -.02, .11), mat('cls', '#b8f0c0', .3, emit=.9), parent=k_); text('3.69', .062, (0, -.038, .11), mat('clt', '#1a3a20', .5), parent=k_, depth=.001); [box((.045, .03, .040), (-.07 + .07 * i, -.022, .02 - .06 * j), mat('clb%d' % (i == 2), ('#f4f4f4', '#ff8a2a')[i == 2], .5), parent=k_, bevel=.008) for i in range(3) for j in range(3)]; cam = Cam(46); R = [nosh(ball((.018, .018, .03), (0, 0, -9), mat('swt', '#8ad0ff', .1, emit=.5), seg=10)) for _ in range(2)]
    def f(t, D): gput(q, t, 0, 0, .15, pi, (.3, .5, 1.2)); arm(q, 1, .75, -.10, 1.0); arm(q, 0, .75 + .12 * abs(math.sin(t * 15)) * (t < .8), -.28, 1.0); h = hnd(q, 1, .30); k_.location = (-.05, h.y - .09, h.z + .02); k_.rotation_euler = (-.25, 0, 0); k_.location.x = .0; q['head'].rotation_euler = (.16, .10 * ease((t - .8) / .2), 0); [setattr(o, 'location', (.27 * s, -.16, 1.95 - .30 * ((t * 1.1 + i * .5) % 1))) for i, (o, s) in enumerate(zip(R, (1, -1)))]; cam.put(lerp((.05, -3.0, 1.8), (.0, -2.55, 1.78), ease(t / D)), (0, 0, 1.52), None, .005, t)
    return f
def s_mint():
    """Thump. That one cost almost four cents."""
    sky('#3a4664', '#5a6a8a', '#6a7a98', .7); W = mat('mnw', '#5a7a94', .8, bump=.2, bump_scale=3); box((12, .1, 7), (0, 2.6, 3), W); box((12, 10, .05), (0, -1, -.025), mat('mnf', '#6a6e78', .4, coat=.3)); G = mat('mng', '#2fa08a', .4, coat=.5); S = mat('mns', '#d8e0e8', .25, .8); Y = mat('mny', '#ffc81e', .5); [box((.34, .5, 2.6), (q * .86, .65, 1.3), G, bevel=.05) for q in (1, -1)]; box((2.3, .7, .62), (0, .65, 2.62), G, bevel=.08); text('PENNY PRESS', .20, (0, .28, 2.62), mat('mnt', '#ffffff', .5, emit=.5)); pi_ = empty(); cyl(.26, 1.0, (0, .6, .62), S, parent=pi_); cyl(.36, .16, (0, .6, .08), Y, parent=pi_); box((6, .8, .10), (0, .6, .86), mat('blt', '#2a2c34', .7)); [cyl(.09, .84, (-2.8 + .4 * i, .6, .76), S, rot=(pi / 2, 0, 0)) for i in range(15)]; box((6, .06, .5), (0, .16, .62), Y, bevel=.02); BL = mat('blk', '#c89a7a', .5, .4); C, B = [], []
    for i in range(7): g = penny(.26, None, i, True); C.append(g); b = cyl(.26, .07, (0, 0, -9), BL); B.append(b)
    T = [board([('3.69 CENTS', 1.0)], (.80, .24), (0, 0, -9), '#e8402a', 0, .125, '#ffffff', '#ffffff') for _ in range(4)]; GL = glints(12); area((1.9, -3.4, 3.2), (0, .5, 1.1), 2.4, 150, '#fff0dc'); area((-2.4, -2.2, 2.6), (0, 1, 1), 2.0, 60, '#9ad0ff'); per = .75; cam = Cam(38)
    def f(t, D):
        n = int((t + .35) / per); u = (t + .35) - n * per; mv = ease((u - .40) / .35); hit = .22; dn = ease(u / hit) ** 2 if u < hit else 1 - ease((u - hit) / .18); pi_.location.z = lerp(1.62, .95, dn)
        for j, (c, b) in enumerate(zip(C, B)): k = (j - n) % 7; k = k if k < 4 else k - 7; x = -1.0 * (k - mv) * -1; x = -(k - mv) * 1.0; done = k < 0 or (k == 0 and u > hit); c.location = (x, .6, .95) if done else (0, 0, -9); b.location = (x, .6, .945) if not done else (0, 0, -9)
        for j, s in enumerate(T): a = t + .35 - (j + 0) * per - hit; x = ease((a + hit - .40) / .35) + max(0, ease((a + hit - .40 - per) / .35)); s.location = (x, .05, 1.52 + .25 * (1 - ease(a / .15))) if a > 0 else (0, 0, -9); s.scale = (min(1, max(.01, a / .12)),) * 3
        h = math.exp(-max(0, u - hit) * 12) * (u > hit); burst(GL, (0, .2, 1.05), u, hit, .6, .35); cam.put(lerp((.2, -5.0, 1.9), (.25, -4.5, 1.85), ease(t / D)), (.20, .5, 1.45), None, .006 + .04 * h, t)
    return f
def s_lost():
    """Empty pockets."""
    yard(hs=False); g, hf = heap(1.5, 4.4, 4600, .125, 23, None, .7); g.location = (0, 2.2, 0); q = genie(1.1); P = [lathe([(0, 0), (.05, .0), (.075, -.09), (.055, -.17), (0, -.19)], mat('pkk', '#fff4e0', .8), seg=20) for _ in range(2)]; mo = empty(); M = mat('mth', '#d8c8a8', .8); w = [ball((.05, .004, .035), (s * .045, 0, .01), M, mo, seg=12) for s in (1, -1)]; p = ray(); place(p, -.72, .5, pi + .5); cam = Cam(44)
    def f(t, D): k = ease((t - .15) / .25); gput(q, t, .30, 0, .15, pi - .1, (.6, 1.6, 1.8)); [arm(q, i, .25 + .1 * k, .45, 1.0 + .2 * k) for i in (0, 1)]; [(setattr(o, 'location', (.30 + s * .26, -.10, .93 + .035 * math.sin(t * 3.2))), setattr(o, 'rotation_euler', (0, -s * .7, 0)), setattr(o, 'scale', (max(.01, k),) * 3)) for o, s in zip(P, (1, -1))]; q['head'].rotation_euler = (.18 * k, .14 * k, 0); u = max(0, t - .5); mo.location = (.62 + .15 * math.sin(u * 5), -.3, .95 + .55 * u) if u > 0 else (0, 0, -9); [setattr(o, 'rotation_euler', (0, s * .9 * math.sin(t * 40), 0)) for o, s in zip(w, (1, -1))]; c = ease((t - 1.1) / .25); arm(p, 0, .2 + 1.1 * c, .15 - .2 * c, .3); arm(p, 1, .15, .1, .3); p['head'].rotation_euler = (-.05, .10 * c, .45); blink_p(p, t, (.9, 1.9)); cam.put(lerp((.05, -3.7, 1.6), (.0, -3.2, 1.58), ease(t / D)), (-.05, .1, 1.32), None, .005, t)
    return f
def s_change():
    """Not today."""
    yard(hs=False); g, hf = heap(1.3, 4.4, 5200, .115, 25, None, .75); g.location = (-.5, 1.4, 0); p = ray('sad'); place(p, -.46, .35, pi, .12); n = person(skin='#f0c6a0', hair='#c84a2a', shirt='#ff8ab0', pants='#5a4a8a', shoes='#ffffff', style='bun', face='happy', scale=.9, head=1.34); lids(n); b = bill(None, 1.15); cam = Cam(42)
    def f(t, D): k = min(1, t / .55); z = walk(n, t) if k < 1 else 0; k >= 1 and stand(n); place(n, lerp(2.3, .62, k), -.25, lerp(pi / 2, pi * .80, ease((t - .45) / .2)) if 1 else 0, z); a = ease((t - .5) / .2); arm(n, 1, lerp(.2, 1.45, a), .2, .25); arm(n, 0, .15, .1, .3); b.location = hnd(n, 1, .33) + Vector((-.05, -.02, -.10)); b.rotation_euler = (0, .08 * math.sin(t * 14), .15); [arm(p, i, .75, .25, 1.0) for i in (0, 1)]; h = ease((t - .9) / .35); p['head'].rotation_euler = (-.05 - .12 * h, .0, lerp(.1, .75, h) * (1 - ease((t - 1.45) / .12)) ); blink_p(p, t, (.4, 1.4, 1.62)); blink_p(n, t, (.8,)); cam.put(lerp((.1, -4.0, 1.5), (.08, -3.5, 1.5), ease(t / D)), (.10, 0, 1.18), None, .004, t)
    return f
def s_cta():
    """On top of it all."""
    yard(hs=False); g, hf = heap(1.4, 4.6, 5600, .125, 27, None, .75); g.location = (0, 1.2, 0); p = ray(); z = hf(-.45, -.55) ; place(p, -.48, .55, pi + .1, 1.52 - .86 * .98 + .10); sit(p, .12, -1.0, 1.25); q = genie(1.0); c = penny(.13, None, 0, True); G = glints(12); R1 = Rain(2.6, 1.2, 5, 90, .09, 3.5, (0, 2.0), 9); cam = Cam(38)
    def f(t, D): arm(p, 0, .4, .15, .6); arm(p, 1, 2.6, -.20 + .22 * math.sin(t * 9), .25); p['head'].rotation_euler = (.03, .08 * math.sin(t * 3), 0); gput(q, t, .58, .45, 1.15, pi - .12, (.8, 2.2, 3.1)); arm(q, 1, .5, .3, .9); u = (t * 1.05) % 1; arm(q, 0, 1.2 - .25 * math.exp(-u * 8), .25, .9); h = hnd(q, 0, .30); c.location = h + Vector((0, -.04, .10 + 2.6 * u * (1 - u))); c.rotation_euler = (u * 4 * pi, 0, 0); q['head'].rotation_euler = (.10 * math.sin(u * pi), 0, .12); blink_p(p, t, (.6, 1.7, 2.8)); R1.fall(t, -.6, 2); cam.put(lerp((.15, -4.6, 2.05), (.0, -4.0, 2.05), ease(t / D)), (.05, .3, 1.85), None, .005, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
