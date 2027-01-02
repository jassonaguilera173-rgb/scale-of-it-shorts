"""Episode: A T. Rex Found Her Family. They're Chickens.  Usage: python trex.py SHOT OUT_DIR [first] [last] [step] [--draft]
Brenda, the hens, the ostrich and the gator all face -Y at yaw 0 (towards the camera); pi / 2 = screen right. People face +Y at yaw 0."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from kit2 import forest, Copies
from penguin import paint, board
from bees import grass_, hills_, daylight, bloom, strawhat, folk
from tooth import glints, burst, place, hnd, fill
from alien import Rex
FPS = 24
SHOTS = {'coop': 3.0, 'stuck': 2.5, 'says': 2.4, 'name': 1.4, 'long': 1.7, 'slept': 2.9, 'test': 1.8, 'match': 1.3, 'rel': 2.9, 'sci': 1.8, 'prot': 3.2, 'race': 3.3, 'show': 1.9, 'scream': 1.5, 'faint': 1.4, 'walks': 1.9, 'scratch': 1.4, 'bscratch': 1.6, 'tilt': 1.2, 'btilt': 1.5, 'aunt': 1.9, 'nest': 2.4, 'cta': 3.2}
FAST = {'stuck', 'race', 'scream', 'faint', 'scratch', 'bscratch', 'show'}
# ---------- cast ----------
HC = (('#fffaf0', '#ffe9c8'), ('#c8703a', '#7a3a1e'), ('#f2c068', '#c88a3a'), ('#8a8f9c', '#dfe3ea'))
def eyes2(h, r, loc, turn_=.55):
    W = mat('hew', '#ffffff', .12, coat=1); P = mat('hek', '#0a0a0e', .05, coat=1); S = mat('hes', '#ffffff', .2, emit=5); E = []
    for q in (1, -1): e = empty((q * loc[0], loc[1], loc[2]), h); e.rotation_euler.z = q * turn_; ball((r, r * .6, r * 1.15), (0, 0, 0), W, e, seg=24); ball((r * .6, r * .32, r * .72), (-q * r * .12, -r * .42, 0), P, e, seg=18); ball(r * .2, (r * .08, -r * .72, r * .3), S, e, seg=10); E.append(e)
    return E
def hen(i=0, s=.42):
    """About 1.15 units tall at s = 1, standing on z = 0."""
    A, B = HC[i % 4]; a_, b_ = rgb(A)[:3], rgb(B)[:3]; g = empty(name='hen'); g.scale = (s,) * 3; b = empty((0, 0, .30), g); M = mat('hn' + A, A, .9, sheen=.5); N = mat('hn' + B, B, .9, sheen=.5); R_ = mat('hcmb', '#ec2a36', .5, sss=.2); O = mat('hbk', '#ffae2a', .4, coat=.3)
    o = blob([((0, 0, .22), (.29, .36, .27)), ((0, -.18, .30), (.24, .22, .27)), ((0, .30, .36), (.17, .22, .20))], .03, 6, 'henb'); paint(o, lambda c: _mix(a_, b_, _ss(.05, .45, c.y)), 'hnp' + A, .9); o.parent = b
    for k in range(5): t = empty((0, .36, .40), b); t.rotation_euler = (-.55 + .28 * abs(k - 2) * .5, .0, (k - 2) * .30); ball((.055, .05, .24), (0, .03, .18), (M, N)[k % 2], t, seg=16)
    h = empty((0, -.26, .46), b); ball((.155, .15, .20), (0, .0, .05), M, h, seg=24); ball((.17, .165, .165), (0, -.03, .24), M, h, seg=28); [ball((.035, .055, .06 + .015 * (k == 1)), (0, -.11 + .08 * k, .405 + .02 * (k == 1)), R_, h, seg=14) for k in range(3)]
    bt = cyl(.060, .15, (0, -.245, .215), O, .006, h, (pi / 2, 0, 0)); bt.scale = (1, .7, 1); j = empty((0, -.18, .19), h); lo = cyl(.045, .11, (0, -.05, -.01), O, .006, j, (pi / 2, 0, 0)); lo.scale = (1, .5, 1); [ball((.026, .025, .05), (q * .028, -.185, .10), R_, h, seg=12) for q in (1, -1)]; E = eyes2(h, .068, (.085, -.155, .285)); W = []; L = []
    for q in (1, -1):
        w = empty((q * .26, -.12, .34), b); k = blob([((q * .03, .10, -.06), (.05, .20, .14)), ((q * .03, .28, -.10), (.035, .14, .08))], .02, 4, 'hw'); k.data.materials.append(N); k.parent = w; W.append((w, q))
        l = empty((q * .11, .02, .02), b); cyl(.022, .28, (0, 0, -.15), O, parent=l); [tube([(0, 0, -.29), (x, y, -.305)], .018, O, l, [1, .6]) for x, y in ((0, -.14), (.08, -.10), (-.08, -.10), (0, .07))]; L.append((l, q))
    return dict(root=g, b=b, h=h, jaw=j, eyes=E, wings=W, legs=L)
def hp(h, x, y, yaw=0, z=0): h['root'].location = (x, y, z); h['root'].rotation_euler = (0, 0, yaw)
def hlive(h, t, ph=0, T=(), look=0, tilt=0, nod=0): h['h'].rotation_euler = (nod, tilt, look); k = max([max(0, 1 - abs(t - b) / .08) for b in T] + [0]); [setattr(e, 'scale', (1, 1, max(.08, 1 - k))) for e in h['eyes']]; h['b'].scale.z = 1 + .015 * math.sin(t * 5 + ph)
def hwalk(h, t, f=3.2, a=.6): s = math.sin(2 * pi * f * t); [setattr(l, 'rotation_euler', (a * s * q, 0, 0)) for l, q in h['legs']]; h['h'].location.y = -.26 - .07 * math.sin(4 * pi * f * t); h['b'].location.z = .30 + .03 * abs(s)
def hflap(h, t, k=1, f=9, ph=0): w = k * (1.0 + .9 * math.sin(2 * pi * f * t + ph)); [setattr(o, 'rotation_euler', (0, -q * w, 0)) for o, q in h['wings']]
def hscream(h, t, ph=0, up=.25): hflap(h, t, 1, 8, ph); h['jaw'].rotation_euler.x = .5 + .3 * math.sin(t * 30 + ph); h['h'].rotation_euler = (-.35, .2 * math.sin(t * 17 + ph), .3 * math.sin(t * 13 + ph)); h['root'].location.z = up * abs(math.sin(t * 9 + ph)); hw = math.sin(t * 40 + ph); [setattr(l, 'rotation_euler', (.5 * hw * q, 0, 0)) for l, q in h['legs']]; [setattr(e, 'scale', (1.25, 1, 1.25)) for e in h['eyes']]
def ostrich(s=.62):
    """About 2.9 units tall at s = 1."""
    g = empty(name='ost'); g.scale = (s,) * 3; b = empty((0, 0, 1.25), g); K = mat('osk', '#2a2630', .95, sheen=.6, bump=.6, bump_scale=14); W = mat('osw', '#ffffff', .95, sheen=.5); P = mat('osp', '#f0b8a0', .7, sss=.2); o = blob([((0, 0, .1), (.38, .52, .36)), ((0, .30, .16), (.28, .34, .28))], .04, 6, 'osb'); o.data.materials.append(K); o.parent = b; [ball((.12, .16, .18), (x, .62 + .03 * abs(x), .30 + z), W, b, seg=16) for x, z in ((0, .05), (.14, 0), (-.14, 0), (0, -.14))]; [ball((.07, .26, .18), (q * .37, .08, .05), W, b, seg=18) for q in (1, -1)]; n = empty((0, -.40, .22), b); tube([(0, 0, 0), (0, -.16, .30), (0, -.10, .75), (0, -.12, 1.05)], .075, P, n, [1.5, 1, .9, .9]); h = empty((0, -.13, 1.10), n); ball((.15, .17, .14), (0, 0, .05), P, h, seg=26); ball((.12, .15, .04), (0, -.20, .0), mat('hbk', '#ffae2a', .4, coat=.3), h, seg=20); E = eyes2(h, .085, (.10, -.08, .11)); [tube([(x, .0, .17), (x * 1.6, .02, .30)], .012, K, h, [1, .4]) for x in (-.05, 0, .05)]; L = []
    for q in (1, -1): l = empty((q * .17, 0, -.05), b); tube([(0, 0, 0), (0, .06, -.55), (0, 0, -1.17)], .055, P, l, [1.7, .9, .8]); ball((.06, .15, .035), (0, -.07, -1.17), P, l, seg=16); L.append((l, q))
    return dict(root=g, b=b, h=h, n=n, eyes=E, legs=L)
def gator(s=.7):
    g = empty(name='gat'); g.scale = (s,) * 3; b = empty((0, 0, .26), g); G = mat('gtg', '#5aa83a', .6, bump=.8, bump_scale=12, vary=.2); Y = mat('gty', '#e8e8a0', .7); o = blob([((0, 0, 0), (.27, .55, .17)), ((0, .7, 0), (.17, .5, .12)), ((0, 1.25, .02), (.08, .42, .07)), ((0, -.45, .04), (.22, .25, .16))], .035, 6, 'gtb'); o.data.materials.append(G); o.parent = b; [cyl(.05, .10, (q * .09, -.35 + .2 * i, .17 - .012 * i), mat('gtd', '#3a7a2a', .6), .005, b) for i in range(8) for q in (1, -1)]; h = empty((0, -.62, .06), b); [ball(r, c, G, h, seg=22) for r, c in (((.20, .22, .14), (0, 0, .03)), ((.15, .34, .07), (0, -.34, .02)), ((.07, .07, .05), (0, -.64, .05)))]; j = empty((0, -.05, -.02), h); ball((.14, .36, .04), (0, -.30, -.05), Y, j, seg=20); [cyl(.016, .05, (q * .12, -.20 - .1 * i, -.02), mat('tooth', '#fffbea', .3), 0, h, (pi, 0, 0)) for i in range(4) for q in (1, -1)]; [ball(.075, (q * .11, -.04, .15), G, h, seg=18) for q in (1, -1)]; E = eyes2(h, .065, (.11, -.09, .18)); L = []
    for q in (1, -1):
        for y in (-.35, .35): l = empty((q * .24, y, -.02), b); tube([(0, 0, 0), (q * .12, 0, -.06), (q * .13, -.02, -.22)], .055, G, l, [1.2, 1, .9]); ball((.07, .10, .03), (q * .13, -.06, -.23), G, l, seg=14); L.append((l, q * (1 if y < 0 else -1)))
    return dict(root=g, b=b, h=h, jaw=j, eyes=E, legs=L)
def bouquet(par, loc, s=1.0):
    g = empty(loc, par); g.scale = (s,) * 3; S = mat('stm', '#4a9a3a', .7); R = random.Random(4); cols = ('#ffd23a', '#ffffff', '#ff5a5a', '#ff8ab8', '#8ac8ff')
    for i in range(11): a = i * 2.4; r = .035 * math.sqrt(i); x, y = r * 1.9 * math.cos(a), r * 1.9 * math.sin(a); tube([(0, 0, -.12), (x, y, .20 - r * .6)], .006, S, g); bloom(.075, cols[i % 5], parent=g, loc=(x, y - .02, .21 - r * .6), face=(pi / 2 - .5, 0, x * 3), petals=7)
    cyl(.035, .20, (0, 0, -.02), mat('wrp', '#ffffff', .8), .10, g); _torus(.05, .012, (0, 0, .0), mat('rbn', '#ff4a8a', .5), g); return g
def brenda(hat=True, bag=True, flowers=False, size=1.0):
    """Purple T. rex dressed like an aunt: sun hat, pearls, handbag."""
    r = Rex(size, '#a06ad0', '#ffe6d8'); r.hat = empty((0, -.02, .47), r.head)
    for o in bpy.data.materials: 
        if o.name.startswith('rexs'): o.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = rgb('#6a3aa0')
    if hat: m = mat('bhat', '#ffe08a', .8, bump=.6, bump_scale=50); o = cyl(.50, .022, (0, 0, .03), m, parent=r.hat); ball((.27, .27, .20), (0, 0, .05), m, r.hat); cyl(.275, .07, (0, 0, .07), mat('bhb', '#ff4a8a', .6), .265, r.hat); [bloom(.13, c, parent=r.hat, loc=(x, -.28, .12), face=(pi / 2 - .1, 0, x), petals=7) for x, c in ((-.12, '#ffffff'), (.10, '#ff8a3a'))]
    P = mat('prl', '#fff8f0', .15, coat=1, emit=.15); [ball(.050, (.31 * math.sin(a), -.72 - .30 * math.cos(a), .56 - .13 * math.cos(a)), P, r.b, seg=16) for a in np.linspace(-2.3, 2.3, 19)]
    if bag: g = empty((.02, -.24, -.24), r.arms[1]); o = ball((.15, .07, .12), (0, 0, -.24), mat('bag', '#ff4a8a', .35, coat=.5), g, seg=26); tube([(-.10, 0, -.17), (0, 0, .0), (.10, 0, -.17)], .012, mat('bgh', '#ffc93a', .3, .6), g); ball(.022, (0, -.07, -.18), mat('bgh', '#ffc93a', .3, .6), g); r.bag = g
    if flowers: r.fl = bouquet(r.arms[0], (-.02, -.30, -.12), 1.5)
    r.b.location.z = 1.72; return r
def look(r, yaw=0, nod=0, tilt=0): r.head.rotation_euler = (nod, tilt, yaw)
def rbl(r, t, T=(), wide=1.0, sh=0): k = max([max(0, 1 - abs(t - b) / .09) for b in T] + [sh]); [setattr(e, 'scale', (wide, wide, max(.08, wide * (1 - k)))) for e in r.ey]
# ---------- places ----------
WOOD = '#d8643a'
def coop(par=None, hole=False, loc=(0, 0, 0), yaw=0):
    """Hen house, 1.9 wide, 1.9 deep, walls from z = .85 to 2.05, ridge at 2.55. hole: broken roof front."""
    g = empty(loc, par); g.rotation_euler.z = yaw; R = mat('cpw', WOOD, .8, bump=.4, bump_scale=6, vary=.15); T = mat('cpt', '#fff6e6', .7); F = mat('cpr', '#4a7a8a', .8, bump=.5, bump_scale=4, vary=.2); Rn = random.Random(3)
    for i in range(7): z = .94 + .17 * i; [box((1.9, .05, .16), (0, y, z), R, (0, 0, 0), g, .01) for y in (-.92, .92)]; [box((.05, 1.84, .16), (q * .93, 0, z), R, parent=g, bevel=.01) for q in (1, -1)]
    [box((.09, .09, 1.3), (q * .93, s * .92, 1.45), T, parent=g, bevel=.01) for q in (1, -1) for s in (1, -1)]; an = math.atan2(.55, 1.05); sl = math.hypot(.55, 1.10)
    for q in (1, -1):
        for i in range(8):
            y = -1.0 + .285 * i
            if hole and i < 3: continue
            box((sl, .275, .05), (q * .53, y, 2.32), F, (0, q * an, 0), g, .01)
        if hole: [box((.45, .26, .05), (q * .95, -1.0 + .285 * i, 2.16 + .05 * Rn.random()), F, (Rn.uniform(-.3, .3), q * (an - .7 - .3 * Rn.random()), Rn.uniform(-.2, .2)), g, .01) for i in range(3)]
    me = bpy.data.meshes.new('gb'); me.from_pydata([(-.95, .92, 2.05), (.95, .92, 2.05), (0, .92, 2.5)], [], [(0, 1, 2)]); me.materials.append(R); o = bpy.data.objects.new('gb', me); bpy.context.collection.objects.link(o); o.parent = g
    box((.62, .04, .62), (0, -.95, 1.42), T, parent=g, bevel=.01); box((.50, .05, .50), (0, -.96, 1.42), mat('cpd', '#2a1a14', .9), parent=g); text('HENS ONLY', .15, (0, -.965, 1.89), T, (pi / 2, 0, 0), g, .008); return g
def legs4(g): T = mat('cpt', '#fff6e6', .7); [box((.10, .10, .9), (q * .85, s * .85, .43), T, parent=g) for q in (1, -1) for s in (1, -1)]; [box((.34, .04, .05), (0, -1.10 - .17 * i, .86 - .17 * i), T, parent=g) for i in range(5)]; box((.38, 1.15, .04), (0, -1.42, .44), mat('cpw', WOOD, .8), (.78, 0, 0), g)
def farm(k='day', barn=True, seed=3, dirt=True, trees=True):
    daylight(k); grass_(); hills_(); R = random.Random(seed); trees and forest([(s * R.uniform(9, 24), R.uniform(18, 46), 0) for s in (1, -1) for _ in range(10)], 5.5)
    if dirt: d = ball((4.2, 3.4, .03), (0, -.4, .0), mat('drt', '#c8935a', .98, bump=.8, bump_scale=5, vary=.25), seg=64)
    if barn:
        g = empty((-4.6, 13, 0)); g.rotation_euler.z = .25; B = mat('brn', '#c8322e', .8, bump=.4, bump_scale=3, vary=.15); T = mat('cpt', '#fff6e6', .7); box((5, 5, 3.4), (0, 0, 1.7), B, parent=g); me = bpy.data.meshes.new('bg'); me.from_pydata([(-2.5, -2.5, 3.4), (2.5, -2.5, 3.4), (1.7, -2.5, 4.9), (0, -2.5, 5.6), (-1.7, -2.5, 4.9)], [], [(0, 1, 2, 3, 4)]); me.materials.append(B); o = bpy.data.objects.new('bg', me); bpy.context.collection.objects.link(o); o.parent = g; F = mat('brr', '#5a4a50', .8)
        [box((l, 5.5, .12), (q * x, 0, z), F, (0, q * a, 0), g) for q in (1, -1) for l, x, z, a in ((1.75, 2.15, 4.15, 1.08), (1.95, .88, 5.28, .39))]; box((1.9, .08, 2.3), (0, -2.52, 1.15), T, parent=g); box((1.7, .1, 2.1), (0, -2.54, 1.05), B, parent=g); [box((.12, .1, 2.6), (0, -2.60, 1.05), T, (0, q * .68, 0), g) for q in (1, -1)]; box((.8, .08, .8), (0, -2.54, 4.0), T, parent=g)
    W = mat('fnc', '#fffaf0', .7, bump=.2, bump_scale=6); [box((.12, .08, .95), (-7 + 1.0 * i, 5.2, .47), W, bevel=.02) for i in range(15)]; [box((14.2, .05, .10), (0, 5.14, z), W) for z in (.38, .74)]
def flock(n, f, seed=1, s=.42): R = random.Random(seed); H = [hen(i, s * R.uniform(.9, 1.1)) for i in range(n)]; [hp(h, *f(i, R)) for i, h in enumerate(H)]; return H
def feathers(n=26, seed=2): R = random.Random(seed); m = mat('fth', '#ffffff', .9, emit=.15); return [(nosh(ball((.055, .018, .012), (0, 0, -9), m, seg=10)), R.uniform(-1, 1), R.uniform(-1, .5), R.uniform(.4, 1.5), R.uniform(0, 6)) for _ in range(n)]
def fly_(F, t, t0, c, w=1.4):
    for o, a, b, v, ph in F:
        u = t - t0
        if u < 0: o.location = (0, 0, -9); continue
        e = 1 - math.exp(-u * 4); o.location = (c[0] + a * w * e + .1 * math.sin(u * 5 + ph), c[1] + b * w * e, max(.03, c[2] + v * e - .35 * u + .05 * math.sin(u * 7 + ph))); o.rotation_euler = (u * 3 + ph, math.sin(u * 5 + ph), ph)
def clods(n=22, seed=3): R = random.Random(seed); m = mat('cld', '#a86f3c', .95, bump=.6, bump_scale=20); return [(ball(R.uniform(.6, 1.3), (0, 0, -9), m, seg=8), R.uniform(-1, 1), R.uniform(.5, 1.3), R.uniform(.6, 1.4)) for _ in range(n)]
def kick(C, t, T, c, s, w=.5, v=1.6):
    """Dirt thrown backwards (+Y and up) from point c at each time in T."""
    for i, (o, a, b, z) in enumerate(C): t0 = T[i % len(T)]; u = t - t0; o.scale = (s,) * 3; h = v * z * u - 4.5 * u * u; o.location = (c[0] + a * w * u * 2, c[1] + b * w * u * 2.5, c[2] + h) if u > 0 and h > -.05 else (0, 0, -9)
# ---------- shots ----------
def worn(yaw): r = brenda(bag=False); g = coop(r.b, True, (0, 0, -1.72)); [setattr(q, 'hide_render', True) for a in r.arms for q in a.children]; r.root.rotation_euler.z = yaw; return r, g
def s_coop():
    """Hook: a T. rex wearing a hen house."""
    farm(); r, g = worn(.28); r.hat.hide_render = False; H = flock(5, lambda i, R: ((-1.25, -.72, .35, .95, 1.42)[i], (-1.75, -2.5, -2.75, -2.1, -1.4)[i], pi + (-.55, -.2, .1, .35, .6)[i]), 1, .44); top = hen(2, .42); top['root'].parent = g; hp(top, .55, .55, -.3, 2.32); fill((0, -.5, 2.0), 160); cam = Cam(33)
    def f(t, D):
        s = math.sin(t * 2.3); look(r, .45 * s, .10 + .03 * math.sin(t * 9), .06 * s); r.jaw.rotation_euler.x = .02; rbl(r, t, (.9, 2.2), 1.05); r.b.location.z = 1.72 - .05 * abs(math.sin(t * 4)); g.rotation_euler.y = .012 * math.sin(t * 21); [(hlive(h, t, i, (.5 + .3 * i,), .35 * math.sin(t * 2.6 + i), .25 * math.sin(t * 1.7 + 2 * i), -.35)) for i, h in enumerate(H)]; hlive(top, t, 0, (1.2,), .5 * math.sin(t * 2), .2 * math.sin(t * 3))
        cam.put(lerp((.5, -5.9, 1.25), (.1, -5.2, 1.45), ease(t / D)), (0, -.3, 1.72), None, .005, t)
    return f
def s_stuck():
    """She sneezes. The hen house does not help."""
    farm(seed=5); r, g = worn(pi / 2 - .55); F = feathers(34); H = flock(4, lambda i, R: ((-1.5, -.6, .7, 1.5)[i], (-1.7, -2.1, -2.0, -1.5)[i], (.4, .1, -.2, -.5)[i]), 2, .42); fill((0, -.5, 2.0), 150); cam = Cam(30)
    def f(t, D):
        a = ease(t / .75); z = ease((t - .8) / .09) * (1 - ease((t - 1.1) / .5)); look(r, -.35, -.38 * a * (1 - ease((t - .8) / .08)) + .42 * z, 0); r.jaw.rotation_euler.x = .30 * a * (1 - ease((t - .95) / .4)); rbl(r, t, (), 1, max(.0, min(1, 1.3 * a)) if t < 1.25 else 0); r.b.rotation_euler = (.16 * z, .05 * math.sin(t * 24) * z, .22 * math.sin(t * 5)); g.rotation_euler.x = .10 * z; fly_(F, t, .84, (.6, -.7, 2.0), 1.8)
        for i, h in enumerate(H):
            if t > .88: hscream(h, t, i * 1.7, .30)
            else: hlive(h, t, i, (), .2 * math.sin(t * 3 + i), 0, -.3)
        cam.put((0, -6.2, 1.55), (0, 0, 1.72), None, .006 + .05 * z, t)
    return f
def s_says():
    """Close on her face; a hen stands on her nose."""
    farm(seed=6, dirt=False); r, g = worn(.12); h = hen(1, .40); h['root'].parent = r.head; hp(h, .0, -.72, pi * .0 + .5, .24); fill((0, -1.2, 2.9), 110); cam = Cam(44)
    def f(t, D): look(r, .10 * math.sin(t * 2), .05 + .05 * math.sin(t * 8) * (t < 1.9), .05 * math.sin(t * 3)); r.jaw.rotation_euler.x = .10 + .09 * math.sin(t * 15) if t < 1.9 else .03; rbl(r, t, (.6, 1.7)); hlive(h, t, 0, (1.0, 2.1), .5 - 1.1 * ease((t - .8) / .2) + .8 * ease((t - 1.6) / .2), .25 * math.sin(t * 2.4), .15); cam.put(lerp((.5, -4.4, 2.75), (.25, -4.0, 2.8), ease(t / D)), (.02, -1.0, 2.82), None, .004, t)
    return f
def s_name():
    """Portrait."""
    farm(seed=7); r = brenda(); b = board([('BRENDA', 1.0)], (.66, .22), (0, 0, 0), '#ffffff', 0, .15, '#e8307a', '#ff4a8a'); fill((0, -1.2, 2.4), 130); cam = Cam(40); r.root.rotation_euler.z = .15
    def f(t, D): look(r, .15 * math.sin(t * 3), .06 * math.sin(t * 6), .10 * math.sin(t * 2.5)); r.jaw.rotation_euler.x = .12; rbl(r, t, (.75,)); [setattr(a, 'rotation_euler', (.35 * math.sin(t * 14 + i), 0, 0)) for i, a in enumerate(r.arms)]; b.location = (.06, -1.28, 1.62 + .01 * math.sin(t * 14)); b.rotation_euler = (0, .03 * math.sin(t * 7), .15); cam.put(lerp((.3, -5.0, 2.2), (.15, -4.5, 2.25), ease(t / D)), (.02, -.8, 2.28), None, .004, t)
    return f
def s_long():
    """Forty feet, with a tape measure."""
    farm(seed=8, barn=False); r = brenda(); r.root.rotation_euler.z = .62; r.root.location = (.35, .4, 0); d = Vector((-math.sin(.62), math.cos(.62), 0)); d = Vector((math.sin(.62) * -1, math.cos(.62), 0)); h = hen(0, .44); Y = mat('tpe', '#ffd21e', .5); K = mat('tpk', '#1a1a20', .6); a = empty((.35 + .70, .4 - .45, .06)); a.rotation_euler.z = .62; tp = box((.26, 1, .02), (0, 0, 0), Y, parent=a); [box((.14 if i % 5 else .26, .03, .024), (0, -1.6 + .32 * i, .004), K, parent=a) for i in range(16)]; fill((0, -1.0, 2.0), 160); sg = board([('40 FEET', 1.0)], (1.15, .34), (.45, -2.0, .22), '#ffd21e', 0, .24, '#1a1a20', '#1a1a20'); cam = Cam(30)
    def f(t, D): look(r, -.45 + .9 * ease((t - .5) / .4), .1, 0); r.jaw.rotation_euler.x = .08; rbl(r, t, (.5, 1.3)); r.b.rotation_euler.z = .10 * math.sin(t * 5); k = ease(t / .8); tp.scale.y = tp.scale.y; L = .1 + 4.9 * k; tp.location.y = -1.8 + L / 2; tp.dimensions = (.26, L, .02); hp(h, -1.0, -1.3, -.3); hlive(h, t, 0, (.9,), .2, .25 * math.sin(t * 3), -.4); cam.put(lerp((.9, -5.7, 1.9), (.5, -6.0, 2.1), ease(t / D)), (.05, .2, 1.50), None, .004, t)
    return f
def s_slept():
    """An alarm clock, sixty-six million years late."""
    daylight('gold'); grass_('#4f9a44'); hills_(); R = random.Random(2); forest([(s * R.uniform(5, 16), R.uniform(9, 30), 0) for s in (1, -1) for _ in range(10)], 6); r = brenda(False, False); r.root.location = (-.25, .8, -1.62); W = mat('blw', '#ffffff', .9, sheen=.5); Q = mat('qlt', '#4a8ae8', .9, sheen=.5, bump=.3, bump_scale=4); box((2.5, 4.4, .30), (-.25, 1.6, .30), mat('bdf', '#a8683a', .6, coat=.2), bevel=.05); box((2.3, 4.2, .28), (-.25, 1.55, .55), W, bevel=.10); ball((1.02, .55, .22), (-.25, -.30, .80), W, seg=36); q = blob([((-.25, 1.6, .75), (1.12, 1.35, .62)), ((-.25, 2.9, .72), (1.0, 1.0, .35)), ((-.25, .75, .78), (1.1, .45, .42))], .07, 6, 'quilt'); q.data.materials.append(Q); R2 = random.Random(5); [ball((.13, .05, .13), (R2.uniform(-1.1, .6), .36 + .02 * i, R2.uniform(.75, 1.05)), mat('qd', '#ffd23a', .9), seg=16) for i in range(0)]
    nc = empty((0, .0, .42), r.head); C = mat('ncp', '#ff5a8a', .9, sheen=.5); tube([(0, 0, 0), (.05, .05, .22), (.28, .05, .40), (.55, .0, .30)], .24, C, nc, [1.15, .8, .5, .2]); _torus(.27, .055, (0, 0, .0), W, nc); ball(.085, (.58, 0, .27), W, nc)
    ck = empty((.98, -.75, .62)); cyl(.34, .62, (.98, -.72, .31), mat('bdf', '#a8683a', .6, coat=.2)); cyl(.25, .16, (0, 0, .30), mat('clr', '#ff3a3a', .3, coat=.6), parent=ck, rot=(pi / 2, 0, 0)); cyl(.21, .17, (0, -.01, .30), mat('clw', '#ffffff', .5, emit=.1), parent=ck, rot=(pi / 2, 0, 0)); [ball((.10, .09, .07), (x * .16, 0, .57), mat('bgh', '#ffc93a', .3, .6), ck, (0, x * .5, 0)) for x in (1, -1)]; [cyl(.02, .10, (x * .15, 0, .05), mat('bgh', '#ffc93a', .3, .6), parent=ck) for x in (1, -1)]; hn = [empty((0, -.10, .30), ck) for _ in range(2)]; [box((.022, .012, l), (0, 0, l / 2 - .02), mat('clk', '#1a1a20', .5), parent=o) for o, l in zip(hn, (.17, .12))]; fill((0, -1.0, 1.4), 130); cam = Cam(36); Z = [text('Z', .18 + .05 * i, (0, 0, -9), mat('zz', '#ffffff', .4, emit=1.2), (pi / 2, 0, 0), None, .012) for i in range(3)]
    def f(t, D):
        w = ease((t - 1.45) / .12); ring = t > .95; look(r, .05 - .35 * w, .30 - .34 * w + .02 * math.sin(t * 3), .22 * (1 - w)); r.jaw.rotation_euler.x = .06 + .03 * math.sin(t * 4) + .34 * w; rbl(r, t, (), 1 + .18 * w, 1 - w); ck.rotation_euler.y = .16 * math.sin(t * 75) if ring else 0; ck.location.z = .62 + (.05 * abs(math.sin(t * 30)) if ring else 0); hn[0].rotation_euler.y = t * 26 if t < .95 else 0; hn[1].rotation_euler.y = t * 5 if t < .95 else -1.2
        for i, o in enumerate(Z): u = ((t + i * .35) % 1.05) / 1.05; o.location = (-.1 - .3 * u - .1 * i, -1.2, 1.75 + .7 * u) if t < 1.35 else (0, 0, -9)
        cam.put(lerp((.35, -4.7, 1.9), (.2, -4.2, 1.7), ease(t / D)), (.1, -.5, 1.22), None, .004 + .012 * ring, t)
    return f
def doc(face='happy', sk='#8a5a3c', hair='#1a1210', style='bun'): p = person(skin=sk, hair=hair, shirt='#ffffff', pants='#f4f4f8', shoes='#3a4a6a', style=style, face=face, scale=.98, head=1.32); lids(p); stand(p); g = mat('gls', '#1a2a4a', .3, coat=.5); [_torus(.062, .008, (q * .068, .165, .165), g, p['head'], (pi / 2, 0, 0)) for q in (1, -1)]; return p
def lab(c='#9adbe8'):
    sky(*DAY, .8); box((12, .1, 7), (0, 2.6, 3.5), mat('lbw', c, .85, emit=.08)); checker_ = checker('lbf', '#ffffff', '#cfe8f0', 1.4, .25, .5); box((12, 10, .1), (0, -2, -.05), checker_); S = mat('cpt', '#fff6e6', .7); [box((3.0, .3, .05), (x, 2.4, z), S) for x, z in ((-1.9, 3.3), (1.9, 3.7))]; R = random.Random(4); C = ('#ff5a8a', '#ffd23a', '#5ad07a', '#8a6af0', '#ff8a3a')
    for x0, z in ((-1.9, 3.33), (1.9, 3.73)): [(cyl(.10, .24, (x0 - 1.1 + .36 * i, 2.35, z + .12), mat('fl' + C[i % 5], C[i % 5], .1, coat=1, emit=.3), .05), cyl(.035, .14, (x0 - 1.1 + .36 * i, 2.35, z + .29), mat('flg', '#eaf6ff', .1, coat=1))) for i in range(7)]
    area((2.2, -3.6, 3.8), (0, 0, 1.8), 2.8, 230, '#fff4e4'); area((-2.6, -2.6, 2.8), (0, .4, 1.4), 2.2, 90, '#d8ecff')
def s_test():
    """The family test is a swab."""
    lab(); r = brenda(True, False); r.root.location = (-1.55, .35, 0); r.root.rotation_euler.z = pi / 2 - .35; p = doc(); place(p, .92, .25, pi / 2 + .35, 1.02); box((.8, .7, 1.0), (.92, .3, .5), mat('stl', '#ffb03a', .5, coat=.3), bevel=.04); box((.5, .5, .5), (1.05, -.25, .25), mat('stl2', '#ff8a3a', .5, coat=.3), bevel=.04); sw = empty(); cyl(.022, 1.0, (0, 0, .5), mat('swb', '#ffffff', .6), parent=sw); ball((.07, .07, .12), (0, 0, 1.0), mat('swc', '#ffffff', .95, sheen=.6), sw); cam = Cam(33)
    def f(t, D): k = ease((t - .25) / .35); look(r, .0, -.05 + .03 * math.sin(t * 10), 0); r.jaw.rotation_euler.x = .42; rbl(r, t, (.8,), 1.1); arm(p, 0, 1.35 + .1 * math.sin(t * 12) * k, .05, .25); arm(p, 1, .3, .1, .5); p['head'].rotation_euler = (.12, 0, 0); h = hnd(p, 0, .3); sw.location = h; tip = Vector((-.22, -.45, 2.66)) + Vector((.03, 0, .02)) * math.sin(t * 16) * k; sw.rotation_euler = (tip - h).to_track_quat('Z', 'Y').to_euler(); blink_p(p, t, (.5, 1.4)); cam.put(lerp((.15, -5.4, 2.0), (.1, -4.9, 2.1), ease(t / D)), (.02, 0, 2.02), None, .004, t)
    return f
def s_match():
    """A match."""
    lab('#c8b0f0'); r = brenda(True, False); r.root.location = (0, .5, 0); K = mat('mnk', '#2a2a3a', .4, coat=.4); S = mat('mns', '#0e2a4a', .3, emit=.5); g = empty((0, -1.35, 1.35)); box((1.75, .16, 1.25), (0, 0, 0), K, parent=g, bevel=.05); box((1.58, .17, 1.08), (0, -.01, 0), S, parent=g, bevel=.02); T = mat('mnt', '#ffffff', .5, emit=1.0); Gn = mat('mng', '#4af08a', .5, emit=1.3); text('FAMILY MATCH', .165, (0, -.10, .30), T, (pi / 2, 0, 0), g, .004); box((1.3, .02, .20), (0, -.10, .02), mat('mnb', '#1f4a7a', .5, emit=.3), parent=g); br = box((1, .03, .15), (0, -.11, .02), Gn, parent=g); tx = text('100%', .34, (0, -.10, -.40), Gn, (pi / 2, 0, 0), g, .008); cyl(.10, .8, (0, -1.35, .4), K); cyl(.45, .05, (0, -1.35, .03), K); G = glints(26, '#ffe14a', .03); cam = Cam(36)
    def f(t, D): k = ease(t / .45); w = max(.01, 1.26 * k); br.dimensions = (w, .03, .15); br.location.x = -.63 + w / 2; on = ease((t - .42) / .12); tx.scale = (max(.001, on * (1 + .08 * math.sin(t * 16))),) * 3; look(r, 0, .30 - .10 * on, .12 * math.sin(t * 7) * on); r.jaw.rotation_euler.x = .30 * on; rbl(r, t, (), 1 + .15 * on); r.b.location.z = 1.72 + .08 * abs(math.sin(t * 11)) * on; burst(G, (0, -1.5, 1.6), t, .45, 1.5, .8, .6); cam.put(lerp((.15, -5.9, 1.9), (0, -5.3, 1.9), ease(t / D)), (0, -1.2, 1.98), None, .004, t)
    return f
def s_rel():
    """Portraits of the relatives."""
    sky(*DAY, .8); box((9, .1, 8), (0, 1.0, 3), mat('pnw', '#e86a7a', .9, emit=.1)); [box((.10, .02, 8), (-3 + .6 * i, .94, 3), mat('pnl', '#f08a94', .9)) for i in range(11)]; GF = mat('gfr', '#ffc93a', .3, .5, coat=.4); area((2.0, -3.6, 4.0), (0, .5, 2.4), 2.6, 210, '#fff0dc'); area((-2.4, -2.6, 2.4), (0, .5, 2), 2.0, 70, '#ffe0f0')
    def frame_(x, z, w, h, c): box((w + .22, .12, h + .22), (x, .88, z), GF, bevel=.04); box((w, .14, h), (x, .86, z), mat('fbg' + c, c, .8, emit=.1))
    frame_(-.56, 3.12, .84, 1.05, '#8ad0f0'); frame_(.56, 2.98, .84, 1.50, '#ffe08a'); h = hen(0, .82); hp(h, -.56, .62, .15, 2.62); o = ostrich(.72); o['root'].location = (.56, .66, 1.50); [setattr(q, 'hide_render', True) for l, _ in o['legs'] for q in l.children]; o['b'].location.z = 1.22; T = dict(a=board([('CHICKEN', 1.0)], (.80, .17), (-.56, .40, 2.42), '#ffffff', 0, .125, '#3a2a3a', '#ffc93a'), b=board([('OSTRICH', 1.0)], (.80, .17), (.56, .20, 2.08), '#ffffff', 0, .125, '#3a2a3a', '#ffc93a')); r = brenda(True, False, size=.62); r.root.location = (0, -.05, -.45); r.root.rotation_euler.z = 0; cam = Cam(36)
    def f(t, D): k = ease((t - 1.5) / .3); hlive(h, t, 0, (.8, 2.0), .3 * math.sin(t * 2), .2 * math.sin(t * 2.6)); hflap(h, t, .25, 2); o['h'].rotation_euler = (0, .2 * math.sin(t * 2.2), .35 * math.sin(t * 1.9)); o['n'].rotation_euler.x = .06 * math.sin(t * 3); [setattr(e, 'scale', (1, 1, .1 if abs(t - 1.8) < .07 else 1)) for e in o['eyes']]; look(r, lerp(-.5, .5, k), -.45, 0); r.jaw.rotation_euler.x = .18; rbl(r, t, (1.4,)); cam.put(lerp((.05, -4.6, 2.3), (0, -4.2, 2.35), ease(t / D)), (.02, .5, 2.34), None, .003, t)
    return f
def micro(loc, yaw=0): g = empty(loc); g.rotation_euler.z = yaw; W = mat('mcw', '#f4f6fa', .3, coat=.6); K = mat('mck', '#2a3a5a', .4, coat=.4); box((.24, .30, .04), (0, 0, .02), K, parent=g, bevel=.01); tube([(0, .12, .04), (0, .17, .22), (0, .08, .40)], .032, W, g); cyl(.045, .26, (0, -.02, .38), W, parent=g, rot=(-.35, 0, 0)); cyl(.030, .10, (0, .05, .54), K, parent=g, rot=(-.35, 0, 0)); cyl(.022, .10, (0, -.07, .22), K, parent=g, rot=(-.35, 0, 0)); box((.16, .14, .02), (0, -.07, .13), K, parent=g); return g
def s_sci():
    """The real study."""
    from bones import bone
    lab('#a8d8b8'); p = doc(sk='#e0a882', hair='#8a4a24', style='messy'); q = doc('wow', '#6a4030', '#14100e'); place(p, -.52, .75, pi + .25); place(q, .55, .8, pi - .25); box((2.6, .9, .07), (0, 0, .82), mat('lbt', '#ffffff', .4, coat=.4), bevel=.02); [box((.07, .07, .8), (x, y, .4), mat('lbl', '#8a9ab0', .4)) for x in (1.15, -1.15) for y in (.35, -.35)]; B = mat('fbn', '#c8a478', .8, bump=.6, bump_scale=14, vary=.2); g = empty((0, -.10, 1.0)); bone((-.62, 0, 0), (.38, 0, .05), .085, B, g); micro((.78, -.12, .855), .5); t_ = board([('T. REX', 1.0)], (.42, .13), (-.25, -.36, .935), '#ffe08a', 0, .095, '#3a2a1a', '#c8894a'); cam = Cam(38)
    def f(t, D): arm(p, 0, .75, .1, .9); arm(p, 1, .8 + .05 * math.sin(t * 8), -.1, .8); arm(q, 0, .7, .0, .9); arm(q, 1, .8, .1, .8); p['head'].rotation_euler = (-.28, 0, .12 * math.sin(t * 2)); q['head'].rotation_euler = (-.28 + .1 * math.sin(t * 3), 0, -.1); blink_p(p, t, (.5, 1.3)); blink_p(q, t, (.9,)); cam.put(lerp((.12, -3.5, 1.75), (0, -3.0, 1.62), ease(t / D)), (0, .2, 1.30), None, .004, t)
    return f
AA = ('#ff5a6a', '#ffd23a', '#4ac8f0', '#6ad07a', '#b07af0', '#ff9a3a')
def s_prot():
    """Three strings of beads: same, nearly the same, less the same."""
    sky('#1a2a5a', '#243a74', '#2f4a8c', .9); box((9, .1, 9), (0, 1.2, 2), mat('ptw', '#22356e', .9, emit=.25)); area((1.8, -3.5, 3.6), (0, 0, 2), 2.6, 190, '#ffffff'); area((-2.2, -3, 1.6), (0, 0, 2), 2.0, 70, '#a8c8ff'); S = [0, 3, 1, 4, 2, 5, 0]; V = [S, [0, 3, 1, 4, 2, 5, 3], [0, 2, 1, 5, 2, 3, 3]]; Bs = []; n = 7; X = lambda i: -.90 + .30 * i; names = (('T. REX', '#ffffff'), ('CHICKEN', '#ffe08a'), ('ALLIGATOR', '#a8f08a')); rows_ = []; GR = mat('okg', '#4af08a', .4, emit=1.6); NR = mat('nog', '#5a6a9a', .5)
    for j, seq in enumerate(V):
        g = empty((0, 0, 2.95 - .68 * j)); rows_.append(g); tube([(X(0), 0, 0), (X(6), 0, 0)], .028, mat('strn', '#ffffff', .4), g); [Bs.append((ball(.125, (X(i), 0, 0), mat('aa' + AA[c], AA[c], .15, coat=1, emit=.18), g, seg=30), j, i, c == S[i])) for i, c in enumerate(seq)]; text(names[j][0], .15, (-1.02, -.02, .19), mat('ptn' + names[j][1], names[j][1], .5, emit=.9), (pi / 2, 0, 0), g, .005, 'LEFT')
    def f(t, D):
        for j, g in enumerate(rows_): k = ease((t - (.0, .5, 1.5)[j]) / .35); g.location.x = (1 - k) * 3.2
        for o, j, i, ok in Bs: u = t - ((0, .95, 1.95)[j] + .09 * i); q = max(0, 1 - abs(u - .1) / .14) if j and ok else 0; s = 1 + .35 * q; z = -.05 * ease(u / .2) if j and not ok else 0; o.scale = (s,) * 3; o.location.z = z; k = ease(u / .2) if j and not ok else 0; o.scale = (s * (1 - .42 * k),) * 3
        cam.put(lerp((.25, -5.2, 2.2), (-.05, -4.7, 2.25), ease(t / D)), (0, 0, 2.2), None, .003, t)
    cam = Cam(41); return f
def s_race():
    """Birds first. Alligators after."""
    daylight(); grass_(); hills_(); R = random.Random(6); forest([(s * R.uniform(6, 20), R.uniform(16, 40), 0) for s in (1, -1) for _ in range(10)], 5.5); box((3.6, 60, .05), (0, 20, .0), mat('trk', '#e0693a', .9, bump=.3, bump_scale=10)); [box((.06, 60, .06), (x, 20, .0), mat('trl', '#ffffff', .7)) for x in (-1.75, -.58, .58, 1.75)]; P = mat('cpt', '#fff6e6', .7); [cyl(.06, 2.9, (x, 0, 1.45), P) for x in (-1.95, 1.95)]; bn = board([('FINISH', 1.0)], (3.6, .55), (0, 0, 2.85), '#ffffff', 0, .42, '#1a1a20', '#e8303a'); C = (mat('ckb', '#1a1a20', .7), mat('ckw', '#ffffff', .7)); [box((.3, .3, .02), (-1.65 + .3 * i, .15 - .3 * j, .025), C[(i + j) % 2]) for i in range(12) for j in range(2)]; h = hen(0, .62); o = ostrich(.66); g = gator(.80); tp = box((3.8, .02, .10), (0, 0, .62), mat('tpr', '#ff3a5a', .6)); G = glints(30, '#ffe14a', .035); G2 = glints(20, '#ff5a8a', .035); fill((0, -1.5, 1.4), 180, -3.4); cam = Cam(30)
    def f(t, D):
        y = 3.2 - 3.6 * t if t < 1.15 else -.94 - .5 * ease((t - 1.15) / .4); hp(h, -.90, y); r = t < 1.3; hwalk(h, t if r else 0, 4.5, .9) if r else hlive(h, t, 0, (2.2,), 0, .2 * math.sin(t * 5)); hflap(h, t, 1 if r else .8, 6); h['root'].location.z = 0 if r else .16 * abs(math.sin(t * 7)); yo = y + .55; o['root'].location = (.0, yo, 0 if r else .05 * abs(math.sin(t * 7))); [setattr(l, 'rotation_euler', (.75 * math.sin(t * 20) * q * r, 0, 0)) for l, q in o['legs']]; o['n'].rotation_euler.x = .12 * math.sin(t * (40 if r else 6)); yg = 6.5 - 2.25 * t; yg = max(yg, -.6); g['root'].location = (1.15, yg, 0); g['root'].rotation_euler.z = .10 * math.sin(t * 9); [setattr(l, 'rotation_euler', (.6 * math.sin(t * 12) * q, 0, 0)) for l, q in g['legs']]; g['jaw'].rotation_euler.x = .25 + .12 * math.sin(t * 9); tp.location = (0, min(0, y - .25), .62 - 1.2 * ease((t - 1.0) / .3)); burst(G, (-1.0, -.9, 1.2), t, .95, 1.2, .9, .7); burst(G2, (.1, -.6, 1.6), t, 1.1, 1.2, .9, .7); cam.put(lerp((.3, -5.6, 1.35), (.05, -5.2, 1.5), ease(t / D)), (0, 0, 1.38), None, .006, t)
    return f
def s_show():
    """She arrives with flowers."""
    farm(seed=9); g = coop(None, False, (1.35, 3.2, 0), -.3); legs4(g); r = brenda(flowers=True); H = flock(5, lambda i, R: ((-1.0, -.45, .15, .75, 1.15)[i], (-2.3, -2.8, -2.45, -2.75, -2.2)[i], pi + .1 * (i - 2)), 3, .42); fill((0, -1, 2), 160); cam = Cam(32)
    def f(t, D): k = min(1, t / 1.25); y = lerp(4.2, .55, k); r.root.location = (-.25, y, 0); r.walk(t, 1.5, .5 * (1 - ease((t - 1.1) / .2))); e = ease((t - 1.2) / .25); r.head.rotation_euler.x += .22 * e; r.head.rotation_euler.y = .15 * e; r.jaw.rotation_euler.x = .05 + .2 * e; rbl(r, t, (1.6,)); st = abs(math.sin(2 * pi * 1.5 * t)) * (t < 1.2); [hlive(h, t, i, (), .1 * math.sin(t * 4 + i), 0, -.3 * ease(t / .6)) for i, h in enumerate(H)]; r.arms[0].rotation_euler.x = -.5 * e + .15 * math.sin(t * 9); cam.put((.15, -6.0, 1.15), (0, 0, 1.75), None, .006 + .03 * max(0, .25 - st), t)
    return f
def s_scream():
    """The chickens scream."""
    farm(seed=10); g = coop(None, False, (.3, 3.6, 0), .1); legs4(g); H = flock(7, lambda i, R: ((-.62, .02, .66, -.35, .40, -.95, 1.0)[i], (-1.0, -1.45, -1.05, -.2, -.1, .5, .6)[i], (-.2, 0, .2, .1, -.1, .3, -.3)[i]), 4, .52); F = feathers(34, 5); fill((0, -1.4, .6), 90, -3); cam = Cam(36); P0 = [tuple(h['root'].location) for h in H]
    def f(t, D): [(setattr(h['root'], 'location', (P0[i][0] + .25 * math.sin(t * 6 + i * 2), P0[i][1], 0)), hscream(h, t, i * 1.9, .42)) for i, h in enumerate(H)]; fly_(F, t + .15, .0, (0, -.9, .8), 1.5); cam.put(lerp((.1, -4.1, .85), (0, -3.6, .8), ease(t / D)), (0, -.6, .72), None, .02, t)
    return f
def s_faint():
    """The farmer faints."""
    farm(seed=11, barn=True); p = folk(0, 'wow', shirt='#e8443a', pants='#3a62a8'); strawhat(p); h = hen(1, .42); k0 = hen(0, .42); bk = empty(); lathe([(.10, 0), (.15, .22), (.145, .22), (.095, .01)], mat('bkt', '#a8b4c4', .3, .7), parent=bk); S = mat('crn', '#ffd23a', .6); R = random.Random(1); C = [(ball((.022, .018, .026), (0, 0, -9), S, seg=8), R.uniform(-1, 1), R.uniform(-1, .2), R.uniform(.5, 1.3)) for _ in range(30)]; hay = [box((1.4, .9, .55), (x, 1.35, z), mat('hay', '#f0c850', .95, bump=1, bump_scale=18, vary=.3), bevel=.05) for x, z in ((0, .27),)]; fill((0, -1, 1.2), 110); cam = Cam(36)
    def f(t, D):
        a = 1.25 * ease((t - .40) / .42) ** 1.4; b = .06 * math.sin((t - .85) * 20) * math.exp(-(t - .85) * 6) if t > .85 else 0; p['root'].location = (0, .1 + .18 * a, .15 * a); p['root'].rotation_euler = (a + b, 0, pi); k = ease(t / .2); [arm(p, i, lerp(.4, 2.5, k), lerp(.1, -.6, k), .3) for i in (0, 1)]; bl = ease((t - .35) / .1); [setattr(o, 'hide_render', bl < .5) for o in p['lids']]; u = max(0, t - .2); bk.location = (.55, -.5, max(0, .9 - 4.5 * u * u)); bk.rotation_euler = (0, 1.5 * ease(u / .4), 0)
        for o, x, y, v in C: w = t - .55; o.location = (.65 + x * .5 * min(w, .5) * 2, -.5 + y * .5 * min(w, .5) * 2, max(.03, .1 + v * 1.5 * w - 4.5 * w * w)) if w > 0 else (0, 0, -9)
        hp(h, -.62, -.6, 2.6); hlive(h, t, 0, (1.1,), 0, .3 * ease((t - .9) / .2), -.35 + .6 * ease((t - .5) / .3)); hp(k0, .95, -.1, -1.0 - 1.2); hlive(k0, t, 1, (.6,), 0, 0, -.2); cam.put(lerp((.2, -4.6, 1.25), (.1, -4.3, 1.15), ease(t / D)), (0, .2, 1.05), None, .005, t)
    return f
def s_walks():
    """One little hen walks up to very large feet."""
    farm(seed=12); r = brenda(flowers=True); r.root.location = (.30, 1.1, 0); r.root.rotation_euler.z = -.12; h = hen(2, .34); fill((0, -1, 1.2), 140); cam = Cam(30)
    def f(t, D): k = min(1, t / 1.5); x, y = lerp(-1.05, -.25, k), lerp(-2.9, -1.15, k); hp(h, x, y, pi - .42); hwalk(h, t if k < 1 else 0, 3.4); hlive(h, t, 0, (), 0, 0, -.55 * ease((t - 1.3) / .25)); look(r, -.12, .30 + .12 * ease(t / 1.2), .05); r.jaw.rotation_euler.x = .04; rbl(r, t, (.7, 1.5)); cam.put(lerp((-.75, -5.6, .42), (-.45, -5.0, .50), ease(t / D)), (.05, 0, 1.52), None, .004, t)
    return f
def s_scratch():
    """She scratches the dirt."""
    farm(seed=13); h = hen(2, .62); C = clods(24, 3); fill((0, -1, .6), 70, -3); cam = Cam(42); hp(h, .05, 0, pi / 2 - .5)
    def f(t, D):
        u = (t * 3.1) % 1; i = int(t * 3.1) % 2; [setattr(l, 'rotation_euler', ((-.7 + 1.6 * ease(u / .45) if u < .45 else .9 * (1 - ease((u - .45) / .4)) - .0) if j == i else 0, 0, 0)) for j, (l, _) in enumerate(h['legs'])]; h['b'].rotation_euler.x = .22; h['b'].location.z = .30 + .03 * abs(math.sin(u * pi)); hlive(h, t, 0, (.9,), 0, 0, .25); d = pi / 2 - .5; kick([(o, a, b, z) for o, a, b, z in C], t, (.10, .42, .74, 1.06), (-.12, .08, .05), .028, .45, 1.5)
        for o, *_ in C:
            if o.location.z > -5: o.location.x -= .55 * (o.location.y - .08)
        cam.put(lerp((.15, -2.5, .62), (.05, -2.25, .58), ease(t / D)), (.0, 0, .44), None, .005, t)
    return f
def s_bscratch():
    """Brenda scratches the dirt."""
    farm(seed=14); r = brenda(flowers=False); r.root.rotation_euler.z = pi / 2 - .5; r.root.location = (.15, .3, 0); C = clods(46, 4); h = hen(2, .34); hp(h, 1.15, -1.25, .5); fill((0, -1, 1.6), 160); cam = Cam(30)
    def f(t, D):
        u = (t * 1.9) % 1; i = int(t * 1.9) % 2
        for j in (0, 1): a = (-.55 + 1.35 * ease(u / .4) if u < .4 else .80 * (1 - ease((u - .4) / .5))) if j == i else 0; r.legs[j].rotation_euler.x = a; r.sh[j].rotation_euler.x = .35 * max(0, a)
        r.b.rotation_euler = (.14, .05 * (1 if i else -1) * math.sin(u * pi), 0); r.b.location.z = 1.70; look(r, -.25, .40, 0); r.jaw.rotation_euler.x = .10; rbl(r, t, (.8,)); kick(C, t, (.14, .20, .66, .72, 1.19, 1.25), (-.25, .2, .12), .085, 1.0, 3.2)
        for o, *_ in C:
            if o.location.z > -5: o.location.x -= .7 * (o.location.y - .2)
        k = 1 if t > .2 else 0; hlive(h, t, 0, (.5,), .5 + .2 * math.sin(t * 3), .1, -.3); q = max(0, math.sin((u - .1) * pi * 1.4)) if u > .1 else 0; h['root'].location.z = .10 * q; cam.put((.1, -6.0, 1.45), (0, 0, 1.55), None, .01 + .04 * (.1 < u < .35), t)
    return f
def s_tilt():
    """She tilts her head."""
    farm(seed=15); h = hen(2, .66); fill((0, -1, .7), 70, -3); cam = Cam(48); hp(h, 0, 0, .12)
    def f(t, D): k = ease((t - .30) / .16); hlive(h, t, 0, (.95,), 0, .62 * k, 0); cam.put(lerp((.05, -2.35, .74), (0, -2.1, .76), ease(t / D)), (.0, -.15, .60), None, .003, t)
    return f
def s_btilt():
    """Brenda tilts hers; the hat slides."""
    farm(seed=16); r = brenda(); fill((0, -1.2, 2.7), 130); cam = Cam(40)
    def f(t, D): k = ease((t - .35) / .30); look(r, 0, .10, .55 * k); s = ease((t - .75) / .2); r.hat.rotation_euler.y = .30 * s; r.hat.location = (.12 * s, -.02, .47 - .02 * s); r.jaw.rotation_euler.x = .05 + .05 * k; rbl(r, t, (.25, 1.15), 1.08); cam.put(lerp((.05, -5.0, 2.45), (0, -4.6, 2.5), ease(t / D)), (.05 * k, -.9, 2.50), None, .003, t)
    return f
def heart(par, s, m): g = empty((0, 0, -9), par); [ball((.30 * s, .12 * s, .42 * s), (q * .17 * s, 0, 0), m, g, (0, q * .70, 0), 24) for q in (1, -1)]; return g
def s_aunt():
    """Oh. It's Aunt Brenda."""
    farm(seed=17); r = brenda(flowers=True); r.root.location = (.45, 1.05, 0); H = flock(6, lambda i, R: ((-.62, -1.10, -.20, .55, 1.12, -.85)[i], (-1.55, -1.0, -2.35, -2.2, -1.5, -.1)[i], pi + (-.5, -.8, -.1, .2, .7, -1.0)[i]), 6, .44); hh = hen(2, .44); Hm = mat('hrt', '#ff3a6a', .3, coat=.6, emit=.6); HR = [heart(None, .32, Hm) for _ in range(6)]; fill((0, -1, 1.6), 160); cam = Cam(33)
    def f(t, D):
        k = ease(t / .5); r.b.rotation_euler.x = .30 * k; r.b.location.z = 1.72 - .15 * k; look(r, -.25, .12 * k, .1 * math.sin(t * 5)); r.jaw.rotation_euler.x = .15 + .05 * math.sin(t * 8); rbl(r, t, (), 1, .75 * ease((t - .5) / .2)); hp(hh, .28, -1.55, pi - .15, 1.0 * 0); [(hflap(h, t, .8, 5, i), hlive(h, t, i, (), .2 * math.sin(t * 6 + i), .2 * math.sin(t * 5 + i), -.35), setattr(h['root'].location, 'z', .22 * abs(math.sin(t * 7 + i * 1.3)))) for i, h in enumerate(H)]; hlive(hh, t, 0, (), 0, .1, -.5); hflap(hh, t, .9, 5)
        for i, o in enumerate(HR): u = ((t * .8 + i / 6) % 1); o.location = (-1.0 + .42 * i + .08 * math.sin(t * 4 + i), -1.3, 2.1 + 1.3 * u); o.scale = (min(1, 4 * u) * (1 - ease((u - .75) / .25)) + .001,) * 3
        cam.put(lerp((-.2, -6.0, 1.3), (-.05, -5.5, 1.4), ease(t / D)), (.0, 0, 1.55), None, .004, t)
    return f
