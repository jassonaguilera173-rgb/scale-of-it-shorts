"""Episode: A Dragon Stole All the Gold on Earth. It Wasn't Enough.  Usage: python dragon.py SHOT OUT_DIR [first] [last] [step] [--draft]
The dragon faces +Y at rest and is turned to the camera at -Y. Outdoors one unit is ten metres, so the gold cube is 2.26 wide."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from octopus import pt, see_through, pane
from pizza import text, earth, atmos, stars
from beards import hnd, cam_face
from library import GOLD
from vampire import grid
from stork import haus, CH, RF, clouds_, facing
from kit2 import water_mat
FPS = 24
SHOTS = {'steal': 1.95, 'furious': 2.15, 'picture': 1.55, 'years': 2.1, 'coin': .85, 'ring': 1.0, 'piles': 2.1, 'nap': 1.85, 'small': 1.4, 'cube': 2.6, 'feet': 1.7, 'tail': 2.25, 'ocean': 2.0, 'gulp': 1.4, 'ton': 3.65, 'crumb': .75, 'ache': .95, 'where': 1.27, 'down': .95, 'core': 3.85, 'ontop': 2.25, 'gives': 2.15, 'spoon': .9, 'cta': 3.9}
FAST = {'steal', 'coin', 'piles', 'down', 'gives', 'ring'}
RR = lambda s: random.Random(s)
SK = lambda: mat('drs', '#1f9c94', .55, sss=.08, bump=.35, bump_scale=26, vary=.12, coat=.15)
BL = lambda: mat('drb', '#f8e2b0', .6, sss=.1, bump=.15, bump_scale=30)
OR = lambda: mat('dro', '#ff8a2a', .5, sss=.15, coat=.2)
# ---------- the dragon ----------
def dragon(s=1.0, cap=False, wings=True):
    sk, bl, og, cw = SK(), BL(), OR(), mat('claw', '#fff6dc', .3, coat=.5); root = empty(name='dragon'); root.scale = (s,) * 3; body = empty((0, 0, .42), root)
    o = blob([((0, 0, 0), (.36, .34, .40)), ((0, .02, .30), (.29, .26, .30)), ((0, .05, .52), (.18, .17, .22)), ((0, .06, .70), (.135, .13, .16)), ((0, -.26, -.18), (.19, .22, .18))], .024, 7, 'db'); o.data.materials.append(sk); o.parent = body
    o = blob([((0, .10, -.01), (.285, .275, .345)), ((0, .11, .30), (.215, .195, .25)), ((0, .115, .52), (.115, .12, .2))], .022, 7, 'dbl'); o.data.materials.append(bl); o.parent = body; ln = mat('drl', '#d9b878', .8)
    for z, w, y in ((-.16, .22, .345), (-.03, .25, .378), (.10, .24, .365), (.23, .205, .322), (.36, .16, .285)): tube([(-w, y - .085, z + .02), (-w * .5, y - .012, z - .008), (0, y, z - .014), (w * .5, y - .012, z - .008), (w, y - .085, z + .02)], .007, ln, body, [.2, 1, 1, 1, .2])
    [cyl(.055 - .004 * i, .13, (0, y, z), og, .006, body, (r, 0, 0)) for i, (y, z, r) in enumerate(((-.085, .80, .9), (-.125, .63, 1.0), (-.19, .46, 1.05), (-.275, .28, 1.2), (-.34, .08, 1.4)))]
    h = empty((0, .07, .80), body, 'head'); ball((.205, .205, .185), (0, .01, .14), sk, h); ball((.155, .205, .105), (0, .225, .085), sk, h); ball((.06, .05, .045), (.075, .385, .125), sk, h); ball((.06, .05, .045), (-.075, .385, .125), sk, h); [ball((.017, .014, .020), (q * .078, .430, .132), mat('ink', '#1d2440', .8), h, seg=14) for q in (1, -1)]; [ball((.08, .07, .07), (q * .14, .10, .05), sk, h) for q in (1, -1)]
    j = empty((0, .06, .03), h); ball((.140, .195, .050), (0, .150, -.035), sk, j); ball((.118, .165, .012), (0, .150, .004), mat('mou', '#a8304a', .5, coat=.5), j); ball((.05, .09, .016), (0, .20, .016), mat('tng', '#ff7a8a', .4, coat=.5), j); [cyl(.013, .05, (q * .085, .345, .005), cw, .002, h, (pi, 0, 0)) for q in (1, -1)]; [cyl(.010, .032, (q * .05, .300, .018), cw, .002, j) for q in (1, -1)]
    E, LD, BR = [], [], []
    for q in (1, -1):
        e = empty((q * .088, .150, .225), h); ball((.070, .055, .082), (0, 0, 0), mat('eyew', '#ffffff', .15, coat=1), e, (0, 0, -q * .15), 32); pu = empty((0, 0, 0), e); ball((.040, .020, .052), (-q * .008, .044, -.004), mat('iris', '#ffb81f', .2, coat=1), pu, seg=24); ball((.019, .012, .042), (-q * .008, .059, -.004), mat('pupil', '#15121a', .1, coat=1), pu, seg=20); ball(.012, (-q * .008 + .016, .068, .026), mat('wht', '#ffffff', .6, emit=.4), e, seg=12); E.append(pu)
        l = ball((.077, .062, .088), (0, -.002, .0), sk, e, (0, 0, -q * .15), 32); LD.append(l); b = empty((q * .088, .195, .315), h); tube([(-.065, 0, 0), (0, .016, .016), (.065, 0, 0)], .019, mat('drd', '#12605c', .6), b, [.6, 1, .6]); BR.append(b)
        tube([(q * .11, -.03, .28), (q * .17, -.09, .38), (q * .20, -.19, .45), (q * .19, -.28, .47)], .042, og, h, [1.1, .9, .6, .15]); ball((.09, .018, .055), (q * .235, -.03, .17), sk, h, (0, -q * .5, -q * .3)); ball((.065, .020, .036), (q * .24, -.018, .17), og, h, (0, -q * .5, -q * .3)); ball((.03, .012, .02), (q * .155, .245, .075), mat('chk', '#ff8f7a', .8), h, (0, 0, -q * .8))
    arms, elb = [], []
    for q in (1, -1):
        a = empty((q * .235, .10, .36), body, 'arm'); arms.append(a); tube([(0, 0, .02), (q * .03, 0, -.13), (q * .03, 0, -.27)], .068, sk, a, [1.15, 1, .8]); e = empty((q * .03, 0, -.27), a, 'elbow'); elb.append(e); tube([(0, 0, .02), (0, 0, -.12), (0, 0, -.22)], .056, sk, e, [1, .95, .85]); ball((.062, .058, .062), (0, .008, -.265), sk, e); [cyl(.014, .05, (c * .033, .035 - abs(c) * .012, -.325), cw, .002, e, (pi - .3, 0, 0)) for c in (-1, 0, 1)]
        ball((.15, .22, .19), (q * .27, .10, -.22), sk, body, (.3, 0, -q * .25)); ft = empty((q * .30, .30, -.35), body); ball((.095, .165, .068), (0, 0, 0), sk, ft, (0, 0, -q * .25)); [cyl(.020, .07, (q * .04 + c * .05, .165 - abs(c) * .02, -.02), cw, .003, ft, (-pi / 2, 0, 0)) for c in (-1, 0, 1)]
    tl = []; par, loc = body, (0, -.40, -.24)
    for i in range(11): g = empty(loc, par); r = .155 * (1 - i / 11.5) + .012; ball((r, .14, r), (0, -.07, 0), sk, g, seg=28); i % 2 == 0 and i < 9 and cyl(.035 - .002 * i, .09, (0, -.06, r + .02), og, .004, g, (.5, 0, 0)); tl.append(g); par, loc = g, (0, -.145, 0)
    tp = ball((.085, .11, .02), (0, -.20, 0), og, tl[-1]); W = []
    if wings:
        mm = mat('drw', '#ffab4a', .6, sss=.3, bump=.2, bump_scale=14); P = [(0, .05), (.34, .42), (1.05, .60), (.86, .24), (.93, -.02), (.66, -.06), (.60, -.34), (.34, -.20), (.0, -.28)]
        for q in (1, -1):
            g = empty((q * .13, -.17, .46), body); me = bpy.data.meshes.new('wg'); v = [(q * .36, -.05, .05)] + [(q * x, -.02 * abs(x), z) for x, z in P]; me.from_pydata(v, [], [(0, i + 1, (i + 1) % len(P) + 1) for i in range(len(P))]); me.materials.append(mm); o = bpy.data.objects.new('wg', me); bpy.context.collection.objects.link(o); o.parent = g; [tube([(q * P[a][0], -.02 * P[a][0], P[a][1]) for a in s_], .024, sk, g, t_) for s_, t_ in (((0, 1), [1.4, 1]), ((1, 2), [1, .2]), ((1, 4), [1, .2]), ((1, 6), [1, .2]))]; cyl(.022, .09, (q * .34, 0, .48), cw, .002, g); W.append(g)
    p = dict(root=root, body=body, head=h, jaw=j, eyes=E, lid=LD, brow=BR, arms=arms, elbows=elb, tail=tl, wings=W)
    if cap: c = mat('ncap', '#5a5fd0', .95, sheen=.6, bump=.4, bump_scale=20); g = empty((0, -.01, .255), h); tube([(0, 0, 0), (.02, -.02, .15), (.12, -.05, .25), (.24, -.06, .20), (.29, -.06, .07)], .12, c, g, [1.25, .9, .6, .35, .22]); _torus(.15, .035, (0, 0, .0), mat('wht2', '#ffffff', .8), g); ball(.045, (.295, -.06, .03), mat('wht2', '#ffffff', .8), g, seg=18)
    mood(p); wing(p); tailw(p, 0); return p
def mood(p, k='happy', look=(0, 0), lid=None):
    """Brow tilt, lid height (0 open, 1 shut) and gaze."""
    b, l, z = {'happy': (.10, .12, .01), 'mad': (-.55, .36, -.035), 'sad': (.50, .30, .0), 'wow': (.15, 0, .045), 'sly': (-.20, .45, -.01), 'sleep': (.15, 1, -.02)}[k]; l = l if lid is None else lid
    for q, e, d, r in zip((1, -1), p['eyes'], p['lid'], p['brow']): e.rotation_euler = (.5 * look[1], 0, .5 * look[0]); d.location = (0, -.002, .150 * (1 - l)); d.scale = (1, 1, 1); d.hide_render = l < .02; r.rotation_euler.y = q * b; r.location.z = .315 + z
def wing(p, a=0, fold=1.0):
    for g, q in zip(p['wings'], (1, -1)): g.rotation_euler = (-.25 * fold, -q * (a - .25 * fold), -q * 1.05 * fold); g.scale = (1 - .35 * fold,) * 3
def tailw(p, t, amp=.10, curl=.12, pitch=0, side=1):
    for i, g in enumerate(p['tail']): g.rotation_euler = ((pitch if i else -.10 + pitch), 0, side * curl + amp * math.sin(t * 2.4 - i * .55))
def put(p, x, y, z=0, yaw=0): p['root'].location = (x, y, z); p['root'].rotation_euler = (0, 0, pi + yaw)
def sitd(p, t=0): p['body'].rotation_euler = (0, 0, 0); p['body'].scale = (1, 1, 1 + .012 * math.sin(t * 3)); p['head'].rotation_euler = (0, 0, 0); p['jaw'].rotation_euler.x = 0; [arm(p, i, .55, .10, .9) for i in (0, 1)]
def flyd(p, t, f=1.6): w = 2 * pi * f * t; wing(p, .35 + .75 * math.sin(w), 0); p['body'].rotation_euler = (-.95, 0, 0); p['head'].rotation_euler = (.85, 0, 0); tailw(p, t * 2, .12, 0, -.02); [arm(p, i, .5, .1, .9) for i in (0, 1)]
def gape(p, a): p['jaw'].rotation_euler.x = -a
def blinkd(t, *b): return max([0] + [1 - abs(t - x) / .1 for x in b])
# ---------- gold ----------
def coins(L, r=.055, seed=1, m=None):
    """Linked copies of one coin. L is a list of (x, y, z); returns the objects."""
    o = cyl(r, r * .26, (0, 0, -99), m or GOLD()); _R = RR(seed); out = []
    for l in L: c = o.copy(); bpy.context.collection.objects.link(c); c.location = l; c.rotation_euler = (_R.uniform(-.7, .7), _R.uniform(-.7, .7), _R.uniform(0, 6)); out.append(c)
    return out
def heap(x, y, r, h, n=260, seed=2, z=0):
    g = empty((x, y, z)); R = RR(seed); gd = GOLD(); f = lambda q: h * (1 - q) ** 1.15; m = lathe([(r * q, f(q)) for q in (1, .85, .7, .55, .4, .25, .12, .001)], mat('goldm', '#e8a51f', .3, .95, bump=1.5, bump_scale=26), parent=g); L = []
    for _ in range(n): q, a = math.sqrt(R.random()), R.uniform(0, 2 * pi); L.append((r * q * math.cos(a), r * q * math.sin(a), f(min(.999, q)) + .02))
    for c in coins(L, .06, seed): c.parent = g
    return g
def crown(loc, s=1.0, rot=(0, 0, 0), parent=None): g = empty(loc, parent); g.scale = (s,) * 3; g.rotation_euler = rot; gd = GOLD(); _torus(.15, .022, (0, 0, 0), gd, g); o = cyl(.15, .10, (0, 0, .05), gd, .165, g); [(cyl(.035, .11, (.16 * math.cos(a), .16 * math.sin(a), .14), gd, .004, g), ball(.016, (.16 * math.cos(a), .16 * math.sin(a), .205), mat('ruby', '#e0224a', .15, coat=1), g, seg=12)) for a in (i * pi / 3 for i in range(6))]; return g
def goblet(loc, s=1.0, rot=(0, 0, 0)): g = empty(loc); g.scale = (s,) * 3; g.rotation_euler = rot; lathe([(.09, 0), (.03, .02), (.02, .12), (.07, .16), (.09, .28), (.08, .28), (.055, .17), (.001, .15)], GOLD(), parent=g); return g
def cubeg(s=2.26, loc=(0, 0, 0), parent=None, n=5):
    """Stacked bars, linked copies, hollow inside."""
    g = empty(loc, parent); k = s / n; ms = [mat('goldc%d' % i, c, .30, .6, emit=.10, bump=.1, bump_scale=6) for i, c in enumerate(('#ffb62e', '#ffc23f', '#f5a623'))]; B = [box((k * .985,) * 3, (0, 0, -99), m, bevel=k * .05) for m in ms]; R = RR(3)
    for x in range(n):
        for y in range(n):
            for z in range(n):
                if 0 < x < n - 1 and 0 < y < n - 1 and z < n - 1: continue
                c = B[R.randrange(3)].copy(); bpy.context.collection.objects.link(c); c.parent = g; c.location = ((x + .5) * k - s / 2, (y + .5) * k - s / 2, (z + .5) * k)
    return g
# ---------- places ----------
def cave(hoard=True, light=1.0):
    sky('#1a2048', '#3a4a8a', '#8a7ab0', .55); R = RR(5); rk = mat('rock', '#6a5f86', .95, bump=1.6, bump_scale=2.2, vary=.3); N = lambda a, z: .35 * math.sin(a * 7 + z * 1.3) + .25 * math.sin(a * 13 - z * 2.9 + 1) + .2 * math.sin(z * 5 + a * 3)
    def w(u, v): a = (u - .5) * 2 * 2.3; e = v * 1.45; r = 4.6 * math.cos(e) + .2 + N(a, v * 5) * .6; return (r * math.sin(a), 2.4 + r * math.cos(a), 5.6 * math.sin(e) + .15 * N(a * 2, v * 3))
    grid(w, 90, 36, rk); box((14, 14, .2), (0, 2, -.1), mat('cfl', '#584d72', .9, bump=1.2, bump_scale=2, vary=.2)); [cyl(R.uniform(.10, .22), R.uniform(.5, 1.2), (R.uniform(-2.4, 2.4), R.uniform(3.4, 5.6), R.uniform(3.6, 4.1)), rk, .01, None, (pi, 0, 0)) for _ in range(12)]; [cyl(R.uniform(.14, .28), .7, (s * R.uniform(2.1, 2.9), R.uniform(3, 5), .3), rk, .02) for s in (1, -1) for _ in range(3)]
    cr = [mat('crys%d' % i, c, .1, emit=1.6) for i, c in enumerate(('#5fe0ff', '#c98aff'))]; [cyl(.06, R.uniform(.25, .5), (s * (1.9 + .16 * i), 3.6 + .1 * i, .15), cr[(s > 0)], .008, None, (R.uniform(-.4, .4), s * .35 * (i - 1), 0)) for s in (1, -1) for i in range(3)]; [pt((s * 2.0, 3.2, .6), 14 * light, ('#7fe0ff', '#d0a0ff')[s > 0], .1) for s in (1, -1)]
    area((1.6, -2.4, 3.6), (0, 2, .8), 2.0, 250 * light, '#fff0d4'); area((-2.6, .2, 2.6), (0, 2.4, 1), 1.6, 90 * light, '#a8c0ff'); pt((0, 4.6, 2.6), 60 * light, '#ffb060', .4); bpy.context.scene.view_settings.exposure = .6
def town(field=False, n=5):
    """A tiny village street, one unit = ten metres."""
    sky('#3f8fe0', '#a8d8f6', '#fff2d4', .95); sun((.9, .1, -.6), 4.2, '#ffe9c0', .02); bpy.context.scene.view_settings.exposure = .6; box((300, 300, .2), (0, 120, -.1), mat('fld', '#8fc25a', .95, vary=.35, bump_scale=.5)); 
    if not field: box((1.1, 60, .02), (0, 28, .005), mat('cob', '#d9c49a', .95, vary=.2))
    H = []; k = .17
    for i in range(n):
        for s in (1, -1): x, y = s * (1.05 + .25 * (i % 2)) if not field else s * (2.2 + .5 * i), 2.6 + i * 1.15 if not field else 3.2 + i * .9; g = haus(x, y, 0, -s * .35, CH[(i * 2 + (s > 0)) % 5], rf=RF[(i + (s > 0)) % 3]); g.scale = (k * 1.25,) * 3; H.append(g)
    R = RR(9); tk, lf = mat('trk', '#6a4a30', .9), [mat('lf0', '#5f9a3f', .95, bump=1.5, bump_scale=6), mat('lf1', '#7fb04a', .95, bump=1.5, bump_scale=6)]
    for i in range(22): s = (1, -1)[i % 2]; x, y = s * R.uniform(2.4, 6), R.uniform(3.5, 16); cyl(.05, .3, (x, y, .15), tk); ball((.28, .28, .34), (x, y, .55), lf[i % 2], seg=18)
    [ball((R.uniform(14, 24), 8, R.uniform(4, 7)), (x, 90, -1), mat('hill', '#7fb0a0', .95), seg=32) for x in (-36, -12, 14, 40)]; clouds_(80, 20); return H
def folk(n, f, seed=4, s=.17):
    """Tiny people; f(i) gives (x, y, yaw)."""
    C = ('#e0453a', '#3f7fd0', '#ffc83a', '#5fae5a', '#c05ad0', '#ff8a4a'); out = []
    for i in range(n): p = person(skin=('#e0a882', '#8a5636', '#f0c6a4', '#c98a62')[i % 4], hair=('#3a2418', '#17100d', '#c9a04a')[i % 3], shirt=C[i % 6], pants='#34507a', style=('short', 'long', 'curly')[i % 3], face='wow', scale=s, head=1.5); x, y, w = f(i); cam_face(p, x, y, 0, w); stand(p); out.append(p)
    return out
def sea(y0=2.2):
    sky('#3f93e8', '#a8dcf6', '#fff0c8', .95); sun((.9, .15, -.6), 4.4, '#ffe8c0', .02); bpy.context.scene.view_settings.exposure = .6; box((60, 12, .2), (0, -2, -.06), mat('sand', '#f2d9a0', .95, bump=.8, bump_scale=8, vary=.12)); wm = water_mat('#1f9fb8', .8, .35, .15, .08, 'seaw'); wm = wm[0] if isinstance(wm, tuple) else wm; box((200, 160, .1), (0, y0 + 80, .0), wm); tube([(x, y0 + .12 * math.sin(x * 2.1), .05) for x in (i * .4 - 6 for i in range(31))], .055, mat('foam', '#ffffff', .9, sss=.3)); clouds_(80, 16); [ball((R_, 3, 2.2), (x, 70, -.5), mat('hill', '#7fb0a0', .95), seg=32) for x, R_ in ((-26, 12), (30, 9))]
# ---------- shots ----------
def s_steal():
    """Everything must go."""
    town(); p = dragon(1.05); P = folk(6, lambda i: ((-.38, .36, -.2, .22, -.42, .05)[i], 2.0 + .42 * i, 0)); sk = empty(); bg = mat('sack', '#c9a070', .95, bump=.8, bump_scale=14); ball((.46, .46, .42), (0, 0, -.50), bg, sk); cyl(.13, .16, (0, 0, -.06), bg, .18, sk); _torus(.13, .03, (0, 0, -.09), mat('rope', '#8a5a30', .9), sk); text('GOLD', .24, (0, -.475, -.50), mat('ink', '#1d2440', .8), parent=sk, depth=.004); [c.__setattr__('parent', sk) for c in coins([(.10 * math.cos(a), .10 * math.sin(a), .04 + .02 * (i % 3)) for i, a in enumerate(i * .7 for i in range(9))], .05)]; C = coins([(0, 0, -9)] * 34, .045, 3); R = RR(4); Q = [(R.uniform(-1.0, 1.0), R.random(), R.uniform(-.5, .8), R.uniform(0, 6)) for _ in C]; cam = Cam(31)
    def f(t, T):
        y = 6.4 - 1.75 * t; x = .25 * math.sin(t * 2); z = 2.15 + .12 * math.sin(t * 10); flyd(p, t, 1.7); put(p, x, y, z, .12 * math.sin(t * 2)); mood(p, 'happy', (0, -.3)); gape(p, .25); bpy.context.view_layer.update(); a, b = hnd(p, 0), hnd(p, 1); [arm(p, i, 1.25, -.1, .35) for i in (0, 1)]; sk.location = (x, y - .35, z - .38); sk.rotation_euler = (.25 * math.sin(t * 5), .18 * math.sin(t * 4), 0)
        for c, (dx, q, dy, r) in zip(C, Q): u = (q + t * .75) % 1; c.location = (x + dx * .8 * (.3 + u), y + dy + .9 * u, z - .5 - 2.1 * u * u - .2 * u) if z - .5 - 2.1 * u * u - .2 * u > 0 else (0, 0, -9); c.rotation_euler = (r + 9 * t, r * 2 + 7 * t, 0)
        for i, m in enumerate(P): [arm(m, j, 2.7, -.35 - .15 * math.sin(t * 13 + i), .2) for j in (0, 1)]; m['root'].location.z = .05 * abs(math.sin(t * 9 + i)); m['head'].rotation_euler.x = .3
        cam.put(lerp((.3, -1.9, .75), (.05, -1.5, .9), ease(t / T)), lerp((0, 4, 1.35), (0, 3.4, 1.40), ease(t / T)), None, .012, t)
    return f
def puffs(n=14, seed=3, col='#f0eef4', k=.55):
    m = mat('puff' + col, col, 1, sss=.3); see_through(m, m.node_tree.nodes['Principled BSDF'].outputs[0], k); R = RR(seed); return [(ball(1, (0, 0, -9), m, seg=14), R.random(), R.uniform(.05, .09), (1, -1)[i % 2]) for i in range(n)]
def s_furious():
    cave(); heap(0, 2.3, 1.05, .34); [crown((.72, 1.72, .22), 1.1, (.5, .3, 0)), goblet((-.72, 1.75, .18), 1.0, (.9, .3, 0))]; p = dragon(1.15); F = puffs(12); fl = [ball((.03, .03, .07), (0, 0, -9), mat('flm', '#ff9a2a', .5, emit=10), seg=12) for _ in range(6)]; cam = Cam(34)
    def f(t, T):
        sitd(p, t); sh = .010 * math.sin(t * 50) * ease((t - .5) / .6); put(p, sh, 2.35, .26, .10); mood(p, 'mad', (0, -.15 + .3 * ease(t / .5))); [arm(p, i, .9, .35, 1.9) for i in (0, 1)]; p['head'].rotation_euler = (-.10, .05 * math.sin(t * 9), .08 * math.sin(t * 5)); wing(p, .5 * ease((t - .3) / .3), 1 - .8 * ease((t - .3) / .3)); tailw(p, t * 3, .14, .15); r = ease((t - 1.1) / .15) * (1 - ease((t - 1.9) / .2)); gape(p, .42 * r); bpy.context.view_layer.update(); M = p['head'].matrix_world
        for o, q, s, e in F: u = (q + t * 1.1) % 1; v = M @ Vector((e * (.08 + .28 * u), .45 + .12 * u, .15 + .42 * u)); o.location = v; o.scale = (s * (.3 + 1.2 * u) * (1 - u ** 4) + .001,) * 3
        cam.put(lerp((.35, -.75, 1.35), (.03, -.25, 1.50), ease(t / T)), lerp((0, 2.2, 1.05), (0, 2.2, 1.30), ease(t / T)), None, .008 + .012 * r, t)
    return f
def pillow(loc, rot=(0, 0, 0), s=1.0): o = blob([((0, 0, 0), (.42, .26, .11)), ((.34, .18, 0), (.09, .09, .06)), ((-.34, .18, 0), (.09, .09, .06)), ((.34, -.18, 0), (.09, .09, .06)), ((-.34, -.18, 0), (.09, .09, .06))], .02, 8, 'pil'); o.data.materials.append(mat('pilw', '#ffd9e4', .95, sheen=.6, bump=.3, bump_scale=12)); o.location = loc; o.rotation_euler = rot; o.scale = (s,) * 3; return o
def s_picture():
    """Earlier. Full of hope."""
    cave(); p = dragon(1.1, True); q = pillow((0, 0, 0)); cam = Cam(33)
    def f(t, T): sitd(p, t); put(p, 0, 2.4, 0, -.12); mood(p, 'happy', (.3 * math.sin(t * 3), .2), .12 + .88 * blinkd(t, .8)); [arm(p, i, .95, -.32, 1.25) for i in (0, 1)]; q.location = (hnd(p, 0) + hnd(p, 1)) / 2 + Vector((0, -.10, -.02)); q.rotation_euler = (1.25, .05 * math.sin(t * 4), 0); p['head'].rotation_euler = (.0, .14 * math.sin(t * 4), 0); gape(p, .12); tailw(p, t * 2, .16, .15); cam.put(lerp((.3, -1.1, 1.4), (.02, -.7, 1.35), ease(t / T)), (0, 2.3, 1.10), None, .007, t)
    return f
def s_years():
    """One thousand scratches."""
    cave(); w = empty((0, 3.1, 1.75)); box((2.9, .25, 2.5), (0, .1, 0), mat('slab', '#8a7fa6', .9, bump=.7, bump_scale=3, vary=.15), parent=w, bevel=.08); ck = mat('scr', '#fff6e0', .8, emit=.35); M = []
    for r in range(4):
        for c in range(6):
            x, z = -1.12 + c * .43, .60 - r * .36; M += [box((.022, .012, .24), (x + .055 * k, -.035, z), ck, (0, .04 * (k % 2), 0), w) for k in range(4)] + [box((.30, .014, .022), (x + .08, -.042, z), ck, (0, -.6, 0), w)]
    text('1,000 YEARS', .27, (0, -.04, .98), mat('brY', '#ffd23f', .5, emit=.8), parent=w, depth=.01); p = dragon(.95); cam = Cam(33)
    def f(t, T):
        k = ease(t / 1.7); n = int(k * len(M)); [setattr(o, 'hide_render', i > n) for i, o in enumerate(M)]; sitd(p, t); put(p, .30, 2.05, 0, -.45); mood(p, 'happy' if t > 1.3 else 'sad', (-.5, .4), None if t > 1.3 else .5); arm(p, 1, 2.0 + .3 * math.sin(t * 26), .05, .4); arm(p, 0, .6, .05, 1.2); p['head'].rotation_euler = (.25, 0, -.35 + .04 * math.sin(t * 20)); cam.put(lerp((.45, -2.0, 1.55), (.05, -1.55, 1.50), ease(t / T)), lerp((0, 3, 1.35), (0, 3, 1.38), ease(t / T)), None, .006, t)
    return f
def s_coin():
    """Every one of them."""
    cave(); heap(0, 2.6, 1.4, .5, 300); C = coins([(0, 0, -9)] * 90, .07, 5); R = RR(6); Q = [(R.uniform(-.9, .9), R.uniform(1.2, 3.2), R.random(), R.uniform(0, 6)) for _ in C]; b = empty((0, 1.25, 1.35)); cyl(.34, .07, (0, 0, 0), GOLD(), parent=b, rot=(pi / 2, 0, 0)); _torus(.31, .025, (0, -.035, 0), GOLD(), b, (pi / 2, 0, 0)); ball((.17, .03, .17), (0, -.03, 0), mat('golds', '#c98a1a', .4, .9), b); cyl(.10, .02, (0, -.055, .02), GOLD(), .0, b, (pi / 2, 0, 0)); cam = Cam(33)
    def f(t, T):
        for c, (x, y, q, r) in zip(C, Q): u = (q + t * 1.3) % 1; c.location = (x, y, 3.2 - 3.1 * u); c.rotation_euler = (r + 8 * t, r + 6 * t, 0)
        b.location.z = lerp(2.2, 1.32, ease(t / .35)); b.rotation_euler = (0, 0, 4.5 * (1 - ease(t / .6)) + .3 * math.sin(t * 6)); cam.put((.1, -.55, 1.35), (0, 2, 1.25), None, .008, t)
    return f
def s_ring():
    """Sorry, ma'am. All of them."""
    town(); k = dragon(1.0); R_ = empty(); _torus(.065, .016, (0, 0, 0), GOLD(), R_, (pi / 2, 0, 0)); ball((.030, .030, .026), (0, 0, .088), mat('dia', '#dff6ff', .05, coat=1, emit=.3), R_, seg=8); g = person(skin='#f0c6a4', hair='#d9d4cc', shirt='#c05a9a', pants='#6a4a8a', style='bun', face='wow', scale=.62, glasses=True, head=1.45); cam = Cam(33)
    def f(t, T): sitd(k, t); put(k, .34, 2.6, 0, -.30); mood(k, 'sly', (.5, -.5)); arm(k, 0, lerp(.5, 1.55, ease(t / .3)), -.05, lerp(.9, .5, ease(t / .3))); arm(k, 1, .5, .1, 1.1); k['head'].rotation_euler = (-.22, 0, -.30); wing(k); u = ease((t - .35) / .35); cam_face(g, -.50, 1.95, 0, .45); stand(g); arm(g, 1, lerp(1.4, 2.6, u), .15, .3); arm(g, 0, .8, .1, 1.4); g['head'].rotation_euler = (.15, 0, .3); h = hnd(g, 1); c = hnd(k, 0, (0, .05, -.36)); R_.location = (h + Vector((0, -.04, .06))).lerp(c + Vector((0, -.05, 0)), u); R_.rotation_euler = (0, .3 * math.sin(t * 9), .4); cam.put(lerp((.1, -.55, 1.15), (-.05, -.15, 1.15), ease(t / T)), (-.05, 2.3, .92), None, .008, t)
    return f
