"""Episode: He Told an Alien a Joke. It Took 8 Years.  Usage: python joke.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. People face +Y at rest (cam_face yaw 0 faces the camera); the alien and the chicken face -Y."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from octopus import pt
from pizza import text, stars, visor
from beards import hnd, cam_face, bigbeard
from meat import RR, bl
FPS = 24
SHOTS = {'laugh': 2.0, 'falls': 2.25, 'old': 1.9, 'timing': 1.85, 'best': 2.7, 'dish': 1.4, 'star': 1.5, 'send': 1.6, 'why': 2.25, 'light': 2.3, 'fast': 1.05, 'still': 2.75, 'waits': 1.05, 'guitar': 1.0, 'grows': 1.1, 'loses': 1.5, 'hears': 2.05, 'ha': .7, 'reply': 1.1, 'four': 1.05, 'older': 2.15, 'beeps': 2.1, 'grabs': 1.25, 'answer': 1.5, 'ohno': 1.9, 'cta': 3.5}
FAST = {'falls', 'light', 'fast', 'ha', 'laugh'}
# ---------- cast ----------
def alien(s=1.0):
    """Zub: pink, pear-shaped, three eyes on stalks. Root at his feet, facing -Y."""
    r = empty(name='zub'); r.scale = (s,) * 3; b = empty((0, 0, .06), r); m = mat('zub', '#f06aa8', .45, sss=.35, coat=.3, bump=.25, bump_scale=14, vary=.08); d = mat('zubd', '#c23f86', .5, coat=.3); lathe([(0, 0), (.20, .0), (.34, .08), (.38, .22), (.33, .40), (.25, .56), (.20, .70), (.13, .80), (0, .835)], m, parent=b)
    R = RR(5); [ball((q, q, .012), (rr * math.cos(a), rr * math.sin(a), z), d, b, (0, pi / 2, a) if 1 else (0, 0, 0), 20) for a, z, q, rr in ((-.5, .30, .045, .362), (-2.6, .34, .05, .352), (-.9, .14, .035, .368), (-2.2, .15, .032, .37), (.6, .3, .06, .362), (2.4, .3, .05, .362))]; ball((.22, .12, .21), (0, -.285, .24), mat('zubb', '#ffd0e4', .5, sss=.3), b, (-.10, 0, 0))
    F = [ball((.10, .15, .055), (q * .17, -.07, .05), d, r, (0, 0, q * .25), 24) for q in (1, -1)]; E = []; C = []
    for x, z, rr in ((-.155, 1.0, .075), (0, 1.12, .095), (.155, 1.0, .075)):
        e = empty((x * .55, -.02, .76), b); tube([(0, 0, 0), (x * .25, -.01, (z - .76) * .55), (x * .45, -.02, z - .76)], .022, m, e); h = (x * .45, -.03, z - .76); w = ball(rr, h, mat('eyew', '#ffffff', .12, coat=1), e); p = ball((rr * .50, rr * .2, rr * .50), (h[0], h[1] - rr * .90, h[2]), mat('pupil', '#15121a', .1, coat=1), e); g = ball(rr * .15, (h[0] + rr * .18, h[1] - rr * 1.07, h[2] + rr * .2), mat('glint', '#ffffff', emit=2), e, seg=10); k = ball(rr * 1.03, h, m, e); a = tube([(h[0] + rr * .62 * q, h[1] - rr * (.86 if q else 1.08), h[2] - (rr * .22 if q else -rr * .22)) for q in (-1, 0, 1)], rr * .11, mat('mouth', '#3a0f22', .6), e); E.append((e, (w, p, g))); C.append((k, a))
    mo = empty((0, -.235, .53), b); mo.rotation_euler.x = -.22; ball((.105, .035, .085), (0, 0, 0), mat('mouth', '#3a0f22', .6), mo); ball((.060, .03, .035), (0, -.018, -.045), mat('tng', '#ff8a7a', .4, coat=.5), mo); [box((.030, .02, .032), (q * .033, -.030, .062), mat('wht', '#ffffff', .4), parent=mo, bevel=.006) for q in (1, -1)]
    A = []
    for q in (1, -1): a = empty((q * .25, -.03, .46), b); tube([(0, 0, 0), (q * .15, -.02, -.03), (q * .28, -.05, .02)], .036, m, a, [1.1, 1, .85]); [ball(.028, (q * .30 + q * .022 * k, -.05 - .0 * k, .02 + .04 * k), m, a, seg=12) for k in (-1, 0, 1)]; A.append(a)
    return dict(root=r, body=b, eyes=E, shut=C, mouth=mo, arms=A, feet=F)
def zpose(z, t, laugh=0, up=(0, 0), mouth=.4, blinks=(), tilt=0, look=0):
    """up: arm swing, + is up."""
    j = laugh * math.sin(t * 24); b = z['body']; b.scale = (1 - .05 * j, 1 - .05 * j, 1 + .07 * j); b.rotation_euler = (.05 * laugh * math.sin(t * 11), tilt + .07 * laugh * math.sin(t * 9), look); z['mouth'].scale = (1 + .35 * laugh, 1, max(.12, mouth + laugh * (.8 + .35 * math.sin(t * 24)))); sh = laugh > .5 or any(abs(t - x) < .06 for x in blinks)
    for i, ((e, V), K) in enumerate(zip(z['eyes'], z['shut'])): [setattr(o, 'hide_render', sh) for o in V]; [setattr(o, 'hide_render', not sh) for o in K]; e.rotation_euler = (.06 * math.sin(t * 5 + i), .10 * math.sin(t * (4 + 9 * laugh) + i * 1.7), 0)
    [setattr(a, 'rotation_euler', (0, (-1, 1)[i] * (up[i] + .18 * laugh * math.sin(t * 20 + i)), 0)) for i, a in enumerate(z['arms'])]
def planet(r=1.3, plants=True):
    """Little teal world; its top is at the origin."""
    g = empty((0, 0, -r)); m = mat('plt', '#3fc8b8', .8, bump=.8, bump_scale=3.5, vary=.25); ball(r, (0, 0, 0), m, g, seg=96); c = mat('crt', '#2a9a94', .9, bump=.4); R = RR(7)
    def at(a, b): return Vector((math.sin(b) * math.cos(a), math.sin(b) * math.sin(a), math.cos(b)))
    for a, b, q in ((-1.0, .75, .20), (-2.2, .9, .26), (-1.55, 1.25, .17), (-.4, 1.2, .24), (-2.8, .55, .15), (.9, .6, .2), (-1.9, 1.7, .25)): v = at(a, b); o = _torus(q, q * .22, tuple(v * r * .995), c, g); o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); o = ball((q * .9, q * .9, .012), tuple(v * r * 1.0), c, g, seg=28); o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler()
    if plants:
        for a, b, h, k in ((-2.75, .42, .34, 0), (-.35, .5, .42, 1), (-.1, .8, .30, 0), (2.9, .75, .36, 1), (1.3, .5, .4, 0), (-3.0, 1.1, .28, 1)): v = at(a, b); e = empty(tuple(v * r), g); e.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); cc = ('#ffb02e', '#a06af0')[k]; tube([(0, 0, -.02), (.02, 0, h * .6), (.10, 0, h)], .020, mat('pst', '#7a5ac8', .6), e); ball((.09, .09, .075), (.10, 0, h + .02), mat('pb' + cc, cc, .35, coat=.6, emit=.25), e, seg=24)
    return g
def space(): stars(420); sun((.95, .15, -.6), 4.4, '#fff2dc', .01); area((-3, -4, 2.5), (0, 0, .5), 3, 190, '#c0d0ff'); nt = bpy.context.scene.world.node_tree; bpy.context.scene.view_settings.exposure = .75; [ball((9, 2, 6), (x, 60, z), mat('nb' + c, c, 1, emit=.05), seg=24) for x, z, c in ()]
def leo(face='happy', shirt='#e0453a'):
    p = person(skin='#d89a70', hair='#2a1a12', shirt=shirt, pants='#3f6fa8', shoes='#f6f2ea', style='messy', face=face, hood=True); lids(p); return p
def stache(p): g = empty((0, .165, .088), p['head']); m = mat('sta', '#2a1a12', .7, bump=.8, bump_scale=60); [tube([(0, .01, .004), (q * .05, .006, .002), (q * .10, -.02, -.022), (q * .135, -.035, .018)], .020, m, g, [1, 1.15, .7, .2]) for q in (1, -1)]; return g
def phones(p): g = empty((0, 0, 0), p['head']); m = mat('hph', '#20242a', .35, coat=.5); tube([(.175 * math.sin(a), -.01, .18 + .195 * math.cos(a)) for a in [-1.5 + .25 * i for i in range(13)]], .016, m, g); [(cyl(.062, .05, (q * .178, .0, .16), mat('hpc', '#ffb02e', .4, coat=.5), parent=g, rot=(0, pi / 2, 0)), cyl(.05, .07, (q * .178, .0, .16), m, parent=g, rot=(0, pi / 2, 0))) for q in (1, -1)]; return g
def chicken():
    """White hen in a bubble helmet; faces +X."""
    g = empty(); w = mat('hen', '#fffaf0', .8, sheen=.6, bump=.6, bump_scale=18); rd, yl = mat('comb', '#e0302a', .5, coat=.3), mat('bk', '#ffb02e', .4, coat=.3); o = blob([((0, 0, .34), (.20, .15, .16)), ((-.17, 0, .42), (.11, .09, .12)), ((-.25, 0, .50), (.06, .06, .09)), ((.12, 0, .44), (.10, .09, .12)), ((.15, 0, .60), (.065, .065, .11)), ((.16, 0, .70), (.080, .075, .080))], .014, 6, 'hen'); o.data.materials.append(w); o.parent = g
    [ball((.030, .016, .038), (.13 + .035 * k, 0, .785 - .008 * abs(k)), rd, g, seg=14) for k in (-1, 0, 1)]; lathe([(.030, 0), (.0, .075)], yl, (.225, 0, .70), g).rotation_euler = (0, pi / 2, 0); ball((.016, .016, .030), (.225, 0, .645), rd, g, seg=12); [(ball(.020, (.195, q * .058, .725), mat('eyew', '#ffffff', .12, coat=1), g, seg=14), ball(.012, (.203, q * .070, .727), mat('pupil', '#15121a', .1, coat=1), g, seg=10), ball((.13, .035, .085), (-.02, q * .15, .37), w, g, (0, .2, 0), 24)) for q in (1, -1)]; L = []
    for q in (1, -1): l = empty((0, q * .065, .22), g); tube([(0, 0, 0), (.0, 0, -.19)], .012, yl, l); [tube([(0, 0, -.19), (.07, k * .035, -.205)], .010, yl, l) for k in (-1, 0, 1)]; L.append(l)
    h = ball(.185, (.155, 0, .70), visor(), g); _torus(.115, .022, (.14, 0, .535), mat('ring', '#d8dee6', .2, .8), g); return g, L
# ---------- props ----------
class Dish:
    """A big dish on a stand. tilt 0 points at the camera, pi/2 straight up."""
    def __init__(s, x=1.1, y=5.0, r=1.35):
        st = mat('dwh', '#eef2f6', .4, coat=.3); dk = mat('dst', '#5a6472', .4, .5); s.g = empty((x, y, 0)); [tube([(.55 * math.cos(a), .55 * math.sin(a), 0), (0, 0, 1.35)], .05, dk, s.g) for a in (.5, 2.6, 4.7)]; cyl(.13, .5, (0, 0, 1.35), dk, parent=s.g); s.h = empty((0, 0, 1.65), s.g); d = empty((0, 0, 0), s.h); d.rotation_euler.x = pi / 2; P = [(r * k / 14, .42 * r * (k / 14) ** 2) for k in range(15)]; lathe(P + [(a * .995, b + .03) for a, b in P[::-1]], st, (0, 0, .10), d, 72); _torus(r, .030, (0, 0, .42 * r + .12), mat('drm', '#e0453a', .4, coat=.4), d); [tube([(r * .8 * math.cos(a), r * .8 * math.sin(a), .42 * r * .64 + .12), (0, 0, r * .95)], .016, dk, d) for a in (.5, 2.6, 4.7)]; ball(.085, (0, 0, r * .95), mat('fdh', '#ffb02e', .4, coat=.4), d); ball(.13, (0, 0, .0), dk, d); s.tip = empty((0, 0, r * .95), d); s.d = d
        s.lm = mat('led', '#ff3a2a', .3, emit=.3); s.led = ball(.055, (0, 0, r * 1.05), s.lm, d, seg=16)
    def aim(s, tilt, yaw=0): s.h.rotation_euler = (-tilt, 0, yaw)
def yard(dusk=False, flowers=True, snow=False):
    if dusk: sky('#101c4a', '#3a4a98', '#f0a080', .6, .5); R = RR(3); m = mat('st', '#ffffff', emit=5); boxes([((q, q, q), (x, 300, z)) for x, z, q in ((R.uniform(-130, 130), R.uniform(25, 190), R.uniform(.5, 1.3)) for _ in range(150))], m); sun((1.0, .2, -.7), 1.6, '#ffc8a0', .05); area((-1.5, -2, 4), (0, 3, 1), 3, 150, '#c0c8ff'); bpy.context.scene.view_settings.exposure = .9
    else: sky('#3f8fe0', '#a8d4f2', '#f4efe0', .95); sun((.80, .25, -.55), 4.0, '#ffeccb', .02); bpy.context.scene.view_settings.exposure = .8
    box((80, 90, .2), (0, 20, -.1), mat('snwg' if snow else 'lwn', '#f4f8ff' if snow else '#74b048', .95, vary=.3 * (not snow), bump=.5, bump_scale=6)); w = mat('fnc', '#fff8ea', .7); boxes([((.16, .05, 1.0), (-7 + .22 * i, 9.0, .5)) for i in range(64)] + [((14.2, .05, .10), (0, 9.05, z)) for z in (.3, .78)], w)
    hw = mat('hsw', '#f0c46a', .8); box((5, 4, 3.0), (-5.0, 12.5, 1.5), hw); rf = mat('rof2', '#b8503a', .8, bump=.3); [box((3.3, 4.8, .18), (-5.0 + q * 1.35, 12.5, 3.75), rf, (0, q * .58, 0)) for q in (1, -1)]; box((1.1, .1, 1.1), (-4.1, 10.48, 1.6), mat('wly', '#ffe2a0' if dusk else '#9fd0ee', .2, emit=1.8 if dusk else .2)); [box(q, (-4.1 + a, 10.44, 1.6 + b), w) for q, a, b in (((1.25, .06, .1), 0, .58), ((1.25, .06, .1), 0, -.58), ((.1, .06, 1.2), .58, 0), ((.1, .06, 1.2), -.58, 0), ((.05, .06, 1.1), 0, 0))]
    [(cyl(.22, 2.4, (x, y, 1.2), mat('trk', '#7a5234', .9)), [ball((q, q, q * .9), (x + a, y + b, 2.9 + c), mat('lf', '#4f9a3a', .9, bump=.9, bump_scale=5, vary=.3), seg=24) for a, b, c, q in ((0, 0, .3, 1.1), (.8, 0, 0, .8), (-.8, .1, .0, .85), (.1, 0, 1.0, .8))]) for x, y in ((4.6, 12.5), (8.5, 14))]
    if flowers and not snow: R = RR(8); [ball((.05, .05, .04), (R.uniform(-3, 3), R.uniform(2.4, 8.6), .05), mat('fl%d' % (i % 3), ('#ffd23f', '#ff7ab0', '#ffffff')[i % 3], .7), seg=10) for i in range(50)]
def bubble(w=1.0, h=.6, s=None, size=.25, col='#ffffff', tcol='#e0453a', glow=.25, tail=-1):
    g = empty(); m = mat('bub' + col, col, .5, emit=glow); box((w, .10, h), (0, 0, 0), m, parent=g, bevel=.045); ball((w * .5, .055, h * .55), (0, 0, 0), m, g); o = lathe([(.11, 0), (0, .28)], m, (tail * w * .22, 0, -h * .42), g); o.rotation_euler = (pi, tail * -.35 * -1, 0); o.scale.y = .45; s and text(s, size, (0, -.075, .0), mat('btx' + tcol, tcol, .6), parent=g, depth=.012); return g
def lawn(x=-.35, y=2.6): g = empty((x, y, 0)); f, m = mat('chrm', '#dfe6ea', .2, .9), mat('lch', '#2fa8a0', .7, sheen=.3); [box((.56, .075, .02), (0, -.30 + .10 * i, .46), m, parent=g, bevel=.006) for i in range(7)]; [box((.56, .02, .075), (0, .34 + .030 * i, .52 + .095 * i), m, (-.3, 0, 0), g, .006) for i in range(6)]; [tube([(q * .29, -.32, 0), (q * .29, -.32, .46), (q * .29, .34, .46), (q * .29, .52, 1.06)], .016, f, g) for q in (1, -1)]; [tube([(q * .29, .34, 0), (q * .29, .30, .46)], .016, f, g) for q in (1, -1)]; return g
def seated(p, x=-.35, y=2.55, yaw=0): cam_face(p, x, y, -.32, yaw); sit(p, .10, -1.35, 1.45)
# ---------- shots ----------
def s_laugh():
    """He can't breathe."""
    space(); planet(); z = alien(); H_ = [text('HA', .22, (0, 0, -9), mat('hat', '#ffe27a', .4, emit=1.2), depth=.02) for _ in range(5)]; cam = Cam(33)
    def f(t, T):
        zpose(z, t, 1, (.5, .9)); z['root'].location = (.05 * math.sin(t * 9), 0, .05 * abs(math.sin(t * 12))); z['root'].rotation_euler = (0, .14 * math.sin(t * 6), 0)
        for i, o in enumerate(H_): v = (t * .9 + i * .2) % 1; q = (-1) ** i; o.location = (q * (.42 + .45 * v), -.1, .75 + .75 * v); o.rotation_euler = (pi / 2, q * .3, 0); k = math.sin(pi * v); o.scale = (.001 + k,) * 3
        cam.put(lerp((.3, -3.5, .9), (.0, -2.9, .75), ease(t / T)), (0, 0, .42), None, .012, t)
    return f
