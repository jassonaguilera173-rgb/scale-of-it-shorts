"""Episode: A Ghost Forgot About the Floor.  Usage: python ghost.py SHOT OUT_DIR [first] [last] [step] [--draft]
Doug faces -Y (the camera) at rest. People face +Y at rest and are turned by pi."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from octopus import pt, see_through
from pizza import text, earth, stars
from beards import hnd, cam_face
from vampire import grid
from stork import geo
from kit2 import surface
from beaver import puffy, peaks
from mathutils import Matrix
FPS = 24
SHOTS = {'core': 2.15, 'cut': 2.0, 'floor': 2.6, 'doug': 1.3, 'house': 2.1, 'wall': 2.25, 'sink': 2.0, 'base': 1.6, 'drill': 4.15, 'fast': 1.35, 'hot': 3.6, 'rude': 1.5, 'across': 1.4, 'pop': 2.35, 'sheep': 2.75, 'back': 1.85, 'wait': 3.45, 'up': 1.9, 'hi': 1.0, 'bye': 2.0, 'cta': 3.0}
FAST = {'sink', 'base', 'fast', 'pop', 'back', 'up', 'bye'}
RR = lambda s: random.Random(s)
bl = lambda k, d=.1: max(0, 1 - abs(k) / d)
# ---------- cast ----------
class Doug:
    """Soft, round, slightly see-through. His hem ripples; he can stretch and lean."""
    N, M = 60, 26
    def __init__(d, s=1.0, clear=.07):
        m = mat('ghost', '#eef6ff', .6, sheen=.7, sss=.5, emit=.42); p = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); see_through(m, p.outputs[0], clear); d.root = empty(name='doug'); d.root.scale = (s,) * 3; d.b = empty(parent=d.root); d.skin = grid(lambda u, v: d.pt(u, v, 0), d.N, d.M, m, d.b); me = d.skin.data
        dk = mat('pupil', '#15121a', .1, coat=1); d.face = empty((0, 0, .74), d.b); d.eyes = []
        for q in (1, -1): e = empty((q * .115, -.335, .06), d.face); ball((.050, .020, .070), (0, 0, 0), dk, e, (0, 0, q * .3), 24); ball((.016, .010, .020), (q * .012, -.018, .026), mat('glint', '#ffffff', .1, emit=2), e, seg=10); ball((.008, .008, .010), (-q * .014, -.018, -.024), mat('glint', '#ffffff', .1, emit=2), e, seg=8); d.eyes.append(e)
        [ball((.042, .012, .026), (q * .205, -.300, -.035), mat('chk', '#ff9ab0', .8, emit=.15), d.face, (0, 0, q * .55), 18) for q in (1, -1)]; d.mouth = empty((0, -.362, -.055), d.face); ball((.045, .014, .045), (0, 0, 0), mat('mth', '#3a2440', .6), d.mouth, seg=24); ball((.026, .010, .018), (0, -.010, -.020), mat('tng', '#ff7a8a', .5), d.mouth, seg=14); d.brows = [tube([(q * .070, -.345, .165), (q * .115, -.338, .180), (q * .160, -.318, .168)], .010, dk, d.face, [.6, 1, .6]) for q in (1, -1)]
        d.arms = []
        for q in (1, -1): a = empty((q * .31, -.08, .52), d.b); d.arms.append(a); tube([(0, 0, 0), (q * .09, -.02, -.02), (q * .17, -.03, -.01)], .070, m, a, [1, 1, .85]); ball(.062, (q * .175, -.03, -.01), m, a, seg=20)
    def pt(d, u, v, t, st=1.0, sw=0):
        a = 2 * pi * u; k = 1 - v; z = .0 + 1.02 * v; r = .36 * (math.sqrt(max(0, 1 - ((v - .62) / .38) ** 2)) if v > .62 else 1 + .10 * (.62 - v) / .62)
        w = max(0, 1 - v / .55) ** 1.4; r *= 1 + .13 * w * math.sin(a * 6 + t * 5); z += .07 * w * math.sin(a * 6 + t * 5 + 1.2) ; return (r * math.cos(a) + sw * w * .22 * math.sin(t * 4 + 1), r * math.sin(a) * .95, (z - .5) * st + .5)
    def pose(d, t, x, y, z, yaw=0, roll=0, st=1.0, pitch=0, mouth=.35, up=(0, 0), look=(0, 0), brow=0, blinks=(), wide=1.0, sq=0, sw=1.0):
        """up: arm angles, 0 straight out, 1.3 overhead, -1 down."""
        me = d.skin.data; c = [q for j in range(d.M) for i in range(d.N) for q in d.pt(i / (d.N - 1), j / (d.M - 1), t, st, sw)]; me.vertices.foreach_set('co', c); me.update(); d.root.location = (x, y, z); d.root.rotation_euler = (pitch, roll, yaw); d.face.location = (look[0] * .07, 0, (.74 - .5) * st + .5 + look[1] * .05); d.face.rotation_euler = (-look[1] * .25, 0, look[0] * .5)
        k = max([bl(t - b, .09) for b in blinks] + [sq]); [setattr(e, 'scale', (wide, 1, wide * (1 - .88 * k))) for e in d.eyes]; d.mouth.scale = (1.0 + .25 * (mouth < .3), 1, max(.10, mouth * 1.5)); [(setattr(o, 'location', (0, 0, .03 * max(0, brow))), setattr(o, 'rotation_euler', (0, -q * .0, 0))) for o, q in zip(d.brows, (1, -1))]
        for a, q, r in zip(d.arms, (1, -1), up): a.rotation_euler = (0, -q * r, 0); a.location.z = (.52 - .5) * st + .5
        return d
def kid(face='wow'): p = person(skin='#d9a078', hair='#2e1c12', shirt='#5fb0e8', pants='#5fb0e8', shoes='#f5e6c8', style='messy', face=face, scale=.66, head=1.5); lids(p); b = p['body']; w = mat('wht', '#ffffff', .7); [ball((.018, .008, .018), (0, .128 - .006 * i, .42 - .11 * i), w, b, seg=12) for i in range(4)]; return p
def watch(): g = empty(); cyl(.085, .035, (0, 0, 0), mat('gold', '#f0b429', .25, .9), parent=g, rot=(pi / 2, 0, 0)); cyl(.070, .006, (0, -.019, 0), mat('wht', '#ffffff', .5), parent=g, rot=(pi / 2, 0, 0)); cyl(.018, .035, (0, 0, .100), mat('gold', '#f0b429', .25, .9), parent=g); h = empty((0, -.025, 0), g); box((.008, .004, .055), (0, 0, .024), mat('redt', '#e0322a', .5), parent=h); return g, h
def sheep(s=1.0):
    w = mat('wool', '#fbf6ea', .95, sheen=.6, bump=1.5, bump_scale=20); k = mat('shf', '#3a3238', .7, sheen=.3); g = empty(); g.scale = (s,) * 3; R = RR(4); o = blob([((R.uniform(-.25, .25), R.uniform(-.14, .14), .46 + R.uniform(-.10, .14)), (R.uniform(.13, .19),) * 3) for _ in range(34)], .025, 3, 'wool'); o.data.materials.append(w); o.parent = g; [tube([(x, y, .36), (x, y, .03)], .034, k, g) for x in (-.17, .17) for y in (-.10, .10)]
    h = empty((-.34, -.10, .60), g); ball((.105, .125, .145), (0, -.06, 0), k, h, (.35, 0, 0)); ball((.12, .10, .08), (0, .0, .125), w, h); [ball((.075, .022, .035), (q * .14, -.01, .05), k, h, (0, q * .35, 0), 16) for q in (1, -1)]; E = []
    for q in (1, -1): e = empty((q * .050, -.165, .045), h); ball((.030, .018, .036), (0, 0, 0), mat('eyew', '#ffffff', .15, coat=1), e, seg=18); ball((.016, .010, .020), (0, -.013, 0), mat('pupil', '#15121a', .1, coat=1), e, seg=14); E.append(e)
    j = ball((.045, .03, .018), (0, -.150, -.085), mat('shm', '#7a5a64', .7), h, seg=14); gr = [tube([(.02, -.16, -.085), (.09, -.19, -.09), (.14, -.19, -.05)], .007, mat('grs', '#5fa03a', .8), h)]; return dict(root=g, head=h, eyes=E, jaw=j, grass=gr)
# ---------- places ----------
def night(x=.9): sky('#1c2a6a', '#4a5cb0', '#a88ac8', .75); sun((.7, -.4, .5), 1.6, '#b8c8ff', .03); bpy.context.scene.view_settings.exposure = x
def room(floor=True, x=.85):
    """A kid's bedroom at bedtime: one warm lamp, one blue window."""
    sky('#26305a', '#3a4478', '#2a2f58', .55); bpy.context.scene.view_settings.exposure = x; w = mat('wal', '#8fa8dc', .9, bump=.15, bump_scale=20); box((7, .2, 4.4), (0, 5.0, 2.2), w); box((.2, 7, 4.4), (-2.6, 2, 2.2), w); R = RR(6); st = mat('wst', '#ffe08a', .8, emit=.25); [ball((.045, .008, .045), (R.uniform(-2.4, 2.6), 4.895, R.uniform(1.2, 4.0)), st, seg=10) for _ in range(34)]; fl = mat('wfl', '#b07a4a', .55, bump=.25, bump_scale=6, vary=.12, coat=.2); floor and [box((.29, 8, .08), (-2.6 + .30 * i, 1.6, -.04), fl, bevel=.008) for i in range(19)]
    box((1.3, .10, 1.3), (1.15, 4.87, 2.35), mat('trim', '#fffaf0', .5), bevel=.02); box((1.12, .06, 1.12), (1.15, 4.83, 2.35), mat('nwi', '#2f4aa0', .4, emit=.6)); ball((.20, .02, .20), (1.35, 4.79, 2.6), mat('moon', '#fff6d0', .5, emit=2.5), seg=24); [box(s, (1.15, 4.79, 2.35), mat('trim', '#fffaf0', .5)) for s in ((.05, .05, 1.12), (1.12, .05, .05))]
    rg = cyl(1.0, .02, (.1, 2.9, .012), mat('rug', '#e8785a', .95, sheen=.6, bump=.8, bump_scale=40)); cyl(.72, .022, (.1, 2.9, .014), mat('rug2', '#ffe2b0', .95, sheen=.6, bump=.8, bump_scale=40)) if floor else None; area((-1.6, .2, 3.4), (.2, 3.2, .7), 1.6, 150, '#ffdcb0'); area((2.6, 1.2, 2.6), (0, 3.4, .8), 1.2, 75, '#a8c0ff'); return rg
