"""Episode: She Woke Up With a New Animal Power Every Day.  Usage: python zoe.py SHOT OUT_DIR [first] [last] [step] [--draft]
Zoe faces +Y at yaw 0 (pi = towards the camera). The bus points along +x, origin under its middle."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from kit2 import surface, forest
from penguin import paint, board
from bees import face_
from army import flakes, snowing
from tooth import glints, burst, gold, place, hnd, fill, star5, shut
from finn import zzz, zs
FPS = 24
SHOTS = {'hold': 2.4, 'one': 1.05, 'thank': 1.6, 'bed': 2.8, 'rack': 3.35, 'bug': 1.9, 'leap': 2.85, 'bank': 2.15, 'shrimp': 1.7, 'punch': 2.6, 'fridge': 1.45, 'bye': 1.4, 'wings': 1.25, 'dive': 1.9, 'early': 2.3, 'beetle': 1.5, 'laugh': 1.45, 'slide': 3.2, 'dung': 1.9, 'catch': 2.0, 'tons': 2.9, 'sloth': 2.35, 'cta': 2.75}
FAST = {'bed', 'leap', 'punch', 'fridge', 'bye', 'dive', 'slide', 'bug', 'bank'}
SUIT = dict(mon='#6cc83a', tue='#18b8a8', wed='#5f7fb8', thu='#4a3a5a', fri='#b89468')
# ---------- cast ----------
def zoe(day='mon', face='happy', s=.72, hood=True):
    """Ginger fringe, two braids, and the pajamas of the day."""
    c = SUIT[day]; p = person(skin='#f4c8a4', hair='#d8622a', shirt=c, pants=c, shoes=c, style='short', face=face, scale=s, head=1.42); lids(p); stand(p); h, b = p['head'], p['body']; M = mat('pj' + day, c, .8, sheen=.5); H = mat('hair', '#d8622a', .6, bump=.7, bump_scale=45); F = mat('frk', '#d08a5a', .7)
    for q in (1, -1): tube([(q * .15, .03, .12), (q * .19, .06, .0), (q * .17, .09, -.12)], .030, H, h, [1, 1.1, .6]); ball((.03, .03, .025), (q * .17, .09, -.14), mat('bnd', '#ffd23a', .5), h, seg=12); [ball(.0065, (q * x, .158, z), F, h, seg=6) for x, z in ((.075, .105), (.095, .115), (.088, .095))]
    if not hood: return p
    ball((.205, .185, .205), (0, -.055, .185), M, h)
    if day == 'mon':
        for q in (1, -1): tube([(q * .07, -.02, .36), (q * .11, .0, .46), (q * .17, .03, .50)], .012, M, h); ball(.028, (q * .17, .03, .50), mat('tip', '#ffdc2a', .4, emit=.3), h, seg=12)
        ball((.13, .03, .20), (0, .10, .22), mat('bel', '#d8f0a0', .8), b)
    if day == 'tue':
        for q, k in ((1, '#ff7a2a'), (-1, '#ff7a2a')): tube([(q * .07, .02, .36), (q * .10, .05, .45)], .018, M, h); ball((.05, .05, .055), (q * .105, .055, .48), mat('eyv', '#ffffff', .2, coat=1), h, seg=16); ball((.022, .02, .026), (q * .105, .098, .485), mat('blk', '#101018', .1, coat=1), h, seg=12)
        for e in p['elbows']: ball((.095, .10, .11), (0, .01, -.27), mat('glv', '#ff5a2a', .35, coat=.6), e)
        [box((.34 - .02 * i, .25, .035), (0, .0, .08 + .11 * i), mat('rb%d' % i, k, .6), parent=b, bevel=.016) for i, k in enumerate(('#ffb02a', '#ff5a5a', '#5a7aff', '#ffdc3a'))]
    if day == 'wed':
        ball((.04, .065, .028), (0, .155, .345), mat('bkk', '#ffc02a', .35, coat=.5), h, (-.35, 0, 0)); ball((.13, .03, .20), (0, .10, .22), mat('bel2', '#f4ead8', .8), b); W2 = mat('fth', '#3f5a90', .7)
        for a, e, q in zip(p['arms'], p['elbows'], (1, -1)): [ball((.022, .075 - .008 * i, .05), (q * .01, -.07, -.06 - .07 * i), W2, a, seg=14) for i in range(4)]; [ball((.020, .09 - .010 * i, .055), (0, -.07, -.03 - .07 * i), W2, e, seg=14) for i in range(4)]
    if day == 'thu':
        ball((.20, .13, .27), (0, -.13, .24), mat('shl', '#2a2238', .12, coat=1, metal=.2), b); cyl(.032, .17, (0, .05, .43), mat('hrn', '#2a2238', .15, coat=1), .006, h, (-.55, 0, 0)); [tube([(q * .10, .02, .34), (q * .16, .06, .42)], .011, M, h) for q in (1, -1)]
    if day == 'fri':
        [ball((.045, .02, .065), (q * .115, .125, .30), mat('slm', '#5a4028', .8), h, seg=14) for q in (1, -1)]; ball((.14, .03, .05), (0, .115, .34), mat('slf', '#e8d4a8', .8), h)
    return p
def bus(par=None, kids=4):
    """Stubby yellow school bus. Front at +x; windows with faces on the -y side."""
    g = empty(parent=par); Y = mat('busy', '#ffb60a', .3, coat=.6); K = mat('busk', '#22242c', .5); G = mat('busg', '#8fd0f4', .1, coat=1, emit=.25); box((2.05, 1.05, .98), (-.20, 0, .80), Y, parent=g, bevel=.10); box((.62, .92, .52), (1.02, 0, .57), Y, parent=g, bevel=.08); box((1.95, .96, .05), (-.2, 0, 1.30), mat('bust', '#ffffff', .5), parent=g, bevel=.02); box((2.6, 1.0, .10), (.0, 0, .27), K, parent=g)
    for y in (-.535, .535): box((2.10, .02, .045), (-.20, y, .62), K, parent=g); box((2.10, .02, .03), (-.20, y, .74), K, parent=g)
    text('SCHOOL BUS', .17, (-.20, -.535, .48), mat('bust2', '#22242c', .6), (pi / 2, 0, 0), g, .004); box((.03, .86, .42), (.825, 0, 1.03), G, parent=g, bevel=.01); W = []
    for x in (-.78, .88):
        for y in (-.46, .46): w = empty((x, y, .24), g); cyl(.235, .16, (0, 0, 0), mat('tyr', '#1c1d22', .8), parent=w, rot=(pi / 2, 0, 0)); cyl(.11, .17, (0, 0, 0), mat('hub', '#d8dce4', .3, .6), parent=w, rot=(pi / 2, 0, 0)); [box((.03, .175, .16), (0, 0, 0), K, (0, a, 0), w) for a in (0, pi / 2)]; W.append(w)
    for q in (1, -1): cyl(.085, .05, (1.33, q * .30, .62), mat('hdl', '#fff6d8', .2, coat=1, emit=1.5), parent=g, rot=(0, pi / 2, 0)); ball((.05, .05, .05), (.70, q * .36, 1.35), mat('bred', '#ff3a2a', .3, emit=.8), g, seg=14)
    box((.05, .55, .18), (1.33, 0, .58), K, parent=g, bevel=.02); HD = []; R = random.Random(4)
    for i in range(4):
        x = -.98 + .46 * i; box((.37, .03, .40), (x, -.522, 1.0), K, parent=g, bevel=.02); box((.32, .03, .35), (x, -.530, 1.0), G, parent=g, bevel=.015)
        if i < kids: h = empty((x, -.50, .95), g); ball((.115, .10, .125), (0, 0, 0), mat('bks%d' % i, ('#f0c6a0', '#8a5a3a', '#e0a070', '#f4d0b0')[i], .5), h, seg=22); ball((.125, .085, .09), (0, .02, .075), mat('bkh%d' % i, ('#3a2418', '#14100c', '#e8c04a', '#a8502a')[i], .7), h, seg=20); [ball((.020, .012, .030), (q * .042, -.095, .01), mat('blk', '#101018', .1, coat=1), h, seg=10) for q in (1, -1)]; ball((.022, .010, .022), (0, -.095, -.055), mat('mth', '#7a1f2a', .5), h, seg=10); HD.append(h)
    return dict(g=g, w=W, kids=HD)
def jig(B, t, k=1): [setattr(h, 'location', (-.98 + .46 * i + .02 * math.sin(t * 7 + i * 2) * k, -.50, .95 + .025 * abs(math.sin(t * 9 + i * 1.3)) * k)) for i, h in enumerate(B['kids'])]
def critter(col, col2, s=.3, horn=False, legs=True):
    """Shiny cartoon beetle, facing -Y."""
    r = empty(); r.scale = (s,) * 3; A = mat('cr' + col, col, .15, coat=1, metal=.15); B = mat('cr' + col2, col2, .2, coat=.8); ball((.46, .58, .40), (0, .30, .46), A, r); box((.012, .9, .02), (0, .32, .852), B, parent=r); ball((.40, .22, .33), (0, -.16, .46), B, r); h = empty((0, -.42, .50), r); ball((.30, .24, .27), (0, 0, 0), A, h); pu, ey = face_(h, .27, .0); [tube([(q * .12, -.02, .2), (q * .22, -.10, .36), (q * .34, -.16, .38)], .020, B, h) for q in (1, -1)]; L = []
    if horn: cyl(.07, .36, (0, -.14, .32), B, .01, h, (.5, 0, 0))
    for q in (1, -1):
        for y in (-.15, .22, .55) if legs else (): a = empty((q * .34, y, .36), r); tube([(0, 0, 0), (q * .28, 0, .06), (q * .36, -.04, -.34)], .038, B, a); L.append((a, q))
    return dict(r=r, h=h, eyes=ey, legs=L)
def scuttle(c, t, k=1): [setattr(a, 'rotation_euler', (0, 0, .30 * math.sin(t * 16 + i * 2.1) * k)) for i, (a, q) in enumerate(c['legs'])]
def cblink(c, t, T): k = max([max(0, 1 - abs(t - x) / .09) for x in T] + [0]); [setattr(e, 'scale', (1, 1, max(.08, 1 - k))) for e in c['eyes']]
# ---------- sets ----------
def daylit(k='day'): c = dict(day=('#2b7fe0', '#8ecbf6', '#f0f7ff'), dawn=('#5a7fd0', '#ffc0a0', '#ffe6c0'), snow=('#6aa4e0', '#bcdcf4', '#f6fbff'))[k]; sky(*c, .95); sun(dict(day=(.80, 0, .55), dawn=(1.05, 0, .8), snow=(.85, 0, .5))[k], dict(day=4.4, dawn=3.8, snow=3.4)[k], dict(day='#fff0d0', dawn='#ffc890', snow='#fff4e4')[k], .012)
def town(k='day', bank=True):
    """Road running away from us, houses both sides."""
    daylit(k); S = k == 'snow'; box((500, 500, .1), (0, 80, -.06), mat('tg', '#f2f7ff' if S else '#78c04a', .95, bump=.7, bump_scale=3, vary=.15)); box((3.4, 200, .06), (0, 80, -.03), mat('trd', '#aab4c4' if S else '#6a7078', .9, bump=.4, bump_scale=8)); W = mat('kw', '#e4ded0', .8); [box((1.1, 200, .08), (q * 2.3, 80, -.01), W) for q in (1, -1)]; [box((.10, 1.0, .01), (0, 1 + 2.4 * i, .006), mat('ln', '#fff2b0', .8)) for i in range(24)]; g = empty()
    for i, (x, y, w, r, a) in enumerate(((-7.6, 9, '#ffb8a0', '#7a4a8a', pi / 2), (7.6, 8, '#ffe08a', '#c8583a', -pi / 2), (-7.6, 20, '#a8e0c8', '#4a6a9a', pi / 2), (7.6, 19, '#c8b8f0', '#5a8a6a', -pi / 2), (-7.6, 31, '#ffd8a0', '#a8483a', pi / 2), (7.6, 30, '#a0d0f0', '#7a4a8a', -pi / 2))): house((x, y, 0), w, r, g, seed=i + 3, rot=a)
    forest([(-3.5, 4.5, 0), (3.5, 14, 0), (-3.5, 14.5, 0), (3.5, 25, 0), (-3.4, 25, 0), (3.5, 36, 0), (-3.5, 36, 0)], 4.2, ('#dfeaf6', '#cfe0f0', '#eef5fb') if S else ('#58b03a', '#7cc83e', '#3f9a44')); return g
def room(c='#ffe2b0', day=True):
    """Bedroom corner: wall, window, rug."""
    sky('#9fd0f6', '#cfe8fb', '#f4f9ff', .7); W = mat('rw', c, .9, bump=.1, bump_scale=20); box((7, .12, 4), (0, 1.75, 2), W); box((7, 6, .08), (0, -.6, -.04), mat('rf', '#c08a58', .5, bump=.25, bump_scale=7, vary=.2)); box((7, .05, .14), (0, 1.67, .07), mat('rb', '#ffffff', .6)); ball((1.25, .85, .03), (0, -.25, .0), mat('rug', '#ff8aa8', .95, sheen=.6, bump=.8, bump_scale=40)); box((1.0, .04, 1.1), (.98, 1.69, 1.75), mat('wnf', '#ffffff', .6), bevel=.02); box((.86, .04, .96), (.98, 1.675, 1.75), mat('wng', '#a8dcff', .2, emit=1.0)); box((.04, .05, .96), (.98, 1.66, 1.75), mat('wnf', '#ffffff', .6)); box((.86, .05, .04), (.98, 1.66, 1.75), mat('wnf', '#ffffff', .6)); area((-1.8, -3.4, 3.0), (0, .4, .8), 2.2, 190, '#fff0dc'); area((1.6, -1.0, 3.2), (0, .6, .6), 1.4, 60, '#e0f0ff')
def bedset(y=.75, c='#5a8ae8'): W = mat('bdw', '#ffffff', .5); box((1.15, 1.75, .28), (-.15, y, .24), W, parent=None, bevel=.03); box((1.25, .09, 1.0), (-.15, y + .9, .52), W, bevel=.05); q = blob([((-.15 + x, y - .15 + v, .42), (.34, .36, .13)) for x in (-.3, 0, .3) for v in (-.5, -.1, .2)], .03, 4, 'bq'); q.data.materials.append(mat('bq', c, .9, sheen=.5, bump=.3, bump_scale=12)); ball((.34, .20, .11), (-.15, y + .62, .50), mat('plw', '#ffffff', .9, sheen=.5)); return q
def bridge():
    """Snowy creek bed with a small icy bridge behind, rail broken."""
    daylit('snow'); S = mat('snw', '#f2f7ff', .7, bump=.3, bump_scale=6); o = surface(lambda x, y: 2.55 * _ss(2.3, 5.2, abs(x)) * _ss(-2, 1.5, y) + .10 * noise.noise(Vector((x * .8, y * .8, 2))) * _ss(.8, 2.5, abs(x)) - .02, np.linspace(-22, 22, 160), np.linspace(-9, 46, 150), S, 'bank'); box((160, 120, .1), (0, 100, 2.3), S); ic = mat('ice', '#bfe4f8', .06, coat=1); box((14, 2.6, .22), (0, 2.6, 2.55), mat('stn', '#9a8f88', .85, bump=.7, bump_scale=3, vary=.3)); box((14, 2.4, .03), (0, 2.6, 2.675), ic); P = mat('ral', '#c8503a', .6)
    for x in np.arange(-6.5, 6.6, .5):
        if abs(x - .1) > 1.25: box((.07, .07, .55), (x, 1.40, 2.93), P); ball((.055, .05, .03), (x, 1.40, 3.22), S, seg=10)
        box((.07, .07, .55), (x, 3.8, 2.93), P)
    [box((5.3, .05, .07), (q * 3.95 + .1, 1.40, z), P) for q in (1, -1) for z in (2.95, 3.12)]; box((14, .05, .07), (0, 3.8, 3.12), P); box((.9, .05, .07), (-1.0, 1.25, 2.80), P, (.2, .7, .3)); box((.9, .05, .07), (1.2, 1.25, 2.82), P, (.2, -.6, -.3)); [cyl(.012 + .03, .05, (0, 0, -9), ic) for _ in range(1)]; [cyl(.035, .32 + .14 * (i % 3), (-5 + .33 * i, 1.33, 2.30 - .07 * (i % 3)), ic, .003, rot=(pi, 0, 0)) for i in range(31)]; forest([(-5.5, 9, 2.4), (5.6, 10, 2.4), (-8, 14, 2.4), (8.4, 15, 2.4), (2, 20, 2.4), (-2.5, 22, 2.4), (-5.5, 2.2, 2.4), (6.2, 2.0, 2.4)], 4.6, ('#3f7a5a', '#4f8f68', '#cfe0ea'))
    return flakes(60, 2)
# ---------- shots ----------
def held(t, B, p, tilt=0, lift=0): h = hnd(p, 1) if lift else (hnd(p, 0) + hnd(p, 1)) / 2; B['g'].location = (h.x + .05, h.y + .05, h.z - .205)
def s_hold():
    """Hook."""
    F = bridge(); B = bus(); p = zoe('thu', 'wow'); place(p, 0, 0, pi); B['g'].rotation_euler = (0, 0, -.42); fill((0, 0, .9), 90, -3.6, 2); cam = Cam(36)
    def f(t, D): snowing(F, t); w = .012 * math.sin(t * 34); [arm(p, i, 2.95, .10, .10) for i in (0, 1)]; p['root'].location.x = w * .5; [setattr(p['legs'][i], 'rotation_euler', (.25, (.16, -.16)[i], 0)) for i in (0, 1)]; [setattr(k, 'rotation_euler', (-.40, 0, 0)) for k in p['knees']]; p['root'].location.z = -.035; held(t, B, p); B['g'].rotation_euler = (.02 * math.sin(t * 5), .05 * math.sin(t * 3.1) + w * .6, -.42); [setattr(x, 'rotation_euler', (0, 2.5 * t, 0)) for x in B['w']]; jig(B, t); p['head'].rotation_euler = (-.05, .05 * math.sin(t * 6), .1 * math.sin(t * 3)); blink_p(p, t, (.8, 1.7)); cam.put(lerp((.5, -6.2, 1.0), (-.1, -5.2, 1.15), ease(t / D)), (.05, 0, 1.45), None, .008, t)
    return f
def s_one():
    """And a wave."""
    F = bridge(); B = bus(); p = zoe('thu', 'happy'); place(p, 0, 0, pi); fill((0, 0, .9), 90, -3.6, 2); cam = Cam(44)
    def f(t, D): snowing(F, t); k = ease((t - .12) / .2); arm(p, 1, 2.98, .04, .06); arm(p, 0, lerp(2.95, 2.3, k), lerp(.1, -.55, k) + .25 * math.sin(t * 16) * k, .1 + .3 * k); held(t, B, p, lift=1); B['g'].rotation_euler = (0, .05 * math.sin(t * 4), -.42); jig(B, t); p['head'].rotation_euler = (.0, .10 * k, .0); blink_p(p, t, (.6,)); cam.put(lerp((.15, -4.0, .95), (.1, -3.4, 1.0), ease(t / D)), (.0, 0, 1.16), None, .006, t)
    return f
def dball(par=None, r=.5): o = ball(r, (0, 0, 0), mat('dng', '#8a5a30', .95, bump=1.0, bump_scale=6, vary=.4), par); R = random.Random(2); [tube([Vector(d) * r * 1.0, Vector(d) * r * 1.05 + Vector((R.uniform(-.1, .1), R.uniform(-.1, .1), R.uniform(-.1, .1)))], .008, mat('strw2', '#e0c070', .8), o) for d in [Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized() for _ in range(40)]]; return o
def savanna(): daylit('day'); o = surface(lambda x, y: .07 * noise.noise(Vector((x * .9, y * .9, 1))), np.linspace(-14, 14, 110), np.linspace(-5, 30, 130), mat('svn', '#e0b060', .95, bump=.8, bump_scale=8, vary=.25), 'svn'); box((240, 200, .1), (0, 120, -.1), mat('svf', '#d8a850', .95)); G = mat('sgr', '#a8b03a', .8); R = random.Random(6); [tube([(x, y, 0), (x + R.uniform(-.1, .1), y, .3), (x + R.uniform(-.3, .3), y, .6)], .018, G, taper=[1, .8, .2]) for s in (1, -1) for c in range(9) for cx, cy in [(s * R.uniform(1.4, 4.5), R.uniform(.5, 9))] for x, y in [(cx + R.uniform(-.2, .2), cy + R.uniform(-.2, .2)) for _ in range(6)]]; forest([(-6, 22, 0), (7, 26, 0), (1, 34, 0)], 6, ('#8ab04a', '#7aa03a')); [ball((a, 10, h), (x, 110, 0), mat('svh%d' % i, c, .95), seg=36) for i, (x, a, h, c) in enumerate(((-30, 40, 16, '#c8a070'), (34, 46, 20, '#b89068')))]
def s_thank():
    """A small bow from the expert."""
    savanna(); c = critter('#3a2c58', '#57407a', .62, True); o = dball(None, .50); fill((0, 0, .5), 70, -3, 1.6); cam = Cam(42); G = glints(10)
    def f(t, D): k = ease(t / .7); c['r'].location = (-.42, lerp(1.2, .1, k), .0); c['r'].rotation_euler = (.25 * math.sin(pi * ease((t - .75) / .7)), 0, .25); scuttle(c, t, 1 - k); o.location = (.62, .45, .5); o.rotation_euler = (0, .5 * k, 0); cblink(c, t, (.5, 1.1)); burst(G, (-.42, -.3, .9), t, .9, .5, .6); cam.put(lerp((.1, -3.4, .9), (.0, -2.9, .75), ease(t / D)), (.05, 0, .52), None, .006, t)
    return f
def s_bed():
    """Monday. Boing."""
    room(); q = bedset(.75, '#7ad0ff'); p = zoe('mon', 'wow'); cal = board([('MONDAY', 1.0)], (.72, .26), (-.98, 1.62, 1.62), '#ffffff', 0, .125, '#e0402a', '#e0402a'); G = glints(14, '#e0ff90'); cam = Cam(34)
    def f(t, D):
        T = ((.25, .55, .35), (.95, .60, .60), (1.72, .75, 1.25)); z = 0; u = -1; sq = 0
        for a, d, h in T:
            if a <= t < a + d: u = (t - a) / d; z = h * 4 * u * (1 - u)
            sq = max(sq, math.exp(-max(0, t - a - d) * 12) if t >= a + d else 0, _ss(a - .15, a, t) * (t < a))
        place(p, -.15, .45, pi + .2 * math.sin(t * 2), .50 + z - .06 * sq); p['root'].scale = (.72 * (1 + .08 * sq), .72 * (1 + .08 * sq), .72 * (1 - .14 * sq)); q.scale.z = 1 - .2 * sq; q.location.z = .08 * sq; up = min(1, z * 2.2); [arm(p, i, .2 + 2.3 * up, .25 - .6 * up, .2) for i in (0, 1)]; [(setattr(p['legs'][i], 'rotation_euler', (.7 * up, 0, 0)), setattr(p['knees'][i], 'rotation_euler', (-1.2 * up, 0, 0))) for i in (0, 1)]; burst(G, (-.15, .3, .6), t, 1.72, .7, .6); blink_p(p, t, (.1, .8, 1.6)); cam.put(lerp((.3, -3.9, 1.35), (.0, -3.7, 1.45), ease(t / D)), (-.02, .5, 1.15), None, .008, t)
    return f
def s_rack():
    """One power a day."""
    room('#bfe6d8'); W = mat('rkw', '#e0b070', .6, bump=.3, bump_scale=6); box((1.9, .05, .13), (0, 1.64, 1.78), W, bevel=.02); D_ = list(SUIT.items()); K = []; N = ('MON', 'TUE', 'WED', 'THU', 'FRI')
    for i, (d, c) in enumerate(D_):
        x = -.72 + .36 * i; g = empty((x, 1.56, 1.72)); M = mat('pjh' + d, c, .85, sheen=.5); cyl(.014, .10, (0, .03, .03), W, parent=g, rot=(pi / 2, 0, 0)); o = blob([((0, 0, -.28), (.11, .05, .18)), ((.09, 0, -.18), (.05, .04, .05)), ((-.09, 0, -.18), (.05, .04, .05)), ((.12, 0, -.28), (.035, .035, .12)), ((-.12, 0, -.28), (.035, .035, .12)), ((.05, 0, -.56), (.05, .045, .18)), ((-.05, 0, -.56), (.05, .045, .18)), ((0, 0, -.06), (.085, .06, .09))], .012, 4, 'pjb'); o.data.materials.append(M); o.parent = g; b = board([(N[i], 1.0)], (.25, .12), (x, 1.61, 1.99), '#ffffff', 0, .085, '#2a3a5a', c); K.append((g, b))
    Gd = mat('hk', '#ffdc2a', .4); [(tube([(q * .03, -.03, .02), (q * .05, -.03, .10)], .008, Gd, K[0][0]), ball(.016, (q * .05, -.03, .11), Gd, K[0][0], seg=8)) for q in (1, -1)]; [ball((.05, .05, .055), (q * .14, -.01, -.42), mat('glv', '#ff5a2a', .35, coat=.6), K[1][0], seg=16) for q in (1, -1)]; ball((.03, .05, .02), (0, -.07, -.03), mat('bkk', '#ffc02a', .35, coat=.5), K[2][0], seg=14); cyl(.018, .09, (0, -.03, .05), mat('hrn', '#2a2238', .15, coat=1), .004, K[3][0], (.5, 0, 0)); [ball((.025, .015, .035), (q * .04, -.055, -.05), mat('slm', '#5a4028', .8), K[4][0], seg=12) for q in (1, -1)]
    p = zoe('mon', 'wow', hood=False); place(p, -.05, .35, 0); cam = Cam(40)
    def f(t, D):
        i = min(4, int(max(0, t - .35) / .55)); a = t - .35 - .55 * i
        for j, (g, b) in enumerate(K): k = math.exp(-max(0, t - .35 - .55 * j) * 5) * (t > .35 + .55 * j); g.rotation_euler = (0, .3 * math.sin((t - .35 - .55 * j) * 16) * k, 0); b.scale = (1 + .5 * k,) * 3; g.location.y = 1.56 - .12 * k
        yw = pi * (1 - ease(t / .3)) * 0; u = ease((t - 2.9) / .3); p['root'].rotation_euler.z = lerp(.28 - .14 * i - .14 * ease(a / .15) if t > .35 else .28, pi, u); arm(p, 0, .2 + 1.6 * (1 - u), .1, .2); arm(p, 1, .15 + 2.4 * u, .1 - .4 * u, .2); p['head'].rotation_euler = (.12 * (1 - u), 0, 0); blink_p(p, t, (3.15,)); cam.put(lerp((.15, -4.3, 1.45), (.0, -3.5, 1.35), ease(t / D)), (0, .9, 1.22), None, .006, t)
    return f
def s_bug():
    """The froghopper."""
    daylit('day'); [nosh(ball((r, r, r), (x, y, z), mat('bok%d' % i, c, .9, emit=.15), seg=24)) for i, (x, y, z, r, c) in enumerate(((-2.5, 9, .2, 2.4, '#7ac84a'), (2.8, 10, .8, 2.8, '#5ab04a'), (.2, 12, -1.5, 3.5, '#8ad85a'), (-3.4, 13, 4.4, 1.6, '#ffc8dc')))]; st = tube([(-1.4, .5, -2), (-.6, .3, -.3), (.3, .2, .02), (1.8, .3, .1)], .10, mat('stm', '#5aa83a', .5, coat=.3)); L = mat('lf0', '#62b83e', .5, coat=.3); [ball((.5, .22, .03), (x, .3, z), L, rot=(0, a, b), seg=24) for x, z, a, b in ((1.3, .3, -.5, .3), (-1.1, -.5, .6, -.4))]; c = critter('#c8d83a', '#4a8a2a', .46); G = glints(16, '#d8ffb0', .012); rl = text('100x', .42, (.0, -.3, 1.95), mat('hx', '#ffffff', .4, emit=1.2), (pi / 2, 0, 0), None, .02); fill((0, 0, .5), 60, -3, 1.6); cam = Cam(40)
    def f(t, D): k = _ss(.95, 1.25, t); u = max(0, t - 1.28); c['r'].location = (0, .15, .06 - .09 * k * (u == 0) + 16 * u); c['r'].rotation_euler = (-.45 * k, 0, .30); c['r'].scale = (.46 * (1 + .12 * k * (u == 0)), .46, .46 * (1 - .25 * k * (u == 0) + .5 * (u > 0))); c['h'].rotation_euler.z = .3 * math.sin(t * 3) * (1 - k); cblink(c, t, (.35, .8)); scuttle(c, t, .3 * (1 - k)); burst(G, (0, .1, .2), t, 1.28, .7, .6); rl.scale = (.001,) * 3; cam.put(lerp((.2, -3.2, .8), (.0, -2.7, .7), ease(t / 1.2)), (0, 0, .50 + 1.0 * ease(u / .5)), None, .006 + .02 * (u > 0), t)
    return f
def s_leap():
    """A hundred times her own length."""
    town(); p = zoe('mon', 'wow'); M = cloud_mat(); [cloud((x, y, z), s, M, i) for i, (x, y, z, s) in enumerate(((-7, 30, 16, 5), (8, 42, 22, 6), (-3, 55, 30, 7), (5, 25, 30, 4)))]; PF = [ball(1, (0, 0, -9), M, seg=16) for _ in range(12)]; B = empty((0, 0, 0)); cam = Cam(30)
    def f(t, D):
        k = _ss(.0, .28, t); u = max(0, t - .3); T = 2.9; z = 42 * (u / T) * (1 - .5 * u / T) * 1.5; y = 7.5 * u; sq = k * (u == 0); place(p, 0, y, 0 if t < .0 else pi * 0 + .3 * math.sin(t * 2), z - .0); p['root'].rotation_euler = (.0 - .35 * min(1, u * 3), 0, .25 * math.sin(t * 3) + pi * (1 - 0)); p['root'].scale = (.72, .72, .72 * (1 - .22 * sq)); up = min(1, u * 5); [arm(p, i, .3 - .9 * sq * 1 + 2.4 * up, .2 - .6 * up + .15 * math.sin(t * 14 + i) * up, .2) for i in (0, 1)]; [(setattr(p['legs'][i], 'rotation_euler', (.5 * sq * 2 - .3 * up + .5 * math.sin(t * 9 + i * pi) * up, 0, 0)), setattr(p['knees'][i], 'rotation_euler', (-1.0 * sq - .5 * up, 0, 0))) for i in (0, 1)]
        for i, o in enumerate(PF): a = i * pi / 6; q = u; o.location = (1.2 * math.cos(a) * ease(q / .5), 1.2 * math.sin(a) * ease(q / .5), .12) if q > 0 else (0, 0, -9); o.scale = (.22 * max(.01, math.sin(pi * min(1, q / .7))),) * 3
        blink_p(p, t, (.9, 1.8)); h = ease(u / .5); cam.put((.5 * h, y - 3.4 - .5 * h, lerp(1.3, z + 2.2, h)), (0, y, z + .75 - .55 * h), None, .012, t, .05 * math.sin(t * 2))
    return f
def s_bank():
    """Ta-da. Roof of the bank."""
    daylit('day'); W = mat('bkw', '#f0e6d0', .7, bump=.2, bump_scale=6); g = empty(); box((4.2, 3, 7), (0, 1.5, -3.5), W, parent=g); box((4.5, 3.3, .22), (0, 1.5, .0), W, parent=g, bevel=.03); box((4.5, .22, .34), (0, -.05, .28), W, parent=g, bevel=.03); tri = bpy.data.meshes.new('ped'); tri.from_pydata([(x, y, z) for y in (-.28, .0) for x, z in ((-2.3, -1.15), (2.3, -1.15), (0, -.15))], [], [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)]); [cyl(.20, 3.4, (x, -.42, -3.35), W, parent=g) for x in (-1.7, -.6, .6, 1.7)]; box((4.5, .7, .3), (0, -.3, -1.45), W, parent=g, bevel=.03); text('BANK', .62, (0, -.14, -.66), mat('bkt', '#2a4a7a', .5), (pi / 2, 0, 0), None, .03); [box((.5, .05, 1.1), (x, -.02, -2.7), mat('wng2', '#4a7aa8', .1, coat=1)) for x in (-1.15, 0, 1.15)]; R = random.Random(3); [box((3, 3, h), (x, y, -8 + h / 2), mat('tw%d' % (i % 4), ('#ffb8a0', '#ffe08a', '#a8e0c8', '#c8b8f0')[i % 4], .8)) for i, (x, y, h) in enumerate([(s * R.uniform(5, 14), R.uniform(8, 40), R.uniform(3, 7.5)) for s in (1, -1) for _ in range(9)])]; box((200, 200, .1), (0, 90, -8), mat('tg', '#78c04a', .95)); p = zoe('mon', 'happy'); [tube([(x, .4, .1), (x, .4, .5)], .0, W) for x in ()]; PF = [ball(1, (0, 0, -9), cloud_mat(), seg=16) for _ in range(10)]; pg = []
    G = glints(14); fill((0, .6, .9), 90, -3.4, 2); cam = Cam(44); Pm = mat('pgn', '#8a94a8', .6), mat('pgo', '#ff9a3a', .5), mat('blk', '#101018', .1, coat=1)
    for x, q in ((-1.15, 1), (1.2, -1)): b = empty((x, .0, .46)); ball((.15, .10, .11), (0, 0, .13), Pm[0], b, seg=20); ball((.07, .065, .07), (q * .11, -.01, .26), Pm[0], b, seg=18); cyl(.018, .07, (q * .19, -.02, .25), Pm[1], .002, b, (0, q * pi / 2, 0)); ball(.014, (q * .13, -.07, .275), Pm[2], b, seg=8); [cyl(.008, .07, (s * .03, 0, .03), Pm[1], parent=b) for s in (1, -1)]; pg.append((b, q, x))
    def f(t, D):
        u = t - .32; z = max(0, 9 * (.32 - t) * 1.2) if u < 0 else 0; sq = math.exp(-max(0, u) * 7) * (u >= 0); place(p, 0, .55, pi, .11 + z); p['root'].scale = (.72 * (1 + .12 * sq), .72 * (1 + .12 * sq), .72 * (1 - .25 * sq)); k = ease((u - .35) / .2); [arm(p, i, .6 + 1.9 * k, .5 - 1.1 * k, .2) for i in (0, 1)]; [(setattr(p['legs'][i], 'rotation_euler', (.8 * sq, 0, 0)), setattr(p['knees'][i], 'rotation_euler', (-1.3 * sq, 0, 0))) for i in (0, 1)]; p['head'].rotation_euler = (-.2 * sq, .08 * k * math.sin(t * 5), 0)
        for i, o in enumerate(PF): a = i * pi / 5; o.location = (1.0 * math.cos(a) * ease(u / .5), .6 + .7 * math.sin(a) * ease(u / .5), .2) if u > 0 else (0, 0, -9); o.scale = (.20 * max(.01, math.sin(pi * min(1, max(0, u) / .6))),) * 3
        for b, q, x in pg: v = max(0, u - .02); b.location = (x - q * .0 + (-q) * -2.2 * v * (-1 if x > 0 else -1) * (1 if x > 0 else -1) * -1 if False else x + (1 if x > 0 else -1) * 1.5 * v, .0, .46 + 1.6 * v); b.rotation_euler = (0, .3 * math.sin(t * 40) * (v > 0), 0)
        blink_p(p, t, (.32, 1.4)); burst(G, (0, .3, 1.1), t, .75, .7, .7); cam.put(lerp((.4, -4.9, .9), (.0, -4.4, .75), ease(t / D)), (0, .2, .30), None, .006 + .05 * sq, t)
    return f
def reef():
    """Bright shallow sea."""
    sky('#0a78c8', '#1f9ad8', '#3fc0e0', .9); sun((.35, .1, 0), 3.0, '#dff8ff', .1); o = surface(lambda x, y: .14 * noise.noise(Vector((x * .7, y * .7, 3))), np.linspace(-10, 10, 90), np.linspace(-4, 22, 110), mat('snd', '#f0dca8', .95, bump=.6, bump_scale=10), 'snd'); box((120, 60, .1), (0, 50, -.15), mat('sndf', '#8ac8d0', .95)); R = random.Random(5)
    for i, (x, y, c) in enumerate(((-1.5, 1.6, '#ff6a8a'), (1.7, 2.0, '#ffa03a'), (-2.4, 4.0, '#b86aff'), (2.7, 4.6, '#ff5a5a'), (.8, 6, '#ffd03a'), (-.9, 6.5, '#ff8ab8'))): M = mat('crl%d' % i, c, .6, bump=.5, bump_scale=12, sss=.2); [tube([(x, y, -.05), (x + a * .4, y + R.uniform(-.1, .1), h * .5), (x + a, y, h)], .075, M, taper=[1.1, .9, .7]) for a, h in [(R.uniform(-.55, .55), R.uniform(.5, 1.2)) for _ in range(6)]]
    m = mat('bb3', '#e8fbff', .05, coat=1, emit=.5); B = [(nosh(ball(R.uniform(.015, .04), (0, 0, -9), m, seg=10)), R.uniform(-1.6, 1.6), R.uniform(-.5, 3), R.uniform(0, 3.2), R.uniform(.4, .8)) for _ in range(24)]; return B
def bubbles(B, t): [setattr(o, 'location', (x + .05 * math.sin(t * 3 + z * 4), y, (z + v * t) % 3.2)) for o, x, y, z, v in B]
def mantis(s=.62):
    """Mantis shrimp, side-on, head towards +x, front turned a bit to us."""
    g = empty(); g.scale = (s,) * 3; C = ('#1fb89a', '#2aa0d8', '#3ac86a', '#18a8b8', '#5ad04a', '#2a8ae0'); [ball((.20, .25 - .012 * i, .24 - .014 * i), (-.17 * i, 0, .42 + .02 * math.sin(i)), mat('ms%d' % (i % 6), C[i % 6], .2, coat=1), g, seg=26) for i in range(8)]; [ball((.10, .13, .016), (-1.38, y, .36), mat('mst', '#ff5a8a', .3, coat=.8), g, (0, .2, a), 18) for y, a in ((-.12, .5), (0, 0), (.12, -.5))]; h = empty((.24, 0, .58), g); ball((.25, .22, .22), (0, 0, 0), mat('msh', '#2ad0a0', .2, coat=1), h); E = []
    for q in (1, -1): tube([(.10, q * .08, .14), (.16, q * .13, .32)], .03, mat('msh', '#2ad0a0', .2, coat=1), h); e = empty((.17, q * .14, .40), h); ball((.11, .10, .12), (0, 0, 0), mat('mse', '#ffffff', .15, coat=1), e, seg=24); ball((.05, .05, .06), (.055, -.065, .0), mat('blk', '#101018', .1, coat=1), e, seg=16); ball(.016, (.075, -.11, .03), mat('mhl', '#ffffff', .3, emit=1), e, seg=8); E.append(e); tube([(.20, q * .05, .05), (.45, q * .12, .25), (.75, q * .22, .22)], .014, mat('ant', '#ff8a3a', .4), h)
    tube([(.21, -.14, -.05), (.25, -.06, -.10), (.26, .05, -.05)], .012, mat('blk', '#101018', .1, coat=1), h); [tube([(-.17 * i, q * .16, .30), (-.17 * i + .03, q * .26, .12), (-.17 * i, q * .24, -.02)], .026, mat('mlg', '#ffb03a', .4, coat=.5), g) for i in range(5) for q in (1, -1)]; A = []
    for q in (1, -1): a = empty((.22, q * .17, .36), g); tube([(0, 0, 0), (.16, 0, -.10), (.14, 0, .02)], .06, mat('mcl', '#ff6a2a', .3, coat=.8), a); ball((.11, .09, .10), (.16, 0, .05), mat('mcb', '#ff3a2a', .2, coat=1), a, seg=22); A.append(a)
    return dict(g=g, h=h, eyes=E, arms=A)
def s_shrimp():
    """Hello."""
    B = reef(); m = mantis(.72); m['g'].location = (-.05, .2, .05); fill((0, 0, .7), 70, -3, 1.6, '#e0f8ff'); cam = Cam(40)
    def f(t, D): bubbles(B, t); m['g'].rotation_euler.z = -.55; m['g'].location = (lerp(-.7, .12, ease(t / .6)), .2, .05 + .02 * math.sin(t * 5)); [setattr(e, 'rotation_euler', (0, .3 * math.sin(t * 5 + i * 1.5), .4 * math.sin(t * 3.3 + i * 2))) for i, e in enumerate(m['eyes'])]; k = ease((t - 1.0) / .2); [setattr(a, 'rotation_euler', (0, -.35 * k * (1 + .2 * math.sin(t * 22 + i * 3)), 0)) for i, a in enumerate(m['arms'])]; cam.put(lerp((.3, -3.1, .95), (.1, -2.6, .8), ease(t / D)), (-.05, 0, .62), None, .008, t)
    return f
def s_punch():
    """Fifty miles an hour."""
    B = reef(); m = mantis(.66); m['g'].rotation_euler.z = -.25; S = mat('clm', '#f0c8a0', .5, bump=.6, bump_scale=14); R = random.Random(3); sh = empty((.72, .02, .48)); PC = [(ball((R.uniform(.07, .13), R.uniform(.05, .10), R.uniform(.07, .13)), (0, 0, 0), S, sh, seg=14), Vector((R.uniform(-.14, .14), R.uniform(-.14, .14), R.uniform(-.16, .16))), Vector((R.uniform(.8, 4), R.uniform(-1.5, 1), R.uniform(-.5, 2.8)))) for _ in range(26)]; FL = star5(None, (.52, -.25, .55), .34, mat('pow', '#fff2a0', .4, emit=3)); G = glints(24, '#ffffff', .016); tt = text('50 MPH', .30, (.0, -.5, 1.38), mat('pwt', '#ffffff', .4, emit=.9), (pi / 2, 0, 0), None, .02); fill((0, 0, .7), 70, -3, 1.6, '#e0f8ff'); cam = Cam(38)
    def f(t, D):
        bubbles(B, t); a = _ss(.5, .95, t); h = .98; u = max(0, t - h); p_ = ease(u / .06) * (1 - .8 * ease((u - .15) / .3)); m['g'].location = (-.02 - .10 * a * (u == 0) + .14 * p_, .1, .04 + .02 * math.sin(t * 5)); [setattr(x, 'rotation_euler', (0, .6 * a * (u == 0) - .5 * p_, 0)) for x in m['arms']]; [setattr(x, 'location', (.22 + .34 * p_, q * .17, .36 + .08 * p_)) for x, q in zip(m['arms'], (1, -1))]
        for o, b, v in PC: o.location = b + v * (1 - math.exp(-u * 2.5)) * .5 - Vector((0, 0, .5 * u * u)); o.rotation_euler = (v.x * u * 3, v.y * u * 3, 0)
        FL.scale = (max(.001, math.sin(pi * min(1, u / .22))) * 1.3 if u > 0 else .001,) * 3; burst(G, (.5, -.05, .5), t, h, .8, .8); tt.scale = (.001,) * 3; cam.put(lerp((.1, -3.3, .9), (.05, -2.9, .8), ease(t / D)), (.22, 0, .66), None, .006 + .06 * math.exp(-u * 8) * (u > 0), t)
    return f
def fridge(par=None):
    g = empty(parent=par); M = mat('frg', '#f4f4ee', .25, coat=.8); box((.78, .62, .98), (0, 0, .51), M, parent=g, bevel=.05); box((.78, .62, .52), (0, 0, 1.28), M, parent=g, bevel=.05); H = mat('frh', '#aab2bc', .2, .9); [box((.035, .05, h), (.28, -.34, z), H, parent=g, bevel=.01) for h, z in ((.4, .68), (.24, 1.24))]; [box((.09, .02, .07), (x, -.318, z), mat('mg%d' % i, c, .5), (0, a, 0), g, .008) for i, (x, z, c, a) in enumerate(((-.2, .80, '#ff5a5a', .2), (-.05, .88, '#ffd02a', -.2), (-.18, 1.32, '#4ab8ff', .1)))]; box((.20, .012, .24), (-.10, -.316, .58), mat('ppr', '#ffffff', .8), (0, .06, 0), g); [ball((.03, .008, .03), (-.10 + x, -.325, .60 + z), mat('drw', '#ff8a2a', .7), g, seg=10) for x, z in ((0, .05), (-.04, -.03), (.04, -.03))]; return g
def kitchen(hole=False):
    sky('#9fd0f6', '#cfe8fb', '#f4f9ff', .7); W = mat('kwl', '#ffd9c0', .9); box((7, 6, .08), (0, -.6, -.04), checker('kfl', '#ffffff', '#8ad0c8', 2.2)); T = mat('ktl', '#ffffff', .2, coat=.8); C = mat('kcb', '#4aa8a0', .5)
    if not hole: box((7, .12, 4), (0, 1.3, 2), W)
    else: [box(s, l, W) for s, l in (((3.1, .12, 4), (-1.55 - .44 + .5, 1.3, 2)), ((3.1, .12, 4), (1.55 + .44 + .5, 1.3, 2)), ((.88, .12, 2.4), (.5, 1.3, 2.83)))]
    for x in (-1.15, 1.9): box((1.3 if x < 0 else .9, .6, .82), (x, .95, .41), C, parent=None, bevel=.02); box((1.34 if x < 0 else .94, .66, .05), (x, .93, .85), T, bevel=.01); [box((.02, .02, .14), (x + q * .06, .635, .62), mat('frh', '#aab2bc', .2, .9)) for q in (1, -1)]; box((1.3 if x < 0 else .9, .4, .6), (x, 1.05, 1.95), C, bevel=.02)
    cyl(.10, .16, (-1.3, .9, .96), mat('ktp', '#ff6a5a', .3, coat=.8)); tube([(-1.40, .9, 1.0), (-1.47, .9, 1.06)], .02, mat('ktp', '#ff6a5a', .3, coat=.8)); ball((.12, .12, .05), (-.85, .9, .91), mat('bwl', '#ffffff', .4)); [ball(.05, (-.88 + .05 * i, .88, .95), mat('orn', '#ff9a2a', .5), seg=14) for i in range(3)]; area((-1.8, -3.4, 3.0), (0, .4, .8), 2.2, 200, '#fff0dc'); area((1.6, -1.0, 3.2), (0, .6, .6), 1.4, 60, '#e0f0ff')
def s_fridge():
    """High five!"""
    kitchen(); R_ = fridge(); R_.location = (.5, .72, 0); p = zoe('tue', 'happy'); FL = star5(None, (.33, .10, 1.12), .42, mat('pow', '#fff2a0', .4, emit=3)); G = glints(20); cam = Cam(38)
    def f(t, D):
        k = ease(t / .45); h = .92; w = _ss(.5, .85, t); u = max(0, t - h); hit = ease((t - h + .07) / .07); place(p, lerp(-1.1, -.28, k), .0, lerp(pi * 1.5, pi * 1.5 + .55, k) if False else pi + 1.45 - .25, 0); dz = walk(p, t, 2.6, .5 * (1 - k), False); [setattr(x, 'rotation_euler', (0, 0, 0)) for x in (p['knees'] if k >= 1 else [])]; arm(p, 1, .2, .1, .3); arm(p, 0, .3 + 1.9 * w - .55 * hit, .3 * w * (1 - hit) - .05, .7 * w * (1 - hit)); p['body'].rotation_euler = (-.22 * hit, 0, .25 * w * (1 - hit)); p['head'].rotation_euler = (.1, 0, 0); R_.location = (.5 + .2 * u, .72 + 3.2 * u, .9 * u); R_.rotation_euler = (-.5 * ease(u / .5), 0, 0); R_.scale = (1, 1 - .25 * math.exp(-u * 12) * (u > 0), 1); FL.scale = (max(.001, math.sin(pi * min(1, u / .25)) if u > 0 else .001),) * 3; burst(G, (.33, .2, 1.12), t, h, .8, .7); blink_p(p, t, (.3,)); cam.put(lerp((-.2, -4.0, 1.2), (.05, -3.5, 1.1), ease(t / D)), (.10, .2, .98), None, .006 + .10 * math.exp(-u * 7) * (u > 0), t)
    return f
def s_bye():
    """Goodbye, fridge."""
    kitchen(True); box((120, 100, .1), (0, 52, -.2), mat('tg', '#78c04a', .95, bump=.7, bump_scale=3)); [ball((a, 10, h), (x, 90, 0), mat('byh%d' % i, c, .95), seg=36) for i, (x, a, h, c) in enumerate(((-30, 40, 12, '#7fb878'), (34, 46, 16, '#8cc088')))]; R_ = fridge(); R_.scale = (1,) * 3; p = zoe('tue', 'wow'); place(p, -.38, .2, pi + .25); S = mat('pwh', '#ffffff', .8); R = random.Random(1); [box((R.uniform(.05, .14),) * 3, (R.uniform(.0, 1.0), R.uniform(.9, 1.5), .04), mat('kwl', '#ffd9c0', .9), (R.uniform(0, 3), R.uniform(0, 3), 0)) for _ in range(16)]; DU = [(nosh(ball(1, (0, 0, -9), soft('#fff4e8', .5, .3), seg=14)), R.uniform(.1, .9), R.uniform(0, 1)) for _ in range(8)]; cam = Cam(38)
    def f(t, D):
        u = t + .15; R_.location = (.5 + .55 * u, 2.5 + 16 * u, .6 + 5.2 * u - 1.6 * u * u); R_.rotation_euler = (-3.2 * u, .8 * u, 0); k = ease((t - .55) / .25); p['head'].rotation_euler = (0, 0, -.75 * (1 - k)); arm(p, 0, .5, .2, 1.2); arm(p, 1, .2 + 2.3 * k, .1 - .55 * k + .28 * math.sin(t * 15) * k, .2); [(setattr(o, 'location', (x, 1.2, .1 + 1.3 * ((ph + .4 * t) % 1))), setattr(o, 'scale', (.10 + .15 * t,) * 3)) for o, x, ph in DU]; blink_p(p, t, (.45, 1.1)); cam.put(lerp((.1, -3.6, 1.15), (.1, -3.2, 1.15), ease(t / D)), (.12, .4, 1.02), None, .006, t)
    return f
def s_wings():
    """Wednesday, up on the roof."""
    town('dawn'); F = mat('roof', '#7a4a8a', .8, bump=.6, bump_scale=5, vary=.35); [box((3.4, 2.6, .12), (0, q * .95 + .55, 1.15 - .0), F, (q * -.55, 0, 0)) for q in (1, -1)]; cyl(.09, 3.4, (0, .55, 1.83), F, rot=(0, pi / 2, 0)); p = zoe('wed', 'happy'); place(p, 0, .5, pi, 1.90); fill((0, .4, 2.6), 80, -3.2, 1.8); cam = Cam(40)
    def f(t, D): k = ease((t - .25) / .25); [arm(p, i, .15 + .25 * k, .15 + 1.15 * k + .18 * math.sin(t * 15) * k, .12) for i in (0, 1)]; p['head'].rotation_euler = (.08, 0, .2 * math.sin(t * 3)); blink_p(p, t, (.2, .9)); cam.put(lerp((.3, -3.9, 2.0), (-.1, -3.4, 2.25), ease(t / D)), (0, .5, 2.52), None, .006, t)
    return f
def s_dive():
    """Over two hundred."""
    town('dawn'); M = cloud_mat(); C = [cloud((s * (1.8 + .5 * (i % 3)), 3 + i * 4, 31 - i * 3.0), 1.7, M, i) for i in range(8) for s in (1, -1)]; p = zoe('wed', 'wow'); m = mat('stk', '#ffffff', .5, emit=1.2); R = random.Random(2); S = [(nosh(ball((.007, .007, .5), (0, 0, -9), m, seg=8)), R.uniform(0, 6.3), R.uniform(.8, 1.9), R.uniform(0, 1)) for _ in range(40)]; L = pt((0, 0, 0), 120, '#ffe4c8', .6); cam = Cam(32); d = Vector((0, .80, -.60)).normalized()
    def f(t, D):
        u = t * (1 + .25 * t); c = Vector((.3 * math.sin(t * 3), -2 + 20 * u * .8, 34 - 20 * u * .6)); p['root'].rotation_euler = (-(pi / 2 + .64), .5 * math.sin(t * 3.2), 0); p['root'].location = c - d * .9; w = .05 * math.sin(t * 40); [arm(p, i, .1, .70 + w - .35 * ease((t - .5) / .4), .1) for i in (0, 1)]; p['head'].rotation_euler = (1.30, 0, 0); q = d.to_track_quat('Z', 'Y')
        for o, a, r, ph in S: z = 3 - 7 * ((ph + 2.6 * t) % 1); o.location = c + q @ Vector((r * math.cos(a), r * math.sin(a), z)); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q
        L.location = c + Vector((0, 1.6, .8)); blink_p(p, t, (.8,)); cam.put(c + Vector((1.5 - .9 * t / D, 2.9, -.45)), c + Vector((-.05, .05, .05)), None, .03, t, .10 * math.sin(t * 2.5))
    return f
def s_early():
    """Nobody is here yet."""
    daylit('dawn'); box((120, 120, .1), (0, 40, -.05), mat('tg', '#78c04a', .95, bump=.7, bump_scale=3, vary=.15)); box((2.2, 12, .06), (0, -3, .0), mat('kw', '#e4ded0', .8)); B = mat('scb', '#c8603f', .85, bump=.6, bump_scale=9, vary=.2); W = mat('scw', '#fff6e4', .6); box((8, 4, 3.6), (0, 4.0, 1.8), B); box((8.3, 4.3, .2), (0, 4, 3.65), W, bevel=.02); box((2.0, .5, 4.5), (0, 1.9, 2.25), B); box((2.2, .7, .18), (0, 1.9, 4.5), W, bevel=.02); text('SCHOOL', .36, (0, 1.63, 2.50), mat('sct', '#ffffff', .5, emit=.4), (pi / 2, 0, 0), None, .02); [box((.52, .06, 1.35), (q * .28, 1.63, .72), mat('scd', '#2f6a8a', .5), bevel=.02) for q in (1, -1)]; [ball(.03, (q * .08, 1.58, .70), gold(), seg=12) for q in (1, -1)]; [box((.9, .06, 1.0), (x, 1.98, z), mat('wng3', '#ffe0a0' if 0 else '#3f6a90', .1, coat=1)) for x in (-2.9, -1.7, 1.7, 2.9) for z in (1.1, 2.6)]; ck = empty((0, 1.60, 3.30)); cyl(.34, .05, (0, 0, 0), W, parent=ck, rot=(pi / 2, 0, 0)); _torus(.34, .035, (0, -.02, 0), mat('blk', '#101018', .1, coat=1), ck, (pi / 2, 0, 0)); K = mat('blk', '#101018', .1, coat=1); [box((.02, .01, .05), (.27 * math.sin(i * pi / 6), -.03, .27 * math.cos(i * pi / 6)), K, (0, i * pi / 6, 0), ck) for i in range(12)]; ha = empty((0, -.04, 0), ck); box((.035, .012, .17), (0, 0, .08), K, parent=ha); ma = empty((0, -.05, 0), ck); box((.022, .012, .25), (0, 0, .12), K, parent=ma); ha.rotation_euler.y = (5 + 1 / 6) * pi / 6; ma.rotation_euler.y = pi / 3; sg = board([('OPENS', .8), ('8:00', 1.3)], (.52, .36), (.92, 1.0, .95), '#ffffff', -.1, .13, '#2a3a5a', '#2f6a8a'); cyl(.02, .8, (.92, 1.03, .4), W); forest([(-4.2, 2.5, 0), (4.4, 2.3, 0), (-5, 9, 0), (6, 9, 0)], 4, ('#58b03a', '#7cc83e')); p = zoe('wed', 'happy'); bp = mat('bpk', '#ff5a8a', .7); box((.24, .12, .28), (0, -.16, .30), bp, parent=p['body'], bevel=.04); M = cloud_mat(); PF = [ball(1, (0, 0, -9), M, seg=16) for _ in range(10)]; fill((0, 0, .9), 80, -3.4, 1.8); cam = Cam(36)
    def f(t, D):
        u = t - .22; z = max(0, -u * 9); sq = math.exp(-max(0, u) * 8) * (u > 0); place(p, -.22, .15, pi + (-.0 if u < .5 else .0), z); p['root'].scale = (.72, .72, .72 * (1 - .2 * sq)); [arm(p, i, .2 + .3 * sq, .2 + 1.0 * (1 - ease((u - .1) / .3)), .2) for i in (0, 1)]; k = ease((t - .95) / .2); arm(p, 1, .2 + .9 * k, -.10 * k + .12, .2 + 1.5 * k) if t > .9 else None; p['head'].rotation_euler = (-.30 * k * 0, .0, .55 * math.sin(pi * ease((t - .4) / .6))); p['head'].rotation_euler.x = -.10 * k
        for i, o in enumerate(PF): a = i * pi / 5; o.location = (-.22 + .8 * math.cos(a) * ease(u / .5), .15 + .6 * math.sin(a) * ease(u / .5), .08) if u > 0 else (0, 0, -9); o.scale = (.16 * max(.01, math.sin(pi * min(1, max(0, u) / .6))),) * 3
        blink_p(p, t, (.5, 1.3, 2.0)); cam.put(lerp((.1, -4.8, 1.0), (.0, -4.3, 1.2), ease(t / D)), (0, .3, 1.42), None, .006, t)
    return f
def playground(): town('snow'); return flakes(50, 4)
def s_beetle():
    """Thursday. Oh."""
    F = playground(); p = zoe('thu', 'sad'); place(p, .0, .0, pi); o = dball(None, .42); o.location = (.72, .25, .42); fill((0, 0, .9), 80, -3.2, 1.8); cam = Cam(42)
    def f(t, D): snowing(F, t); [arm(p, i, .15 + .5 * math.sin(pi * ease(t / .9)), .5 * math.sin(pi * ease(t / .9)) + .08, .3) for i in (0, 1)]; p['head'].rotation_euler = (-.25 * math.sin(pi * ease((t - .1) / 1.0)), 0, -.3 * math.sin(pi * ease((t - .5) / .9))); blink_p(p, t, (.4, 1.1)); o.rotation_euler.y = .1 * math.sin(t * 2); cam.put(lerp((.2, -3.6, 1.0), (.1, -3.2, .9), ease(t / D)), (.14, 0, .74), None, .005, t)
    return f
def s_laugh():
    """Ha. Ha."""
    F = playground(); K = [person(skin=s, hair=h, shirt=c, pants='#3a4a6a', style=st, face='happy', scale=.74, head=1.4) for s, h, c, st in (('#8a5a3a', '#14100c', '#ff5a4a', 'curly'), ('#f0c6a0', '#e8c04a', '#ffb02a', 'bun'), ('#d8a070', '#3a2418', '#4ab8ff', 'messy'))]; [(lids(k), stand(k), place(k, x, y, pi + a)) for k, (x, y, a) in zip(K, ((-.62, .1, .25), (.0, .45, 0), (.64, .05, -.25)))]; [ball((.034, .014, .030), (0, .154, .060), mat('lau', '#8a1f2a', .5), k['head'], seg=16) for k in K]; HA = [text('HA', .20, (0, 0, -9), mat('haa', '#ffffff', .4, emit=.9), (pi / 2, 0, 0), None, .012) for _ in range(5)]; fill((0, 0, .9), 90, -3.2, 1.8); cam = Cam(42)
    def f(t, D):
        snowing(F, t)
        for i, k in enumerate(K): w = math.sin(t * 17 + i * 2); k['root'].location.z = .03 * abs(w); k['body'].rotation_euler.x = .10 + .07 * w; k['head'].rotation_euler = (.15 + .08 * w, 0, 0); arm(k, 0, .95, -.15, 1.5) if i != 2 else arm(k, 0, .95, -.25, 1.4); arm(k, 1, 1.5, -.05, .05) if i == 1 else arm(k, 1, .95, -.2, 1.5); shut(k)
        for i, o in enumerate(HA): q = (t * .8 + i * .2) % 1; o.location = (-.7 + .36 * i, -.2, 1.15 + .45 * q); o.scale = (max(.001, math.sin(pi * q)),) * 3; o.rotation_euler.y = .2 * math.sin(i * 2)
        cam.put(lerp((.1, -3.6, .95), (.0, -3.2, .92), ease(t / D)), (0, 0, .86), None, .008, t)
    return f
def s_slide():
    """Ice."""
    F = bridge(); B = bus(); cam = Cam(34); fill((0, 0, 2.6), 130, -4, 2.4); S = mat('snw', '#f2f7ff', .7); R = random.Random(2); SN = [(ball(R.uniform(.03, .08), (0, 0, -9), S, seg=10), R.uniform(-1, 1), R.uniform(-2.4, .2), R.uniform(.6, 2.4)) for _ in range(24)]; p = zoe('thu', 'wow', .66); place(p, -1.35, -.5, pi + 1.1, .0)
    def f(t, D):
        snowing(F, t); k = ease(t / 1.25); u = max(0, t - 1.35); s = ease(u / 1.0); B['g'].location = (lerp(-4.4, .1, k) + .1 * s, lerp(2.9, 2.5, k) - 1.05 * s, 2.70 - .10 * s * s); B['g'].rotation_euler = (.0 + .42 * s + .04 * math.sin(t * 7) * (s >= 1), .0, lerp(0, -.5, _ss(.4, 1.3, t)) - .1 * s + .05 * math.sin(t * 9) * (1 - s)); [setattr(w, 'rotation_euler', (0, 9 * t * (t < .6) + 5.4 * (t >= .6), 0)) for w in B['w']]; jig(B, t, 2.2)
        for o, x, v, w in SN: q = max(0, t - 1.5); o.location = (.1 + x, 1.3 + v * .5 * q, 2.8 + w * q - 4 * q * q) if q > 0 else (0, 0, -9)
        r = ease((t - 2.0) / 1.1); place(p, lerp(-1.15, -.40, r), -.5, pi + 1.3, .0); walk(p, t, 3.4, .8 * (t > 2.0)) if t > 2.0 else [arm(p, i, 1.0, -.1, 1.6) for i in (0, 1)]; p['head'].rotation_euler = (.45, 0, 0); cam.put(lerp((.3, -6.2, 2.3), (.0, -5.4, 1.9), ease(t / D)), lerp((-.4, 1.8, 2.6), (-.05, .8, 1.95), ease(t / D)), None, .008 + .012 * (u > 0), t)
    return f
def s_dung():
    """The real one."""
    savanna(); c = critter('#3a2c58', '#57407a', .34, True); o = dball(None, .95); E = empty(); fill((0, 0, .8), 80, -3.4, 1.8); tt = text('1,100x', .36, (.15, -1.05, .95), mat('hx2', '#ffffff', .4, emit=1.2), (pi / 2, 0, 0), None, .02); cam = Cam(36)
    def f(t, D): x = lerp(-.35, .25, t / D); o.location = (x + .35, .4, .93); o.rotation_euler = (0, .6 * t, 0); c['r'].location = (x - .78, .05, .02); c['r'].rotation_euler = (0, -.18, pi / 2 - .45); scuttle(c, t, 1); cblink(c, t, (.6, 1.4)); tt.location = (x + .35, -.66, .98); tt.scale = (.001,) * 3; cam.put(lerp((-.3, -4.6, 1.0), (.1, -4.1, .95), ease(t / D)), (.02, 0, .90), None, .006, t)
    return f
def s_catch():
    """Got you."""
    F = bridge(); B = bus(); p = zoe('thu', 'wow'); S = mat('snw', '#f2f7ff', .7); PF = [ball(1, (0, 0, -9), S, seg=14) for _ in range(14)]; G = glints(16); fill((0, 0, .9), 100, -3.6, 2); cam = Cam(36)
    def f(t, D):
        snowing(F, t); u = max(0, t - .38); sq = ease(u / .12) * (1 - ease((u - .25) / .8)); place(p, 0, 0, pi, -.16 * sq - .02); [arm(p, i, 2.95, .10, .10) for i in (0, 1)]; [(setattr(p['legs'][i], 'rotation_euler', (.15 + .75 * sq, (.16, -.16)[i], 0)), setattr(p['knees'][i], 'rotation_euler', (-.25 - 1.3 * sq, 0, 0))) for i in (0, 1)]; held(t, B, p); d = max(0, .38 - t); B['g'].location.z += 9 * d * d + 2.2 * d; B['g'].location.y += 1.6 * d; B['g'].rotation_euler = (.9 * d + .02 * math.sin(t * 40) * sq, .03 * math.sin(t * 31) * sq, -.42); jig(B, t, 2)
        for i, o in enumerate(PF): a = i * pi / 7; o.location = (1.1 * math.cos(a) * ease(u / .5), .8 * math.sin(a) * ease(u / .5), .10 + .3 * math.sin(pi * min(1, u / .6))) if u > 0 else (0, 0, -9); o.scale = (.13 * max(.01, math.sin(pi * min(1, u / .7))),) * 3
        burst(G, (0, -.3, 1.35), t, .38, .9, .6); p['head'].rotation_euler = (.3 * (1 - ease(u / .3)) - .15 * sq, 0, .03 * math.sin(t * 40) * sq); blink_p(p, t, (.45, 1.5)); cam.put(lerp((-.3, -5.4, .9), (.05, -4.9, 1.05), ease(t / D)), (.05, 0, 1.42), None, .006 + .12 * math.exp(-u * 7) * (u > 0), t)
    return f
def s_tons():
    """Thirty tons, easy."""
    F = bridge(); B = bus(); p = zoe('thu', 'happy'); place(p, 0, 0, pi); K = [person(skin=s, hair=h, shirt=c, pants='#3a4a6a', style=st, face='wow', scale=.66, head=1.4) for s, h, c, st in (('#8a5a3a', '#14100c', '#ff5a4a', 'curly'), ('#d8a070', '#3a2418', '#4ab8ff', 'messy'))]; [(lids(k), stand(k), place(k, x, .9, pi + a)) for k, (x, a) in zip(K, ((-1.05, 1.0), (1.05, -1.0)))]; fill((0, 0, .9), 100, -3.6, 2); tt = board([('30+ TONS', 1.0)], (.95, .24), (0, -.55, .22), '#22242c', 0, .15, '#ffdc3a', '#ffb60a'); G = glints(18); cam = Cam(36)
    def f(t, D):
        snowing(F, t); z = .05 * ease(t / .5); k = ease((t - 1.9) / .25); arm(p, 1, 2.98, .04, .06); arm(p, 0, lerp(2.95, .7, k), lerp(.1, .55, k), lerp(.1, 2.1, k)); held(t, B, p, lift=1); B['g'].rotation_euler = (0, .04 * math.sin(t * 3), -.42 + .10 * math.sin(t * 1.2)); jig(B, t, 1.6); tt.scale = (max(.001, ease((t - .95) / .15) * (1 + .4 * math.exp(-max(0, t - 1.1) * 9))),) * 3; p['head'].rotation_euler = (0, .12 * k, .1 * math.sin(t * 3)); [(setattr(q['head'], 'rotation_euler', (.45 - .05 * math.sin(t * 8), 0, 0)), [arm(q, i, .2 + 2.2 * k + .25 * math.sin(t * 15 + i) * k, -.35 * k + .1, .2) for i in (0, 1)], setattr(q['root'].location, 'z', .10 * abs(math.sin(t * 9)) * k)) for q in K]; burst(G, (0, -.3, 1.0), t, 2.0, 1.0, .7); blink_p(p, t, (.6, 1.6, 2.5)); cam.put(lerp((.35, -5.9, 1.0), (-.1, -5.5, 1.1), ease(t / D)), (.12, 0, 1.28), None, .006, t)
    return f
def s_sloth():
    """Friday."""
    daylit('day'); box((120, 120, .1), (0, 40, -.05), mat('tg', '#78c04a', .95, bump=.7, bump_scale=3, vary=.15)); g = empty(); house((.5, 13, 0), '#ffb8a0', '#7a4a8a', g, seed=3); forest([(-5, 8, 0), (5.5, 9, 0), (-8, 16, 0), (8, 18, 0)], 5, ('#58b03a', '#7cc83e')); B = mat('brn', '#8a5a34', .9, bump=.8, bump_scale=5, vary=.3); tube([(-2.6, .3, -.2), (-2.4, .3, 1.0), (-2.2, .25, 2.2), (-2.3, .3, 3.6)], .26, B); tube([(-2.3, .25, 1.75), (-1.2, .1, 1.90), (.2, .0, 1.86), (1.7, .1, 1.95)], .075, B, taper=[1.5, 1, .9, .6]); L = mat('lf1', '#5ab83a', .6, coat=.2); R = random.Random(4); [ball((.13, .07, .02), (R.uniform(-2, 1.8), R.uniform(-.25, .35), 2.05 + R.uniform(0, .5)), L, rot=(R.uniform(-.6, .6), R.uniform(-.6, .6), R.uniform(0, 6)), seg=12) for _ in range(90)]; p = zoe('fri', 'happy', .78); r = p['root']; E = empty((0, 0, 0)); Z = zzz(); fill((0, 0, 1.2), 90, -3.2, 1.8); bf = None; cam = Cam(40); [arm(p, i, 1.62, .0, .05) for i in (0, 1)]; [(setattr(p['legs'][i], 'rotation_euler', (1.55, 0, 0)), setattr(p['knees'][i], 'rotation_euler', (-.15, 0, 0))) for i in (0, 1)]
    def f(t, D): a = .05 * math.sin(t * 1.9); r.rotation_euler = (0, 0, 0); r.rotation_mode = 'XYZ'; r.rotation_euler = (pi / 2, 0, pi / 2); r.location = (-.80, .0 + a * .3, 1.34 + .01 * math.sin(t * 2)); r.rotation_euler = (pi / 2 - .0, a, pi / 2); p['head'].rotation_euler = (-.10, 0, 1.05); shut(p); zs(Z, t, (.52, -.25, 1.42), (.10, 0, .22)); cam.put(lerp((-.1, -4.0, 1.15), (-.1, -3.4, 1.15), ease(t / D)), (-.1, 0, 1.32), None, .004, t)
    return f
def s_cta():
    """Your turn."""
    town('day'); p = zoe('mon', 'happy', hood=False); place(p, -.42, 0, pi + .12); sb = board([('SUBSCRIBE', 1.0)], (1.0, .26), (.0, .25, 1.62), '#e8202c', 0, .16, '#ffffff', '#ffffff'); sat = board([('SATURDAY', .75), ('?', 2.2)], (.66, .62), (.52, .0, .78), '#ffffff', -.08, .145, '#e0402a', '#e0402a'); q = [o for o in sat.children if o.type == 'FONT'][1]; cyl(.025, 1.0, (.52, .05, .3), mat('kw2', '#e4ded0', .8)); [cyl(.02, 1.6, (x, .30, .8), mat('kw2', '#e4ded0', .8)) for x in (-.4, .4)]; fill((0, 0, .9), 90, -3.4, 1.8); G = glints(14); cam = Cam(38)
    def f(t, D): w = 1 - ease((t - 1.1) / .2); k = ease((t - 1.3) / .25); arm(p, 1, .2, .12, .2); arm(p, 0, lerp(.35, 1.25, k), lerp(-.0, -.35, k) + .05, .2); arm(p, 1, .15 + 2.4 * w, .1 - .5 * w + .25 * math.sin(t * 14) * w, .2); sb.rotation_euler.y = .05 * math.exp(-t * 1.5) * math.sin(t * 14); q.scale = (1 + .35 * abs(math.sin(t * 6)) * k,) * 3; p['head'].rotation_euler = (0, .14 * k, -.35 * k * (1 - ease((t - 1.9) / .2))); burst(G, (.52, -.2, .8), t, 1.4, .6, .7); blink_p(p, t, (.6, 1.25, 2.2)); cam.put(lerp((.2, -4.2, 1.1), (.0, -3.8, 1.05), ease(t / D)), (0, 0, .95), None, .005, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