def s_falls():
    """Off he goes."""
    space(); planet(); z = alien(); cam = Cam(33)
    def f(t, T):
        zpose(z, t, 1, (.9, 1.1)); a = .9 * ease(t / .9) ** 1.5 if t < .9 else .9; r = 1.3
        if t < .75: u = (t / .75) ** 1.6 * 1.0; z['root'].location = (r * math.sin(u), 0, r * math.cos(u) - r); z['root'].rotation_euler = (0, u + .3 * u, 0)
        else: v = t - .75; z['root'].location = (r * math.sin(1.0) + .42 * v, -.30 * v, r * math.cos(1.0) - r + .34 * v - .15 * v * v); z['root'].rotation_euler = (.6 * v, 1.3 + 2.6 * v, 0)
        cam.put(lerp((.3, -3.9, .7), (1.1, -4.3, .35), ease(t / .9)), lerp((.1, 0, .25), (1.15, 0, .05), ease(t / .9)), None, .010, t)
    return f
def s_old():
    """A joke with a birthday."""
    space(); b = bubble(1.35, .78, 'HA', .46); cn = []; fl = []
    for i in range(4): c = mat('cd%d' % i, ('#5ac8ff', '#ffd23f', '#ff7ab0', '#7adf7a')[i], .5); cyl(.032, .26, (-.36 + .24 * i, 0, .50), c, parent=b); fl.append(ball((.030, .030, .058), (-.36 + .24 * i, 0, .69), mat('flm', '#ffc03a', .5, emit=6), b, seg=16))
    pt((0, -.6, .9), 20, '#ffd8a0', .3); w = mat('web', '#ffffff', .6, emit=.3); [tube([(.46, -.085, .30), (.46 + .17 * math.cos(a), -.075, .30 + .17 * math.sin(a) * .8)], .004, w, b) for a in (0, .8, 1.6, 2.4, 3.2, 4.0, 4.8, 5.6)]; [tube([(.46 + r * math.cos(a), -.082, .30 + r * math.sin(a) * .8) for a in [.8 * i for i in range(9)]], .0035, w, b) for r in (.06, .11, .155)]; cam = Cam(33)
    def f(t, T): b.location = (0, 0, .04 * math.sin(t * 3)); b.rotation_euler = (0, .08 * math.sin(t * 2.4), .2 * math.sin(t * 1.5)); [setattr(o, 'scale', (1, 1, 1 + .25 * math.sin(t * 21 + i * 2))) for i, o in enumerate(fl)]; cam.put(lerp((.4, -3.2, .5), (.0, -2.5, .25), ease(t / T)), (0, 0, .16), None, .006, t)
    return f
