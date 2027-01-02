"""Episode: A Dog Sniffed a Hole. It Hid a 17,000-Year-Old Secret.  Usage: python lascaux.py SHOT OUT_DIR [first] [last] [step] [--draft]
The animals are our own drawings in the cave style, not copies of the real paintings. Everybody faces +Y at rest and is turned to the camera at -Y."""
import sys, os, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from octopus import pt
from pizza import text
from beards import hnd, cam_face
from vampire import grid
from kit2 import surface
from beaver import puffy
FPS = 24
SHOTS = {'bull': 2.95, 'big': 1.8, 'look': 1.75, 'credit': 1.0, 'france': 1.8, 'marcel': 2.0, 'sniff': 2.9, 'hole': 2.75, 'legend': 2.8, 'friends': 2.8, 'shaft': 3.0, 'treasure': 1.25, 'horses': .8, 'deer': .65, 'bulls': .7, 'run': 1.9, 'hundreds': 1.85, 'age': 2.4, 'crowd': 1.25, 'breath': 2.5, 'closed': 2.7, 'copy': 2.6, 'visit': 2.3, 'good': 1.25, 'cta': 3.6}
FAST = {'shaft', 'run', 'horses', 'deer', 'bulls', 'credit'}
RR = lambda s: random.Random(s)
bl = lambda k, d=.1: max(0, 1 - abs(k) / d)
# ---------- cave art ----------
HORSE = dict(out=[(-5, 2.3), (-4.6, 3.2), (-4.1, 3.9), (-3, 3.8), (-1.6, 2.9), (.5, 2.3), (3, 2.7), (3.9, 2.2), (4.1, 1), (3.9, -.6), (4.35, -2), (3.9, -2.2), (3.4, -1), (2.7, -.3), (1, -1.05), (-1.2, -.9), (-2, -.9), (-2.3, -2.2), (-2.8, -2.2), (-2.75, -.5), (-3.1, .6), (-3.4, 1.5), (-4.2, 1.8)], lines=[([(3.9, 2.2), (4.7, 1.5), (4.8, .2), (4.5, -.6)], .30), ([(-4.0, 3.9), (-3.2, 3.95), (-2.3, 3.5), (-1.5, 2.95)], .52), ([(2.5, -.3), (2.3, -1.2), (2.7, -2.0), (2.5, -2.3)], .26), ([(-1.5, -.8), (-1.2, -1.5), (-1.5, -2.2)], .26), ([(-4.1, 3.7), (-3.95, 4.35), (-3.7, 3.8)], .14)], eye=(-4.25, 2.85), fill='#c9822f', belly='#e6c48c', ink='#2a1c14')
BULL = dict(out=[(-5.5, 1), (-5.5, 1.6), (-4.7, 2.9), (-4, 3.15), (-3, 3.0), (-1.6, 3.5), (.6, 2.6), (3.2, 2.6), (4.1, 2), (4.25, .4), (4, -1.2), (4.3, -2.6), (3.75, -2.7), (3.3, -1.2), (2.6, -.25), (.6, -.9), (-1.4, -.8), (-2, -1.2), (-2.1, -2.7), (-2.65, -2.7), (-2.8, -1), (-3.4, -.25), (-3.9, .6), (-4.7, .45)], lines=[([(-4.5, 2.95), (-5.5, 3.5), (-5.7, 4.5), (-5.1, 5.3)], .26), ([(-3.95, 3.1), (-4.4, 4.1), (-4.0, 5.0), (-4.2, 5.8)], .26), ([(4.1, 2), (4.7, 1.2), (4.6, -.6), (4.9, -1.3)], .20), ([(2.2, -.3), (1.9, -1.5), (2.3, -2.6)], .28), ([(-1.5, -.8), (-1.1, -1.7), (-1.4, -2.7)], .28), ([(-5.3, 1.1), (-5.0, .9)], .16)], eye=(-4.55, 2.05), fill='#e2cfa4', belly='#f0e4c8', ink='#1e1511', spots=True)
DEER = dict(out=[(-4, 2.6), (-3.4, 3.35), (-2.8, 3.0), (-2.3, 2.1), (-1.4, 1.6), (.6, 1.35), (2.4, 1.6), (3, 1), (2.75, -.4), (3.05, -2.6), (2.65, -2.6), (2.15, -.4), (.4, -.15), (-1, -.05), (-1.5, -.5), (-1.5, -2.6), (-1.85, -2.6), (-2.1, -.1), (-2.65, .8), (-3, 1.9), (-3.6, 2.15)], lines=[([(-3.1, 3.3), (-2.6, 4.3), (-1.7, 4.9), (-1.5, 6.0), (-2.0, 6.7)], .17), ([(-3.3, 3.35), (-3.5, 4.4), (-3.1, 5.3), (-3.5, 6.3)], .17), ([(-2.6, 4.3), (-2.9, 5.1)], .13), ([(-1.75, 4.9), (-.9, 5.4)], .13), ([(-1.5, 5.8), (-.9, 6.3)], .12), ([(-3.5, 4.4), (-4.2, 4.9)], .13), ([(-3.1, 5.3), (-2.6, 5.9)], .12), ([(1.7, -.3), (1.5, -1.5), (1.8, -2.6)], .18), ([(-1.0, -.1), (-.8, -1.4), (-1.1, -2.6)], .18), ([(3, 1.2), (3.3, .7)], .2)], eye=(-3.35, 2.85), fill='#a8502a', belly='#d99a62', ink='#3a1a10')
def cr(P, n=10, closed=False):
    o = []; N = len(P); g = lambda i: P[i % N] if closed else P[max(0, min(N - 1, i))]
    for i in range(N if closed else N - 1):
        a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2)
        for k in range(n): u = k / n; o.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * u ** 3) for j in (0, 1)))
    return o if closed else o + [P[-1]]
