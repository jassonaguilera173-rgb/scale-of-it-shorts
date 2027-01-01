"""Episode: 28,800 bath toys fell off a ship (1992, true story).  Usage: python ducks.py SHOT OUT_DIR [first] [last] [step] [--draft]
The toys face -Y at yaw 0 and float at z = 0. People face +Y at yaw 0. The Arctic route is the scientists' theory and is labelled so."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from mathutils import Quaternion, Matrix
FPS = 24
SHOTS = {'hook': 3.95, 'search': 2.45, 'ship': 3.8, 'fall': 2.55, 'spill': 3.65, 'four': 3.1, 'empty': 1.9, 'beach': 2.3, 'ask': 3.9, 'map': 4.4, 'white': 3.5, 'ice': 3.4, 'top': 2.75, 'lost': 3.25, 'cta': 4.0}
FAST = {'fall', 'spill', 'four', 'ship', 'empty'}

# ---------- sea helpers ----------
class Water:
    """The wavy sea at scale k: small k for toy close-ups, large k for storms."""
    def __init__(s, k=.35, amp=.13, **kw): s.S = Sea(amp, **kw); s.k = k; s.S.o.scale = (k,) * 3
    def put(s, t, v=0, **kw): s.v = v; s.S.put(t, v, **kw); s.t = t
    def z(s, x, y): return float(s.S.h(x / s.k, y / s.k, s.t, s.v)) * s.k
    def float(s, o, x, y, yaw=0, sink=.0, tip=1.0, e=.12):
        z = s.z(x, y); o.location = (x, y, z - sink); gx, gy = (s.z(x + e, y) - s.z(x - e, y)) / (2 * e), (s.z(x, y + e) - s.z(x, y - e)) / (2 * e); n = Vector((-gx * tip, -gy * tip, 1)).normalized(); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(n) @ Quaternion((0, 0, 1), yaw)
def splashes(n, seed, col='#eefaff', lo=.01, hi=.03):
    R = random.Random(seed); m = mat('drop', col, .1, emit=.35); return [(ball(R.uniform(lo, hi), (0, 0, -99), m, seg=8), R.uniform(0, 2 * pi), R.uniform(.35, 1), R.uniform(.5, 1)) for _ in range(n)]
def splash(S, u, x, y, z, r=.3, h=.5, d=.6):
    for o, a, v, w in S: k = u / d; o.location = (x + r * v * k * math.cos(a), y + r * v * k * math.sin(a), z + 4 * h * w * k * (1 - k)) if 0 < k < 1 else (0, 0, -99)
def day(e=5, rot=(.85, 0, .5)): sky(*DAY, .95); sun(rot, e, '#fff1d6', .01)
def toys(): return [rduck()[0], rfrog(), rturtle(), rbeaver()]
def bino(p):
    """Binoculars in front of a person's eyes, hands on them."""
    m = mat('bin', '#23282f', .35, coat=.4); g = empty((0, .215, .155), p['head'], 'bino'); [cyl(.030, .10, (s * .052, 0, 0), m, .042, g, (-pi / 2, 0, 0)) for s in (1, -1)]; [ball((.036, .008, .036), (s * .052, .052, 0), mat('lens', '#7fd8ff', .05, coat=1, emit=.5), g, seg=20) for s in (1, -1)]; box((.06, .05, .03), (0, 0, .0), m, parent=g, bevel=.008); return g
def holdup(p): [arm(p, i, 1.10, .10, 1.62, .42) for i in (0, 1)]
DOC1 = dict(skin='#f0c9a4', hair='#d8d8dc', shirt='#ff8a2a', pants='#3a4a66', style='short', glasses=True, stache='#d8d8dc')
DOC2 = dict(skin='#e0a882', hair='#6b4020', shirt='#1fa39a', pants='#4a4038', style='bald', cap='#e0322b')
def doc(i=0, face='happy'):
    p = person(face=face, **(DOC1, DOC2)[i]); lids(p); stand(p)
    if i: b = blob([((0, -.07, .11), (.160, .105, .125))], .012, 3, 'hair'); b.data.materials.append(mat('hair', '#6b4020', .6, bump=.7, bump_scale=45)); b.parent = p['head']
    return p

def whale():
    """Friendly humpback head, 9 m long, nose towards -X, eye on the -Y side."""
    g = empty(name='whale'); m = mat('whale', '#3f5f8f', .32, coat=.5, bump=.25, bump_scale=2, vary=.12); b = blob([((0, 0, 0), (4.2, 1.7, 1.5)), ((-2.6, 0, .15), (2.4, 1.35, 1.1)), ((3.4, 0, .1), (3.2, 1.1, 1.0)), ((.6, -1.6, -.9), (.5, 1.2, .18))], .12, 5, 'whale'); b.data.materials.append(m); b.parent = g; w = mat('wbelly', '#e6eef4', .4, coat=.4); q = blob([((-2.3, 0, -.45), (2.55, 1.32, .95)), ((.5, 0, -.5), (3.4, 1.55, 1.1))], .12, 5, 'belly'); q.data.materials.append(w); q.parent = g
    for q in (1, -1): ball((.22, .16, .30), (-3.55, q * 1.06, .52), mat('wew', '#ffffff', .1, coat=1), g, rot=(0, 0, q * .55)); ball((.15, .12, .21), (-3.67, q * 1.12, .52), mat('weye', '#0c0d12', .05, coat=1), g, rot=(0, 0, q * .55)); ball(.055, (-3.82, q * 1.12 - .04, .62), mat('wsp', '#ffffff', .2, emit=2), g, seg=10)
    tube([(-4.05, -1.0, .02), (-4.75, -.55, -.16), (-5.0, 0, -.22), (-4.75, .55, -.16), (-4.05, 1.0, .02)], .035, mat('wline', '#22344f', .5), g); R = random.Random(2); [ball((.10, .10, .05), (R.uniform(-4, -2.2), R.uniform(-.7, .7), 1.12), mat('barn', '#a8b8c8', .7), g, seg=12) for _ in range(10)]; return g

def s_hook():
    """One duck on an endless ocean. Something enormous comes up behind it to have a look."""
    day(5, (.85, 0, .45)); W = Water(.45, .17, col='#1e8fc8', deep='#0a4a86'); d, _ = rduck(); wh = whale(); sp = splashes(70, 4, lo=.03, hi=.10); cam = Cam(30)
    def f(t, D):
        W.put(t, .5); W.float(d, 0, 0, .35 + .35 * math.sin(t * .9), .015, 1.3); u = ease((t - 1.45) / .9); wh.scale = (.62,) * 3; wh.location = (1.05, 4.6, -2.2 + 2.35 * u + .06 * math.sin(t * 2)); wh.rotation_euler = (.04, .80 - .34 * u, 1.18); splash(sp, t - 1.55, .1, 2.9, 0, 2.2, .8, .9); e = ease(t / 1.5); e2 = ease((t - 1.5) / 1.6); a = lerp((.35, -1.05, .20), (.25, -1.5, .30), e); cam.put(lerp(a, (-.25, -2.5, .62), e2), lerp((.02, 0, .13), (.05, 1.2, .62), e2), None, .012, t)
    return f
