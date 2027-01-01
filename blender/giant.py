"""Episode: the kitten that doubled every night. The kitten always keeps its size (1.25 units sitting); everything else is built in
metres inside a group that is scaled around it. Usage: python giant.py SHOT OUT_DIR [first] [last] [step] [--draft]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
kit.CREAM, kit.ORANGE, kit.DARK = (.95, .95, .96), (.30, .335, .39), (.085, .10, .13)
from kit2 import *
from kit2 import _ss, _mix
FPS = 24
SHOTS = {'tanks': 2.1, 'walk': 3.3, 'hand': 2.8, 'milk': 4.1, 'n3': 2.2, 'n8': 4.0, 'n13': 2.2, 'barn': 1.5, 'burst': 2.5, 'whale': 3.1, 'aim': 2.6, 'bowl': 2.3, 'bend': 2.0, 'pick': 4.5, 'cuddle': 3.3, 'small': 3.6, 'outro': 4.9}
FAST = {'burst'}
DAY = ('#1f6fd6', '#6fb3f0', '#dcefff')
TALL = 1.25
class World:
    """Everything except the kitten, in metres. h = the kitten's real height."""
    def __init__(s, h): s.g = empty(name='world'); s.set(h)
    def set(s, h): s.k = TALL / h; s.g.scale = (s.k,) * 3
    def add(s, *obs):
        for o in obs: o.parent = s.g
        return obs[0]
    def cam(s, c, loc, at, focus=None, *a): c.put(Vector(loc) * s.k, Vector(at) * s.k, None if focus is None else Vector(focus) * s.k, *a)

def kitten(stand=False, density=1.0):
    k = (runner if stand else cat)(26, density); lm = mat('glid', '#4a515c', .8)
    for l in k['lids']: l.data.materials[0] = lm
    for m in bpy.data.materials:
        if m.name.startswith('iris'): pass
    return k
def zoe(face='happy', **kw): return person('#f6cfae', '#b8431c', dress='#2f9e8f', face=face, long_hair='curly', scale=.93, **kw)
def bowl(parent=None, milk=True):
    b = empty(parent=parent, name='bowl'); lathe([(0, 0), (.055, 0), (.085, .05), (.095, .06), (.085, .055), (.05, .012), (0, .012)], mat('bowl', '#ff7f6e', .25, coat=.6), parent=b)
    if milk: cyl(.08, .004, (0, 0, .047), mat('milk', '#ffffff', .15), parent=b)
    return b
def field(R=420, col='#62a83a', flat=60, hill=14, seed=2, trees=60, tr=(70, 260), ang=None):
    f = lambda r, a: hill * _ss(flat, R, r) * (.55 + .7 * noise.noise(Vector((math.cos(a) * 2, math.sin(a) * 2, r * .008 + seed)))) - .0; o = disc(f, .01, R, mat('field', col, .95, bump=.9, bump_scale=3, vary=.35), 60, 140, 1.8); R_ = random.Random(seed); T = []
    for _ in range(trees):
        a = R_.uniform(0, 2 * pi) if not ang else R_.uniform(*ang); r = R_.uniform(*tr); T.append((r * math.cos(a), r * math.sin(a), f(r, a) - .2))
    return o, forest(T, 8, seed=seed), f
def light(): sky(*DAY, .95); sun((.78, 0, .6), 4.6, '#fff0d0', .012)

def tank(parent=None):
    """Toy-like army tank, 6 m long, gun towards -Y... root, turret (turn z), gun (raise x)."""
    g = empty(parent=parent, name='tank'); A = mat('army', '#6f7d3c', .6, .1, bump=.3, bump_scale=3, vary=.15); D = mat('track', '#2c2e2a', .8, .2); L = mat('armyl', '#8a9850', .6, .1)
    box((2.1, 5.4, .8), (0, 0, 1.0), A, parent=g, bevel=.2); box((3.3, 5.0, .22), (0, .1, 1.35), L, parent=g, bevel=.08); box((2.0, 1.2, .5), (0, -2.5, 1.0), L, rot=(.5, 0, 0), parent=g, bevel=.1)
    for s in (1, -1):
        box((.62, 5.6, .95), (s * 1.35, 0, .55), D, parent=g, bevel=.4); [cyl(.34, .1, (s * 1.68, y, .5), L, parent=g, rot=(0, pi / 2, 0)) for y in (-2, -1, 0, 1, 2)]
    t = empty((0, .2, 1.5), g, 'turret'); blob_ = lathe([(0, .85), (.7, .82), (1.15, .55), (1.3, .1), (1.3, 0), (0, 0)], A, parent=t); blob_.scale = (1, 1.15, 1); cyl(.42, .16, (.35, .35, .88), L, parent=t); q = empty((0, -1.1, .42), t, 'gun'); cyl(.13, 3.2, (0, -1.7, 0), A, parent=q, rot=(pi / 2, 0, 0)); cyl(.19, .45, (0, -3.2, 0), D, parent=q, rot=(pi / 2, 0, 0)); cyl(.3, .5, (0, -.1, 0), L, parent=q, rot=(pi / 2, 0, 0))
    ball((.12, .12, .12), (-.5, -.6, .78), mat('lampy', '#fff2c0', .2, emit=3), t); return g, t, q

