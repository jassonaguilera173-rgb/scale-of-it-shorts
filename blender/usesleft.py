"""Story: Uses Left. Usage: python usesleft.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. Eli's hallway runs along Y; the front door is in the wall at y = 0 and the hall extends towards -y."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from people import *
FPS = 24; pi = math.pi
SHOTS = {'door': 4.4, 'face': 2.5, 'one': 2.1, 'gap': 2.6, 'handle': 3.4,
         'fix': 4.0, 'zap': 1.6, 'wake': 3.1, 'mug': 5.6, 'hone': 2.3, 'shut': 4.4, 'valve': 4.2, 'zero': 1.7, 'sleep': 2.6, 'walk': 3.5, 'enter': 6.2, 'you': 8.0}
FAST = {'one', 'zap'}
KNOCKS = (.35, .62, .89)                      # seconds inside 'one'

def hall(outside=False):
    P = mat('paper', '#3f7d86', .9, bump=.12, bump_scale=40); P2 = mat('paper2', '#4b8d95', .9); T = mat('trimw', '#f3ead8', .4); F = mat('floorw', '#a5673a', .32, bump=.12, bump_scale=5, vary=.3); D = mat('doorr', '#c8372d', .38, coat=.4, bump=.05, bump_scale=9); DI = mat('doorr2', '#a92b24', .4, coat=.3); G = mat('brass', '#e0a63a', .2, 1)
    W, H = 1.05, 2.75
    for s in (1, -1):
        box((.12, 7, H), (s * (W + .06), -3.5, H / 2), P, parent=None); boxes([((.006, .05, H - .95), (s * (W - .002), -.12 - i * .24, .95 + (H - .95) / 2)) for i in range(28)], P2)
        box((.03, 7, .90), (s * (W - .012), -3.5, .45), T); box((.06, 7, .05), (s * (W - .03), -3.5, .92), T, bevel=.01); box((.045, 7, .13), (s * (W - .03), -3.5, .065), T, bevel=.01)
        boxes([((.02, .5, .52), (s * (W - .03), -.45 - i * .68, .5)) for i in range(9)], mat('panel', '#e6dcc6', .45))
    box((.70, .14, H), (.86, .07, H / 2), P); box((.70, .14, H), (-.86, .07, H / 2), P); box((1.02, .14, H - 2.12), (0, .07, 2.12 + (H - 2.12) / 2), P)
    box((2.3, 7, .1), (0, -3.5, H + .05), mat('ceil', '#d8d2c4', .9))
    for i in range(12): box((.176, 7, .04), (-.97 + i * .178, -3.5, -.02), F, bevel=.004)
    for s in (1, -1): box((.13, .1, 2.2), (s * .58, -.02, 1.10), T, bevel=.012)
    box((1.36, .11, .15), (0, -.02, 2.18), T, bevel=.014)
    dr = empty((-.49, .05, 0), None, 'door'); box((.98, .055, 2.06), (.49, 0, 1.055), D, parent=dr, bevel=.008)
    for x, z, w, h in ((.27, 1.60, .30, .66), (.71, 1.60, .30, .66), (.27, .68, .30, .82), (.71, .68, .30, .82)): box((w + .06, .02, h + .06), (x, -.030, z), DI, parent=dr, bevel=.008); box((w - .04, .03, h - .04), (x, -.036, z), D, parent=dr, bevel=.012)
    cyl(.018, .03, (.49, -.04, 1.55), G, parent=dr, rot=(pi / 2, 0, 0)); box((.055, .02, .24), (.90, -.034, 1.02), G, parent=dr, bevel=.01); kn = empty((.90, -.05, 1.05), dr, 'knob'); cyl(.012, .06, (0, -.03, 0), G, parent=kn, rot=(pi / 2, 0, 0)); tube([(0, -.06, 0), (-.05, -.066, 0), (-.125, -.062, -.004)], .013, G, kn)
    cyl(.012, .006, (.90, -.046, .955), mat('hole', '#1a1208', .6), parent=dr, rot=(pi / 2, 0, 0))
    box((.86, .5, .025), (0, -.42, .012), mat('mat', '#8a6a3c', .98, bump=1, bump_scale=70), bevel=.008)
    if not outside: box((1.6, .04, 2.6), (0, .20, 1.3), mat('out', '#0a0f1c', .9))
    box((3, 3, .04), (0, 1.52, -.02), mat('porch0', '#0a0f1c', .9)) if not outside else None
    box((2.3, .1, H), (0, -5.2, H / 2), P); box((.95, .05, 2.05), (.25, -5.13, 1.02), T, bevel=.01); box((.80, .06, 1.95), (.25, -5.12, .98), mat('backd', '#ffce85', .8, emit=.9))
    return dr, kn

def dress():
    """Coat, umbrella, shelf with keys and lamp: the things that carry the small numbers."""
    G = mat('brass2', '#e0a63a', .25, 1); w = mat('shelf', '#7b4a28', .4, vary=.2)
    box((.26, .62, .04), (.90, -.95, .98), w, bevel=.01); [box((.22, .03, .16), (.90, -.95 + y, .88), w, bevel=.006) for y in (-.22, .22)]
    cyl(.07, .02, (.90, -1.06, 1.01), G); cyl(.012, .22, (.90, -1.06, 1.12), G); cyl(.12, .16, (.90, -1.06, 1.29), mat('shade2', '#ffdc9a', .8, emit=2.6), .075)
    lathe([(0, 0), (.05, 0), (.075, .03), (.07, .032), (.045, .01), (0, .01)], mat('dish', '#f4f0e6', .2, coat=1), (.90, -.78, 1.0)); tube([(.88, -.78, 1.02), (.90, -.75, 1.035), (.93, -.78, 1.03), (.90, -.81, 1.03), (.88, -.78, 1.02)], .004, mat('keym', '#d5d9dd', .2, 1))
    box((.04, .8, .09), (-1.02, -.95, 1.72), w, bevel=.01); [cyl(.012, .08, (-.97, -.95 + y, 1.70), G, rot=(0, pi / 2, 0)) for y in (-.25, .05, .3)]
    c = blob([((-.93, -.98, 1.42), (.075, .15, .30)), ((-.93, -.98, 1.14), (.085, .18, .26)), ((-.92, -1.16, 1.30), (.055, .06, .26)), ((-.92, -.80, 1.30), (.055, .06, .26))], .014, 8, 'coat'); c.data.materials.append(mat('coatm', '#3f8f5a', .9, sheen=.6, bump=.4, bump_scale=40))
    tube([(-.95, -.55, .03), (-.97, -.50, .82), (-.97, -.50, .90), (-.95, -.56, .93), (-.94, -.60, .88)], .011, w); cyl(.018, .62, (-.96, -.525, .42), mat('umb', '#5b3fa0', .7, sheen=.4), .05, rot=(.06, .02, 0))
    box((.03, .42, .54), (-1.03, -2.2, 1.65), G, bevel=.008); box((.034, .36, .48), (-1.025, -2.2, 1.65), mat('pic', '#9cc6cf', .5))

def lights(k=1.0):
    wd = bpy.data.worlds.new('w'); bpy.context.scene.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes.get('Background') or wd.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value = rgb('#5f86c9'); bg.inputs[1].default_value = .4
    area((0, -2.6, 2.6), (0, -1.0, 0), 1.3, 60 * k, '#c4d4ff'); l = bpy.data.lights.new('lampl', 'POINT'); l.energy = 16 * k; l.color = rgb('#ffb765')[:3]; l.shadow_soft_size = .1; o = bpy.data.objects.new('lampl', l); bpy.context.collection.objects.link(o); o.location = (.78, -1.06, 1.35)

def stand(e, loc, yaw, t, lean=0):
    e['root'].location = loc; e['root'].rotation_euler = (lean, 0, yaw); b = math.sin(t * 2.4)
    for a, q, s in zip(e['arms'], e['elbows'], (1, -1)): a.rotation_euler = (-.10 + .012 * b, -s * .10, 0); q.rotation_euler = (-.35, 0, 0)
    e['head'].rotation_euler = (.01 * b, 0, .01 * math.sin(t * 1.3))

BIG = (0, -.34, 1.66)
def big(t, o, base=1.0): o.location.z = BIG[2] + .012 * math.sin(t * 2.2); o.rotation_euler.z = .05 * math.sin(t * 1.4)

def s_door():
    hall(); dress(); lights(); e = eli(); n = number('1', BIG, .74, light=9); W = '#9fdcff'
    small = [number('6,214', (.74, -.78, 1.16), .115, W, 1.6, -.35), number('903', (.74, -1.06, 1.52), .13, W, 1.6, -.35), number('58', (-.70, -.93, 1.98), .14, W, 1.6, .35), number('37', (-.74, -.40, 1.08), .12, W, 1.6, .35)]; z0 = [o.location.z for o in small]; cam = Cam(27, 5)
    def f(t, D):
        stand(e, (-.27, -1.78 + .10 * ease((t - .6) / 1.4), 0), pi - .10, t); big(t, n); e['head'].rotation_euler = (-.10 * ease(t / .8), 0, -.55 * (1 - ease((t - .5) / .9)) + .05 * math.sin(t))
        for i, o in enumerate(small): o.location.z = z0[i] + .008 * math.sin(t * 2 + i)
        k = ease(t / D); cam.put(lerp((.16, -4.25, 1.60), (.26, -3.45, 1.60), k), lerp((0, 0, 1.36), (0, 0, 1.42), k), (0, -.5, 1.6), .012, t)
    return f

def s_face():
    hall(); dress(); lights(.8); e = eli(); g = number('1', (0, -.34, 1.86), .5, light=0); g.hide_render = True; area((.05, -.55, 1.95), (0, -1.3, 1.5), .4, 3, '#ffcf80'); area((.9, -.5, 1.7), (0, -1.35, 1.4), .6, 7, '#fff1e0'); area((-.8, -2.6, 1.9), (0, -1.4, 1.5), .5, 14, '#6fa0ff'); cam = Cam(46, 2.8)
    def f(t, D):
        stand(e, (0, -1.35, 0), pi, t, .02); s = ease((t - 1.75) / .12); e['head'].rotation_euler = (-.05 + .10 * s, .03 * math.sin(t), .04 * math.sin(t * 1.2)); face(e, t, (.04 * math.sin(t * 5) * (t > .9), .30 * (1 - s) - .05 * s), .55 + .45 * s, .55 * s, .45 + .55 * s, (.75,))
        e['root'].location.y -= .05 * s; k = ease(t / D); cam.put(lerp((.16, -.10, 1.50), (.10, -.32, 1.52), k), lerp((0, -1.35, 1.44), (0, -1.35, 1.46), k), (0, -1.50, 1.50), .006, t)
    return f

def s_one():
    dr, kn = hall(); dress(); lights(.9); n = number('1', BIG, .74, light=9); cam = Cam(38, 4)
    def f(t, D):
        big(t, n); q = sum(math.exp(-(t - k) * 16) * math.cos((t - k) * 70) for k in KNOCKS if t >= k); dr.location.y = .05 - .012 * q; dr.rotation_euler.z = -.006 * q; n.scale = (1 + .10 * abs(q),) * 3; n.location.x = .010 * q
        k = ease(t / D); cam.put(lerp((.10, -2.35, 1.42), (.04, -1.75, 1.55), k), (.0, 0, lerp(1.40, 1.58, k)), (0, -.34, 1.8), .008 + .03 * abs(q), t * 3)
    return f

def s_gap():
    """Floor level: light under the door, two shadows of feet, and Eli's boots taking a step back."""
    dr, kn = hall(True); lights(.9); e = eli(); area((-.7, -1.6, .7), (0, -.6, .1), .5, 9, '#c4d4ff'); area((0, 1.3, .7), (0, 0, .0), .4, 260, '#ffe2b0'); box((1.6, .04, 2.6), (0, .20, 1.46), mat('out', '#0a0f1c', .9)); box((3, 3, .04), (0, 1.6, -.02), mat('porch', '#b9b0a0', .8)); dr.location.z = .045; feet = [box((.12, .28, .16), (x, .34, .08), mat('shoe', '#0c0c10', .5), bevel=.03) for x in (-.16, .14)]; cam = Cam(30, 3.2)
    def f(t, D):
        stand(e, (.24, -.80, 0), pi, t); s1 = ease((t - 1.45) / .4); s2 = ease((t - 1.85) / .4); a, b = e['legs']
        e['root'].location.y -= .15 * (s1 + s2)
        for l, s in ((a, s1), (b, s2)): l.rotation_euler.x = math.asin((.30 * s - .15 * (s1 + s2)) / .74); l.location.z = .74 + .05 * math.sin(pi * s)
        feet[0].location.x = -.16 + .05 * ease((t - .5) / .3); feet[1].location.x = .14 + .05 * ease((t - .75) / .3)
        k = ease(t / D); cam.put(lerp((-.40, -2.35, .20), (-.32, -2.15, .18), k), (.03, 0, .22), (0, -.2, .05), .004, t)
    return f

