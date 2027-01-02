"""Episode: They Let the Internet Name a Ship.  Usage: python boaty.py SHOT OUT_DIR [first] [last] [step] [--draft]
The research ship and the yellow submarine both point to +x and show their -y side; water is z = 0."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from mathutils import Matrix
from kit2 import Copies, water_mat, surface
from penguin import paint, board
from tooth import glints, burst, place, hnd, fill
from trex import eyes2
from army import flakes
from octo import scientist, bubs, rise, bubble
from bear import globe, stars
from mermaid import drops, splash_
FPS = 24
SHOTS = {'ship': 3.167, 'asked': 1.833, 'wrong': 1.458, 'yard': 3.208, 'globe': 3.417, 'noble': 1.917, 'host': 2.333, 'boaty': 1.625, 'wins': 1, 'third': 1.875, 'second': 2.75, 'quiet': 2.333, 'paint': 1.167, 'named': 3.208, 'letgo': 1.667, 'sub': 2.875, 'guess': 2.083, 'ice': 2.375, 'hours': 2.458, 'deep': 1.75, 'lab': 3.042, 'silly': 0.875, 'serious': 1.167, 'cta': 4}
FAST = {'wins', 'boaty'}
RED, YEL = '#e03a34', '#ffc81e'
# ---------- the ship ----------
def half_(x): return 1.05 * (1 - max(0, (x - 1.3) / 2.9) ** 2.0) ** .75 * (1 - .18 * max(0, (-x - 2.6) / 1.6) ** 2)
def top_(x): return 1.15 + .55 * max(0, (x - 1.2) / 3) ** 1.5
def rrs(name='', s=1.0, face=False, par=None, size=.30, crane=True, done=1.0):
    g = empty(name='rrs', parent=par); g.scale = (s,) * 3; X = np.linspace(-4.2, 4.17, 90); K = 16; V = []; F = []
    for x in X:
        h, tp = half_(x), top_(x); ring = []
        for i in range(K + 1): v = i / K; z = tp - (tp + .7) * v; w = h * (1 - .75 * max(0, (v - .62) / .38) ** 2.2); w *= 1 - .28 * max(0, (x - 1.3) / 2.9) * v; ring.append((x - .75 * v * max(0, (x - 1.5) / 2.7) ** 1.5, w, z))
        V += [(a, -b, c) for a, b, c in ring] + [(a, b, c) for a, b, c in reversed(ring)]
    n = 2 * (K + 1)
    for i in range(len(X) - 1): F += [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for j in range(n)]
    F += [tuple(range(n)), tuple(reversed(range((len(X) - 1) * n, len(X) * n)))]; me = bpy.data.meshes.new('hull'); me.from_pydata(V, [], F); me.update(); o = bpy.data.objects.new('hull', me); bpy.context.collection.objects.link(o); o.data.materials.append(mat('hred', RED, .35, coat=.6)); [setattr(p, 'use_smooth', True) for p in me.polygons]; o.parent = g; bpy.context.view_layer.objects.active = o; md = o.modifiers.new('e', 'EDGE_SPLIT'); md.split_angle = .7
    dv = [(x, -half_(x) * .93, top_(x) + .012) for x in X[1:-3]] + [(x, half_(x) * .93, top_(x) + .012) for x in X[1:-3][::-1]]; n2 = len(dv) // 2; me = bpy.data.meshes.new('dk'); me.from_pydata(dv, [], [(i, i + 1, 2 * n2 - 2 - i, 2 * n2 - 1 - i) for i in range(n2 - 1)]); d = bpy.data.objects.new('dk', me); bpy.context.collection.objects.link(d); d.data.materials.append(mat('dgr', '#4f9a7a', .8)); d.parent = g
    W = mat('wht', '#fbfbf6', .4, coat=.3); G = mat('wgl', '#24405a', .1, coat=1); Y = mat('cry', YEL, .4, coat=.4); D = mat('fdk', '#2a3038', .5)
    for sx, sy, sz, x, z in ((2.5, 1.75, .62, .15, 1.46), (2.1, 1.65, .55, .25, 2.03), (1.3, 1.95, .52, .55, 2.56)):
        if done < .5 and z > 1.5: continue
        box((sx, sy, sz), (x, 0, z), W, parent=g, bevel=.05)
        if z < 2.5: [cyl(.085, .03, (x - sx / 2 + .25 + i * (sx - .5) / 5, q * sy / 2, z), G, parent=g, rot=(pi / 2, 0, 0)) for i in range(6) for q in (1, -1)]
        else: box((1.33, 1.80, .24), (.56, 0, 2.60), G, parent=g, bevel=.02); box((1.15, 1.98, .24), (.55, 0, 2.60), G, parent=g, bevel=.02)
    if done > .5:
        cyl(.24, .75, (-.50, 0, 2.60), mat('hred', RED, .35, coat=.6), .20, g); cyl(.21, .12, (-.50, 0, 3.02), D, parent=g); cyl(.035, 1.0, (.45, 0, 3.3), W, parent=g); ball((.16, .16, .16), (.45, 0, 3.2), W, g, seg=18); box((.05, .7, .05), (.45, 0, 3.55), W, parent=g)
    [tube([(x, q * half_(x) * .92, top_(x) + .22) for x in np.linspace(-4.0, 3.7, 34)], .016, W, g) for q in (1, -1)]; [cyl(.013, .22, (x, q * half_(x) * .92, top_(x) + .11), W, parent=g) for x in np.linspace(-4.0, 3.7, 18) for q in (1, -1)]
    if crane: cyl(.14, .9, (-2.3, .3, 1.55), Y, .11, g); tube([(-2.3, .3, 1.95), (-3.2, .1, 2.75), (-4.1, -.1, 2.6)], .07, Y, g); tube([(-4.1, -.1, 2.6), (-4.1, -.1, 1.75)], .012, D, g)
    T = None
    if name: T = empty(parent=g); [text(w, size, (-.75, -1.062, z), mat('nmw', '#ffffff', .4, emit=.25), (pi / 2, 0, 0), T, .012) for w, z in zip(name.split('|'), (.86, .42))]
    if face: h = empty((2.05, -.62, 1.62), g); h.rotation_euler.z = .30; g['f'] = 1; E = eyes2(h, .30, (.31, 0, .20)); tube([(1.45 + .9 * i / 12, -half_(1.45 + .9 * i / 12) - .015 + .05 * i / 12, .62 - .20 * math.sin(pi * i / 12)) for i in range(13)], .035, D, g); return g, E
    return g, None
def ocean(k='day'):
    P = dict(day=('#2f86e0', '#9cd0f6', '#f0f7ff', .9), cold=('#4a8ad0', '#b4d8f0', '#f4faff', .9))[k]; sky(*P); sun((.85, 0, .55), 4.4, '#fff0d8', .015); m, mp = water_mat('#1f78b0' if k == 'day' else '#2a86a8', .9, .5, .18, .09, 'sea' + k); box((400, 400, .1), (0, 150, -.05), m); return mp
def bergs(n=9, seed=3, x0=5, y0=7): R = random.Random(seed); M = mat('ice1', '#f2faff', .5, sss=.2, bump=.3, bump_scale=2); [o.data.materials.append(M) for o in [blob([((x, y, .2 * k), (1.3 * k, 1.0 * k, .5 * k)), ((x + .5 * k, y, .8 * k), (.5 * k, .5 * k, .9 * k)), ((x - .5 * k, y + .2, .5 * k), (.6 * k, .5 * k, .6 * k))], .16 * k, 1, 'brg') for x, y, k in [((-1) ** i * R.uniform(x0, x0 + 9), R.uniform(y0, y0 + 20), R.uniform(.9, 2.0)) for i in range(n)]]]
def wakes(n=26, seed=2): R = random.Random(seed); M = mat('fom', '#ffffff', .9, emit=.1); return [(nosh(ball((R.uniform(.12, .3), R.uniform(.06, .14), .03), (0, 0, -9), M, seg=12)), R.uniform(0, 1), R.choice((1, -1)), R.uniform(.9, 1.2)) for _ in range(n)]
def rw(W, g, t, s=1.0, v=.35):
    bpy.context.view_layer.update()
    for o, a, q, k in W: u = (a + v * t) % 1; p = g.matrix_world @ Vector((3.2 - 7.8 * u, q * (.25 + 1.0 * min(1, u * 2.4)) * k, 0)); o.location = (p.x, p.y, .02); o.rotation_euler.z = g.rotation_euler.z; o.scale = (s * (1 - .6 * u),) * 3
# ---------- the submarine ----------
def boat(s=1.0, name=True, par=None, lights=False):
    """Boaty: a long yellow robot submarine with eyes at the front."""
    g = empty(name='sub', parent=par); g.scale = (s,) * 3; b = empty(parent=g); Y = mat('suby', YEL, .28, coat=.9); R_ = mat('subr', '#e8323c', .4, coat=.4); D = mat('fdk', '#2a3038', .5); o = lathe([(0, -1.0), (.07, -.98), (.17, -.72), (.25, -.35), (.27, 0), (.27, .55), (.245, .74), (.17, .90), (.08, .97), (0, .985)], Y, parent=b, seg=48); o.rotation_euler = (0, pi / 2, 0); cyl(.275, .06, (.50, 0, 0), R_, parent=b, rot=(0, pi / 2, 0)); cyl(.262, .06, (-.33, 0, 0), R_, .25, b, (0, -pi / 2, 0))
    for a in (0, pi / 2, pi, -pi / 2): f = empty((-.74, 0, 0), b); f.rotation_euler.x = a; box((.22, .03, .26), (0, 0, .24), R_, (0, -.25, 0), f, .012)
    pr = empty((-1.03, 0, 0), b); ball((.05, .05, .05), (0, 0, 0), D, pr, seg=14); [box((.02, .07, .17), (0, .10 * math.sin(a), .10 * math.cos(a)), D, (-a, 0, .4), pr, .01) for a in (0, 2.09, 4.19)]; box((.20, .05, .14), (.10, 0, .31), Y, parent=b, bevel=.02); cyl(.012, .22, (.06, 0, .46), D, parent=b); ball((.025, .025, .025), (.06, 0, .58), mat('rlt', '#ff4a3a', .4, emit=3), b, seg=10)
    h = empty((.72, -.08, .09), b); h.rotation_euler.z = .55; E = eyes2(h, .115, (.118, -.13, .06)); tube([(.62 + .24 * i / 10, -.262 + .085 * (i / 10) ** 2, -.03 - .055 * math.sin(pi * i / 10)) for i in range(11)], .012, D, b)
    if name: text('BOATY', .125, (.07, -.279, .03), D, (pi / 2, 0, 0), b, .008); text('McBOATFACE', .095, (.07, -.276, -.085), D, (pi / 2 + .25, 0, 0), b, .008)
    L = None
    if lights: cyl(.05, .05, (.92, 0, -.14), mat('sbl', '#ffffff', .3, emit=8), parent=b, rot=(0, pi / 2, 0)); L = bpy.data.lights.new('sp', 'SPOT'); L.energy = 900; L.spot_size = .75; L.spot_blend = .5; L.color = rgb('#fff0c8')[:3]; lo = bpy.data.objects.new('sp', L); bpy.context.collection.objects.link(lo); lo.parent = b; lo.location = (1.0, 0, -.14); lo.rotation_euler = (0, -pi / 2 + .12, 0)
    return dict(root=g, b=b, eyes=E, prop=pr)
def sail(s, t, x, y, z, yaw=0, pitch=0, T=(), bobs=.04, wide=1): s['root'].location = (x, y, z + bobs * math.sin(t * 2.2)); s['root'].rotation_euler = (0, pitch + .03 * math.sin(t * 1.9), yaw); s['prop'].rotation_euler.x = t * 14; k = max([max(0, 1 - abs(t - b) / .08) for b in T] + [0]); [setattr(e, 'scale', (wide, 1, max(.08, wide * (1 - k)))) for e in s['eyes']]
# ---------- people and rooms ----------
def boss(i, face='happy'): p = person(skin=('#8a5636', '#f0c6a0')[i], hair=('#15100c', '#9a9a9a')[i], shirt=('#7a3a9a', '#26407a')[i], pants=('#3a2a4a', '#26407a')[i], shoes='#1a1a1e', style=('bun', 'short')[i], face=face, scale=(.95, 1.0)[i], head=1.3, glasses=i == 1, stache=(None, '#9a9a9a')[i], collar='#ffffff'); lids(p); stand(p); return p
def office(col='#3f8fa8', floor='#c8905a'):
    sky(*DAY, .7); box((9, .1, 7), (0, 1.6, 3), mat('ow' + col, col, .9, emit=.08)); box((9, 8, .1), (0, -1.5, -.05), mat('of' + floor, floor, .5, bump=.2, bump_scale=4, coat=.2)); box((9, .04, .14), (0, 1.53, .07), mat('wht', '#fbfbf6', .4, coat=.3)); area((1.9, -3.4, 3.2), (0, .3, 1.3), 2.4, 190, '#fff0dc'); area((-2.3, -2.6, 2.6), (0, .4, 1.2), 2.0, 75, '#e0ecff')
def pframe(x, z, w=.8, h=.6, c='#8ad0f0', y=1.5): g = empty((x, y, z)); box((w + .12, .06, h + .12), (0, .02, 0), mat('gfr', '#ffc93a', .35, .4, coat=.4), parent=g, bevel=.025); box((w, .08, h), (0, 0, 0), mat('pf' + c, c, .8, emit=.08), parent=g); return g
# ---------- shots ----------
def s_ship():
    """Hook: a grand ship with an empty name plate."""
    mp = ocean('cold'); bergs(9, 3, 6, 10); g, _ = rrs('', .80); box((2.9, .04, .52), (-.55, -1.06, .72), mat('npl', '#ffffff', .4, coat=.3), parent=g, bevel=.02); Q = [text('?', .44, (-1.55 + .5 * i, -1.10, .72), mat('npq', '#2a3a5a', .4), (pi / 2, 0, 0), g, .02) for i in range(5)]; W = wakes(); S = [(drops(26, i), .4 + .9 * i) for i in range(3)]; cam = Cam(30)
    def f(t, D): a = -.42 + .05 * t; g.rotation_euler = (.02 * math.sin(t * 1.6), .018 * math.sin(t * 1.3), a); g.location = (-.55 + .25 * t, 0, .03 * math.sin(t * 1.5)); rw(W, g, t); p = g.matrix_world @ Vector((3.3, -.3, 0)); [splash_(s, t, t0, (p.x, p.y, 0), .5) for s, t0 in S]; [setattr(q, 'scale', (1, 1, 1 + .16 * max(0, math.sin(t * 7 - i * .9)))) for i, q in enumerate(Q)]; mp.inputs[1].default_value = (-.4 * t, .1 * t, 0); cam.put(lerp((1.4, -11.0, 2.8), (.5, -9.6, 2.3), ease(t / D)), (0, 0, 1.45), None, .004, t)
    return f
def s_asked():
    """Asking the internet: replies pour out of a laptop."""
    office('#8a5ad8', '#e8d8c0'); box((2.2, .9, .07), (0, 0, .78), mat('dsk', '#d89a5a', .5, bump=.2, bump_scale=6, coat=.3), bevel=.02); [box((.09, .09, .78), (x, y, .39), mat('dsk', '#d89a5a', .5, bump=.2, bump_scale=6, coat=.3)) for x in (-1, 1) for y in (-.3, .3)]; lp = empty((0, 0, .83)); G = mat('lpg', '#c8ccd4', .35, .5); box((.95, .62, .035), (0, -.05, 0), G, parent=lp, bevel=.012); sc = empty((0, .26, .02), lp); sc.rotation_euler.x = -.22; box((.95, .035, .66), (0, 0, .33), G, parent=sc, bevel=.012); box((.87, .03, .57), (0, -.008, .34), mat('lps', '#ffffff', .4, emit=.9), parent=sc); text('NAME OUR SHIP', .085, (0, -.03, .46), mat('npq', '#2a3a5a', .4), (pi / 2, 0, 0), sc, .004); box((.62, .02, .10), (0, -.02, .28), mat('lpb', '#dfe6f4', .5), parent=sc, bevel=.008); R = random.Random(4); B = []; C = ('#ff6a5a', '#3ab8ff', '#ffd23a', '#5ad87a', '#ff8ad0', '#ffa03a')
    for i in range(26):
        g = empty(); M = mat('bb' + C[i % 6], C[i % 6], .45, coat=.3, emit=.12); box((.46, .10, .32), (0, 0, 0), M, parent=g, bevel=.09); cyl(.07, .09, (-.12, 0, -.19), M, .005, g, (pi, 0, 0)); D_ = mat('bwf', '#ffffff', .4, emit=.3); k = i % 3
        if k == 0: [ball((.032, .02, .045), (q * .07, -.055, .04), D_, g, seg=12) for q in (1, -1)]; tube([(-.10 + .02 * j, -.055, -.03 - .05 * math.sin(pi * j / 10)) for j in range(11)], .014, D_, g)
        elif k == 1: [box((.26 - .08 * j, .03, .035), (-.04 * j, -.055, .06 - .07 * j), D_, parent=g, bevel=.01) for j in range(3)]
        else: text('!!', .22, (0, -.055, .02), D_, (pi / 2, 0, 0), g, .01)
        B.append((g, .05 + .055 * i, R.uniform(-1.0, 1.0), R.uniform(1.2, 2.5), R.uniform(-.9, .3), R.uniform(-.25, .25)))
    cam = Cam(33)
    def f(t, D):
        for g, t0, x, z, y, r in B: u = t - t0; k = 1 - math.exp(-u * 3.5) if u > 0 else 0; g.location = lerp((0, .1, 1.2), (x, y, z + .12 * u), k) if u > 0 else (0, 0, -9); g.scale = (max(.01, min(1, u * 5)),) * 3; g.rotation_euler = (0, r + .1 * math.sin(t * 5 + x * 9), 0)
        lp.rotation_euler.z = .02 * math.sin(t * 30); cam.put(lerp((0, -3.9, 1.7), (0, -4.6, 1.75), ease(t / D)), (0, 0, 1.45), None, .005, t)
    return f
def dockbg():
    mp = ocean(); box((60, 8, .9), (0, -3.6, -.1), mat('cnc', '#c8c4b8', .9, bump=.4, bump_scale=5)); [(cyl(.14, .32, (x, -.1, .50), mat('blr', '#ffb03a', .4, coat=.4), .17), ) for x in (-3.2, 3.2)]; return mp
def s_wrong():
    """Two proud officials."""
    dockbg(); g, _ = rrs('', 1.0); g.location = (.6, 3.4, 0); g.rotation_euler.z = -.25; a, b = boss(0), boss(1); fill((0, -1.4, 1.6), 70); cam = Cam(36)
    def f(t, D): place(a, -.46, -1.0, pi, .35); place(b, .46, -1.0, pi, .35); k = ease((t - .25) / .25); arm(a, 0, .1 + 1.5 * k, .02, .2 + 1.0 * k); arm(b, 1, .1 + 1.5 * k, .02, .2 + 1.0 * k); arm(a, 1, .3, .28, 1.4); arm(b, 0, .3, .28, 1.4); a['head'].rotation_euler = (.05 * math.sin(t * 8), 0, .28 * ease((t - .6) / .2)); b['head'].rotation_euler = (.05 * math.sin(t * 8 + 1), 0, -.28 * ease((t - .6) / .2)); blink_p(a, t, (.5,)); blink_p(b, t, (.9,)); cam.put(lerp((.05, -5.6, 1.75), (0, -5.1, 1.75), ease(t / D)), (0, 0, 1.45), None, .003, t)
    return f
def s_yard():
    """2016: the ship is being built."""
    sky(*DAY, .9); sun((.85, 0, .5), 4.4, '#fff0d8', .015); box((80, 80, .1), (0, 20, -.05), mat('cnc', '#c8c4b8', .9, bump=.4, bump_scale=5)); g, _ = rrs('', .78, crane=False, done=.2); g.location = (.2, 1.6, .85); g.rotation_euler.z = -.5; Y = mat('cry', YEL, .4, coat=.4); S = mat('scf', '#5a88c8', .5, .3); [box((.5, 1.1, .36), (.2 + x * math.cos(-.5), 1.6 + x * math.sin(-.5), .18), mat('wdk', '#a8703a', .8)) for x in (-2, 0, 1.5)]
    for x in (-2.3, 2.3): box((.22, .22, 5.2), (x, 2.8, 2.6), Y, bevel=.02)
    box((5.4, .30, .30), (0, 2.8, 5.1), Y, bevel=.02); hk = empty((.4, 2.5, 3.6)); cyl(.012, 1.6, (0, 0, .8), mat('fdk', '#2a3038', .5), parent=hk); box((1.3, 1.2, .5), (0, 0, -.25), mat('wht', '#fbfbf6', .4, coat=.3), parent=hk, bevel=.04); board([('2016', 1.0)], (1.05, .42), (-.30, -1.6, .27), '#ffffff', 0, .30, '#2a5ac8', '#ffc93a'); GL = [(glints(12, '#ffd88a', .02), x, t0) for x, t0 in ((-.9, .1), (.9, .5), (0, .95), (-.6, 1.3))]; p = person(skin='#c98a62', hair='#2a1a12', shirt='#ff8a2a', pants='#2a4a7a', shoes='#4a3020', style='short', face='happy', scale=.9, head=1.3); lids(p); stand(p); ball((.19, .21, .15), (0, -.0, .24), mat('hht', YEL, .3, coat=.6), p['head']); cyl(.22, .02, (0, .03, .22), mat('hht', YEL, .3, coat=.6), parent=p['head']); cam = Cam(31)
    def f(t, D): hk.location = (.35 + .1 * math.sin(t * 2), 1.5, lerp(4.1, 2.75, ease(t / D))); [burst(G, (x, .2 - x * .5, 1.5), t, t0, .6, .5, .8) for G, x, t0 in GL]; place(p, 1.05, -1.2, pi + .35); arm(p, 0, 2.5 + .2 * math.sin(t * 9), -.3, .3); blink_p(p, t, (.8,)); cam.put(lerp((.3, -7.2, 2.3), (0, -6.5, 2.2), ease(t / D)), (0, 1, 1.9), None, .003, t)
    return f
def s_globe():
    """To the frozen ends of the Earth."""
    stars(k=1.0); E, o = globe(1.25, .4, .3, 0); E.location = (0, .3, .2); sun((.95, 0, .35), 4.2, '#fff0d6', .012); sun((1.1, 0, -1.2), 1.0, '#8fc0ff', .1); IC = mat('cap', '#f6fbff', .6, sss=.1, emit=.08, bump=.4, bump_scale=6); R = random.Random(3)
    for q in (1, -1): [ball((.20, .20, .07), (.27 * R.uniform(.2, 1.25) * math.cos(a), .27 * math.sin(a) * R.uniform(.3, 1.2), q * 1.21), IC, E, seg=18) for a in np.linspace(0, 2 * pi, 11)]; ball((.42, .42, .09), (0, 0, q * 1.20), IC, E, seg=30)
    piv = empty((0, .3, .2)); g, _ = rrs('', .115, par=piv); FL = [(nosh(ball(.016, (0, 0, -9), mat('fom', '#ffffff', .9, emit=.1), seg=8)), i) for i in range(16)]; cam = Cam(34)
    def f(t, D):
        E.rotation_euler = (.22, 0, .25 * t); a = lerp(-.95, 1.05, ease(t / (D * .95))) if 1 else 0; u = lerp(.5 * pi - 1.15, .5 * pi + 1.05, 0); th = lerp(-1.02, 1.12, ease(t / D)); r = 1.30; g.location = (r * math.sin(.55 * math.sin(th * 1.2)) * .9, -r * math.cos(th) * .96, r * math.sin(th)); d = Vector((.45 * math.cos(th), .25 * math.sin(th), .9 * math.cos(th))).normalized(); n = Vector(g.location).normalized(); s_ = n.cross(d).normalized(); d = s_.cross(n); m = Matrix((d, s_, n)).transposed(); g.rotation_euler = m.to_euler(); 
        for o_, i in FL: th2 = th - .05 * (i + 1); o_.location = (r * math.sin(.55 * math.sin(th2 * 1.2)) * .9, .3 - r * math.cos(th2) * .96, .2 + r * math.sin(th2)) if th2 > -1.02 else (0, 0, -9)
        cam.put(lerp((.1, -5.9, .5), (0, -5.3, .5), ease(t / D)), (0, .3, .2), None, .002, t)
    return f
def s_noble():
    """Something noble, please."""
    office('#7a2a3a', '#8a5a3a'); pframe(-.62, 2.42, .74, .9, '#e8d8a8'); pframe(.62, 2.42, .74, .9, '#a8d8c8'); m1 = [cyl(.15, .26, (x, 1.44, 2.30), mat('prt', '#ffc93a', .3, .7), .12) for x in (-.62, .62)]; [(ball((.13, .05, .15), (x, 1.42, 2.60), mat('prt', '#ffc93a', .3, .7), seg=22), box((.44, .04, .16), (x, 1.43, 2.08), mat('prt', '#ffc93a', .3, .7), bevel=.05)) for x in (-.62, .62)]; a = boss(1); sc = empty(); P = mat('scr', '#fff4d8', .8); box((.44, .02, .52), (0, 0, 0), P, parent=sc); [cyl(.035, .52, (0, 0, z), P, parent=sc, rot=(0, pi / 2, 0)) for z in (-.27, .27)]; [box((w, .012, .02), (0, -.012, .15 - .08 * i), mat('inkk', '#7a6a5a', .8), parent=sc) for i, w in enumerate((.3, .24, .32, .2))]; q = empty(); tube([(0, 0, 0), (.02, 0, .2), (.10, 0, .48)], .035, mat('qul', '#ffffff', .8), q, [.2, .6, .1]); cam = Cam(36); G = glints(16, '#ffe8a0', .018)
    def f(t, D): place(a, 0, .1, pi); k = ease((t - .1) / .3); arm(a, 0, 1.25, .0, .55); arm(a, 1, .6 + 1.5 * k, -.15 - .25 * k, .5); sc.location = hnd(a, 0, .30) + Vector((-.06, -.06, .05)); sc.rotation_euler.y = .05 * math.sin(t * 3); q.location = hnd(a, 1, .30); q.rotation_euler.y = .3; a['head'].rotation_euler = (.16 * k, 0, .12 * k); blink_p(a, t, (.5, 1.3)); burst(G, (.45, -.3, 2.1), t, .45, .5, .8); cam.put(lerp((.05, -4.8, 1.65), (0, -4.3, 1.65), ease(t / D)), (0, .1, 1.5), None, .003, t)
    return f
def s_host():
    """A radio host, from behind, types a joke."""
    office('#2a3a7a', '#3a3050'); [box((.50, .05, .50), (-1.9 + .54 * (i % 8), 1.52, 1.0 + .54 * (i // 8)), mat('fm%d' % (i % 2), ('#3a4a9a', '#22306a')[(i + i // 8) % 2], .95), bevel=.05) for i in range(40)]; box((2.4, .8, .07), (0, .75, .95), mat('dsk2', '#e89a4a', .5, coat=.3), bevel=.02); box((2.3, .05, .9), (0, 1.05, .48), mat('dsk2', '#e89a4a', .5, coat=.3)); sc = empty((.0, 1.05, 2.20)); cyl(.05, .6, (0, 1.10, 1.4), mat('fdk', '#2a3038', .5)); box((1.30, .06, .80), (0, 0, .05), mat('fdk', '#2a3038', .5), parent=sc, bevel=.02); box((1.22, .05, .72), (0, -.012, .05), mat('lps', '#ffffff', .4, emit=.9), parent=sc); T = [text(x, .145, (0, -.045, z), mat('npq', '#2a3a5a', .4), (pi / 2, 0, 0), sc, .004) for x, z in (('BOATY', .12), ('McBO', -.08), ('BOATY', .12), ('B', .12))]; [setattr(x, 'location', (0, 0, -9)) for x in T]; W = ('B', 'BO', 'BOA', 'BOAT', 'BOATY'); W2 = ('M', 'Mc', 'McB', 'McBO', 'McBOA', 'McBOAT', 'McBOATF'); K = mat('npq', '#2a3a5a', .4); A1 = [text(w, .20, (0, -.045, .12), K, (pi / 2, 0, 0), sc, .004) for w in W]; A2 = [text(w, .20, (0, -.045, -.12), K, (pi / 2, 0, 0), sc, .004) for w in W2]; al = board([('ON AIR', 1.0)], (.86, .30), (0, 1.44, 3.04), '#ff3a3a', 0, .19, '#ffffff', '#ffffff'); p = person(skin='#e8b48e', hair='#6a4a2a', shirt='#3ac87a', pants='#34507a', shoes='#ffffff', style='short', face='happy', scale=1.0, head=1.3); stand(p); H = mat('hpb', '#20242c', .4, coat=.4); tube([(.205 * math.cos(a), -.0, .15 + .24 * math.sin(a)) for a in np.linspace(0, pi, 20)], .022, H, p['head']); [cyl(.085, .07, (q * .205, 0, .13), mat('hpr', '#ff5a4a', .4, coat=.4), parent=p['head'], rot=(0, pi / 2, 0)) for q in (1, -1)]; mk = empty((.62, .55, 1.0)); tube([(.3, .2, 0), (.22, .1, .45), (0, 0, .55)], .022, H, mk); ball((.085, .085, .12), (-.02, 0, .55), mat('mcg', '#4a5058', .6, .5, bump=.6, bump_scale=120), mk, seg=20); box((.62, .2, .03), (0, .48, 1.0), mat('wht', '#fbfbf6', .4, coat=.3), bevel=.01); cam = Cam(36)
    def f(t, D):
        place(p, 0, .0, 0); w = math.sin(t * 24); arm(p, 0, .85 + .08 * w, .02, .75); arm(p, 1, .85 - .08 * w, .02, .75); p['head'].rotation_euler = (.05, .07 * math.sin(t * 5), .1 * math.sin(t * 3)); p['body'].location.z = p['body'].location.z; n = int(max(0, t - .35) / .105); i1 = min(4, n - 1); i2 = min(6, n - 7)
        [setattr(o.location, 'z', .12 if i == i1 else -50) for i, o in enumerate(A1)]; [setattr(o.location, 'z', -.12 if i == i2 else -50) for i, o in enumerate(A2)]; cam.put(lerp((.5, -4.3, 2.2), (.25, -3.6, 2.15), ease(t / D)), (.0, .6, 1.88), None, .003, t)
    return f
def s_boaty():
    """Boaty McBoatface, as everybody pictured it."""
    mp = ocean(); g, E = rrs('', .80, True); N = empty(parent=g); M = mat('nmy', '#ffe04a', .4, emit=.35); text('BOATY', .44, (-.95, -1.07, .78), M, (pi / 2, 0, 0), N, .03); text('McBOATFACE', .36, (-.95, -1.07, .36), M, (pi / 2, 0, 0), N, .03); BG = empty((0, -.5, 3.75)); M2 = mat('nmz', '#ffd21e', .35, coat=.5, emit=.45); text('BOATY', 1.05, (0, 0, .52), M2, (pi / 2, 0, 0), BG, .10); text('McBOATFACE', .72, (0, 0, -.42), M2, (pi / 2, 0, 0), BG, .08); W = wakes(); G = glints(34, '#ffe14a', .05); S = drops(50, 3); fill((1, -4, 3), 260, -5, 3); cam = Cam(31)
    def f(t, D): k = ease(t / .22); j = .55 * abs(math.sin(t * 5.2)) * math.exp(-t * 1.2); g.location = (-.5, 0, j); g.rotation_euler = (.03 * math.sin(t * 9), -.10 * math.sin(t * 6) * math.exp(-t), -.36); BG.scale = (max(.01, ease((t - .08) / .16) * (1 + .25 * math.exp(-max(0, t - .22) * 9) * math.cos(t * 26))),) * 3; BG.rotation_euler.y = .04 * math.sin(t * 6); rw(W, g, t); burst(G, (0, -1.6, 2.2), t, .1, 3.2, 1.2); splash_(S, t, .6, (-3.2, -1.0, 0), 1.0); [setattr(e, 'scale', (1, 1, max(.08, 1 - max(0, 1 - abs(t - 1.0) / .09)))) for e in E]; mp.inputs[1].default_value = (-.4 * t, .1 * t, 0); cam.put(lerp((.6, -10.4, 2.4), (.3, -9.4, 2.2), ease(t / D)), (0, 0, 2.0), None, .006, t)
    return f
def bars(h1, h2):
    sky(*DAY, .8); sun((.8, 0, .5), 3.4, '#fff0d8', .03); box((60, 60, .1), (0, 20, -.05), mat('vfl', '#2450c8', .6)); box((60, .1, 30), (0, 4, 12), mat('vwl', '#2f62ea', .9, emit=.1)); fill((0, -1, 1.6), 150, -4.5, 3)
def s_wins():
    """It wins."""
    bars(0, 0); from pilot import confetti, flutter; C = confetti(120, 4); P = mat('pdm', '#ffffff', .5, coat=.4); box((1.7, 1.1, .8), (0, 0, .4), P, bevel=.05); text('1', .55, (0, -.56, .40), mat('nred', '#e8323c', .4), (pi / 2, 0, 0), None, .03); s = boat(1.15); cam = Cam(36)
    def f(t, D): j = .35 * abs(math.sin(t * 6)); sail(s, t, 0, 0, 1.18 + j, -.25 + .1 * math.sin(t * 6), -.06, (.5,), 0, 1.05); flutter(C, t + .5); cam.put(lerp((.1, -5.3, 1.75), (0, -4.7, 1.7), ease(t / D)), (0, 0, 1.5), None, .006, t)
    return f
def vote(two):
    bars(0, 0); A = box((.72, .6, 1), (0, 0, .5), mat('br1', YEL, .35, coat=.5), bevel=.02); B = box((.72, .6, 1), (0, 0, .5), mat('br2', '#c8ccd8', .5, coat=.3), bevel=.02); T1 = [text(f'{i}%', .30, (-.50, -.33, -9), mat('npq', '#2a3a5a', .4), (pi / 2, 0, 0), None, .02) for i in (33,)][0]; T2 = text('11%', .22, (.50, -.33, -9), mat('npq', '#2a3a5a', .4), (pi / 2, 0, 0), None, .02); s = boat(.52); g, _ = rrs('', .085); cam = Cam(36); H1 = 1.95
    def f(t, D):
        k = ease(t / 1.1) if not two else 1; h1 = max(.03, H1 * k); k2 = ease((t - .35) / .5) if two else 0; h2 = max(.03, H1 / 3 * k2); A.scale.z = h1; A.location = (-.50, 0, h1 / 2); B.scale.z = h2; B.location = (.50, 0, h2 / 2) if two else (.5, 0, -2); T1.location = (-.50, -.33, h1 - .42) if h1 > .6 else (0, 0, -9); T2.location = (.50, -.33, h2 - .36) if h2 > .5 else (0, 0, -9); j = .10 * abs(math.sin(t * 5)) * (k > .98); sail(s, t, -.50, -.05, h1 + .18 + j, -.3, -.05, (.9, 1.8), 0, 1.05); g.location = (.50, -.05, h2 + .05) if two else (0, 0, -9); g.rotation_euler = (0, 0, -.35 + .0); cam.put(lerp((.05, -5.0, 1.7), (0, -4.7, 1.65), ease(t / D)), (0, 0, 1.38), None, .003, t)
    return f
def s_third(): return vote(False)
def s_second(): return vote(True)
def s_quiet():
    """The people in charge think very quietly."""
    office('#4a7a6a', '#8a6a4a'); box((2.2, .9, .08), (0, -.25, .86), mat('dsk3', '#6a3a22', .35, bump=.2, bump_scale=6, coat=.5), bevel=.02); box((2.0, .05, .8), (0, -.1, .42), mat('dsk3', '#6a3a22', .35, bump=.2, bump_scale=6, coat=.5)); a, b = boss(0, 'sad'), boss(1, 'sad'); cl = empty((0, 1.5, 2.55)); cyl(.30, .06, (0, 0, 0), mat('wht', '#fbfbf6', .4, coat=.3), parent=cl, rot=(pi / 2, 0, 0)); _torus(.30, .035, (0, -.02, 0), mat('ckr', '#e8323c', .4), cl, (pi / 2, 0, 0)); hn = empty((0, -.05, 0), cl); box((.025, .01, .22), (0, 0, .10), mat('fdk', '#2a3038', .5), parent=hn); hm_ = box((.035, .01, .14), (.05, -.045, .03), mat('fdk', '#2a3038', .5), (0, 1.1, 0), cl); sh = empty((0, -.32, .91)); box((.72, .48, .015), (0, 0, 0), mat('ppr', '#ffffff', .8), (.0, 0, 0), sh); t1 = [text(x, .105, (0, z, .012), mat('npq', '#2a3a5a', .4), (0, 0, 0), sh, .004) for x, z in (('BOATY', .05), ('McBOATFACE', -.10))]; sh.rotation_euler.x = .55; sh.location.z = 1.03; cam = Cam(36)
    def f(t, D):
        place(a, -.55, .42, pi - .12); place(b, .55, .42, pi + .12); [arm(p, i, .95, -.12, .9) for p in (a, b) for i in (0, 1)]; hn.rotation_euler.y = (pi / 6) * (int(t / .5) + ease((t % .5) / .08) - 1); k = ease((t - 1.35) / .2) - ease((t - 2.0) / .2); a['head'].rotation_euler = (-.22 * (1 - k), 0, .55 * k); b['head'].rotation_euler = (-.22 * (1 - k), 0, -.55 * k); blink_p(a, t, (.7, 1.2)); blink_p(b, t, (.95, 1.9)); cam.put(lerp((0, -4.9, 1.95), (0, -4.3, 1.85), t / D), (0, .1, 1.60), None, .001, t)
    return f
def s_paint():
    """Somebody paints the sensible name."""
    sky(*DAY, .9); sun((.75, 0, -.5), 4.2, '#fff0d8', .02); box((14, .3, 9), (0, .6, 3.2), mat('hred', RED, .35, coat=.6)); [ball((.03, .03, .03), (-3 + .5 * i, .44, z), mat('hred', RED, .35, coat=.6), seg=8) for i in range(13) for z in (.9, 3.35)]; L = [text(x, sz, (-.16, .435, z), mat('nmw', '#ffffff', .4, emit=.25), (pi / 2, 0, 0), None, .012) for x, sz, z in (('SIR DAVID', .26, 2.72),)]; LT = [text('ATTENBOROUGH'[:i + 1], .215, (-.98, .435, 2.34), mat('nmw', '#ffffff', .4, emit=.25), (pi / 2, 0, 0), None, .012, 'LEFT') for i in range(12)]; p = person(skin='#c98a62', hair='#2a1a12', shirt='#ffffff', pants='#3a6ad8', shoes='#4a3020', style='short', face='happy', scale=.92, head=1.3); lids(p); stand(p); ball((.185, .20, .12), (0, 0, .25), mat('wht', '#fbfbf6', .4, coat=.3), p['head']); W = mat('wdk2', '#d8a05a', .7); box((2.4, .55, .06), (0, .05, .25), W, bevel=.02); [tube([(x, .05, .25), (x, .25, 6)], .018, mat('rpe', '#f0e0b8', .9)) for x in (-1.1, 1.1)]; pc = empty((-.1, -.14, .28)); cyl(.13, .24, (0, 0, .12), mat('pca', '#c8ccd4', .3, .6), parent=pc); cyl(.118, .01, (0, 0, .235), mat('nmw', '#ffffff', .4, emit=.25), parent=pc); br = empty(); cyl(.015, .26, (0, 0, .10), W, parent=br); box((.10, .035, .10), (0, 0, .27), mat('nmw', '#ffffff', .4, emit=.25), parent=br, bevel=.01); cam = Cam(36)
    def f(t, D): k = min(1, t / (D * .85)); n = min(11, int(k * 12.5)); [setattr(o.location, 'z', 2.34 if i == n else -50) for i, o in enumerate(LT)]; place(p, lerp(-.95, .72, k), .02, -.15, .28); w = .18 * math.sin(t * 15); arm(p, 0, 2.65 + w, -.25, .1); arm(p, 1, .3, .1, .3); br.location = hnd(p, 0, .28); br.rotation_euler = (-.3, .15, 0); p['head'].rotation_euler = (.25, 0, -.2); cam.put(lerp((.2, -4.8, 2.0), (0, -4.5, 1.95), ease(t / D)), (0, .3, 1.82), None, .002, t)
    return f
def s_named():
    """RRS Sir David Attenborough sails."""
    mp = ocean('cold'); bergs(8, 5, 6, 10); g, _ = rrs('SIR DAVID|ATTENBOROUGH', .80, size=.42); W = wakes(); S = [(drops(26, i), .3 + .8 * i) for i in range(3)]; cam = Cam(30)
    def f(t, D): g.rotation_euler = (.02 * math.sin(t * 1.6), .02 * math.sin(t * 1.4), -.36); g.location = (-.9 + .45 * t, 0, .03 * math.sin(t * 1.5)); rw(W, g, t); p = g.matrix_world @ Vector((3.3, -.3, 0)); [splash_(s, t, t0, (p.x, p.y, 0), .6) for s, t0 in S]; mp.inputs[1].default_value = (-.5 * t, .1 * t, 0); cam.put(lerp((.2, -9.4, 2.1), (.5, -10.0, 2.5), ease(t / D)), (.1, 0, 1.4), None, .004, t)
    return f
def s_letgo():
    """Both of them, very pleased, hide something yellow."""
    office('#4a7a6a', '#8a6a4a'); a, b = boss(0), boss(1); s = boat(.92); s['root'].rotation_euler.z = 0; C_ = mat('clt', '#4a6ae0', .9, sheen=.5, bump=.2, bump_scale=8); cl = blob([((x, 0, z), (rx, .36, rz)) for x, z, rx, rz in ((-.10, .0, .36, .34), (.25, .02, .50, .36), (.68, 0, .34, .33))], .05, 4, 'clo'); cl.data.materials.append(C_); box((2.1, .8, .5), (0, -.5, .25), mat('pdm', '#ffffff', .5, coat=.4), bevel=.04); cam = Cam(36)
    def f(t, D): place(a, -.5, .45, pi - .15, .22); place(b, .5, .45, pi + .15, .22); w = .06 * math.sin(t * 20); k = ease((t - .5) / .2); [arm(p, i, .5, .3, 1.5) for p in (a, b) for i in (0, 1)]; a['head'].rotation_euler = (-.12, .05 * math.sin(t * 6), .45 * k); b['head'].rotation_euler = (-.12, -.05 * math.sin(t * 6), -.45 * k); blink_p(a, t, (.9,)); blink_p(b, t, (.45, 1.3)); cl.location = (0, -.5, .80 + .03 * abs(math.sin(t * 9))); cl.rotation_euler.y = .03 * math.sin(t * 9); sail(s, t, 0, -.5, .80 + .03 * abs(math.sin(t * 9)), 0, 0, (), 0); cam.put(lerp((.05, -5.1, 1.6), (0, -4.6, 1.55), ease(t / D)), (0, 0, 1.35), None, .003, t)
    return f
def s_sub():
    """On deck: a little yellow submarine on the crane."""
    mp = ocean('cold'); bergs(7, 8, 4, 12); box((12, 4.6, .3), (0, 1.0, .9), mat('dgr', '#4f9a7a', .8)); box((12, .2, .9), (0, -1.3, .62), mat('hred', RED, .35, coat=.6)); Wm = mat('wht', '#fbfbf6', .4, coat=.3); [tube([(-5, y, z), (5, y, z)], .03, Wm) for y in (3.1,) for z in (1.5, 1.9)]; [cyl(.03, .9, (-4 + i, 3.1, 1.45), Wm) for i in range(9)]; Y = mat('cry', YEL, .4, coat=.4); cyl(.22, 3.2, (-1.75, 2.2, 2.4), mat('wht', '#fbfbf6', .4, coat=.3), .18); tube([(-1.75, 2.2, 3.9), (-.8, 1.2, 4.5), (0, .2, 4.4)], .12, mat('wht', '#fbfbf6', .4, coat=.3)); s = boat(1.25); rp = [tube([(0, 0, 0), (0, 0, 3)], .014, mat('fdk', '#2a3038', .5)) for _ in range(1)][0]; q = person(skin='#f0c6a0', hair='#c8602a', shirt='#ff8a2a', pants='#ff8a2a', shoes='#2a2a30', style='messy', face='happy', scale=.95, head=1.3); lids(q); stand(q); fill((0, -1.6, 2), 120); cam = Cam(34)
    def f(t, D): z = lerp(3.4, 1.95, ease(t / 1.6)); sw = .10 * math.sin(t * 3); sail(s, t, sw, .2, z, -.28 + .1 * math.sin(t * 1.5), 0, (1.0, 2.2), 0, 1); s['prop'].rotation_euler.x = 0; rp.location = (sw, .2, z + .35); rp.scale.z = max(.05, (4.4 - z - .35) / 3); place(q, -.55, 1.5, pi - .2, 1.05); arm(q, 0, 2.5 + .3 * math.sin(t * 9), -.35, .2); q['head'].rotation_euler = (.1, 0, .3); blink_p(q, t, (.6, 1.9)); mp.inputs[1].default_value = (-.3 * t, 0, 0); cam.put(lerp((.3, -5.9, 2.6), (0, -5.0, 2.3), ease(t / D)), (0, .3, 2.25), None, .004, t)
    return f
def under(k='ice', roof=2.9):
    sky(*{'ice': ('#1a86b8', '#1a7ab0', '#0e5a92'), 'deep': ('#0a4a80', '#083a6c', '#052a52')}[k], .9 if k == 'ice' else .6); sun((.3, .1, 0), 2.2 if k == 'ice' else .7, '#d8f6ff', .2)
    if roof: surface(lambda x, y: roof + .35 * noise.noise(Vector((x * .5, y * .4, 3))) - .5 * max(0, noise.noise(Vector((x * 1.2, y * .9, 7)))) + .02 * y, np.linspace(-16, 16, 150), np.linspace(-5, 34, 150), mat('roof', '#a8e0ff' if k == 'ice' else '#5aa8e0', .35, sss=.3, emit=.34 if k == 'ice' else .26, coat=.4, bump=.5, bump_scale=3), 'roof')
def floor_(z=-1.3, col='#3a7a90'): surface(lambda x, y: z + .4 * noise.noise(Vector((x * .35, y * .3, 5))), np.linspace(-20, 20, 110), np.linspace(-6, 40, 110), mat('flr' + col, col, .95, bump=.6, bump_scale=5), 'flr')
def s_guess():
    """Boaty McBoatface, on the side."""
    under('ice', 0); B = bubs(44, 4); s = boat(1.18); G = glints(22, '#ffe8a0', .018); area((-1.5, -4, 3), (0, 0, 1.3), 2.5, 210, '#f4fbff'); sp = [(nosh(ball(R_, (0, 0, -9), mat('bb3', '#e8fbff', .05, coat=1, emit=.5), seg=10)), i) for i, R_ in enumerate([.03 + .012 * (j % 4) for j in range(16)])]; cam = Cam(36)
    def f(t, D): k = ease(t / .5); z = lerp(2.6, 1.35, k); sail(s, t, lerp(-.5, .0, k), 0, z, -.30, lerp(.5, .0, k), (.9, 1.7), .04, 1.06); rise(B, t); burst(G, (0, -.5, 1.5), t, .7, 1.2, .9); [setattr(o, 'location', (-1.5 - .5 * ((t * 1.4 + i / 16) % 1) + .05 * math.sin(i * 5), .1 * math.sin(i * 3), z + .1 * math.cos(i * 7) + .4 * ((t * 1.4 + i / 16) % 1))) for o, i in sp]; cam.put(lerp((.1, -5.0, 1.45), (0, -4.3, 1.4), ease(t / D)), (.0, 0, 1.35), None, .003, t)
    return f
def s_ice():
    """Under the Antarctic ice: a tiny sub, a vast ceiling."""
    under('ice', 3.3); floor_(-1.6, '#2a6a88'); B = bubs(30, 6); s = boat(.85); P = []
    for i in range(3): p = blob([((0, 0, 0), (.20, .09, .09)), ((.18, 0, .03), (.07, .06, .06))], .02, 3, 'pgb'); paint(p, lambda c: rgb('#ffffff')[:3] if c.z < -.005 and c.x < .15 else rgb('#1e2430')[:3], 'pgp', .5); ball((.05, .018, .018), (.27, 0, .03), mat('pgo', '#ffa03a', .5), p, seg=10); [ball((.035, .12, .012), (-.02, q * .12, 0), mat('pgk', '#1e2430', .5), p, (0, 0, q * .5), 12) for q in (1, -1)]; P.append(p)
    area((-1, -4.4, 2.6), (0, 0, 1.2), 2.5, 150, '#eafaff'); cam = Cam(30)
    def f(t, D): sail(s, t, lerp(-.95, .35, t / D), 0, 1.15, -.15, -.04, (.8, 1.7)); rise(B, t); [(setattr(p, 'location', (lerp(-2.4, 2.4, ((t * .30 + i * .27) % 1)), 1.0 + .5 * i, 2.1 + .25 * math.sin(t * 2.5 + i * 2) - .2 * i)), setattr(p, 'rotation_euler', (0, .3 * math.cos(t * 2.5 + i * 2) * -1, 0)), setattr(p, 'scale', (1.5,) * 3)) for i, p in enumerate(P)]; cam.put(lerp((.2, -5.4, 1.0), (0, -6.0, 1.15), ease(t / D)), (0, 1, 1.55), None, .003, t)
    return f
def s_hours():
    """Hours and hours of it, lights on."""
    under('deep', 2.7); floor_(-.9, '#1e4a68'); s = boat(1.0, lights=True); B = bubs(24, 9); area((-1.2, -4, 2.6), (0, 0, 1.0), 2.5, 260, '#d8f0ff'); G = [ball((.02, .02, .02), (random.Random(i).uniform(-3, 3), random.Random(i + 50).uniform(-1, 5), random.Random(i + 90).uniform(-.5, 2.5)), mat('plk', '#bff0ff', .4, emit=1.5), seg=8) for i in range(60)]; GX = [o.location.x for o in G]; cam = Cam(33)
    def f(t, D): sail(s, t, -.35 + .10 * math.sin(t), 0, 1.15, -.12, .06, (.6, 1.5), .06); rise(B, t); [setattr(o.location, 'x', (x - 1.6 * t + 3) % 6 - 3) for o, x in zip(G, GX)]; cam.put(lerp((.4, -5.3, 1.2), (.2, -4.8, 1.15), ease(t / D)), (.15, 0, 1.12), None, .004, t)
    return f
def thermo(loc, s=1.0):
    g = empty(loc); g.scale = (s,) * 3; gl = mat('tgl', '#f4fbff', .1, coat=1, emit=.15); box((.34, .10, 1.55), (0, .04, .72), mat('wht', '#fbfbf6', .4, coat=.3), parent=g, bevel=.05); cyl(.05, 1.2, (0, -.03, .78), gl, parent=g); ball((.13, .10, .13), (0, -.03, .10), mat('tmr', '#ff3a3a', .3, coat=.6, emit=.5), g, seg=24); c = cyl(.042, 1, (0, -.06, .6), mat('tmr', '#ff3a3a', .3, coat=.6, emit=.5), parent=g); [box((.07, .02, .014), (.115, -.02, .35 + .13 * i), mat('fdk', '#2a3038', .5), parent=g) for i in range(8)]
    def setv(v): c.scale.z = .15 + .95 * v; c.location.z = .15 + (.15 + .95 * v) / 2
    return g, setv
def s_deep():
    """Down deep, taking the temperature."""
    under('deep', 0); floor_(-.4, '#1e4a68'); s = boat(.95, lights=True); g, sv = thermo((.72, -.3, .62), 1.1); B = bubs(24, 7); area((-1.0, -4, 2.6), (.2, 0, 1.0), 2.5, 150, '#d8f0ff'); R = random.Random(5); [(tube([(x, y, -.5), (x + .1, y, -.1), (x, y, h)], .03, mat('crl' + c, c, .6, emit=.15)), ball((.10, .10, .08), (x, y, h), mat('crl' + c, c, .6, emit=.15), seg=14)) for x, y, h, c in [(R.choice((-1, 1)) * R.uniform(.5, 2.2), R.uniform(.5, 2.5), R.uniform(.0, .5), R.choice(('#ff7a9a', '#ffb04a', '#8ae0c0'))) for _ in range(12)]]; cam = Cam(35)
    def f(t, D): sail(s, t, -.42, .1, 1.45, -.30, .10, (.7, 1.8), .05); sv(lerp(.15, .80, ease((t - .3) / (D - .5)))); g.rotation_euler.y = .03 * math.sin(t * 3); rise(B, t); cam.put(lerp((.1, -5.2, 1.5), (0, -4.7, 1.45), ease(t / D)), (.02, 0, 1.32), None, .003, t)
    return f
def s_lab():
    """Scientists read the numbers."""
    office('#2f8a9a', '#d8dce4'); sc = empty((0, 1.35, 2.25)); box((1.95, .08, 1.30), (0, .03, 0), mat('fdk', '#2a3038', .5), parent=sc, bevel=.03); box((1.84, .07, 1.19), (0, .0, 0), mat('scb', '#0e2a4a', .5, emit=.2), parent=sc); text('DEEP OCEAN', .135, (0, -.045, .40), mat('sct', '#ffffff', .4, emit=.5), (pi / 2, 0, 0), sc, .004); N = 24; V = [(-.78 + 1.56 * i / N, -.38 + .55 * (i / N) ** 1.2 + .035 * math.sin(i * 1.9)) for i in range(N + 1)]; D_ = [ball((.028, .02, .028), (x, -.05, z), mat('ln1', '#ff6a3a', .4, emit=1.2), sc, seg=10) for x, z in V]; L = [tube([(a[0], -.05, a[1]), (b[0], -.05, b[1])], .014, mat('ln1', '#ff6a3a', .4, emit=1.2), sc) for a, b in zip(V, V[1:])]; [box((1.6, .01, .006), (0, -.038, -.40 + .2 * i), mat('grd', '#3a6a9a', .5, emit=.2), parent=sc) for i in range(4)]
    a = person(skin='#8a5636', hair='#15100c', shirt='#ffffff', pants='#4a5a7a', shoes='#2a2a30', style='bun', face='happy', scale=.96, head=1.3, glasses=True); b = person(skin='#f0c6a0', hair='#c8602a', shirt='#ffffff', pants='#3a4a6a', shoes='#2a2a30', style='messy', face='wow', scale=1.0, head=1.3); W = mat('lab', '#ffffff', .8, sheen=.3)
    for p in (a, b): lids(p); stand(p); o = lathe([(.17, .05), (.19, -.1), (.235, -.42), (.225, -.42), (.16, .05)], W, parent=p['body'], seg=40); o.scale = (1, .78, 1)
    s = boat(.34); cam = Cam(36)
    def f(t, D): n = ease(t / 1.5) * N; [setattr(o, 'scale', (1, 1, 1) if i <= n else (.001,) * 3) for i, o in enumerate(D_)]; [setattr(o, 'scale', (1, 1, 1) if i < n - .5 else (.001,) * 3) for i, o in enumerate(L)]; place(a, -.58, .35, pi - .35); place(b, .58, .35, pi + .35); k = ease((t - .6) / .25); arm(a, 1, .3 + 1.9 * k, -.95 * k, .1); arm(b, 0, .4, .2, 1.4); arm(b, 1, .9, .0, 1.3); a['head'].rotation_euler = (.12 * k, 0, .35 * k); b['head'].rotation_euler = (.14, 0, -.35); blink_p(a, t, (.5, 1.6)); blink_p(b, t, (1.1,)); i = min(N, int(n)); sail(s, t, V[i][0] * .9, 1.15, 2.25 + V[i][1] + .2, -.2, -.2, (1.0,), .01); cam.put(lerp((.05, -4.9, 1.85), (0, -4.4, 1.85), ease(t / D)), (0, .3, 1.68), None, .002, t)
    return f
def s_silly():
    """Silly name."""
    bars(0, 0); s = boat(1.25); fl = empty(parent=s['b']); ht = mat('pht', '#ff5ab0', .5); cyl(.13, .30, (.30, -.02, .41), ht, .005, s['b'], (0, .25, 0)); ball((.045, .045, .045), (.345, -.02, .57), mat('phw', '#ffffff', .9, sheen=.5), s['b'], seg=14); G = glints(20, '#ffe14a', .025); cam = Cam(36)
    def f(t, D): sail(s, t, 0, 0, 1.35 + .10 * abs(math.sin(t * 9)), -.35 + .15 * math.sin(t * 9), .10 * math.sin(t * 11), (), 0, 1.15); burst(G, (0, -.3, 1.6), t, .1, 1.3, .7); cam.put(lerp((.05, -4.9, 1.45), (0, -4.5, 1.45), ease(t / D)), (0, 0, 1.38), None, .004, t)
    return f
def s_serious():
    """Serious job."""
    under('deep', 2.5); floor_(-.9, '#1e4a68'); s = boat(1.1, lights=True); area((-1.6, -3.6, 2.6), (0, 0, 1.1), 1.8, 340, '#cfeaff'); B = bubs(20, 3); cam = Cam(30)
    def f(t, D): sail(s, t, -.25 + .25 * t, -.1, 1.2, -.62, -.05, (.8,), .03, .92); rise(B, t); cam.put(lerp((.9, -3.9, .75), (.7, -3.4, .8), ease(t / D)), (.05, 0, 1.15), None, .003, t)
    return f
def s_cta():
    """A new boat with a blank plate, and a pen."""
    mp = dockbg(); g, _ = rrs('', .62); g.location = (.3, 2.4, 0); g.rotation_euler.z = -.3; s = boat(.95, False); box((.70, .02, .26), (-.02, -.275, 0), mat('npl', '#ffffff', .4, coat=.3), parent=s['b'], bevel=.01); [text('?', .22, (-.22 + .2 * i, -.29, 0), mat('npq', '#2a3a5a', .4), (pi / 2, 0, 0), s['b'], .01) for i in range(3)]; St = mat('wdk2', '#d8a05a', .7); [box((.12, .5, .34), (x, -1.5, .52), St, bevel=.02) for x in (-.45, .30)]; p = boss(0); pn = empty(); cyl(.045, .34, (0, 0, .12), mat('mkr', '#e8323c', .4, coat=.4), parent=pn); cyl(.03, .07, (0, 0, .32), mat('fdk', '#2a3038', .5), .012, pn); fill((0, -2, 1.6), 90); cam = Cam(35)
    def f(t, D): s['root'].location = (-.08, -1.5, .95); s['root'].rotation_euler = (0, .03 * math.sin(t * 5), -.18); k = max(0, 1 - abs(t - 1.1) / .08) + max(0, 1 - abs(t - 2.6) / .08); [setattr(e, 'scale', (1, 1, max(.08, 1 - k))) for e in s['eyes']]; place(p, .15, -.65, pi, .35); u = ease((t - .9) / .3); arm(p, 0, .5 + .75 * u, -.10 * u + .1, .5); arm(p, 1, 2.5 + .25 * math.sin(t * 9) * (t < 1.6), -.35, .2); pn.location = hnd(p, 0, .28); pn.rotation_euler = (1.9, 0, .2); p['head'].rotation_euler = (-.03, .07 * math.sin(t * 3), .0); blink_p(p, t, (.7, 2.1, 3.2)); mp.inputs[1].default_value = (-.3 * t, 0, 0); cam.put(lerp((.05, -6.3, 1.8), (0, -5.7, 1.7), ease(t / D)), (0, 0, 1.38), None, .003, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