def art(A, name, seed=1, px=620, flip=False, hand=False):
    """Draw one painted animal: blown pigment, uneven charcoal line, worn patches."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    W, H = px, px if hand else int(px * .90); S = px / 11.5; R = RR(seed); f = lambda p: ((p[0] + 5.9) * S, H - (p[1] + 3.0) * S); m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m); ln = Image.new('L', (W, H), 0); dl = ImageDraw.Draw(ln)
    def stroke(P, w):
        for i, p in enumerate(P): q = f(p); r = S * w * .5 * (.72 + .5 * abs(math.sin(i * .14 + seed)) + R.uniform(-.1, .1)); dl.ellipse((q[0] - r, q[1] - r, q[0] + r, q[1] + r), fill=int(228 + 27 * math.sin(i * .05 + seed)))
    if hand:
        C = (W / 2, H * .62); d.ellipse((C[0] - px * .17, C[1] - px * .17, C[0] + px * .17, C[1] + px * .20), fill=255)
        for a, l, w in ((-.95, .30, .085), (-.36, .42, .075), (-.10, .47, .08), (.15, .44, .075), (.42, .36, .068)): d.line((C[0], C[1], C[0] + math.sin(a) * px * l, C[1] - math.cos(a) * px * l), fill=255, width=int(px * w)); e = (C[0] + math.sin(a) * px * l, C[1] - math.cos(a) * px * l); r = px * w / 2; d.ellipse((e[0] - r, e[1] - r, e[0] + r, e[1] + r), fill=255)
        fill, belly, ink = ('#b0402a',) * 3
    else:
        O = cr(A['out'], 12, True); d.polygon([f(p) for p in O], fill=255); stroke(cr(O[::3] + [O[0]], 16), .17); [stroke(cr(P, 64), w) for P, w in A['lines']]; e = f(A['eye']); r = S * .17; dl.ellipse((e[0] - r, e[1] - r, e[0] + r, e[1] + r), fill=255); fill, belly, ink = A['fill'], A['belly'], A['ink']
        if A.get('spots'): [dl.ellipse((x - q, y - q, x + q, y + q), fill=R.randint(120, 210)) for x, y, q in ((*f((R.uniform(-3.4, 3.4), R.uniform(.3, 2.2))), S * R.uniform(.05, .15)) for _ in range(26))]
    n = np.random.RandomState(seed); big = np.asarray(Image.fromarray((n.rand(26, 28) * 255).astype('uint8')).resize((W, H), Image.BICUBIC), float) / 255; fine = np.asarray(Image.fromarray((n.rand(H // 3, W // 3) * 255).astype('uint8')).resize((W, H), Image.BILINEAR), float) / 255; h = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float)
    M = np.asarray(m.filter(ImageFilter.GaussianBlur(px * .006)), float) / 255; L = np.asarray(ln.filter(ImageFilter.GaussianBlur(px * .0025)), float) / 255; yy = np.linspace(0, 1, H)[:, None]; k = np.clip((yy - .52) * 4, 0, 1)[..., None]; col = h(fill) * (1 - k) + h(belly) * k; col = np.broadcast_to(col, (H, W, 3)) * (.80 + .35 * big[..., None]); al = M * np.clip(.95 - .9 * np.clip(big * .6 + fine * .4 - .52, 0, 1) * 2.0, .25, .92); L = L * np.clip(1.25 - .7 * fine, .45, 1); out = col * (1 - L[..., None]) + h(ink) * L[..., None]; a = np.maximum(al, L * .96)
    im = Image.fromarray(np.dstack([np.clip(out, 0, 255), a * 255]).astype('uint8'), 'RGBA'); im = im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im; p = os.path.join(tempfile.gettempdir(), 'lasc_%s_%d.png' % (name, os.getpid())); im.save(p); return p
PAINT = {}
def paint(kind, seed=1, flip=False):
    k = '%s%d%d' % (kind, seed, flip)
    if k not in PAINT:
        m = bpy.data.materials.new(k); m.use_nodes = True; N = m.node_tree.nodes; p = next(n for n in N if n.type == 'BSDF_PRINCIPLED'); p.inputs['Roughness'].default_value = .95; t = N.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(art(dict(horse=HORSE, bull=BULL, deer=DEER, hand=None)[kind], k, seed, 620, flip, kind == 'hand')); t.extension = 'CLIP'; m.node_tree.links.new(t.outputs[0], p.inputs['Base Color']); m.node_tree.links.new(t.outputs[1], p.inputs['Alpha']); PAINT[k] = m
    return PAINT[k]
class Cave:
    """A painted wall at y = d that bends over into the ceiling. at(x, s, lift) walks along it by arc length s."""
    def __init__(c, d=5.0, h=3.0, r=2.2, seed=1, half=9, col='#ecd6ac', floor='#b89468'):
        c.d, c.h, c.r, c.q = d, h, r, seed; L = h + r * pi / 2 + 9; m = mat('lime' + col, col, .95, vary=.16, bump=1.6, bump_scale=3.5); grid(lambda u, v: tuple(c.at(-half + 2 * half * u, L * v)), 110, 90, m); surface(lambda x, y: .10 * noise.noise(Vector((x * .8, y * .8, seed))) + .25 * max(0, y - d + .8), [-half + 2 * half * i / 50 for i in range(51)], [-6 + (d + 6.6) * j / 40 for j in range(41)], mat('flo' + floor, floor, .95, vary=.2, bump=1.2, bump_scale=6))
    def at(c, x, s, lift=0):
        n = .30 * noise.noise(Vector((x * .42, s * .5, c.q * 3.1))) + .10 * noise.noise(Vector((x * 1.3, s * 1.3, c.q + 9)))
        if s < c.h: return Vector((x, c.d + n - lift, s))
        a = (s - c.h) / c.r
        if a > pi / 2: return Vector((x, c.d - c.r - (s - c.h - c.r * pi / 2), c.h + c.r + n - lift))
        return Vector((x, c.d - c.r + (c.r + n - lift) * math.cos(a), c.h + (c.r + n - lift) * math.sin(a)))
    def put(c, kind, x, s, w, seed=1, flip=False, rot=0):
        H = w * (1 if kind == 'hand' else .9); cs, sn = math.cos(rot), math.sin(rot); nu = 14; f = lambda u, v: tuple(c.at(x + ((u - .5) * w) * cs - ((v - .5) * H) * sn, s + ((u - .5) * w) * sn + ((v - .5) * H) * cs, .025)); o = grid(f, nu, nu, paint(kind, seed, flip)); uv = o.data.uv_layers.new()
        for l in o.data.loops: i = l.vertex_index; uv.data[l.index].uv = ((i % nu) / (nu - 1), (i // nu) / (nu - 1))
        return o
def dark(x=.7): sky('#0a0806', '#0c0908', '#080605', .25); bpy.context.scene.view_settings.exposure = x
def gallery(c, seed=3, big=True):
    """The whole menagerie."""
    O = [c.put('bull', .1, 2.75, 5.2, 1)] if big else []; R = RR(seed); [O.append(c.put(k, x, s, w, sd, fl)) for k, x, s, w, sd, fl in (('horse', -3.6, 1.45, 2.0, 1, False), ('horse', 3.7, 1.5, 2.1, 2, True), ('deer', -4.2, 3.6, 2.2, 1, True), ('deer', 4.4, 3.7, 2.3, 2, False), ('horse', -.9, 5.3, 2.0, 2, False), ('horse', 1.5, 5.4, 1.9, 1, True), ('bull', -5.0, 5.4, 3.2, 2, True), ('bull', 5.3, 5.5, 3.2, 1, False))]; return O
# ---------- cast ----------
def boys(f='wow', n=4):
    """Marcel first, then his three friends."""
    P = [q() for q in [lambda: person(skin='#e6b08c', hair='#5a3620', shirt='#c8452f', pants='#4a4238', shoes='#4a3020', style='short', face=f, scale=1.0, cap='#3a4f7a', collar='#f6ecd8'), lambda: person(skin='#f0c4a0', hair='#d9a94a', shirt='#5a8a4a', pants='#5a4a38', shoes='#3a2c20', style='messy', face=f, scale=.90), lambda: person(skin='#dca078', hair='#1e1612', shirt='#e8b83a', pants='#3c4a5a', shoes='#4a3020', style='curly', face=f, scale=.93, glasses=True), lambda: person(skin='#eab894', hair='#8a4a2a', shirt='#f2ead8', pants='#6a5238', shoes='#3a2c20', style='short', face=f, scale=.86, cap='#7a5a3a')][:n]]; [lids(p) for p in P]; return P
def robot(s=1.0):
    """Robot: small, white, a tan patch and no sense of personal space."""
    w = mat('dgw', '#f7efe0', .95, sheen=.7, bump=1.2, bump_scale=36); tn = mat('dgt', '#c07a3c', .95, sheen=.6, bump=1.2, bump_scale=36); dk = mat('dgd', '#221c1e', .25, coat=.8); root = empty(name='robot'); root.scale = (s,) * 3; body = empty((0, 0, .36), root)
    o = blob([((0, .12, .02), (.125, .15, .135)), ((0, -.05, .01), (.110, .17, .115)), ((0, -.17, .01), (.115, .11, .125)), ((0, .20, .10), (.085, .08, .11))], .013, 7, 'db'); o.data.materials.append(w); o.parent = body; ball((.100, .13, .085), (.030, -.10, .060), tn, body); _torus(.092, .020, (0, .215, .135), mat('col', '#e0322a', .5), body, (-.55, 0, 0)); ball(.022, (0, .290, .085), mat('tag', '#f0b429', .2, .95), body, seg=14)
    h = empty((0, .24, .17), body); o = blob([((0, .02, .09), (.125, .12, .115)), ((0, .135, .045), (.068, .095, .060)), ((.05, .08, .05), (.06, .07, .055)), ((-.05, .08, .05), (.06, .07, .055))], .011, 6, 'dh'); o.data.materials.append(w); o.parent = h; ball((.058, .05, .062), (.055, .088, .125), tn, h, (0, 0, -.3)); ball((.030, .024, .023), (0, .226, .074), dk, h, seg=18); [tube([(0, .218, .05), (q * .022, .206, .028), (q * .048, .175, .034)], .0055, dk, h) for q in (1, -1)]; tg = ball((.022, .012, .036), (.008, .198, .004), mat('tng', '#ff7a8a', .4, coat=.5), h, (.3, 0, 0), 16)
    E = []
    for q in (1, -1): e = empty((q * .050, .125, .125), h); ball((.027, .019, .032), (0, 0, 0), mat('eyew', '#ffffff', .15, coat=1), e, (0, 0, -q * .35), 20); ball((.019, .012, .024), (-q * .002, .012, -.001), mat('pupil', '#15121a', .1, coat=1), e, (0, 0, -q * .35), 16); ball(.0065, (q * .004, .024, .009), mat('glint', '#ffffff', .1, emit=1.5), e, seg=8); E.append(e)
    ears = []
    for q in (1, -1): e = empty((q * .095, .0, .175), h); ears.append(e); b = ball((.022, .055, .085), (q * .028, .0, -.050), tn, e, (0, -q * .42, 0), 20)
    L = []
    for q in (1, -1):
        for y in (.17, -.20): l = empty((q * .075, y, -.03), body); L.append(l); tube([(0, 0, .02), (0, .0, -.14), (0, .005, -.29)], .042, w, l, [1.25, .9, .85]); ball((.046, .062, .034), (0, .022, -.300), w, l, seg=18)
    t = empty((0, -.265, .07), body); tube([(0, 0, 0), (0, -.06, .07), (0, -.08, .17), (0, -.04, .25)], .026, w, t, [1.2, 1, .9, .5])
    return dict(root=root, body=body, head=h, eyes=E, ears=ears, legs=L, tail=t, tongue=tg)
def dput(d, x, y, z=0, yaw=0): d['root'].location = (x, y, z); d['root'].rotation_euler = (0, 0, pi + yaw)
def drest(d, t, sit_=False, wag=1.0, sniff=0):
    """Idle dog. sniff 0..1 drops the nose to the ground."""
    b = d['body']; b.rotation_euler = (0, 0, 0); b.location = (0, 0, .36); [setattr(l, 'rotation_euler', (0, 0, 0)) for l in d['legs']]; d['tail'].rotation_euler = (0, 0, .7 * wag * math.sin(t * 19)); d['head'].rotation_euler = (0, 0, 0); d['tongue'].hide_render = sniff > .3
    if sit_: b.rotation_euler = (.62, 0, 0); b.location.z = .215; d['head'].rotation_euler.x = -.62; [setattr(d['legs'][i], 'rotation_euler', (-.62, 0, 0)) for i in (0, 2)]; [setattr(d['legs'][i], 'rotation_euler', (.80, 0, q * .3)) for i, q in ((1, -1), (3, 1))]
    if sniff: b.rotation_euler.x = -.34 * sniff; b.location.z = .36 - .02 * sniff; d['head'].rotation_euler = ((-.75 + .10 * math.sin(t * 22)) * sniff, 0, .22 * math.sin(t * 5) * sniff); [setattr(d['legs'][i], 'rotation_euler', ((.75 if i % 2 == 0 else .25) * sniff, 0, 0)) for i in range(4)]
    [setattr(e, 'rotation_euler', (0, q * .10 * math.sin(t * 9), 0)) for e, q in zip(d['ears'], (1, -1))]
def trot(d, t, f=3.0): drest(d, t); w = 2 * pi * f * t / 2 * 1.6; [setattr(l, 'rotation_euler', (.55 * math.sin(w + (pi if i in (1, 2) else 0)), 0, 0)) for i, l in enumerate(d['legs'])]; d['body'].location.z = .36 + .02 * abs(math.sin(w)); d['head'].rotation_euler.x = .08 * math.sin(w * 2)
def dwink(d, t, *ts): k = max([bl(t - b, .09) for b in ts] + [0]); [setattr(e, 'scale', (1, 1, 1 - .9 * k)) for e in d['eyes']]
def lantern():
    g = empty(); br = mat('brs', '#b8862f', .3, .9); cyl(.060, .055, (0, 0, -.11), br, parent=g); cyl(.045, .02, (0, 0, .07), br, .02, g); ball((.050, .050, .075), (0, 0, -.01), mat('flm0', '#ffd27a', .3, emit=5), g, seg=24); ball((.018, .018, .035), (0, 0, -.02), mat('flm', '#fff2c8', .3, emit=18), g, seg=12); tube([(-.05, 0, .06), (-.045, 0, .14), (0, 0, .17), (.045, 0, .14), (.05, 0, .06)], .006, br, g); return g
def light_of(g, e=90, col='#ffc27a', r=.12, off=(0, -.14, .02)): l = pt((0, 0, 0), e, col, r); return lambda t, k=1.0: (setattr(l, 'location', g.matrix_world @ Vector(off)), setattr(l.data, 'energy', e * k * (1 + .06 * math.sin(t * 17) + .05 * math.sin(t * 29 + 1))))
def wowed(p, t, k=1.0): arm(p, 0, .5 * k, .25, 1.6 * k); arm(p, 1, .5 * k, .25, 1.6 * k)
# ---------- outdoors ----------
def day(x=.85): sky('#3f8fe0', '#aadcf6', '#fff4da', .95); sun((.80, .30, -.6), 4.4, '#fff0cc', .02); bpy.context.scene.view_settings.exposure = x
def oaks(L, seed=1):
    R = RR(seed); tk = mat('otk', '#7a5a40', .95, bump=1.2, bump_scale=10); B = []
    for i, c in enumerate(('#5f9a3a', '#78ac3f', '#4c8636')): m = mat('olf%d' % i, c, .95, bump=1.6, bump_scale=6, vary=.25); Q = RR(i + 5); o = blob([((Q.uniform(-.8, .8), Q.uniform(-.6, .6), 2.6 + Q.uniform(-.5, .9)), (Q.uniform(.5, .8),) * 3) for _ in range(12)], .10, 3, 'crown'); o.data.materials.append(m); k = tube([(0, 0, -.1), (.05, 0, .9), (-.02, 0, 1.8), (.1, 0, 2.5)], .17, tk, None, [1.4, 1, .85, .6]); B.append((o, k))
    for x, y, s in L:
        g = empty((x, y, 0)); g.scale = (s, s, s * R.uniform(.9, 1.2)); g.rotation_euler.z = R.uniform(0, 6)
        for o in B[R.randrange(3)]: c = o.copy(); bpy.context.collection.objects.link(c); c.parent = g
    [setattr(o, 'location', (0, 0, -99)) for g in B for o in g]
def wood(seed=3, near=True, clear=2.6, mid=True):
    day(); gz = mat('wgr', '#7fb04a', .95, vary=.35, bump=.8, bump_scale=5); surface(lambda x, y: .10 * noise.noise(Vector((x * .4, y * .4, seed))) + .05 * max(0, y - 9), [-20 + i for i in range(41)], [-5 + j for j in range(46)], gz); R = RR(seed); oaks([(q * R.uniform(clear, 9), R.uniform(6.0, 20), R.uniform(.9, 1.5)) for q in (1, -1) for _ in range(15)] + [(R.uniform(-4, 4), R.uniform(14, 24), 1.4) for _ in range(10 * mid)], seed); [cyl(R.uniform(7, 11), R.uniform(4, 7), (x, R.uniform(44, 56), 1), mat('hil%d' % (i % 2), ('#8fc06a', '#7fb45f')[i % 2], .95), 1.5) for i, x in enumerate((-24, -10, 4, 17, 30))]; puffy((((-16, 70, 26), 6), ((14, 76, 32), 7)))
    C = ('#ff8a5a', '#ffd23f', '#ffffff', '#c08af0'); near and [(tube([(x, y, 0), (x, y, .13)], .006, mat('stm', '#4f8a3a', .9)), ball((.030, .030, .020), (x, y, .14), mat('wf' + C[i % 4], C[i % 4], .8), seg=10)) for i, (x, y) in enumerate((R.uniform(-3, 3), R.uniform(1.4, 7)) for _ in range(40))]
def pit(x, y, r=.42):
    """The hole: roots on one side, a fallen trunk behind."""
    R = RR(7); ds = mat('drt', '#7a5234', .95, bump=1.4, bump_scale=9, vary=.2); o = cyl(r, .03, (x, y, .045), mat('blk', '#050404', 1)); [ball((R.uniform(.09, .17), R.uniform(.09, .15), R.uniform(.05, .10)), (x + r * 1.12 * math.cos(a), y + r * 1.0 * math.sin(a), .05), ds, seg=14) for a in (i * 2 * pi / 20 for i in range(20))]; tk = mat('otk', '#7a5a40', .95, bump=1.2, bump_scale=10); tube([(x + .35, y + .95, .45), (x + 1.6, y + 1.5, .50), (x + 4.2, y + 2.6, .55)], .30, tk, None, [1.25, 1, .8]); ball((.20, .55, .58), (x + .26, y + .90, .50), ds, None, (0, 0, .42)); [tube([(x + .2, y + .85, .5), (x - .15 + .1 * math.cos(a), y + .75 + .45 * math.cos(a), .5 + .45 * math.sin(a)), (x - .35 - R.uniform(0, .25), y + .6 + .75 * math.cos(a), .5 + .75 * math.sin(a))], .045, tk, None, [1.3, .9, .3]) for a in (i * 2 * pi / 11 for i in range(11)) if math.sin(a) > -.6]; return o
# ---------- shots ----------
def s_bull():
    """Lit from below, mouths open."""
    dark(.85); c = Cave(7.5, 3.2, 2.4, 2, floor='#8a6a48'); gallery(c, 4, False); P = boys('wow'); l = lantern(); L = light_of(l, 42); pt((0, -2.2, 2.6), 190, '#ffb070', 1.2); pt((0, 5.2, .6), 150, '#ffa860', .4); cam = Cam(32); X = [(-.38, 2.9, .10), (.34, 2.75, -.12), (-.92, 3.5, .25), (.90, 3.4, -.25)]
    def f(t, T):
        k = ease((t - .55) / .35)
        for i, (p, (x, y, w)) in enumerate(zip(P, X)): stand(p); cam_face(p, x, y, 0, w); wowed(p, t, .15 if i == 0 else .0); p['head'].rotation_euler = (.10 + .18 * ease((t - 1.6) / .5), 0, .10 * math.sin(t * 2 + i) * (1 - k)); blink_p(p, t, (.3 + .2 * i, 1.5 + .2 * i))
        arm(P[0], 0, lerp(.6, 1.75, k), .15, lerp(.5, .55, k)); arm(P[3], 1, .7, .2, 1.5); arm(P[2], 0, .9 * ease((t - 1.8) / .3), .1, 1.2); l.location = hnd(P[0], 0) + Vector((0, -.05, -.16)); l.rotation_euler = (0, .12 * math.sin(t * 5), 0); bpy.context.view_layer.update(); L(t, .12 + .88 * k); cam.put(lerp((.25, -.6, 1.25), (.02, .15, 1.45), ease(t / T)), (0, 3.0, 1.38), None, .008, t)
    return f
def s_big():
    """Seventeen feet, nose to tail."""
    dark(1.15); c = Cave(5.0, 3.0, 2.2, 1, floor='#8a6a48'); gallery(c); P = boys(); l = lantern(); L = light_of(l, 260, off=(0, .5, .5)); pt((-2.5, -.5, 3.2), 160, '#ffb878', .8); pt((2.8, -1, 2.5), 130, '#ffc890', .8); cam = Cam(29); X = [(-.25, 2.1), (.45, 1.8), (-.95, 1.6), (1.1, 2.2)]
    def f(t, T):
        for i, (p, (x, y)) in enumerate(zip(P, X)): stand(p); p['root'].location = (x, y, 0); p['root'].rotation_euler.z = .1 * (i - 1); p['head'].rotation_euler = (.32, 0, .12 * math.sin(t * 2 + i))
        arm(P[0], 1, 2.1, -.1, .3); arm(P[3], 0, 1.9 * ease((t - .5) / .25), -.1, .1); l.location = hnd(P[0], 1) + Vector((0, 0, -.16)); bpy.context.view_layer.update(); L(t, .55 + .45 * ease(t / .5)); cam.put(lerp((.3, -1.9, 1.5), (.0, -4.2, 1.9), ease(t / T)), lerp((0, 5, 2.4), (0, 5, 2.55), ease(t / T)), None, .010, t)
    return f
def s_look():
    """He blinked first."""
    dark(1.0); c = Cave(5.0, 3.0, 2.2, 1, floor='#8a6a48'); c.put('bull', 1.1, 2.95, 5.2, 1); P = boys(n=2); l = lantern(); L = light_of(l, 90, off=(-.35, .75, .45)); pt((-1.2, 1.0, 2.6), 130, '#ffb878', .6); eye = c.at(1.1 - .58 * 1.0 - 1.52, 2.3 + .05 * 5.2, .05); cam = Cam(33)
    def f(t, T): [(stand(p), cam_face(p, x, y, 0, w), blink_p(p, t, (.5 + .3 * i, 1.3))) for i, (p, x, y, w) in enumerate(zip(P, (-.50, .28), (3.0, 3.15), (.9 * 0 + .0, .0)))]; [p['root'].rotation_euler.__setitem__(2, lerp(pi + .1, .5 - .6 * i, 0)) for i, p in enumerate(P)]; k = ease((t - .55) / .25); [setattr(p['head'], 'rotation_euler', (.15 * k, 0, (-.9, .9)[i] * 0 + (.5 if i == 0 else -.5) * k)) for i, p in enumerate(P)]; arm(P[0], 0, 1.4, .25, .7); arm(P[1], 1, .5, .2, 1.6 * k); l.location = hnd(P[0], 0) + Vector((0, -.04, -.16)); bpy.context.view_layer.update(); L(t); cam.put(lerp((.05, .2, 1.45), (-.05, -.35, 1.6), ease(t / T)), lerp((-.15, 4, 1.75), (-.1, 4, 2.15), ease(t / T)), None, .007, t)
    return f
def s_credit():
    """Employee of the century."""
    wood(4); d = robot(1.7); cam = Cam(34)
    def f(t, T): drest(d, t, True, 1.2); dput(d, 0, 3.0, .03 + .04 * abs(math.sin(t * 8)), .15); d['head'].rotation_euler.y = .22 * ease((t - .3) / .2); dwink(d, t, .25, .75); cam.put(lerp((.15, .2, .95), (.0, .75, .85), ease(t / T)), (0, 3, .66), None, .006, t)
    return f
def s_france():
    """Somewhere above Montignac."""
    wood(5, True, 4.6, False); st, rf = mat('hst', '#ead8b4', .9, bump=.5, bump_scale=6), mat('hrf', '#b8603a', .85, bump=.5, bump_scale=10)
    for x, y, s in ((-4.6, 30, 1.0), (-1.4, 32, 1.15), (1.8, 30.5, .95), (4.4, 32, 1.1)): box((2.4 * s, 2, 2.4 * s), (x, y, 2.3), st); o = cyl(1.9 * s, 1.5 * s, (x, y, 2.3 + 1.95 * s), rf, .02); o.rotation_euler.z = pi / 4; o.data.polygons and None; [box((.35, .1, .5), (x + q * .6 * s, y - 1.02, 2.5), mat('shu', '#4f7fa8', .7)) for q in (1, -1)]
    cyl(.7, 4.6, (.2, 34, 4), st); cyl(.95, 1.9, (.2, 34, 7.2), rf, .02); sg = empty((.55, 3.2, 0)); cyl(.03, 1.0, (0, 0, .5), mat('pst', '#7a5a40', .9), parent=sg); box((.95, .05, .46), (0, -.03, 1.0), mat('sgn', '#fff6e0', .8), parent=sg, bevel=.02); text('FRANCE', .15, (0, -.065, 1.09), mat('ink', '#1d2440', .8), parent=sg, depth=.002); text('1940', .15, (0, -.065, .92), mat('redt', '#d8322a', .6), parent=sg, depth=.002); cam = Cam(33)
    def f(t, T): cam.put(lerp((.3, -1.6, 1.9), (.2, -.2, 1.35), ease(t / T)), lerp((.1, 12, 2.0), (.2, 12, 1.25), ease(t / T)), None, .007, t)
    return f
def path(): box((1.7, 40, .03), (0, 18, .06), mat('pth', '#d2b07a', .95, vary=.2, bump=.8), bevel=.01)
def s_marcel():
    wood(6); M = boys('happy', 1)[0]; d = robot(1.25); st = tube([(0, 0, -.5), (.01, 0, .55)], .018, mat('otk', '#7a5a40', .95)); cam = Cam(33)
    def f(t, T): z = walk(M, t, 1.7, .45); cam_face(M, .30, 5.2 - 1.05 * t, .03 + z, -.05); arm(M, 0, .8 + .3 * math.sin(t * 5), .1, .7); st.location = hnd(M, 0) + Vector((0, 0, -.1)); blink_p(M, t, (.6, 1.6)); M['head'].rotation_euler = (-.10, 0, -.25 * ease((t - .9) / .3)); trot(d, t); dput(d, -.48, 4.6 - 1.15 * t, .05, .05); d['head'].rotation_euler.z = .3 * math.sin(t * 2.5); dwink(d, t, 1.0); cam.put(lerp((.15, -.6, 1.15), (.0, -.9, 1.05), ease(t / T)), lerp((0, 4.5, .95), (0, 3.6, .88), ease(t / T)), None, .009, t)
    return f
def s_sniff():
    """He will not be taking questions."""
    wood(8); M = boys('wow', 1)[0]; d = robot(1.5); pit(-.55, 3.1, .36); R = RR(3); LF = [(ball((.05, .03, .008), (0, 0, -9), mat('lf%d' % (i % 3), ('#c8862f', '#a85a2a', '#d9a94a')[i % 3], .9), seg=10), R.random(), R.uniform(-1, 1)) for i in range(12)]; cam = Cam(33); lead = [ball(.011, (0, 0, -9), mat('lsh', '#3f6fb0', .7), seg=8) for _ in range(34)]
    def f(t, T):
        tug = .5 + .5 * math.sin(t * 5.2); stand(M); cam_face(M, .78 + .05 * tug, 3.5, .02, .55); M['body'].rotation_euler = (.16 + .12 * tug, 0, 0); arm(M, 0, 1.15, -.1, .5 + .4 * tug); arm(M, 1, 1.05, -.1, .6 + .4 * tug); blink_p(M, t, (.9, 2.2)); drest(d, t, False, 1.3, 1); dput(d, .10 - .0 * tug, 2.75, .03, -1.15 - .0); d['body'].location.x = .03 * math.sin(t * 11); bpy.context.view_layer.update(); a, b = hnd(M, 0), d['body'].matrix_world @ Vector((0, .13, .17)); [setattr(o, 'location', tuple(a.lerp(b, i / 33) - Vector((0, 0, .28 * (1 - tug * .8) * math.sin(pi * i / 33))))) for i, o in enumerate(lead)]
        for o, q, v in LF: u = (q + t * .9) % 1; o.location = (-.35 + v * .7 * u, 2.9 - .2 * u, .1 + 1.0 * u - 1.1 * u * u); o.rotation_euler = (u * 9, u * 7, 0)
        cam.put(lerp((.35, -.35, 1.15), (.05, -.05, 1.0), ease(t / T)), (.12, 3.1, .74), None, .007, t)
    return f
def s_hole():
    """Nature's trapdoor."""
    wood(9, True, 3.0); pit(0, 3.2, .52); d = robot(1.35); cam = Cam(32)
    def f(t, T): a = -.9 + 1.0 * t; drest(d, t, False, 1.2, 1); x, y = .92 * math.sin(a), 3.15 - .82 * math.cos(a); dput(d, x, y, .03, math.atan2(-(x), (y - 3.2)) * 1.0 + .0 if False else a + pi + .9); w = t * 16; [setattr(l.rotation_euler, 'x', l.rotation_euler.x + .25 * math.sin(w + i * 1.7)) for i, l in enumerate(d['legs'])]; cam.put(lerp((.2, -.3, 1.7), (.0, .25, 2.35), ease(t / T)), lerp((.1, 3.3, .5), (.1, 3.35, .25), ease(t / T)), None, .007, t)
    return f