def s_handle():
    """The handle starts to turn on its own, stops, and Eli's hand comes in to hold it."""
    dr, kn = hall(); lights(1); e = eli(); area((-.3, -.7, 1.9), (.3, -.1, 1.0), .4, 7, '#ffcf80'); cam = Cam(44, 2.8)
    def f(t, D):
        turn = .62 * ease((t - .5) / .9) + .02 * math.sin(t * 40) * (.5 < t < 1.4); hold = ease((t - 1.95) / .40); kn.rotation_euler.y = -turn * (1 - .55 * ease((t - 2.4) / .25))
        stand(e, (.075, -.64, 0), pi, t); r = e['arms'][1]; r.rotation_euler = (-lerp(.25, 1.22, hold), .05, -.02); e['elbows'][1].rotation_euler = (-lerp(1.0, .38, hold), 0, 0)
        k = ease(t / D); cam.put(lerp((-.46, -.52, 1.26), (-.36, -.48, 1.22), k), (.33, -.09, 1.05), (.33, -.1, 1.05), .004, t)
    return f

# ---------- the basement ----------
HX, HY = .46, -.46
def basement():
    br = mat('brick', '#a65b43', .9, bump=.5, bump_scale=14, vary=.25); mo = mat('mortar', '#8a7f76', .95); R = random.Random(5); conc = mat('conc', '#8f9296', .8, bump=.25, bump_scale=6, vary=.18); wd = mat('wood', '#9a6236', .5, vary=.25, bump=.1)
    box((4.4, .1, 2.7), (0, .07, 1.35), mo); boxes([((.232, .05, .088), (-2.1 + i * .25 + (.125 if j % 2 else 0), .02 + R.uniform(-.006, .006), .055 + j * .105)) for j in range(25) for i in range(18)], br)
    box((4.4, 6, .1), (0, -3, -.05), conc); box((4.4, 6, .1), (0, -3, 2.72), mat('ceil2', '#6d5746', .9)); [box((.10, 6, .2), (-1.8 + i * .6, -3, 2.58), wd) for i in range(7)]
    for s in (1, -1): box((.1, 6, 2.7), (s * 1.75, -3, 1.35), mat('sidew', '#7f8f96', .9, bump=.2, bump_scale=8))
    box((4.4, .1, 2.7), (0, -5.6, 1.35), mat('farw', '#59656c', .9))
    h = empty((HX, HY, 0), None, 'heater'); W = mat('enamel', '#1f6a72', .28, coat=.6); C = mat('copper', '#c9713a', .25, 1); D = mat('dark', '#2c3238', .5); B = mat('brassv', '#d9a441', .25, 1)
    lathe([(0, .10), (.27, .10), (.285, .13), (.285, 1.50), (.27, 1.55), (.12, 1.60), (0, 1.61)], W, parent=h); lathe([(.287, .42), (.292, .43), (.292, .46), (.287, .47)], mat('band', '#d8452f', .4), parent=h); [cyl(.03, .12, (.2 * x, .17 * y, .06), D, parent=h) for x in (1, -1) for y in (1, -1)]
    for x in (-.12, .13): tube([(x, 0, 1.58), (x, 0, 1.95), (x, .10, 2.10), (x, .36, 2.12)], .022, C, h); cyl(.032, .05, (x, 0, 1.63), B, parent=h)
    cyl(.06, .9, (0, .05, 2.05), mat('flue', '#aab2b8', .35, .9), parent=h)
    pan = empty((0, -.285, .30), h, 'panel'); box((.26, .05, .20), (0, 0, 0), D, parent=pan, bevel=.012); fl = box((.11, .02, .035), (0, -.026, -.035), mat('flame', '#ffb52e', .3, emit=5), parent=pan, bevel=.008)
    lv = empty((-.30, -.06, .78), h, 'lever'); cyl(.03, .07, (.01, 0, 0), B, parent=lv, rot=(0, pi / 2, 0)); box((.02, .045, .17), (-.035, 0, .065), mat('leverr', '#e0322b', .35, coat=.5), parent=lv, bevel=.008)
    vv = empty((-.24, -.14, 1.33), h, 'valve'); valve(vv)
    g = empty((-1.25, -.42, 0), None, 'bench'); box((.9, .6, .05), (0, 0, .88), wd, parent=g, bevel=.01); [box((.07, .07, .86), (x, y, .43), wd, parent=g) for x in (-.38, .38) for y in (-.24, .24)]
    box((.36, .2, .17), (-.1, .05, .99), mat('tbox', '#2f78d6', .35, coat=.4), parent=g, bevel=.015); tube([(-.22, .05, 1.07), (-.2, .05, 1.14), (0, .05, 1.14), (.02, .05, 1.07)], .012, D, g)
    for i in range(6): box((.9, .26, .05), (1.28, -1.1 - .0 - i * .24, 1.25 - i * .21), wd, parent=None, bevel=.008)          # stairs on the right
    sh = box((1.0, .2, .035), (-1.1, -.08, 1.62), wd, bevel=.006); cols = ['#3f8f5a', '#e0a02c', '#d8452f', '#5b3fa0', '#dfe5cd']
    for i in range(5): cyl(.055, .14 + .03 * (i % 2), (-1.45 + i * .17, -.08, 1.71 + .015 * (i % 2)), mat('tin%d' % i, cols[i], .4))
    cyl(.006, .5, (-.35, -1.15, 2.42), D); ball(.05, (-.35, -1.15, 2.14), mat('bulb', '#ffe2a8', .2, emit=9)); cyl(.10, .07, (-.35, -1.15, 2.20), mat('bshade', '#2f5d50', .4), .03)
    return dict(h=h, panel=pan, flame=fl, lever=lv, valve=vv)

