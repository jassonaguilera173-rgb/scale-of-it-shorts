"""Episode: The World Froze. You Didn't.  Usage: python frozen.py SHOT OUT_DIR [first] [last] [step] [--draft]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from kitten import car
FPS = 24
SHOTS = {'hook': 5.65, 'freeze': 3.85, 'alone': 1.07, 'coffee': 1.46, 'birds': 1.74, 'party': 1.7, 'car': 2.79, 'spark': 2.52, 'silence': 4.12, 'dark': 4.96, 'friend': 3.68, 'sit': 2.31, 'years': 3.09, 'splash': 2.13, 'blinks': 2.89, 'anywhere': 4.19, 'cta': 5.15}
FAST = {'freeze', 'splash', 'party'}
CALM = {'freeze': [(2.5, 9)], 'splash': [(0, .2), (1.1, 9)]}
LAWN = {'hook', 'blinks', 'anywhere', 'cta', 'sit'}
DAY = ('#1f6fd6', '#6fb3f0', '#dcefff')
ME = dict(shirt='#e4572e', hair='#7a4a22', skin='#f0c6a4', pants='#3d4a66', collar='#ffffff')
PAL = dict(shirt='#2fa39a', hair='#1c120c', skin='#7a4a2c', pants='#c9a56a', style='curly', glasses=True)
def me(face='happy', aged=False):
    p = person(face=face, **{**ME, 'style': 'long' if aged else 'short', 'hair': '#9a8a78' if aged else '#7a4a22'}); lids(p)
    if aged: p['beard'] = beard(p['head'], '#9a8a78', 1.25)
    return p
def pal(face='happy'): p = person(face=face, **PAL); lids(p); return p
def pt(loc, e, col, r=.3): l = bpy.data.lights.new('pt', 'POINT'); l.energy = e; l.color = rgb(col)[:3]; l.shadow_soft_size = r; o = bpy.data.objects.new('pt', l); bpy.context.collection.objects.link(o); o.location = loc; return o
def wave(p, i, w, s=1.0): arm(p, i, 2.9, -(.50 + .22 * w) * s, .12)
def seated(p, x, y=0.0, yaw=pi): p['root'].location = (x, y, -.30); p['root'].rotation_euler.z = yaw; sit(p, .07, -1.45, 1.5)

def bench():
    g = empty(name='bench'); W = mat('slat', '#b9743a', .5, bump=.4, bump_scale=14, vary=.2); I = mat('iron', '#22302c', .4, .7)
    [box((1.9, .10, .035), (0, -.20 + i * .125, .46), W, parent=g, bevel=.01) for i in range(4)]; [box((1.9, .03, .10), (0, .235 + .03 * i, .62 + i * .14), W, (-.18, 0, 0), g, .01) for i in range(3)]
    for s in (1, -1): tube([(s * .82, -.25, 0), (s * .82, -.22, .25), (s * .82, -.24, .44), (s * .82, .2, .44), (s * .82, .30, .98)], .022, I, g); tube([(s * .82, .28, 0), (s * .82, .22, .25), (s * .82, .2, .44)], .022, I, g); tube([(s * .82, -.24, .44), (s * .82, -.24, .66), (s * .82, .0, .70), (s * .82, .24, .68)], .02, I, g)
    return g

def park(dusk=False, leaves=True):
    """Park bench on a path, trees, a lake and a city skyline; leaves and a butterfly hang in the air."""
    from hole import ground_ring, blades
    lawn = ground_ring(.02, mat('grass', '#5aa336', .85, vary=.3, bump_scale=1.5, bump=.4), 16); blades(lawn, 26000); P = mat('path', '#d9c7a0', .95, bump=.5, bump_scale=14, vary=.12); box((30, 1.5, .03), (0, -1.5, .012), P, bevel=.01); g = empty(); bench()
    box((80, 22, .02), (0, 28, .03), mat('lake', '#2f86c4', .08, coat=1, bump=.3, bump_scale=1.5)); box((120, 40, .1), (0, 58, -.02), mat('far', '#6fa84a', .9, vary=.2, bump_scale=.3))
    R = random.Random(3); fac = [windows_mat(f'w{i}', c, '#ffd48a', (.5, .4), .1 if not dusk else .5, 1.6) for i, c in enumerate(('#c9b8a2', '#8fa6b8', '#b8715a', '#e8e2d6'))]; [haze(m, rgb('#cfe4f6' if not dusk else '#f0b090'), .007) for m in fac]
    for i in range(20): h = R.uniform(12, 40); boxes([((R.uniform(5, 8), 6, h), (-52 + i * 5.5, 52 + R.uniform(0, 12), h / 2))], R.choice(fac))
    tree((-3.6, 3.4, 0), 5.6, g, 3, '#e0902c'); tree((3.9, 4.4, 0), 6.2, g, 8, '#5a9c34'); tree((-7.5, 9, 0), 6, g, 5, '#6aa838'); tree((8, 11, 0), 6.5, g, 2, '#d9742a')
    lm = [mat('leafs%d' % i, c, .6, sss=.3) for i, c in enumerate(('#f0a030', '#e2672a', '#f5c542'))]; out = []
    if leaves:
        for i in range(70):
            x, y, z = R.uniform(-2.4, 2.2), R.uniform(-1.6, 2.6), R.uniform(.3, 3.2)
            if y < .5 and abs(x) < 1.15: y = R.uniform(.7, 2.6)
            o = ball((.055, .035, .006), (x, y, z), R.choice(lm), seg=10, rot=(R.uniform(0, 6), R.uniform(0, 6), R.uniform(0, 6))); out.append(o)
    [ball((.055, .035, .006), (R.uniform(-2.6, 2.6), R.uniform(-2.2, 2.6), .05), R.choice(lm), seg=10, rot=(R.uniform(-.3, .3), R.uniform(-.3, .3), R.uniform(0, 6))) for _ in range(50)]
    lp = mat('lampp', '#22302c', .4, .7); cyl(.045, 2.9, (1.75, .5, 1.45), lp, .03); ball((.15, .15, .19), (1.75, .5, 3.0), mat('globe', '#fff2d0', .2, emit=.6 if not dusk else 6))
    if dusk: sky('#2c4a9a', '#e08a80', '#ffc98a', .85); sun((1.15, 0, -2.5), 3.8, '#ffb070', .02); area((-1.5, -4, 2.5), (0, 0, 1), 2, 110, '#ffe0c0')
    else: sky(*DAY, .95); sun((.80, 0, .6), 5, '#fff1d6', .01); area((-1.5, -4, 2.5), (0, 0, 1), 2, 90, '#e4ecff')
    return out

def bird(col='#3a6fc4', parent=None):
    g = empty(parent=parent, name='bird'); m = mat('bird', col, .7, sheen=.5); w = mat('bbel', '#f5efe0', .7); ball((.05, .10, .05), (0, 0, 0), m, g); ball((.04, .07, .035), (0, .01, -.022), w, g); ball(.042, (0, .10, .035), m, g); cyl(.014, .04, (0, .152, .03), mat('beak', '#f0a020', .5), .0, g, (-pi / 2, 0, 0)); [ball(.008, (s * .03, .125, .048), mat('beye', '#0a0a0a', .1, coat=1), g) for s in (1, -1)]; box((.05, .10, .01), (0, -.13, .01), m, (.2, 0, 0), g, .004); ws = []
    for s in (1, -1): a = empty((s * .035, .02, .02), g); ball((.12, .05, .010), (s * .11, -.01, 0), m, a); ws.append(a)
    return g, ws

def cafe_street(n=26, seed=3):
    """Sunny shopping street with a clock on the corner and a crowd mid-step. Returns (crowd, cars)."""
    R = random.Random(seed); sky(*DAY, .95); box((9, 200, .1), (0, 60, -.05), mat('road', '#50545c', .85, bump=.4, bump_scale=9, vary=.15)); boxes([((.5, 2.6, .02), (-3.6 + i * .9, 2.6, .01)) for i in range(9)], mat('zebra', '#f7f3e2', .7)); [box((4, 200, .2), (s * 6.4, 60, .05), mat('walk', '#cfc8ba', .85, bump=.25, vary=.08), bevel=.03) for s in (1, -1)]
    fac = [windows_mat(f'f{i}', w, '#ffd48a', sc, .12, 1.2) for i, (w, sc) in enumerate([('#c9b8a2', (.42, .31)), ('#8fa6b8', (.3, .3)), ('#b8715a', (.45, .29)), ('#e8e2d6', (.36, .3))])]; aw = ['#d9363e', '#2f8f5b', '#2f78d6', '#f2b134']; gl = mat('shop', '#21384a', .06, coat=1)
    for s in (1, -1):
        y = -8; i = 0
        while y < 130: w = R.uniform(8, 13); h = R.uniform(10, 18) if y < 30 else R.uniform(16, 42); boxes([((10, w - .3, h), (s * 13.4, y + w / 2, h / 2 + .1))], fac[(i + (s > 0)) % 4]); box((.1, w - 1.6, 2.3), (s * 8.36, y + w / 2, 1.5), gl); box((1.5, w - 1.2, .09), (s * 7.9, y + w / 2, 3.05), mat('awn', aw[(i * 2 + (s > 0)) % 4], .8), (0, s * .32, 0), bevel=.02); y += w; i += 1
    hz = rgb('#cfe4f6'); [haze(m, hz, .006) for m in fac]
    B = mat('post', '#1f3a34', .35, .7); cyl(.09, 3.6, (3.9, 4.6, 1.8), B); ck = empty((3.9, 4.6, 3.95)); _torus(.52, .06, (0, -.02, 0), B, ck, (pi / 2, 0, 0)); cyl(.5, .14, (0, 0, 0), mat('face', '#fffaf0', .5, emit=.25), parent=ck, rot=(pi / 2, 0, 0)); k = mat('ink', '#15171a', .5)
    for h in range(12): a = h * pi / 6; box((.025, .02, .09), (.41 * math.sin(a), -.08, .41 * math.cos(a)), k, (0, a, 0), ck)
    hh, mh = empty(parent=ck), empty(parent=ck); box((.04, .02, .28), (0, -.09, .12), k, parent=hh); box((.028, .02, .40), (0, -.10, .18), k, parent=mh); hh.rotation_euler.y = (3 + 14 / 60) * pi / 6; mh.rotation_euler.y = 14 * pi / 30
    looks = [dict(shirt='#3b82c4', hair='#c8752c', skin='#f0c9a4', style='long'), dict(shirt='#f2f2f2', hair='#120b08', skin='#7a4a2c', pants='#2b2f3a'), dict(shirt='#8e5bb5', hair='#3a2418', skin='#c98a62', style='bun'), dict(shirt='#f0913a', hair='#5b3a28', skin='#f3d3b8', cap='#2f6f73'), dict(shirt='#58a65c', hair='#1a1210', skin='#a8683c', style='curly'), dict(shirt='#26304a', hair='#8a8a8c', skin='#e8b088', glasses=True, collar='#ffffff')]; base = [person(face=('happy', 'wow', 'happy')[i % 3], **l) for i, l in enumerate(looks)]; C = []
    for i in range(n):
        p = base[i] if i < len(base) else clone_p(base[(i + i // 6) % len(base)]); s = R.choice((1, -1)); x = R.uniform(4.7, 7.2) * s if i % 3 else (-3.5, 2.7, -2.3, 3.6, -1.5, 1.7)[(i // 3) % 6] + R.uniform(-.2, .2); y = R.uniform(1.8, 3.4) if not i % 3 else R.uniform(3.5, 34); dr = R.choice((1, -1)); yaw = (pi / 2 * -dr if not i % 3 else (0 if dr > 0 else pi)) + R.uniform(-.2, .2)
        if abs(x) < .9 and y < 4: x += 1.6 * (1 if x > 0 else -1)
        p['root'].location = (x, y, .15 if abs(x) > 4.4 else 0); p['root'].rotation_euler.z = yaw; C.append((p, x, y, yaw, R.uniform(0, 3), R.uniform(.9, 1.2))); walk(p, C[-1][4], 1.7)
    cs = [car((-2.2, 8.5, 0), '#2f78d6', None, .0), car((2.1, 13, 0), '#f2c12e', None, pi), car((-2.3, 20, 0), '#f4f4f4', None, 0)]; sun((.80, 0, .5), 5, '#fff1d6', .01); area((-3, -8, 5), (0, 2, 1), 4, 260, '#dbeaff'); return C, cs, (hh, mh)

def step(C, t, move=1.0):
    for p, x, y, yaw, ph, v in C: dz = walk(p, ph + t, 1.7); d = 1.35 * v * t * move; p['root'].location = (x - math.sin(yaw) * d, y + math.cos(yaw) * d, (.15 if abs(x) > 4.4 else 0) + dz)

def s_hook():
    park(); p, q = me('sad', True), pal(); seated(p, -.36, yaw=pi + .1); seated(q, .40, yaw=pi - .12); wave(q, 0, .4); arm(q, 1, .55, .1, .7); q['head'].rotation_euler = (0, -.08, -.25); blink_p(q, 0, (9,)); cam = Cam(33, 3.5)
    def f(t, D):
        k = ease((t - 2.5) / .4); pk = ease((t - 3.5) / .2) - ease((t - 3.85) / .2) + ease((t - 4.05) / .2) - ease((t - 4.5) / .25); p['head'].rotation_euler = (-.14 * (1 - k), .05 * math.sin(t), lerp(.12 * math.sin(t * 1.1), .85, k)); arm(p, 1, .55 + .75 * pk, .08, .75 - .45 * pk); arm(p, 0, .55, .08, .75); p['arms'][1].rotation_euler.z = .95 * pk; p['body'].rotation_euler.x = .03 * math.sin(t * 2) - .05; blink_p(p, t, (.8, 2.55, 4.9)); e = ease(t / 2.6); m = ease((t - 2.5) / 2.2); cam.put(lerp(lerp((1.0, -1.75, 1.15), (.35, -2.7, 1.15), e), (-.15, -2.45, 1.15), m), lerp(lerp((.45, 0, 1.03), (.05, 0, .92), e), (.02, 0, .92), m), (.1, -.1, 1.0), .01, t)
    return f

TF = 2.32
def s_freeze():
    C, cs, _ = cafe_street(28); p = me('happy'); p['root'].rotation_euler.z = pi; cam = Cam(26, 7); bs = [bird(c) for c in ('#3a6fc4', '#5a4a40', '#3a6fc4', '#c44a3a')]; B = [(-1.5, 4, 3.6), (.6, 6, 4.4), (1.8, 5, 3.3), (-.4, 8, 5.2)]
    def f(t, D):
        u = min(t, TF) - TF; step(C, u); [setattr(c.location, 'y', y + s * 5 * u) for c, y, s in zip(cs, (8.5, 13, 20), (-1, 1, -1))]; y = lerp(6.0, 2.2, min(1, t / 2.9)); w = ease((2.95 - t) / .25); stand(p); dz = walk(p, t, 1.8, .55 * w); p['root'].location = (.1, y, dz); k = ease((t - 2.75) / .3); p['head'].rotation_euler = (0, 0, .95 * math.sin((t - 2.8) * 4.5) * k); blink_p(p, t, (1.0, 2.7)); arm(p, 0, .5 * k, .35 * k, .9 * k) if k > .1 else None; arm(p, 1, .5 * k, .35 * k, .9 * k) if k > .1 else None
        for i, ((b, ws), l) in enumerate(zip(bs, B)): b.location = (l[0] + u * 1.5, l[1], l[2] + .1 * math.sin(u * 5)); b.rotation_euler.z = -pi / 2; a = .8 * math.sin(u * 22 + i); ws[0].rotation_euler.y = -a; ws[1].rotation_euler.y = a
        e = ease(t / D); cam.put(lerp((1.7, -4.4, 2.5), (.5, -3.5, 1.9), e), lerp((1.2, 4, 2.35), (.3, 3, 1.55), e), (.1, y, 1.3), .03 * (1 if t < TF else .15), t)
    return f

def s_alone():
    C, cs, _ = cafe_street(20, 5); p = me('wow'); p['root'].location = (0, .4, 0); p['root'].rotation_euler.z = pi; stand(p); cam = Cam(44, 3)
    def f(t, D): p['head'].rotation_euler = (0, 0, .8 * math.sin(t * 7)); arm(p, 0, .7, .3, 1.3); arm(p, 1, .7, .3, 1.3); blink_p(p, t, (.45,)); cam.put(lerp((.1, -2.6, 1.5), (0, -1.7, 1.55), ease(t / D)), (0, .4, 1.42), (0, .3, 1.5), .01, t)
    return f

def spill(k=1.0):
    """Coffee thrown out of a cup, as one stretched ribbon with drops."""
    m = mat('coffee', '#4a230e', .06, coat=1); P = [(0, 0, 0), (-.05, 0, .07), (-.12, 0, .11), (-.20, .01, .11), (-.27, 0, .07), (-.33, .01, 0)]; r = [.030, .027, .024, .026, .020, .024]; parts = []
    for i in range(len(P) - 1):
        for j in range(5): q = j / 5; parts.append((lerp(P[i], P[i + 1], q), (lerp(r[i], r[i + 1], q) * (1 + .15 * math.sin(i * 5 + j * 2)),) * 3))
    o = blob(parts, .006, 4, 'spill'); o.data.materials.append(m); R = random.Random(4); g = empty(); o.parent = g; [ball(R.uniform(.006, .016), (R.uniform(-.42, -.05), R.uniform(-.05, .05), R.uniform(-.06, .19)), m, g, seg=12) for _ in range(16)]; return g, m

def s_coffee():
    C, cs, _ = cafe_street(16, 7); w = person(shirt='#f2f2f2', hair='#120b08', skin='#7a4a2c', pants='#2b2f3a', face='wow'); w['root'].location = (.62, .9, 0); w['root'].rotation_euler.z = pi / 2 + .4; walk(w, .6, arms=False); w['body'].rotation_euler.x = -.35; arm(w, 0, 1.2, .1, .5); arm(w, 1, 1.5, .1, .3); m = mug(None, '#f4efe4'); m.location = (.12, .62, 1.42); m.rotation_euler = (0, -1.1, 0); m.scale = (1.7,) * 3; s, _m = spill(); s.location = (.02, .62, 1.47); s.scale = (1.7,) * 3; p = me('wow'); p['root'].location = (-.95, 1.0, 0); p['root'].rotation_euler.z = -pi / 2 - .35; stand(p); cam = Cam(40, 3)
    def f(t, D): arm(p, 0, .3, .1, .4); k = ease((t - .3) / .5); arm(p, 0, lerp(.3, 1.5, k), 0, .25 + .05 * math.sin(t * 8)); p['head'].rotation_euler = (-.05, .12 * math.sin(t * 4), .1); blink_p(p, t, (.5,)); cam.put(lerp((-.35, -1.35, 1.42), (-.1, -1.75, 1.5), ease(t / D)), (-.18, .7, 1.46), (-.15, .62, 1.46), .008, t)
    return f

def s_birds():
    """Five birds hang over the street; he hops up and taps one, and it only wobbles."""
    C, cs, _ = cafe_street(14, 9); p = me('happy'); p['root'].location = (-.05, .6, 0); p['root'].rotation_euler.z = pi - .2; bs = [bird(c) for c in ('#3a6fc4', '#c44a3a', '#3a6fc4', '#5a4a40', '#e0a030', '#3a6fc4')]; L = [(.34, .35, 2.28), (-.75, 1.2, 2.7), (.95, 1.8, 2.75), (-.1, 2.2, 3.1), (-1.3, 2.5, 2.3), (1.3, 1.0, 2.15)]; [(setattr(b, 'scale', (1.7,) * 3), setattr(b, 'location', l), setattr(ws[0].rotation_euler, 'y', (-.7, .5)[i % 2]), setattr(ws[1].rotation_euler, 'y', (.7, -.5)[i % 2]), setattr(b.rotation_euler, 'z', -1.4)) for i, ((b, ws), l) in enumerate(zip(bs, L))]; cam = Cam(31, 4)
    def f(t, D):
        h = .17 * max(0, math.sin((t - .15) * 5.5)); p['root'].location.z = h; stand(p); arm(p, 0, .4, .3, .5); wave(p, 1, -.5); [setattr(p['knees'][i], 'rotation_euler', (-h * 4, 0, 0)) for i in (0, 1)]; [setattr(p['legs'][i], 'rotation_euler', (h * 2, 0, 0)) for i in (0, 1)]; p['head'].rotation_euler = (.35, 0, -.25); blink_p(p, t, (.9,)); bs[0][0].rotation_euler.x = .5 * math.exp(-max(0, t - .5) * 3) * math.sin((t - .5) * 25) * (t > .5); cam.put(lerp((.1, -2.9, 1.25), (-.1, -3.2, 1.2), ease(t / D)), (.05, .6, lerp(1.72, 1.78, t / D)), (0, .5, 1.6), .01, t)
    return f

def s_party():
    """Crown, sunglasses, ice cream: he dances between frozen people."""
    C, cs, _ = cafe_street(18, 11); p = me('happy'); ps = [C[i][0] for i in (0, 2, 4)]; [(setattr(a['root'], 'location', l), setattr(a['root'].rotation_euler, 'z', y)) for a, l, y in zip(ps, ((-1.0, .9, 0), (1.0, 1.0, 0), (.1, 2.2, 0)), (pi - 1.2, pi + 1.1, pi))]
    G = mat('crown', '#ffc02e', .18, 1); h = p['head']; lathe([(.150, .285), (.160, .285), (.172, .36), (.162, .36)], G, parent=h, seg=40); [cyl(.03, .09, (.166 * math.cos(a), .166 * math.sin(a) - .005, .395), G, .0, h) for a in [i * pi / 4 for i in range(8)]]; K = mat('shade', '#0c0d10', .08, coat=1); [ball((.052, .014, .040), (s * .058, .170, .157), K, h, (0, 0, -s * .3)) for s in (1, -1)]; box((.05, .012, .012), (0, .185, .168), K, parent=h)
    ic = empty((0, .03, -.30), p['elbows'][0]); ic.rotation_euler.x = pi; cyl(.0, .15, (0, 0, .0), mat('cone', '#d99a4a', .7, bump=.5, bump_scale=60), .042, ic); [ball(r, (x, 0, z), mat('sc%d' % i, c, .6, sss=.3, bump=.3, bump_scale=40), ic) for i, (r, x, z, c) in enumerate(((.05, 0, .10, '#ff8fb0'), (.046, .01, .165, '#fff2d0'), (.040, -.005, .222, '#8fd9a8')))]; p['root'].rotation_euler.z = pi; cam = Cam(31, 4); R = random.Random(2); cf = [(box((.035, .004, .05), (0, 0, 0), mat('cf%d' % (i % 4), ('#ff5a6a', '#ffd23f', '#4fb8ff', '#6fdc8c')[i % 4], .5)), R.uniform(-1.2, 1.2), R.uniform(-.6, 1.6), R.uniform(.9, 3.4), R.uniform(0, 6)) for i in range(60)]
    [(setattr(o, 'location', (x, y, z)), setattr(o, 'rotation_euler', (r, r * 2, r * 3))) for o, x, y, z, r in cf]
    def f(t, D):
        b = abs(math.sin(t * 7.5)); s = math.sin(t * 7.5); p['root'].location = (.10 * s, .1, -.05 * b); stand(p); [(setattr(p['legs'][i], 'rotation_euler', (.25 * b, 0, (.12, -.12)[i] + .1 * s)), setattr(p['knees'][i], 'rotation_euler', (-.5 * b, 0, 0))) for i in (0, 1)]; arm(p, 0, 1.35, .1, 1.35); wave(p, 1, s * 1.3); p['body'].rotation_euler = (0, .12 * s, .25 * s); h.rotation_euler = (.06 * b, -.15 * s, 0); cam.put(lerp((.3, -2.9, 1.3), (-.2, -2.6, 1.35), ease(t / D)), (0, .1, 1.18), (0, 0, 1.4), .012, t)
    return f

def roadster():
    """Open red sports car facing -Y; driver sits at x = +.36."""
    e = empty(name='roadster'); P = mat('rpaint', '#e0161f', .16, .2, coat=1); K = mat('tyre', '#141414', .8); C = mat('chrome', '#d8dde2', .1, 1); S = mat('tan', '#c98f52', .6, sss=.1)
    b = blob([((0, 0, .46), (.92, 2.05, .24)), ((.62, -1.3, .55), (.32, .75, .22)), ((-.62, -1.3, .55), (.32, .75, .22)), ((.62, 1.25, .60), (.34, .7, .26)), ((-.62, 1.25, .60), (.34, .7, .26)), ((0, -1.3, .52), (.7, .8, .2)), ((0, 1.5, .62), (.75, .55, .22))], .05, 10, 'rbody'); b.data.materials.append(P); b.parent = e
    box((1.35, 1.35, .5), (0, .15, .70), mat('well', '#2a1a14', .9), parent=e, bevel=.12); [box((.52, .5, .14), (x, .25, .66 + .32), S, parent=e, bevel=.05) for x in (.36, -.36)]; [box((.52, .14, .62), (x, .58, 1.22), S, (-.15, 0, 0), e, .06) for x in (.36, -.36)]; w = box((1.4, .02, .42), (0, -.62, 1.10), glass('wsg', '#eaf6ff', 1.2), (.45, 0, 0), e); tube([(-.72, -.55, .92), (-.68, -.70, 1.30), (.68, -.70, 1.30), (.72, -.55, .92)], .018, C, e); _torus(.17, .017, (.36, -.34, 1.16), K, e, (1.15, 0, 0))
    for x in (.88, -.88):
        for y in (1.28, -1.32): cyl(.36, .24, (x, y, .36), K, parent=e, rot=(0, pi / 2, 0)); cyl(.22, .26, (x, y, .36), C, parent=e, rot=(0, pi / 2, 0))
    [ball((.13, .08, .11), (x, -2.0, .60), mat('hl', '#fff6dd', .1, emit=.8, coat=1), e) for x in (.62, -.62)]; box((.9, .06, .16), (0, -2.06, .42), mat('gril', '#15171a', .4), parent=e, bevel=.03); box((.5, .03, .12), (0, -2.12, .30), mat('plate', '#f5f2e2', .5), parent=e); text('3:14', .11, (0, -2.14, .30), mat('ink', '#15171a', .5), parent=e); return e

def s_car():
    C, cs, _ = cafe_street(18, 13); [setattr(c.location, 'x', -40) for c in cs[:1]]; r = roadster(); p = me('happy'); p['root'].parent = r; p['root'].location = (.36, .24, .02); p['root'].rotation_euler.z = pi; sit(p, .05, -1.0, 1.5); cam = Cam(33, 4)
    def f(t, D):
        k = ease((t - 1.3) / .25); j = math.sin(t * 24) * ease((t - .7) / .1) * (1 - ease((t - 1.35) / .1)); r.location.z = .006 * j; arm(p, 0, 1.15 + .05 * j, -.05, .4); arm(p, 1, 1.15 - .05 * j, -.05, .4); p['head'].rotation_euler = (-.05 - .38 * k * (1 - ease((t - 2.1) / .2)), .0, .45 * math.sin(t * 2) * (1 - k)); p['body'].rotation_euler.x = -.05 + .02 * j
        hit = k * max(0, math.sin((t - 1.4) * 13)); arm(p, 1, 1.3 + .7 * hit, -.05, .5) if k > .5 else None; blink_p(p, t, (.5, 1.4, 2.3)); e = ease(t / D); cam.put(lerp((1.7, -4.5, 1.25), (.9, -3.3, 1.5), e), lerp((0, -.4, .95), (.25, -.1, 1.15), e), (.36, -.2, 1.4), .012, t)
    return f

def s_spark():
    """Inside the engine: a glass cylinder, a piston, drops of fuel and a flame that has stopped mid-burst."""
    sky('#101624', '#1c2a44', '#2c3c5c', .5); M = mat('pist', '#b9c2ca', .22, .95); G = glass('cylg', '#eaf6ff', 1.12); lathe([(.50, -1.1), (.53, -1.1), (.53, .9), (.50, .9)], G, seg=64); cyl(.49, .42, (0, 0, -.72), M); [_torus(.49, .014, (0, 0, -.60 - i * .08), mat('ringm', '#4a5058', .4, .9)) for i in range(3)]; cyl(.10, .9, (0, 0, -1.35), M); box((1.5, 1.2, .26), (0, 0, 1.03), mat('head', '#8d969e', .35, .9, bump=.1), bevel=.05); cyl(.07, .55, (0, 0, 1.3), mat('plug', '#f4f4f0', .2, coat=.6)); cyl(.045, .24, (0, 0, .80), M); tube([(.045, 0, .85), (.06, 0, .66), (0, 0, .645)], .012, M)
    fl = []; R = random.Random(6)
    for r, n, c, e in ((.20, 12, '#ff5a12', 2.2), (.13, 10, '#ffb020', 3.5), (.07, 6, '#fff2b0', 6)): o = blob([((R.gauss(0, r * .8), R.gauss(0, r * .6) - (.20 - r) * .9, .46 + R.gauss(0, r * .6)), (r * R.uniform(.45, .8),) * 3) for _ in range(n)], .014, 3, 'flame'); o.data.materials.append(mat('fl', c, .4, emit=e)); fl.append(o)
    dm = mat('fuel', '#ffdf7a', .04, coat=1, emit=.15); ds = [(ball(R.uniform(.012, .030), (0, 0, 0), dm, seg=14), (.44 * math.sqrt(R.random()) * math.cos(a), .44 * math.sqrt(R.random()) * math.sin(a), R.uniform(-.42, .35))) for a in [R.uniform(0, 6.28) for _ in range(46)]]; [setattr(o, 'location', l) for o, l in ds]; pt((0, -.1, .45), 14, '#ff9a3a', .15); area((-2.2, -2.5, 1.6), (0, 0, 0), 1.2, 90, '#cfe2ff'); area((2.4, -1.5, .2), (0, 0, 0), 1, 40, '#ffcf9a'); cam = Cam(38, 4)
    def f(t, D): a = -.55 + 1.0 * ease(t / D); d = lerp(3.5, 2.7, ease(t / D)); cam.put((d * math.sin(a), -d * math.cos(a), .35), (0, 0, .15), (0, -.25, .3), .005, t)
    return f

def s_silence():
    """He shouts; the rings of sound stop right in front of his mouth. The camera climbs over a silent city."""
    C, cs, _ = cafe_street(46, 15); p = me('wow'); p['root'].location = (0, 1.2, 0); p['root'].rotation_euler.z = pi; stand(p); R = mat('snd', '#ffffff', .3, emit=2.0); rs = [_torus(.10 + .09 * i, .010, (0, 1.2 - .30 - .16 * i, 1.55), R, None, (pi / 2, 0, 0)) for i in range(4)]; cam = Cam(27, 6)
    def f(t, D):
        c = ease((t - .5) / .25) - ease((t - 2.0) / .4); arm(p, 0, .1 + 1.5 * c, -.1 * c + .08, .2 + 1.75 * c); arm(p, 1, .1 + 1.5 * c, -.1 * c + .08, .2 + 1.75 * c); p['body'].rotation_euler.x = .10 * c - .16 * c * ease((t - .75) / .15); p['head'].rotation_euler = (.10 * c, 0, .7 * math.sin((t - 2.2) * 3) * ease((t - 2.2) / .3)); blink_p(p, t, (.3, 2.3))
        for i, r in enumerate(rs): k = ease((t - .85 - i * .09) / .14); r.hide_render = k < .05; r.scale = (k,) * 3
        e = ease((t - 1.5) / 2.5); cam.put(lerp((.9, -1.9, 1.5), (.0, -7.5, 9.5), e), lerp((0, 1.0, 1.45), (0, 9, 1.5), e), lerp((0, 1, 1.5), (0, 4, 1), e), .012, t)
    return f

def night_world(): w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value = rgb('#02030a'); b.inputs[1].default_value = 1; return b
def dimmer():
    """Returns f(k): scales every glow in the scene (air haze, windows, lamps), so that the dark is really dark."""
    L = []
    for m in bpy.data.materials:
        for n in (m.node_tree.nodes if m.node_tree else ()):
            if n.type == 'EMISSION': L.append((n.inputs[1], n.inputs[1].default_value))
            if n.type == 'BSDF_PRINCIPLED':
                i = n.inputs['Emission Strength']
                if i.is_linked: q = i.links[0].from_node; L.append((q.inputs[1], q.inputs[1].default_value))
                elif i.default_value: L.append((i, i.default_value))
    return lambda k: [setattr(i, 'default_value', v * k) for i, v in L]
def suns_off():
    for o in list(bpy.data.objects):
        if o.type == 'LIGHT': bpy.data.objects.remove(o)

def s_dark():
    """The day drains away; he walks on inside a small bubble of light, past frozen faces."""
    C, cs, _ = cafe_street(20, 17); wn = bpy.context.scene.world.node_tree.nodes; bg = next(n for n in wn if n.type == 'BACKGROUND'); S = [o for o in bpy.data.objects if o.type == 'LIGHT']; E = [o.data.energy for o in S]; dm = dimmer(); p = me('wow'); gl = pt((0, 0, 1.9), 0, '#ffd9a0', .25); cam = Cam(30, 4)
    for i, (x, y) in enumerate(((-1.05, 3.4), (1.1, 4.6), (-1.15, 6.2), (1.0, 7.6), (-.95, 9.0))): q = C[i][0]; q['root'].location = (x, y, 0); q['root'].rotation_euler.z = pi + (.5 if x < 0 else -.5)
    def f(t, D):
        k = 1 - ease((t - .15) / 1.0); bg.inputs[1].default_value = .95 * k + .002; dm(k); [setattr(o.data, 'energy', e * k) for o, e in zip(S, E)]; gl.data.energy = 48 * (1 - k); y = lerp(7.5, 2.4, t / D); stand(p); dz = walk(p, t, 1.55, .5); p['root'].location = (.05, y, dz); p['root'].rotation_euler.z = pi; gl.location = (.05, y - .55, 1.95); p['head'].rotation_euler = (0, 0, .75 * math.sin(t * 1.9)); arm(p, 0, .8, .1, .8); blink_p(p, t, (1.1, 2.9, 4.2)); cam.put((.35, y - 3.3, 1.35), (.0, y, 1.15), (0, y, 1.4), .015, t)
    return f

def dark_park(E=60):
    park(); suns_off(); dimmer()(0); night_world(); return pt((0, -.9, 1.9), E, '#ffd9a0', .25)

def s_friend():
    """Out of the dark: a raised hand, then a face. It's the friend."""
    gl = dark_park(0); q = pal(); seated(q, .40, yaw=pi - .12); wave(q, 0, .4); arm(q, 1, .55, .1, .7); q['head'].rotation_euler = (0, -.08, -.25); blink_p(q, 0, (9,)); p = me('happy'); cam = Cam(32, 3.5)
    def f(t, D):
        x = lerp(-2.6, -.62, min(1, t / 2.2)); w = ease((2.25 - t) / .25); stand(p); dz = walk(p, t, 1.6, .5 * w); p['root'].location = (x, -.75, dz); p['root'].rotation_euler.z = lerp(-pi / 2, -pi / 2 - .0, 0); gl.data.energy = 52; gl.location = (x + .75, -1.25, 1.95); k = ease((t - 2.1) / .3); p['head'].rotation_euler = (-.12 * k, .0, .15); arm(p, 0, lerp(.0, .9, k), .05, .5) if k > .05 else None; blink_p(p, t, (.7, 2.3, 3.2)); e = ease(t / 2.6); cam.put(lerp((-1.6, -3.9, 1.35), (-.15, -3.5, 1.2), e), lerp((-1.7, -.6, 1.1), (-.1, -.2, 1.0), e), (-.1, -.4, 1.1), .012, t)
    return f

