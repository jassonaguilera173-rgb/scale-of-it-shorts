"""Episode: This Physics Paper Was Written by a Cat (F. D. C. Willard).  Usage: python willard.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. The physicist is a general character, mostly seen from behind. Desk at y = 1.85; the camera looks along +Y. The cat faces -Y at rest."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
def siamese():
    """Cream fur, dark face, ears, socks and tail, blue eyes."""
    F, E = kit.fur, kit.eye; C, D = (.90, .80, .64), (.11, .065, .045); mx, ss = kit._mix, kit._ss
    def col(name):
        if name == 'body': return lambda c: mx(C, D, ss(.20, .10, c.z))
        if name == 'headmesh': return lambda c: mx(C, D, max(ss(.24, .11, math.hypot(c.x * .95, c.z + .05)) * ss(.0, -.14, c.y), ss(.19, .27, c.z)) * .96)
        return lambda c: D
    def fur(o, n, l, cf, lf, *a, **k): return F(o, n, l, col(o.name.split('.')[0]), lf, *a, **k)
    def eye(p, loc, r=.088, **k): return E(p, loc, r, '#4aa8f0', '#1f6fd0')
    kit.fur, kit.eye = fur, eye
import math
if __name__ == "__main__": siamese()
from people import *
from people import _torus
from octopus import pt, blinkk
from pizza import text
from beards import hnd, cam_face
from meat import RR, bl
from hiccups import env, copies
FPS = 24
SHOTS = {'hook': 3.4, 'crowd': 1.7, 'we': 1.85, 'jack': 3.6, 'done': 2.9, 'atoms': 1.65, 'reads': 1.35, 'wewe': 2.6, 'only': 1.1, 'back': 1.35, 'type': 1.6, 'pile': 3.05, 'lookc': 1.3, 'lookj': 1.4, 'adds': 1.95, 'fdc': 2.0, 'resp': 1.2, 'journal': 2.5, 'sends': 2.65, 'print': 1.9, 'solo': 3.75, 'alone': 1.65, 'french': 1.1, 'cta': 3.6}
FAST = {'back', 'journal', 'sends'}
S = .46
ink = lambda: mat('ink', '#23262f', .8)
# ---------- places ----------
def office(snow=True, exp=.82):
    sky('#bcd8f2', '#dcebf6', '#f4ead8', .6); bpy.context.scene.view_settings.exposure = exp; w = mat('owl', '#d9a95a', .9); [box(s, l, w) for s, l in (((2.6, .2, 7), (-2.5, 4.2, 3)), ((2.6, .2, 7), (2.5, 4.2, 3)), ((2.5, .16, 1.1), (0, 4.21, .5)), ((2.5, .16, 3.9), (0, 4.21, 4.6)), ((.2, 9, 7), (-2.7, .0, 3)), ((.2, 9, 7), (2.7, .0, 3)))]
    box((8, 10, .1), (0, 0, -.05), mat('ofl', '#8a5a36', .5, bump=.2, bump_scale=5, vary=.2, coat=.2)); cyl(1.5, .012, (0, .9, .006), mat('rug7', '#c8552f', .95, sheen=.5)); cyl(1.15, .016, (0, .9, .006), mat('rug8', '#f0b03a', .95, sheen=.5)); cyl(.8, .020, (0, .9, .006), mat('rug9', '#7a3a24', .95, sheen=.5))
    f = mat('wht', '#fffaf0', .6); boxes([((2.56, .12, .10), (0, 4.08, z)) for z in (1.08, 2.62)] + [((.10, .14, 1.6), (x, 4.07, 1.85)) for x in (-1.24, 1.24)] + [((.06, .11, 1.5), (0, 4.10, 1.85))], f)
    box((60, 60, .2), (0, 34, -1.2), mat('snw', '#f4f8ff', .9)); [(cyl(.09, 1.4, (x, y, -.4), mat('trk', '#6a4a34', .9)), lathe([(1.1, 0), (.75, .9), (.9, .8), (.5, 1.7), (.6, 1.6), (.02, 2.7)], mat('fir', '#3f7a5a', .9, bump=.6, vary=.3), (x, y, .1), seg=16)) for x, y in ((-2.4, 11), (1.1, 14), (3.4, 12), (-.6, 18))]
    bk = mat('bsh', '#7a4526', .5, coat=.3, bump=.15)
    for q in (1, -1):
        box((1.15, .34, .05), (q * 1.95, 3.9, 1.35), bk, bevel=.01); box((1.15, .34, .05), (q * 1.95, 3.9, 1.85), bk, bevel=.01); R = RR(3 + q); x = -.5
        for z in (1.375, 1.875):
            x = -.52
            while x < .46: b, h = R.uniform(.05, .09), R.uniform(.26, .38); i = R.randrange(6); box((b, .22, h), (q * 1.95 + x + b / 2, 3.88, z + h / 2), mat('bk%d' % i, ('#c8402f', '#2f6f8a', '#e0a030', '#4f7f4a', '#6a4a7a', '#f0e2c4')[i], .7), bevel=.006); x += b + .008
    g = empty((-1.9, 4.06, 2.62)); [_torus(.24, .008, (0, 0, 0), mat('org', '#2f6f8a', .4), g, (pi / 2, a, 0)) for a in (0, 1, 2)]
    area((-1.7, -2.4, 3.2), (0, 1.8, 1), 2.0, 170, '#fff0d6'); area((2.1, .6, 2.6), (0, 1.8, 1), 1.2, 55, '#ffd8a0'); area((0, 3.9, 2.2), (0, 1.6, 1), 1.4, 45, '#dbeaff')
def desk(y=1.85, z=.78, w=2.1): t = mat('dskt', '#8a5230', .35, coat=.5, bump=.1); box((w, .85, .06), (0, y, z - .03), t, bevel=.015); [box((.48, .72, z - .07), (q * (w / 2 - .28), y + .03, z / 2 - .035), t, bevel=.015) for q in (1, -1)]; [box((.40, .02, .17), (q * (w / 2 - .28), y - .34, .17 + .21 * k), mat('dskd', '#a5683e', .35, coat=.5), bevel=.008) for q in (1, -1) for k in range(3)]
def writer(x=0, y=1.80, z=.78, yaw=0, s=1.0):
    """Typewriter: keys towards -Y. Returns g, carriage, keys, page."""
    g = empty((x, y, z)); g.rotation_euler.z = yaw; g.scale = (s,) * 3; m = mat('tw', '#2f9a94', .3, coat=.7); dk = mat('twd', '#20242a', .5); box((.46, .44, .09), (0, 0, .05), m, parent=g, bevel=.03); box((.44, .20, .14), (0, .10, .13), m, parent=g, bevel=.035); box((.24, .10, .01), (0, .09, .203), dk, parent=g, bevel=.003); K = []
    for r in range(4):
        for i in range(10 - (r == 0) * 3): o = cyl(.0155, .016, ((i - (9 - (r == 0) * 3) / 2) * .039 + r * .004, -.185 + r * .042, .105 + r * .012), mat('tky', '#fff6e4', .4, coat=.5), parent=g); K.append(o)
    c = empty((0, .15, .225), g); cyl(.028, .52, (0, 0, 0), dk, parent=c, rot=(0, pi / 2, 0)); [cyl(.034, .03, (q * .275, 0, 0), m, parent=c, rot=(0, pi / 2, 0)) for q in (1, -1)]; tube([(-.26, 0, .0), (-.31, -.04, .04), (-.31, -.10, .05)], .007, mat('chrm', '#dfe6ea', .15, .95), c); pg = empty((0, .012, .0), c); box((.30, .004, .34), (0, 0, .18), mat('ppr', '#fffdf6', .9), parent=pg); [box((.20 if k % 3 else .24, .002, .007), (-.01 if k % 3 else 0, -.004, .31 - k * .026), ink(), parent=pg) for k in range(9)]; return g, c, K, pg
def typing(K, c, t, f=9): n = int(t * f); [setattr(o.location, 'z', o['z'] - (.012 if i in ((n * 7 + 3) % 37, (n * 11 + 5) % 37) else 0)) for i, o in enumerate(K)]; c.location.x = .07 - .14 * ((t * .8) % 1)
def keyz(K): [o.__setitem__('z', o.location.z) for o in K]
def page(w=.95, h=1.25, lines=(), rows=9, z0=None, body=True):
    """A sheet facing -Y, its centre at the origin. lines: (text, size, z, material)."""
    g = empty(); box((w, .012, h), (0, 0, 0), mat('ppr', '#fffdf6', .9), parent=g, bevel=.004); T = [text(s, q, (0, -.010, z), m, parent=g, depth=.002) for s, q, z, m in lines]; z0 = h * .5 - .55 * h if z0 is None else z0; body and [box((w * (.78 if k % 4 != 3 else .5), .002, h * .012), (0 if k % 4 != 3 else -w * .14, -.008, z0 - k * h * .046), mat('gry', '#9a9da6', .9), parent=g) for k in range(rows)]; return g, T
def jack(face='happy'): p = person(skin='#eab894', hair='#6a4426', shirt='#b8793a', pants='#4a4a5a', shoes='#3a2618', style='messy', face=face, collar='#fff6e4', glasses=True); lids(p); [ball((.05, .012, .06), (s * .0, -.01, 0), p['shirt'], p['elbows'][i], seg=14) for i, s in ((0, 1), (1, -1))]; return p
def mate(face='wow'): p = person(skin='#8a5a3c', hair='#15110e', shirt='#4f7f6a', pants='#5a4a3c', shoes='#2a1a12', style='curly', face=face, collar='#ffd27a', stache='#15110e'); lids(p); return p
def sci(i, face='happy'): d = [dict(skin='#f2c8ac', hair='#c8c4c0', style='bald', stache='#d8d4d0', shirt='#ffffff'), dict(skin='#c98a62', hair='#1a1210', style='long', shirt='#ffffff'), dict(skin='#eab894', hair='#b8582c', style='messy', shirt='#ffffff'), dict(skin='#7a4a30', hair='#15110e', style='short', shirt='#ffffff'), dict(skin='#f0c6a4', hair='#8a6a4a', style='bun', shirt='#ffffff')][i]; p = person(face=face, pants='#4a5468', shoes='#2a2018', glasses=i % 2 == 0, collar=('#c8402f', '#2f6f8a', '#e0a030', '#4f7f4a', '#8a5fa8')[i], **d); lids(p); return p
def chester(s=S, specs=False, tie=False, beret=False, dens=.85):
    c = kit.cat(24, dens); c['root'].scale = (s,) * 3; h = c['head']
    if specs: g = c['specs'] = empty((0, -.265, .02), h); m = mat('spc', '#c8962a', .2, .9); [_torus(.105, .009, (q * .128, 0, 0), m, g, (pi / 2, 0, 0)) for q in (1, -1)]; tube([(-.026, -.0, .01), (0, -.012, .022), (.026, .0, .01)], .008, m, g); [tube([(q * .233, 0, .01), (q * .29, .14, .03)], .007, m, g) for q in (1, -1)]
    if tie: b = empty((0, -.215, .655), c['root']); m = mat('btie', '#d8302a', .6, sheen=.4); [ball((.085, .035, .058), (q * .085, 0, 0), m, b, (0, q * .15, 0), 24) for q in (1, -1)]; ball((.032, .04, .036), (0, -.01, 0), m, b, seg=16)
    if beret: g = empty((.05, .0, .235), h); g.rotation_euler = (.05, .28, 0); ball((.24, .22, .060), (0, 0, .05), mat('brt', '#2a3a7a', .9, sheen=.6, bump=.3), g); cyl(.012, .05, (0, 0, .12), mat('brt', '#2a3a7a', .9, sheen=.6), parent=g)
    return c
def chair(x, y, yaw=0): g = empty((x, y, 0)); g.rotation_euler.z = yaw; m = mat('chf', '#e07a2f', .8, sheen=.4); cyl(.25, .09, (0, 0, .46), m, parent=g); cyl(.03, .42, (0, 0, .22), mat('chrm', '#dfe6ea', .15, .95), parent=g); cyl(.26, .04, (0, 0, .03), mat('chrm', '#dfe6ea', .15, .95), parent=g); return g
def seated(p, x, y, yaw=pi): cam_face(p, x, y, -.28, yaw); sit(p, .10, -1.45, 1.45)
def shake(c, t, a=.05, f=1.5): c['tail'].rotation_euler.z = .25 * math.sin(t * 2.4); c['head'].rotation_euler = (a * math.sin(t * f), .6 * a * math.sin(t * f * .7), 0)
def blinkc(c, t, *b): k = blinkk(t, *b); [setattr(l, 'rotation_euler', (-1.5 * (1 - max(0, k)) if 0 else l.rotation_euler.x, 0, 0)) for l in ()]; kit.blink(c, t, b)
TITLE = lambda a2=True: (('TWO AUTHORS', .001, 9, ink()),)
def paper2(s2='F. D. C. WILLARD'):
    return page(1.05, 1.36, [('PHYSICS', .125, .52, mat('red7', '#c8302a', .7)), ('J. H. HETHERINGTON', .064, .345, ink()), ('and', .050, .275, ink()), (s2, .092, .180, ink())], 11, .04)
def drape(y=3.0, c='#4f8fa8'): box((9, .1, 6), (0, y, 2.5), mat('dr' + c, c, .9)); box((9, 8, .1), (0, y - 4, -.05), mat('dskt', '#8a5230', .35, coat=.5, bump=.1)); sky('#e8f0f4', '#f6efe2', '#f6e6cc', .55); area((-1.6, -2.2, 3.0), (0, 1, .8), 1.8, 130, '#fff0d8'); area((2.0, -1.2, 1.8), (0, 1, .8), 1.2, 40, '#cfe4ff'); bpy.context.scene.view_settings.exposure = 1.35
# ---------- shots ----------
def s_hook():
    """Guess which one."""
    drape(); g, T = paper2(); c = chester(.9, specs=True); cam = Cam(33); k0 = mat('hl', '#ffd23f', .8, emit=.3); b = box((.86, .004, .115), (0, -.007, .180), k0, parent=g)
    def f(t, T_): g.location = (-.02, 1.0, .70); g.rotation_euler = (-.10, 0, .02 * math.sin(t * 3)); u = ease((t - .7) / .35); v = ease((t - 1.9) / .2); c['root'].location = (.0, 1.75, lerp(-.60, .80, u) + .02 * bl(t - 1.05, .1)); shake(c, t); c['head'].rotation_euler = (.10 * u, .22 * v, 0); blinkc(c, t, 1.35, 2.3); b.scale.x = max(.001, ease((t - 1.5) / .3)); cam.put(lerp((.35, -2.3, 1.15), (.0, -2.0, 1.30), ease(t / T_)), lerp((0, 1, .88), (0, 1, 1.20), ease(t / T_)), None, .006, t)
    return f
def s_crowd():
    """Everyone is impressed."""
    drape(4.5, '#d9a95a'); P = [sci(i, ('happy', 'wow', 'happy', 'happy', 'wow')[i]) for i in range(5)]; g, T = page(.62, .82, [('PHYSICS', .075, .28, mat('red7', '#c8302a', .7))], 8, .12); c = chester(.56, specs=True); t0 = mat('dskt', '#8a5230', .35, coat=.5, bump=.1); box((.5, .5, .78), (0, 1.25, .39), t0, bevel=.02); X = ((-.95, 2.1, -.5), (-.5, 2.75, -.25), (.02, 3.0, 0), (.52, 2.75, .25), (.98, 2.1, .5)); cam = Cam(33)
    def f(t, T_):
        for i, (p, (x, y, a)) in enumerate(zip(P, X)): stand(p); cam_face(p, x, y, 0, -a); n = .12 * math.sin(t * 6 + i * 1.1); p['head'].rotation_euler = (.16 + n, 0, .0); arm(p, i % 2, 1.35, -.15, 1.75); arm(p, 1 - i % 2, .55, .02, 1.5); blink_p(p, t, (.4 + .27 * i, 1.9))
        g.location = (0, 1.72, 1.02) if 0 else (0, 9, -9); c['root'].location = (0, 1.25, .78); shake(c, t, .03); u = ease((t - .9) / .25) * (1 - ease((t - 1.5) / .2)); c['head'].rotation_euler.z = .55 * u - .5 * ease((t - 1.55) / .2); blinkc(c, t, .6, 2.0); cam.put(lerp((.3, -2.1, 1.55), (.0, -1.3, 1.50), ease(t / T_)), (0, 2, 1.28), None, .006, t)
    return f
def s_we():
    """The word itself, typed."""
    drape(3, '#4f8fa8'); g, c, K, pg = writer(0, 1.2, .0, 0, 2.6); keyz(K); L = [text(s, .125, (x, -.006, .20), mat('red7', '#c8302a', .7), parent=pg, depth=.002) for s, x in (('W', -.055), ('E', .065))]; [setattr(o, 'hide_render', o.name.startswith('Cube') and o.dimensions.z < .02) for o in pg.children]; R = [_torus(1, .05, (0, -.01, .245), mat('red7', '#c8302a', .7), pg, (pi / 2, 0, 0))]; R[0].location.z = .215; cam = Cam(33)
    def f(t, T_): typing(K, c, 0); [setattr(o, 'hide_render', t < (.85, 1.08)[i]) for i, o in enumerate(L)]; c.location.x = .05 - .05 * (t > .85) - .05 * (t > 1.08); k = ease((t - 1.28) / .18); R[0].scale = (.15 * max(.001, k), .11 * max(.001, k), .15 * max(.001, k)); cam.put(lerp((.25, -1.3, 1.75), (.0, -.75, 1.45), ease(t / T_)), (0, 1.5, 1.0), None, .006 + .03 * bl(t - .87, .08) + .03 * bl(t - 1.10, .08), t)
    return f
def base(face='happy', x=0, cat=True, **k): office(); desk(); w = writer(-.12 + x, 1.76); keyz(w[2]); p = jack(face); chair(-.12 + x, 1.02); c = chester(**k) if cat else None; return w, p, c
def s_jack():
    """Typing, seen from behind, cat on the desk."""
    w, p, c = base(); cam = Cam(31); SN = [(ball(.022, (0, 0, -9), mat('fl', '#ffffff', .9, emit=.3), seg=8), RR(i).uniform(-1.6, 1.6), RR(i + 50).random()) for i in range(40)]
    def f(t, T_):
        typing(w[2], w[1], t); seated(p, -.12, 1.02); [arm(p, i, .85 + .07 * math.sin(t * 19 + i * 2), -.05, .95) for i in (0, 1)]; p['head'].rotation_euler = (.12, .03 * math.sin(t * 5), 0); c['root'].location = (.66, 1.85, .78); shake(c, t); c['head'].rotation_euler.z = -.5 + .2 * math.sin(t * 1.3); blinkc(c, t, 1.1)
        for o, x, q in SN: o.location = (x + .15 * math.sin(t * 2 + q * 9), 6, 3.4 - ((t * .5 + q) % 1) * 3)
        cam.put(lerp((1.0, -2.0, 1.95), (.35, -1.25, 1.65), ease(t / T_)), (.10, 2.0, 1.12), None, .006, t)
    return f
def s_done():
    """Finished!"""
    w, p, c = base(); g, T = page(.34, .44, [], 8, .12); cam = Cam(32)
    def f(t, T_):
        u = ease((t - 1.6) / .35); seated(p, -.12, 1.02); typing(w[2], w[1], min(t, 1.5)); w[3].scale = (1, 1, 1) if u < .02 else (.001,) * 3; a = lerp(.9, 2.55, u); arm(p, 0, a, -.05, lerp(.9, .25, u)); arm(p, 1, lerp(.85, 2.7, ease((t - 2.0) / .3)), -.1, lerp(.95, .3, u)); h = hnd(p, 0, (0, .05, -.33)); g.location = (h.x, h.y, h.z + .16) if u >= .02 else (0, 0, -9); g.rotation_euler = (0, .12 * math.sin(t * 8) * u, 0); p['head'].rotation_euler = (-.20 * u, .05 * math.sin(t * 7) * u, 0); c['root'].location = (.66, 1.85, .78); shake(c, t); c['head'].rotation_euler = (-.12 * u, .0, -.45 * u); blinkc(c, t, .5, 2.3); cam.put(lerp((.55, -1.5, 1.45), (.15, -1.9, 1.70), ease(t / T_)), lerp((.05, 2, 1.05), (.05, 2, 1.32), ease(t / T_)), None, .006, t)
    return f
def s_atoms():
    """A paper about atoms."""
    drape(3.6, '#2f4a7a'); g, T = page(1.05, 1.36, [('PHYSICS', .125, .50, mat('red7', '#c8302a', .7))], 14, .30); R = RR(2); A = []
    for i in range(9): a = empty(); c_ = ('#ffb02e', '#4ac8e0', '#ff6f6a')[i % 3]; ball(.085, (0, 0, 0), mat('at' + c_, c_, .25, coat=.8, emit=.15), a, seg=24); [_torus(.17, .006, (0, 0, 0), mat('orb', '#ffffff', .4, emit=.4), a, (pi / 2 + q, q * 1.1, 0)) for q in (0, 1.05, -1.05)]; e = ball(.026, (0, 0, 0), mat('ele', '#fff27a', .3, emit=2), a, seg=12); A.append((a, e, R.uniform(0, 6), R.uniform(0, 2 * pi), i))
    cam = Cam(33)
    def f(t, T_):
        g.location = (0, 1.3, .55); g.rotation_euler = (-1.05, 0, 0)
        for a, e, q, b, i in A: u = ease((t - .15 - .10 * i) / .5); r = .25 + .11 * i; a.location = (r * math.cos(b + t * .9) * u, 1.15 + .25 * r * math.sin(b + t * .9), lerp(.55, 1.05 + .13 * i, u) + .03 * math.sin(t * 4 + q)); a.scale = (max(.001, u),) * 3; a.rotation_euler = (t * .8 + q, t * 1.1, 0); e.location = (.17 * math.cos(t * 9 + q), 0, .17 * math.sin(t * 9 + q))
        cam.put(lerp((.3, -2.2, 1.75), (-.1, -1.7, 1.70), ease(t / T_)), (0, 1.3, 1.18), None, .006, t)
    return f
def s_reads():
    office(); m = mate('wow'); g, T = page(.38, .50, [], 9, .14); cam = Cam(33)
    def f(t, T_): stand(m); cam_face(m, 0, 2.3, 0, .05); [arm(m, i, 1.15, -.28, .75) for i in (0, 1)]; g.location = (0, 1.84, 1.12 + .01 * math.sin(t * 5)); g.rotation_euler = (.35, 0, pi); m['head'].rotation_euler = (.16, 0, .16 * math.sin(t * 9)); blink_p(m, t, (.5,)); cam.put(lerp((.3, -.5, 1.50), (.08, .05, 1.52), ease(t / T_)), (0, 2.2, 1.34), None, .006, t)
    return f
def s_wewe():
    """Circled in red, all the way through."""
    drape(3, '#4f8fa8'); g, T = page(1.25, 1.62, [], 0, .5, False); L = (('And so', 'find'), ('that', 'can heat'), ('atoms. Then', ''), ('cool them.', 'saw'), ('what', 'expected.')); R = []; rd = mat('red7', '#c8302a', .7)
    for i, (u, v) in enumerate(L):
        W = [text(q, .105 if j != 1 else .125, (0, -.010, .58 - .27 * i), (ink(), rd, ink())[j], parent=g, depth=.002, align='LEFT') for j, q in enumerate((u, 'We' if i == 3 else 'we', v)) if q]; bpy.context.view_layer.update(); wd = [o.dimensions.x for o in W]; x = -(sum(wd) + .05 * (len(W) - 1)) / 2
        for j, o in enumerate(W):
            o.location.x = x
            if j == 1: R.append(_torus(1, .07, (x + wd[1] / 2, -.016, .58 - .27 * i - .012), rd, g, (pi / 2, 0, 0)))
            x += wd[j] + .05
    cam = Cam(33)
    def f(t, T_): g.location = (0, 1.0, .86); g.rotation_euler = (-.08, 0, .02 * math.sin(t * 2)); [setattr(o, 'scale', (.125 * max(.001, k), .080 * max(.001, k), .1 * max(.001, k))) for i, o in enumerate(R) for k in (ease((t - .35 - .30 * i) / .16) * (1 + .3 * bl(t - .5 - .30 * i, .1)),)]; cam.put(lerp((.25, -2.2, 1.0), (.0, -1.95, .95), ease(t / T_)), (0, 1, .98), None, .006, t)
    return f
def s_only():
    w, p, c = base('sad'); m = mate('wow'); cam = Cam(33)
    def f(t, T_): seated(p, -.12, 1.02); [arm(p, i, .8, -.05, .9) for i in (0, 1)]; p['head'].rotation_euler = (-.15, 0, .0); stand(m); cam_face(m, .24, 2.75, 0, .15); arm(m, 1, 1.45 * ease((t - .1) / .2), .05, .05); arm(m, 0, .5, .2, 1.7); m['head'].rotation_euler = (.12, .04 * math.sin(t * 9), 0); blink_p(m, t, (.6,)); c['root'].location = (.66, 1.85, .78); shake(c, t); c['head'].rotation_euler.z = .5; cam.put(lerp((.65, -1.2, 1.9), (.45, -.9, 1.8), t / T_), (-.02, 2.2, 1.26), None, .006, t)
    return f
def s_back():
    """Returned to sender."""
    sky('#4a9ae8', '#a8d4f4', '#eef4f8', .9); sun((.8, .2, -.5), 4, '#fff0d4', .02); bpy.context.scene.view_settings.exposure = .8; box((40, 40, .2), (0, 10, -.1), mat('snw', '#f4f8ff', .9, bump=.3, bump_scale=2)); [(cyl(.12, 1.2, (x, y, .5), mat('trk', '#6a4a34', .9)), lathe([(1.1, 0), (.75, .9), (.9, .8), (.5, 1.7), (.6, 1.6), (.02, 2.7)], mat('fir', '#3f7a5a', .9, bump=.6, vary=.3), (x, y, .8), seg=18)) for x, y in ((-2.8, 8), (2.4, 9), (.2, 12), (-5, 12), (5, 13))]
    b = mat('mbx', '#2f5fa8', .35, coat=.6); box((.10, .10, 1.05), (0, 3, .5), mat('post', '#8a5a34', .8), bevel=.01); box((.52, .8, .36), (0, 3, 1.16), b, bevel=.03); cyl(.26, .8, (0, 3, 1.34), b, rot=(pi / 2, 0, 0)); ball((.235, .01, .27), (0, 2.598, 1.28), mat('hol', '#10141c', .9)); d = empty((0, 2.58, 1.02)); box((.50, .03, .50), (0, 0, .25), b, parent=d, bevel=.015); fl = empty((.28, 3.1, 1.2)); box((.02, .06, .36), (0, 0, .16), mat('red7', '#c8302a', .7), parent=fl); box((.02, .20, .13), (0, -.08, .29), mat('red7', '#c8302a', .7), parent=fl); e = env(0); e.scale = (2.6,) * 3; text('NO', .070, (-.02, -.012, -.02), mat('red7', '#c8302a', .7), rot=(pi / 2, .25, 0), parent=e, depth=.002); cam = Cam(33)
    def f(t, T_): u = ease((t - .12) / .15); d.rotation_euler.x = 1.75 * u; v = max(0, t - .25); k = min(1, v / .7); e.location = (.02, lerp(2.7, 1.25, k), lerp(1.25, 1.42, k) + .35 * math.sin(pi * k)) if v > 0 else (0, 3, -3); e.rotation_euler = (2 * pi * ease(k), 0, .1 * math.sin(t * 6)); cam.put(lerp((.35, -.9, 1.5), (.1, -.7, 1.5), ease(t / T_)), (0, 3, 1.38), None, .006 + .02 * bl(t - .3, .1), t)
    return f
def s_type():
    """No delete key."""
    drape(3, '#4f8fa8'); g, c, K, pg = writer(0, 1.25, .0, 0, 2.5); keyz(K); cam = Cam(33)
    def f(t, T_): typing(K, c, t, 12); cam.put(lerp((-.9, -.9, 1.55), (.7, -.9, 1.35), ease(t / T_)), (0, 1.15, .42), None, .010, t)
    return f
def s_pile():
    """All of it. Again."""
    w, p, c = base('sad'); P = [box((.30, .40, .012), (0, 0, -9), mat('ppr%d' % (i % 2), ('#fffdf6', '#f4ecdc')[i % 2], .9)) for i in range(70)]; R = RR(5); Q = [(R.uniform(-.02, .02), R.uniform(-.02, .02), R.uniform(-.12, .12)) for _ in P]; cam = Cam(32)
    def f(t, T_):
        seated(p, -.12, 1.02); u = ease((t - 1.6) / .3); [arm(p, i, lerp(.8, 1.25, u), lerp(-.05, .35, u), lerp(.9, .5, u)) for i in (0, 1)]; p['body'].rotation_euler.x = -.42 * u; p['head'].rotation_euler = (.1 - .55 * u + .9 * u, 0, 0); typing(w[2], w[1], min(t, .0))
        for i, (o, (a, b, r)) in enumerate(zip(P, Q)): v = (t - .1 - i * .020) / .22; z = .80 + .0125 * i; o.location = (-.80 + a, 1.85 + b, z + 1.2 * (1 - ease(v))) if v > 0 else (0, 0, -9); o.rotation_euler = (0, 0, r)
        c['root'].location = (.66, 1.85, .78); shake(c, t); c['head'].rotation_euler = (-.18 * ease(t / 1.2), 0, -.55 + .1 * math.sin(t)); blinkc(c, t, .9, 2.4); cam.put(lerp((.5, -1.5, 1.6), (.2, -1.35, 1.75), ease(t / T_)), (-.06, 2.0, 1.16), None, .006 + .02 * bl(t - 1.9, .12), t)
    return f
def s_lookc():
    office(); desk(1.85, .78); c = chester(.60); cam = Cam(33)
    def f(t, T_): c['root'].location = (0, 1.85, .78); shake(c, t, .02); u = ease((t - .25) / .25); c['head'].rotation_euler = (.0, .18 * ease((t - .8) / .2), lerp(.7, .0, u)); blinkc(c, t, .30, 1.0); cam.put(lerp((.15, .15, 1.28), (.05, .45, 1.28), ease(t / T_)), (0, 1.8, 1.22), None, .004, t)
    return f
def s_lookj():
    """Over the cat's shoulder."""
    office(); p = jack('wow'); c = chester(.60); cam = Cam(33)
    def f(t, T_): stand(p); cam_face(p, -.20, 2.45, -.08, .12); p['body'].rotation_euler.x = -.15; u = ease((t - .5) / .25); p['head'].rotation_euler = (.16, .18 * u, .10); [arm(p, i, .55, .05, 1.2) for i in (0, 1)]; blink_p(p, t, (.35, .95)); c['root'].location = (.36, .95, .40); c['root'].rotation_euler.z = pi + .1; c['head'].rotation_euler = (-.22, -.15 * u, .0); cam.put(lerp((.20, -.95, 1.48), (.14, -.75, 1.45), ease(t / T_)), (.0, 2.4, 1.28), None, .004, t)
    return f
