"""Episode: Her Paper Plane Stayed Up for Three Weeks.  Usage: python paperplane.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. Amara in Texas, Hana in Japan, and one paper plane that faces -Y."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from octopus import world, pt, see_through, pane, blinkk
from pizza import text, stars, earth, atmos
FPS = 24
SHOTS = {'window': 2.2, 'land': 1.65, 'weeks': 2.1, 'open': 1.75, 'note': 1.35, 'record': 3.15, 'help': 1.4, 'roof': 1.95, 'throw': 2.45, 'wind': 2.4, 'birds': 1.85, 'clouds': 1.9, 'jet': 3.1, 'river': 1.3, 'fast': 4.1, 'world': 1.55, 'twice': .65, 'letgo': 1.75, 'tap': 3.75, 'again': 1.1, 'word': .95, 'hi': .85, 'cta': 4.7}
FAST = {'window', 'throw', 'wind', 'fast'}
RR = lambda s: random.Random(s)
def hnd(p, i, v=(0, .03, -.29)): bpy.context.view_layer.update(); return p['elbows'][i].matrix_world @ Vector(v)
def at(p, x, y, z=0, yaw=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = pi + yaw
def amara(face='happy'): p = person(skin='#7a4a2c', hair='#17100d', shirt='#f2545b', pants='#3f6fb0', shoes='#f4f0e6', style='bald', face=face, scale=.78, head=1.5); lids(p); h = p['head']; m = mat('puff', '#17100d', .9, bump=1.2, bump_scale=40, sheen=.3); ball((.168, .165, .135), (0, -.028, .215), m, h); [ball((.115, .11, .115), (s * .165, -.035, .325), m, h) for s in (1, -1)]; [_torus(.050, .016, (s * .115, -.03, .285), mat('tie', '#ff6a8a', .5), h, (0, s * .8, 0)) for s in (1, -1)]; return p
def hana(face='happy'): p = person(skin='#f3cfac', hair='#1a1416', shirt='#5fc4b0', pants='#4a5a8a', shoes='#f4f0e6', style='long', face=face, scale=.78, head=1.5); lids(p); ball((.030, .020, .030), (.10, .125, .255), mat('clipf', '#ff8fb0', .4, coat=.5), p['head']); return p
def paper_m(worn=False): m = mat('paperw' if worn else 'paperp', '#ffc21f' if worn else '#ffcc2e', .85, vary=.16 if worn else .03, bump=.35 if worn else .1, bump_scale=14, sss=.1, emit=.06); return m
def dart(s=.16, worn=False, parent=None):
    """Folded dart, nose at -Y."""
    g = empty(parent=parent, name='dart'); g.scale = (s,) * 3; v = [(0, -1, 0), (-.66, .8, .13), (-.05, .8, .05), (0, .8, -.27), (.05, .8, .05), (.66, .8, .13), (-.30, .8, .10), (.30, .8, .10)]; me = bpy.data.meshes.new('dart'); me.from_pydata(v, [], [(0, 1, 6), (0, 6, 2), (0, 2, 3), (0, 3, 4), (0, 4, 7), (0, 7, 5)]); me.materials.append(paper_m(worn)); o = bpy.data.objects.new('dart', me); bpy.context.collection.objects.link(o); o.parent = g; o.modifiers.new('s', 'SOLIDIFY').thickness = .018; ln = mat('pen', '#c98a10', .8); [tube([(q * .10, -.55 + .0, .030), (q * .36, .74, .125)], .006, ln, g) for q in (1, -1)]
    if worn: [ball((.055, .055, .010), (x, y, z), mat('stk%d' % i, c, .5), g, (0, -.13 * (1 if x > 0 else -1), 0), seg=20) for i, (x, y, z, c) in enumerate(((.33, .52, .115, '#ff5f5f'), (-.30, .35, .10, '#3fa0e0'), (-.42, .66, .125, '#ffffff')))]; ball((.13, .035, .012), (.20, .18, .10), mat('leafp', '#6fae45', .7), g, (0, -.2, .7), seg=20)
    return g
def aim(o, v, roll=0, pitch=0): """Point the dart's nose along v."""; q = Vector(v).normalized().to_track_quat('-Y', 'Z'); o.rotation_mode = 'QUATERNION'; from mathutils import Quaternion; o.rotation_quaternion = q @ Quaternion((0, 1, 0), roll) @ Quaternion((1, 0, 0), pitch)
class Streaks:
    """Visible wind: long soft lines rushing along d inside a box."""
    def __init__(s, n, lo, hi, L=1.2, r=.010, seed=3, col='#ffffff', e=.9): R = RR(seed); m = mat('wind' + col, col, .8, emit=e); see_through(m, m.node_tree.nodes['Principled BSDF'].outputs[0], .45); s.lo, s.hi = lo, hi; s.o = [(ball(1, (0, 0, -999), m, seg=10), [R.uniform(a, b) for a, b in zip(lo, hi)], R.uniform(.6, 1.4), R.uniform(.7, 1.3)) for _ in range(n)]; s.L, s.r = L, r; [setattr(o, 'visible_shadow', False) for o, *_ in s.o]
    def put(s, t, v, ax=0, k=1.0, wob=.1):
        W = s.hi[ax] - s.lo[ax]
        for i, (o, p, l, q) in enumerate(s.o): c = list(p); c[ax] = s.lo[ax] + (p[ax] - s.lo[ax] + v * q * t) % W; c[2] += wob * math.sin(t * 2 + i); o.location = c; z = [s.r * l] * 3; z[ax] = s.L * l * .5; o.scale = [max(.0001, a * k) for a in z]
def note(s='IS ANYBODY', s2='OUT THERE?', w=.50):
    g = empty(); box((w, .004, w * 1.25), (0, 0, 0), paper_m(True), parent=g); cr = mat('crs', '#d99a10', .9); [box((w, .001, .0025), (0, -.003, z * w), cr, parent=g) for z in (-.3, 0, .3)]; box((.0025, .001, w * 1.25), (0, -.003, 0), cr, parent=g); pk = mat('crayon', '#3a4fb0', .8); text(s, w * .125, (0, -.005, w * .22), pk, (pi / 2, .03, 0), g, .0006); s2 and text(s2, w * .125, (0, -.005, w * .04), pk, (pi / 2, -.03, 0), g, .0006); ball((w * .055, .002, w * .055), (w * .28, -.005, -w * .32), mat('crayy', '#ff6a4a', .8), g, seg=20); return g