def bed(x=-1.15, y=3.9): wd = mat('bwd', '#f0e0c0', .5, coat=.2); box((1.15, 1.9, .26), (x, y, .24), wd, bevel=.04); box((1.15, .10, .85), (x, y + .95, .50), wd, bevel=.04); box((1.05, 1.8, .18), (x, y, .44), mat('mts', '#ffffff', .9), bevel=.08); o = box((1.12, 1.35, .14), (x, y - .25, .53), mat('dvt', '#4fb89a', .95, sheen=.5, bump=.7, bump_scale=10), bevel=.06); ball((.36, .20, .11), (x, y + .62, .60), mat('wht', '#ffffff', .7), seg=24); return o
def drift(n=26, seed=3, col='#fff0c8'): R = RR(seed); m = mat('mote', col, .8, emit=1.2); return [(ball(.009, (0, 0, -9), m, seg=6), R.uniform(-1.3, 1.3), R.uniform(1.5, 4), R.random()) for _ in range(n)]
def strata(top=True):
    """A slice straight down: house floor, basement, soil with secrets, then rock that gets hotter. Front face at y = 3.9."""
    sky('#3a2a22', '#6a4430', '#2a1810', .6); bpy.context.scene.view_settings.exposure = .95; L = [(-3.1, -5.2, '#8a5f3c'), (-5.2, -8.2, '#a8794c'), (-8.2, -12.5, '#8a7a74'), (-12.5, -17, '#7a5a5a'), (-17, -23, '#8a4438'), (-23, -31, '#b04a2a'), (-31, -42, '#e0662a')]
    for i, (a, b, c) in enumerate(L):
        m = mat('str%d' % i, c, .95, vary=.25, bump=1.6, bump_scale=2.2, emit=.0 if i < 4 else .12 * (i - 3)); nz = lambda x, k: .18 * noise.noise(Vector((x * .9, k * 3.3, 1))); grid(lambda u, v, a=a, b=b, i=i: ((u - .5) * 9, 4.0 + .12 * noise.noise(Vector((u * 9, v * 6, i))), lerp(b + nz(u * 9, i + 1), a + nz(u * 9, i), v)), 40, 12, m)
    R = RR(12); st = [mat('pbl%d' % i, c, .9, bump=.8) for i, c in enumerate(('#c8b898', '#98887a', '#d8a878'))]; [ball((R.uniform(.06, .20), .09, R.uniform(.05, .15)), (R.uniform(-2.4, 2.4), 3.94, R.uniform(-17, -3.5)), st[i % 3], seg=14) for i in range(90)]; gm = [mat('gem%d' % i, c, .1, coat=1, emit=.5) for i, c in enumerate(('#5fe0e8', '#c86af0', '#ffd23f'))]; [setattr(ball((.05, .05, .11), (R.uniform(-1.9, 1.9), 3.9, R.uniform(-24, -9)), gm[i % 3], seg=6), 'rotation_euler', (R.uniform(-.5, .5), R.uniform(-.9, .9), 0)) for i in range(34)]
    bn = mat('bon', '#fff6e0', .7)
    for x, z, r in ((-.95, -4.35, .3), (1.05, -6.6, -.5)): g = empty((x, 3.9, z)); g.rotation_euler.y = r; tube([(-.22, 0, 0), (.22, 0, 0)], .035, bn, g); [ball(.05, (q * .24, 0, k * .035), bn, g, seg=12) for q in (1, -1) for k in (1, -1)]
    [_torus(.20 - .05 * i, .026, (1.15, 3.9, -4.3), mat('fsl', '#e8d8b0', .8), None, (pi / 2, 0, 0)) for i in range(4)]
    for q in (-1, 1): area((q * 1.5, 1.2, -4), (0, 4, -7), 3, 0)
    return None