def nest(R0=1.55, H_=.62, n=420, seed=2, loc=(0, 0, 0)):
    R = random.Random(seed); g = empty(loc); M = [mat('nst%d' % i, c, .95, vary=.2) for i, c in enumerate(('#e0b050', '#c8923a', '#f0cc78', '#a8742e'))]
    for i in range(n): a = R.uniform(0, 2 * pi); z = R.uniform(.02, H_); r = R0 * (.84 + .22 * z / H_) + R.uniform(-.14, .14); L = R.uniform(.3, .6) / R0; tube([(r * math.cos(a + q * L), r * math.sin(a + q * L), z + R.uniform(-.07, .07)) for q in (-1, 0, 1)], R.uniform(.018, .032), M[i % 4], g)
    ball((R0 * .95, R0 * .95, H_ * .75), (0, 0, .08), M[1], g); return g
def s_nest():
    """One very large nest."""
    farm('day', seed=18); nest(1.7, .66); r = brenda(True, False); r.root.location = (.12, .55, -.98); H = [hen(i, .42) for i in range(8)]; E = mat('egg', '#fff4e0', .4, coat=.2, sss=.1); [ball((.13, .13, .17), (x, y, .62), E, rot=(.3 * i, .4, 0), seg=22) for i, (x, y) in enumerate(((-.98, -.85), (-.72, -1.05), (.78, -1.0), (1.05, -.75)))]; fill((0, -1.2, 1.6), 150); cam = Cam(34); P = ((-1.18, -1.05, .66, .3), (-.42, -1.42, .62, .1), (.38, -1.45, .62, -.1), (1.22, -.98, .66, -.35), (-1.38, -.2, .70, .6), (1.42, -.1, .70, -.6)); [hp(h, x, y, w, z) for h, (x, y, z, w) in zip(H, P)]; [setattr(q, 'hide_render', True) for h in H[:6] for l, _ in h['legs'] for q in l.children]; [setattr(h['root'].location, 'z', h['root'].location.z - .10) for h in H[:6]]; H[6]['root'].parent = r.hat; hp(H[6], 0, 0, .2, .18); [setattr(q, 'hide_render', True) for l, _ in H[6]['legs'] for q in l.children]; H[7]['root'].parent = r.b; hp(H[7], .0, .62, 1.0, .52)
    def f(t, D): b = .5 + .5 * math.sin(t * 2.4); r.b.location.z = 1.72 + .02 * b; look(r, .08 * math.sin(t * 1.5), .12 + .03 * b, .06 * math.sin(t * 2)); r.jaw.rotation_euler.x = .03; rbl(r, t, (), 1, .88 if t < 1.4 else .88 * (1 - ease((t - 1.4) / .15))); [hlive(h, t, i, (.6 + .2 * i,), .3 * math.sin(t * 1.8 + i), .2 * math.sin(t * 2.3 + i * 2)) for i, h in enumerate(H)]; cam.put(lerp((.2, -4.6, 1.9), (0, -6.1, 2.1), ease(t / D)), (0, -.2, 1.35), None, .003, t)
    return f
