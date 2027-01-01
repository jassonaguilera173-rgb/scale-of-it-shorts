"""Episode: He Asked Everyone on Earth for One Second.  Usage: python jar.py SHOT OUT_DIR [first] [last] [step] [--draft]
Sam faces +Y at yaw 0 and is about 1.35 units tall. A borrowed second is a golden speck of light."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from hole import street_set
from alien import dots
FPS = 24
SHOTS = {'hold': 4.15, 'crack': 1.85, 'want': 1.6, 'late': 1.95, 'ask': 3.0, 'missit': 1.75, 'yes': 3.2, 'full': 1.85, 'piano': 1.25, 'talk': 1.45, 'books': 1.6, 'gone': 3.05, 'smash': 1.45, 'home': 1.65, 'bus': 1.9, 'goal': 1.8, 'dad': 3.6, 'school': 3.5, 'you': 2.2, 'cta': 4.7}
FAST = {'late', 'smash', 'home', 'bus', 'goal', 'school', 'talk', 'piano'}
GO = '#ffc83a'
# ---------- pieces ----------
def sam(face='happy', bag=False, **kw):
    p = person(**{**dict(skin='#f0b890', hair='#b5502a', shirt='#2f9fd8', pants='#3b4a63', shoes='#ffffff', style='messy', face=face, scale=.74, head=1.45, hood=True), **kw}); lids(p); stand(p)
    st = mat('stripe', '#fff3d6', .8); [cyl(.064, .035, ((1 if i == 0 else -1) * .026, 0, -.19), st, parent=p['arms'][i]) for i in (0, 1)]
    if bag: b = blob([((0, -.20, .24), (.15, .09, .19)), ((0, -.27, .14), (.11, .05, .09))], .014, 5, 'bag'); b.data.materials.append(mat('bagm', '#ff7a3c', .8, sheen=.4, bump=.3, bump_scale=50)); b.parent = p['body']; [tube([(s * .11, -.14, .46), (s * .12, .05, .52), (s * .115, .125, .36), (s * .13, .02, .12)], .018, mat('strap', '#c9501c', .8), p['body']) for s in (1, -1)]
    return p
def jarglass():
    m = bpy.data.materials.new('jarg'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new; o = N('ShaderNodeOutputMaterial'); mx = N('ShaderNodeMixShader'); tr = N('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (.95, .99, 1, 1); gl = N('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .04; gl.inputs[0].default_value = (.9, .97, 1, 1); lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; r = N('ShaderNodeMapRange'); r.inputs[1].default_value = .25; r.inputs[3].default_value = .07; r.inputs[4].default_value = .75; L(lw.outputs['Facing'], r.inputs[0]); L(r.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(gl.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0]); return m
class Jar:
    """Glass jar 1 unit tall and .8 wide. fill(k) raises the light inside; crack(k) grows glowing cracks."""
    def __init__(s, size=.42, parent=None, lid=True, cracks=False, power=14):
        s.root = empty(parent=parent, name='jar'); s.root.scale = (size,) * 3; P = [(0, .01), (.34, .01), (.39, .05), (.40, .15), (.40, .66), (.37, .76), (.29, .83), (.28, .92)]; nosh(lathe(P, jarglass(), parent=s.root, seg=72)); q = _torus(.285, .022, (0, 0, .92), mat('jrim', '#dff4ff', .08, coat=1), s.root)
        s.lid = empty((0, 0, .93), s.root); lid and [cyl(.315, .10, (0, 0, .05), mat('jlid', '#e8433b', .3, .3, coat=.6), parent=s.lid), cyl(.30, .02, (0, 0, .105), mat('jlid2', '#ffffff', .4), parent=s.lid)]
        s.c = empty((0, 0, .04), s.root); pl = lambda R: (lambda a, r, z: (r * math.cos(a), r * math.sin(a), z))(R.uniform(0, 6.28), .35 * math.sqrt(R.random()), R.uniform(.02, .80)); s.d = []
        for i, (c, e) in enumerate(((GO, 9), ('#fff0b0', 12), ('#ff9a2e', 7))): o = nosh(dots(260, pl, .013, c, e, i)); o.parent = s.c; s.d.append(o)
        g = soft('#ffb52e', .6, 1.5); s.glow = nosh(ball((.36, .36, .40), (0, 0, .40), g, s.c, seg=32)); s.l = pt((0, 0, .5), power, '#ffc860', .12, s.root); s.power = power; s.cr = []
        if cracks:
            R = random.Random(7); m = mat('crk', '#16303f', .4)
            for j in range(9):
                a, z = pi / 2 + R.uniform(-.25, .25), .44 + R.uniform(-.04, .04); w = 2 * pi * j / 9 + R.uniform(-.2, .2); pts = []
                for i in range(7): pts.append((.404 * math.cos(a), .404 * math.sin(a), z)); a += .20 * math.cos(w) + R.uniform(-.09, .09); z = max(.08, min(.66, z + .075 * math.sin(w) + R.uniform(-.03, .03)))
                o = nosh(tube(pts, .0085, m, s.root, [1.5, 1.3, 1.1, 1, .8, .5, .2])); [(setattr(q_, 'handle_left_type', 'VECTOR'), setattr(q_, 'handle_right_type', 'VECTOR')) for q_ in o.data.splines[0].bezier_points]; s.cr.append(o)
    def fill(s, k, t=0): k = max(.001, k); s.c.scale = (1, 1, k); s.l.data.energy = s.power * k * (1 + .12 * math.sin(t * 17)); [setattr(o, 'rotation_euler', (0, 0, t * (1.1, -.8, .5)[i])) for i, o in enumerate(s.d)]; [setattr(o, 'hide_render', k < .01) for o in (*s.d, s.glow)]
    def crack(s, k):
        for i, o in enumerate(s.cr): u = max(0, min(1, k * 1.8 - i * .09)); o.data.bevel_factor_end = max(.001, u); o.hide_render = u < .01
def hug(p, j, t=0, dz=0): j.root.location = (0, .30, -.15 + dz); [arm(p, i, .90 + 1.2 * dz, -.05, .62) for i in (0, 1)]
class Specks:
    """n golden seconds; put(i, loc, size)."""
    def __init__(s, n, r=.03, e=12): m = mat('spk', '#ffdc6a', .3, emit=e); h = soft('#ffb52e', .5, 1.5); s.o = []; s.n = n; [s.o.append((nosh(ball(r, (0, 0, -60), m, seg=12)), nosh(ball(r * 2.6, (0, 0, -60), h, seg=16)))) for _ in range(n)]
    def put(s, i, loc, k=1): [(setattr(o, 'location', loc), setattr(o, 'scale', (k,) * 3)) for o in s.o[i]]
    def hide(s, i): s.put(i, (0, 0, -60))
def bus():
    """Yellow school bus, 9 m long along Y, back end towards -Y."""
    g = empty(name='bus'); Y = mat('sb', '#ffb81c', .3, coat=.8); K = mat('sbk', '#20242a', .5); G = mat('sbg', '#22384a', .06, coat=1); box((2.5, 9, 2.2), (0, 0, 1.75), Y, parent=g, bevel=.22); box((2.3, 8.6, .35), (0, 0, 2.95), mat('sbw', '#fff6e0', .4, coat=.4), parent=g, bevel=.15); [box((2.54, 9.04, .07), (0, 0, z), K, parent=g, bevel=.02) for z in (1.15, 1.45)]; [box((.85, .06, .75), (x, -4.5, 2.15), G, parent=g, bevel=.08) for x in (-.55, .55)]; box((1.8, .05, .26), (0, -4.52, 2.72), K, parent=g); text('SCHOOL BUS', .22, (0, -4.55, 2.72), mat('sbt', '#ffd24a', .5, emit=.6), parent=g)
    [box((.05, 1.0, .75), (s * 1.25, -3.4 + i * 1.2, 2.2), G, parent=g, bevel=.05) for s in (1, -1) for i in range(6)]; [cyl(.5, .35, (s * 1.1, y, .5), K, parent=g, rot=(0, pi / 2, 0)) for s in (1, -1) for y in (-2.9, 3.0)]; [ball((.14, .05, .14), (s * .95, -4.52, 1.7), mat('sbl', '#ff3020', .3, emit=3), g) for s in (1, -1)]; box((2.4, .2, .25), (0, -4.6, .75), K, parent=g, bevel=.05); return g
def street(s_=DAY, e=5, k=.95): sky(*s_, k); sun((.80, 0, .60), e, '#fff1d6', .01); street_set(5, False); [box((20, 160, .1), (s * 16.6, 30, .05), mat('lawn2', '#6ab83c', .9, bump=.9, bump_scale=3, vary=.3)) for s in (1, -1)]
def room(day=True):
    """Sam's bedroom: blue wall with a window, bed on the left, shelf with a clock on the right."""
    sky(*(DAY if day else GOLD), 1.0); sun((.95, 0, .55), 4.2 if day else 3, '#ffeccc', .01); area((-.9, -2.4, 2.4), (0, .6, .9), 1.8, 62, '#fff0dc'); W = mat('rw', '#f2c46a', .9, bump=.12, bump_scale=20); T = mat('rt', '#fffaf0', .5); box((7, 6, .1), (0, 0, -.05), mat('rf', '#b9794a', .45, bump=.25, bump_scale=5, vary=.2, coat=.2)); [setattr(box(s, l, W), 'visible_shadow', False) for s, l in (((7, .1, .95), (0, 1.55, .47)), ((7, .1, 2.6), (0, 1.55, 3.75)), ((2.35, .1, 1.5), (-2.3, 1.55, 1.7)), ((3.1, .1, 1.5), (1.95, 1.55, 1.7)))]
    [box(s, l, T, bevel=.01) for s, l in (((1.6, .14, .07), (-.37, 1.52, .96)), ((1.6, .14, .07), (-.37, 1.52, 2.44)), ((.07, .14, 1.5), (-1.14, 1.52, 1.7)), ((.07, .14, 1.5), (.40, 1.52, 1.7)), ((.04, .08, 1.5), (-.37, 1.52, 1.7)), ((1.5, .08, .04), (-.37, 1.52, 1.7)))]
    for s in (1, -1): cu = blob([((-.37 + s * .92 + i * .05 * s, 1.43, 1.7), (.05, .05, .86)) for i in range(5)], .03, 2, 'cur'); cu.data.materials.append(mat('cur', '#3f8fd0', .9, sheen=.5))
    r = lathe([(0, 0), (1.15, 0), (1.15, .02), (0, .02)], mat('rug', '#4fb39a', .95, bump=.6, bump_scale=60, sheen=.4), (0, -.1, 0)); r2 = lathe([(.75, .022), (.95, .022)], mat('rug2', '#fff3d6', .95), (0, -.1, 0)); g = empty(); box((60, 40, .1), (0, 24, -2.5), mat('lawn2', '#6ab83c', .9, bump=.9, bump_scale=3, vary=.3)); tree((-2.5, 10, -2.5), 5.5, g, 3, '#5aa33a'); house((2.5, 24, -2.5), '#a8cfd6', '#8e3f34', g, seed=4)
