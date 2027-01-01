"""Episode: An Alien Tried to Warn a Dinosaur. He Was Late.  Usage: python alien.py SHOT OUT_DIR [first] [last] [step] [--draft]
The alien, Linda the T. rex and the pigeon all face -Y at yaw 0. The alien is about 1.5 units tall, Linda about 4, the pigeon about 1."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
FPS = 24
SHOTS = {'scream': 2.6, 'trex': 2.2, 'far': 2.35, 'light': 3.25, 'look': 1.1, 'city': 1.3, 'sees': 1.4, 'named': 1.5, 'show': 1.8, 'spots': 1.8, 'rock': 3.2, 'radio': 1.3, 'wave': 4.9, 'dish': 3.8, 'lab': 2.0, 'play': 1.7, 'pigeon': 3.7, 'birds': 2.3, 'family': 3.6, 'cta': 4.4}
FAST = {'scream', 'light', 'rock', 'radio', 'wave', 'spots', 'play'}

# ---------- characters ----------
class Alien:
    def __init__(s, size=1.0):
        s.root = empty(name='alien'); s.root.scale = (size,) * 3; sk = mat('askin', '#35c9a5', .45, coat=.25, sss=.35, vary=.10, bump_scale=6); be = mat('abelly', '#c9f7dc', .6, sss=.3); dk = mat('adark', '#1f8f7a', .5, sss=.2)
        b = blob([((0, 0, .34), (.21, .17, .24)), ((0, 0, .55), (.13, .11, .16)), ((.10, -.02, .07), (.085, .12, .07)), ((-.10, -.02, .07), (.085, .12, .07))], .012, 7, 'abody'); b.data.materials.append(sk); b.parent = s.root; ball((.145, .06, .18), (0, -.125, .34), be, s.root)
        s.head = empty((0, 0, .70), s.root, 'ahead'); h = blob([((0, 0, .30), (.37, .30, .29)), ((0, -.05, .13), (.24, .21, .15)), ((.30, .02, .33), (.10, .09, .10)), ((-.30, .02, .33), (.10, .09, .10))], .014, 7, 'ah'); h.data.materials.append(sk); h.parent = s.head; s.ant = []
        gl = mat('aglow', '#ffe14a', .3, emit=5)
        for q in (1, -1): a = empty((q * .15, 0, .54), s.head, 'ant'); tube([(0, 0, 0), (q * .05, -.01, .13), (q * .13, -.03, .24)], .017, dk, a, [1.3, 1, .8]); ball(.045, (q * .135, -.03, .26), gl, a); s.ant.append(a)
        W = mat('aew', '#ffffff', .12, coat=1); K = mat('aek', '#101018', .06, coat=1); SP = mat('asp', '#ffffff', .2, emit=6); s.eyes, s.lids = [], []
        for q in (1, -1):
            e = empty((q * .145, -.235, .33), s.head, 'aeye'); ball((.118, .075, .135), (0, 0, 0), W, e, seg=40); p = empty((0, 0, 0), e); ball((.066, .03, .078), (0, -.062, 0), K, p, seg=32); ball((.020, .010, .024), (.022, -.092, .028), SP, p, seg=12); ball((.010, .006, .012), (-.022, -.092, -.026), SP, p, seg=8); s.eyes.append(p); l = ball((.124, .081, .141), (0, 0, 0), sk, e, seg=32); l.scale.z = .01; l.hide_render = True; s.lids.append(l)
        M = mat('amouth', '#4a1020', .5); T = mat('atongue', '#ff7a8a', .4, sss=.3); s.m = {}; o = empty((0, -.255, .115), s.head); ball((.085, .03, .075), (0, 0, 0), M, o, seg=32); ball((.05, .014, .03), (0, -.021, -.035), T, o, seg=20); s.m['yell'] = [o] + list(o.children); s.yell = o
        s.m['smile'] = [tube([(-.075, -.235, .145), (-.035, -.257, .112), (0, -.262, .102), (.035, -.257, .112), (.075, -.235, .145)], .010, M, s.head, [.6, 1, 1, 1, .6])]; s.m['flat'] = [tube([(-.05, -.252, .115), (0, -.262, .125), (.05, -.252, .115)], .010, M, s.head, [.6, 1, .6])]
        s.arms, s.el = [], []
        for q in (1, -1): a = empty((q * .135, 0, .60), s.root, 'aarm'); tube([(0, 0, 0), (q * .05, 0, -.09), (q * .055, 0, -.18)], .038, sk, a, [1.1, 1, .9]); e = empty((q * .055, 0, -.18), a); tube([(0, 0, .01), (0, 0, -.16)], .034, sk, e, [1, .9]); ball((.045, .05, .05), (0, 0, -.19), sk, e); [ball((.016, .016, .034), (x, -.01, -.235), sk, e, seg=12) for x in (-.028, 0, .028)]; s.arms.append(a); s.el.append(e)
        s.mouth('smile')
    def mouth(s, k, open_=1): [setattr(o, 'hide_render', m != k) for m, v in s.m.items() for o in v]; s.yell.scale = (lerp(.7, 1.15, open_), 1, lerp(.35, 1.5, open_))
    def arm(s, i, up=0, out=.15, bend=.2): q = 1 if i == 0 else -1; s.arms[i].rotation_euler = (-up, -q * out, 0); s.el[i].rotation_euler = (-bend, 0, 0)
    def live(s, t, look=(0, 0), blinks=(), big=1.0, j=0):
        k = max([max(0, 1 - abs(t - b) / .1) for b in blinks] + [0])
        for e, l, q in zip(s.eyes, s.lids, (1, -1)): e.location = (.040 * look[0], .010 * abs(look[0]), .040 * look[1]); e.scale = (big,) * 3; l.hide_render = k < .1; l.scale = (1, 1, max(.05, k)); l.location.z = .14 * (1 - k)
        for a, q in zip(s.ant, (1, -1)): a.rotation_euler = (.12 * math.sin(t * 5 + q) + .15 * j * math.sin(t * 40), .10 * math.sin(t * 4 + q * 2), 0)
    def yelling(s, t): o = .45 + .55 * abs(math.sin(t * 13)); s.mouth('yell', o); s.head.rotation_euler.x = .10 * math.sin(t * 13)
    def hand(s, i): bpy.context.view_layer.update(); return s.el[i].matrix_world @ Vector((0, -.02, -.22))

class Rex:
    """Linda. Head pivot, jaw, two legs with shins, tail."""
    def __init__(s, size=1.0, hide='#e07b3a', belly='#ffe7c0'):
        s.root = empty(name='rex'); s.root.scale = (size,) * 3; s.b = empty((0, 0, 1.75), s.root); nt_ = mat('rexm', hide, .7, bump=.7, bump_scale=9, vary=.18, sss=.1); be = mat('rexb', belly, .75, bump=.4, bump_scale=12); st = mat('rexs', '#a8431c', .7, bump=.6, bump_scale=9)
        o = blob([((0, .25, 0), (.50, .80, .55)), ((0, -.35, .22), (.40, .50, .46)), ((0, -.68, .55), (.27, .34, .40)), ((0, .95, .02), (.33, .60, .33)), ((0, 1.6, .05), (.21, .60, .21)), ((0, 2.25, .12), (.12, .55, .12)), ((0, 2.8, .22), (.06, .40, .06))], .04, 6, 'rexb'); o.data.materials.append(nt_); o.parent = s.b; u = blob([((0, -.45, .05), (.30, .42, .38)), ((0, .20, -.18), (.34, .70, .40)), ((0, -.80, .38), (.18, .20, .30))], .04, 6, 'rexbe'); u.data.materials.append(be); u.parent = s.b
        for i in range(8): y = -.45 + i * .36; w = .40 - .035 * i; z = (.66, .56, .52, .50, .37, .31, .25, .22)[i]; tube([(-w * .8, y, z - .18), (0, y - .03, z + .015), (w * .8, y, z - .18)], .05 * (1 - .07 * i), st, s.b, [.1, 1.3, .1])
        s.head = empty((0, -.78, .82), s.b, 'rhead'); h = blob([((0, -.10, .16), (.34, .38, .32)), ((0, -.50, .10), (.27, .42, .20)), ((0, -.78, .08), (.21, .20, .16)), ((.17, -.16, .36), (.11, .15, .10)), ((-.17, -.16, .36), (.11, .15, .10))], .028, 6, 'rexh'); h.data.materials.append(nt_); h.parent = s.head; s.jaw = empty((0, -.12, -.02), s.head, 'rjaw'); j = blob([((0, -.28, -.07), (.21, .40, .08)), ((0, -.55, -.07), (.16, .17, .07)), ((0, .02, -.02), (.24, .2, .12))], .026, 5, 'rexj'); j.data.materials.append(be); j.parent = s.jaw
        ball((.14, .36, .03), (0, -.30, .005), mat('rtong', '#f2707a', .4, sss=.3), s.jaw); T = mat('tooth', '#fffbea', .3)
        for q in (1, -1):
            [cyl(.030, .10, (q * (.215 - .075 * max(0, i - 3)), -.36 - .12 * i, -.045), T, 0, s.head, (pi, 0, 0)) for i in range(5)]
            e = empty((q * .235, -.30, .30), s.head); ball((.10, .10, .12), (0, 0, 0), mat('rew', '#fffdf2', .12, coat=1), e, seg=36); p = ball((.045, .060, .075), (q * .055, -.055, .01), mat('rek', '#101014', .06, coat=1), e, seg=24); ball(.018, (q * .088, -.098, .04), mat('resp', '#ffffff', .2, emit=6), e, seg=10); [tube([(q * .06 + q * .03 * i, -.03 - .035 * i, .10), (q * (.11 + .04 * i), -.08 - .04 * i, .18)], .012, mat('lash', '#1a1210', .5), e, [1, .3]) for i in range(3)]; s.__dict__.setdefault('ey', []).append(e); ball((.02, .028, .02), (q * .09, -.965, .15), mat('rnos', '#6b2a12', .6), s.head, seg=10)
        s.legs, s.sh, s.arms = [], [], []
        for q in (1, -1):
            l = empty((q * .36, .22, -.10), s.b, 'rleg'); g = blob([((0, 0, -.20), (.24, .36, .44)), ((0, -.10, -.55), (.17, .20, .24))], .04, 5, 'rth'); g.data.materials.append(nt_); g.parent = l; k = empty((0, -.10, -.66), l, 'rsh'); g = blob([((0, .10, -.20), (.11, .13, .30)), ((0, .04, -.55), (.09, .10, .25)), ((0, -.12, -.90), (.17, .28, .085)), ((.10, -.34, -.92), (.06, .13, .06)), ((-.10, -.34, -.92), (.06, .13, .06)), ((0, -.38, -.92), (.06, .13, .06))], .03, 4, 'rsn'); g.data.materials.append(nt_); g.parent = k; [cyl(.03, .10, (x, -.48, -.94), T, 0, k, (pi / 2, 0, 0)) for x in (-.10, 0, .10)]; s.legs.append(l); s.sh.append(k)
            a = empty((q * .27, -.72, .26), s.b, 'rarm'); tube([(0, 0, 0), (q * .05, -.05, -.16), (q * .02, -.20, -.22)], .045, nt_, a, [1.2, 1, .8]); ball((.05, .06, .04), (q * .02, -.23, -.22), nt_, a, seg=16); s.arms.append(a)
    def walk(s, t, f=1.1, a=.42):
        w = 2 * pi * f * t
        for i, q in ((0, 0), (1, pi)): s.legs[i].rotation_euler.x = a * math.sin(w + q); s.sh[i].rotation_euler.x = .45 * a * max(0, math.cos(w + q)) + .1 * a
        s.b.rotation_euler = (.03 * math.sin(2 * w), .05 * math.sin(w), .05 * math.sin(w)); s.b.location.z = 1.72 + .05 * abs(math.cos(w)); s.head.rotation_euler = (-.05 * math.sin(2 * w), 0, -.05 * math.sin(w))
    def chew(s, t, k=1): s.jaw.rotation_euler.x = k * (.12 + .12 * math.sin(t * 9)); [setattr(a, 'rotation_euler', (.25 * math.sin(t * 6 + i * 2), 0, 0)) for i, a in enumerate(s.arms)]
    def blink(s, t, times): k = max([max(0, 1 - abs(t - b) / .1) for b in times] + [0]); [setattr(e, 'scale', (1, 1, max(.08, 1 - k))) for e in s.ey]

def pigeon(tint=0):
    """A city pigeon about 1 unit tall. Returns root, head pivot, eyelid-scaled eyes."""
    root = empty(name='pigeon'); G = mat('pg', ('#8d97a8', '#a7adb8', '#77808f')[tint], .7, sheen=.5, bump=.4, bump_scale=25, vary=.1); D = mat('pd', '#454d5c', .7, sheen=.4); b = blob([((0, .05, .46), (.215, .33, .215)), ((0, -.14, .54), (.18, .20, .21)), ((0, .34, .40), (.13, .24, .11))], .014, 6, 'pb'); b.data.materials.append(G); b.parent = root; t = blob([((0, .58, .32), (.10, .22, .035)), ((0, .70, .29), (.12, .12, .028))], .012, 3, 'pt'); t.data.materials.append(D); t.parent = root
    for q in (1, -1): w = blob([((q * .195, .12, .48), (.05, .27, .145)), ((q * .165, .38, .42), (.04, .20, .07))], .012, 4, 'pw'); w.data.materials.append(mat('pwm', '#b4bcc9', .7, sheen=.5)); w.parent = root; [box((.02, .045, .17), (q * .247, .16 + i * .13, .46), D, (.35, 0, 0), root, .008) for i in (0, 1)]; P = mat('pleg', '#ff7f6e', .5, sss=.2); cyl(.020, .22, (q * .08, -.01, .13), P, parent=root); [tube([(q * .08, -.01, .025), (q * .08 + x, -.01 + y, .012)], .016, P, root, [1, .6]) for x, y in ((0, -.14), (.07, -.11), (-.07, -.11), (0, .09))]
    h = empty((0, -.20, .68), root, 'phd'); n = blob([((0, .01, .0), (.125, .125, .16)), ((0, -.02, .13), (.10, .10, .11))], .010, 5, 'pn'); m, nt, p = new_('irid'); lw = nt.nodes.new('ShaderNodeLayerWeight'); cr = nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(lw.outputs['Facing'], cr.inputs[0]); e = cr.color_ramp.elements; e[0].color = rgb('#2f9f7a'); e[1].color = rgb('#8a4ab8'); nt.links.new(cr.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .3; p.inputs['Metallic'].default_value = .35; n.data.materials.append(m); n.parent = h
    H = blob([((0, -.05, .25), (.105, .115, .105))], .010, 2, 'ph'); H.data.materials.append(mat('phm', '#6d7789', .65, sheen=.4)); H.parent = h; BK = mat('pbeak', '#3a3f48', .4); cyl(.034, .12, (0, -.205, .235), BK, .006, h, (pi / 2 + .25, 0, 0)); ball((.034, .03, .018), (0, -.165, .262), mat('pcere', '#f4f1ea', .6), h, seg=14); ey = []
    for q in (1, -1): a = empty((q * .088, -.085, .275), h); ball((.022, .032, .034), (0, 0, 0), mat('pey', '#ff8a1f', .1, coat=1), a, seg=24); ball((.014, .020, .021), (q * .011, -.007, 0), mat('pek', '#08080a', .05, coat=1), a, seg=16); ball(.006, (q * .022, -.016, .011), mat('psp', '#ffffff', .2, emit=6), a, seg=8); ey.append(a)
    return dict(root=root, head=h, eyes=ey)
def bobp(p, t, look=(0, 0), blinks=()): k = max([max(0, 1 - abs(t - b) / .08) for b in blinks] + [0]); p['head'].rotation_euler = (look[1], 0, look[0]); p['head'].location.y = -.20 - .03 * abs(math.sin(t * 3.3)); [setattr(e, 'scale', (1, 1, max(.08, 1 - k))) for e in p['eyes']]

# ---------- places ----------
ALS = ('#2a1458', '#a0489c', '#ffb48a')
def telescope(loc=(0, 0, 0), yaw=0, tilt=.45):
    """Brass telescope, eyepiece at the -Y end, pointing +Y and up."""
    g = empty(loc); g.rotation_euler.z = yaw; W = mat('tw', '#f6efe0', .3, coat=.6); B = mat('tb', '#ffb02e', .22, .9); [tube([(0, 0, .74), (.30 * math.cos(a), .30 * math.sin(a), 0)], .022, mat('tleg', '#5a3a7a', .4, .3), g) for a in (.5, 2.6, 4.7)]; T = empty((0, 0, .80), g, 'tube'); T.rotation_euler.x = tilt
    for r, h, y, m in ((.10, .9, .35, W), (.125, .10, .80, B), (.11, .05, .30, B), (.055, .24, -.20, B), (.07, .05, -.33, mat('tk', '#20182e', .5))): cyl(r, h, (0, y, 0), m, parent=T, rot=(pi / 2, 0, 0))
    ball((.105, .02, .105), (0, .85, 0), mat('tl', '#5fd0ff', .05, coat=1, emit=.5), T); return g, T
def balcony(front=True):
    """Terrace on a purple world: two moons, a ringed planet, dome city. The open side and the sky are at +Y."""
    sky(*ALS, .95, stars=0); sun((.9, 0, -.7), 3.6, '#ffd0a0', .03); sun((.8, 0, .9), 1.8, '#c8a8ff', .1); F = checker('af', '#5a4a9a', '#7a62bb', 1.6, .25, .5); cyl(3.4, .2, (0, 0, -.1), F); R_ = mat('rail', '#ffd9a0', .35, .3, coat=.4)
    for i in range(23): a = pi * i / 22; cyl(.03, .55, (3.2 * math.cos(a), 3.2 * math.sin(a), .27), R_)
    tube([(3.2 * math.cos(pi * i / 30), 3.2 * math.sin(pi * i / 30), .56) for i in range(31)], .05, R_); h = mat('apl', '#ff9d6b', .8, vary=.3, bump_scale=.04); P = ball(26, (52, 190, 72), h, seg=64); r = lathe([(33, 0), (46, 0)], mat('ring', '#ffe0b8', .7, emit=.35), (52, 190, 72)); r.rotation_euler = (.35, .45, 0); ball(9, (-46, 170, 92), mat('amoon', '#cfd6ff', .9, vary=.25, bump_scale=.15, emit=.2), seg=48)
    g = mat('agr', '#6a3f8f', .95, vary=.3, bump_scale=.02); haze(g, rgb('#e08a9a'), .0032); box((1400, 900, 1), (0, 440, -26), g); R = random.Random(3); D = [mat('dm%d' % i, c, .25, coat=.8, emit=.1) for i, c in enumerate(('#4fd6c8', '#ff8fa8', '#ffd06a', '#9fa8ff'))]; lw = mat('alit', '#fff3b0', .4, emit=4)
    for i in range(44): x, y = R.uniform(-130, 130), R.uniform(45, 210); q = R.uniform(4, 10); hh = R.uniform(4, 34); cyl(q * .55, hh, (x, y, -25.5 + hh / 2), D[i % 4], q * .4); ball(q * .75, (x, y, -25.5 + hh), D[i % 4], seg=24); [ball(.45, (x + q * .5 * math.cos(a), y - q * .5, -25 + hh * u), lw, seg=6) for a, u in ((1.2, .3), (1.8, .5), (1.4, .75))]
def clearing(rock=False, dusk=False):
    """Linda's forest clearing: ferns, palms, a river, a smoking volcano."""
    sky('#2f86d6', '#8fd0ea', '#fff0c8', .95); sun((.80, 0, .65), 5, '#fff0cc', .01); m = mat('cg', '#6aa83a', .9, bump=1, bump_scale=2, vary=.35); bpy.ops.mesh.primitive_circle_add(vertices=64, radius=300, fill_type='NGON'); bpy.context.object.data.materials.append(m); R = random.Random(6); P = [Copies(palm(7, i, c)) for i, c in enumerate(('#4fa03a', '#3f8f34', '#68b844'))]; F = [Copies(fern(i, c)) for i, c in enumerate(('#3f8f34', '#5cb040'))]
    for i in range(46): a = R.uniform(.15, pi - .15); r = R.uniform(9, 40); P[i % 3].add((r * math.cos(a), r * math.sin(a), 0), R.uniform(0, 6), R.uniform(.9, 1.7))
    for i in range(130): a = R.uniform(0, 2 * pi); r = R.uniform(2.6, 18); y = r * math.sin(a); (abs(r * math.cos(a)) > 2.2 or y > 4) and F[i % 2].add((r * math.cos(a), y, 0), R.uniform(0, 6), R.uniform(1.0, 2.2))
    v = mat('vol', '#7a5a4a', .95, bump=1, bump_scale=.15, vary=.3); haze(v, rgb('#cfe4ea'), .0035); lathe([(95, -2), (52, 18), (26, 42), (13, 62), (9, 60), (0, 55)], v, (-48, 190, 0)); s = soft('#f2ece4', .8, .35); [nosh(ball(6 + 2.4 * i, (-48 + 5 * i, 190, 64 + 9 * i), s, seg=24)) for i in range(6)]