# ---------- rooms ----------
def bedroom(kind='japan', night=False):
    """Window wall at y = 2.4; window opening 1.5 wide from z .95 to 2.35."""
    jp = kind == 'japan'; sky(*(('#0c1638', '#1f2f66', '#4a4f8a') if night else ('#5fb4f0', '#bfe4fa', '#fdeaf0')), .5 if night else .9); w = mat('wl' + kind, '#f6dfe4' if jp else '#3f6f9a', .9); Y = 2.4; [box(s, c, w) for s, c in (((3.2, .16, 4), (-2.35, Y, 2)), ((3.2, .16, 4), (2.35, Y, 2)), ((1.5, .16, .95), (0, Y, .475)), ((1.5, .16, 1.65), (0, Y, 3.175)))]; box((8, 6, .1), (0, 0, -.05), mat('flb', '#c99a64', .5, bump=.25, coat=.2)); wh = mat('trim', '#fffaf0', .5); [box(s, c, wh, bevel=.01) for s, c in (((1.74, .24, .10), (0, Y - .03, .93)), ((1.70, .21, .09), (0, Y - .02, 2.37)), ((.09, .20, 1.44), (.79, Y - .02, 1.65)), ((.09, .20, 1.44), (-.79, Y - .02, 1.65)))]; cu = mat('cu' + kind, '#ff9fb8' if jp else '#ffb84a', .9, sheen=.5); C = []
    for s in (1, -1): g = empty((s * .78, Y - .20, 2.50)); [tube([(s * (.02 + i * .075), .015 * (i % 2), 0), (s * (.03 + i * .07), .02 * (i % 2), -.8), (s * (.02 + i * .078), .015 * (i % 2), -1.62)], .050, cu, g, [.9, 1, 1.1]) for i in range(6)]; C.append(g)
    cyl(.018, 2.6, (0, Y - .20, 2.52), mat('rod', '#8a5a34', .4), rot=(0, pi / 2, 0)); gr = mat('grw', '#7fbf5f', .95, vary=.3)
    if jp: box((90, 40, .2), (0, 26, -.6), gr); fu = mat('fuji', '#6f8fc0', .9); lathe([(0, 15), (1.6, 14.8), (7, 7), (15, 1.5), (22, 0)], fu, loc=(1, 62, -1)); lathe([(0, 15.1), (1.7, 14.9), (4.2, 11.2), (3.9, 11.0), (0, 14.6)], mat('snow', '#ffffff', .8), loc=(1, 61.9, -1)); pk = mat('sakura', '#ffb3cc', .8, sss=.3, bump=.9, bump_scale=6); cyl(.10, 3, (-1.15, 5.2, .9), mat('bark', '#5a3f34', .9), .05); R = RR(2); [ball(R.uniform(.35, .6), (-1.15 + R.uniform(-.9, .9), 5.2 + R.uniform(-.4, .4), 2.5 + R.uniform(-.4, .7)), pk, seg=20) for _ in range(12)]; [box((3, 3, 2.0), (x, y, .4), mat('hs%d' % i, c, .8)) for i, (x, y, c) in enumerate(((3.5, 13, '#f0e2c8'), (-4, 16, '#d9e6ea'), (1.0, 20, '#ead2c0')))]; [cyl(2.5, 1.1, (x, y, 1.95), mat('hrf', '#4a5a78', .7), .9, smooth=False) for x, y in ((3.5, 13), (-4, 16), (1.0, 20))]
    else: box((200, 90, .2), (0, 52, -.6), mat('gtx', '#33415a' if night else '#d9b56a', .95, vary=.3)); m = mat('tower', '#9fb0c8' if night else '#d8dde2', .5, .2); cyl(1.1, 1.3, (1.5, 14, 4.2), m); cyl(1.15, .6, (1.5, 14, 5.1), m, .05); [cyl(.05, 4.2, (1.5 + a * .75, 14 + b * .75, 1.5), m) for a in (1, -1) for b in (1, -1)]; night and ([ball(R.uniform(.05, .11), (R.uniform(-22, 22), 60, R.uniform(4, 30)), mat('st3', '#ffffff', emit=5), seg=8) for R in [RR(4)] for _ in range(110)], ball(2.2, (-7, 58, 15), mat('moon', '#fff4d6', .9, emit=2.0)))
    dk = mat('desk', '#d9a866' if jp else '#a8683c', .5, bump=.2, coat=.2); box((1.9, .72, .05), (0, 1.55, .70), dk, bevel=.01); [cyl(.03, .68, (a * .85, 1.55 + b * .28, .34), dk) for a in (1, -1) for b in (1, -1)]; cp = empty((.70, 1.62, .725)); lathe([(0, 0), (.045, 0), (.05, .11), (.044, .11), (.04, .01)], mat('cup', '#ff7a5a', .4), parent=cp); [cyl(.006, .17, (.015 * math.cos(i * 2), .015 * math.sin(i * 2), .10), mat('pc%d' % i, c, .5), parent=cp, rot=(.15 * math.cos(i * 2), .15 * math.sin(i * 2), 0)) for i, c in enumerate(('#ffc83a', '#3fa0e0', '#4fae4a'))]; [box((.22, .16, .035), (-.70, 1.60, .745 + i * .036), mat('bkp%d' % i, c, .6), (0, 0, .1 * i - .1), bevel=.005) for i, c in enumerate(('#3f6fb0', '#e0a030', '#c8485a'))]
    area((1.8, -2, 3), (0, 1.5, 1), 2, 70 if night else 130, '#ffdfb0' if night else '#fff2e6'); night and pt((.95, 1.2, 1.45), 14, '#ffc070', .1); not night and sun((-.95, 0, .35), 3.2, '#fff0d8', .02); bpy.context.scene.view_settings.exposure = .6; return C