def s_timing():
    """Tap, tap. Is this on?"""
    yard(); D = Dish(1.25, 6.2); p = leo('happy'); g = empty((.0, 2.25, 0)); cyl(.17, .03, (0, 0, .015), mat('chrm', '#dfe6ea', .2, .9), parent=g); cyl(.014, 1.18, (0, 0, .6), mat('chrm', '#dfe6ea', .2, .9), parent=g); ball((.05, .05, .065), (0, .0, 1.23), mat('mic', '#3a3f4a', .4, .6, bump=1, bump_scale=90), g); box((1.5, 1.1, .16), (0, 2.7, .08), mat('crt2', '#b8783f', .7, bump=.3, bump_scale=5), bevel=.02); cam = Cam(33)
    def f(t, T): D.aim(.5, .4); stand(p); cam_face(p, 0, 2.75, .16, 0); k = abs(math.sin(t * 9)) * (t < .9); arm(p, 1, 1.5, -.28 + .05 * k, .55 + .25 * k); u = ease((t - 1.0) / .25); arm(p, 0, .4 + .5 * u, .35 + .35 * u, 1.2 * u + .3); p['head'].rotation_euler = (.05, .12 * u, .06 * math.sin(t * 5)); blink_p(p, t, (.5, 1.5)); cam.put(lerp((.3, -.6, 1.55), (.05, -.15, 1.55), ease(t / T)), (0, 2.7, 1.38), None, .006, t)
    return f
