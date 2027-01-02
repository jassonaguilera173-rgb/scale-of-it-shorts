"""Episode: This Man Had the Hiccups for 68 Years.  Usage: python hiccups.py SHOT OUT_DIR [first] [last] [step] [--draft]
A general farmer, not a likeness. The shotgun is never seen. People face +Y at rest and are turned by pi; the pig faces -Y."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from octopus import pt
from pizza import text
from beards import hnd, cam_face
from meat import farm, day, chicken, prof, gent, table, plate, lab, RR, bl
from mathutils import Matrix
FPS = 24
SHOTS = {'hic': 2.9, 'years': 2.5, 'pig': 1.5, 'farmer': 1.9, 'hog': 2.7, 'lift': 2.05, 'falls': 0.6, 'up': 0.5, 'first': 1.1, 'pass': 2.2, 'forty': 1.75, 'night': 0.85, 'doctor': 1.25, 'bang': 2.2, 'scare': 1.35, 'still': 1.5, 'mail': 2.5, 'cures': 1.25, 'none': 1.2, 'on': 1.9, 'kids': 1.3, 'quiet': 4.8, 'pages': 1.35, 'total': 2.9, 'nobody': 2.8, 'cta': 3.4}
FAST = {'hic', 'lift', 'falls', 'first', 'scare', 'still', 'mail', 'pages'}
# ---------- cast ----------
def charles(old=False, face='happy', hat=True):
    h = '#d8d8dc' if old else '#6a4424'; p = person(skin='#eab08c', hair=h, shirt='#f4ecd8' if not old else '#c8503f', pants='#3f628c', shoes='#4a3222', style='short', face=face, scale=1.0, glasses=old, collar=None); lids(p); d = mat('dnm', '#3f628c', .9, sheen=.3, bump=.4, bump_scale=70); b = p['body']; box((.20, .03, .20), (0, .112, .20), d, (.03, 0, 0), b, .012); [(tube([(q * .085, .118, .29), (q * .10, .09, .44), (q * .10, .0, .53), (q * .09, -.10, .44), (q * .06, -.115, .1)], .018, d, b), ball((.014, .008, .014), (q * .085, .135, .285), mat('brs', '#f0c040', .3, .8), b, seg=10)) for q in (1, -1)]; box((.09, .012, .06), (0, .132, .20), mat('dn2', '#35557c', .9), (.03, 0, 0), b, .005)
    if old: ball((.11, .03, .025), (0, .155, .212), mat('obr', '#e8e8ec', .9), p['head'], seg=14).scale = (0, 0, 0)
    p['hat'] = None
    if hat: g = empty((0, 0, 0), p['head']); s = mat('str', '#e8c878', .9, bump=.8, bump_scale=50); cyl(.29, .016, (0, -.01, .255), s, parent=g); ball((.188, .195, .150), (0, -.01, .262), s, g); cyl(.190, .035, (0, -.01, .280), mat('hbd2', '#c8402f', .8), parent=g); p['hat'] = g
    return p
class Hic:
    """The jolt: body hops, hat follows late, a word pops out."""
    def __init__(s, p, off=(.42, -.12, .36), size=.28, word='HIC!'): s.p, s.off = p, off; s.g = empty(); text(word, size, (0, 0, 0), mat('hct', '#f0281e', .5, emit=.55), parent=s.g, depth=.012)
    def __call__(s, t, times, say=None):
        p = s.p; u = min([t - a for a in times if t >= a] + [9]); j = max(0, math.sin(min(1, u / .20) * pi)); p['root'].location.z += .085 * j; p['body'].scale = (1 - .03 * j, 1 - .03 * j, 1 + .05 * j); p['head'].rotation_euler.x += .28 * bl(u - .07, .12); [setattr(a.rotation_euler, 'y', a.rotation_euler.y + q * -.35 * j) for a, q in zip(p['arms'], (1, -1))]
        if p['hat']: v = max(0, u - .04); z = max(0, 1.9 * v - 6.5 * v * v) if v < .3 else 0; p['hat'].location = (0, 0, z); p['hat'].rotation_euler = (z * .8, z * 1.2, 0)
        bpy.context.view_layer.update(); k = ease(u / .08) * (1 - ease((u - .42) / .12)) * (1 + .25 * bl(u - .1, .06)); s.g.location = p['head'].matrix_world @ Vector((-s.off[0] / 1.28, .10, 0)) + Vector((0, s.off[1], s.off[2] + .10 * min(1, u))); s.g.rotation_euler = (0, -.12, 0); s.g.scale = (max(.001, k),) * 3; return u
def pig(s=1.0):
    """Three hundred and fifty pounds of calm. Faces -Y."""
    m = mat('pgs', '#f0a0a0', .6, sss=.3, sheen=.4, bump=.3, bump_scale=30); d = mat('pgd', '#d87a80', .6, sss=.2); r = empty(name='pig'); r.scale = (s,) * 3; b = empty((0, 0, .62), r); o = blob([((0, .10, 0), (.42, .60, .40)), ((0, -.35, .04), (.34, .32, .34)), ((0, .50, .02), (.34, .28, .34))], .03, 7, 'pgb'); o.data.materials.append(m); o.parent = b; h = empty((0, -.66, .12), b); ball((.255, .24, .245), (0, -.05, 0), m, h); cyl(.125, .16, (0, -.30, -.05), m, .115, h, (pi / 2, 0, 0)); ball((.120, .035, .100), (0, -.385, -.05), d, h); [ball((.022, .012, .034), (q * .042, -.416, -.05), mat('nst', '#8a3a44', .7), h, seg=12) for q in (1, -1)]; E = []
    for q in (1, -1): e = empty((q * .11, -.235, .095), h); E.append(e); ball((.042, .024, .050), (0, 0, 0), mat('eyew', '#ffffff', .12, coat=1), e, (0, 0, q * .4), 20); ball((.022, .012, .028), (0, -.020, 0), mat('pupil', '#15121a', .1, coat=1), e, (0, 0, q * .4), 14)
    ear = [ball((.10, .035, .13), (q * .20, -.03, .22), d, h, (-.5, q * .55, 0), 20) for q in (1, -1)]; mo = ball((.075, .03, .018), (0, -.245, -.165), mat('mth', '#5a2430', .6), h, seg=14); tube([(0, .76, .12), (.07, .84, .16), (0, .86, .24), (-.06, .84, .17), (.02, .90, .15)], .020, d, b); L = []
    for x, y in ((.22, -.38), (-.22, -.38), (.23, .44), (-.23, .44)): l = empty((x, y, -.20), b); L.append(l); tube([(0, 0, .05), (0, 0, -.18), (0, 0, -.34)], .095, m, l, [1.2, 1, .85]); cyl(.082, .09, (0, 0, -.375), mat('hof', '#6a4a44', .5), parent=l)
    return dict(root=r, body=b, head=h, eyes=E, ears=ear, legs=L, mouth=mo)
def prest(p, t, blinks=()): p['head'].rotation_euler = (.02 * math.sin(t * 3), 0, 0); k = max([bl(t - a, .09) for a in blinks] + [0]); [setattr(e, 'scale', (1, 1, 1 - .88 * k)) for e in p['eyes']]; [setattr(e.rotation_euler, 'x', -.5 + .12 * math.sin(t * 7 + i)) for i, e in enumerate(p['ears'])]
def env(i=0): g = empty(); box((.24, .012, .155), (0, 0, 0), mat('env%d' % (i % 3), ('#fff8ea', '#f6e2c0', '#dfeaf4')[i % 3], .9), parent=g, bevel=.003); box((.034, .016, .042), (.090, -.001, .045), mat('stm%d' % (i % 2), ('#e0453a', '#3f8fe0')[i % 2], .8), parent=g); [tube([(q * .118, -.008, .074), (0, -.009, .0)], .0022, mat('efl', '#c8b090', .9), g) for q in (1, -1)]; return g
def copies(bases, n):
    def cp(o, par=None): c = o.copy(); bpy.context.collection.objects.link(c); c.parent = par; [cp(k, c) for k in o.children]; return c
    L = [cp(bases[i % len(bases)]) for i in range(n)]; [setattr(b, 'location', (0, 0, -60)) for b in bases]; return L
# ---------- places ----------
def kitchen(night=False, e=1.0, win=True):
    sky('#4f9fe4', '#bfe4fa', '#fff4dc', .5 * e); bpy.context.scene.view_settings.exposure = .70; w = mat('kwl', '#f6dc9a', .9); box((8, .2, 4), (0, 4.6, 2), w); box((8, .24, 1.0), (0, 4.56, .5), mat('kwn', '#8fc0a0', .8)); box((8, .26, .07), (0, 4.55, 1.02), mat('wht', '#ffffff', .7)); box((.2, 8, 4), (-2.9, 1, 2), w); box((.2, 8, 4), (2.9, 1, 2), w)
    fl = mat('kf0', '#f4ecd8', .5, coat=.3), mat('kf1', '#c8603f', .5, coat=.3); [boxes([((.5, .5, .1), (-3.25 + .5 * i, -2.75 + .5 * j, -.05)) for i in range(14) for j in range(15) if (i + j) % 2 == q], fl[q]) for q in (0, 1)]
    if win: box((1.5, .08, 1.3), (-.95, 4.48, 2.05), mat('wht', '#ffffff', .7)); box((1.32, .09, 1.12), (-.95, 4.47, 2.05), mat('wsk', '#9fdcff', .2, emit=.9)); [box(s, l, mat('wht', '#ffffff', .7)) for s, l in (((.05, .11, 1.12), (-.95, 4.46, 2.05)), ((1.32, .10, .05), (-.95, 4.463, 2.05)))]; [ball((.20, .05, .72), (-.95 + q * .76, 4.40, 2.05), mat('crt', '#e0554a', .9, sheen=.5), seg=20) for q in (1, -1)]; box((1.85, .05, .24), (-.95, 4.38, 2.74), mat('crt', '#e0554a', .9, sheen=.5), bevel=.02)
    cr = mat('stv', '#f8f4ea', .3, coat=.6); box((.95, .7, .92), (1.55, 4.1, .46), cr, bevel=.05); box((.62, .03, .42), (1.55, 3.74, .42), mat('svd', '#3a3f48', .3, coat=.6), bevel=.03); [cyl(.13, .02, (1.55 + q * .22, 4.05, .93), mat('irn', '#33363c', .5)) for q in (1, -1)]; cyl(.10, 2.6, (1.55, 4.3, 2.2), cr); area((.6, -1.6, 3.6), (0, 3.2, 1.0), 2.2, 210 * e, '#fff0d4'); area((-2.3, 1.2, 2.8), (0, 3.2, 1.1), 1.4, 90 * e, '#cfe8ff')
def chair(x, y, g=None): w = mat('chw2', '#a8683a', .6, coat=.3); c = empty((x, y, 0), g); box((.46, .44, .05), (0, 0, .50), w, parent=c, bevel=.015); [cyl(.022, .50, (q * .19, r * .17, .25), w, parent=c) for q in (1, -1) for r in (1, -1)]; [cyl(.022, .62, (q * .20, .20, .82), w, parent=c) for q in (1, -1)]; [box((.40, .025, .07), (0, .21, z), w, parent=c, bevel=.01) for z in (.78, .95, 1.10)]; return c
def seat(p, x, y, z=.50, yaw=0): stand(p); sit(p, .07, -1.5, 1.5); cam_face(p, x, y, z - .83, yaw)
def calendar(top, x=0, y=3, z=1.5, s=1.0): g = empty((x, y, z)); g.scale = (s,) * 3; box((.90, .04, 1.05), (0, 0, 0), mat('ppr', '#fffdf4', .8), parent=g, bevel=.01); box((.90, .05, .26), (0, -.003, .40), mat('redt', '#e0392e', .6), parent=g, bevel=.01); text(top, .33, (0, -.03, -.13), mat('ink', '#1d2440', .8), parent=g, depth=.004); [_torus(.035, .010, (q * .25, -.03, .52), mat('stl', '#d8dee6', .2, .95), g, (0, pi / 2, 0)) for q in (1, -1)]; return g
# ---------- shots ----------
def s_hic():
    """Good morning."""
    kitchen(); chair(0, 3.0); p = charles(True, 'happy', False); H = Hic(p); mg = mug(None, '#3f8fe0') if True else None; table(.0, 2.25, 1.5); mg.location = (.45, 2.15, .81); cam = Cam(36); R = [ball(.014, (0, 0, -9), mat('cof', '#7a4a2a', .3), seg=8) for _ in range(8)]
    def f(t, T):
        seat(p, 0, 2.92); [arm(p, i, .9, .15, 1.0) for i in (0, 1)]; p['head'].rotation_euler = (0, 0, .15 * math.sin(t * 1.5)); blink_p(p, t, (.38, 1.28, 2.2)); u = H(t, (.35, 1.25, 2.2)); mg.location.z = .81 + max(0, .9 * (u - .05) - 5.5 * (u - .05) ** 2) * (u > .05); mg.rotation_euler = (0, .1 * bl(u - .15, .1), 0)
        for i, o in enumerate(R): v = u - .05; o.location = (.45 + .25 * math.cos(i * .8) * v, 2.15 + .2 * math.sin(i * .8) * v, .98 + 1.6 * v - 6 * v * v) if 0 < v < .33 else (0, 0, -9)
        cam.put(lerp((.3, -.8, 1.6), (.03, -.2, 1.5), ease(t / T)), (0, 3, 1.28), None, .006 + .012 * bl(u - .05, .1), t)
    return f
def s_years():
    """That is a lot of calendars."""
    kitchen(win=False); A = calendar('1922', -.0, 3.2, 1.55); B = calendar('1990', 0, 3.30, 1.55); p = charles(True, 'happy', False); H = Hic(p, size=.25, off=(-.02, -.2, .44)); cam = Cam(33)
    def f(t, T): k = ease((t - 1.55) / .5); A.rotation_euler = (-2.6 * k, .25 * k, 0); A.location = (-.28 - .6 * k, 3.2 - .9 * k, 1.60 - .5 * k - 2.5 * max(0, t - 1.8) ** 2); B.location.x = -.28; cam_face(p, .62, 3.0, 0, -.30); stand(p); arm(p, 0, 1.3, .25, .3); arm(p, 1, .1, .1, .2); p['head'].rotation_euler = (0, 0, -.25 + .35 * ease((t - 2.3) / .2)); blink_p(p, t, (1.0, 2.3)); H(t, (.95, 2.25)); cam.put(lerp((.15, -.6, 1.6), (.05, -.3, 1.55), ease(t / T)), (.06, 3, 1.36), None, .006, t)
    return f
def s_pig():
    """Exhibit A."""
    farm(4); g = pig(1.0); ch = chicken(1.15, 3.9, 1.1, pi); cam = Cam(36)
    def f(t, T): prest(g, t, (.5, 1.25)); g['root'].location = (0, 3.0, .03); g['root'].rotation_euler = (0, 0, .25); g['head'].rotation_euler = (.05 * math.sin(t * 9), .12 * math.sin(t * 2), -.2); g['mouth'].scale = (1, 1, 1 + 1.2 * abs(math.sin(t * 9))); cam.put(lerp((.3, -.9, 1.1), (.03, .35, .95), ease(t / T)), (0, 2.9, .78), None, .006, t)
    return f
def s_farmer():
    farm(5); p = charles(); fk = empty(); cyl(.018, 1.5, (0, 0, .75), mat('otk', '#a87c50', .8), parent=fk); [tube([(k * .05, 0, 1.48), (k * .065, -.01, 1.62), (k * .06, -.02, 1.80)], .010, mat('irn', '#5a5f68', .4, .7), fk) for k in (-1, 0, 1)]; box((.16, .02, .02), (0, 0, 1.49), mat('irn', '#5a5f68', .4, .7), parent=fk); C = [chicken(-.85, 2.7, 1.15, pi - .5), chicken(1.0, 3.5, 1.1, pi + .7)]; cam = Cam(33)
    def f(t, T): stand(p); cam_face(p, .05, 3.1, .03, -.1); arm(p, 0, 1.0, .25, 1.1); w = ease((t - .5) / .25); arm(p, 1, lerp(.2, 2.5, w), lerp(.1, -.45 - .2 * math.sin(t * 11), w), lerp(.2, .4, w)); p['head'].rotation_euler = (0, 0, .15 * math.sin(t * 3)); blink_p(p, t, (.4, 1.3)); h = hnd(p, 0); fk.location = (h.x, h.y - .03, .03); [setattr(c['head'], 'rotation_euler', (-1.0 * max(0, math.sin(t * 9 + i)), 0, 0)) for i, c in enumerate(C)]; cam.put(lerp((.2, -1.1, 1.3), (.0, -.6, 1.3), ease(t / T)), (.03, 3, 1.10), None, .006, t)
    return f
def s_hog():
    """Not a lifting pig."""
    farm(6); g = pig(1.05); p = charles(); sg = empty((-.05, 3.0, 2.28)); box((1.25, .05, .44), (0, 0, 0), mat('sgn', '#fff6e0', .8), parent=sg, bevel=.02); text('350 POUNDS', .20, (0, -.035, 0), mat('redt', '#d8322a', .6), parent=sg, depth=.004); cam = Cam(33)
    def f(t, T): prest(g, t, (.7, 1.9)); g['root'].location = (-.30, 3.0, .03); g['root'].rotation_euler = (0, 0, -.5); k = ease((t - .9) / .18); sg.location.z = lerp(3.9, 2.12, k) + .06 * math.sin((t - 1.08) * 20) * math.exp(-max(0, t - 1.08) * 6) * (t > 1.08); stand(p); cam_face(p, .72, 3.05, .03, -.45); w = .5 + .5 * math.sin(t * 8); arm(p, 0, .9, -.2, 1.9 + .2 * w); arm(p, 1, .9, -.2, 1.9 + .2 * (1 - w)); p['head'].rotation_euler = (lerp(-.1, .25, k) * (1 - ease((t - 1.9) / .3)), 0, .1); blink_p(p, t, (1.1, 2.0)); cam.put(lerp((.3, -1.3, 1.45), (.05, -.9, 1.4), ease(t / T)), (.06, 3, 1.28), None, .006, t)
    return f
def s_lift():
    """Lift with the legs, they said."""
    farm(7); g = pig(1.0); p = charles(False, 'wow'); cam = Cam(33); D = [(ball(.02, (0, 0, -9), mat('swt', '#8fd8ff', .05, coat=1, emit=.3), seg=8), i / 6) for i in range(6)]
    def f(t, T):
        k = ease((t - .2) / .7); q = .012 * math.sin(t * 60) * k; prest(g, t, (.3, 1.0)); g['root'].location = (-.14 + q, 2.75, .03 + .26 * k); g['root'].rotation_euler = (0, .07 * k + q, pi / 2); g['head'].rotation_euler = (0, 0, -.9); [setattr(l, 'rotation_euler', (.35 * math.sin(t * 14 + i) * k, 0, 0)) for i, l in enumerate(g['legs'])]; stand(p); cam_face(p, -.05 - q, 3.42, .03, 0); p['body'].rotation_euler = (-.30 + .18 * k, 0, 0); [arm(p, i, 1.15, .25, .45) for i in (0, 1)]; p['head'].rotation_euler = (.1 + .2 * k, .06 * math.sin(t * 40) * k, 0); blink_p(p, t, (.9,)); bpy.context.view_layer.update(); M = p['head'].matrix_world
        for i, (o, a) in enumerate(D): u = (a + t * 1.6) % 1; o.location = M @ Vector(((-1) ** i * (.18 + .16 * u), .08, .24 + .1 * u - .3 * u * u)); o.scale = ((1 - u) * k + .0001,) * 3
        cam.put(lerp((.15, -.8, 1.3), (.0, -.4, 1.25), ease(t / T)), (0, 3, 1.08), None, .006 + .008 * k, t)
    return f
def s_falls():
    farm(7); g = pig(1.0); p = charles(False, 'wow'); m = mat('dst', '#e8cfa0', 1, emit=.1); P = [(ball(1, (0, 0, -9), m, seg=12), a) for a in (i * .7 for i in range(9))]; cam = Cam(33)
    def f(t, T):
        k = ease(t / .30); prest(g, t); g['root'].location = (-.40, 3.0, .03 + .29 * (1 - ease(t / .2))); g['root'].rotation_euler = (0, 0, lerp(pi / 2, .6, ease(t / .4))); stand(p); cam_face(p, .45, 3.2 + .3 * k, .03, .2); p['root'].rotation_euler.x = 0; p['body'].rotation_euler = (.35 * k, 0, 0); p['root'].location.z = .03 - .74 * k + .05 * bl(t - .36, .08); [setattr(l, 'rotation_euler', (1.45 * k, 0, 0)) for l in p['legs']]; [arm(p, i, 2.2 * k + .5, -.5, .2) for i in (0, 1)]; p['head'].rotation_euler = (.15 * k, 0, 0); p['hat'].location = (0, 0, .30 * max(0, math.sin(min(1, t / .6) * pi)))
        for o, a in P: u = (t - .28) / .6; o.location = (.45 + .75 * math.cos(a) * u, 3.1 + .5 * math.sin(a) * u, .10 + .12 * u) if u > 0 else (0, 0, -9); o.scale = (.16 * max(0, u) ** .5 * (1 - max(0, u)) * 1.6 + .0001,) * 3
        cam.put((.12, -.5, 1.0), (.05, 3, .66), None, .006 + .05 * bl(t - .32, .15), t)
    return f
def s_up():
    farm(7); g = pig(1.0); p = charles(False, 'happy'); cam = Cam(33)
    def f(t, T): k = ease(t / .4); prest(g, t, (.6,)); g['root'].location = (-.62, 3.3, .03); g['root'].rotation_euler = (0, 0, .5); stand(p); cam_face(p, .22, 3.0, .03 - .5 * (1 - k), .05); [setattr(l, 'rotation_euler', (1.2 * (1 - k), 0, 0)) for l in p['legs']]; d = .5 + .5 * math.sin(t * 22); arm(p, 0, .4, .1 + .2 * d, .7); arm(p, 1, .4, .1 + .2 * (1 - d), .7); p['head'].rotation_euler = (-.3 * (1 - ease((t - .5) / .2)), 0, 0); blink_p(p, t, (.55,)); cam.put((.10, -.5, 1.25), (.05, 3, 1.08), None, .006, t)
    return f
def solo(p, H, times, cz=1.36, end=1.0, yaw=0, act=None, look=(0, 0, 0), x=0):
    cam = Cam(34)
    def f(t, T): stand(p); cam_face(p, x, 3.0, .03, yaw); [arm(p, i, .25, .15, .5) for i in (0, 1)]; p['head'].rotation_euler = look; act and act(t, T); u = H(t, times); blink_p(p, t, [a + .03 for a in times] + [times[0] + .55]); cam.put(lerp((.15, -.2, cz + .1), (.02, .15 * end, cz + .05), ease(t / T)), (x * .5, 3, cz), None, .006 + .02 * bl(u - .05, .1), t)
    return f
def s_first():
    """Number one."""
    farm(7); p = charles(False, 'wow'); g = pig(.9); g['root'].location = (-.85, 4.4, .03); g['root'].rotation_euler.z = .4; return solo(p, Hic(p), (.40,))
def s_pass():
    """He gave it a minute."""
    farm(8); p = charles(); g = pig(.9); g['root'].location = (-.9, 4.2, .03)
    def a(t, T): w = ease((t - .15) / .25) * (1 - ease((t - 1.2) / .25)); [arm(p, i, .55 * w + .2, .55 * w + .1, 1.25 * w + .4) for i in (0, 1)]; p['body'].location.z = .86 + .025 * w; p['head'].rotation_euler = (0, .18 * w, .1); g['root'].rotation_euler.z = .35 - .5 * ease((t - 1.75) / .2); prest(g, t, (1.0,))
    return solo(p, Hic(p), (1.62,), act=a)
def s_forty():
    """Every second and a half."""
    day(); box((60, 60, .1), (0, 20, -.05), mat('fgr', '#8fbc58', .95, vary=.35)); g = empty((.0, 3.9, 1.98)); cyl(.92, .10, (0, 0, 0), mat('stl', '#d8dee6', .2, .95), parent=g, rot=(pi / 2, 0, 0)); cyl(.84, .12, (0, -.01, 0), mat('fce', '#fffdf4', .7), parent=g, rot=(pi / 2, 0, 0)); [box((.03, .02, .12 if i % 3 == 0 else .07), (.72 * math.sin(i * pi / 6), -.075, .72 * math.cos(i * pi / 6)), mat('ink', '#1d2440', .8), (0, i * pi / 6, 0), g) for i in range(12)]; hd = empty((0, -.09, 0), g); box((.035, .015, .66), (0, 0, .28), mat('redt', '#e0392e', .5), parent=hd); cyl(.05, .03, (0, -.01, 0), mat('redt', '#e0392e', .5), parent=hd, rot=(pi / 2, 0, 0)); p = charles(False, 'wow'); H = Hic(p, off=(.44, -.1, .22), size=.21); cam = Cam(34)
    def f(t, T): ts = [.18 + .36 * i for i in range(7)]; hd.rotation_euler.y = t / T * 2 * pi * 1.0; stand(p); cam_face(p, .0, 2.5, -.55, 0); p['head'].rotation_euler = (0, 0, .12 * math.sin(t * 5)); [arm(p, i, .5, .3, 1.0) for i in (0, 1)]; blink_p(p, t, ts[::2]); u = H(t, ts); cam.put(lerp((.15, -.9, 1.5), (.0, -.6, 1.5), ease(t / T)), (0, 3, 1.42), None, .006 + .015 * bl(u - .05, .08), t)
    return f
def s_night():
    """Also at night."""
    sky('#16244a', '#2a3f70', '#1c2a4c', .55); bpy.context.scene.view_settings.exposure = .85; box((8, .2, 4), (0, 4.6, 2), mat('nwl', '#4a66a0', .9)); box((8, 8, .1), (0, 1, -.05), mat('nfl', '#6a4a3a', .7)); box((1.3, .08, 1.1), (.95, 4.48, 2.25), mat('wht', '#ffffff', .7)); box((1.14, .09, .94), (.95, 4.47, 2.25), mat('nsk', '#1a2a5a', .3, emit=.5)); ball((.17, .03, .17), (1.12, 4.42, 2.38), mat('moo', '#fff2c0', .5, emit=2.5)); [ball((.018, .01, .018), (.55 + .17 * i, 4.42, 2.02 + .16 * (i * 7 % 4)), mat('moo', '#fff2c0', .5, emit=2.5), seg=8) for i in range(5)]; w = mat('bdw', '#a8683a', .6, coat=.3); box((1.5, .10, 1.0), (0, 4.0, .75), w, bevel=.04); box((1.4, 2.0, .28), (0, 3.0, .42), mat('mts', '#f4f0e8', .9), bevel=.06); box((1.5, 2.06, .22), (0, 3.0, .24), w, bevel=.03); [box((.10, .10, .2), (q * .66, 2.06, .08), w) for q in (1, -1)]; pl = blob([((0, 0, 0), (.42, .22, .11)), ((.3, 0, 0), (.14, .16, .08)), ((-.3, 0, 0), (.14, .16, .08))], .02, 6, 'pil'); pl.data.materials.append(mat('wht', '#ffffff', .8)); pl.location = (0, 3.72, .66); p = charles(False, 'happy', False); bk = blob([((0, 0, 0), (.70, .82, .12)), ((.35, -.3, 0), (.36, .48, .11)), ((-.35, -.3, 0), (.36, .48, .11)), ((0, .1, .08), (.34, .60, .15))], .03, 8, 'blk'); bk.data.materials.append(mat('qlt', '#d8574a', .9, sheen=.5, bump=.6, bump_scale=14)); area((1.6, -.5, 3.2), (0, 3.2, .7), 1.4, 90, '#bcd0ff'); area((-1.8, 0, 2.2), (0, 3.3, .8), 1.0, 60, '#ffd8a0'); H = Hic(p, off=(.50, -.1, .38), size=.25); cam = Cam(33)
    def f(t, T): ts = (.28, 1.0); u = min([t - a for a in ts if t >= a] + [9]); j = math.sin(min(1, u / .25) * pi); stand(p); cam_face(p, 0, 2.62, .62, 0); p['root'].rotation_euler = (1.28, 0, pi); p['root'].location = (0, 2.14, .50 + .10 * j); [arm(p, i, .3, .1, .6) for i in (0, 1)]; p['head'].rotation_euler = (-.35, 0, 0); z = p['root'].location.z; H(t, ts); p['root'].location.z = z; blink_p(p, t, (.9,)); [setattr(q, 'scale', (.01,) * 3) for q in p['legs']]; bk.location = (0, 2.62, .64 + .05 * j); bk.rotation_euler = (.06, 0, 0); cam.put(lerp((.25, -.4, 1.9), (.05, -.1, 1.8), ease(t / T)), (0, 3.2, .95), None, .006 + .015 * bl(u - .05, .1), t)
    return f
def s_doctor():
    """Have you tried not?"""
    lab(); p = charles(False, 'sad', False); d = prof(0, 'wow'); H = Hic(p, off=(.02, -.1, .50), size=.24); st = mat('stu', '#2a2d33', .4); cs = ball((.035, .012, .035), (0, 0, 0), mat('stl', '#d8dee6', .2, .95)); cam = Cam(33)
    def f(t, T): stand(p); cam_face(p, .38, 2.95, 0, -.2); [arm(p, i, .2, .1, .4) for i in (0, 1)]; p['head'].rotation_euler = (0, 0, .1); stand(d); cam_face(d, -.42, 2.95, 0, .5); u = H(t, (.45,)); blink_p(p, t, (.48,)); arm(d, 0, .3, .1, .5); arm(d, 1, 1.30, -.05, .35); d['head'].rotation_euler = (.18 * bl(u - .1, .15), .0, -.15); blink_p(d, t, (.5, 1.2)); cs.location = hnd(d, 1) + Vector((.03, -.03, 0)); cam.put(lerp((.2, -.2, 1.55), (.0, .05, 1.5), ease(t / T)), (-.02, 3, 1.28), None, .006 + .01 * bl(u - .05, .1), t)
    return f
def birds(n=9, seed=3): R = RR(seed); m = mat('brd3', '#3a3f4a', .8); L = []; [(lambda g: (ball((.05, .12, .05), (0, 0, 0), m, g, seg=14), ball(.045, (0, -.12, .03), m, g, seg=12), cyl(.018, .05, (0, -.175, .03), mat('pgo', '#f5a02a', .5), .002, g, (pi / 2, 0, 0)), L.append((g, [ball((.15, .06, .010), (q * .17, 0, .02), m, empty(parent=g), seg=14).parent for q in (1, -1)], R.uniform(-1, 1), R.uniform(.5, 1), R.uniform(0, 6)))))(empty()) for _ in range(n)]; return L
def fly(B, t, o=(0, 6, .6)):
    for i, (g, W, a, v, ph) in enumerate(B): u = max(0, t); g.location = (o[0] + a * (.6 + 2.2 * u), o[1] - .5 * i * 0 + .3 * (i % 3), o[2] + .2 * (i % 4) + (1.0 + v * 1.6) * u); g.rotation_euler = (-.3, 0, -a * .9); [setattr(w, 'rotation_euler', (0, -q * .9 * math.sin(t * 30 + ph), 0)) for w, q in zip(W, (1, -1))]; g.scale = (1.0 * (t > 0) + .0001,) * 3
def s_bang():
    """A friend with a plan. You will only hear it."""
    farm(9); p = charles(); fr = gent(1, 'happy'); H = Hic(p, off=(.44, -.1, .30), size=.24); cam = Cam(33)
    def f(t, T): stand(p); cam_face(p, .28, 2.7, .03, .05); arm(p, 0, .7, -.1, 1.2); arm(p, 1, .7, -.1, 1.2); p['head'].rotation_euler = (0, 0, .15 * math.sin(t * 2)); H(t, (.55,)); blink_p(p, t, (.58, 1.5)); w = t / 1.6; z = walk(fr, t, 2.0, .35); cam_face(fr, lerp(-1.25, -.55, ease(w)), lerp(5.2, 4.3, ease(w)), .03 + z, .45); arm(fr, 0, 1.3, -.25, 1.85 if t < 1.4 else 1.85); arm(fr, 1, -.5, .05, .9); fr['head'].rotation_euler = (.0, 0, .1); blink_p(fr, t, (1.0,)); cam.put(lerp((.25, -.5, 1.5), (-.02, -.2, 1.45), ease(t / T)), (.02, 3, 1.22), None, .006, t)
    return f
def s_scare():
    """It worked. Not like that."""
    farm(9); p = charles(False, 'wow'); H = Hic(p); B = birds(11); m = mat('smk2', '#ffffff', 1, emit=.25, sss=.4); S = [(ball(1, (0, 0, -9), m, seg=16), i) for i in range(9)]; cam = Cam(32)
    def f(t, T):
        b = .10; u = t - b; j = max(0, math.sin(min(1, max(0, u) / .62) * pi)); stand(p); cam_face(p, .12, 2.9, .03 + .60 * j, .1); [arm(p, i, 2.6 * ease(u / .1), -.5, .3) for i in (0, 1)]; [setattr(l, 'rotation_euler', (0, -q * .35 * j, 0)) for l, q in zip(p['legs'], (1, -1))]; p['head'].rotation_euler = (.1, .08 * math.sin(t * 40) * j, 0); H(-1, (9,)); p['hat'].location = (0, 0, .75 * max(0, math.sin(min(1, max(0, u) / .75) * pi))); p['hat'].rotation_euler = (0, 2 * pi * ease(u / .75), 0); fly(B, u, (.3, 7.5, .8))
        for o, i in S: v = max(0, u); o.location = (-1.35 + .55 * (1 - math.exp(-v * 5)) * (.5 + .5 * math.sin(i * 2.3)) + .3 * v, 3.9 + .25 * math.cos(i * 1.7), 1.35 + .38 * math.sin(i * 1.9) * (1 - math.exp(-v * 5)) + .25 * v); o.scale = ((.14 + .05 * (i % 3)) * ease(u / .12) * (1 - ease((u - .6) / .8)) + .0001,) * 3
        cam.put((.05, -.9, 1.35), (.02, 3, 1.42), None, .006 + .07 * bl(u - .03, .22), t)
    return f
def s_still():
    """Unimpressed hiccup."""
    farm(9); p = charles(False, 'sad'); return solo(p, Hic(p), (.35, 1.25), look=(-.05, 0, .1))
def s_mail():
    """Today's post."""
    kitchen(); R = RR(6); E = copies([env(i) for i in range(3)], 150); p = charles(False, 'wow', False); H = Hic(p, off=(.42, -.1, .34), size=.25); Q = [(R.gauss(0, 1.0), 3.0 + R.gauss(0, .75), R.random(), R.uniform(0, 6), R.uniform(-.5, .5)) for _ in E]; cam = Cam(31)
    def f(t, T):
        lv = .95 * ease(t / T * 1.0)
        for i, (o, (x, y, q, a, b)) in enumerate(zip(E, Q)):
            land = .10 + 2.2 * (i / len(E)); h = .74 * (i / len(E)) * math.exp(-(x * x) / 2.2 - (y - 3.0) ** 2 / 1.6) + .02; u = t - land; z = h if u > 0 else h - u * 4.2
            o.location = (x + .15 * math.sin(u * 6) * (u < 0), y, z); o.rotation_euler = (pi / 2 + b * .4, b * .3, a) if u > 0 else (pi / 2 + u * 5 + b, u * 4, a); o.hide_render = z > 4.5; [setattr(c, 'hide_render', z > 4.5) for c in o.children]
        stand(p); cam_face(p, 0, 3.1, 0, 0); [arm(p, i, 2.3, -.45, .5 + .2 * math.sin(t * 9 + i)) for i in (0, 1)]; p['head'].rotation_euler = (.15, 0, .35 * math.sin(t * 3)); blink_p(p, t, (.6, 1.7)); H(t, (.75, 2.0)); cam.put(lerp((.3, -1.0, 1.5), (.0, -1.5, 1.6), ease(t / T)), (0, 3.1, 1.12), None, .006, t)
    return f