def s_piles():
    cave(); H = heap(0, 2.6, 1.55, .62, 420); p = dragon(1.1); sk = empty(); bg = mat('sack', '#c9a070', .95, bump=.8, bump_scale=14); ball((.36, .36, .34), (0, 0, -.34), bg, sk); cyl(.11, .18, (0, 0, .02), bg, .17, sk); C = coins([(0, 0, -9)] * 46, .06, 8); R = RR(9); Q = [(R.uniform(-.25, .25), R.random(), R.uniform(-.2, .2), R.uniform(0, 6)) for _ in C]; X = [crown((.85, 1.75, .25), 1.1, (.3, .3, 0)), goblet((-.8, 1.7, .22), 1.1, (.2, .3, 0)), goblet((.45, 1.45, .12), .9, (1.3, 0, .5))]; cam = Cam(32)
    def f(t, T):
        k = ease(t / 1.9); H.scale = (lerp(.45, 1, k), lerp(.45, 1, k), lerp(.25, 1, k)); sitd(p, t); put(p, .45, 3.05, lerp(.05, .42, k), .20); mood(p, 'happy', (-.3, -.3)); gape(p, .2); [arm(p, i, 1.75, -.30, .25) for i in (0, 1)]; bpy.context.view_layer.update(); c = (hnd(p, 0) + hnd(p, 1)) / 2; sk.location = c + Vector((-.12, -.05, .05)); sk.rotation_euler = (0, -2.35 + .1 * math.sin(t * 12), 0); m = sk.location + Vector((-.14, -.05, -.06)); p['head'].rotation_euler = (-.1, .08 * math.sin(t * 8), -.2)
        for o, (dx, q, dy, r) in zip(C, Q): u = (q + t * 1.6) % 1; o.location = (m.x - .25 * u + dx * u, m.y - .35 * u + dy * u, m.z - 1.3 * u * u); o.rotation_euler = (r + 9 * t, r + 7 * t, 0)
        [setattr(x, 'scale', (1.1 * ease((t - .5 - .3 * i) / .2) + .001,) * 3) for i, x in enumerate(X)]; cam.put(lerp((.3, -1.6, 1.5), (.03, -1.2, 1.7), ease(t / T)), lerp((0, 2.5, .95), (.05, 2.6, 1.12), ease(t / T)), None, .01, t)
    return f