def bed(x=-1.35, y=.85):
    w = mat('bedw', '#d9a45a', .5, bump=.3, bump_scale=6); box((1.0, 1.9, .22), (x, y - .3, .28), w, bevel=.03); box((1.02, .07, .9), (x, y + .62, .45), w, bevel=.04); b = blob([((x, y - .5, .46), (.46, .75, .11)), ((x + .1, y - .9, .50), (.38, .3, .10)), ((x - .1, y - .2, .52), (.33, .3, .09))], .04, 4, 'quilt'); b.data.materials.append(mat('quilt', '#e8554d', .9, bump=.5, bump_scale=14, sheen=.5)); ball((.34, .2, .1), (x, y + .36, .50), mat('pil', '#ffffff', .9, sheen=.4))
def clock(loc, r=.24):
    g = empty(loc); cyl(r * 1.12, .05, (0, 0, 0), mat('ckr', '#e8433b', .3, coat=.6), parent=g, rot=(pi / 2, 0, 0)); cyl(r, .06, (0, -.005, 0), mat('ckf', '#fffdf4', .5), parent=g, rot=(pi / 2, 0, 0)); K = mat('ckk', '#1c2230', .5); [box((.012, .01, .04 if i % 3 else .06), (r * .84 * math.sin(i * pi / 6), -.038, r * .84 * math.cos(i * pi / 6)), K, (0, i * pi / 6, 0), g) for i in range(12)]; H = []
    for l, w in ((.5, .022), (.76, .014)): h = empty((0, -.042, 0), g); box((w, .008, r * l), (0, 0, r * l * .45), K, parent=h); H.append(h)
    ball(.014, (0, -.05, 0), K, g, seg=12); return g, H
def overgrown():
    """Same street 260 years on: grass through the road, vines on the houses, a car turned to moss. Nobody."""
    street(('#3f86c8', '#a8d0e0', '#ffe9c0'), 4.4); R = random.Random(4); F = [fern(i, c) for i, c in enumerate(('#4f9a34', '#6fb844', '#3f8a30'))]; V = mat('vine', '#4b9636', .9, bump=1, bump_scale=4, vary=.5); V2 = mat('vine2', '#6fae3c', .9, bump=1, bump_scale=4, vary=.5)
    for i in range(210): x = R.uniform(-7, 7); y = R.uniform(-4, 50); (abs(x) > .9 or y > 6) and inst(F[i % 3], (x, y, 0), R.uniform(0, 6), R.uniform(.7, 2.0) * (.6 if abs(x) < 2 else 1))
    for i in range(5):
        for s in (1, -1): y = -2 + i * 12; o = blob([((s * (9.0 - R.uniform(0, .25)), y + R.uniform(-4, 4), q * .75 + .4), (.35, R.uniform(.7, 1.5), R.uniform(.5, .9))) for q in range(7) for _ in range(2)], .16, 1, 'vine'); o.data.materials.append((V, V2)[i % 2])
    c = carm('#8a5a3c'); c.location = (-2.9, 6.5, -.16); c.rotation_euler = (0, .05, .2); o = blob([((-2.9 + R.uniform(-.7, .7), 6.5 + R.uniform(-1.6, 1.6), R.uniform(.8, 1.35)), (.42, .5, .16)) for _ in range(14)], .07, 2, 'moss'); o.data.materials.append(V); T = empty(); tree((2.4, 11, 0), 6.5, T, 7, '#5aa33a'); tree((-1.2, 24, 0), 8, T, 2, '#6ab83e')