def valve(p, rust=True):
    B = mat('brassv2', '#d9a441', .25, 1); R = mat('rust', '#8c431c', .95, bump=1, bump_scale=60, vary=.5); cyl(.028, .09, (0, 0, 0), B, parent=p); q = cyl(.036, .022, (0, 0, -.02), B, parent=p, smooth=False); cyl(.018, .07, (-.045, 0, .01), B, parent=p, rot=(0, pi / 2, 0)); cyl(.014, .03, (0, 0, .055), B, parent=p); box((.09, .018, .010), (.025, 0, .075), B, (0, -.12, 0), p, .003)
    if rust: [ball((.018, .016, .014), (.022 * math.cos(a), .022 * math.sin(a), .045), R, p, seg=12) for a in (0, 1.1, 2.3, 3.4, 4.6, 5.5)]; ball((.022, .022, .012), (0, 0, -.045), R, p, seg=16)

def blights(k=1.0):
    wd = bpy.data.worlds.new('w'); bpy.context.scene.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes.get('Background') or wd.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value = rgb('#7f9fd0'); bg.inputs[1].default_value = .45
    area((-.2, -2.9, 2.45), (0, -.6, .8), 1.4, 75 * k, '#e6ecff'); l = bpy.data.lights.new('bl', 'POINT'); l.energy = 32 * k; l.color = rgb('#ffcb85')[:3]; l.shadow_soft_size = .1; o = bpy.data.objects.new('bl', l); bpy.context.collection.objects.link(o); o.location = (-.35, -1.15, 2.02); return l