def s_adds():
    """An idea, with glasses."""
    office(); desk(1.85, .78); c = chester(.60, specs=True); b = ball((.085, .085, .10), (0, 0, -9), mat('blbx', '#ffe27a', .2, emit=3.5)); bs = cyl(.042, .07, (0, 0, -.11), mat('chrm', '#dfe6ea', .15, .95), parent=b); cam = Cam(33); p = jack(); 
    def f(t, T_): c['root'].location = (0, 1.85, .78); shake(c, t, .03); blinkc(c, t, 1.25); u = ease((t - .55) / .35); c['specs'].location = (0, -.265 - .4 * (1 - u), .02 + 1.0 * (1 - u)); c['head'].rotation_euler.x = -.12 * (1 - u) + .05; k = ease((t - .15) / .2) * (1 + .2 * bl(t - .35, .1)) * (1 - ease((t - .75) / .2)); b.location = (.0, 1.9, 1.86); b.scale = (.085 * 0 + max(.001, k),) * 3; stand(p); cam_face(p, -.72, 2.9, 0, -.4); p['head'].rotation_euler = (.2, 0, -.2); [arm(p, i, .6, -.1, 1.6) for i in (0, 1)]; blink_p(p, t, (.8,)); cam.put(lerp((.25, -.35, 1.42), (.05, -.05, 1.38), ease(t / T_)), (-.05, 1.9, 1.34), None, .005, t)
    return f