def s_sit():
    gl = dark_park(62); q = pal(); seated(q, .40, yaw=pi - .12); wave(q, 0, .4); arm(q, 1, .55, .1, .7); q['head'].rotation_euler = (0, -.08, -.25); blink_p(q, 0, (9,)); p = me('happy'); gl.location = (0, -1.3, 1.95); cam = Cam(34, 3.5)
    def f(t, D):
        k = ease((t - .1) / .55); s = 1 - .05 * math.exp(-max(0, t - .65) * 9) * (t > .65); [(setattr(p['legs'][i], 'rotation_euler', (1.5 * k, 0, (-.07, .07)[i])), setattr(p['knees'][i], 'rotation_euler', (-1.45 * k, 0, 0))) for i in (0, 1)]; p['root'].location = (-.36, lerp(-.42, 0, k), lerp(0, -.30, k)); p['root'].rotation_euler.z = pi + .1; p['body'].rotation_euler.x = -.5 * math.sin(pi * k) - .05; arm(p, 0, .55, .05, .75); arm(p, 1, .55, .05, .75); u = ease((t - .95) / .35); p['head'].rotation_euler = (-.05, .10 * u, .75 * u * (1 - ease((t - 1.75) / .35))); blink_p(p, t, (1.0, 1.85)); cam.put(lerp((.1, -3.0, 1.15), (0, -2.5, 1.12), ease(t / D)), (.02, 0, .93), (0, -.1, 1.0), .01, t)
    return f

