"""Episode: She Powered Her House With Hamsters.  Usage: python hamster.py SHOT OUT_DIR [first] [last] [step] [--draft]
Mia faces +Y at yaw 0 (pi = towards the camera). Hamsters face -Y at yaw 0 (pi / 2 = screen right)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from kit2 import forest, Copies
from penguin import paint, board
from bees import face_
from tooth import glints, burst, gold, place, hnd, fill
FPS = 24
SHOTS = {'full': 3.292, 'out': 2.417, 'bill': 2.333, 'biscuit': 1.792, 'night': 1.667, 'wire': 3.042, 'tiny': 2.417, 'working': 1.042, 'math': 1.625, 'need': 2.75, 'once': 3.583, 'gets': 0.917, 'shelves': 1.167, 'switch': 1.292, 'lights': 0.583, 'fridge': 0.708, 'music': 0.958, 'glory': 1.833, 'snack': 2.042, 'alldo': 1.167, 'day': 4.167, 'fifty': 3.708, 'pays': 1.458, 'cta': 3.292}
FAST = {'full', 'night', 'once', 'shelves', 'music', 'glory', 'working'}
# ---------- cast ----------
COLS = ('#e89a4a', '#f6e4c8', '#b87a4e', '#d8b48a')
def hamster(i=0, s=.30, blinks=True):
    """Round, about 1 unit tall at s = 1, standing on z = 0. Legs swing with hrun()."""
    g = empty(name='ham'); g.scale = (s,) * 3; b = empty(parent=g); C = rgb(COLS[i % 4])[:3]; W = rgb('#fff6e6')[:3]; K = COLS[i % 4]; M = mat('hmf' + K, K, .9, sheen=.6); P = mat('hmp', '#f4a0a8', .5)
    o = blob([((0, .22, .40), (.34, .36, .33)), ((0, .48, .34), (.27, .22, .26)), ((0, -.12, .50), (.30, .28, .30))], .035, 6, 'hmb'); paint(o, lambda c: _mix(C, W, _ss(.30, .16, c.z + .10 * max(0, -c.y))), 'hmm' + K, .9); o.parent = b
    h = empty((0, -.34, .62), b); ball((.29, .26, .27), (0, 0, 0), M, h, seg=30); [ball((.16, .13, .14), (q * .15, -.13, -.10), mat('hmw', '#fff6e6', .9, sheen=.5), h, seg=20) for q in (1, -1)]; ball((.038, .03, .028), (0, -.268, -.02), P, h, seg=12); pu, ey = face_(h, .27, .0); [ball((.030, .012, .045), (q * .020, -.255, -.155), mat('hmt', '#ffffff', .4), h, seg=10) for q in (1, -1)]; [(ball((.095, .045, .10), (q * .19, .02, .22), M, h, (0, q * .4, 0), 18), ball((.062, .03, .068), (q * .19, -.018, .22), P, h, (0, q * .4, 0), 14)) for q in (1, -1)]; L = []
    for q in (1, -1):
        for y in (-.16, .42): a = empty((q * .19, y, .20), b); ball((.065, .09, .10), (0, 0, -.05), M, a, seg=14); ball((.06, .10, .035), (0, -.04, -.155), P, a, seg=14); L.append((a, q * (1 if y < 0 else -1)))
    ball(.06, (0, .70, .34), M, b, seg=12); return dict(root=g, b=b, h=h, legs=L, eyes=ey, pup=pu)
def hrun(h, t, f=5.5, a=.8): s = math.sin(2 * pi * f * t); [setattr(l, 'rotation_euler', (a * s * q, 0, 0)) for l, q in h['legs']]; h['b'].location.z = .07 * abs(s); h['b'].rotation_euler.x = .05 * math.sin(4 * pi * f * t); h['h'].rotation_euler.x = -.06 * math.sin(4 * pi * f * t)
def hbl(h, t, T, sh=0): k = max([max(0, 1 - abs(t - b) / .09) for b in T] + [sh]); [setattr(e, 'scale', (1, 1, max(.07, 1 - k))) for e in h['eyes']]
def hput(h, x, y, z, yaw=0): h['root'].location = (x, y, z); h['root'].rotation_euler.z = yaw
def wheel(r=.30, col='#3ab8e8', par=None, w=.26):
    """Axle along Y. Returns (stand, spinning rig); the floor of the wheel is at z = .04 of the stand."""
    g = empty(parent=par); M = mat('whl' + col, col, .35, coat=.5); S = mat('whs', '#f4f6f8', .4, coat=.3); s = empty((0, 0, r + .04), g); [_torus(r, .014, (0, q * w / 2, 0), M, s, (pi / 2, 0, 0)) for q in (1, -1)]; n = 26; [box((.05, w, .010), (r * math.sin(a), 0, r * math.cos(a)), M, (0, a, 0), s) for a in np.linspace(0, 2 * pi, n, endpoint=False)]; [box((2 * r, .012, .022), (0, w / 2, 0), M, (0, a, 0), s) for a in (0, pi / 3, 2 * pi / 3)]; cyl(.03, .05, (0, w / 2 + .02, 0), S, parent=s, rot=(pi / 2, 0, 0)); tube([(-r * .75, w / 2 + .05, .0), (0, w / 2 + .05, r + .04), (r * .75, w / 2 + .05, .0)], .016, S, g); box((r * 1.9, w + .10, .03), (0, .03, .0), S, parent=g, bevel=.01); return g, s
def unit(i, ph, sz=.30):
    """A hamster in a wheel, as an instance source that can still be animated."""
    g, s = wheel(.28, ('#3ab8e8', '#ff6a8a', '#7ad05a', '#ffc83a')[i % 4]); h = hamster(i, .36 * sz / .30); h['root'].parent = g; hput(h, 0, 0, .05, pi / 2 - .55); return dict(g=g, s=s, h=h, ph=ph, c=Copies(g))
def turn(U, t, k=1): [(setattr(u['s'], 'rotation_euler', (0, -(t * 11 * k + u['ph']), 0)), hrun(u['h'], t * k + u['ph'] * .13, 5.5 + .5 * (i % 2))) for i, u in enumerate(U)]
def mia(face='happy'): p = person(skin='#d99a70', hair='#3a1f16', shirt='#ffc23a', pants='#3a6a9a', shoes='#ffffff', style='long', face=face, scale=.96, head=1.34); lids(p); stand(p); return p
# ---------- places ----------
def room(k='day', win=True, back=2.6):
    N = k == 'night'; expo(.45 if not N else .55); sky(*((NIGHT if N else DAY)), .55 if N else .8); W = mat('rmw', '#7ad8c8', .85, bump=.1, bump_scale=8, emit=0 if N else .16); box((9, .1, 7), (0, back, 3.5), W); box((9, .05, .14), (0, back - .06, .07), mat('rms', '#ffffff', .6)); [box((.30, 9, .05), (-3.6 + .31 * i, -1.2, -.025), mat('rmf%d' % (i % 3), ('#c89058', '#b8824c', '#d49c64')[i % 3], .5, bump=.2, bump_scale=6, coat=.25, vary=.12)) for i in range(25)]; cyl(1.25, .02, (0, -.2, .012), mat('rug', '#ff8a6a', .95, sheen=.5)); cyl(.95, .024, (0, -.2, .013), mat('rg2', '#ffd8a0', .95, sheen=.5))
    if win:
        X = -1.15; box((1.3, .06, 1.3), (X, back - .05, 1.95), mat('wfr', '#ffffff', .5), bevel=.02); box((1.1, .05, 1.1), (X, back - .07, 1.95), mat('wsk', '#0e1c44' if N else '#9ad4ff', .3, emit=.5 if N else .9)); [box(s, (X, back - .1, 1.95), mat('wfr', '#ffffff', .5)) for s in ((.05, .04, 1.1), (1.1, .04, .05))]; N and nosh(ball((.16, .02, .16), (X + .22, back - .11, 2.2), mat('wmn', '#fff6d0', .5, emit=2), seg=20))
        [ball((.16, .05, .75), (X + q * .78, back - .12, 1.95), mat('cur', '#ff6a8a', .9, sheen=.5), seg=20) for q in (1, -1)]
    if N: area((1.9, -3.2, 2.9), (0, .2, .9), 2.4, 34, '#8aa8ff'); area((-2.4, -2, 2.4), (0, .5, .8), 1.6, 12, '#ffc890')
    else: area((1.9, -3.4, 3.0), (0, .2, 1.1), 2.6, 190, '#fff0dc'); area((-2.4, -2.2, 2.6), (0, .6, 1), 2.0, 70, '#d8e8ff')
def shelfwall(U, x0, x1, y, rows, yaw=0, step=.72, sh=.74, z0=.12, seed=1, off=(0, 0)):
    """Shelves from x0 to x1 along a wall at y, turned by yaw about the origin."""
    R = random.Random(seed); g = empty((off[0], off[1], 0)); g.rotation_euler.z = yaw; M = mat('shl', '#f2e6d0', .6, bump=.15, bump_scale=6); w = x1 - x0
    for r in range(rows):
        z = z0 + sh * r; box((w + .1, .46, .04), ((x0 + x1) / 2, y, z - .03), M, parent=g, bevel=.01); n = int(w / step)
        for i in range(n): u = R.choice(U); u['c'].add((x0 + step * (i + .5) + (w - n * step) / 2, y - .05, z), 0, 1, g)
    [box((.05, .46, sh * rows + .1), (x, y, z0 + sh * rows / 2), M, parent=g) for x in (x0 - .03, x1 + .03)]; return g
def hamsterium(seed=1, rows=5):
    U = [unit(i, i * 1.7) for i in range(4)]; shelfwall(U, -2.15, 2.15, 2.25, rows, seed=seed); shelfwall(U, -2.6, 2.1, 0, rows, -pi / 2, seed=seed + 1, off=(2.28, .2)) ; shelfwall(U, -2.1, 2.6, 0, rows, pi / 2, seed=seed + 2, off=(-2.28, .2)); return U
def lamp2(x, y, h=1.55, on=True): g = empty((x, y, 0)); cyl(.15, .04, (0, 0, .02), mat('lmb', '#5a4a3a', .5), parent=g); cyl(.018, h, (0, 0, h / 2), mat('lmb', '#5a4a3a', .5), parent=g); m = mat('lms', '#ffe0a0', .7, emit=2.2 if on else .05); lathe([(.24, h - .08), (.15, h + .24), (.145, h + .24), (.235, h - .08)], m, parent=g, seg=36); return g
def billp(par=None, s=1.0, tot='$164.00'): g = empty(parent=par); g.scale = (s,) * 3; box((.42, .012, .58), (0, 0, 0), mat('blp', '#ffffff', .8, emit=.05), parent=g); K = mat('blk', '#2a2a38', .7); text('ELECTRIC', .068, (0, -.009, .21), mat('blh', '#e8303a', .6), (pi / 2, 0, 0), g, .002); [box((.30 - .05 * (i % 2), .004, .012), (-.02, -.008, .11 - .045 * i), mat('bll', '#b8bcc8', .8), parent=g) for i in range(4)]; text('OUCH', .115, (0, -.009, -.17), K, (pi / 2, 0, 0), g, .003); return g
# ---------- shots ----------
def s_full():
    """Hook: every wall is hamsters."""
    room(win=False); U = hamsterium(1, 5); p = mia(); lamp2(1.35, 1.3); cam = Cam(28)
    def f(t, D): turn(U, t); place(p, 0, .35, pi + .25 * math.sin(t * 1.4)); k = ease((t - .5) / .3); [arm(p, i, lerp(.1, 2.3, k), lerp(.1, -.55, k), lerp(.2, .35, k)) for i in (0, 1)]; p['head'].rotation_euler = (.08, 0, .2 * math.sin(t * 2)); blink_p(p, t, (.8, 2.0)); cam.put(lerp((.2, -3.3, 1.5), (-.1, -5.6, 1.9), ease(t / D)), (0, .6, lerp(1.45, 1.65, ease(t / D))), None, .008, t)
    return f
def s_out():
    """And the lights go out."""
    expo(.75); sky('#0a1230', '#142450', '#1c3060', .55); W = mat('rmw', '#3a6a68', .9); box((9, .1, 4.4), (0, 2.6, 2.1), W); box((9, 9, .05), (0, -1, -.025), mat('rdk', '#5a4230', .6, coat=.2)); U = hamsterium(3, 5); p = mia('wow')
    l = spot((0, 0, 0), (0, 0, 0), 260, '#fff0c0', .5, .03); fl = empty(); cyl(.03, .17, (0, 0, 0), mat('flb', '#e8303a', .4, coat=.5), parent=fl, rot=(pi / 2, 0, 0)); cyl(.045, .05, (0, .10, 0), mat('flh', '#f4f4f4', .4), .05, fl, (pi / 2, 0, 0)); key = area((1.6, -3.0, 2.8), (0, .2, 1.1), 2.2, 120, '#ffe8c8'); cold = area((-1.4, -3.0, 2.4), (0, .3, 1.1), 2.2, 75, '#7aa4ff'); cam = Cam(32)
    def f(t, D):
        on = t < .28 or .36 < t < .42; key.data.energy = 150 if on else 0; turn(U, min(t, .5) + .25 * ease((t - .5) / .6)); place(p, 0, .2, pi); a = .6 * math.sin((t - .9) * 2.6) * ease((t - .9) / .3); arm(p, 0, 1.0, -.25, 1.0); arm(p, 1, .9, .3, 1.4); h = hnd(p, 0, .3); fl.location = h; fl.rotation_euler = (1.25, 0, 0); aim(l, h + Vector((0, -.10, .12)), (0, .1, 1.62)); l.data.energy = 0 if t < .9 else 42; p['head'].rotation_euler = (0, 0, .5 * a); blink_p(p, t, (.45, .55, 1.7)); cam.put(lerp((.05, -4.6, 1.6), (.0, -4.0, 1.55), ease(t / D)), (0, .3, 1.42), None, .006, t)
    return f
def s_bill():
    """It started with a letter."""
    room(); p = mia('sad'); b = billp(None, 1.25); lamp2(1.3, 1.9); cam = Cam(42)
    def f(t, D): place(p, 0, 0, pi); k = ease((t - .9) / .15); [arm(p, i, 1.05 - .35 * k, -.12, .75) for i in (0, 1)]; h = (hnd(p, 0) + hnd(p, 1)) / 2; b.location = (0, h.y - .09, h.z - .02 - .30 * k); b.rotation_euler = (-.12, .02 * math.sin(t * 20) * k, 0); p['head'].rotation_euler = (-.20 * (1 - k) + .05 * k, .10 * k, 0); blink_p(p, t, (.85, 1.6, 1.75)); cam.put(lerp((.05, -3.4, 1.55), (0, -2.8, 1.5), ease(t / D)), (0, 0, lerp(1.22, 1.30, k)), None, .005 + .01 * k, t)
    return f
def table(x=0, y=0, w=1.7, h=.74): T = mat('tbt', '#f0a45a', .5, bump=.2, bump_scale=6, coat=.3); box((w, .8, .06), (x, y, h), T, bevel=.02); [cyl(.035, h, (x + q * (w / 2 - .12), y + r * .28, h / 2), T) for q in (1, -1) for r in (1, -1)]; return h + .03
def s_biscuit():
    """One hamster."""
    room(); h0 = table(0, .1); h = hamster(0, .48); p = mia(); place(p, .05, .95, pi); tg = board([('BISCUIT', 1.0)], (.50, .13), (.34, -.14, h0 + .10), '#ffffff', 0, .085, '#e8703a', '#ff8a4a'); G = glints(8); cam = Cam(46); S = mat('sds', '#4a3a20', .6); sd = ball((.030, .018, .045), (0, 0, 0), S, seg=12)
    def f(t, D): hput(h, -.20, -.10, h0, .1); hbl(h, t, (.5, 1.35)); w = abs(math.sin(t * 16)); h['h'].rotation_euler = (-.05 + .05 * w, .12 * math.sin(t * 2.2), 0); sd.location = (-.20 + .02, -.10 - .44, h0 + .25 + .01 * w); [setattr(l, 'rotation_euler', (-1.2, 0, 0)) for i, (l, _) in enumerate(h['legs']) if i % 2 == 0]; [arm(p, i, .75, -.15, 1.9) for i in (0, 1)]; p['head'].rotation_euler = (-.28, .10, .1); blink_p(p, t, (1.0,)); cam.put(lerp((.02, -2.8, 1.35), (.02, -2.3, 1.30), ease(t / D)), (.03, .1, 1.12), None, .004, t)
    return f
def s_night():
    """Squeak, squeak, squeak."""
    room('night'); h0 = table(0, -.1); g, s = wheel(.36, '#3ab8e8', None, .34); g.location = (0, -.15, h0); h = hamster(0, .47); cam = Cam(44); L = mat('spl', '#fff6d0', .5, emit=1.6); S = [nosh(box((.22, .008, .010), (0, 0, -9), L)) for _ in range(6)]; pt((0, -1.3, 1.6), 9, '#ffd8a0', .3)
    def f(t, D): s.rotation_euler.y = -t * 13; hput(h, .0, -.15, h0 + .055, pi / 2 - .6); hrun(h, t, 6, .9); hbl(h, t, (.9,)); [setattr(o, 'location', (-.55 - .35 * ((t * 3.1 + i * .37) % 1), -.2, h0 + .12 + .11 * i)) for i, o in enumerate(S)]; cam.put(lerp((.25, -2.4, 1.35), (.1, -1.95, 1.28), ease(t / D)), (-.02, 0, 1.18), None, .006, t)
    return f
def bulb(par=None, s=1.0):
    g = empty(parent=par); g.scale = (s,) * 3; m = mat('blb', '#fff2b0', .1, coat=1, emit=.0); o = lathe([(0, .30), (.06, .29), (.10, .24), (.115, .18), (.10, .12), (.05, .06), (.045, .02), (0, .02)], m, parent=g, seg=40); cyl(.045, .07, (0, 0, .0), mat('blc', '#b8c0c8', .3, .7), parent=g); box((.20, .16, .05), (0, 0, -.06), mat('bls', '#8a5a34', .5), parent=g, bevel=.01); return g, m
def glowb(m, k): p = m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Strength'].default_value = k; p.inputs['Emission Color'].default_value = rgb('#ffd84a')
def rigset(h0, bx=.52): g, s = wheel(.34, '#3ab8e8', None, .32); g.location = (-.34, 0, h0); h = hamster(0, .44); b, m = bulb(None, 1.15); b.location = (bx, -.02, h0 + .10); w = tube([(-.34, .22, h0 + .36), (-.05, .28, h0 + .10), (.15, .12, h0 + .03), (.35, .06, h0 + .02), (bx - .1, 0, h0 + .03)], .012, mat('wr', '#e8303a', .5, coat=.4)); return g, s, h, b, m, w
def s_wire():
    """One wire, one wheel."""
    room(); h0 = table(0, 0); g, s, h, b, m, w = rigset(h0); p = mia(); cam = Cam(44); G = glints(8, '#8ae8ff')
    def f(t, D): place(p, .22, .62, pi); u = ease((t - 1.5) / .25); s.rotation_euler.y = -.3 * math.sin(t * 3); hput(h, -.34, -.02, h0 + .05, pi / 2 - .6 - .5 * ease((t - .4) / .3)); hbl(h, t, (.5, 1.1, 1.9)); h['h'].rotation_euler = (0, .2 * math.sin(t * 2), .2); arm(p, 0, lerp(1.15, .9, u), .10, .55 + .08 * math.sin(t * 12) * (1 - u)); arm(p, 1, 1.0, -.15, .8); p['head'].rotation_euler = (-.26, .0, -.12); w.scale = (1, 1, 1); glowb(m, 0); burst(G, (.42, -.1, h0 + .12), t, 1.5, .25, .4); blink_p(p, t, (.8, 1.9)); cam.put(lerp((.10, -3.6, 1.5), (.06, -3.1, 1.45), ease(t / D)), (.04, .2, 1.18), None, .005, t)
    return f
def s_tiny():
    """Half a watt."""
    room('night'); h0 = table(0, 0); g, s, h, b, m, w = rigset(h0, .44); l = pt((.44, -.05, h0 + .34), 0, '#ffd060', .06); cam = Cam(50); G = glints(10)
    def f(t, D): k = ease((t - .45) / .4) * (.75 + .25 * math.sin(t * 19) * math.sin(t * 7)); glowb(m, 7 * k); l.data.energy = 14 * k; s.rotation_euler.y = -t * 12; hput(h, -.34, -.02, h0 + .05, pi / 2 - .6); hrun(h, t, 5.6, .9); hbl(h, t, (1.2,)); burst(G, (.44, -.2, h0 + .32), t, .5, .3, .5); cam.put(lerp((.10, -3.2, 1.35), (.06, -2.75, 1.28), ease(t / D)), (.03, 0, 1.10), None, .004, t)
    return f
def s_working():
    """It's working!"""
    room('night'); p = mia(); h0 = table(0, -.55, 1.5, .66); b, m = bulb(None, 1.2); b.location = (.42, -.6, h0 + .1); glowb(m, 7); pt((.42, -.75, h0 + .5), 22, '#ffd060', .08); h = hamster(0, .42); pt((0, -1.8, 2.0), 30, '#ffd8a0', .4); G = glints(14); cam = Cam(40)
    def f(t, D): j = abs(math.sin(t * 9)); place(p, -.05, .2, pi, .16 * j); [arm(p, i, 2.7, -.55, .15 + .2 * j) for i in (0, 1)]; p['head'].rotation_euler = (.1, 0, 0); hput(h, -.38, -.62, h0 + .06 * abs(math.sin(t * 9 + 1)), .15); [setattr(l, 'rotation_euler', (-2.2, 0, 0)) for i, (l, _) in enumerate(h['legs']) if i % 2 == 0]; hbl(h, t, (.7,)); burst(G, (0, -.3, 1.9), t, .05, .8, .7); blink_p(p, t, (.6,)); cam.put(lerp((.05, -3.9, 1.5), (0, -3.5, 1.5), t / D), (0, 0, 1.34), None, .008, t)
    return f