def follow(): l = area((0, .6, 1), (0, 4, 0), 2.2, 190, '#fff0d8'); return lambda z: setattr(l, 'location', (-.6, .3, z + 1.6))
def streaks(n=30, seed=5): R = RR(seed); m = mat('spd', '#ffffff', .5, emit=.9); return [(tube([(0, 0, -.55), (0, 0, .55)], .010, m), R.choice((1, -1)) * R.uniform(.45, 1.7), R.uniform(2.4, 3.7), R.random()) for _ in range(n)]
def whoosh(S, t, z, v=2.0, k=1.0): [(setattr(o, 'location', (x, y, z - 2.6 + 5.4 * ((q + t * v) % 1))), setattr(o, 'scale', (k, k, k * 1.2))) for o, x, y, q in S]
def cutearth(r=1.0):
    """Earth turned so that Spain is on top and New Zealand at the bottom, with a slice out of the front."""
    import bmesh
    g = empty(); e = earth(r); e.parent = g; e.rotation_mode = 'QUATERNION'; up = geo(40.5, -4).rotation_difference(Vector((0, 0, 1))); from mathutils import Quaternion; e.rotation_quaternion = Quaternion((0, 0, 1), .9) @ up; bpy.context.view_layer.update(); o = next(o for o in e.children_recursive if o.type == 'MESH'); M = o.matrix_world.copy(); b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.delete(b, geom=[f for f in b.faces if (lambda c: abs(c.x) < -c.y * .95)(M @ f.calc_center_median())], context='FACES'); b.to_mesh(o.data); b.free()
    for k, (r0, c, em) in enumerate(((.995, '#8a4a2f', .0), (.975, '#e0562a', .45), (.78, '#f07a2a', .7), (.56, '#ffb02f', 1.3))):
        m = mat('cut%d' % k, c, .8, emit=em, bump=.5, bump_scale=5, vary=.2)
        for s in (1, -1): d = Vector((s * .70, -.714, 0)); nrm = Vector((-s * .714, -.70, 0)) * (.0015 * k); me = bpy.data.meshes.new('hd'); v = [tuple(nrm)] + [tuple(nrm + d * r * r0 * math.cos(a) + Vector((0, 0, r * r0 * math.sin(a)))) for a in (-pi / 2 + pi * i / 64 for i in range(65))]; me.from_pydata(v, [], [(0, i + 1, i + 2) for i in range(64)]); me.materials.append(m); h = bpy.data.objects.new('hd', me); bpy.context.collection.objects.link(h); h.parent = g
    ball((r * .24,) * 3, (0, 0, 0), mat('coreh', '#ffe070', .4, emit=1.2), g, seg=48)
    for s, z, c, n in (('SPAIN', 1.0, '#e0322a', .62), ('NEW ZEALAND', -1.0, '#2f7fd0', 1.02)): sg = empty((.42 if z > 0 else .52, -.25, z * 1.10), g); box((n * .95, .02, .17), (0, 0, 0), mat('sgn', '#fff6e0', .8), parent=sg, bevel=.02); text(s, .115, (0, -.014, 0), mat('t' + c, c, .6), parent=sg, depth=.002)
    return g
def space(): stars(240); sun((.95, .1, -.5), 4.0, '#fff4e2', .01); area((-3, -4, 2), (0, 0, 0), 3, 130, '#c4dcff'); bpy.context.scene.view_settings.exposure = .75
def coreroom():
    """Inside the middle of everything."""
    sky('#ffb04a', '#ffd27a', '#ff9a3a', 1.0); bpy.context.scene.view_settings.exposure = .55; R = RR(4); m = mat('lava', '#ff9a2a', .7, emit=.62, bump=1.5, bump_scale=.9); nt = m.node_tree; pb = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); tc = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .55; nz.inputs['Detail'].default_value = 4; nz.inputs['Distortion'].default_value = 2.2; rp = nt.nodes.new('ShaderNodeValToRGB'); E = rp.color_ramp.elements; E[0].position, E[0].color = .34, rgb('#e8501a'); E[1].position, E[1].color = .66, rgb('#ffe27a'); e = E.new(.50); e.color = rgb('#ff9426'); nt.links.new(tc.outputs['Object'], nz.inputs['Vector']); nt.links.new(nz.outputs[0], rp.inputs[0]); [nt.links.new(rp.outputs[0], pb.inputs[k]) for k in ('Base Color', 'Emission Color')]
    grid(lambda u, v: (-9 + 18 * u, 8.5 + .9 * noise.noise(Vector((u * 7, v * 9, 3))) - 5 * (2 * u - 1) ** 4, -8 + 20 * v), 50, 60, m); area((-.6, -1.2, 3.0), (0, 3, .8), 1.8, 230, '#fff8ec'); m = mat('spk', '#fff2b0', .5, emit=5); return [(ball(R.uniform(.012, .03), (0, 0, -9), m, seg=8), R.uniform(-1.8, 1.8), R.uniform(1.6, 6), R.random()) for _ in range(50)]
def embers(E, t): [setattr(o, 'location', (x + .12 * math.sin(t * 2 + q * 20), y, -1.4 + 4.6 * ((q + t * .28) % 1))) for o, x, y, q in E]
def drip(n=9, seed=1): R = RR(seed); m = mat('swt', '#8fd8ff', .05, coat=1, emit=.3); return [(ball((.018, .018, .028), (0, 0, -9), m, seg=12), R.random(), R.uniform(-.26, .26)) for _ in range(n)]
def sweat(D, d, t, f=1.0):
    for o, q, x in D: u = (q + t * f) % 1; z = .98 - .55 * u ** 1.4; o.location = d.root.matrix_world @ Vector((x * (1.1 + .2 * u), -math.sqrt(max(.01, .38 ** 2 - (x * 1.1) ** 2)) * min(1, .45 + u * 1.4), z)); o.scale = (min(1, u * 5),) * 3
