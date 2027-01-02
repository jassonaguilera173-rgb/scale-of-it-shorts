"""Episode: A Penguin and a Polar Bear Finally Met.  Usage: python penpals.py SHOT OUT_DIR [first] [last] [step] [--draft]
Everybody faces +Y at rest and is turned to the camera at -Y."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from octopus import pane
from pizza import text, earth
from beards import hnd
from vampire import grid
from stork import geo, facing
from kit2 import water_mat, surface
from mathutils import Matrix
FPS = 24
SHOTS = {'beach': 2.7, 'line': 1.35, 'melt': 2.95, 'write': 2.6, 'letter': 3.1, 'fair': 2.75, 'north': 1.0, 'south': 2.0, 'globe': 4.5, 'agree': 2.25, 'walk': 1.85, 'swim': 1.95, 'hot': 1.25, 'ridic': 1.4, 'there': 1.35, 'hug': 1.3, 'cone': 1.9, 'nine': 2.0, 'eat': 2.2, 'seals': 1.35, 'mostly': 1.0, 'chair': 1.9, 'next': 1.6, 'cta': 3.5}
FAST = {'agree', 'there', 'nine', 'hug'}
RR = lambda s: random.Random(s)
bl = lambda k, d=.1: max(0, 1 - abs(k) / d)
# ---------- cast ----------
def eyes_(h, x, y, z, s=1.0):
    E = []
    for q in (1, -1): e = empty((q * x, y, z), h); e.scale = (s,) * 3; ball((.036, .024, .044), (0, 0, 0), mat('eyew', '#ffffff', .15, coat=1), e, (0, 0, -q * .3), 24); ball((.024, .015, .031), (-q * .004, .017, -.002), mat('pupil', '#15121a', .1, coat=1), e, (0, 0, -q * .3), 20); ball(.008, (q * .006, .031, .012), mat('glint', '#ffffff', .1, emit=1.5), e, seg=10); E.append(e)
    return E
def knit(h, R, z, col, pom='#ffffff'): c = mat('kn' + col, col, .95, sheen=.6, bump=1.2, bump_scale=26); ball((R, R, R * .80), (0, -.01, z), c, h); _torus(R * .97, R * .19, (0, -.01, z + .005), mat('knb' + pom, pom, .95, sheen=.6, bump=1.2, bump_scale=40), h); ball(R * .30, (0, -.01, z + R * .88), mat('knb' + pom, pom, .95, sheen=.6, bump=1.2, bump_scale=40), h, seg=20)
def shades(h, x, y, z, r=.05, k=1.0): g = empty((0, y, z), h); m = mat('shd', '#15181f', .08, coat=1); [ball((r, .012, r * .82), (q * x, 0, 0), m, g, (0, 0, -q * .28), 24) for q in (1, -1)]; tube([(-x * .5, .006, .01), (0, .012, .016), (x * .5, .006, .01)], .007, m, g); return g
def bear(scarf='#e0453a', hat=None):
    """About 1.55 tall, soft and heavy."""
    f = mat('pbf', '#f7f0e2', .95, sheen=.8, bump=1.2, bump_scale=34, vary=.05); m2 = mat('pbm', '#fffaf0', .95, sheen=.6, bump=.8, bump_scale=34); dk = mat('pbd', '#2a2730', .3, coat=.6); pk = mat('pbp', '#4a4048', .7); root = empty(name='bear'); body = empty((0, 0, .0), root)
    o = blob([((0, 0, .50), (.37, .33, .36)), ((0, .01, .84), (.27, .24, .26)), ((0, .08, .44), (.31, .30, .30))], .026, 7, 'pb'); o.data.materials.append(f); o.parent = body; ball((.07, .07, .07), (0, -.34, .42), f, body, seg=20)
    h = empty((0, .03, 1.06), body); o = blob([((0, 0, .15), (.225, .20, .195)), ((0, .15, .09), (.125, .13, .095)), ((.10, .05, .08), (.10, .10, .09)), ((-.10, .05, .08), (.10, .10, .09))], .017, 6, 'ph'); o.data.materials.append(f); o.parent = h
    ball((.095, .075, .066), (0, .235, .095), m2, h); ball((.042, .030, .030), (0, .312, .135), dk, h, seg=20); mo = [tube([(0, .300, .085), (q * .035, .290, .056), (q * .078, .258, .070)], .0075, dk, h, [1, 1, .6]) for q in (1, -1)]; ears = [(ball((.066, .045, .066), (q * .165, -.02, .315), f, h, seg=24), ball((.040, .03, .042), (q * .163, .012, .312), pk, h, seg=18)) for q in (1, -1)]
    E = eyes_(h, .092, .182, .205, 1.0); br = [tube([(q * .06, .196, .272), (q * .092, .190, .284), (q * .125, .172, .276)], .010, mat('pbb', '#b9a890', .9), h, [.6, 1, .6]) for q in (1, -1)]
    arms, elb, L = [], [], []
    for q in (1, -1): a = empty((q * .255, .02, .90), body); arms.append(a); tube([(0, 0, .02), (q * .03, 0, -.14), (q * .035, 0, -.26)], .100, f, a, [1, 1, .88]); e = empty((q * .035, 0, -.26), a); elb.append(e); tube([(0, 0, .02), (0, 0, -.14)], .086, f, e, [1, .95]); ball((.088, .078, .085), (0, .01, -.19), f, e, seg=28); ball((.045, .020, .042), (0, .075, -.19), pk, e, seg=16)
    for q in (1, -1): l = empty((q * .17, .02, .33), root); L.append(l); tube([(0, 0, .04), (0, 0, -.10), (0, 0, -.25)], .125, f, l, [1, 1, .9]); ball((.115, .17, .075), (0, .05, -.258), f, l); [ball((.016, .03, .014), (k * .045, .205 - abs(k) * .014, -.262), dk, l, seg=10) for k in (-1, 0, 1)]
    if scarf: c = mat('sc' + scarf, scarf, .95, sheen=.6, bump=1.0, bump_scale=30); k = _torus(.20, .058, (0, .03, 1.03), c, body); tube([(.10, .22, 1.02), (.13, .30, .88), (.12, .33, .74)], .050, c, body, [1, 1.1, 1.1])
    if hat: knit(h, .19, .285, hat)
    return dict(root=root, body=body, head=h, arms=arms, elbows=elb, feet=L, eyes=E, mouth=mo, brows=br, kind='bear')
def penguin(hat='#3f7fd0', s=1.0, scarf=None, snork=False):
    """Gunther is about .95 tall at s = 1."""
    b = mat('pgb', '#232733', .55, sheen=.5, bump=.5, bump_scale=40); w = mat('pgw', '#fdfaf0', .8, sheen=.4, bump=.3, bump_scale=40); y = mat('pgy', '#ffb52e', .7); og = mat('pgo', '#f58a2a', .45, coat=.3); root = empty(name='penguin'); root.scale = (s,) * 3; body = empty((0, 0, 0), root)
    o = blob([((0, 0, .34), (.225, .20, .29)), ((0, -.01, .52), (.17, .15, .16)), ((0, -.13, .12), (.09, .12, .05))], .018, 6, 'pg'); o.data.materials.append(b); o.parent = body; ball((.185, .11, .265), (0, .118, .33), w, body); ball((.09, .045, .05), (0, .128, .565), y, body)
    h = empty((0, .01, .60), body); ball((.165, .155, .160), (0, 0, .115), b, h); [ball((.072, .05, .080), (q * .060, .112, .115), w, h, (0, 0, -q * .35)) for q in (1, -1)]; [ball((.030, .05, .060), (q * .145, .045, .070), y, h, (0, 0, -q * .2)) for q in (1, -1)]
    bk = empty((0, .135, .085), h); up = cyl(.036, .115, (0, .050, .012), og, .004, bk, (-pi / 2, 0, 0)); up.scale = (1.1, .55, 1); jaw = empty((0, .0, -.003), bk); lo = cyl(.030, .090, (0, .040, -.006), mat('pgo2', '#d86a18', .5), .004, jaw, (-pi / 2, 0, 0)); lo.scale = (1.05, .42, 1)
    E = eyes_(h, .060, .150, .142, .92); br = [tube([(q * .030, .160, .218), (q * .058, .158, .220), (q * .090, .142, .200)], .007, mat('pgbr', '#232733', .6), h, [.6, 1, .6]) for q in (1, -1)]
    arms, elb, F = [], [], []
    for q in (1, -1): a = empty((q * .185, .0, .52), body); arms.append(a); ball((.030, .075, .165), (q * .012, 0, -.14), b, a, (0, -q * .05, 0), 28); ball((.014, .060, .135), (-q * .012, .004, -.14), w, a, (0, -q * .05, 0), 24); e = empty((q * .015, 0, -.24), a); elb.append(e)
    for q in (1, -1): l = empty((q * .095, .03, .05), root); F.append(l); [ball((.030, .085, .018), (k * .036, .055 - abs(k) * .012, -.034), og, l, (0, 0, -k * .32), 16) for k in (-1, 0, 1)]; ball((.032, .035, .045), (0, -.01, -.008), og, l, seg=14)
    if hat: knit(h, .140, .190, hat, '#ffd23f')
    if scarf: c = mat('sc' + scarf, scarf, .95, sheen=.6, bump=1.0, bump_scale=30); _torus(.155, .036, (0, .01, .585), c, body)
    if snork: _torus(.060, .014, (0, .155, .145), mat('msk', '#ff5a3a', .4), h, (pi / 2, 0, 0)).scale = (1.75, 1, 1); ball((.100, .006, .055), (0, .158, .145), pane(.8, (.8, .97, 1, 1)), h); tube([(.10, .17, .07), (.17, .10, .10), (.175, .0, .24), (.175, -.04, .38)], .015, mat('msk', '#ff5a3a', .4), h)
    return dict(root=root, body=body, head=h, arms=arms, elbows=elb, feet=F, eyes=E, jaw=jaw, brows=br, kind='peng')
def rest(p, t=0):
    b = p['kind'] == 'bear'; p['body'].rotation_euler = (0, 0, 0); p['body'].location = (0, 0, 0); p['body'].scale = (1, 1, 1 + .008 * math.sin(t * 3)); p['head'].rotation_euler = (0, 0, 0); [arm(p, i, .12, .16, .25 if b else 0) for i in (0, 1)]
    [(setattr(f, 'rotation_euler', (0, 0, -q * .15)), setattr(f, 'location', (q * (.17 if b else .095), .02 if b else .03, .33 if b else .05))) for f, q in zip(p['feet'], (1, -1))]
def put(p, x, y, z=0, yaw=0): p['root'].location = (x, y, z); p['root'].rotation_euler = (0, 0, pi + yaw)
def wink(p, t, *ts): k = max([bl(t - b, .09) for b in ts] + [0]); [setattr(e, 'scale', (e.get('s', 1),) * 2 + (e.get('s', 1) * (1 - .9 * k),)) for e in p['eyes']]
def brow(p, a=0, dz=0): [(setattr(o, 'rotation_euler', (0, 0, 0)), setattr(o, 'location', (0, 0, dz))) for o in p['brows']]
def step(p, t, f=2.0, amp=.5):
    rest(p, t); w = pi * f * t; b = p['kind'] == 'bear'; k = 1 if b else 0
    for i, q in enumerate((0, pi)): p['feet'][i].rotation_euler = (amp * math.sin(w + q), 0, 0); p['feet'][i].location.z += (.05 if b else .04) * max(0, math.cos(w + q)); k or setattr(p['feet'][i].location, 'y', .03 + .06 * math.sin(w + q))
    p['body'].rotation_euler = (0, (.05 if b else .17) * math.sin(w), .08 * math.sin(w)); p['head'].rotation_euler = (0, (-.03 if b else -.10) * math.sin(w), 0)
    if b: [arm(p, i, -.45 * amp * math.sin(w + q) * 1.3, .14, .3) for i, q in enumerate((0, pi))]
    else: [arm(p, i, .1, .75 + .15 * math.sin(w * 2 + q), 0) for i, q in enumerate((0, pi))]
    return .02 * abs(math.sin(w))
def say(p, t, a=.5): p['jaw'].rotation_euler.x = -a * abs(math.sin(t * 15)) * (.6 + .4 * math.sin(t * 5))
# ---------- props ----------
def chair(w=.72, c=('#ff6a5a', '#fff6e0')):
    """Deck chair, front toward -Y when unturned. Seat line: y 0 at z .30, back to y .55 at z .98."""
    g = empty(); wd = mat('dkw', '#d0a060', .6, bump=.3, bump_scale=10); P = [(-.38, .36), (-.15, .25), (.10, .28), (.36, .60), (.60, 1.02)]; n = 7
    for i in range(n): x0, x1 = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; grid(lambda u, v: (lerp(x0, x1, u), *catm(P, v)), 2, 16, mat('dk%s' % c[i % 2], c[i % 2], .9, sheen=.4), g)
    for q in (1, -1): x = q * (w / 2 + .02); tube([(x, -.45, 0), (x, .08, .48), (x, .66, 1.10)], .022, wd, g); tube([(x, .55, 0), (x, .1, .42), (x, -.40, .38)], .022, wd, g)
    tube([(-w / 2, .62, 1.06), (w / 2, .62, 1.06)], .020, wd, g); tube([(-w / 2, -.39, .37), (w / 2, -.39, .37)], .020, wd, g); return g
def catm(P, v): k = min(len(P) - 1.001, v * (len(P) - 1)); i = int(k); u = k - i; a, b = P[i], P[i + 1]; return (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
def seat(p, x, y, t=0, yaw=0, ph=0):
    """Flop into a chair() standing at (x, y)."""
    rest(p, t + ph); b = p['kind'] == 'bear'
    if b: put(p, x, y - .02, .03, yaw); p['body'].rotation_euler = (.40, 0, 0); p['head'].rotation_euler = (-.36, 0, 0); [setattr(f, 'rotation_euler', (1.25, 0, -q * .28)) for f, q in zip(p['feet'], (1, -1))]; [setattr(f.location, 'z', .42) for f in p['feet']]; [arm(p, i, .55, .32, .5) for i in (0, 1)]
    else: put(p, x, y + .02, .27, yaw); p['body'].rotation_euler = (.38, 0, 0); p['head'].rotation_euler = (-.34, 0, 0); [(setattr(f, 'rotation_euler', (1.0, 0, -q * .35)), setattr(f, 'location', (q * .10, .17, .10))) for f, q in zip(p['feet'], (1, -1))]; [arm(p, i, .35, .55, 0) for i in (0, 1)]
def palm(x, y, h=3.4, lean=.5, s=1.0, seed=1):
    R = RR(seed); tk = mat('plt', '#a87c50', .9, bump=1.2, bump_scale=14); T = Vector((x + lean, y, h)); tube([(x, y, -.1), (x + lean * .25, y, h * .4), (x + lean * .65, y, h * .8), tuple(T)], .13 * s, tk, None, [1.3, 1, .8, .7]); L = [mat('plf%d' % i, c, .8, sheen=.3) for i, c in enumerate(('#4fa83f', '#3f9434', '#6abf4a'))]
    for i in range(11):
        a = i * 2 * pi / 11 + R.uniform(-.2, .2); l = R.uniform(1.2, 1.6) * s; d = Vector((math.cos(a), math.sin(a), 0)); n = Vector((-d.y, d.x, 0))
        def f(u, v, d=d, n=n, l=l, dr=R.uniform(.7, 1.1)): wv = .24 * s * math.sin(pi * min(1, v * .93 + .05)) * (1 - .35 * (int(v * 23) % 2)); q = (u - .5) * 2; return tuple(T + d * l * v + n * wv * q + Vector((0, 0, .45 * l * v - dr * l * v * v - abs(q) * wv * .6)))
        grid(f, 3, 24, L[i % 3])
    [ball(.10 * s, (T.x + .12 * math.cos(k), T.y + .12 * math.sin(k), T.z - .08), mat('coc', '#6a4428', .8, bump=.6), seg=16) for k in (0, 2.2, 4.3)]
def drops(n=6, seed=1): R = RR(seed); m = mat('swt', '#7fd0ff', .05, coat=1, emit=.25); return [(ball((.013, .013, .019), (0, 0, -9), m, seg=12), R.random(), R.choice((1, -1)), R.uniform(.3, 1)) for _ in range(n)]
def sweat(D, p, t, w=.20, y=.14, z0=.27, z1=-.05, f=1.1):
    bpy.context.view_layer.update(); M = p['head'].matrix_world
    for o, ph, q, k in D: u = (ph + t * f * (.7 + .5 * k)) % 1; o.location = M @ Vector((q * w * (.6 + .45 * math.sin(pi * min(1, u * .9 + .1))) * (.55 + .45 * k) , y * (1.25 - .5 * k), lerp(z0, z1, u ** 1.6))); o.scale = (min(1, u * 6),) * 3
def case(col='#8a4a2a', s=1.0, tag=None): g = empty(); g.scale = (s,) * 3; m = mat('cs' + col, col, .5, bump=.3, coat=.3); k = mat('csb', '#e8c27a', .5); box((.42, .15, .30), (0, 0, -.20), m, parent=g, bevel=.03); [box((.03, .156, .304), (q * .12, 0, -.20), k, parent=g, bevel=.01) for q in (1, -1)]; tube([(-.07, 0, -.05), (-.05, 0, 0), (.05, 0, 0), (.07, 0, -.05)], .012, k, g); ball((.045, .005, .045), (0, -.078, -.2), mat('stkr', '#4fc0d8', .6), g, seg=18); return g
def scoop(s=1.0):
    g = empty(); g.scale = (s,) * 3; cyl(.005, .19, (0, 0, -.095), mat('wfl', '#d99a4a', .7, bump=1.5, bump_scale=30), .062, g); b = ball((.072, .072, .062), (0, 0, .035), mat('str', '#ff9ab8', .6, sss=.4, bump=.4, bump_scale=30), g); c = ball((.056, .056, .050), (0, 0, .110), mat('van', '#fff2cc', .6, sss=.4, bump=.4, bump_scale=30), g); d = ball(.018, (.01, -.01, .165), mat('chr', '#e0202a', .15, coat=1), g, seg=16); return g, [b, c, d]
def paper(L, w=1.0, h=.72, size=.085): g = empty(); box((w, .012, h), (0, 0, 0), mat('ppw', '#fffaf0', .9), parent=g); return g
def envelope(to='BEAR', s=1.0): g = empty(); g.scale = (s,) * 3; box((.40, .014, .26), (0, 0, 0), mat('env', '#fff4d8', .85), parent=g, bevel=.004); box((.06, .004, .07), (.155, -.010, .080), mat('stmp', '#e0453a', .7), parent=g); text('TO: ' + to, .065, (-.02, -.012, -.02), mat('ink', '#1d2440', .8), parent=g, depth=.002); return g
# ---------- places ----------
def day(top='#2f8fe8', mid='#9fdcf8', low='#fff4dc', e=4.6, col='#ffedc8', rot=(.80, .25, -.5), x=1.0): sky(top, mid, low, .95); sun(rot, e, col, .02); bpy.context.scene.view_settings.exposure = x
def puffy(L): m = cloud_mat(); return [cloud(l, s, m, i) for i, (l, s) in enumerate(L)]
def shore(line=True, late=False, chairs=True):
    day('#4a5ab8', '#ff9a6a', '#ffd9a0', 3.6, '#ffb070', (1.25, .1, .5), .85) if late else day(); sd = mat('snd', '#f2d79a', .95, vary=.10, bump=.9, bump_scale=9); h = lambda x, y: .05 * noise.noise(Vector((x * .9, y * .9, 0))) - .09 * max(0, y - 5.0) - (.0 if abs(x) < 6 else 0); surface(h, [-16 + 32 * i / 70 for i in range(71)], [-5 + 14 * j / 50 for j in range(51)], sd)
    wm = water_mat('#1fb0c8' if not late else '#4a78a8', 1.1, .45, .12, .06, 'sea')[0]; box((500, 300, .1), (0, 156, -.20), wm); fo = mat('foam', '#ffffff', .8, emit=.25); [tube([(-14 + 1.4 * i, 7.1 + d + .25 * math.sin(i * 1.3 + d * 3), -.14) for i in range(21)], .055, fo) for d in (0, .9)]; palm(-2.5, 5.0, 3.5, .7, 1.1, 2); palm(3.0, 5.6, 4.0, -.8, 1.15, 5); palm(-4.2, 6.0, 3.0, -.4, 1, 7); puffy((((-22, 90, 20), 7), ((18, 95, 27), 8), ((2, 110, 15), 6)))
    if line: rd = mat('eqr', '#e8342e', .7); [box((.10, .42, .02), (0, .3 + .72 * i, .045), rd, parent=None, bevel=.008) for i in range(8)]; ps = empty((.05, 5.2, 0)); cyl(.045, 1.7, (0, 0, .85), mat('pst', '#8a6238', .9), parent=ps); box((1.35, .07, .40), (0, -.04, 1.55), mat('sgn', '#fff6e0', .8), parent=ps, bevel=.03); text('EQUATOR', .21, (0, -.085, 1.55), rd, parent=ps, depth=.003)
    return (chair(.66, ('#3f8fd8', '#fff6e0')), chair(.92)) if chairs else None
def duo(t, P, B, C, D, px=-.80, bx=.78, y=3.2):
    C[0].location = (px, y, .03); C[1].location = (bx, y + .05, .03); C[0].rotation_euler.z = .16; C[1].rotation_euler.z = -.14; C[1].scale = (1.08,) * 3; seat(P, px, y, t, .16); seat(B, bx, y + .05, t, -.14, 1); sweat(D[0], P, t, .17, .13, .26, -.02) if D else None; sweat(D[1], B, t, .24, .17, .33, .0) if D else None
def icy(seed=1, sea=True, top='#4f9fe0'):
    sky(top, '#bfe4f8', '#f4fbff', .9); sun((.95, .2, -.6), 3.6, '#fff0dc', .02); bpy.context.scene.view_settings.exposure = .78; R = RR(seed); s = mat('snow', '#f4f9ff', .8, sss=.15, bump=.8, bump_scale=6); surface(lambda x, y: .10 * noise.noise(Vector((x * .5, y * .5, seed))) - (.35 * max(0, y - 7.5) if sea else 0), [-16 + 32 * i / 60 for i in range(61)], [-4 + 13 * j / 44 for j in range(45)], s)
    ic = mat('ice', '#bfe8f8', .25, sss=.3, coat=.5, bump=.6, bump_scale=3); sea and box((500, 300, .1), (0, 157, -.35), water_mat('#1f78a8', .9, .4, .1, .06, 'isea')[0])
    for i in range(9): x = (i - 4) * 9 + R.uniform(-3, 3); h = R.uniform(3, 8); o = cyl(R.uniform(3, 5), h, (x, R.uniform(34, 52), h / 2 - .6), (ic, s)[i % 2], R.uniform(.5, 1.6)); o.rotation_euler = (R.uniform(-.1, .1), R.uniform(-.12, .12), R.uniform(0, 3)); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = .25
    [setattr(box((R.uniform(.3, .7),) * 3, (q * R.uniform(2.2, 4.5), R.uniform(4, 7), .15), ic, parent=None, bevel=.05), 'rotation_euler', (R.uniform(-.3, .3), R.uniform(-.3, .3), R.uniform(0, 3))) for q in (1, -1) for _ in range(4)]; puffy((((-18, 80, 26), 6), ((16, 88, 32), 7)))
def flakes(n=46, seed=2): R = RR(seed); m = mat('flk', '#ffffff', .8, emit=.4); return [(ball(.014, (0, 0, -9), m, seg=8), R.uniform(-1.8, 1.8), R.uniform(.6, 6), R.random()) for _ in range(n)]
def snowing(F, t, v=.35): [setattr(o, 'location', (x + .1 * math.sin(t * 2 + q * 9), y, 3.4 * (1 - (q + t * v) % 1))) for o, x, y, q in F]
# ---------- shots ----------
def s_beach():
    """The impossible double date."""
    C = shore(); P, B = penguin(), bear(); D = (drops(5, 1), drops(6, 2)); sh = shades(P['head'], .060, .178, .145, .056); cam = Cam(32)
    def f(t, T): duo(t, P, B, C, D); arm(P, 0, .5 + .9 * ease((t - .7) / .3), .9 + .2 * math.sin(t * 10), 0); arm(B, 1, lerp(.55, 2.6, ease((t - .9) / .35)), lerp(.32, -.40 - .15 * math.sin(t * 10), ease((t - .9) / .35)), .4); P['head'].rotation_euler.z = .18 * math.sin(t * 2.4); B['head'].rotation_euler.z = .14 * math.sin(t * 2 + 1); wink(B, t, .5, 1.9); cam.put(lerp((.5, -2.0, 1.45), (.04, -1.35, 1.35), ease(t / T)), (.02, 3.3, .88), None, .008, t)
    return f
def s_line():
    """Straight down: one each side of the line."""
    C = shore(); P, B = penguin(), bear(); D = (drops(4, 1), drops(5, 2)); shades(P['head'], .060, .178, .145, .056); cam = Cam(30)
    def f(t, T): duo(t, P, B, C, D); k = ease(t / T); cam.put(lerp((.1, .2, 3.1), (0, .9, 4.6), k), lerp((0, 3.1, .5), (0, 3.2, .2), k), None, .008, t)
    return f
def s_melt():
    C = shore(); P, B = penguin(), bear(); D = (drops(12, 1), drops(14, 2)); pud = [cyl(.42, .006, (x, 2.95, .052), mat('pdl', '#8fd8f8', .03, coat=1)) for x in (-.80, .78)]; fan = empty(); grid(lambda u, v: ((u - .5) * .42 * math.sin(pi * (v * .85 + .12)), .02 * abs(u - .5), .05 + .40 * v), 5, 12, mat('plf0', '#4fa83f', .8), fan); tube([(0, 0, -.12), (0, 0, .1)], .012, mat('plt', '#a87c50', .9), fan); cam = Cam(33)
    def f(t, T):
        duo(t, P, B, C, None); sweat(D[0], P, t, .17, .13, .26, -.06, 1.5); sweat(D[1], B, t, .24, .17, .33, -.05, 1.5); k = ease(t / T); [setattr(o, 'scale', (.25 + .95 * k * (1 + .2 * i), .2 + .6 * k, 1)) for i, o in enumerate(pud)]; w = math.sin(t * 11); arm(B, 0, 1.75, -.15, 1.0); bpy.context.view_layer.update(); fan.location = hnd(B, 0, (0, .05, -.20)); fan.rotation_euler = (.1, .55 * w - .1, .2)
        squint(P, .75 * ease((t - 1.7) / .3)); squint(B, .8 * ease((t - 1.8) / .3)); P['head'].rotation_euler = (-.34 + .10 * ease((t - 1.6) / .4), 0, .35 * ease((t - 1.5) / .5)); B['head'].rotation_euler = (-.36 + .05 * k, 0, -.30 * ease((t - 1.5) / .5)); [arm(P, i, .35, .75 + .25 * math.sin(t * 9 + i), 0) for i in (0, 1)]; cam.put(lerp((.3, -.9, 1.3), (.02, -.55, 1.25), ease(t / T)), (.03, 3.1, .88), None, .006, t)
    return f
def squint(p, k): [setattr(e, 'scale', (1, 1, 1 - .9 * k)) for e in p['eyes']]
def icedesk(y=2.55, z=.42, w=1.0): ic = mat('ice', '#bfe8f8', .25, sss=.3, coat=.5, bump=.6, bump_scale=3); box((w, .50, z), (0, y, z / 2), ic, bevel=.05); return z
def s_write():
    """Author at work, minus twenty."""
    icy(2); P = penguin(scarf='#e0453a'); z = icedesk(2.45, .40); F = flakes(); R = RR(4); [setattr(box((.34, .24, .012), (-.02 + R.uniform(-.03, .03) + q * .36, 2.50, z + .008 + .013 * i), mat('ppw', '#fffaf0', .9)), 'rotation_euler', (0, 0, R.uniform(-.3, .3))) for q, n in ((1, 9), (-1, 5)) for i in range(n)]; pg = box((.34, .26, .012), (0, 2.36, z + .01), mat('ppw', '#fffaf0', .9)); ln = [box((.20, .012, .006), (0, 2.43 - .045 * i, z + .018), mat('inkl2', '#5a6a8a', .9)) for i in range(4)]; fe = empty(); ball((.022, .006, .13), (0, 0, .13), mat('qul', '#ffffff', .8, sheen=.5), fe, seg=20); tube([(0, 0, 0), (0, 0, .2)], .005, mat('qsh', '#e8c27a', .5), fe); ink = cyl(.045, .07, (.22, 2.33, z + .035), mat('inkb', '#1d2a5a', .1, coat=1)); cam = Cam(33)
    def f(t, T):
        snowing(F, t); rest(P, t); put(P, 0, 3.0, .10); w = t * 9; k = (t * .9) % 1; arm(P, 0, 1.05 + .06 * math.sin(w * 2), -.55 + .10 * math.sin(w), 0); arm(P, 1, .9, -.25, 0); q = hnd(P, 0, (0, .02, -.05)); fe.location = (-.08 + .14 * abs((t * 1.1) % 1), 2.43 - .045 * min(3, int(t * 1.1)), z + .02); fe.rotation_euler = (-.35 + .1 * math.sin(w), -.35 + .2 * math.sin(w), 0); [setattr(o, 'scale', (max(.001, min(1, t * 1.1 - i)), 1, 1)) for i, o in enumerate(ln)]; P['head'].rotation_euler = (-.28 + .55 * ease((t - 1.8) / .3), 0, .10 * math.sin(w * .5)); wink(P, t, .7, 2.2); cam.put(lerp((.25, .0, 1.35), (.02, .45, 1.15), ease(t / T)), (0, 2.8, .60), None, .006, t)
    return f
def s_letter():
    """The big question."""
    icy(3, True); F = flakes(); g = empty((0, 2.0, 1.0)); box((1.02, .012, 1.02), (0, 0, 0), mat('ppw', '#fffaf0', .9), parent=g); ik = mat('ink', '#1d2440', .8); [box((.90, .003, .005), (0, -.008, .36 - .13 * i), mat('rul', '#a8cfe8', .9), parent=g) for i in range(7)]; L = [text('DEAR BEAR,', .105, (-.42, -.012, .30), ik, parent=g, depth=.002, align='LEFT'), text('ARE YOU REAL?', .105, (-.42, -.012, .10), ik, parent=g, depth=.002, align='LEFT'), text('LOVE, GUNTHER', .082, (-.42, -.012, -.15), ik, parent=g, depth=.002, align='LEFT')]
    pg = empty((.30, -.012, -.30), g); [ball(r, l, mat(n, c, .9), pg, seg=24) for r, l, n, c in (((.085, .004, .115), (0, 0, 0), 'ik2', '#1d2440'), ((.060, .005, .090), (0, -.003, -.012), 'ppw2', '#fffdf6'), ((.065, .004, .060), (0, -.001, .135), 'ik2', '#1d2440'), ((.016, .005, .010), (0, -.008, .125), 'orr', '#f58a2a'), ((.011, .005, .014), (.024, -.006, .148), 'ppw2', '#fffdf6'), ((.011, .005, .014), (-.024, -.006, .148), 'ppw2', '#fffdf6'))]; f_ = mat('pbf', '#f7f0e2', .95, sheen=.8, bump=1.2, bump_scale=34, vary=.05); dk = mat('pbd', '#2a2730', .3, coat=.6); PW = []
    for q in (1, -1): e = empty((q * .56, .03, -.22), g); tube([(q * .12, .0, -1.1), (q * .10, .0, -.5), (0, .0, 0)], .15, f_, e, [1.2, 1.1, 1]); ball((.15, .12, .15), (0, 0, .04), f_, e); ball((.055, .05, .085), (-q * .09, -.07, .06), f_, e, (0, -q * .5, 0)); ball((.014, .02, .03), (-q * .125, -.10, .115), dk, e, (0, -q * .5, 0), 10)
    cam = Cam(33)
    def f(t, T): snowing(F, t); g.rotation_euler = (-.05 + .02 * math.sin(t * 3), .03 * math.sin(t * 2.2), .04 * math.sin(t * 1.7)); g.location.z = lerp(.5, 1.0, ease(t / .3)); [setattr(o, 'hide_render', t < a) for o, a in zip(L, (0, .0, .0))]; s = 1 + .12 * bl(t - 2.0, .25); pg.scale = (s, 1, s); cam.put(lerp((.10, -.25, 1.15), (.0, .05, 1.03), ease(t / T)), (0, 2, .93), None, .006, t)
    return f
def s_fair():
    """Just checking. Yes. Real."""
    icy(4); B = bear(hat='#4fa8a0'); F = flakes(); e = envelope('BEAR', 1.0); cam = Cam(33)
    def f(t, T): snowing(F, t); rest(B, t); put(B, 0, 3.0, .05); k = ease((t - .55) / .25); d = ease((t - 1.9) / .25); pk = max(bl(t - .95, .16), bl(t - 1.35, .16)); arm(B, 0, lerp(1.35, 1.10, 0), -.05, 1.0); arm(B, 1, lerp(.4, .55 + .15 * pk, k) * (1 - .3 * d), lerp(.16, -.50, k) * (1 - d), lerp(.25, 1.55, k) * (1 - .6 * d)); B['body'].scale = (1 + .05 * pk, 1 - .05 * pk, 1); B['head'].rotation_euler = (lerp(-.22, -.30, k) * (1 - d) + .12 * math.sin((t - 1.9) * 9) * d, 0, lerp(.25, -.05, k)); brow(B, 0, .018 * d); wink(B, t, .4, 1.7, 2.5); e.location = hnd(B, 0, (.0, .09, -.20)) + Vector((-.02, -.03, .06)); e.rotation_euler = (-.25, .12, .1); cam.put(lerp((.3, -.7, 1.35), (.02, -.35, 1.3), ease(t / T)), (0, 3, .98), None, .006, t)
    return f
def s_north():
    icy(6); B = bear(hat='#4fa8a0'); F = flakes(60); g = empty((.95, 4.1, 0)); cyl(.045, 1.9, (0, 0, .95), mat('pst', '#d8342e', .6), parent=g); [_torus(.05, .02, (0, 0, .25 + .35 * i), mat('wht', '#ffffff', .6), g) for i in range(5)]; box((1.05, .07, .38), (0, -.05, 1.75), mat('sgn', '#fff6e0', .8), parent=g, bevel=.03); text('ARCTIC', .20, (0, -.09, 1.75), mat('ink', '#1d2440', .8), parent=g, depth=.003); cam = Cam(31)
    def f(t, T): snowing(F, t, .5); z = step(B, t, 2.4, .45); put(B, -.45, 3.6 - .45 * t, .05 + z, .1); arm(B, 1, 2.6, -.35 - .2 * math.sin(t * 12), .3); cam.put(lerp((-.3, -1.5, .95), (-.1, -1.2, 1.05), ease(t / T)), (.1, 3.5, 1.0), None, .008, t)
    return f
def s_south():
    """One of these penguins writes letters."""
    icy(8); F = flakes(40); P = penguin(scarf='#e0453a'); base = penguin(None); O = []; L = [(-.75, 3.5), (.80, 3.4), (-.30, 4.3), (.45, 4.4), (-1.35, 4.6), (1.35, 4.5), (-.85, 5.4), (.95, 5.6), (.05, 5.5), (-1.9, 6.0), (1.9, 6.1)]
    def cp(o, par=None): n = o.copy(); bpy.context.collection.objects.link(n); n.parent = par; [cp(c, n) for c in o.children]; return n
    O = [(cp(base['root']), x, y) for x, y in L]; base['root'].location = (0, -40, 0); g = empty((-1.05, 6.6, 0)); cyl(.045, 2.3, (0, 0, 1.15), mat('pst', '#3f7fd0', .6), parent=g); box((1.7, .07, .40), (0, -.05, 2.1), mat('sgn', '#fff6e0', .8), parent=g, bevel=.03); text('ANTARCTICA', .205, (0, -.09, 2.1), mat('ink', '#1d2440', .8), parent=g, depth=.003); cam = Cam(31)
    def f(t, T):
        snowing(F, t, .5); rest(P, t); hop = abs(math.sin(t * 6)); put(P, 0, 2.75, .06 + .09 * hop); arm(P, 0, .2, 1.9 + .35 * math.sin(t * 13), 0); arm(P, 1, .2, .5, 0); P['head'].rotation_euler.z = .1 * math.sin(t * 4); wink(P, t, .6, 1.5)
        for i, (o, x, y) in enumerate(O): o.location = (x, y, .05); o.rotation_euler = (0, .05 * math.sin(t * 3 + i), pi + (.5 * (1 if x > 0 else -1) * ease((t - .5 - .05 * i) / .25)))
        cam.put(lerp((.3, -.6, 1.25), (.02, -1.1, 1.4), ease(t / T)), lerp((0, 2.8, .55), (0, 3.6, .78), ease(t / T)), None, .008, t)
    return f
def world(z=1.35, r=.66):
    sky('#123a7a', '#2f74c0', '#7fc0ec', .9, 0); sun((.75, .25, -.5), 4.2, '#fff0d8', .02); bpy.context.scene.view_settings.exposure = .85; e = earth(r); e.location = (0, 4, z); e.rotation_euler = (0, 0, facing(-30)); puffy((((-3.0, 9, 3.2), .55), ((3.1, 10, 1.9), .6), ((-3.2, 9.5, -.2), .6), ((2.9, 9, 4.4), .5))); B, P = bear(hat='#4fa8a0'), penguin(scarf='#e0453a'); return e, B, P
def poles(t, B, P, z=1.35, r=.66):
    rest(B, t); rest(P, t); B['root'].matrix_world = Matrix.Translation((0, 4, z + r * .99)) @ Matrix.Rotation(pi, 4, 'Z') @ Matrix.Scale(.50, 4); P['root'].matrix_world = Matrix.Translation((0, 4, z - r * .99)) @ Matrix.Rotation(pi, 4, 'Y') @ Matrix.Rotation(pi, 4, 'Z') @ Matrix.Scale(.74, 4)
def s_globe():
    """Long distance friendship, drawn to scale. Almost."""
    e, B, P = world(); r = .66; m = mat('dsh', '#ff4a3a', .5, emit=.6); N = 30; D = [ball(.017, (-r * 1.03 * math.cos(a) * .55, 4 - r * 1.03 * math.cos(a) * .835, 1.35 + r * 1.03 * math.sin(a)), m, seg=12) for a in (pi / 2 - .12 - (pi - .24) * i / (N - 1) for i in range(N))]; cam = Cam(33)
    def f(t, T):
        e.rotation_euler.z = facing(-30) - .10 * t; poles(t, B, P); up = ease((t - .1) / .3); arm(B, 1, 2.6 * up, -.35 - .2 * math.sin(t * 10), .3); arm(P, 0, .2, .4 + 1.5 * up + .3 * math.sin(t * 11), 0); k = (t - 1.2) / 2.2; [setattr(o, 'scale', (max(.001, ease((k * N - i) / 2)) * (1 + .6 * bl(t - 3.5 - i * .02, .2)),) * 3) for i, o in enumerate(D)]; B['head'].rotation_euler.x = -.30 * ease((t - .9) / .3); P['head'].rotation_euler.x = -.2 * ease((t - .9) / .3); wink(B, t, .8, 2.6); wink(P, t, 1.1, 3.1); cam.put(lerp((.3, -.35, 1.5), (.0, -.85, 1.38), ease(t / T)), (0, 4, 1.38), None, .006, t)
    return f
def s_agree():
    """Fair is fair: right in the middle."""
    e, B, P = world(); r = .66; rg = _torus(r * 1.012, .010, (0, 4, 1.35), mat('eqt', '#ffd23f', .5, emit=.5)); pn = empty(); cyl(.016, .20, (0, -.10, 0), mat('ndl', '#e8eef4', .2, .8), .004, pn, (pi / 2, 0, 0)); ball(.065, (0, -.24, 0), mat('pin', '#ff2f2a', .2, coat=1, emit=.2), pn, seg=28); fl = empty((0, 2.9, 1.64)); box((.66, .02, .20), (0, 0, 0), mat('sgn', '#fff6e0', .8), parent=fl, bevel=.02); text('MEET HERE', .095, (0, -.014, 0), mat('redt', '#d8322a', .6), parent=fl, depth=.002); cam = Cam(33)
    def f(t, T): k = ease(t / .45) ** 2; pn.location = (.02, lerp(1.2, 4 - r * 1.0, k), lerp(2.0, 1.36, k)); hit = max(0, t - .45); s = 1 + .03 * math.exp(-hit * 7) * math.sin(hit * 34) * (hit > 0); e.scale = (s,) * 3; rg.scale = (ease((t - .5) / .25) * .3 + .7,) * 3; rg.hide_render = t < .5; q = ease((t - .7) / .2); fl.scale = (max(.001, q * (1 + .15 * bl(t - .95, .12))),) * 3; poles(t, B, P); u = ease((t - .5) / .2); hp = abs(math.sin((t - .5) * 8)) * .06 * (t > .5); B['root'].matrix_world = Matrix.Translation((0, 0, hp)) @ B['root'].matrix_world; P['root'].matrix_world = Matrix.Translation((0, 0, -hp)) @ P['root'].matrix_world; [arm(B, i, 2.7 * u, -.4, .2) for i in (0, 1)]; [arm(P, i, .2, .3 + 1.7 * u + .3 * math.sin(t * 14), 0) for i in (0, 1)]; cam.put(lerp((.2, -.6, 1.45), (0, -.35, 1.38), ease(t / T)), (0, 4, 1.38), None, .008, t)
    return f
def hold(c, p, i, v=(0, .02, -.24), rot=(0, 0, 0)): c.location = hnd(p, i, v); c.rotation_euler = rot
def s_walk():
    icy(5, False); B = bear(hat='#4fa8a0'); F = flakes(70); c = case(s=1.15); tr = mat('trk', '#cfe0f0', .9); [ball((.10, .14, .02), (-2.6 + .36 * i, 3.1 + .12 * (i % 2), .03), tr, seg=14) for i in range(14)]; cam = Cam(31)
    def f(t, T): snowing(F, t, .6); z = step(B, t, 2.2, .55); x = -.55 + .62 * t; put(B, x, 3.1, .04 + z, 1.15); hold(c, B, 0, (0, .0, -.24), (.15 * math.sin(t * 7), 0, 1.15 + pi / 2 * 0)); B['head'].rotation_euler.z = -.45; wink(B, t, .7); cam.put((.1 + .25 * t, -1.35, 1.05), (x * .75 + .05, 3.1, .88), None, .010, t)
    return f
def s_swim():
    """Snorkel: unnecessary, but stylish."""
    sky('#3fc0e8', '#1f86c0', '#0f5a90', .9); sun((.3, .1, 0), 3.0, '#d8f8ff', .05); bpy.context.scene.view_settings.exposure = .55; P = penguin('#3f7fd0', 1.25, snork=True); c = case('#c8452f', .62); R = RR(3); bm = pane(.72, (.9, 1, 1, 1)); BU = [(ball(1, (0, 0, -9), mat('bub', '#dff8ff', .1, coat=1, emit=.35), seg=12), R.random(), R.uniform(.015, .04), R.uniform(-.1, .1)) for _ in range(26)]; surface(lambda x, y: -1.0 + .15 * noise.noise(Vector((x, y, 2))), [-9 + .6 * i for i in range(31)], [1 + .6 * j for j in range(24)], mat('sbed', '#4a9ab8', .95, bump=.8)); CO = ('#ff7a5a', '#ffb52e', '#e86aa0')
    [tube([(x, y, -1.05), (x + R.uniform(-.1, .1), y, -.6), (x + R.uniform(-.25, .25), y, -.6 + h)], .07, mat('cor%d' % (i % 3), CO[i % 3], .9, bump=1), None, [1.2, 1, .7]) for i, (x, y, h) in enumerate((R.uniform(-4, 4), R.uniform(4, 9), R.uniform(.1, .6)) for _ in range(26))]; FI = []
    for i in range(14): g = empty(); m = mat('fsh%d' % (i % 3), ('#ffc83a', '#ff8a4a', '#7fe0e8')[i % 3], .4, coat=.4); ball((.13, .03, .065), (0, 0, 0), m, g, seg=18); o = cyl(.06, .10, (-.15, 0, 0), m, .01, g, (0, pi / 2, 0)); o.scale = (1, .25, 1); ball(.012, (.08, -.028, .015), mat('pupil', '#15121a', .1), g, seg=8); FI.append((g, R.uniform(-2.5, 2.5), R.uniform(3.6, 7), R.uniform(-.3, 2.4)))
    cam = Cam(31)
    def f(t, T):
        x = -.75 + .75 * t; rest(P); M = Matrix.Translation((x, 3, .85 + .06 * math.sin(t * 5))) @ Matrix.Rotation(-pi / 2, 4, 'Z') @ Matrix.Rotation(-1.30 + .06 * math.sin(t * 9), 4, 'X') @ Matrix.Rotation(-.75, 4, 'Z') @ Matrix.Translation((0, 0, -.5)) @ Matrix.Scale(1.25, 4); P['root'].matrix_world = M; P['head'].rotation_euler = (.70, 0, -.25); w = math.sin(t * 13); [arm(P, i, -.2, .75 + .6 * w, 0) for i in (0, 1)]; [setattr(q, 'rotation_euler', (-1.2 + .5 * math.sin(t * 18 + i * pi), 0, 0)) for i, q in enumerate(P['feet'])]; bpy.context.view_layer.update(); c.location = M @ Vector((0, -.0, -.16)); c.rotation_euler = (.2 * math.sin(t * 6), .5, 0)
        for o, q, s, dy in BU: u = (q + t * .8) % 1; o.location = (x + .35 - 1.2 * u - .4 * q, 2.95 + dy, 1.15 + 1.2 * u); o.scale = (s * min(1, u * 5),) * 3
        for i, (g, a, y, z) in enumerate(FI): g.location = (a + .35 * t, y, z + .03 * math.sin(t * 4 + i)); g.rotation_euler.z = .2 * math.sin(t * 12 + i)
        wink(P, t, .8); cam.put((.15 + .2 * t, -.6, .85), (x * .8 + .12, 3, .82), None, .012, t)
    return f
def desert():
    day('#3f96e0', '#bfe0f0', '#ffe2a8', 5.0, '#ffe2a0', (.55, .2, -.4), .9); surface(lambda x, y: .9 * max(0, noise.noise(Vector((x * .16, y * .16, 4)))) * min(1, max(0, y - 4.5) * .3) * 2, [-24 + .8 * i for i in range(61)], [-4 + .8 * j for j in range(60)], mat('dune', '#eebb6a', .95, vary=.06, bump=.5, bump_scale=5)); g = mat('cac', '#4f9a4a', .8, bump=.8, bump_scale=30)
    for x, y, s in ((-1.5, 5.2, 1), (2.1, 6.4, 1.3), (-3.3, 8.5, 1.4)): [(tube(p, .13 * s, g)) for p in ([(x, y, -.1), (x, y, .8 * s), (x, y, 1.5 * s)], [(x, y, .6 * s), (x + .4 * s, y, .65 * s), (x + .42 * s, y, 1.1 * s)], [(x, y, .8 * s), (x - .35 * s, y, .85 * s), (x - .37 * s, y, 1.2 * s)])]; [ball(.13 * s, l, g, seg=18) for l in ((x, y, 1.5 * s), (x + .42 * s, y, 1.1 * s), (x - .37 * s, y, 1.2 * s))]
    ball(3.2, (-9, 60, 27), mat('sunb', '#fff0a0', .5, emit=3)); return None
def s_hot():
    desert(); B = bear(None); D = drops(16, 5); c = case(s=1.15); um = empty((0, 0, .36), B['head']); [grid(lambda u, v, i=i: (.50 * v * math.cos((i + u) * pi / 4), .50 * v * math.sin((i + u) * pi / 4), .32 - .22 * v * v), 5, 6, mat('um%d' % (i % 2), ('#ff5a4a', '#fff6e0')[i % 2], .8), um) for i in range(8)]; tube([(0, 0, -.02), (0, 0, .36)], .012, mat('ump', '#f0b429', .3, .8), um); cam = Cam(31)
    def f(t, T): z = step(B, t, 1.7, .4); put(B, -.15 + .30 * t, 3.3, .02 + z, .55); hold(c, B, 0, (0, .0, -.24), (0, 0, .5)); B['head'].rotation_euler = (-.20, .08 * math.sin(t * 5), -.25); squint(B, .35); sweat(D, B, t, .24, .17, .33, -.15, 1.7); cam.put((.15, -1.35, 1.0), (.0, 3.3, .98), None, .010, t)
    return f
def s_ridic():
    """He brought the kitchen."""
    desert(); B = bear(None); D = drops(6, 5); g = empty((0, -.56, .84), B['body']); g.scale = (1.25, 1, 1.15); w = mat('frg', '#f4f8fa', .25, coat=.6); box((.66, .05, 1.15), (0, -.16, .1), w, parent=g, bevel=.03); [box((.05, .40, 1.15), (q * .31, .0, .1), w, parent=g, bevel=.02) for q in (1, -1)]; [box((.66, .40, .05), (0, 0, .1 + q * .55), w, parent=g, bevel=.02) for q in (1, -1)]; cam = Cam(31); st = mat('strp', '#8a4a2a', .7); [tube([(q * .17, -.30, .95), (q * .20, .02, 1.08), (q * .20, .25, .88), (q * .24, .14, .60), (q * .24, -.3, .5)], .022, st, B['body']) for q in (1, -1)]; fan = empty((0, .46, .58), B['head']); tube([(0, -.50, -.20), (0, -.1, -.08), (0, 0, -.02)], .012, st, fan); bl_ = empty((0, .02, 0), fan); [ball((.085, .006, .030), (.085 * math.cos(a), 0, .085 * math.sin(a)), mat('fbl', '#4fc0d8', .4), bl_, (0, -a, 0), 16) for a in (0, 2.09, 4.19)]; _torus(.185, .010, (0, .02, 0), mat('fcg', '#e8eef4', .3, .7), fan, (pi / 2, 0, 0)); dr = empty((.34, .18, .1), g); box((.66, .05, 1.15), (.33, 0, 0), w, parent=dr, bevel=.03); text('SNACKS', .11, (.33, .030, .25), mat('redt', '#d8322a', .6), (pi / 2, 0, pi), dr, .003); [ball(.06, (.15 + .16 * i, .045, -.1 - .12 * (i % 2)), mat('mg%d' % i, c, .4), dr, seg=14) for i, c in enumerate(('#ffc83a', '#4fa8e8', '#ff6a8a'))]
    fm = mat('mst', '#ffffff', 1, sss=.3, emit=.3); S = [(ball(1, (0, 0, -9), fm, seg=12), i / 9) for i in range(9)]
    def f(t, T):
        z = step(B, t, 1.7, .35); put(B, -.28 + .28 * t, 3.4, .02 + z, .30); B['body'].rotation_euler.x = -.10; B['head'].rotation_euler = (.0, 0, -.25); bl_.rotation_euler.y = t * 33; dr.rotation_euler.z = -.35 - .15 * math.sin(t * 6); sweat(D, B, t, .24, .17, .33, -.1, 1.3); wink(B, t, .5); bpy.context.view_layer.update(); M = g.matrix_world
        for o, q in S: u = (q + t * .7) % 1; o.location = M @ Vector((.45 + .35 * u, .15 * math.sin(q * 20), .5 - 1.0 * u + .3 * q)); o.scale = (.09 * math.sin(pi * u),) * 3
        cam.put((.25, -1.75, 1.1), (.05, 3.4, 1.05), None, .010, t)
    return f
def s_there():
    """Out of the surf, right on time."""
    shore(True, False, False); P, B = penguin(snork=True), bear(None); c, d = case(s=1.15), case('#c8452f', .7); R = RR(2); S = [(ball(R.uniform(.02, .05), (0, 0, -9), mat('spl', '#dff6ff', .1, coat=1, emit=.3), seg=10), R.uniform(-1, 1), R.uniform(1.2, 2.6), R.uniform(-.5, .5)) for _ in range(26)]; cam = Cam(31)
    def f(t, T):
        z = step(P, t, 3.4); k = min(1, t / T); put(P, lerp(-.60, -.42, k), lerp(6.3, 4.1, k), lerp(-.35, .03, min(1, k * 1.8)) + z, -.1); hold(d, P, 1, (0, 0, .0), (0, 0, 0)); d.location.z = max(d.location.z, .32); rest(B, t); hop = abs(math.sin((t - .5) * 8)) * .10 * (t > .5); put(B, .62, 3.1, .03 + hop, -pi + .55 - .0); up = ease((t - .45) / .15); [arm(B, i, 2.6 * up, -.35, .25) for i in (0, 1)]; c.location = (1.05, 2.7, lerp(.50, .42, ease(t / .3))); c.rotation_euler = (0, 0, .3)
        for o, x, v, y in S: u = t; o.location = (-.6 + x * .8 * u, 6.0 + y * u, -.1 + v * u - 3.6 * u * u)
        cam.put(lerp((.2, -1.3, 1.5), (.0, -.8, 1.4), ease(t / T)), lerp((0, 4.5, .55), (-.02, 3.8, .72), ease(t / T)), None, .010, t)
    return f
def s_hug():
    shore(True, False, False); P, B = penguin(), bear(None); c, d = case(s=1.15), case('#c8452f', .7); c.location = (1.05, 3.5, .42); d.location = (-.95, 3.3, .28); cam = Cam(33)
    def f(t, T): rest(B, t); rest(P, t); k = ease(t / .22); sq = .06 * math.exp(-max(0, t - .22) * 6) * math.sin(max(0, t - .22) * 26); sw = .09 * math.sin(t * 7); put(B, .20, 3.1, .03, -.50); B['body'].rotation_euler = (-.08, sw, 0); put(P, lerp(-.9, -.17, k), 2.93, .03 + .42 * k, 1.15); P['body'].rotation_euler = (-.10, sw, 0); P['body'].scale = (1 + sq, 1 + sq, 1 - sq); [arm(P, i, 1.35, .15, 0) for i in (0, 1)]; arm(B, 0, 1.25, .30, .8); arm(B, 1, 1.15, -.40, .9); squint(B, k); squint(P, k); B['head'].rotation_euler = (-.05, 0, -.25); P['head'].rotation_euler = (.1, 0, -.55); [setattr(l, 'rotation_euler', (.5 * math.sin(t * 16 + i * pi), 0, 0)) for i, l in enumerate(P['feet'])]; cam.put(lerp((.2, -.7, 1.2), (.02, -.3, 1.15), ease(t / T)), (0, 3, .90), None, .008, t)
    return f
def s_cone():
    C = shore(); P, B = penguin(), bear(None); D = (drops(6, 1), drops(8, 2)); g, S = scoop(1.45); cam = Cam(33)
    def f(t, T): duo(t, P, B, C, D, -.50, .58); k = ease(t / .3); arm(B, 0, 1.35, .35, .55); bpy.context.view_layer.update(); g.location = Vector((-.10, 2.45, 1.02)); arm(B, 0, 1.32, .62, .25); l = abs(math.sin(t * 5)); P['head'].rotation_euler = (-.30, 0, .80); P['body'].rotation_euler.x = .38 - .10 * l; P['jaw'].rotation_euler.x = -.35 * l; B['head'].rotation_euler = (-.38, 0, -.45); g.location = hnd(B, 0, (0, .08, -.20)) + Vector((-.02, -.04, .14)); g.rotation_euler = (0, -.12, 0); [arm(P, i, .5, .5, 0) for i in (0, 1)]; wink(B, t, .6, 1.5); wink(P, t, .9); cam.put(lerp((.15, -.45, 1.35), (.0, -.10, 1.3), ease(t / T)), (.02, 3.05, .93), None, .006, t)
    return f
def s_nine():
    """Plop."""
    C = shore(); P, B = penguin(), bear(None); D = (drops(6, 1), drops(8, 2)); g, S = scoop(1.45); pd = ball((.16, .13, .012), (0, 0, -9), mat('str', '#ff9ab8', .3, sss=.4, coat=.6)); dr = [(ball((.012, .012, .02), (0, 0, -9), mat('str', '#ff9ab8', .3), seg=10), i / 7) for i in range(7)]; cam = Cam(34)
    def f(t, T):
        duo(t, P, B, C, D, -.50, .58); arm(B, 0, 1.32, .62, .25); g.location = hnd(B, 0, (0, .08, -.20)) + Vector((-.02, -.04, .14)); g.rotation_euler = (0, -.12, 0); m = ease(t / 1.05); fl = max(0, t - 1.0); z = -4.2 * fl * fl
        for i, o in enumerate(S): b = ((0, 0, .035), (0, 0, .110), (.01, -.01, .165))[i]; r = ((.072, .072, .062), (.056, .056, .050), (.018,) * 3)[i]; sz = (1 + .35 * m, 1 + .35 * m, 1 - .55 * m) if i < 2 else (1, 1, 1); o.location = (b[0] - .05 * m * i, b[1] - .05 * m, b[2] * (1 - .45 * m) + z); o.scale = tuple(sz); o.hide_render = z < -.62
        pd.location = (g.location.x - .04, g.location.y - .06, .075) if z < -.55 else (0, 0, -9); q = ease((t - 1.35) / .15); pd.scale = (.3 + .9 * q, .3 + .9 * q, 1)
        for o, p in dr: u = (p + t * 1.6) % 1; o.location = g.location + Vector((.07 * math.sin(p * 30), -.08, .0 - .6 * u * u)) if t < 1.1 else Vector((0, 0, -9))
        dn = ease((t - 1.12) / .15); up = ease((t - 1.6) / .12); P['head'].rotation_euler = (-.30 - .35 * dn * (1 - up), 0, .80 - .5 * up); B['head'].rotation_euler = (-.38 - .30 * dn * (1 - up), 0, -.45 + .2 * up); [arm(P, i, .5, .5, 0) for i in (0, 1)]; brow(B, 0, .02 * dn); brow(P, 0, .015 * dn); wink(B, t, 1.75); wink(P, t, 1.8); cam.put(lerp((.0, .0, 1.3), (.0, -.35, 1.3), ease(t / T)), (.02, 3.05, .85), None, .006, t)
    return f
def s_eat():
    C = shore(); P, B = penguin(), bear(None); D = (drops(6, 1), drops(8, 2)); cam = Cam(36)
    def f(t, T): duo(t, P, B, C, D, -.58, .62); P['head'].rotation_euler = (-.28 + .05 * math.sin(t * 8), 0, .70); say(P, t, .55) if t < 1.5 else setattr(P['jaw'].rotation_euler, 'x', 0); arm(P, 0, .9 + .25 * math.sin(t * 6), .9, 0); brow(P, 0, .014 * abs(math.sin(t * 3))); B['head'].rotation_euler = (-.38, 0, lerp(-.1, -.55, ease((t - .4) / .3))); wink(B, t, .5, 1.6); wink(P, t, 1.0); cam.put(lerp((.15, -.35, 1.3), (-.15, .15, 1.25), ease(t / T)), lerp((.02, 3.1, .93), (-.18, 3.1, .92), ease(t / T)), None, .006, t)
    return f
def s_seals():
    """Honest to a fault."""
    C = shore(); P, B = penguin(), bear(None); D = (drops(5, 1), drops(8, 2)); w = mat('tth', '#ffffff', .2, coat=1); mth = empty((0, .285, .045), B['head']); ball((.070, .030, .030), (0, -.012, 0), mat('mthd', '#5a1f28', .6), mth, seg=24); [cyl(.008, .024, (k * .022, .014 - abs(k) * .004, .017), w, .002, mth, (pi, 0, 0)) for k in (-2, -1, 1, 2)]; [cyl(.007, .018, (k * .024, .014 - abs(k) * .004, -.018), w, .002, mth) for k in (-1, 0, 1)]; cam = Cam(36)
    def f(t, T): duo(t, P, B, C, D, -.58, .62); k = ease((t - .05) / .15); B['head'].rotation_euler = (-.36 + .05 * math.sin(t * 7), .06 * math.sin(t * 4), -.25); mth.scale = (1, 1, max(.05, k * (.75 + .25 * math.sin(t * 14)))); arm(B, 0, .8, .1, .9); arm(B, 1, 1.5, -.2 - .1 * math.sin(t * 8), 1.2); squint(B, .5 * ease((t - .8) / .2)); P['head'].rotation_euler = (-.3, 0, .7); cam.put(lerp((.55, .35, 1.3), (.58, .75, 1.27), ease(t / T)), (.60, 3.1, 1.16), None, .005, t)
    return f
def s_mostly():
    C = shore(); P, B = penguin(), bear(None); D = (drops(12, 1), drops(4, 2)); cam = Cam(36)
    def f(t, T): duo(t, P, B, C, None, -.58, .62); sweat(D[0], P, t, .17, .13, .26, -.02, 1.7); k = ease((t - .05) / .12); s = 1 + .30 * k; [setattr(e, 'scale', (s, 1, s)) for e in P['eyes']]; P['head'].rotation_euler = (-.30, 0, lerp(.70, .0, ease((t - .30) / .14))); brow(P, 0, .03 * k); P['jaw'].rotation_euler.x = -.45 * bl(t - .22, .2) - .15 * k; [arm(P, i, .3, .15, 0) for i in (0, 1)]; cam.put(lerp((-.50, .75, 1.15), (-.55, 1.35, 1.10), ease(t / .5)), (-.57, 3.1, .98), None, .004, t)
    return f
def s_chair():
    """Scoot. Scoot. Scoot."""
    C = shore(); P, B = penguin(), bear(None); D = (drops(8, 1), drops(4, 2)); mk = mat('trks', '#d9b878', .95); TR = [box((.9, .03, .02), (-.95, y, .052), mk) for y in (2.78, 3.72)]; cam = Cam(31)
    def f(t, T): k = sum(ease((t - .12 - .36 * i) / .18) for i in range(4)) / 4; x = -.58 - .62 * k; duo(t, P, B, C, D, x, .62); h = abs(math.sin((t - .12) / .36 * pi)) * .05 * (t < 1.5); C[0].location.z += h; P['root'].location.z += h; P['head'].rotation_euler = (-.3, 0, .55 if (t % .9) > .45 else .0); [arm(P, i, .3, .15, 0) for i in (0, 1)]; [setattr(e, 'scale', (1.2, 1, 1.2)) for e in P['eyes']]; B['head'].rotation_euler = (-.36, 0, lerp(-.15, -.55, ease((t - .8) / .2))); wink(B, t, 1.2); [(setattr(o.location, 'x', lerp(-.58, x, .5) ), setattr(o, 'scale', (max(.01, .62 * k / .9), 1, 1))) for o in TR]; cam.put(lerp((.1, -1.5, 1.4), (-.15, -1.7, 1.4), ease(t / T)), (-.12, 3.2, .82), None, .006, t)
    return f
def s_next():
    """See you in 365 sleeps."""
    shore(True, True, False); P, B = penguin(), bear(None); c, d = case(s=1.15), case('#c8452f', .7); area((0, -2, 3), (0, 3.5, .9), 2.5, 130, '#ffe2c8'); cam = Cam(31)
    def f(t, T): rest(P, t); rest(B, t); put(P, -.62 , 3.3, .03 + .05 * abs(math.sin(t * 8)), .45); put(B, .58, 3.4, .03, -.40); arm(P, 0, .2, 1.95 + .35 * math.sin(t * 12), 0); arm(P, 1, .15, .25, 0); arm(B, 1, 2.6, -.35 - .2 * math.sin(t * 10), .3); arm(B, 0, .15, .15, .2); d.location = (-.98, 3.2, .30); c.location = (1.08, 3.3, .43); P['head'].rotation_euler.z = .15 * math.sin(t * 3); wink(P, t, .6); wink(B, t, .8); cam.put(lerp((.15, -1.0, 1.15), (.0, -1.5, 1.25), ease(t / T)), (0, 3.4, .84), None, .007, t)
    return f
def s_cta():
    """Delivery in eight to ten months."""
    icy(2); P = penguin(scarf='#e0453a'); F = flakes(); mb = empty((.50, 3.05, .05)); r = mat('mbr', '#e0322a', .4, coat=.5); dk = mat('slt', '#3a1414', .7); cyl(.20, .66, (0, 0, .33), r, parent=mb); ball((.20, .20, .11), (0, 0, .66), r, mb); cyl(.215, .05, (0, 0, .03), dk, parent=mb); box((.26, .03, .035), (0, -.195, .56), dk, parent=mb, bevel=.01); text('MAIL', .10, (0, -.204, .40), mat('wht', '#ffffff', .6), parent=mb, depth=.003); ball((.21, .20, .05), (0, 0, .76), mat('snow', '#f4f9ff', .8, sss=.15, bump=.8, bump_scale=6), mb); e = envelope('BEAR', .85); cam = Cam(33)
    def f(t, T): snowing(F, t); rest(P, t); k = ease((t - .75) / .35); w = ease((t - 1.3) / .2); hp = .05 * abs(math.sin(t * 7)) * (t > 1.3); put(P, -.28, 2.95, .07 + hp, lerp(.0, .45, k) * (1 - w)); s = 1 + .06 * math.exp(-max(0, t - 1.1) * 7) * math.sin(max(0, t - 1.1) * 30); mb.scale = (s, s, 2 - s); arm(P, 1, lerp(1.25, 1.1, k) * (1 - w) + .2 * w, lerp(-.15, .35, k) * (1 - w) + .25 * w, 0); arm(P, 0, .2, lerp(.3, 1.95 + .35 * math.sin(t * 12), w), 0); P['head'].rotation_euler = (-.10 * (1 - w), 0, lerp(0, .35, k) * (1 - w) + .1 * math.sin(t * 3) * w); wink(P, t, .5, 1.6, 2.7); e.location = lerp(tuple(Vector((-.16, 2.50, .47))), (.50, 2.82, .61), k); e.rotation_euler = (lerp(-.1, -1.35, k), 0, lerp(0, .0, k)); e.scale = (.85 * lerp(1, .62, k),) * 3; e.location.y += .30 * ease((t - 1.05) / .15); e.hide_render = t > 1.2; cam.put(lerp((.2, -.25, 1.15), (.06, .05, 1.0), ease(t / T)), (.08, 3, .58), None, .006, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