def chalk(x=0, y=1.7): box((2.5, .08, 1.9), (x, y, 1.95), mat('cbd', '#b8824c', .6), bevel=.03); box((2.34, .09, 1.74), (x, y - .01, 1.95), mat('cbg', '#1f5a48', .9, bump=.2, bump_scale=4)); return lambda s, z, sz=.2, xx=0, c='#ffffff', al='CENTER': text(s, sz, (x + xx, y - .065, z), mat('chk' + c, c, .9, emit=.45), (pi / 2, 0, 0), None, .002, al)
def s_math():
    """The math."""
    room(win=False); C = chalk(); T = [C('1 HAMSTER', 2.58, .185, .36), C('= HALF A WATT', 2.28, .185, .36, '#ffe08a'), C('MY HOUSE', 1.90, .185, .36), C('= 1,232 WATTS', 1.60, .185, .36, '#ffe08a')]; p = mia(); gl = [_torus(.068, .008, (q * .062, .178, .158), mat('fr', '#20242a', .3), p['head'], (pi / 2, 0, -q * .2)) for q in (1, -1)]; cam = Cam(38); ck = cyl(.014, .09, (0, 0, 0), mat('chs', '#ffffff', .9))
    def f(t, D): place(p, -.72, .75, -.35 + (pi + .35) * ease((t - 1.2) / .25)); [setattr(o, 'hide_render', t < .05 + .28 * i) for i, o in enumerate(T)]; w = 1 - ease((t - 1.1) / .15); arm(p, 0, .2 + 2.1 * w, .1 - .35 * w + .15 * math.sin(t * 18) * w, .4); arm(p, 1, .2 + .7 * (1 - w), .1, .3 + 1.2 * (1 - w)); ck.location = hnd(p, 0, .32); p['head'].rotation_euler = (.25 * w, 0, 0); blink_p(p, t, (1.45,)); cam.put(lerp((.1, -4.0, 1.75), (0, -3.6, 1.75), ease(t / D)), (0, .8, 1.72), None, .005, t)
    return f