def bubble(s, col, tc='#ffffff', size=.115):
    g = empty(); w = len(s) * size * .78 + .22; box((w, .02, size * 1.9), (0, 0, 0), mat('b' + col, col, .5, emit=.35), parent=g, bevel=.06); text(s, size, (0, -.018, 0), mat('bt' + tc, tc, .5, emit=.5), parent=g); return g

# ---------- shots ----------
def s_hold():
    """A boy hugging a jar of light that is about to burst, alone in an overgrown street."""
    overgrown(); p = sam('wow'); p['root'].rotation_euler.z = pi - .18; j = Jar(.60, p['body'], cracks=True, power=30); area((-1.6, -3, 2.0), (0, 0, .9), 1.4, 60, '#ffe6c8'); cam = Cam(36, 7)
    def f(t, D): q = .006 * (1 + 2.2 * t / D); hug(p, j, t); j.root.location.x += q * math.sin(t * 70); j.root.location.z += q * math.cos(t * 61); j.fill(.98, t); j.crack(.15 + .55 * t / D); p['head'].rotation_euler = (-.24, .05 * math.sin(t * 9), .12 * math.sin(t * 2)); p['body'].rotation_euler = (.0, .02 * math.sin(t * 50), 0); blink_p(p, t, (.9, 2.1)); cam.put(lerp((.25, -2.9, 1.10), (.05, -2.2, 1.0), ease(t / D)), (0, .1, .86), (0, -.2, .9), .012, t * 2)
    return f
def s_crack():
    """The cracks race across the glass."""
    overgrown(); p = sam('wow'); p['root'].rotation_euler.z = pi; j = Jar(.60, p['body'], cracks=True, power=24); area((-1.2, -2.2, 1.6), (0, 0, .8), 1, 26, '#ffe6c8'); cam = Cam(50, 5)
    def f(t, D): k = .5 + .5 * sum(ease((t - a) / .12) for a in (.1, .6, 1.05, 1.5)) / 4; hit = max(math.exp(-max(0, t - a) * 12) * (t > a) for a in (.1, .6, 1.05, 1.5)); hug(p, j, t); j.root.location.x += .008 * math.sin(t * 73) + .01 * hit; j.fill(.98 , t); j.l.data.energy *= 1 + hit; j.crack(k); p['head'].rotation_euler = (-.30, 0, .1 * math.sin(t * 12)); blink_p(p, t, (.3, 1.5)); cam.put(lerp((.35, -1.9, .95), (-.15, -1.45, .88), ease(t / D)), (0, -.05, .83), (0, -.38, .78), .012 + .03 * hit, t * 4)
    return f
def s_want():
    """One finger up. Just one."""
    room(); bed(); p = sam('happy', True); p['root'].location = (.0, .1, 0); p['root'].rotation_euler.z = pi - .1; c, H = clock((.78, 1.44, 1.78)); ball((.017, .02, .06), (.012, .01, -.33), p['skin'], p['elbows'][0], seg=14); cam = Cam(38, 6)
    def f(t, D): k = ease(t / .3); arm(p, 0, 2.3 * k, -.45 * k, .35 * k); arm(p, 1, .1, .1, .2); p['head'].rotation_euler = (-.05, .10 * math.sin(t * 3), .1); H[0].rotation_euler.y = 2 * pi * 8.1 / 12; H[1].rotation_euler.y = 2 * pi * (.05 + t * .004); blink_p(p, t, (.9,)); cam.put(lerp((.2, -2.7, 1.2), (.12, -2.3, 1.15), ease(t / D)), (.08, .2, 1.0), (0, .1, 1.1), .006, t)
    return f
def s_late():
    """The bus leaves without him."""
    street(); b = bus(); p = sam('wow', True); area((-2, -6, 2.4), (.6, 0, .8), 2, 90, '#fff0dc'); cam = Cam(30); m = soft('#d8d0c4', .5, .2); S = [nosh(ball(.3, (0, 0, -9), m, seg=16)) for _ in range(9)]
    def f(t, D):
        y = 1.9 * t; b.location = (-1.2, 8.5 + 3.4 * t + 1.2 * t * t, .03 * math.sin(t * 22)); dz = walk(p, t, 5.2, .95, False); p['root'].location = (.75, y, dz + .05 * abs(math.sin(t * 16))); p['root'].rotation_euler.z = .12; arm(p, 0, 2.7 + .35 * math.sin(t * 15), -.3, .2); arm(p, 1, 1.0 * math.sin(t * 16), .1, 1.2); p['body'].rotation_euler.x = -.14
        for i, o in enumerate(S): u = (t * 1.3 + i / 9) % 1; o.location = (-1.9 + .2 * math.sin(i * 5), b.location.y - 4.8 - 1.6 * u, .4 + .5 * u); o.scale = (.3 + 1.5 * u,) * 3
        cam.put((2.0, y - 4.2, 1.25), (-.25, y + 4, 1.25), None, .03, t * 4)
    return f
def planet(r=1.1, loc=(0, 0, 0)):
    stars(k=1.0); E, o = globe(r, .4, .3, 0); E.location = loc; sun((.9, 0, .5), 4.2, '#fff0d6', .012); sun((1.0, 0, -1.2), 1.3, '#8fc0ff', .1); return E
def s_ask():
    """Standing on top of the world with a megaphone."""
    E = planet(2.2, (0, 0, -2.2)); p = sam('wow', True); p['root'].rotation_euler.z = pi - .55; M = empty(); lathe([(.035, 0), (.05, .10), (.15, .34), (.14, .34), (.045, .10)], mat('meg', '#ff5a3c', .35, coat=.6), parent=M, seg=32); cyl(.045, .05, (0, 0, 0), mat('meg2', '#ffffff', .4), parent=M); R_ = [nosh(_torus(1, .02, (0, 0, -60), mat('ringm', '#ffe08a', .4, emit=4))) for _ in range(4)]; area((-1.8, -3, 2.2), (0, 0, .9), 1.4, 75, '#ffe9d0'); cam = Cam(32)
    def f(t, D):
        E.rotation_euler = (-.9, 0, .3 * t); h = .04 * abs(math.sin(t * 10)); p['root'].location = (0, 0, h); arm(p, 0, 1.85, -.1, .95); arm(p, 1, 2.2 + .3 * math.sin(t * 9), -.6, .3); p['head'].rotation_euler = (.12, 0, 0); bpy.context.view_layer.update(); mo = p['head'].matrix_world @ Vector((0, .20, .075)); d = (p['head'].matrix_world.to_3x3() @ Vector((0, 1, .12))).normalized(); q = d.to_track_quat('Z', 'Y'); M.location = mo; M.rotation_mode = 'QUATERNION'; M.rotation_quaternion = q; M.scale = (1 + .06 * math.sin(t * 30),) * 3
        for i, o in enumerate(R_): u = (t * 1.5 + i / 4) % 1; o.location = mo + d * (.38 + 1.3 * u); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q; o.scale = (.16 + .5 * u, .16 + .5 * u, 1 - u + .01)
        cam.put(lerp((.3, -3.1, 1.25), (.1, -5.2, 1.5), ease(t / D)), lerp((.0, 0, .82), (0, 0, .35), ease(t / D)), None, .012, t)
    return f