def s_fdc():
    """Typed in, letter by letter."""
    drape(3, '#4f8fa8'); g, T = page(1.25, 1.62, [('ONLY ATOMS', .001, 9, ink()), ('J. H. HETHERINGTON', .098, .60, ink()), ('and', .085, .44, ink())], 9, -.05); N = [text('F. D. C. WILLARD'[:i], .135, (-.565, -.012, .20), mat('blu7', '#1f5fc0', .7), parent=g, depth=.002, align='LEFT') for i in range(1, 17)]; cam = Cam(33); c = chester(.75, specs=True)
    def f(t, T_): g.location = (0, 1.0, .80); g.rotation_euler = (-.06, 0, 0); n = min(16, int((t - .08) / .085)); [setattr(o, 'hide_render', i != n - 1) for i, o in enumerate(N)]; c['root'].location = (.30, 1.6, 1.13); shake(c, t, .04); blinkc(c, t, .9); c['head'].rotation_euler.x = .22; cam.put(lerp((.2, -2.0, 1.15), (.0, -1.75, 1.20), ease(t / T_)), (0, 1, 1.08), None, .005, t)
    return f
def s_resp():
    """Very respectable."""
    drape(2.6, '#7a2f3a'); c = chester(1.02, specs=True, tie=True); ball((.52, .30, .14), (0, 1.35, .12), mat('csh', '#3f5fb0', .7, sheen=.8)); m = mat('gfr', '#e0a83a', .25, .85, bump=.3, bump_scale=12); [box(s, l, m, bevel=.03) for s, l in (((1.36, .12, .14), (0, .95, .10)), ((1.36, .12, .14), (0, .95, 1.60)), ((.14, .12, 1.36), (-.63, .95, .85)), ((.14, .12, 1.36), (.63, .95, .85)))]; cam = Cam(33)
    def f(t, T_): c['root'].location = (0, 1.3, .20); shake(c, t, .015); c['head'].rotation_euler = (-.10 * ease(t / .5), 0, .22 * ease((t - .3) / .3)); blinkc(c, t, .65); cam.put(lerp((.15, -2.05, 1.0), (.0, -1.35, .98), ease(t / T_)), (0, 1, .88), None, .004, t)
    return f