def s_need():
    """One average house, and a very long row."""
    expo(.05); sky(*DAY, .95); sun((.80, 0, .6), 4.4, '#fff0d0', .012); box((240, 240, .1), (0, 70, -.05), mat('mdw', '#6cb844', .95, bump=.9, bump_scale=3, vary=.3)); g = empty(); house((0, 13, 0), '#ffb88a', '#4a7a9a', g, seed=6); forest([(-7.5, 15, 0), (7.6, 16, 0), (-12, 22, 0), (12, 22, 0)], 6, ('#4f9a3a', '#5aae40', '#3f8a34')); M = cloud_mat(); [cloud(l, s, M, i) for i, (l, s) in enumerate((((-9, 34, 15), 3.4), ((8, 38, 18), 4)))]; U = [unit(i, i * 1.3) for i in range(4)]; R = random.Random(5); A = []
    for j in range(7):
        for i in range(-4 - j, 5 + j): A.append((U[R.randrange(4)]['c'].add((.78 * i, -1.2 + 1.35 * j, 0), 0, 1), (abs(i) * .05 + j * .18)))
    tube([(0, 8.3, .05), (.3, 8.5, .05), (.1, 8.6, .7), (.0, 8.62, 1.0)], .06, mat('wr', '#e8303a', .5, coat=.4)); p = mia(); cam = Cam(32)
    def f(t, D): turn(U, t); [setattr(o, 'scale', (max(.001, ease((t - .25 - d) / .2) * (1 + .15 * math.exp(-max(0, t - .45 - d) * 9))),) * 3) for o, d in A]; cam.put(lerp((.0, -4.6, 1.2), (.0, -7.6, 3.9), ease(t / (D - .4))), lerp((0, 2, 1.5), (0, 4, 2.0), ease(t / (D - .4))), None, .005, t)
    return f