def sway(C, t, k): [setattr(g, 'rotation_euler', (-(.10 + .55 * k) * (1 + .25 * math.sin(t * 9 + i * 2)) * (k > .01), 0, (i * 2 - 1) * .12 * k * math.sin(t * 7))) for i, g in enumerate(C)]
def texas(eve=True): sky('#3f8fe0', '#9fd4f6', '#fbeed2', .95); sun((1.05, 0, .75), 4.0, '#ffd09a', .02); sun((.8, .1, -.5), 2.0, '#ffe6cc', .05); bpy.context.scene.view_settings.exposure = .75; box((400, 400, .2), (0, 150, -4.2), mat('tx', '#d9b56a', .95, vary=.35, bump=.4, bump_scale=2)); [box((1.2, 200, .05), (x, 60, -4.08), mat('rdx', '#8a8078', .9)) for x in (6,)]; rf = mat('roof', '#b5654a', .85, bump=.6, bump_scale=3); box((7, 5, .3), (0, 1.5, -.15), rf, bevel=.02); [box(s, c, mat('par', '#f0dfc0', .8), bevel=.02) for s, c in (((7.2, .22, .42), (0, 4.0, .18)), ((.22, 5, .42), (3.5, 1.5, .18)), ((.22, 5, .42), (-3.5, 1.5, .18)))]; box((.8, .8, 1.1), (1.9, 3.0, .55), mat('chim', '#a8553c', .9, bump=.5)); m = mat('tower', '#e8ecef', .5, .2); cyl(1.5, 1.8, (-5.5, 22, 2.4), m); cyl(1.55, .8, (-5.5, 22, 3.7), m, .05); [cyl(.07, 6, (-5.5 + a, 22 + b, -1.4), m) for a in (1, -1) for b in (1, -1)]; text('TEXAS', .62, (-5.5, 20.46, 2.5), mat('txr', '#c8342a', .6)); w = mat('mill', '#8a8f98', .5, .4); [tube([(4.8 + a * .5, 16 + b * .5, -4), (4.8, 16, 2.6)], .05, w) for a in (1, -1) for b in (1, -1)]; g = empty((4.8, 15.7, 2.6)); [box((.34, .03, 1.0), (.85 * math.sin(a), 0, .85 * math.cos(a)), w, (.3, a, 0), g) for a in (i * pi / 4 for i in range(8))]; [box((3.5, 3, 2.6), (x, y, -2.9), mat('hx%d' % i, c, .85)) for i, (x, y, c) in enumerate(((-9, 30, '#e8d2b0'), (9, 34, '#c9dbe0'), (0, 44, '#e0b8a0')))]; [ball((R.uniform(.5, .9),) * 3, (R.uniform(-30, 30), R.uniform(14, 70), -3.7), mat('bush', '#7f8f4a', .9, bump=1, bump_scale=3), seg=16) for R in [RR(3)] for _ in range(26)]; return g
# ---------- shots ----------
def s_window():
    """In through the window, out of nowhere."""
    C = bedroom(); p = hana('wow'); d = dart(.24, True); S = Streaks(9, (-.5, -1, 1.2), (.5, 4, 2.2), .6, .005); PT = mat('petal', '#ffc4d6', .7, sss=.3); R = RR(5); P = [(ball((.022, .014, .004), (0, 0, -9), PT, seg=10), R.uniform(-.6, .6), R.uniform(1.1, 2.1), R.random()) for _ in range(28)]; cam = Cam(31)
    def f(t, T):
        k = min(1, t / 1.35); sway(C, t, ease(t / .3)); S.put(t, -4.5, 1, ease(t / .3)); a, b, c, e = Vector((.15, 7.5, 2.6)), Vector((-.05, 2.6, 1.75)), Vector((.35, 1.0, 1.85)), Vector((.30, .75, 1.30)); q = lambda s: a * (1 - s) ** 3 + b * 3 * s * (1 - s) ** 2 + c * 3 * s * s * (1 - s) + e * s ** 3; s = t / T; d.location = q(s); aim(d, q(min(1, s + .02)) - q(s - .005), .25 * math.sin(t * 7)); at(p, -.40, 1.0, 0, 0); stand(p); u = ease((t - .55) / .25); [arm(p, i, lerp(.3, 1.5, u), .25, lerp(.3, 1.3, u)) for i in (0, 1)]; p['root'].rotation_euler.z = pi - lerp(1.2, 0, 0) * 0 + .35 - lerp(2.6, 0, ease((t - .1) / .5)); p['head'].rotation_euler = (.12, 0, -.25 - .3 * ease((t - 1.2) / .4)); blink_p(p, t, (1.7,))
        for o, x, z, r in P: a_ = (t * .9 + r) % 1; o.location = (x + .15 * math.sin(a_ * 9), 3.0 - 3.2 * a_, z - .5 * a_ * a_); o.rotation_euler = (a_ * 9, a_ * 7, 0); o.hide_render = t < .2
        cam.put(lerp((.30, -1.5, 1.45), (.10, -1.25, 1.38), ease(t / T)), lerp((.05, 2, 1.55), (.0, 1.2, 1.30), ease(t / T)), None, .012, t)
    return f
def s_land():
    C = bedroom(); p = hana('wow'); d = dart(.17, True); cam = Cam(34)
    def f(t, T): sway(C, t, .35 * (1 - ease(t / 1.4))); at(p, -.02, 2.02 - .0, 0); p['root'].location = (0, 2.02, 0); stand(p); [arm(p, i, .95, -.05, .75) for i in (0, 1)]; s = ease(t / .55); d.location = lerp((.9, .2, 1.5), (.06, 1.45, .775), s); d.location.z += .03 * abs(math.sin(t * 14)) * math.exp(-max(0, t - .5) * 5) * (t > .5); aim(d, (-.62 - .2 * (1 - s), .78, -.02 - .4 * (1 - s))); p['head'].rotation_euler = (-.32, .12 * math.sin(t * 2), .12); blink_p(p, t, (.8, 1.0)); cam.put(lerp((.35, -.5, 1.45), (.12, -.10, 1.38), ease(t / T)), (.0, 1.7, 1.02), None, .008, t)
    return f
def s_weeks():
    """It has clearly been places."""
    C = bedroom(); d = dart(.30, True); cam = Cam(38, 5)
    def f(t, T): sway(C, t, .1); d.location = (0, 1.5, .83); aim(d, (math.sin(.5 + .5 * t) * -1, -math.cos(.5 + .5 * t), .0)); cam.put(lerp((.25, .55, 1.35), (.10, .70, 1.25), ease(t / T)), (0, 1.5, .86), (0, 1.4, .85), .005, t)
    return f
def s_open():
    """Unfolding."""
    C = bedroom(); p = hana('happy'); d = dart(.17, True); n = note(); cam = Cam(35)
    def f(t, T): sway(C, t, .1); p['root'].location = (0, 2.02, 0); p['root'].rotation_euler.z = pi; stand(p); k = ease((t - .55) / .5); [arm(p, i, lerp(1.25, .95, k), lerp(-.12, .02, k), .85) for i in (0, 1)]; a, b = hnd(p, 0), hnd(p, 1); c = (a + b) / 2; d.location = c + Vector((0, -.05, .05)); aim(d, (-.3, -.8, .3)); d.scale = (.17 * max(.001, 1 - k),) * 3; n.location = c + Vector((0, -.06, -.10)); n.scale = (max(.001, k) * .8, 1, max(.001, ease((t - .8) / .4)) * .66); n.rotation_euler = (-.25, .03 * math.sin(t * 3), pi); p['head'].rotation_euler = (-.28, 0, 0); blink_p(p, t, (.5, 1.4)); cam.put(lerp((.3, -.25, 1.45), (.08, -.05, 1.40), ease(t / T)), (0, 1.8, 1.10), None, .007, t)
    return f