# ---------- shots ----------
def s_core():
    """He would like to speak to a manager."""
    E = coreroom(); d = Doug(1.15); D = drip(); cam = Cam(33)
    def f(t, T): embers(E, t); d.pose(t, 0, 3.0, .35 + .07 * math.sin(t * 3), .12 * math.sin(t * 1.7), .06 * math.sin(t * 2.3), 1, 0, .25 + .2 * (t > 1.6), (-.3 + .2 * math.sin(t * 5), -.3 - .2 * math.sin(t * 5)), (.5 * math.sin(t * 2.2), .2 * math.sin(t * 1.5)), .6, (.5, 1.5, 2.3), 1.05); bpy.context.view_layer.update(); sweat(D, d, t); cam.put(lerp((.3, -.6, 1.2), (.0, .2, 1.05), ease(t / T)), (0, 3, .92), None, .010, t)
    return f
def s_cut():
    """You are here."""
    space(); g = cutearth(); d = Doug(.36); a = empty((0, -.45, .0)); r = mat('arr', '#ffffff', .5, emit=.8); cam = Cam(33)
    def f(t, T): d.pose(t, 0, -.42, -.19 + .012 * math.sin(t * 5), 0, 0, 1, 0, .3, (1.1 + .2 * math.sin(t * 11), .0), (0, 0), .5, (.9,)); g.rotation_euler = (0, 0, .07 * math.sin(t * 1.2)); cam.put(lerp((.05, -1.5, .1), (.0, -4.6, .10), ease(t / (T * .8))), (0, 0, .0), None, .003, t)
    return f
def s_floor():
    """Half a ghost is better than none."""
    rg = room(); bed(); d = Doug(1.05); M = drift(); cam = Cam(33)
    def f(t, T): k = ease((t - .15) / .5); z = .06 - .52 * k + .025 * math.sin(t * 5); d.pose(t, .1, 2.8, z, 0, .05 * math.sin(t * 4), 1, 0, .15 if t < .7 else .5, (.5 * k + .5 * math.sin(t * 12) * k, .5 * k - .5 * math.sin(t * 12) * k), (0, -.9 * k if t < 1.35 else .0), .9 * k, (1.3,), 1 + .15 * k); [setattr(o, 'location', (x, y, .1 + 2.5 * ((q + t * .1) % 1))) for o, x, y, q in M]; cam.put(lerp((.35, -.5, 1.5), (.1, .0, 1.3), ease(t / T)), (.08, 2.9, lerp(.75, .55, k)), None, .007, t)
    return f
def s_doug():
    rg = room(); bed(); d = Doug(1.1); cam = Cam(34); sg = empty((.1, 2.35, .32)); box((.66, .03, .22), (0, 0, 0), mat('sgn', '#fff6e0', .8), parent=sg, bevel=.02); text('DOUG', .15, (0, -.02, 0), mat('ink', '#1d2440', .8), parent=sg, depth=.003)
    def f(t, T): d.pose(t, .1, 2.9, .22 + .05 * math.sin(t * 4), .1, .07 * math.sin(t * 3), 1, 0, .55, (-.35, .9 + .4 * math.sin(t * 13)), (0, 0), .2, (.7,)); sg.scale = (max(.001, ease((t - .15) / .2) * (1 + .15 * bl(t - .38, .12))),) * 3; cam.put(lerp((.25, -.2, 1.15), (.1, .15, 1.05), ease(t / T)), (.1, 3, .80), None, .006, t)
    return f
def s_house():
    """One careful owner. Since 1704."""
    night(1.0); gz = mat('ngr', '#7a9a5a', .95, vary=.3, bump=.8, bump_scale=5); surface(lambda x, y: .12 * noise.noise(Vector((x * .3, y * .3, 2))) + .04 * max(0, y - 8), [-20 + i for i in range(41)], [-5 + j for j in range(50)], gz); wh, tl, dr = mat('whw', '#fff8ea', .9, bump=.6, bump_scale=5), mat('til', '#d8683f', .8, bump=.6, bump_scale=14), mat('bdr', '#2f78c8', .6); x0 = .1
    box((2.9, 2.6, 2.1), (x0, 6.6, 1.05), wh, bevel=.06); box((1.3, 1.9, 1.4), (x0 - 1.9, 6.8, .7), wh, bevel=.06)
    for q in (1, -1): o = box((1.85, 3.0, .12), (x0 + q * .80, 6.6, 2.46), tl, (0, q * .48, 0), None, .02)
    me = bpy.data.meshes.new('gab'); me.from_pydata([(x0 - 1.45, 5.31, 2.08), (x0 + 1.45, 5.31, 2.08), (x0, 5.31, 2.84)], [], [(0, 1, 2)]); me.materials.append(wh); o = bpy.data.objects.new('gab', me); bpy.context.collection.objects.link(o); box((1.5, 2.1, .12), (x0 - 1.9, 6.8, 1.46), tl, (0, -.12, 0), None, .02); box((.62, .08, 1.15), (x0 - .55, 5.28, .60), dr, bevel=.02); ball(.03, (x0 - .35, 5.21, .6), mat('gold', '#f0b429', .25, .9), seg=12)
    for x, z, w in ((x0 + .55, 1.15, .56), (x0, 2.25, .32), (x0 - 1.9, .85, .45)): box((w, .06, w), (x, 5.27 if x > -1 else 5.83, z), mat('wly', '#ffd27a', .5, emit=2.2)); [box(s, (x, 5.23 if x > -1 else 5.79, z), mat('trim', '#fffaf0', .5)) for s in ((.035, .04, w), (w, .04, .035))]; [box((.14, .05, w * 1.05), (x + q * (w / 2 + .09), 5.25 if x > -1 else 5.81, z), dr, bevel=.01) for q in (1, -1)]
    [(cyl(.10, .16, (x, 5.05, .10), tl, .08), [ball(.055, (x + .07 * math.cos(a), 5.05 + .07 * math.sin(a), .26), mat('ger', '#ff4a6a', .8), seg=10) for a in (0, 1.3, 2.6, 3.9, 5.2)]) for x in (x0 - 1.05, x0 + .15, x0 + 1.1)]; ck = mat('cyp', '#3f6a4a', .95, bump=1.2, bump_scale=8); [ball((.34, .34, 1.5), (x, y, 1.5), ck, seg=20) for x, y in ((2.35, 7.2), (2.95, 8.6), (-3.3, 8.2))]; ball(1.5, (-5.5, 40, 17), mat('moon', '#fff6d0', .5, emit=2.5)); stars_ = RR(3); [ball(.06, (stars_.uniform(-18, 18), 44, stars_.uniform(8, 34)), mat('str_', '#ffffff', .5, emit=3), seg=6) for _ in range(70)]; pt((x0 - .2, 4.5, 1.6), 26, '#ffcf8a', .2); d = Doug(.62); cam = Cam(32)
    def f(t, T): u = t / T; a = -2.2 + 3.4 * u; d.pose(t, x0 + 1.35 * math.sin(a), 5.0 - .55 * math.cos(a), 2.35 + .35 * math.sin(t * 2.6) + .4 * u, .4 * math.cos(a), -.25 * math.cos(a), 1.1, 0, .6, (.6, .6), (.4, 0), .2, (.9,)); cam.put(lerp((.5, -2.6, 1.3), (.0, -1.5, 1.55), ease(u)), lerp((-.1, 6, 1.9), (0, 6, 1.75), ease(u)), None, .007, t)
    return f