def s_once():
    """All running at once."""
    expo(.1); sky(*DAY, .8); W = mat('rmw', '#7accc0', .85); box((30, .1, 24), (0, .6, 6), W); U = [unit(i, i * 1.7) for i in range(4)]; R = random.Random(7); M = mat('shl', '#f2e6d0', .6); [(box((16, .5, .04), (0, 0, .74 * r - .03), M), [U[R.randrange(4)]['c'].add((-7.6 + .72 * i, -.05, .74 * r), 0) for i in range(22)]) for r in range(17)]; area((3, -6, 9), (0, 0, 6), 5, 620, '#fff0dc'); area((-4, -5, 4), (0, 0, 5), 4, 220, '#d8e8ff'); cam = Cam(34)
    def f(t, D): turn(U, t, 1.15); k = ease(t / (D - .2)); cam.put(lerp((.10, -1.55, 6.15), (.0, -9.5, 6.2), k), lerp((.0, 0, 6.06), (0, 0, 6.1), k), None, .01, t)
    return f
def s_gets():
    """A delivery."""
    room(win=False, back=2.4); box((1.5, .12, 2.7), (0, 2.34, 1.35), mat('dfr', '#ffffff', .5), bevel=.02); box((1.3, .05, 2.5), (0, 2.28, 1.27), mat('dsk', '#a8dcff', .5, emit=1.0)); p = mia('wow'); HS = [hamster(i, .34) for i in range(7)]; B = mat('crd', '#c89a64', .85, bump=.2, bump_scale=8); bx = []
    for x, y, z, s in ((-.35, 1.4, .0, .62), (.38, 1.5, 0, .58), (.0, 1.45, .6, .55)): box((s * 1.1, s * .9, s * .96), (x, y, z + s / 2), B, bevel=.01); text('LIVE', .15, (x, y - s * .46, z + s * .55), mat('lv', '#e8303a', .7), (pi / 2, 0, 0)); bx.append((x, y, z + s))
    cam = Cam(38)
    def f(t, D): place(p, -1.0, .9, pi + .5); [arm(p, i, .9, .5, 1.5) for i in (0, 1)]; p['head'].rotation_euler = (.0, 0, .2); [(hput(h, [b[0] + .16, b[0] - .16][i % 2], b[1] - .05, b[2] - .26 * (1 - ease((t - .15 - .1 * i) / .12)) + .03 * abs(math.sin(t * 9 + i)), .3 * math.sin(i * 2)), hbl(h, t, (.4 + .1 * i,))) for i, h in enumerate(HS) for b in [bx[i % 3]]]; HS[6]['root'].location = (.85 - .25 * t, .4, .02); HS[6]['root'].rotation_euler.z = -pi / 2 + .5; hrun(HS[6], t); cam.put(lerp((.1, -4.0, 1.5), (0, -3.5, 1.5), ease(t / D)), (-.05, .8, 1.15), None, .006, t)
    return f