def s_note():
    """Over her shoulder."""
    C = bedroom(); n = note(w=.60); p = hana(); cam = Cam(37)
    def f(t, T): sway(C, t, .1); p['root'].location = (0, -3.0, 0); p['root'].rotation_euler.z = 0; stand(p); [arm(p, i, 1.50, .10, .25) for i in (0, 1)]; a, b = hnd(p, 0), hnd(p, 1); n.location = (0, .98, 1.34); n.rotation_euler = (.0, .02 * math.sin(t * 3), 0); p['head'].hide_render = True; cam.put(lerp((.03, .05, 1.42), (.0, .20, 1.40), ease(t / T)), (0, 1, 1.33), None, .006, t)
    return f
def s_record():
    """A gym, a champion, a stopwatch."""
    sky('#fff2dc', '#ffe9c8', '#f0d8b0', .6); box((16, 50, .1), (0, 18, -.05), mat('gym', '#e0a860', .25, coat=.6, bump=.1)); [box((.07, 46, .004), (x, 18, .003), mat('gl%d' % i, c, .5)) for i, (x, c) in enumerate(((-2.2, '#ffffff'), (2.2, '#ffffff'), (0, '#3f7fd0')))]; w = mat('gw', '#8fb8d8', .8); box((16, .2, 9), (0, 30, 4.5), w); [box((.2, 50, 9), (s * 6, 18, 4.5), w) for s in (1, -1)]; [box((1.6, .1, 1.3), (-4 + i * 2.7, 29.8, 6.6), mat('gwn', '#f4fbff', .2, emit=2)) for i in range(4)]; [area((0, 4 + i * 8, 8), (0, 4 + i * 8, 0), 4, 420, '#fff6e6') for i in range(3)]; bpy.context.scene.view_settings.exposure = .4; p = person(skin='#eab894', hair='#8a5a2a', shirt='#e0453a', pants='#2b3a55', shoes='#f2f2f2', style='short', face='wow'); lids(p); j = person(skin='#8a5636', hair='#1a1210', shirt='#2b2f38', pants='#2b2f38', style='curly', glasses=True, collar='#ffffff'); lids(j); d = dart(.34); sw = empty(); wh, st = mat('swf', '#fffdf4', .5), mat('swm', '#c9d2da', .2, .9); cyl(.30, .06, (0, 0, 0), st, parent=sw, rot=(pi / 2, 0, 0)); cyl(.265, .065, (0, -.003, 0), wh, parent=sw, rot=(pi / 2, 0, 0)); cyl(.035, .09, (0, 0, .34), st, parent=sw); [box((.014, .008, .05), (.225 * math.sin(a), -.038, .225 * math.cos(a)), mat('ink2', '#22262c', .6), (0, a, 0), sw) for a in (i * pi / 6 for i in range(12))]; hd = empty((0, -.045, 0), sw); box((.016, .006, .21), (0, 0, .085), mat('hr', '#e0322a', .5), parent=hd); nb = [text(str(i), .15, (0, -.050, -.13), mat('ink2', '#22262c', .6), parent=sw, depth=.001) for i in range(30)]; cam = Cam(31)
    def f(t, T):
        k = ease(t / 2.55); n = min(29, int(29.01 * k)); [setattr(o, 'hide_render', i != n) for i, o in enumerate(nb)]; hd.rotation_euler.y = 2 * pi * 29 / 60 * k; sw.location = (.42, .9, 2.02); sw.rotation_euler = (0, 0, -.1); stand(p); p['root'].location = (-.42, 2.2, 0); p['root'].rotation_euler.z = pi - .15; u = ease(t / .2); arm(p, 1, lerp(2.9, 1.9, u), -.1, .2); arm(p, 0, .3, .2, .6); p['head'].rotation_euler = (.25 - .30 * k, 0, .5 * math.sin(t * 2.1)); blink_p(p, t, (.9, 2.1)); stand(j); j['root'].location = (.62, 2.9, 0); j['root'].rotation_euler.z = pi + .1; arm(j, 0, 1.2, -.1, 1.3); arm(j, 1, .2, .1, .4); j['head'].rotation_euler = (.15, 0, -.3); blink_p(j, t, (1.4, 2.6)); a = t * 2.1 + .6; d.location = (.62 * math.sin(a), 1.25 + .5 * math.cos(a), lerp(1.9, .12, k) + .05 * math.sin(t * 5)); aim(d, (math.cos(a), -math.sin(a) * .8, -.25), -.45) if t < 2.55 else None; cam.put(lerp((.2, -2.7, 1.25), (.0, -2.3, 1.25), ease(t / T)), (0, 2, 1.28), None, .01, t)
    return f
def s_help():
    """Not this one."""
    g = texas(); d = dart(.46); S = Streaks(40, (-3, -1.5, .6), (3, 5, 4.6), 1.3, .010); cam = Cam(33)
    def f(t, T): g.rotation_euler.y = t * 7; S.put(t, 7, 0, ease(t / .3), .15); u = ease(t / T); d.location = (-.45 + .7 * u, 1.5, lerp(1.0, 2.35, u) + .05 * math.sin(t * 9)); aim(d, (.75, -.55, .55 * math.cos(t * 1.5)), .3 * math.sin(t * 8)); cam.put(lerp((.1, -1.9, 1.3), (.1, -1.9, 1.6), u), lerp((0, 2, 1.35), (.1, 2, 2.1), u), None, .02, t * 3)
    return f
def s_roof():
    """One kid, one big sky."""
    g = texas(); p = amara('sad'); d = dart(.16); cam = Cam(33)
    def f(t, T): g.rotation_euler.y = t * .8; at(p, -.02, 2.0, .42 - .79 * .78 - .0, .0); sit(p, .10, -1.2, 1.45); p['root'].location.z = -.27; [arm(p, i, .95, -.12, 1.0) for i in (0, 1)]; d.location = (hnd(p, 0) + hnd(p, 1)) / 2 + Vector((0, -.05, .05)); aim(d, (.5, -.8, .15)); p['head'].rotation_euler = (-.20 + .25 * ease((t - 1.0) / .4), 0, .25 * ease((t - 1.0) / .4)); blink_p(p, t, (.6, 1.5)); cam.put(lerp((.5, -3.0, 1.6), (.10, -.35, 1.02), ease(t / T)), lerp((.3, 4, 1.5), (0, 2, .80), ease(t / T)), None, .008, t)
    return f