def s_search():
    """Two scientists search the horizon while the duck drifts right past them."""
    day(5, (.8, 0, .5)); W = Water(.8, .13, col='#1e8fc8', deep='#0a4a86'); b = boat('#f4f4f0'); b.rotation_euler.z = pi / 2; P = [doc(0), doc(1)]; [setattr(p['root'], 'scale', (.95,) * 3) for p in P]; [(bino(p), holdup(p)) for p in P]; d, _ = rduck(); cam = Cam(31)
    def f(t, D):
        W.put(t, .2); z = W.z(0, 2.2); b.location = (0, 2.2, z + .04); b.rotation_euler = (.03 * math.sin(t * 2), .03 * math.sin(t * 1.6), pi / 2)
        for i, p in enumerate(P): p['root'].location = (-.55 + 1.05 * i, 2.2, z + .22); p['root'].rotation_euler = (0, .03 * math.sin(t * 2), pi + (.25, -.25)[i]); p['body'].rotation_euler.x = -.06; p['head'].rotation_euler = (0, 0, (.5, -.6)[i] * math.sin(t * 2.1 + i))
        W.float(d, lerp(.55, -.32, t / D), .15, .9 + .2 * math.sin(t * 2), .01, 1.1); e = ease(t / D); cam.put(lerp((.25, -2.2, .62), (.1, -1.8, .55), e), lerp((0, 1.8, 1.0), (0, 1.8, .92), e), None, .01, t)
    return f

# ---------- the storm ----------
CC = ('#d8402e', '#2f7fc0', '#f0a030', '#3f9f5a', '#e8e4d8', '#8a4a9a')
def container(col='#d8402e', parent=None, doors=False, L=6.0):
    """Shipping container, long side along Y, doors at the -Y end. Returns root and the two door pivots."""
    g = empty(parent=parent, name='cont'); m = mat('cont' + col, col, .5, .1, coat=.2); a, h = 2.44, 2.6
    if doors: [box(s, l, m, parent=g) for s, l in (((.08, L, h), (-a / 2, 0, 0)), ((.08, L, h), (a / 2, 0, 0)), ((a, L, .08), (0, 0, h / 2)), ((a, L, .08), (0, 0, -h / 2)), ((a, .08, h), (0, L / 2, 0)))]
    else: box((a, L, h), (0, 0, 0), m, parent=g)
    boxes([((.10, .14, h * .9), (s * (a / 2 + .02), -L / 2 + .3 + i * .34, 0)) for s in (1, -1) for i in range(int(L / .34) - 1)], m, g); boxes([((.16, .16, h + .06), (sx * a / 2, sy * L / 2, 0)) for sx in (1, -1) for sy in (1, -1)], mat('cfr', '#2f343a', .5), g); D = []
    for s in (1, -1): p = empty((s * a / 2, -L / 2, 0), g, 'cdoor'); box((a / 2, .08, h), (-s * a / 4, 0, 0), m, parent=p); [cyl(.025, h * .9, (-s * (.35 + .4 * q), -.07, 0), mat('rod', '#cfd4d8', .3, .8), parent=p) for q in (0, 1)]; D.append(p)
    return g, D
def cargo():
    """Container ship, 74 m long, bow towards -Y."""
    g = empty(name='cargo'); vs, fs = [], []; n, k = 31, 9; L = 74
    for i in range(n):
        u = i / (n - 1) * 2 - 1; w = 7.2 * (1 - max(0, (-u - .45) / .55) ** 2.2) ** .9 * (1 - .15 * max(0, u - .8) / .2) + .05; top = 5.4 + 3.2 * max(0, -u - .55) ** 1.4 * 2; bot = -4
        for j in range(k): a = j / (k - 1); x = -1 + 2 * a; vs.append((x * w * (1 if abs(x) > .9 else 1), u * L / 2 - (2.5 * (1 - abs(x)) * (u < -.95)), top if j in (0, k - 1) else bot + (1.5 if j in (1, k - 2) else 0)))
    for i in range(n - 1):
        for j in range(k - 1): a = i * k + j; fs.append((a, a + 1, a + k + 1, a + k))
    me = bpy.data.meshes.new('ch'); me.from_pydata(vs, [], fs); me.materials.append(mat('cargoh', '#a8332a', .45, coat=.2, vary=.1, bump_scale=.4)); o = bpy.data.objects.new('ch', me); bpy.context.collection.objects.link(o); o.parent = g; box((13.6, 62, .4), (0, 4.5, 5.0), mat('cdeck', '#5f6a70', .8), parent=g); box((7.5, 9, .4), (0, -27, 5.1), mat('cdeck', '#5f6a70', .8), parent=g); W_ = mat('bridge', '#f6f3ea', .5)
    box((13, 6, 13), (0, 30, 11.5), W_, parent=g, bevel=.2); box((14.6, 4.2, 2.6), (0, 29, 18.6), W_, parent=g, bevel=.2); wm = mat('bwin', '#ffd88a', .2, emit=5); box((13.2, .3, 1.1), (0, 26.85, 18.8), wm, parent=g); [box((.9, .2, .8), (x, 26.95, z), wm, parent=g) for x in (-4.5, -1.5, 1.5, 4.5) for z in (13.5, 16)]; cyl(1.3, 5, (0, 33.5, 20), mat('funn', '#2f7fc0', .5), parent=g); cyl(.15, 9, (0, -31, 11), W_, parent=g); ball(.35, (0, -31, 15.6), mat('mast', '#ffe0a0', .3, emit=20), g); R = random.Random(4); P = [Copies(container(c, L=6.0)[0]) for c in CC]
    for iy in range(7):
        for ix in range(5):
            for iz in range(3 if iy < 5 else 2):
                if iy == 0 and iz == 2: continue
                if (iy, ix, iz) == (1, 0, 2): continue
                P[R.randrange(6)].add((-5.2 + ix * 2.6, 22.6 - iy * 6.7, 6.6 + iz * 2.66), 0, 1, g)
    return g