def poly(P, y, th, m, parent=None): me = bpy.data.meshes.new('poly'); me.from_pydata([(x, 0, z) for x, z in P], [], [tuple(range(len(P)))]); me.materials.append(m); o = bpy.data.objects.new('poly', me); bpy.context.collection.objects.link(o); o.location.y = y; o.parent = parent; s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = th; s.offset = 0; return o
def s_legend():
    """Every village has one of these maps."""
    sky('#2a1f16', '#3a2a1c', '#1a120c', .5); bpy.context.scene.view_settings.exposure = .8; box((6, 6, .1), (0, 3.2, .0), mat('dskw', '#6a4228', .5, bump=.3, coat=.3)); area((-1.5, 1, 3.6), (0, 3.2, 0), 1.4, 150, '#ffdca8'); area((2, 1.6, 2.2), (0, 3.2, 0), 1.0, 45, '#cfe0ff'); g = empty((0, 3.2, .09)); g.rotation_euler.x = -pi / 2 * 0; R = RR(2); pr = mat('prch', '#ecd29a', .9, vary=.12, bump=.5, bump_scale=8); E = [(math.cos(a) * (1.02 + R.uniform(-.03, .03)) * abs(math.cos(a)) ** -.55 if abs(math.cos(a)) > .7 else 1.0 * math.cos(a) * 1.25, 1.32 * math.sin(a) * (1 + R.uniform(-.02, .02))) for a in (i * 2 * pi / 60 for i in range(60))]
    o = grid(lambda u, v: ((u - .5) * 2.05 + .012 * math.sin(v * 31), (v - .5) * 2.75 + .012 * math.sin(u * 27), .012 * math.sin(u * 5) + .05 * (abs(u - .5) * 2) ** 8 + .05 * (abs(v - .5) * 2) ** 8), 30, 40, pr, g); ik, rd = mat('ikb', '#4a2c1a', .9), mat('redt', '#c8322a', .7); F = lambda P, w, m=ik: tube([(x, y, .03) for x, y in P], w, m, g)
    F(cr([(-.9, -.1), (-.5, .22), (.0, .42), (.5, .25), (.9, -.05)]), .012); [F([a, b], .013) for Q in ([(-.72, .12), (-.72, .66), (-.62, .66), (-.62, .58), (-.53, .58), (-.53, .66), (-.43, .66), (-.43, .58), (-.34, .58), (-.34, .66), (-.24, .66), (-.24, .36)], [(-.58, .30), (-.58, .46), (-.44, .46), (-.44, .30)]) for a, b in zip(Q, Q[1:])]; [[F([a, b], .010) for a, b in (((x, y - .04), (x, y + .12)), ((x - .07, y + .12), (x, y + .32)), ((x, y + .32), (x + .07, y + .12)), ((x + .07, y + .12), (x - .07, y + .12)))] for x, y in ((.25, .38), (.48, .28), (.70, .15))]; text('SECRET TUNNEL', .19, (0, 1.02, .035), ik, (0, 0, 0), g, .002); DS = [ball((.032, .020, .012), (*p, .04), rd, g, seg=12) for p in cr([(-.47, .22), (-.35, -.05), (.05, -.20), (.35, -.48), (.25, -.80)], 7)]; qm = text('?', .46, (.20, -1.02, .04), rd, (0, 0, 0), g, .006); XX = None; lp = lantern(); lp.location = (-.95, 4.6, .24); cam = Cam(34)
    def f(t, T): n = ease((t - .35) / 1.5) * len(DS); [setattr(o, 'hide_render', i >= n) for i, o in enumerate(DS)]; k = ease((t - 1.75) / .2); qm.scale = (max(.001, k * (1 + .25 * bl(t - 1.98, .15))),) * 3; cam.put(lerp((.25, 1.35, 2.5), (.0, 1.75, 3.0), ease(t / T)), lerp((.0, 3.35, .1), (0, 3.10, .1), ease(t / T)), None, .006, t)
    return f