def s_throw():
    g = texas(); p = amara('happy'); d = dart(.17); S = Streaks(16, (-2, -3, .8), (2, 4, 2.8), .9, .007); cam = Cam(32)
    def f(t, T):
        g.rotation_euler.y = t * 2; stand(p); at(p, -.05, 2.3, .09 * math.sin(pi * max(0, min(1, (t - .85) / .35)))); w = ease(t / .6); r = ease((t - .85) / .14); arm(p, 0, lerp(lerp(.3, 2.9, w), 1.25, r), .05, lerp(lerp(.3, 1.5, w), .05, r)); arm(p, 1, lerp(.3, 1.2, w), .1, .2); p['body'].rotation_euler.x = lerp(.16 * w, -.25, r); p['head'].rotation_euler = (lerp(.05, .22, r), 0, 0); blink_p(p, t, (.5, 1.7)); h = hnd(p, 0) + Vector((0, -.06, .05)); a = t - .97
        if a < 0: d.location = h; aim(d, (0, -1, .15)); f.h = h
        else: d.location = f.h + Vector((.35 * a, -2.0 * a, .35 * a + .25 * a * a)) if hasattr(f, 'h') else h; aim(d, (.15, -1, .25 + .2 * a), .15 * math.sin(t * 6))
        S.put(t, -4, 1, ease((t - 1.0) / .3)); cam.put(lerp((.55, -1.7, 1.0), (.25, -1.9, 1.25), ease(t / T)), lerp((0, 2.2, 1.05), (.15, 1.0, 1.5), ease((t - .9) / .9)), None, .01, t)
    f.h = Vector((-.1, 1.9, 1.35)); return f
def s_wind():
    """Hey. That's mine."""
    g = texas(); p = amara('wow'); d = dart(.19); S = Streaks(34, (-3, -.5, .5), (3, 5, 3.4), 1.2, .008); cam = Cam(32)
    def f(t, T): g.rotation_euler.y = t * 8; S.put(t, 6, 0, 1, .15); k = t / T; a = 1.0 + t * 4.2; rr = .62 + .25 * k; d.location = (rr * math.sin(a) + .5 * max(0, k - .6), 2.1 + .5 * math.cos(a), 1.35 + .55 * k + 1.6 * max(0, k - .55) ** 1.5); aim(d, (math.cos(a) * rr, -math.sin(a) * .5, .25 + 1.0 * max(0, k - .6)), .5); stand(p); at(p, -.02, 2.1, .16 * abs(math.sin(t * 6.5)), .25 * math.sin(a)); [arm(p, i, 2.75 + .15 * math.sin(t * 13 + i), -.15, .2) for i in (0, 1)]; p['head'].rotation_euler = (.28, 0, .3 * math.sin(a)); blink_p(p, t, (1.1,)); cam.put(lerp((.3, -1.9, 1.15), (.05, -2.3, 1.2), ease(t / T)), lerp((0, 2, 1.2), (0, 2, 1.55), ease(t / T)), None, .015, t * 2)
    return f
def high(c=('#2f7fd8', '#8cc4f2', '#e9f3fa')): sky(*c, .95); sun((.75, .15, -.55), 5.0, '#fff0d4', .015); bpy.context.scene.view_settings.exposure = .85
class Bird:
    def __init__(s, c='#fdfbf4'): g = s.g = empty(); w = mat('bw' + c, c, .8, sss=.2); ball((.13, .30, .12), (0, 0, 0), w, g); ball((.085, .10, .085), (0, -.34, .09), w, g); ball((.10, .16, .03), (0, .34, .02), w, g); cyl(.028, .14, (0, -.47, .08), mat('bill', '#f0a02a', .4), .003, g, (pi / 2, 0, 0)); [(ball((.030, .018, .036), (q * .045, -.415, .125), mat('eyew', '#ffffff', .15, coat=1), g, seg=14), ball((.018, .010, .024), (q * .045, -.430, .125), mat('pupil', '#1c0f0a', .08, coat=1), g, seg=12)) for q in (1, -1)]; s.w = [empty((q * .09, 0, .04), g) for q in (1, -1)]; [ball((.30, .13, .022), (q * .28, .02, 0), w, e) for e, q in zip(s.w, (1, -1))]; [ball((.09, .09, .020), (q * .52, .05, 0), mat('tip', '#3a3f4a', .8), e) for e, q in zip(s.w, (1, -1))]
    def flap(s, t): a = .65 * math.sin(t * 13); s.w[0].rotation_euler.y = -a; s.w[1].rotation_euler.y = a
def s_birds():
    from pilot import clouds
    high(); clouds([((-5, 16, -4), 4.5), ((6, 20, -3), 5), ((0, 30, -7), 8)]); B = [Bird() for _ in range(3)]; d = dart(.42); S = Streaks(22, (-2.5, -1, -3), (2.5, 5, 4), 1.2, .009); box((400, 400, .2), (0, 100, -40), mat('fld', '#8fb05a', .95, vary=.4, bump_scale=.1)); cam = Cam(32)
    def f(t, T):
        S.put(t, 7, 2, 1, 0); d.location = (-.15 + .25 * math.sin(t * 2), .3, -1.5 + 1.75 * t); aim(d, (.25 * math.cos(t * 2), -.75, .75), .2 * math.sin(t * 5))
        for i, b in enumerate(B): b.flap(t + i * .17); b.g.location = ((-.85, .80, .15)[i], (.9, 1.2, 2.2)[i], (.15, .75, 1.35)[i] + .06 * math.sin(t * 6 + i) - .25 * t); lk = max(-.9, min(.9, (d.location.z - b.g.location.z) * .9)); b.g.rotation_euler = (-lk * .5, 0, (.55, -.55, 0)[i])
        cam.put(lerp((.15, -4.1, -.2), (.0, -3.8, .5), ease(t / T)), lerp((0, .5, .0), (0, .5, .65), ease(t / T)), None, .015, t)
    return f