def s_missit():
    """Empty jar held out. A shrug. Who would miss it?"""
    E = planet(2.2, (0, 0, -2.2)); p = sam('happy', True); p['root'].rotation_euler.z = pi - .1; j = Jar(.50); j.fill(0); j.lid.location = (.0, 0, -9); area((-1.8, -3, 2.2), (0, 0, .9), 1.4, 75, '#ffe9d0'); S = Specks(1, .035); L_ = pt((0, 0, -9), 3, '#ffc860', .05); cam = Cam(38, 7)
    def f(t, D):
        E.rotation_euler = (-.9, 0, .8 + .12 * t); k = ease((t - .9) / .25) * (1 - ease((t - 1.6) / .3)); p['body'].location.z = .86 + .02 * k; j.root.location = (0, -.30, .60 + .03 * math.sin(t * 5)); [arm(p, i, 1.0, -.02 + .12 * k, .60) for i in (0, 1)]; p['head'].rotation_euler = (-.05 + .02 * k, .22 * k, .12 * math.sin(t * 2)); blink_p(p, t, (.5, 1.5)); u = max(0, min(1, (t - .85) / .7)); q = (.5 - .5 * u, -.30, 1.9 - 1.15 * u + .1 * math.sin(u * 9)); S.put(0, q if t > .85 else (0, 0, -60), 1); L_.location = q if t > .85 else (0, 0, -9); cam.put(lerp((.2, -3.0, 1.2), (.1, -2.5, 1.15), ease(t / D)), (.02, -.1, .92), (0, -.2, 1), .006, t)
    return f
def s_yes():
    """Eight billion lights leave the ground and stream into one jar above the Earth."""
    E = planet(1.25, (0, 0, -.55)); R = random.Random(3); j = Jar(.95, power=24); j.root.location = (0, -.15, .92); j.lid.location = (0, 0, -99); N = 420; m = mat('spk', '#ffdc6a', .3, emit=12); pr = ball(.011, (0, 0, 0), m, seg=8); P = []
    for i in range(N):
        a, z = R.uniform(0, 2 * pi), R.uniform(-.75, .97); q = math.sqrt(1 - z * z); o = bpy.data.objects.new('s', pr.data); bpy.context.collection.objects.link(o); o.visible_shadow = False; P.append((o, Vector((q * math.cos(a), q * math.sin(a), z)), R.uniform(0, 2.3), R.uniform(-1, 1)))
    pr.hide_render = True; cam = Cam(30)
    def f(t, D):
        E.rotation_euler = (.25, 0, .35 * t); top = Vector((0, -.15, 1.82))
        for o, n, t0, w in P:
            u = (t - t0) / 1.0; s = n * 1.27 + Vector((0, 0, -.55)); u = max(0, min(1, u)); e = u * u * (3 - 2 * u); c = n * 2.0 + Vector((.3 * w, 0, .3)); A = s.lerp(c, e); B = c.lerp(top, e); q = A.lerp(B, e); o.location = q if u < 1 else (0, 0, -60); o.scale = (.6 + 1.0 * math.sin(pi * max(.12, min(1, u))),) * 3
        j.fill(max(.02, ease((t - .6) / 2.6)), t); cam.put(lerp((.5, -4.6, 1.2), (-.2, -6.0, 1.2), ease(t / D)), lerp((0, 0, .45), (0, 0, .40), t / D), None, .01, t)
    return f
def s_full():
    """He shuts the lid on two hundred and sixty years."""
    room(); bed(); p = sam('wow'); p['root'].rotation_euler.z = pi - .1; p['root'].location = (0, .35, 0); tb = mat('tbl', '#c9853f', .5, bump=.3, bump_scale=6); cyl(.36, .05, (0, -.28, .36), tb); cyl(.05, .34, (0, -.28, .17), tb); j = Jar(.54, power=28); j.root.location = (0, -.28, .385); cam = Cam(36, 6); S = Specks(5, .022)
    def f(t, D):
        k = ease((t - .25) / .25); j.fill(.98, t); j.lid.location.z = lerp(1.35, .93, k); j.lid.rotation_euler.z = 5 * ease((t - .5) / .5); [arm(p, i, lerp(1.7, 1.2, k), -.1, .35) for i in (0, 1)]; h = .06 * abs(math.sin((t - .9) * 9)) * (t > .9); p['root'].location.z = h; p['head'].rotation_euler = (-.16, .05 * math.sin(t * 7), 0); blink_p(p, t, (1.0,)); [S.put(i, (.34 * math.cos(t * 2 + i * 1.26), -.28 + .34 * math.sin(t * 2 + i * 1.26), .8 + .25 * math.sin(t * 1.5 + i * 2)), .8) for i in range(5)]; cam.put(lerp((.2, -3.1, 1.25), (.1, -2.5, 1.15), ease(t / D)), (0, 0, .98), (0, -.2, .95), .006, t)
    return f
def s_piano():
    """Piano, very fast."""
    room(); K = mat('pno', '#2a1a14', .15, coat=1); box((1.5, .42, 1.15), (0, .95, .58), K, bevel=.03); box((1.5, .30, .07), (0, .62, .62), K, bevel=.02); W = mat('kyw', '#fffdf4', .25, coat=.5); B = mat('kyb', '#101014', .2, coat=.6); ky = [box((.050, .22, .025), (-.68 + i * .0545, .58, .665), W, bevel=.004) for i in range(26)]; [box((.028, .13, .03), (-.653 + i * .0545, .63, .69), B, bevel=.004) for i in range(25) if i % 7 not in (2, 6)]; box((.6, .02, .34), (0, .72, 1.02), mat('sheet', '#fffdf4', .8), (-.2, 0, 0)); N = mat('note', '#ffcf3a', .4, emit=1.6); NT = []
    for i in range(7): g = empty(); ball((.055, .03, .042), (0, 0, 0), N, g, seg=16); cyl(.009, .19, (.045, 0, .09), N, parent=g); box((.06, .012, .03), (.07, 0, .17), N, (0, .5, 0), g); NT.append(g)
    st = mat('stool', '#c9853f', .5); cyl(.20, .05, (.0, .05, .42), st); cyl(.04, .42, (0, .05, .21), st); p = sam('happy'); p['root'].location = (0, .05, -.155); p['root'].rotation_euler.z = 0; sit(p, .15); cam = Cam(32, 9); j = Jar(.40, power=7); j.root.location = (.52, .95, 1.155)
    def f(t, D):
        for i in (0, 1): arm(p, i, 1.15 + .14 * math.sin(t * 34 + i * 2), .05 + .28 * math.sin(t * 9 + i * 2), .42)
        p['body'].rotation_euler = (-.05 + .08 * math.sin(t * 17), .12 * math.sin(t * 8.5), 0); p['head'].rotation_euler = (.1 * math.sin(t * 17), 0, -.5 + .3 * math.sin(t * 8)); [setattr(k.location, 'z', .665 - .012 * (math.sin(t * 31 + i * 2.1) > .5)) for i, k in enumerate(ky)]; j.fill(.9, t)
        for i, g in enumerate(NT): u = (t * .9 + i / 7) % 1; g.location = (-.65 + .22 * i + .08 * math.sin(t * 6 + i), .55, 1.05 + 1.0 * u); g.rotation_euler.y = .3 * math.sin(t * 7 + i); g.scale = (math.sin(pi * u) * 1.3 + .01,) * 3
        cam.put(lerp((1.5, -1.45, 1.75), (1.25, -1.25, 1.65), ease(t / D)), (0, .55, .95), (0, .2, 1), .01, t * 3)
    return f
