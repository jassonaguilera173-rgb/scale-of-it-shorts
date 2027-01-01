"""Episode: She Made Her Birthday Last 50 Hours.  Usage: python birthday.py SHOT OUT_DIR [first] [last] [step] [--draft]
People face +Y at yaw 0. The plane and the clocks face -Y at yaw 0."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from island import palm as _palm
def palm(*a): g = _palm(*a); g.location = (0, 0, 0); return g
FPS = 24
SHOTS = {'race': 2.95, 'edge': 1.9, 'math': 2.75, 'pacific': 2.2, 'isle': 1.75, 'candle': 3.8, 'west': 1.05, 'back': 3.4, 'tokyo': 1.35, 'cairo': 1.05, 'paris': 1.05, 'newyork': 1.15, 'today': 2.35, 'baker': 4.3, 'behind': 3.15, 'add': 3.6, 'clock': 1.4, 'last': 1.2, 'wish': 1.8, 'again': .85, 'cta': 3.5}
FAST = {'race', 'west', 'back', 'baker', 'again'}
def put(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw; return p
def partyhat(p):
    g = empty((0, .0, .300), p['head'], 'phat'); g.rotation_euler = (-.08, .10, 0); cs = ('#ffd23a', '#ff4a8a'); n = 7
    for i in range(n): a, b = i / n, (i + 1) / n; lathe([(.098 * (1 - a), .24 * a), (.098 * (1 - b), .24 * b)], mat('ph%d' % (i % 2), cs[i % 2], .5, sheen=.2), parent=g, seg=36)
    ball(.030, (0, 0, .245), mat('pmp', '#ffffff', 1, bump=1, bump_scale=60), g); return g
def mia(face='happy'): p = person(skin='#eebd94', hair='#2a1a14', shirt='#22b8b0', pants='#7a4ab8', shoes='#ffffff', style='long', face=face, scale=.66, head=1.45); lids(p); stand(p); [o.__setattr__('location', o.location) for o in p['head'].children]; partyhat(p); sash = mat('sash', '#ff4a8a', .6, sheen=.3); tube([(.13, .06, .46), (.02, .128, .28), (-.14, .09, .06)], .022, sash, p['body']); return p
def flame(parent, loc, s=1.0):
    """Candle flame with its light. Returns a function f(t, k)."""
    g = empty(loc, parent, 'flame'); a = lathe([(0, 0), (.011, .010), (.014, .022), (.009, .042), (0, .066)], mat('flm', '#ff9a1e', .5, emit=7), parent=g, seg=18); b = lathe([(0, .004), (.006, .012), (.007, .022), (0, .040)], mat('flm2', '#fff2b0', .5, emit=12), parent=g, seg=14); b.location.y = -.009; l = pt((0, -.03, .05), 1, '#ffb050', .04, g); [nosh(o) for o in (a, b)]
    def f(t, k=1.0, e=2.2): g.scale = (max(.001, s * k * (1 + .08 * math.sin(t * 31))), max(.001, s * k), max(.001, s * k * (1 + .14 * math.sin(t * 23) + .06 * math.sin(t * 47)))); g.rotation_euler = (0, .12 * math.sin(t * 13), 0); l.data.energy = e * k * (1 + .12 * math.sin(t * 29))
    return f
def cupcake(s=1.0, parent=None, frost='#ff8ac0'):
    """Cupcake with one candle, .30 tall. Returns root, flame function."""
    g = empty(parent=parent, name='cupc'); g.scale = (s,) * 3; w = mat('wrapp', '#ffd23a', .7); me = lathe([(0, 0), (.055, 0), (.078, .085), (0, .085)], w, parent=g, seg=48); [setattr(v, 'co', Vector((v.co.x * (1 + .05 * math.cos(12 * math.atan2(v.co.y, v.co.x))), v.co.y * (1 + .05 * math.cos(12 * math.atan2(v.co.y, v.co.x))), v.co.z))) for v in me.data.vertices]; f = mat('fr' + frost, frost, .45, sss=.3, coat=.2); tube([((.062 - .0105 * i * .5) * math.cos(i * .8), (.062 - .0105 * i * .5) * math.sin(i * .8), .092 + .0058 * i) for i in range(12)], .030, f, g, [1.0 - .055 * i for i in range(12)]); ball((.06, .06, .03), (0, 0, .09), f, g); cs = ('#ffffff', '#ffd23a', '#3fa8ff', '#5ad06a'); R = random.Random(1); [box((.014, .005, .005), (r * math.cos(a), r * math.sin(a), .098 + (.088 - r) * .9), mat('spk%d' % (i % 4), cs[i % 4], .5), (R.uniform(-.5, .5), R.uniform(-.5, .5), R.uniform(0, 3)), g, .001) for i in range(20) for a, r in [(i * 2.4, R.uniform(.060, .088))]]
    [cyl(.0085, .018, (0, 0, .165 + .018 * i), mat('cnd%d' % (i % 2), ('#ffffff', '#3fa8ff')[i % 2], .5, sss=.2), parent=g) for i in range(6)]; cyl(.0016, .014, (0, 0, .272), mat('wick', '#2a2420', .9), parent=g); return g, flame(g, (0, 0, .272), 1.15)
def smoke(parent, loc):
    m = soft('#dfe6ee', .25, .5); S = [(ball(.014, (0, 0, -9), m, parent, seg=12), i / 7) for i in range(7)]
    def f(t, k): [(setattr(o, 'location', (loc[0] + .02 * math.sin(6 * ((t * 1.1 + q) % 1) + q * 9), loc[1], loc[2] + .22 * ((t * 1.1 + q) % 1))), setattr(o, 'scale', (k * (.5 + 1.6 * ((t * 1.1 + q) % 1)) * (1 - ((t * 1.1 + q) % 1)) * 1.6 + .001,) * 3)) for o, q in S]
    return f
def plane():
    """Small round red plane, nose towards -Y. Returns root, propeller; the seat is at z .30."""
    g = empty(name='plane'); r, w, k = mat('plr', '#f0382e', .25, coat=1), mat('plw', '#fff6e4', .35, coat=.6), mat('plk', '#1a1c20', .5); b = blob([((0, y, z), (q, .34, h)) for y, z, q, h in ((-.78, .02, .27, .27), (-.45, .03, .33, .32), (-.05, .02, .34, .32), (.35, .03, .30, .28), (.75, .07, .22, .20), (1.10, .12, .13, .13))], .03, 8, 'fus'); b.data.materials.append(r); b.parent = g; ball((.235, .10, .235), (0, -1.06, .02), w, g); wing = blob([((x, -.18, -.05), (.26, .30, .045)) for x in np.arange(-1.35, 1.36, .18)], .022, 5, 'wing'); wing.data.materials.append(w); wing.parent = g; tl = blob([((x, 1.20, .16), (.16, .15, .03)) for x in np.arange(-.45, .46, .15)], .016, 4, 'tail'); tl.data.materials.append(w); tl.parent = g; fn = blob([((0, 1.18 + .05 * i, .20 + .08 * i), (.03, .17 - .012 * i, .07)) for i in range(6)], .014, 4, 'fin'); fn.data.materials.append(r); fn.parent = g; text('50', .20, (-.34, -.10, .06), mat('plt', '#fff6e4', .5), (pi / 2, 0, -pi / 2), g, .006); ball((.20, .25, .05), (0, .02, .325), k, g); ws = lathe([(.20, 0), (.19, .12), (.185, .12), (.19, 0)], glass('wsh', '#eaf8ff', 1.1), parent=g, seg=40); ws.scale = (1, .8, 1); ws.location = (0, -.12, .31); q = empty((0, -1.17, .02), g, 'prop'); ball((.06, .09, .06), (0, 0, 0), k, q); [box((.09, .02, .46), (0, 0, s * .25), mat('blade', '#ffc22e', .3, coat=.5), (0, 0, s * .4), q, .01) for s in (1, -1)]
    [(tube([(x * .6, -.35, -.2), (x, -.38, -.40)], .022, k, g), cyl(.095, .07, (x, -.38, -.42), k, parent=g, rot=(0, pi / 2, 0)), cyl(.045, .08, (x, -.38, -.42), w, parent=g, rot=(0, pi / 2, 0))) for x in (-.30, .30)]; return g, q
def aboard(p, g): p['root'].parent = g; p['root'].location = (0, .04, -.30); p['root'].rotation_euler = (0, 0, pi); [setattr(l, 'hide_render', True) for L in p['legs'] for l in L.children_recursive]; return p
def clock(r=.5, parent=None, rim='#ffc22e'):
    g = empty(parent=parent, name='clock'); cyl(r, .08, (0, .02, 0), mat('clr' + rim, rim, .3, .5), parent=g, rot=(pi / 2, 0, 0)); cyl(r * .90, .02, (0, -.028, 0), mat('clf', '#fffdf4', .5, emit=.12), parent=g, rot=(pi / 2, 0, 0)); ik = mat('ink', '#22242c', .6)
    for i in range(12): a = i * pi / 6; i % 3 and box((r * .035, .012, r * .11), (r * .78 * math.sin(a), -.042, r * .78 * math.cos(a)), ik, (0, a, 0), g); i % 3 or text(str(i or 12), r * .28, (r * .72 * math.sin(a), -.042, r * .72 * math.cos(a)), ik, parent=g, depth=.004)
    H, M = empty((0, -.050, 0), g), empty((0, -.064, 0), g); box((r * .075, .012, r * .50), (0, 0, r * .20), ik, parent=H, bevel=.004); box((r * .05, .012, r * .76), (0, 0, r * .33), mat('hndr', '#f0382e', .5), parent=M, bevel=.004); cyl(r * .06, .03, (0, -.066, 0), ik, parent=g, rot=(pi / 2, 0, 0))
    def go(h): H.rotation_euler.y = h % 12 * pi / 6; M.rotation_euler.y = (h % 1) * 2 * pi
    return g, go
def moonlit(k=1.0, key=1.5, fill=.5): stars('#0a1638', k, '#2a4a8a'); sun((.9, 0, .6), key, '#cfdcff', .02); sun((1.0, 0, -.8), fill, '#ffd0a0', .3)
DAYB = (0.55, 0, .55)

# ---------- the chase ----------
def tinyworld(r=2.2):
    g, o = globe(r, .45, .3, 0); ax = empty(); g.parent = ax; return ax, g
def s_race():
    """Mia sprints over a turning planet, midnight at her heels."""
    stars('#0a1638', .7, '#1c3a78'); sun((.95, 0, .9), 3.6, '#fff0d4', .02); ax, g = tinyworld(2.2); g.rotation_mode = 'XYZ'; g.rotation_euler = (0, 0, 0); ax.location = (0, 0, -2.2); p = mia('wow'); c, fl = cupcake(1.05); T = Copies(tree((0, 0, 0), 2.2, None, 3, '#4c9434')); tr = [T.add((0, 0, -50), 0, .16) for _ in range(0)]; D_ = [clock(.34, None, '#8fa4d8') for _ in range(3)]; vl = veil((-2.6, 2.2, .6), (5, 6), '#1a2a6a', .85, 1.2, emit=.5); nm = soft('#0a1236', .55, .0); cl = [cloud((0, 0, 0), .22, cloud_mat(), i) for i in range(3)]; area((1.8, -2.6, 1.8), (0, 0, .6), 1.6, 46, '#fff0dc'); cam = Cam(28)
    def f(t, D):
        ax.rotation_euler = (0, -1.15 * t, 0); z = walk(p, t, 3.2, .85); put(p, .05, 0, -pi / 2 - .45, z * .66 + .05 + .06 * abs(math.sin(t * 10))); p['body'].rotation_euler.x = -.16; hold(p, 0, c, 1.05 + .08 * math.sin(t * 20), .55, -.1, 0, .16, .05, -.28); fl(t, 1); p['head'].rotation_euler = (.06, .05 * math.sin(t * 10), .25 * (t > 1.2) - .55 * ease((t - 1.0) / .3) * (1 - ease((t - 1.9) / .3))); blink_p(p, t, (.7, 2.4))
        for i, (k, go) in enumerate(D_): a = -.55 - .42 * i - .10 * math.sin(t * 2); k.location = (-.85 - .58 * i + .10 * math.sin(t * 6 + i), .25 + .2 * i, .95 + .40 * (i % 2) + .12 * abs(math.sin(t * 7 + i * 1.5)) - .25 * i); k.rotation_euler = (0, .25 * math.sin(t * 7 + i), .35); go(11.5 + .17 * t)
        for i, c_ in enumerate(cl): u = (t * .5 + i / 3) % 1; c_.location = (2.4 - 4.8 * u, 1.2 + .4 * i, 1.9 + .3 * i)
        e = ease(t / D); cam.put(lerp((.55, -2.5, .95), (.25, -3.3, 1.35), e), lerp((-.02, 0, .72), (-.25, 0, .55), e), None, .010, t * 2)
    return f
def s_edge():
    """A small planet, and the end of it coming up fast."""
    stars('#0a1638', .7, '#1c3a78'); sun((.95, 0, .9), 3.6, '#fff0d4', .02); ax, g = tinyworld(1.3); p = mia('wow'); c, fl = cupcake(1.0); sg = empty(); cyl(.03, .9, (0, 0, .45), mat('pst', '#8a5a34', .8), parent=sg); box((1.05, .05, .42), (0, -.02, .95), mat('sgb', '#f0382e', .5), parent=sg, bevel=.03); text('END OF', .15, (0, -.05, 1.04), mat('sgw2', '#ffffff', .5, emit=.3), parent=sg, depth=.006); text('PLANET', .15, (0, -.05, .87), mat('sgw2', '#ffffff', .5, emit=.3), parent=sg, depth=.006); cam = Cam(31)
    def f(t, D):
        a = -.95 + .48 * t; ax.location = (0, 0, 0); ax.rotation_euler = (0, .15 * t, 0); faceto(g, 180 - 40, 10); z = walk(p, t, 3.2, .8); R_ = 1.30; p['root'].location = (R_ * math.sin(a), 0, R_ * math.cos(a) + z * .5); p['root'].scale = (.62,) * 3; p['root'].rotation_euler = (0, a, 0); p['root'].rotation_euler = (0, a, -pi / 2 - .5) if 0 else Vector((0, 0, 0)); from mathutils import Matrix; p['root'].rotation_euler = (Matrix.Rotation(a, 3, 'Y') @ Matrix.Rotation(-pi / 2 - .5, 3, 'Z')).to_euler(); hold(p, 0, c, 1.05, .55, -.1, 0, .1, .05, -.28); fl(t, 1, 1.4); b = .72; sg.location = (R_ * math.sin(b), 0, R_ * math.cos(b) - .02); sg.rotation_euler = (0, b * .55, 0); blink_p(p, t, (1.1,)); cam.put(lerp((0, -6.0, .9), (.1, -5.2, 1.0), ease(t / D)), (.05, 0, .72), None, .006, t)
    return f
def s_math():
    """24 hours, crossed out."""
    sky('#cfe0f0', '#e8eef4', '#ffffff', .4); box((8, .1, 4), (0, 1.5, 2), mat('bdw', '#ffb86a', .9)); box((8, 7, .1), (0, -1, -.05), mat('bdf', '#a86a3a', .5, coat=.2, bump=.2, bump_scale=5, vary=.15)); box((1.9, .06, 1.25), (0, 1.40, 1.50), mat('bfr', '#8a5a34', .6), bevel=.02); box((1.78, .03, 1.13), (0, 1.36, 1.50), mat('bbd', '#1f5a44', .85, vary=.15)); ch = mat('chk', '#ffffff', .95, emit=.35); yl = mat('chy', '#ffd23a', .95, emit=.5); a = text('24 HOURS', .24, (0, 1.335, 1.80), ch, depth=.003); st = box((1.25, .006, .035), (0, 1.325, 1.80), mat('chr_', '#ff6a5a', .9, emit=.6), (0, -.06, 0)); g, o = globe(.22, .4, .4); g.location = (-.62, 1.16, 1.36); b = text('50?', .36, (.02, 1.335, 1.36), yl, depth=.004); [tube([(-.30, 1.335, 1.33), (-.12, 1.335, 1.42), (.0, 1.335, 1.33)], .008, ch)]; area((-1.8, -2.2, 2.8), (0, 0, 1), 1.6, 120, '#fff0dc'); area((2.2, -1.6, 2.0), (0, 0, 1), 1.0, 30, '#dcebff'); p = mia('happy'); ck = cyl(.012, .08, (0, 0, 0), mat('chks', '#ffffff', .9)); cam = Cam(33)
    def f(t, D):
        k = ease((t - 1.0) / .22); st.scale = (max(.001, k), 1, 1); st.location.x = -.62 * (1 - k); q = ease((t - 1.6) / .2); b.scale = (max(.001, q * (1 + .2 * math.sin(pi * q))),) * 3; faceto(g, 180 + t * 90, 15); put(p, .56, .55, pi + .25 * (1 - k)); hold(p, 1, ck, 2.0 + .25 * math.sin(t * 9) * (k < 1), .5, .25, 0, 0, 0, -.33); u = ease((t - 1.75) / .25); arm(p, 0, 2.4 * u + .1, -.5 * u + .05, .3); p['head'].rotation_euler = (-.05, .10 * u, .35 * (1 - u)); blink_p(p, t, (.8, 2.2)); e = ease(t / D); cam.put(lerp((.15, -2.7, 1.25), (.10, -2.4, 1.30), e), (.06, .8, 1.26), None, .004, t)
    return f

# ---------- the Pacific ----------
def s_pacific():
    """Where every new day starts: a few dots near 180 degrees."""
    stars(k=.9); sun((1.1, 0, -.6), 3.8, '#fff4e0', .02); g, o = globe(1.0, .3, .6, 14); ic, ring = [], []; gl = mat('dayl', '#ffe06a', .4, emit=3); [(lambda n: ic.append((ball(.016, n * 1.006, mat('isl', '#8fe06a', .6, emit=.8), g, seg=14))))(geo(-157.4 + dx, 1.9 + dy)) for dx, dy in ((0, 0), (-2.2, 2), (1.8, -3.5), (-3.5, -2.2), (3.2, 2.6))]; n = geo(-157.4, 1.0) * 1.01; rg = empty(n, g); rg.rotation_mode = 'QUATERNION'; rg.rotation_quaternion = n.to_track_quat('Z', 'Y'); r1 = _torus(.12, .008, (0, 0, 0), gl, rg); r2 = _torus(.12, .005, (0, 0, 0), gl, rg); L = tube([geo(-150, la) * 1.004 for la in range(-70, 71, 10)], .004, mat('idl', '#ff5a7a', .5, emit=2), g); cam = Cam(37)
    def f(t, D): k = ease(t / 1.3); faceto(g, lerp(-20, -157.4, k), lerp(25, 2, k)); u = (t * 1.2) % 1; r2.scale = (1 + 1.3 * u,) * 3; q = ease((t - .9) / .3); rg.scale = (max(.001, q),) * 3; cam.put(lerp((.0, -5.2, .1), (0, -3.1, .05), k), (0, 0, lerp(.0, -.05, k)), None, .002, t)
    return f
def atoll(dark=True, trees=True, r=3.2):
    """A low sandy island in a lagoon."""
    w = mat('sea', '#0e6a9a' if dark else '#18a8d0', .08, coat=.8, bump=.35, bump_scale=3, vary=.1); box((160, 160, .1), (0, 40, -.16), w); ball((r * 1.35, r * 1.1, .07), (0, .6, -.10), mat('lag', '#3fc8c8', .15, coat=.8)); ball((r, r * .8, .16), (0, .6, -.08), mat('sand', '#f2dca0', .95, bump=.5, bump_scale=14, vary=.1)); trees and ball((r * .62, r * .42, .12), (0, 1.5, .0), mat('grass', '#5fae3a', .9, bump=.9, bump_scale=6, vary=.35))
    if trees:
        P = [Copies(palm(5, 1)), Copies(palm(5, 2, '#5cae40'))]; [P[i % 2].add((x, y, .05), a, s) for i, (x, y, a, s) in enumerate(((-1.5, 1.6, 2.6, .46), (1.45, 1.7, .2, .50), (-.75, 2.4, 1.6, .55), (2.2, 2.3, 5.5, .40), (-2.4, 2.1, 3.3, .38)))]
def s_isle():
    """Midnight on the first island."""
    moonlit(1.0, 2.2, .7); atoll(); ball(1.5, (3.2, 30, 12.2), mat('moon', '#fff6dc', .9, emit=1.6)); k, go = clock(.44); g, q = plane(); g.location = (-1.0, .9, .58); g.rotation_euler.z = .9; g.scale = (.85,) * 3; p = mia('happy'); pt((.4, -1.4, 1.6), 30, '#ffe0b0', .3); cam = Cam(28)
    def f(t, D): go(11.94 + .06 * ease((t - .1) / .7)); u = ease((t - .8) / .12); k.location = (.12, .9, 2.02); k.scale = (1 + .12 * math.sin(pi * u),) * 3; k.rotation_euler = (0, .08 * math.sin(t * 40) * (u >= 1) * math.exp(-(t - .9) * 4), 0); put(p, .42, .15, pi - .1, .05 + .10 * abs(math.sin(max(0, t - .9) * 9))); v = ease((t - .9) / .2); [arm(p, j, 2.5 * v + .1, -.5 * v + .08, .3) for j in (0, 1)]; e = ease(t / D); cam.put(lerp((.5, -4.6, 1.3), (.2, -3.7, 1.35), e), (.05, .6, 1.25), None, .005, t)
    return f
def s_candle():
    """The first candle."""
    moonlit(1.0, 1.2, .25); atoll(); ball(1.5, (3.2, 30, 9.2), mat('moon', '#fff6dc', .9, emit=1.6)); p = mia('happy'); c, fl = cupcake(1.35); sm = smoke(c, (0, 0, .28)); pt((-.8, -1.2, 1.3), 9, '#ffdcb0', .3); mt = ball((.016, .013, .010), (0, .182, .052), mat('mth', '#7a2a30', .5), p['head'], seg=16); cam = Cam(40, 6)
    def f(t, D):
        b = ease((t - 2.35) / .15); i = ease((t - 1.5) / .5) * (1 - ease((t - 2.3) / .15)); k = (1 - ease((t - 2.5) / .18)) * ease(t / .25); put(p, 0, .25, pi, .0); [arm(p, j, .78, -.20, 1.05, .30) for j in (0, 1)]; c.location = (0, -.10, .515); fl(t, k, 5.0); sm(t, ease((t - 2.6) / .2) * (1 - ease((t - 3.4) / .3))); p['head'].rotation_euler = (.14 * i - .20 * b * (1 - ease((t - 2.9) / .3)) - .05, 0, 0); mt.scale = ((b * (1 - ease((t - 2.8) / .15))) + .001,) * 3; [setattr(o, 'scale', (1, 1, 1)) for o in ()]; v = ease((t - 3.0) / .25); blink_p(p, t, (.7, 1.9, 2.0, 3.3)); e = ease(t / D); cam.put(lerp((.10, -1.75, 1.05), (0, -1.40, 1.00), e), (0, .1, .88), (0, 0, .85), .003, t)
    return f

# ---------- flying west ----------
def skyday(a='#3f9fe8', b='#a8dcf8', c='#f4fbff', e=4.4): sky(a, b, c, .95); sun((.8, 0, .55), e, '#fff0cc', .01); sun((1.0, 0, -.7), 1.4, '#ffe8d4', .3)
def s_west():
    """Off she goes."""
    skyday('#2f5fc0', '#ffb08a', '#ffe0b0', 3.6); atoll(False); g, q = plane(); p = aboard(mia('happy'), g); cam = Cam(27)
    def f(t, D): u = t / D; g.location = (1.5 - 4.2 * u ** 1.5, .9 - .6 * u, .62 + 1.5 * max(0, u - .25) ** 1.5); g.rotation_euler = (0, 0, -pi / 2 + .25); g.rotation_euler.x = -.0; from mathutils import Matrix; g.rotation_euler = (Matrix.Rotation(-pi / 2 + .35, 3, 'Z') @ Matrix.Rotation(-.30 * ease((u - .25) / .4), 3, 'X')).to_euler(); q.rotation_euler.y = t * 47; arm(p, 0, 2.6 + .2 * math.sin(t * 14), -.3, .2); arm(p, 1, 1.2, 0, .6); cam.put((.2, -4.0, 1.1), (lerp(.5, -.6, u), 0, lerp(1.0, 1.35, u)), None, .012, t * 2)
    return f
def s_back():
    """Every zone she crosses, a clock runs backwards."""
    skyday(); C_ = [clock(.40, None, c) for c in ('#ff5a8a', '#ffc22e', '#3fc88a', '#5a9af0', '#b07af0')]; g, q = plane(); p = aboard(mia('happy'), g); c, fl = cupcake(.9); cm = cloud_mat(); cl = [(cloud((0, 0, 0), s, cm, i), y, z, i / 9, s) for i, (y, z, s) in enumerate(((3, .1, .8), (5, 2.6, 1.1), (2.4, -.6, .7), (6, 3.6, 1.2), (4, -1.1, 1.0), (7, .9, 1.3), (3.4, 2.9, .6), (5, -1.9, 1.1), (6, -2.8, 1.4)))]; cam = Cam(28)
    def f(t, D):
        g.location = (.15, .0, .72 + .08 * math.sin(t * 2.6)); g.rotation_euler = (.0, .0, -pi / 2 + .50 + .05 * math.sin(t * 1.7)); g.rotation_euler.y = .12 * math.sin(t * 2.1); q.rotation_euler.y = t * 47; p['head'].rotation_euler = (0, 0, .5 * math.sin(t * 1.8)); hold(p, 1, c, 1.25, .7, .15, 0, 0, .05, -.28); fl(t, 0, 0); arm(p, 0, 2.5 + .15 * math.sin(t * 12), -.3, .2); blink_p(p, t, (.9, 2.3))
        for i, (k, go) in enumerate(C_): x = -2.4 + (t * 1.55 - i * 1.05) % 5.25; k.location = (x, .75, 2.02 + .10 * math.sin(t * 2 + i) + .1 * (i % 2)); k.rotation_euler = (0, .12 * math.sin(t * 3 + i), 0); w = ease((x + .7) / 1.4); go(12 - i - w)
        for o, y, z, ph, s in cl: u = (ph + t * 2.4 / (y + 4)) % 1; o.location = ((-1 + 2 * u) * (y + 4) * .62, y, z)
        e = ease(t / D); cam.put(lerp((.3, -4.3, 1.35), (-.2, -4.0, 1.45), e), (0, 0, 1.28), None, .007, t)
    return f
def city(ground_, look, name=None):
    """Mia in front of a famous place, candle lit."""
    p = mia('happy'); c, fl = cupcake(1.3); box((120, 90, .1), (0, 30, -.05), ground_); pl, q = plane(); pl.location = (-.95, 1.5, .52); pl.rotation_euler.z = .8; pl.scale = (.8,) * 3; cam = Cam(28)
    def f(t, D): put(p, .15, 0, pi - .05, .05 * abs(math.sin(t * 7))); hold(p, 0, c, 1.15 + .12 * math.sin(t * 7), 1.05, .10, 0, 0, .05, -.28); fl(t, 1, 1.5); arm(p, 1, 2.5 + .18 * math.sin(t * 13), -.45, .3); p['head'].rotation_euler = (0, .09 * math.sin(t * 7), .12 * math.sin(t * 3)); blink_p(p, t, (.55,)); e = ease(t / D); cam.put(lerp((.05, -2.9, .85), (.0, -2.6, .8), e), look, None, .005, t)
    return f
def s_tokyo():
    """Tokyo: the tower, a pagoda and cherry trees."""
    skyday('#4a6ad0', '#ff9ac0', '#ffe0c8', 3.4); r, w = mat('twr', '#f04a2a', .5), mat('tww', '#fff6ee', .5); g = empty((1.9, 13, 0))
    for i in range(9): a, b = i / 9, (i + 1) / 9; z0, z1 = 9 * a, 9 * b; u = lambda q: 1.7 * (1 - q) ** 1.7 + .12; m = r if i % 2 == 0 else w; [tube([(sx * u(a), sy * u(a), z0), (sx * u(b), sy * u(b), z1)], .085, m, g) for sx in (1, -1) for sy in (1, -1)]; [tube([(sx * u(a), -u(a), z0), (-sx * u(b), -u(b), z1)], .035, m, g) for sx in (1, -1)]; box((2 * u(b) + .1, 2 * u(b) + .1, .08), (0, 0, z1), m, parent=g)
    box((1.9, 1.9, .5), (0, 0, 4.1), w, parent=g, bevel=.05); cyl(.05, 2.4, (0, 0, 10.1), r, parent=g); h = empty((-3.0, 11, 0)); wd, rf = mat('pgw', '#c83a2a', .6), mat('pgr', '#3a4a5a', .7)
    for i in range(4): s = 1.25 - .18 * i; z = 1.35 * i; box((1.5 * s, 1.5 * s, 1.0), (0, 0, z + .5), wd, parent=h); o = lathe([(0, z + 1.55), (.5 * s, z + 1.40), (1.55 * s, z + 1.05), (1.60 * s, z + 1.12), (1.5 * s, z + 1.0), (0, z + 1.0)], rf, parent=h, seg=4); o.rotation_euler.z = pi / 4
    cyl(.04, 1.4, (0, 0, 6.1), mat('gold', '#ffc22e', .22, .9), parent=h); T = Copies(tree((0, 0, 0), 3.4, None, 3, '#ff9ac4')); [T.add((x, y, 0), x, s) for x, y, s in ((-1.9, 6, .7), (2.6, 6.5, .8), (4.2, 9, 1.0), (-5, 8, .9))]; return city(mat('tkg', '#d8c8c0', .9, bump=.3, bump_scale=5), (.1, 2, 1.18))
def s_cairo():
    """Cairo: pyramids at noon."""
    skyday('#2f86e0', '#bfe0f4', '#fff0d0', 4.8); st = mat('pyr', '#e0b060', .95, bump=.9, bump_scale=3, vary=.25); 
    for x, y, s in ((1.9, 15, 4.6), (-4.2, 20, 4.9), (6.5, 24, 4.0)):
        V, F = [], []
        for i in range(15): a, b = s * (1 - i / 15), s * (1 - (i + .0) / 15); box((2 * a, 2 * a, s * 1.25 / 15 + .01), (x, y, s * 1.25 * (i + .5) / 15), st)
    P = [Copies(palm(5, 1)), Copies(palm(5, 2, '#5cae40'))]; [P[i % 2].add((x, y, 0), a, s) for i, (x, y, a, s) in enumerate(((-2.1, 5.5, 2.6, .5), (2.9, 6.5, .2, .55), (-3.3, 8, 1.6, .6)))]; return city(mat('csand', '#eccb86', .95, bump=.7, bump_scale=2, vary=.15), (.1, 2, 1.15))
def s_paris():
    """Paris: the tower at dusk."""
    skyday('#5a5ac8', '#ffb48a', '#ffe8b8', 3.2); m = mat('eif', '#8a5a3a', .6, emit=.25); g = empty((1.5, 14, 0)); u = lambda q: 2.4 * math.exp(-3.1 * q) + .09
    for i in range(12): a, b = i / 12, (i + 1) / 12; z0, z1 = 10 * a, 10 * b; [tube([(sx * u(a), sy * u(a), z0), (sx * u(b), sy * u(b), z1)], .15 * (1 - .6 * a), m, g) for sx in (1, -1) for sy in (1, -1)]; [tube([(sx * u(a), -u(a), z0), (-sx * u(b), -u(b), z1)], .05, m, g) for sx in (1, -1)]
    [box((2 * u(z / 10) + w, 2 * u(z / 10) + w, .22), (0, 0, z), m, parent=g, bevel=.03) for z, w in ((2.2, .5), (4.4, .35), (9.6, .3))]; tube([(-1.75, -2.1, .2), (-1.2, -1.9, 1.55), (0, -1.8, 2.0), (1.2, -1.9, 1.55), (1.75, -2.1, .2)], .10, m, g); cyl(.05, 1.4, (0, 0, 10.5), m, parent=g); W, R_, wn = mat('psw', '#f4e4c8', .8), mat('psr', '#5a6478', .6), mat('pwn', '#ffe08a', .4, emit=1.4)
    for x, y in ((-4.0, 11), (-7.2, 12.5), (6.2, 12)): box((3, 3, 3.4), (x, y, 1.7), W); box((2.7, 2.7, 1.0), (x, y, 3.85), R_, bevel=.25); [box((.42, .05, .70), (x + dx, y - 1.5, z), wn) for dx in (-.9, 0, .9) for z in (1.0, 2.4)]
    T = Copies(tree((0, 0, 0), 2.8, None, 3, '#5a9a3a')); [T.add((x, y, 0), x, .8) for x, y in ((-2.3, 7), (3.3, 7.5), (-.9, 9), (4.6, 9))]; return city(mat('pgr_', '#d8ccb8', .9, bump=.3, bump_scale=5), (.1, 2, 1.18))
def s_newyork():
    """New York: skyline and the statue, lights on."""
    skyday('#1c2a6a', '#8a5ab0', '#ffa88a', 2.2); R = random.Random(5); wn = mat('nwn', '#ffe08a', .4, emit=2.2); B = [mat('nb%d' % i, c, .7) for i, c in enumerate(('#3a4a7a', '#4a3f6a', '#5a5a80', '#2f4468'))]
    for i in range(16): x = -9 + i * 1.25; h = R.uniform(3, 7.5); y = 20 + R.uniform(-1.5, 2); w = 1.1; box((w, w, h), (x, y, h / 2), B[i % 4]); [box((.13, .04, .20), (x + dx, y - w / 2, z), wn) for dx in (-.33, 0, .33) for z in np.arange(.6, h - .3, .5) if R.random() < .6]
    g = empty((-2.6, 15, 0)); [box((s, s, h), (0, 0, z), B[2], parent=g, bevel=.03) for s, h, z in ((1.9, 5.5, 2.75), (1.4, 1.6, 6.3), (.9, 1.2, 7.6))]; cyl(.25, 1.0, (0, 0, 8.6), B[2], .05, g); cyl(.03, 1.3, (0, 0, 9.6), B[2], parent=g); [box((.15, .04, .24), (dx, -.96, z), wn, parent=g) for dx in (-.6, -.2, .2, .6) for z in np.arange(.6, 5.3, .5)]
    s = empty((2.1, 10, 0)); v = mat('lib', '#6fc0a4', .7, bump=.3, bump_scale=8); ps = mat('libp', '#c8b898', .8); box((1.8, 1.8, .7), (0, 0, .35), ps, parent=s, bevel=.04); box((1.1, 1.1, 1.3), (0, 0, 1.3), ps, parent=s, bevel=.04); b = blob([((0, 0, z), (r, r * .8, .35)) for z, r in ((2.1, .44), (2.5, .40), (2.9, .36), (3.3, .32), (3.6, .30))] + [((.24, 0, 3.75), (.12, .12, .14)), ((-.24, 0, 3.75), (.12, .12, .14))], .035, 5, 'lib'); b.data.materials.append(v); b.parent = s; ball((.17, .17, .22), (0, 0, 4.15), v, s); [tube([(.19 * math.sin(a), 0, 4.30 + .1 * math.cos(a)), (.42 * math.sin(a), 0, 4.32 + .36 * math.cos(a))], .022, v, s, [1, .3]) for a in np.linspace(-1.2, 1.2, 7)]; tube([(-.28, 0, 3.75), (-.42, 0, 4.2), (-.42, 0, 4.9)], .09, v, s); cyl(.13, .10, (-.42, 0, 4.95), v, .16, s); ball((.12, .12, .20), (-.42, 0, 5.15), mat('tor', '#ffc22e', .3, emit=3), s); tube([(.28, 0, 3.75), (.36, -.2, 3.3), (.18, -.34, 3.25)], .085, v, s); box((.30, .08, .42), (.16, -.38, 3.35), v, (.2, 0, 0), s, .01); pt((-1.4, -2.0, 2), 42, '#ffe0c0', .4); return city(mat('nyg', '#6a7088', .8, bump=.3, bump_scale=5), (.1, 2, 1.18))
def s_today():
    """Four landings, one date."""
    sky('#cfe0f0', '#e8eef4', '#ffffff', .4); box((8, .1, 5), (0, 1.5, 2), mat('bdw2', '#7ac8f0', .9)); box((8, 7, .1), (0, -1, -.05), mat('bdf', '#a86a3a', .5, coat=.2)); area((-1.8, -2.2, 2.8), (0, 0, 1), 1.6, 120, '#fff0dc'); area((2.2, -1.6, 2.0), (0, 0, 1), 1.0, 30, '#dcebff'); g = empty((.0, .9, 1.48)); wp = mat('cpg', '#ffffff', .7); rd = mat('crd', '#f0382e', .6); box((1.06, .05, 1.14), (0, .03, 0), mat('cbk', '#d8e0e8', .7), parent=g, bevel=.02); [cyl(.03, .10, (x, -.01, .56), mat('ring_', '#8a94a0', .2, .9), parent=g, rot=(pi / 2, 0, 0)) for x in (-.3, .3)]; PG = []
    for i in range(4): e = empty((0, -.004 * (4 - i), .52), g); box((1.0, .004, 1.04), (0, 0, -.52), wp, parent=e); box((1.0, .006, .26), (0, -.001, -.13), rd, parent=e); text('STILL', .13, (0, -.008, -.13), mat('cw', '#ffffff', .6), parent=e, depth=.002); text('TODAY', .23, (0, -.008, -.50), mat('ink', '#22242c', .6), parent=e, depth=.003); text(('TOKYO', 'CAIRO', 'PARIS', 'NEW YORK')[i], .11, (0, -.008, -.84), mat('crd2', '#2f6fd0', .6), parent=e, depth=.002); PG.append(e)
    p = mia('happy'); cam = Cam(34)
    def f(t, D):
        for i, e in enumerate(PG): u = ease((t - .30 - .48 * i) / .32) if i < 3 else 0; e.rotation_euler.x = -2.7 * u; e.hide_render = u >= 1; [setattr(o, 'hide_render', u >= .98) for o in e.children]
        put(p, -.42, .15, pi - .2, .0); w = max(math.sin(pi * min(1, max(0, (t - .2 - .48 * i) / .4))) for i in range(3)); arm(p, 0, 1.2 + .7 * w, .25, .4); k = ease((t - 1.7) / .2); arm(p, 1, .1 + 2.3 * k, -.4 * k + .05, .3); p['head'].rotation_euler = (-.05, 0, .5 - .5 * k); blink_p(p, t, (.6, 1.9)); e_ = ease(t / D); cam.put(lerp((.1, -2.5, 1.25), (.0, -2.15, 1.25), e_), (0, .5, 1.25), None, .004, t)
    return f

# ---------- the last place ----------
def s_baker():
    """Baker Island: flat, tiny, empty."""
    skyday(); atoll(False, False, 2.9); gr = Copies(blob([((.02 * i, 0, .04 + .03 * (i % 2)), (.03, .03, .07)) for i in range(-2, 3)], .008, 3, 'tuft')); gr.root.data.materials.append(mat('dryg', '#b8b45a', .95)) if hasattr(gr, 'root') else None; [o.data.materials.append(mat('dryg', '#b8b45a', .95)) for o in bpy.data.objects if o.name.startswith('tuft') and not o.data.materials]; R = random.Random(3); [gr.add((x, y, .05), R.uniform(0, 6), R.uniform(.6, 1.3)) for x, y in ((R.uniform(-2.1, 2.1), R.uniform(.3, 2.0)) for _ in range(60))]; g, q = plane(); p = aboard(mia('wow'), g); sg = empty((.86, -.30, .02)); sg.scale = (1.3,) * 3; cyl(.035, .95, (0, 0, .48), mat('pst', '#8a5a34', .8, bump=.5), parent=sg); box((.98, .05, .50), (0, -.03, 1.0), mat('sgw3', '#fff6e0', .6), parent=sg, bevel=.02); ik = mat('ink', '#22242c', .6); text('BAKER ISLAND', .115, (0, -.06, 1.10), ik, parent=sg, depth=.003); text('POPULATION 0', .10, (0, -.06, .90), mat('crd', '#f0382e', .6), parent=sg, depth=.003); ds = soft('#f2dca0', .3, .3); DS = [(ball(.10, (0, 0, -9), ds, seg=12), i / 14, R.uniform(-1, 1)) for i in range(14)]; cam = Cam(27)
    def f(t, D):
        u = min(1, t / 1.5); x = lerp(5.5, -.40, 1 - (1 - u) ** 2.2); z = .56 + 2.6 * max(0, 1 - t / .75) ** 1.3 + .10 * abs(math.sin(max(0, t - .75) * 9)) * math.exp(-max(0, t - .75) * 4) * (t > .75); g.location = (x, .55, z); from mathutils import Matrix; g.rotation_euler = (Matrix.Rotation(-pi / 2 + .45, 3, 'Z') @ Matrix.Rotation(.14 * (1 - ease(t / .9)), 3, 'X')).to_euler(); q.rotation_euler.y = t * 47 if t < 1.6 else 75.2 + 10 * (1 - math.exp(-(t - 1.6) * 1.8)); g.scale = (.9,) * 3
        for o, a, r in DS: v = (t - .8 - a * .7) / .9; o.location = (x + .4 + 1.2 * a + r * .3, .5 + r * .3, .1 + .4 * v) if 0 < v < 1 else (0, 0, -9); o.scale = ((.4 + 2 * v) * (1 - v) * 1.5 + .001,) * 3 if 0 < v < 1 else (.001,) * 3
        k = ease((t - 1.9) / .3); p['head'].rotation_euler = (-.05, 0, k * .8 * math.sin((t - 1.9) * 2.6)); arm(p, 0, lerp(1.2, 2.3, k), -.15, lerp(.6, 1.5, k)); arm(p, 1, 1.1, 0, .6); blink_p(p, t, (1.7, 2.9, 3.8)); e = ease((t - .6) / 3.2); cam.put(lerp((.3, -3.9, 1.15), (.15, -4.7, 2.1), e), lerp((.25, .3, 1.12), (.15, .6, .85), e), None, .006 + .02 * math.exp(-max(0, t - .75) * 5) * (t > .75), t * 3)
    return f
def s_behind():
    """Nearly the whole way round: 26 hours."""
    stars(k=.9); sun((1.0, 0, -.5), 3.8, '#fff4e0', .02); g, o = globe(1.0, .3, .6, 0); A = mat('arcg', '#ffc22e', .4, emit=2.2); pts = [geo(-157 - 2.0 * i, 4 + 24 * math.sin(pi * i / 170)) * (1.05 + .10 * math.sin(pi * i / 170)) for i in range(171)]; tr = Trail(pts[::3], .018, A, g); [(ball(.035, pts[j] * .99, mat('pn%d' % j, c, .4, emit=1.5), g)) for j, c in ((0, '#ff4a8a'), (170, '#3fe08a'))]; ho = empty(parent=g); pl, q = plane(); pl.parent = ho; pl.scale = (.12,) * 3; T = empty((0, -1.35, .0)); tx = text('26 HOURS', .34, (0, 0, 0), mat('tw2', '#ffffff', .5, emit=1.4), parent=T, depth=.03); nosh(tx); cam = Cam(33); from mathutils import Matrix
    def f(t, D):
        k = ease(t / 2.4); i = min(169, int(k * 169)); u = k * 169 - i; P = pts[i].lerp(pts[i + 1], u); tr.put(k); n = P.normalized(); d = (pts[i + 1] - pts[i]).normalized(); y = -d; x = y.cross(n).normalized(); z = x.cross(y); ho.location = P + n * .05; ho.rotation_euler = Matrix((x, y, z)).transposed().to_euler(); q.rotation_euler.y = t * 47; faceto(g, -157 - 340 * k + 20, 18); v = ease((t - .6) / .25); T.scale = (max(.001, v * (1 + .2 * math.sin(pi * v))),) * 3; T.location.z = .98; cam.put((0, -5.2, .25), (0, 0, .12), None, .003, t)
    return f
def s_add():
    """26 and 24 make a 50 hour cake."""
    sky('#cfe0f0', '#e8eef4', '#ffffff', .4); box((8, .1, 5), (0, 1.6, 2), mat('bdw3', '#8a6ae0', .9)); box((3.2, 1.6, .08), (0, .3, .46), mat('tbl', '#fff6ee', .4, coat=.3), bevel=.03); box((8, 7, .1), (0, -1, -.05), mat('bdf', '#a86a3a', .5, coat=.2)); area((-1.8, -2.2, 2.8), (0, 0, 1), 1.6, 130, '#fff0dc'); area((2.2, -1.6, 2.0), (0, 0, 1), 1.0, 36, '#dcebff'); iv = mat('tw3', '#ffffff', .5, emit=.5)
    def layer(r, h, col, s1, s2): g = empty(); lathe([(0, 0), (r, 0), (r, h * .88), (r * .96, h), (0, h)], mat('ck' + col, col, .5, sss=.25, coat=.15), parent=g, seg=64); [ball((.034, .034, .034), (r * math.cos(a), r * math.sin(a), .02), mat('pip', '#ffffff', .5, sss=.3), g, seg=14) for a in np.arange(0, 6.28, .17)]; [ball((.034, .034, .05 + .03 * math.sin(i * 2.3)), (r * math.cos(a), r * math.sin(a), h * .90), mat('pip', '#ffffff', .5, sss=.3), g, seg=14) for i, a in enumerate(np.arange(0, 6.28, .17))]; text(s1, .19, (0, -r - .004, h * .55), iv, parent=g, depth=.012); text(s2, .085, (0, -r - .004, h * .28), iv, parent=g, depth=.008); return g
    a, b = layer(.48, .40, '#ff6aa8', '26', 'HOURS'), layer(.37, .38, '#22b8b0', '24', 'HOURS'); T = empty((0, .1, 1.56)); text('50 HOURS', .25, (0, 0, 0), mat('ty', '#ffd23a', .5, emit=1.0), parent=T, depth=.03); p = mia('wow'); ps = text('+', .3, (0, 0, 0), iv, depth=.02); cam = Cam(33)
    def f(t, D):
        k1 = ease(t / .35); a.location = (0, .05, .50 + 1.2 * (1 - k1)); sq = 1 - .12 * math.sin(pi * min(1, max(0, (t - .30) / .25))); a.scale = (2 - sq, 2 - sq, sq); k2 = ease((t - .95) / .35); b.location = (0, .05, lerp(2.9, .90, k2)); s2 = 1 - .14 * math.sin(pi * min(1, max(0, (t - 1.28) / .25))); b.scale = (2 - s2, 2 - s2, s2); k3 = ease((t - 2.0) / .22); T.scale = (max(.001, k3 * (1 + .25 * math.sin(pi * k3))),) * 3; T.rotation_euler = (0, .05 * math.sin(t * 5), 0); put(p, .62, .50, pi + .25, .05 * abs(math.sin(t * 8)) * (t > 2)); u = ease((t - 2.0) / .2); [arm(p, j, lerp(.9, 2.5, u), lerp(.05, -.5, u), lerp(.8, .3, u)) for j in (0, 1)]; p['head'].rotation_euler = (-.10, 0, .35); blink_p(p, t, (.7, 1.7, 2.9)); ps.location = (0, 0, -9); e = ease(t / D); cam.put(lerp((-.15, -2.9, 1.25), (.10, -2.75, 1.3), e), (.09, .1, 1.05), None, .004, t)
    return f
def s_clock():
    """11:59."""
    moonlit(1.0, 2.0, .6); atoll(False, False, 2.9); k, go = clock(.62); k.location = (0, .3, 1.35); pt((-.9, -1.6, 2.0), 40, '#ffe0b0', .3); sc = box((.018, .012, .50), (0, -.085, .20), mat('sec', '#f0382e', .5), parent=empty((0, 0, 0), k)); cam = Cam(36)
    def f(t, D): go(11.983); i = int(t / .35); u = ease((t / .35 - i) / .25); sc.parent.rotation_euler.y = (48 + 2 * (i + u)) * pi / 30; k.rotation_euler.y = .03 * math.sin(t * 60) * math.exp(-((t % .35)) * 14); cam.put(lerp((.05, -2.9, 1.3), (0, -2.2, 1.34), ease(t / D)), (0, 0, 1.32), None, .003, t)
    return f
def closing(face):
    moonlit(1.1, 1.3, .3); atoll(False, False, 2.9); g, q = plane(); g.location = (-1.15, 1.9, .58); g.rotation_euler.z = .8; p = mia(face); c, fl = cupcake(1.35); pt((-.8, -1.2, 1.3), 9, '#ffdcb0', .3); ball(1.4, (-3.0, 30, 9.0), mat('moon', '#fff6dc', .9, emit=1.6)); return p, c, fl, Cam(40, 6)
def s_last():
    """One last candle."""
    p, c, fl, cam = closing('happy')
    def f(t, D): put(p, 0, .25); [arm(p, j, .78, -.20, 1.05, .30) for j in (0, 1)]; c.location = (0, -.10, .515); k = ease((t - .3) / .2); fl(t, k, 5); p['head'].rotation_euler = (.06, 0, .05 * math.sin(t * 2)); blink_p(p, t, (.75,)); cam.put(lerp((-.1, -1.55, 1.02), (0, -1.45, 1.0), ease(t / D)), (0, .1, .88), (0, 0, .85), .003, t)
    return f
def s_wish():
    """Eyes shut. Then a breath."""
    p, c, fl, cam = closing('happy'); sm = smoke(c, (0, 0, .28)); mt = ball((.016, .013, .010), (0, .182, .052), mat('mth', '#7a2a30', .5), p['head'], seg=16)
    def f(t, D): put(p, 0, .25); [arm(p, j, .78, -.20, 1.05, .30) for j in (0, 1)]; c.location = (0, -.10, .515); b = ease((t - 1.0) / .12); fl(t, 1 - ease((t - 1.1) / .15), 5); sm(t, ease((t - 1.2) / .2)); mt.scale = (b + .001,) * 3; p['head'].rotation_euler = (.10 - .18 * b + .0, 0, 0); k = ease(t / .15); [(setattr(o, 'hide_render', k < .15), setattr(o, 'scale', (1, 1, max(.05, k))), setattr(o.location, 'z', .155 + .046 * (1 - k))) for o in p['lids']]; cam.put(lerp((0, -1.45, 1.0), (0, -1.22, .97), ease(t / D)), (0, .1, .88), (0, 0, .85), .003, t)
    return f
def s_again():
    """Again."""
    p, c, fl, cam = closing('happy')
    def f(t, D): k = ease(t / .2); put(p, 0, .25, pi, .09 * abs(math.sin(t * 7.5))); hold(p, 0, c, 1.15, 1.05, .15, 0, 0, .05, -.28); fl(t, 1, 3); arm(p, 1, .1 + 2.5 * k, -.5 * k, .3); p['head'].rotation_euler = (-.06 * k, .10 * math.sin(t * 9), 0); cam.put(lerp((0, -1.22, .97), (0, -1.75, 1.02), ease(t / .5)), (0, .1, .92), (0, .2, .9), .004, t)
    return f
def s_cta():
    """Off after the sunset."""
    skyday('#4a5ad0', '#ff9a8a', '#ffd89a', 3.4); g, q = plane(); p = aboard(mia('happy'), g); cm = cloud_mat(); cl = [(cloud((0, 0, 0), s, cm, i), y, z, i / 9) for i, (y, z, s) in enumerate(((3, .1, .8), (5, 3.0, 1.1), (2.4, -.5, .7), (6, 3.9, 1.2), (4, -1.1, 1.0), (7, .9, 1.3), (3.4, 3.0, .6), (5, -1.9, 1.1), (6, -2.8, 1.4)))]; k, go = clock(.34); k.parent = g; k.location = (0, 2.55, .42); tube([(0, 1.3, .2), (0, 1.8, .15), (0, 2.5, .36)], .008, mat('strg', '#ffffff', .6), g); k.rotation_euler.z = pi / 2; cam = Cam(28)
    def f(t, D):
        g.location = (.10 - .1 * t, 0, 1.0 + .08 * math.sin(t * 2.6)); g.rotation_euler = (0, .10 * math.sin(t * 2.1), -pi / 2 + .62); q.rotation_euler.y = t * 47; go(11.98 - t * 1.2); arm(p, 0, 2.5 + .2 * math.sin(t * 12), -.35, .25); arm(p, 1, 1.15, 0, .6); p['head'].rotation_euler = (0, .06 * math.sin(t * 6), .6); k.rotation_euler = (0, .2 * math.sin(t * 4), pi / 2 - .62); blink_p(p, t, (.8, 2.1, 3.1))
        for o, y, z, ph in cl: u = (ph + t * 2.0 / (y + 4)) % 1; o.location = ((-1 + 2 * u) * (y + 4) * .62, y, z)
        cam.put(lerp((.3, -3.9, 1.5), (0, -3.5, 1.55), ease(t / D)), (.12, 0, 1.38), None, .006, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