def s_nap():
    """Cap. Pillow. Stretch."""
    cave(); heap(0, 2.5, 1.5, .5, 380); p = dragon(1.1, True); pillow((-.85, 2.15, .62), (.2, .2, .3), 1.1); cam = Cam(33)
    def f(t, T): sitd(p, t); k = ease(t / .45); y = ease((t - .35) / .35) * (1 - ease((t - 1.35) / .3)); put(p, .1, 2.55, .36, .08); mood(p, 'happy', (0, 0), lerp(.15, 1, y)); [arm(p, i, lerp(.6, 2.75, k), -.45, .3) for i in (0, 1)]; gape(p, .62 * y); p['head'].rotation_euler = (.25 * y, .10 * math.sin(t * 3), 0); wing(p, .55 * k, 1 - .9 * k); tailw(p, t * 2, .14, .15); cam.put(lerp((.25, -1.2, 1.5), (.02, -.8, 1.5), ease(t / T)), lerp((0, 2.4, 1.2), (0, 2.4, 1.35), ease(t / T)), None, .008, t)
    return f
def s_small():
    """Is that... it?"""
    cave(); c = cubeg(.62, (-.42, 1.75, 0)); c.rotation_euler.z = .5; p = dragon(1.2, True); cam = Cam(33)
    def f(t, T): sitd(p, t); put(p, .42, 2.75, 0, -.35); mood(p, 'wow' if t < .55 else 'sad', (.45, -.6), None if t < .55 else .28 + .7 * blinkd(t, .75, .95)); p['head'].rotation_euler = (-.28, lerp(0, .22, ease((t - .5) / .3)), .25 * 0 - .25); [arm(p, i, .35, .05, .5) for i in (0, 1)]; arm(p, 1, lerp(.4, 1.35, ease((t - .8) / .2)), .0, .35); wing(p, -.3 * ease((t - .5) / .4), 1); cam.put(lerp((.3, -1.1, 1.35), (.0, -.75, 1.25), ease(t / T)), (0, 2.2, .95), None, .006, t)
    return f