def s_talk():
    """Forty languages at once."""
    room(False); p = sam('wow'); p['root'].rotation_euler.z = pi; B = [(bubble(s, c), q) for s, c, q in (('HOLA', '#e8433b', (-.40, .25, 1.55)), ('CIAO', '#35a862', (.42, .3, 1.46)), ('SALUT', '#3f6fe0', (.34, .32, 1.80)), ('HALLO', '#e08a1c', (-.34, .35, 1.83)), ('OLÁ', '#1f9f8a', (-.50, .2, 1.20)), ('HEJ', '#8a4ad0', (.50, .2, 1.12)), ('MERHABA', '#d0407a', (.0, .4, 2.06)))]; cam = Cam(36, 8)
    def f(t, D):
        for i, (g, q) in enumerate(B): u = (t - .05 - .15 * i) / .14; k = max(.001, ease(u) * (1 + .25 * math.exp(-max(0, u - 1) * 1.2) * math.sin(u * 6))); g.scale = (k,) * 3; g.location = (q[0], q[1] - .5, q[2] + .02 * math.sin(t * 6 + i)); g.rotation_euler.y = .06 * math.sin(t * 5 + i * 2)
        arm(p, 0, 1.3 + .5 * math.sin(t * 15), -.5, .5); arm(p, 1, 1.3 - .5 * math.sin(t * 15), -.5, .5); p['head'].rotation_euler = (.06 * math.sin(t * 30), .08 * math.sin(t * 9), .35 * math.sin(t * 9)); cam.put(lerp((.1, -3.1, 1.45), (0, -2.85, 1.42), t / D), (0, 0, 1.30), (0, -.2, 1.2), .008, t)
    return f
def s_books():
    """The whole library: a boy on top of a tower of books."""
    sky(*GOLD, .8); area((-2, -3, 3.4), (0, 0, 1.6), 2, 300, '#ffe2b8'); area((2.4, -1, 1.5), (0, 1, 1.2), 1.5, 90, '#ffd090'); box((9, 9, .1), (0, 0, -.05), mat('lf2', '#8a5530', .35, bump=.25, bump_scale=5, coat=.3)); w = mat('case', '#7a4524', .5, bump=.3, bump_scale=6, vary=.15); R = random.Random(5); C_ = ('#c8402f', '#2f6fb0', '#e0a02c', '#3f8f5a', '#7a4a9a', '#e8dcc0', '#d0607a'); IT = {c: [] for c in C_}
    for x0 in (-1.75, 0, 1.75):
        box((.08, .5, 5.2), (x0 - .87, 1.9, 2.6), w); box((1.7, .06, 5.2), (x0, 2.14, 2.6), w)
        for s in range(11):
            box((1.7, .46, .05), (x0, 1.9, s * .47), w); x = x0 - .79
            while x < x0 + .74: b = R.uniform(.045, .09); h = R.uniform(.28, .39); IT[R.choice(C_)].append(((b * .94, .3, h), (x + b / 2, 1.82, s * .47 + .03 + h / 2))); x += b
    box((.08, .5, 5.2), (2.62, 1.9, 2.6), w); MB = {c: mat('bk' + c, c, .6, bump=.2, bump_scale=30) for c in C_}; [boxes(v, MB[c]) for c, v in IT.items()]; pg = mat('pages', '#fbf3dc', .8)
    def book(c, loc, yaw=0, s=1, par=None): g = empty(loc, par); g.rotation_euler.z = yaw; g.scale = (s,) * 3; [box((.40, .30, .012), (0, 0, z), MB[c], parent=g, bevel=.003) for z in (-.036, .036)]; box((.38, .28, .062), (.005, 0, 0), pg, parent=g); box((.012, .30, .084), (-.20, 0, 0), MB[c], parent=g); return g
    for q in ((0, .3, 11), (-.75, .5, 8), (.8, .6, 6), (.55, -.25, 3), (-.55, -.2, 4)): [book(C_[(i * 3 + int(q[0] * 9)) % 7], (q[0] + R.uniform(-.04, .04), q[1], .045 + i * .088), R.uniform(-.35, .35), 1.05) for i in range(q[2])]
    p = sam('happy'); p['root'].location = (0, .22, .37); p['root'].rotation_euler.z = pi; sit(p, .16, -1.3, 1.5); hb = empty(); l = book('#c8402f', (-.155, 0, 0), 0, .8, hb); r = book('#c8402f', (.155, 0, 0), 0, .8, hb); l.rotation_euler = (0, .25, 0); r.rotation_euler = (0, -.25, 0); FL = [(book(C_[i], (0, 0, -9)), i * .2) for i in range(6)]; cam = Cam(33, 8)
    def f(t, D):
        bpy.context.view_layer.update(); hb.location = (0, -.20, 1.13); hb.rotation_euler = (.85, 0, 0); [arm(p, i, 1.0, .02, .65) for i in (0, 1)]; p['head'].rotation_euler = (-.22, 0, .45 * math.sin(t * 20)); blink_p(p, t, (.7,))
        for g, t0 in FL: u = (t - t0) / .55; g.location = (-.2 - 1.3 * u, -.1 - .3 * u, 1.2 + 1.9 * u - 2.3 * u * u) if 0 < u < 1.15 else (0, 0, -9); g.rotation_euler = (5 * u, 3 * u, 2 * u)
        cam.put(lerp((.35, -3.5, 1.5), (.1, -3.0, 1.45), ease(t / D)), (0, .2, 1.12), (0, 0, 1.2), .008, t)
    return f
def s_gone():
    """He runs out to show somebody. There is nobody."""
    overgrown(); p = sam('sad'); area((-1.6, -3, 2.0), (0, 0, .9), 1.4, 55, '#ffe6c8'); j = Jar(.60, p['body'], power=16); G = mat('medal', '#ffc32e', .2, 1); tube([(-.07, .10, .50), (-.03, .135, .36), (0, .145, .30)], .012, mat('rib', '#e8433b', .7), p['body']); tube([(.07, .10, .50), (.03, .135, .36), (0, .145, .30)], .012, mat('rib', '#e8433b', .7), p['body']); cam = Cam(30)
    def f(t, D):
        hug(p, j, t); j.fill(.97, t); p['root'].location = (.1, 0, 0); p['root'].rotation_euler.z = pi - .15; k = ease((t - .5) / .3) - ease((t - 1.1) / .35) * 2 + ease((t - 2.0) / .4); p['head'].rotation_euler = (-.05 - .30 * ease((t - 2.2) / .5), 0, .75 * k); blink_p(p, t, (.45, 1.1, 2.2)); e = ease(t / (D - .1)); cam.put(lerp((.15, -2.5, 1.15), (.6, -8.5, 3.4), e), lerp((.05, 0, .95), (0, 5, 1.6), e), None, .008, t)
    return f