def s_cures():
    """Cure number 2,317: upside down, through a straw."""
    kitchen(); p = charles(False, 'wow', False); g = empty(); cl = mat('gls', '#bfe8ff', .05, coat=1, emit=.15); cyl(.055, .15, (0, 0, .075), cl, .065, g); tube([(0, 0, .05), (.01, 0, .20), (.07, -.0, .27)], .008, mat('straw', '#e0453a', .5), g); E = copies([env(i) for i in range(3)], 40); R = RR(8); [(setattr(o, 'location', (R.gauss(0, .9), 3.3 + R.gauss(0, .5), .02 + .2 * R.random())), setattr(o, 'rotation_euler', (pi / 2 + R.uniform(-.3, .3), 0, R.uniform(0, 6)))) for o in E]; H = Hic(p, off=(.50, -.2, -.1), size=.25); cam = Cam(32)
    def f(t, T): stand(p); j = math.sin(min(1, max(0, t - .95) / .22) * pi); p['root'].rotation_euler = (0, pi + .04 * math.sin(t * 7), pi); p['root'].location = (0, 3.0, 2.05 + .10 * j); [arm(p, i, 2.75, -.25, .2) for i in (0, 1)]; [setattr(l, 'rotation_euler', (.12 * math.sin(t * 6 + i * pi), 0, 0)) for i, l in enumerate(p['legs'])]; p['head'].rotation_euler = (.1, 0, .1 * math.sin(t * 4)); z = p['root'].location.z; H(t, (.95,)); p['root'].location.z = z; blink_p(p, t, (.5, 1.0)); g.location = (.16, 2.72, .42 + .05 * j); cam.put(lerp((.2, -1.0, 1.3), (.0, -.8, 1.25), ease(t / T)), (.02, 3, 1.02), None, .006, t)
    return f