def cubescene(): H = town(True, 4); return H
def s_cube():
    """Everything ever dug up, parked in a field."""
    cubescene(); g = cubeg(); g.rotation_euler.z = .5; P = folk(9, lambda i: (-1.3 + .32 * i, 1.55 + .22 * (i % 3), pi + .2)); C = coins([(0, 0, -9)] * 60, .09, 3); R = RR(4); Q = [(R.uniform(-1, 1), R.uniform(-1, 1), R.random(), R.uniform(0, 6)) for _ in C]; cam = Cam(33)
    def f(t, T):
        k = ease(t / 1.15); g.location = (0, 3.7, 0); g.scale = (1, 1, max(.01, k)) if k < 1 else (1 + .03 * math.exp(-(t - 1.15) * 6) * math.sin((t - 1.15) * 25),) * 2 + (1 - .04 * math.exp(-(t - 1.15) * 6) * math.sin((t - 1.15) * 25),)
        for c, (x, y, q, r) in zip(C, Q): u = (q + t * 1.2) % 1; z = 4.2 - (4.2 - 2.26 * k) * u; c.location = (x, 3.7 + y, z) if t < 1.05 else (0, 0, -9); c.rotation_euler = (r + 9 * t, r + 7 * t, 0)
        [(arm(p, 1, 2.3, -.2, .2), setattr(p['root'].location, 'z', .03 * abs(math.sin(t * 7 + i)))) for i, p in enumerate(P)]; cam.put(lerp((.5, -2.6, 1.1), (.1, -1.9, 1.3), ease(t / T)), lerp((0, 3.7, 1.05), (0, 3.7, 1.22), ease(t / T)), None, .008, t)
    return f