def tanks(W, n=40, r0=17, arc=2.5, mid=-pi / 2, gun=.5, rows=3):
    """An arc of tanks around the kitten, all pointing at it."""
    T = tank(); T[2].rotation_euler.x = -gun; P = Copies(T[0]); out = []
    per = -(-n // rows); i = 0
    for j in range(rows):
        for q in range(per):
            if i >= n: break
            r = r0 + j * 8.5; a = mid + arc * ((q + .5) / per - .5) + (.5 * arc / per if j % 2 else 0)
            if abs(a - mid) < 2.1 / r: a += .2 * (1 if a >= mid else -1)
            out.append(W.add(P.add((r * math.cos(a), r * math.sin(a), 0), a - pi / 2))); i += 1
    return T, out

def elephant(parent=None):
    """About 3 m tall, facing -Y."""
    g = empty(parent=parent, name='ele'); M = mat('ele', '#8d8f98', .85, bump=.8, bump_scale=5, vary=.15); b = blob([((0, .1, 1.9), (.85, 1.35, .88)), ((0, -1.45, 2.35), (.58, .55, .62)), ((0, -1.15, 2.1), (.5, .5, .5))] + [((s * .48, y, .75), (.27, .29, .8)) for s in (1, -1) for y in (-.75, .95)] + [((0, -1.98 - .05 * i, 2.05 - .27 * i), (.2 - .018 * i, .2 - .018 * i, .25)) for i in range(6)], .06, 6, 'ele'); b.data.materials.append(M); b.parent = g; E = []
    for s in (1, -1):
        p = empty((s * .42, -1.35, 2.5), g, 'eear'); e = ball((.5, .06, .58), (s * .42, .05, -.12), M, p); E.append(p); tube([(s * .24, -1.85, 1.95), (s * .28, -2.25, 1.75), (s * .27, -2.5, 1.9)], .06, mat('tusk', '#fff6e0', .3), g, [1, .8, .3]); ball(.06, (s * .42, -1.86, 2.5), mat('eeye', '#101010', .1), g)
    tube([(0, 1.4, 2.2), (0, 1.55, 1.7), (.05, 1.5, 1.2)], .05, M, g); return g, E

def whale(parent=None):
    """25 m blue whale along Y, head towards -Y, belly near z=0."""
    g = empty(parent=parent, name='whale'); B = mat('whale', '#3f78a8', .35, bump=.4, bump_scale=1, vary=.2, coat=.4); W_ = mat('belly', '#cfe0ea', .5); b = blob([((0, -6.5, 2.3), (2.0, 6.0, 2.0)), ((0, -1, 2.4), (2.2, 7.5, 2.2)), ((0, 6, 2.7), (1.25, 6.5, 1.3)), ((0, 11, 3.2), (.6, 3, .6))], .3, 6, 'wh'); b.data.materials.append(B); b.parent = g; c = blob([((0, -6.8, 1.75), (1.85, 5.6, 1.6)), ((0, -1.5, 1.75), (1.9, 5, 1.65))], .3, 5, 'bel'); c.data.materials.append(W_); c.parent = g
    for s in (1, -1): ball((2.2, .8, .16), (s * 1.9, 13.6, 3.5), B, g, rot=(0, 0, s * -.45)); ball((1.7, .6, .14), (s * 2.9, -3.2, 1.3), B, g, rot=(.1, s * .45, s * .5)); ball(.17, (s * 1.92, -8.1, 2.1), mat('weye', '#0c0c0c', .1), g)
    return g

def seesaw(W, L=12, h=1.6):
    """Plank on a red wedge. Returns the plank pivot (tilt y)."""
    p = empty((0, 0, h), None, 'see'); W.add(p); box((L * 2, 3.4, .35), (0, 0, .17), mat('plankw', '#e2b36b', .6, bump=.5, bump_scale=3, vary=.15), parent=p, bevel=.08); w = cyl(h * .95, 3.0, (0, 0, h * .42), mat('wedge', '#e23b2e', .4, coat=.4), parent=None, rot=(pi / 2, 0, 0)); W.add(w); return p

def barnm(W, loc=(0, 0, 0), parts=False):
    """Red barn, 6.4 wide x 8 deep, ridge 6 m, open door towards -Y. parts: a list of planks that can fly."""
    R = mat('barn', '#b8322b', .75, bump=.5, bump_scale=4, vary=.2); T = mat('barnt', '#fbf4e6', .7); F = mat('barnr', '#5b4a44', .8, bump=.5, bump_scale=3, vary=.2); g = empty(loc, None, 'barn'); W.add(g); P = []
    for i in range(16):
        x = -3.0 + i * .4; top = 6.1 - abs(x) * .78
        if abs(x) > 1.75: P.append(box((.38, .14, top), (x, -4, top / 2), R, parent=g, bevel=.02))
        else: P.append(box((.38, .14, top - 3.5), (x, -4, 3.5 + (top - 3.5) / 2), R, parent=g, bevel=.02))
        P.append(box((.38, .14, top), (x, 4, top / 2), R, parent=g, bevel=.02))
    for s in (1, -1):
        for i in range(10): P.append(box((.14, .78, 3.7), (s * 3.15, -3.6 + i * .8, 1.85), R, parent=g, bevel=.02)); P.append(box((4.6, .84, .14), (s * 1.75, -3.75 + i * .84, 4.95), F, rot=(0, s * .66, 0), parent=g, bevel=.02))
        P.append(box((.2, .2, 3.6), (s * 1.95, -4.1, 1.8), T, parent=g, bevel=.02)); P.append(box((4.6, .2, .24), (s * 1.75, -4.15, 4.8), T, rot=(0, s * .66, 0), parent=g, bevel=.02))
    P.append(box((4.1, .2, .22), (0, -4.1, 3.55), T, parent=g, bevel=.02)); return g, P

# ---------- shots ----------
def s_tanks():
    light(); W = World(7.6); k = kitten(); k['root'].rotation_euler.z = 0; W.add(*(lambda f: [f[0], *f[1]])(field(trees=70, tr=(60, 230), ang=(.1, pi - .1)))); tanks(W, 40, 17, 2.5); cam = Cam(33)
    def f(t, D):
        k['head'].rotation_euler = (.12, .16 * math.sin(t * 1.5), .5 * math.sin(t * 1.3 - .6)); k['tail'].rotation_euler.z = .25 * math.sin(t * 2.5); blink(k, t, [1.5]); e = ease(t / D); W.cam(cam, lerp((8, -50, 7), (3, -43, 9), e), lerp((0, -8, 3.2), (0, -8, 3.4), e), None, .1, t)
    return f

def s_walk():
    light(); W = World(7.6); k = kitten(); W.add(*(lambda f: [f[0], *f[1]])(field(trees=60, tr=(60, 230), ang=(.1, pi - .1)))); tanks(W, 40, 17, 2.5); z = zoe(); W.add(z['root']); b = bowl(z['root']); b.location = (0, .33, .70); b.scale = (1.3,) * 3; cam = Cam(25)
    [setattr(a, 'rotation_euler', (1.15, 0, s * .5)) for a, s in zip(z['arms'], (1, -1))]
    def f(t, D):
        y = -27 + 2.1 * t; zz = run(z, t, 3.6, .5); [setattr(a, 'rotation_euler', (1.1, 0, s * .45)) for a, s in zip(z['arms'], (1, -1))]; z['root'].location = (0, y, zz * .5); z['head'].rotation_euler.x = .18
        e = ease(t / D); k['head'].rotation_euler = (.42 * e, 0, .1 * math.sin(t)); k['tail'].rotation_euler.z = .25 * math.sin(t * 2.5); blink(k, t, [1.0]); W.cam(cam, lerp((.9, y - 2.3, 1.0), (.3, y - 3.0, .75), e), lerp((0, 0, 3.3), (0, 0, 3.7), e), None, .05, t)
    return f

def kitchen(W):
    """Open room: two walls, wooden floor, window, cupboards, table legs."""
    g = W.add(empty(name='kitchen')); box((8, 8, .1), (0, 0, -.05), mat('floor', '#c98d55', .45, bump=.3, bump_scale=3, vary=.2, coat=.3), parent=g); [box((.012, 8, .012), (x * .22 - 4, 0, .0), mat('gap', '#7a4f2a', .8), parent=g) for x in range(37)]; wl = mat('wall', '#ffe3a8', .9); box((8, .1, 3), (0, 2.2, 1.5), wl, parent=g); box((8, .06, .16), (0, 2.13, .08), mat('skirt', '#ffffff', .5), parent=g)
    c = mat('cup', '#5fa8b8', .5); [box((.88, .6, .85), (x, 1.85, .45), c, parent=g, bevel=.03) for x in (-2.7, -1.8, -.9, .9, 1.8, 2.7)]; [ball(.03, (x, 1.53, .65), mat('knob', '#f3d27a', .25, .8), g) for x in (-2.7, -1.8, -.9, .9, 1.8, 2.7)]; box((2.9, .7, .07), (-1.8, 1.85, .9), mat('ctop', '#fff8ec', .3), parent=g, bevel=.01); box((2.9, .7, .07), (1.8, 1.85, .9), mat('ctop2', '#fff8ec', .3), parent=g, bevel=.01); box((.9, .65, .9), (0, 1.85, .45), mat('oven', '#f4f4f2', .3), parent=g, bevel=.04); box((.62, .05, .4), (0, 1.52, .42), mat('ovw', '#1a1f24', .1, coat=1), parent=g, bevel=.02)
    box((1.5, .05, 1.1), (1.2, 2.16, 1.8), mat('frame', '#ffffff', .5), parent=g, bevel=.02); box((1.34, .05, .94), (1.2, 2.14, 1.8), mat('win', '#a8dcff', .2, emit=1.3), parent=g); box((.05, .06, .94), (1.2, 2.12, 1.8), mat('frame2', '#ffffff', .5), parent=g); [box((.34, .08, 1.2), (1.2 + s * .8, 2.08, 1.82), mat('curt', '#e8604c', .9, sheen=.6), parent=g, bevel=.03) for s in (1, -1)]
    for i, x in enumerate((-2.6, -2.2, -1.8, -1.3)): cyl(.09, .2 + .05 * (i % 2), (x, 1.9, 1.05), mat('jar%d' % i, ('#e8a23a', '#d85a4a', '#4f8f5a', '#fff4dc')[i], .35, coat=.5), parent=g)
    pl = W.add(empty((-3.1, 1.2, 0), None, 'plant')); return g
def indoor(): sky('#cfe6ff', '#e6f2ff', '#fff4e2', .75); sun((.72, .0, .75), 3.6, '#ffe6bf', .03)

def s_hand():
    indoor(); W = World(.15); kitchen(W).location.z = -.72; k = kitten(); z = zoe(); W.add(z['root']); z['root'].location = (0, .27, -.70); z['root'].rotation_euler.z = pi; [setattr(a, 'rotation_euler', (1.42, 0, s * .42)) for a, s in zip(z['arms'], (1, -1))]
    sk = mat('skin', '#f6cfae', .5, sss=.25); [W.add(ball((.052, .06, .022), (s * .04, .0, -.012), sk, rot=(0, s * -.35, 0))) for s in (1, -1)]; cam = Cam(40, 9); k['root'].location.z = .02
    def f(t, D):
        k['head'].rotation_euler = (-.1 + .05 * math.sin(t * 2), .18 * math.sin(t * 1.7), .25 * math.sin(t * 1.2)); k['tail'].rotation_euler.z = .3 * math.sin(t * 3); blink(k, t, [.8, 2.1]); z['head'].rotation_euler = (-.42, .08 * math.sin(t * 1.5), 0)
        e = ease(t / D); W.cam(cam, lerp((.16, -.66, .16), (.07, -.95, .2), e), lerp((0, .1, .12), (0, .1, .19), e), (0, -.03, .1), .004, t)
    return f

def s_milk():
    indoor(); W = World(.15); kitchen(W); k = kitten(); z = zoe(); W.add(z['root']); z['root'].location = (.37, .30, -.38); z['root'].rotation_euler.z = pi - .7; [setattr(l, 'rotation_euler', (1.5, 0, 0)) for l in z['legs']]; b = bowl(); W.add(b); b.location = (-.01, -.118, 0); b.scale = (.85, .85, .6); cam = Cam(32, 9); s0 = .15
    def f(t, D):
        n = sum(.35 * 0 + ease((t - a) / .16) for a in (2.45, 2.95, 3.45)); h = s0 * 2 ** (n / 3); ov = sum(.07 * math.exp(-(t - a - .1) * 8) * math.sin((t - a) * 26) for a in (2.45, 2.95, 3.45) if t > a); W.set(h); k['root'].scale = (1 - ov, 1 - ov, 1 + ov * 1.6)
        d = ease(t / .4) * (1 - ease((t - 1.9) / .4)); k['head'].rotation_euler = (.75 * d + .06 * d * math.sin(t * 15), 0, .25 * (1 - d) * math.sin(t * 2)); k['head'].location = (0, -.06 - .14 * d, .93 - .27 * d); k['tail'].rotation_euler.z = .3 * math.sin(t * 3); blink(k, t, [2.2, 3.7]); z['head'].rotation_euler = (-.25, 0, .25); w = ease((t - 2.45) / .3); [setattr(a, 'rotation_euler', (.9 * (1 - w), -s * 2.2 * w, 0)) for a, s in zip(z['arms'], (1, -1))]
        e = ease(t / D); W.cam(cam, lerp((-.10, -.95, .34), (-.06, -1.25, .46), e), lerp((.13, .1, .20), (.13, .1, .27), e), (0, -.05, .1), .005, t)
    return f

def yard(W, trees=50, hs=True):
    f = field(200, '#66ad3c', 40, 9, 4, trees, (30, 130)); W.add(f[0], *f[1]); g = W.add(empty((-9, 16, 0), None, 'hs'))
    if hs: house((0, 0, 0), '#fff1c9', '#3f7f95', g, seed=3, rot=.25)
    wh = mat('fence', '#ffffff', .6)
    for i in range(26): x = -16 + i * 1.3; W.add(box((.12, .07, .95), (x, 9, .47), wh, bevel=.02))
    for z in (.35, .72): W.add(box((34, .05, .1), (0, 9, z), wh))
    return g

def s_n3():
    light(); W = World(.30); yard(W, 30); k = kitten(); k['root'].location.x = .36; k['root'].rotation_euler.z = -.12; d = dog(); d['root'].location = (-.36, .05, 0); d['root'].rotation_euler.z = .15; cam = Cam(38, 8); gr = mat('bl', '#5aa032', .8)
    def f(t, D):
        u = ease((t - .55) / .3) - ease((t - 1.55) / .3); d['head'].rotation_euler = (0, .12 * math.sin(t * 2), .15 + .8 * u); k['head'].rotation_euler = (0, .1 * math.sin(t * 2.2), -.1 - .75 * ease((t - .9) / .3)); [setattr(e, 'rotation_euler', (0, s * -.12 * math.sin(t * 9) * u, 0)) for e, s in zip(d['ears'], (1, -1))]; d['tail'].rotation_euler.z = .5 * math.sin(t * 14); k['tail'].rotation_euler.z = .2 * math.sin(t * 3); blink(d, t, [.4, 1.7]); blink(k, t, [1.9]); e = ease(t / D); cam.put(lerp((.15, -3.2, .75), (.05, -2.9, .85), e), (0, 0, .68), (0, -.2, .9), .02, t)
    return f

def s_n8():
    """Night eight: a 500-pound lap cat."""
    light(); W = World(.95); yard(W); k = kitten(); k['root'].location = (0, 0, 0); S = mat('sofa', '#e0664f', .85, bump=.4, bump_scale=20, sheen=.6); g = W.add(empty(name='chair')); box((1.25, .9, .42), (0, .5, -.30), S, parent=g, bevel=.09); box((1.25, .3, 1.15), (0, .98, .22), S, parent=g, bevel=.12); [box((.24, .95, .72), (s * .68, .5, -.15), S, parent=g, bevel=.1) for s in (1, -1)]; [cyl(.04, .2, (s * .55, y, -.58), mat('leg', '#6b4526', .5), parent=g) for s in (1, -1) for y in (.15, .9)]
    G = .68; [setattr(o, 'location', (o.location.x, o.location.y, o.location.z - G)) for o in W.g.children if o is not g]
    z = zoe('wow'); W.add(z['root']); z['root'].location = (.34, .55, -.42); z['root'].rotation_euler.z = pi; [setattr(l, 'rotation_euler', (1.5, 0, s * .2)) for l, s in zip(z['legs'], (1, -1))]; cam = Cam(33, 8)
    def f(t, D):
        k['head'].rotation_euler = (.08 + .03 * math.sin(t * 3), .1 * math.sin(t * 1.4), .18 * math.sin(t * 1.1)); k['tail'].rotation_euler.z = .25 * math.sin(t * 2.4); c = ease((t - 1.6) / .5) * 1.0
        for l in k['lids']: l.rotation_euler.x = LID + (2.3 - LID) * c
        k['root'].scale.z = 1 + .012 * math.sin(t * 5); z['head'].rotation_euler = (-.05, .25 + .06 * math.sin(t * 2.5), .15 * math.sin(t * 1.7)); z['arms'][0].rotation_euler = (0, -1.5 - .25 * math.sin(t * 5), 0); z['arms'][1].rotation_euler = (.9, 1.0, 0); z['root'].location.x = .36 + .05 * ease((t - 1) / 1); e = ease(t / D); W.cam(cam, lerp((.25, -2.6, .55), (.35, -3.3, .75), e), lerp((.1, .3, .40), (.1, .3, .25), e), (0, -.1, .6), .01, t)
    return f

def s_n13():
    light(); W = World(3.0); yard(W); k = kitten(); p = seesaw(W, 4.9, 1.35); e_, E = elephant(); e_.parent = p; e_.location = (3.3, 0, .35); e_.rotation_euler.z = -.45; z = zoe('wow'); W.add(z['root']); z['root'].location = (.3, -2.6, 0); z['root'].rotation_euler.z = pi - .3; cam = Cam(25)
    def f(t, D):
        q = ease((t - .55) / .45); land = max(0, t - .95); a = lerp(.25, -.25, q) + .05 * math.exp(-land * 5) * math.sin(land * 22) * (t > .95); p.rotation_euler.y = a; x = -3.1; top = 1.35 + .35 * math.cos(a) - x * math.sin(a); drop = max(0, 1 - t / .6) ** 1 * 0; zk = top if t > .55 else lerp(7.5, top, (t / .55) ** 2); k['root'].location = Vector((x * math.cos(a), 0, zk)) * W.k; k['root'].rotation_euler = (0, a, .35); s = .12 * math.exp(-land * 6) * math.cos(land * 20) * (t > .95); k['root'].scale = (1 + s, 1 + s, 1 - s); e_.location.z = .35 + max(0, 1.2 * math.sin(max(0, min(1, (t - .9) / .6)) * pi)) * .7
        [setattr(o, 'rotation_euler', (0, 0, s_ * (.3 + .35 * math.sin(t * 9)))) for o, s_ in zip(E, (1, -1))]; cheer(z, t); k['head'].rotation_euler = (.1, 0, -.3 + .3 * math.sin(t * 2)); k['tail'].rotation_euler.z = .3 * math.sin(t * 4); blink(k, t, [1.6]); e = ease(t / D); W.cam(cam, lerp((.5, -14.2, 2.0), (0, -12.6, 2.4), e), (0, 0, 2.9), None, .25 * math.exp(-land * 4) * (t > .95) + .03, t * 6)
    return f

def s_barn(burst=False):
    light(); h = 3.0 if not burst else 3.8; W = World(h); yard(W, 40); k = kitten(); g, P = barnm(W, (0, 3.2 if not burst else 2.0, 0)); z = zoe('happy' if not burst else 'wow'); W.add(z['root']); ins = W.add(box((6, .1, 5), (0, 6.9 if not burst else 5.6, 2.3), mat('dark', '#2a1512', .9))); cam = Cam(27); hay = mat('hay', '#e8c04a', .9, bump=1, bump_scale=20); [W.add(box((1.5, .9, .9), (x, -1.6, .45), hay, bevel=.08)) for x in (-3.4, 3.5)]; W.add(box((1.5, .9, .9), (3.5, -1.6, 1.35), hay, bevel=.08)); R = random.Random(7)
    V = [(Vector((o.location.x * 1.9 + R.uniform(-1, 1), (o.location.y - .5) * 1.2 - 2.5 * (o.location.y < 0) + R.uniform(-1, 1), R.uniform(3, 9) + o.location.z * .7)), Vector([R.uniform(-5, 5) for _ in range(3)]), o.location.copy(), Vector(o.rotation_euler)) for o in P]
    if not burst:
        def f(t, D):
            z['root'].location = (2.9, -2.0, 0); z['root'].rotation_euler.z = pi - .25; z['arms'][0].rotation_euler = (2.35, 0, -.55); z['arms'][1].rotation_euler = (.2, .9 + .2 * math.sin(t * 8), 0); z['head'].rotation_euler = (0, 0, .7 * math.sin(t * 4.2)); k['root'].location = Vector((0, .6, -.05)) * W.k; k['head'].rotation_euler = (.1, .12 * math.sin(t * 2), .25 * math.sin(t * 2.4)); blink(k, t, [.9]); k['root'].scale = (1 + .01 * math.sin(t * 7),) * 2 + (1,); e = ease(t / D); W.cam(cam, lerp((.8, -12.5, 1.7), (.4, -11.2, 1.9), e), lerp((.2, 0, 2.8), (.2, 0, 2.6), e), None, .03, t)
        return f
    T0 = 1.15
    def f(t, D):
        q = t - T0; pre = ease(t / T0); g.rotation_euler = (0, .012 * math.sin(t * 40) * pre * (q < 0), 0); g.scale = (1 + .05 * pre ** 3 * abs(math.sin(t * 9)) * (q < 0),) * 2 + (1,)
        for o, (v, w, l, r) in zip(P, V):
            if q <= 0: o.location = l; o.rotation_euler = r
            else: p = l + v * q * 1.25 + Vector((0, 0, -9.0 * q * q)); p.z = max(.1, p.z); o.location = p; o.rotation_euler = r + w * min(q, 1.1)
        ins.location.z = 2.3 if q < 0 else -20; s = .86 + .14 * ease(q / .18) + .10 * math.exp(-max(0, q) * 5) * math.sin(max(0, q) * 20) if q > 0 else .86; k['root'].scale = (s, s, s); k['root'].location = Vector((0, .2 if q > 0 else .2, 0)) * W.k; k['head'].rotation_euler = (.05, .22 * math.sin(max(0, q) * 3), .35 * math.sin(max(0, q - .3) * 2.5)); blink(k, t, [T0 + .05, 2.1]); k['tail'].rotation_euler.z = .3 * math.sin(t * 4)
        z['root'].location = (2.9, -2.9 - .8 * ease(q / .3), 0); z['root'].rotation_euler.z = -.3 if q > .1 else pi - .3; u = ease(q / .15); [setattr(a, 'rotation_euler', (.3, -s_ * 2.3 * u, 0)) for a, s_ in zip(z['arms'], (1, -1))]; e = ease(t / D); W.cam(cam, lerp((.5, -12.5, 1.9), (.2, -14.5, 2.4), e), (.1, 0, 2.7), None, .35 * math.exp(-max(0, q) * 3) * (q > 0) + .03, t * 7)
    return f
def s_burst(): return s_barn(True)

def s_whale():
    light(); W = World(7.6); yard(W, 60); k = kitten(density=1.1); p = seesaw(W, 9.5, 2.6); p.scale.y = 2.2; w = whale(); w.parent = p; w.location = (5.6, 1.5, .2); w.scale = (1, 1 / 2.2, 1); w.rotation_euler.z = 0; cam = Cam(26); z = zoe('wow'); W.add(z['root']); z['root'].location = (-.6, -7, 0); z['root'].rotation_euler.z = .3
    def f(t, D):
        a = .09 * math.exp(-t * 1.3) * math.cos(t * 4.2); p.rotation_euler.y = a; x = -4.9; k['root'].location = Vector((x * math.cos(a), 0, 2.6 + .35 - x * math.sin(a))) * W.k; k['root'].rotation_euler = (0, a, .3); k['head'].rotation_euler = (.1, .1 * math.sin(t), -.75 * ease((t - .8) / .4) + .3); k['tail'].rotation_euler.z = .3 * math.sin(t * 2); blink(k, t, [.5, 2.2]); e = ease(t / D); W.cam(cam, lerp((-2, -26, 2.2), (1.2, -33, 5.5), e), lerp((-2, 0, 6.0), (.3, 0, 5.2), e), None, .05, t)
    return f

def s_aim():
    light(); W = World(7.6); k = kitten(); W.add(*(lambda f: [f[0], *f[1]])(field(trees=60, tr=(60, 230), ang=(.1, pi - .1)))); T, I = tanks(W, 40, 17, 2.5, gun=.1); Z = [tank() for _ in range(2)]; [W.add(q[0]) for q in Z]; Z[0][0].location = (-3.2, -29, 0); Z[1][0].location = (3.4, -28, 0); [setattr(q[0], 'rotation_euler', (0, 0, pi)) for q in Z]
    for i in I:
        if math.dist(i.location[:2], (0, -29)) < 9: i.location.z = -50
    c = person('#c98a62', '#2a1710', '#5a6b3a', '#4a5530', 'wow', 'army', scale=1.3); W.add(c['root']); c['root'].location = (.1, -30.5, 0); c['root'].rotation_euler.z = 0; cam = Cam(33)
    def f(t, D):
        u = ease((t - .5) / 1.1); T[2].rotation_euler.x = -.10 - .42 * u
        for q, s in zip(Z, (1, -1)): q[2].rotation_euler.x = -.02 - .34 * u; q[1].rotation_euler.z = s * (.55 * (1 - u) - .09)
        c['arms'][1].rotation_euler = (2.9 * ease((t - .3) / .4), .1, 0); c['head'].rotation_euler = (.3 * u, 0, 0); k['head'].rotation_euler = (.1, .3 * ease((t - 1.3) / .4), .2 * math.sin(t)); k['tail'].rotation_euler.z = .3 * math.sin(t * 2); blink(k, t, [1.2, 1.5]); e = ease(t / D); W.cam(cam, lerp((.5, -40, 2.2), (.2, -38, 1.7), e), lerp((0, 0, 4.2), (0, 0, 5.0), e), None, .04, t)
    return f

def s_bowl():
    light(); W = World(7.6); k = kitten(); W.add(*(lambda f: [f[0], *f[1]])(field(trees=60, tr=(60, 230)))); z = zoe(); W.add(z['root']); z['root'].location = (.0, -6.2, 0); z['root'].rotation_euler.z = pi - .45; b = bowl(z['root']); b.scale = (1.35,) * 3; cam = Cam(30, 11)
    def f(t, D):
        u = ease((t - .15) / .5); r = lerp(1.1, 2.55, u); [setattr(a, 'rotation_euler', (r, 0, s * .35)) for a, s in zip(z['arms'], (1, -1))]; b.location = (0, .36 * math.sin(r) + .03, .785 - .36 * math.cos(r) + .03); z['head'].rotation_euler = (.25 * u, 0, .08 * math.sin(t * 2)); k['head'].rotation_euler = (.45, 0, 0); z['root'].location.z = .02 * math.sin(t * 5)
        e = ease(t / D); W.cam(cam, lerp((.9, -9.4, .7), (.7, -9.0, .55), e), lerp((.1, -6.2, .95), (.05, -6.2, 1.15), e), (0, -6.3, .95), .01, t)
    return f

def s_bend():
    light(); W = World(7.6); k = kitten(); W.add(*(lambda f: [f[0], *f[1]])(field(trees=60, tr=(60, 230)))); z = zoe('wow'); W.add(z['root']); z['root'].location = (0, -6.4, 0); z['root'].rotation_euler.z = 0; b = bowl(z['root']); b.scale = (1.35,) * 3; b.location = (0, .25, 1.12); [setattr(a, 'rotation_euler', (2.5, 0, s * .35)) for a, s in zip(z['arms'], (1, -1))]; z['head'].rotation_euler.x = .3; cam = Cam(25)
    def f(t, D):
        e = ease(t / 1.7); k['root'].rotation_euler.x = .30 * e; k['head'].location = (0, -.06 - .42 * e, .93 - .44 * e); k['head'].rotation_euler = (.28 * e, .05 * math.sin(t * 2), 0); k['tail'].rotation_euler.z = .3 * math.sin(t * 2.5); blink(k, t, [1.0]); z['root'].rotation_euler.x = -.12 * e; c = ease(t / D); W.cam(cam, lerp((1.6, -11.0, .8), (1.3, -10.2, .7), c), lerp((0, 0, 4.2), (0, -3, 2.7), c), None, .05, t)
    return f

def dangle(z, t, a=.25):
    z['legs'][0].rotation_euler.x = a * math.sin(t * 6); z['legs'][1].rotation_euler.x = -a * math.sin(t * 6); [setattr(q, 'rotation_euler', (.5, -s * (.7 + .15 * math.sin(t * 7)), 0)) for q, s in zip(z['arms'], (1, -1))]

def s_pick():
    light(); W = World(7.6); k = kitten(density=1.1); W.add(*(lambda f: [f[0], *f[1]])(field(trees=70, tr=(60, 230)))); z = zoe('wow'); hp = empty((0, -.275, -.112), k['head'], 'hang'); z['root'].parent = hp; s = .93 * W.k * 1.0; z['root'].scale = (s,) * 3; z['root'].location = (0, -.015, -.95 * s); z['root'].rotation_euler.z = pi; cam = Cam(30)
    for q in (1, -1): tube([(q * .012, .004, .004), (q * .008, -.012, -.004), (0, -.014, -.008)], .004, mat('cloth', '#2f9e8f', .8), hp)
    def f(t, D):
        e = ease(t / 1.5); k['root'].rotation_euler.x = .30 * (1 - e); k['head'].location = (0, -.06 - .42 * (1 - e), .93 - .44 * (1 - e)); k['head'].rotation_euler = (.28 * (1 - e) - .04 * e, .06 * math.sin(t * 1.8) * e, .16 * math.sin(t * 1.5) * e); hp.rotation_euler = (-.28 * (1 - e) + .10 * math.sin(t * 3.2), .25 * math.sin(t * 2.6), 0); dangle(z, t); z['head'].rotation_euler = (.1, 0, .5 * math.sin(t * 2.2)); k['tail'].rotation_euler.z = .3 * math.sin(t * 2.5); blink(k, t, [1.7, 3.6]); c = ease(t / 2.6); cam.put(lerp((.28, -1.25, .30), (.16, -1.75, .84), c), lerp((0, -.3, .36), (0, 0, .78), c), None, .008, t)
    return f

def s_cuddle():
    light(); W = World(7.6); k = kitten(density=1.1); W.add(*(lambda f: [f[0], *f[1]])(field(trees=60, tr=(60, 230), ang=(.1, pi - .1)))); z = zoe(); W.add(z['root']); z['root'].location = (.0, -1.72, .12); z['root'].rotation_euler.z = pi; [setattr(l, 'rotation_euler', (1.5, 0, s * .15)) for l, s in zip(z['legs'], (1, -1))]; cam = Cam(33); ht = mat('heart', '#ff4f6d', .35, coat=.6, emit=.5); H = []
    for i in range(5):
        h = blob([((s * .05, 0, .04), (.065, .04, .065)) for s in (1, -1)] + [((0, 0, -.01), (.07, .04, .06)), ((0, 0, -.06), (.035, .03, .05))], .008, 4, 'heart'); h.data.materials.append(ht); H.append(h)
    def f(t, D):
        e = ease((t - .2) / .9); k['head'].location = (0, -.06 - .14 * e, .93 - .25 * e); k['head'].rotation_euler = (.45 * e, .07 * math.sin(t * 1.6), .05 * math.sin(t)); c = ease((t - .6) / .5)
        for l in k['lids']: l.rotation_euler.x = LID + (2.45 - LID) * c
        k['root'].scale.z = 1 + .01 * math.sin(t * 5); k['tail'].rotation_euler.z = .2 * math.sin(t * 2); z['head'].rotation_euler = (.15, .12 * math.sin(t * 2), .1 * math.sin(t * 1.3)); w = ease((t - 1.2) / .5); [setattr(a, 'rotation_euler', (.3, -s * (.5 + .95 * w + .05 * math.sin(t * 5)), 0)) for a, s in zip(z['arms'], (1, -1))]
        for i, h in enumerate(H): q = (t - .9 - i * .42) / 1.6; h.location = (.36 * math.sin(i * 2.4 + 1) + .03 * math.sin(t * 4 + i), -.35, .75 + .55 * q); h.scale = (max(.001, .62 * ease(q * 4) * (1 - ease((q - .7) / .3))),) * 3 if 0 < q < 1 else (.001,) * 3
        q = ease(t / D); cam.put(lerp((.10, -1.15, .22), (.14, -1.9, .46), q), lerp((0, -.2, .24), (0, 0, .58), q), None, .006, t)
    return f

def s_small():
    """Morning after: the small dog finishes the milk. It doubles too."""
    light(); W = World(.30); yard(W, 30); d = dog(); k = kitten(density=.8); R = 7.6 / .30; k['root'].scale = (R,) * 3; k['root'].location = Vector((5.5, 24, 0)) * W.k; k['root'].rotation_euler.z = .2; b = bowl(milk=True); W.add(b); b.scale = (1.5,) * 3; b.location = (0, -.13, 0); z = zoe('wow'); W.add(z['root']); z['root'].location = (.78, .5, 0); z['root'].rotation_euler.z = pi + .5 - 1.0; cam = Cam(28, 14)
    def f(t, D):
        n = [1.75, 2.2, 2.65, 3.1]; m = sum(ease((t - a) / .14) for a in n); ov = sum(.08 * math.exp(-(t - a - .1) * 8) * math.sin((t - a) * 26) for a in n if t > a); h = 1.30 ** m; d['root'].scale = (h * (1 - ov), h * (1 - ov), h * (1 + 1.6 * ov)); d['root'].location = (-.05, .10 + .25 * (h - 1), 0); q = ease(t / .3) * (1 - ease((t - 1.3) / .35)); d['head'].rotation_euler = (.75 * q + .07 * q * math.sin(t * 15), .2 * math.sin(t * 2.2) * (1 - q), .2 * (1 - q)); d['head'].location = (0, -.10 - .1 * q, .98 - .34 * q); d['tail'].rotation_euler.z = .5 * math.sin(t * 14); blink(d, t, [1.6, 2.9]); [setattr(e, 'rotation_euler', (0, s * -.15 * abs(math.sin(t * 7)), 0)) for e, s in zip(d['ears'], (1, -1))]
        u = ease((t - 1.8) / .3); [setattr(a, 'rotation_euler', (.3, -s * 2.3 * u, 0)) for a, s in zip(z['arms'], (1, -1))]; z['head'].rotation_euler = (-.25 + .2 * u, 0, 0); k['head'].rotation_euler = (.35, .2 * math.sin(t), .1); blink(k, t, [2.4]); e = ease(t / D); W.cam(cam, lerp((.1, -1.25, .36), (.12, -2.3, .62), e), lerp((.10, 0, .30), (.22, 0, .58), e), (0, -.05, .25), .005, t)
    return f

def s_outro():
    light(); W = World(7.6); yard(W, 70); k = kitten(density=1.0); d = dog(density=1.0); k['root'].location.x = .44; d['root'].location = (-.48, .05, 0); d['root'].rotation_euler.z = .12; k['root'].rotation_euler.z = -.1; z = zoe(); hp = empty((0, -.03, .235), k['head'], 'top'); z['root'].parent = hp; s = 1.15 * W.k; z['root'].scale = (s,) * 3; z['root'].location = (0, 0, -.34 * s); z['root'].rotation_euler.z = pi; [setattr(l, 'rotation_euler', (1.4, 0, s_ * .25)) for l, s_ in zip(z['legs'], (1, -1))]; T = tank(); W.add(T[0]); T[0].location = (-1.0, -8.5, 0); T[0].rotation_euler.z = -.5; cam = Cam(28)
    def f(t, D):
        k['head'].rotation_euler = (.04, .07 * math.sin(t * 1.8), .06 * math.sin(t * 1.2)); d['head'].rotation_euler = (0, .16 * math.sin(t * 1.9 + 1), .2 * math.sin(t * 1.3)); [setattr(e, 'rotation_euler', (0, s_ * -.1 * abs(math.sin(t * 3)), 0)) for e, s_ in zip(d['ears'], (1, -1))]; k['tail'].rotation_euler.z = .3 * math.sin(t * 2.4); d['tail'].rotation_euler.z = .5 * math.sin(t * 10); blink(k, t, [1.0, 3.2]); blink(d, t, [1.9, 4.0]); z['arms'][0].rotation_euler = (0, -2.5 - .35 * math.sin(t * 9), 0); z['arms'][1].rotation_euler = (.2, .4, 0); z['head'].rotation_euler.y = .12 * math.sin(t * 3); T[1].rotation_euler.z = .4 * math.sin(t * 1.5); e = ease(t / D); cam.put(lerp((.05, -3.0, .62), (.0, -3.5, .85), e), lerp((.02, 0, .78), (0, 0, .74), e), None, .01, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