def s_none():
    kitchen(); p = charles(False, 'sad', False); E = copies([env(i) for i in range(3)], 60); R = RR(9); [(setattr(o, 'location', (R.gauss(0, .9), 3.0 + R.gauss(0, .6), .02 + .9 * math.exp(-R.random() * 2) * R.random())), setattr(o, 'rotation_euler', (pi / 2 + R.uniform(-.3, .3), R.uniform(-.2, .2), R.uniform(0, 6)))) for o in E]; top = env(1); top.parent = p['head']; top.scale = (.8,) * 3; top.location = (.02, 0, .345); top.rotation_euler = (pi / 2, 0, .4); return solo(p, Hic(p), (.55,), look=(-.10, 0, 0))
def s_on():
    """Life goes on. Bumpily."""
    farm(11); p = charles(); H = Hic(p, size=.25); bk = empty(); lathe([(0, 0), (.10, 0), (.135, .20), (.125, .20), (.09, .01), (0, .01)], mat('tub', '#b8c0c8', .3, .8), parent=bk, seg=30); _torus(.13, .006, (0, 0, .22), mat('tub', '#b8c0c8', .3, .8), bk, (pi / 2, 0, 0)); C = [chicken(0, 0, 1.1, pi) for _ in range(4)]; g = pig(.85); SD = [(ball(.012, (0, 0, -9), mat('crn', '#ffd24a', .5), seg=8), i * .7, i / 12) for i in range(12)]; cam = Cam(32)
    def f(t, T):
        x = lerp(-.45, .35, t / T); z = walk(p, t, 2.0, .45); cam_face(p, x, 3.0, .03 + z, .6); arm(p, 0, .15, .1, .15); arm(p, 1, 1.0 + .4 * math.sin(t * 8), .25, .5); p['head'].rotation_euler = (0, 0, -.35); H(t, (.35, 1.15)); blink_p(p, t, (.38, 1.18)); bk.location = hnd(p, 0) + Vector((0, 0, -.25)); h = hnd(p, 1)
        for o, a, q in SD: u = (q + t * 1.4) % 1; o.location = h + Vector((.25 * u + .1 * math.cos(a) * u, -.3 * u + .1 * math.sin(a) * u, .15 * u - 1.0 * u * u))
        for i, c in enumerate(C): c['root'].location = (x + .25 + .32 * i - .35 * (i % 2), 2.35 + .35 * (i % 2), .06 * abs(math.sin(t * 11 + i))); c['root'].rotation_euler.z = pi * .5 + .4 * math.sin(t * 3 + i); c['head'].rotation_euler.x = -.9 * max(0, math.sin(t * 9 + i * 2))
        prest(g, t, (.8,)); g['root'].location = (-.95 + .25 * t, 4.3, .03); g['root'].rotation_euler = (0, 0, pi / 2 - .3); [setattr(l, 'rotation_euler', (.3 * math.sin(t * 9 + (i % 3 > 0) * pi), 0, 0)) for i, l in enumerate(g['legs'])]; cam.put(lerp((.2, -1.3, 1.35), (.05, -1.2, 1.35), ease(t / T)), (.03, 3, 1.02), None, .006, t)
    return f