def s_years():
    """Ten years in three seconds: hair and beard grow while the friend stays mid-wave. Then daylight snaps back."""
    park(); S = [o for o in bpy.data.objects if o.type == 'LIGHT']; E = [o.data.energy for o in S]; dm = dimmer(); bg = next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'); gl = pt((0, -1.3, 1.95), 62, '#ffd9a0', .25); q = pal(); seated(q, .40, yaw=pi - .12); wave(q, 0, .4); arm(q, 1, .55, .1, .7); q['head'].rotation_euler = (0, -.08, -.25); blink_p(q, 0, (9,)); a, b = me('happy'), me('sad', True); [seated(p, -.36, yaw=pi + .1) for p in (a, b)]; cam = Cam(40, 3)
    def show(p, on): [setattr(o, 'hide_render', not on) for o in p['root'].children_recursive if o.type != 'EMPTY']
    def f(t, D):
        g = ease((t - .35) / 1.5); old = g > .22; show(a, not old); show(b, old); p = b if old else a; fl = 1 + .18 * math.sin(t * 31) * (.2 < t < 2.0); [arm(p, i, .55, .06, .75) for i in (0, 1)]; n = .5 * math.sin(t * 9) * (t < 2.0); p['head'].rotation_euler = (-.10 + .1 * math.sin(t * 13) * (t < 2), 0, n if t < 2.0 else -.0); b['beard'].scale.z = lerp(.35, 1.3, ease((g - .2) / .8)); b['beard'].scale.x = lerp(.8, 1, g); [setattr(o, 'hide_render', True) for o in p['lids']]; blink_p(p, t, (2.45,)) if t > 2 else None
        k = ease((t - 2.55) / .12); bg.inputs[1].default_value = .95 * k + .002; dm(k); [setattr(o.data, 'energy', e * k) for o, e in zip(S, E)]; gl.data.energy = 62 * (1 - k) * fl; e = ease(t / D); cam.put(lerp((.0, -2.7, 1.15), (-.10, -2.35, 1.15), e), lerp((.02, 0, 1.0), (.0, 0, 1.02), e), (-.2, -.1, 1.1), .008, t)
    return f