def mag(i=0):
    g = empty(); box((.60, .03, .80), (0, 0, 0), mat('mgc%d' % (i % 3), ('#1f5f9a', '#c8402f', '#2f7a5a')[i % 3], .4, coat=.5), parent=g, bevel=.004); box((.58, .032, .78), (.012, .004, 0), mat('ppr', '#fffdf6', .9), parent=g); text('PHYSICS', .115, (0, -.018, .28), mat('wht2', '#ffffff', .6), parent=g, depth=.002); [_torus(.15, .008, (0, -.02, -.05), mat('orb2', '#ffe27a', .5, emit=.3), g, (pi / 2 + .0, a, 0)).__setattr__('scale', (1, .42, 1)) for a in (0, 1.05, -1.05)]; ball(.035, (0, -.022, -.05), mat('orb2', '#ffe27a', .5, emit=.3), g, seg=16); return g
def s_journal():
    """In print."""
    drape(3.4, '#4f8fa8'); M = [mag(i) for i in range(3)]; L = M + copies(M, 0) ; L = copies(M, 17); g, T = paper2(); c = chester(.62, specs=True, tie=True); CF = [(ball((.02, .006, .02), (0, 0, -9), mat('cf%d' % (i % 4), ('#ff5a5a', '#ffd23f', '#5ac8ff', '#7adf7a')[i % 4], .6), seg=8), RR(i).uniform(-.9, .9), RR(i + 90).uniform(0, 1)) for i in range(60)]; R = RR(8); Q = [(R.uniform(-.05, .05), R.uniform(-.04, .04), R.uniform(-.25, .25)) for _ in L]; cam = Cam(33)
    def f(t, T_):
        for i, (o, (a, b, r)) in enumerate(zip(L, Q)): v = (t - .03 - .065 * i) / .2; o.location = (a, 1.45 + b, .02 + .038 * i + 1.6 * (1 - ease(v))) if v > 0 else (0, 0, -9); o.rotation_euler = (-pi / 2, 0, r)
        g.location = (0, 0, -9); k = ease((t - 1.30) / .22); c['root'].location = (0, 1.5, .02 + .038 * 17 + 1.5 * (1 - k)) if t > 1.28 else (0, 0, -9); shake(c, t, .03); blinkc(c, t, 1.9); c['head'].rotation_euler.x = -.08
        for o, x, q in CF: v = t - 1.5 - .25 * q; o.location = (x * (.6 + .4 * v), 1.1 + .4 * q, 2.1 - .9 * v + .06 * math.sin(v * 9 + q * 9)) if v > 0 else (0, 0, -9); o.rotation_euler = (v * 7, v * 5, 0)
        cam.put(lerp((.4, -2.0, 1.25), (.05, -1.75, 1.35), ease(t / T_)), lerp((0, 1.4, .62), (0, 1.4, 1.00), ease((t - .9) / .6)), None, .006, t)
    return f
