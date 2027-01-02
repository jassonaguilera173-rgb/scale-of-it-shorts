"""Episode: In 1876, It Rained Meat in Kentucky.  Usage: python meat.py SHOT OUT_DIR [first] [last] [step] [--draft]
Clean and silly: small pink cubes, no blood, and the vultures only hint at it. People and birds face +Y at rest and are turned by pi."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from octopus import pt
from pizza import text, earth, stars
from beards import hnd, cam_face
from vampire import grid
from kit2 import surface
from lascaux import oaks
from mathutils import Matrix
FPS = 24
SHOTS = {'rain': 3.0, 'taste': 2.3, 'clear': 2.2, 'date': 1.8, 'soap': 2.4, 'plop': 1.7, 'yard': 3.8, 'try': 1.9, 'deer': 1.4, 'lamb': 1.7, 'notmeat': 2.6, 'scope': 2.2, 'oh': 1.5, 'planet': 2.7, 'doctor': 1.9, 'high': 1.7, 'eats': 1.0, 'lighter': 2.5, 'vults': 1.7, 'best': 2.2, 'tell': 2.5, 'cta': 3.9}
FAST = {'rain', 'plop', 'yard', 'planet'}
RR = lambda s: random.Random(s)
bl = lambda k, d=.1: max(0, 1 - abs(k) / d)
# ---------- cast ----------
def crouch(face='happy'):
    """Mrs. Crouch, soap maker."""
    p = person(skin='#eab894', hair='#7a4a2a', shirt='#5f8fc8', pants='#5f8fc8', shoes='#3a2c20', style='bun', face=face, scale=.98, collar='#ffffff'); lids(p); r = p['root']; sk = mat('skt', '#5f8fc8', .9, sheen=.5, bump=.4, bump_scale=50); o = lathe([(.165, .90), (.19, .80), (.25, .55), (.32, .25), (.36, .07), (.34, .06), (.1, .5)], sk, parent=r)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); k = 1 + .06 * math.sin(a * 11) * max(0, (.8 - v.co.z)); v.co.x *= k; v.co.y *= k * .9
    ap = mat('apr', '#fff8ea', .9, sheen=.4); grid(lambda u, v: ((u - .5) * (.20 + .20 * v), .15 + .175 * v, .90 - .72 * v), 8, 12, ap, r); ball((.11, .03, .13), (0, .105, .36), ap, p['body']); [setattr(l, 'scale', (.9, .9, 1)) for l in p['legs']]; return p
def gent(i=0, face='happy'):
    """Two curious men with excellent digestion."""
    C = (dict(skin='#e8b08c', hair='#4a2e1c', shirt='#c8502f', pants='#4a4a58', stache='#4a2e1c'), dict(skin='#dca27c', hair='#c8a468', shirt='#5a8a5a', pants='#6a5238', stache='#c8a468'))[i]; p = person(shoes='#3a2618', style='short', face=face, scale=(1.05, .96)[i], collar='#f6ecd8', **C); lids(p); m = mat('hat%d' % i, ('#6a4a30', '#e8cf8a')[i], .85, bump=.5, bump_scale=40); h = p['head']; cyl(.29, .018, (0, -.01, .262), m, parent=h); cyl(.165, .16, (0, -.01, .34), m, .145, h); cyl(.168, .035, (0, -.01, .285), mat('hbd', '#3a2618', .7), parent=h); return p
def prof(i=0, face='wow'):
    p = person(skin=('#f0c8a8', '#a8704a')[i], hair=('#d8d8dc', '#2a1a14')[i], shirt='#f4f6f8', pants='#3a3f4a', shoes='#2a2420', style=('messy', 'short')[i], face=face, scale=1.0, glasses=True, stache=('#d8d8dc', None)[i]); lids(p); b = p['body']; ball((.055, .02, .03), (.04, .125, .50), mat('bow%d' % i, ('#3f7fd0', '#e0453a')[i], .6), b, seg=14); ball((.055, .02, .03), (-.04, .125, .50), mat('bow%d' % i, ('#3f7fd0', '#e0453a')[i], .6), b, seg=14); return p
def vulture(s=1.0, spread=False, bib=False, tie=False):
    """Bald, polite, slightly guilty. About 1.0 tall at s = 1."""
    bk = mat('vbk', '#3a3442', .7, sheen=.7, bump=.9, bump_scale=22); wt = mat('vwt', '#f4ede0', .95, sheen=.7, bump=1.3, bump_scale=26); pk = mat('vpk', '#f2a0a0', .6, sss=.25, bump=.3, bump_scale=40); bkp = mat('vbp', '#f0d08a', .4, coat=.4); dk = mat('vtp', '#4a3a34', .4); root = empty(name='vulture'); root.scale = (s,) * 3; body = empty((0, 0, .30), root)
    o = blob([((0, 0, .16), (.20, .21, .23)), ((0, -.04, .32), (.16, .16, .15)), ((0, -.20, .04), (.10, .16, .07))], .016, 6, 'vb'); o.data.materials.append(bk); o.parent = body; ball((.12, .08, .16), (0, .135, .17), mat('vbl', '#5a5264', .8, sheen=.6, bump=.8, bump_scale=24), body); R = RR(3); [ball((.062, .062, .055), (.125 * math.cos(a), .035 + .115 * math.sin(a), .43 + .012 * math.sin(a * 3)), wt, body, seg=16) for a in (i * 2 * pi / 13 for i in range(13))]
    nk = empty((0, .03, .42), body); tube([(0, 0, 0), (0, .05, .10), (0, .05, .20)], .058, pk, nk, [1.1, .9, 1]); h = empty((0, .05, .22), nk); ball((.108, .115, .105), (0, .01, .06), pk, h); up = tube([(0, .09, .055), (0, .17, .062), (0, .215, .035), (0, .218, -.012)], .034, bkp, h, [1.25, 1, .75, .25]); jw = empty((0, .09, .025), h); tube([(0, 0, 0), (0, .06, -.004), (0, .095, -.004)], .022, mat('vbq', '#d8b46a', .5), jw, [1.2, 1, .5]); [tube([(.0 + .018 * i, -.02, .155), (.03 * i, -.045, .20)], .006, bk, h, [1, .5]) for i in (-1, 0, 1)]
    E, lids_ = [], []
    for q in (1, -1): e = empty((q * .050, .088, .085), h); E.append(e); ball((.036, .024, .040), (0, 0, 0), mat('eyew', '#ffffff', .15, coat=1), e, (0, 0, -q * .35), 20); ball((.018, .012, .022), (-q * .003, .017, -.002), mat('pupil', '#15121a', .1, coat=1), e, (0, 0, -q * .35), 14); l = ball((.039, .027, .043), (0, -.001, 0), pk, e, (0, 0, -q * .35), 20); l.location.z = .034; lids_.append(l)
    ck = [ball((.050, .045, .045), (q * .075, .065, .025), pk, h, seg=18) for q in (1, -1)]
    W = []
    for q in (1, -1):
        w = empty((q * .165, -.02, .36), body); W.append(w)
        if spread:
            o = ball((.34, .085, .040), (q * .30, .03, .01), bk, w, seg=28)
            for i in range(9): a = .10 + i * .165; l = (.55 if i < 5 else .42); d = Vector((q * math.cos(a), -math.sin(a) * .9, 0)); b = Vector((q * (.58 - .060 * i), .02 - .01 * i, 0)); f = ball((.055, l / 2, .009), b + d * l * .5, dk if i < 6 else bk, w, seg=18); f.rotation_euler.z = math.atan2(d.y, d.x) - pi / 2
        else: ball((.058, .18, .22), (q * .045, -.02, -.16), bk, w, (.25, 0, q * .15), 24); [ball((.022, .05, .12), (q * (.055 + .004 * i), -.09 - .035 * i, -.28 - .01 * i), dk, w, (.35, 0, 0), 14) for i in range(4)]
    F = []
    for q in (1, -1): l = empty((q * .085, .0, .05), body); F.append(l); tube([(0, 0, .03), (0, .005, -.15), (0, 0, -.31)], .030, mat('vlg', '#d8c8b8', .7), l, [1.6, .9, .8]); [tube([(0, 0, -.315), (k * .05, .09 - abs(k) * .02, -.335)], .017, mat('vlg', '#d8c8b8', .7), l, [1, .6]) for k in (-1, 0, 1)]
    [ball((.050, .17, .010), (k * .055, -.38, -.02 - abs(k) * .006), dk, body, (.2, 0, -k * .18), 16) for k in (-1, 0, 1)]
    if bib: b = mat('bib', '#ffffff', .9); grid(lambda u, v: ((u - .5) * (.12 + .18 * v), .19 + .055 * v, .42 - .27 * v), 6, 8, b, body); [ball((.025, .004, .025), (x, .232, z), mat('redt', '#e0322a', .5), body, seg=10) for x, z in ((-.05, .24), (.05, .30), (.04, .19))]
    if tie: m = mat('tie', '#e0322a', .5, sheen=.3); [ball((.050, .018, .032), (q * .046, .185, .41), m, body, (0, q * .3, 0), 14) for q in (1, -1)]; ball(.018, (0, .20, .41), m, body, seg=10)
    return dict(root=root, body=body, neck=nk, head=h, eyes=E, lids=lids_, cheeks=ck, jaw=jw, wings=W, feet=F)
def vput(v, x, y, z=0, yaw=0): v['root'].location = (x, y, z); v['root'].rotation_euler = (0, 0, pi + yaw)
def vrest(v, t, lid=.35, puff=0): v['body'].rotation_euler = (0, 0, .03 * math.sin(t * 2)); v['neck'].rotation_euler = (0, 0, 0); v['head'].rotation_euler = (0, 0, 0); v['jaw'].rotation_euler = (0, 0, 0); [(setattr(l, 'location', (0, -.001, .060 - .062 * lid)),) for l in v['lids']]; [setattr(c, 'scale', (1 + .9 * puff,) * 3) for c in v['cheeks']]; [setattr(w, 'rotation_euler', (0, 0, 0)) for w in v['wings']]
def soar(v, t, x, y, z, yaw=0, roll=0, ph=0): vrest(v, t, .3); v['root'].location = (x, y, z); v['root'].rotation_euler = (0, roll, pi + yaw); v['body'].rotation_euler = (-.9, 0, 0); v['neck'].rotation_euler = (.25, 0, 0); v['head'].rotation_euler = (.55, 0, 0); a = .12 + .16 * math.sin(t * 4 + ph); [setattr(w, 'rotation_euler', (0, -q * a, 0)) for w, q in zip(v['wings'], (1, -1))]; [setattr(f, 'rotation_euler', (-1.0, 0, 0)) for f in v['feet']]
CK = []
def chunk(s=1.0, parent=None):
    g = empty(parent=parent); g.scale = (s,) * 3; box((.115, .10, .095), (0, 0, 0), mat('meat', '#e87a84', .55, sss=.3, coat=.35, bump=.5, bump_scale=18), parent=g, bevel=.022); box((.118, .030, .098), (0, .012, 0), mat('fat', '#ffe4d8', .55, sss=.3, coat=.3), parent=g, bevel=.012); return g
class Rain:
    """Chunks on a loop: each falls to its spot, bounces once, rests, and comes again."""
    def __init__(s, n=30, seed=1, xr=(-2.2, 2.2), yr=(2.2, 7), size=(.8, 1.3), rest_=30, h=6.0, v=5.5):
        R = RR(seed); base = chunk(); s.h, s.v = h, v; s.P = []; s.L = []
        def cp(o, par=None): c = o.copy(); bpy.context.collection.objects.link(c); c.parent = par; [cp(k, c) for k in o.children]; return c
        for i in range(n): g = cp(base); k = R.uniform(*size); g.scale = (k,) * 3; s.P.append((g, R.uniform(*xr), R.uniform(*yr), R.random(), R.uniform(0, 6), k))
        for i in range(rest_): g = cp(base); k = R.uniform(*size); g.scale = (k,) * 3; g.location = (R.uniform(*xr) * 1.3, R.uniform(*yr), .045 * k); g.rotation_euler = (0, 0, R.uniform(0, 6)); s.L.append((g, R.random()))
        base.location = (0, 0, -60)
    def __call__(s, t, k=1.0, landed=1.0):
        for g, x, y, q, a, sz in s.P: u = ((q + t * s.v / s.h * .5) % 1) * 2; z = s.h * (1 - u) if u < 1 else .28 * abs(math.sin((u - 1) * 2 * pi)) * (2 - u) * (u < 1.5); g.location = (x, y, max(0, z) + .05 * sz); g.rotation_euler = (a + t * 5 * (u < 1), a + t * 4 * (u < 1), a) if u < 1 else (0, 0, a); g.scale = (sz * (q < k),) * 3
        for g, q in s.L: g.hide_render = q > landed; [setattr(c, 'hide_render', q > landed) for c in g.children]
def fork(): g = empty(); m = mat('slv', '#dfe6ec', .2, .9); tube([(0, 0, -.22), (0, .004, 0), (0, -.004, .07)], .010, m, g, [1.3, .8, 1.2]); [tube([(k * .014, -.004, .07), (k * .014, 0, .15)], .0045, m, g) for k in (-1.5, -.5, .5, 1.5)]; return g
# ---------- places ----------
def day(x=.85): sky('#2f88e4', '#9fd4f6', '#f4f0dc', .95); sun((.80, .30, -.6), 4.4, '#fff0cc', .02); bpy.context.scene.view_settings.exposure = x
def farm(seed=3, barn=True, fence=True, grassy=True):
    day(); gz = mat('fgr', '#8fbc58', .95, vary=.35, bump=.8, bump_scale=5); surface(lambda x, y: .06 * noise.noise(Vector((x * .4, y * .4, seed))) * (y > 1.5) + .04 * max(0, y - 10), [-22 + i for i in range(45)], [-5 + j for j in range(50)], gz); R = RR(seed); oaks([(q * R.uniform(5.5, 12), R.uniform(11, 22), R.uniform(.9, 1.4)) for q in (1, -1) for _ in range(7)], seed); [cyl(R.uniform(8, 12), R.uniform(4, 7), (x, R.uniform(44, 56), 1), mat('hil%d' % (i % 2), ('#9fc870', '#86b85f')[i % 2], .95), 1.8) for i, x in enumerate((-26, -12, 2, 15, 29))]; o = cyl(2.6, .02, (.0, 4.6, .035), mat('yrd', '#d8b47a', .95, vary=.2, bump=.9, bump_scale=8)); o.scale = (1.25, 1, 1)
    if barn:
        rd, wt, rf = mat('brn', '#c8402f', .85, bump=.5, bump_scale=9), mat('trim', '#fffaf0', .6), mat('brf', '#6a5a58', .85, bump=.5, bump_scale=12); bx, by = -1.9, 11.5; box((3.6, 3.4, 2.5), (bx, by, 1.25), rd); [box((.05, .05, 2.5), (bx - 1.8 + .30 * i, by - 1.72, 1.25), mat('brs2', '#a8321f', .9)) for i in range(13)]; me = bpy.data.meshes.new('gb'); me.from_pydata([(bx - 1.8, by - 1.7, 2.5), (bx + 1.8, by - 1.7, 2.5), (bx + 1.25, by - 1.7, 3.5), (bx, by - 1.7, 4.0), (bx - 1.25, by - 1.7, 3.5)], [], [(0, 1, 2, 3, 4)]); me.materials.append(rd); g = bpy.data.objects.new('gb', me); bpy.context.collection.objects.link(g)
        for q in (1, -1): box((1.2, 3.8, .10), (bx + q * 1.62, by, 2.98), rf, (0, q * 1.07, 0)); box((1.42, 3.8, .10), (bx + q * .65, by, 3.80), rf, (0, q * .38, 0))
        box((1.3, .06, 1.7), (bx, by - 1.76, .85), mat('brd', '#a8321f', .9)); [box((.09, .04, 1.7), (bx + q * .65, by - 1.80, .85), wt) for q in (1, -1)]; box((1.39, .04, .09), (bx, by - 1.80, 1.7), wt); [box((.08, .04, 2.05), (bx, by - 1.80, .85), wt, (0, q * .65, 0)) for q in (1, -1)]; box((.6, .05, .6), (bx, by - 1.76, 2.95), wt); box((.46, .05, .46), (bx, by - 1.79, 2.95), mat('blk', '#1a1210', .9))
    fence and [(box((.10, .10, .95), (x, 8.4, .5), mat('fnw', '#f4ecd8', .9)), box((1.3, .05, .09), (x + .65, 8.34, .42), mat('fnw', '#f4ecd8', .9)), box((1.3, .05, .09), (x + .65, 8.34, .78), mat('fnw', '#f4ecd8', .9))) for x in [-7.8 + 1.3 * i for i in range(12)]]
def kettle(x, y, s=1.0):
    g = empty((x, y, 0)); g.scale = (s,) * 3; ir = mat('irn', '#33363c', .45, .5, bump=.4); lathe([(0, .20), (.18, .22), (.31, .36), (.34, .52), (.30, .66), (.335, .69), (.31, .70), (.28, .66), (.28, .60)], ir, parent=g, seg=40); sp = cyl(.285, .02, (0, 0, .61), mat('sop', '#fff4c8', .25, coat=.6), parent=g); [tube([(0, 0, 1.55), (.50 * math.cos(a), .50 * math.sin(a), 0)], .022, mat('otk', '#7a5a40', .95), g) for a in (.5, 2.6, 4.7)]; tube([(0, 0, 1.5), (0, 0, .98)], .010, ir, g); _torus(.31, .010, (0, 0, .69), ir, g, (pi / 2, 0, 0)).scale = (1, .95, 1); [cyl(.045, .50, (.08 * math.cos(a), .08 * math.sin(a), .06), mat('otk', '#7a5a40', .95), parent=g, rot=(pi / 2, 0, a)) for a in (0, 1.05, 2.1)]; FL = [ball((.07, .07, .15), (.14 * math.cos(a), .14 * math.sin(a), .14), mat('fir%d' % (i % 2), ('#ff9a2a', '#ffd24a')[i % 2], .4, emit=3.5), g, seg=14) for i, a in enumerate((0, 1.3, 2.5, 3.8, 5.0))]; BB = [(ball(1, (0, 0, -9), mat('sbb', '#ffffff', .1, coat=1, sss=.3, emit=.15), seg=12), i / 9, a) for i, a in enumerate((.3, 2.0, 4.1, 5.3, 1.1, 3.2, 4.8, .9, 2.7))]
    def f(t):
        for i, o in enumerate(FL): o.scale = (1, 1, 1 + .35 * math.sin(t * 17 + i * 2))
        for o, q, a in BB: u = (q + t * .6) % 1; o.location = (x + s * (.17 * math.cos(a) + .1 * u * math.sin(t * 3 + a)), y + s * .17 * math.sin(a), s * (.62 + .75 * u)); o.scale = (s * (.03 + .035 * ((a * 7) % 1)) * min(1, u * 6) * (u < .93),) * 3
    return f
def chicken(x, y, s=1.0, yaw=0):
    w = mat('chw', '#fff6e4', .9, sheen=.6, bump=.9, bump_scale=30); rd = mat('chr2', '#e0322a', .5); g = empty((x, y, 0)); g.scale = (s,) * 3; g.rotation_euler.z = yaw; o = blob([((0, 0, .22), (.13, .17, .13)), ((0, -.15, .31), (.05, .09, .09)), ((0, .11, .32), (.075, .075, .11))], .013, 5, 'chk'); o.data.materials.append(w); o.parent = g; h = empty((0, .14, .42), g); ball((.068, .07, .072), (0, 0, .02), w, h); cyl(.022, .06, (0, .085, .015), mat('pgo', '#f5a02a', .5), .003, h, (-pi / 2, 0, 0)); [ball((.012, .028, .03), (0, .03 - .035 * i, .10 - .006 * i), rd, h, seg=10) for i in range(3)]; ball((.014, .014, .025), (0, .07, -.03), rd, h, seg=10); [ball(.012, (q * .05, .045, .04), mat('pupil', '#15121a', .1, coat=1), h, seg=8) for q in (1, -1)]; [tube([(q * .05, 0, .12), (q * .05, 0, .01)], .012, mat('pgo', '#f5a02a', .5), g) for q in (1, -1)]; return dict(root=g, head=h)
def lab():
    sky('#c8b898', '#e8dcc0', '#a88a60', .6); bpy.context.scene.view_settings.exposure = .55; w = mat('lbw', '#6fa08a', .9, bump=.2, bump_scale=20); box((8, .2, 5), (0, 3.9, 2.5), w); box((8, .1, 1.1), (0, 3.78, .55), mat('lbp', '#7a4a2a', .6, bump=.3, coat=.3)); wd = mat('shl', '#8a5f3a', .7, coat=.2); [box((1.9, .30, .05), (x, 3.66, z), wd, bevel=.01) for x, z in ((-1.15, 2.0), (1.15, 2.0), (-1.15, 2.6), (1.15, 2.6))]; C = ('#4fb8d8', '#f0b429', '#d86a8a', '#7ab85a', '#a87ad0'); R = RR(5); [(cyl(.062, h, (x, 3.62, z + .025 + h / 2), mat('btl%d' % (i % 5), C[i % 5], .1, coat=1, emit=.12)), cyl(.03, .06, (x, 3.62, z + .05 + h), mat('crk', '#c89a62', .9))) for i, (x, z, h) in enumerate((sx + .21 * k - .75, z, R.uniform(.14, .28)) for sx in (-1.15, 1.15) for z in (2.0, 2.6) for k in range(8))]; box((8, 8, .1), (0, 1, -.05), mat('lbf', '#a87c50', .6, bump=.2, coat=.2)); box((2.9, .85, .07), (0, 2.25, .92), wd, bevel=.015); box((2.8, .05, .88), (0, 1.9, .44), mat('lbp', '#7a4a2a', .6, bump=.3, coat=.3), bevel=.01); area((1.5, -1.6, 3.2), (0, 2.6, 1.2), 1.8, 210, '#fff0d8'); area((-2.4, .6, 2.6), (0, 2.8, 1.2), 1.4, 90, '#cfe4ff')
def microscope(x, y, z): g = empty((x, y, z)); b = mat('mcb', '#c89a3a', .25, .9); k = mat('mck', '#2a2d33', .4, coat=.4); box((.20, .26, .03), (0, 0, .015), k, parent=g, bevel=.01); tube([(0, .10, .03), (0, .13, .20), (0, .06, .36)], .020, b, g); tu = empty((0, 0, .30), g); tu.rotation_euler.x = -.35; cyl(.034, .26, (0, 0, .05), b, parent=tu); cyl(.042, .05, (0, 0, .19), k, parent=tu); cyl(.020, .07, (0, 0, -.11), k, .012, tu); box((.16, .14, .012), (0, -.03, .13), k, parent=g); chunk(.45, g).location = (0, -.04, .155); return g
# ---------- shots ----------
def table(x, y, w=1.3): cl = mat('tcl', '#ffffff', .9, sheen=.3); box((w, .8, .05), (x, y, .78), cl, bevel=.02); [box((w / 7 * .5, .81, .052), (x - w / 2 + w / 7 * (i + .5), y, .781), mat('tcr', '#e0453a', .9)) for i in range(7)]; box((w, .02, .24), (x, y - .41, .67), cl); [box((w / 7 * .5, .022, .242), (x - w / 2 + w / 7 * (i + .5), y - .411, .67), mat('tcr', '#e0453a', .9)) for i in range(7)]; [box((.06, .06, .76), (x + q * (w / 2 - .06), y + r * .33, .38), mat('otk', '#7a5a40', .95)) for q in (1, -1) for r in (1, -1)]
def plate(x, y, z, s=1.0): g = empty((x, y, z)); g.scale = (s,) * 3; lathe([(0, .004), (.10, .006), (.165, .025), (.16, .032), (.10, .014), (0, .012)], mat('plt_', '#f8faff', .2, coat=.8), parent=g, seg=40); return g
def s_rain():
    """Forecast: brisket."""
    farm(); A = Rain(46, 2); P = [gent(0, 'wow'), crouch('wow')]; pl = plate(0, 0, -9, 1.15); got = [chunk(.9, pl) for _ in range(3)]; ch = chicken(-.95, 2.6, 1.15, pi + .4); cam = Cam(31)
    def f(t, T):
        A(t + 1); g, c = P; stand(g); stand(c); sh = .10 * math.sin(t * 3.2); cam_face(g, .42 + sh, 3.1, .03, .1); cam_face(c, -.52, 3.9, .03, -.15); arm(g, 0, .95, .1, .95); arm(g, 1, .95, .1, .95); g['head'].rotation_euler = (.22, 0, .15 * math.sin(t * 3)); [arm(c, i, 2.5, -.75, 1.0) for i in (0, 1)]; c['head'].rotation_euler = (.15, 0, .2 * math.sin(t * 4)); blink_p(g, t, (1.1, 2.4)); blink_p(c, t, (.8, 2.0)); a = (hnd(g, 0) + hnd(g, 1)) / 2; pl.location = a + Vector((0, -.10, .03)); pl.rotation_euler = (0, .05 * math.sin(t * 7), 0)
        for i, o in enumerate(got): u = (t - .5 - .7 * i) / .28; o.location = ((-.06, .05, 0)[i], (.03, -.02, .05)[i], .06 + (0, 0, .07)[i] + 2.6 * (1 - min(1, max(0, u)))); o.scale = (.9 * (u > 0),) * 3; o.rotation_euler = (0, 0, i * 1.1)
        ch['root'].location.z = .10 * abs(math.sin(t * 9)); ch['root'].rotation_euler.z = pi + .4 + .9 * math.sin(t * 3); cam.put(lerp((.45, -1.1, 1.3), (.05, -1.7, 1.35), ease(t / T)), lerp((.15, 3.4, 1.35), (0, 3.8, 1.30), ease(t / T)), None, .010, t)
    return f
def s_taste():
    """Somebody."""
    farm(4); A = Rain(16, 5, yr=(4.5, 8)); g = gent(0, 'happy'); fk = fork(); c = chunk(.95); nk = ball((.13, .03, .13), (0, .125, .42), mat('wht', '#ffffff', .8), g['body']); cam = Cam(34)
    def f(t, T): A(t); stand(g); cam_face(g, .02, 3.0, .03, 0); k = ease((t - .5) / .9); arm(g, 0, lerp(1.0, 1.35, k), lerp(.05, -.28, k), lerp(1.0, 1.75, k)); arm(g, 1, .7, .1, 1.7); bpy.context.view_layer.update(); h = hnd(g, 0); fk.location = h + Vector((.0, -.05, .05)); fk.rotation_euler = (.1, lerp(.1, .45, k), 0); bpy.context.view_layer.update(); c.location = fk.matrix_world @ Vector((0, 0, .15)); c.rotation_euler = (.2, .3, .3); g['head'].rotation_euler = (-.05, .10 * math.sin(t * 3), .18 * (1 - k)); blink_p(g, t, (.4, 1.9)); cam.put(lerp((.2, -.3, 1.5), (.02, .55, 1.50), ease(t / T)), (.0, 3, 1.44), None, .006, t)
    return f
def s_clear():
    """Visibility: unlimited. Explanation: none."""
    farm(5); c = crouch('wow'); b = chunk(1.6); cam = Cam(31)
    def f(t, T): stand(c); cam_face(c, -.05, 3.0, .03, .1); c['head'].rotation_euler = (lerp(0, .42, ease((t - .2) / .4)), 0, .2 * math.sin(t * 1.6)); arm(c, 0, 2.35, -.40, 1.35); arm(c, 1, .35, .45, 1.5); blink_p(c, t, (.9, 1.7)); b.location = (.75, 3.4, 4.6 - 5.0 * max(0, t - 1.2)); b.rotation_euler = (t * 4, t * 3, 0); cam.put(lerp((.15, -.6, .75), (.0, -1.0, .55), ease(t / T)), lerp((0, 3, 1.35), (0, 3, 2.05), ease(t / T)), None, .007, t)
    return f
def s_date():
    farm(6); sg = empty((.62, 3.2, 0)); box((.08, .08, 1.0), (0, 0, .5), mat('otk', '#7a5a40', .95), parent=sg); box((1.10, .05, .52), (0, -.05, 1.0), mat('sgn', '#fff6e0', .8), parent=sg, bevel=.02); text('KENTUCKY', .155, (0, -.085, 1.10), mat('ink', '#1d2440', .8), parent=sg, depth=.002); text('MARCH 1876', .125, (0, -.085, .90), mat('redt', '#d8322a', .6), parent=sg, depth=.002); C = [chicken(-.55, 3.0, 1.2, pi - .8), chicken(-1.1, 3.9, 1.1, pi + 1.2)]; cam = Cam(32)
    def f(t, T): [(setattr(c['head'], 'rotation_euler', (-1.1 * max(0, math.sin(t * 9 + i * 2)), 0, 0))) for i, c in enumerate(C)]; cam.put(lerp((.6, -2.0, 1.7), (.1, -.9, 1.25), ease(t / T)), lerp((-.1, 6, 1.5), (.0, 6, 1.35), ease(t / T)), None, .007, t)
    return f
def s_soap():
    """Lye, fat, patience."""
    farm(7); K = kettle(-.25, 2.75, 1.0); c = crouch('happy'); pd = cyl(.022, 1.1, (0, 0, 0), mat('otk', '#7a5a40', .95)); ch = chicken(.95, 3.0, 1.1, pi + .6); cam = Cam(33)
    def f(t, T): K(t); w = t * 4.2; stand(c); cam_face(c, .22, 3.45, .03, -.35); [arm(c, i, 1.30 + .08 * math.sin(w + i), -.12 + .06 * math.cos(w), .55) for i in (0, 1)]; c['body'].rotation_euler = (-.10, .05 * math.sin(w), .06 * math.cos(w)); c['head'].rotation_euler = (-.18, .05 * math.sin(w), 0); blink_p(c, t, (.7, 1.8)); a = (hnd(c, 0) + hnd(c, 1)) / 2; b = Vector((-.25 + .13 * math.cos(w), 2.75 + .10 * math.sin(w), .52)); d = a + (a - b).normalized() * .15 - b; pd.location = b + d / 2; pd.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); pd.scale.z = d.length / 1.1; ch['head'].rotation_euler.x = -.9 * max(0, math.sin(t * 8)); cam.put(lerp((.4, -.7, 1.5), (.05, -.3, 1.35), ease(t / T)), (.02, 3, .98), None, .007, t)
    return f
def s_plop():
    """Extra ingredient."""
    farm(7); K = kettle(-.25, 2.75, 1.0); c = crouch('wow'); A = [chunk(1.15), chunk(1.1)]; S = [(ball(R_, (0, 0, -9), mat('sop', '#fff4c8', .25, coat=.6), seg=10), a) for R_, a in ((.022 + .012 * (i % 3), i * .7) for i in range(11))]; cam = Cam(33)
    def f(t, T):
        K(t); stand(c); cam_face(c, .22, 3.45, .03, -.25); up = ease((t - .35) / .12); hit = ease((t - .98) / .06); arm(c, 0, .9, .25 + .2 * up, 1.4); arm(c, 1, .9, .25 + .2 * up, 1.4); c['head'].rotation_euler = (-.30 * (1 - up) + .25 * up * (1 - hit) - .12 * hit, .10 * hit, -.1); c['head'].scale = (1.28, 1.28, 1.28 * (1 - .12 * bl(t - 1.02, .1))); blink_p(c, t, (1.02, 1.45)); z = .62 + 5.5 * max(0, .32 - t); A[0].location = (-.25, 2.72, z if t < .32 else .60 - .8 * (t - .32)); A[0].rotation_euler = (t * 8, t * 6, 0)
        for o, a in S: u = (t - .33) / .5; o.location = (-.25 + .45 * math.cos(a) * u, 2.72 + .3 * math.sin(a) * u, .64 + 1.5 * u - 2.1 * u * u) if 0 < u < 1 else (0, 0, -9)
        bpy.context.view_layer.update(); top = c['head'].matrix_world @ Vector((.0, .0, .47)); A[1].location = top + Vector((0, 0, 6 * max(0, .99 - t) + .05 * abs(math.sin((t - .99) * 14)) * math.exp(-(t - .99) * 6) * (t > .99))); A[1].rotation_euler = (t * 9, 2, 0) if t < .99 else (.05, .1, .3); cam.put(lerp((.2, -.3, 1.4), (.05, .0, 1.35), ease(t / T)), (.03, 3, 1.12), None, .007 + .01 * bl(t - 1, .15), t)
    return f
def s_yard():
    """Several minutes is a long time."""
    farm(8); A = Rain(70, 3, (-2.6, 2.6), (2.0, 7.5), rest_=90); c = crouch('wow'); tb = lathe([(0, .0), (.40, .0), (.46, .24), (.44, .24), (.385, .02), (0, .02)], mat('tub', '#b8c0c8', .3, .8), seg=40); H = [chicken(-.9, 2.9, 1.15, pi), chicken(.95, 3.6, 1.1, pi), chicken(1.15, 2.4, 1.1, pi)]; bk = lathe([(0, 0), (.15, 0), (.20, .30), (.19, .30), (.14, .02), (0, .02)], mat('bkt', '#a8784a', .8, bump=.4), loc=(-.55, 2.35, .03), seg=30); inb = [chunk(1.0) for _ in range(7)]; [setattr(o, 'location', (-.55 + .08 * math.cos(i * 2), 2.35 + .08 * math.sin(i * 2), .24 + .028 * i)) for i, o in enumerate(inb)]; cam = Cam(31)
    def f(t, T):
        A(t, 1, .15 + .85 * ease(t / T)); z = walk(c, t, 3.0, .5); x = .55 * math.sin(t * 1.9); cam_face(c, x, 3.7, .03 + z, .9 * math.cos(t * 1.9)); [arm(c, i, 2.75, -.15, .15) for i in (0, 1)]; c['head'].rotation_euler = (.05, 0, .2 * math.sin(t * 5)); blink_p(c, t, (1.0, 2.3)); bpy.context.view_layer.update(); tb.matrix_world = Matrix.Translation((hnd(c, 0) + hnd(c, 1)) / 2 + Vector((0, 0, .20 + .02 * math.sin(t * 40)))) @ Matrix.Rotation(pi, 4, 'X')
        [(setattr(h['root'], 'location', (hx + .35 * math.sin(t * 2.5 + i * 2), hy, .09 * abs(math.sin(t * 10 + i)))), setattr(h['root'].rotation_euler, 'z', pi + 1.2 * math.cos(t * 2.5 + i * 2))) for i, (h, hx, hy) in enumerate(zip(H, (-.9, .95, 1.1), (3.0, 4.2, 2.5)))]; [(setattr(k, 'scale', (1.0 * (t > .3 + .45 * i),) * 3)) for i, k in enumerate(inb)]; cam.put(lerp((.3, -.9, 1.35), (.0, -2.6, 2.1), ease(t / T)), lerp((0, 3.6, 1.15), (0, 4.4, .95), ease(t / T)), None, .009, t)
    return f
def duo(face=('happy', 'happy')): farm(9); table(0, 2.55, 1.7); P = [gent(0, face[0]), gent(1, face[1])]; [ball((.13, .03, .13), (0, .125, .42), mat('wht', '#ffffff', .8), p['body']) for p in P]; [(plate(x, 2.45, .81), setattr(chunk(.9), 'location', (x + .03, 2.45, .88)), setattr(chunk(.8), 'location', (x - .07, 2.49, .87))) for x in (-.42, .42)]; return P, [fork(), fork()], [chunk(.7), chunk(.7)]
def dine(t, P, F, K, e=(0, 0), chew=(0, 0)):
    for i, p in enumerate(P):
        stand(p); cam_face(p, (-.42, .42)[i], 3.05, 0, (.12, -.12)[i]); k = e[i]; a = 0 if i else 1; a = 0; arm(p, a, lerp(1.0, 1.30, k), lerp(.10, -.30, k), lerp(.95, 1.80, k)); arm(p, 1, .8, .15, .9); h = hnd(p, a); F[i].location = h + Vector((0, -.05, .05)); F[i].rotation_euler = (.1, lerp(.0, .45, k), 0); bpy.context.view_layer.update(); K[i].location = F[i].matrix_world @ Vector((0, 0, .14)); p['head'].rotation_euler = (-.04 + .05 * math.sin(t * 15) * chew[i], .04 * math.sin(t * 15) * chew[i], (.1, -.1)[i])
def s_try():
    """Bon appétit, apparently."""
    P, F, K = duo(); cam = Cam(33)
    def f(t, T): e = ease((t - .35) / .7); dine(t, P, F, K, (e, ease((t - .5) / .7))); [(blink_p(p, t, (.3 + .2 * i, 1.5))) for i, p in enumerate(P)]; cam.put(lerp((.3, -.8, 1.6), (.0, -.35, 1.45), ease(t / T)), (0, 2.9, 1.25), None, .007, t)
    return f
def review(i, word, pic):
    P, F, K = duo(('happy', 'happy')); K[i].scale = (.001,) * 3; b = empty((-.02, 2.75, 2.28)); m = mat('bub', '#ffffff', .7, emit=.25); ball((.62, .03, .36), (0, .03, 0), m, b); [ball((r, .025, r), ((-.42, .42)[i] * k, .03, z), m, b, seg=18) for r, k, z in ((.075, .6, -.38), (.045, .8, -.48))]; text(word, .17, (0, -.02, -.22), mat('redt', '#d8322a', .6), parent=b, depth=.004); g = pic(b); cam = Cam(33)
    def f(t, T): dine(t, P, F, K, (.25 if i == 0 else .0, .25 if i == 1 else .0), (i == 0, i == 1)); p = P[i]; arm(p, 1, lerp(.8, 1.7, ease(t / .25)), -.05, .9); P[1 - i]['head'].rotation_euler.z = (1 if i == 1 else -1) * .5; p['head'].rotation_euler.x = .10 + .03 * math.sin(t * 14); [blink_p(q, t, (.6 + .3 * j,)) for j, q in enumerate(P)]; s = ease((t - .1) / .2) * (1 + .12 * bl(t - .32, .12)); b.scale = (max(.001, s),) * 3; b.rotation_euler.y = .03 * math.sin(t * 4); cam.put(lerp((.0, -.5, 1.55), (.0, -.3, 1.55), ease(t / T)), (0, 2.9, 1.55), None, .006, t)
    return f
def pdeer(b): g = empty((0, -.03, .06), b); k, d = mat('dbr', '#b8743a', .8), mat('ant', '#f0dcb0', .8); ball((.085, .03, .11), (0, 0, 0), k, g); ball((.055, .03, .045), (0, -.02, -.085), mat('dml', '#f0dcb0', .8), g); ball((.018, .012, .014), (0, -.05, -.07), mat('pupil', '#15121a', .1, coat=1), g, seg=10); [(ball((.055, .015, .022), (q * .115, 0, .05), k, g, (0, -q * .4, 0), 14), ball(.014, (q * .038, -.03, .02), mat('pupil', '#15121a', .1, coat=1), g, seg=10), tube([(q * .035, 0, .09), (q * .08, 0, .15), (q * .07, 0, .23)], .010, d, g), tube([(q * .075, 0, .15), (q * .135, 0, .20)], .008, d, g)) for q in (1, -1)]; return g
def plamb(b): g = empty((0, -.03, .06), b); w = mat('wool', '#f2ead8', .95, bump=1.2, bump_scale=20); R = RR(2); [ball(.055, (.10 * math.cos(a), .0, .03 + .11 * math.sin(a)), w, g, seg=14) for a in (i * 2 * pi / 10 for i in range(10))]; ball((.078, .035, .095), (0, -.02, 0), mat('shf', '#3a3238', .7, sheen=.3), g); [(ball((.05, .014, .022), (q * .11, -.02, .02), mat('shf', '#3a3238', .7, sheen=.3), g, (0, q * .4, 0), 14), ball((.020, .012, .022), (q * .032, -.05, .025), mat('eyew', '#ffffff', .15, coat=1), g, seg=12), ball(.010, (q * .032, -.062, .022), mat('pupil', '#15121a', .1, coat=1), g, seg=8)) for q in (1, -1)]; return g
def s_deer(): return review(0, 'DEER?', pdeer)
def s_lamb(): return review(1, 'LAMB?', plamb)
def jar(x, y, z): from octopus import pane; g = empty((x, y, z)); cyl(.10, .24, (0, 0, .12), pane(.80, (.93, 1, 1, 1)), parent=g); cyl(.105, .03, (0, 0, .255), mat('crk', '#c89a62', .9), parent=g); [setattr(chunk(.6, g), 'location', (.03 * (-1) ** i, .0, .04 + .06 * i)) for i in range(3)]; return g
def s_notmeat():
    """Peer reviewed by nobody."""
    lab(); p = prof(0, 'sad'); j = jar(0, 0, -9); sg = empty((.62, 2.35, 1.28)); sg.scale = (.8,) * 3; box((.72, .03, .34), (0, 0, 0), mat('sgn', '#fff6e0', .8), parent=sg, bevel=.02); text('NOT MEAT', .125, (0, -.02, 0), mat('ink', '#1d2440', .8), parent=sg, depth=.003); cyl(.012, .5, (0, .01, -.35), mat('otk', '#7a5a40', .95), parent=sg); cam = Cam(33)
    def f(t, T): stand(p); cam_face(p, -.12, 2.95, 0, .05); arm(p, 0, 1.35, .05, .85); u = ease((t - .9) / .3); arm(p, 1, 1.0, .20, .9 + .0 * u); p['head'].rotation_euler = (-.05, 0, .32 * math.sin(t * 7) * ease((t - .7) / .3) - .1); blink_p(p, t, (.5, 1.9)); j.location = hnd(p, 0) + Vector((0, -.08, -.02)); j.rotation_euler = (0, .12 * math.sin(t * 6), 0); sg.location = (.44, 2.25, lerp(.45, 1.32, u)); sg.rotation_euler.y = .08 * math.sin(t * 5); cam.put(lerp((.25, -.3, 1.55), (.08, .05, 1.45), ease(t / T)), (.08, 2.9, 1.28), None, .006, t)
    return f
def s_scope():
    """Science, bending over."""
    lab(); P = [prof(1, 'happy'), prof(0, 'happy')]; microscope(-.02, 2.25, .955); cam = Cam(33)
    def f(t, T): a, b = P; stand(a); cam_face(a, -.02, 3.02, 0, 0); k = ease((t - .15) / .35); a['body'].rotation_euler = (-.58 * k, 0, 0); a['head'].rotation_euler = (-.25 * k, .05 * math.sin(t * 2), 0); arm(a, 0, 1.25, .25, .75); arm(a, 1, 1.25, .25, .75 + .1 * math.sin(t * 8)); stand(b); cam_face(b, .78, 3.25, 0, -.35); arm(b, 0, .6, .05, 1.6); arm(b, 1, .5, -.1, 1.9); b['head'].rotation_euler = (-.15, 0, -.25 + .1 * math.sin(t * 3)); blink_p(b, t, (.8, 1.7)); cam.put(lerp((-.4, -.2, 1.5), (-.1, .2, 1.4), ease(t / T)), (.06, 2.7, 1.16), None, .006, t)
    return f
def s_oh():
    """What the microscope said."""
    sky('#111418', '#16191e', '#0c0e12', .3); bpy.context.scene.view_settings.exposure = .8; R = RR(7); pk = [mat('fb%d' % i, c, .5, sss=.3, coat=.3, emit=.18) for i, c in enumerate(('#f08a94', '#e8707c', '#ffb0b4'))]; cyl(1.04, .02, (0, 3.3, 1.3), mat('slb', '#ffe0dc', .6, emit=.55), rot=(pi / 2, 0, 0)); F = [(tube([(-1.3, 3.15, 0), (-.5, 3.12, .03), (.4, 3.15, -.02), (1.3, 3.13, .02)], R.uniform(.055, .085), pk[i % 3]), -1.0 + .155 * i) for i in range(14)]; mk = bpy.ops.mesh.primitive_torus_add(major_radius=1.75, minor_radius=.76, major_segments=80, minor_segments=20, location=(0, 2.95, 1.3), rotation=(pi / 2, 0, 0)); o = bpy.context.object; o.data.materials.append(mat('blk', '#08090b', .9)); o.scale.z = .25; area((0, 0, 2), (0, 3.2, 1.3), 1.4, 60, '#fff4e8'); w = text('IT\'S MEAT', .32, (0, 2.5, 1.30), mat('wht', '#ffffff', .5, emit=1.0), depth=.012); cam = Cam(34)
    def f(t, T): [(setattr(a, 'location', (.06 * math.sin(t * 2 + i), 0, 1.3 + z + .012 * math.sin(t * 3 + i * 2))), setattr(a, 'rotation_euler', (0, .03 * math.sin(i * 3), 0))) for i, (a, z) in enumerate(F)]; s = ease((t - .25) / .18) * (1 + .15 * bl(t - .45, .12)); w.scale = (max(.001, s),) * 3; cam.put(lerp((.05, -.5, 1.3), (0, -.2, 1.3), ease(t / T)), (0, 3, 1.3), None, .008, t)
    return f
def s_planet():
    """The joke that made the newspapers."""
    stars(260); sun((.9, .2, -.5), 4, '#fff4e2', .01); area((-2, -3, 3), (0, 3, 1.2), 2, 120, '#c4dcff'); bpy.context.scene.view_settings.exposure = .75; R = RR(6); g = empty((0, 4.4, 1.45)); m = mat('mpl', '#e87a84', .55, sss=.3, coat=.35, bump=.8, bump_scale=4, vary=.15); pb = ball(.85, (0, 0, 0), m, g); ft = mat('fat', '#ffe4d8', .55, sss=.3, coat=.3); [_torus(r, .05, (0, 0, z), ft, g) for r, z in ((.80, .33), (.84, -.12), (.62, -.60))]; fc = [ball((.05, .03, .07), (q * .22, -.80, .15), mat('pupil', '#15121a', .1, coat=1), g, (0, 0, q * .25)) for q in (1, -1)]; mo = ball((.08, .03, .08), (0, -.845, -.10), mat('mth', '#3a2440', .6), g); K = [(chunk(R.uniform(1.0, 2.6)), Vector((R.gauss(0, 1), R.gauss(-.5, .8), R.gauss(0, 1))).normalized(), R.uniform(1.6, 4.0), R.uniform(2, 7)) for _ in range(46)]; fl = ball(1, (0, 4.4, 1.45), mat('fls', '#fff6d0', .5, emit=6)); cam = Cam(32)
    def f(t, T):
        b = 1.15; u = t - b; sh = .035 * ease(t / b) * math.sin(t * 75); g.location = (sh, 4.4, 1.45); s = 1 + .12 * ease((t - .6) / .5) + .03 * math.sin(t * 30) * ease(t / b); g.scale = (s * (u < 0) + .0001,) * 3; fl.scale = (max(.0001, 1.9 * bl(u - .07, .13)),) * 3; mo.scale = (1, 1, .5 + 1.2 * ease((t - .5) / .3))
        for o, d, v, w in K: q = max(0, u); o.location = Vector((0, 4.4, 1.45)) + d * (.45 + v * (1 - math.exp(-q * 2.2)) * .55) if u > 0 else (0, 60, 0); o.rotation_euler = (q * w, q * w * .7, w)
        cam.put(lerp((.2, -.6, 1.5), (.0, -1.5, 1.4), ease(t / T)), (0, 4.4, 1.4), None, .006 + .05 * bl(u - .05, .3), t)
    return f
def s_doctor():
    """Nobody else had tried looking up."""
    farm(10); d = prof(0, 'wow'); bg = empty(); box((.34, .16, .24), (0, 0, -.16), mat('dbg', '#3a2a22', .4, coat=.4), parent=bg, bevel=.04); tube([(-.07, 0, -.04), (-.05, 0, .0), (.05, 0, .0), (.07, 0, -.04)], .012, mat('dbg', '#3a2a22', .4, coat=.4), bg); [box(s, (0, -.083, -.16), mat('redt', '#e0322a', .5), parent=bg) for s in ((.10, .006, .032), (.032, .006, .10))]; A = Rain(0, 2, yr=(2.3, 5), rest_=26); cam = Cam(32)
    def f(t, T): A(0); stand(d); cam_face(d, 0, 3.0, .03, .1); k = ease((t - .45) / .35); d['head'].rotation_euler = (lerp(-.35, .48, k), 0, .1); arm(d, 0, lerp(1.1, 1.9, k), lerp(-.1, -.35, k), lerp(1.3, 1.55, k)); arm(d, 1, .1, .1, .1); bg.location = hnd(d, 1) + Vector((0, 0, -.03)); blink_p(d, t, (.3, 1.4)); cam.put(lerp((.2, -.4, 1.2), (.0, -.7, .70), ease(t / T)), lerp((0, 3, 1.25), (0, 3, 1.85), ease(t / T)), None, .007, t)
    return f
def below(): day(.8); gz = mat('fgr', '#8fbc58', .95, vary=.5, bump=.4, bump_scale=.3); box((400, 400, 1), (0, 120, -40), gz); R = RR(4); [box((R.uniform(9, 18), R.uniform(12, 24), .2), (R.uniform(-50, 50), R.uniform(30, 130), -39.4 + .06 * i), mat('fld%d' % (i % 4), ('#d8c46a', '#a8c860', '#c8a860', '#7fae50')[i % 4], .95)) for i in range(30)]
def s_high():
    """Cruising altitude."""
    below(); V = [vulture(1.15, True), vulture(.9, True)]; cam = Cam(32)
    def f(t, T): soar(V[0], t, .10 * math.sin(t * 1.5), 3.2, 1.05 + .07 * math.sin(t * 2.2), .15, .16 * math.sin(t * 1.5)); soar(V[1], t, -1.5 + .3 * t, 7.5, 2.6, -.3, .1, 2); cam.put(lerp((.6, -.9, 1.9), (.1, -.6, 1.6), ease(t / T)), (.0, 3.2, 1.15), None, .010, t)
    return f
def s_eats():
    """Table for one."""
    farm(9); table(0, 2.35, 1.3); v = vulture(1.35, False, True); plate(0, 2.3, .81, 1.2); K = [chunk(1.0) for _ in range(4)]; [setattr(o, 'location', ((-.08, .07, 0, .0)[i], 2.3 + (.0, .03, -.06, .0)[i], (.87, .87, .87, .96)[i])) for i, o in enumerate(K)]; cam = Cam(34)
    def f(t, T): vrest(v, t, .25); vput(v, 0, 2.95, .32, 0); d = max(0, math.sin(t * 9)); v['neck'].rotation_euler.x = -.55 * d; v['head'].rotation_euler.x = -.35 * d; v['jaw'].rotation_euler.x = -.5 * abs(math.sin(t * 18)); cam.put(lerp((.15, -.1, 1.5), (.0, .2, 1.42), ease(t / T)), (0, 2.8, 1.18), None, .006, t)
    return f
def s_lighter():
    """Overweight baggage."""
    below(); v = vulture(1.2, True); m = mat('swt', '#8fd8ff', .05, coat=1, emit=.3); D = [(ball((.016, .016, .026), (0, 0, -9), m, seg=10), i / 7, -1 + 2 * ((i * .37) % 1)) for i in range(7)]; wt = empty(); lathe([(0, 0), (.16, 0), (.19, .05), (.15, .22), (.06, .27), (0, .27)], mat('irn', '#33363c', .45, .5), parent=wt, seg=30); _torus(.055, .016, (0, 0, .31), mat('irn', '#33363c', .45, .5), wt, (pi / 2, 0, 0)); text('TOO HEAVY', .062, (0, -.198, .09), mat('wht', '#ffffff', .6, emit=.4), parent=wt, depth=.002); cam = Cam(33)
    def f(t, T):
        k = ease((t - .9) / .6); vrest(v, t, .2, .2 + .9 * k); z = 1.25 - .28 * t + .06 * math.sin(t * 9); v['root'].location = (.02 * math.sin(t * 30) * k, 3.0, z); v['root'].rotation_euler = (0, .05 * math.sin(t * 7), pi); v['body'].rotation_euler = (-.15, 0, 0); a = .25 + .75 * math.sin(t * 15); [setattr(w, 'rotation_euler', (0, -q * a, 0)) for w, q in zip(v['wings'], (1, -1))]; v['head'].rotation_euler = (.05, 0, .45 * math.sin(t * 4) * ease((t - 1.2) / .3)); [setattr(q, 'rotation_euler', (.3 * math.sin(t * 12 + i * pi), 0, 0)) for i, q in enumerate(v['feet'])]; bpy.context.view_layer.update(); M = v['head'].matrix_world
        for o, q, x in D: u = (q + t * 1.3) % 1; o.location = M @ Vector((x * (.10 + .14 * u), .08, .10 + .12 * u - .30 * u * u)); o.scale = (min(1, u * 5) * (1 - u ** 4),) * 3
        wt.location = (v['root'].location.x, 2.95, z - .48); cam.put(lerp((.2, -.9, 1.3), (.0, -.1, 1.15), ease(t / T)), lerp((0, 3, 1.1), (0, 3, .98), ease(t / T)), None, .008, t)
    return f
def s_vults():
    """The usual suspects."""
    day(); oaks([(-5, 12, 1.2), (5.5, 13, 1.3)], 2); gz = mat('fgr', '#8fbc58', .95, vary=.35, bump=.8, bump_scale=5); box((60, 60, .1), (0, 20, -.05), gz); w = mat('fnw', '#f4ecd8', .9); [box((.10, .10, 1.0), (x, 3.3, .5), w) for x in (-1.6, 0, 1.6)]; [box((4.2, .07, .11), (0, 3.25, z), w) for z in (.45, .93)]; V = [vulture(.95), vulture(1.05), vulture(.9)]; cam = Cam(33)
    def f(t, T):
        for i, v in enumerate(V): vrest(v, t + i, .45); vput(v, (-.66, .02, .70)[i], 3.25, .97, 0); k = ease((t - .35 - .1 * i) / .15); s = ease((t - .95) / .2); v['head'].rotation_euler = (0, 0, (.7, .0, -.7)[i] * (1 - k) * 1.0 + (-.6, .5, .6)[i] * s); v['neck'].rotation_euler.z = 0; [(setattr(l, 'location', (0, -.001, .060 - .062 * (.1 if .4 < t < .95 else .5)))) for l in v['lids']]
        cam.put(lerp((.3, -.5, 1.55), (.0, -.1, 1.5), ease(t / T)), (.02, 3.2, 1.42), None, .006, t)
    return f
def s_best():
    """Case mostly closed."""
    lab(); d = prof(0, 'happy'); b = empty((.42, 3.3, 1.55)); box((1.05, .05, 1.15), (0, 0, 0), mat('crkb', '#d8a868', .9, bump=.6, bump_scale=30), parent=b, bevel=.01); box((1.13, .04, 1.23), (0, .02, 0), mat('otk', '#7a5a40', .95), parent=b, bevel=.01); box((.66, .01, .58), (0, -.032, .18), mat('ppr', '#fffdf4', .8), parent=b); v = vulture(.50); v['root'].parent = b; v['root'].location = (0, -.10, -.08); v['root'].rotation_euler = (0, 0, pi); v['root'].scale = (.5, .12, .5); text('SUSPECT', .085, (0, -.045, -.20), mat('ink', '#1d2440', .8), parent=b, depth=.002); st = empty((0, -.16, -.38), b); [box(s, l, mat('redt', '#d8322a', .6), parent=st) for s, l in (((.86, .012, .022), (0, 0, .11)), ((.86, .012, .022), (0, 0, -.11)), ((.022, .012, .24), (.43, 0, 0)), ((.022, .012, .24), (-.43, 0, 0)))]; text('BEST GUESS', .115, (0, 0, 0), mat('redt', '#d8322a', .6), parent=st, depth=.004); st.rotation_euler.y = -.08; cam = Cam(33)
    def f(t, T): stand(d); cam_face(d, -.52, 2.95, 0, .15); arm(d, 1, 1.75 + .05 * math.sin(t * 6), .22, .25); arm(d, 0, .35, .4, 1.5); d['head'].rotation_euler = (0, 0, lerp(.35, .0, ease((t - 1.0) / .3))); blink_p(d, t, (.5, 1.6)); vrest(v, 0, .5); k = ease((t - .75) / .12); st.location.y = lerp(-1.6, -.05, k); st.scale = (1.0 * (t > .7),) * 3; b.location.x = .42 + .02 * math.exp(-max(0, t - .87) * 9) * math.sin((t - .87) * 50) * (t > .87); cam.put(lerp((.1, -.35, 1.5), (.02, .05, 1.5), ease(t / T)), (-.02, 3, 1.38), None, .006, t)
    return f
def s_tell():
    """Mid-chew."""
    P, F, K = duo(('wow', 'wow')); [setattr(k, 'scale', (.001,) * 3) for k in K]; v = vulture(.95, False); cam = Cam(33)
    def f(t, T): s = ease((t - .9) / .12); dine(t, P, F, K, (.3, .3), (1 - s, 1 - s)); [(p['head'].rotation_euler.__setitem__(2, (-.55, .55)[i] * ease((t - 1.35) / .2) * (1 - ease((t - 1.95) / .15)) + (.1, -.1)[i]), blink_p(p, t, (1.1 + .08 * i, 1.8))) for i, p in enumerate(P)]; k = ease((t - .45) / .35); vrest(v, t, .45); vput(v, 0, 3.55, lerp(-.3, .78, k), 0); v['head'].rotation_euler.z = .5 * math.sin(t * 2.4); cam.put(lerp((.15, -.7, 1.6), (.0, -.3, 1.5), ease(t / T)), (0, 2.9, 1.30), None, .006, t)
    return f
def s_cta():
    """Chef recommends the soup."""
    farm(11); v = vulture(1.55, False, False, True); tr = empty(); m = mat('slv', '#e4eaf0', .15, .95); cyl(.26, .018, (0, 0, 0), m, parent=tr); cl = empty((0, 0, .01), tr); o = ball((.20, .20, .17), (0, 0, 0), m, cl); ball(.022, (0, 0, .185), m, cl, seg=12); K = [chunk(.85, tr) for _ in range(3)]; [setattr(o_, 'location', ((-.07, .06, 0)[i], (0, .02, -.03)[i], (.05, .05, .12)[i])) for i, o_ in enumerate(K)]; w = v['wings'][0]; cam = Cam(33)
    def f(t, T): vrest(v, t, .40); vput(v, 0, 3.0, .03, .0); k = ease((t - 1.5) / .3); tr.location = (-.42, 2.52, .98 + .02 * math.sin(t * 3)); cl.location = (.10 * k, 0, .01 + .48 * k); cl.rotation_euler = (0, .55 * k, 0); [setattr(o_, 'scale', (.85 if k > .01 else .001,) * 3) for o_ in K]; v['wings'][0].rotation_euler = (.9, .5, 0); v['wings'][1].rotation_euler = (0, .1 + .25 * abs(math.sin(t * 6)) * (t > 2), 0); v['head'].rotation_euler = (.0, .10 * math.sin(t * 2.5), .35 * ease((t - .9) / .3) * (1 - ease((t - 2.1) / .3))); [(setattr(l, 'location', (0, -.001, .060 - .062 * (.40 + .6 * bl(t - 2.7, .1))))) for l in v['lids'][:1]]; v['body'].rotation_euler.x = -.18 * ease((t - 1.3) / .3); cam.put(lerp((.25, -.9, 1.3), (-.02, -.45, 1.2), ease(t / T)), (-.06, 3, 1.02), None, .006, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