def storm():
    sky('#0a1626', '#22384f', '#4a647a', .8); S = sun((.75, 0, .6), 2.2, '#a8c8ec', .05); bg = [n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'][0]; R = random.Random(7); rm = mat('rain', '#cfe4f4', .3, emit=.5); return S, bg, R, rm
def rain(R, rm, n, box_, L=1.0, w=.012):
    P = Copies(tube([(0, 0, 0), (L * .22, 0, L)], w, rm)); return [(P.add((0, 0, 0)), R.uniform(-box_[0], box_[0]), R.uniform(box_[1], box_[2]), R.random(), R.uniform(.8, 1.2)) for _ in range(n)]
def rainfall(P, t, H, v): [setattr(o, 'location', (x - .22 * (((t * v * s / H + o_) % 1) * H - H / 2), y, H * (1 - (t * v * s / H + o_) % 1))) for o, x, y, o_, s in P]
def flash(t, times): return sum(math.exp(-(t - a) * 9) * (1 + .5 * math.sin((t - a) * 70)) for a in times if t >= a)
def bolt(pts, w, m):
    o = tube(pts, w, m); [(setattr(b, 'handle_left_type', 'VECTOR'), setattr(b, 'handle_right_type', 'VECTOR')) for b in o.data.splines[0].bezier_points]; return o
def s_ship():
    S, bg, R, rm = storm(); W = Water(4.5, .55, col='#2a6580', deep='#0a2636'); g = cargo(); P = rain(R, rm, 420, (26, -62, 10), 2.2, .03); bm = mat('bolt', '#e8f2ff', .5, emit=40); B = [bolt([(x, 260, 150), (x - 12, 260, 118), (x + 8, 260, 96), (x - 14, 260, 60), (x - 4, 260, 30), (x - 16, 260, -5)], 1.0, bm) for x in (-50, 46)]; area((26, -60, 30), (0, -10, 6), 20, 26000, '#cfe0f4'); cam = Cam(30)
    def f(t, D):
        W.put(t * 1.25, .6); z = W.z(0, 0); g.location = (0, 0, z * .7 - .3); g.rotation_euler = (.085 * math.sin(t * 1.75 + .3), .15 * math.sin(t * 1.35), 0); k = flash(t, (.55, 2.35)); S.data.energy = 2.2 + 9 * k; bg.inputs[1].default_value = .8 + 2.2 * min(1, k); rainfall(P, t, 34, 46); [setattr(b, 'hide_render', not (0 <= t - a < .17)) for b, a in zip(B, (.55, 2.35))]; e = ease(t / D); cam.put(lerp((31, -78, 7), (24, -64, 10), e), lerp((0, -6, 9), (-1, -6, 9), e), None, .5, t * 1.6)
    return f
def s_fall():
    """A container breaks loose, slides off and hits the water."""
    S, bg, R, rm = storm(); W = Water(4.0, .45, col='#2a6580', deep='#0a2636'); g = cargo(); c, _ = container('#f0a030'); c.rotation_mode = 'XYZ'; P = rain(R, rm, 300, (18, -34, 4), 1.6, .02); sp = splashes(420, 3, lo=.05, hi=.20); SM = [ball(1, (0, 0, -99), soft('#eef8ff', .55, .35), seg=20) for _ in range(12)]; bpy.context.scene.cycles.transparent_max_bounces = 20; area((-26, -34, 20), (-5, 4, 8), 14, 16000, '#d8e8f8'); cam = Cam(28)
    def f(t, D):
        W.put(t * 1.25, .6); roll = -.10 - .14 * ease(t / .8) + .16 * ease((t - 1.3) / .9); g.rotation_euler = (.03 * math.sin(t * 1.7), roll, 0); g.location.z = -.4; a = ease((t - .25) / .6); u = max(0, t - .80); x0 = -5.2 - 2.9 * a; M = Matrix.Rotation(roll, 4, 'Y') if u == 0 else Matrix.Rotation(-.24, 4, 'Y'); q = M @ Vector((x0, 9.2, 6.6 + 2 * 2.66)); q.z += .0; hit = 1.18; v = t - .80 - hit
        if u == 0: c.location = q + Vector((0, 0, -.4)); c.rotation_euler = (0, roll, .10 * a)
        elif v < 0: c.location = (q.x - 3.2 * u, 9.2 - .8 * u, q.z - .4 - 8.2 * u * u); c.rotation_euler = (.25 * u, -.24 - 1.15 * u, .1 + .25 * u)
        else: c.location = (q.x - 3.2 * hit - .8 * v, 8.3, max(-1.2, q.z - .4 - 8.2 * hit * hit - 5 * v) + 1.3 * ease((v - .12) / .35)); c.rotation_euler = (.30, -.24 - 1.15 * hit + .3 * v, .4)
        splash(sp, t - 1.90, -14.0, 8.0, .0, 9.5, 7.5, .95); [(setattr(o, 'location', (-14.0 + (i % 4 - 1.5) * (1.2 + 4 * max(0, t - 1.9)), 8.0 + (i % 3 - 1) * 2, 1.0 + (i % 5) * 1.3 * min(1, max(0, t - 1.9) * 3)) if t > 1.9 else (0, 0, -99)), setattr(o, 'scale', (.6 + 4.5 * ease((t - 1.9) / .6),) * 3)) for i, o in enumerate(SM)]; k = flash(t, (.15, 1.95)); S.data.energy = 2.4 + 8 * k; bg.inputs[1].default_value = .85 + 1.8 * min(1, k); rainfall(P, t, 26, 40); e = ease((t - .4) / 1.5); cam.put(lerp((-25, -17, 8.5), (-27, -14, 6.5), e), lerp((-4, 7, 10), (-9, 7, 3.8), e), None, .3, t * 2)
    return f

def s_spill():
    """Morning. The doors swing open and a flood of bath toys pours out."""
    day(5, (.80, 0, .62)); W = Water(1.0, .12, col='#1e8fc8', deep='#0a4a86'); c, Dr = container('#f0a030', doors=True); c.location = (0, 3.2, .1); dk = mat('inside', '#3a2410', .9); T = toys(); [setattr(x, 'scale', (1.5,) * 3) for x in T]; h = [empty() for _ in T]; [setattr(x, 'parent', y) for x, y in zip(T, h)]; C = [Copies(y) for y in h]; R = random.Random(6); I = []
    for i in range(300):
        t0 = .22 + 2.7 * (i / 300) ** .85; a = R.gauss(0, .62); I.append((C[i % 4].add((0, 0, -50)), t0, a, R.uniform(1.0, 2.7), R.uniform(-1.0, 1.0), R.uniform(-.55, .95), R.uniform(0, 6), R.uniform(.35, .55)))
    cam = Cam(28)
    def f(t, D):
        W.put(t, .0); c.rotation_euler = (-.07 + .02 * math.sin(t * 2), .03 * math.sin(t * 1.5), 0); k = ease(t / .35); Dr[0].rotation_euler.z = 2.0 * k + .08 * math.sin(t * 3); Dr[1].rotation_euler.z = -2.0 * k - .08 * math.sin(t * 3.4)
        for e, t0, a, v, x0, z0, r, dur in I:
            u = t - t0
            if u < 0: e.location = (0, 0, -50); continue
            s = v * u if u < dur else v * dur + .30 * v * (1 - math.exp(-(u - dur) * 1.3)) + .10 * (u - dur); x, y = x0 + s * math.sin(a), .15 - s * math.cos(a) * .85
            if u < dur: q = u / dur; e.location = (x, y, lerp(z0 + .25, W.z(x, y), q) + .9 * q * (1 - q)); e.rotation_mode = 'XYZ'; e.rotation_euler = (5 * (1 - q) * math.sin(r), 4 * (1 - q), r)
            else: W.float(e, x, y, r + .4 * math.sin(u * 1.3 + r), .01 + .09 * math.exp(-(u - dur) * 5) * math.cos((u - dur) * 14), 1)
        e_ = ease(t / D); cam.put(lerp((.6, -3.6, 1.5), (.2, -5.0, 2.3), e_), lerp((0, 1, .5), (0, .2, .15), e_), None, .015, t)
    return f
def s_four():
    """Duck. Frog. Turtle. Beaver. Each pops up as it is named."""
    day(5, (.85, 0, .5)); W = Water(.35, .10, col='#1e9fd0', deep='#0c5a96'); T = toys(); X = [(-.17, -.10), (.20, .12), (-.19, .42), (.20, .66)]; A = (.06, .80, 1.50, 2.24); sp = [splashes(26, i + 2, lo=.005, hi=.016) for i in range(4)]; area((-.6, -1.6, 1.2), (0, 0, .1), .8, 9, '#ffffff'); cam = Cam(36, 9)
    def f(t, D):
        W.put(t, .05)
        for i, (o, (x, y), a) in enumerate(zip(T, X, A)):
            u = t - a; W.float(o, x, y, (.30, -.25, .35, -.3)[i] + .12 * math.sin(t * 3 + i), 0, 1.2)
            o.location.z += -.5 if u < 0 else -.30 * (1 - ease(u / .12)) + .20 * max(0, math.sin(pi * min(1, u / .36))) + (-.035 * math.exp(-(u - .36) * 6) * math.cos((u - .36) * 18) if u > .36 else 0); splash(sp[i], u, x, y, 0, .24, .17, .5)
        e = ease(t / D); cam.put(lerp((-.02, -1.02, .36), (.02, -1.22, .66), e), lerp((-.03, .0, .10), (.0, .30, .05), e), (0, .1, .1), .004, t)
    return f
def s_empty():
    """Ten months: suns and moons race over one tiny duck."""
    sky(*DAY, .9); S = sun((.8, 0, .5), 5, '#fff1d6', .012); W = Water(1.1, .16, col='#1e8fc8', deep='#0a4a86'); d, _ = rduck(); d.scale = (1.25,) * 3; bg = [n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'][0]; SB = ball(9, (0, 0, -99), mat('sb', '#ffe28a', .5, emit=16)); MB = ball(7, (0, 0, -99), mat('mb', '#eef3ff', .6, emit=3)); cam = Cam(27)
    def f(t, D):
        W.put(t * 1.6, .4); W.float(d, 0, 0, t * 1.1, .01, 1.2); a = 2 * pi * 2.0 * t + .9; h = math.sin(a); SB.location = (95 * math.cos(a), 260, 92 * h + 6); MB.location = (-95 * math.cos(a), 260, -92 * h + 6); k = _ss(-.25, .35, h); bg.inputs[1].default_value = .10 + .85 * k; S.data.energy = .7 + 4.6 * k; S.data.color = (1, .6 + .35 * k, .35 + .5 * k); S.rotation_euler = (.9, 0, .5 - 1.0 * math.cos(a)); e = ease(t / D); cam.put(lerp((.4, -4.2, 1.1), (.2, -8.5, 2.2), e), lerp((0, 1, .9), (0, 6, 2.3), e), None, .01, t)
    return f

# ---------- Alaska ----------
def alaska(mist=True):
    """Dark sand beach: sea in front (-Y), spruce and snowy mountains behind."""
    sky('#3f86d0', '#9cc8ee', '#fff0d8', 1.0); sun((.95, 0, .75), 4.8, '#ffe8c4', .012); m = mat('bsand', '#9a8a74', .9, bump=.7, bump_scale=6, vary=.22); hf = lambda x, y: .11 * y * (1 if y < 3 else 1) + .05 * noise.noise(Vector((x * .6, y * .6, 1))) + 1.4 * _ss(7, 15, y); surface(hf, [x * .5 - 20 for x in range(81)], [y * .5 - 8 for y in range(80)], m); R = random.Random(3); st = mat('peb', '#6f7478', .6, vary=.3, bump_scale=6); s2 = mat('peb2', '#b8b0a2', .6, vary=.2, bump_scale=6)
    for i in range(240): x, y = R.uniform(-5, 5), R.uniform(-.8, 7); r = R.uniform(.02, .07) * (1 + (R.random() > .93) * 3); ball((r, r * .8, r * .55), (x, y, hf(x, y) + r * .1), st if i % 3 else s2, seg=10, rot=(0, 0, R.uniform(0, 3)))
    wd = mat('drift', '#c9bda6', .85, bump=.9, bump_scale=14); [tube([(x, y, hf(x, y) + .08), (x + 1.0 * c, y + .5 * c, hf(x, y) + .2), (x + 2.2 * c, y + .7, hf(x, y) + .12)], .09, wd, None, [1.2, 1, .5]) for x, y, c in ((-3.6, 5.0, 1), (4.2, 5.8, -1))]
    def spruce(h, s):
        g = empty(name='spr'); cyl(h * .022, h * .4, (0, 0, h * .15), mat('sbark', '#4a3626', .9), parent=g); lm = mat('sleaf%d' % s, ('#2f6b48', '#3f7d4a', '#28583f')[s], .8, bump=1, bump_scale=4, vary=.3); n = 7
        for i in range(n): z = h * (.16 + .80 * i / n); r = h * .20 * (1 - i / (n + .4)); o = lathe([(0, z + h * .17), (r * .35, z + h * .09), (r, z - h * .015), (r * .75, z - h * .01), (0, z + h * .02)], lm, parent=g, seg=18); R2 = random.Random(i + s); [setattr(v.co, 'z', v.co.z + R2.uniform(-.02, .02) * h * (math.hypot(v.co.x, v.co.y) > r * .6)) for v in o.data.vertices]
        return Copies(g)
    P = [spruce(8, i) for i in range(3)]; [P[i % 3].add((x, y, 1.5), R.uniform(0, 6), R.uniform(.6, 1.35)) for i, (x, y) in enumerate((R.uniform(-22, 22), R.uniform(12, 30)) for _ in range(90))]
    mm = mat('mount', '#ffffff', .9); nt = mm.node_tree; p = nt.nodes['Principled BSDF']; g = nt.nodes.new('ShaderNodeNewGeometry'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(g.outputs['Position'], sp.inputs[0]); n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .06; n.inputs['Detail'].default_value = 6; nt.links.new(g.outputs['Position'], n.inputs['Vector']); ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = 70; nt.links.new(n.outputs[0], ad.inputs[0]); nt.links.new(sp.outputs[2], ad.inputs[2]); r = nt.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value = 88; r.inputs[2].default_value = 104; nt.links.new(ad.outputs[0], r.inputs[0]); mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(r.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = rgb('#5f7f86'); mx.inputs[7].default_value = rgb('#f8fbff'); nt.links.new(mx.outputs[2], p.inputs['Base Color']); haze(mm, rgb('#bcd8f0'), .0016)
    surface(lambda x, y: 165 * max(0, 1 - abs(y - 210) / 130) ** 1.15 * (.55 + .6 * abs(noise.noise(Vector((x * .011, y * .011, 5)))) * 2 * .6) * (1 + .35 * noise.noise(Vector((x * .035, y * .035, 2)))) - 2, [x * 7 - 320 for x in range(92)], [y * 6 + 80 for y in range(46)], mm); return hf
def surf(W, t, z0=-.02): W.put(t, .0); W.S.o.location = (0, -36.0, z0 + .06 * math.sin(t * 2.0))
def s_beach():
    """A wave brings ten toys up the sand."""
    hf = alaska(); W = Water(1.0, .07, col='#3f9fb4', deep='#1b5f7a'); T = [rduck()[0], rfrog(), rturtle(), rbeaver()]; R = random.Random(5); I = [(T[0], .05, .35, .25)]; [I.append((o, x, y, r)) for o, x, y, r in ((T[3], -.62, .75, .7), (T[2], .70, .68, -.5), (T[1], -.25, 1.25, .2))]; I += [(inst(T[k], (0, 0, 0)), x, y, r) for k, x, y, r in ((0, .55, 1.45, -.5), (3, -.95, 1.65, .9), (0, .15, 1.95, .3), (2, -.45, 2.25, -.2), (3, 1.05, 2.15, -.8), (0, -1.2, 2.7, .6))]; fo = mat('foam', '#ffffff', .6, emit=.25); FX = [(ball((R.uniform(.05, .13), R.uniform(.03, .07), .018), (0, 0, 0), fo, seg=10), -2.3 + 4.6 * i / 110 + R.uniform(-.04, .04), R.uniform(-.14, .05)) for i in range(110)]; sh = mat('wash', '#a8e0e8', .05, coat=1); cam = Cam(28)
    zs = lambda x, y: hf(x, y)
    wash = surface(lambda x, y: 0, [i * .25 - 4 for i in range(33)], [j * .25 - 6 for j in range(37)], mat('washw', '#5fb4c4', .05, coat=1)); base = [(v.co.x, v.co.y) for v in wash.data.vertices]
    def f(t, D):
        k = ease(t / 1.15); back = ease((t - 1.25) / 1.1); line = lerp(-1.3, 3.0, k) - 2.6 * back; W.put(t, .0); W.S.o.location = (0, 0, -.22)
        for v, (x, y) in zip(wash.data.vertices, base): e_ = line + .18 * math.sin(x * 2.3 + 1) + .10 * math.sin(x * 5.1); d = e_ - y; v.co.z = hf(x, y) + (.045 * min(1, d * 1.5) + .012 * math.sin(y * 7 - t * 9) * min(1, d) if d > 0 else -.12)
        wash.data.update()
        for o, x, r in FX: y = line + .18 * math.sin(x * 2.3 + 1) + .10 * math.sin(x * 5.1) + r; o.location = (x, y, hf(x, y) + .02)
        for i, (o, x, y, r) in enumerate(I):
            s = ease((t - .05 * (i % 4)) / 1.1); yy = lerp(y - 3.6, y, s); o.location = (x + .12 * math.sin(s * 5 + i), yy, hf(x, yy) + .03 + .05 * (1 - s)); rr = (1 - s); o.rotation_euler = (.5 * rr * math.sin(t * 9 + i), .5 * rr * math.sin(t * 7 + i * 2) + .12 * math.sin(i * 3) * s, r + 2.5 * rr)
        e = ease(t / D); cam.put(lerp((.35, -2.1, .75), (.15, -1.75, .85), e), lerp((0, 1.6, .55), (0, 2.2, .62), e), None, .008, t)
    return f
COMB = [dict(skin='#8a5636', hair='#1a1210', shirt='#f0c030', pants='#3a4a66', style='bun'), dict(skin='#f0c9a4', hair='#c8752c', shirt='#3f7fd0', pants='#6b5a44', style='messy', scale=.72, head=1.4), dict(skin='#e0a882', hair='#8a8a8c', shirt='#c0483a', pants='#4a4a52', style='short', cap='#3f6f4a')]
def s_ask():
    """The two scientists and their poster; one by one the beachcombers hold up a find."""
    hf = alaska(); P = [doc(0), doc(1)]; C = [person(face='happy', **k) for k in COMB]; [(lids(p), stand(p)) for p in C]; T = [rduck()[0], rbeaver(), rturtle()]; pb = empty(name='poster'); box((.62, .02, .80), (0, 0, 0), mat('paper', '#fffaf0', .7), parent=pb); ink = mat('ink', '#e0322b', .6); text('SEEN ME?', .105, (0, -.016, .30), ink, parent=pb, depth=.002); dk = rduck()[0]; dk.parent = pb; dk.location = (0, -.03, -.20); dk.scale = (1.55, .30, 1.55); dk.rotation_euler.z = 0; cam = Cam(29)
    L = [(.42, 1.9), (-.72, 2.0)]; X = [(-1.15, 3.2), (.95, 3.1), (.10, 3.5)]; X2 = [(-.95, 1.55), (.78, 1.35), (.0, 2.55)]
    def f(t, D):
        for i, p in enumerate(P): x, y = ((-.34, 1.75), (.40, 1.95))[i]; p['root'].location = (x, y, hf(x, y)); p['root'].rotation_euler.z = pi + (-.12, .22)[i]; blink_p(p, t, (.8 + i * .5, 2.4 + i * .3))
        arm(P[0], 0, 1.15, .0, .8, .1); arm(P[0], 1, 1.15, .0, .8, .1); pb.location = (-.34, 1.24, hf(0, 1.3) + 1.02 + .01 * math.sin(t * 5)); pb.rotation_euler = (-.10, .03 * math.sin(t * 3), -.10); w = ease((t - .3) / .3) * (1 - ease((t - 1.9) / .3)); arm(P[1], 1, 2.7 * w + .1, .35, .3 + .2 * math.sin(t * 9) * w); P[0]['head'].rotation_euler = (0, 0, .25 * math.sin(t * 1.7)); P[1]['head'].rotation_euler = (0, 0, -.35 * math.sin(t * 1.4))
        for i, p in enumerate(C):
            x, y = ((-1.08, 3.0), (1.02, 2.35), (.04, 3.6))[i]; a = 1.35 + .55 * i; k = ease((t - a) / .28); p['root'].location = (x, y, hf(x, y) + .07 * abs(math.sin(t * 7)) * k); p['root'].rotation_euler.z = pi + (-.28, .34, .15)[i]; blink_p(p, t, (1.1 + .3 * i, 3.0)); q = 0 if i != 0 else 1; arm(p, 1 - q if i == 0 else q, 2.65 * k + .15, .42, .25); arm(p, q if i == 0 else 1 - q, .1, .1, .2); bpy.context.view_layer.update(); j = 1 - q if i == 0 else q; h = p['elbows'][j].matrix_world @ Vector((0, .0, -.30)); T[i].location = h + Vector((0, -.02, .02 if k > .5 else -.05)); T[i].rotation_euler = (0, .15 * math.sin(t * 7 + i), (-.2, .2, .1)[i]); T[i].scale = (1.0,) * 3
        e = ease(t / D); cam.put(lerp((-.15, -.95, 1.3), (.05, -2.15, 1.55), e), lerp((-.15, 1.8, 1.22), (0, 2.2, 1.38), e), None, .008, t)
    return f
def s_map():
    """Wall map of the North Pacific: every find is a pin, and the pins draw the current."""
    from PIL import Image
    sky('#dfe8f0', '#eef2f4', '#ffffff', .5); area((-2.5, -4, 4), (0, 0, 1.4), 3, 260, '#fff4e0'); area((2.5, -3, 1), (0, 0, 1.4), 2, 60, '#cfe4ff'); M = landmask(2048); lo0, lo1, la0, la1 = 128, 246, 14, 70; w, h = 1180, 560; lon = np.linspace(lo0, lo1, w)[None, :] * np.ones((h, 1)); lat = np.linspace(la1, la0, h)[:, None] * np.ones((1, w)); ii = np.clip(((90 - lat) / 180 * 1024).astype(int), 0, 1023); jj = (((lon + 180) % 360) / 360 * 2048).astype(int) % 2048; L = M[ii, jj]; A = np.ones((h, w, 4), 'f'); A[..., :3] = np.where(L[..., None], np.array(rgb('#f0dca8')[:3]), np.array(rgb('#3f9fd0')[:3])); edge = (L ^ np.roll(L, 2, 0)) | (L ^ np.roll(L, 2, 1)); A[edge, :3] = np.array(rgb('#8a6a3a')[:3]); gr = (np.abs(((lon - lo0) % 10)) < .12) | (np.abs(((lat - la0) % 10)) < .12); A[gr & ~L, :3] = np.array(rgb('#7fc4e4')[:3]); im = bpy.data.images.new('pac', w, h, float_buffer=True); im.colorspace_settings.name = 'Linear Rec.709'; im.pixels.foreach_set(A[::-1].astype('f').ravel())
    Wd, H = 3.3, 1.9; m, nt, p = new_('pmap'); tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = im; nt.links.new(tx.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .6; bpy.ops.mesh.primitive_plane_add(size=1, rotation=(pi / 2, 0, 0)); o = bpy.context.object; o.scale = (Wd, H, 1); o.location = (0, 0, 1.55); o.data.materials.append(m); XY = lambda lo, la: ((lo % 360 - lo0) / (lo1 - lo0) * Wd - Wd / 2, 1.55 + ((la - la0) / (la1 - la0) - .5) * H); box((Wd + .16, .04, H + .16), (0, .03, 1.55), mat('frame', '#8a5a30', .5, bump=.3, bump_scale=8), bevel=.02); box((9, .1, 6), (0, .12, 1.5), mat('wall', '#f2e6cf', .9)); box((9, 5, .1), (0, -2.4, -.05), mat('wfl', '#b98a58', .5))
    route = [(178, 45), (186, 46), (197, 47.5), (208, 50), (218, 53.5), (224.6, 57), (219, 59), (211, 58.5), (203, 56), (193, 53), (182, 51), (171, 51), (161, 50), (156, 46), (160, 42.5), (169, 42.5), (178, 45)]; N = 150; R_ = [Vector((*XY(*route[0]), 0))]; P = []
    from mathutils import geometry
    for i in range(len(route) - 1):
        q = [Vector((*XY(*route[j % (len(route) - 1)]), 0)) for j in (i - 1, i, i + 1, i + 2)]; P += [.5 * ((2 * q[1]) + (q[2] - q[0]) * u + (2 * q[0] - 5 * q[1] + 4 * q[2] - q[3]) * u * u + (3 * q[1] - q[0] - 3 * q[2] + q[3]) * u ** 3) for u in np.linspace(0, 1, 10, endpoint=False)]
    dm = mat('route', '#ff4a3a', .4, emit=1.2); dots = [ball((.016, .010, .016), (v.x, -.012, v.y), dm, seg=12) for v in P]; pins = []; pc = [mat('pin%d' % i, c, .25, coat=.8) for i, c in enumerate(('#ffd21f', '#ff4a3a', '#3fb54a', '#2f7fe0'))]; spots = [(224.6, 57.4), (219, 60), (222, 58.9), (206.5, 57.6), (213, 59.6), (197, 54.9), (229, 54.2), (186, 52.6), (235.3, 48), (173, 53), (199.5, 55.3), (225.7, 56.2)]
    for i, s in enumerate(spots): x, z = XY(*s); g = empty((x, 0, z)); cyl(.005, .09, (0, -.045, 0), mat('needle', '#d8dde2', .2, 1), parent=g, rot=(pi / 2, 0, 0)); ball(.030, (0, -.10, 0), pc[i % 4], g, seg=20); pins.append((g, .25 + .17 * i))
    S0 = XY(178, 45); dk = rduck()[0]; dk.scale = (.62,) * 3; text('SPILL', .07, (S0[0], -.02, S0[1] - .11), mat('tx', '#ffffff', .5, emit=.5)); text('ALASKA', .065, (*(XY(207, 64)[0], -.02), XY(207, 64)[1]), mat('tk', '#6b4a24', .6)); Q = [doc(0), doc(1)]
    for i, p_ in enumerate(Q): p_['root'].location = ((-.56, .62)[i], -1.25, -.74); p_['root'].rotation_euler.z = (-.15, .2)[i]
    cam = Cam(31)
    def f(t, D):
        k = ease((t - .9) / 3.0); n = k * len(P)
        for i, o in enumerate(dots): a = max(0, min(1, n - i)); o.scale = (max(.001, a * (1 + .35 * math.sin(t * 7 - i * .35))),) * 3
        i = min(len(P) - 1, int(n)); v, v2 = P[i], P[min(len(P) - 1, i + 2)]; dk.location = (v.x, -.07, v.y - .03); dk.rotation_euler = (0, .15 * math.sin(t * 8), .9 * (1 if v2.x > v.x + .002 else -1))
        for g, a in pins: q = ease((t - a) / .14); g.location.y = -.5 * (1 - q); g.scale = (max(.001, q),) * 3
        for j, p_ in enumerate(Q): p_['head'].rotation_euler = (.10, 0, (-.15, .15)[j] + .22 * math.sin(t * 1.3 + j * 2)); arm(p_, (0, 1)[j], lerp(.2, 2.0, ease((t - (.4, 1.8)[j]) / .35)), .1, .2)
        e = ease(t / D); cam.put(lerp((.38, -2.75, 1.45), (.10, -3.45, 1.42), e), lerp((.38, 0, 1.55), (.10, 0, 1.45), e), None, .006, t)
    return f

def s_white():
    """Sun after sun, the yellow washes out."""
    sky(*DAY, 1.0); S = sun((.8, 0, .5), 5.5, '#fff1d6', .01); W = Water(.35, .11, col='#1e9fd0', deep='#0c5a96'); m = mat('rubber', '#ffc81e', .28, coat=.5, sss=.25); D_ = [rduck(m=m)[0]]; D_ += [inst(D_[0], (0, 0, 0)) for _ in range(4)]; X = [(0, 0, .25), (-.52, .85, .6), (.58, 1.15, -.4), (-.15, 1.9, .1), (.95, 2.4, .5)]; p = m.node_tree.nodes['Principled BSDF'].inputs['Base Color']; A, B = rgb('#ffc81e'), rgb('#fbf6ea'); area((-.6, -1.5, 1.1), (0, 0, .1), .8, 9, '#ffffff'); cam = Cam(36, 8)
    def f(t, D):
        W.put(t, .15); k = ease((t - .35) / 1.7); p.default_value = tuple(a + (b - a) * k for a, b in zip(A, B)); w = ease((t - .2) / .2) * (1 - ease((t - 2.0) / .3)); a = 2 * pi * 1.6 * (t - .2); S.rotation_euler = (.75, 0, .5 + 1.15 * math.sin(a) * w); S.data.energy = 5.5 - 1.6 * w * (1 - math.cos(a)) * .5
        for i, (o, (x, y, r)) in enumerate(zip(D_, X)): W.float(o, x, y, r + .18 * math.sin(t * 1.4 + i * 2), .012, 1.3)
        e = ease(t / D); cam.put(lerp((.15, -.95, .22), (-.05, -1.25, .34), e), lerp((0, 0, .12), (0, .2, .13), e), (0, -.08, .15), .004, t)
    return f
def floe(r, seed, m):
    R = random.Random(seed); n = 11; pr = [(r * R.uniform(.75, 1.1) * math.cos(2 * pi * i / n), r * R.uniform(.75, 1.1) * .8 * math.sin(2 * pi * i / n)) for i in range(n)]; me = bpy.data.meshes.new('floe'); z1, z0 = .16, -.5; vs = [(x, y, z1 + R.uniform(-.02, .02)) for x, y in pr] + [(x * .88, y * .88, z0) for x, y in pr] + [(0, 0, z1 + .05)]; fs = [(i, (i + 1) % n, 2 * n) for i in range(n)] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]; me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new('floe', me); bpy.context.collection.objects.link(o); b = o.modifiers.new('b', 'BEVEL'); b.width = .05; b.segments = 3; return o
def s_ice():
    """Faded ducks ride a floe past icebergs. A seal has questions."""
    sky('#2a4f9a', '#8fb4e4', '#ffd9c0', 1.0); sun((1.15, 0, .9), 4.4, '#ffdcb8', .015); W = Water(.9, .05, col='#2f8fa8', deep='#0c4a66'); I = mat('ice', '#eaf6ff', .35, coat=.3, sss=.3, bump=.3, bump_scale=3); R = random.Random(8); F = floe(1.25, 2, I); m = mat('rubberw', '#fbf3df', .28, coat=.5, sss=.25); D_ = [rduck(m=m)[0]]; D_ += [inst(D_[0], (0, 0, 0)) for _ in range(3)]; X = [(-.05, -.42, .2), (-.45, .0, .5), (.38, .05, -.35), (-.05, .38, .05)]; O = [(floe(R.uniform(.5, 2.0), i + 3, I), R.uniform(-7, 7), R.uniform(2.4, 16)) for i in range(20)]
    for i in range(7):
        h = R.uniform(5, 13); b = blob([((R.uniform(-.4, .4) * h, R.uniform(-.2, .2) * h, h * R.uniform(0, .25)), (h * R.uniform(.25, .5), h * .3, h * R.uniform(.3, .6))) for _ in range(5)], h * .07, 1, 'berg'); d = b.modifiers.new('d', 'DISPLACE'); tx = bpy.data.textures.new('bt', 'VORONOI'); tx.noise_scale = h * .22; d.texture = tx; d.strength = h * .16; b.data.materials.append(I); b.location = (-34 + i * 11 + R.uniform(-3, 3), R.uniform(36, 62), -1); [setattr(q, 'use_smooth', False) for q in b.data.polygons]
    s = empty(name='seal'); g = mat('seal', '#7f8c9c', .3, coat=.7, vary=.12, bump_scale=14); b = blob([((0, 0, .12), (.17, .17, .18)), ((0, -.13, .07), (.085, .08, .06)), ((0, .05, -.15), (.20, .20, .25))], .012, 5, 'seal'); b.data.materials.append(g); b.parent = s; ball((.026, .018, .018), (0, -.215, .095), mat('snose', '#141518', .2, coat=1), s); [(ball((.030, .022, .036), (q * .072, -.135, .165), mat('seye', '#0a0a0c', .05, coat=1), s), ball(.007, (q * .070 + .006, -.157, .180), mat('sspk', '#ffffff', .2, emit=2), s, seg=8)) for q in (1, -1)]; [tube([(q * .05, -.20, .06), (q * .14, -.20, .045 + .02 * j)], .002, mat('wsk', '#ffffff', .4), s) for q in (1, -1) for j in (-1, 0, 1)]; sp = splashes(24, 3, lo=.006, hi=.02); cam = Cam(31, 11)
    def f(t, D):
        W.put(t, .25); fx = lerp(.10, -.06, t / D); z = W.z(0, 0); F.location = (fx, 0, z - .03); F.rotation_euler = (.03 * math.sin(t * 1.5), .03 * math.sin(t * 1.2), .05 * math.sin(t * .5))
        for i, (o, (x, y, r)) in enumerate(zip(D_, X)): o.location = (fx + x, y, z + .15); o.rotation_euler = (.03 * math.sin(t * 1.5), .05 * math.sin(t * 2.6 + i), r + .1 * math.sin(t * 1.1 + i))
        for o, x, y in O: o.location = (x - .12 * t, y, W.z(x, y) - .05)
        u = ease((t - 1.0) / .35); s.location = (.27, -1.42, -.55 + .60 * u + .02 * math.sin(t * 3)); s.rotation_euler = (0, 0, lerp(.1, 2.9, ease((t - 1.9) / .4))); splash(sp, t - 1.05, .27, -1.42, 0, .35, .2, .5); e = ease(t / D); cam.put(lerp((.3, -2.3, .55), (.12, -2.75, .85), e), lerp((0, .4, .42), (.03, .8, .58), e), (0, -.3, .2), .006, t)
    return f
def s_top():
    """The theory, drawn as a question: a dotted route over the top of the world."""
    sky('#0a1a40', '#1c3f86', '#3f7fc8', .55); R_ = 2.0; g, o = globe(R_, .35, .5, 0, ocean='#1f78d0'); sun((.6, .1, .2), 4.4, '#fff0d6', .012); K = [(178, 46), (-172, 58), (-169, 66), (-175, 74), (170, 82), (60, 87), (5, 82), (-8, 74), (-22, 66), (-35, 57), (-45, 47)]; Q = []; dm = mat('route', '#ffd21f', .4, emit=2.5)
    for a, b in zip(K, K[1:]): A, B = geo(*a), geo(*b); n = max(2, int(A.angle(B) / .045)); Q += [A.slerp(B, i / n) for i in range(n)]
    dots = [ball(.026, q * R_ * 1.012, dm, g, seg=12) for q in Q[::1]]; lab = mat('lab', '#ffffff', .4, emit=1.2); cam = Cam(33); duck_ = rduck(m=mat('rubberw', '#fff6e0', .28, coat=.5, sss=.25))[0]; duck_.parent = g; duck_.scale = (1.15,) * 3; qm = [nosh(text('?', .34, (0, 0, 0), lab, (0, 0, 0), None, .02)) for _ in range(2)]; lat0 = 62
    def f(t, D):
        k = ease((t - .15) / 2.1); n = k * len(Q); g.rotation_euler = (math.radians(90 - 42), 0, 0); S = Matrix.Rotation(math.radians(lerp(95, 125, t / D)), 4, 'Z'); g.rotation_mode = 'QUATERNION'; g.rotation_quaternion = (Matrix.Rotation(math.radians(54), 4, 'X') @ S).to_quaternion()
        for i, d in enumerate(dots): a = max(0, min(1, n - i)); d.scale = (max(.001, a * (1 + .3 * math.sin(t * 8 - i * .5))),) * 3
        i = min(len(Q) - 2, int(n)); v = Q[i]; fw = (Q[i + 1] - v).normalized(); z = v; x = (-fw).cross(z).normalized() * -1; y = z.cross(x); duck_.rotation_mode = 'QUATERNION'; M = Matrix((x, -fw.cross(Vector((0, 0, 0))) if False else y, z)).transposed(); duck_.rotation_quaternion = M.to_quaternion(); duck_.location = v * R_ * (1.02 + .012 * abs(math.sin(t * 9)))
        cam.put(lerp((0, -6.2, .9), (0, -5.6, .6), ease(t / D)), (0, 0, .15), None, .005, t); c = bpy.context.scene.camera
        for j, q in enumerate(qm): a = ease((t - .5 - .5 * j) / .2); q.location = ((-.82, .84)[j], -2.2, (1.22, 1.05)[j] + .03 * math.sin(t * 4 + j)); q.rotation_euler = (pi / 2, .15 * math.sin(t * 3 + j), 0); q.scale = (max(.001, a * (1 + .2 * math.sin(pi * a))),) * 3
    return f
def s_lost():
    """One white duck in a golden sea."""
    sky('#3f6ab8', '#ffb070', '#ffe2a8', 1.1); sun((1.30, 0, pi - .05), 4.2, '#ffc070', .02); sun((.8, 0, .4), 1.5, '#ffe4c8', .1); W = Water(.5, .12, col='#3f86a8', deep='#123f66'); d = rduck(m=mat('rubberw', '#fff4dc', .28, coat=.5, sss=.35))[0]; ball(15, (-14, 420, 34), mat('sb', '#ffdc90', .5, emit=10)); m = cloud_mat(); [setattr(cloud((x, 300, z), s, m, i), 'visible_shadow', False) for i, (x, z, s) in enumerate(((-70, 62, 26), (62, 84, 30), (20, 120, 22)))]; area((-.9, -1.8, 1.0), (0, 0, .1), .9, 9, '#ffe8cc'); cam = Cam(31)
    def f(t, D): W.put(t * .8, .15); W.float(d, 0, 0, -.35 + .5 * ease((t - 1.5) / 1.2), .012, 1.4); e = ease(t / D); cam.put(lerp((.12, -1.05, .24), (.0, -2.3, .55), e), lerp((.0, 0, .17), (0, 2, .62), e), None, .006, t)
    return f
def s_cta():
    """Home at last: a bathtub. And a pair of binoculars rises behind the rim."""
    sky('#dff0fa', '#eef7fb', '#ffffff', .75); area((-1.6, -2.2, 2.6), (0, .2, .6), 1.6, 85, '#fff6e6'); area((1.8, -1, 1.6), (0, .5, .6), 1.0, 22, '#d8ecff'); ck = checker('tiles', '#8fd6d0', '#f4fbfa', 4, .12, .8); box((6, .1, 4), (0, 2.3, 1.6), ck); box((6, 6, .1), (0, 0, -.05), mat('bfl', '#f4ead8', .4)); E = mat('enamel', '#ffffff', .12, coat=1)
    t_ = lathe([(0, .10), (.62, .10), (.80, .22), (.92, .55), (.955, .60), (1.0, .615), (1.015, .60), (1.0, .575), (.97, .55), (.86, .16), (.66, .02), (0, .02)], E, seg=96); t_.scale = (1.15, .62, 1.05); wt = lathe([(0, .50), (.925, .50)], mat('bwat', '#6fd0e8', .04, coat=1), seg=64); wt.scale = (1.14, .61, 1.05); R = random.Random(3); fm = mat('bubble', '#ffffff', .25, coat=1, sss=.4); pr = [Copies(ball(1, (0, 0, 0), fm, seg=18))]
    for i in range(330): a = R.uniform(0, 2 * pi); q = R.uniform(.62, .96) if i % 4 else R.uniform(.3, .96); x, y = 1.03 * q * math.cos(a), .55 * q * math.sin(a); r = R.uniform(.018, .06); pr[0].add((x, y, .53 + R.uniform(0, .05) * (1 + 1.5 * (q > .8))), 0, r) if math.hypot(x, y + .08) > .30 else None
    T = toys(); X = [(.0, -.10, .15), (-.52, .05, .5), (.50, .08, -.5), (.40, -.25, -.2)]; p = doc(0); bino(p); holdup(p); q = doc(1); bino(q); holdup(q); ch = mat('tap', '#e8c060', .12, 1); cam = Cam(33, 8)
    def f(t, D):
        for i, (o, (x, y, r)) in enumerate(zip(T, X)): o.location = (x + .03 * math.sin(t * .9 + i), y, .525 + .008 * math.sin(t * 2.4 + i)); o.rotation_euler = (.04 * math.sin(t * 2.2 + i), .05 * math.sin(t * 1.9 + i), r + .2 * math.sin(t * .8 + i) + (.5 * ease((t - 2.3) / .4) * (i == 0))); o.scale = (1.05 if i == 0 else .85,) * 3
        for j, (s, x) in enumerate(((p, -.34), (q, .36))): k = ease((t - 1.35 - .25 * j) / .30); s['root'].location = (x, 1.05, -1.30 + .58 * k * (1 + .06 * math.sin(pi * k))); s['root'].rotation_euler.z = pi + (-.12, .12)[j]; s['head'].rotation_euler = (-.22, .14 * math.sin(t * 3 + j * 2) * k, (.12, -.12)[j] * math.sin(t * 2.4)); s['body'].rotation_euler.x = -.12
        e = ease(t / D); cam.put(lerp((.15, -1.75, 1.02), (.0, -2.15, 1.18), e), lerp((0, 0, .66), (0, .2, .84), e), (0, -.1, .6), .005, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