def s_sends():
    """Signed copies go out."""
    w, p, c = base(); E = copies([env(i) for i in range(3)], 26); R = RR(4); Q = [(R.uniform(-1.1, 1.1), R.uniform(.3, 1.2), R.uniform(0, 6)) for _ in E]; cam = Cam(32)
    def f(t, T_):
        seated(p, -.12, 1.02); k = t * 2.6; [arm(p, i, 1.0 + 1.5 * max(0, math.sin(2 * pi * k / 2 + i * pi)), -.1, .6) for i in (0, 1)]; p['head'].rotation_euler = (-.05, 0, .25 * math.sin(k * pi)); typing(w[2], w[1], 0)
        for i, (o, (x, h, a)) in enumerate(zip(E, Q)): v = (t - .05 - .09 * i) / 1.1; o.location = (lerp(-.12, x * 1.5, v), lerp(1.3, 3.3, v), 1.15 + 1.5 * h * math.sin(min(1, max(0, v)) * 2.2)) if 0 < v < 1.15 else (0, 0, -9); o.scale = (1.35,) * 3; o.rotation_euler = (.5 * math.sin(a + t * 6), t * 3 + a, .6 * math.sin(a))
        c['root'].location = (.66, 1.85, .78); shake(c, t); c['head'].rotation_euler = (-.30 * max(0, math.sin(t * 4)), 0, -.5 * math.sin(t * 3)); blinkc(c, t, 1.4); cam.put(lerp((.5, -1.5, 1.6), (.2, -1.8, 1.8), ease(t / T_)), (.05, 2.0, 1.35), None, .006, t)
    return f