def wrench(parent=None):
    g = empty(name='wrench', parent=parent); M = mat('wr', '#c9ced3', .22, 1); box((.03, .016, .24), (0, 0, 0), M, parent=g, bevel=.006); [box((.022, .018, .07), (s * .026, 0, .145), M, (0, s * .2, 0), g, .005) for s in (1, -1)]; box((.07, .018, .03), (0, 0, .11), M, parent=g, bevel=.005); return g

MUGZ = .11
def mug(parent=None):
    g = empty(name='mug', parent=parent); M = mat('mugw', '#f4f0e6', .2, coat=1); lathe([(0, 0), (.04, 0), (.044, .01), (.044, MUGZ), (.039, MUGZ), (.039, .012), (0, .012)], M, parent=g); lathe([(.0445, .035), (.046, .037), (.046, .07), (.0445, .072)], mat('mugs', '#d8452f', .3), parent=g)
    tube([(.042, 0, .085), (.075, 0, .08), (.078, 0, .045), (.042, 0, .03)], .007, M, g); cyl(.038, .004, (0, 0, .092), mat('coffee', '#3a1d0e', .1, coat=1), parent=g); return g

WN = '#9fdcff'
def small(items): return [(number(*a, WN, 1.6, *(b or [0])), a[1]) for a, *b in [(x[:3], *([x[3:]] if len(x) > 3 else [[0]])) for x in items]]