def s_shelves():
    """Shelves of them."""
    room(win=False); U = hamsterium(5, 5); cam = Cam(30)
    def f(t, D): turn(U, t); k = ease(t / D); cam.put(lerp((-1.0, -2.2, .7), (.9, -2.4, 2.9), k), lerp((.6, 2, .9), (-.5, 2, 2.6), k), None, .008, t)
    return f
def s_switch():
    """Flip."""
    room(win=False); S = mat('swp', '#f4f4f0', .4, coat=.4); g = empty((.42, .55, 1.28)); box((.44, .10, .64), (0, 0, 0), S, parent=g, bevel=.03); text('ON', .10, (0, -.055, .24), mat('swt', '#2aa85a', .5), (pi / 2, 0, 0), g, .003); text('OFF', .10, (0, -.055, -.24), mat('sw2', '#e8303a', .5), (pi / 2, 0, 0), g, .003); lv = empty((0, -.05, 0), g); tube([(0, 0, 0), (0, -.20, 0)], .030, mat('swl', '#3a3a44', .4), lv); ball(.055, (0, -.22, 0), mat('swb', '#ff4a3a', .3, coat=.6), lv); cyl(.04, 1.0, (.42, .58, .5), S); p = mia(); G = glints(12); cam = Cam(44)
    def f(t, D): k = ease((t - .42) / .10); lv.rotation_euler.x = lerp(.55, -.55, k); place(p, -.32, .35, pi + .7); bpy.context.view_layer.update(); arm(p, 0, lerp(1.25, 1.62, k), .0, .25); arm(p, 1, .9, .1, 1.6); p['head'].rotation_euler = (-.05, 0, .1); burst(G, (.42, .2, 1.4), t, .5, .5, .5); blink_p(p, t, (.5,)); cam.put(lerp((.1, -2.9, 1.5), (.08, -2.5, 1.5), t / D), (.08, .3, 1.32), None, .005 + .02 * math.exp(-abs(t - .5) * 12), t)
    return f
def s_lights():
    """Lights!"""
    room(); [lamp2(x, y, h) for x, y, h in ((-.75, .9, 1.35), (.75, 1.0, 1.6), (0, 1.5, 1.9))]; [pt((x, y - .5, h + .2), 30, '#ffd88a', .15) for x, y, h in ((-.75, .9, 1.35), (.75, 1.0, 1.6), (0, 1.5, 1.9))]; G = glints(12); cam = Cam(38)
    def f(t, D): burst(G, (0, .5, 1.9), t, .0, 1.1, .6); cam.put(lerp((.05, -3.5, 1.5), (0, -3.1, 1.5), t / D), (0, .5, 1.5), None, .01, t)
    return f