def s_kids():
    """Eight. He counted between hiccups."""
    farm(12); p = charles(); H = Hic(p, off=(.0, -.1, .50), size=.25); C = ('#e0453a', '#3f8fe0', '#f0b429', '#4fae5a', '#e0558a', '#8a5fd0', '#f08a3a', '#3ab8b0'); S = ('short', 'bun', 'messy', 'long'); K = [person(skin=('#eab08c', '#f0c4a0')[i % 2], hair=('#6a4424', '#a8652f', '#3a2418', '#d8a04a')[i % 4], shirt=C[i], pants='#4a5a7a', shoes='#4a3222', style=S[i % 4], face='happy', scale=.44 + .055 * i, head=1.5) for i in range(8)]; [lids(k) for k in K]; X = [(-1.05 + .30 * i, 2.55 + (0 if i % 2 else .22)) for i in range(8)]; cam = Cam(30)
    def f(t, T): stand(p); cam_face(p, .0, 3.55, .03, 0); [arm(p, i, .9, .9, .2) for i in (0, 1)]; u = H(t, (.75,)); p['head'].rotation_euler.z = .1; blink_p(p, t, (.78,)); [(stand(k), cam_face(k, x, y, .03 + .12 * max(0, math.sin(min(1, max(0, t - .80 - .05 * abs(i - 3.5)) / .22) * pi)), 0), [arm(k, j, .25 + 2.2 * ease((t - .1 - .04 * i) / .2) * (j == i % 2), -.3 * (j == i % 2), .3) for j in (0, 1)], setattr(k['head'], 'rotation_euler', (0, .08 * math.sin(t * 5 + i), .12 * math.sin(t * 3 + i))), blink_p(k, t, (.3 + .13 * i, 1.5))) for i, (k, (x, y)) in enumerate(zip(K, X))]; cam.put(lerp((.2, -1.5, 1.35), (.0, -1.25, 1.3), ease(t / T)), (.0, 3, .98), None, .006, t)
    return f