def s_friends():
    """Equipment: one lamp, no plan."""
    wood(10); path(); P = boys('happy'); l = lantern(); rp = [_torus(.15 + .01 * i, .018, (0, -.0, .0), mat('rpe', '#d9b878', .9, bump=1), None, (pi / 2, 0, 0)) for i in range(3)]; sh = empty(); cyl(.014, .95, (0, 0, 0), mat('otk', '#7a5a40', .95), parent=sh); ball((.09, .02, .13), (0, 0, .55), mat('stl', '#9aa4ae', .3, .8), sh); d = robot(1.25); cam = Cam(32); X = (-.25, .48, -.92, 1.05)
    def f(t, T):
        for i, p in enumerate(P): z = walk(p, t + i * .17, 1.7, .42); cam_face(p, X[i], 5.0 + (.0, .25, .55, .75)[i] - .95 * t, .03 + z, 0); blink_p(p, t, (.5 + .3 * i, 2.0 + .1 * i)); p['head'].rotation_euler.z = .18 * math.sin(t * 2 + i * 2)
        arm(P[0], 1, 1.6, .1, .4); arm(P[2], 0, 1.0, -.05, 1.9); arm(P[3], 1, .9, .0, 2.0); arm(P[1], 1, .8, .1, 1.2); l.location = hnd(P[0], 1) + Vector((0, -.04, -.16)); [setattr(o, 'location', hnd(P[1], 1) + Vector((0, -.05, -.14))) for o in rp]; sh.location = hnd(P[2], 0) + Vector((.0, .02, .15)); sh.rotation_euler = (-.3, .25, 0); trot(d, t); dput(d, .12, 4.2 - .98 * t, .05, 0); cam.put(lerp((.25, -1.5, 1.2), (.0, -1.9, 1.1), ease(t / T)), lerp((0, 4.6, 1.0), (0, 3.4, .92), ease(t / T)), None, .009, t)
    return f