def s_splash():
    """3:14 and one second: the coffee finishes its fall."""
    C, cs, _ = cafe_street(16, 7); s, m = spill(); s.scale = (1.7,) * 3; mg = mug(None, '#f4efe4'); mg.scale = (1.7,) * 3; R = random.Random(8); dr = [(ball(R.uniform(.008, .022), (0, 0, 0), m, seg=10), R.uniform(0, 6.28), R.uniform(.5, 1.7), R.uniform(1.2, 2.9)) for _ in range(46)]; pu = blob([((R.gauss(0, .13), R.gauss(0, .13), 0), (R.uniform(.06, .15), R.uniform(.06, .15), .014)) for _ in range(14)], .010, 3, 'puddle'); pu.data.materials.append(m); pu.location = (-.15, .5, .012); cam = Cam(31, 4)
    def f(t, D):
        x = max(0, t - .18); z = 1.0 - 4.9 * x * x; hit = .18 + math.sqrt(1.0 / 4.9); s.location = (-.02 - .2 * x, .5, max(-3, z)); s.scale = (1.7, 1.7, 1.7 * (1 + x)); s.hide_render = False; w = t - hit; [setattr(o, 'hide_render', w > 0) for o in s.children]; mz = 1.05 - 4.9 * x * x; bn = t - .18 - .46; mg.location = (.20 + .25 * max(0, bn), .55, max(.07, mz) if bn < 0 else .07 + .22 * abs(math.sin(min(bn, .9) * 7)) * math.exp(-bn * 4)); mg.rotation_euler = (0, -1.1 + 4 * x if bn < 0 else 1.57, .8 * max(0, min(bn, 1)))
        for o, a, v, u in dr: o.hide_render = not 0 < w < 2 * u / 9.8; o.location = (-.15 + v * w * math.cos(a), .5 + v * w * math.sin(a), .03 + u * w - 4.9 * w * w)
        k = 1 - math.exp(-max(0, w) * 9); pu.hide_render = w <= 0; pu.scale = (1.5 * k + .01, 1.5 * k + .01, 1); step(C, x); [setattr(c.location, 'y', y + q * 5 * x) for c, y, q in zip(cs, (8.5, 13, 20), (-1, 1, -1))]; e = ease(t / .7); cam.put(lerp((-.1, -1.9, 1.05), (.2, -2.3, .75), e), lerp((-.1, .5, .98), (-.05, .7, .42), e), (-.1, .5, lerp(1, .1, e)), .02 * math.exp(-max(0, w) * 5) + .006, t * 3)
    return f