def s_quiet():
    """..."""
    kitchen(); chair(0, 3.0); table(0, 2.25, 1.5); p = charles(True, 'happy', False); mg = mug(None, '#3f8fe0'); mg.location = (.42, 2.12, .81); ck = empty((.62, 4.44, 2.2)); cyl(.26, .06, (0, 0, 0), mat('redt', '#e0392e', .5), parent=ck, rot=(pi / 2, 0, 0)); cyl(.22, .07, (0, -.01, 0), mat('fce', '#fffdf4', .7), parent=ck, rot=(pi / 2, 0, 0)); hm, hs = empty((0, -.05, 0), ck), empty((0, -.055, 0), ck); box((.018, .01, .12), (0, 0, .05), mat('ink', '#1d2440', .8), parent=hm); box((.010, .01, .17), (0, 0, .07), mat('redt', '#e0392e', .5), parent=hs); cat_ = calendar('FEB', -2.0 + .0, 4.42, 2.0, .01); cam = Cam(36)
    def f(t, T): seat(p, 0, 2.92); [arm(p, i, .9, .15, 1.0) for i in (0, 1)]; lk = ease((t - 1.9) / .25) * (1 - ease((t - 2.6) / .25)); l2 = ease((t - 2.65) / .25) * (1 - ease((t - 3.3) / .2)); p['head'].rotation_euler = (.02 * math.sin(t), 0, .55 * lk - .55 * l2); w = ease((t - 3.35) / .3); arm(p, 0, lerp(.9, 1.35, w), lerp(.15, -.30, w), lerp(1.0, 1.55, w)); blink_p(p, t, (.6, 1.75, 2.6, 3.4)); hs.rotation_euler.y = math.floor(t * 2) * pi / 15; hm.rotation_euler.y = 2.0; cam.put(lerp((.25, -.9, 1.55), (.02, .25, 1.40), ease(t / T)), (.0, 3, 1.24), None, .003, t)
    return f