def s_best():
    """He wrote it himself."""
    yard(); D = Dish(1.5, 6.4); p = leo('happy'); c = empty(); box((.36, .006, .26), (0, 0, 0), mat('crd', '#fffdf6', .8), parent=c, bevel=.003); text('BEST JOKE', .050, (0, .006, .055), mat('btx#e0453a', '#e0453a', .6), rot=(pi / 2, 0, pi), parent=c, depth=.002); text('ON EARTH', .050, (0, .006, -.03), mat('btx#e0453a', '#e0453a', .6), rot=(pi / 2, 0, pi), parent=c, depth=.002); cam = Cam(33)
    def f(t, T): D.aim(.5, .5); stand(p); u = ease((t - 1.25) / .3); cam_face(p, -.15, 2.7, .03 + .05 * abs(math.sin(t * 13)) * (t < 1.2), 0); arm(p, 0, 1.25, -.25, .9 - .6 * u); arm(p, 1, lerp(1.25, 2.8, u), lerp(-.25, -.2, u), lerp(.9, .2, u)); h = hnd(p, 0, (0, .04, -.30)); c.location = (h.x - .12 * (1 - u), h.y - .04, h.z + .10); c.rotation_euler = (0, 0, pi * u); p['head'].rotation_euler = (.12 * (1 - u) + .10 * math.sin(t * 15) * (t < 1.2), .08 * math.sin(t * 6), -.1 * (1 - u)); blink_p(p, t, (.4, .8, 1.9)); cam.put(lerp((.3, -.35, 1.45), (.0, .05, 1.50), ease(t / T)), (-.02, 2.7, 1.36), None, .006, t)
    return f
def s_dish():
    yard(True); D = Dish(.25, 5.0, 1.55); p = leo('happy'); cam = Cam(32)
    def f(t, T): u = ease(t / 1.1); D.aim(lerp(.0, 1.05, u), lerp(-.7, .15, u)); stand(p); cam_face(p, -.95, 4.6, .03, pi - .9); [arm(p, i, 1.5 + .12 * math.sin(t * 9 + i), -.1, .5) for i in (0, 1)]; p['head'].rotation_euler = (-.25 * u, 0, 0); cam.put(lerp((-.6, -1.2, 1.2), (-.2, -1.9, 1.0), ease(t / T)), (.05, 5, 1.85), None, .008, t)
    return f
def s_star():
    """That one."""
    sky('#0c1540', '#26357a', '#8a6a98', .6, .5); R = RR(4); m = mat('st', '#ffffff', emit=5); boxes([((q, q, q), (x, 300, z)) for x, z, q in ((R.uniform(-130, 130), R.uniform(-60, 220), R.uniform(.5, 1.4)) for _ in range(260))], m); g = empty((6, 290, 100)); ss = mat('bst', '#fff2b8', emit=12); [ball((9 * k, .6, .55 * k), (0, 0, 0), ss, g, (0, a, 0), 20) for a, k in ((0, 1), (pi / 2, 1), (pi / 4, .55), (-pi / 4, .55))]; ball(2.0, (0, 0, 0), ss, g, seg=20); D = Dish(-.3, 7.5, 1.5); area((-2, -1, 4), (0, 6, 1), 3, 300, '#c0c8ff'); R_ = _torus(1, .03, (6, 285, 100), mat('rng', '#ffd23f', .5, emit=2.5), None, (pi / 2, 0, 0)); cam = Cam(31)
    def f(t, T): D.aim(2.9, .1) if 0 else D.aim(1.35, .05); k = 1 + .25 * math.sin(t * 9); g.scale = (k,) * 3; r = 17 * ease((t - .35) / .25) * (1 + .15 * bl(t - .6, .1)); R_.scale = (max(.01, r),) * 3; cam.put(lerp((0, .2, 1.1), (.05, .7, 1.1), ease(t / T)), lerp((.2, 20, 5.6), (.4, 20, 6.4), ease(t / T)), None, .005, t)
    return f