def s_wall():
    """Walls: optional."""
    room(); box((.14, 1.6, 3.2), (-.05, 3.4, 1.6), mat('wal2', '#f0b06a', .9, bump=.2, bump_scale=20), bevel=.01); box((.20, 1.64, .14), (-.05, 3.4, .07), mat('trim', '#fffaf0', .5)); d = Doug(.95); pc = empty((-.05, 2.58, 1.9)); rp = [_torus(.1, .012, (.035, 3.2, .85), mat('rip', '#dff0ff', .5, emit=1.5), None, (0, pi / 2, 0)) for _ in range(3)]; cam = Cam(32)
    def f(t, T):
        k = ease((t - .25) / 1.35); x = lerp(-.95, .80, k); q = ease((t - 1.75) / .25); d.pose(t, x, 3.15, .38 + .05 * math.sin(t * 4), .35 * math.sin(pi * k) * (1 - q), .28 * math.sin(pi * k), 1, 0, .3 + .3 * q, (.1 + .9 * q + .15 * q * math.sin(t * 12), -.2 + .2 * (1 - q)), (.7 * (1 - q), 0), .3 * q, (.5, 2.2), 1.0, .0)
        for i, o in enumerate(rp): u = (t - .70 - .16 * i) / .7; o.scale = (max(.001, (1.2 + 3.6 * u) * (0 < u < 1)),) * 2 + (1,); o.hide_render = not 0 < u < 1
        cam.put(lerp((-.1, -1.5, 1.35), (.15, -1.2, 1.25), ease(t / T)), (lerp(-.1, .15, k), 3.2, .98), None, .007, t)
    return f
def s_sink():
    """Oh. Oh no."""
    room(); bed(); d = Doug(1.05); c = kid('wow'); M = drift(); cam = Cam(32); R = [_torus(.1, .012, (.25, 2.9, .035), mat('rip', '#dff0ff', .5, emit=1.5)) for _ in range(3)]
    def f(t, T):
        k = ease((t - .25) / .45) * .45 + ease((t - 1.45) / .5) * .75; z = .30 - 1.25 * k; d.pose(t, .25, 2.9, z, 0, .05 * math.sin(t * 6), 1 + .15 * ease((t - 1.45) / .2), 0, .2 if t < .7 else .7, (1.1 * min(1, k * 2), 1.1 * min(1, k * 2)), (0, -.9 if .5 < t < 1.1 else .15), min(1, k * 2), (1.2,), 1 + .15 * min(1, k * 2))
        for i, o in enumerate(R): u = (t - .5 - .5 * i) / .8; o.scale = (max(.001, 2.8 + 5.5 * u),) * 2 + (1,); o.hide_render = not 0 < u < 1
        stand(c); cam_face(c, -.72, 3.05, .03, .75); arm(c, 0, .7, .1, 1.5); arm(c, 1, .7, .1, 1.5); c['head'].rotation_euler = (-.30 * min(1, k * 1.6), 0, .1); blink_p(c, t, (.9, 2.0)); cam.put(lerp((.3, -.9, 1.55), (.1, -.5, 1.45), ease(t / T)), (.0, 3.0, .62), None, .008, t)
    return f
def falling(d, t, x, z, st=1.22, **k): d.pose(t * 1.6, x, 3.0, z, 0, .12 * math.sin(t * 5), st, 0, k.get('mouth', .75), (1.15 + .25 * math.sin(t * 21), 1.15 - .25 * math.sin(t * 21)), k.get('look', (.3 * math.sin(t * 3), -.3)), .9, k.get('blinks', ()), 1.15)
def s_base():
    """Evening, Señora."""
    strata(); L = follow(); wl = mat('bsw', '#b8b0a8', .9, bump=.8, bump_scale=7); box((9, .2, 3.0), (0, 4.1, -1.55), wl); box((9, 1.6, .16), (0, 3.9, -3.08), mat('bsf', '#8a8078', .9, bump=.5)); box((9, 1.6, .18), (0, 3.9, .0), mat('wfl', '#b07a4a', .55, bump=.25, bump_scale=6)); box((9, .2, 2.5), (0, 4.1, 1.3), mat('wal', '#8fa8dc', .9)); wd = mat('shl', '#8a5f3a', .8); [box((1.5, .35, .05), (1.25, 3.82, z), wd) for z in (-2.1, -1.5)]; CO = ('#e0453a', '#5fa83f', '#f0b429', '#7a4ab0'); [cyl(.085, .24, (.70 + .22 * i, 3.80, z + .15), mat('jar%d' % (i % 4), CO[i % 4], .15, coat=1)) for z in (-2.1, -1.5) for i in range(6)]; box((.75, .55, .85), (-1.3, 3.75, -2.55), mat('wsh', '#f4f6f8', .3, coat=.5), bevel=.04); _torus(.22, .035, (-1.3, 3.46, -2.5), mat('wsr', '#8a949c', .3, .7), None, (pi / 2, 0, 0)); cyl(.20, .02, (-1.3, 3.47, -2.5), mat('wsd', '#3f7fb0', .1, coat=1), rot=(pi / 2, 0, 0)); bb = ball(.07, (-.65, 3.5, -.55), mat('blb', '#fff0b0', .5, emit=8), seg=16); tube([(-.65, 3.5, -.1), (-.65, 3.5, -.5)], .008, wd); pt((-.65, 3.2, -.7), 55, '#ffdc98', .1); d = Doug(.95); S = streaks(14); cam = Cam(31)
    def f(t, T): z = lerp(.55, -5.6, (t / T) ** 1.5); falling(d, t, .0, z, 1.1, blinks=(.6,)); whoosh(S, t, z, 1.2, ease(t / T)); L(z); cam.put((.1, -1.3, z + .75), (0, 3.4, z + .45), None, .012, t)
    return f
