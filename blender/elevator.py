"""Episode: The Elevator With One Button.  Usage: python elevator.py SHOT OUT_DIR [first] [last] [step] [--draft]
A steady 10.5 m/s: 20 minutes is 12.6 km, an hour 38 km, day four the outer core, day seven the centre."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from kit import _new as new_
FPS = 24
SHOTS = {'hook': 6.36, 'lobby': 3.17, 'button': 2.5, 'subway': 3.61, 'drill': 3.53, 'bread': 2.07, 'crust': 2.63, 'phone': 2.2, 'metal': 2.48, 'field': 3.98, 'float': 4.09, 'core': 1.9, 'knock': 2.51, 'older': 3.08, 'stairs': 3.09, 'cta': 3.35}
FAST = {'subway', 'drill', 'knock'}
CALM = {'knock': [(0, .55)]}
YOU = dict(shirt='#ffc52e', hood=True, style='messy', hair='#22140c', skin='#b97a50', pants='#3a5a8c')
def you(face='happy', **kw): p = person(face=face, **{**YOU, **kw}); lids(p); return p
def old(face='happy'): p = person(face=face, **{**YOU, 'hair': '#d9d9dc', 'shirt': '#e0b24a'}); lids(p); beard(p['head'], '#d9d9dc', 1.15); return p
def black(c='#05060a', s=1.0): w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value = rgb(c); b.inputs[1].default_value = s
def em(m, v, c=None):
    p = m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Strength'].default_value = v
    if c: p.inputs['Emission Color'].default_value = rgb(c)

def expo(v): bpy.context.scene.view_settings.exposure = v

class Cab:
    """Inside of the elevator: doors in the back wall (y = 1), open towards the camera. glow: colour behind the round windows."""
    def __init__(s, glow='#ffb347', power=6, parent=None, back=True, floor='CENTER'):
        expo(.3); g = s.g = empty(parent=parent, name='cab'); W = mat('walnut', '#8a4f2c', .35, bump=.2, bump_scale=6, vary=.25, coat=.3); B = mat('brass', '#e0a93e', .2, 1); C = mat('cream', '#f3e7cf', .6); R = mat('carpet', '#a3262f', .95, sheen=.6, bump=.6, bump_scale=80); s.lamp = mat('lamp', '#ffe3ad', .4, emit=2.2); s.win = mat('port', glow, .2, emit=power * .3)
        box((2.1, 5.2, .1), (0, -1.55, -.05), R, parent=g); box((2.1, 4.2, .1), (0, -1.05, 2.55), C, parent=g); box((1.1, 1.1, .04), (0, .1, 2.49), s.lamp, parent=g, bevel=.02); box((1.24, 1.24, .03), (0, .1, 2.495), B, parent=g, bevel=.01)
        for q in (1, -1):
            box((.1, 2.1, 2.5), (q * 1.05, 0, 1.25), C, parent=g); [box((.03, .58, 1.0), (q * .99, y, .62), W, parent=g, bevel=.015) for y in (-.68, 0, .68)]; [box((.03, .58, .85), (q * .99, y, 1.75), W, parent=g, bevel=.015) for y in (-.68, 0, .68)]; tube([(q * .93, -.95, 1.1), (q * .93, .95, 1.1)], .022, B, g); [cyl(.014, .08, (q * .96, y, 1.1), B, parent=g, rot=(0, pi / 2, 0)) for y in (-.8, .8)]
            box((.48, .1, 2.5), (q * .81, 1.0, 1.25), W, parent=g); _torus(.155, .025, (q * .79, .94, 1.62), B, g, (pi / 2, 0, 0)); cyl(.15, .03, (q * .79, .945, 1.62), s.win, parent=g, rot=(pi / 2, 0, 0))
        [box((.1, 1.6, 2.5), (q * 1.05, -1.85, 1.25), C, parent=g) for q in (1, -1)]; box((1.16, .1, .35), (0, 1.0, 2.33), W, parent=g); [box((.05, .14, 2.16), (q * .58, .98, 1.08), B, parent=g, bevel=.01) for q in (1, -1)]; box((1.2, .14, .05), (0, .98, 2.17), B, parent=g, bevel=.01)
        s.disp = mat('disp', '#ff4a1a', .5, emit=3); box((.50, .03, .17), (0, .94, 2.33), mat('dispb', '#0c0504', .9), parent=g, bevel=.01); s.txt = text(floor, .085, (0, .92, 2.33), s.disp, parent=g)
        s.doors = []; M = mat('door', '#dcb45a', .34, .6, bump=.06, bump_scale=3)
        for q in (1, -1): d = empty((q * .275, 1.0, 0), g, 'door'); box((.55, .05, 2.14), (0, 0, 1.08), M, parent=d, bevel=.008); box((.36, .02, .8), (0, -.03, 1.55), B, parent=d, bevel=.015); box((.36, .02, .8), (0, -.03, .58), B, parent=d, bevel=.015); s.doors.append(d)
        pn = s.panel = empty((.80, .93, 1.14), g); box((.20, .03, .40), (0, 0, 0), B, parent=pn, bevel=.015); s.btn = mat('btn', '#ffe9b8', .3, emit=2.5); cyl(.05, .03, (0, -.02, .02), s.btn, parent=pn, rot=(pi / 2, 0, 0))
        l = s.light = area((0, .1, 2.44), (0, .1, 0), 1.0, 55, '#ffe2b5'); l.parent = g; f = s.fill = area((0, -2.6, 1.6), (0, .6, 1.2), 1.6, 30, '#fff0dc'); f.parent = g
    def open(s, k): s.doors[0].location.x = .275 + .52 * k; s.doors[1].location.x = -.275 - .52 * k
    def rattle(s, t, hits): a = sum(math.exp(-(t - h) * 16) * math.cos((t - h) * 95) for h in hits if t >= h); [setattr(d.location, 'y', 1.0 - .035 * a) for d in s.doors]; return a

def floaty(p, t, base, seed=0, amp=1.0):
    """Limbs drifting, body slowly tumbling around `base` (the hips' place)."""
    a = lambda f, q: math.sin(t * f + q + seed); p['body'].rotation_euler = (.10 * a(.9, 0), 0, .1 * a(.7, 1)); r = (.10 * amp * a(.8, 2), .16 * amp * a(.6, 0), 0)
    p['root'].rotation_euler = (r[0], r[1], p['root'].rotation_euler.z); p['root'].location = (base[0] + .05 * a(.5, 1), base[1], base[2] - .86 + .05 * a(1.1, 0))
    arm(p, 0, .5 + .25 * a(1.1, 1), .75 + .15 * a(.9, 0), .45); arm(p, 1, .55 + .25 * a(1.0, 3), .75 + .15 * a(.8, 2), .45)
    for i in (0, 1): p['legs'][i].rotation_euler = (.35 + .25 * a(.9, i * 2.2), 0, (-.12, .12)[i]); p['knees'][i].rotation_euler = (-.75 - .25 * a(1.0, i * 2.2 + 1), 0, 0)

def phone(parent=None, bars=1):
    g = empty(parent=parent, name='phone'); box((.085, .012, .17), (0, 0, 0), mat('ph', '#15171c', .2, coat=1), parent=g, bevel=.006); sc = mat('scr', '#2a6cff', .2, emit=1.6); box((.075, .004, .155), (0, .007, 0), sc, parent=g); w = mat('bar', '#ffffff', .3, emit=5); d = mat('bard', '#6f8fd0', .4, emit=.4)
    [box((.010, .003, .018 + .012 * i), (-.021 + i * .014, .011, -.01 + .006 * i), w if i < bars else d, parent=g) for i in range(4)]; return g
def loaf(parent=None):
    g = empty(parent=parent, name='loaf'); c = mat('crustb', '#c9813a', .6, bump=.5, bump_scale=25, vary=.25); o = blob([((x, 0, 0), (.09, .075, .07)) for x in (-.11, -.04, .04, .11)], .012, 4, 'loaf'); o.data.materials.append(c); o.parent = g; [box((.012, .09, .006), (x, 0, .068), mat('slash', '#f0cf96', .8), (0, 0, .5), g, .003) for x in (-.08, 0, .08)]; return g
def mug(parent=None):
    g = empty(parent=parent, name='mug'); m = mat('mug', '#4aa3e0', .3, coat=.6); lathe([(0, -.05), (.04, -.05), (.042, .05), (.036, .05), (.034, -.04), (0, -.04)], m, parent=g, seg=32); _torus(.026, .006, (.05, 0, 0), m, g, (pi / 2, 0, 0)); return g

def s_hook():
    black(); c = Cab(power=9); p = you('wow'); p['root'].rotation_euler.z = pi; ph, lo, mu = phone(), loaf(), mug(); co = [ball(r, (0, 0, 0), mat('coffee', '#4a2410', .1, coat=1)) for r in (.035, .022, .015)]; cam = Cam(30, 4)
    knocks = (3.30, 3.52, 3.74)
    def f(t, D):
        floaty(p, t, (-.05, -.15, 1.25)); a = c.rattle(t, knocks); turn = ease((t - 3.45) / .45); p['root'].rotation_euler.z = pi + 1.75 * turn; p['head'].rotation_euler = (-.05, 0, .25 * math.sin(t * .9) * (1 - turn) + .55 * turn); blink_p(p, t, (.9, 2.4, 3.36, 5.2))
        for o, q, z, x, y in ((ph, 1, 1.72, .62, -.1), (lo, 2.4, .62, -.55, .1), (mu, 4, .95, .62, .2)): o.location = (x + .05 * math.sin(t * .6 + q), y, z + .07 * math.sin(t * .8 + q)); o.rotation_euler = (t * .35 + q, .4 * math.sin(t * .5 + q), t * .5 + q)
        for i, o in enumerate(co): o.location = (.62 + .09 * math.cos(t * .5 + i * 2), .15, 1.14 + .05 * i + .05 * math.sin(t * .9 + i)); o.scale = (1 + .1 * math.sin(t * 5 + i), 1 - .1 * math.sin(t * 5 + i), 1)
        em(c.win, 2.6 + .8 * math.sin(t * 2)); e = ease(t / 3.1); k = ease((t - 3.3) / .9); cam.put(lerp(lerp((.35, -3.5, 1.1), (-.1, -2.75, 1.25), e), (.25, -2.0, 1.45), k), lerp(lerp((0, 0, 1.2), (0, 0, 1.3), e), (.05, 1, 1.35), k), (0, lerp(-.1, .2, k), 1.4), .02 + .03 * abs(a), t, roll=.10 * math.sin(t * .5))
    return f

def lobby():
    """Marble lobby: the elevator in the middle, the stairs door on the right."""
    F = mat('marble', '#e9e2d4', .12, vary=.08, bump_scale=3, coat=.4); W = mat('lw', '#2f6f73', .8, bump=.1); B = mat('brass', '#e0a93e', .2, 1); T = mat('ltrim', '#f6efdf', .5); D = mat('dark', '#2b2420', .5)
    boxes([((.98, .98, .1), (-4.5 + i, -5.5 + j, -.05)) for i in range(10) for j in range(8) if (i + j) % 2], F); boxes([((.98, .98, .1), (-4.5 + i, -5.5 + j, -.05)) for i in range(10) for j in range(8) if not (i + j) % 2], mat('marble2', '#3c4a4c', .12, vary=.15, bump_scale=3, coat=.4))
    for x, w in ((-2.95, 3.7), (.98, 1.2 - .44), (3.4, 2.2)): box((w, .2, 4), (x, 1.2, 2), W)
    box((1.36, .2, 1.72), (0, 1.190, 3.14), W); box((1.0, .2, 1.8), (1.84, 1.195, 3.1), W); box((1.3, .62, .06), (0, 1.3, -.022), B); [box((.12, .3, 2.34), (q * .68, 1.12, 1.17), B, bevel=.015) for q in (1, -1)]; box((1.48, .3, .12), (0, 1.12, 2.34), B, bevel=.015); box((9, .2, 3), (0, 1.2, 5.5), W); [box((w, .2, h), (x, 1.21, z), W) for w, h, x, z in ((.55, 4, -.975, 2), (.62, 4, 1.0, 2), (1.5, 1.85, 1.85, 3.12), (.4, 4, 2.55, 2))]; [box((w, .24, .2), (x, 1.12, .1), T) for w, x in ((3.9, -2.68), (.6, 1.02), (2.2, 3.5))]; box((9, .3, .18), (0, 1.1, 3.7), T)
    box((.98, .1, 2.2), (1.86, 1.15, 1.1), mat('sdoor', '#b8482e', .5)); [box((.07, .2, 2.26), (1.86 + q * .52, 1.1, 1.13), T) for q in (1, -1)]; box((1.1, .2, .07), (1.86, 1.1, 2.24), T); box((.12, .05, .03), (1.52, 1.06, 1.05), B); gl = mat('sign', '#bff7c8', .4, emit=2.2); box((.8, .05, .22), (1.86, 1.06, 2.52), mat('sgb', '#1f7a3c', .4)); text('STAIRS', .15, (1.86, 1.03, 2.52), gl)
    box((.95, .05, .22), (0, 1.0, 2.58), mat('sgb2', '#241a12', .4)); text('ELEVATOR', .15, (0, .965, 2.58), mat('sign2', '#ffdf9a', .4, emit=3)); pot = lathe([(0, 0), (.2, 0), (.26, .5), (.22, .5), (.2, .44), (0, .44)], mat('pot', '#d9622f', .6), (-1.55, .7, 0)); g = mat('lf', '#3f8a3a', .5); R = random.Random(2)
    for i in range(16): a = R.uniform(0, 2 * pi); h = R.uniform(.5, 1.0); tube([(-1.55, .7, .44), (-1.55 + .18 * math.cos(a), .7 + .18 * math.sin(a), .44 + h * .7), (-1.55 + .42 * math.cos(a), .7 + .42 * math.sin(a), .44 + h)], .035, g, None, [.3, 1, .1])
    c = Cab(); c.g.location = (0, 2.35, 0); c.g.rotation_euler.z = pi; [setattr(d, 'hide_render', True) for d in c.doors]
    for o in c.g.children_recursive:
        if o.parent in c.doors or (o.type == 'FONT'): o.hide_render = True
    c.fill.hide_render = True; expo(.45); box((2.3, .1, 2.6), (0, 3.45, 1.25), mat('walnut', '#8a4f2c', .35, vary=.25, coat=.3)); [box((.6, .04, .95), (x, 3.38, z), mat('pan', '#a3623a', .35, coat=.3), bevel=.02) for x in (-.36, .36) for z in (.62, 1.75)]; M = mat('door', '#dcb45a', .34, .6, bump=.06, bump_scale=3); ds = []
    for q in (1, -1): d = empty((q * .3, 1.22, 0)); box((.6, .05, 2.28), (0, 0, 1.14), M, parent=d, bevel=.008); box((.4, .02, .85), (0, -.03, 1.6), B, parent=d, bevel=.015); box((.4, .02, .85), (0, -.03, .6), B, parent=d, bevel=.015); ds.append(d)
    black('#8a7a66', .5); area((0, -2.2, 3.6), (0, 0, .8), 3, 190, '#ffe9c8'); area((-3, -3.5, 2.5), (0, .5, 1), 1.5, 70, '#cfe2ff'); return c, ds
def slide(ds, k): ds[0].location.x = .3 + .62 * k; ds[1].location.x = -.3 - .62 * k

def s_lobby():
    c, ds = lobby(); p = you(); bk = box((.26, .13, .36), (0, -.17, .28), mat('pack', '#d8483a', .8, bump=.3), parent=p['body'], bevel=.05); box((.2, .05, .16), (0, -.25, .2), mat('pack2', '#b8362c', .8), parent=p['body'], bevel=.03); cam = Cam(30, 5)
    def f(t, D):
        slide(ds, ease((t - .55) / .7)); y = lerp(-1.9, 2.1, min(1, t / 2.9)); w = ease((2.9 - t) / .2); stand(p); dz = walk(p, t, 2.0, .5 * w); p['root'].location = (.0, y, dz); p['head'].rotation_euler = (0, 0, -.5 * ease((t - .3) / .25) + .5 * ease((t - .95) / .25)); blink_p(p, t, (.2,)); e = ease(t / D); cam.put(lerp((.5, -5.3, 1.3), (.25, -2.9, 1.35), e), lerp((.35, 1, 1.45), (.1, 1, 1.35), e), (0, y, 1.2), .012, t)
    return f

def s_button(end=False):
    """The only button: DOWN. A finger presses it and the ring lights up."""
    black('#2a2018', .6); B = mat('brass2', '#e2b04e', .38, .55, bump=.05, bump_scale=90); W = mat('walnut', '#7a4526', .35, bump=.2, bump_scale=6, vary=.25, coat=.3); box((1.6, .1, 2.2), (0, .1, 0), W); box((.36, .05, .62), (0, .03, 0), B, bevel=.02); [cyl(.011, .012, (x, 0, z), mat('screw', '#8a6420', .3, 1), rot=(pi / 2, 0, 0)) for x in (-.14, .14) for z in (-.27, .27)]
    text('DOWN', .07, (0, .0, .19), mat('ink', '#2a1606', .5)); ring = mat('ring', '#ff7a2a', .3, emit=0); _torus(.092, .012, (0, -.002, 0), ring, None, (pi / 2, 0, 0)); bt = empty((0, 0, 0)); bm_ = mat('btn', '#fff1cf', .3, emit=.8); cyl(.08, .05, (0, -.01, 0), bm_, parent=bt, rot=(pi / 2, 0, 0)); ar = mat('arw', '#b8321e', .4); me = bpy.data.meshes.new('arw'); me.from_pydata([(-.045, -.037, .025), (.045, -.037, .025), (0, -.037, -.045)], [], [(0, 1, 2)]); me.materials.append(ar); o = bpy.data.objects.new('arw', me); bpy.context.collection.objects.link(o); o.parent = bt
    text('NO REFUNDS' if end else 'CAPACITY: YOU', .026, (0, .0, -.19), mat('ink', '#2a1606', .5)); h = empty(name='hand'); sk = mat('skin', '#b97a50', .5, sss=.25); sh = mat('shirt', '#ffc52e', .85, sheen=.5, bump=.3, bump_scale=60)
    tube([(0, 0, 0), (0, -.07, -.008), (0, -.14, -.03)], .021, sk, h, [.85, 1, 1.15]); ball((.055, .07, .05), (.012, -.19, -.045), sk, h); [tube([(.03 + .024 * i, -.14, -.045 - .008 * i), (.034 + .024 * i, -.10, -.075 - .008 * i), (.03 + .022 * i, -.15, -.09 - .006 * i)], .019, sk, h) for i in range(3)]; tube([(-.035, -.17, -.03), (-.05, -.11, -.045), (-.02, -.08, -.06)], .019, sk, h); tube([(.015, -.23, -.055), (.03, -.5, -.16), (.05, -.9, -.34)], .062, sh, h, [.85, 1, 1.15])
    area((-.9, -1.4, 1.2), (0, 0, 0), .7, 26, '#fff0d8'); area((1.1, -.8, .3), (0, 0, 0), .5, 6, '#9fc4ff'); cam = Cam(50, 3.5)
    def f(t, D):
        if end: near = ease(t / .5) - .45 * ease((t - .9) / .35) + .45 * ease((t - 1.9) / .3); hit = D - .45
        else: near = ease(t / .9); hit = 1.25
        pr = ease((t - hit) / .07) - (0 if end else ease((t - hit - .35) / .2)); bt.location.y = .022 * pr; wob = .008 * math.sin(t * 23) * (end and t < hit); h.location = (.015 + .30 * (1 - near) + wob, lerp(-.42, -.075, near) + .062 * pr, -.01 - .34 * (1 - near)); h.rotation_euler = (.0, 0, .12)
        on = t > hit + .04; em(ring, 9 if on else .0); em(bm_, 3.5 if on else .8 + .5 * math.sin(t * 4) * end); e = ease(t / D); cam.put(lerp((.16, -1.55, .10), (.05, -1.15, .04), e), (0, 0, lerp(-.02, 0, e)), (0, -.02, 0), .004, t)
    return f
def s_cta(): return s_button(True)

def rock(name, cols, hot=0.0, band=1.5):
    """Layered rock; hot adds glowing cracks."""
    m, nt, p = new_(name); N = nt.nodes.new; L = nt.links.new; tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.25, .25, band); L(tc.outputs['Object'], mp.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.4; n.inputs['Detail'].default_value = 8; n.inputs['Distortion'].default_value = .6; L(mp.outputs[0], n.inputs['Vector']); r = N('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .3; e[0].color = rgb(cols[0]); e[1].position = .7; e[1].color = rgb(cols[-1])
    for i, c in enumerate(cols[1:-1]): e.new(.3 + .4 * (i + 1) / (len(cols) - 1)).color = rgb(c)
    L(n.outputs[0], r.inputs[0]); L(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .9; v = N('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = 1.1; nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.5; mx = N('ShaderNodeVectorMath'); mx.operation = 'MULTIPLY_ADD'; mx.inputs[1].default_value = (.5, .5, .5); L(nz.outputs[1], mx.inputs[0]); L(tc.outputs['Object'], mx.inputs[2]); L(mx.outputs[0], v.inputs['Vector'])
    b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = 1; b.inputs['Distance'].default_value = .12; ad = N('ShaderNodeMath'); ad.operation = 'MINIMUM'; ad.inputs[1].default_value = .18; L(v.outputs[0], ad.inputs[0]); ml = N('ShaderNodeMath'); ml.operation = 'MULTIPLY_ADD'; ml.inputs[1].default_value = 2.5; L(ad.outputs[0], ml.inputs[0]); L(n.outputs[0], ml.inputs[2]); L(ml.outputs[0], b.inputs['Height']); L(b.outputs[0], p.inputs['Normal'])
    if hot: cr = N('ShaderNodeMapRange'); cr.inputs[1].default_value = 0; cr.inputs[2].default_value = .07; cr.inputs[3].default_value = hot; cr.inputs[4].default_value = hot * .03; L(v.outputs[0], cr.inputs[0]); p.inputs['Emission Color'].default_value = rgb('#ff5a12'); L(cr.outputs[0], p.inputs['Emission Strength'])
    return m

def capsule(p=None):
    """The elevator from outside: brass frame, glass sides, warm light, one passenger. Floor at z = 0, hung on a cable."""
    expo(.15); g = empty(name='capsule'); B = mat('brass', '#e0a93e', .2, 1); G = glass('cabglass', '#fff6e6', 1.1); W = mat('walnut', '#8a4f2c', .35, vary=.25, coat=.3); L = mat('lamp', '#ffe3ad', .4, emit=3)
    box((1.9, 1.5, .16), (0, 0, -.08), B, parent=g, bevel=.04); box((1.9, 1.5, .2), (0, 0, 2.5), B, parent=g, bevel=.04); box((1.2, .9, .04), (0, 0, 2.38), L, parent=g); box((1.8, .06, 2.4), (0, .68, 1.2), W, parent=g); [cyl(.05, 2.4, (x, y, 1.2), B, parent=g) for x in (-.88, .88) for y in (-.68, .68)]; [tube([(x, -.66, 1.0), (x, .6, 1.0)], .02, B, g) for x in (-.86, .86)]; tube([(-.86, -.68, 1.0), (.86, -.68, 1.0)], .018, B, g)
    lathe([(.0, 3.05), (.10, 3.0), (.55, 2.75), (.9, 2.6), (.9, 2.55), (0, 2.55)], B, parent=g, seg=32); [cyl(.02, 40, (x, 0, 22.8), mat('cable', '#22252a', .4, .8), parent=g) for x in (-.09, .09)]; l = area((0, -.1, 2.3), (0, 0, 0), .9, 60, '#ffe2b5'); l.parent = g
    if p: p['root'].parent = g; p['root'].rotation_euler.z = pi; stand(p)
    return g

def shaft(m, zs, w=1.25, hotw=None):
    """Rock on both sides of a shaft plus its back wall, from zs[0] down to zs[1]; returns its parent, which scrolls up."""
    g = empty(name='earth'); h = zs[0] - zs[1]; zc = sum(zs) / 2; [box((6, 3, h), (q * (w + 3), 1.0, zc), m, parent=g) for q in (1, -1)]; box((2 * w + .2, .3, h), (0, 1.9, zc), m, parent=g); R = mat('rail', '#8d97a0', .35, .8); [box((.1, .1, h), (q * (w - .12), 1.1, zc), R, parent=g) for q in (1, -1)]; boxes([((2 * w - .2, .08, .1), (0, 1.5, zs[1] + i * 2.2)) for i in range(int(h / 2.2))], R, g); return g

def cut_lights(k=1.0, c='#fff0dc'): area((-3.5, -7, 4), (0, 0, 1), 3, 420 * k, c); area((4, -6, -2), (0, 0, 1), 3, 160 * k, '#9fc0ff'); black('#0a0c12', .6)

def s_subway():
    p = you(); c = capsule(p); cut_lights(1.7); so = rock('soil', ['#6b4428', '#8a5a34', '#a87848', '#5a3a24']); g = shaft(so, (16, -14.3)); shaft(so, (-17.7, -60)).parent = g; P = mat('pipe', '#4a86a8', .35, .5); P2 = mat('pipe2', '#c0562f', .5, .3); [cyl(r, 5, (q * 3.8, -.45, z), m, parent=g, rot=(0, pi / 2, 0)) for q, z, r, m in ((1, -4, .28, P), (-1, -7, .2, P2), (1, -10.5, .16, P2), (-1, -2.5, .14, P))]
    R = random.Random(4); bn = mat('bone', '#f0e6cf', .7); S = mat('stone', '#8f8578', .9, bump=.6, bump_scale=5); [ball((R.uniform(.2, .5), .25, R.uniform(.15, .35)), (R.choice((1, -1)) * R.uniform(1.6, 3.2), -.5, -R.uniform(0, 13)), S, g, seg=16) for _ in range(16)] + [ball((R.uniform(.2, .5), .25, R.uniform(.15, .35)), (R.choice((1, -1)) * R.uniform(1.6, 3.2), -.5, -R.uniform(18, 45)), S, g, seg=16) for _ in range(20)]
    sk = empty((2.2, -.55, -13.2), g); ball((.3, .18, .2), (0, 0, 0), bn, sk); [ball(.06, (x, -.16, .02), mat('socket', '#20160e', .8), sk) for x in (-.1, .1)]; [tube([(.45 + i * .17, 0, .16), (.5 + i * .17, -.1, -.1), (.45 + i * .17, 0, -.3)], .025, bn, sk) for i in range(5)]; tube([(.25, 0, .1), (.8, 0, .18), (1.5, 0, .05)], .04, bn, sk)
    z0 = -16; T = mat('tile', '#f0ead8', .25, coat=.5); box((18, .2, 3.4), (0, 3.3, z0), T, parent=g); box((18, 3.6, .12), (0, 1.5, z0 - 1.66), mat('bed', '#3a3632', .9), parent=g); box((18, 3.6, .12), (0, 1.5, z0 + 1.66), T, parent=g); [box((18, .04, .12), (0, 3.18, z0 + z), mat('str', '#1f5fb8', .4), parent=g) for z in (1.1, -.9)]
    tr = empty((0, 2.0, z0 - .35), g); M = mat('train', '#dfe4e8', .25, .6, coat=.5); box((9, .8, 2.1), (0, 0, 0), M, parent=tr, bevel=.15); box((9.02, .82, .25), (0, 0, -.5), mat('trs', '#d9363e', .4), parent=tr); [box((.9, .05, .7), (-3.6 + i * 1.2, -.40, .35), mat('trw', '#fff0c4', .3, emit=3.5), parent=tr, bevel=.03) for i in range(7)]; tl = area((0, -.6, z0 + 1.2), (0, 2.4, z0 - .3), 2, 260, '#fff2d0'); tl.parent = g; [text('METRO', .5, (x, 3.15, z0 + .45), mat('sgw', '#1f5fb8', .4), parent=g) for x in (-2.6, 2.6)]; cam = Cam(30, 8)
    def f(t, D):
        v = 4 * t + 2.6 * t * t; g.location.z = v - 8; c.location.z = .03 * math.sin(t * 31); tr.location.x = lerp(-13, 15, (t - 1.75) / 1.35); p['head'].rotation_euler = (0, 0, .7 * math.sin(t * 2.2)); arm(p, 0, .1 + .5 * ease((t - .3) / .3), .5, .7); arm(p, 1, .1, .25, .2); blink_p(p, t, (.6, 2.2)); cam.put(lerp((1.2, -9.2, 2.6), (-.5, -8.2, 1.9), ease(t / D)), (0, 0, lerp(1.0, .75, ease(t / D))), (0, -.3, 1), .05, t * 3)
    return f

def s_drill():
    """Past the deepest hole ever drilled: a drill string ends beside the shaft while the elevator keeps going."""
    p = you('wow'); c = capsule(p); cut_lights(1.5, '#ffe2c8'); g = shaft(rock('hotrock', ['#3a2a2a', '#5e3a30', '#7a4a38', '#33262a'], .45), (16, -60)); S = mat('steel', '#aeb7bf', .25, .95); O = mat('bitc', '#e0a020', .3, .8); d = empty((2.35, -.85, 0), g); [cyl(.16, 2.9, (0, 0, -7 + i * 3), S, parent=d) for i in range(8)]; [cyl(.23, .3, (0, 0, -8.5 + i * 3), S, parent=d) for i in range(8)]; box((1.0, .3, 30), (2.35, -.55, 6), mat('bore', '#1a1214', .9), parent=g)
    b = empty((0, 0, -9), d); cyl(.34, .5, (0, 0, 0), S, .2, b, (pi, 0, 0)); [ball((.20, .20, .24), (.17 * math.cos(a), .17 * math.sin(a), -.33), O, b) for a in (0, 2.1, 4.2)]; [cyl(.03, .1, (.30 * math.cos(a) * s, .30 * math.sin(a) * s, -.35 - .16 * (1 - s)), S, .0, b, (0, pi / 2 + .5, a)) for a in [i * .7 for i in range(9)] for s in (.6, 1)]
    sg = empty((2.25, -1.3, -10.2), g); box((1.75, .07, .72), (0, 0, 0), mat('sgy', '#ffd21f', .6, emit=.35), parent=sg, bevel=.03); ik = mat('ink', '#000000', 1.0); text('DEEPEST HOLE', .20, (0, -.045, .14), ik, parent=sg); text('EVER DRILLED', .20, (0, -.045, -.14), ik, parent=sg); cam = Cam(30, 8); sp = mat('spark', '#ffb040', .3, emit=25); R = random.Random(3); K = [(ball(.03, (0, 0, 0), sp, d, seg=6), R.uniform(0, 1), R.uniform(0, 6.3)) for _ in range(16)]
    def f(t, D):
        g.location.z = 3.0 + 5.4 * t; b.rotation_euler.z = t * 14; c.location.z = .03 * math.sin(t * 31); [(setattr(o, 'location', (.3 * math.cos(a) * (1 + 2 * ((t * 2 + q) % 1)), .3 * math.sin(a) - .2, -9.4 + .5 * ((t * 2 + q) % 1)))) for o, q, a in K]
        p['head'].rotation_euler = (-.05, 0, -.75 * ease((t - .4) / .4) * (1 - ease((t - 2.5) / .4))); arm(p, 0, .3, .2, .4); arm(p, 1, .2 + 1.0 * ease((t - .5) / .3), .3, .3); blink_p(p, t, (.5, 2.4)); e = ease(t / D); cam.put(lerp((.3, -9.4, 1.5), (1.3, -8.0, 1.7), e), lerp((.55, 0, .7), (.7, 0, .7), e), (.5, -.5, 1), .05, t * 3)
    return f

def sweat(h, n=5):
    m = mat('sweat', '#dff3ff', .05, coat=1); out = [(ball((.010, .008, .015), (0, 0, 0), m, h, seg=12), i) for i in range(n)]
    def f(t): [setattr(o, 'location', (-.10 + .05 * i, .150 - .02 * abs(i - 2), .27 - .16 * ((t * .7 + i * .37) % 1))) for o, i in out]
    return f

def s_bread():
    """The walls glow with heat; a tray of dough swells into bread in your hands."""
    black('#3a1206', .6); c = Cab('#ff4a14', 16); p = you('wow'); p['root'].rotation_euler.z = pi; stand(p); p['root'].location = (0, -.35, 0); sw = sweat(p['head']); tr = empty(); box((.52, .28, .02), (0, 0, 0), mat('tray', '#c4cad0', .25, .9), parent=tr, bevel=.008); lo = loaf(tr); lo.location.z = .07; cm = next(m for m in bpy.data.materials if m.name.startswith('crustb')); ramp = [n for n in cm.node_tree.nodes if n.type == 'VALTORGB'][0]; area((0, .7, 1.0), (0, -.5, 1.2), 1.2, 60, '#ff5a1a'); em(c.lamp, 2); st = mat('steam', '#ffffff', 1, emit=.5); cam = Cam(36, 3.5)
    def f(t, D):
        arm(p, 0, .95, -.05, .75); arm(p, 1, .95, -.05, .75); bpy.context.view_layer.update(); h = [e.matrix_world @ Vector((0, 0, -.27)) for e in p['elbows']]; tr.location = (h[0] + h[1]) / 2 + Vector((0, -.06, .05)); k = ease((t - .25) / 1.2); lo.scale = (lerp(.55, 1.15, k), lerp(.6, 1.15, k), lerp(.35, 1.45, k) * (1 + .05 * math.sin(t * 14) * (1 - k)))
        for e, a, b in zip(ramp.color_ramp.elements, ('#eadfc4', '#f5ecd6'), ('#a8622a', '#d9923f')): e.color = lerp(rgb(a), rgb(b), k)
        sw(t); p['head'].rotation_euler = (-.34 * (1 - ease((t - 1.35) / .25)), 0, .05 * math.sin(t * 4)); blink_p(p, t, (.5, 1.5)); em(c.win, 4.5 + 1.5 * math.sin(t * 9)); cam.put(lerp((.15, -2.5, 1.5), (0, -1.95, 1.48), ease(t / D)), lerp((0, -.3, 1.3), (0, -.4, 1.33), ease(t / D)), (0, -.55, 1.3), .012, t)
    return f

def lava_world(a='#ff8a1f', b='#7a1404', s=1.2, scale=1.3):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new; o = N('ShaderNodeOutputWorld'); bg = N('ShaderNodeBackground'); L(bg.outputs[0], o.inputs[0]); tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); L(tc.outputs['Generated'], mp.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 7; n.inputs['Distortion'].default_value = 1.6; L(mp.outputs[0], n.inputs['Vector']); r = N('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .32; e[0].color = rgb(b); e[1].position = .68; e[1].color = rgb(a); L(n.outputs[0], r.inputs[0]); L(r.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = s; return mp

def s_crust():
    """The shaft opens: the elevator drops out of the crust into the glowing mantle."""
    mp = lava_world('#ff7a1c', '#6a1206', .75); p = you('wow'); c = capsule(p); g = shaft(rock('hot2', ['#2a1a1c', '#4a2822', '#6a3626', '#241618'], 1.6), (40, -10)); R = random.Random(6); m = next(x for x in bpy.data.materials if x.name.startswith('hot2')); [ball((R.uniform(.5, 1.2), 1, R.uniform(.4, 1.5)), (q * R.uniform(1.9, 5), R.uniform(-.3, 1.6), -10 - R.uniform(0, .3)), m, g, seg=20) for q in (1, -1) for _ in range(9)]
    far = empty(); mg = mat('mag', '#5a1608', .8, bump=1, bump_scale=2, vary=.5); [ball((R.uniform(1, 3), 1.5, R.uniform(.6, 1.6)), (R.choice((1, -1)) * R.uniform(4, 11), R.uniform(6, 18), -R.uniform(0, 34)), mg, far, seg=20) for _ in range(26)]; area((0, -7, -5), (0, 0, 1), 4, 500, '#ff7a30'); area((-3, -7, 4), (0, 0, 1.5), 3, 260, '#ffe2c0'); cam = Cam(28, 9)
    def f(t, D):
        g.location.z = -2 + 7.5 * t; far.location.z = 3.0 * t; c.location.z = .02 * math.sin(t * 27); p['head'].rotation_euler = (-.25, 0, .8 * math.sin(t * 2.4)); arm(p, 0, 1.3, .1, .9); arm(p, 1, 1.3, .1, .9); blink_p(p, t, (1.2,)); e = ease(t / D); cam.put(lerp((-.8, -8.0, 2.4), (.6, -11.5, 1.6), e), lerp((0, 0, 1.0), (0, 0, .7), e), (0, -.4, 1), .05, t * 2)
    return f

def s_phone():
    black('#2a0d06', .6); c = Cab('#ff6a1a', 11); p = you('happy'); p['root'].rotation_euler.z = pi; stand(p); p['root'].location = (.0, -.25, 0); ph = phone(p['elbows'][1]); ph.location = (0, .05, -.30); cam = Cam(34, 3.5); s_ = sweat(p['head'], 3); lo = loaf(); lo.location = (-.62, .55, .08); lo.scale = (1.2,) * 3
    bg = empty(); big = phone(bg); big.scale = (3.3,) * 3
    def f(t, D):
        k = ease((t - .15) / .35); arm(p, 0, .3, .3, 1.2); arm(p, 1, 2.75 * k + .6 * (1 - k), -.25 * k, .05 + .7 * (1 - k)); s_(t); p['head'].rotation_euler = (.42 * k, 0, -.25 * k + .1 * math.sin(t * 5)); ph.rotation_euler = (pi, .15 * math.sin(t * 7), 0); ph.scale = (1.35,) * 3
        z = ease((t - .95) / .3); big.location = lerp((.9, -1.9, .55), (.16, -1.55, 1.33), z); big.rotation_euler = (.1, .08 * math.sin(t * 3), pi + .18 - .5 * (1 - z)); blink_p(p, t, (.4, 1.6)); cam.put(lerp((-.1, -3.1, 1.35), (0, -2.9, 1.4), ease(t / D)), (0, -.1, 1.38), lerp((0, -.3, 1.5), (.16, -1.55, 1.3), z), .01, t)
    return f

def s_metal():
    """A tiny lit elevator between two seas of liquid metal."""
    mp = lava_world('#ff9a2a', '#a82a06', .7, 1.0); p = you('wow'); c = capsule(p); m, nt, pr = new_('molten'); N = nt.nodes.new; L = nt.links.new; tc = N('ShaderNodeTexCoord'); mm = N('ShaderNodeMapping'); L(tc.outputs['Object'], mm.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .22; n.inputs['Detail'].default_value = 7; n.inputs['Distortion'].default_value = 2.2; L(mm.outputs[0], n.inputs['Vector']); r = N('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .36; e[0].color = rgb('#3a0c04'); e[1].position = .66; e[1].color = rgb('#ffd060'); e.new(.52).color = rgb('#ff5a10'); L(n.outputs[0], r.inputs[0]); L(r.outputs[0], pr.inputs['Emission Color']); L(r.outputs[0], pr.inputs['Base Color']); pr.inputs['Emission Strength'].default_value = .62; pr.inputs['Metallic'].default_value = 1; pr.inputs['Roughness'].default_value = .16; b = N('ShaderNodeBump'); b.inputs['Distance'].default_value = .5; b.inputs['Strength'].default_value = .7; L(n.outputs[0], b.inputs['Height']); L(b.outputs[0], pr.inputs['Normal'])
    for z, f_ in ((-3.2, 1), (9.5, -1)):
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=140, y_subdivisions=140, size=120, location=(0, 35, z)); o = bpy.context.object; o.scale.z = f_; o.data.materials.append(m); bpy.ops.object.shade_smooth(); w = o.modifiers.new('o', 'OCEAN'); w.geometry_mode = 'DISPLACE'; w.resolution = 7; w.spatial_size = 50; w.wave_scale = 1.6; w.choppiness = .8; w.random_seed = 2 + f_
    OC = [x for x in bpy.data.objects if x.modifiers.get('o')]; area((0, -6, -2), (0, 0, 1), 4, 300, '#ff8a3a'); area((-3, -7, 4), (0, 0, 1), 3, 200, '#ffe8cc'); cam = Cam(26, 9)
    def f(t, D):
        for x in OC: x.modifiers['o'].time = 2 + t * 1.6
        mm.inputs['Location'].default_value = (.3 * t, .5 * t, .25 * t); c.location.z = .12 * math.sin(t * 1.5); c.rotation_euler.y = .03 * math.sin(t * 1.2); arm(p, 0, 1.3, .15, .9); arm(p, 1, 1.3, .15, .9); p['head'].rotation_euler = (-.1, 0, .9 * math.sin(t * 1.9)); blink_p(p, t, (1.1,)); e = ease(t / D); cam.put(lerp((1.4, -6.5, 1.2), (-1.5, -14.5, 3.4), e), lerp((0, 0, 1.2), (0, 2, 1.0), e), (0, 0, 1.2), .04, t)
    return f

def earth(r=1.0):
    import json, numpy as np
    from PIL import Image, ImageDraw
    w = 2048; im = Image.new('L', (w, w // 2), 0); d = ImageDraw.Draw(im)
    for ft in json.load(open(os.environ.get('LAND', os.path.expanduser('~/.cache/land/land.json'))))['features']:
        q = ft['geometry']
        for p in ([q['coordinates']] if q['type'] == 'Polygon' else q['coordinates']): d.polygon([((x + 180) / 360 * w, (90 - y) / 180 * w / 2) for x, y in p[0]], fill=255)
    A = np.array(im); g = empty(name='globe'); oc = ball(r, (0, 0, 0), mat('ocean', '#1260b0', .25, coat=.5, vary=.1, bump_scale=3), g, seg=96); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7, radius=r * 1.004); o = bpy.context.object; me = o.data; import bmesh; bm = bmesh.new(); bm.from_mesh(me)
    def land(c): n = c.normalized(); return A[min(w // 2 - 1, int((.5 - math.asin(max(-1, min(1, n.z))) / pi) * w / 2)), int((math.atan2(n.y, n.x) / (2 * pi) + .5) * w) % w] > 0
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not land(v.co)], context='VERTS'); bm.to_mesh(me); bm.free(); ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
    for i, v in enumerate(me.vertices): z = abs(v.co.z) / r; n = noise.noise(v.co * 4 / r) * .12; cc = '#f4f7fa' if z + n > .90 else '#c9a862' if .22 < z + n < .48 else '#5f9a45'; v.co *= 1 + .006 * noise.noise(v.co * 9 / r); ca.data[i].color = rgb(cc)
    m, nt, p = new_('land'); at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'Col'; nt.links.new(at.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .85; me.materials.append(m); o.parent = g; bpy.ops.object.shade_smooth()
    cm = mat('cl', '#ffffff', .9); R = random.Random(5)
    for i in range(34): a, b = R.uniform(0, 2 * pi), R.uniform(-1.1, 1.1); n = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))); c = ball((R.uniform(.05, .13) * r, R.uniform(.03, .06) * r, .010 * r), n * r * 1.035, cm, g, seg=16); c.rotation_mode = 'QUATERNION'; c.rotation_quaternion = n.to_track_quat('Z', 'Y')
    return g

def starfield(s=1.0):
    black(); nt = bpy.context.scene.world.node_tree; bg = nt.nodes['Background']; vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 130; cr = nt.nodes.new('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = (1, 1, 1, 1); e[1].position = .06; e[1].color = (.0015, .002, .006, 1); tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Generated'], vo.inputs['Vector']); nt.links.new(vo.outputs['Distance'], cr.inputs[0]); nt.links.new(cr.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .7 * s

def s_field():
    """Earth inside its magnetic field. Particles from the Sun stream in from the left and slide around it."""
    starfield(); g = earth(); fm = mat('fl', '#4fb8ff', .4, emit=4.5); F = empty(); R = random.Random(7)
    for L_ in (1.75, 2.35, 3.0):
        for k in range(10):
            a = 2 * pi * k / 10 + L_; pts = []
            for i in range(15): la = lerp(-1, 1, i / 14) * math.acos(math.sqrt(1 / L_)) * .99; rr = L_ * math.cos(la) ** 2; pts.append((rr * math.cos(la) * math.cos(a), rr * math.cos(la) * math.sin(a), rr * math.sin(la)))
            tube(pts, .008, fm, F)
    F.rotation_euler = (0, .2, 0); pm = mat('sol', '#ffd060', .4, emit=12); P = [(ball((.07, .012, .012), (0, 0, 0), pm, seg=8), R.uniform(-2.6, 2.6), R.uniform(-1.6, .6), R.random()) for _ in range(150)]; au = mat('aur', '#5dffb0', .4, emit=6)
    for z in (.93, -.93): _torus(.36, .018, (0, 0, z), au, g)
    sun((0, -1.05, .35), 5, '#fff4e0', .01); area((-4, -5, 2), (0, 0, 0), 3, 90, '#9fc6ff'); cam = Cam(36)
    def f(t, D):
        g.rotation_euler = (.3, 0, -.5 + .1 * t); em(fm, 1.2 + 5 * ease((t - .1) / .9) + .8 * math.sin(t * 4)); F.scale = (lerp(.45, 1, ease(t / .9)),) * 3
        for o, z, y, q in P:
            x = -5 + 10 * ((q + t * .42) % 1); b = math.hypot(z, y) + .01; s = ease((x + 3.3) / 2.2) ; out = max(b, lerp(b, 2.35 + .35 * b, s)); o.location = (x, y / b * out * .9, z / b * out); nx = x + .1; s2 = ease((nx + 3.3) / 2.2); o2 = max(b, lerp(b, 2.35 + .35 * b, s2)); o.rotation_euler = (0, -math.atan2((o2 - out) * z / b, .1), 0)
        e = ease(t / D); cam.put(lerp((.4, -4.6, .5), (-.5, -9.2, 1.1), e), (0, 0, lerp(.05, -.35, e)), (0, -1, 0), 0, t)
    return f

def s_float():
    """Feet leave the floor. So does everything else."""
    black('#3a2410', .6); c = Cab('#ffe9a8', 14); p = you('wow'); p['root'].rotation_euler.z = pi; its = [(phone(), .55, -.25, 0, 1, .09), (loaf(), -.58, .0, .08, 2.4, .5), (mug(), .60, .35, .06, 4, .8), (box((.26, .13, .36), (0, 0, 0), mat('pack', '#d8483a', .8, bump=.3), bevel=.05), -.55, .45, .19, 5, .3)]; cam = Cam(30, 4)
    def f(t, D):
        k = ease((t - .9) / 1.6); stand(p); fl = {a: p[a] for a in ()}; floaty(p, t, (0, -.15, lerp(.86, 1.38, k)), amp=k)
        if k < 1:
            for i in (0, 1): p['legs'][i].rotation_euler = tuple(x * k for x in p['legs'][i].rotation_euler); p['knees'][i].rotation_euler = tuple(x * k for x in p['knees'][i].rotation_euler); a = p['arms'][i]; s = 1 if i == 0 else -1; a.rotation_euler = lerp((.05, -s * .1, 0), tuple(a.rotation_euler), k)
            p['root'].location.z = lerp(0, p['root'].location.z, ease(k * 3))
        p['head'].rotation_euler = (-.45 * ease((t - .8) / .3) * (1 - ease((t - 1.9) / .4)), 0, .35 * math.sin(t * 1.5) * k); blink_p(p, t, (.5, 1.1, 3.0))
        for o, x, y, z, q, d in its: w = ease((t - .7 - d * .5) / 1.8); o.location = (x + .05 * math.sin(t * .6 + q) * w, y, lerp(z, (1.75, .75, 1.1, 1.95)[its.index((o, x, y, z, q, d))], w)); o.rotation_euler = ((pi / 2 if d == .09 else 0) + w * .8 * t, w * .5 * math.sin(t + q), q + w * .6 * t)
        e = ease(t / D); cam.put(lerp((.3, -3.3, .75), (-.1, -3.1, 1.3), e), lerp((0, 0, .95), (0, 0, 1.28), e), (0, -.15, 1.3), .015, t, roll=.12 * k * math.sin(t * .7))
    return f

def s_core():
    """Equal arrows pull outwards on every side, so nothing wins."""
    lava_world('#ffe08a', '#e8780c', .75, .8); p = you('happy'); c = capsule(p); [setattr(o, 'hide_render', True) for o in c.children if o.name.startswith('Cone') and o.dimensions.z > 20]; am = mat('arr', '#1f7ae0', .35, emit=.6, coat=.5); A = []
    for i in range(8):
        a = 2 * pi * i / 8 + pi / 8; q = empty(); q.rotation_euler.y = pi / 2 - a; cyl(.13, 1.0, (0, 0, .5), am, parent=q); cyl(.34, .55, (0, 0, 1.25), am, .0, parent=q); A.append((q, a))
    area((-3, -8, 5), (0, 0, 1), 4, 600, '#fff4dc'); cam = Cam(28, 12); c.location.z = -1.2
    def f(t, D):
        floaty(p, t + 3, (0, 0, 1.25)); p['head'].rotation_euler = (0, 0, .2 * math.sin(t * 2)); blink_p(p, t, (.8,)); c.rotation_euler.y = .05 * math.sin(t * 1.5); k = 1 - math.exp(-t * 7) * math.cos(t * 14)
        for q, a in A: d = 2.05 + .18 * math.sin(t * 9); q.location = (d * math.cos(a) * .88, -.4, .1 + d * math.sin(a) * 1.15); q.scale = (k,) * 3
        cam.put(lerp((.3, -11.5, .5), (-.2, -10.0, .2), ease(t / D)), (0, 0, lerp(-.25, -.1, ease(t / D))), (0, -.4, 0), .02, t)
    return f

def second(c, glow='#ffe9a8'):
    """Another elevator on the far side of the doors, facing this one."""
    d = Cab(glow, 14);  d.g.location = (0, 2.06, 0); d.g.rotation_euler.z = pi; d.open(1); d.fill.hide_render = True
    for o in d.g.children_recursive:
        if o.parent in d.doors: o.hide_render = True
    b = box((2.1, .1, 2.5), (0, 3.12, 1.25), mat('walnut', '#8a4f2c', .35, vary=.25, coat=.3)); box((1.3, .04, .9), (0, 3.05, 1.5), mat('mirror', '#cfd6da', .05, 1), bevel=.02); return d

def s_knock():
    black('#3a2410', .5); c = Cab('#ffe9a8', 14); d = second(c); o = old(); o['root'].rotation_euler.z = pi; cam = Cam(32, 4); lb = area((0, 2.2, 2.2), (0, .5, 1), .8, 60, '#fff0d0'); mu = mug(); K = (.60, .94)
    def f(t, D):
        a = c.rattle(t, K); k = ease((t - 1.5) / .6); c.open(k); floaty(o, t, (0, 1.85, 1.3), 2); arm(o, 1, 1.5 - .5 * k, .1, 1.1); o['head'].rotation_euler = (0, .1, 0); blink_p(o, t, (2.0,)); mu.location = (.55, -.3, 1.0 + .08 * math.sin(t)); mu.rotation_euler = (t, .4, t * .6); lb.data.energy = 60 * k
        cam.put(lerp(lerp((0, -2.3, 1.3), (0, -1.9, 1.32), ease(t / 1.4)), (0, -1.2, 1.35), k), (0, 1, 1.32), (0, lerp(.9, 1.7, k), 1.3), .01 + .03 * abs(a), t * (1 + 2 * abs(a)), roll=.05 * math.sin(t))
    return f

def s_older():
    """It's you: same hoodie, grey hair, long beard, drifting in the other elevator."""
    black('#3a2410', .5); c = Cab('#ffe9a8', 14); c.open(1); d = second(c); o = old('happy'); o['root'].rotation_euler.z = pi; y = you('wow'); cam = Cam(38, 3.5); lb = area((0, .5, 2.0), (0, 1.9, 1.4), .9, 60, '#fff0d8')
    def f(t, D):
        floaty(o, t + 2.5, (0, 1.75, 1.18), 2); o['root'].rotation_euler.z = pi; w = ease((t - 1.1) / .3) - ease((t - 2.7) / .3); arm(o, 1, lerp(.6, 2.9, w), lerp(.7, -.5 - .22 * math.sin(t * 11), w), lerp(.5, .1, w)); o['head'].rotation_euler = (.0, .14 * math.sin(t * 2), .1 * math.sin(t * 1.3)); blink_p(o, t, (.35, 1.9))
        floaty(y, t, (-.47, -.35, .98)); y['root'].rotation_euler.z = -.25; y['head'].rotation_euler = (.1, 0, 0); arm(y, 0, .5, .3, .5); arm(y, 1, .5, .3, .5); blink_p(y, t, (9,)); e = ease(t / D); cam.put(lerp((.15, -1.5, 1.45), (.35, -1.15, 1.5), e), lerp((.02, 1.8, 1.38), (.05, 1.8, 1.45), e), (0, 1.7, 1.5), .01, t, roll=.05 * math.sin(t + 1))
    return f

def s_stairs():
    """Side view through both elevators: the two of you float face to face, and the older one lifts a finger."""
    expo(.1); lava_world('#ffc860', '#d8640a', .6, .8); C = mat('cream', '#f3e7cf', .6); B = mat('brass', '#e0a93e', .2, 1); W = mat('walnut', '#8a4f2c', .35, vary=.25, coat=.3); R = mat('carpet', '#a3262f', .95, sheen=.6, bump=.6, bump_scale=80); L = mat('lamp', '#ffe3ad', .4, emit=2.2)
    for s in (1, -1): g = empty((s * .98, 0, 0)); box((1.75, 1.7, .1), (0, 0, -.05), R, parent=g); box((1.8, 1.75, .12), (0, 0, 2.52), B, parent=g, bevel=.02); box((1.0, .9, .03), (0, 0, 2.44), L, parent=g); box((1.75, .1, 2.45), (0, .85, 1.22), W, parent=g); box((.1, 1.7, 2.45), (s * .85, 0, 1.22), C, parent=g); [box((.66, .03, .95), (x, .79, z), mat('pan', '#a3623a', .35, coat=.3), parent=g, bevel=.02) for x in (-.4, .4) for z in (.62, 1.75)]; tube([(-.8, .74, 1.14), (.8, .74, 1.14)], .022, B, g); box((.07, 1.72, .12), (-s * .86, 0, 2.4), B, parent=g); box((1.8, .05, .12), (0, -.86, -.05), B, parent=g); area((s * .98, -.2, 2.38), (s * .98, 0, 0), .8, 36, '#ffe2b5')
    y, o = you('wow'), old('happy'); area((0, -5, 2.0), (0, 0, 1.2), 2.2, 130, '#fff0dc'); cam = Cam(31, 5); lo, ph = loaf(), phone()
    def f(t, D):
        floaty(y, t, (-.62, 0, 1.22)); y['root'].rotation_euler.z = -pi / 2 - .35; floaty(o, t, (.62, 0, 1.28), 2); o['root'].rotation_euler.z = pi / 2 + .35; u = ease((t - .9) / .3); arm(o, 1, lerp(.5, 1.15, u) + .10 * math.sin(t * 8) * u, .05, lerp(.5, 1.25, u)); y['head'].rotation_euler = (.0, 0, -.2); o['head'].rotation_euler = (.12 * math.sin(t * 7) * (t > 1.1), 0, .25 * ease((t - 1.5) / .3)); sh = ease((t - 2.1) / .25); y['head'].rotation_euler = (-.05, .15 * sh, lerp(-.25, 1.0, sh)); blink_p(y, t, (.6, 2.15, 2.7)); blink_p(o, t, (1.0,)); lo.location = (-1.35, -.2, .5 + .06 * math.sin(t)); lo.rotation_euler = (t * .5, .3, t * .3); ph.location = (1.4, -.2, 2.0 + .05 * math.sin(t)); ph.rotation_euler = (t * .4, .5, t * .5)
        e = ease(t / D); cam.put(lerp((-.3, -4.6, 1.3), (.15, -3.5, 1.45), e), lerp((0, 0, 1.15), (0, 0, 1.32), e), (0, -.1, 1.4), .012, t, roll=.03 * math.sin(t))
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, CALM)
