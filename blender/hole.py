"""Episode: Her Kitten Fell Down a Hole. Two Climbed Out.  Usage: python hole.py SHOT OUT_DIR [first] [last] [step] [--draft]
World in metres. Kittens are drawn at K metres per model unit (a sitting kitten is about 0.4 m, slightly big on purpose)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kitten as S1            # room(), car(), street pieces
FPS, K = 24, .38
SHOTS = {'garden': 3.75, 'bellcu': 4.25, 'jump': 3.7, 'sofa': 3.65, 'street': 5.2, 'can': 4.8, 'city': 2.15, 'food': 3.95, 'earth': 5.7,
         'everybody': 3.15, 'alone': 3.2, 'night': 4.8, 'far': 2.6, 'home': 1.55, 'past': 2.45, 'last': 1.5, 'hook': 5.0, 'outro': 8.5}
FAST = {'garden', 'jump', 'can', 'home', 'past', 'last', 'sofa', 'outro'}          # rendered at every frame, the rest at every second frame
CALM = {'garden': [(.72, 1.0), (2.95, 9)], 'jump': [(0, 1.38), (2.05, 2.58), (3.42, 9)], 'can': [(.75, 1.7), (4.15, 9)], 'sofa': [(1.95, 9)], 'last': [(0, .7)], 'outro': [(0, 3.1), (4.3, 5.7), (6.4, 7.5), (8.2, 9)]}   # slow stretches inside those shots
GRASS = {'garden', 'jump', 'can', 'past', 'last', 'bellcu', 'outro'}          # full-screen lawn: fewer samples, the denoiser copes
DAY = ('#1f6fd6', '#6fb3f0', '#dcefff')
pi = math.pi

# ---------- acting ----------
class Kit:
    """One hero kitten with a sitting and a running body; at(t) style calls place whichever is needed."""
    def __init__(s, sit, run, has_bell=False):
        s.sit, s.run = sit, run
    def hide(s):
        for g in (s.sit, s.run): g['root'].location = (0, 0, -60)
    def pose(s, mode, loc, yaw=0, pitch=0, t=0, size=K, stretch=1.0, look=(0, 0), swing=0, blinks=(1.3, 3.1), seed=0):
        s.hide(); g = s.sit if mode == 'sit' else s.run; r = g['root']; r.location = loc; r.rotation_mode = 'ZXY' ; r.rotation_euler = (pitch, 0, yaw)
        q = 1 / math.sqrt(stretch); r.scale = (size * q, size * q, size * stretch)
        g['head'].rotation_euler = (look[1] + .03 * math.sin(t * 1.9 + seed), .04 * math.sin(t * 1.3 + seed), look[0] + .05 * math.sin(t * 1.1 + seed)); blink(g, t + seed * .37, blinks)
        if mode == 'sit': g['tail'].rotation_euler.z = .16 * math.sin(t * 2.3 + seed)
        else:
            g['tail'].rotation_euler = (.25 * math.sin(t * 9 + seed), .2 * math.sin(t * 5), 0)
            for l, a in zip(g['legs'], ((swing, swing * .75, -swing, -swing * .75) if not callable(swing) else swing(t))): l.rotation_euler.x = a

def gallop(t, f=3.4):
    w = 2 * pi * f * t; return (.95 * math.sin(w), .95 * math.sin(w + .5), .95 * math.sin(w + pi * .9), .95 * math.sin(w + pi * .9 + .5))

def arc(a, b, h, k): k = max(0, min(1, k)); p = lerp(a, b, k); return (p[0], p[1], p[2] + 4 * h * k * (1 - k))

def heroes(n=2, children=30, density=1.0):
    a, b = cat(children, density), runner(children, density); out = [None]
    for i in range(1, n): out.append(Kit(clone(a), clone(b)))
    bell(a); BELLR = bell(b, .66, -.285, .225, .62); BELLR.parent.scale = (1.0, 1.0, 1.15); out[0] = Kit(a, b); return out

def ground_ring(R, m, out=14, name='lawn', bump=.0):
    """Flat ground with a round hole of radius R at the origin."""
    rs = [R, R * 1.08, R * 1.25] + [R * 1.25 + (out - R * 1.25) * (i / 16) ** 1.8 for i in range(1, 17)]; seg = 96; vs, fs = [], []
    for r in rs:
        for i in range(seg): a = 2 * pi * i / seg; vs.append((r * math.cos(a), r * math.sin(a), 0))
    for j in range(len(rs) - 1):
        for i in range(seg): q = (i + 1) % seg; fs.append((j * seg + i, (j + 1) * seg + i, (j + 1) * seg + q, j * seg + q))
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); return o

def blades(o, n, L=.09, col='#62b334', vary=.5):
    m = mat('blade', col, .6, vary=vary, bump_scale=1.2); o.data.materials.append(m)
    ps = o.modifiers.new('g', 'PARTICLE_SYSTEM').particle_system; st = ps.settings; st.type = 'HAIR'; st.count = n; st.hair_length = L; st.hair_step = 3; st.render_step = 3; st.material = len(o.data.materials)
    st.use_advanced_hair = True; st.normal_factor = L * .18; st.factor_random = L * .12; st.child_type = 'SIMPLE'; st.rendered_child_count = 16; st.child_radius = .16; st.child_roundness = .5; st.radius_scale = .006; st.root_radius = 1; st.tip_radius = .1
    return o

HR = .38
def garden(night=False, dawn=False):
    lawn = ground_ring(HR, mat('grass', '#4f9a2e', .85, vary=.3, bump_scale=1.5, bump=.4)); blades(lawn, 30000)
    earth = mat('earth', '#5a3a22', .95, bump=1, bump_scale=14, vary=.4); lathe([(HR * 1.02, .01), (HR * .98, -.25), (HR * .9, -.8), (HR * .82, -2.2), (0, -2.2)], earth)
    R = random.Random(4); clods = [((HR * 1.1 * math.cos(a), HR * 1.1 * math.sin(a), .015), (R.uniform(.05, .095), R.uniform(.05, .09), R.uniform(.03, .055))) for a in [2 * pi * i / 34 + R.uniform(-.06, .06) for i in range(34)]]
    rim = blob(clods, .014, 3, 'rim'); rim.data.materials.append(earth)
    for i in range(24): a = R.uniform(0, 2 * pi); d = R.uniform(1.25, 1.8) * HR; ball(R.uniform(.012, .03), (d * math.cos(a), d * math.sin(a), .02), earth, seg=10)
    W = mat('fence', '#f3eee2', .6, bump=.2, bump_scale=9); pal = []
    for i in range(46):
        x = -5.1 + i * .225; h = 1.05 + .03 * math.sin(i * 7); pal.append(((.17, .03, h), (x, 3.4, h / 2))); pal.append(((.12, .03, .06), (x, 3.4, h + .03))); pal.append(((.06, .03, .05), (x, 3.4, h + .08)))
    pal += [((10.4, .05, .1), (0, 3.44, .35)), ((10.4, .05, .1), (0, 3.44, .8))]; boxes(pal, W)
    g = empty(); house((-4.6, 10, 0), '#a8cfd6', '#8e3f34', g, seed=3); house((5.6, 11.5, 0), '#f4d9a6', '#4b5563', g, seed=5)
    tree((2.7, 5.4, 0), 4.6, g, 3, '#5a9c34'); tree((-1.2, 7.5, 0), 5.2, g, 8, '#4f8f2f'); tree((-4.2, 5.0, 0), 3.6, g, 5, '#6aa838')
    cols = [mat('pet%d' % i, c, .6, sss=.2) for i, c in enumerate(('#f2495c', '#ffd23f', '#ffffff', '#b06be0', '#ff8c42'))]; stem = mat('stem', '#3e7a28', .7); core = mat('core', '#e8a010', .7)
    for i in range(26):
        x, y, h = R.uniform(-3.2, 3.2), R.uniform(2.7, 3.2), R.uniform(.28, .5); c = R.choice(cols); cyl(.008, h, (x, y, h / 2), stem)
        for q in range(6): a = q * pi / 3; ball((.045, .045, .014), (x + .05 * math.cos(a), y - .01, h + .05 * math.sin(a)), c, rot=(pi / 2, 0, 0), seg=10)
        ball(.026, (x, y - .025, h), core, seg=10)
    sky(*DAY, .95); sun((.80, 0, .65), 5.2, '#fff0d0', .01); area((-1.8, -3.2, 2.4), (0, 0, .3), 2, 70, '#dbeaff')

GCAM = ((.0, -2.35, 1.0), (.0, .15, .36))
FALL0 = dict(z=.62, pitch=.55)          # the pose shared by the first and last frame of the video
def falling(k, x):
    """x: seconds after the shared pose; the kitten tips nose-first into the hole."""
    k.pose('run', (0, -.02 + .05 * min(1, x * 3), FALL0['z'] - .30 * x - 5.2 * x * x), 0, FALL0['pitch'] + 1.9 * x, x, look=(0, -.35), swing=.75 + .5 * math.sin(x * 22), blinks=())

def pop_out(k, t, t0, to, yaw, seed=0, dur=.62, h=1.05, t_sit=None):
    """Leap out of the hole at t0, land at `to`, squash, then sit."""
    x = (t - t0) / dur
    if x < 0: k.hide(); return
    if x < 1:
        p = arc((0, 0, -.9), (to[0], to[1], 0), h, x); k.pose('run', p, yaw, -.75 + 1.25 * x, t, swing=-.8 + 1.4 * x, seed=seed, blinks=())
    else:
        q = t - t0 - dur; s = 1 - .28 * math.exp(-q * 9) * math.cos(q * 22); k.pose('sit', (to[0], to[1], 0), yaw, 0, t, stretch=s, seed=seed)

def mia(loc, yaw, mood='happy', **kw):
    m = child(1.0, face=mood, **kw); m['root'].location = loc; m['root'].rotation_euler.z = yaw; return m

def s_garden():
    garden(); ks = heroes(3); m = mia((-.68, .80, 0), pi + .70, 'wow'); cam = Cam(33, 4)
    def f(t, D):
        ks[1].hide(); ks[2].hide()
        if t < .62: falling(ks[0], t)
        elif t < 1.95: ks[0].hide()
        else: pop_out(ks[0], t, 1.95, (-.37, -.46), .18)
        pop_out(ks[1], t, 2.13, (.37, -.46), -.18, 2)
        for k_, x_, t0, t1 in ((ks[0], -.17, 1.0, 1.95), (ks[1], .17, 1.18, 2.13)):          # two heads rise over the rim
            if t0 < t < t1: k_.pose('sit', (x_, .02, lerp(-.75, -.24, ease((t - t0) / .4)) - .12 * ease((t - t1 + .15) / .15)), 0, 0, t, look=(.5 * math.sin((t - t0) * 6) * (1 if x_ < 0 else -1), -.15), blinks=())
        m['head'].rotation_euler = (-.30 + .1 * ease((t - 2.1) / .4), 0, .1 * math.sin(t * 2)); a = ease((t - .15) / .3)
        for q, s in zip(m['arms'], (1, -1)): q.rotation_euler = (1.5 * a - .3 * ease((t - 1) / .5), s * -.25 * a, 0)
        m['root'].location.z = .06 * abs(math.sin((t - 2.2) * 7)) * (2.2 < t < 3.1)
        e = ease((t - .35) / .8); b = ease((t - 1.9) / .5); cam.put(lerp(lerp(GCAM[0], (.0, -2.0, 1.25), e), (0, -2.95, 1.05), b), lerp(lerp(GCAM[1], (0, .05, .10), e), (0, .05, .36), b), (0, -.2, .3), .015 * ease(t / .5), t)
    return f

def s_bellcu():
    garden(); ks = heroes(2); cam = Cam(58, 2.2)
    def f(t, D):
        turn = ease((t - .15) / .3) - ease((t - 1.5) / .4)                       # they look at each other, then at us
        ks[0].pose('sit', (-.25, -.62, 0), .05, 0, t, look=(.75 * turn, 0), blinks=(1.0, 3.4)); ks[1].pose('sit', (.25, -.62, 0), -.05, 0, t, look=(-.75 * turn, 0), blinks=(1.0, 2.6), seed=0)
        e = ease((t - 1.65) / .55); cam.put(lerp((.05, -2.55, .42), (-.22, -1.72, .34), e), lerp((0, -.6, .235), (-.24, -.62, .28), e), lerp((0, -.7, .3), (-.21, -.72, .22), e), .004, t)
        ks[0].sit['root'].rotation_euler.y = .05 * math.sin(t * 19) * math.exp(-max(0, t - 1.8) * 1.5) * (t > 1.8)
    return f

def s_jump():
    garden(); ks = heroes(4); m = mia((-1.05, 1.2, 0), pi + .75, 'wow'); cam = Cam(33, 4); spots = [(-.57, -.30), (.57, -.30), (-.23, -.74), (.25, -.72)]
    def f(t, D):
        for i, (x0, s) in enumerate(((-.50, 1), (.52, -1))):
            t0 = 1.45 + i * .16; q = (t - t0) / .55
            if t < t0: c = 1 - .22 * ease((t - t0 + .3) / .25); ks[i].pose('sit', (x0, -.42, 0), .22 * s + s * 1.6 * ease((t - .5) / .5), 0, t, stretch=c, look=(0, .15), seed=i * 2)
            elif q < 1.25: p = arc((x0, -.42, 0), (0, 0, -.75), .62, q); ks[i].pose('run', p, 1.9 * s, -.7 + 1.9 * q, t, swing=.8 - 1.2 * q, blinks=())
        for i in range(4):
            if t > 2.3: pop_out(ks[i], t, 2.62 + i * .07, spots[i], (.25, -.25, .1, -.1)[i], i, .5, 1.0)
            elif i > 1: ks[i].hide()
        m['head'].rotation_euler = (-.28, 0, 0); [setattr(q, 'rotation_euler', (1.2, 0, 0)) for q in m['arms']]
        e = ease(t / D); cam.put(lerp((.25, -2.9, .85), (-.1, -3.0, 1.1), e), (0, 0, .28), (0, -.4, .3), .015, t)
    return f

def sofa(loc, col='#2f7f86'):
    g = empty(loc); M = mat('sofa', col, .9, sheen=.8, bump=.35, bump_scale=70); L = mat('leg', '#5b3a1e', .4)
    box((2.2, .95, .26), (0, 0, .30), M, parent=g, bevel=.06); box((2.2, .26, .62), (0, .38, .68), M, (-.12, 0, 0), g, .1)
    for s in (1, -1): box((.24, .98, .42), (s * 1.12, 0, .50), M, parent=g, bevel=.1); box((.94, .74, .17), (s * .48, -.08, .50), M, parent=g, bevel=.07); [cyl(.03, .18, (s * 1.0, y, .09), L, .02, g) for y in (-.35, .35)]
    box((.42, .14, .42), (-.72, .16, .78), mat('pil', '#f2b134', .9, sheen=.6), (-.3, .1, .1), g, .06); return g

def crowd_of(children=14, density=.8, bell_first=False):
    a = cat(children, density); b = clone(a); b['head'].rotation_euler = (.1, .06, .55); c = clone(a); c['head'].rotation_euler = (-.12, -.05, -.5); return Crowd([a, b, c]), (a, b, c)

def s_sofa():
    sky(*DAY, 1.1); g = S1.room(1.0); g.location = (0, 1.2, 0); sofa((0, .35, 0)); box((3.4, 2.2, .02), (0, -.6, .01), mat('rug', '#e9dcc3', .95, sheen=.6, bump=.6, bump_scale=60), bevel=.008)
    cyl(.02, 1.5, (1.62, .5, .75), mat('lampp', '#c79a3b', .25, 1)); cyl(.24, .3, (1.62, .5, 1.6), mat('shade', '#fff0cc', .7, emit=1.2), .15)
    cr, _ = crowd_of(24, 1.0); R = random.Random(2); T = []
    seats = [(x, .20, .575) for x in (-.72, -.24, .24, .72)] + [(-1.12, -.05, .71), (1.12, -.05, .71), (-.45, .42, .99), (.45, .42, .99)]                     # 8
    seats += [(x, -.45, 0) for x in (-1.2, -.72, -.24, .24, .72, 1.2)] + [(-.02, .42, .99), (0, .12, .575 + .37)]                                    # 16
    seats += [(x, -.88, 0) for x in (-1.0, -.5, 0, .5, 1.0)] + [(x, .16, .575 + .36) for x in (-.5, .5)] + [(-.95, .40, .99), (.95, .40, .99), (-1.45, -.1, 0), (1.42, -.12, 0), (-1.5, -.7, 0), (1.5, -.7, 0), (-.25, -1.3, 0), (.3, -1.32, 0), (.02, .40, 1.36)]
    for i, p in enumerate(seats): T.append(((.05 if i < 8 else .58 if i < 16 else 1.33) + R.uniform(0, .16), cr.add((p[0], p[1], p[2]), R.uniform(-.35, .35), K, i), p))
    sun((.95, 0, .4), 3.5, '#fff0d8'); area((0, -3.4, 2.7), (0, 0, .6), 2.4, 85, '#fff0e0'); cam = Cam(31, 5)
    def f(t, D):
        for t0, e, p in T:
            x = (t - t0) / .34
            if x < 0: e.location = (0, 0, -50)
            else: z = max(0, 1 - x); q = max(0, t - t0 - .34); s = 1 - .25 * math.exp(-q * 9) * math.cos(q * 22) * (x >= 1); e.location = (p[0], p[1], p[2] + 1.6 * z * z); e.scale = (K / math.sqrt(s),) * 2 + (K * s,)
        e = ease(t / D); cam.put(lerp((.25, -3.3, 1.05), (-.1, -4.0, 1.35), e), (0, 0, lerp(.75, .72, e)), (0, -.3, .7), .012, t)
    return f

def street_set(n=5, grass=True):
    g = empty(); box((9, 160, .1), (0, 30, -.05), mat('road', '#50545c', .85, bump=.4, bump_scale=9, vary=.15))
    boxes([((.16, 2.2, .02), (0, -22 + i * 5, .01)) for i in range(22)], mat('line', '#f7f3e2', .7))
    for s in (1, -1):
        box((2, 160, .22), (s * 5.6, 30, .06), mat('walk', '#c4beb2', .85, bump=.25, vary=.08), bevel=.03)
        if grass: S1.grass((22, 90), (s * 17.6, 24, .1), None, 7000, 3 + s)
    cols = ['#f4d9a6', '#a8cfd6', '#e9a48d', '#dfe5cd', '#c3b5dc', '#f2efe6']; roofs = ['#8e3f34', '#4b5563', '#6b4a38']
    for i in range(n):
        for s in (1, -1): house((s * 13, -2 + i * 12, .1), cols[(i * 2 + (s > 0)) % 6], roofs[(i + (s > 0)) % 3], g, seed=i * 2 + (s > 0), rot=-s * pi / 2)
    for i in range(2 * n): tree(((1 if i % 2 else -1) * 7.6, 3 + (i // 2) * 12, .1), 4.6 + (i * 7 % 3) * .5, g, i % 4, ['#4f8f2f', '#6a9c33'][i % 2])
    return g

def s_street():
    sky(*DAY, .95); street_set(); S1.car((-2.6, 3.0, 0), '#e0322b', None, .06); S1.car((2.7, 9.5, 0), '#2f78d6', None, pi)
    cr, rigs = crowd_of(12, .7); R = random.Random(9); P = []
    y = -3.6
    while len(P) < 1015:
        x = -6.2 + R.uniform(0, .2)
        while x < 6.3 and len(P) < 1015:
            xx, yy = x + R.uniform(-.1, .1), y + R.uniform(-.1, .1)
            if not any(abs(xx - a) < 1.15 and abs(yy - b) < 2.4 for a, b in ((-2.6, 3.0), (2.7, 9.5))): P.append((xx, yy, .17 if abs(xx) > 4.6 else 0))
            x += .42 + (y + 4) * .004
        y += .43 + (y + 4) * .006
    P += [(-2.6 + a, 3 + b, 1.53) for a, b in ((-.3, .3), (.25, -.1), (.05, .55))] + [(-2.6, 1.5, .96), (-2.1, 1.35, .96), (2.7, 9.6, 1.53), (3.1, 9.2, 1.53), (2.4, 10.9, .96), (3, 10.9, .96)]
    E = [(cr.add(p, R.uniform(-.7, .7), K * R.uniform(.92, 1.05), i), p, R.uniform(0, 6.28), R.random() < .16) for i, p in enumerate(P)]
    sun((.80, 0, .62), 5, '#fff1d6', .01); area((-3, -9, 6), (0, 0, .7), 4, 300, '#dbeaff'); cam = Cam(26, 8)
    def f(t, D):
        for e, p, ph, hop in E:
            if hop: e.location.z = p[2] + .22 * max(0, math.sin(t * 7 + ph)) ** 1.5
        for i, r in enumerate(rigs): r['head'].rotation_euler.z = (0, .55, -.5)[i] + .25 * math.sin(t * 1.6 + i * 2); r['tail'].rotation_euler.z = .2 * math.sin(t * 3 + i); blink(r, t + i * .7, (1.0, 2.7, 4.4))
        e = ease(t / D); cam.put(lerp((.3, -5.6, .62), (-.2, -8.2, 5.2), e), lerp((0, 1.5, .62), (0, 7.5, .2), e), lerp((0, -3, .4), (0, 1, .4), e), .03, t)
    return f

def trashcan():
    g = empty(name='can'); M = mat('zinc', '#aeb6bd', .32, .9, bump=.12, bump_scale=25); D = mat('zinc2', '#8f989f', .4, .9)
    pr = [(0, 0), (.25, 0)] + [(.25 + .06 * z + (.008 if int(z * 16) % 2 else 0), .02 + z * .7) for z in [i / 16 for i in range(17)]] + [(.33, .73), (.30, .73), (.0, .70)]
    lathe(pr, M, parent=g); lathe([(.345, .72), (.35, .76), (.30, .80), (.1, .86), (0, .87)], D, parent=g); tube([(-.08, 0, .85), (-.05, 0, .92), (.05, 0, .92), (.08, 0, .85)], .012, D, g)
    for s in (1, -1): tube([(s * .30, -.08, .52), (s * .38, -.06, .50), (s * .38, .06, .50), (s * .30, .08, .52)], .012, D, g)
    return g

def s_can():
    garden(); ks = heroes(4); m = mia((-.95, .75, 0), pi + .85, 'happy'); A, B = trashcan(), trashcan(); cam = Cam(31, 4)
    home = [(.62, -.12), (.60, .42), (-.66, -.42), (-.28, -.86)]
    def f(t, D):
        # Mia slams the can down, dusts her hands; two kittens push; it tips in; two cans land
        x = min(1, t / .42); A.rotation_euler = (0, 0, 0); B.location = (0, 0, -60); A.scale = (1, 1, 1)
        if t < 2.35: A.location = (0, .02, .9 * (1 - x * x)); A.rotation_euler.x = .12 * math.exp(-max(0, t - .42) * 6) * math.sin((t - .42) * 24) * (t > .42)
        elif t < 3.15: q = (t - 2.35) / .8; A.location = (-.12 * ease(q * 2), 0, .02 - 1.9 * max(0, q - .25) ** 2 * 1.9); A.rotation_euler = (0, -1.25 * ease(q * 1.6), 0)
        else:
            for i, (c, to, t0) in enumerate(((A, (.02, .84), 3.2), (B, (.80, .55), 3.34))):
                q = (t - t0) / .55
                if q < 0: c.location = (0, 0, -60); continue
                w = max(0, t - t0 - .55); p = arc((0, 0, -1.1), (to[0], to[1], 0), 1.35, q); c.location = p; c.rotation_euler = (0, (1 if i else -1) * (6.283 * min(1, q)) + .13 * math.exp(-w * 5) * math.sin(w * 26), 0); s = 1 - .15 * math.exp(-w * 10) * (q > 1); c.scale = (1 / s ** .5, 1 / s ** .5, s)
        push = ease((t - 1.75) / .5); run = 1.75 < t < 2.6
        for i, k in enumerate(ks):
            hx, hy = home[i]
            if i < 2 and t > 1.2:
                px = lerp(.95, .52, ease((t - 1.3) / .45)) - .12 * push; k.pose('run', (px + .06 * math.sin(t * 20 + i) * run, hy, .02 * abs(math.sin(t * 20)) * run), -pi / 2, 0, t, swing=(lambda u: gallop(u, 4)) if run else .1, look=(0, .15 * push), seed=i)
                if t > 2.75: k.pose('sit', (.66 - .20 * i, -.20 - .44 * i, 0), -.4, 0, t, seed=i, look=(.3, -.25))
            else: k.pose('sit', (hx + (.3 if i < 2 else 0), hy, 0), (-.9, -.8, -.6, .1)[i], 0, t, seed=i * 2, look=(0, -.2))
        up = 1 - ease((t - .42) / .4)
        for q, s in zip(m['arms'], (1, -1)): q.rotation_euler = (1.6 * up + .9 * ease((t - 3.2) / .3) * 1.4, 0, s * .2 * up)
        m['head'].rotation_euler = (-.22, 0, .3 * math.sin(t * 5) * ease((t - 3.7) / .3)); e = ease(t / D); cam.put(lerp((.45, -3.1, 1.15), (-.05, -3.25, 1.2), e), (0, .05, .42), (0, 0, .4), .015 + .05 * math.exp(-max(0, t - .42) * 8) * (t > .42), t * (6 if .42 < t < .8 else 1))
    return f

def avenue(R, cr, n_len=46):
    fac = [windows_mat(f'f{i}', w, '#ffd48a', sc, sh, 1.2) for i, (w, sc, sh) in enumerate([('#c9b8a2', (.42, .31), .14), ('#8fa6b8', (.3, .3), .1), ('#b8715a', (.45, .29), .16), ('#e8e2d6', (.36, .3), .1), ('#d9a868', (.4, .32), .12)])]
    top = mat('roofg', '#8b8f92', .9); road = mat('road', '#565a61', .9, vary=.1, bump_scale=.6); walk = mat('walk', '#b9b3a8', .9); bx = {}
    add = lambda sz, loc, m: bx.setdefault(m, []).append((sz, loc))
    for s in (1, -1):
        y = -6
        while y < 230:
            w = R.uniform(13, 21); h = R.uniform(14, 30) if y < 40 else R.uniform(18, 70); m = R.choice(fac); add((14, w - .6, h), (s * 18, y + w / 2, h / 2), m); add((13.4, w - 1.4, .5), (s * 18, y + w / 2, h + .25), top); add((14.4, w - .4, .5), (s * 18, y + w / 2, 4.6), top)
            add((3, 3, 2.2), (s * 17, y + w / 2, h + 1.4), top); y += w
    for i in range(14): h = R.uniform(50, 120); add((22, 22, h), (R.uniform(-70, 70), 250 + R.uniform(0, 60), h / 2), R.choice(fac))
    ms = fac + [top, road, walk]
    for m, l in bx.items(): boxes(l, m)
    box((15, 320, .1), (0, 130, -.05), road); [box((3.4, 320, .3), (s * 9.2, 130, .05), walk) for s in (1, -1)]
    return ms

def s_city():
    sky(*DAY, .95); R = random.Random(3); cr, rigs = crowd_of(10, .6); ms = avenue(R, cr); hz = rgb('#c3dcf0'); far = mat('carpet', '#c4622a', .95, vary=.5, bump_scale=2.5, bump=1); ms.append(far)
    for m in ms: haze(m, hz, .0055)
    S1.car((-3.4, 4, 0), '#f2c12e', None, .05); S1.car((3.6, 13, 0), '#e0322b', None, pi); S1.car((-3.2, 26, 0), '#ffffff', None, 0); E = []; y = -6.5
    while y < 78:
        x = -7.6; st = .62 + max(0, y) * .010
        while x < 7.6:
            p = (x + R.uniform(-.3, .3) * st, y + R.uniform(-.3, .3) * st); z = .2 if abs(p[0]) > 7.5 else 0
            if not any(abs(p[0] - a) < 1.1 and abs(p[1] - b) < 2.35 for a, b in ((-3.4, 4), (3.6, 13), (-3.2, 26))): E.append((cr.add((p[0], p[1], z), R.uniform(-.8, .8), .48, R.randrange(3)), p, R.uniform(0, 6.28), R.random() < .10 and y < 30, z))
            x += st
        y += st
    for a, b in ((-3.4, 4), (3.6, 13), (-3.2, 26)): [cr.add((a + q, b + .1 + w, 1.53), R.uniform(-.6, .6), .42, 0) for q, w in ((-.35, .3), (.35, -.1))]
    for s in (1, -1):
        for i in range(34): cr.add((s * 10.7, -5 + i * 2.2 + R.uniform(-.5, .5), 4.85), -s * 1.0, .5, i)
    box((15, 160, .5), (0, 156, .1), far); sun((.80, 0, .06), 5, '#fff0d0', .01); area((-3, -14, 8), (0, 0, .7), 5, 500, '#dbeaff'); cam = Cam(24, 11)
    def f(t, D):
        for e, p, ph, hop, z in E:
            if hop: e.location.z = z + .3 * max(0, math.sin(t * 7 + ph)) ** 1.5
        e = ease(.15 + .85 * t / D); cam.put(lerp((.6, -10.5, 1.5), (-.3, -11.5, 9.5), e), lerp((0, 6, 3.2), (0, 26, 5.0), e), (0, 2, .4), .04, t)
    return f

def s_food():
    """65 tons of dry food is a heap about 5 m high (roughly 150 cubic metres)."""
    sky(*DAY, .95); street_set(4); R = random.Random(6); S1.car((-3.5, -1.2, 0), '#2f78d6', None, .12); H, B = 4.6, 5.0
    core = mat('heap', '#7a4520', .95, bump=1, bump_scale=9, vary=.4); lathe([(B, 0), (B * .72, H * .24), (B * .42, H * .56), (B * .16, H * .87), (0, H * .97)], core, (0, 6, 0))
    kb = [mat('kb%d' % i, c, .8, bump=.4, bump_scale=40) for i, c in enumerate(('#9a5a2a', '#b06c34', '#7d451f'))]; pool = bpy.data.collections.new('kib')
    base = []
    for i, m in enumerate(kb):
        o = ball((.13, .13, .07), (0, 0, 0), m, seg=14); 
        for u in list(o.users_collection): u.objects.unlink(o)
        base.append(o.data)
    for i in range(5200):
        a = R.uniform(pi * .9, pi * 2.1); u = math.sqrt(R.random()); r = B * u; prof = [(0, .97), (.16, .87), (.42, .56), (.72, .24), (1, 0), (1.2, 0)]; q = r / B
        z = next(z0 + (z1 - z0) * (q - r0) / (r1 - r0) for (r0, z0), (r1, z1) in zip(prof, prof[1:]) if r0 <= q <= r1) * H
        o = bpy.data.objects.new('kb', R.choice(base)); bpy.context.collection.objects.link(o); o.location = (r * math.cos(a), 6 + r * math.sin(a), z + .05); o.rotation_euler = (R.uniform(-.9, .9), R.uniform(-.9, .9), R.uniform(0, 6)); o.scale = (R.uniform(.8, 1.2),) * 3
    fall = []
    for i in range(150): o = bpy.data.objects.new('kf', R.choice(base)); bpy.context.collection.objects.link(o); fall.append((o, R.uniform(-1.0, 1.0), R.uniform(-1.0, .6), R.uniform(0, 1), R.uniform(0, 6)))
    cr, rigs = crowd_of(16, .8); E = []
    for i in range(150):
        a = R.uniform(pi * 1.02, pi * 1.98); r = B + R.uniform(.5, 2.6); p = (r * math.cos(a), 6 + r * math.sin(a))
        if abs(p[0] + 3.5) < 1.3 and abs(p[1] + 1.2) < 2.5 or any(math.dist(p, q[1]) < .4 for q in E): continue
        E.append((cr.add((*p, 0), a - pi / 2 + pi + R.uniform(-.5, .5), K * 1.15, i), p, R.uniform(0, 6), i % 4 == 0))
    hero = cr.add((0, 5.3, H * .93), 0, K * 1.5, 0); S = [cr.add((-3.5 + a, -1.2 + b, 1.53), .4, K * 1.1, 1) for a, b in ((-.3, .2), (.3, .0))]
    m = child(1.0, bow=True); m['root'].location = (1.5, -2.6, 0); m['root'].rotation_euler.z = .25; m['head'].rotation_euler.x = .35
    sun((.80, 0, .7), 5, '#fff1d6', .01); area((-3, -9, 6), (0, 4, 1.7), 4, 300, '#dbeaff'); cam = Cam(25, 7)
    def f(t, D):
        for o, x, y, ph, r in fall: q = (t * .9 + ph) % 1; o.location = (x * (1 + q), 5.6 + y * (1 + q) - q * .5, 11 - 6.6 * q * q - 1.0 * q); o.rotation_euler = (r + t * 5, r * 2 + t * 4, 0)
        for e, p, ph, hop in E:
            if hop: e.location.z = .25 * max(0, math.sin(t * 7 + ph)) ** 1.5
        for i, g in enumerate(rigs): blink(g, t + i, (1.2, 2.5, 4)); g['head'].rotation_euler.x = .1 * math.sin(t * 6 + i)
        e = ease(t / D); cam.put(lerp((1.2, -7.2, .9), (-.6, -8.0, 2.0), e), lerp((0, 5, 1.9), (0, 5, 2.7), e), (0, 1, 1), .03, t)
    return f

def s_hook(): return s_earth(True)

def s_earth(dense=False):
    from mathutils import Matrix
    import json, numpy as np
    from PIL import Image, ImageDraw
    w = 1440; im = Image.new('L', (w, w // 2), 0); d = ImageDraw.Draw(im)
    for ft in json.load(open(os.environ.get('LAND', '/tmp/work/land.json')))['features']:
        g = ft['geometry']; polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
        for p in polys: d.polygon([((x + 180) / 360 * w, (90 - y) / 180 * w / 2) for x, y in p[0]], fill=255)
    L = np.array(im)
    def land(c): n = c.normalized(); lon = math.atan2(n.y, n.x); lat = math.asin(max(-1, min(1, n.z))); return L[min(w // 2 - 1, int((.5 - lat / pi) * w / 2)), int((lon / (2 * pi) + .5) * w) % w] > 0
    wd = bpy.data.worlds.new('w'); bpy.context.scene.world = wd; wd.use_nodes = True; nt = wd.node_tree; bg = nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground')
    vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 130; cr_ = nt.nodes.new('ShaderNodeValToRGB'); e = cr_.color_ramp.elements; e[0].position = .0; e[0].color = (1, 1, 1, 1); e[1].position = .06; e[1].color = (.0015, .002, .006, 1)
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Generated'], vo.inputs['Vector']); nt.links.new(vo.outputs['Distance'], cr_.inputs[0]); nt.links.new(cr_.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .7
    globe = empty(name='globe'); ball(1.0, (0, 0, 0), mat('ocean', '#0d5fae', .5, coat=.0, vary=.15, bump_scale=3), globe, seg=96)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7, radius=1.003); o = bpy.context.object; me = o.data
    import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not land(v.co)], context='VERTS'); bm.to_mesh(me); bm.free()
    def col(c): n = noise.noise(c * 5) * 3; s = math.sin(c.z * 34 + c.x * 9 + n * 2); k = mix_(ORANGE, DARK, .75 * ss_(.4, .85, s)); return mix_(k, CREAM, ss_(.80, .9, abs(c.z)))
    fur(o, 26000, .05, col, lambda c: .9, 9, radius=.0021); o.parent = globe
    air = ball(1.035, (0, 0, 0), None, seg=96); m, nt2, p = new_('air'); nt2.nodes.remove(p); lw = nt2.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; em = nt2.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = rgb('#5fb4ff'); em.inputs[1].default_value = 1.1; tr = nt2.nodes.new('ShaderNodeBsdfTransparent'); mx = nt2.nodes.new('ShaderNodeMixShader'); pw = nt2.nodes.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 3
    L2 = nt2.links.new; L2(lw.outputs['Facing'], pw.inputs[0]); L2(pw.outputs[0], mx.inputs[0]); L2(tr.outputs[0], mx.inputs[1]); L2(em.outputs[0], mx.inputs[2]); L2(mx.outputs[0], nt2.nodes['Material Output'].inputs[0]); air.data.materials.append(m)
    cr, rigs = crowd_of(16, .9); ks = []; R = random.Random(12)
    spots = ((48, -100), (36, -84), (58, -118), (-8, -58), (-24, -52), (12, -5), (24, 14), (50, 12), (5, 24), (64, -45), (-30, -66), (20, -101), (40, -3), (66, 25)); R0 = Matrix.Rotation(-.62, 3, 'Z').transposed() @ Matrix.Rotation(.42, 3, 'X').transposed(); H = Vector((0, -.955, .30)).normalized()
    if dense: pts = [(math.sqrt(1 - z * z) * math.cos(i * 2.39996), math.sqrt(1 - z * z) * math.sin(i * 2.39996), z) for i, z in ((i, 1 - 2 * (i + .5) / 400) for i in range(400))]; dirs = [R0 @ Vector(p) for p in pts if p[1] < .35 and H.angle(Vector(p)) > .20]
    else: dirs = [Vector((math.cos(a) * math.cos(b), math.cos(a) * math.sin(b), math.sin(a))) for a, b in ((math.radians(x), math.radians(y)) for x, y in spots)]
    for n in dirs:
        e = cr.add(n * 1.01, 0, R.uniform(.132, .148) if dense else .17, R.randrange(3)); e.rotation_mode = 'QUATERNION'
        zq = n.to_track_quat('Z', 'Y'); from mathutils import Quaternion; e.rotation_quaternion = zq @ Quaternion((0, 0, 1), 0 + R.uniform(-.3, .3)); ks.append((e, n, zq, R.uniform(0, 6)))
    if dense: hero = cat(30, 1.0); bell(hero)
    sun((1.0, 0, .75), 5, '#fff4e0', .01); area((-3, -4, 1), (0, 0, 0), 3, 60, '#8fc0ff'); cam = Cam(40)
    def f(t, D):
        globe.rotation_euler = (.42, 0, -.62 + (.13 * t if not dense else .012 * t))                                             # Americas and the Atlantic face the camera
        for i, (e, n, zq, ph) in enumerate(ks): q = max(0, math.sin(t * 5 + ph)) ** 2; w = globe.rotation_euler.to_matrix() @ n; up = (w * .55 + Vector((0, 0, .65))).normalized(); fw = Vector((-.25 * w.x, 1, 0)); fw = (fw - up * fw.dot(up)).normalized(); e.location = w * (1.0 + .04 * q); e.rotation_quaternion = Matrix((fw.cross(up), fw, up)).transposed().to_quaternion()
        for i, g in enumerate(rigs): blink(g, t + i, (1.2, 2.9, 4.6)); g['tail'].rotation_euler.z = .2 * math.sin(t * 3)
        if dense:                                                                                  # whole planet first, then push in on the one with the bell
            up = (H * .55 + Vector((0, 0, .65))).normalized(); hr = hero['root']; hr.location = H * 1.0; hr.rotation_euler = (.42, 0, 0); hr.scale = (.165,) * 3
            z = ease((t - 2.45) / 1.3); hero['head'].rotation_euler = (-.38 - .05 * z, .22 * z * math.sin(max(0, t - 3.2) * 3), .5 * math.sin(t * 1.4) * (1 - z)); blink(hero, t, (1.2, 4.1)); hero['tail'].rotation_euler.z = .2 * math.sin(t * 3)
            cam.put(lerp((0, lerp(-3.0, -4.3, ease(t / 1.5)), .55), (0, -1.80, .52), z), lerp((0, 0, .03), (0, -.96, .385), z), lerp((0, -1, .3), (0, -1.02, .38), z), .008 * (1 - z), t); return
        e = ease(t / 2.2); cam.put(lerp((0, -2.0, .55), (0, -4.0, .35), e), lerp((0, 0, .45), (0, 0, .06), e), None, .008, t)
    return f
from kit import _mix as mix_, _ss as ss_, _new as new_

def s_everybody():
    sky(*DAY, .95); street_set(3); R = random.Random(8); cr, rigs = crowd_of(16, .8); ppl = []
    looks = [(-1.12, 1.32, '#f0c9a4', '#c8752c', '#3b82c4'), (-.56, 1.5, '#7a4a2c', '#120b08', '#e2574c'), (0, 1.12, '#e8b088', '#e6c15a', '#58a65c'), (.57, 1.45, '#c98a62', '#3a2418', '#8e5bb5'), (1.13, 1.28, '#f3d3b8', '#5b3a28', '#f0913a')]
    for i, (x, s, sk, hr, dr) in enumerate(looks):
        c = child(s, sk, hr, dr, face='happy', bow=False); c['root'].location = (x, .34 * (i % 2), 0); c['root'].rotation_euler.z = pi; k = cr.add((x, -.24 * s + .34 * (i % 2) - .02, .50 * s), 0, .30, i); ppl.append((c, k, s, R.uniform(0, 6)))
        for q, sg in zip(c['arms'], (1, -1)): q.rotation_euler = (1.05, 0, sg * .42)
    for i in range(60): cr.add((R.uniform(-6, 6), R.uniform(1.6, 16), 0), R.uniform(-.6, .6), K, i)
    for i, x in enumerate((-.95, -.45, .05, .52, 1.0, -.7, -.2, .3, .78)): cr.add((x, -.75 - .38 * (i > 4) + .05 * (i % 2), 0), R.uniform(-.4, .4), K, i)
    sun((.80, 0, .55), 5, '#fff1d6', .01); area((-2, -5, 3), (0, 0, .9), 3, 130, '#fff0e4'); cam = Cam(29, 3)
    def f(t, D):
        for c, k, s, ph in ppl: z = .10 * abs(math.sin(t * 5.2 + ph)); c['root'].location.z = z; k.location.z = .50 * s + z; c['head'].rotation_euler = (0, .12 * math.sin(t * 5 + ph), 0)
        for i, g in enumerate(rigs): blink(g, t + i, (.8, 2.2)); g['head'].rotation_euler.y = .12 * math.sin(t * 5 + i)
        e = ease(t / D); cam.put(lerp((-.6, -3.0, 1.1), (.25, -3.5, 1.2), e), lerp((-.3, 0, .72), (.0, 0, .72), e), (0, -.2, .9), .012, t)
    return f

def porch(night=False):
    lawn = ground_ring(.02, mat('grass', '#4f9a2e' if not night else '#3b6b3a', .85, vary=.3, bump_scale=1.5, bump=.4), 16); blades(lawn, 26000)
    W = mat('siding', '#a8cfd6', .8, bump=.15, bump_scale=8); boxes([((6, .06, .19), (0, 1.0 + .012 * (i % 2), .1 + i * .19)) for i in range(20)], W)
    st = mat('stone', '#b9b0a2', .9, bump=.5, bump_scale=12, vary=.2); box((1.7, .62, .17), (0, .28, .085), st, bevel=.02); box((1.5, .45, .32), (0, .74, .16), st, bevel=.02)
    T = mat('trim', '#fbf6ea', .5); box((1.12, .10, 2.2), (0, .97, 1.4), T, bevel=.015); box((.94, .08, 2.05), (0, .93, 1.36), mat('door', '#c43d3d', .35, coat=.3), bevel=.01); [box((.34, .03, .75), (s * .22, .885, 1.72), mat('dpan', '#a83030', .4), bevel=.02) for s in (1, -1)]; ball(.035, (.36, .87, 1.25), mat('knob', '#ffc02e', .2, 1))
    lm = mat('lantern', '#ffdf9a', .3, emit=9 if night else 1.0); box((.13, .13, .22), (.80, .9, 1.9), lm, bevel=.02); box((.17, .17, .03), (.80, .9, 2.03), mat('lt', '#2b2f33', .4)); [box((.10, .1, 1.1), (s * 1.75, .96, 1.6), T) for s in (1, -1)]; box((.9, .05, 1.1), (1.75 + .5, .95, 1.6), mat('win', '#22405a' if not night else '#ffc97a', .08, emit=0 if not night else 2.5, coat=1)); box((.9, .05, 1.1), (-2.25, .95, 1.6), mat('win2', '#22405a' if not night else '#ffc97a', .08, emit=0 if not night else 2.5, coat=1))

def s_alone():
    porch(); sky('#3a78c8', '#8fbfe8', '#f5e6cf', .85); m = mia((0, .60, .14), pi, 'sad', sit=True); cr, rigs = crowd_of(24, 1.0); R = random.Random(3)
    cr.add((.52, .22, .17), -.75, K, 1); cr.add((-.55, .20, .17), .75, K, 0); cr.add((-.85, -.35, 0), .7, K, 0); cr.add((.95, -.25, 0), -.7, K, 2)
    for i in range(16): cr.add((R.choice([-1, 1]) * R.uniform(1.2, 2.4), R.uniform(-.3, .6), 0), R.uniform(-.8, .8), K, i)
    sun((.95, 0, .55), 3.2, '#ffe2b8', .02); area((-1.6, -3, 2.2), (0, .5, .8), 2, 60, '#dbe6ff'); cam = Cam(44, 2.5)
    def f(t, D):
        m['head'].rotation_euler = (-.24 + .03 * math.sin(t * 2), 0, .22 * math.sin(t * 2.6) * ease((t - 1.2) / .4)); [setattr(a, 'rotation_euler', (.75, 0, s * .28)) for a, s in zip(m['arms'], (1, -1))]
        for i, g in enumerate(rigs): blink(g, t + i, (1.2, 2.7))
        e = ease(t / D); cam.put(lerp((0, -3.5, 1.0), (.0, -2.3, .92), e), lerp((0, .5, .72), (0, .5, .88), e), (0, .45, .95), .008, t)
    return f

def eyeshine(v):
    for m in bpy.data.materials:
        if m.name.startswith('iris'): m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = v
NIGHT = ('#050d24', '#0d2146', '#27477c')
def stars():
    nt = bpy.context.scene.world.node_tree; bg = next(n for n in nt.nodes if n.type == 'BACKGROUND'); src = bg.inputs[0].links[0].from_socket; tc = nt.nodes.new('ShaderNodeTexCoord'); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 75; cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = (3, 3, 3.4, 1); e[1].color = (0, 0, 0, 1); e[1].position = .05
    ad = nt.nodes.new('ShaderNodeVectorMath'); nt.links.new(tc.outputs['Generated'], vo.inputs['Vector']); nt.links.new(vo.outputs['Distance'], cr.inputs[0]); nt.links.new(cr.outputs[0], ad.inputs[0]); nt.links.new(src, ad.inputs[1]); nt.links.new(ad.outputs[0], bg.inputs[0])

def s_night():
    """Mia from behind calls into the dark; every kitten in sight turns and their eyes light up."""
    sky(*NIGHT, .55); stars(); hill = mat('hill', '#2c5a34', .95, vary=.3, bump_scale=1.2, bump=.6); vs, fs, n = [], [], 90
    H = lambda x, y: .10 * math.sin(x * .5) + max(0, y - 3) * .10 + .35 * math.sin(x * .16 + 1) * ss_(2, 12, y) + .9 * ss_(14, 45, y) * (1 + math.sin(x * .1))
    for j in range(n):
        for i in range(n): x, y = -40 + 80 * i / (n - 1), -6 + 70 * (j / (n - 1)) ** 1.4; vs.append((x, y, H(x, y)))
    for j in range(n - 1):
        for i in range(n - 1): a = j * n + i; fs.append((a, a + 1, a + n + 1, a + n))
    me = bpy.data.meshes.new('hill'); me.from_pydata(vs, [], fs); me.materials.append(hill); o = bpy.data.objects.new('hill', me); bpy.context.collection.objects.link(o); [setattr(p, 'use_smooth', True) for p in me.polygons]
    g = empty(); [house((x, y, H(x, y) - .2), c, '#3a3f4a', g, seed=i, rot=r) for i, (x, y, c, r) in enumerate(((-13, 26, '#a8a0b8', .5), (12, 30, '#b8a898', -.4), (2, 42, '#98a8b8', 0)))]; tree((-7, 13, H(-7, 13)), 4.5, g, 2, '#2f5a30'); tree((8.5, 15, H(8.5, 15)), 5, g, 6, '#2f5a30')
    a = cat(12, .7); b = clone(a); cr = Crowd([a, b]); R = random.Random(5); E = []; y = 1.5
    while y < 44:
        st = .55 + y * .035; x = -3 - y * .55
        while x < 3 + y * .55:
            p = (x + R.uniform(-.25, .25) * st, y + R.uniform(-.25, .25) * st); fy = math.atan2(p[0] - 0, p[1] + .6) * -1; w = fy + R.choice([-1, 1]) * R.uniform(1.5, 3.0)
            E.append((cr.add((p[0], p[1], H(*p)), w, .36 + y * .004, len(E)), w, fy, math.hypot(*p) * .012 + R.uniform(0, .25))); x += st
        y += st
    m = child(1.0); m['root'].location = (.0, -.15, H(0, 0)); moon = sun((.75, 0, 2.6), 1.7, '#9fc0ff', .02); sun((.9, 0, -.5), .5, '#5f86d8', .1); area((0, -3.0, 2.2), (0, 0, .8), .8, 38, '#ffc27a'); cam = Cam(27, 5)
    def f(t, D):
        c = ease((t - .35) / .4) - ease((t - 1.9) / .5)                                            # hands to mouth
        for q, s in zip(m['arms'], (1, -1)): q.rotation_euler = (2.3 * c, 0, s * .55 * c)
        m['head'].rotation_euler.x = .12 * c
        for e, w, fy, d in E: e.rotation_euler.z = lerp(w, fy, ease((t - 2.15 - d) / .28))
        eyeshine(.15 + 5.5 * ease((t - 2.4) / .6)); blink(a, t, (4.0,)); blink(b, t, (3.6,)); a['tail'].rotation_euler.z = b['tail'].rotation_euler.z = .2 * math.sin(t * 6) * (1 - ease((t - 2.1) / .3))
        e = ease(t / D); cam.put(lerp((.5, -2.7, 1.15), (.0, -3.3, 1.7), e), lerp((0, 2, 1.05), (0, 5, 1.15), e), (0, .5, .9), .01, t)
    return f

def s_far():
    """Lane at night: one small kitten with a bell comes over the rise."""
    sky(*NIGHT, .5); stars(); P = mat('path', '#8a7a62', .95, bump=.8, bump_scale=10, vary=.3); box((2.4, 60, .06), (0, 20, -.03), P); G = mat('grassn', '#2c5a34', .9)
    for s in (1, -1): bpy.ops.mesh.primitive_plane_add(size=1, location=(s * 8.2, 20, -.01)); o = bpy.context.object; o.scale = (14, 60, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(G); blades(o, 30000, .16, '#3f7a44')
    g = empty(); [tree((s * R_, y, 0), h, g, i, '#2f5a30') for i, (s, R_, y, h) in enumerate(((-1, 3.6, 5, 4), (1, 4, 9, 5), (-1, 4.4, 15, 5), (1, 4.6, 20, 5.5)))]
    ks = heroes(1); cr, rigs = crowd_of(14, .8); R = random.Random(2)
    for i in range(46): s = 1 if i % 2 else -1; y = .2 + (i // 2) * .75; cr.add((s * R.uniform(1.35, 1.9), y, 0), s * -1.35 + R.uniform(-.2, .2), K, 0)
    eyeshine(1.4); sun((.7, 0, 2.8), 2.2, '#a9c6ff', .02); area((1.2, -1.5, 1.6), (0, 1, .2), 1, 12, '#ffd9a0'); gl = bpy.data.lights.new('glow', 'POINT'); gl.energy = 5; gl.color = rgb('#ffcf70')[:3]; gl.shadow_soft_size = .1; go = bpy.data.objects.new('glow', gl); bpy.context.collection.objects.link(go); cam = Cam(48, 2.4)
    def f(t, D):
        y = lerp(9.5, 1.5, (t / D) ** 1.1); z = .05 * abs(math.sin(2 * pi * 1.7 * t)); ks[0].pose('run', (.1 * math.sin(t * 2), y, z), 0, .10 * math.sin(2 * pi * 3.4 * t), t, swing=lambda u: gallop(u, 3.4), blinks=()); go.location = (0, y - .35, .5 + z)
        cam.put((.12, -1.5, .30), lerp((0, 6, .55), (0, 2, .30), ease(t / D)), (0, y - .2, .25), .006, t)
    return f

def s_home():
    """Side-on run down the street at first light."""
    sky('#4a86d0', '#f2b98a', '#ffe3b0', 1.15); street_set(4); ks = heroes(1); sun((1.0, 0, -1.15), 5.5, '#ffd9a8', .02); area((-2, -4, 2), (0, 0, .4), 2, 40, '#dbeaff'); cr, _ = crowd_of(12, .7); R = random.Random(4)
    for i in range(90): cr.add((R.uniform(3.6, 6.3), -8 + i * .32, .17 if i % 3 else 0), -1.4, K, i)
    cam = Cam(46, 3)
    def f(t, D):
        y = 9 - 5.2 * t; z = .17 * abs(math.sin(2 * pi * 1.8 * t)); ks[0].pose('run', (1.6, y, z), 0, .14 * math.sin(2 * pi * 3.6 * t), t, swing=lambda u: gallop(u, 3.6), blinks=()); cam.put((-.05, y - 1.25, .42), (1.6, y - .02, .34), (1.6, y, .3), .02, t * 3)
    return f

def path(P, u):
    """Smooth curve through the points P, u from 0 to 1."""
    n = len(P) - 1; u = max(0, min(.9999, u)) * n; i = int(u); f = u - i; g = lambda j: Vector(P[max(0, min(n, j))]); a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
    return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3)

RIM = (0, .60, 0)
def s_past():
    """Mia opens her arms; Biscuit runs straight past her and stops at the edge of the hole."""
    garden(); ks = heroes(1); m = mia((-.68, .80, 0), pi + .70, 'happy'); cam = Cam(33, 4); P = [(-2.3, 2.7, 0), (-1.6, 1.6, 0), (-1.05, .62, 0), (-.50, .36, 0), RIM]
    def f(t, D):
        u = t / 1.95; p = path(P, u); d = path(P, u + .02) - path(P, u - .02); z = .13 * abs(math.sin(2 * pi * 1.8 * t))
        if t < 1.95: ks[0].pose('run', (p.x, p.y, z), math.atan2(d.x, -d.y), .12 * math.sin(2 * pi * 3.6 * t), t, swing=lambda w: gallop(w, 3.6), blinks=())
        else: q = t - 1.95; ks[0].pose('sit', RIM, 1.0 * (1 - ease(q / .25)), 0, t, stretch=1 - .2 * math.exp(-q * 9) * math.cos(q * 22), look=(0, .3), blinks=())
        a = ease(t / .35); b = ease((t - 1.45) / .35)
        for q, s in zip(m['arms'], (1, -1)): q.rotation_euler = (1.1 * a * (1 - b), s * -.75 * a * (1 - b), 0)
        m['head'].rotation_euler = (-.2, 0, lerp(-.9, .25, ease((t - .8) / .7))); m['root'].location.z = .05 * abs(math.sin(t * 8)) * (t < 1.2)
        e = ease((t - .5) / 1.3); cam.put(lerp((-.75, -2.5, .95), GCAM[0], e), lerp((-.95, 1.0, .50), GCAM[1], e), lerp((-.7, .8, .5), (0, .3, .4), e), .012 * (1 - e), t)
    return f

def s_last():
    """He looks at us, crouches and leaps. The last frame matches the first frame of the video, so it loops."""
    garden(); ks = heroes(1); m = mia((-.68, .80, 0), pi + .70, 'wow'); cam = Cam(33, 4)
    def f(t, D):
        c = ease((t - .72) / .3); q = (t - 1.06) / (D - 1.06)
        if q < 0: ks[0].pose('sit', RIM, 0, 0, t, stretch=1 - .3 * c, look=(0, .30 * (1 - ease((t - .1) / .25)) + .2 * c), blinks=(.42,))
        else: s = 1 - (1 - q) ** 2; p = lerp(RIM, (0, -.02, 0), q); ks[0].pose('run', (p[0], p[1], FALL0['z'] * s), 0, lerp(-.75, FALL0['pitch'], q), t, look=(0, -.35 * q), swing=lerp(-.7, .75, q), blinks=())
        m['head'].rotation_euler = (lerp(-.2, -.30, t / D), 0, .25 * (1 - ease(t / D))); cam.put(GCAM[0], GCAM[1], lerp((0, .3, .4), (0, -.2, .3), t / D), 0, t)
    return f

def s_outro():
    """Epilogue: Mia, the hole and two trash cans. Four kittens hop in for the follow line, then Biscuit looks out of the hole again."""
    garden(); ks = heroes(5); m = mia((-.68, .80, 0), pi + .70, 'happy'); A, B = trashcan(), trashcan(); A.location = (.10, 1.10, 0); B.location = (.80, .80, 0); B.rotation_euler.z = .5; cam = Cam(33, 4)
    seats = [(-.60, -.12), (.60, -.14), (-.30, -.66), (.32, -.68)]
    def f(t, D):
        face = ease((t - .5) / .4) - ease((t - 2.6) / .4)                                          # at the hole, at us and a slow head shake, back to the hole
        m['head'].rotation_euler = (lerp(-.30, .02, face), 0, lerp(.10, -.62, face) + .22 * math.sin(t * 7) * face); wave = ease((t - 3.2) / .3) - ease((t - 5.5) / .3)
        a, b = m['arms']; a.rotation_euler = (.15 + 2.5 * wave, 0, -.75 * wave + .28 * math.sin(t * 13) * wave); b.rotation_euler = (.15, 0, 0)
        if wave > 0: m['head'].rotation_euler = (lerp(-.30, .02, wave), .08 * math.sin(t * 6) * wave, lerp(.10, -.62, wave))
        for i, (x, y) in enumerate(seats):
            k = ks[i + 1]; t0 = 3.2 + i * .13; q = (t - t0) / .5; s = 1 if x > 0 else -1
            if q < 0: k.hide()
            elif q < 1: k.pose('run', arc((x + s * .95, y + .1, 0), (x, y, 0), .45, q), -s * 1.2, -.5 + q, t, swing=-.8 + 1.5 * q, blinks=())
            else: w = t - t0 - .5; peek = ease((t - 6.1 - i * .06) / .3); k.pose('sit', (x, y, 0), lerp(-s * .12, -s * (2.5 if i > 1 else 1.5), peek), 0, t, stretch=1 - .25 * math.exp(-w * 9) * math.cos(w * 22), seed=i, look=(0, .12 * peek), blinks=(4.9,))
        if t < 5.75: ks[0].hide()                                                                  # up he comes, looks left, right, then straight at us
        else: x = t - 5.75; z = lerp(-.75, -.19, ease(x / .45)); lk = .55 * math.sin(max(0, x - .5) * 6) * (x < 1.55); ks[0].pose('sit', (0, .02, z), 0, 0, t, stretch=1 - .12 * math.exp(-max(0, x - .4) * 8) * math.sin(x * 20), look=(lk, -.12), blinks=(7.75,))
        e = ease(t / 5.0); z = ease((t - 5.7) / 1.0); cam.put(lerp(lerp((0, -2.75, 1.05), (0, -3.05, 1.10), e), (0, -2.15, 1.12), z), lerp((0, .15, .34), (0, .05, .16), z), lerp((-.3, .3, .5), (0, -.1, .2), z), .012, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, CALM, {s: 4 for s in GRASS})