def s_send():
    """Big red button."""
    yard(True); D = Dish(.55, 5.2, 1.4); D.aim(1.0, .2); g = empty((-.15, 1.75, 0)); box((.72, .50, .95), (0, 0, .475), mat('cns', '#3f6fa8', .4, coat=.5), parent=g, bevel=.03); tp = empty((0, -.02, .97), g); tp.rotation_euler.x = .45; box((.74, .55, .05), (0, 0, 0), mat('cn2', '#dfe6ec', .4, coat=.3), parent=tp, bevel=.015); cyl(.145, .05, (0, .02, .035), mat('chrm', '#dfe6ea', .2, .9), parent=tp); b = cyl(.115, .09, (0, .02, .085), mat('redb', '#f0281e', .25, coat=1, emit=.4), parent=tp); text('SEND', .105, (0, -.19, .03), mat('ink', '#23262f', .8), rot=(0, 0, 0), parent=tp, depth=.004); p = leo('happy'); bm = [cyl(.05, 1.2, (0, 0, 1.6 + 2.2 * i), mat('bem', '#8af0ff', .5, emit=6), parent=D.d) for i in range(9)]; cam = Cam(33)
    def f(t, T): stand(p); cam_face(p, -.42, 2.45, .03, -.35 + .2); u = ease((t - .3) / .18) * (1 - .5 * ease((t - .7) / .2)); arm(p, 0, lerp(2.3, 1.12, u), -.22, .15); arm(p, 1, .4, .2, .9); b.location.z = .085 - .045 * (u > .9); p['head'].rotation_euler = (.15, 0, -.1); blink_p(p, t, (.15, 1.2)); v = t - .55; [(setattr(o.location, 'z', 1.5 + ((v * 14 + 2.2 * i) % 20)), setattr(o, 'hide_render', v < 0 or 1.5 + ((v * 14 + 2.2 * i) % 20) > 1.5 + v * 16)) for i, o in enumerate(bm)]; cam.put(lerp((.35, -1.1, 1.9), (.15, -1.3, 1.85), ease(t / T)), lerp((-.1, 1.9, 1.15), (.1, 3, 1.55), ease((t - .5) / .5)), None, .006 + .03 * bl(t - .55, .15), t)
    return f
def s_why():
    """Why indeed."""
    space(); c, L = chicken(); R = RR(6); ms = [mat('gx%d' % i, k, emit=e) for i, (k, e) in enumerate((('#a8c0ff', 3), ('#ffb0e0', 3), ('#fff0c8', 5)))]; g = empty((.2, 7, 1.0)); g.rotation_euler = (1.0, .25, 0); B = [[], [], []]
    for i in range(1500): a = (i % 2) * pi + 5.2 * (r := R.random() ** .6) + R.gauss(0, .28); q = R.uniform(.012, .035); B[2 if r < .22 else i % 4 == 0].append(((q, q, q), (3.0 * r * math.cos(a), 3.0 * r * math.sin(a), R.gauss(0, .10) * (1.1 - r))))
    [boxes(b, m, g) for b, m in zip(B, ms) if b]; ball((.45, .45, .25), (0, 0, 0), ms[2], g); w = mat('wht', '#ffffff', .6, emit=.5); boxes([((.16, .75, .03), (-1.9 + .32 * i, 0, 0)) for i in range(13)], w); cam = Cam(33); area((.5, -3, 2), (0, 0, .5), 2, 90, '#fff0e0')
    def f(t, T): x = lerp(-.72, .55, t / T); k = math.sin(t * 14); c.location = (x, 0, .035 + .03 * abs(k)); c.rotation_euler = (.0, .05 * k, -.28); [setattr(l.rotation_euler, 'y', (1, -1)[i] * .6 * k) for i, l in enumerate(L)]; g.rotation_euler.z = -.15 * t; cam.put(lerp((.2, -2.6, .8), (.05, -2.35, .75), ease(t / T)), lerp((-.12, 0, .52), (.1, 0, .55), t / T), None, .006, t)
    return f
def s_light():
    """Past everything we know."""
    space(); b = bubble(.9, .52, 'WHY DID', .17, glow=.5); P = [(ball(r, (x, y, z), mat('pl%d' % i, c, .7, bump=.3, bump_scale=3, vary=.35), seg=64), i) for i, (x, y, z, r, c) in enumerate(((-3.2, 7, 1.6, 1.0, '#c8502f'), (3.4, 15, -1.2, 2.6, '#d8a468'), (-5.0, 24, -1.5, 2.2, '#e8cf92'), (4.2, 33, 3.5, 1.6, '#8adfe6'), (-3.5, 42, 2.5, 1.6, '#3f6ff0')))]; r = _torus(3.4, .42, (-5.0, 24, -1.5), mat('rngs', '#d8c49a', .8), None, (.35, .3, 0)); r.scale.z = .06; R = RR(9); S = [(box((.012, 1.6, .012), (0, 0, -99), mat('stk', '#bfe8ff', emit=4)), R.uniform(-4, 4), R.uniform(-3, 5), R.random()) for _ in range(70)]; pt((.0, .2, 1.2), 25, '#bfe8ff', .3); cam = Cam(28)
    def f(t, T):
        y = 2.0 + 15 * t; b.location = (.06 * math.sin(t * 12), y, .55 + .05 * math.sin(t * 9)); b.rotation_euler = (0, .07 * math.sin(t * 8), 0)
        for o, x, z, q in S: o.location = (x * 1.2 + (.6 if x > 0 else -.6), y - 4 + ((q * 24 - t * 26) % 24), z)
        cam.put((lerp(.5, -.3, t / T), y - 3.3, 1.05), (0, y + 2, .75), None, .012, t)
    return f
def s_fast():
    """Left behind."""
    space(); b = bubble(.9, .52, 'WHY DID', .17, glow=.5); k = empty(); w, rd = mat('rkt', '#f4f6fa', .3, coat=.6), mat('rkr', '#e0453a', .35, coat=.5); lathe([(0, -.0), (.20, 0), (.26, .35), (.24, .8), (.13, 1.15), (0, 1.35)], w, parent=k); lathe([(.135, 1.14), (0, 1.36)], rd, parent=k); [ball((.03, .17, .26), (.26 * math.cos(a), .26 * math.sin(a), .12), rd, k, (0, 0, a + pi / 2), 20) for a in (0, pi / 2, pi, 3 * pi / 2)]; cyl(.10, .06, (0, -.235, .80), mat('ptl', '#5ac8ff', .1, coat=1, emit=.3), parent=k, rot=(pi / 2, 0, 0)); fl = ball((.13, .13, .38), (0, 0, -.25), mat('flm', '#ffb03a', .5, emit=7), k); k.scale = (1.1,) * 3; cam = Cam(33)
    def f(t, T): k.location = (-.35 + .25 * t, 0, .15 + .03 * math.sin(t * 9)); k.rotation_euler = (0, pi / 2 - .08, 0); fl.scale = (1, 1, 1 + .3 * math.sin(t * 50)); b.location = (-3.4 + 7.5 * t, -.55, .95 - .1 * t); b.rotation_euler = (0, .12, 0); cam.put((.05, -4.4, .8), (.2, 0, .55), None, .015, t)
    return f