def s_clouds():
    from pilot import clouds
    high(('#1f5fc8', '#6fb4f0', '#dcecfa')); clouds([((-3.2, 5, -1.6), 2.6), ((3.4, 6, -1.4), 2.8), ((0, 9, -2.4), 4.5), ((-7, 18, -2), 6), ((7, 22, -2), 7), ((0, 34, -3), 10)]); m = mat('cloud', '#ffffff', 1.0, sss=.6, emit=.12); R = RR(4); P = [(ball(R.uniform(.10, .26), (0, 0, -99), m, seg=16), R.uniform(0, 6.3), R.uniform(.5, 1.5), R.uniform(.3, 1.3)) for _ in range(40)]; d = dart(.42); S = Streaks(16, (-2, -1, -3), (2, 5, 4), 1.2, .008); cam = Cam(32)
    def f(t, T):
        S.put(t, 7, 2, ease((t - .3) / .3), 0); z = -1.9 + 2.6 * ease(t / 1.1) + .35 * t; d.location = (.1 * math.sin(t * 3), .6, z); aim(d, (.15, -.7, .8 - .5 * ease((t - .9) / .6)), .25 * math.sin(t * 5))
        for o, a, r, v in P: q = max(0, t - .28); e = 1 - math.exp(-q * 3); o.location = (math.cos(a) * r * (.3 + .9 * e), .9 + math.sin(a) * r * .8 * (.3 + .9 * e), -1.25 + v * e - .35 * q); o.scale = (max(.001, 1.4 - .55 * q),) * 3
        cam.put(lerp((.3, -4.0, .5), (.05, -3.8, .7), ease(t / T)), lerp((0, 1, -.3), (0, 1, .35), ease(t / T)), None, .015, t)
    return f
def strato(): from pilot import clouds; high(('#0f2f86', '#3f7fd8', '#b8dcf8')); clouds([((-9, 26, -10), 9), ((8, 30, -11), 10), ((0, 48, -13), 16), ((-22, 60, -13), 16), ((22, 64, -13), 16)])
def ribbon_(n=13, seed=2):
    """A river made of air: pale blue bands that wave along X."""
    R = RR(seed); m = mat('band', '#dff4ff', .6, emit=.55); see_through(m, m.node_tree.nodes['Principled BSDF'].outputs[0], .62); B = []
    for i in range(n): y = R.uniform(.2, 3.2); z = R.uniform(-.95, .95); w = R.uniform(.05, .16); X = [(-7 + k * .25) for k in range(57)]; me = bpy.data.meshes.new('bd'); me.from_pydata([(x, y, z + s) for x in X for s in (-w, w)], [], [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(56)]); me.polygons.foreach_set('use_smooth', [True] * 56); me.materials.append(m); o = bpy.data.objects.new('bd', me); bpy.context.collection.objects.link(o); o.visible_shadow = False; B.append((me, X, y, z, w, R.uniform(0, 6)))
    def put(t, v=5, k=1.0):
        for me, X, y, z, w, q in B: me.vertices.foreach_set('co', [c for x in X for s in (-w, w) for c in (x, y + .15 * math.sin(x * .9 - t * v + q), z * (1 + 0) + .22 * math.sin(x * .8 - t * v * .9 + q) + s * k * (.6 + .4 * math.sin(x * 1.3 - t * v * 1.2 + q)))]); me.update()
    return put
def s_jet():
    """Thirty thousand feet: caught by a river of air."""
    strato(); put = ribbon_(); S = Streaks(40, (-4, -.4, -1.1), (4, 3, 1.1), 1.6, .008); d = dart(.55); cam = Cam(32)
    def f(t, T): put(t); S.put(t, 11, 0, 1, .1); k = ease((t - 1.55) / .35); d.location = lerp((-.55, .4, -2.3 + 1.35 * t), (-.05 + .18 * math.sin(t * 3), .4, .12 + .10 * math.sin(t * 7)), k); aim(d, lerp((.1, -.65, .75), (.92, -.42, .05), k), lerp(.1, .9 * math.sin((t - 1.5) * 9) * math.exp(-max(0, t - 1.5) * 1.6) + .15 * math.sin(t * 6), k)); cam.put(lerp((.3, -4.6, -.7), (-.15, -4.0, .15), ease(t / T)), lerp((0, 1, -.35), (.05, 1, .02), ease(t / T)), None, .015 + .05 * k * math.exp(-max(0, t - 1.6) * 3), t * 2)
    return f
def s_river():
    strato(); put = ribbon_(18, 5); S = Streaks(50, (-4, -.4, -1.2), (4, 3, 1.2), 1.8, .008, 6); d = dart(.55); cam = Cam(30)
    def f(t, T): put(t, 6); S.put(t, 13, 0, 1, .1); d.location = (-.5 + .8 * t, .8, .1 * math.sin(t * 7)); aim(d, (.9, -.35, .08 * math.cos(t * 7)), .25 * math.sin(t * 6)); cam.put(lerp((-2.0, -3.9, 1.3), (-1.3, -3.9, .9), ease(t / T)), (.1, 1, 0), None, .015, t * 2)
    return f
class Jetliner:
    def __init__(s, n=7):
        g = s.g = empty(); w, b, r = mat('jw', '#fbfdff', .25, coat=.6), mat('jb', '#2f7fd0', .3, coat=.5), mat('jr', '#e0453a', .4); cyl(.95, 9.5, (-.4, 0, 0), w, parent=g, rot=(0, pi / 2, 0)); ball((1.7, .95, .95), (4.35, 0, 0), w, g); tube([(-5.1, 0, 0), (-6.5, 0, .18), (-7.8, 0, .42)], .95, w, g, [1, .62, .12]); box((9.6, .03, .16), (-.4, -.945, -.33), b, parent=g); me = bpy.data.meshes.new('fin'); me.from_pydata([(-5.8, 0, .6), (-7.6, 0, .6), (-8.1, 0, 2.5), (-7.2, 0, 2.5)], [], [(0, 1, 2, 3)]); me.materials.append(r); o = bpy.data.objects.new('fin', me); bpy.context.collection.objects.link(o); o.parent = g; o.modifiers.new('s', 'SOLIDIFY').thickness = .15; me = bpy.data.meshes.new('wg'); me.from_pydata([(1.0, .5, -.45), (-1.2, .5, -.45), (-3.6, 7.5, .3), (-2.7, 7.5, .3)], [], [(0, 1, 2, 3)]); me.materials.append(w); o = bpy.data.objects.new('wg', me); bpy.context.collection.objects.link(o); o.parent = g; o.modifiers.new('s', 'SOLIDIFY').thickness = .15; dk = mat('jwin', '#3a4a66', .2, coat=1); fr = mat('jfr', '#c9d6e4', .3); s.h = []; C = (('#eab894', '#8a5a2a'), ('#6b4226', '#1a1210'), ('#f3cdb0', '#c8752c'), ('#c98a62', '#2a1710'))
        for i in range(n): x = -2.6 + i * .95; ball((.27, .05, .34), (x, -.935, .17), fr, g, seg=32); ball((.235, .055, .30), (x, -.945, .17), dk, g, seg=32); sk, hr = C[i % 4]; h = empty((x, -.96, .10), g); ball((.155, .06, .17), (0, 0, 0), mat('ps' + sk, sk, .5), h, seg=24); ball((.165, .05, .09), (0, .012, .11), mat('ph' + hr, hr, .7), h, seg=20); [(ball((.038, .02, .050), (q * .06, -.055, .03), mat('eyew', '#ffffff', .15, coat=1), h, seg=14), ball((.022, .012, .030), (q * .06 - .008, -.072, .03), mat('pupil', '#1c0f0a', .08, coat=1), h, seg=12)) for q in (1, -1)]; ball((.022, .012, .032), (0, -.060, -.07), mat('lip', '#7a2a24', .5), h, seg=12); s.h.append(h)
        ball((.62, .04, .20), (4.95, -.66, .36), dk, g, (0, .25, -.55), seg=32)