def s_feet():
    cubescene(); g = cubeg(loc=(0, 3.7, 0)); P = folk(5, lambda i: (-.9 + .45 * i, 1.9, pi)); tp = empty((-1.13, 2.50, 2.62)); wt = mat('wht', '#ffffff', .6, emit=.4); b = box((1, .03, .05), (.5, 0, 0), wt); b.parent = tp; e0 = box((.05, .03, .26), (0, 0, 0), wt, parent=tp); e1 = box((.05, .03, .26), (0, 0, 0), wt, parent=tp); n = text('74 FEET', .36, (0, 2.5, 2.92), wt, depth=.02); cam = Cam(33)
    def f(t, T): k = ease((t - .05) / .6); b.scale.x = max(.001, 2.26 * k); b.location.x = 1.13 * k; e1.location.x = 2.26 * k; u = ease((t - .45) / .2); n.scale = (max(.001, u * (1 + .15 * math.sin(pi * u))),) * 3; [arm(p, 0, 2.5, -.2, .2) for p in P]; cam.put(lerp((.3, -2.1, 1.35), (.0, -1.8, 1.5), ease(t / T)), lerp((0, 3.7, 1.42), (0, 3.7, 1.48), ease(t / T)), None, .006, t)
    return f
def lie(p, x, y, z, yaw, t=0): put(p, x, y, z, yaw); p['body'].rotation_euler = (-1.25, 0, 0); p['body'].location.z = .36; p['head'].rotation_euler = (1.10, 0, 0); [arm(p, i, 2.3, .25, .3) for i in (0, 1)]; wing(p, -.35, 1)
def s_tail():
    """It does not fit."""
    cubescene(); cubeg(loc=(0, 3.7, 0)); p = dragon(1.15, True); pillow((-.66, 2.95, 2.36), (0, 0, .2), .9); P = folk(5, lambda i: (-.8 + .5 * i, 1.7, pi)); cam = Cam(33)
    def f(t, T):
        lie(p, .30, 3.05, 2.24, -1.25); mood(p, 'mad' if t > 1.25 else 'sad', (.4, -.3), None if t > 1.25 else .35 + .65 * blinkd(t, .6)); p['head'].rotation_euler = (1.05, .0, .75)
        for i, g in enumerate(p['tail']): g.rotation_euler = ((1.20, .25, .35, .40, .25, .05, 0, -.05, -.15, -.2, -.2)[i], 0, .06 * math.sin(t * 3 - i * .5)); 
        sl = .05 * abs(math.sin(t * 2.2)); p['root'].location.z = 2.22; gape(p, .10 * (t > 1.25)); [arm(q, 0, 2.5, -.2 - .1 * math.sin(t * 9 + i), .2) for i, q in enumerate(P)]; cam.put(lerp((.6, -2.6, 2.0), (.3, -2.2, 2.15), ease(t / T)), lerp((.15, 3.6, 1.75), (.25, 3.6, 1.85), ease(t / T)), None, .008, t)
    return f