def s_fridge():
    """Fridge!"""
    room(win=False); F = mat('frg', '#ff6a6a', .3, coat=.7); S = mat('frs', '#ffffff', .5, emit=.9); g = empty((0, 1.2, 0)); box((1.1, .08, 2.1), (0, .35, 1.05), F, parent=g, bevel=.03); [box((.08, .7, 2.1), (q * .52, 0, 1.05), F, parent=g, bevel=.02) for q in (1, -1)]; [box((1.1, .7, .08), (0, 0, z), F, parent=g, bevel=.02) for z in (.08, 2.08)]; box((.98, .03, 1.95), (0, .30, 1.08), S, parent=g); [box((.96, .6, .025), (0, 0, z), mat('frg2', '#d8f0ff', .2, coat=1), parent=g) for z in (.55, 1.0, 1.45)]; R = random.Random(3); [(cyl(.06, .24, (x, .0, z + .13), mat('ft%d%d' % (i, j), R.choice(('#ffc83a', '#5ac86a', '#ff8ab0', '#6ab8ff', '#ffffff')), .4, coat=.4), parent=g) if (i + j) % 2 else ball((.085, .085, .08), (x, 0, z + .09), mat('ft%d%d' % (i, j), R.choice(('#ff4a3a', '#8ad04a', '#ffa03a')), .4, coat=.4), g, seg=18)) for i, z in enumerate((.12, .56, 1.01, 1.46)) for j, x in enumerate((-.34, -.11, .12, .34))]; dr = empty((-.54, -.36, 0), g); box((1.08, .09, 2.1), (.54, 0, 1.05), F, parent=dr, bevel=.03); pt((0, .4, 1.5), 16, '#e8f6ff', .2); cam = Cam(40); h = hamster(3, .36)
    def f(t, D): dr.rotation_euler.z = -1.9 * ease(t / .22); hput(h, .12, 1.0, 1.02, .1); h['root'].scale = (.34,) * 3; hbl(h, t, (.45,)); cam.put(lerp((.05, -3.1, 1.5), (0, -2.7, 1.45), t / D), (.02, .8, 1.20), None, .008, t)
    return f
def s_music():
    """Music!"""
    room(win=False); K = mat('spk', '#2a2a38', .5, coat=.3); CN = []
    for x in (-.62, .62): box((.66, .5, 1.25), (x, 1.2, .63), K, bevel=.04); [(CN.append(empty((x, .94, z))), cyl(r, .03, (0, 0, 0), mat('spc', '#ff6a8a', .5), parent=CN[-1], rot=(pi / 2, 0, 0)), ball((r * .4, .05, r * .4), (0, -.03, 0), mat('spd', '#ffd84a', .4), CN[-1], seg=18)) for z, r in ((.40, .24), (.93, .16))]
    N = mat('nte', '#ffffff', .4, emit=.8); Q = []
    for i in range(6): e = empty(); ball((.07, .03, .055), (0, 0, 0), N, e, (0, -.3, 0), 14); box((.018, .018, .24), (.058, 0, .12), N, parent=e); box((.09, .018, .03), (.10, 0, .23), N, (0, .4, 0), e); Q.append(e)
    h = hamster(0, .5); cam = Cam(38)
    def f(t, D): b = abs(math.sin(t * 2 * pi * 2.2)); [setattr(c, 'scale', (1 + .14 * b,) * 3) for c in CN]; [setattr(e, 'location', ((-1) ** i * (.35 + .5 * ((t * 1.1 + i * .17) % 1)), .7, 1.3 + 1.1 * ((t * 1.1 + i * .17) % 1))) for i, e in enumerate(Q)]; hput(h, 0, .5, .12 * b, .35 * math.sin(t * 7)); [setattr(l, 'rotation_euler', (-2.2, 0, 0)) for i, (l, _) in enumerate(h['legs']) if i % 2 == 0]; cam.put(lerp((.05, -3.4, 1.2), (0, -3.0, 1.2), t / D), (0, .6, 1.10), None, .01 + .02 * b, t)
    return f
def s_glory():
    """Nine glorious minutes."""
    room(win=False); U = hamsterium(8, 5); p = mia(); DB = ball(.24, (0, .9, 3.0), mat('dsb', '#e8f0ff', .12, .9), seg=24); L = [pt((q * 1.3, -.6, 2.5), 60, c, .2) for q, c in ((1, '#ff5ab0'), (-1, '#4ac8ff'))]; cam = Cam(30); CF = [box((.04, .004, .03), (0, 0, -9), mat('cf%d' % (i % 4), ('#ff5a6a', '#4ab8ff', '#ffd23a', '#5ad07a')[i % 4], .5, emit=.4)) for i in range(36)]; R = random.Random(4); CP = [(R.uniform(-1.3, 1.3), R.uniform(-.9, 1), R.uniform(0, 1), R.uniform(0, 6)) for _ in CF]; B = hamster(0, .44)
    def f(t, D): turn(U, t, 1.2); b = math.sin(t * 2 * pi * 2.1); place(p, .0, .1, pi + .35 * b, .10 * abs(b)); arm(p, 0, 2.6 if b > 0 else 1.0, -.3, .5); arm(p, 1, 2.6 if b <= 0 else 1.0, -.3, .5); p['head'].rotation_euler = (.06, .15 * b, 0); [setattr(l, 'rotation_euler', (.25 * b * (1 - 2 * i), 0, 0)) for i, l in enumerate(p['legs'])]; DB.rotation_euler.z = t * 3; [setattr(l.data, 'energy', 60 * (.4 + .6 * abs(math.sin(t * 6 + i * 1.6)))) for i, l in enumerate(L)]; [(setattr(o, 'location', (x, y, 3 - 3 * ((t * .5 + z) % 1))), setattr(o, 'rotation_euler', (t * 6 + q, t * 5, q))) for o, (x, y, z, q) in zip(CF, CP)]; hput(B, .78, -.55, .12 * abs(math.sin(t * 9)), -.4 + .4 * b); [setattr(l, 'rotation_euler', (-2.2, 0, 0)) for i, (l, _) in enumerate(B['legs']) if i % 2 == 0]; cam.put(lerp((.15, -4.4, 1.6), (-.1, -4.0, 1.65), ease(t / D)), (.05, .3, 1.42), None, .01, t)
    return f
def seed(par=None, s=1.0): g = empty(parent=par); g.scale = (s,) * 3; ball((.05, .028, .08), (0, 0, 0), mat('sds', '#3a3028', .6), g, seg=16); [ball((.010, .029, .068), (q * .020, 0, 0), mat('sdw', '#f4ead8', .7), g, seg=10) for q in (1, -1)]; return g
def s_snack():
    """One stops for a snack."""
    expo(.1); sky(*DAY, .8); box((30, .1, 24), (0, .6, 6), mat('rmw', '#7accc0', .85)); M = mat('shl', '#f2e6d0', .6); U = [unit(i, i * 1.7) for i in range(4)]; [box((9, .5, .04), (0, 0, .74 * r - .03), M) for r in range(4)]; R = random.Random(9); [U[R.randrange(4)]['c'].add((-3.6 + .72 * i, -.05, .74 * r), 0) for r in range(4) for i in range(11) if (r, i) != (1, 5)]; g, s = wheel(.28, '#ff6a8a'); g.location = (0, -.05, .74); h = hamster(0, .36); sd = seed(None, .50); area((1.4, -3, 2.9), (0, 0, 1.1), 2, 100, '#fff0dc'); area((-1.6, -2.4, 1.6), (0, 0, 1), 1.6, 36, '#d8e8ff'); cam = Cam(48)
    def f(t, D): turn(U, t); k = ease((t - .35) / .35); s.rotation_euler.y = -11 * (min(t, .5) - .5 * k * 0); hput(h, 0, -.06, .79, lerp(pi / 2 - .55, .1, k)); hrun(h, t * (1 - k), 5.5, .8 * (1 - k)); w = abs(math.sin(t * 17)) * (k > .9); t > .6 and [setattr(l, 'rotation_euler', (-1.25, 0, 0)) for i, (l, _) in enumerate(h['legs']) if i % 2 == 0]; sd.location = (0, -.06 - .32, .79 + .150 + .006 * w) if t > .62 else (0, 0, -9); h['h'].rotation_euler.x = .05 * w; hbl(h, t, (.45, 1.3)); cam.put(lerp((.1, -2.6, 1.15), (.02, -1.75, 1.10), ease(t / D)), (0, 0, lerp(1.10, 1.04, ease(t / D))), None, .004, t)
    return f