def s_zap(): f = s_fix(); return lambda t, D: f(t + 4.0, D)
def s_fix():
    B = basement(); l = blights(); e = eli(); w = wrench(); R = random.Random(2); sp = [(ball(.011, (0, 0, -9), mat('spk', '#ffd76a', .3, emit=14), seg=8), R.uniform(-3.4, .8), R.uniform(-2.2, .4), R.uniform(.4, 3.2)) for _ in range(34)]; fl = area((HX - .2, -1.2, .7), (-.5, -1, 1), .3, 0, '#bfe0ff'); cam = Cam(27, 6); Z = 4.0
    def f(t, D):
        q = max(0, t - Z); k = min(1, q / .42); bk = 1 - (1 - k) ** 2; stand(e, (-.28 - .34 * bk, -.86 - .42 * bk, .22 * math.sin(pi * k) - .50 * ease((q - .2) / .35)), 1.12, t, -.05)
        e['root'].rotation_euler = (-.55 * bk, 0, 1.12); tw = .05 * math.sin(t * 7) * (t < 3.4)
        for g, s in zip(e['legs'], (1, -1)): g.rotation_euler = (-.9 * bk, 0, s * .12 * bk)
        if q <= 0: p = reach(e, 1, (HX - .47, -.68, 1.24 + tw)); reach(e, -1, (HX - .40, -.95, .98)); w.location = p + Vector((.06, -.02, .03)); w.rotation_euler = (0, 1.05 + tw * 5, 0)
        else:
            for a, s in zip(e['arms'], (1, -1)): a.rotation_euler = (-1.2 - .9 * bk, -s * .9 * bk, 0)
            w.location = (-.35 - q * .9, -1.1, .9 + 2.2 * q - 4.9 * q * q if q < .62 else .02); w.rotation_euler = (q * 9 if q < .62 else pi / 2, q * 14 if q < .62 else 1, 0)
        face(e, t, (.1, -.28 if q <= 0 else .1), .1 + .5 * (q > 0), .9 * (q > 0), 1.0 * (q > 0), (1.1, 2.9)); e['head'].rotation_euler = (.16 * (q <= 0), 0, .1 * math.sin(t * 1.2) - .1)
        fl.data.energy = 900 * math.exp(-q * 9) * (.5 + .5 * math.cos(q * 80)) if q > 0 else (18 if 3.55 < t < 3.62 or 3.8 < t < 3.86 else 0); l.energy = 32 * (1 if q <= 0 else .25 + .75 * ease((q - .5) / .6))
        for o, vx, vy, vz in sp: o.location = (HX - .33 + vx * q, -.72 + vy * q, .98 + vz * q - 4.9 * q * q) if 0 < q < .7 else (0, 0, -9)
        m = ease(t / Z); px = -.34 * ease(q / .45); cam.put(lerp((-.10 + px, -4.3, 1.30), (-.08 + px, -3.8, 1.20), m), (-.08 + px, 0, 1.02), (0, -.7, 1.1), .012 + .10 * math.exp(-q * 5) * (q > 0), t * (1 if q <= 0 else 8))
    return f

NUMS = [('1,260', (-1.02, -.55, 1.22), .17), ('77', (-.35, -1.15, 1.93), .17), ('340', (-.72, -.25, 1.90), .15), ('18,450', (.80, -1.5, 1.50), .13), ('9,031', (.34, -1.55, .24), .15)]
def s_wake():
    B = basement(); blights(); e = eli(); w = wrench(); w.location = (.34, -1.50, .02); w.rotation_euler = (pi / 2, 1, 0); ns = [number(a, b, c, WN, 1.6) for a, b, c in NUMS]; one = number('1', (HX, -.95, 1.02), .46, light=5); cam = Cam(27, 6)
    def f(t, D):
        sit(e, (-.28, -1.15, 0), .12); b = math.sin(t * 2.2); u = ease((t - .15) / .5); e['root'].rotation_euler.x = -.30 * (1 - u)
        for a, q, s in zip(e['arms'], e['elbows'], (1, -1)): a.rotation_euler = (.55, -s * .30, 0); q.rotation_euler = (-.1, 0, 0)
        if t > .5: k = ease((t - .5) / .3) * (1 - ease((t - 1.3) / .3)); tg = e['root'].matrix_world @ Vector((-.20, -.10, 1.62)); k > .05 and reach(e, -1, lerp((-.60, -1.05, .55), tuple(tg), k), 1)
        yaw = .55 * ease((t - .8) / .3) - 1.05 * ease((t - 1.5) / .35) + .35 * ease((t - 2.3) / .3); e['head'].rotation_euler = (-.12 + .1 * (1 - u), .02 * b, yaw); face(e, t, (yaw * .5, .22), .5, .5 * ease((t - .9) / .2), .2 + .8 * ease((t - .7) / .2), (.2, .42))
        for i, o in enumerate(ns): q = max(0, t - .55 - i * .30); s = ease(q / .18) * (1 + .5 * math.exp(-q * 9) * math.sin(q * 24)); o.scale = (max(.001, s),) * 3; o.location.z = NUMS[i][1][2] + .01 * math.sin(t * 2 + i)
        q = max(0, t - 2.15); one.scale = (max(.001, ease(q / .2)),) * 3; m = ease(t / D); cam.put(lerp((.0, -3.9, 1.05), (.0, -4.3, 1.28), m), (-.02, 0, 1.0), (-.2, -1.1, .9), .01, t)
    return f

def s_mug():
    basement(); blights(.9); e = eli(); g = mug(); a412, a411 = number('412', (0, 0, 0), .13, WN, 1.9), number('411', (0, 0, 0), .13, WN, 1.9); cam = Cam(44, 3)
    def f(t, D):
        stand(e, (-.05, -1.25, 0), .05, t); up = ease((t - 2.3) / .45) - ease((t - 3.25) / .4); tip = ease((t - 2.65) / .25) - ease((t - 3.15) / .25); hi = e['root'].matrix_world
        e['head'].rotation_euler = (-.10 * tip + .10 * (1 - up), 0, -.10 * (1 - up)); q = t - 3.75; look = (-.22 * (1 - up), -.18 + .28 * (1 - up) * (t > .5)); face(e, t, look, .35, 0, .25 + .6 * ease(q / .15), (1.7, 2.75))
        p = Vector(lerp((-.30, -1.56, 1.17), (-.055, -1.555, 1.275), up)); reach(e, -1, p, 1.2); g.location = p + Vector((.028 - .01 * up, -.045 + .02 * up, -.05)); g.rotation_euler = (.55 * tip, 0, pi)
        for o, on in ((a412, q < 0), (a411, q >= 0)):
            o.location = (g.location.x - .03 - .235 * up, g.location.y - .05, g.location.z + .24); s = max(.001, 1 - ease((q + .12) / .12)) if o is a412 else 1 + .5 * math.exp(-max(0, q) * 8) * math.cos(q * 20); o.scale = (s, s, s) if on else (.001,) * 3
        m = ease(t / D); cam.put(lerp((-.17, -3.0, 1.42), (-.15, -2.78, 1.42), m), (-.15, -1.2, 1.36), (-.1, -1.5, 1.35), .006, t)
    return f