def s_still():
    """A very long dotted line."""
    space(); b = bubble(.62, .36, 'WHY', .15, glow=.5); pt((-1.15, -1, .9), 30, '#ffe0a0', .3); s0 = ball(.30, (-1.02, 0, .0), mat('snn', '#ffc23a', .5, emit=2.2)); s1 = ball(.24, (.98, 0, 1.55), mat('snr', '#ff8a5a', .5, emit=2.0)); A, B_ = Vector((-.70, 0, .22)), Vector((.72, 0, 1.33)); m = mat('dot', '#ffffff', emit=2); [ball(.016, tuple(A.lerp(B_, i / 24)), m, seg=10) for i in range(25)]; Y = []
    for i in range(1, 5): v = A.lerp(B_, i / 4.25); e = empty(tuple(v)); _torus(.055, .012, (0, 0, 0), mat('ym', '#ffd23f', emit=2), e, (pi / 2, 0, 0)); text(str(i), .20, (.15, 0, -.16), mat('ymt', '#ffd23f', emit=1.5), parent=e, depth=.01); Y.append(e)
    text('SUN', .15, (-1.02, -.02, -.47), mat('ymt', '#ffd23f', emit=1.5), depth=.01); text('NEAREST STAR', .105, (.80, -.02, 1.95), mat('ymt', '#ffd23f', emit=1.5), depth=.01); cam = Cam(33)
    def f(t, T): u = min(1, t / 2.35); v = A.lerp(B_, u); b.location = (v.x - .10, -.1, v.z + .32 + .02 * math.sin(t * 12)); b.rotation_euler = (0, .06 * math.sin(t * 7), 0); [setattr(e, 'scale', (1 + .5 * bl(u - i / 4.25, .06),) * 3) for i, e in enumerate(Y, 1)]; cam.put(lerp((.15, -4.6, .9), (.0, -4.3, .8), t / T), (0, 0, .75), None, .004, t)
    return f
def wait_(snow=False, face='happy', dish=(.95, .2), y=6.0, x=1.2): yard(snow=snow); D = Dish(x, y); D.aim(*dish); p = leo(face); lawn(); return p, D
def s_waits():
    p, D = wait_(face='sad'); cam = Cam(33)
    def f(t, T): seated(p); [arm(p, i, .75, .02, 1.15) for i in (0, 1)]; p['head'].rotation_euler = (.0, .12 * math.sin(t * 2), .5 * math.sin(t * 2.5)); p['knees'][0].rotation_euler.x = -1.35 + .2 * abs(math.sin(t * 14)); blink_p(p, t, (.45,)); cam.put(lerp((.35, -1.0, 1.25), (.2, -.8, 1.25), t / T), (-.02, 2.7, 1.12), None, .006, t)
    return f
def s_guitar():
    p, D = wait_(); g = empty(); w = mat('gtr', '#d8823a', .3, coat=.7, vary=.1); [cyl(r, .09, (x, 0, 0), w, parent=g, rot=(pi / 2, 0, 0)) for x, r in ((-.02, .17), (-.20, .215))]; cyl(.060, .094, (-.06, 0, 0), mat('hol', '#2a160c', .9), parent=g, rot=(pi / 2, 0, 0)); box((.52, .05, .055), (.38, -.03, 0), mat('nck', '#5a3420', .5), parent=g, bevel=.01); box((.13, .05, .09), (.69, -.02, 0), w, parent=g, bevel=.015); [tube([(-.24, -.058, z), (.70, -.062, z)], .0016, mat('sts', '#f4f4f4', .3, .8), g) for z in (-.018, -.006, .006, .018)]; N = [(ball((.045, .03, .035), (0, 0, -9), mat('nt', '#3a2a8a', .5), None, seg=16), i) for i in range(4)]; [tube([(.04, 0, .01), (.04, 0, .19), (.10, 0, .14)], .009, mat('nt', '#3a2a8a', .5), o) for o, i in N]; cam = Cam(33)
    def f(t, T):
        seated(p); g.location = (-.38, 2.20, .80); g.rotation_euler = (0, -.22, 0); arm(p, 1, .55, .15, 1.55 + .28 * math.sin(t * 22)); arm(p, 0, .95, .30, .75); p['head'].rotation_euler = (.1 * math.sin(t * 11), .10 * math.sin(t * 5.5), 0); blink_p(p, t, (.3,))
        for o, i in N: v = (t * .9 + i * .25) % 1; o.location = (-.95 + .2 * math.sin(v * 7 + i), 2.2, 1.0 + 1.0 * v) if i % 2 else (.35 + .2 * math.sin(v * 7 + i), 2.2, 1.0 + 1.0 * v)
        cam.put(lerp((.25, -1.0, 1.25), (.1, -.8, 1.25), t / T), (-.10, 2.7, 1.14), None, .006, t)
    return f
def s_grows():
    p, D = wait_(); m = stache(p); cam = Cam(33)
    def f(t, T): seated(p); k = .05 + 1.5 * ease((t - .1) / .6) * (1 + .15 * bl(t - .7, .1)); m.scale = (k, min(1.1, k), k); u = ease((t - .55) / .2); arm(p, 0, lerp(.75, 1.55, u), -.1, lerp(1.1, 1.75, u)); arm(p, 1, .75, .02, 1.15); p['head'].rotation_euler = (-.05, .1 * u, .1); blink_p(p, t, (.35, .9)); cam.put(lerp((.15, .45, 1.28), (.0, .85, 1.28), ease(t / T)), (-.34, 2.6, 1.22), None, .005, t)
    return f
def s_loses():
    """It walked off."""
    p, D = wait_(face='sad'); m = stache(p); m.scale = (1.5, 1.1, 1.5); m.parent = None; cam = Cam(33)
    def f(t, T):
        seated(p); bpy.context.view_layer.update(); h = p['head'].matrix_world @ Vector((0, .165, .088)); v = max(0, t - .35); m.scale = (1.9, 1.5, 1.9); m.rotation_euler = (0, .9 * v + .3 * math.sin(t * 26) * (v > 0), pi); m.location = (h.x + .9 * v * v + .15 * v, h.y - .15 * min(1, v * 3), h.z + .55 * v - .25 * v * v + .05 * math.sin(t * 20) * (v > 0)); u = ease((t - .6) / .2); arm(p, 0, lerp(.75, 1.9, u), .25, lerp(1.1, .3, u)); arm(p, 1, .75, .02, 1.15); p['head'].rotation_euler = (-.1 * u, 0, -.55 * ease((t - .4) / .4)); blink_p(p, t, (.3,)); cam.put(lerp((.1, .3, 1.30), (.05, .1, 1.35), ease(t / T)), (-.14, 2.6, 1.28), None, .005, t)
    return f