def s_drill():
    """The deepest hole we ever drilled. He's still going."""
    strata(); L = follow(); st = mat('pip', '#c8d0d8', .25, .8); cyl(.085, 12.2, (.78, 3.55, -7.0), st); [cyl(.11, .09, (.78, 3.55, -2.0 - 1.1 * i), mat('pir', '#e8b83a', .4, .4)) for i in range(11)]; bt = cyl(.14, .30, (.78, 3.55, -13.2), mat('bit', '#8a929a', .3, .9), .05, rot=(pi, 0, 0)); [ball(.045, (.78 + .10 * math.cos(a), 3.55 + .10 * math.sin(a), -13.16), mat('dmd', '#e8c27a', .2, .8), seg=10) for a in range(0, 6)]; sg = empty((.56, 3.30, -12.35)); box((1.15, .04, .52), (0, 0, 0), mat('sgn', '#fff6e0', .8), parent=sg, bevel=.02); text('DEEPEST HOLE', .125, (0, -.03, .11), mat('ink', '#1d2440', .8), parent=sg, depth=.003); text('7.5 MILES', .165, (0, -.03, -.10), mat('redt', '#d8322a', .6), parent=sg, depth=.003); d = Doug(.95); S = streaks(20); cam = Cam(31)
    def f(t, T): u = t / T; z = lerp(-6.5, -11.6, ease(u / .5)) if u < .5 else (-11.6 - .25 * (u - .5) / .28 if u < .78 else lerp(-11.85, -18.5, ((u - .78) / .22) ** 1.7)); h = ease((u - .40) / .08) * (1 - ease((u - .76) / .05)); falling(d, t, -.42, z, 1.18 - .15 * h, mouth=.75 - .35 * h, look=(.9 * h, -.3 + .1 * h), blinks=(2.1,)); whoosh(S, t, z, 1.6, 1 - h); L(z); cam.put((.1, -1.4, z + .65), (.05, 3.4, z + .42), None, .012, t)
    return f
def s_fast():
    strata(); L = follow(); d = Doug(1.0); S = streaks(44); cam = Cam(31)
    def f(t, T): z = lerp(-15, -38, (t / T) ** 1.25); falling(d, t, .06 * math.sin(t * 30), z, 1.35, mouth=.95, look=(0, -.5)); whoosh(S, t, z, 3.4, 1.3); L(z); cam.put((.05, -1.0, z + .6), (0, 3.4, z + .5), None, .035, t)
    return f
def s_hot():
    """Ten thousand degrees. It's a dry heat."""
    E = coreroom(); d = Doug(1.1); D = drip(16, 2); tm = empty((.62, 2.7, .95)); gl = mat('tgl', '#f4f8ff', .2, coat=1); box((.20, .04, 1.0), (0, .03, 0), mat('sgn', '#fff6e0', .8), parent=tm, bevel=.08); cyl(.030, .74, (0, -.01, .06), gl, parent=tm); ball(.065, (0, -.015, -.36), mat('mer', '#ff2f2a', .2, emit=.6, coat=1), tm); me_ = cyl(.024, 1.0, (0, -.025, 0), mat('mer', '#ff2f2a', .2, emit=.6, coat=1), parent=tm); [box((.05, .01, .010), (.07, .005, -.2 + .1 * i), mat('ink', '#1d2440', .8), parent=tm) for i in range(7)]; cam = Cam(33)
    def f(t, T): embers(E, t); z = lerp(2.6, .30, ease(t / .55)) + .05 * math.sin(t * 4) * (t > .5); d.pose(t, -.28, 3.0, z, 0, .05 * math.sin(t * 3), 1.3 - .3 * ease((t - .3) / .25), 0, .45, (-.5 - .1 * math.sin(t * 5), -.5), (.5 * ease((t - 1.2) / .3), .1), .7, (.9, 2.1), 1.05); bpy.context.view_layer.update(); sweat(D, d, t, 1.2); k = ease((t - .6) / 1.4); me_.scale = (1, 1, .05 + .72 * k); me_.location.z = -.33 + (.05 + .72 * k) / 2; tm.rotation_euler.y = .06 * math.sin(t * 40) * ease((t - 1.9) / .2); cam.put(lerp((.25, -.9, 1.2), (.05, -.3, 1.05), ease(t / T)), (.06, 3, .90), None, .008, t)
    return f
def s_rude():
    """One star."""
    E = coreroom(); d = Doug(1.15); D = drip(10, 4); fn = empty(); bl_ = mat('fnb', '#4fb8e8', .6); [grid(lambda u, v, i=i: ((.05 + .24 * v) * math.sin(-1.0 + (i + u) * 2.0 / 9), -.004 * (i % 2) + .012 * abs(u - .5), (.05 + .24 * v) * math.cos(-1.0 + (i + u) * 2.0 / 9)), 3, 3, mat('fnb%d' % (i % 2), ('#4fb8e8', '#ffffff')[i % 2], .7), fn) for i in range(9)]; cam = Cam(34)
    def f(t, T): embers(E, t); w = math.sin(t * 15); d.pose(t, 0, 3.0, .30 + .03 * math.sin(t * 3), .18 * ease((t - .5) / .3), -.08, 1, 0, .12, (-.25, .55 + .12 * w), (.5 * ease((t - .5) / .25), .2), 0, (.35,), 1, .45); bpy.context.view_layer.update(); sweat(D, d, t, 1.0); fn.location = d.arms[1].matrix_world @ Vector((-.20, -.09, .03)); fn.rotation_euler = (0, .35 + .5 * w, 0); cam.put(lerp((.2, -.3, 1.15), (.0, .25, 1.10), ease(t / T)), (-.03, 3, .95), None, .006, t)
    return f
def s_across():
    """The scenic route."""
    space(); g = cutearth(); d = Doug(.32); TR = [ball(.011, (0, 0, -9), mat('trl', '#dff0ff', .5, emit=1.6), seg=8) for _ in range(40)]; cam = Cam(33)
    def f(t, T): u = ease(t / T) ; z = lerp(.0, -1.22, u ** 1.1); y = lerp(-.34, -.30, u); d.pose(t * 1.5, 0, y, z - .05, 0, .1 * math.sin(t * 6), 1.25, 0, .7, (1.1, 1.1), (0, -.4), .8, (.8,), 1.1); [setattr(o, 'location', (.02 * math.sin(i), -.30, 1.0 - 2.25 * i / 40)) or setattr(o, 'hide_render', 1.0 - 2.25 * i / 40 < z + .16) for i, o in enumerate(TR)]; g.rotation_euler.z = .05 * math.sin(t); cam.put(lerp((.2, -3.6, .15), (.0, -4.4, -.10), ease(t / T)), lerp((0, 0, .0), (0, 0, -.12), ease(t / T)), None, .003, t)
    return f