def s_print():
    """Signed by the co-author."""
    drape(3, '#4f8fa8'); g, T = page(1.25, 1.62, [('SIGNED', .10, .55, ink())], 6, .36); tube([(-.42, -.012, -.10), (-.34, -.012, .02), (-.30, -.012, -.14), (-.22, -.012, .0), (-.16, -.012, -.10), (-.08, -.012, -.02), (.02, -.012, -.09), (.12, -.012, -.04)], .009, mat('blu7', '#1f5fc0', .7), g); q = mat('blu7', '#1f5fc0', .7); pw = empty((.20, -.012, -.42), g); ball((.105, .006, .085), (0, 0, 0), q, pw); [ball((.036, .006, .048), (x, 0, z), q, pw, (0, r, 0), 20) for x, z, r in ((-.125, .085, -.4), (-.045, .14, -.12), (.045, .14, .12), (.125, .085, .4))]
    a = empty(); d = mat('paw', '#3a2620', .9, sheen=.8, bump=.8, bump_scale=60); tube([(0, .0, 0), (.25, -.50, -.28), (.5, -1.1, -.75)], .115, d, a, [1, 1.05, 1.15]); ball((.15, .10, .135), (0, .0, .02), d, a); [ball((.045, .05, .055), (x, .0, .125 - abs(x) * .4), d, a, seg=18) for x in (-.095, -.032, .032, .095)]; cam = Cam(33)
    def f(t, T_): g.location = (0, 1.0, .86); g.rotation_euler = (-.08, 0, 0); dn = ease((t - .75) / .25); up = ease((t - 1.25) / .35); pw.scale = (1, 1, 1) if t > 1.0 else (.001,) * 3; a.location = lerp(lerp((.95, .0, -.35), (.20, .90, .44), dn), (1.1, -.1, -.5), up); cam.put(lerp((.2, -2.0, .95), (.05, -1.65, .78), ease(t / T_)), lerp((.02, 1, .85), (.05, 1, .74), ease(t / T_)), None, .005 + .02 * bl(t - 1.0, .1), t)
    return f