def s_hone():
    B = basement(); blights(.8); e = eli(); n = number('1', (HX, -.95, 1.05), .56, light=8); cam = Cam(30, 4)
    def f(t, D):
        stand(e, (-.34, -1.95, 0), pi - .62, t); e['head'].rotation_euler = (-.03, 0, .30 * (1 - ease((t - .2) / .5))); n.location.z = 1.05 + .012 * math.sin(t * 2.2); n.scale = (1 + .06 * math.exp(-((t - 1.55) * 6) ** 2),) * 3; B['flame'].scale = (1, 1, 1 + .3 * math.sin(t * 23))
        m = ease(t / D); cam.put(lerp((-.38, -3.9, 1.50), (-.06, -3.0, 1.38), m), lerp((.16, 0, 1.15), (.34, 0, 1.08), m), (HX, -.9, 1.05), .010, t)
    return f

def s_shut():
    B = basement(); blights(.95); e = eli(); n = number('1', (HX + .03, -.95, 1.02), .42, light=5); cam = Cam(34, 4)
    def f(t, D):
        a = ease((t - 1.85) / .45); stand(e, (-.25, -.86, -.03), .95, t, -.02); up = ease((t - .35) / .35) - ease((t - 1.2) / .3); hi = ease((t - 2.75) / .35); e['head'].rotation_euler = (-.24 * up + .12 * (1 - hi), 0, -.05); face(e, t, (.10, .30 * up - .22 * (1 - up) * (1 - hi)), .6, 0, .35, (1.3, 2.7))
        L = B['lever']; L.rotation_euler.x = 1.5 * a; bpy.context.view_layer.update(); tip = L.matrix_world @ Vector((-.06, -.02, .10)); r = ease((t - 1.3) / .4); pull = ease((t - 3.75) / .4); tw = .5 * math.sin((t - 3.0) * 13) * (3.05 < t < 3.75)
        B['valve'].location = (-.24 - .20 * pull, -.14 - .10 * pull, 1.33 + .02 * pull); B['valve'].rotation_euler.x = tw; f_ = 1 - ease((t - 2.15) / .15); B['flame'].scale = (max(.001, f_),) * 2 + (max(.001, f_ * (1 + .3 * math.sin(t * 23))),)
        v = (HX - .30 - .20 * pull, HY - .16 - .10 * pull, 1.31 + .02 * pull + .02 * tw); reach(e, 1, lerp(lerp((.02, -.80, .80), tuple(tip), r), v, hi)); reach(e, -1, (-.12, -1.22, .78))
        m = ease(t / D); cam.put(lerp((-.10, -3.5, 1.20), (.0, -2.95, 1.16), m), lerp((.06, 0, 1.02), (.08, 0, 1.06), m), (.1, -.8, 1.0), .008, t)
    return f

def s_valve():
    basement(); blights(.95); e = eli(); v = empty(name='vv'); valve(v); v.scale = (1.75,) * 3; cam = Cam(44, 2.6)
    def f(t, D):
        stand(e, (.06, -1.25, 0), -.05, t); up = ease(t / .4); tr = math.sin(t * 34) * (ease((t - .9) / .1) - ease((t - 1.6) / .1)); p = Vector(lerp((-.14, -1.62, .95), (-.14, -1.68, 1.20), up)) + Vector((.004 * tr, 0, .003 * tr)); reach(e, -1, p - Vector((.02, -.01, .09)), 1.1); v.location = p; v.rotation_euler = (.25, .12 + .05 * tr, .35 + .7 * ease((t - 2.0) / .6))
        reach(e, 1, lerp((.42, -1.5, .9), tuple(p + Vector((.13, 0, .10))), ease((t - .45) / .35) * (1 - ease((t - 1.9) / .4))), 1.0); w = ease((t - 2.3) / .25); e['head'].rotation_euler = (.16 - .12 * w, 0, -.12 * (1 - w)); face(e, t, (-.18 * (1 - w), -.32 + .34 * w), .3 + .7 * w, .5 * ease((t - 3.0) / .2), .25 + .75 * w, (2.25,))
        m = ease(t / D); cam.put(lerp((-.06, -2.70, 1.38), (-.05, -2.48, 1.38), m), (-.03, -1.2, 1.34), lerp((-.14, -1.65, 1.2), (0, -1.42, 1.5), w), .006, t)
    return f

def s_zero():
    B = basement(); l = blights(.9); n = number('1', (HX, -.95, 1.05), .62, light=7); z = number('0', (HX, -.95, 1.05), .62, '#35e07a', 1.7); g = area((HX, -1.15, 1.05), (HX, 0, 1.0), .3, 0, '#35e07a'); B['flame'].scale = (.001,) * 3; B['lever'].rotation_euler.x = 1.5; B['valve'].scale = (.001,) * 3; cam = Cam(36, 4); Z = .62
    def f(t, D):
        q = t - Z; c = math.cos(pi / 2 * min(1, max(0, (q + .14) / .14))); n.scale = (max(.001, c), 1, 1) if q < 0 else (.001,) * 3; s = ease(q / .12) * (1 + .35 * math.exp(-max(0, q) * 8) * math.sin(q * 22)); z.scale = (max(.001, s),) * 3; g.data.energy = 7 * ease(q / .2)
        for o in bpy.data.lights:
            if o.name.startswith('numl'): o.energy = 7 * (q < 0)
        m = ease(t / D); cam.put(lerp((.16, -2.9, 1.25), (.32, -2.45, 1.15), m), (HX - .03, 0, 1.08), (HX, -.95, 1.05), .006, t)
    return f