def s_fast():
    """Excuse me, coming through."""
    strato(); J = Jetliner(); S = Streaks(70, (-5, -2.2, -2.2), (5, .2, 2.4), 2.4, .009); d = dart(.50); cam = Cam(33)
    def f(t, T): S.put(t, 20, 0, 1, .05); J.g.location = (.6 - .95 * t, 2.2, .05 * math.sin(t * 2)); J.g.rotation_euler.x = .02 * math.sin(t * 2); x = -2.1 + 1.02 * t; d.location = (x, .35, .50 + .07 * math.sin(t * 6)); aim(d, (.95, -.28, .05 * math.cos(t * 6)), .25 * math.sin(t * 5)); [setattr(h, 'rotation_euler', (0, 0, max(-.7, min(.7, (x - (J.g.location.x + h.location.x)) * -.0 + (x - J.g.location.x - h.location.x) * .5)))) for h in J.h]; cam.put(lerp((-.7, -4.1, .55), (.55, -3.7, .5), t / T), lerp((-.5, 1, .22), (.75, 1, .25), t / T), None, .02, t * 3)
    return f
def orbit(n0, turns):
    stars(300); g = earth(1.0); atmos(1.022, g); sun((.95, .1, -.5), 5, '#fff4e2', .01); area((-3, -4, 2), (0, 0, 0), 3, 120, '#c4dcff'); ln = mat('trl', '#ffcf3a', .4, emit=2.2); N = 72; tilt = Euler((.42, .12, 0)); W = [Vector((1.22 * math.sin(a), -1.22 * math.cos(a), 0)) for a in (i * 2 * pi / N for i in range(N))]; [w.rotate(tilt) for w in W]; D = [ball(.011, w, ln, seg=8) for w in W]; d = dart(.17); return g, W, D, d, N
from mathutils import Euler
def s_world():
    g, W, D, d, N = orbit(0, 1); cam = Cam(33)
    def f(t, T): k = ease(t / T) * N - N * .22; i = math.floor(k); w = W[i % N].lerp(W[(i + 1) % N], k - i); d.location = w * 1.02; aim(d, W[(i + 1) % N] - W[i % N], .2); [setattr(o, 'hide_render', not (j <= k or j - N >= -N * .22 and j - N <= k)) for j, o in enumerate(D)]; g.rotation_euler = (.35, 0, -1.2 + .15 * t); cam.put(lerp((.2, -5.2, .7), (0, -4.9, .6), ease(t / T)), (0, 0, 0), None, .004, t)
    return f
def s_twice():
    g, W, D, d, N = orbit(0, 1); n = text('x2', .62, (0, -1.5, -.05), mat('x2', '#ffffff', .5, emit=1.2), depth=.03); cam = Cam(33)
    def f(t, T): k = (t / T) * N + N * .78; i = math.floor(k); d.location = W[i % N].lerp(W[(i + 1) % N], k - i) * 1.02; aim(d, W[(i + 1) % N] - W[i % N], .2); g.rotation_euler = (.35, 0, -.9 + .4 * t); u = ease((t - .03) / .14); n.scale = (max(.001, u * (1 + .25 * math.sin(pi * u))),) * 3; cam.put((0, -4.9, .6), (0, 0, 0), None, .004, t)
    return f
def s_letgo():
    """The river ends. So does the ride."""
    strato(); S = Streaks(40, (-3, -.4, -1.5), (3, 3, 1.5), 1.6, .008); d = dart(.42); cam = Cam(32)
    def f(t, T): k = 1 - ease((t - .25) / .4); S.put(min(t, .6), 11, 0, k, .1); a = max(0, t - .75); d.location = (.05 * math.sin(t * 9), .4, .55 - 1.9 * a * a); q = ease((t - .55) / .5); aim(d, lerp((.9, -.42, .05), (.25, -.62, -.85), q), .5 * math.sin(t * 8) * (t < .9) + .2 * math.sin(t * 5)); cam.put(lerp((.1, -3.9, .35), (.05, -3.7, .25), ease(t / T)), lerp((0, 1, .3), (0, 1, -.35), ease(t / T)), None, .01, t)
    return f
def s_tap():
    """Three weeks later, Texas, past bedtime."""
    C = bedroom('texas', True); p = amara('sad'); d = dart(.33, True); pt((.45, 2.0, 1.75), 30, '#ffe0a8', .06); cam = Cam(33)
    def f(t, T):
        sway(C, t, .0); hit = (2.15, 2.5, 2.85); tap = max(0, *[1 - abs(t - h) / .12 for h in hit]); app = ease((t - 1.45) / .6); d.location = lerp((1.5, 7, 2.9), (.32, 2.80 + .14 * (1 - tap), 1.62 + .03 * math.sin(t * 5)), app); aim(d, lerp((-.2, -1, -.25), (-.80, -.60, .10), app), .75 + .12 * math.sin(t * 6)); p['root'].location = (-.42, 1.02, -.30); u = ease((t - 2.3) / .35); sit(p, .10, -1.5, 1.5); p['root'].rotation_euler.z = pi + .55 - 0 * u; cyl_ = None; arm(p, 0, 1.2, -.12, 1.6); arm(p, 1, lerp(1.15, 1.5, u), lerp(-.15, .1, u), lerp(1.75, 1.2, u)); p['head'].rotation_euler = (lerp(-.15, .10, u), lerp(.12, 0, u), lerp(0, 1.25, u)); blink_p(p, t, (.7, 1.3, 2.35, 3.2)); cam.put(lerp((-.1, -1.9, 1.30), (.10, -1.25, 1.34), ease(t / T)), lerp((-.10, 1.5, 1.12), (-.02, 1.8, 1.30), ease(t / T)), None, .008, t)
    cyl(.20, .06, (-.42, 1.02, .39), mat('stl', '#ff8f5a', .6)); cyl(.03, .38, (-.42, 1.02, .19), mat('chl', '#8a8f98', .4, .6)); return f