def s_blinks():
    """The friend finishes the wave, turns, and stares."""
    L = park(); L0 = [tuple(o.location) for o in L]; p = me('happy', True); q, q2 = pal('happy'), pal('wow'); [seated(a, .40, yaw=pi - .12) for a in (q, q2)]; seated(p, -.36, yaw=pi + .1); cam = Cam(36, 3.2)
    def show(a, on): [setattr(o, 'hide_render', not on) for o in a['root'].children_recursive if o.type != 'EMPTY']
    def f(t, D):
        for o, l in zip(L, L0): o.location = (l[0] + .15 * math.sin(t * 2 + l[2] * 5), l[1], max(.04, l[2] - .45 * t)); o.rotation_euler.x += .15
        tn = ease((t - .75) / .3); w = t > .85; show(q, not w); show(q2, w); a = q2 if w else q; dn = ease((t - .7) / .35); arm(a, 0, lerp(2.9, .9, dn), lerp(-(.5 + .22 * math.sin(.4 + t * 12)), .15, dn), lerp(.12, 1.0, dn)); arm(a, 1, .55, .1, .7); a['head'].rotation_euler = (-.02, .12 * tn * math.sin(t * 2.2), lerp(-.25, -1.05, tn)); blink_p(a, t, (.22, .48, 1.5)); u = ease((t - .35) / .3); p['head'].rotation_euler = (-.0, -.08, .85 * u); [arm(p, i, .55, .06, .75) for i in (0, 1)]; sh = ease((t - 1.8) / .25); arm(p, 0, .55 + .25 * sh, .45 * sh + .05, .75 + .6 * sh); arm(p, 1, .55 + .25 * sh, .45 * sh + .05, .75 + .6 * sh); blink_p(p, t, (.4, 1.3, 2.4)); cam.put(lerp((.15, -2.7, 1.15), (.0, -2.25, 1.15), ease(t / D)), (.02, 0, .98), (0, -.1, 1.0), .008, t)
    return f