def s_ocean():
    sea(); p = dragon(1.1); bk = empty(); cyl(.13, .22, (0, 0, .11), mat('bkt', '#e0453a', .4, coat=.4), .17, bk); tube([(-.16, 0, .22), (-.1, 0, .36), (.1, 0, .36), (.16, 0, .22)], .010, mat('irn2', '#e8e8f0', .3, .8), bk); cam = Cam(32)
    def f(t, T): sitd(p, t); hop = abs(math.sin(t * 5.2)); put(p, .55 - .28 * t, 1.5 + .42 * t, .16 * hop * (t < 1.7), .45); mood(p, 'happy', (.3, .1)); gape(p, .15); arm(p, 0, .6 + .3 * hop, .25, .8); arm(p, 1, 1.9, -.25, .3); p['head'].rotation_euler = (.05, .08 * math.sin(t * 5), 0); wing(p, .3 * hop, .6); tailw(p, t * 2.5, .16, .1); bk.location = hnd(p, 0) + Vector((0, -.02, -.36)); bk.rotation_euler.y = .2 * math.sin(t * 5); cam.put(lerp((.3, -1.9, 1.35), (.05, -1.5, 1.25), ease(t / T)), lerp((.1, 2, .95), (.1, 2, 1.0), ease(t / T)), None, .01, t)
    return f
def s_gulp():
    """With a straw, like a professional."""
    sea(2.0); p = dragon(1.1); st = [mat('stwA', '#ffffff', .4), mat('stwB', '#ff5a5a', .4)]; cam = Cam(33); S = [cyl(.030, .085, (0, 0, -9), st[i % 2]) for i in range(18)]
    def f(t, T):
        sitd(p, t); sw = ease(t / T); put(p, .18, 2.55, -.10, -.35); p['body'].scale = (1 + .16 * sw, 1 + .16 * sw, 1); mood(p, 'happy', (.5, -.5), .25 + .75 * blinkd(t, .5)); [arm(p, i, .8, -.1, 1.3) for i in (0, 1)]; p['head'].rotation_euler = (-.22, 0, -.15); bpy.context.view_layer.update(); a = p['head'].matrix_world @ Vector((0, .42, .03)); b = Vector((-.62, 1.95, -.05)); d = b - a
        for i, o in enumerate(S): o.location = a + d * ((i + .5) / 18); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); o.scale = (1 + .35 * max(0, math.sin(t * 22 + i * 1.1)), 1 + .35 * max(0, math.sin(t * 22 + i * 1.1)), d.length / 18 / .085)
        cam.put(lerp((.15, -1.1, 1.25), (-.05, -.75, 1.2), ease(t / T)), (-.05, 2.2, .88), None, .006, t)
    return f
def s_ton():
    """A very large amount of water. A very small amount of rich."""
    sky('#3f93e8', '#a8dcf6', '#fff0c8', .95); sun((.9, .15, -.6), 4.2, '#ffe8c0', .02); bpy.context.scene.view_settings.exposure = .55; box((60, 60, .2), (0, 20, -.1), mat('sand', '#f2d9a0', .95, bump=.8, bump_scale=8, vary=.12)); clouds_(70, 15); w = mat('wcube', '#2f9fd0', .08, coat=1, sss=.2, vary=.25, bump=.5, bump_scale=3); c = empty((0, 4.6, 0)); box((3.0, 3.0, 2.5), (0, 0, 1.25), w, parent=c, bevel=.08); tube([(-1.5 + .15 * i, -1.5, 2.5 + .05 * (i % 2)) for i in range(21)], .05, mat('foam', '#ffffff', .9, sss=.3), c); wt = mat('wht', '#ffffff', .6, emit=.4); text('100,000,000', .37, (0, -1.53, 2.02), wt, parent=c, depth=.02); text('TONS OF SEA', .30, (0, -1.53, 1.62), wt, parent=c, depth=.02)
    pl = empty((-.25, 2.0, 0)); cyl(.40, .34, (0, 0, .17), mat('pdst', '#8a2440', .6, sheen=.4), parent=pl); cyl(.44, .04, (0, 0, .35), mat('wht2', '#ffffff', .8), parent=pl); n = ball((.036, .030, .030), (-.25, 2.0, .40), GOLD(), seg=14); gl = mat('spk', '#fff6c0', .5, emit=6); SP = [box((.006, .006, .14), (0, 1.97, .41), gl, (0, a, 0)) for a in (0, pi / 2, .8, -.8)]; [setattr(o.location, 'x', -.25) for o in SP]; lb = empty((-.25, 1.58, .17)); text('1 GRAM OF GOLD', .105, (0, 0, 0), wt, parent=lb, depth=.003); p = dragon(.78); cam = Cam(33)
    def f(t, T):
        k = ease((t - .9) / .9); sitd(p, t); put(p, lerp(.95, .62, k), 2.75, 0, lerp(-.1, -.45, k)); mood(p, 'wow' if t < 1.6 else 'sad', lerp((-.2, .6), (.6, -.8), k), None if t < 1.6 else .2 + .8 * blinkd(t, 2.0, 2.9)); p['head'].rotation_euler = (lerp(.35, -.30, k), 0, lerp(-.3, .25, k)); arm(p, 1, lerp(.6, 1.15, k), .0, .6); arm(p, 0, .5, .1, 1.2); z = ease((t - .95) / .2); n.scale = (max(.001, z),) * 3; [setattr(o, 'scale', (1, 1, max(.001, z * (.5 + .5 * abs(math.sin(t * 5 + i)))))) for i, o in enumerate(SP)]; lb.scale = (max(.001, ease((t - 1.15) / .25)),) * 3; cam.put(lerp((.25, -2.9, 1.5), (.0, -1.7, 1.15), ease((t - .5) / 2.4)), lerp((0, 4, 1.45), (.05, 2.6, 1.12), ease((t - .5) / 2.4)), None, .006, t)
    return f