def field():
    """New Zealand, all of it."""
    sky('#2f86e0', '#9fd8f8', '#eef8e8', .95); sun((.85, .2, -.6), 4.5, '#fff2d0', .02); bpy.context.scene.view_settings.exposure = .8; gz = mat('nzg', '#7fc24a', .95, vary=.3, bump=.8, bump_scale=5); h = lambda x, y: (.9 * noise.noise(Vector((x * .11, y * .11, 7))) + .4) * min(1, max(0, y - 5) * .15) * 2.2; surface(h, [-24 + .8 * i for i in range(61)], [-5 + .8 * j for j in range(66)], gz); peaks(62, 5, 7, 1.1); puffy((((-16, 70, 30), 6), ((15, 78, 36), 7), ((1, 90, 27), 5))); R = RR(8); C = ('#ffffff', '#ffd23f', '#ff8ab0'); [(tube([(x, y, 0), (x, y, .13)], .006, mat('stm', '#4f8a3a', .9)), ball((.030, .030, .020), (x, y, .14), mat('wf' + C[i % 3], C[i % 3], .8), seg=10)) for i, (x, y) in enumerate((R.uniform(-3, 3), R.uniform(1.4, 7)) for _ in range(44))]; w = mat('fnc', '#a07a50', .9); [box((.08, .08, .75), (x, 7.2, .5), w) for x in (-4, -2.7, -1.4, -.1, 1.2, 2.5, 3.8)]; [tube([(-5, 7.15, z), (5, 7.15, z)], .018, w) for z in (.45, .75)]
def s_pop():
    """Ta-da."""
    field(); sh = sheep(1.15); d = Doug(1.05); sg = empty((1.05, 5.3, 0)); cyl(.035, 1.2, (0, 0, .6), mat('fnc', '#a07a50', .9), parent=sg); box((1.35, .05, .56), (0, -.03, 1.25), mat('sgn', '#fff6e0', .8), parent=sg, bevel=.02); text('NEW', .18, (0, -.065, 1.37), mat('ink', '#1d2440', .8), parent=sg, depth=.003); text('ZEALAND', .18, (0, -.065, 1.15), mat('ink', '#1d2440', .8), parent=sg, depth=.003); R = [_torus(.1, .014, (-.35, 3.0, .04), mat('rip', '#dff0ff', .5, emit=1.5)) for _ in range(2)]; cam = Cam(31)
    def f(t, T):
        h = ease((t - .45) / .55); z = lerp(-1.5, 1.35, h) + .05 * math.sin(t * 5) - .75 * ease((t - 1.3) / .7); d.pose(t, -.35, 3.0, z, .0, .12 * math.sin(t * 5), 1.35 - .35 * ease((t - .7) / .3), 0, .6, (1.2 - .5 * ease((t - 1.3) / .5), 1.2 - .5 * ease((t - 1.3) / .5)), (.2, .0), .6, (1.5,), 1.1); sh['root'].location = (.72, 3.3, .0 + .14 * bl(t - .75, .15)); sh['root'].rotation_euler.z = .25; sh['head'].rotation_euler = (.5 * (1 - ease((t - .6) / .15)) - .1, 0, -.3 - .5 * ease((t - .6) / .2)); [setattr(e, 'scale', (1 + .45 * ease((t - .7) / .1),) * 3) for e in sh['eyes']]
        for i, o in enumerate(R): u = (t - .55 - .2 * i) / .7; o.scale = (max(.001, 2.5 + 7 * u),) * 2 + (1,); o.hide_render = not 0 < u < 1
        cam.put(lerp((.3, -1.9, 1.2), (.0, -1.3, 1.25), ease(t / T)), lerp((.1, 3.2, .8), (.1, 3.2, 1.05), ease(t / T)), None, .009 + .02 * bl(t - .6, .2), t)
    return f
def s_sheep():
    """Tough crowd."""
    field(); sh = sheep(1.2); d = Doug(.95); cam = Cam(33)
    def f(t, T): k = ease((t - 1.7) / .2); d.pose(t, -.50, 3.05, .30 + .05 * math.sin(t * 4), .35, 0, 1 + .06 * k, 0, .25 + .55 * k, (.2 + .9 * k, .2 + .9 * k), (.35, -.1), .5 * k, (.5, 1.8), 1); sh['root'].location = (.50, 3.05, 0); sh['root'].rotation_euler.z = .30; sh['head'].rotation_euler = (-.05, .06 * math.sin(t * 2), -.25); j = math.sin(t * 9); sh['jaw'].location = (.022 * j, -.150, -.092 + .010 * abs(j)); [setattr(o, 'rotation_euler', (0, .1 * j, .12 * j)) for o in sh['grass']]; [setattr(e, 'scale', (1, 1, .55 * (1 - .8 * bl(t - 1.55, .12)))) for e in sh['eyes']]; cam.put(lerp((.15, -.4, 1.0), (.02, .0, 1.0), ease(t / T)), (.02, 3, .80), None, .006, t)
    return f
def s_back():
    """He forgot about the ground, too."""
    field(); sh = sheep(1.15); d = Doug(1.05); R = [_torus(.1, .014, (-.2, 3.0, .04), mat('rip', '#dff0ff', .5, emit=1.5)) for _ in range(2)]; cam = Cam(32)
    def f(t, T):
        k = ease((t - .55) / .6) ** 1.3; d.pose(t, -.2, 3.0, lerp(.35, -1.6, k) + .03 * math.sin(t * 5), 0, .05 * math.sin(t * 7), 1 + .25 * k, 0, .15 + .5 * ease((t - .5) / .15), (-.3 + 1.6 * ease((t - .5) / .2), -.3 + 1.6 * ease((t - .5) / .2) + .3 * math.sin(t * 15)), (0, -.9 if t < .6 else .2), .8, (.3,), 1.1); sh['root'].location = (.78, 3.2, 0); sh['root'].rotation_euler.z = .25; sh['head'].rotation_euler = (.1 + .25 * k, 0, -.75); [setattr(e, 'scale', (1, 1, .6 * (1 - .8 * bl(t - 1.5, .12)))) for e in sh['eyes']]; sh['jaw'].location.x = .022 * math.sin(t * 9)
        for i, o in enumerate(R): u = (t - .75 - .25 * i) / .7; o.scale = (max(.001, 2.5 + 7 * u),) * 2 + (1,); o.hide_render = not 0 < u < 1
        cam.put(lerp((.25, -1.0, 1.35), (.05, -1.2, 1.35), ease(t / T)), (.15, 3.1, .72), None, .008, t)
    return f
def s_wait():
    """Tap. Tap. Tap."""
    room(); bed(-1.35, 4.0); c = kid('happy'); w, h = watch(); w.scale = (1.5,) * 3; M = drift(); cam = Cam(33)
    def f(t, T): stand(c); cam_face(c, .1, 3.0, .03, .0); arm(c, 0, 1.15, -.25, 1.05); arm(c, 1, .35, .45, 1.5); c['head'].rotation_euler = (lerp(-.30, -.05, ease((t - 1.5) / .25)), 0, lerp(-.12, .1, ease((t - 1.5) / .25))); blink_p(c, t, (.6, 1.4, 2.2)); c['knees'][1].rotation_euler.x = -.25 * max(0, math.sin(t * 13)); c['legs'][1].rotation_euler.x = .2 * max(0, math.sin(t * 13)); w.location = hnd(c, 0) + Vector((.0, -.06, .05)); w.rotation_euler = (-.1, 0, 0); h.rotation_euler.y = int(t * 4) * .35; [setattr(o, 'location', (x, y, .1 + 2.5 * ((q + t * .1) % 1))) for o, x, y, q in M]; cam.put(lerp((.3, -.1, 1.15), (.1, .4, 1.0), ease(t / T)), (.1, 3, .78), None, .006, t)
    return f
