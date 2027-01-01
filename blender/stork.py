"""Episode: This Stork Solved a Mystery With a Spear in Its Neck.  Usage: python stork.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. Storks and people face +Y at rest and are turned to the camera at -Y. Bloodless and cheerful: the spear is worn like a scarf pin."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from octopus import pt, see_through, pane, weed, fish, school, ocean
from pizza import text, earth, atmos, stars
from beards import hnd, cam_face
from library import book, GOLD
from mathutils import Matrix
FPS = 24
SHOTS = {'land': 2.5, 'neck': 1.35, 'alive': 1.4, 'solve': 2.7, 'autumn': 1.7, 'gone': 1.8, 'prove': 2.4, 'lake': 2.0, 'moon': 1.75, 'show': 2.85, 'inches': 3.35, 'look': 1.6, 'tip': 1.5, 'african': 1.25, 'africa': 2.0, 'flew': 2.9, 'there': 1.45, 'dozen': 2.5, 'word': 2.1, 'arrow': 2.3, 'museum': 1.6, 'cta': 4.9}
FAST = {'land', 'autumn', 'africa', 'there', 'flew', 'moon'}
RR = lambda s: random.Random(s)
W_ = lambda: mat('stw', '#fdfbf4', .8, sheen=.5, bump=.25, bump_scale=30)
B_ = lambda: mat('stb', '#1b1d26', .6, sheen=.4, bump=.2, bump_scale=30)
RD = lambda: mat('str', '#ee4a2c', .4, coat=.3)
SPD = Vector((.78, .22, .58)).normalized()
# ---------- characters ----------
def spear(parent=None, L=.76, arrow=False, col='#9a6234'):
    """Along +X, middle at the origin, iron tip at the +X end."""
    g = empty(parent=parent); tube([(-L / 2, 0, 0), (L / 2 - .08, 0, 0)], .0105 if not arrow else .011, mat('shaft' + col, col, .6, vary=.25, bump=.2), g); ir = mat('iron', '#7d8790', .35, .9, bump=.15)
    me = bpy.data.meshes.new('tip'); w, x0, x1 = (.032 if not arrow else .026), L / 2 - .11, L / 2 + .03; v = [(x0, 0, 0), (x0 + .05, 0, w), (x1, 0, 0), (x0 + .05, 0, -w), (x0 + .05, .012, 0), (x0 + .05, -.012, 0)]; me.from_pydata(v, [], [(0, 1, 5), (1, 2, 5), (2, 3, 5), (3, 0, 5), (1, 0, 4), (2, 1, 4), (3, 2, 4), (0, 3, 4)]); me.materials.append(ir); o = bpy.data.objects.new('tip', me); bpy.context.collection.objects.link(o); o.parent = g
    tube([(x0 - .05, 0, 0), (x0 + .01, 0, 0)], .015, mat('bind', '#d8b070', .9, bump=.8, bump_scale=90), g)
    if arrow: [box((.14, .004, .07), (-L / 2 + .07, 0, s * .032), mat('flt%d' % (s > 0), ('#e0453a', '#ffc83a')[s > 0], .8), (0, s * .25, 0), g) for s in (1, -1)]
    return g
def stork(sp=True, s=1.35, wings=True, arrow=False, col='#9a6234'):
    w, b, r = W_(), B_(), RD(); root = empty(name='stork'); root.scale = (s,) * 3; body = empty((0, 0, .50), root); legs, knees = [], []
    for q in (1, -1):
        l = empty((q * .05, -.02, 0), body); tube([(0, 0, .03), (0, 0, -.25)], .0125, r, l); k = empty((0, 0, -.25), l); ball(.018, (0, 0, 0), r, k, seg=14); tube([(0, 0, 0), (0, 0, -.245)], .011, r, k); [tube([(0, 0, -.24), (a * .045, .07 - abs(a) * .02, -.248)], .009, r, k, [1, .6]) for a in (-1, 0, 1)]; tube([(0, 0, -.24), (0, -.035, -.248)], .008, r, k); legs.append(l); knees.append(k)
    o = blob([((0, 0, .10), (.125, .19, .115)), ((0, .12, .125), (.095, .11, .10)), ((0, -.16, .09), (.085, .12, .07)), ((0, .17, .17), (.065, .07, .075))], .014, 5, 'sb'); o.data.materials.append(w); o.parent = body; ball((.05, .11, .022), (0, -.29, .075), w, body, (.15, 0, 0))
    F = [ball((.030, .17, .085), (q * .112, -.05, .115), w, body, (.12, 0, q * .10)) for q in (1, -1)] + [ball((.022, .16, .045), (q * .088 - q * i * .012, -.235 - .025 * i, .085 - .018 * i), b, body, (.16, 0, q * .22)) for q in (1, -1) for i in range(3)]
    n = empty((0, .185, .18), body); tube([(0, -.03, -.03), (0, .045, .07), (0, .055, .17), (0, .035, .26), (0, .045, .34)], .050, w, n, [1.35, 1.05, .80, .78, .9]); [ball((.022, .022, .07), (a * .022, .085 - abs(a) * .01, .015), w, n, (.25, 0, 0), 14) for a in (-1, 0, 1)]
    h = empty((0, .045, .355), n); ball((.066, .082, .066), (0, .01, .01), w, h); up = cyl(.021, .27, (0, .205, -.004), r, .0035, h, (-pi / 2, 0, 0)); ball((.022, .03, .020), (0, .078, -.004), r, h, seg=18); j = empty((0, .07, -.014), h); cyl(.015, .25, (0, .125, -.002), r, .0025, j, (-pi / 2, 0, 0)); E = []
    for q in (1, -1): e = empty((q * .045, .040, .026), h); ball((.022, .027, .030), (0, 0, 0), mat('eyew', '#ffffff', .15, coat=1), e, (0, 0, -q * .5), 24); ball((.012, .016, .020), (q * .0135, .012, 0), mat('pupil', '#15121a', .1, coat=1), e, (0, 0, -q * .5), 20); ball(.006, (q * .021, .022, .009), mat('wht', '#ffffff', .6, emit=.4), e, seg=10); E.append(e)
    A, Hn, P = [], [], []
    if wings:
        for q in (1, -1):
            a = empty((q * .085, .06, .17), body); P.append(ball((.25, .095, .020), (q * .22, -.02, 0), w, a)); P += [ball((.030, .13, .008), (q * (.10 + .062 * i), -.135, -.006), b if i > 1 else w, a, (0, 0, q * .06), 16) for i in range(6)]; k = empty((q * .44, .0, 0), a); P.append(ball((.13, .065, .016), (q * .08, 0, 0), w, k)); P += [ball((.022, .17 - .006 * i, .007), (q * (.02 + .045 * i + .10 * math.sin(.24 * i)), -.14 + .034 * i, -.004), b, k, (0, 0, q * (.10 + .26 * i)), 16) for i in range(6)]; A.append(a); Hn.append(k)
    p = dict(root=root, body=body, neck=n, head=h, jaw=j, eyes=E, arms=A, hands=Hn, spread=P, fold=F, legs=legs, knees=knees, sp=None)
    if sp: g = spear(n, .76 if not arrow else .80, arrow, col); g.location = (0, .05, .175); g.rotation_euler = Matrix((SPD, Vector((0, 1, 0)).cross(SPD).cross(SPD).normalized() * -1, Vector((0, 1, 0)).cross(SPD).normalized() * -1)).transposed().to_euler(); p['sp'] = g
    perchs(p); return p
def show(p, open_): [setattr(o, 'hide_render', not open_) for o in p['spread']]; [setattr(o, 'hide_render', open_) for o in p['fold']]
def perchs(p, t=0, one=False):
    show(p, False); p['body'].rotation_euler = (0, 0, 0); p['neck'].rotation_euler = (.02 * math.sin(t * 2.2), 0, 0); p['head'].rotation_euler = (0, 0, 0); [setattr(l, 'rotation_euler', (0, 0, 0)) for l in p['legs'] + p['knees']]
    if one: p['legs'][1].rotation_euler.x = 1.2; p['knees'][1].rotation_euler.x = -2.3
def strut(p, t, f=1.5):
    perchs(p); w = 2 * pi * f / 2 * t
    for i, q in ((0, 0), (1, pi)): p['legs'][i].rotation_euler.x = .5 * math.sin(w + q); p['knees'][i].rotation_euler.x = -(.1 + .9 * max(0, math.cos(w + q)) ** 1.5)
    p['neck'].rotation_euler.x = -.10 * math.cos(2 * w); p['head'].rotation_euler.x = .10 * math.cos(2 * w); return -.02 * abs(math.sin(w))
def fly(p, t, f=2.2, amp=.65, k=1.0, base=.15, ph=0):
    """k 1 = stretched out in flight, 0 = upright with open wings."""
    show(p, True); w = 2 * pi * f * t + ph
    for a, h, q in zip(p['arms'], p['hands'], (1, -1)): a.rotation_euler = (0, -q * (base + amp * math.sin(w)), 0); h.rotation_euler = (0, -q * (.10 + .6 * amp * math.sin(w - .9)), 0)
    p['body'].rotation_euler = (-.12 * k, 0, 0); p['neck'].rotation_euler = (-1.05 * k, 0, 0); p['head'].rotation_euler = (1.0 * k, 0, 0); [setattr(l, 'rotation_euler', (-1.5 * k, 0, 0)) for l in p['legs']]; [setattr(l, 'rotation_euler', (-.1 * k, 0, 0)) for l in p['knees']]
def wink(p, t, times): k = max([max(0, 1 - abs(t - b) / .09) for b in times] + [0]); [setattr(e, 'scale', (1, 1, 1 - .9 * k)) for e in p['eyes']]
def clack(p, t, a=.16, f=9): p['jaw'].rotation_euler.x = -a * abs(math.sin(t * f))
def put(p, x, y, z=0, yaw=0): p['root'].location = (x, y, z); p['root'].rotation_euler = (0, 0, pi + yaw)
def scholar(i=0, face='wow'):
    """0: round professor with a top hat and glasses. 1: lanky young assistant."""
    p = person(skin=('#f0c6a4', '#eab894')[i], hair=('#d9d4cc', '#b8632a')[i], shirt=('#2f5f8a', '#3f7a52')[i], pants=('#d9c8a4', '#5a4a6a')[i], shoes='#2a1f1a', style=('short', 'messy')[i], face=face, scale=(1.06, 1.12)[i], stache='#d9d4cc' if i == 0 else None, glasses=i == 0, collar='#ffffff'); lids(p); b = p['body']; cv = mat('crav%d' % i, ('#e0453a', '#ffc83a')[i], .7, sheen=.5); ball((.05, .03, .04), (0, .115, .50), cv, b); ball((.045, .022, .07), (0, .125, .42), cv, b); c = mat('coat%d' % i, ('#2f5f8a', '#3f7a52')[i], .85, sheen=.5, bump=.25, bump_scale=60)
    o = lathe([(.172, .10), (.185, 0), (.20, -.20), (.22, -.42), (.205, -.42), (.16, 0)], c, parent=b); o.scale.y = .76; box((.10, .05, .46), (0, .135, -.20), mat('pants' + 'b', ('#d9c8a4', '#5a4a6a')[i], .9), parent=b); [ball((.011, .006, .011), (s * .045, .120 - .002 * k, .30 - .09 * k), GOLD(), b, seg=12) for s in (1, -1) for k in range(3)]
    if i == 0: hm = mat('toph', '#26222e', .35, sheen=.6, coat=.2); cyl(.150, .24, (0, -.02, .415), hm, .165, p['head']); cyl(.235, .018, (0, -.02, .300), hm, parent=p['head']); cyl(.154, .045, (0, -.02, .335), cv, parent=p['head'])
    return p
# ---------- places ----------
def day(): sky('#3f8fe0', '#a8d8f6', '#fff2d4', .95); sun((.9, .1, -.6), 4.2, '#ffe9c0', .02); bpy.context.scene.view_settings.exposure = .6
def haus(x, y, z=0, yaw=0, c='#f6e6c4', w=3.0, d=3.4, h=2.6, rf='#d0553a'):
    """Half-timbered, steep tiled roof, flower boxes."""
    g = empty((x, y, z)); g.rotation_euler.z = yaw; m, tm = mat('pl' + c, c, .9, bump=.3), mat('timb', '#5a3422', .8, bump=.3); box((w, d, h), (0, 0, h / 2), m, parent=g); a = w * .78; me = bpy.data.meshes.new('gb'); me.from_pydata([(q * w / 2 * (k == 0), e * d / 2, h + a * (k == 1)) for e in (-1, 1) for q, k in ((-1, 0), (1, 0), (0, 1))], [], [(0, 1, 2), (5, 4, 3)]); me.materials.append(m); o = bpy.data.objects.new('gb', me); bpy.context.collection.objects.link(o); o.parent = g; L = math.hypot(w / 2, a) + .3; an = math.atan2(a, w / 2); rm = mat('tile' + rf, rf, .8, bump=1.2, bump_scale=9, vary=.3); [box((L, d + .5, .12), (s * (w / 4 + .09), 0, h + a / 2 - .06), rm, (0, s * an, 0), g) for s in (1, -1)]
    Y = -d / 2 - .02; [box((.10, .06, h), (q, Y, h / 2), tm, parent=g) for q in (-w / 2 + .05, -w / 6, w / 6, w / 2 - .05)]; [box((w, .07, .10), (0, Y, q), tm, parent=g) for q in (.06, h * .5, h - .04)]; [box((.08, .055, h * .55), (s * w / 3, Y, h * .25), tm, (0, s * .6, 0), g) for s in (1, -1)]; box((.09, .06, a * .8), (0, Y, h + a * .4), tm, parent=g); wn = mat('hwnd', '#7fb4d8', .15, coat=.5); wt = mat('trim', '#fffaf0', .5)
    for q in (-1, 1): X = q * w / 3; box((.48, .05, .62), (X, Y - .03, h * .75), wt, parent=g); box((.40, .05, .54), (X, Y - .042, h * .75), wn, parent=g); box((.03, .06, .54), (X, Y - .05, h * .75), wt, parent=g); box((.56, .16, .10), (X, Y - .10, h * .75 - .36), tm, parent=g); [ball(.055, (X + e, Y - .11, h * .75 - .28), mat('fl%d' % (k % 2), ('#f0455a', '#ffd23f')[k % 2], .7), g, seg=12) for k, e in enumerate((-.2, -.1, 0, .1, .2))]
    box((.5, .05, 1.05), (0, Y - .03, .55), mat('hdr', '#3f6f5a', .6), parent=g); box((.34, .34, .9), (w * .25, .3, h + a * .85), mat('chm', '#b0614a', .9, bump=.8, bump_scale=8), parent=g); return g
CH = ('#f6e6c4', '#f2c9a0', '#dfe8d0', '#f8f0e0', '#f0d48a'); RF = ('#d0553a', '#b8452f', '#dd6a42')
def lane(gap=2.3):
    day(); box((90, 90, .2), (0, 30, -.1), mat('cob', '#c9b596', .95, vary=.3, bump=1.6, bump_scale=3.5)); [haus(s * (gap + 1.5), 4.6 + i * 3.7, 0, -s * .30, CH[(i * 2 + (s > 0)) % 5], rf=RF[(i + (s > 0)) % 3]) for s in (1, -1) for i in range(4)]; spire(0, 30); [ball((3.2, 2.5, 2.8), (s * 11, 22 + 5 * i, 1.5), mat('bush', '#5f9a3f', .95, bump=1.5, bump_scale=2), seg=24) for s in (1, -1) for i in range(2)]
def spire(x, y, z=0): st = mat('kst', '#e8dcc4', .9, bump=.4); box((3.2, 3.2, 8), (x, y, z + 4), st); cyl(2.5, 6.5, (x, y, z + 11.2), mat('cop', '#4f9a86', .6, bump=.4), .02, rot=(0, 0, pi / 4)).data.polygons.foreach_set; cyl(.7, .08, (x, y - 1.64, z + 6.4), mat('clf', '#fff6d8', .5), rot=(pi / 2, 0, 0)); [box((.08, .05, .5), (x + .12 * math.sin(a), y - 1.72, z + 6.4 + .2 * math.cos(a)), mat('ink', '#1d2440', .8), (0, a, 0)) for a in (.3, 2.0)]; ball(.16, (x, y, z + 14.5), GOLD())
def nest(loc, r=.42):
    g = empty(loc); R = RR(7); tw = [mat('tw%d' % i, c, .95) for i, c in enumerate(('#8a6238', '#a87c48', '#6f4c2a'))]; ball((r * .95, r * .95, .09), (0, 0, .05), tw[0], g)
    for i in range(80): a = R.uniform(0, 2 * pi); cyl(.011, R.uniform(.28, .5), (r * .92 * math.cos(a), r * .92 * math.sin(a), R.uniform(.02, .19)), tw[i % 3], .006, g, (pi / 2 + R.uniform(-.3, .3), 0, a + R.uniform(-.5, .5)), )
    return g
def rooftop(autumn=False):
    """High over the village: chimney with a nest at (0, 3), its rim at z = 0."""
    day(); lf = ('#5f9a3f', '#7fb04a') if not autumn else ('#e88a2a', '#d8502a')
    box((300, 300, .2), (0, 120, -7.1), mat('fld%d' % autumn, '#9cc05a' if not autumn else '#d8b85a', .95, vary=.4, bump_scale=.3)); box((1.0, 1.0, 4), (0, 3, -2.08), mat('chm', '#b0614a', .9, bump=.8, bump_scale=8)); box((1.2, 1.2, .14), (0, 3, -.08), mat('kst', '#e8dcc4', .9, bump=.4)); nest((0, 3, 0)); box((9, 3.4, .15), (0, 2.5, -2.35), mat('tile#d0553a', '#d0553a', .8, bump=1.2, bump_scale=9, vary=.3), (.85, 0, 0)); R = RR(5)
    for i in range(13): y = 11 + (i // 4) * 6.5; x = ((i % 4) - 1.5) * 5.4 + R.uniform(-.6, .6) + (i // 4 % 2) * 2.2; haus(x, y, -7, R.uniform(-.3, .3), CH[i % 5], rf=RF[i % 3])
    spire(-5.5, 34, -7); [(cyl(.25, 1.5, (x, y, -6.3), mat('trk', '#6a4a30', .9)), ball((1.3, 1.3, 1.5), (x, y, -4.7), mat('lf%d%d' % (i % 2, autumn), lf[i % 2], .95, bump=1.5, bump_scale=3), seg=20)) for i, (x, y) in enumerate(((-7.5, 15), (7.8, 17), (-10, 25), (9.5, 27), (3, 33), (12, 38), (-14, 36)))]; [ball((R.uniform(14, 24), 8, R.uniform(4, 8)), (x, 130, -7), mat('hill', '#7fb0a0', .95), seg=32) for x in (-46, -15, 18, 50)]; clouds_()
def clouds_(y=90, z=22): cm = cloud_mat(); [cloud((x, y, z + dz), s, cm, i) for i, (x, dz, s) in enumerate(((-22, 6, 6), (14, 14, 7), (30, 0, 5)))]
def study():
    sky('#3a2f3a', '#5a4438', '#2a2018', .5); w = mat('std', '#3f6f66', .9); box((9, .2, 5), (0, 3.6, 2.5), w); box((9, 8, .1), (0, 1, -.05), mat('kf', '#a8703f', .5, bump=.2, coat=.2)); wt = mat('wood2', '#7a4a2a', .6, bump=.3); [box((1.5, .3, .05), (s * 1.75, 3.38, z), wt, bevel=.01) for s in (1, -1) for z in (1.05, 1.6, 2.15, 2.7)]; R = RR(3); C = ('#b83a3a', '#2f6f9a', '#d9a32f', '#4f8a4a', '#7a4a8a', '#e8dcc0')
    for s in (1, -1):
        for z in (1.08, 1.63, 2.18):
            x = s * 1.75 - .7
            while x < s * 1.75 + .62: q, h = R.uniform(.05, .10), R.uniform(.30, .44); box((q * .92, .22, h), (x + q / 2, 3.36, z + h / 2), mat('sb' + C[R.randrange(6)], C[R.randrange(6)], .7), bevel=.006); x += q + (.16 if R.random() < .1 else 0)
    box((1.1, .06, 1.35), (0, 3.48, 2.0), mat('trim', '#fffaf0', .5)); box((.98, .06, 1.23), (0, 3.465, 2.0), mat('skyw', '#9fd4f6', .5, emit=1.3)); [box(s_, (0, 3.43, 2.0), mat('trim', '#fffaf0', .5)) for s_ in ((.05, .05, 1.23), (.98, .05, .05))]
    area((1.3, -2, 3.0), (0, 1.5, 1.2), 1.8, 190, '#fff0d8'); area((-2.4, -.5, 2.0), (0, 2, 1.2), 1.4, 60, '#cfe4ff'); bpy.context.scene.view_settings.exposure = .55
def table(y=1.5, z=.92, w=2.4): wt = mat('wood2', '#7a4a2a', .6, bump=.3); box((w, .8, .07), (0, y, z - .035), wt, bevel=.015); [box((.09, .09, z), (a * (w / 2 - .1), y + b * .3, z / 2 - .04), wt) for a in (1, -1) for b in (1, -1)]
def geo(lat, lon, r=1.0): a, o = math.radians(lat), math.radians(lon); return Vector((math.cos(a) * math.cos(o), math.cos(a) * math.sin(o), math.sin(a))) * r
def facing(lon): return math.radians(-90 - lon)   # globe yaw that turns a longitude to the camera at -Y
ROUTE = [(-4, 34), (6, 32), (16, 33), (26, 33), (32, 35), (37, 36), (41, 29), (45, 25), (50, 18), (54, 11)]
def acacia(x, y, s=1.0):
    b, l = mat('abk', '#7a5436', .9), mat('acl', '#7f9a3a', .95, bump=1.5, bump_scale=3); tube([(x, y, 0), (x + .15 * s, y, 1.4 * s), (x - .1 * s, y, 2.6 * s)], .14 * s, b, None, [1.3, .8, .7]); [tube([(x + .1 * s, y, 1.6 * s), (x + q * s, y, 2.7 * s)], .07 * s, b) for q in (-1.1, 1.1)]; [ball((rx * s, 1.1 * s, .26 * s), (x + q * s, y + .2 * q, h * s), l, seg=24) for q, rx, h in ((-.9, 1.3, 2.85), (.9, 1.3, 2.95), (0, 1.5, 3.15))]
def giraffe(x, y, s=1.0, yaw=0):
    g = empty((x, y, 0)); g.scale = (s,) * 3; g.rotation_euler.z = yaw; m, k = mat('gir', '#f2b84a', .85), mat('gsp', '#a8602a', .85); ball((.38, .75, .42), (0, 0, 1.75), m, g); [tube([(a, b, 1.6), (a, b * 1.05, 0)], .085, m, g, [1.2, .8]) for a in (.2, -.2) for b in (.5, -.5)]; n = empty((0, .55, 2.0), g); tube([(0, 0, -.1), (0, .25, .8), (0, .35, 1.75)], .15, m, n, [1.4, .9, .75]); ball((.13, .26, .13), (0, .48, 1.85), m, n, (-.35, 0, 0)); ball((.10, .10, .09), (0, .68, 1.76), mat('gmz', '#f8dca0', .85), n); [(ball((.022, .03, .035), (q * .115, .50, 1.91), mat('pupil', '#15121a', .1, coat=1), n, seg=14), cyl(.02, .16, (q * .05, .36, 2.04), k, parent=n), ball(.035, (q * .05, .36, 2.12), k, n, seg=12), ball((.09, .03, .05), (q * .17, .36, 1.93), m, n, (0, q * .4, 0), 14)) for q in (1, -1)]; R = RR(2)
    for i in range(26): a, b = R.uniform(0, 2 * pi), R.uniform(-.8, .8); c = math.sqrt(1 - b * b); d = Vector((.38 * c * math.cos(a), .75 * b, .42 * c * math.sin(a))); ball((.09, .10, .09), d * .93 + Vector((0, 0, 1.75)), k, g, seg=12)
    for i in range(14): q = i / 13; [ball((.045, .06, .07), (e * .125 * (1.15 - .4 * q), .05 + .30 * q, .1 + 1.55 * q), k, n, seg=10) for e in (1, -1)]
    g['n'] = 1; return g, n
def savanna():
    sky('#4fa8e8', '#ffd98a', '#ffb04a', .95); sun((1.0, .1, -.7), 4.4, '#ffdca0', .02); bpy.context.scene.view_settings.exposure = .6; box((300, 300, .2), (0, 120, -.1), mat('sav', '#e0b04a', .95, vary=.3, bump=1, bump_scale=1.2)); [acacia(x, y, s) for x, y, s in ((-3.6, 9, 1.1), (4.6, 13, 1.35), (-9, 24, 1.7), (11, 30, 1.9), (2, 36, 1.5))]; R = RR(8); gr = mat('tuft', '#c9962f', .95); [tube([(x, y, 0), (x + R.uniform(-.1, .1), y, R.uniform(.2, .42))], .014, gr, None, [1, .2]) for x, y in ((R.uniform(-4, 4), R.uniform(3.6, 12)) for _ in range(150))]; ball((30, 6, 9), (-16, 120, 0), mat('kil', '#8a8fc0', .95)); ball((8, 3, 2.4), (-16, 117, 7.6), mat('wht2', '#ffffff', .8))
# ---------- shots ----------
def s_land():
    rooftop(); p = stork(); d = mat('dst', '#e8d4a8', .9); R = RR(2); S = [(cyl(.008, .2, (0, 0, -9), mat('tw1', '#a87c48', .95)), R.uniform(-1, 1), R.uniform(.5, 1.2), R.random() * 6) for _ in range(12)]; cam = Cam(33)
    def f(t, T):
        k = ease(t / 1.05); land = 1.05; x, y, z = lerp((-2.6, 7.2, 2.1), (0, 3, .15), k); z += .5 * math.sin(pi * k) * .6
        if t < land + .35: fly(p, t, 2.6, .62, max(0, 1 - ease((t - .35) / .6)), .35)
        else: perchs(p, t)
        put(p, x, y, z, lerp(.55, .75, k)); p['neck'].rotation_euler.x += -.45 * math.exp(-max(0, t - land) * 5) * math.cos((t - land) * 11) * (t > land); wink(p, t, (1.7, 2.1)); t > 1.5 and clack(p, t)
        if t > 1.5: p['head'].rotation_euler.z = -.5 * ease((t - 1.6) / .3)
        for o, a, b, q in S: u = t - land; o.location = (a * (.3 + .9 * u), 2.8 - .5 * u, .2 + b * 1.9 * u - 2.9 * u * u) if 0 < u < 1 else (0, 0, -9); o.rotation_euler = (q + 7 * u, q, 5 * u)
        cam.put(lerp((.5, -1.9, 1.7), (.1, -.35, 1.15), ease(t / T)), lerp((-.2, 3, .95), (0, 3, .80), ease(t / T)), None, .012 + .03 * (0 < t - land < .2), t)
    return f
def s_neck():
    rooftop(); p = stork(); cam = Cam(36)
    def f(t, T): perchs(p, t * 2); put(p, -.02, 3, .15, .72); p['head'].rotation_euler.z = .12 * math.sin(t * 6); wink(p, t, (.35, .9)); k = ease(t / T); cam.put(lerp((.05, .5, 1.28), (.02, 1.15, 1.22), k), lerp((.05, 3, 1.10), (.02, 3, 1.16), k), None, .006, t)
    return f
def s_alive():
    """Very much alive, and a bit pleased with himself."""
    rooftop(); p = stork(); cam = Cam(33)
    def f(t, T): fly(p, t, 2.1, .38, 0, .55) ; put(p, 0, 3, .15 + .05 * abs(math.sin(t * 9)), .30); p['head'].rotation_euler = (.35 * abs(math.sin(t * 4.5)), 0, .25 * math.sin(t * 5)); clack(p, t, .3, 14); wink(p, t, (.7,)); cam.put(lerp((.2, -.5, .95), (.0, -.15, 1.0), ease(t / T)), (0, 3, .92), None, .01, t)
    return f
def telescope(): g = empty(); br = mat('brass', '#d9a32f', .2, .95); [cyl(r, .17, (0, y, 0), br if i % 2 else mat('tlb', '#7a3a24', .4, coat=.5), parent=g, rot=(pi / 2, 0, 0)) for i, (r, y) in enumerate(((.030, -.15), (.038, 0), (.048, .16)))]; return g
def s_solve():
    lane(); a, b = scholar(0), scholar(1); g = telescope(); q = text('?', .55, (0, 3.0, 2.75), mat('brY', '#ffd23f', .5, emit=.8), depth=.03); bulb = ball(.10, (0, 0, -9), mat('blb', '#fff2a0', .4, emit=5)); cam = Cam(31)
    def f(t, T):
        for p, x, yw in ((a, -.42, -.25), (b, .46, .2)): stand(p); cam_face(p, x, 2.6, 0, yw); p['head'].rotation_euler = (.30 + .03 * math.sin(t * 4), 0, 0); blink_p(p, t, (.6 + x, 1.7 + x))
        arm(a, 1, 1.45, -.25, 1.1); arm(a, 0, .5, .1, 1.2); arm(b, 0, lerp(.4, 2.5, ease((t - .3) / .35)), .20, .15); arm(b, 1, .6, .1, 1.3); bpy.context.view_layer.update(); h = a['head'].matrix_world; e = h @ Vector((-.06, .30, .165)); g.location = e; v = (h.to_3x3() @ Vector((0, 1, .18))).normalized(); g.rotation_euler = v.to_track_quat('Y', 'Z').to_euler(); u = ease((t - .9) / .3); q.scale = (max(.001, u * (1 + .08 * math.sin(t * 7))),) * 3; q.rotation_euler.y = .15 * math.sin(t * 5); cam.put(lerp((.4, -1.1, 1.15), (.1, -.45, 1.35), ease(t / T)), lerp((0, 3, 1.85), (0, 3, 1.80), ease(t / T)), None, .01, t)
    return f
def leaves(n=46, seed=3):
    R = RR(seed); L = [(ball((.05, .07, .006), (0, 0, -9), mat('lv%d' % (i % 3), ('#e8782a', '#d8402a', '#f0b82f')[i % 3], .8), seg=10), R.uniform(-2, 2), R.uniform(-.2, 5), R.random(), R.uniform(0, 6)) for i in range(n)]
    def f(t): [(setattr(o, 'location', (x + .9 * t + .3 * math.sin(t * 2 + q), y, 2.9 - ((a + t * .30) % 1) * 4.2)), setattr(o, 'rotation_euler', (t * 3 + q, t * 2 + q, q))) for o, x, y, a, q in L]
    return f
def s_autumn():
    rooftop(True); lv = leaves(); P = [stork(False) for _ in range(5)]; cam = Cam(31)
    def f(t, T):
        lv(t)
        for i, p in enumerate(P): u = max(0, t - .05 - .17 * i) if i else max(0, t - .35); x0, y0, z0 = ((0, 3, .15), (-1.7, 7, -.1), (1.9, 7.5, .4), (-.9, 10, 1.4), (2.6, 12, 2.0))[i]; fly(p, t, 2.3, .6, ease(u / .5), .3, i * 1.7); e = u * u * .5 + u * .5; put(p, x0 + 1.4 * e, y0 + 2.3 * e, z0 + 1.5 * e, pi - .55 * ease(u / .6) + (0 if i else 1.2 * (1 - ease(u / .5))))
        cam.put((.2, -1.2, 1.1), lerp((.1, 4, 1.0), (.5, 5, 1.9), ease(t / T)), None, .01, t)
    return f
def s_gone():
    """One feather. No forwarding address."""
    rooftop(True); lv = leaves(seed=8); fe = empty(); ball((.045, .16, .006), (0, 0, 0), W_(), fe, seg=20); tube([(0, -.22, 0), (0, .14, .004)], .006, mat('qul', '#e8dcc0', .6), fe); s = empty((0, 3, .62)); box((.66, .03, .28), (0, -.5, 0), mat('sgw', '#f2e2b8', .8), parent=s, bevel=.02); text('GONE', .17, (0, -.522, 0), mat('ink', '#1d2440', .8), parent=s, depth=.003); cyl(.018, .6, (0, -.47, -.3), mat('tw0', '#8a6238', .95), parent=s); cam = Cam(33)
    def f(t, T): lv(t + 2); fe.location = (.55 * math.sin(t * 2.6), 2.5, 1.55 - .42 * t); fe.rotation_euler = (.5 * math.cos(t * 2.6), .6 * math.sin(t * 2.6), .8); s.rotation_euler = (0, .16 * math.sin(t * 5) * math.exp(-t), 0); cam.put(lerp((.3, -.2, 1.5), (.05, .3, 1.15), ease(t / T)), (0, 3, .62), None, .008, t)
    return f
def s_prove():
    """Theories, all crossed out."""
    study(); bd = empty((.0, 2.9, 2.28)); box((1.75, .05, 1.15), (0, 0, 0), mat('cb', '#2f5a48', .9, vary=.15), parent=bd); [box(s, c, mat('wood2', '#7a4a2a', .6, bump=.3), parent=bd, bevel=.01) for s, c in (((1.9, .08, .08), (0, 0, .6)), ((1.9, .08, .08), (0, 0, -.6)), ((.08, .09, 1.2), (.91, 0, 0)), ((.08, .09, 1.2), (-.91, 0, 0)))]; ck = mat('chk2', '#fdfdf4', .9, emit=.3); text('WHERE DO', .17, (0, -.03, .36), ck, parent=bd, depth=.002); text('THEY GO?', .17, (0, -.03, .16), ck, parent=bd, depth=.002); Q = [text('?', .34, (x, -.03, -.26), mat('brY', '#ffd23f', .5, emit=.8), parent=bd, depth=.006) for x in (-.5, 0, .5)]; a, b = scholar(0, 'sad'), scholar(1, 'sad'); cam = Cam(31)
    def f(t, T):
        for p, x, yw, ph in ((a, -.50, -.2, 0), (b, .50, .2, 1)): stand(p); cam_face(p, x, 2.1, 0, yw); sh = ease((t - .7 - .2 * ph) / .25); p['body'].location.z = .86 + .025 * math.sin(pi * min(1, max(0, t - .7) / .5)); [arm(p, i, .35 * sh + .05, .30 * sh, 1.5 * sh) for i in (0, 1)]; p['head'].rotation_euler = (.0, .18 * sh * (1 if ph else -1), .25 * math.sin(t * 4 + ph * 2)); blink_p(p, t, (.5 + ph * .3, 1.7 + ph * .2))
        [setattr(q, 'scale', (max(.001, ease((t - .25 * i - .1) / .2) * (1 + .1 * math.sin(t * 6 + i))),) * 3) for i, q in enumerate(Q)]; cam.put(lerp((.3, -1.5, 1.6), (.0, -1.0, 1.55), ease(t / T)), (0, 2.2, 1.62), None, .008, t)
    return f
def s_lake():
    """Tucked in, at the bottom of a lake."""
    ocean(1.15, 0); P = [stork(False, 1.15) for _ in range(3)]; bd = mat('wood2', '#7a4a2a', .6, bump=.3)
    for i, x in enumerate((-.78, .0, .78)):
        y = 2.9 - .5 * (i == 1); c = ('#e0453a', '#3f7fd0', '#ffc83a')[i]; box((.62, 1.3, .16), (x, y, .18), bd, bevel=.02); box((.62, .07, .62), (x, y + .66, .34), bd, bevel=.03); ball((.27, .17, .09), (x, y + .42, .33), mat('plw', '#ffffff', .9, sheen=.5)); ball((.31, .55, .15), (x, y - .15, .30), mat('blk' + c, c, .95, sheen=.5, bump=.5, bump_scale=12)); p = P[i]; h = p['head']; cn = cyl(.072, .17, (0, -.01, .13), mat('blk' + c, c, .95, sheen=.5), .012, h, (.25, 0, 0)); ball(.026, (0, .01, .22), mat('wht2', '#ffffff', .8), h, seg=14); [setattr(e, 'scale', (1, 1, .12)) for e in p['eyes']]; [setattr(l, 'scale', (.01,) * 3) for l in p['legs']]
    Z = [text('Z', .16, (0, 0, -9), mat('wht', '#ffffff', .6, emit=.4), depth=.006) for _ in range(6)]; F = [fish(c, .09) for c in ('#ff9a3c', '#5fd0e0', '#ffd23f')]; [weed((x, y, 0), .9 + .2 * (i % 3), i) for i, (x, y) in enumerate(((-1.5, 3.6), (1.5, 3.8), (-1.3, 4.6), (1.2, 4.8), (.3, 4.6)))]; R = RR(3); bb = pane(.6, (.9, .98, 1, 1)); BB = [(ball(R.uniform(.012, .03), (0, 0, -9), bb, seg=10), R.randrange(3), R.random()) for _ in range(12)]; cam = Cam(33)
    def f(t, T):
        for i, p in enumerate(P): x = (-.78, .0, .78)[i]; y = 2.9 - .5 * (i == 1); perchs(p); put(p, x, y + .22, -.20 + .012 * math.sin(t * 3 + i), (.95, .75, -.85)[i]); p['neck'].rotation_euler = (.10, 0, 0); p['head'].rotation_euler = (-.25 + .05 * math.sin(t * 3 + i), .12, 0)
        for i, o in enumerate(Z): a = (t * .55 + i / 6) % 1; o.location = ((-.78, 0, .78)[i % 3] + .18 + .1 * math.sin(a * 6), 2.4, 1.0 + .75 * a); o.scale = (max(.001, math.sin(pi * a) * (.6 + .5 * a)),) * 3
        for i, o in enumerate(F): o.location = (-1.6 + ((t * .5 + i * .37) % 1) * 3.2, 3.9 - .4 * i, 1.35 + .28 * i); o.rotation_euler.z = 0
        for o, i, q in BB: a = (t * .5 + q) % 1; o.location = ((-.78, 0, .78)[i] + .05 * math.sin(a * 20), 2.3, .7 + 1.6 * a)
        cam.put(lerp((.3, -.9, 1.55), (.05, -.45, 1.4), ease(t / T)), (0, 2.8, .95), None, .012, t)
    return f
def s_moon():
    stars(260); m = mat('moong', '#d9d6cc', .95, bump=1.2, bump_scale=1.5, vary=.2); ball((16, 16, 16), (0, 8, -16), m, seg=128); R = RR(6); [(_torus(r, r * .22, (x, y, math.sqrt(max(0, 256 - x * x - (y - 8) ** 2)) - 16), m), ) for x, y, r in ((-1.3, 3.2, .32), (1.25, 3.9, .42), (.2, 5.6, .55), (-2.2, 6, .6), (2.6, 7, .6))]; g = earth(1.0); g.location = (1.7, 15, 4.7); g.scale = (1.5,) * 3; g.rotation_euler = (.3, 0, facing(15)); sun((.9, .1, -.7), 4.6, '#fff4e2', .01); area((-2, -2, 2.5), (0, 3, .6), 2, 60, '#c4dcff'); p, q = stork(False), stork(False, 1.1); cs = empty(); box((.30, .13, .22), (0, 0, .11), mat('suit', '#b8643a', .6), parent=cs, bevel=.03); tube([(-.05, 0, .22), (-.05, 0, .27), (.05, 0, .27), (.05, 0, .22)], .010, mat('ink', '#1d2440', .8), cs); z0 = math.sqrt(256 - 25) - 16; fl = empty((.95, 3.6, -.55)); cyl(.018, 1.5, (0, 0, .75), mat('irn2', '#e8e8f0', .3, .8), parent=fl); box((.50, .02, .32), (.26, 0, 1.32), mat('flg', '#ee4a2c', .7), parent=fl); text('BIRDS', .13, (.26, -.014, 1.32), mat('wht', '#ffffff', .6, emit=.4), parent=fl, depth=.002); cam = Cam(33)
    def f(t, T):
        for p_, x, y, yw, ph in ((p, -.35, 2.9, .65, 0), (q, .42, 3.5, -.5, .5)): u = ((t + ph) % 1.1) / 1.1; h = .55 * 4 * u * (1 - u); z = math.sqrt(256 - x * x - (y - 8) ** 2) - 16; fly(p_, t, 1.3, .3, 0, .35, ph); put(p_, x, y, z + h, yw); [setattr(l, 'rotation_euler', (-.3 * (h > .1), 0, 0)) for l in p_['legs']]; wink(p_, t, (.8,))
        cs.location = (-.95, 3.1, math.sqrt(256 - .95 ** 2 - 4.9 ** 2) - 16); g.rotation_euler.z = facing(15 - t * 6); cam.put(lerp((.2, -1.2, .75), (.0, -.8, .7), ease(t / T)), (.05, 3, .78), None, .006, t)
    return f
def s_show():
    """1822. He walks in like he owns the street."""
    lane(); p = stork(); a, b = scholar(0), scholar(1); cam = Cam(32)
    def f(t, T):
        y = 4.6 - .62 * t; dz = strut(p, t, 1.9); put(p, .12 - .03 * t, y, dz, .50 + .06 * math.sin(t * 3)); p['head'].rotation_euler.z = -.25 + .25 * math.sin(t * 2.2); wink(p, t, (.9, 2.0)); t > 1.9 and clack(p, t)
        for q, x, yw, ph in ((a, -1.15, .5, 0), (b, 1.2, -.5, .6)): stand(q); cam_face(q, x, 4.7, 0, yw - .5 * x * ease(t / T)); k = ease((t - .5 - ph * .4) / .3); [arm(q, i, 1.5 * k, -.20 * k, 2.0 * k) for i in (0, 1)]; q['head'].rotation_euler = (-.12, 0, .1 * math.sin(t * 3)); blink_p(q, t, (.4 + ph, 1.6 + ph))
        cam.put(lerp((.55, -.6, 1.15), (.15, -.1, 1.05), ease(t / T)), lerp((.0, 4, 1.15), (.0, 3.2, 1.02), ease(t / T)), None, .012, t)
    return f
def s_inches():
    """Hold still, please."""
    study(); p = stork(s=1.5); table(1.9, .42, 1.5); b = scholar(1, 'wow'); tp = empty(); L = .76 * 1.5; yl = mat('tap', '#ffd23f', .6); bar = box((1, .008, .085), (.5, 0, 0), yl); bar.parent = tp; ik = mat('ink', '#1d2440', .8); TK = [(box((.006, .004, .055 if i % 5 == 0 else .03), (L * i / 30, -.008, .012 if i % 5 == 0 else .024), ik, parent=tp), i) for i in range(0, 31)]; N = [(text(str(i), .075, (L * i / 30, -.008, -.115), mat('wht', '#ffffff', .6, emit=.4), parent=tp, depth=.003), i) for i in (10, 20, 30)]; cam = Cam(33)
    def f(t, T):
        perchs(p, t); put(p, 0, 1.9, .42, .55); wink(p, t, (.7, 1.9, 2.1)); p['head'].rotation_euler.z = .3 * ease((t - .4) / .3) - .1; bpy.context.view_layer.update(); M = p['sp'].matrix_world; u, v = M @ Vector((-.38, 0, 0)), M @ Vector((.38, 0, 0)); 
        if u.x > v.x: u, v = v, u
        X = (v - u).normalized(); Y = (Vector((0, 1, 0)) - X * X.y).normalized(); Z = X.cross(Y); tp.matrix_world = Matrix.Translation(u - Z * .11 - Y * .16) @ Matrix((X, Y, Z)).transposed().to_4x4(); k = ease((t - .9) / 1.7); bar.scale.x = max(.001, L * k); bar.location.x = L * k / 2; [setattr(o, 'hide_render', i / 30 > k + .001) for o, i in TK + N]
        stand(b); cam_face(b, -.72, 2.75, 0, -.35); [arm(b, i, 1.3, -.1, 1.7) for i in (0, 1)]; b['head'].rotation_euler = (-.05, .1 * math.sin(t * 3), 0); blink_p(b, t, (.6, 2.2)); cam.put(lerp((.35, -.75, 1.75), (.0, -.55, 1.68), ease(t / T)), lerp((.0, 1.9, 1.38), (.02, 1.9, 1.52), ease(t / T)), None, .006, t)
    return f
def s_look():
    """A very large eye."""
    study(); a = scholar(0, 'wow'); g = empty(); _torus(.145, .018, (0, 0, 0), GOLD(), g, (pi / 2, 0, 0)); cyl(.018, .26, (0, 0, -.29), mat('wood2', '#7a4a2a', .6, bump=.3), parent=g); cyl(.135, .006, (0, .01, 0), mat('lens', '#f0c6a4', .5, coat=1), parent=g, rot=(pi / 2, 0, 0)); ball((.10, .02, .088), (0, -.002, .0), mat('eyew', '#ffffff', .15, coat=1), g); ey = empty((0, -.022, 0), g); ball((.050, .010, .050), (0, 0, 0), mat('iri', '#4f8fc0', .2, coat=1), ey); ball((.026, .008, .026), (0, -.007, 0), mat('pupil', '#15121a', .1, coat=1), ey); ball(.009, (.018, -.014, .018), mat('wht', '#ffffff', .6, emit=.4), ey, seg=12); ld = tube([(-.10, -.015, .05), (-.05, -.022, .092), (0, -.024, .103), (.05, -.022, .092), (.10, -.015, .05)], .012, mat('skin2', '#e0ae8a', .5), g, [.5, 1, 1, 1, .5]); s = spear(); cam = Cam(36)
    def f(t, T): stand(a); cam_face(a, 0, 1.7, 0, 0); k = ease(t / .4); arm(a, 1, .95, -.22, 1.35); arm(a, 0, .5, .05, 1.0); h = a['head']; h.rotation_euler = (-.06, 0, 0); bpy.context.view_layer.update(); e = h.matrix_world @ Vector((-.06, .24, .16)); g.location = e + Vector((0, -.06, lerp(-.5, 0, k))); g.rotation_euler = (0, -.25, 0); ey.location.x = .035 * math.sin(t * 5); ey.location.z = .012 * math.sin(t * 7); s.location = (-.02, .92, 1.17); s.rotation_euler = (0, -.30 + .03 * math.sin(t * 3), .1); blink_p(a, t, (.9,)); cam.put(lerp((.15, -.35, 1.62), (-.05, .05, 1.58), ease(t / T)), (-.03, 1.7, 1.58), None, .005, t)
    return f
def s_tip():
    study(); table(1.5, .92, 3); box((1.3, .55, .02), (0, 1.45, .93), mat('velv', '#8a2440', .9, sheen=.8)); s = spear(); s.scale = (2.6,) * 3; c = empty(); cyl(.24, .02, (0, 0, 0), mat('sgw', '#f2e2b8', .8), parent=c, rot=(pi / 2, 0, 0)); [box((.34, .012, .075), (0, -.016, z), mat('de%d' % i, k, .7), parent=c) for i, (z, k) in enumerate(((.075, '#22242a'), (0, '#d8322a'), (-.075, '#ffc83a')))]; X = [box((.50, .02, .06), (0, -.04, 0), mat('redt', '#ff2f2a', .6, emit=.3), (0, q * .78, 0), c, .01) for q in (1, -1)]; cam = Cam(36)
    def f(t, T): s.location = (-.66, 1.3, 1.27); s.rotation_euler = (.25 * math.sin(t * 2.4), .05, 0); u = ease((t - .25) / .25); c.location = (-.02, 1.5, 1.75); c.scale = (max(.001, u),) * 3; v = ease((t - .72) / .13); [setattr(x, 'scale', (max(.001, v),) * 3) for x in X]; c.rotation_euler = (0, .1 * math.sin(t * 22) * math.exp(-max(0, t - .72) * 7) * (t > .72), 0); cam.put(lerp((.15, -.75, 1.6), (.02, -.55, 1.55), ease(t / T)), (.02, 1.5, 1.46), None, .004 + .02 * (.72 < t < .9), t)
    return f
def s_african():
    study(); table(1.6, .80, 2.0); g = earth(1.0); g.scale = (.40,) * 3; g.location = (0, 1.55, 1.44); br = mat('brass', '#d9a32f', .2, .95); _torus(.45, .018, (0, 1.55, 1.44), br, None, (pi / 2, 0, 0)); cyl(.03, .16, (0, 1.55, .93), br); cyl(.20, .04, (0, 1.55, .83), br); a = scholar(0, 'wow'); b = scholar(1, 'wow'); pin = empty(geo(4, 24), g); ball(.085, geo(0, 0) * 0, mat('pin', '#ff2f2a', .3, emit=.5, coat=1), pin); rg = _torus(.20, .025, (0, 0, 0), mat('pinr', '#fff04a', .4, emit=2), pin, (pi / 2, 0, 0)); cam = Cam(33)
    def f(t, T): g.rotation_euler = (.10, 0, facing(20) - 4.2 * (1 - ease(t / .55))); u = ease((t - .5) / .15); pin.location = geo(4, 22) * 1.03; pin.scale = (max(.001, u),) * 3; pin.rotation_euler.z = -g.rotation_euler.z; rg.scale = (1 + .35 * abs(math.sin(t * 7)),) * 3; [(stand(p), cam_face(p, x, 2.35, 0, yw), [arm(p, i, 1.0, -.1, 1.6) for i in (0, 1)], blink_p(p, t, (.5 + x,))) for p, x, yw in ((a, -.58, -.3), (b, .60, .3))]; cam.put(lerp((.2, -.9, 1.7), (.02, -.45, 1.6), ease(t / T)), (0, 1.6, 1.52), None, .006, t)
    return f
def s_africa():
    """Ouch. Anyway: time to go north."""
    savanna(); G, n = giraffe(-1.75, 6.4, 1.0, -2.2); p = stork(); cam = Cam(32)
    def f(t, T):
        u = max(0, t - .75); n.rotation_euler = (-.1, 0, .3 * math.sin(t * 2))
        if t < .4: perchs(p, t); p['head'].rotation_euler.z = -.6; p['jaw'].rotation_euler.x = -.35
        else: fly(p, t, 2.7, .7, ease((u - .1) / .5), .3)
        wink(p, t, (.25, .45)); put(p, .05 + .3 * u * u, 3.0 - .1 * u, .04 * (t < .12) + .95 * u * u + .25 * u, lerp(.70, .45, ease(u))); cam.put(lerp((.3, -.7, .95), (.1, -1.2, 1.15), ease(t / T)), lerp((0, 3, 1.02), (.1, 3, 1.75), ease(t / T)), None, .01, t)
    return f
def spline(P, n): return [Vector(tuple(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3) for a, b, c, d in zip(*(P[min(len(P) - 1, max(0, i + k))] for k in (-1, 0, 1, 2))))) for i in range(len(P) - 1) for u in (j / n for j in range(n))] + [Vector(P[-1])]
def s_flew():
    """Africa to Germany, with luggage."""
    stars(260); g = earth(1.0); atmos(1.022, g); g.rotation_euler = (.50, 0, facing(21)); bpy.context.view_layer.update(); sun((.95, .1, -.5), 5, '#fff4e2', .01); area((-3, -4, 2), (0, 0, 0), 3, 120, '#c4dcff'); W = [v.normalized() * 1.035 for v in spline([tuple(geo(*q)) for q in ROUTE], 7)]; ln = mat('trl', '#ffcf3a', .4, emit=2.2); D = [ball(.011, w, ln, g, seg=8) for w in W]; [ball(.030, geo(*q, 1.02), mat('pin', '#ff2f2a', .3, emit=.5, coat=1), g, seg=20) for q in (ROUTE[0], ROUTE[-1])]; p = stork(s=.30); lab = [text(s_, .11, l, mat('wht', '#ffffff', .6, emit=.8), depth=.006) for s_, l in (('AFRICA', (-.42, -1.35, -.12)), ('GERMANY', (-.33, -1.0, .98)))]; cam = Cam(33)
    def f(t, T):
        k = ease((t - .2) / (T - .55)) * (len(W) - 1); i = min(len(W) - 2, int(k)); w = W[i].lerp(W[i + 1], k - i); M = g.matrix_world; q = M @ (w * 1.06); v = (M.to_3x3() @ (W[i + 1] - W[i])).normalized(); fly(p, t, 2.0, .6, 1, .2); cv = (Vector((0, -5, .5)) - q).normalized(); Y = v; Z = (cv - Y * cv.dot(Y)).normalized(); Z = (Z + Vector((0, 0, .0))).normalized(); X = Y.cross(Z); p['root'].matrix_world = Matrix.Translation(q - Z * .14 * 1) @ Matrix((X, Y, Z)).transposed().to_4x4() @ Matrix.Scale(.30, 4); [setattr(o, 'hide_render', j > k) for j, o in enumerate(D)]; lab[0].scale = (ease(t / .25) + .001,) * 3; lab[1].scale = (ease((t - T + .75) / .2) + .001,) * 3; cam.put(lerp((.1, -3.9, -.15), (.0, -3.5, .55), ease(t / T)), lerp((0, 0, .08), (0, 0, .36), ease(t / T)), None, .003, t)
    return f
def s_there():
    """The whole street is here."""
    savanna(); G, n = giraffe(1.9, 7.2, 1.0, 2.3); P = [stork(False, 1.25) for _ in range(7)]; pp = stork(); sg = mat('shd', '#1b1d26', .2, coat=1); [(ball((.030, .012, .026), (q * .052, .068, .028), sg, P[i]['head'], (0, 0, -q * .7), 16)) for i in (0, 1) for q in (1, -1)]; cam = Cam(31)
    def f(t, T):
        n.rotation_euler = (-.05, 0, .25 * math.sin(t * 2)); L = [(-.75, 3.3, .8), (.72, 3.5, -.7), (-1.35, 5.0, .5), (1.15, 5.4, -.4)]
        for i, p in enumerate(P):
            if i < 4: perchs(p, t + i, i % 2 == 0); put(p, *L[i][:2], 0, L[i][2]); p['neck'].rotation_euler.x = .08 * math.sin(t * 7 + i); wink(p, t, (.3 + .25 * i,)); clack(p, t + i, .2)
            else: j = i - 4; fly(p, t, 2.2, .5, 1, .2, j * 2); put(p, -2.2 + 1.6 * j + 1.2 * t, 8 - .7 * t + j, 3.3 + .5 * j - .7 * t, .9)
        fly(pp, t, 2.0, .35, 0, .6); put(pp, 0, 2.9, .05 * abs(math.sin(t * 9)), .35); clack(pp, t, .3, 12); cam.put(lerp((.3, -1.1, 1.3), (.0, -.8, 1.25), ease(t / T)), (0, 3.5, 1.15), None, .01, t)
    return f
def s_dozen():
    """One chimney each."""
    rooftop(); P = [stork(True, 1.2 + .1 * (i % 2), False, i > 0, ('#9a6234', '#c98a4a', '#6f4c2a', '#b0703a')[i % 4]) for i in range(8)]; L = [(0, 3, .15, .5), (-1.25, 5.2, .25, .7), (1.35, 5.4, .05, -.5), (-.55, 7.4, 1.15, .4), (1.05, 8.2, 1.35, -.5), (-2.3, 9.2, 1.2, .6), (2.75, 9.6, .9, -.7), (.2, 11, 2.7, .3)]
    for x, y, z, _ in L[1:]: box((.8, .8, 9), (x, y, z - 4.62), mat('chm', '#b0614a', .9, bump=.8, bump_scale=8)); box((.95, .95, .12), (x, y, z - .16), mat('kst', '#e8dcc4', .9, bump=.4)); nest((x, y, z - .12), .36)
    cam = Cam(32)
    def f(t, T):
        for i, p in enumerate(P): x, y, z, w = L[i]; k = ease((t - .12 * i) / .22) if i else 1; perchs(p, t * 2 + i, i % 3 == 1); put(p, x, y, z + .5 * (1 - k), w + .2 * math.sin(t * 2.5 + i)); p['root'].scale = (max(.001, k * (1.35 - .05 * (i % 2))),) * 3; clack(p, t + i * .3, .22, 10); wink(p, t, (.6 + .2 * i,))
        cam.put(lerp((.2, .2, 1.15), (.1, -1.6, 2.05), ease(t / T)), lerp((0, 3, .95), (.1, 5, 1.35), ease(t / T)), None, .01, t)
    return f
def s_word():
    study(); table(1.35, .86, 3); g = empty((0, 1.25, 1.34)); g.rotation_euler.x = -.12; box((1.62, .05, .96), (0, .04, 0), mat('bk#8a2f2a', '#8a2f2a', .55, coat=.2), parent=g, bevel=.02); [box((.76, .05, .88), (s * .385, 0, 0), mat('pgs', '#f6ecd2', .9), (0, 0, s * .05), g, .01) for s in (1, -1)]; ik = mat('ink', '#1d2440', .8); ban = empty((0, -.08, .02), g); box((1.50, .02, .30), (0, 0, 0), mat('sgw', '#fff6dc', .8), parent=ban, bevel=.01); N = [text(c, .185, (0, -.016, 0), mat('redt', '#d8322a', .6), parent=ban, depth=.003) for c in 'PFEILSTORCH']; X = (-.625, -.505, -.395, -.305, -.225, -.110, .010, .140, .285, .425, .560); [setattr(o.location, 'x', x + .02) for o, x in zip(N, X)]; [box((.55, .004, .018), (s * .39, -.032, z), mat('inkl', '#a89f8c', .9), parent=g) for s in (1, -1) for z in (.33, .27, -.25, -.31, -.37)]; b = scholar(1, 'wow'); cam = Cam(34)
    def f(t, T): [setattr(o, 'scale', (max(.001, ease((t - .25 - .065 * i) / .12) * (1 + .15 * math.sin(pi * min(1, max(0, t - .25 - .065 * i) / .25)))),) * 3) for i, o in enumerate(N)]; stand(b); cam_face(b, 0, 2.0, .12, 0); [arm(b, i, 1.0, .25, .8) for i in (0, 1)]; b['head'].rotation_euler = (-.22 + .05 * math.sin(t * 8), .12 * math.sin(t * 5), 0); blink_p(b, t, (.5, 1.6)); cam.put(lerp((.2, -2.05, 1.66), (.0, -1.8, 1.62), ease(t / T)), (0, 1.5, 1.48), None, .006, t)
    return f
def s_arrow():
    """Strike a pose."""
    lane(); p = stork(); ped = mat('kst', '#e8dcc4', .9, bump=.4); cyl(.42, .5, (0, 3, .25), ped); cyl(.48, .08, (0, 3, .52), ped); ban = empty((0, 2.95, 2.50)); box((1.95, .04, .38), (0, 0, 0), mat('bnr', '#d8322a', .8, sheen=.4), parent=ban, bevel=.02); text('ARROW STORK', .235, (0, -.026, 0), mat('wht', '#ffffff', .6, emit=.4), parent=ban, depth=.004); [cyl(.03, 2.8, (s * .99, 3.0, 1.35), mat('wood2', '#7a4a2a', .6, bump=.3)) for s in (1, -1)]; R = RR(4); C = [(box((.05, .004, .05), (0, 0, -9), mat('cf%d' % (i % 4), ('#ffd23f', '#3f9fe0', '#ff6a8a', '#6fd08a')[i % 4], .7)), R.uniform(-1.3, 1.3), R.uniform(2, 3.6), R.random(), R.uniform(0, 6)) for i in range(50)]; cam = Cam(32)
    def f(t, T):
        k = ease((t - .2) / .3)
        if k < .5: perchs(p, t)
        else: fly(p, t, .5, .10, 0, .75)
        put(p, 0, 3, .56, .45); p['neck'].rotation_euler.x = .10 * k; wink(p, t, (1.3, )); ban.rotation_euler.y = .02 * math.sin(t * 4); [(setattr(o, 'location', (x + .1 * math.sin(t * 3 + q), y, 3.3 - ((a + .35 * t) % 1) * 3)), setattr(o, 'rotation_euler', (t * 6 + q, t * 4, q))) for o, x, y, a, q in C]; cam.put(lerp((.35, -1.0, 1.55), (.05, -.55, 1.7), ease(t / T)), (0, 3, 1.60), None, .008, t)
    return f
def s_museum():
    sky('#d8dce8', '#f2efe8', '#c9c4b8', .55); box((9, .2, 6), (0, 4.6, 3), mat('mwl', '#3f6f8a', .9)); box((9, 9, .1), (0, 1, -.05), mat('mfl', '#d9c4a0', .25, coat=.5)); wt = mat('trim', '#fffaf0', .5); [(cyl(.22, 4, (s * 1.7, 4.2, 2), wt), box((.6, .6, .2), (s * 1.7, 4.2, .1), wt)) for s in (1, -1)]; box((1.25, .9, .55), (0, 3, .275), mat('wood3', '#5a3422', .4, coat=.5), bevel=.02); gl = pane(.93); [box(s, c, gl) for s, c in (((1.15, .01, 1.75), (0, 2.6, 1.42)), ((.01, .8, 1.75), (.57, 3, 1.42)), ((.01, .8, 1.75), (-.57, 3, 1.42)))]; fr = mat('goldx', '#f0b429', .22, .95); [box((.03, .03, 1.75), (a * .58, 3 + b * .41, 1.42), fr) for a in (1, -1) for b in (1, -1)]; [box((1.19, .03, .03), (0, 3 + b * .41, z), fr) for b in (1, -1) for z in (.56, 2.29)]; box((1.25, .9, .06), (0, 3, 2.33), mat('wood3', '#5a3422', .4, coat=.5), bevel=.01); pl = mat('sgw', '#f2e2b8', .8); box((.80, .02, .26), (0, 2.535, .29), pl); text('ARROW STORK', .085, (0, 2.522, .335), mat('ink', '#1d2440', .8), depth=.001); text('1822', .085, (0, 2.522, .225), mat('redt', '#d8322a', .6), depth=.001); p = stork(wings=False, s=1.3); area((.6, -.5, 3.6), (0, 3, 1.3), 1.5, 170, '#fff2dc'); pt((0, 2.9, 2.2), 14, '#fff0d0', .1); k = person(skin='#8a5636', hair='#1a1210', shirt='#ffc83a', pants='#3f6fb0', style='curly', face='wow', scale=.72, head=1.45); q = person(skin='#f0c6a4', hair='#8a4a22', shirt='#ff6a8a', pants='#4a5a8a', style='long', face='wow', scale=.72, head=1.45); cam = Cam(33)
    def f(t, T): perchs(p, 0); put(p, 0, 3, .56, .6); [(stand(o), setattr(o['root'], 'location', (x, 2.15, 0)), setattr(o['root'].rotation_euler, 'z', yw), setattr(o['head'], 'rotation_euler', (.25, 0, .1 * math.sin(t * 3 + x)))) for o, x, yw in ((k, -.66, -.75), (q, .68, .75))]; arm(k, 0, 1.9, .0, .1); arm(q, 0, 1.2, -.1, 1.7); arm(q, 1, 1.2, -.1, 1.7); cam.put(lerp((.35, -1.2, 1.45), (.05, -.75, 1.45), ease(t / T)), (0, 3, 1.28), None, .006, t)
    return f
def s_cta():
    rooftop(); p, q = stork(), stork(False, 1.15); a = scholar(0, 'happy'); box((1.0, 1.0, 9), (1.02, 3.6, -5.55), mat('chm', '#b0614a', .9, bump=.8, bump_scale=8)); box((1.15, 1.15, .12), (1.02, 3.6, -1.06), mat('kst', '#e8dcc4', .9, bump=.4)); m = empty(); box((.24, .006, .16), (0, 0, 0), mat('env', '#fffdf4', .7), parent=m); ball((.022, .006, .022), (0, -.006, 0), mat('redt', '#d8322a', .6), m, seg=14); tube([(-.11, -.005, .07), (0, -.005, -.01), (.11, -.005, .07)], .004, mat('inkl', '#a89f8c', .9), m); cam = Cam(32)
    def f(t, T):
        k = ease(t / .9); u = t - 1.0
        if t < 1.15: fly(p, t, 2.5, .6, 1 - ease((t - .4) / .5), .35)
        else: perchs(p, t)
        put(p, lerp(-2.3, -.02, k), lerp(5.2, 3, k), lerp(1.9, .15, k), lerp(.9, .30, k)); dip = ease((t - 1.5) / .3) * (1 - ease((t - 2.3) / .3)); p['neck'].rotation_euler.x = -.35 * dip if t > 1.15 else p['neck'].rotation_euler.x; p['head'].rotation_euler.z += -.5 * ease((t - 1.4) / .3); t > 2.6 and clack(p, t, .28, 12); wink(p, t, (1.3, 2.5, 3.6)); bpy.context.view_layer.update(); tipp = p['head'].matrix_world @ Vector((0, .33, -.03)); stand(a); cam_face(a, .86, 3.45, -1.0, -.28); g_ = ease((t - 1.9) / .3); arm(a, 1, lerp(.5, 1.10, ease((t - 1.3) / .4)), .30, .45); arm(a, 0, lerp(.3, 2.6, ease((t - 2.6) / .3)), -.35 - .2 * math.sin(t * 9), .2); a['head'].rotation_euler = (.12, .05 * math.sin(t * 3), .2 * (1 - g_)); blink_p(a, t, (.8, 2.2, 3.4)); hh = hnd(a, 1); m.location = Vector(tipp).lerp(hh + Vector((0, -.06, .05)), g_); m.rotation_euler = (0, .2 * math.sin(t * 4), 0); cam.put(lerp((.5, -1.3, 1.25), (.25, -.85, .95), ease(t / T)), lerp((.15, 3, .9), (.28, 3, .72), ease(t / T)), None, .01, t)
    show(q, False); q['root'].location = (0, 0, -60); return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