def s_cta():
    """Call your family."""
    farm('gold', seed=19); r = brenda(True, True); r.root.rotation_euler.z = -.12; h = hen(2, .40); h['root'].parent = r.hat; hp(h, 0, 0, .15, .18); ph = empty((-.03, -.30, -.16), r.arms[0]); M = mat('phn', '#ff3a4a', .25, coat=.8); tube([(-.02, 0, -.14), (0, -.06, 0), (-.02, 0, .14)], .035, M, ph); [cyl(.055, .05, (-.01, .03, z), M, .045, ph, (pi / 2, 0, 0)) for z in (-.14, .14)]; ph.scale = (1.5,) * 3; H = [hen(i, .44) for i in (0, 1, 3)]; [hp(q, x, y, w) for q, (x, y, w) in zip(H, ((-.95, -1.7, .25), (.95, -1.75, -.25), (.15, -2.3, 0)))]; fill((0, -1.2, 2.2), 170); cam = Cam(34)
    def f(t, D): r.arms[0].rotation_euler = (-.9, 0, .1); look(r, -.12 + .06 * math.sin(t * 2), .14 + .04 * math.sin(t * 7), .16); r.jaw.rotation_euler.x = .09 + .08 * math.sin(t * 13) * (math.sin(t * 2.7) > -.3); rbl(r, t, (.8, 2.1)); r.arms[1].rotation_euler.x = .3 * math.sin(t * 5); hlive(h, t, 0, (1.3,), .4 * math.sin(t * 2), .2 * math.sin(t * 3)); [hlive(q, t, i, (.5 + .6 * i,), .2 * math.sin(t * 2 + i), .35 * math.sin(t * 1.8 + 2 * i)) for i, q in enumerate(H)]; cam.put(lerp((.25, -5.9, 1.7), (.1, -5.3, 1.85), ease(t / D)), (0, -.5, 1.90), None, .004, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