def s_shaft():
    """Fifty feet of bad ideas."""
    day(.8); er = mat('ert', '#9a6a42', .95, vary=.25, bump=1.5, bump_scale=3); rk = mat('ert2', '#c8a878', .95, vary=.2, bump=1.2, bump_scale=3); box((14, .3, 14), (0, 6.3, -3.5), mat('bkd', '#3a2618', 1, bump=1)); A = [(-1.15, 3.0), (-.95, 2.2), (-.55, 1.3), (-.20, .4), (.15, -.5), (.45, -1.4), (.55, -2.0)]; gp = 1.02
    poly([(-8, 3.0)] + A + [(-1.6, -2.1), (-2.2, -2.6), (-2.2, -3.6), (-8, -3.6)], 5.5, 1.2, er); poly([(8, 3.0), (8, -3.6), (2.6, -3.6), (2.5, -2.5), (1.9, -1.9), (A[-1][0] + gp, -2.0)] + [(x + gp, z) for x, z in A[::-1][1:]], 5.5, 1.2, er); box((16, 1.4, 1.2), (0, 5.5, -4.15), rk); gr = mat('wgr', '#7fb04a', .95, vary=.35, bump=.8, bump_scale=5); box((7.0, 1.5, .16), (-4.7, 5.4, 3.05), gr, bevel=.05); box((8.5, 1.5, .16), (3.75, 5.4, 3.05), gr, bevel=.05); oaks([(-2.3, 5.7, .55), (1.1, 5.8, .62), (2.2, 5.6, .5)], 4); R = RR(3); [ball((R.uniform(.08, .2), .10, R.uniform(.06, .15)), (x, 4.88, z), rk, seg=14) for x, z in ((R.uniform(-3, -1.3), R.uniform(-3, 2.6)) for _ in range(16))]; [ball((R.uniform(.08, .2), .10, R.uniform(.06, .15)), (x, 4.88, z), rk, seg=14) for x, z in ((R.uniform(1.6, 3.2), R.uniform(-3, 2.6)) for _ in range(16))]; C = grid(lambda u, v: (-2.1 + 4.6 * u, 6.05, -3.55 + 1.55 * v), 2, 2, mat('limeX', '#ecd6ac', .95, bump=1)); [(lambda o: setattr(o, 'location', (0, 0, 0)))(grid(lambda u, v, x=x: (x + 1.15 * u, 6.0, -3.5 + 1.05 * v), 2, 2, paint(k, s, fl))) for k, x, s, fl in ()]
    P = boys('wow'); B = cr(A, 10); l = lantern(); L = light_of(l, 26, off=(0, -.3, 0)); area((.6, .2, .5), (.3, 5.2, -.3), 1.5, 170, '#ffe8c8'); pt((.4, 5.0, -2.7), 30, '#ffc27a', .3); cam = Cam(31)
    def at(u): u = max(0, min(.999, u)) * (len(B) - 1); i = int(u); q = u - i; a, b = B[i], B[min(len(B) - 1, i + 1)]; return lerp(a, b, q)
    def f(t, T):
        h = ease(t / T)
        for i, p in enumerate(P): u = .78 * t / T + .46 - .25 * i + .012 * math.sin(t * 9 + i); x, z = at(u); z += max(0, -u) * 4; x2, z2 = at(u + .05); p['root'].scale = (.72,) * 3; stand(p); p['root'].location = (x + .52, 5.05, z + .03); p['root'].rotation_euler = (0, .30, pi); [arm(p, k, 2.7, -.3 - .15 * math.sin(t * 12 + i), .2) for k in (0, 1)]; [setattr(p['legs'][k], 'rotation_euler', (.7 + .3 * math.sin(t * 9 + k * 2 + i), 0, 0)) for k in (0, 1)]; [setattr(p['knees'][k], 'rotation_euler', (-.9, 0, 0)) for k in (0, 1)]; blink_p(p, t, (.7 + .3 * i, 2.0))
        arm(P[0], 0, 1.3, .1, .3); l.scale = (.6,) * 3; l.location = hnd(P[0], 0) + Vector((0, -.05, -.10)); bpy.context.view_layer.update(); L(t); cam.put((.35, .0, lerp(2.3, -.5, h)), (.25, 5.4, lerp(1.75, -1.25, h)), None, .008, t)
    return f