class Scope:
    """Round telescope view fixed to the camera."""
    def __init__(s, cam): d = .5; K = bpy.data.materials.new('mask'); K.use_nodes = True; nt = K.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = (.004, .002, .012, 1); nt.links.new(e.outputs[0], o.inputs[0]); w = d * 36 / cam.o.data.lens * .5 * .5625; r = lathe([(w * .97, 0), (w * 6, 0)], K, (0, 0, -d), cam.o, 96); q = _torus(w * .97, w * .022, (0, 0, -d + .001), mat('rimb', '#ffb02e', .3, .5, emit=.9), cam.o); [nosh(x) for x in (r, q)]; c = mat('crs', '#ffb02e', .4, emit=1.2); [nosh(box(z, l, c, parent=cam.o)) for z, l in (((w * .16, w * .008, .0005), (w * .86, 0, -d + .002)), ((w * .16, w * .008, .0005), (-w * .86, 0, -d + .002)), ((w * .008, w * .16, .0005), (0, w * .86, -d + .002)), ((w * .008, w * .16, .0005), (0, -w * .86, -d + .002)))]
def dots(n, place, r, col, e, seed=1):
    """n tiny glowing octahedra in one mesh; place(R) -> (x, y, z)."""
    R = random.Random(seed); vs, fs = [], []
    for _ in range(n): c = Vector(place(R)); q = r * R.uniform(.5, 1.5); k = len(vs); vs += [c + Vector(d) * q for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]; fs += [(k + a, k + b, k + d) for a, b, d in ((0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5))]
    me = bpy.data.meshes.new('dots'); me.from_pydata(vs, [], fs); me.materials.append(mat('dot' + col, col, .5, emit=e)); o = bpy.data.objects.new('dots', me); bpy.context.collection.objects.link(o); return o