def s_sleep():
    """Upstairs: two kids asleep while the number downstairs turns to zero."""
    import kitten as S1
    from hole import NIGHT, stars
    sky(*NIGHT, .8); stars(); g = S1.room(1.0); g.location = (0, .55, 0); box((8, 3.5, .1), (0, -1.35, -.16), mat('sub', '#2a1a12', .9)); wd = mat('bedw', '#b97a44', .4, vary=.2); wh = mat('linen', '#f5f1e8', .9, sheen=.5); q = mat('quilt', '#e9a22c', .9, sheen=.7, bump=.4, bump_scale=35); q2 = mat('quilt2', '#3f7fc4', .9, sheen=.7)
    box((2.0, 1.25, .22), (0, -.45, .32), wd, bevel=.02); box((.07, 1.3, .95), (-1.0, -.45, .50), wd, bevel=.03); box((1.94, 1.2, .18), (0, -.45, .50), wh, bevel=.06); kids = []
    for y, hair, skin, bow in ((-.16, '#2a1710', '#c98a62', True), (-.74, '#7a3d1a', '#d9a079', False)):
        ball((.17, .25, .075), (-.70, y, .625), wh); c = child(.95, hair=hair, skin=skin, face='happy', bow=bow); c['root'].rotation_euler = (pi / 2, 0, -pi / 2); c['root'].location = (.29, y, .68); h = c['head']; dk = mat('lash', '#1c0f0a', .6)
        for o in list(h.children):
            if o.type == 'MESH' and o.data.materials and o.data.materials[0].name.split('.')[0] in ('eyew', 'pupil', 'spark'): o.hide_render = True
        for s in (1, -1): tube([(s * .03, .166, .156), (s * .06, .163, .142), (s * .09, .146, .156)], .006, dk, h, [.7, 1, .7])
        h.rotation_euler = (.05, 0, .25 if y > -.5 else -.18); kids.append(c)
        keep = {h, *h.children_recursive}; [setattr(o, 'hide_render', True) for o in c['root'].children_recursive if o not in keep]
    bl = blob([((.24, -.16, .64), (.72, .30, .22)), ((.24, -.74, .64), (.72, .30, .22)), ((.25, -.45, .60), (.72, .60, .15))], .02, 12, 'blanket'); bl.data.materials.append(q); tube([(-.44, .12, .64), (-.44, -.02, .76), (-.44, -.16, .80), (-.44, -.32, .76), (-.44, -.45, .72), (-.44, -.58, .76), (-.44, -.74, .80), (-.44, -.90, .76), (-.44, -1.02, .64)], .05, q2)
    cyl(.05, .30, (-1.18, .22, .65), mat('nl', '#f4f0e6', .4)); ball(.09, (-1.18, .22, .88), mat('nlb', '#ffd48a', .4, emit=4)); box((.3, .3, .5), (-1.2, .2, .25), wd, bevel=.015)
    l = bpy.data.lights.new('nlp', 'POINT'); l.energy = 9; l.color = rgb('#ffbf70')[:3]; l.shadow_soft_size = .1; o = bpy.data.objects.new('nlp', l); bpy.context.collection.objects.link(o); o.location = (-.95, .05, 1.1); area((.9, -2.2, 2.3), (-.2, -.4, .6), 1.3, 42, '#a9c2ff'); cam = Cam(36, 4)
    def f(t, D):
        b = .5 + .5 * math.sin(t * 2.3); bl.scale = (1, 1, 1 + .035 * b); m = ease(t / D); cam.put(lerp((.10, -2.75, 2.05), (-.12, -2.35, 1.90), m), lerp((-.40, -.35, .78), (-.48, -.40, .76), m), (-.5, -.6, .7), .005, t)
        for c, s in zip(kids, (1, -1)): c['head'].rotation_euler.x = .05 + .03 * b
    return f

def s_walk():
    """Three in the morning: Eli walks home down the middle of the street, and even the street has numbers."""
    import kitten as S1
    from hole import street_set, NIGHT, stars
    sky(*NIGHT, 1.0); stars(); street_set(4, False); S1.car((-3.1, 3.5, 0), '#e0322b', None, .03); S1.car((3.1, 8.5, 0), '#f2c12e', None, pi); gr = mat('lawnn', '#35683c', .95, vary=.3, bump=.5, bump_scale=3); [box((22, 90, .1), (s * 17.6, 24, .05), gr) for s in (1, -1)]
    e = eli(); tb = empty(name='tb'); box((.34, .16, .17), (0, 0, -.13), mat('tbox', '#2f78d6', .35, coat=.4), parent=tb, bevel=.015); tube([(-.1, 0, -.05), (-.09, 0, .0), (.09, 0, .0), (.1, 0, -.05)], .012, mat('dark', '#2c3238', .5), tb)
    for s, y in ((-1, 2), (1, 8), (-1, 15), (1, 22)):
        cyl(.06, 4.6, (s * 4.75, y, 2.3), mat('pole', '#3a4148', .4, .8)); box((.8, .2, .1), (s * 4.4, y, 4.6), mat('pole', '#3a4148', .4, .8)); ball((.2, .12, .07), (s * 4.2, y, 4.53), mat('lampg', '#ffdc9a', .3, emit=14)); area((s * 4.2, y, 4.4), (s * 3.2, y, 0), .5, 420, '#ffcf8a')
    ns = [number('2,310', (-2.3, 6.0, 2.15), .40, WN, 1.6), number('640', (1.8, 8.0, 2.0), .46, WN, 1.6)]; area((.9, -3.6, 3.0), (0, 0, 1.2), 1.4, 120, '#cfdcff'); R = area((1.4, 4.0, 3.2), (0, 0, 1.2), 1, 120, '#ffcf8a'); cam = Cam(36, 4)
    def f(t, D):
        y = 1.6 - 1.15 * t; w = 2 * pi * .95 * t; stand(e, (-.05, y, .025 * abs(math.cos(w))), .0, t); e['root'].rotation_euler.y = .03 * math.sin(w)
        for g, s in zip(e['legs'], (1, -1)): g.rotation_euler.x = s * .42 * math.sin(w)
        a = e['arms'][0]; a.rotation_euler.x = -.1 - .4 * -math.sin(w) * .8; bpy.context.view_layer.update(); tb.location = e['elbows'][1].matrix_world @ Vector((0, 0, -.33)); tb.rotation_euler = (.1 * math.sin(w), 0, pi / 2)
        u = ease((t - 2.0) / .4); e['head'].rotation_euler = (.10 - .12 * u, 0, .05 * math.sin(w)); face(e, t, (0, -.15 + .2 * u), .55, 0, .15 + .35 * u, (.9, 2.1)); m = t / D; cam.put((.20, y - lerp(3.0, 2.35, ease(m)), 1.28), (0, y, lerp(1.08, 1.22, ease(m))), (0, y - .2, 1.4), .015, t); R.location.y = y + 3
    return f