def s_solo():
    """The cat works late, alone."""
    office(exp=.62); desk(); w = writer(-.28, 1.58); keyz(w[2]); chair(.0, .3); c = chester(.60, specs=True, tie=True); lp = empty((-.72, 1.9, .78)); cyl(.11, .03, (0, 0, .015), mat('brs', '#e0a83a', .25, .9), parent=lp); cyl(.014, .42, (0, 0, .22), mat('brs', '#e0a83a', .25, .9), parent=lp); lathe([(.19, 0), (.07, .17), (.06, .17), (.17, .0)], mat('lsh', '#3f9a5a', .4, coat=.5, emit=.25), (0, 0, .36), lp); pt((-.72, 1.85, 1.1), 12, '#ffd08a', .1); d = mat('paw', '#3a2620', .9, sheen=.8, bump=.8, bump_scale=60); A = [empty((q * .11, 1.72, 1.02)) for q in (1, -1)]; [setattr(a.rotation_euler, 'z', -.6) for a in A]; [(tube([(0, .10, .05), (0, .0, .0), (0, -.10, -.03)], .038, d, a), ball((.048, .060, .036), (0, -.13, -.035), d, a, seg=18)) for a in A]; mg = mug(None, '#e0453a'); mg.location = (.62, 1.7, .78); cam = Cam(33)
    def f(t, T_): w[0].rotation_euler.z = pi - .9; typing(w[2], w[1], t, 10); c['root'].location = (.20, 1.92, .78); c['root'].rotation_euler.z = -.55; shake(c, t, .03); blinkc(c, t, 1.0, 2.9); u = ease((t - 2.5) / .25); c['head'].rotation_euler = (.24 - .3 * u, .05 * math.sin(t * 6), -.15 + .7 * u); [(setattr(a, 'location', (-.08 + (1, -1)[i] * .07, 1.79 - (1, -1)[i] * .045, .985 + .045 * abs(math.sin(t * 15 + i * 1.6)) * (1 - u)))) for i, a in enumerate(A)]; cam.put(lerp((.55, -.75, 1.65), (.1, -.15, 1.45), ease(t / T_)), (0, 1.9, 1.20), None, .005, t)
    return f