def s_smash():
    """He lifts it over his head and lets go."""
    overgrown(); p = sam('happy'); p['root'].rotation_euler.z = pi - .2; area((-1.6, -3, 2.0), (0, 0, .9), 1.4, 60, '#ffe6c8'); j = Jar(.60, cracks=True, power=26); S = Specks(90, .022, 14); R = random.Random(2); V = [Vector((R.gauss(0, 1), R.gauss(0, .8), R.uniform(.5, 3.4))) for _ in range(90)]; gm = jarglass(); SH = [(nosh(box((R.uniform(.04, .12), .008, R.uniform(.04, .12)), (0, 0, -60), gm)), Vector((R.uniform(-1.6, 1.6), R.uniform(-1.4, .6), R.uniform(.8, 2.6)))) for _ in range(26)]; rg = [nosh(_torus(1, .035, (0, 0, -60), mat('ringm', '#ffe08a', .4, emit=6)))]; L_ = pt((0, -.6, .3), 0, '#ffcf70', .3); cam = Cam(31)
    def f(t, D):
        up = ease(t / .32); dn = ease((t - .42) / .14); hit = .56; u = t - hit; [arm(p, i, lerp(lerp(1.05, 2.9, up), .9, dn), -.05, .2) for i in (0, 1)]; p['body'].rotation_euler.x = .12 * up - .45 * dn * (1 - ease((u - .2) / .4)); p['root'].location.z = .10 * up * (1 - dn); p['head'].rotation_euler = (.1 * up - .15 * dn + .35 * ease((u - .25) / .3), 0, 0); a = lerp((0, -.28, .62), (.0, -.05, 1.52), up); j.root.location = lerp(a, (.0, -.62, .0), dn) if u < 0 else (0, 0, -60); j.fill(.98, t); j.crack(.9); L_.data.energy = 120 * math.exp(-max(0, u) * 2.5) * (u > 0)
        for i, v in enumerate(V): S.put(i, (v.x * (.25 + 1.2 * u), -.62 + v.y * (.25 + 1.2 * u), .15 + v.z * (u * 1.7) + .2 * math.sin(u * 7 + i) * u), .7 + .6 * (i % 3)) if u > 0 else S.hide(i)
        for i, (o, v) in enumerate(SH): z = .15 + v.z * u - 4.9 * u * u; o.location = (v.x * u, -.62 + v.y * u, max(.02, z)) if u > 0 else (0, 0, -60); o.rotation_euler = (9 * u + i, 7 * u * (z > .02), i)
        q = max(0, u) * 5.5; rg[0].location = (0, -.62, .05) if u > 0 else (0, 0, -60); rg[0].scale = (.1 + q, .1 + q, max(.01, 1 - u * 1.5)); cam.put(lerp((.3, -3.7, 1.0), (.2, -4.3, .9), ease(t / D)), lerp((0, -.1, .98), (0, 0, 1.30), ease((t - .6) / .6)), None, .01 + .12 * math.exp(-max(0, u) * 7) * (u > 0), t * 6)
    return f
def s_home():
    """Every second finds its way back to the ground."""
    E = planet(1.7, (0, 0, 0)); R = random.Random(8); N = 460; m = mat('spk', '#ffdc6a', .3, emit=12); pr = ball(.014, (0, 0, 0), m, seg=8); pr.hide_render = True; P = []; top = Vector((.3, -1.5, .9))
    for i in range(N): a, z = R.uniform(pi, 2 * pi), R.uniform(-.95, .95); q = math.sqrt(1 - z * z); o = bpy.data.objects.new('s', pr.data); bpy.context.collection.objects.link(o); o.visible_shadow = False; P.append((o, Vector((q * math.cos(a), q * math.sin(a), z)), R.uniform(0, .45)))
    L_ = pt(tuple(top * 1.2), 60, '#ffcf70', .2); cam = Cam(30)
    def f(t, D):
        E.rotation_euler = (.25, 0, .5 + .3 * t); L_.data.energy = 70 * math.exp(-t * 2.5)
        for o, n, t0 in P: u = max(0, min(1, (t - t0) / 1.05)); e = ease(u); c = (top + n * 1.7).normalized() * 2.9; A = top.lerp(c, e); B = c.lerp(n * 1.71, e); o.location = A.lerp(B, e); o.scale = (1.1 - .3 * e + .5 * (u >= 1) * math.exp(-max(0, t - t0 - 1.05) * 5),) * 3
        cam.put(lerp((.9, -5.2, 1.4), (.1, -6.6, .8), ease(t / D)), (0, 0, .15), None, .012, t)
    return f
def s_bus():
    """One more second: her hand gets to the door."""
    street(); b = bus(); b.rotation_euler.z = 0; p = person(skin='#8a5a3c', hair='#1d1310', shirt='#e0407a', pants='#2f3a55', style='bun', face='happy', scale=.95, head=1.3); lids(p); stand(p); box((.34, .12, .26), (-.03, 0, -.44), mat('hbag', '#ffb02e', .5, coat=.3), parent=p['elbows'][1], bevel=.04); D_ = empty((1.27, .9, 0)); gl = mat('dgl', '#9fd0e8', .1, coat=1); [box((.05, .95, 2.0), (0, 0, 1.5), mat('dfr', '#20242a', .5), parent=D_), box((.06, .75, 1.7), (.01, 0, 1.55), mat('din', '#fff0c0', .5, emit=1.2), parent=D_)]; dr = empty((.06, .48, 0), D_); box((.05, .80, 1.84), (0, -.48, 1.5), gl, parent=dr, bevel=.02); [box(q, l, mat('dfr', '#20242a', .5), parent=dr) for q, l in (((.07, .95, .09), (0, -.48, .54)), ((.07, .95, .09), (0, -.48, 2.46)), ((.07, .09, 2.0), (0, -.04, 1.5)), ((.07, .09, 2.0), (0, -.91, 1.5)))]; S = Specks(1, .05); L_ = pt((0, 0, -9), 8, '#ffc860', .08); area((4.5, -3, 2.6), (2, 1, 1), 1.8, 90, '#fff0dc'); cam = Cam(30)
    def f(t, D):
        u = min(1, t / 1.25); y = lerp(-3.2, .75, ease(u) * .5 + u * .5); run_ = 1 - ease((t - 1.15) / .15); dz = walk(p, t, 5.0, .85 * run_, False); p['root'].location = (lerp(2.3, 1.95, ease(u)), y, dz + .05 * run_ * abs(math.sin(t * 16)) + .2 * 0); p['root'].rotation_euler.z = lerp(.05, pi / 2, ease((t - 1.15) / .2)) ; arm(p, 0, lerp(1.3, 1.6, ease(u)), .0, .15); arm(p, 1, -.6 + .7 * math.sin(t * 16) * run_, .2, .3); ha = 1 - ease((t - .5) / .5) * .75 + .9 * ease((t - 1.3) / .2); dr.rotation_euler.z = 1.45 * min(1, max(.25, ha)); p['head'].rotation_euler = (0, 0, 0); q = ease(t / .9); S.put(0, lerp((3.4, -.5, 3.6), (1.5, .6, 1.5), q) if t < 1.15 else (1.5, .6, 1.5 + (t - 1.15)), 1 if t < 1.15 else max(.01, 1 - (t - 1.15) * 4)); L_.location = S.o[0][0].location; cam.put(lerp((5.2, -3.4, 1.6), (4.6, -2.3, 1.5), ease(t / D)), lerp((1.8, -1.2, 1.25), (1.5, .7, 1.3), ease(u)), None, .015, t * 2)
    return f