def s_crumb():
    sea(3.2); p = dragon(1.15); n = ball((.028, .024, .024), (0, 0, 0), GOLD(), seg=12); gl = mat('spk', '#fff6c0', .5, emit=6); SP = [box((.009, .009, .17), (0, 0, 0), gl, (0, a, 0)) for a in (0, pi / 2)]; [setattr(o.data, 'name', 'sp') for o in SP]; cam = Cam(33)
    def f(t, T): sitd(p, t); put(p, -.16, 2.35, 0, .12); mood(p, 'sad', (.45, -.35), .30); arm(p, 1, 1.45, -.15, 1.25); arm(p, 0, .4, .1, .8); p['head'].rotation_euler = (-.22, .10, .10); c = hnd(p, 1, (0, .05, -.37)); n.location = c; [setattr(o, 'location', c) for o in SP]; [setattr(o, 'scale', (1, 1, .5 + .5 * abs(math.sin(t * 7 + i)))) for i, o in enumerate(SP)]; cam.put(lerp((.05, -.25, 1.45), (-.02, -.05, 1.42), ease(t / T)), (-.02, 2.0, 1.28), None, .005, t)
    return f
def s_ache():
    """Ow."""
    sea(3.6); p = dragon(1.1); m = mat('ill', '#9ad05a', .7); [ball((.05, .02, .035), (q * .150, .250, .075), m, p['head'], (0, 0, -q * .8)) for q in (1, -1)]; sf = empty((0, .02, .325), p['head']); so = mat('sfs', '#ff6a5a', .8, bump=.6, bump_scale=40); [tube([(0, 0, 0), (.11 * math.cos(a), .11 * math.sin(a), -.01)], .028, so, sf, [1.2, .5]) for a in (i * 2 * pi / 5 for i in range(5))]; D = [ball(.022, (0, 0, -9), pane(.6, (.7, .92, 1, 1)), seg=12) for _ in range(12)]; cam = Cam(33)
    def f(t, T):
        sitd(p, t); w = math.sin(t * 13); put(p, .02 * w, 2.5, 0, .05); p['body'].scale = (1.20 + .03 * w, 1.20 - .03 * w, .97); mood(p, 'sad', (0, -.2), .55); [arm(p, i, .75, -.28, 1.15) for i in (0, 1)]; p['head'].rotation_euler = (-.10, .16 * math.sin(t * 6), 0); b = ease((t - .35) / .1) * (1 - ease((t - .7) / .15)); gape(p, .08 + .35 * b); bpy.context.view_layer.update(); q = p['head'].matrix_world @ Vector((0, .42, .02))
        for i, o in enumerate(D): u = (t - .36 - .025 * i) / .5; o.location = q + Vector((.10 * math.sin(i * 2.4), -.9 * u, .35 * u - 1.3 * u * u)) if 0 < u < 1 else (0, 0, -9)
        cam.put(lerp((.15, -1.0, 1.15), (.0, -.75, 1.15), ease(t / T)), (0, 2.3, .92), None, .008, t)
    return f
def s_where():
    cave(); cubeg(.55, (-.85, 2.9, 0)).rotation_euler.z = .4; p = dragon(1.15); cam = Cam(33)
    def f(t, T): sitd(p, t); k = ease(t / .25); put(p, .1, 2.4, 0, 0); mood(p, 'sad', (.5 * math.sin(t * 6), .1), .1); p['brow'][0].location.z = .36; [arm(p, i, .75 * k + .2, .75 * k, 1.5 * k) for i in (0, 1)]; p['head'].rotation_euler = (.05, .24 * k, .15 * math.sin(t * 5)); wing(p, .2, .7); cam.put(lerp((.2, -.95, 1.35), (.0, -.65, 1.35), ease(t / T)), (.03, 2.3, 1.05), None, .006, t)
    return f
def s_down():
    """Straight through the floor."""
    sky('#3f93e8', '#a8dcf6', '#fff0c8', .9); bpy.context.scene.view_settings.exposure = .6; area((1, -3, 1), (0, 2, 0), 3, 200, '#fff0dc'); R = RR(4); L = (('#7fb84a', .25), ('#8a5a34', 1.3), ('#a8825a', 1.5), ('#7a7486', 2.2), ('#5a5068', 2.6), ('#6a2f2a', 2.4), ('#c8401f', 2.4), ('#ff7a1f', 3.0)); z = 0
    for i, (c, h) in enumerate(L):
        m = mat('lay%d' % i, c, .9, bump=1.2, bump_scale=3, vary=.3, emit=(0, 0, 0, 0, 0, .1, .9, 2.0)[i]); nn = 40; grid(lambda u, v, z=z, h=h, i=i: (8 * (u - .5), 3.0 - .02 * i, z + .08 * math.sin(u * 23 + i * 2) * (i > 0) - (h + .5) * (1 - v)), nn, 2, m); z -= h
        if 0 < i < 6: [ball((R.uniform(.08, .22), .1, R.uniform(.06, .14)), (R.uniform(-1.3, 1.3), 2.95, z + h * R.uniform(.25, .8)), mat('stn%d' % (i % 2), ('#d9cdb8', '#4a4454')[i % 2], .8), seg=16) for _ in range(6)]
    bn = mat('bone', '#f6efdc', .6); [tube([(-.35, 2.9, -.9), (.25, 2.9, -.75)], .035, bn), [ball(.055, (x, 2.9, -.83 + dz), bn, seg=14) for x, dz in ((-.37, -.02), (-.34, -.12), (.27, .12), (.28, .03))]]; p = dragon(.8); pt((0, 1.6, z + 2), 120, '#ff9a3a', .5); cam = Cam(33); Z = z
    def f(t, T): sitd(p, t); put(p, 0, 3.4, .05, 0); mood(p, 'wow', (0, -.9)); p['head'].rotation_euler.x = -.5; y = lerp(.5, Z + 1.3, ease((t - .08) / .95) ** 1.2); cam.put((0, -.6, y), (0, 3, y - .05), None, .012, t)
    return f
def cutaway(r=1.0):
    """The Earth with a slice out of the front, and what is inside."""
    import bmesh
    g = empty(); e = earth(r); bpy.context.view_layer.update(); e.parent = g; e.rotation_euler.z = facing(-60); e = next(o for o in e.children_recursive if o.type == 'MESH'); bpy.context.view_layer.update(); M = e.matrix_world.copy(); b = bmesh.new(); b.from_mesh(e.data); [b.faces.remove(f) for f in [f for f in b.faces if (lambda c: abs(c.x) < -c.y * .95)(M @ f.calc_center_median())]]; b.to_mesh(e.data); b.free()
    for k, (r0, c, em) in enumerate(((.995, '#8a4a2f', .0), (.975, '#e0562a', .45), (.78, '#f07a2a', .7), (.56, '#ffb02f', 1.3))):
        m = mat('cut%d' % k, c, .8, emit=em, bump=.5, bump_scale=5, vary=.2)
        for s in (1, -1): d = Vector((s * .70, -.714, 0)); nrm = Vector((-s * .714, -.70, 0)) * (.0015 * k); me = bpy.data.meshes.new('hd'); v = [tuple(nrm)] + [tuple(nrm + d * r * r0 * math.cos(a) + Vector((0, 0, r * r0 * math.sin(a)))) for a in (-pi / 2 + pi * i / 64 for i in range(65))]; me.from_pydata(v, [], [(0, i + 1, i + 2) for i in range(64)]); me.materials.append(m); o = bpy.data.objects.new('hd', me); bpy.context.collection.objects.link(o); o.parent = g
    co = ball((r * .33,) * 3, (0, 0, 0), mat('coreg', '#ffc02a', .22, .9, bump=.9, bump_scale=9, emit=.5), g, seg=64); pt((0, -.55, .1), 14, '#ffd060', .1, g); return g, co