def s_anywhere():
    """From behind: two friends on a bench, a city at sunset."""
    L = park(True); L0 = [tuple(o.location) for o in L]; p, q = me('happy', True), pal(); seated(p, -.34, yaw=0); seated(q, .34, yaw=0)
    for o in bpy.data.objects:
        if o.name.startswith('bench'): o.rotation_euler.z = pi
    cam = Cam(33, 4)
    def f(t, D):
        for o, l in zip(L, L0): o.location = (l[0] + .15 * math.sin(t * 2 + l[2] * 5), l[1], max(.04, l[2] - .3 * t)); o.rotation_euler.x += .08
        [arm(a, i, .55, .05, .7) for a in (p, q) for i in (0, 1)]; k = ease((t - 1.7) / .6); arm(q, 1, lerp(.55, 1.35, k), lerp(.05, .25, k), lerp(.7, .25, k)); q['arms'][1].rotation_euler.z = lerp(0, .9, k); q['body'].rotation_euler = (-.05, -.13 * k, 0); p['body'].rotation_euler = (-.05, .10 * k, 0); q['head'].rotation_euler = (0, -.22 * k, .55 * ease((t - .5) / .4) * (1 - .6 * k)); p['head'].rotation_euler = (0, .20 * k, -.5 * ease((t - .9) / .4) * (1 - .6 * k)); [blink_p(a, t, (1, 2.8)) for a in (p, q)]; e = ease(t / D); cam.put(lerp((.25, -2.3, 1.3), (-.1, -3.9, 1.6), e), lerp((0, 1, 1.05), (0, 4, 1.35), e), (0, 0, 1.1), .01, t)
    return f