def s_again():
    C = bedroom('texas', True); p = amara('wow'); d = dart(.19, True); cam = Cam(35)
    def f(t, T): at(p, 0, 1.0, .05 * abs(math.sin(t * 9))); stand(p); [arm(p, i, .98, -.10, .95) for i in (0, 1)]; d.location = (hnd(p, 0) + hnd(p, 1)) / 2 + Vector((0, -.06, .02)); aim(d, (.45, -.85, .25)); p['head'].rotation_euler = (-.20, .04 * math.sin(t * 8), 0); blink_p(p, t, (.5,)); cam.put(lerp((.25, -1.0, 1.35), (.06, -.75, 1.32), ease(t / T)), (0, .9, 1.12), None, .007, t)
    return f
def s_word():
    """Unfolds it, holding her breath."""
    C = bedroom('texas', True); p = amara('wow'); n = note('', None, .46); cam = Cam(35)
    def f(t, T): at(p, 0, 1.0); stand(p); [arm(p, i, .95, .0, .95) for i in (0, 1)]; n.location = (hnd(p, 0) + hnd(p, 1)) / 2 + Vector((0, -.06, -.09)); k = ease(t / .4); n.scale = (.85, 1, max(.02, k * .72)); n.rotation_euler = (-.2, 0, pi); p['head'].rotation_euler = (-.24, .05 * math.sin(t * 7), 0); blink_p(p, t, (.3, .45)); cam.put(lerp((.12, -.85, 1.35), (.04, -.55, 1.34), ease(t / T)), (0, .9, 1.16), None, .006, t)
    return f
def s_hi():
    C = bedroom('texas', True); n = note('HI.', None, .60); [o for o in []]; big = text('Hi.', .24, (0, -.006, .02), mat('crayon2', '#e0457a', .8), (pi / 2, .05, 0), n, .0008); 
    for o in list(n.children):
        if o.type == 'FONT' and o.data.body == 'HI.': bpy.data.objects.remove(o)
    cam = Cam(37)
    def f(t, T): n.location = (0, 1.0, 1.36); n.rotation_euler = (0, .03 * math.sin(t * 4), 0); u = 1 + .05 * math.sin(pi * min(1, t / .25)); n.scale = (u,) * 3; cam.put(lerp((.04, .05, 1.42), (.0, .17, 1.39), ease(t / T)), (0, 1, 1.35), None, .006, t)
    return f
def s_cta():
    """Two windows, one plane going back and forth."""
    sky('#1f2f6a', '#6a5fa8', '#ffb89a', .8); bpy.context.scene.view_settings.exposure = .6; R = RR(4); [ball(R.uniform(.02, .05), (R.uniform(-9, 9), 24, R.uniform(3, 15)), mat('st3', '#ffffff', emit=5), seg=8) for _ in range(80)]; A, H = amara('happy'), hana('happy'); d = dart(.25, True)
    for z, col, c2 in ((0, '#3f6f9a', '#ffb84a'), (1.62, '#f6dfe4', '#ff9fb8')):
        w = mat('hw' + col, col, .85); wh = mat('trim', '#fffaf0', .5); [box(s, c, w) for s, c in (((1.2, .2, 1.62 + (z == 0) * .8), (-1.35, 2, z + .81 - (z == 0) * .4)), ((1.2, .2, 1.62 + (z == 0) * .8), (1.35, 2, z + .81 - (z == 0) * .4)), ((1.5, .2, .34 + (z == 0) * .8), (0, 2, z + .17 - (z == 0) * .4)), ((1.5, .2, .18), (0, 2, z + 1.53)))]; [box(s, c, wh, bevel=.01) for s, c in (((1.72, .30, .09), (0, 1.95, z + .34)), ((1.68, .26, .07), (0, 1.97, z + 1.46)), ((.08, .25, 1.1), (.78, 1.97, z + .90)), ((.08, .25, 1.1), (-.78, 1.97, z + .90)))]; box((1.6, .05, 1.2), (0, 3.1, z + .9), mat('bkw' + col, '#ffe2a8', .8, emit=.35)); cu = mat('cux' + c2, c2, .9, sheen=.5); [tube([(s * (.74 - i * .07), 2.14, z + 1.48), (s * (.72 - i * .06), 2.16, z + .9), (s * (.75 - i * .03), 2.14, z + .40)], .040, cu, None, [1, .9, 1]) for s in (1, -1) for i in range(3)]; pt((0, 2.45, z + 1.35), 9, '#ffd9a0', .1)
    area((.8, -2.5, 2.6), (0, 2, 1.5), 2.4, 170, '#fff0e0'); cam = Cam(32)
    def f(t, T):
        for p, z, q in ((A, 0, 0), (H, 1.62, 1.3)): at(p, -.05 + .1 * (z > 0), 2.42, z - .36 + .02 * abs(math.sin(t * 6 + q))); stand(p); u = ease((t - .2 - .2 * q) / .4); arm(p, 0, lerp(.9, 2.75, u), -.30 - .22 * math.sin(t * 9 + q) * u, .25); arm(p, 1, .75, .05, .9); blink_p(p, t, (.9 + q, 3.0 + q * .5))
        A['head'].rotation_euler = (.18, .06 * math.sin(t * 2), 0); H['head'].rotation_euler = (-.12, .06 * math.sin(t * 2 + 1), 0); a = t * 1.35 + .4; d.location = (.50 * math.sin(a * 1.0 + 1), 1.15, 1.55 + .62 * math.cos(a)); v = Vector((.50 * math.cos(a + 1), -.25, -.62 * math.sin(a))); aim(d, v, .3 * math.sin(t * 4)); cam.put(lerp((.3, -2.7, 1.62), (.05, -2.15, 1.62), ease(t / T)), (0, 2, 1.58), None, .01, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