def show_cave(x=1.1, seed=1): dark(x); return Cave(5.0, 3.0, 2.2, seed, floor='#8a6a48')
def s_treasure():
    """Refund?"""
    c = show_cave(1.0, 3); P = boys('sad', 3); l = lantern(); L = light_of(l, 60); pt((0, -1, 2.6), 90, '#ffb070', 1); R = RR(2); [ball((R.uniform(.1, .25), R.uniform(.1, .2), R.uniform(.06, .16)), (R.uniform(-2, 2), R.uniform(2.2, 4.3), .05), mat('rkc', '#a88a62', .95, bump=1), seg=14) for _ in range(14)]; cam = Cam(33)
    def f(t, T): [(stand(p), cam_face(p, x, y, 0, w), blink_p(p, t, (.6 + .2 * i,))) for i, (p, x, y, w) in enumerate(zip(P, (0, .72, -.72), (2.9, 3.3, 3.3), (0, -.2, .2)))]; k = ease((t - .15) / .2); P[0]['head'].rotation_euler = (-.25, .15 * k, .35 * math.sin(t * 5)); arm(P[0], 1, .55, .75 * k, 1.3 * k); arm(P[0], 0, 1.35, .1, .6); arm(P[1], 1, .2, .1, .3); [setattr(p['head'], 'rotation_euler', (-.25, 0, .2 * math.sin(t * 4 + i))) for i, p in enumerate(P[1:])]; l.location = hnd(P[0], 0) + Vector((0, -.04, -.16)); bpy.context.view_layer.update(); L(t); cam.put(lerp((.2, -.5, 1.25), (.0, -.2, 1.2), ease(t / T)), (0, 3, 1.0), None, .007, t)
    return f
def snap(kind, L, w0=3.3):
    """Hard cut to one kind of animal; the lamp sweeps over it."""
    c = show_cave(1.1, 1); O = [(c.put(kind, x, s, w, sd, fl), i) for i, (x, s, w, sd, fl) in enumerate(L)]; l = pt((0, 2.4, 2.2), 190, '#ffc27a', .25); pt((0, -1, 3), 90, '#ffb878', 1); cam = Cam(33)
    def f(t, T): k = t / T; l.location = (lerp(-1.3, 1.3, k), 2.9, 2.1); l.data.energy = 190 * (1 + .1 * math.sin(t * 23)); [setattr(o, 'location', (-.10 * t, 0, .03 * abs(math.sin(t * 13 + i)))) for o, i in O]; cam.put(lerp((.35, .2, 1.9), (-.1, .7, 2.05), ease(k)), lerp((.25, 5, 2.2), (-.1, 5, 2.25), ease(k)), None, .008, t)
    return f
def s_horses(): return snap('horse', ((.0, 2.05, 2.3, 1, False), (-1.5, 3.65, 1.9, 2, False), (1.45, 3.55, 1.9, 1, False), (1.7, 1.2, 1.5, 2, False), (-1.8, 1.1, 1.5, 1, False)))
def s_deer(): return snap('deer', ((.0, 2.3, 2.4, 1, True), (-1.7, 3.3, 1.9, 2, True), (1.75, 3.3, 1.9, 1, True), (1.7, 1.25, 1.6, 2, True)))
def s_bulls(): return snap('bull', ((.0, 2.3, 2.9, 2, False), (1.4, 4.0, 2.4, 1, True), (-1.9, 3.9, 2.1, 1, False)))
def s_run():
    """Stampede, holding perfectly still."""
    c = show_cave(1.15, 1); R = RR(5); K = ('horse', 'bull', 'deer', 'horse'); O = []
    for i in range(13): k = K[i % 4]; w = dict(horse=1.9, bull=2.9, deer=1.9)[k] * R.uniform(.85, 1.1); O.append((c.put(k, -6.5 + 1.15 * i, (1.35, 2.7, 4.0)[i % 3] + R.uniform(-.1, .1), w, 1 + i % 2, False), i))
    l = pt((0, 2.6, 2), 210, '#ffc27a', .3); pt((0, -1, 3), 120, '#ffb878', 1); M = boys('wow', 1)[0]; lp = lantern(); cam = Cam(31)
    def f(t, T): x = lerp(2.6, -2.4, t / T); l.location = (x - .5, 3.0, 2.2); [(setattr(o, 'location', (0, -.05, .07 * abs(math.sin(t * 11 + i))))) for o, i in O]; z = walk(M, t, 2.8, .8); M['root'].location = (x + .25, 3.3, z); M['root'].rotation_euler.z = pi / 2 + .25; arm(M, 1, 1.5, .1, .4); lp.location = hnd(M, 1) + Vector((-.03, 0, -.16)); M['head'].rotation_euler = (.15, 0, -.7); cam.put((x + .9, -1.2, 1.7), (x - .1, 4.5, 1.95), None, .012, t)
    return f
def s_hundreds():
    """Everywhere you look, somebody is already looking at you."""
    dark(1.25); c = Cave(5.0, 2.6, 2.6, 4, 12, floor='#8a6a48'); R = RR(8); K = ('horse', 'deer', 'bull', 'horse', 'hand'); O = []
    for i in range(54): k = K[R.randrange(5)]; O.append((c.put(k, -5.2 + 10.4 * ((i * .618) % 1), .9 + 5.3 * (i / 54), dict(horse=1.25, bull=1.7, deer=1.25, hand=.45)[k] * R.uniform(.8, 1.15), 1 + i % 2, R.random() < .4, R.uniform(-.15, .15)), R.random()))
    pt((-1.6, 1.6, 2.2), 170, '#ffc27a', .5); pt((1.8, 1.8, 2.6), 170, '#ffca8a', .5); pt((0, -1.5, 2), 120, '#ffb878', 1); P = boys('wow', 2); cam = Cam(27)
    def f(t, T): [setattr(o, 'hide_render', q > t / 1.25) for o, q in O]; [(stand(p), setattr(p['root'], 'location', (x, 2.3, 0)), setattr(p['root'].rotation_euler, 'z', .3 * math.sin(t * 2 + i)), setattr(p['head'], 'rotation_euler', (.45, 0, .5 * math.sin(t * 2.5 + i * 2)))) for i, (p, x) in enumerate(zip(P, (-.4, .42)))]; arm(P[0], 1, 2.0, .1, .1); arm(P[1], 0, 1.7, .3, .1); cam.put(lerp((.3, -.6, 1.3), (-.1, -1.8, 1.25), ease(t / T)), lerp((.1, 5, 2.7), (0, 5, 2.55), ease(t / T)), None, .009, t)
    return f