def s_goal():
    """Fingertips to the ball."""
    from ball import field; field(5, True, 5.0, (.80, 0, .65), '#4fae3c'); W = mat('post', '#ffffff', .3, coat=.6); [cyl(.06, 2.3, (x, 1.2, 1.15), W) for x in (-2.6, 2.6)]; cyl(.06, 5.3, (0, 1.2, 2.3), W, rot=(0, pi / 2, 0)); N = mat('net', '#f4f6f8', .8); [cyl(.007, 2.3, (-2.6 + i * .2, 2.2, 1.15), N, smooth=False) for i in range(27)]; [cyl(.007, 5.2, (0, 2.2, .1 + i * .2), N, rot=(0, pi / 2, 0), smooth=False) for i in range(12)]
    p = person(skin='#e0a882', hair='#20160f', shirt='#ffd21f', pants='#20242a', style='short', face='wow', scale=.95, head=1.25); gv = mat('glove', '#ff5a2a', .6); [ball((.065, .05, .095), (0, .01, -.28), gv, e) for e in p['elbows']]; b = empty(); ball(.13, (0, 0, 0), mat('sbal', '#ffffff', .3, coat=.5), b); R = random.Random(1); [cyl(.05, .012, tuple(Vector(v).normalized() * .127), mat('sbk2', '#14161c', .4), parent=b, rot=tuple(Vector(v).to_track_quat('Z', 'Y').to_euler())) for v in ((1, 0, .6), (-1, 0, .6), (1, 0, -.6), (-1, 0, -.6), (0, .6, 1), (0, -.6, 1), (0, .6, -1), (0, -.6, -1), (.6, 1, 0), (-.6, 1, 0), (.6, -1, 0), (-.6, -1, 0))]; S = Specks(1, .05); L_ = pt((0, 0, -9), 8, '#ffc860', .08); area((-2.6, -4, 2.6), (0, .6, 1.1), 1.8, 130, '#fff0dc'); cam = Cam(31)
    def f(t, D):
        th = 1.05; u = max(0, min(1, t / th)); k = ease((t - .15) / .85); g = max(0, t - th); G = Vector((1.55, .75, 1.72)); B0 = Vector((-.8, -7, .3)); q = B0.lerp(G, u) + Vector((0, 0, .7 * math.sin(pi * u))) if g <= 0 else G + Vector((1.3 * g, -1.2 * g, 1.1 * g - 2.5 * g * g)); b.location = (q.x, q.y, max(.13, q.z)); b.rotation_euler = (9 * t, 4 * t, 0)
        fall = ease((t - 1.35) / .5); r = lerp(0, 1.12, k); base = lerp((-.55, .8, 0), (.05, .8, .62), k); p['root'].rotation_euler = (0, -r - .35 * fall, pi); p['root'].location = (base[0] + .5 * fall, base[1], base[2] - .30 * fall); arm(p, 1, 2.75 * max(.2, k), -.0, .05); arm(p, 0, 2.3 * k, .1, .3); p['legs'][0].rotation_euler.x = .5 * k; p['knees'][0].rotation_euler.x = -1.1 * k; p['legs'][1].rotation_euler.x = -.2 * k; s = ease(t / .85); S.put(0, lerp((-1.4, -1, 3.3), (1.2, .6, 1.66), s), 1 if t < th else .001); L_.location = S.o[0][0].location; cam.put(lerp((-.5, -4.7, 1.1), (.4, -4.2, 1.2), ease(t / D)), lerp((-.1, .8, 1.15), (.55, .8, 1.2), ease(t / th)), None, .02 + .05 * math.exp(-g * 8) * (g > 0), t * 3)
    return f
def s_dad():
    """The door stops just long enough."""
    sky(*DAY, .95); sun((.80, 0, .55), 4.8, '#fff1d6', .01); W = mat('hw', '#f4d9a6', .9, bump=.25, bump_scale=6, vary=.08); T = mat('tr', '#fffaf0', .5); box((1.45, .2, 3.9), (.025, 1.3, 4.69), W); box((5.3, .2, 6.6), (-3.35, 1.3, 3.3), W); box((6, .2, 6.6), (3.75, 1.3, 3.3), W); [box((.10, .26, 2.75), (x, 1.24, 1.38), T, bevel=.01) for x in (-.70, .75)]; box((1.6, .26, .10), (.02, 1.24, 2.74), T, bevel=.01); box((6, .1, 3.4), (0, 3.2, 1.6), mat('hall', '#ffcf8a', .8, emit=.55)); box((1.6, 2, .06), (0, 2.2, .0), mat('hallf', '#b9794a', .5)); pt((0, 2.2, 2.1), 30, '#ffdca0', .2); box((3, 1.3, .2), (0, .55, -.1), mat('step', '#cfc6b6', .8, bump=.3, bump_scale=7), bevel=.03); box((14, 9, .1), (0, -4, -.25), mat('lawn2', '#6ab83c', .9, bump=.9, bump_scale=3, vary=.3)); box((1.6, 8, .06), (0, -4, -.18), mat('path', '#d9cfbd', .85, bump=.3, bump_scale=7))
    dr = empty((-.64, 1.25, 0)); dm = mat('door2', '#2f7f8a', .35, coat=.6); box((1.33, .07, 2.66), (.665, 0, 1.34), dm, parent=dr, bevel=.015); [box((.48, .03, .85), (.36 + i * .60, -.04, .75 + k * 1.15), mat('door3', '#3a95a2', .35, coat=.6), parent=dr, bevel=.02) for i in (0, 1) for k in (0, 1)]; ball(.045, (1.22, -.09, 1.2), mat('knb', '#ffc32e', .2, 1), dr); [ball((.35, .35, .38), (x, .75, .62), mat('bush', '#4b9636', .9, bump=1, bump_scale=8, vary=.4)) for x in (-1.25, 1.3)]; [lathe([(0, 0), (.2, 0), (.27, .34), (.24, .34), (0, .3)], mat('pot', '#d0643c', .7), (x, .75, 0)) for x in (-1.25, 1.3)]
    d = person(skin='#c98a62', hair='#2a1710', shirt='#5a78b8', pants='#39404e', style='short', face='happy', stache='#2a1710', scale=.98, head=1.25, collar='#ffffff'); lids(d); stand(d); box((.13, .38, .28), (0, .0, -.43), mat('case2', '#8a4a24', .4, coat=.4), parent=d['elbows'][0], bevel=.03); c = person(skin='#d29a70', hair='#2a1710', shirt='#ff8fb0', pants='#7a5ac8', style='long', face='happy', scale=.56, head=1.55); lids(c); stand(c); S = Specks(1, .045); L_ = pt((0, 0, -9), 8, '#ffc860', .08); H = empty(); hm = mat('heart', '#ff3b6a', .3, coat=.6, emit=.8); o = blob([((-.07, 0, .05), (.10, .05, .09)), ((.07, 0, .05), (.10, .05, .09)), ((0, 0, -.05), (.075, .045, .09)), ((0, 0, -.11), (.035, .04, .05)), ((-.045, 0, 0), (.08, .045, .08)), ((.045, 0, 0), (.08, .045, .08))], .012, 4, 'heart'); o.data.materials.append(hm); o.parent = H; area((-2.4, -3.4, 2.4), (0, .8, 1.1), 1.7, 85, '#fff0dc'); cam = Cam(34, 9)
    def f(t, D):
        s = ease(t / .7); stop = .7; a = lerp(1.45, .62, ease(t / .65)) if t < 2.9 else lerp(.62, 0, ease((t - 2.9) / .45)); dr.rotation_euler.z = a + .35 * 0; k = ease((t - .75) / .35); d['root'].location = (lerp(.45, .52, k), .10, 0); d['root'].rotation_euler.z = lerp(pi + .2, .55, k); arm(d, 1, .2 + 2.0 * k, -.45 * k, .5 + .25 * math.sin(t * 12) * k); d['head'].rotation_euler = (-.12 * k, 0, 0); blink_p(d, t, (.7, 1.9)); c['root'].location = (.32, 1.55, .03 + .05 * abs(math.sin(t * 9)) * k); c['root'].rotation_euler.z = pi - .1; arm(c, 0, 2.5 + .35 * math.sin(t * 13), -.45, .2); blink_p(c, t, (1.3,)); S.put(0, lerp((-1.5, -1.4, 3.0), (-.1, .9, 1.35), s), 1 if t < stop else max(.001, 1 - (t - stop) * 4)); L_.location = S.o[0][0].location; h = ease((t - 1.15) / .2); H.location = (-.12 + .03 * math.sin(t * 5), .35, 1.75 + .32 * max(0, t - 1.15)); H.scale = (max(.001, h * (1.1 + .12 * math.sin(t * 10))),) * 3; cam.put(lerp((-.55, -3.9, 1.35), (-.35, -3.2, 1.35), ease(t / D)), (.14, .8, 1.22), (.1, .6, 1.3), .007, t)
    return f