def s_cta():
    """Both look at us and wave; the friend tugs the beard."""
    L = park(True); L0 = [tuple(o.location) for o in L]; p, q = me('happy', True), pal(); seated(p, -.33, yaw=pi + .1); seated(q, .33, yaw=pi - .1); cam = Cam(35, 3.2)
    def f(t, D):
        for o, l in zip(L, L0): o.location = (l[0] + .15 * math.sin(t * 2 + l[2] * 5), l[1], max(.04, l[2] - .3 * t)); o.rotation_euler.x += .08
        k = ease((t - 2.1) / .3); tg = ease((t - .4) / .3) - ease((t - 1.9) / .3); pl = tg * (.5 + .5 * math.sin(t * 9)); arm(q, 0, lerp(.55, 1.45, tg), .05, lerp(.7, .55, tg)); q['arms'][0].rotation_euler.z = -.80 * tg; arm(q, 1, lerp(.55, 2.9, k), lerp(.06, -(.5 + .22 * math.sin(t * 11)), k), lerp(.7, .1, k)); arm(p, 1, .55, .06, .75); arm(p, 0, lerp(.55, 2.9, k), lerp(.06, -(.5 + .22 * math.sin(t * 11 + 1)), k), lerp(.75, .1, k)); p['beard'].scale.z = 1.25 + .25 * pl; q['head'].rotation_euler = (-.05 * tg, .08 * math.sin(t * 3), -.8 * tg); p['head'].rotation_euler = (-.10 * pl, .08 * math.sin(t * 3 + 1), .55 * tg); [blink_p(a, t, (.3 + i * .1, 2.1, 3.9)) for i, a in enumerate((p, q))]; cam.put(lerp((.1, -2.4, 1.15), (0, -2.75, 1.15), ease(t / D)), (0, 0, .98), (0, -.1, 1.0), .008, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, CALM, {s: 4 for s in LAWN})