def s_enter():
    """From inside: the door says two. Eli comes in, it shuts behind him, and the two turns into a one."""
    dr, kn = hall(True); dress(); lights(.95); box((6, 2.1, .04), (0, 1.1, -.02), mat('runner', '#7c3038', .95, vary=.2)); box((6, .06, 3.4), (0, 2.1, 1.6), mat('corr', '#c9b58a', .9, vary=.08)); box((6, .05, .95), (0, 2.06, .47), mat('corrw', '#6b4630', .6)); box((1.16, .06, 2.28), (.05, 2.05, 1.12), mat('trimw', '#ece5d8', .6)); box((.96, .06, 2.12), (.05, 2.02, 1.06), mat('ndoor', '#2f5d50', .4, coat=.3), bevel=.01); ball(.035, (.44, 1.96, 1.0), mat('brass', '#d9a441', .25, 1)); area((-.6, 1.1, 2.9), (0, 1.3, 0), .9, 34, '#ffdca6'); e = eli()
    two, one = number('2', (.49, -.39, 1.66), .74, parent=dr), number('1', (.49, -.39, 1.66), .74, parent=dr); gl = area((0, -.55, 1.7), (0, -2, 1.3), .4, 5, '#ffcf80'); cam = Cam(30, 5)
    def f(t, D):
        o = ease((t - 3.35) / .45) - ease((t - 4.65) / .35); dr.rotation_euler.z = -1.45 * o; vis = max(.001, 1 - ease(o / .35)); kn.rotation_euler.y = -.6 * (ease((t - 3.15) / .15) - ease((t - 3.6) / .2)); k = ease((t - 3.6) / .95); w = 2 * pi * 1.05 * (t - 3.6)
        if t < 3.2: e['root'].location = (0, 0, -60)
        else:
            tn = ease((t - 4.95) / .4); stand(e, (lerp(.10, .52, k), lerp(1.0, -.98, k), 0), -pi * .84 * tn, t)
            for g, s in zip(e['legs'], (1, -1)): g.rotation_euler.x = s * .45 * math.sin(w) * (0 < k < 1)
            face(e, t, (0, .05), .4, 0, .2, (4.2,))
            e['head'].rotation_euler = (-.10 * tn, 0, -.25 * tn)
        q = t - 5.35; two.scale = (max(.001, 1 - ease((q + .14) / .14)), 1, 1) if q < 0 else (.001,) * 3; two.scale = [v * vis for v in two.scale]; s = ease(q / .12) * (1 + .35 * math.exp(-max(0, q) * 8) * math.sin(q * 22)); one.scale = (max(.001, s),) * 3
        m = ease(t / 3.2); cam.put(lerp((.12, -3.9, 1.50), (.10, -3.25, 1.52), m), (0, 0, 1.36), (0, -.5, 1.5), .008 + .03 * math.exp(-max(0, t - 5.0) * 8) * (t > 5.0), t)
    return f

def s_you():
    hall(); dress(); lights(.9); e = eli(); area((.05, -.55, 1.95), (0, -1.3, 1.5), .4, 3, '#ffcf80'); area((.9, -.5, 1.7), (0, -1.35, 1.4), .6, 7, '#fff1e0'); cam = Cam(33, 3)
    def f(t, D):
        stand(e, (0, -1.35, 0), pi, t); u = ease((t - .15) / .3); e['head'].rotation_euler = (-.14 * (1 - u) + .02 * math.sin(t * 2), .03 * math.sin(t * 1.3), .10 * math.sin(t * 1.1)); pt = ease((t - 2.0) / .35) - ease((t - 4.7) / .4); bob = .03 * math.sin(t * 9) * pt; wv = ease((t - 5.0) / .3) - ease((t - 7.4) / .3)
        talk = max(0, math.sin(t * 17)) * .0; face(e, t, (.0 + .22 * pt, .28 * (1 - u) - .22 * pt), .7 * (1 - .6 * wv), .0, .5, (.35, 1.75, 3.9, 6.6)); M = e['root'].matrix_world
        bpy.context.view_layer.update(); side = -1; reach(e, side, lerp(tuple(M @ Vector((side * .28, -.12, .62))), lerp(tuple(M @ Vector((side * .17, -.44, 1.04 + bob))), tuple(M @ Vector((side * .25, -.34, 1.33 + .03 * math.sin(t * 12)))), ease((t - 4.8) / .4)), max(pt, wv)), .45)
        m = ease(t / 1.2); cam.put(lerp((.12, .02, 1.42), (.06, -.04, 1.34), m) if False else lerp((.12, -.12, 1.46), (.04, -.06, 1.40), m), lerp((0, -1.35, 1.44), (0, -1.35, 1.30), m), (0, -1.5, 1.45), .006, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {s: int(os.environ.get('SPP', 8)) for s in SHOTS})