def zset(): space(); planet(); g = empty((.62, .12, -.16)); g.rotation_euler = (0, .42, 0); tube([(0, 0, 0), (0, 0, .5)], .025, mat('pst', '#7a5ac8', .6), g); h = empty((0, 0, .55), g); lathe([(0, 0), (.12, .02), (.22, .08), (.29, .17), (.28, .18), (.2, .10), (0, .03)], mat('zd', '#ffd23f', .35, coat=.6), parent=h); ball(.03, (0, 0, .22), mat('zdt', '#e0453a', .4, emit=.6), h, seg=14); tube([(0, 0, .02), (0, 0, .22)], .008, mat('pst', '#7a5ac8', .6), h); return alien(), h
def s_hears():
    """Somebody out there is listening."""
    z, h = zset(); R_ = [_torus(1, .03, (0, 0, -9), mat('snd', '#8af0ff', .5, emit=3), None, (pi / 2, 0, 0)) for _ in range(3)]; cam = Cam(33)
    def f(t, T):
        h.rotation_euler = (.5, .1 * math.sin(t * 3), 0); zpose(z, t, 0, (.5 * ease((t - .5) / .3), .2), .15 + .5 * ease((t - 1.2) / .2), (.4, 1.1), .12 * ease((t - .5) / .3), .25 * ease((t - .5) / .3)); z['root'].location = (-.12, 0, 0)
        for i, o in enumerate(R_): v = (t * 1.1 + i / 3) % 1; r = .55 * (1 - v) + .03; o.location = (.86, -.05, .46); o.scale = (r, r, r); o.hide_render = v > .96
        cam.put(lerp((.4, -3.2, .85), (.1, -2.6, .7), ease(t / T)), (.12, 0, .52), None, .006, t)
    return f
def s_ha():
    z, h = zset(); b = text('HA', .55, (-.05, -.1, 1.55), mat('hat', '#ffe27a', .4, emit=1.2), depth=.03); cam = Cam(33)
    def f(t, T): h.rotation_euler = (.5, 0, 0); zpose(z, t, 1, (.9, .9)); z['root'].location = (-.12, 0, .08 * abs(math.sin(t * 13))); k = ease(t / .15) * (1 + .15 * math.sin(t * 24)); b.scale = (max(.001, k),) * 3; cam.put((.1, -2.9 + .3 * t, .85), (.0, 0, .82), None, .012, t)
    return f
def s_reply():
    z, h = zset(); b = bubble(.62, .38, '?', .30, '#ffd9ec', '#c23f86', .35); cam = Cam(33)
    def f(t, T): h.rotation_euler = (-.2, .35, 0); zpose(z, t, 0, (.3, 1.0 + .2 * math.sin(t * 9)), .35 + .6 * abs(math.sin(t * 13)) * (t < .7), (.5,), .1, .2); z['root'].location = (-.12, 0, 0); v = max(0, t - .35); k = ease(v / .2); b.scale = (max(.001, k),) * 3; b.location = (.62 + .8 * v * v, -.25, .95 + 1.5 * v * v + .1 * v); b.rotation_euler = (0, .25 * math.sin(t * 9), 0); cam.put(lerp((.25, -3.0, .8), (.2, -3.1, 1.0), ease(t / T)), lerp((.15, 0, .6), (.25, 0, .85), ease(t / T)), None, .006, t)
    return f
def s_four():
    """Snow. Again."""
    p, D = wait_(snow=True, face='sad'); R = RR(3); S = [(ball(.030, (0, 0, -9), mat('flk', '#ffffff', .9, emit=.4), seg=8), R.uniform(-2, 2.4), R.uniform(.6, 6), R.random()) for _ in range(110)]; c = ball((.19, .19, .09), (0, -.02, .34), mat('snc', '#ffffff', .9, bump=.6), p['head']); [ball((.07, .09, .035), (q * .195, 0, .50), mat('snc', '#ffffff', .9, bump=.6), p['body'], seg=20) for q in (1, -1)]; ball((1.1, .5, .16), (1.2, 5.4, .1), mat('snc', '#ffffff', .9, bump=.6)); cam = Cam(33)
    def f(t, T):
        seated(p); q = .02 * math.sin(t * 55); [arm(p, i, .9, -.35, 1.7 + q * 2) for i in (0, 1)]; p['root'].location.x += q; p['head'].rotation_euler = (.1, q * 2, 0); blink_p(p, t, (.5,))
        for o, x, y, k in S: o.location = (x + .15 * math.sin(t * 2 + k * 9), y, 3.2 * (1 - ((t * .35 + k) % 1)))
        cam.put(lerp((.35, -1.0, 1.25), (.2, -.8, 1.25), t / T), (-.02, 2.7, 1.12), None, .006, t)
    return f
def old(p):
    """Eight and a half years later: beard, long hair."""
    bigbeard(p['head'], '#2a1a12', .30); o = blob([((0, -.10, .06), (.18, .11, .22)), ((.15, -.02, .03), (.05, .09, .21)), ((-.15, -.02, .03), (.05, .09, .21))], .012, 4, 'lh'); o.data.materials.append(mat('hair', '#2a1a12', .6, bump=.7, bump_scale=45)); o.parent = p['head']; return p
def overgrown(D):
    v, l = mat('vine', '#3f7f34', .8), mat('lef2', '#5aa83f', .8, sheen=.3); R = RR(2)
    for a in (.3, 1.4, 2.5, 3.6, 4.8): P = [(1.38 * math.cos(a + .10 * i + .15 * math.sin(i)), 1.38 * math.sin(a + .10 * i + .15 * math.sin(i)), .66 + .03 * math.sin(i * 2)) for i in range(9)]; tube(P, .022, v, D.d); [ball((.085, .05, .02), (x + R.uniform(-.06, .06), y + R.uniform(-.06, .06), z + .03), l, D.d, (R.uniform(0, 1), R.uniform(0, 1), R.uniform(0, 6)), 10) for x, y, z in P]
    n = mat('nst', '#8a6238', .95, bump=1, bump_scale=25); [_torus(.16 + .01 * k, .035, (0, 0, .24 + .035 * k), n, D.d) for k in range(3)]; b = mat('brd', '#3f8fe0', .7, sheen=.5); g = empty((0, 0, .34), D.d); ball((.085, .11, .08), (0, 0, .05), b, g); ball(.065, (0, .03, .16), b, g); lathe([(.02, 0), (0, .05)], mat('bk', '#ffb02e', .4), (0, .03, .22), g); [ball(.012, (q * .03, .03, .215), mat('pupil', '#15121a', .1, coat=1), g, seg=8) for q in (1, -1)]; return g