def s_school():
    """Late again, and delighted."""
    street(); p = sam('happy', True); S = Specks(1, .03); area((-2, -3, 2.2), (0, 0, .9), 1.6, 75, '#fff0dc'); N = [kit2_n(x, y, i) for i, (x, y) in enumerate(((-5.3, 7), (5.3, 12), (-5.4, 18)))]; cam = Cam(33)
    def f(t, D):
        y = -2.3 * t; dz = walk(p, t, 4.6, .85, False); h = .26 * max(0, math.sin((t - 1.9) * 6.2)) * (1.9 < t < 2.41); p['root'].location = (.0 + .15 * math.sin(t * 2), 22 + y, dz + .07 * abs(math.sin(t * 14.5)) + h); p['root'].rotation_euler.z = pi + .10 * math.sin(t * 2); arm(p, 0, 2.5 + .4 * math.sin(t * 14), -.5, .1); arm(p, 1, 2.5 - .4 * math.sin(t * 14), -.5, .1); p['head'].rotation_euler = (.10, .12 * math.sin(t * 7), .1 * math.sin(t * 3)); S.put(0, (.5 * math.cos(t * 5), 22 + y + .5 * math.sin(t * 5), 1.35 + .1 * math.sin(t * 7)), 1); blink_p(p, t, (1.1, 2.6)); e = ease(t / D); cam.put((.5, 22 + y - lerp(3.9, 3.2, e), lerp(.75, 1.1, e)), (.03, 22 + y, .92), None, .02, t * 3)
        for i, n in enumerate(N): arm(n, 0, 2.5 + .3 * math.sin(t * 9 + i), -.4, .2)
    return f
def kit2_n(x, y, i): c = [dict(skin='#8a5a3c', hair='#15100e', shirt='#ffb02e', style='curly'), dict(skin='#e0a882', hair='#d9d9dc', shirt='#5aa33a', style='bun'), dict(skin='#c98a62', hair='#2a1710', shirt='#8a4ad0', style='short')][i]; n = person(**c, pants='#39404e', face='happy', scale=.95); stand(n); n['root'].location = (x, y, .17); n['root'].rotation_euler.z = pi / 2 if x > 0 else -pi / 2; return n
def s_you():
    """A small jar, held out to the viewer."""
    room(); bed(); p = sam('happy', True); p['root'].location = (0, .2, 0); p['root'].rotation_euler.z = pi; j = Jar(.34, power=9); area((1, -2, 1.2), (0, 0, 1), .8, 14, '#ffe0b0'); cam = Cam(38, 5)
    def f(t, D): k = ease(t / .5); [arm(p, i, lerp(.8, 1.0, k), -.10, .35) for i in (0, 1)]; j.root.location = lerp((0, -.15, .55), (0, -.36, .62), k); j.root.rotation_euler.z = .5 * math.sin(t * 2); j.fill(.22 + .03 * t, t); p['head'].rotation_euler = (-.06, .12 * math.sin(t * 3), 0); blink_p(p, t, (.6, 1.6)); cam.put(lerp((.15, -3.0, 1.2), (.05, -2.45, 1.12), ease(t / D)), (0, 0, 1.0), (0, -.2, 1), .006, t)
    return f
def s_cta():
    """He puts the little jar on the shelf beside the clock, and waves."""
    room(False); bed(); p = sam('happy'); p['root'].location = (-.28, .15, 0); p['root'].rotation_euler.z = pi + .15; sh = mat('shelf', '#a8683a', .6, bump=.3, bump_scale=9); box((1.0, .30, .04), (.72, 1.38, 1.20), sh, bevel=.008); c, H = clock((.98, 1.40, 1.50)); c.scale = (.9,) * 3; j = Jar(.40, power=10); j.root.location = (.50, 1.33, 1.22); cam = Cam(36, 8); S = Specks(6, .018)
    def f(t, D):
        j.fill(.25 + .02 * t, t); arm(p, 1, 2.5, -.45 - .22 * math.sin(t * 9) * (t < 3), .2); arm(p, 0, .15, .12, .2); p['head'].rotation_euler = (-.04, .10 * math.sin(t * 2.5), .15 - .3 * ease((t - 3) / .5)); H[0].rotation_euler.y = 2 * pi * 8.2 / 12; H[1].rotation_euler.y = 2 * pi * (.15 + .0167 * int(t * 1.5)); blink_p(p, t, (.9, 2.2, 3.9)); p['root'].location.z = .05 * abs(math.sin(t * 7)) * (t < 1.4); [S.put(i, (.5 + .28 * math.cos(t + i), 1.15 + .1 * math.sin(t * 1.3 + i), 1.45 + .25 * math.sin(t * .8 + i * 1.7)), .8) for i in range(6)]; e = ease(t / D); cam.put(lerp((.3, -3.2, 1.25), (.2, -2.7, 1.22), e), (.08, .4, 1.10), (-.2, .2, 1.1), .006, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {'*': 4})