def s_age():
    """The artist, on deadline."""
    c = show_cave(1.05, 2); c.put('horse', .55, 1.75, 2.1, 1, True); c.put('deer', -1.5, 3.0, 1.7, 1, False); c.put('bull', 1.0, 3.9, 2.6, 1); hs = [c.put('hand', x, s, .30, 1, False, r) for x, s, r in ((-.78, 1.35, .1), (-.95, 1.80, -.15))]; a = person(skin='#a8704a', hair='#2a1a12', shirt='#8a5a34', pants='#8a5a34', shoes='#a8704a', style='long', face='happy', scale=.98, sleeves=False); lids(a); b = person(skin='#a8704a', hair='#2a1a12', shirt='#a87848', pants='#a87848', shoes='#a8704a', style='messy', face='wow', scale=.62, sleeves=False); lids(b); fr = empty((.95, 3.5, .05)); [cyl(.03, .5, (.06 * math.cos(k), .06 * math.sin(k), .05), mat('otk', '#7a5a40', .95), parent=fr, rot=(pi / 2, 0, k)) for k in (0, 1, 2)]; fl = [ball((.06, .06, .14), (0, 0, .17), mat('flm0', '#ffb24a', .3, emit=7), fr, seg=16), ball((.035, .035, .09), (0, -.03, .15), mat('flm', '#fff2c8', .3, emit=14), fr, seg=12)]; l = pt((.9, 3.2, .7), 110, '#ffb060', .2); pt((-.8, .4, 2.4), 110, '#ffc890', .9); rd = ball((.05, .05, .05), (0, 0, -9), mat('och', '#b0402a', .95), seg=14); cam = Cam(33)
    def f(t, T):
        w = math.sin(t * 7); stand(a); a['root'].location = (-.25, 3.75, .0); a['root'].rotation_euler.z = -.45; arm(a, 0, 1.75 + .25 * w, -.15 + .15 * math.cos(t * 7), .3); arm(a, 1, .6, .2, 1.2); a['head'].rotation_euler = (.10, 0, lerp(0, 1.9, ease((t - 1.5) / .3)) * .55); stand(b); hop = abs(math.sin(t * 7)) * .06; b['root'].location = (-.95, 3.4, hop); b['root'].rotation_euler.z = pi + .35; [arm(b, i, 2.6, -.4, .2) for i in (0, 1)]; blink_p(b, t, (.8, 1.9)); rd.location = hnd(a, 0); [setattr(o, 'scale', (1 + .15 * math.sin(t * 19 + i), 1, 1 + .22 * math.sin(t * 23 + i))) for i, o in enumerate(fl)]; l.data.energy = 110 * (1 + .12 * math.sin(t * 19)); hs[1].hide_render = t < .9; cam.put(lerp((.35, -.9, 1.35), (.05, -.45, 1.35), ease(t / T)), (.0, 4, 1.25), None, .007, t)
    return f
def folk(n, seed=1, f='wow'):
    R = RR(seed); S, H, C = ('#e6b08c', '#8a5636', '#f0c4a0', '#c98a62'), ('#3a2418', '#1a1210', '#c89a4a', '#7a7a80'), ('#d8433b', '#3f8fd0', '#e8b730', '#5a9a5a', '#b06ad0', '#f0ead8'); P = [person(skin=S[i % 4], hair=H[(i * 3) % 4], shirt=C[i % 6], pants=('#3c4a5a', '#5a4a38', '#2f3a4a')[i % 3], shoes='#3a2c20', style=('short', 'long', 'curly', 'bun', 'messy')[i % 5], face=f, scale=R.uniform(.86, 1.02), glasses=i % 4 == 2) for i in range(n)]; [lids(p) for p in P]; return P