def s_alldo():
    """Then they all do."""
    expo(.1); sky(*DAY, .8); box((30, .1, 24), (0, .6, 6), mat('rmw', '#7accc0', .85)); M = mat('shl', '#f2e6d0', .6); H = []
    for i in range(4): g, s = wheel(.28, ('#3ab8e8', '#ff6a8a', '#7ad05a', '#ffc83a')[i % 4]); h = hamster(i, .36); h['root'].parent = g; hput(h, 0, 0, .05, .25 * math.sin(i * 2)); sd = seed(g, .50); H.append((h, sd, Copies(g))); [setattr(l, 'rotation_euler', (-1.25, 0, 0)) for j, (l, _) in enumerate(h['legs']) if j % 2 == 0]
    R = random.Random(11); [(box((16, .5, .04), (0, 0, .74 * r - .03), M), [H[R.randrange(4)][2].add((-7.6 + .72 * i, -.05, .74 * r), 0) for i in range(22)]) for r in range(12)]; area((3, -6, 7), (0, 0, 4), 4, 420, '#fff0dc'); area((-4, -5, 3), (0, 0, 4), 4, 150, '#d8e8ff'); cam = Cam(36)
    def f(t, D):
        for i, (h, sd, _) in enumerate(H): w = abs(math.sin(t * 17 + i)); h['h'].rotation_euler.x = .07 * w; yaw = h['root'].rotation_euler.z; sd.location = (.33 * math.sin(yaw), -.33 * math.cos(yaw), .05 + .150 + .006 * w); hbl(h, t, (.3 + .35 * i,))
        k = ease(t / D); cam.put(lerp((0, -2.6, 4.15), (0, -5.6, 4.2), k), (0, 0, 4.1), None, .005, t)
    return f
def s_day():
    """A day in the life."""
    room('night'); g = empty((0, 1.3, 2.15)); cyl(.86, .10, (0, .03, 0), mat('ckr', '#ffffff', .5), parent=g, rot=(pi / 2, 0, 0)); cyl(.78, .11, (0, .01, 0), mat('ckz', '#4a5ac8', .6, emit=.35), parent=g, rot=(pi / 2, 0, 0)); V = [(0, 0, 0)] + [(.78 * math.sin(a), 0, .78 * math.cos(a)) for a in np.linspace(0, 2 * pi * .05, 12)]; me = bpy.data.meshes.new('w'); me.from_pydata(V, [], [(0, i, i + 1) for i in range(1, 12)]); me.materials.append(mat('ckw', '#ffd23a', .5, emit=1.6)); o = bpy.data.objects.new('w', me); bpy.context.collection.objects.link(o); o.parent = g; o.location.y = -.055; [box((.02, .02, .09), (.70 * math.sin(a), -.06, .70 * math.cos(a)), mat('ckt', '#ffffff', .5, emit=.5), (0, a, 0), g) for a in np.linspace(0, 2 * pi, 12, endpoint=False)]; text('RUN', .12, (.36, -.07, 1.0), mat('ck1', '#ffd23a', .5, emit=1.5), (pi / 2, 0, 0), g); text('NAP. SNACK.', .135, (0, -.07, -.12), mat('ck2', '#ffffff', .5, emit=.8), (pi / 2, 0, 0), g); text('MORE NAP.', .135, (0, -.07, -.32), mat('ck2', '#ffffff', .5, emit=.8), (pi / 2, 0, 0), g); hd = empty((0, -.08, 0), g); box((.03, .02, .62), (0, 0, .29), mat('ckh', '#ff5a5a', .4, emit=.6), parent=hd, bevel=.01); cyl(.05, .03, (0, 0, 0), mat('ckh', '#ff5a5a', .4, emit=.6), parent=hd, rot=(pi / 2, 0, 0)); h0 = table(0, -.1, 1.7, .58); h = hamster(0, .50); ball((.44, .34, .09), (0, -.15, h0 + .05), mat('hpl', '#ff8ab0', .9, sheen=.6), seg=28); pt((0, -1.6, 1.8), 26, '#ffe0b0', .3); Z = [text('Z', .16, (0, 0, -9), mat('zz', '#ffffff', .5, emit=1)) for _ in range(3)]; cam = Cam(36)
    def f(t, D): u = t / (D - .3); hd.rotation_euler.y = 2 * pi * min(1, u); r = u < .07; hput(h, 0, -.15, h0 + .11, .35); r and hrun(h, t, 6, .7); k = ease((t - .28) / .15); h['b'].scale = (1 + .08 * k, 1, 1 - .16 * k + .03 * k * math.sin(t * 4)); h['h'].location.z = .62 - .16 * k; h['h'].rotation_euler = (.12 * k, .22 * k, 0); hbl(h, t, (), .97 * k); [setattr(z, 'location', (.35 + .16 * i + .05 * math.sin(t * 3 + i), -.3, h0 + .55 + .22 * i + .10 * ((t * .8) % 1))) if k > .9 else None for i, z in enumerate(Z)]; cam.put(lerp((.05, -4.1, 1.7), (0, -3.7, 1.7), ease(t / D)), (0, .4, 1.58), None, .004, t)
    return f