def s_pages():
    """68 calendars, recycled."""
    kitchen(win=False); R = RR(3); P = []; g = calendar('1990', 0, 3.25, 1.6, 1.15)
    for i, y in enumerate((1922, 1930, 1938, 1946, 1954, 1962, 1970, 1978, 1985)): c = calendar(str(y), 0, 3.2 - .012 * (9 - i), 1.6, 1.15); P.append((c, .10 + .15 * i, R.uniform(-1, 1)))
    cam = Cam(33)
    def f(t, T):
        for i, (c, a, d) in enumerate(P): u = max(0, t - a); q = (-1) ** i; c.location = (q * 3.6 * u, 3.2 - .012 * (9 - i) - .9 * u, 1.6 + 1.1 * u - 4.5 * u * u); c.rotation_euler = (-.5 * u, q * 2.6 * u, q * .5 * u); c.hide_render = u > .9; [setattr(k, 'hide_render', u > .9) for k in c.children]
        cam.put(lerp((.1, -.9, 1.6), (.0, -.4, 1.6), ease(t / T)), (0, 3, 1.55), None, .006, t)
    return f
def s_total():
    """One small word, 420 million times."""
    day(); gz = mat('fgr', '#8fbc58', .95, vary=.35, bump=.8, bump_scale=5); box((160, 160, .1), (0, 60, -.05), gz); m = [mat('hp%d' % i, c, .5, emit=.35) for i, c in enumerate(('#ffd23a', '#ff8a5a', '#ffffff'))]; b = [text('HIC', .34, (0, 0, -60), m[i], depth=.02) for i in range(3)]; R = RR(2); L = []
    for i in range(230): o = b[i % 3].copy(); bpy.context.collection.objects.link(o); y = 4.0 + 26 * (i / 230) ** 1.3; L.append((o, R.uniform(-.36, .36) * (y + 2.0), y, R.uniform(0, 1), .05 + 2.1 * (i / 230) ** .8, R.uniform(-.35, .35)))
    p = charles(True, 'wow', True); H = Hic(p, size=.25); cam = Cam(31)
    def f(t, T):
        for o, x, y, q, a, r in L: k = ease((t - a) / .16) * (1 + .3 * bl(t - a - .15, .1)); o.location = (x, y, .15 + .10 * abs(math.sin(t * 7 + q * 9))); o.rotation_euler = (pi / 2, r, 0); s = (.8 + .06 * y) * k; o.scale = (max(.0001, s),) * 3
        stand(p); cam_face(p, 0, 3.0, 0, 0); [arm(p, i, .5, .45, 1.2) for i in (0, 1)]; p['head'].rotation_euler = (0, 0, .45 * math.sin(t * 2.2)); H(t, (.15, 1.0, 1.85, 2.6)); blink_p(p, t, (.2, 1.05, 1.9)); cam.put(lerp((.1, -.3, 1.5), (.0, -2.4, 3.0), ease(t / T)), lerp((0, 3.0, 1.15), (0, 6.5, .9), ease(t / T)), None, .006, t)
    return f