def lit(x=1.0): sky('#1a1410', '#1c1612', '#14100c', .35); bpy.context.scene.view_settings.exposure = x; [area((q * 2.2, .5, 4.2), (q * .8, 4.5, 1.8), 1.2, 120, '#fff0d8') for q in (1, -1)]; pt((0, -1.5, 2.2), 90, '#ffe2c0', 1)
def s_crowd():
    """Mind your elbows."""
    lit(); c = Cave(5.0, 3.0, 2.2, 1, floor='#9a7a58'); gallery(c); P = folk(8, 2, 'happy'); R = RR(4); X = [(-1.0 + .66 * (i % 4) + .2 * (i // 4), 3.2 - .75 * (i // 4)) for i in range(8)]; fl = pt((0, 1.6, 1.5), 0, '#ffffff', .1); cam = Cam(31)
    def f(t, T):
        for i, (p, (x, y)) in enumerate(zip(P, X)): z = walk(p, t + i * .3, 2.0, .25); p['root'].location = (x + .3 * t - .2, y, z); p['root'].rotation_euler.z = (pi + .2 if i % 3 == 0 else .3 * math.sin(i * 2)); p['head'].rotation_euler = (.25 if i % 3 else 0, 0, .3 * math.sin(t * 3 + i)); arm(p, i % 2, 1.9 if i % 3 else 2.5, -.1, .5)
        fl.data.energy = 260 * (bl(t - .25, .05) + bl(t - .7, .05) + bl(t - 1.0, .05)); fl.location.x = .8 * math.sin(t * 9); cam.put(lerp((.2, -1.9, 1.7), (-.1, -1.5, 1.75), ease(t / T)), (0, 4, 1.6), None, .010, t)
    return f
def s_breath():
    """Everybody exhale. Actually, don't."""
    lit(.95); c = Cave(5.0, 3.0, 2.2, 1, floor='#9a7a58'); c.put('bull', .55, 2.85, 3.8, 1); P = folk(3, 6, 'wow'); R = RR(9); pf = mat('puf', '#ffffff', 1, sss=.3, emit=.12); B = [(ball(1, (0, 0, -9), pf, seg=12), i % 3, i / 21, R.uniform(-.2, .2), R.uniform(.07, .13)) for i in range(21)]; gm = [mat('mld%d' % i, k, .95, bump=1.5, bump_scale=18) for i, k in enumerate(('#5f9a4a', '#7fb45a', '#4a7f42'))]; G = []
    for i in range(46): x, s = .5 + R.gauss(0, .85), 2.9 + R.gauss(0, .5); p = c.at(x, max(.6, s), .02); o = ball(1, p, gm[i % 3], seg=14); G.append((o, R.uniform(.05, .17), R.uniform(.5, 1.9)))
    cam = Cam(33); X = ((-.72, 2.85), (.02, 2.6), (.78, 2.9))
    def f(t, T):
        for i, (p, (x, y)) in enumerate(zip(P, X)): stand(p); p['root'].location = (x, y, 0); p['root'].rotation_euler.z = -.55 + .5 * i * 1.0; p['head'].rotation_euler = (.25, 0, .1 * math.sin(t * 2 + i))
        for o, i, q, dx, r in B: u = (q * 1.0 + t * .6) % 1; x, y = X[i]; o.location = (x + dx * u + .25 * u, y + .35 + 1.7 * u, 1.45 * .95 + .65 * u + .1 * math.sin(q * 30)); o.scale = (r * (.3 + 1.4 * u) * min(1, (1 - u) * 4),) * 3
        for o, r, a in G: k = ease((t - a) / .5) * r; o.scale = (max(.001, k), max(.001, k * .18), max(.001, k * .9))
        cam.put(lerp((.35, -.6, 1.6), (.1, .1, 1.7), ease(t / T)), lerp((.1, 4.5, 1.85), (.1, 4.6, 2.15), ease(t / T)), None, .007, t)
    return f
def rockface(x0=-6, x1=6): st = mat('rkf', '#c8b088', .95, vary=.25, bump=1.8, bump_scale=2.2); grid(lambda u, v: (x0 + (x1 - x0) * u, 4.4 + .7 * v + .35 * noise.noise(Vector((u * 9, v * 5, 2))), 3.4 * v), 60, 24, st); gz = mat('wgr', '#7fb04a', .95, vary=.35, bump=.8, bump_scale=5); box((14, 5, .5), (0, 7.3, 3.45), gz, bevel=.15); return st
def s_closed():
    """Doctor's orders."""
    wood(11, True, 3.4); rockface(); wd, ir = mat('dwd', '#6a4630', .8, bump=.6, bump_scale=8), mat('iro', '#3a3f46', .4, .7); box((1.9, .3, 2.35), (0, 4.25, 1.12), mat('frm', '#a89878', .9, bump=1), bevel=.05); D = []
    for q in (1, -1): e = empty((q * .78, 4.05, 0)); D.append(e); box((.77, .10, 2.05), (-q * .39, 0, 1.05), wd, parent=e, bevel=.02); [box((.77, .03, .08), (-q * .39, -.06, z), ir, parent=e) for z in (.35, 1.05, 1.75)]
    box((1.5, .05, 2.0), (0, 4.20, 1.02), mat('blk', '#050404', 1)); sg = empty((0, 3.90, 1.55)); box((1.05, .04, .48), (0, 0, 0), mat('sgn', '#fff6e0', .8), parent=sg, bevel=.02); text('CLOSED', .21, (0, -.03, .08), mat('redt', '#d8322a', .6), parent=sg, depth=.003); text('1963', .15, (0, -.03, -.13), mat('ink', '#1d2440', .8), parent=sg, depth=.003); d = robot(1.45); cam = Cam(33)
    def f(t, T): k = ease((t - .25) / .75) ** 1.4; sh = .02 * bl(t - 1.05, .12) * math.sin(t * 90); [setattr(e.rotation_euler, 'z', -q * 1.5 * (1 - k) * -1 * -1) for e, q in zip(D, (1, -1))]; z = ease((t - 1.15) / .2); sg.location.z = lerp(3.4, 1.55, z) + .05 * math.exp(-max(0, t - 1.35) * 8) * abs(math.sin((t - 1.35) * 22)) * (t > 1.35); sg.rotation_euler.y = .12 * math.exp(-max(0, t - 1.35) * 4) * math.sin((t - 1.35) * 14) * (t > 1.35); drest(d, t, True, .25); d['root'].location = (.62, 2.9, .03); d['root'].rotation_euler.z = lerp(.1, pi - .25, ease((t - 1.7) / .3)); d['head'].rotation_euler.y = .25 * ease((t - 2.0) / .2); [setattr(e.rotation_euler, 'x', -.25 * ease((t - 1.9) / .2)) for e in d['ears']]; dwink(d, t, 2.25); cam.put(lerp((.3, -.6, 1.3), (.05, -.2, 1.15), ease(t / T)), (.08, 3.8, 1.05), None, .006 + .02 * bl(t - 1.05, .12), t)
    return f
def s_copy():
    """Spot the difference."""
    wood(12, True, 4.2); st = mat('rkf', '#c8b088', .95, vary=.25, bump=1.8, bump_scale=2.2); gz = mat('wgr', '#7fb04a', .95, vary=.35, bump=.8, bump_scale=5); S = []
    for i, (x, s1, s2, c2) in enumerate(((-.95, 'REAL', 'CLOSED', '#d8322a'), (.98, 'COPY', 'OPEN', '#2f9a4a'))):
        g = empty((x, 4.6, 0)); o = ball((.92, .95, 1.25), (0, .3, .15), st, g); ball((.90, .93, .5), (0, .36, 1.02), gz, g); box((.66, .30, .90), (0, -.60, .45), mat('frm', '#a89878', .9, bump=1), parent=g, bevel=.05); box((.50, .05, .78), (0, -.765, .40), mat('dwd', '#6a4630', .8, bump=.6, bump_scale=8) if i == 0 else mat('glow', '#ffcf86', .5, emit=1.6), parent=g); b = empty((0, -.85, 1.22), g); box((.86, .05, .44), (0, 0, 0), mat('sgn', '#fff6e0', .8), parent=b, bevel=.02); text(s1, .17, (0, -.03, .09), mat('ink', '#1d2440', .8), parent=b, depth=.003); text(s2, .135, (0, -.03, -.11), mat('st' + c2, c2, .6), parent=b, depth=.003); S.append(b)
    [box((.05, .05, .5), (-.95 + q * .22, 3.72, .25), mat('otk', '#7a5a40', .95), (0, q * .7, 0)) for q in (1, -1)]; P = folk(5, 3, 'happy'); cam = Cam(32)
    def f(t, T):
        for i, p in enumerate(P): u = (t * .42 + i * .24) % 1.25; p['root'].scale = (.40,) * 3; z = walk(p, t + i, 2.2, .5); p['root'].location = (.98 + .9 * (1 - u) ** 2 * (1 if i % 2 else -.55), lerp(2.0, 3.9, min(1, u)), .06 + z * .4); p['root'].rotation_euler.z = .25 * (1 - u) * (1 if i % 2 else -1); [setattr(o, 'hide_render', u > 1) for o in p['root'].children_recursive if o.type == 'MESH' and o not in p['lids']]
        [setattr(b, 'scale', (1 + .15 * bl(t - a, .2),) * 3) for b, a in zip(S, (.3, 2.05 - .6))]; cam.put(lerp((-.4, -1.9, 1.9), (.1, -1.3, 1.6), ease(t / T)), lerp((-.15, 4, .75), (.10, 4, .72), ease(t / T)), None, .007, t)
    return f
def s_visit():
    """No breathing restrictions."""
    lit(1.15); c = Cave(5.0, 3.0, 2.2, 1, floor='#9a7a58'); gallery(c); br = mat('brs', '#b8862f', .3, .9); [cyl(.025, .8, (x, 3.3, .4), br) for x in (-2, -1, 0, 1, 2)]; tube([(-2.4, 3.3, .8), (2.4, 3.3, .8)], .025, br); P = folk(4, 8, 'happy'); kd = child(.62, '#8a5636', '#1a1210', '#ffc83a'); X = ((-.85, 2.3), (.75, 2.45), (-2.0, 2.6), (1.9, 2.5)); cam = Cam(30)
    def f(t, T):
        for i, (p, (x, y)) in enumerate(zip(P, X)): z = walk(p, t + i * .4, 1.5, .25); p['root'].location = (x + .22 * t - .2, y, z); p['root'].rotation_euler.z = -.45 + .35 * math.sin(i * 2); p['head'].rotation_euler = (.25, 0, .25 * math.sin(t * 2 + i))
        arm(P[0], 0, 2.0, .05, .1); arm(P[1], 1, 1.9 * ease((t - .7) / .3), .1, .2); r = kd['root'] if isinstance(kd, dict) else kd; r.location = (-.1, 2.0, .08 * abs(math.sin(t * 7))); r.rotation_euler.z = .1; cam.put(lerp((.5, -1.9, 1.5), (-.2, -2.5, 1.7), ease(t / T)), lerp((.1, 5, 2.0), (0, 5, 2.2), ease(t / T)), None, .008, t)
    return f
def s_good():
    wood(4); M = boys('happy', 1)[0]; d = robot(1.55); cam = Cam(34)
    def f(t, T): stand(M); cam_face(M, .42, 3.25, .02, -.75); M['legs'][0].rotation_euler.x = M['legs'][1].rotation_euler.x = 1.15; M['knees'][0].rotation_euler.x = M['knees'][1].rotation_euler.x = -2.1; M['root'].location.z = -.40; M['body'].rotation_euler.x = -.25; w = math.sin(t * 13); arm(M, 0, 1.55 + .06 * w, .12, .15); arm(M, 1, .6, .1, .9); M['head'].rotation_euler = (-.12, .1, -.15); blink_p(M, t, (.8,)); drest(d, t, True, 1.4); dput(d, -.36, 2.95, .03, .12); d['head'].rotation_euler.y = .12 * w; [setattr(e, 'scale', (1, 1, .22)) for e in d['eyes']]; cam.put(lerp((.15, .0, 1.05), (.0, .3, 1.0), ease(t / T)), (.06, 3.1, .78), None, .006, t)
    return f
def s_cta():
    """Oh no. He's found another one."""
    wood(13); d = robot(1.7); R = RR(3); ds = mat('drt', '#7a5234', .95, bump=1.4, bump_scale=9, vary=.2); hl = cyl(.34, .03, (-.55, 2.72, .045), mat('blk', '#050404', 1)); rim = [ball((R.uniform(.07, .13), R.uniform(.07, .12), R.uniform(.04, .07)), (-.55 + .37 * math.cos(a), 2.72 + .35 * math.sin(a), .04), ds, seg=12) for a in (i * 2 * pi / 16 for i in range(16))]; CL = [(ball((.03, .03, .025), (0, 0, -9), ds, seg=10), R.random(), R.uniform(.5, 1.3), R.uniform(-.4, .4)) for _ in range(22)]; cam = Cam(33)
    def f(t, T):
        k = ease(t / .9) ; sz = max(.01, min(1, t / 1.0)); hl.scale = (sz, sz, 1); [setattr(o, 'scale', (o.get('b', 1) * (.2 + .8 * sz),) * 3) for o in rim]; u = ease((t - 1.15) / .3)
        if t < 1.15: drest(d, t, False, 1.3, 1); w = t * 27; [setattr(d['legs'][i].rotation_euler, 'x', .8 + .5 * math.sin(w + i * 1.6)) for i in (0, 2)]; dput(d, .18, 2.95, .03, -1.05)
        else: drest(d, t, True, 1.3); dput(d, .25, 2.95, .03 + .05 * abs(math.sin(t * 7)) * (t < 2.9), lerp(-1.05, .05, u)); d['head'].rotation_euler.y = .18 * math.sin(t * 3); dwink(d, t, 1.8, 2.8)
        for o, q, v, y in CL: a = (q + t * 1.6) % 1; o.location = (-.40 + v * 1.0 * a, 2.75 + y * a, .1 + 1.5 * a - 1.6 * a * a) if t < 1.15 else (0, 0, -9)
        cam.put(lerp((.25, -.2, 1.1), (.02, .15, .98), ease(t / T)), (.02, 3, .62), None, .006, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