def s_up():
    """Right on schedule."""
    room(); bed(-1.45, 4.1); c = kid('happy'); w, h = watch(); w.scale = (1.3,) * 3; d = Doug(1.0); R = [_torus(.1, .012, (.42, 2.95, .035), mat('rip', '#dff0ff', .5, emit=1.5)) for _ in range(3)]; cam = Cam(32)
    def f(t, T):
        k = ease((t - .35) / .4); z = lerp(-1.4, .62, k) - .22 * ease((t - .8) / .4) + .03 * math.sin(t * 5); b = ease((t - 1.15) / .12); d.pose(t, .42, 2.95, z, -.25 * b, 0, 1.3 - .3 * ease((t - .6) / .25) + .08 * b * bl(t - 1.35, .25), 0, .35 + .6 * b, (.6 + .7 * b + .1 * math.sin(t * 20), .6 + .7 * b - .1 * math.sin(t * 20)), (-.35 * b, 0), .5, (.95,), 1.1)
        for i, o in enumerate(R): u = (t - .42 - .2 * i) / .7; o.scale = (max(.001, 2.8 + 6 * u),) * 2 + (1,); o.hide_render = not 0 < u < 1
        stand(c); cam_face(c, -.50, 3.0, .03, .45); arm(c, 0, 1.1, -.2, 1.1); arm(c, 1, .1, .1, .3); w.location = hnd(c, 0) + Vector((0, -.05, .05)); h.rotation_euler.y = 2; c['head'].rotation_euler = (.05, 0, .25 * k); blink_p(c, t, (1.0,)); cam.put(lerp((.25, -1.0, 1.3), (.0, -.6, 1.2), ease(t / T)), (-.02, 3.0, .78), None, .008, t)
    return f
def s_hi():
    """Not even a flinch."""
    room(); bed(-1.45, 4.1); c = kid('happy'); w, h = watch(); w.scale = (1.3,) * 3; d = Doug(1.0); cam = Cam(33)
    def f(t, T): d.pose(t, .42, 2.95, .38 - .10 * ease((t - .8) / .6) + .03 * math.sin(t * 5), -.28, 0, 1, 0, .25, (.1, .1), (-.38, 0), .7, (.5, 1.2), 1.08); stand(c); cam_face(c, -.48, 3.0, .03, .35); arm(c, 0, 1.0, -.2, 1.1); arm(c, 1, 2.3, -.30 - .2 * math.sin(t * 12), .4); w.location = hnd(c, 0) + Vector((0, -.05, .05)); h.rotation_euler.y = 2; c['head'].rotation_euler = (.05, .1 * math.sin(t * 5), .35); blink_p(c, t, (.7,)); cam.put(lerp((.0, -.6, 1.15), (-.1, -.2, 1.1), ease(t / T)), (-.08, 3.0, .76), None, .006, t)
    return f
def s_bye():
    """See you next lap."""
    room(); bed(-1.45, 4.1); c = kid('happy'); w, h = watch(); w.scale = (1.3,) * 3; d = Doug(1.0); R = [_torus(.1, .012, (.42, 2.95, .035), mat('rip', '#dff0ff', .5, emit=1.5)) for _ in range(3)]; cam = Cam(32)
    def f(t, T):
        k = ease((t - .30) / 1.3) ** 1.2; d.pose(t, .42, 2.95, lerp(.28, -1.25, k), -.2, 0, 1 + .1 * k, 0, .45, (1.15 + .3 * math.sin(t * 13), .0), (-.3, .1), .3, (.6,), 1.05)
        for i, o in enumerate(R): u = (t - .4 - .45 * i) / .8; o.scale = (max(.001, 2.8 + 6 * u),) * 2 + (1,); o.hide_render = not 0 < u < 1
        stand(c); cam_face(c, -.50, 3.0, .03, .3); ck = ease((t - 1.55) / .2); arm(c, 0, 1.1, -.2, 1.1 + .2 * ck); arm(c, 1, lerp(2.3, .4, ck), lerp(-.3 - .2 * math.sin(t * 12), .2, ck), .5); w.location = hnd(c, 0) + Vector((0, -.05, .05)); h.rotation_euler.y = 2 * (1 - ck) + .6 * max(0, t - 1.75) * ck * 4; c['head'].rotation_euler = (-.12 - .2 * k * (1 - ck) - .1 * ck, 0, .25 * (1 - ck)); blink_p(c, t, (1.0, 2.0)); cam.put(lerp((.15, -.9, 1.35), (-.1, -.5, 1.25), ease(t / T)), (-.05, 3.0, .68), None, .007, t)
    return f
def s_cta():
    """Wait for it."""
    room(); bed(-1.35, 4.0); c = kid('happy'); w, h = watch(); w.scale = (1.3,) * 3; d = Doug(1.05); R = [_torus(.1, .012, (.35, 2.8, .035), mat('rip', '#dff0ff', .5, emit=1.5)) for _ in range(3)]; cam = Cam(32)
    def f(t, T):
        k = ease((t - 1.45) / .4); wv = math.sin(t * 12); d.pose(t, .35, 2.8, lerp(-1.4, .30, k) + .2 * bl(t - 1.85, .2) + .04 * math.sin(t * 5) * k, 0, .07 * math.sin(t * 5), 1.25 - .25 * ease((t - 1.75) / .2), 0, .65, (1.0 + .3 * wv, .5 - .3 * wv), (0, 0), .4, (2.3,), 1.05)
        for i, o in enumerate(R): u = (t - 1.5 - .2 * i) / .7; o.scale = (max(.001, 2.8 + 6 * u),) * 2 + (1,); o.hide_render = not 0 < u < 1
        stand(c); cam_face(c, -.55, 3.0, .03 + .05 * abs(math.sin(t * 8)) * k, .15); pnt = 1 - k; arm(c, 1, lerp(1.1, 2.6, k), lerp(-.1, -.4, k), lerp(.2, .3, k)); arm(c, 0, lerp(.9, 2.5, k), lerp(-.1, -.4, k), lerp(1.2, .3, k)); w.location = hnd(c, 0) + Vector((0, -.05, .05)); h.rotation_euler.y = t * 3; c['head'].rotation_euler = (-.2 * pnt, 0, .25 * pnt); blink_p(c, t, (.7, 2.0)); cam.put(lerp((.25, -.9, 1.3), (.0, -.5, 1.15), ease(t / T)), lerp((-.05, 3, .62), (-.05, 3, .78), ease((t - 1.3) / .6)), None, .006, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