def s_fifty():
    """Almost fifty thousand."""
    expo(.05); sky(*DAY, .95); sun((.80, 0, .6), 4.4, '#fff0d0', .012); box((240, 240, .1), (0, 70, -.05), mat('mdw', '#6cb844', .95, bump=.9, bump_scale=3, vary=.3)); g = empty(); house((0, 9, 0), '#ffb88a', '#4a7a9a', g, seed=6); forest([(-7.5, 12, 0), (7.6, 13, 0), (-12, 22, 0), (12, 22, 0)], 6, ('#4f9a3a', '#5aae40', '#3f8a34')); M = cloud_mat(); [cloud(l, s, M, i) for i, (l, s) in enumerate((((-9, 34, 15), 3.4), ((8, 38, 18), 4)))]; R = random.Random(6); H = [hamster(i, .62) for i in range(4)]; C = [Copies(h['root']) for h in H]; A = []
    for i in range(330): r = R.random() ** .6; a = R.uniform(0, 2 * pi); x, y = 5.4 * r * math.cos(a), 5.2 + 3.6 * r * math.sin(a); z = 4.3 * max(0, 1 - r ** 1.5) - .12; A.append((C[i % 4].add((x, y, z), R.uniform(-.7, .7), 1), (x, y, z), R.uniform(.1, 1.5) * (.3 + .9 * (1 - r)) + .1, R.uniform(0, 6)))
    RF = [C[i % 4].add((-3.6 + .62 * i, 7.2 + .1 * (i % 2), 5.35 + (3.9 - abs(-3.6 + .62 * i)) * .62), R.uniform(-.3, .3), .9) for i in range(13)]; W = [C[i % 4].add((x, 4.25, z), 0, .95) for i, (x, z) in enumerate(((-2.4, 3.5), (0, 3.5), (2.4, 3.5)))]; p = mia('wow'); cam = Cam(32)
    def f(t, D): [(setattr(h['h'], 'rotation_euler', (.05 * math.sin(t * 5 + i), .12 * math.sin(t * 3 + i), 0)), hbl(h, t, (.5 + .4 * i, 2.4 + .3 * i))) for i, h in enumerate(H)]; [setattr(o, 'location', (x, y, z - 5.0 * (1 - ease((t - t0) / .35)) + .10 * abs(math.sin(t * 7 + q)))) for o, (x, y, z), t0, q in A]; place(p, -.95, -2.6, pi + .5 * 0); k = ease((t - .5) / .3); [arm(p, i, lerp(.1, .9, k), lerp(.1, .55, k), lerp(.2, 1.5, k)) for i in (0, 1)]; p['head'].rotation_euler = (.05, 0, .25 * math.sin(t * 2.5)); blink_p(p, t, (1.2, 2.5)); cam.put(lerp((.3, -7.4, 1.8), (.0, -8.8, 2.3), ease(t / D)), (0, 3, lerp(2.3, 3.0, ease(t / D))), None, .006, t)
    return f
def s_pays():
    """Fine."""
    room(); h0 = table(0, -.1, 1.6, .74); p = mia('sad'); b = billp(None, .9); L = Copies(hamster(1, .36)['root']), Copies(hamster(2, .36)['root']), Copies(hamster(3, .36)['root']); [L[i % 3].add(l, r, 1) for i, (l, r) in enumerate((((-.62, -.1, h0), .5), ((.62, .0, h0), -.5), ((.9, 1.3, 0), -.3), ((-1.0, 1.1, 0), .4), ((-.50, .35, 1.86), .2)) ) if i < 4]; T = hamster(0, .30); pn = cyl(.012, .18, (0, 0, 0), mat('pen', '#2f6fe0', .4)); cam = Cam(42)
    def f(t, D): place(p, 0, .48, pi); b.location = (.0, -.22, h0 + .02); b.rotation_euler = (-1.35, 0, 0); arm(p, 1, .85, -.15, .9); w = (t < .9) * math.sin(t * 24); arm(p, 0, .95, -.20 + .04 * w, .75); h = hnd(p, 0, .29); pn.location = h; pn.rotation_euler = (.5, .3 + .1 * w, 0); p['head'].rotation_euler = (-.34 + .28 * ease((t - .95) / .2), 0, 0); k = p['head'].matrix_world if 0 else None; hput(T, .02, .46, 1.86, .0); T['root'].location.z = 1.865 + .0; bpy.context.view_layer.update(); hp = p['head'].matrix_world @ Vector((0, .0, .335)); T['root'].location = hp; hbl(T, t, (.5, 1.1)); blink_p(p, t, (1.1, 1.25)); cam.put(lerp((.05, -3.0, 1.6), (0, -2.65, 1.58), ease(t / D)), (0, .1, 1.32), None, .004, t)
    return f
def s_cta():
    """Biscuit is on a break."""
    room(); h0 = table(0, 0, 1.8, .60); g, s = wheel(.40, '#3ab8e8', None, .40); g.location = (.0, .12, h0); h = hamster(0, .50); K = mat('sgl', '#14161c', .08, coat=1); [ball((.13, .05, .10), (q * .115, -.245, .05), K, h['h'], seg=20) for q in (1, -1)]; box((.10, .03, .025), (0, -.285, .07), K, parent=h['h']); cp = empty((.56, -.20, h0)); cyl(.055, .17, (0, 0, .085), mat('drk', '#ff9a3a', .2, coat=.8, emit=.15), .068, cp); tube([(.01, 0, .12), (.02, 0, .24), (.07, 0, .29)], .009, mat('stw', '#ffffff', .5), cp); u = empty((.03, 0, .27), cp); cyl(.10, .05, (0, 0, .0), mat('umb', '#ff5a8a', .6), .005, u); sg = board([('ON A BREAK', 1.0)], (.70, .18), (-.30, -.02, h0 + 1.02), '#ffffff', 0, .105, '#e8303a', '#ffc83a'); p = mia(); cam = Cam(42); pf = ball((.34, .26, .10), (-.02, .0, h0 + .09), mat('pfl', '#8a6ae8', .9, sheen=.6), seg=26)
    def f(t, D): s.rotation_euler.y = .12 * math.sin(t * 1.6); hput(h, .0, .0, h0 + .13, .12 * math.sin(t * 1.1)); h['b'].rotation_euler.x = .38; [setattr(l, 'rotation_euler', (-1.5 + (.25 * math.sin(t * 4) if i == 1 else 0), 0, 0)) for i, (l, _) in enumerate(h['legs'])]; h['h'].rotation_euler = (-.25, .10 * math.sin(t * 2.4), 0); sg.rotation_euler.y = .03 * math.sin(t * 2); place(p, .60, .85, pi - .15); a = .2 * math.sin(t * 9); arm(p, 1, 2.6, -.35 + a, .2); arm(p, 0, .3, .1, .4); p['head'].rotation_euler = (.0, .08 * math.sin(t * 3), .1); blink_p(p, t, (.7, 1.9, 2.8)); cam.put(lerp((.05, -3.2, 1.5), (0, -2.75, 1.42), ease(t / D)), (-.02, .1, 1.24), None, .004, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