def s_core():
    stars(260); g, co = cutaway(); atmos(1.022, g) if False else None; sun((.95, .1, -.5), 4.2, '#fff4e2', .01); area((-3, -4, 2), (0, 0, 0), 3, 130, '#c4dcff'); R = RR(3); C = coins([(0, 0, 0)] * 70, .026, 4); Q = []
    for c in C: a, b = R.uniform(0, 2 * pi), R.uniform(-1, 1); q = math.sqrt(1 - b * b); Q.append((Vector((q * math.cos(a), q * math.sin(a), b)), R.random()))
    n = text('99%+', .30, (0, -1.15, -.03), mat('wht', '#ffffff', .6, emit=.9), depth=.02); n2 = text('OF THE GOLD', .13, (0, -1.15, -.22), mat('wht', '#ffffff', .6, emit=.9), depth=.01); cam = Cam(33)
    def f(t, T):
        for c, (d, q) in zip(C, Q): u = (q + t * .5) % 1; c.location = d * (.34 + .16 * abs(math.sin(u * pi))); c.rotation_euler = (t * 4 + q * 9, t * 3, 0)
        co.rotation_euler.z = t * .5; u = ease((t - .75) / .2); w = 1 - ease((t - 2.9) / .25); [setattr(o, 'scale', (max(.001, u * w * (1 + .04 * math.sin(t * 6))),) * 3) for o in (n, n2)]; g.rotation_euler = (.12, 0, .10 * math.sin(t * 1.1)); cam.put(lerp((.3, -5.2, .7), (.0, -3.7, .25), ease(t / T)), (0, 0, 0), None, .003, t)
    return f
def s_ontop():
    """The world's best mattress."""
    stars(260); g, co = cutaway(); sun((.95, .1, -.5), 4.2, '#fff4e2', .01); area((-3, -4, 2), (0, 0, .5), 3, 170, '#c4dcff'); p = dragon(.50, True); pl = pillow((-.30, -.32, 1.0), (0, -.3, .2), .45); Z = [text('Z', .15, (0, 0, -9), mat('wht', '#ffffff', .6, emit=.9), depth=.006) for _ in range(4)]; cam = Cam(33)
    def f(t, T):
        lie(p, .04, -.22, .925, -1.15); wake = ease((t - 1.25) / .15); mood(p, 'sleep' if t < 1.25 else 'wow', (.6, -.9), 1 - wake); p['head'].rotation_euler = (1.12 - .25 * wake, .0, .85); gape(p, .12 + .1 * math.sin(t * 5) * (1 - wake) + .2 * wake); p['body'].scale = (1, 1, 1 + .03 * math.sin(t * 4))
        for i, k in enumerate(p['tail']): k.rotation_euler = ((1.25, .05, .12, .16, .18, .18, .15, .1, 0, -.1, -.1)[i], 0, .05 * math.sin(t * 2 - i * .5))
        for i, o in enumerate(Z): a = (t * .7 + i / 4) % 1; o.location = (-.38 - .15 * math.sin(a * 5), -.6, 1.38 + .5 * a); o.scale = (max(.001, math.sin(pi * a) * (1 - wake)),) * 3
        co.rotation_euler.z = t * .5; g.rotation_euler = (.06, 0, .05 * math.sin(t)); cam.put(lerp((.2, -4.0, 1.25), (.0, -4.5, .95), ease(t / T)), lerp((0, 0, .85), (0, 0, .42), ease(t / T)), None, .003, t)
    return f
def s_gives():
    """Returns accepted without a receipt."""
    town(); p = dragon(1.05); P = folk(7, lambda i: ((-.40, .38, -.12, .18, -.44, .42, .0)[i], 1.75 + .36 * i, 0)); C = coins([(0, 0, -9)] * 130, .045, 3); R = RR(4); Q = [(R.uniform(-1.3, 1.3), R.random(), R.uniform(-2.6, .6), R.uniform(0, 6)) for _ in C]; coins([(R.uniform(-.5, .5), R.uniform(1.4, 5), .02) for _ in range(90)], .04, 7); cam = Cam(31)
    def f(t, T):
        y = 4.5 - .25 * t; z = 2.0 + .10 * math.sin(t * 9); flyd(p, t, 1.5); put(p, .1 * math.sin(t * 2), y, z, .15 * math.sin(t * 2)); mood(p, 'sad' if t < .6 else 'happy', (0, -.5)); [arm(p, i, 1.2, .5 + .3 * math.sin(t * 8), .3) for i in (0, 1)]
        for c, (dx, q, dy, r) in zip(C, Q): u = (q + t * .6) % 1; c.location = (dx * (.4 + .6 * u), y + dy, max(.02, z - .3 - 2.0 * u)); c.rotation_euler = (r + 7 * t, r * 2 + 6 * t, 0)
        for i, m in enumerate(P): [arm(m, j, 2.7, -.35 - .15 * math.sin(t * 9 + i), .2) for j in (0, 1)]; m['root'].location.z = .10 * abs(math.sin(t * 6 + i)); m['head'].rotation_euler.x = .25
        cam.put(lerp((.3, -1.9, .85), (.05, -1.6, .95), ease(t / T)), lerp((0, 3.6, 1.30), (0, 3.4, 1.28), ease(t / T)), None, .01, t)
    return f
def spoon(s=1.0): g = empty(); g.scale = (s,) * 3; gd = GOLD(); tube([(0, 0, -.16), (0, .006, -.05), (0, 0, .07)], .010, gd, g, [1.5, .8, .9]); o = ball((.042, .012, .058), (0, 0, .12), gd, g); return g
def s_spoon():
    cave(); p = dragon(1.15); s = spoon(1.5); gl = mat('spk', '#fff6c0', .5, emit=8); SP = [box((.007, .007, .16), (0, 0, 0), gl, (0, a, 0)) for a in (0, pi / 2)]; cam = Cam(36)
    def f(t, T): sitd(p, t); put(p, .08, 2.3, 0, .05); mood(p, 'sly', (lerp(-.6, .5, ease((t - .1) / .2)), 0)); arm(p, 1, 1.3, .10, 1.25); arm(p, 0, .5, -.1, 1.2); p['head'].rotation_euler = (-.05, -.10, .12); c = hnd(p, 1, (0, .05, -.33)); s.location = c + Vector((0, -.03, .18)); s.rotation_euler = (0, -.25, .2); k = max(0, math.sin((t - .25) * 6)); [(setattr(o, 'location', c + Vector((-.06, -.09, .40))), setattr(o, 'scale', (1, 1, max(.001, k)))) for o in SP]; cam.put(lerp((.05, -.35, 1.42), (-.03, -.10, 1.38), ease(t / T)), (-.02, 2.1, 1.22), None, .005, t)
    return f
def s_cta():
    """Asleep on a field, spoon in hand, richest mattress in the world."""
    cave(.9); p = dragon(1.1, True); s = spoon(1.5); rg = mat('rug', '#c8405a', .95, sheen=.6, bump=.5, bump_scale=14); cyl(1.45, .03, (0, 2.4, .015), rg); _torus(1.40, .035, (0, 2.4, .03), mat('rugf', '#ffd98a', .9)); pillow((.78, 2.05, .14), (0, 0, -.3), 1.0); cam = Cam(33)
    def f(t, T): sitd(p, t); put(p, -.02, 2.5, .03, .05); k = ease((t - .3) / .35); mood(p, 'happy' if t < 2.3 else 'sly', (0, -.05), None if t < 2.3 and not blinkd(t, .9, 1.9) else max(.3, blinkd(t, .9, 1.9))); arm(p, 0, lerp(.5, 2.55, k), -.35 - .22 * math.sin(t * 8) * k, .25); arm(p, 1, 1.15, .05, 1.2); gape(p, .15 * abs(math.sin(t * 5)) * (t < 2.2)); p['head'].rotation_euler = (0, .10 * math.sin(t * 2.5), 0); tailw(p, t * 2, .15, .15); wing(p, .2 * k, 1 - .3 * k); s.location = hnd(p, 1, (0, .05, -.33)) + Vector((0, -.03, .18)); s.rotation_euler = (0, -.2, .2 + .2 * math.sin(t * 3)); cam.put(lerp((.3, -1.35, 1.45), (.03, -.95, 1.42), ease(t / T)), (0, 2.3, 1.06), None, .007, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