def galaxy(r, loc=(0, 0, 0), rot=(0, 0, 0), n=2600, cols=('#9fc4ff', '#ffd9b0', '#ff9fd0'), parent=None):
    g = empty(loc, parent); g.rotation_euler = rot
    def arm_(R): u = R.random() ** .7; a = u * 7 + R.choice((0, pi)) + R.gauss(0, .28); q = r * u; return (q * math.cos(a), q * math.sin(a), R.gauss(0, .03) * r * (1.2 - u))
    for i, c in enumerate(cols): o = dots(n // 3, arm_, r * .006, c, 2.2, i); o.parent = g
    o = dots(n // 4, lambda R: (R.gauss(0, .09) * r, R.gauss(0, .09) * r, R.gauss(0, .05) * r), r * .007, '#fff2c8', 3, 9); o.parent = g; ball((r * .11, r * .11, r * .06), (0, 0, 0), mat('gcore', '#fff0c0', .5, emit=3), g, seg=32); return g
def popcorn():
    g = empty(); lathe([(0, 0), (.09, 0), (.13, .20), (.12, .20), (0, .17)], mat('pcb', '#ff4b5c', .5), parent=g, seg=32); R = random.Random(1); m = mat('pcn', '#fff4cf', .8, bump=.5, bump_scale=40); [ball(R.uniform(.025, .04), (R.uniform(-.09, .09), R.uniform(-.09, .09), .20 + R.uniform(0, .05)), m, g, seg=10) for _ in range(22)]; return g

# ---------- shots ----------
def duo_(yaw=.55, a_yaw=None):
    balcony(); g, T = telescope((.0, .55, 0), 0, .42); a = Alien(1.0); area((-1.6, -2.4, 2.0), (0, 0, .9), 1.4, 70, '#ffe6d8'); return g, T, a
def s_scream():
    """Hopping on the spot, yelling into the wrong end of a telescope."""
    g, T, a = duo_(); g.rotation_euler.z = -.95; g.location = (.45, .25, 0); a.root.location = (-.28, .05, 0); cam = Cam(36, 7)
    def f(t, D):
        h = .12 * abs(math.sin(t * 9)); a.root.location.z = h; a.root.rotation_euler.z = .95 + .1 * math.sin(t * 9); a.yelling(t); a.head.rotation_euler.z = -.25; a.live(t, (.6, .2), (), .82, 1); a.arm(0, 2.4 + .4 * math.sin(t * 18), .6, .5); a.arm(1, 2.4 - .4 * math.sin(t * 18), .6, .5); g.rotation_euler.x = .02 * math.sin(t * 30); e = ease(t / D); cam.put(lerp((.15, -3.2, 1.05), (.05, -2.45, 1.10), e), (-.02, .1, .93), (-.2, 0, 1), .02, t * 3)
    return f
def rexset(): clearing(); r = Rex(1.0); return r
def s_trex():
    """Through the eyepiece: Linda chews a fern while a light grows in the sky behind her."""
    r = rexset(); cam = Cam(33); Scope(cam); fr = fern(3, '#4fa63a'); fr.parent = r.head; fr.location = (.02, -.80, -.02); fr.scale = (.45,) * 3; fr.rotation_euler = (1.2, 0, .6); m = mat('ast', '#ffb04a', .5, emit=9); A = empty(); ball(1.5, (0, 0, 0), m, A); tube([(0, 0, 0), (4, 6, 5), (10, 15, 13)], 1.2, mat('tail', '#ffd98a', .5, emit=4), A, [1, .5, .02]); area((-3, -7, 5), (0, 0, 2), 3, 300, '#fff0d8')
    def f(t, D): r.root.rotation_euler.z = .55; r.chew(t, 1); r.b.rotation_euler = (.02 * math.sin(t * 3), 0, 0); r.head.rotation_euler = (.05 * math.sin(t * 9), .10 * math.sin(t * 2), .30 * math.sin(t * 1.6)); r.blink(t, (.7, 1.7)); A.location = lerp((34, 130, 62), (26, 120, 50), t / D); A.scale = (lerp(.8, 1.9, t / D),) * 3; cam.put(lerp((.5, -9.2, 2.3), (.4, -8.6, 2.3), t / D), (.1, 0, 2.35), None, .05, t * 1.5)
    return f
def s_far():
    """Pull back from his balcony until his whole world is a speck beside a galaxy; Earth's galaxy far off."""
    stars(k=.9); W = ball(1.0, (0, 0, 0), mat('apl2', '#8a5ac8', .6, vary=.35, bump_scale=1.5, bump=.5), seg=64); r = lathe([(1.35, 0), (1.85, 0)], mat('ring', '#ffb48a', .6, emit=.4)); r.rotation_euler = (.35, .3, 0); a = Alien(.42); a.root.location = (0, -.05, .98); g, T = telescope((.16, .0, .98), -.9, .6); g.scale = (.36,) * 3; G1 = galaxy(9, (-7, 26, -5), (1.0, .25, .3)); G2 = galaxy(6.5, (15, 74, 30), (.9, -.5, 1)); sun((.9, 0, .7), 3.8, '#ffe0c0', .02); cam = Cam(33); m = mat('dotb', '#4fb4ff', .4, emit=12); b = ball(.22, (16.5, 72, 31), m, seg=16)
    def f(t, D): a.live(t, (.5, .3)); a.root.rotation_euler.z = .9; a.arm(1, 1.9, .2, .3); G1.rotation_euler.z = .3 + .05 * t; G2.rotation_euler.z = 1 + .05 * t; b.scale = (1 + .35 * math.sin(t * 9),) * 3; e = ease(t / (D - .2)); cam.put(lerp((.1, -1.6, 1.45), (-.6, -9.5, 2.4), e), lerp((.05, 0, 1.30), (1.6, 6, 2.3), e), None, .004, t)
    return f
def voyage(back=False):
    """A pulse crosses the gap between galaxies. Towards him it is golden light, towards Earth it is radio rings."""
    stars(k=1.0); R = random.Random(8); [galaxy(R.uniform(3, 7), (R.choice((1, -1)) * R.uniform(6, 20), 24 + i * 23, R.uniform(-11, 12)), (R.uniform(.5, 1.3), R.uniform(-.6, .6), R.uniform(0, 3)), 1400, (('#9fc4ff', '#ffd9b0', '#ff9fd0'), ('#a8ffe0', '#9fb0ff', '#ffe0a0'), ('#ffb0a0', '#ffd9b0', '#c8a0ff'))[i % 3]) for i in range(9)]; near = dots(700, lambda R: (R.uniform(-9, 9), R.uniform(-4, 240), R.uniform(-9, 9)), .022, '#dfe8ff', 3, 4); return R
def s_light():
    voyage(); m = mat('ph', '#ffe08a', .4, emit=14); p = ball((.14, .22, .14), (0, 0, 0), m); R = random.Random(2); tl = [tube([(q * .1 * math.cos(i), -.1, q * .1 * math.sin(i)), (q * .16 * math.cos(i), -2.4, q * .16 * math.sin(i)), (q * .2 * math.cos(i), -5.5 - i * .4, q * .2 * math.sin(i))], .022, mat('pt%d' % (i % 3), ('#fff2c0', '#ffc24a', '#ff8f4a')[i % 3], .4, emit=6), p, [1, .6, .02]) for i, q in enumerate([R.uniform(.3, 1.2) for _ in range(12)])]; cam = Cam(25)
    def f(t, D): y = 150 * ease(.12 + .76 * t / D); p.location = (.15 * math.sin(t * 2), y, .12 * math.sin(t * 3)); cam.put((lerp(1.9, -1.5, ease(t / D)), y - 4.6, lerp(.9, 1.2, t / D)), (0, y + 8, .25), None, .05, t * 2)
    return f
def s_wave():
    """Same journey, now as radio rings with his voice in them."""
    voyage(); m = mat('rw', '#5fe8ff', .4, emit=7); R_ = [_torus(1, .035, (0, 0, 0), m, None, (pi / 2, 0, 0)) for _ in range(7)]; w = mat('wt', '#ffffff', .4, emit=4); tx = text('LINDA!!!', .62, (0, 0, 0), w, (pi / 2, 0, 0), None, .03); cam = Cam(25)
    def f(t, D):
        y = 185 * (.04 + .9 * ease(t / D * .8 + .1)); tx.location = (.0, y + .2, .0); tx.rotation_euler = (pi / 2, .08 * math.sin(t * 4), 0); tx.scale = (1 + .06 * math.sin(t * 20),) * 3
        for i, o in enumerate(R_): u = (t * 1.1 + i / 7) % 1; o.location = (0, y - 5.0 * u + 1.2, 0); q = .9 + 1.5 * u; o.scale = (q, q, 1.6 * (1 - u) + .2)
        cam.put((lerp(-2.2, 1.9, ease(t / D)), y - 6.2, 1.3), (0, y + 6, .3), None, .05, t * 2)
    return f
def s_look():
    """Eye to the eyepiece."""
    g, T, a = duo_(); g.location = (0, .78, .15); g.rotation_euler.z = -.55; a.root.location = (-.33, .12, 0); a.root.rotation_euler.z = pi - .55 - .5; area((1.2, 2.4, 1.6), (-.2, .2, 1), .8, 30, '#ffc8f0'); cam = Cam(42, 5)
    def f(t, D): a.head.rotation_euler = (.04, 0, .22); a.mouth('smile'); a.live(t, (0, 0), (.15,), 1.0); a.arm(0, 1.5, .1, .4); a.arm(1, 1.4, 0, .5); cam.put(lerp((2.1, 1.0, 1.25), (1.75, .95, 1.2), ease(t / D)), (-.1, .3, 1.02), (-.2, .15, 1), .004, t)
    return f
def s_city():
    """The view he is not getting: a modern skyline, crossed out as it melts into forest."""
    sky(*DAY, .95); sun((.80, 0, .65), 5, '#fff0d0', .01); W = [windows_mat('wf%d' % i, c, scale=(1.0, 1.0), share=.2, strength=1.2) for i, c in enumerate(('#8fa3b5', '#b99a80', '#6f8ba8', '#c9c2b2'))]; R = random.Random(7); its = [[] for _ in W]
    for i in range(90): x, y = R.uniform(-60, 60), R.uniform(25, 130); h = R.uniform(8, 44) * (1.2 - abs(x) / 90); its[i % 4].append(((R.uniform(5, 9), R.uniform(5, 9), h), (x, y, h / 2)))
    O = [boxes(i, m) for i, m in zip(its, W)]; box((400, 400, .2), (0, 100, -.1), mat('cg2', '#6f7a70', .9)); r = mat('xred', '#ff3b30', .4, emit=1.6); cam = Cam(33); Scope(cam); X = [box((2.2, .16, .16), (0, 0, -4.2), r, (0, 0, s * .8), cam.o) for s in (1, -1)]; [nosh(x) for x in X]
    def f(t, D): k = ease((t - .55) / .18); [setattr(x, 'scale', (max(.001, ease((t - .55 - .14 * i) / .14)), 1, 1)) for i, x in enumerate(X)]; cam.put((lerp(-1.5, 1.5, t / D), -42, 20), (0, 60, 17), None, .1, t * 2)
    return f
def s_sees():
    """He sees Linda: she strides in and looks straight up the lens."""
    r = rexset(); cam = Cam(33); Scope(cam); area((-3, -7, 5), (0, 0, 2), 3, 300, '#fff0d8')
    def f(t, D): k = min(1, t / .95); r.root.location = (lerp(-4.4, -.35, ease(k)), .5, 0); r.root.rotation_euler.z = lerp(1.35, .45, ease((t - .6) / .5)); r.walk(t, 1.25, .42 * (1 - ease((t - .7) / .3))); r.chew(t, ease((t - 1.0) / .2) * 1.4); r.blink(t, (1.2,)); cam.put((.4, -9.0, 2.3), (.1, 0, 2.35), None, .05, t * 1.5 + .05 * 0)
    return f
def s_named():
    """He shows off a hand-drawn poster: LINDA."""
    g, T, a = duo_(); g.location = (.95, .9, 0); g.rotation_euler.z = -.3; a.root.location = (0, .1, 0); P = empty((0, -.34, .66)); box((.80, .02, .56), (0, 0, 0), mat('pap', '#fff8e6', .8), parent=P, bevel=.01); text('LINDA', .20, (0, -.016, -.16), mat('ink', '#e0452e', .6), (pi / 2, 0, 0), P, .003); D_ = mat('dino', '#35a862', .7); d = blob([((0, 0, 0), (.11, .01, .07)), ((-.13, 0, .09), (.065, .01, .045)), ((-.07, 0, .05), (.04, .01, .06)), ((.13, 0, .0), (.08, .01, .025)), ((-.02, 0, -.08), (.02, .01, .05)), ((.05, 0, -.08), (.02, .01, .05))], .008, 2, 'dd'); d.data.materials.append(D_); d.parent = P; d.location = (0, -.018, .09); H = mat('hrt', '#ff4b7a', .4, emit=.5); [ball((.035, .008, .035), (.28 + x, -.018, .15 + z), H, P, seg=14) for x, z in ((-.022, .018), (.022, .018), (0, -.006))]; cam = Cam(38, 6)
    def f(t, D): u = ease(t / .3); P.location.z = lerp(.35, .60, u) + .03 * math.sin(t * 8); P.rotation_euler.y = .06 * math.sin(t * 6); a.arm(0, 1.05, .18, .55); a.arm(1, 1.05, .18, .55); a.mouth('smile'); a.head.rotation_euler = (0, .12 * math.sin(t * 6), 0); a.live(t, (0, -.1), (.7,), 1.1); a.root.location.z = .05 * abs(math.sin(t * 8)); cam.put(lerp((.1, -2.9, 1.1), (.05, -2.5, 1.05), ease(t / D)), (0, 0, .93), (0, -.3, .9), .006, t)
    return f
def s_show():
    """Movie night: beanbag, popcorn, eye on the telescope."""
    g, T, a = duo_(); g.location = (.50, .70, .0); g.rotation_euler.z = -1.75; b = blob([((0, .12, .16), (.52, .46, .24)), ((0, .42, .42), (.44, .24, .34))], .03, 6, 'bag'); b.data.materials.append(mat('bag', '#ff6fa0', .9, bump=.3, bump_scale=8, sheen=.6)); b.location = (-.30, .15, 0); a.root.location = (-.30, .02, .27); pc = popcorn(); pc.location = (-.14, -.22, .46); K = [(ball(.022, (0, 0, -9), mat('pcn', '#fff4cf', .8), seg=8), i * .3) for i in range(6)]; cam = Cam(36, 7)
    def f(t, D):
        a.root.rotation_euler.z = .25; a.head.rotation_euler = (0, .05 * math.sin(t * 4), .35); a.live(t, (.7, .3), (.9,), 1.1); a.mouth('yell', .15 + .2 * abs(math.sin(t * 10))); u = (t * 1.6) % 1; a.arm(1, .9 + 1.0 * math.sin(pi * u), .0, .9); a.arm(0, .75, -.1, .9)
        for o, t0 in K: w = (t - t0) / .35; o.location = lerp((-.14, -.24, .70), (-.28, -.28, .84), w)[:2] + (.70 + .14 * w + .5 * w * (1 - w),) if 0 < w < 1 else (0, 0, -9)
        cam.put(lerp((.2, -3.3, 1.15), (.1, -2.9, 1.1), ease(t / D)), (-.02, .1, .82), (-.2, 0, .9), .006, t)
    return f
def s_spots():
    """Popcorn everywhere."""
    g, T, a = duo_(); g.location = (.50, .55, .0); g.rotation_euler.z = -1.2; a.root.location = (-.32, .05, 0); pc = popcorn(); R = random.Random(4); m = mat('pcn', '#fff4cf', .8); K = [(ball(R.uniform(.022, .035), (0, 0, -9), m, seg=8), Vector((R.uniform(-1, 1), R.uniform(-1, .2), R.uniform(1.4, 3.2)))) for _ in range(34)]; cam = Cam(36, 7)
    def f(t, D):
        u = t - .55; k = ease(u / .12); a.mouth('smile' if u < 0 else 'yell', .8); a.live(t, (.6, .4), (.3,), lerp(1.1, .62, k), k); a.root.location.z = .30 * max(0, math.sin(pi * max(0, min(1, u / .4)))); a.root.rotation_euler.z = lerp(.6, .25, k); a.head.rotation_euler = (-.1 * k, 0, .3); a.arm(0, lerp(.7, 2.6, k), lerp(0, .5, k), .6); a.arm(1, lerp(.8, 2.6, k), lerp(0, .5, k), .6); P0 = Vector((-.28, -.28, .42)); pc.location = P0 if u < 0 else P0 + Vector((-.3 * u, -.5 * u, 2.2 * u - 4.9 * u * u)) if u < .55 else Vector((-.45, -.55, .06)); pc.rotation_euler = (0, 0, 0) if u < 0 else (min(u, .55) * 3.3, 0, 0)
        for o, v in K: z = .6 + v.z * u - 4.9 * u * u; o.location = (-.28 + v.x * u, -.28 + v.y * u, max(.02, z)) if u > 0 else (0, 0, -9)
        cam.put(lerp((.2, -3.1, 1.1), (.0, -2.5, 1.1), ease((t - .5) / .6)), (-.05, .1, .92), (-.3, 0, 1), .006 + .02 * k, t * 3)
    return f
def s_rock():
    """Six miles of rock, turning, with a small blue planet ahead of it."""
    stars(k=1.0); m, nt, p = new_('rockm'); g = blob([((0, 0, 0), (2.0, 1.5, 1.45)), ((.9, .3, .4), (1.1, 1.0, 1.0)), ((-1.0, -.2, -.3), (1.1, 1.1, 1.0))], .11, 2, 'aster'); g.data.materials.append(mat('am', '#8a6a55', .95, bump=1, bump_scale=2.4, vary=.5)); d = g.modifiers.new('d', 'DISPLACE'); tx = bpy.data.textures.new('a', 'CLOUDS'); tx.noise_scale = .9; tx.noise_depth = 4; d.texture = tx; d.strength = .7; E, o = globe(3.4, .4, .3, 0); E.location = (7.0, 34, 6.2); sun((.9, 0, .8), 4.4, '#fff0d6', .012); sun((1.2, 0, 3.6), 1.6, '#ff8a4a', .05); R = random.Random(3); D_ = Copies(blob([((0, 0, 0), (.10, .08, .07)), ((.05, .02, .03), (.06,) * 3)], .02, 1, 'deb')); D_.c.objects[0].data.materials.append(mat('am', '#8a6a55', .95, bump=1, bump_scale=2.4, vary=.5)); B = [(D_.add((0, 0, 0), 0, R.uniform(.4, 1.6)), R.uniform(0, 6.28), R.uniform(2.0, 3.4), R.uniform(-9, 2)) for _ in range(60)]; cam = Cam(28)
    def f(t, D):
        y = 2.2 * t; g.location = (0, y, 0); g.rotation_euler = (t * .55, t * .35, .4); E.rotation_euler = (.3, 0, .3 * t)
        for o_, a, r, q in B: o_.location = (r * math.cos(a + t * .2), y + q, r * math.sin(a + t * .2)); o_.rotation_euler = (t * 3 + a, t * 2, 0)
        e = ease(t / D); cam.put(lerp((1.2, y - 5.0, .9), (-3.6, y - 8.5, 2.0), e), lerp((.2, y, .1), (1.9, y + 12, 1.9), e), None, .05, t * 3)
    return f
def s_radio():
    """He grabs a microphone as big as his head."""
    g, T, a = duo_(); g.location = (.95, .9, 0); g.rotation_euler.z = -.3; a.root.location = (-.10, .0, 0); cb = mat('cons', '#e8e0d0', .4, coat=.5); C_ = empty((.62, -.05, 0)); box((.55, .5, .62), (0, 0, .31), cb, parent=C_, bevel=.05); [ball(.035, (-.17 + .11 * i, -.255, .48), mat('kb%d' % i, c, .3, emit=3), C_, seg=14) for i, c in enumerate(('#ff4b4b', '#ffd21f', '#4fe08a', '#5fc8ff'))]; cyl(.02, .9, (.15, .1, 1.0), mat('ant', '#c8ccd0', .2, 1), .008, C_); rl = mat('rw', '#5fe8ff', .4, emit=7); R_ = [_torus(1, .05, (0, 0, -60), rl) for _ in range(3)]; M = empty(); ball((.075, .075, .09), (0, 0, .0), mat('mic', '#3a3f4a', .5, .6, bump=1, bump_scale=70), M); cyl(.035, .20, (0, 0, -.16), mat('mich', '#ffb02e', .3, .8), parent=M); cam = Cam(38, 6)
    def f(t, D):
        k = ease((t - .1) / .2); a.root.rotation_euler.z = .15; a.yelling(t) if t > .45 else a.mouth('flat'); a.live(t, (0, .1), (), .75, 1); a.arm(1, lerp(.3, 1.95, k), -.25, .75); a.arm(0, 1.3 + .3 * math.sin(t * 16), .7, .9); a.root.location.z = .05 * abs(math.sin(t * 15)); M.location = a.hand(1) + Vector((.02, -.02, .15)); M.rotation_euler = (.3, .25, 0); tip = C_.location + Vector((.15, .1, 1.5))
        for i, o in enumerate(R_): u = (t * 2 + i / 3) % 1; o.location = tip if t > .45 else (0, 0, -60); o.rotation_euler = (pi / 2, 0, 0); o.scale = (.05 + .55 * u, .05 + .55 * u, .3 * (1 - u) + .01)
        cam.put(lerp((.3, -3.0, 1.15), (.15, -2.5, 1.1), ease(t / D)), (.12, 0, .98), (-.1, -.2, 1), .015, t * 3)
    return f
def s_dish():
    """Sunrise today. Radio dishes in the desert; one of them blinks."""
    sky('#3f6fc0', '#ffb07a', '#ffe6b0', 1.0); sun((1.12, 0, 2.45), 4.6, '#ffc890', .02); sun((.8, 0, .4), 2.2, '#dfe8ff', .1); m = mat('des', '#c98f5a', .95, bump=1, bump_scale=.6, vary=.25); haze(m, rgb('#ffdcb0'), .0022); box((900, 900, .2), (0, 300, -.1), m); ms = mat('mesa', '#b06a48', .95, vary=.25, bump_scale=.05, bump=.5); haze(ms, rgb('#ffcfa8'), .0024); R = random.Random(5); [blob_(x, y, w, h, ms) for x, y, w, h in ((-150, 330, 60, 34), (40, 390, 80, 42), (190, 350, 50, 28))]; W = mat('dw', '#fbfaf6', .4, coat=.3); K = mat('dg', '#8a939c', .5, .4); L = mat('blk', '#ff3b30', .3, emit=0)
    def dish(loc, s, yaw=0, red=False):
        g = empty(loc); g.scale = (s,) * 3; g.rotation_euler.z = yaw; [tube([(x * 2.1, y * 2.1, 0), (x * .6, y * .6, 4.4)], .16, K, g) for x in (-1, 1) for y in (-1, 1)]; cyl(.95, .9, (0, 0, 4.7), W, parent=g); h = empty((0, 0, 5.4), g); h.rotation_euler.x = -.62 + 0; prof = [(r, .115 * r * r) for r in (0, .8, 1.6, 2.4, 3.2, 4.0, 4.5)]; lathe(prof + [(4.55, 2.30), (4.4, 2.15)] + [(r, .115 * r * r - .14) for r in (4.0, 2.4, .8, 0)], W, parent=h); [tube([(3.0 * math.cos(a), 3.0 * math.sin(a), 1.05), (0, 0, 4.0)], .05, K, h) for a in (.5, 2.6, 4.7)]; cyl(.30, .6, (0, 0, 4.1), W, parent=h); ball(.17, (0, 0, 4.55), L if red else K, h); return g, h
    G = dish((0, 0, 0), 1, .55, True); [dish((x, y, 0), 1, .55) for x, y in ((15, 24), (-15, 30), (4, 58), (-32, 70), (34, 66))]; m2 = mat('rw', '#5fe8ff', .4, emit=6); R_ = [nosh(_torus(1, .05, (0, 0, -60), m2)) for _ in range(5)]; cam = Cam(28)
    def f(t, D):
        bpy.context.view_layer.update(); M = G[1].matrix_world; n = (M @ Vector((0, 0, 1)) - M @ Vector((0, 0, 0))).normalized(); q = n.to_track_quat('Z', 'Y')
        for i, o in enumerate(R_): u = (t * .9 + i / 5) % 1; o.location = M @ Vector((0, 0, 4.2 + 16 * (1 - u))) if t < 2.2 or u > .0 else (0, 0, -60); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q; s = .5 + 3.4 * (1 - u) * .9; o.scale = (s, s, 1)
        em(L, 14 if t > .9 and (t * 4) % 1 < .55 else 0); e = ease(t / D); cam.put(lerp((-3.5, -19, 2.2), (2.5, -16, 2.6), e), lerp((.5, 0, 7.2), (.5, 0, 6.9), e), None, .02, t)
    return f
def blob_(x, y, w, h, m): o = blob([((x + i * w * .45, y, h * .42), (w * .42, w * .4, h * .6)) for i in (-1, 0, 1)], w * .05, 1, 'mesa'); o.data.materials.append(m); return o
def lab():
    """Small observatory office. Window with a sill on the right-hand wall at x = 1.35; desk along the back."""
    sky(*DAY, 1.1); sun((.95, 0, 2.1), 4.5, '#ffe2b8', .01); W = mat('lw', '#5b8fa8', .9, bump=.1, bump_scale=20); box((8, 6, .1), (0, 0, -.05), mat('lf', '#a8784a', .5, bump=.3, bump_scale=4, vary=.2)); setattr(box((8, .1, 4), (0, 1.5, 2), W), 'visible_shadow', False); wd = mat('desk', '#d9a45a', .45, bump=.2, bump_scale=6, vary=.15); box((2.4, .8, .06), (0, .9, .80), wd, bevel=.015); [box((.06, .7, .8), (x, .9, .40), wd) for x in (-1.1, 1.1)]; K = mat('mon', '#20242c', .35, coat=.4); box((1.05, .06, .68), (-.05, 1.15, 1.30), K, bevel=.03); box((.10, .08, .2), (-.05, 1.18, .90), K); scr = box((.97, .02, .60), (-.05, 1.112, 1.30), mat('scr', '#06202a', .2, emit=.6)); g = mat('bar', '#5fffb0', .3, emit=5); B = [box((.020, .012, .4), (-.48 + i * .036, 1.095, 1.30), g) for i in range(25)]; bt = empty((.72, .68, .83)); box((.22, .22, .06), (0, 0, .02), K, parent=bt, bevel=.02); red = cyl(.075, .05, (0, 0, .07), mat('red', '#ff3b30', .25, coat=.8, emit=.5), parent=bt); sp = empty((-.85, 1.0, .83)); box((.30, .26, .46), (0, 0, .23), K, parent=sp, bevel=.03); cone = [cyl(r, .02, (0, -.135, z), mat('spk', '#555d6b', .6), parent=sp, rot=(pi / 2, 0, 0)) for r, z in ((.10, .16), (.05, .35))]; P = mat('post', '#ffd06a', .7); box((.5, .02, .7), (-1.25, 1.44, 2.1), P); ball((.13, .01, .13), (-1.25, 1.43, 2.15), mat('pbl', '#3f7fe0', .5)); box((.6, .02, .42), (1.05, 1.44, 2.1), mat('post2', '#f4f1e8', .7)); area((-1.4, -2.2, 2.6), (0, .8, 1), 1.8, 75, '#fff0dc'); return B, red, cone, sp
def s_lab():
    """A scientist leans in and presses the button."""
    B, red, cone, sp = lab(); p = person(skin='#8a5a3c', hair='#15100e', shirt='#f4f6f8', pants='#3a4654', style='curly', glasses=True, collar='#7fb8e0', scale=.95, face='happy'); lids(p); lathe([(.185, .05), (.20, -.15), (.215, -.38), (.20, -.38), (.17, 0)], p['shirt'], parent=p['body']).scale.y = .78; mg = mug(); mg.location = (.35, .75, .88); cam = Cam(34, 7)
    def f(t, D):
        k = ease((t - .35) / .5); pr = ease((t - .95) / .08) * (1 - ease((t - 1.3) / .2)); p['root'].location = (.38, .05, 0); p['root'].rotation_euler.z = -.25 + .5 * (1 - k); stand(p); p['body'].rotation_euler.x = -.22 * k; arm(p, 0, lerp(.2, 1.28, k) - .05 * pr, .02, .15); arm(p, 1, .3, .1, .6); p['head'].rotation_euler = (-.05, 0, .55 * ease((t - 1.2) / .3)); red.location.z = .07 - .025 * pr; em(red.data.materials[0], .5 + 5 * (t > .98)); [setattr(b, 'scale', (1, 1, .08 if t < 1.05 else .15 + .85 * abs(math.sin(i * 1.7 + t * 23) * math.sin(i * .5 + t * 9)))) for i, b in enumerate(B)]; cam.put(lerp((-.75, -2.3, 1.55), (-.45, -1.95, 1.45), ease(t / D)), (.25, .6, 1.15), (.3, .5, 1.1), .006, t)
    return f
def s_play():
    """The loudspeaker yells. Mugs rattle."""
    B, red, cone, sp = lab(); m = mat('rw', '#5fe8ff', .4, emit=5); R_ = [nosh(_torus(1, .03, (0, 0, -60), m)) for _ in range(4)]; mg = mug(); w = mat('wt', '#ffffff', .4, emit=2.5); tx = text('LINDA!', .22, (-.05, 1.08, 1.34), w, (pi / 2, 0, 0), None, .004); tx2 = text('LOOK UP!', .18, (-.05, 1.08, 1.34), w, (pi / 2, 0, 0), None, .004); cam = Cam(36, 6)
    def f(t, D):
        v = .5 + .5 * abs(math.sin(t * 21)); [setattr(c, 'scale', (1 + .12 * v,) * 3) for c in cone]; sp.scale = (1 + .04 * v, 1, 1 + .05 * v); mg.location = (.35 + .004 * math.sin(t * 70), .75, .88 + .01 * abs(math.sin(t * 50))); [setattr(b, 'scale', (1, 1, .12 + .5 * abs(math.sin(i * 1.7 + t * 25) * math.sin(i * .6 + t * 11)))) for i, b in enumerate(B)]; one = t < .78; tx.hide_render = not one; tx2.hide_render = one; [setattr(b.location, 'z', 1.12) for b in B]; tx.scale = tx2.scale = (1 + .05 * v,) * 3
        for i, o in enumerate(R_): u = (t * 2.4 + i / 4) % 1; o.location = (-.85, .86 - .5 * u, 1.0); o.rotation_euler = (pi / 2, 0, 0); o.scale = (.08 + .5 * u, .08 + .5 * u, .5 * (1 - u) + .01)
        cam.put(lerp((-.1, -1.9, 1.3), (-.2, -1.55, 1.28), ease(t / D)), (-.25, .9, 1.14), (-.3, 1, 1.1), .012, t * 4)
    return f
def sill(shadow=False, n=1):
    """Stone windowsill outside, brick wall behind, sunlight from the front left."""
    sky(*DAY, .8); S = sun((1.02, 0, -.55) if shadow else (.85, 0, -.5), 5.2, '#ffe9c4', .004); m, nt, p = new_('brick'); g = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (pi / 2, 0, 0); b = nt.nodes.new('ShaderNodeTexBrick'); b.inputs['Scale'].default_value = 1.1; b.inputs['Color1'].default_value = rgb('#d98a66'); b.inputs['Color2'].default_value = rgb('#c9765a'); b.inputs['Mortar'].default_value = rgb('#e8d6c0'); b.inputs['Mortar Size'].default_value = .012; nt.links.new(g.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], b.inputs['Vector']); nt.links.new(b.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .95
    box((16, .2, 14), (0, 1.6, 3), m); box((9, 1.9, .25), (0, .65, -.125), mat('sill', '#e6ddcc', .8, bump=.3, bump_scale=6, vary=.08), bevel=.04); area((-2.2, -3.5, 2.2), (0, 0, .6), 1.8, 60, '#fff3e0'); return S
def s_pigeon():
    """A pigeon minds its own business. Then it stops, and looks up."""
    sill(); W = mat('wfr', '#fbf7ee', .5); [box(s, l, W, bevel=.02) for s, l in (((.16, .3, 4.2), (-2.05, 1.45, 2.1)), ((.16, .3, 4.2), (2.05, 1.45, 2.1)), ((4.3, .3, .16), (0, 1.45, 4.15)), ((.08, .2, 4.1), (0, 1.48, 2.1)))]; box((4, .04, 4.1), (0, 1.48, 2.1), mat('wgl', '#3a5568', .06, coat=1)); p = pigeon(); R = random.Random(2); [ball(R.uniform(.018, .03), (R.uniform(-.7, .9), R.uniform(-.55, -.1), .015), mat('seed', '#e0a848', .7), seg=8) for _ in range(16)]; cam = Cam(40, 6)
    def f(t, D):
        u = ease((t - 1.75) / .30); w = t * 6.5; pk = max(0, math.sin(t * 7)) ** 2 * (t < 1.15); p['root'].location = (-.05, -.05, 0); p['root'].rotation_euler.z = .55; p['root'].rotation_euler.x = .35 * pk; fr = ease((t - 1.2) / .1) * (1 - u); bobp(p, t if t < 1.2 else 1.2, (.0 + .6 * fr * math.sin((t - 1.2) * 9), 1.0 * pk - .85 * u), (1.35, 2.7)); e = ease(t / D); cam.put(lerp((.5, -4.2, 1.0), (.25, -3.1, .72), e), lerp((.05, 0, .72), (.02, 0, .80), e), (0, -.25, .8), .006, t)
    return f
class Shade:
    """Linda's outline on the wall, drawn as a flat shape rather than a real shadow."""
    def __init__(s): s.r = Rex(1.0); K = mat('shade', '#3a1f22', 1.0); K.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0; s.m = K
def s_birds():
    """Same pigeon, and the shadow behind it is a Tyrannosaurus."""
    sill(True); p = pigeon(); p['root'].location = (-.35, -.35, 0); r = Rex(1.0); q = empty((1.05, 1.47, -.05)); K = bpy.data.materials.new('shade'); K.use_nodes = True; nt = K.node_tree; nt.nodes.clear(); o = nt.nodes.new('ShaderNodeOutputMaterial'); mx = nt.nodes.new('ShaderNodeMixShader'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); di = nt.nodes.new('ShaderNodeEmission'); di.inputs[0].default_value = rgb('#5a2c2a'); di.inputs[1].default_value = .55; nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(di.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o.inputs[0]); mx.inputs[0].default_value = 1
    def paint(x):
        x.visible_shadow = False
        if getattr(x.data, 'materials', None) is not None: x.data.materials.clear(); x.data.materials.append(K)
        [paint(c) for c in x.children]
    paint(r.root); r.root.parent = q; r.root.rotation_euler.z = -pi / 2; q.scale = (1.12, .004, 1.12); cam = Cam(38)
    def f(t, D):
        k = ease((t - .15) / .5); q.scale = (1.12 * lerp(.5, 1, k), .004, 1.12 * max(.01, k)); p['root'].rotation_euler.z = -pi / 2 + .25; bob = math.sin(t * 6); bobp(p, t, (0, .12 * bob), (.5, 1.6)); r.head.rotation_euler.x = .12 * bob; r.jaw.rotation_euler.x = .35 * ease((t - 1.1) / .25) * (1 - ease((t - 1.8) / .2)); [setattr(a, 'rotation_euler', (.3 * math.sin(t * 7 + i), 0, 0)) for i, a in enumerate(r.arms)]; cam.put(lerp((.15, -6.4, 1.5), (.1, -5.8, 1.6), ease(t / D)), (.05, 1, 1.55), None, .006, t)
    return f
def s_family():
    """One by one, the whole row looks up."""
    sill(); P = [pigeon(i % 3) for i in range(5)]; X = (-1.35, -.68, .0, .70, 1.38); cam = Cam(33, 9); [setattr(p['root'], 'location', (x, -.1 + .25 * (i % 2), 0)) for i, (p, x) in enumerate(zip(P, X))]; [setattr(p['root'], 'scale', (k,) * 3) for p, k in zip(P, (.95, 1.0, 1.1, .92, 1.02))]
    def f(t, D):
        for i, p in enumerate(P): t0 = (.25, .85, 0, 1.05, 1.45)[i] + .1; u = ease((t - t0) / .22); p['root'].rotation_euler.z = (.35, .2, .1, -.25, -.4)[i]; pk = max(0, math.sin(t * 7 + i * 2)) ** 2 * (1 - u); p['root'].rotation_euler.x = .3 * pk; bobp(p, t * (1 - u) + t0 * u, (.15 * math.sin(i * 3), .9 * pk - .8 * u), (t0 + .5, t0 + 1.7))
        e = ease(t / D); cam.put(lerp((.1, -4.4, .75), (.0, -5.2, .55), e), lerp((0, 0, .85), (0, 0, 1.30), e), (0, -.2, .8), .008, t)
    return f
def s_cta():
    """Back on the balcony, waiting by the phone."""
    g, T, a = duo_(); g.location = (-.75, .8, 0); g.rotation_euler.z = .35; a.root.location = (-.05, .1, 0); ph = empty(); box((.19, .025, .34), (0, 0, 0), mat('phb', '#1a1c24', .3, coat=.6), parent=ph, bevel=.02); box((.165, .004, .30), (0, .0135, 0), mat('phs', '#7fe0ff', .3, emit=4), parent=ph); L = pt((0, 0, 0), 5, '#8fe4ff', .1); W = mat('bub', '#ffffff', .5, emit=.5); G = mat('bubg', '#35c85a', .5, emit=.4); B1, B2 = empty(), empty(); box((1.06, .02, .26), (0, 0, 0), G, parent=B1, bevel=.08); text('LINDA?', .15, (0, -.016, -.005), W, (pi / 2, 0, 0), B1, .003); box((1.22, .02, .34), (0, 0, 0), W, parent=B2, bevel=.10); K = mat('bk', '#2a2f3a', .6); text('SORRY, JUST', .115, (0, -.016, .075), K, (pi / 2, 0, 0), B2, .003); text('SAW THIS', .115, (0, -.016, -.07), K, (pi / 2, 0, 0), B2, .003); cam = Cam(36, 8)
    def f(t, D):
        got = t > 2.2; k = ease((t - 2.2) / .15); a.root.rotation_euler.z = -.12; a.arm(1, 1.25, -.05, 1.15); a.arm(0, lerp(.2, 2.5 + .3 * math.sin(t * 14), k), lerp(.15, .6, k), .4); a.mouth('flat' if not got else 'yell', .6); a.head.rotation_euler = (lerp(.16, -.04, k), .05 * math.sin(t * 3), .12 * (1 - k)); a.live(t, lerp((-.3, -.8), (0, 0), k), (.8, 1.7, 3.3), lerp(1.0, 1.15, k)); a.root.location.z = .14 * abs(math.sin((t - 2.2) * 8)) * got; h = a.hand(1); ph.location = h + Vector((.02, -.02, .12)); ph.rotation_euler = (-.35, 0, .15); L.location = h + Vector((0, .12, .15)); s1 = ease((t - .25) / .2); s2 = ease((t - 2.2) / .2) * (1 + .15 * math.exp(-max(0, t - 2.35) * 6) * math.sin(t * 30)); B1.location = (.30, -.1, 1.78); B2.location = (-.16, -.12, 2.12); B1.scale = (max(.001, s1),) * 3; B2.scale = (max(.001, s2),) * 3; B1.location.z = lerp(1.78, 1.74, k); e = ease(t / D); cam.put(lerp((.1, -3.6, 1.25), (.05, -3.3, 1.25), e), (0, .1, 1.20), (0, -.2, 1), .006, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {'*': 4})