def s_alone():
    """All by himself."""
    drape(3, '#7a2f3a'); g, T = page(1.25, 1.62, [('LA RECHERCHE' if 0 else 'LA SCIENCE', .13, .60, mat('red7', '#c8302a', .7)), ('par', .10, .40, ink()), ('F. D. C. WILLARD', .118, .20, mat('blu7', '#1f5fc0', .7))], 10, .0); cam = Cam(33); c = chester(.75, specs=True, tie=True)
    def f(t, T_): g.location = (0, 1.0, .80); g.rotation_euler = (-.06, 0, 0); c['root'].location = (-.28, 1.6, 1.13); shake(c, t, .03); blinkc(c, t, .8); c['head'].rotation_euler = (-.05, .12 * ease((t - .9) / .2), -.15); cam.put(lerp((.15, -2.05, 1.15), (.0, -1.8, 1.20), ease(t / T_)), (0, 1, 1.10), None, .005, t)
    return f
def s_french():
    """Bien sur."""
    sky('#5aa8f0', '#b8dcf6', '#fbe8d0', .9); sun((.8, .2, -.5), 3.6, '#fff0d4', .02); bpy.context.scene.view_settings.exposure = .78; box((40, 60, .2), (0, 20, -.1), mat('lwn', '#7ab04a', .9, vary=.3)); m = mat('efl2', '#8a6a4a', .6); g = empty((.9, 14, 0)); [tube([(a * 1.5, b * 1.5, 0), (a * .8, b * .8, 2.2), (a * .35, b * .35, 4.6), (0, 0, 9)], .14, m, g, [1.3, 1, .8, .4]) for a in (1, -1) for b in (1, -1)]; [box((s, s, .22), (0, 0, z), m, parent=g) for s, z in ((2.1, 1.9), (1.1, 4.0))]; [tube([(-1.1, -1.1 * 1.2, .4), (0, -1.35, 1.35), (1.1, -1.1 * 1.2, .4)], .08, m, g)]; c = chester(.78, tie=True, beret=True); cyl(.68, .05, (0, 1.5, .28), mat('wht2', '#ffffff', .6)); cyl(.05, .3, (0, 1.5, .13), mat('irn2', '#2a2d33', .5)); cyl(.3, .03, (0, 1.5, .015), mat('irn2', '#2a2d33', .5)); tube([(.30, 1.15, .36), (.42, 1.08, .42), (.56, 1.1, .36)], .055, mat('crs', '#d8923f', .6, bump=.5, bump_scale=18), None, [.4, 1.2, .4]); cam = Cam(33)
    def f(t, T_): c['root'].location = (-.08, 1.55, .30); shake(c, t, .02); u = ease((t - .35) / .2); c['head'].rotation_euler = (-.08 * u, -.16 * u, .25 * (1 - u)); blinkc(c, t, .4); cam.put(lerp((.2, -1.5, 1.2), (.05, -1.15, 1.15), ease(t / T_)), (0, 1.5, 1.0), None, .005, t)
    return f
def s_cta():
    """Both of us."""
    office(); desk(1.55, .78); p = jack('happy'); c = chester(.60, specs=True, tie=True); d = mat('paw', '#3a2620', .9, sheen=.8, bump=.8, bump_scale=60); a = empty(); tube([(0, 0, 0), (.03, -.02, .11), (.05, -.04, .23)], .038, d, a); ball((.050, .045, .052), (.055, -.05, .26), d, a, seg=18); cam = Cam(33)
    def f(t, T_): stand(p); cam_face(p, -.36, 2.25, 0, -.08); arm(p, 1, 2.75, -.25 - .2 * math.sin(t * 9), .25); arm(p, 0, .3, .15, .4); p['head'].rotation_euler = (.04, .06 * math.sin(t * 4), .45 * bl(t - 2.2, .3)); blink_p(p, t, (.8, 2.6)); c['root'].location = (.40, 1.60, .78); shake(c, t, .03); blinkc(c, t, 1.2, 2.9); u = ease((t - 1.9) / .25); c['head'].rotation_euler.y = .16 * u; a.location = (.58, 1.47, 1.02); a.rotation_euler = (0, lerp(2.6, .28 + .18 * math.sin(t * 10), u), 0); cam.put(lerp((.3, -1.35, 1.55), (.05, -1.0, 1.50), ease(t / T_)), (.0, 2, 1.32), None, .006, t)
    return f
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