def s_nobody():
    """Peer-reviewed shrug."""
    lab(); P = [prof(0, 'sad'), charles(True, 'happy', False), prof(1, 'sad')]; cam = Cam(33)
    def f(t, T):
        for i, p in enumerate(P): stand(p); cam_face(p, (-.66, 0, .66)[i], (3.05, 3.2, 3.05)[i], 0, (.15, 0, -.15)[i]); w = ease((t - .55 - .22 * i) / .2) * (1 - .25 * ease((t - 1.9) / .3)); [arm(p, j, .55 * w + .15, .60 * w + .1, 1.3 * w + .3) for j in (0, 1)]; p['body'].location.z = .86 + .028 * w; p['head'].rotation_euler = (0, (.16, -.14, .16)[i] * w, (.45, 0, -.45)[i] * (1 - w)); blink_p(p, t, (.3 + .2 * i, 1.6 + .15 * i))
        cam.put(lerp((.2, -.45, 1.6), (.0, -.25, 1.5), ease(t / T)), (0, 3, 1.30), None, .006, t)
    return f
def s_cta():
    """He passed it on."""
    farm(13); p = charles(True, 'happy', True); g = pig(.95); ck = [ball((.055, .05, .05), (q * .085, .125, .085), p['skin'], p['head'], seg=18) for q in (1, -1)]; w = empty(); text('HIC!', .22, (0, 0, 0), mat('hct', '#f0281e', .5, emit=.55), parent=w, depth=.012); cam = Cam(32)
    def f(t, T): h = ease((t - 1.5) / .25) * (1 - ease((t - 2.95) / .2)); b = 2.62; u = t - b; j = max(0, math.sin(min(1, max(0, u) / .22) * pi)); stand(p); cam_face(p, .42, 3.1, .03, .12); [arm(p, i, lerp(.3, .8, h), lerp(.1, .1, h), lerp(.4, 1.9, h)) for i in (0, 1)]; [setattr(c, 'scale', (.2 + 1.1 * h,) * 3) for c in ck]; p['head'].rotation_euler = (.04 * h, 0, .12 - .75 * ease((u - .15) / .15)); blink_p(p, t, (.7, b + .2)); prest(g, t, (1.0, b + .03)); g['root'].location = (-.48, 2.85, .03 + .14 * j); g['root'].rotation_euler = (0, 0, .15); g['body'].scale = (1, 1, 1 + .06 * j); g['mouth'].scale = (1, 1, 1 + 3 * bl(u - .08, .15)); k = ease(u / .08) * (1 + .25 * bl(u - .1, .06)) * (1 - ease((u - .6) / .1)); w.scale = (max(.001, k),) * 3; w.location = (-.48, 1.9, 1.32 + .1 * max(0, u)); w.rotation_euler = (0, -.12, 0); cam.put(lerp((.15, -1.1, 1.4), (.0, -.8, 1.35), ease(t / T)), (.0, 3, 1.06), None, .006 + .015 * bl(u - .05, .1), t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
