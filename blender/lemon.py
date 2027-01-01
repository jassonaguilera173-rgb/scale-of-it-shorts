"""Episode: She Opened a Lemonade Stand on Every Planet.  Usage: python lemon.py SHOT OUT_DIR [first] [last] [step] [--draft]
Poppy faces +Y at yaw 0 (pi = towards the camera). The stand's front faces -Y. Watch for her small green fan in the background."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from kit2 import surface, forest
from penguin import paint, board
from bees import face_
from army import icicles
from tooth import glints, burst, gold, place, hnd, fill
FPS = 24
SHOTS = {'blow': 4.0, 'worst': 1.8, 'maple': 2.4, 'tour': 1.8, 'mday': 2.3, 'mnight': 1.5, 'boil': 1.1, 'freeze': 1.2, 'venus': 1.75, 'sign': 1.5, 'mars': 1.5, 'storm': 3.05, 'jup': 3.1, 'closed': .8, 'titan': 2.9, 'nocust': 1.25, 'nep': 3.35, 'gone': 1.7, 'home': 3.35, 'breeze': 2.45, 'please': 1.3, 'cta': 4.35}
FAST = {'blow', 'tour', 'storm', 'nep', 'gone', 'boil', 'titan'}
# ---------- cast ----------
def poppy(face='happy', space=True, s=.74):
    p = person(skin='#9a6242', hair='#1c1210', shirt='#f6f4ee' if space else '#ff7a4a', pants='#f6f4ee' if space else '#3f7fc8', shoes='#ffc81e', style='short', face=face, scale=s, head=1.40); lids(p); stand(p); h, b = p['head'], p['body']; H = mat('hair', '#1c1210', .6, bump=.7, bump_scale=45); Y = mat('bow', '#ffc81e', .6)
    for q in (1, -1): ball((.085, .085, .095), (q * .185, -.03, .25), H, h, seg=24); ball((.035, .035, .035), (q * .145, -.02, .24), Y, h, seg=14)
    if space:
        gl = mat('hglass', '#ffffff', .02, coat=1); gl.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .10; p['helm'] = nosh(ball((.315, .30, .300), (0, .0, .185), gl, h, seg=48)); rm_ = nosh(_torus(.308, .007, (0, 0, 0), mat('hrim', '#ffffff', .2, coat=1, emit=.5), p['helm'], (pi / 2, 0, 0))); W = mat('swh', '#ffffff', .35, coat=.5); O = mat('sor', '#ffb01e', .5); _torus(.165, .030, (0, 0, .530), O, b).scale = (1.05, .85, 1); box((.26, .14, .34), (0, -.15, .28), W, parent=b, bevel=.04); box((.16, .03, .12), (0, .115, .26), W, parent=b, bevel=.02); [ball(.014, (x, .135, .27), mat('sb%d' % i, c, .4, emit=.8), b, seg=10) for i, (x, c) in enumerate(((-.045, '#ff4a4a'), (0, '#4aff8a'), (.045, '#4ab8ff')))]; [cyl(.056, .04, (0, 0, -.20), O, parent=e) for e in p['elbows']]
    return p
def pitcher(par=None, loc=(0, 0, 0), s=1.0, col='#ffe02a', level=1.0):
    g = empty(loc, par); g.scale = (s,) * 3; L = mat('lem' + col, col, .12, coat=.6, emit=.25); cyl(.088, .20 * level, (0, 0, .02 + .10 * level), L, .078, g); G = mat('pgl', '#ffffff', .03, coat=1); G.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .22; lathe([(0, 0), (.10, 0), (.085, .16), (.095, .27), (.090, .27), (.080, .16), (.094, .01), (0, .01)], G, parent=g, seg=40); tube([(.09, 0, .22), (.16, 0, .20), (.16, 0, .09), (.095, 0, .06)], .012, G, g); g['lq'] = 1; return g
def cup(par=None, loc=(0, 0, 0), full=True): g = empty(loc, par); cyl(.036, .10, (0, 0, .05), mat('cpw', '#ffffff', .5), .046, g); full and cyl(.042, .006, (0, 0, .096), mat('lem#ffe02a', '#ffe02a', .12, coat=.6, emit=.25), parent=g); return g
def lemon_(par, loc, s=1.0): L = mat('lmn', '#ffdc1e', .45, bump=.2, bump_scale=60); g = empty(loc, par); g.scale = (s,) * 3; ball((.055, .042, .042), (0, 0, 0), L, g, seg=20); [ball((.014, .012, .012), (q * .055, 0, 0), L, g, seg=10) for q in (1, -1)]; return g
class Stand:
    """Counter, striped awning, sign, jug, cups. Front faces -Y."""
    def __init__(s, sign='LEMONADE', jug=True):
        g = s.g = empty(name='stand'); W = mat('stw', '#f4b23a', .6, bump=.25, bump_scale=8); W2 = mat('stw2', '#fff6dc', .6, bump=.25, bump_scale=8); [box((.145, .05, .74), (-.58 + .145 * i, -.24, .40), (W, W2)[i % 2], parent=g, bevel=.008) for i in range(9)]; box((1.30, .48, .72), (0, 0, .39), W, parent=g); box((1.44, .62, .05), (0, 0, .80), W2, parent=g, bevel=.012); P = mat('stp', '#e8e0cc', .6)
        [cyl(.022, 1.0, (q * .62, y, 1.30), P, parent=g) for q in (1, -1) for y in (-.22, .22)]; A = mat('aw1', '#ffce1e', .8), mat('aw2', '#ffffff', .8); s.aw = empty((0, 0, 1.80), g); n = 10
        for i in range(n): x = -.65 + 1.3 * (i + .5) / n; box((1.3 / n, .74, .03), (x, -.08, .03), A[i % 2], (.28, 0, 0), s.aw); ball((.65 / n, .02, .055), (x, -.44, -.075), A[i % 2], s.aw, seg=14)
        s.sign = empty((0, -.30, 2.09), g); s.sb = box((1.10, .05, .25), (0, 0, 0), mat('sgb', '#2f7fd0', .5), parent=s.sign, bevel=.03); s.st = text(sign, .155, (0, -.032, 0), mat('sgt', '#ffffff', .5, emit=.4), (pi / 2, 0, 0), s.sign, .004); [cyl(.014, .22, (q * .4, .02, -.16), P, parent=s.sign) for q in (1, -1)]; s.jug = pitcher(g, (.30, -.05, .825)) if jug else None; s.cups = [cup(g, (-.42 + .12 * i, -.10 + .05 * (i % 2), .825)) for i in range(3)]; s.lem = [lemon_(g, (x, y, .87)) for x, y in ((.02, .02), (.10, -.05), (.06, .08))]; text('25', .16, (0, -.272, .46), mat('npk', '#3a2a1a', .7), (pi / 2, 0, 0), g, .003); text('CENTS', .06, (0, -.272, .335), mat('npk', '#3a2a1a', .7), (pi / 2, 0, 0), g, .002)
def fan(s=.36):
    """Her first and only customer: small, green, very patient."""
    root = empty(); root.scale = (s,) * 3; G = mat('aln', '#5ad83a', .4, sheen=.3, coat=.3); o = blob([((0, 0, .55), (.40, .34, .40)), ((0, 0, .22), (.30, .26, .26)), ((.16, -.06, .03), (.12, .17, .07)), ((-.16, -.06, .03), (.12, .17, .07))], .03, 5, 'al'); o.data.materials.append(G); o.parent = root; h = empty((0, 0, .60), root); pu, ey = face_(h, .36, .0); ar = []
    for q in (1, -1): tube([(q * .14, 0, .88), (q * .20, 0, 1.06), (q * .28, -.02, 1.16)], .025, G, root); ball(.06, (q * .28, -.02, 1.18), mat('alb', '#ffdc2a', .3, emit=.6), root, seg=14); a = empty((q * .32, -.06, .36), root); tube([(0, 0, 0), (q * .10, -.06, -.10), (q * .10, -.16, -.14)], .055, G, a); ar.append(a)
    return dict(root=root, pup=pu, eyes=ey, arms=ar)
def fput(f, t, loc, yaw=0, blinks=()): f['root'].location = Vector(loc) + Vector((0, 0, .03 * abs(math.sin(t * 6)))); f['root'].rotation_euler.z = yaw; k = max([max(0, 1 - abs(t - x) / .09) for x in blinks] + [0]); [setattr(e, 'scale', (1, 1, max(.08, 1 - k))) for e in f['eyes']]
# ---------- worlds ----------
def ground(a, b, craters=0, rough=.12, seed=1, scale=.5):
    R = random.Random(seed); C = [(R.uniform(-9, 9), R.uniform(1.5, 26), R.uniform(.35, 1.9)) for _ in range(craters)]; C = [c for c in C if math.hypot(c[0], c[1]) > c[2] + 1.6]
    def f(x, y):
        z = rough * 2 * noise.noise(Vector((x * scale, y * scale, seed))) * _ss(.9, 3.5, math.hypot(x, y)) + .02 * noise.noise(Vector((x * 3, y * 3, seed)))
        for cx, cy, r in C:
            d = math.hypot(x - cx, y - cy) / r
            if d < 1.6: z += r * .22 * (-(1 - d * d) if d < 1 else 0) + r * .13 * math.exp(-((d - 1) / .18) ** 2)
        return z
    o = surface(f, np.linspace(-16, 16, 230), np.linspace(-5, 40, 260), mat('gnd', a, .95), 'gnd'); A, B = rgb(a)[:3], rgb(b)[:3]; paint(o, lambda c: _mix(A, B, .5 + .9 * noise.noise(Vector((c.x * .9, c.y * .9, seed + 3))) + 1.2 * c.z), 'gndm', .95); m = o.data.materials[0]; m.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value = 0; m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 0; box((500, 400, .1), (0, 230, -.12), mat('gfar', a, .95)); return o
def rocks_(cols, n=22, seed=2): R = random.Random(seed); M = mat('rk' + cols, cols, .95, bump=1, bump_scale=3, vary=.3); [ball((r, r * .8, r * .7), (s * R.uniform(1.6, 9), R.uniform(.8, 18), r * .2), M, seg=20, rot=(R.uniform(0, 3), R.uniform(0, 3), 0)) for s in (1, -1) for r in [R.uniform(.08, .5) for _ in range(n // 2)]]
def mural(f, w, h, loc, n=(90, 130), emit=.5, name='mur'):
    """Painted backdrop in the XZ plane; f(u, v) with u, v in -1..1 gives a colour."""
    a, b = n; V = [(w / 2 * (2 * i / (a - 1) - 1), 0, h / 2 * (2 * j / (b - 1) - 1)) for j in range(b) for i in range(a)]; me = bpy.data.meshes.new(name); me.from_pydata(V, [], [(j * a + i, j * a + i + 1, (j + 1) * a + i + 1, (j + 1) * a + i) for j in range(b - 1) for i in range(a - 1)]); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o.location = loc; glow(o, lambda c: f(c.x * 2 / w, c.z * 2 / h), name, emit); nosh(o); return o
def glow(o, f, name, emit=.5): paint(o, f, name, .9); nt = o.data.materials[0].node_tree; p = nt.nodes['Principled BSDF']; at = [q for q in nt.nodes if q.type == 'ATTRIBUTE'][0]; nt.links.new(at.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = emit
def jupsky():
    sky('#e8c8a0', '#f0dcc0', '#d8a888', .7); sun((.8, 0, .5), 2.6, '#fff0dc', .02); C = [rgb(c)[:3] for c in ('#f4e6cc', '#d8a070', '#fbf2e0', '#b8704a', '#f0d4a8', '#c88a5c', '#fff6e6')]
    def f(u, v): w = v * 5 + .25 * noise.noise(Vector((u * 2.5, v * 9, 1))) + .10 * noise.noise(Vector((u * 9, v * 22, 4))); k = w % 1; i = int(math.floor(w)) + 10; return _mix(C[i % 7], C[(i + 1) % 7], _ss(.35, .65, k))
    mural(f, 120, 150, (0, 60, 18)); n, m = 60, 160; V = [(r * math.cos(a), 0, r * math.sin(a)) for r in [15 * i / (n - 1) for i in range(n)] for a in [2 * pi * j / m for j in range(m)]]; me = bpy.data.meshes.new('spot'); me.from_pydata(V, [], [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n - 1) for j in range(m)]); o = bpy.data.objects.new('spot', me); bpy.context.collection.objects.link(o); A, B, D_, E_ = [rgb(c)[:3] for c in ('#d8482a', '#f0905a', '#a82a1a', '#f8e0c0')]
    def g(c): r = math.hypot(c.x, c.z) / 15; a = math.atan2(c.z, c.x); s = .5 + .5 * math.sin(2 * a + 13 * r + 1.2 * noise.noise(Vector((c.x * .3, c.z * .3, 2)))); k = _mix(_mix(D_, A, _ss(0, .35, r)), B, s * .75); return _mix(k, E_, _ss(.80, .97, r))
    glow(o, g, 'spot', .55); nosh(o); e = empty((3.5, 57, 24)); e.scale = (1.15, 1, .78); o.parent = e; return o
def decks(col='#f4dcc0', z=-1.2, n=9, seed=3): M = mat('clj' + col, col, 1.0, sss=.4, emit=.12); R = random.Random(seed); return [cloud((R.uniform(-5, 5), 2 + i * 1.6, z + R.uniform(-.5, .2)), R.uniform(1.4, 2.4), M, seed + i) for i in range(n)]
def raft(par=None):
    """A little floating deck with balloons underneath it all."""
    g = empty(parent=par); box((2.3, 1.7, .10), (0, .1, -.05), mat('rft', '#b87a42', .6, bump=.3, bump_scale=6), parent=g, bevel=.02); [ball((.28, .28, .28), (x, y, -.30), mat('bln%d' % i, c, .25, coat=.8), g, seg=28) for i, (x, y, c) in enumerate(((-.85, -.45, '#ff5a5a'), (.0, -.5, '#ffd02a'), (.85, -.45, '#4ab8ff'), (-.45, .6, '#7ae05a'), (.5, .6, '#c87aff')))]; return g
# ---------- shots ----------
def nepsky(): sky('#0c2f9a', '#2f6fe0', '#8ac0ff', .9); sun((.7, 0, .6), 2.6, '#dcecff', .02); decks('#9ac4ff', -1.6, 9, 5)
def streaks(n=60, seed=1, col='#dff0ff'): R = random.Random(seed); m = mat('stk', col, .5, emit=1.2); return [(nosh(ball((R.uniform(.25, .7), .007, .007), (0, 0, -9), m, seg=8)), R.uniform(-.8, 3.5), R.uniform(-.6, 3.6), R.uniform(0, 6), R.uniform(9, 15)) for _ in range(n)]
def wind(S, t): [setattr(o, 'location', (-3 + (x + v * t) % 6, y, z)) for o, y, z, x, v in S]
def s_blow():
    """Hook: hold on!"""
    nepsky(); S = Stand(); raft(); p = poppy('wow'); W = streaks(70); fill((0, 0, 1.3), 120, -3.4, 2); CL = [lemon_(None, (0, 0, -9), 1.2) for _ in range(12)]; R = random.Random(2); LV = [(R.uniform(-.3, .3), R.uniform(-.5, .2), R.uniform(.9, 1.2), R.uniform(0, 1.6), R.uniform(2.2, 3.6), R.uniform(.2, 1.3)) for _ in CL]; cam = Cam(34)
    def f(t, D):
        wind(W, t); k = ease((t - 1.5) / .5); u = max(0, t - 1.6); s = .05 * math.sin(t * 31); S.g.rotation_euler = (0, .07 + .05 * math.sin(t * 17) + .5 * k * min(1, u), .1 * k); S.g.location = (2.6 * u * u, 0, .05 * abs(math.sin(t * 23)) + 1.5 * u * u); S.aw.rotation_euler = (0, 0, .03 * math.sin(t * 40)); S.sign.rotation_euler = (0, .12 * math.sin(t * 33), 0)
        a = Vector((-.62, -.24, 1.35)) if t < 1.6 else None; hold = t < 1.6; place(p, 0, 0, pi)
        if hold: p['root'].rotation_euler = (0, lerp(1.0, 1.25, t / 1.6) + .06 * math.sin(t * 21), pi); p['root'].location = (-.60 + 1.02, -.34, 1.02 + .05 * math.sin(t * 19)); [arm(p, i, 3.0, -.05, .05) for i in (0, 1)]
        else: p['root'].rotation_euler = (0, 1.25 - 1.25 * ease(u / .7), pi); p['root'].location = (lerp(.42, -.25, ease(u / .8)), -.34 - .1 * ease(u / .8), lerp(1.02, .0, ease(u / .6) ** 2)); [arm(p, i, lerp(3.0, .9, ease(u / .5)) + .3 * (u > .9) * ease((u - 1.1) / .3), .15, .5) for i in (0, 1)]
        [setattr(p['legs'][i], 'rotation_euler', (.25 * math.sin(t * 24 + i * 2) * (1 - ease(u / .6)), 0, 0)) for i in (0, 1)]; p['head'].rotation_euler = (-.1 * hold + .12 * ease((u - .5) / .4), 0, -.55 * ease((u - .4) / .3) * (1 - ease((u - 1.6) / .2))); blink_p(p, t, (.9, 2.9, 3.4))
        for o, (x, y, z, t0, v, w) in zip(CL, LV): q = max(0, t - t0); o.location = (x + v * q * 1.4, y - .1, z + w * q + .2 * math.sin(q * 9)) if q > 0 else (0, 0, -9); o.rotation_euler = (q * 9, q * 7, 0)
        cam.put(lerp((-.2, -4.0, 1.5), (.0, -4.4, 1.5), ease(t / D)), (.10, 0, lerp(1.25, 1.35, k)), None, .03, t, .04 * math.sin(t * 9))
    return f
def s_worst():
    """One cup saved."""
    nepsky(); raft(); p = poppy('sad'); place(p, 0, -.25, pi, .05 - .86 * .74 + .12); sit(p, .1, -1.1, 1.25); c = cup(); W = streaks(40, 2); fill((0, 0, .8), 80, -2.8, 1.6); cam = Cam(42)
    def f(t, D): wind(W, t); arm(p, 0, .95, -.05, 1.0); arm(p, 1, .35, .15, .5); c.location = hnd(p, 0) + Vector((.02, -.05, -.02)); p['head'].rotation_euler = (.0, .10 * math.sin(pi * ease((t - .5) / .9)), .0); blink_p(p, t, (.45, 1.2, 1.4)); cam.put(lerp((.05, -2.9, 1.0), (.0, -2.4, .98), ease(t / D)), (0, 0, .72), None, .012, t)
    return f
def street(k='day'):
    sky(*(DAY if k == 'day' else GOLD), .95); sun((.80, 0, .6), 4.4, '#fff0d0', .012); box((200, 200, .1), (0, 60, -.05), mat('mdw', '#6cb844', .95, bump=.9, bump_scale=3, vary=.3)); box((60, 3.2, .06), (0, -2.9, -.01), mat('pvm', '#d8d2c4', .85, bump=.3, bump_scale=6, vary=.1)); g = empty(); [house((x, y, 0), w, r, g, seed=i) for i, (x, y, w, r) in enumerate(((-8.0, 12, '#f6d8a8', '#a8483a'), (1.5, 15, '#a8cfd6', '#5a6a8a'), (11, 12, '#f0b8a8', '#8a4a3a')))]; forest([(-3.4, 6.5, 0), (4.0, 7, 0), (7.4, 5.5, 0), (-7.5, 5, 0), (-12, 16, 0), (6, 24, 0), (-3, 24, 0)], 5.5, ('#5aa83a', '#6ab83e', '#e0902a')); [box((.10, .05, .62), (-7 + .30 * i, 3.4, .31), mat('pkt', '#ffffff', .6), parent=g, bevel=.02) for i in range(48)]; [box((14.5, .04, .07), (0, 3.44, z), mat('pkt', '#ffffff', .6)) for z in (.2, .46)]
def s_maple():
    """Maple Street, no traffic."""
    street(); S = Stand(); p = poppy('sad', False); place(p, 0, .42, pi); B = mat('tmb', '#b8894a', .9); tw = empty(); R = random.Random(1); [_torus(.17, .008, (0, 0, 0), B, tw, (R.uniform(0, 3), R.uniform(0, 3), R.uniform(0, 3))) for _ in range(16)]; sn = board([('MAPLE ST', 1.0)], (.72, .17), (1.32, .8, 2.05), '#1f7a4a', 0, .11); cyl(.025, 2.0, (1.32, .85, 1.0), mat('plm', '#9aa4ac', .3, .8)); fill((0, 0, 1.1), 90, -3.4, 1.8); cam = Cam(38)
    def f(t, D): arm(p, 0, 1.15, -.15, 1.75); arm(p, 1, .9, .0, 1.1); p['body'].rotation_euler.x = -.12; p['head'].rotation_euler = (-.05, .16, .35 * math.sin(t * 1.3 - .6)); blink_p(p, t, (.7, 1.5)); tw.location = (-1.9 + 1.65 * t, -.85, .18 + .14 * abs(math.sin(t * 5))); tw.rotation_euler = (0, 7 * t, .4); cam.put(lerp((-.2, -4.4, 1.35), (.05, -3.7, 1.35), ease(t / D)), (.08, 0, 1.12), None, .006, t)
    return f
def rocket(par, x, y=0): g = empty((x, y, .32), par); cyl(.10, .46, (0, 0, .1), mat('rkt', '#f4f4f0', .25, coat=.8), parent=g); cyl(.10, .22, (0, 0, .44), mat('rkr', '#ff4a3a', .3, coat=.8), .005, g); cyl(.06, .08, (0, 0, -.16), mat('rkn', '#4a5058', .3, .8), .09, g); F = empty((0, 0, -.22), g); ball((.065, .065, .24), (0, 0, -.18), mat('flm', '#ffb02a', .5, emit=7), F, seg=18); ball((.035, .035, .15), (0, 0, -.11), mat('flw', '#fff6c0', .5, emit=12), F, seg=16); return F
def s_tour():
    """Strap on two rockets. Done."""
    street(); S = Stand(); p = poppy('happy'); p['root'].parent = S.g; place(p, 0, .44, pi, .02); box((1.3, .8, .05), (0, .3, .02), mat('rft', '#b87a42', .6, bump=.3, bump_scale=6), parent=S.g, bevel=.01); F = [rocket(S.g, x) for x in (-.80, .80)]; M = cloud_mat(); SM = [ball(1, (0, 0, -9), M, seg=22) for _ in range(34)]; R = random.Random(3); V = [(R.uniform(0, 6.3), R.uniform(.5, 1.7), R.uniform(0, .5), R.choice((-.8, .8))) for _ in SM]; L = pt((0, -.3, .3), 0, '#ffb050', .3); cam = Cam(36)
    def f(t, D):
        on = ease((t - .35) / .15); u = max(0, t - .65); S.g.location = (.02 * math.sin(t * 50) * on, 0, .03 * on + 2.3 * u * u); [setattr(a, 'scale', (on, on, on * (1 + .25 * math.sin(t * 60)) * (1 + u))) for a in F]; L.location.z = .2 + S.g.location.z; L.data.energy = 90 * on
        for o, (a, v, t0, x) in zip(SM, V): q = max(0, t - .4 - t0); o.location = (x + math.cos(a) * v * ease(q / 1.2) * .9, math.sin(a) * v * .6 * ease(q / 1.2), .12 + .18 * q) if q > 0 else (0, 0, -9); o.scale = (.10 + .30 * ease(q / .9),) * 3
        arm(p, 0, .9 + 1.6 * ease((t - .7) / .2), .05, .4); arm(p, 1, .9, .1, .7); p['head'].rotation_euler = (.1 * on, 0, 0); blink_p(p, t, (.3,)); cam.put((.1, -4.6, 1.3), (0, 0, 1.15 + .85 * ease(u / 1.1) * 1.8), None, .006 + .02 * on, t)
    return f
def mercury(day=True): sky('#020308', '#04060c', '#080a12', .5, stars=1); sun((.95, 0, .75), 7.0 if day else .35, '#fff4dc' if day else '#a8c0ff', .02); ground('#a89a8c' if day else '#6a7488', '#7a6c62' if day else '#4a5468', 26, .18, 4); rocks_('#8a7c70' if day else '#5a6478')
def s_mday():
    """Mercury, daytime."""
    mercury(); S = Stand(); p = poppy('sad'); place(p, 0, .42, pi); nosh(ball(6.5, (-14, 62, 29), mat('sunb', '#fff2c0', .9, emit=14), seg=48)); D_ = mat('swt', '#8ad0ff', .1, coat=1, emit=.3); DR = [ball((.014, .010, .022), (0, 0, -9), D_, p['head'], seg=10) for _ in range(5)]; th = empty((.88, -.25, 1.0)); cyl(.07, 1.0, (0, 0, .1), mat('thw', '#ffffff', .3, coat=.5), parent=th); ball(.115, (0, 0, -.42), mat('thr', '#ff2a2a', .25, coat=.8, emit=.4), th, seg=24); bar = cyl(.038, 1.0, (0, -.045, .0), mat('thr', '#ff2a2a', .25, coat=.8, emit=.4), parent=th); tt = text("800 F", .20, (.28, -.62, 1.50), mat('hot', '#ff8a3a', .5, emit=1.6), (pi / 2, 0, 0), None, .01); fn = fan(); fill((0, 0, 1.2), 70, -3.2, 1.8); cam = Cam(36)
    def f(t, D):
        k = ease((t - .55) / .7); bar.scale.z = .25 + .75 * k; bar.location.z = -.40 + .50 * (.25 + .75 * k); tt.scale = (max(.001, ease((t - 1.1) / .15)),) * 3; th.rotation_euler.y = .03 * math.sin(t * 40) * (t > 1.2); fput(fn, t, (-1.9, 4.2, .05), .3, (.9,)); arm(p, 0, .5, .3, 1.9 + .2 * math.sin(t * 16)); arm(p, 1, .8, .05, .9); p['body'].rotation_euler.x = -.06; p['head'].rotation_euler = (-.05, .10 * math.sin(t * 2), 0); blink_p(p, t, (.6, 1.6))
        for i, o in enumerate(DR): q = (t * .8 + i * .2) % 1; o.location = (-.10 + .05 * i, .150 - .2 * abs(-.10 + .05 * i), .26 - .16 * q); o.scale = (min(1, q * 5),) * 3
        cam.put(lerp((-.15, -4.5, 1.35), (.05, -3.8, 1.35), ease(t / D)), (.10, 0, 1.18), None, .006, t)
    return f
def s_mnight():
    """Mercury, night."""
    mercury(False); S = Stand(); p = poppy('sad'); place(p, 0, .42, pi); I = icicles; I(S.g, [(-.65 + .1 * i, -.50, 1.72) for i in range(14)], 1.8); tt = text("-300 F", .22, (.0, -.55, 1.45), mat('cold', '#7ad0ff', .5, emit=1.8), (pi / 2, 0, 0), None, .01); tt.location = (.30, -.62, 1.46); area((-1.6, -3.2, 2.9), (0, 0, 1.1), 1.6, 120, '#b8d4ff'); area((1.9, -2.4, 1.8), (0, 0, 1.1), 1.2, 30, '#ffe0c0'); fn = fan(); BL = mat('scf', '#ff4a3a', .8, sheen=.5); _torus(.13, .045, (0, .0, .52), BL, p['body']); cam = Cam(38)
    def f(t, D): p['root'].location.x = .010 * math.sin(t * 72); [arm(p, i, .8, -.30, 1.75) for i in (0, 1)]; p['head'].rotation_euler = (.03 * math.sin(t * 60), .03 * math.sin(t * 67), 0); blink_p(p, t, (.4, .9)); tt.scale = (max(.001, ease((t - .25) / .15)),) * 3; fput(fn, t, (-1.5, 3.2, .05), .3, (.7,)); cam.put(lerp((.15, -4.0, 1.4), (.0, -3.6, 1.35), ease(t / D)), (.05, 0, 1.2), None, .005, t)
    return f
def jugset(day): mercury(day); S = Stand(jug=False); S.g.location = (-.1, .35, -.0); j = pitcher(None, (0, .15, .825), 1.5, '#ffe02a' if day else '#f0f4b0', .92); area((-1.0, -1.6, 1.9), (0, .1, 1), .8, 30 if day else 26, '#fff0dc' if day else '#b8d4ff'); return S, j
def s_boil():
    """Blub."""
    S, j = jugset(True); B = mat('bbl2', '#fff6a0', .1, coat=1, emit=.5); R = random.Random(1); BB = [(ball(1, (0, 0, -9), B, j, seg=14), R.uniform(0, 6.3), R.uniform(0, .07), R.uniform(0, 1), R.uniform(.010, .022)) for _ in range(40)]; SM = soft('#ffffff', .5, .5); ST = [(nosh(ball(1, (0, 0, -9), SM, seg=18)), R.uniform(-.08, .08), R.uniform(0, 1)) for _ in range(14)]; cam = Cam(46)
    def f(t, D):
        for o, a, r, ph, s in BB: q = (t * 2.2 + ph) % 1; o.location = (r * math.cos(a), r * math.sin(a), .03 + .19 * q); o.scale = (s * (.5 + q),) * 3
        for o, x, ph in ST: q = (t * 1.1 + ph) % 1; o.location = (x + .08 * math.sin(q * 6 + ph * 9), .15, 1.22 + .75 * q); o.scale = (.05 + .16 * q,) * 3
        j.rotation_euler = (.03 * math.sin(t * 45), .03 * math.sin(t * 52), 0); cam.put(lerp((.05, -1.9, 1.35), (0, -1.6, 1.3), t / D), (0, .15, 1.10), None, .006, t)
    return f
def s_freeze():
    """Clunk."""
    S, j = jugset(False); I = mat('icb', '#bfe8ff', .06, coat=1, emit=.25); I.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .5; c = box((.40, .36, .46), (0, .15, 1.06), I, bevel=.05); icicles(None, [(-.18 + .05 * i, -.04, .84) for i in range(8)], 1.6); SP = [cyl(.012, .22, (.11 * math.cos(a), .15 + .11 * math.sin(a), 1.30), I, .001, rot=(.6 * -math.sin(a), .6 * math.cos(a), 0)) for a in [i * pi / 4 for i in range(8)]]; G = glints(10, '#dff4ff', .008); cam = Cam(46)
    def f(t, D): k = ease((t - .08) / .15); c.scale = (k, k, k) if k > .01 else (.01,) * 3; [setattr(o, 'scale', (max(.01, ease((t - .15) / .12)),) * 3) for o in SP]; burst(G, (0, .0, 1.15), t, .12, .4, .6); cam.put(lerp((.05, -1.9, 1.35), (0, -1.65, 1.3), t / D), (0, .15, 1.10), None, .004 + .03 * math.exp(-max(0, t - .1) * 9) * (t > .1), t)
    return f
def venus(): sky('#d8902a', '#f0c060', '#f8dc98', .95); sun((.6, 0, .4), 2.0, '#ffe0a0', .15); ground('#b8702f', '#8a4a20', 5, .20, 7); rocks_('#8a4a24'); V = [veil((x, y, z), (9, 3.2), '#ffd880', .55, 2.2, (1, 2.2), emit=.5) for x, y, z in ((-2, 9, 4.6), (2.5, 14, 6.5), (0, 20, 9))]; return V
def acid(n=60, seed=2): R = random.Random(seed); m = mat('acd', '#c8f02a', .15, coat=1, emit=.7); return [(nosh(ball((.010, .010, .045), (0, 0, -9), m, seg=8)), R.uniform(-2, 2), R.uniform(-.9, 2.6), R.uniform(0, 3.6), R.uniform(3.4, 5)) for _ in range(n)]
def raining(A, t): [setattr(o, 'location', (x, y, (z - v * t) % 3.6)) for o, x, y, z, v in A]
def s_venus():
    """An umbrella, briefly."""
    V = venus(); S = Stand(); p = poppy('wow'); place(p, 0, .42, pi); A = acid(50); u = empty(); C = mat('umb', '#ff4a6a', .5), mat('umb2', '#ffffff', .5); [ball((.40, .09, .05), (.36 * math.cos(a), .36 * math.sin(a), -.06), C[i % 2], u, (0, .35, a), 18) for i, a in enumerate([i * pi / 4 for i in range(8)])]; cyl(.010, .75, (0, 0, -.35), mat('stk2', '#5a4a3a', .5), parent=u); fill((0, 0, 1.2), 80, -3.4, 1.8); cam = Cam(36)
    def f(t, D): raining(A, t); [setattr(m.inputs['Location'], 'default_value', (.25 * t, 0, 0)) for _, m, _ in V]; arm(p, 0, 1.6, .25, .9); arm(p, 1, .7, .1, 1.0); u.location = hnd(p, 0) + Vector((0, -.05, .55)); u.rotation_euler = (.05 * math.sin(t * 5), .12, t * .3); p['head'].rotation_euler = (.25 * math.sin(pi * ease((t - .4) / .9)), 0, .1 * math.sin(t * 4)); blink_p(p, t, (.5, 1.3)); cam.put(lerp((.3, -4.4, 1.3), (.05, -3.9, 1.4), ease(t / D)), (.05, 0, 1.25), None, .006, t)
    return f
def s_sign():
    """Sizzle."""
    V = venus(); S = Stand(); A = acid(40, 5); SM = soft('#f4ffb0', .55, .5); R = random.Random(3); ST = [(nosh(ball(1, (0, 0, -9), SM, seg=18)), R.uniform(-.5, .5), R.uniform(0, 1)) for _ in range(16)]; M = mat('sgb', '#2f7fd0', .5); BL = mat('drp2', '#2f7fd0', .2, coat=1); DR = [ball((.045, .025, .05), (x, -.30, 1.98), BL, S.g, seg=14) for x in (-.45, -.28, -.1, .08, .24, .42)]; p = poppy('wow'); place(p, 0, .42, pi); fill((0, 0, 1.9), 70, -3.0, 1.4); cam = Cam(44)
    def f(t, D):
        raining(A, t); k = ease((t - .15) / 1.15); S.sign.scale = (1 - .12 * k, 1, max(.02, 1 - .98 * k)); S.sign.location.z = 2.09 - .12 * k; S.sign.rotation_euler.y = .10 * k
        for i, o in enumerate(DR): q = max(0, t - .2 - .12 * i); o.scale = (1 - .3 * q, 1, 1 + 4.0 * q); o.location.z = 1.98 - .28 * q
        for o, x, ph in ST: q = (t * .9 + ph) % 1; o.location = (x, -.35, 2.0 + .35 * q); o.scale = ((.04 + .07 * q) * ease(t / .3),) * 3
        p['head'].rotation_euler = (.35, 0, 0); [arm(p, i, .6, .1, 1.7) for i in (0, 1)]; blink_p(p, t, (.8,)); cam.put(lerp((.1, -3.1, 1.75), (.0, -2.8, 1.85), t / D), (0, 0, 1.78), None, .006, t)
    return f
def mars(): sky('#b87a52', '#e0a87c', '#f4d0a8', .95); sun((1.0, 0, .5), 3.6, '#ffe8d0', .012); ground('#c8582c', '#9a3c1e', 9, .22, 9); rocks_('#a8482a', 30); [ball((a, 10, h), (x, y, -2), mat('mml%d' % i, c, .95, bump=.8, bump_scale=.5, vary=.3), seg=40) for i, (x, y, a, h, c) in enumerate(((-24, 70, 26, 14, '#b8683e'), (26, 84, 32, 19, '#c07a50'), (2, 110, 40, 12, '#c88a62')))]
def s_mars():
    """Lovely view."""
    mars(); S = Stand(); p = poppy('happy'); place(p, 0, .42, pi); fn = fan(); rv = empty((1.55, 3.4, .0)); W = mat('rvw', '#f0f0ea', .4); box((.7, .5, .16), (0, 0, .36), W, parent=rv, bevel=.03); [cyl(.12, .09, (x, y, .12), mat('rvk', '#2a2c32', .7), parent=rv, rot=(pi / 2, 0, 0)) for x in (-.28, 0, .28) for y in (-.3, .3)]; cyl(.02, .5, (.2, 0, .68), W, parent=rv); hd = empty((.2, 0, .95), rv); box((.22, .12, .11), (0, 0, 0), W, parent=hd, bevel=.02); [ball(.03, (q * .055, -.065, 0), mat('bek', '#0a0a0e', .05, coat=1), hd, seg=14) for q in (1, -1)]; fill((0, 0, 1.2), 80, -3.4, 1.8); cam = Cam(36)
    def f(t, D): fput(fn, t, (-1.45, 3.0, .05), .3, (.8,)); hd.rotation_euler.z = .5 * math.sin(t * 2.5); k = ease((t - .3) / .25); arm(p, 0, .9 + .6 * k, .1 + .9 * k, .7 * (1 - k)); arm(p, 1, .9 + .6 * k, .1 + .9 * k, .7 * (1 - k)); p['head'].rotation_euler = (.10 * k, 0, .1 * math.sin(t * 3)); blink_p(p, t, (.6,)); cam.put(lerp((-.4, -4.0, 1.3), (.1, -4.5, 1.5), ease(t / D)), (.05, 0, 1.25), None, .006, t)
    return f
def s_storm():
    """Here it comes. And here it stays."""
    mars(); S = Stand(); p = poppy('wow'); place(p, 0, .42, pi); DM = mat('dst', '#c87a48', 1.0, emit=.15, bump=.8, bump_scale=.6, vary=.3); R = random.Random(2); W = [(ball(R.uniform(2.2, 4.2), (0, 0, -30), DM, seg=26), R.uniform(-14, 14), R.uniform(0, 9), R.uniform(0, 5)) for _ in range(46)]; V = [veil((0, y, 1.4), (7, 5), '#d08850', .92, 1.3, (1, 1.5), emit=.55, lo=.30) for y in (-1.0, -.55, .9)]; cal = board([('DAY', .8), ('1', 1.6)], (.50, .50), (.50, -1.15, 1.42), '#fff8e8', 0, .15, '#c83a2a', '#c83a2a'); num = [o for o in cal.children if o.type == 'FONT'][1]; fill((0, 0, 1.2), 80, -3.4, 1.8); cam = Cam(36)
    def f(t, D):
        k = (t / 1.15)
        for o, x, z, d in W: y = lerp(70, 1.5, min(1, k)) + d * 2; o.location = (x, max(3.2, y), z) if k < 1.02 else (x, 3.2 + d * 2, z); o.rotation_euler = (t * 1.5, t, 0)
        a = ease((t - .95) / .3); [(setattr(q, 'default_value', .46 * a), setattr(m.inputs['Location'], 'default_value', (-2.4 * t, .2 * i, i))) for i, (_, m, q) in enumerate(V)]; n = int(1 + 34 * ease((t - 1.45) / 1.4)); num.data.body = str(n); cal.scale = (max(.001, ease((t - 1.25) / .15)),) * 3; S.sign.rotation_euler.y = .10 * math.sin(t * 25) * a; S.aw.rotation_euler.z = .02 * math.sin(t * 33) * a; p['head'].rotation_euler = (0, .03 * math.sin(t * 30) * a, lerp(.9, 0, ease((t - .7) / .2)) if t < 1.2 else 0); [arm(p, i, .9, .05, .9 + .9 * a) for i in (0, 1)]; blink_p(p, t, (.9, 1.7, 2.3, 2.8)); cam.put(lerp((.0, -4.4, 1.5), (.05, -3.7, 1.35), ease(t / D)), (.08, 0, 1.25), None, .006 + .015 * a, t)
    return f
def s_jup():
    """A storm with a birthday."""
    sp = jupsky(); decks(); S = Stand(); raft(); p = poppy('wow'); place(p, -.05, .42, pi); ck = empty(); cyl(.15, .10, (0, 0, .05), mat('ckp', '#ffb0c8', .6), parent=ck); cyl(.155, .03, (0, 0, .10), mat('ckw', '#ffffff', .5), parent=ck); [(cyl(.008, .07, (.08 * math.cos(a), .08 * math.sin(a), .15), mat('cnd', '#4ab8ff', .5), parent=ck), ball((.009, .009, .016), (.08 * math.cos(a), .08 * math.sin(a), .20), mat('cfl', '#ffc83a', .5, emit=8), ck, seg=8)) for a in [i * pi / 3 for i in range(6)]]; tg = board([('HAPPY', .8), ('300+', 1.25)], (.52, .36), (.58, -.62, 1.30), '#fff8e8', 0, .12, '#c83a2a', '#ffb0c8'); fill((0, 0, 1.2), 90, -3.4, 1.8); cam = Cam(34)
    def f(t, D): sp.rotation_euler.y = 1.1 * t; k = ease((t - .8) / .25); [arm(p, i, .35 * k + .5, .0, .7) for i in (0, 1)]; h = (hnd(p, 0) + hnd(p, 1)) / 2; ck.location = h + Vector((0, -.02, .02)); ck.scale = (max(.001, k),) * 3; tg.scale = (max(.001, ease((t - 1.5) / .15)),) * 3; S.g.location.z = .03 * math.sin(t * 3); p['head'].rotation_euler = (.05, 0, .45 * (1 - ease((t - .6) / .25))); blink_p(p, t, (.9, 2.1)); cam.put(lerp((-.1, -4.2, 1.9), (.0, -4.6, 1.5), ease(t / D)), lerp((.3, 0, 2.3), (.05, 0, 1.55), ease((t - .1) / 1.2)), None, .008, t)
    return f
def s_closed():
    """Nope."""
    sp = jupsky(); decks(); S = Stand(); raft(); sh = empty((0, -.30, 1.76), S.g); W = mat('shu', '#e8e0cc', .6); [box((1.26, .03, .095), (0, 0, -.05 - .10 * i), W, parent=sh, bevel=.012) for i in range(9)]; b = board([('CLOSED', 1.0)], (.80, .26), (0, -.38, 1.36), '#d8282c', 0, .17); fill((0, 0, 1.2), 90, -3.4, 1.8); cam = Cam(42)
    def f(t, D): sp.rotation_euler.y = 1.1 * (t + 3); k = ease(t / .14); sh.scale.z = max(.02, k); q = ease((t - .16) / .1); b.scale = (max(.001, q * (1 + .5 * math.exp(-max(0, t - .26) * 12))),) * 3; b.rotation_euler.y = -.10 + .05 * math.exp(-max(0, t - .2) * 5) * math.sin(t * 40); cam.put(lerp((.05, -3.6, 1.5), (0, -3.2, 1.45), t / D), (0, 0, 1.38), None, .004 + .02 * math.exp(-max(0, t - .14) * 9) * (t > .14), t)
    return f
def titan(): sky('#8a5a1e', '#c88a34', '#e0a850', .8); sun((.9, 0, .6), 1.5, '#ffd08a', .2); ground('#8a6432', '#5f4220', 4, .18, 12); rocks_('#a89878', 26, 4); m, mp = __import__('kit2').water_mat('#3a2a14', 1.5, .5, .05, .05, 'mlake'); ball((7, 5, .05), (4.5, 10.5, .03), m, seg=48); V = [veil((0, y, 3.5), (14, 6), '#e0a04a', .5, 1.2, (1, 2), emit=.35) for y in (9, 15)]; return mp
def s_titan():
    """Slow, fat, upside-down-weather rain."""
    titan(); S = Stand(); p = poppy('sad'); place(p, 0, .42, pi); M = mat('mth', '#8ad8ff', .05, coat=1, emit=.35); R = random.Random(4); DR = [(nosh(ball((.030, .030, .042), (0, 0, -9), M, seg=14)), R.uniform(-1.9, 1.9), R.uniform(-1.1, 4), R.uniform(0, 3.8), R.uniform(.9, 1.2)) for _ in range(70)]; area((-1.9, -3.4, 2.9), (0, 0, 1.2), 1.8, 130, '#ffe4b8'); rn = nosh(_torus(8.0, .75, (-9, 60, 27), mat('rng', '#f4dca8', .8, emit=.5), None, (1.15, .35, 0))); rn.scale.z = .08; nosh(ball(5.2, (-9, 60, 27), mat('sat', '#f0cc88', .8, emit=.4), seg=40)); fn = fan(); cam = Cam(36)
    def f(t, D): [setattr(o, 'location', (x + .05 * math.sin(t * 2 + z), y, (z - v * t) % 3.8)) for o, x, y, z, v in DR]; fput(fn, t, (1.25, 2.6, .05), -.3, (1.1, 2.2)); arm(p, 0, 1.15, -.15, 1.75); arm(p, 1, lerp(.9, 1.5, ease((t - .9) / .3)), .5 * ease((t - .9) / .3), .5); p['head'].rotation_euler = (lerp(0, .20, ease((t - .8) / .3)) * (1 - ease((t - 2.1) / .3)), .10, -.3 * ease((t - .9) / .3)); blink_p(p, t, (.6, 1.7, 2.5)); cam.put(lerp((.15, -4.9, 1.7), (.0, -3.9, 1.35), ease(t / D)), lerp((-.1, 0, 1.75), (.05, 0, 1.2), ease(t / D)), None, .006, t)
    return f
def s_nocust():
    """Nobody. Wait, who is that?"""
    titan(); S = Stand(); p = poppy('sad'); place(p, 0, .42, pi); area((-1.9, -3.4, 2.9), (0, 0, 1.2), 1.8, 130, '#ffe4b8'); fn = fan(.34); ck = mat('crk', '#8a7a5a', .9); rk = ball((.5, .35, .42), (-1.02, .1, .08), ck, seg=28); cam = Cam(40)
    def f(t, D): k = ease((t - .35) / .15) * (1 - ease((t - .95) / .12)); fput(fn, t, (-.98, .45, -.05 + .45 * k), .2, (.7,)); look = ease((t - .7) / .2); p['head'].rotation_euler = (-.05, .1, .5 * (1 - look) - .75 * look * 0 - .3 * look); [arm(p, i, .9, .0, 1.0) for i in (0, 1)]; blink_p(p, t, (.3, .9)); cam.put(lerp((.05, -3.9, 1.3), (-.05, -3.5, 1.3), t / D), (-.12, .1, 1.1), None, .005, t)
    return f
def s_nep():
    """Neptune: hold on to everything."""
    nepsky(); S = Stand(); raft(); p = poppy('wow'); W = streaks(50, 3); tt = text('1,200 MPH', .22, (0, -.62, .22), mat('spd', '#ffffff', .5, emit=1.4), (pi / 2, 0, 0), None, .01); SK = empty((-.80, .1, 1.9)); cyl(.018, 1.9, (-.80, .1, .95), mat('stp', '#e8e0cc', .6)); C = [empty(parent=SK) for _ in range(6)]; [cyl(.11 - .012 * i, .15, (.075, 0, 0), mat(('wsr', 'wsw')[i % 2], ('#ff5a2a', '#ffffff')[i % 2], .8), .10 - .012 * i, c, (0, pi / 2, 0)) for i, c in enumerate(C)]; fill((0, 0, 1.3), 120, -3.4, 2); cam = Cam(34)
    def f(t, D):
        g = ease(t / 2.6); wind(W, t * (1 + .2 * g)); [setattr(o, 'hide_render', i > 8 + 42 * g) for i, (o, *_) in enumerate(W)]; x = Vector((0, 0, 0))
        for i, c in enumerate(C): a = lerp(.9, -.02, ease(t / .8)) + .10 * math.sin(t * 24 - i * .9) * (.4 + g); c.location = x; c.rotation_euler.y = a; x = x + Vector((.15 * math.cos(a), 0, -.15 * math.sin(a)))
        sh = (.02 + .10 * g); S.g.rotation_euler.y = .02 + .10 * g + sh * .5 * math.sin(t * 22); S.g.location = (.10 * g, 0, .04 * g * abs(math.sin(t * 25))); S.aw.rotation_euler.z = .03 * g * math.sin(t * 40); S.sign.rotation_euler.y = .15 * g * math.sin(t * 31); place(p, .0 + .1 * g, .42, pi); p['body'].rotation_euler = (-.1, -.28 * g, 0); [arm(p, i, 1.1 + .3 * g, .45 * g, .5) for i in (0, 1)]; p['head'].rotation_euler = (.0, -.15 * g + .05 * math.sin(t * 27) * g, 0); blink_p(p, t, (.5, 1.6, 2.4)); tt.scale = (max(.001, ease((t - 1.0) / .2)),) * 3; tt.location.x = .05 + .02 * math.sin(t * 50) * g; cam.put(lerp((.1, -4.2, 1.4), (.0, -4.0, 1.4), ease(t / D)), (.05, 0, 1.25), None, .008 + .025 * g, t, .03 * g * math.sin(t * 8))
    return f
def s_gone():
    """Bye."""
    nepsky(); S = Stand(); raft(); p = poppy('wow'); W = streaks(60, 3); place(p, -.15, .30, pi); mk = box((1.3, .48, .004), (0, 0, .002), mat('mrk', '#8a5a30', .8)); fill((0, 0, 1.3), 120, -3.4, 2); cam = Cam(34)
    def f(t, D): wind(W, t * 1.2); u = max(0, t - .12); S.g.location = (3.4 * u * u + .6 * u, 2.0 * u * u, 2.6 * u * u); S.g.rotation_euler = (0, .12 + 2.4 * u * u, 1.2 * u); [arm(p, i, 1.1 * (1 - ease((t - .7) / .3)) + .1, .25, .5 * (1 - ease((t - .7) / .3)) + .1) for i in (0, 1)]; p['head'].rotation_euler = (.25 * ease(t / .4) * (1 - ease((t - 1.1) / .25)), 0, -.85 * ease(t / .4) * (1 - ease((t - 1.1) / .25))); p['body'].rotation_euler.y = -.10; blink_p(p, t, (1.15, 1.45)); cam.put(lerp((.0, -4.3, 1.4), (-.05, -3.6, 1.2), ease(t / D)), lerp((.15, 0, 1.45), (-.05, 0, .95), ease((t - .3) / .9)), None, .02, t)
    return f
def s_home():
    """Maple Street again. It looks different now."""
    street(); S = Stand(); p = poppy('happy'); place(p, 0, .42, pi); th = empty((.90, -.25, 1.0)); cyl(.07, 1.0, (0, 0, .1), mat('thw', '#ffffff', .3, coat=.5), parent=th); G_ = mat('thg', '#3ac85a', .25, coat=.8, emit=.3); ball(.115, (0, 0, -.42), G_, th, seg=24); cyl(.038, .55, (0, -.045, -.14), G_, parent=th); tt = text('72 F', .22, (.62, -.34, 1.84), mat('nic', '#1f9a4a', .5, emit=.6), (pi / 2, 0, 0), None, .012); fill((0, 0, 1.1), 90, -3.4, 1.8); from bees import butterfly, flap; B = butterfly(.16, '#ff7ab8'); G = glints(10); cam = Cam(36)
    def f(t, D): k = ease((t - .75) / .3); p['helm'].location = (0, .0 - .1 * k, .185 + .9 * k); p['helm'].scale = (max(.001, 1 - ease((t - .95) / .2)),) * 3; [arm(p, i, lerp(.9, 2.7, math.sin(pi * ease((t - .5) / .9))), .10, .5) for i in (0, 1)]; br = math.sin(pi * ease((t - 1.3) / .9)); p['body'].scale = (1 + .06 * br, 1 + .08 * br, 1); p['head'].rotation_euler = (.14 * br, 0, 0); [setattr(o, 'hide_render', False) for o in p['lids']]; blink_p(p, t, (.4, 1.75, 2.8)); tt.scale = (max(.001, ease((t - 1.9) / .15) * (1 + .4 * math.exp(-max(0, t - 2.05) * 8))),) * 3; flap(B, t, lerp((-1.6, -.5, 1.9), (-.45, -.5, 1.55), ease(t / 2.5)), -.6); cam.put(lerp((-.2, -4.8, 1.5), (.05, -4.0, 1.4), ease(t / D)), (.10, 0, 1.18), None, .006, t)
    return f
def s_breeze():
    """Leaves drift by. Nobody melts."""
    street(); S = Stand(); p = poppy('happy', True); [setattr(o, 'hide_render', True) for o in [p['helm'], *p['helm'].children]]; place(p, 0, .42, pi); L = [mat('lf%d' % i, c, .8) for i, c in enumerate(('#e8902a', '#8ac83a', '#f0c83c'))]; R = random.Random(2); LF = [(nosh(ball((.045, .030, .006), (0, 0, -9), L[i % 3], seg=10)), R.uniform(-2, 2), R.uniform(-.9, 1.5), R.uniform(.6, 2.4)) for i in range(14)]; ck = board([('ACID: NONE', 1.0)], (.86, .22), (0, -.62, .46), '#1f9a4a', 0, .12); fn = fan(); fill((0, 0, 1.1), 90, -3.4, 1.8); cam = Cam(40)
    def f(t, D): [(setattr(o, 'location', (-2 + (x + 2 + .9 * t) % 4, y, z + .12 * math.sin(t * 3 + x * 3))), setattr(o, 'rotation_euler', (t * 3 + x, t * 2, x))) for o, x, y, z in LF]; S.aw.rotation_euler.x = .015 * math.sin(t * 4); arm(p, 0, 1.1, -.15, 1.75); arm(p, 1, .9, .0, 1.1); p['body'].rotation_euler.x = -.10; p['head'].rotation_euler = (.03, .14 + .03 * math.sin(t * 2), .0); blink_p(p, t, (.5, 1.5)); ck.scale = (max(.001, ease((t - 1.1) / .12) * (1 + .4 * math.exp(-max(0, t - 1.2) * 9))),) * 3; fput(fn, t, (lerp(-2.2, -1.02, ease((t - 1.5) / .8)), -.55, 0), pi * .5 - .2, (2.1,)); cam.put(lerp((.1, -4.2, 1.35), (-.05, -3.8, 1.3), ease(t / D)), (-.03, 0, 1.12), None, .005, t)
    return f
def s_please():
    """One, please."""
    street(); S = Stand(); p = poppy('wow'); [setattr(o, 'hide_render', True) for o in [p['helm'], *p['helm'].children]]; place(p, .12, .42, pi + .1); fn = fan(.62); fn['root'].location = (-.55, -.75, 0); co = empty(parent=fn['root']); cyl(.13, .03, (0, 0, 0), gold(), parent=co, rot=(pi / 2, 0, 0)); fill((-.2, -.3, .9), 90, -3.0, 1.6); cam = Cam(44)
    def f(t, D): k = ease((t - .1) / .2); fput(fn, t, (-.48, -.72, 0), .15, (.55, 1.0)); fn['arms'][0].rotation_euler = (-1.6 * k, .0, .2 * k); fn['arms'][1].rotation_euler = (-.3, 0, 0); co.location = (.40, -.28 - .05, .36 + .25 * k); co.scale = (max(.001, k),) * 3; p['body'].rotation_euler.x = -.20; p['head'].rotation_euler = (-.20, 0, .25); [arm(p, i, .9, .0, .9) for i in (0, 1)]; blink_p(p, t, (.35, .8)); cam.put(lerp((-.05, -3.9, 1.15), (-.1, -3.5, 1.1), ease(t / D)), (-.08, -.1, .98), None, .005, t)
    return f
def s_cta():
    """Cheers."""
    street(); S = Stand('SUBSCRIBE'); S.sb.data.materials.clear(); S.sb.data.materials.append(mat('phr', '#e8202c', .35, coat=.5, emit=.3)); S.sign.scale = (1.15, 1, 1.25); S.sign.location.z = 2.16; p = poppy('happy'); [setattr(o, 'hide_render', True) for o in [p['helm'], *p['helm'].children]]; place(p, .55, -.72, pi + .1); fn = fan(.62); a, b = cup(), cup(); [setattr(c, 'scale', (1.25,) * 3) for c in (a, b)]; ST = mat('strw', '#ff4a6a', .5); [tube([(0, 0, .02), (.01, 0, .13), (.035, 0, .17)], .005, ST, c) for c in (a, b)]; fill((0, -.5, 1.0), 110, -3.2, 2); G = glints(14); cam = Cam(36)
    def f(t, D): k = ease((t - 2.1) / .3) * (1 - ease((t - 3.3) / .3)); fput(fn, t * (1 if t > 1 else .5), (-.42, -.78, 0), -.1 + .2 * k, (.7, 1.9, 3.2)); arm(p, 1, .9 + .5 * k, .05 - .15 * k, 1.1 - .5 * k); arm(p, 0, .15, .1, .2); w = ease((t - 3.3) / .2); arm(p, 0, .15 + 2.5 * w, .1 - .3 * w + .2 * math.sin(t * 12) * w, .2); h = hnd(p, 1); a.location = h + Vector((.0, -.06, -.03)); fn['arms'][0].rotation_euler = (-1.1 - .5 * k, 0, .1); bpy.context.view_layer.update(); b.location = fn['arms'][0].matrix_world @ Vector((.10, -.22, -.14)) + Vector((0, 0, .0)); p['head'].rotation_euler = (.03, .05 * math.sin(t * 3), -.35 * (1 - ease((t - 3.2) / .25)) * ease((t - 1.2) / .3)); blink_p(p, t, (.5, 1.6, 2.9, 3.8)); burst(G, (.0, -.85, .85), t, 2.45, .35, .6); S.sign.rotation_euler.y = .05 * math.exp(-t * 1.5) * math.sin(t * 14); cam.put(lerp((.2, -5.2, 1.5), (.0, -4.6, 1.45), ease(t / D)), (0, 0, 1.22), None, .005, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