def s_older():
    """He did not go inside much."""
    p, D = wait_(face='sad', dish=(.15, -.15), x=1.15, y=5.0); old(p); overgrown(D); c = empty((-.34, 1.86, .74)); cyl(.17, .15, (0, 0, .0), mat('icg', '#fffaf4', .4, coat=.4), parent=c); _torus(.17, .018, (0, 0, .07), mat('icp', '#ff9ab8', .4, coat=.4), c); text('8½', .19, (0, -.17, .17), mat('ymt2', '#ffd23f', .5, emit=.5), parent=c, depth=.014); cyl(.22, .015, (0, 0, -.08), mat('dwh', '#eef2f6', .4, coat=.3), parent=c); w = mat('wed', '#5a9a3a', .9); R = RR(6); [tube([(x, y, 0), (x + R.uniform(-.05, .05), y, .25), (x + R.uniform(-.12, .12), y, R.uniform(.35, .6))], .012, w, None, [1, .8, .2]) for x, y in ((R.uniform(-1.6, 1.8), R.uniform(2.9, 5)) for _ in range(90))]; cam = Cam(33)
    def f(t, T): seated(p); [arm(p, i, .95, -.16, .95) for i in (0, 1)]; c.location.z = .76 + .01 * math.sin(t * 4); p['head'].rotation_euler = (.18 * ease((t - .4) / .4), .06 * math.sin(t * 2), .12 * math.sin(t * 1.7)); blink_p(p, t, (.35, 1.3)); cam.put(lerp((.3, .1, 1.3), (.35, -1.2, 1.45), ease(t / T)), lerp((-.3, 2.6, 1.15), (.12, 2.8, 1.25), ease(t / T)), None, .006, t)
    return f
def s_beeps():
    """Beep."""
    yard(); D = Dish(.0, 4.6, 1.4); D.aim(.0, .0); bd = overgrown(D); D.lm.node_tree; n = next(x for x in D.lm.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); D.led.scale = (2, 2, 2); R_ = [_torus(1, .025, (0, 0, -9), mat('bpr', '#ff5a3a', .5, emit=2.5), None, (pi / 2, 0, 0)) for _ in range(2)]; bt = (1.0, 1.38, 1.76); cam = Cam(33)
    def f(t, T):
        on = max([max(0, 1 - (t - b) / .22) for b in bt if t >= b] + [0]); n.inputs['Emission Strength'].default_value = .2 + 14 * on; D.led.scale = (2 + 1.4 * on,) * 3; D.h.rotation_euler = (0, .02 * on * math.sin(t * 60), .02 * math.sin(t * 50) * on); bd.location.z = .34 + .18 * max(0, math.sin(min(1, max(0, t - 1.02) / .3) * pi)); q = max([b for b in bt if t >= b] + [-9])
        for i, o in enumerate(R_): v = (t - q - .08 * i) / .34; o.location = (0, 3.05, 1.65) if 0 < v < 1 else (0, 0, -9); r = .15 + .6 * max(0, v); o.scale = (r, r, r)
        cam.put(lerp((.5, -1.0, 1.3), (.1, -.1, 1.55), ease(t / T)), (0, 4.4, 1.75), None, .006, t)
    return f
def s_grabs():
    p, D = wait_(face='wow', dish=(.15, -.15), x=1.3, y=5.4); old(p); overgrown(D); h = phones(p); cam = Cam(33)
    def f(t, T): u = ease((t - .15) / .3); seated(p); h.location = (0, 0, .5 * (1 - u)); h.scale = (1.06,) * 3; p['root'].location.z += .10 * ease(t / .2) ; [arm(p, i, lerp(1.9, 2.35, 1 - u), -.02 + .12 * u, lerp(1.0, .5, 1 - u) + .25 * u) for i in (0, 1)]; p['head'].rotation_euler = (-.05, .05 * math.sin(t * 9), 0); blink_p(p, t, (.55,)); cam.put(lerp((.2, .0, 1.35), (.0, .55, 1.38), ease(t / .8)), (-.30, 2.6, 1.28), None, .006, t)
    return f
def s_answer():
    """Three eyes, one question."""
    z, h = zset(); b = bubble(.92, .46, 'WHY?', .27, '#ffffff', '#c23f86', .3, 1); cam = Cam(33)
    def f(t, T): h.rotation_euler = (.3, .2, 0); u = ease((t - .8) / .18); zpose(z, t, 0, (.9 * u, .9 * u), .25 + .55 * abs(math.sin(t * 12)) * (t < 1.25), (.4,), .0, 0); z['root'].location = (-.12, 0, 0); b.location = (-.06, -.1, 1.80); k = u * (1 + .18 * bl(t - .98, .1)); b.scale = (max(.001, k),) * 3; cam.put(lerp((.1, -2.7, .8), (.0, -2.9, 1.0), ease(t / T)), lerp((-.05, 0, .68), (-.05, 0, 1.0), ease((t - .6) / .4)), None, .005, t)
    return f
def s_ohno():
    """No idea. None."""
    p, D = wait_(face='wow', dish=(.15, -.15), x=1.3, y=5.4); old(p); overgrown(D); phones(p).scale = (1.06,) * 3; cam = Cam(33)
    def f(t, T): seated(p); u = ease((t - .25) / .25); [arm(p, i, lerp(.8, 2.45, u), lerp(.0, .10, u), lerp(1.1, 1.35, u)) for i in (0, 1)]; p['body'].rotation_euler.x = -.10 * ease((t - .7) / .5); p['head'].rotation_euler = (.10 * ease((t - .8) / .4), .0, .22 * math.sin(max(0, t - .7) * 7)); blink_p(p, t, (.2, .55, 1.35)); cam.put(lerp((.05, .35, 1.36), (-.15, 1.15, 1.36), ease(t / T)), (-.34, 2.6, 1.28), None, .005, t)
    return f
def s_cta():
    """Still waiting for the punch line."""
    z, h = zset(); g = empty((-.02, -.38, .20)); box((.95, .03, .46), (0, 0, 0), mat('sgw', '#fff6e0', .7), parent=g, bevel=.015); text('STILL', .145, (0, -.02, .10), mat('btx#e0453a', '#e0453a', .6), parent=g, depth=.006); text('WAITING', .145, (0, -.02, -.09), mat('btx#e0453a', '#e0453a', .6), parent=g, depth=.006); cam = Cam(33)
    def f(t, T): h.rotation_euler = (.5 * math.sin(t), .3 * math.sin(t * 1.3), 0); zpose(z, t, 0, (-.3, 1.0 + .35 * math.sin(t * 10) if t > 1.1 else -.3), .35, (.7, 2.3), .05 * math.sin(t * 2), 0); z['root'].location = (-.02, 0, 0); g.rotation_euler = (0, .04 * math.sin(t * 3), 0); cam.put(lerp((.35, -3.2, .8), (.0, -2.8, .7), ease(t / T)), (.02, 0, .56), None, .006, t)
    return f
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
