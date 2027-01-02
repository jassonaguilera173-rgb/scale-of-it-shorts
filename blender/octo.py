"""Episode: An Octopus Runs the Ocean's Lost and Found.  Usage: python octo.py SHOT OUT_DIR [first] [last] [step] [--draft]
The counter front faces -Y; Otto floats behind it, customers stand in front. People face +Y at yaw 0 (pi = towards the camera)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from kit2 import surface
from penguin import paint, board
from bees import face_
from tooth import glints, burst, gold, place, hnd
FPS = 24
SHOTS = {'wide': 1.95, 'otto': 1.45, 'ticket': 1.65, 'busy': 2.2, 'one': 2.05, 'form': 2.35, 'ships': 3.7, 'two': 1.25, 'drop': 1.95, 'pile': 2.45, 'helmets': 1.7, 'guns': 1.9, 'clogs': 1.65, 'match': 1.1, 'three': 2.1, 'aisle': 1.9, 'deep': 2.3, 'speck': 2.85, 'door': 2.3, 'four': 2.25, 'bucket': 1.85, 'arms': 1.55, 'this': 1.1, 'cta': 3.55}
FAST = {'otto', 'drop', 'arms', 'guns', 'ticket', 'four', 'helmets'}
CO = '#ff6a3e'
# ---------- cast ----------
class Tent:
    """One springy arm: a tapered curve whose points are moved every frame."""
    def __init__(s, r=.085, m=None, n=9, suck=6):
        cu = bpy.data.curves.new('tent', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 6; cu.resolution_u = 6; cu.use_fill_caps = True; sp = cu.splines.new('NURBS'); sp.points.add(n - 1); sp.order_u = 4; sp.use_endpoint_u = True; s.sp, s.n, s.r = sp, n, r
        for i, p in enumerate(sp.points): p.radius = 1.15 * (1 - i / (n - 1)) ** .75 + .18
        s.o = bpy.data.objects.new('tent', cu); bpy.context.collection.objects.link(s.o); cu.materials.append(m or coral()); S = mat('suck', '#ffd0b8', .4, coat=.5); s.s = [ball(r * .36, (0, 0, -9), S, seg=10) for _ in range(suck)]
    def put(s, a, b, bow=(0, 0, 0), t=0, ph=0, w=.05, curl=0):
        a, b, bow = Vector(a), Vector(b), Vector(bow); P = []
        for i in range(s.n):
            u = i / (s.n - 1); q = a.lerp(b, u) + bow * (4 * u * (1 - u)) + Vector((math.sin(t * 3.1 + ph + u * 5), 0, math.cos(t * 2.7 + ph * 1.7 + u * 5))) * w * u * (1 - u * .4)
            if curl and u > .72: v = (u - .72) / .28; q += Vector((math.sin(v * 3.1) * curl, 0, (1 - math.cos(v * 3.1)) * abs(curl) * .5))
            P.append(q); s.sp.points[i].co = (*q, 1)
        for k, o in enumerate(s.s): u = .25 + .6 * k / max(1, len(s.s) - 1); j = u * (s.n - 1); i = int(j); q = P[i].lerp(P[min(s.n - 1, i + 1)], j - i); o.location = q + Vector((0, -s.r * (1.15 * (1 - u) ** .75 + .18) * .86, -.012)); o.scale = (1.25 - u * .8,) * 3
        return P[-1]
def coral(): return mat('coral', CO, .32, coat=.7, bump=.25, bump_scale=22, sss=.15, vary=.12)
class Otto:
    """The clerk. Head centre at about z 1.62, arms leave from z 1.18."""
    def __init__(s, x=0, y=.55, z=0):
        g = s.g = empty((x, y, z)); M = coral(); o = blob([((0, .06, 1.84), (.40, .38, .42)), ((0, .10, 2.06), (.34, .33, .32)), ((0, .0, 1.50), (.31, .28, .24)), ((0, 0, 1.28), (.27, .25, .20))], .03, 6, 'oto'); o.data.materials.append(M); o.parent = g; h = s.h = empty((0, -.02, 1.66), g); s.pu, s.ey = face_(h, .40, .04); G = mat('ofr', '#2a2a34', .3, coat=.6); [_torus(.155, .016, (q * .170, -.375, .07), G, h, (pi / 2, 0, q * .30)) for q in (1, -1)]; tube([(-.03, -.415, .09), (.03, -.415, .09)], .014, G, h)
        V = mat('vis', '#22b86a', .1, coat=1, emit=.15); V.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .8; b = _torus(.385, .030, (0, .06, .34), mat('visb', '#1a7a48', .5), h, (.12, 0, 0)); b.scale = (1, 1, 1.5); v = ball((.33, .24, .018), (0, -.36, .33), V, h, (.28, 0, 0), 32); B = mat('bow3', '#2a5ad8', .6); [ball((.10, .035, .065), (q * .09, -.27, 1.24), B, g, (0, q * .3, 0), 18) for q in (1, -1)]; ball(.035, (0, -.29, 1.24), B, g, seg=14)
        s.t = [Tent(m=M) for _ in range(8)]
    def base(s, i): q = 1 if i % 2 == 0 else -1; k = i // 2; return s.g.location + Vector((q * (.13 + .045 * k), -.10 + .09 * k, 1.20 - .02 * k))
    def rest(s, i, t): q = 1 if i % 2 == 0 else -1; k = i // 2; b = s.base(i); s.t[i].put(b, s.g.location + Vector((q * (.55 + .22 * k), -.30 + .14 * k, .98 + .13 * k)), (q * .12, 0, .16 + .05 * k), t, i * 1.3, .07, q * .12)
    def reach(s, i, to, t=0, bow=(0, 0, .12), w=.03, curl=0): return s.t[i].put(s.base(i), to, bow, t, i * 1.3, w, curl)
    def look(s, t, x=0, z=0, blinks=(), tilt=0): s.h.rotation_euler = (-z * .5, tilt, x * .6); [setattr(p, 'location', (x * .035, 0, z * .03)) for p in s.pu]; k = max([max(0, 1 - abs(t - b) / .09) for b in blinks] + [0]); [setattr(e, 'scale', (1, 1, max(.08, 1 - k))) for e in s.ey]; s.g.location.z = .025 * math.sin(t * 2.3)
def bubble(p, r=.315): gl = mat('hglass', '#dff4ff', .02, coat=1); gl.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .10; h = p['head']; nosh(ball((r, r * .96, r * .95), (0, .0, .185), gl, h, seg=40)); nosh(_torus(r * .98, .008, (0, 0, .185), mat('hrim', '#ffffff', .2, coat=1, emit=.5), h, (pi / 2, 0, 0))); _torus(.165, .030, (0, 0, .530), mat('sor', '#ffb01e', .5), p['body']).scale = (1.05, .85, 1); cyl(.085, .30, (.07, -.17, .28), mat('tnk', '#ffd02a', .3, coat=.8), parent=p['body']); return p
def sailor():
    """Three hundred years late. See-through, no feet."""
    p = person(skin='#cfe8f4', hair='#9ab8c8', shirt='#b8dcec', pants='#a8cfe2', shoes='#a8cfe2', style='messy', face='sad', scale=.98, head=1.3); lids(p); stand(p); K = mat('hatg', '#7fa8c0', .6); h = p['head']; ball((.19, .19, .10), (0, -.01, .30), K, h); [ball((.10, .17, .035), (q * .17, .0, .33), K, h, (0, -q * .9, 0), 20) for q in (1, -1)]; ball((.20, .05, .05), (0, .15, .31), K, h); [box((.335, .215, .035), (0, 0, .08 + .10 * i), mat('strp', '#6f9ab8', .7), parent=p['body'], bevel=.015) for i in range(4)]
    for l in p['legs']: [setattr(o, 'hide_render', True) for o in l.children_recursive]
    o = blob([((.03 * math.sin(i), -.02 * i, -.02 - .10 * i), (.165 - .020 * i, .115 - .012 * i, .09)) for i in range(7)], .02, 5, 'gtl'); o.data.materials.append(mat('gtm', '#b8dcec', .7)); o.parent = p['body']
    for m in {s.material for o in p['root'].children_recursive for s in getattr(o, 'material_slots', ())}: b = m.node_tree.nodes.get('Principled BSDF'); m.name.split('.')[0][:4] not in ('eyew', 'pupi', 'spar') and b and (setattr(b.inputs['Alpha'], 'default_value', .62), setattr(b.inputs['Emission Strength'], 'default_value', .25), setattr(b.inputs['Emission Color'], 'default_value', rgb('#a8e0ff')))
    return p
def captain(): p = person(skin='#e8b48e', hair='#8a8a8a', shirt='#22345a', pants='#f0f0ea', shoes='#1a1a1e', style='short', face='sad', scale=.98, head=1.3, collar='#ffffff'); lids(p); stand(p); h = p['head']; W = mat('cpw', '#ffffff', .6); ball((.215, .205, .07), (0, -.02, .335), W, h); cyl(.182, .07, (0, -.01, .275), mat('cpn', '#22345a', .6), parent=h); ball((.12, .10, .014), (0, .18, .245), mat('cpv', '#101018', .15, coat=1), h, (-.25, 0, 0)); ball((.035, .015, .035), (0, .175, .30), gold(), h, seg=14); [ball(.013, (q * .05, .118, z), gold(), p['body'], seg=10) for q in (1, -1) for z in (.16, .26, .36)]; bubble(p, .33); return p
def scientist(): p = person(skin='#8a5636', hair='#15100c', shirt='#f4f6f8', pants='#4a5a7a', shoes='#2a2a30', style='bun', face='happy', scale=.96, head=1.3, glasses=True); lids(p); stand(p); bubble(p, .33); W = mat('lab', '#ffffff', .8, sheen=.3); o = lathe([(.17, .05), (.19, -.1), (.235, -.42), (.225, -.42), (.16, .05)], W, parent=p['body'], seg=40); o.scale = (1, .78, 1); [ball(.010, (0, .125, z), mat('btnb', '#4a8ad8', .5), p['body'], seg=8) for z in (.12, .22, .32)]; return p
def kid(face='sad'): p = person(skin='#f0c8a4', hair='#e8b84a', shirt='#ffd23a', pants='#3a8ad8', shoes='#ff5a4a', style='messy', face=face, scale=.60, head=1.5); lids(p); stand(p); bubble(p, .33); return p
def bucket(s=1.0, par=None): g = empty(parent=par); g.scale = (s,) * 3; R = mat('bkr', '#ff2a2a', .3, coat=.7); lathe([(0, 0), (.095, 0), (.135, .20), (.145, .20), (.145, .215), (.128, .215), (.09, .012), (0, .012)], R, parent=g, seg=40); tube([(-.135, 0, .20), (-.10, 0, .32), (0, 0, .36), (.10, 0, .32), (.135, 0, .20)], .009, mat('bkh2', '#ffffff', .4), g); [ball((.022, .008, .022), (.045 * math.cos(a), -.118, .11 + .045 * math.sin(a)), mat('bks2', '#ffdc2a', .5), g, seg=10) for a in [i * 2 * pi / 5 + pi / 2 for i in range(5)]]; return g
# ---------- the shop ----------
def sea(dark=0): sky(*(('#0f78b8', '#2aa0cc', '#4fc4dc') if not dark else ('#04122a', '#06203e', '#0a2c50')), .95 if not dark else .5); sun((.45, .15, 0), 2.6 if not dark else .15, '#e4fbff', .1)
def proto():
    """One-mesh lost things, copied onto shelves."""
    P = []; a = lambda o: P.append(o); C = lambda n, c, **k: mat(n, c, **{**dict(rough=.45, coat=.4), **k}); join = lambda os_, n: P.append(joined(os_, n))
    a(lathe([(0, 0), (.055, 0), (.06, .13), (.02, .19), (.022, .25), (0, .25)], C('p1', '#3ab87a'), seg=18)); a(lathe([(0, 0), (.06, 0), (.10, .10), (.05, .20), (.07, .24), (0, .24)], C('p2', '#e88a3a'), seg=18)); a(blob([((0, 0, .12), (.05, .05, .12)), ((.05, 0, .035), (.10, .05, .035))], .015, 3, 'boot')); P[-1].data.materials.append(C('p3', '#8a5a34')); a(ball(.10, (0, 0, .10), C('p4', '#ff4a6a'), seg=20)); a(box((.12, .05, .22), (0, 0, .11), C('p5', '#4a6ae0'))); a(box((.22, .15, .13), (0, 0, .065), C('p6', '#a8703a'), bevel=.02)); a(_torus(.075, .022, (0, 0, .097), C('p7', '#ffc83a', metal=.6), None, (pi / 2, 0, 0))); a(blob([((0, 0, .08), (.07, .05, .08)), ((0, 0, .19), (.06, .05, .055)), ((.045, 0, .24), (.02, .02, .02)), ((-.045, 0, .24), (.02, .02, .02))], .012, 3, 'ted')); P[-1].data.materials.append(C('p8', '#c89060')); a(lathe([(0, 0), (.07, 0), (.08, .09), (.07, .09), (.06, .01), (0, .01)], C('p9', '#7adcf0'), seg=18)); a(ball((.12, .05, .07), (0, 0, .07), C('p10', '#b86aff'), seg=18))
    for o in P: o.location.z -= 50
    return P
def shelf(P, x, y, w=1.9, rows=4, seed=0, rot=0, h=.52, z0=.2, dens=1.0):
    g = empty((x, y, 0)); g.rotation_euler.z = rot; W = mat('shw2', '#3f7a8a', .6, bump=.3, bump_scale=6); R = random.Random(seed); [box((.06, .42, rows * h + z0), (q * w / 2, 0, (rows * h + z0) / 2), W, parent=g) for q in (1, -1)]; [box((w, .42, .045), (0, 0, z0 + h * i), W, parent=g) for i in range(rows + 1)]
    for i in range(rows):
        xx = -w / 2 + .16
        while xx < w / 2 - .12:
            if R.random() < dens: o = R.choice(P).copy(); bpy.context.collection.objects.link(o); o.parent = g; zz = P[0].location.z; k = R.uniform(.9, 1.35); base = o.location.z + 50; o.location = (xx, R.uniform(-.10, .04), z0 + h * i + .025 + base * k); o.scale = tuple(v * k for v in o.scale); o.rotation_euler.z += R.uniform(-.5, .5)
            xx += R.uniform(.20, .30)
    return g
def bubs(n=26, seed=5): m = mat('bb3', '#e8fbff', .05, coat=1, emit=.5); R = random.Random(seed); return [(nosh(ball(R.uniform(.012, .04), (0, 0, -9), m, seg=10)), R.choice((-1, 1)) * R.uniform(.5, 1.9), R.uniform(-.8, 2.2), R.uniform(0, 4), R.uniform(.4, .9)) for _ in range(n)]
def rise(B, t): [setattr(o, 'location', (x + .05 * math.sin(t * 3 + z * 4), y, (z + v * t) % 4)) for o, x, y, z, v in B]
def shop(num=None, back=True):
    """Coral-framed counter with shelves that go on for ever."""
    sea(); box((60, 80, .1), (0, 30, -.05), checker('sfl', '#e8dcc0', '#c8d8cc', 1.2)); P = proto(); W = mat('cnt', '#ffb26a', .5, bump=.25, bump_scale=6, coat=.3); box((3.0, .50, .92), (0, -.05, .46), W, bevel=.03); box((3.16, .64, .07), (0, -.05, .955), mat('cnt2', '#fff2dc', .3, coat=.6), bevel=.02); [ball((.10, .03, .10), (x, -.31, .50), mat('shl%d' % (i % 3), ('#ff8aa8', '#ffe08a', '#8ae0e8')[i % 3], .4, coat=.5), seg=18) for i, x in enumerate(np.linspace(-1.3, 1.3, 7))]
    if back: [shelf(P, x, y, 1.9, 5, s, 0, .50, .15, 1 if y < 4 else .8) for s, (x, y) in enumerate(((-1.55, 2.3), (1.55, 2.3), (-2.6, 4.4), (2.6, 4.4), (-1.75, 6.8), (1.75, 6.8)))]; M = mat('farsh', '#3f8aa0', .8); [box((1.9, .4, 2.7 + .3 * (i % 3)), (q * (1.9 + .7 * (i % 2)), 9 + 2.2 * i, 1.35), M) for i in range(9) for q in (1, -1)]
    bl = empty((.98, -.14, .99)); lathe([(.085, 0), (.08, .05), (.04, .085), (0, .09)], gold(), parent=bl, seg=28); ball(.014, (0, 0, .10), gold(), bl, seg=10); cyl(.095, .012, (0, 0, .0), mat('blb', '#2a2a34', .4), parent=bl); pt((0, -.6, 2.9), 90, '#fff0d8', .6); area((-1.8, -3.6, 3.0), (0, 0, 1.3), 2.0, 150, '#fff4e4'); area((2.2, -2.0, 3.2), (0, .5, 1.3), 1.4, 60, '#c8f4ff')
    if num is not None: board([('NOW', .55), (str(num), 1.5)], (.34, .40), (-1.02, -.10, 1.25), '#1c2634', .15, .16, '#ff5a4a', '#ffb01e')
    return P
# ---------- shots ----------
def s_wide():
    """Please take a number."""
    shop(1); o = Otto(); B = bubs(40); sg = board([('LOST & FOUND', 1.0)], (1.9, .40), (0, -.37, .50), '#1f6a8a', 0, .24, '#fff2c8', '#ffb01e'); F = [ball((.16, .05, .10), (0, 0, -9), mat('fsh%d' % i, c, .3, coat=.8), seg=16) for i, c in enumerate(('#ffd03a', '#ff6ac8', '#7ae05a'))]; [ball((.05, .03, .09), (-.17, 0, 0), q.data.materials[0], q, seg=10) for q in F]; cam = Cam(34)
    def f(t, D): rise(B, t); o.look(t, .3 * math.sin(t * 2), .0, (.9,)); [o.rest(i, t) for i in range(4, 8)]; o.reach(0, (.62, -.12, 1.55 + .25 * abs(math.sin(t * 5))), t, (.2, 0, .2), curl=.1); o.reach(1, (-.58, -.2, 1.08), t, (-.1, 0, .25)); o.rest(2, t); o.rest(3, t); [setattr(q, 'location', (-1.9 + (1.1 * t + 1.2 * i) % 3.8, -.9 - .2 * i, 2.1 + .25 * i + .06 * math.sin(t * 4 + i))) for i, q in enumerate(F)]; cam.put(lerp((-.4, -6.4, 1.7), (.0, -4.9, 1.5), ease(t / D)), (0, 0, 1.28), None, .008, t)
    return f
def s_otto():
    """Eight arms, eight jobs."""
    shop(1); o = Otto(); B = bubs(); ph = empty(); K = mat('phn', '#e8323c', .25, coat=.8); tube([(-.02, 0, -.13), (.05, 0, -.07), (.05, 0, .07), (-.02, 0, .13)], .028, K, ph); [ball((.05, .045, .035), (-.03, 0, q * .13), K, ph, seg=16) for q in (1, -1)]; st = empty(); cyl(.045, .05, (0, 0, .025), mat('stp2', '#2a2a34', .4), parent=st); cyl(.018, .10, (0, 0, .09), mat('stw3', '#b8783a', .5), .030, st); pp = box((.30, .22, .012), (-.42, -.16, .997), mat('ppr', '#ffffff', .8)); mg = empty(); cyl(.05, .11, (0, 0, .055), mat('mug', '#4ab8ff', .3, coat=.6), parent=mg); _torus(.032, .010, (.055, 0, .055), mat('mug', '#4ab8ff', .3, coat=.6), mg, (pi / 2, 0, 0)); tg = [box((.13, .10, .02), (0, 0, 0), mat('bkk%d' % i, c, .6), bevel=.006) for i, c in enumerate(('#ff8a3a', '#7ad05a', '#b86aff'))]; cam = Cam(40)
    def f(t, D):
        rise(B, t); o.look(t, .4 * math.sin(t * 6), -.15, (.5,)); s = abs(math.sin(t * 11)); p = o.reach(1, (-.42, -.18, 1.06 + .22 * s), t, (-.15, -.05, .25)); st.location = p + Vector((0, 0, -.07)); p = o.reach(0, (.47, .18, 1.72), t, (.25, 0, -.05)); ph.location = p + Vector((-.04, -.06, .02)); ph.rotation_euler.y = .08 * math.sin(t * 20); p = o.reach(2, (.62, -.22, 1.20 + .08 * math.sin(t * 4)), t, (.1, 0, .1)); mg.location = p + Vector((0, -.06, -.05))
        for j, i in enumerate((3, 5, 4)): a = t * 5 + j * 2.1; q = (-.72 + .0, .0) if i == 3 else (-.9, .1) if i == 5 else (.95, .1); p = o.reach(i, (q[0] + .15 * math.cos(a), q[1], 1.62 + .28 * math.sin(a)), t, (.1 * (1 if q[0] > 0 else -1), 0, .1)); tg[j].location = p + Vector((0, -.07, .04)); tg[j].rotation_euler = (1.2, .4 * math.sin(a), 0)
        o.rest(6, t); o.rest(7, t); cam.put(lerp((.15, -3.9, 1.6), (.0, -3.4, 1.55), ease(t / D)), (0, 0, 1.44), None, .008, t)
    return f
def s_ticket():
    """Yours is number three million and something."""
    shop(1); o = Otto(.9, .6); B = bubs(); R = mat('dsp', '#e8323c', .3, coat=.8); d = empty((-.10, -.10, .99)); cyl(.03, .40, (0, 0, .2), mat('blb', '#2a2a34', .4), parent=d); ball((.20, .09, .22), (0, 0, .50), R, d); box((.14, .04, .05), (-.02, -.085, .38), mat('blb', '#2a2a34', .4), parent=d); text('TAKE ONE', .055, (0, -.098, .52), mat('wht', '#ffffff', .5, emit=.3), (pi / 2, 0, 0), d, .003); tk = empty(); box((.52, .010, .22), (0, 0, 0), mat('tkt', '#fff6d8', .8), parent=tk); [cyl(.02, .02, (q * .26, 0, 0), mat('tkt2', '#e8dcb0', .8), parent=tk, rot=(pi / 2, 0, 0)) for q in (1, -1)]; text('3,048,117', .085, (0, -.010, -.02), mat('npk', '#2a2622', .8), (pi / 2, 0, 0), tk, .002); text('YOUR NUMBER', .035, (0, -.010, .070), mat('tkr', '#e8323c', .6), (pi / 2, 0, 0), tk, .001); cam = Cam(44)
    def f(t, D): rise(B, t); k = ease((t - .35) / .35); z = ease((t - .75) / .3); tk.location = lerp((-.12, -.24, 1.36), lerp((-.12, -.36, 1.12), (.0, -.75, 1.30), z), k); tk.rotation_euler = (-.10 * k, .06 * math.sin(t * 5), 0); tk.scale = (lerp(.5, 1.45, z),) * 3; p = o.reach(1, Vector(tk.location) + Vector((.26 * tk.scale.x, .03, .0)), t, (-.1, 0, .22)); [o.rest(i, t) for i in range(8) if i != 1]; o.look(t, -.6, -.3, (.3, 1.2)); cam.put(lerp((.05, -3.1, 1.5), (.0, -2.6, 1.42), ease(t / D)), (.05, 0, 1.36), None, .006, t)
    return f
def s_busy():
    """The waiting room."""
    shop(None, True); W = mat('bnc', '#e88a4a', .5); box((2.5, .45, .07), (0, -1.5, .45), W, bevel=.02); box((2.5, .06, .45), (0, -1.29, .78), W, bevel=.02); [box((.07, .4, .44), (x, -1.5, .22), W) for x in (-1.15, 1.15)]; V = person(skin='#f0c8a8', hair='#d8782a', shirt='#8a5a3a', pants='#5a4a3a', shoes='#3a2a1e', style='long', face='sad', scale=.86, head=1.35); beard(V['head'], '#d8782a', 1.2); h = V['head']; ball((.20, .20, .15), (0, -.01, .26), mat('vkh', '#a8b0bc', .3, .8), h); [tube([(q * .17, 0, .28), (q * .29, 0, .32), (q * .33, 0, .46)], .035, mat('hrn2', '#fff0d0', .5), h, [1.2, .9, .2]) for q in (1, -1)]; P = person(skin='#d8a47a', hair='#1a1210', shirt='#c8283a', pants='#22242c', shoes='#2a1c14', style='long', face='happy', scale=.90, head=1.32, stache='#1a1210'); K = mat('pht', '#1c1f2c', .6); h = P['head']; ball((.19, .19, .11), (0, -.01, .30), K, h); [ball((.15, .17, .03), (q * .14, .0, .32), K, h, (0, -q * .7, 0), 20) for q in (1, -1)]; ball((.045, .012, .05), (-.06, .182, .155), K, h, seg=16); A = person(skin='#a8703f', hair='#14100c', shirt='#f4f4f0', pants='#f4f4f0', shoes='#d8dce4', style='short', face='wow', scale=.88, head=1.35); bubble(A, .32); ppl = (V, P, A); [(lids(p), stand(p), place(p, x, -1.55, pi, .50 - .86 * p['root'].scale.x + .09), sit(p, .12)) for p, x in zip(ppl, (-.80, .02, .82))]; cob = [(nosh(ball((.004, .004, .2), (0, 0, 0), mat('cbw', '#ffffff', .8, emit=.4), seg=6))) for _ in range(0)]; B = bubs(); ck = empty((0, -.33, .52)); sh_ = [ball((.05, .03, .05), (0, 0, -9), mat('brn2', '#d8d0c0', .7), seg=10) for _ in range(8)]; cam = Cam(40); tk = [box((.16, .008, .08), (0, 0, 0), mat('tkt', '#fff6d8', .8)) for _ in ppl]
    def f(t, D):
        rise(B, t); V['head'].rotation_euler = (-.32 - .06 * math.sin(t * 2.2), .10, 0); [setattr(l, 'hide_render', False) for l in V['lids']]; [(setattr(l, 'scale', (1.05, 1.65, 1.02)), setattr(l.location, 'z', .155)) for l in V['lids']]; P['head'].rotation_euler = (0, 0, .5 * math.sin(t * 2.4)); A['head'].rotation_euler = (.0, .08 * math.sin(t * 3), .35 * math.sin(t * 1.7 + 1)); blink_p(P, t, (.6, 1.6)); blink_p(A, t, (.9, 1.9)); A['knees'][0].rotation_euler.x = -1.5 + .35 * abs(math.sin(t * 7))
        for i, (p, k) in enumerate(zip(ppl, tk)): arm(p, 1, .75, -.05, 1.0); arm(p, 0, .55, .05, .6); k.location = hnd(p, 1) + Vector((.02, -.05, .05)); k.rotation_euler = (.1, .1, .1)
        cam.put(lerp((.25, -6.4, 1.4), (-.05, -5.9, 1.3), ease(t / D)), (0, -1.4, 1.05), None, .006, t)
    return f
def duo(p, x=-.55, y=-.85, yaw=.55): place(p, x, y, yaw)
def s_one():
    """I lost my ship."""
    shop(1); o = Otto(.18); g = sailor(); B = bubs(); cam = Cam(38)
    def f(t, D): rise(B, t); place(g, -.66, -.62, pi + .75 - .35 * (1 - ease(t / .5)), .30 + .05 * math.sin(t * 2.6)); [arm(g, i, .75 + .2 * math.sin(t * 3 + i), -.12, .9) for i in (0, 1)]; g['head'].rotation_euler = (-.15, 0, .2 * math.sin(t * 2)); blink_p(g, t, (.7, 1.6)); o.look(t, -.7, -.1, (.5, 1.5)); k = ease((t - .25) / .15) * (1 - ease((t - .5) / .2)); o.reach(0, lerp((.72, -.2, 1.25), (.98, -.16, 1.13), k), t, (.1, 0, .25)); [o.rest(i, t) for i in range(1, 8)]; cam.put(lerp((.15, -4.6, 1.55), (-.05, -4.0, 1.5), ease(t / D)), (-.08, 0, 1.40), None, .006, t)
    return f
def s_form():
    """Wooden. Wet."""
    shop(1); o = Otto(.55, .75); B = bubs(); c = empty((-.12, -.42, 1.33)); c.rotation_euler = (-.12, 0, -.04); box((.86, .03, 1.02), (0, .02, 0), mat('clb', '#b8783a', .6, bump=.3, bump_scale=8), parent=c, bevel=.02); box((.76, .012, .90), (0, -.002, -.03), mat('ppr', '#ffffff', .8), parent=c); box((.26, .05, .07), (0, -.01, .48), gold(), parent=c, bevel=.015); I = mat('npk', '#2a2622', .8); text('LOST ITEM', .095, (0, -.012, .33), mat('tkr', '#e8323c', .6), (pi / 2, 0, 0), c, .002); text('1 SHIP', .085, (0, -.012, .20), I, (pi / 2, 0, 0), c, .002); CK = []
    for i, (s, z) in enumerate((('WOODEN', .02), ('WET', -.17))): text(s, .085, (-.14, -.012, z), I, (pi / 2, 0, 0), c, .002, 'LEFT'); b = box((.10, .010, .10), (-.25, -.006, z), mat('bxb', '#2a2622', .8), parent=c); box((.082, .012, .082), (-.25, -.009, z), mat('ppr', '#ffffff', .8), parent=c); CK.append(tube([(-.29, -.022, z), (-.255, -.022, z - .035), (-.19, -.022, z + .07)], .012, mat('chk', '#1fa84a', .5, emit=.3), c))
    pn = empty(); cyl(.014, .26, (0, 0, .15), mat('pnc', '#ffc81e', .4), parent=pn); cyl(.002, .035, (0, 0, .0), mat('npk', '#2a2622', .8), .014, pn); cam = Cam(44)
    def f(t, D):
        rise(B, t); z = .02 if t < 1.55 else -.17; w = (t - 1.0) if t < 1.55 else (t - 1.75); q = max(0, min(1, w / .18)); M = c.matrix_world if not bpy.context.view_layer.update() else None; x, dz = (lerp(-.29, -.255, q * 2), lerp(0, -.035, q * 2)) if q < .5 else (lerp(-.255, -.19, q * 2 - 1), lerp(-.035, .07, q * 2 - 1)); p = M @ Vector((x, -.05 - .03 * (q in (0, 1)), z + dz)); pn.location = p; pn.rotation_euler = (.5, .6, 0); [setattr(k, 'scale', (1, 1, 1) if t > a else (.001,) * 3) for k, a in zip(CK, (1.12, 1.87))]
        o.reach(1, p + Vector((.10, -.05, .16)), t, (-.05, -.10, .12)); [o.rest(i, t) for i in (0, 2, 3, 4, 5, 6, 7)]; o.look(t, -.6, -.5, (.5, 1.6)); cam.put(lerp((.1, -2.9, 1.5), (.0, -2.45, 1.40), ease(t / D)), (.04, 0, 1.38), None, .005, t)
    return f
def one(g):
    """Bake a small rig into a single mesh, so that hundreds of copies stay cheap."""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); V, F, MI, MS = [], [], [], []; inv = g.matrix_world.inverted()
    for o in g.children_recursive:
        if o.type not in ('MESH', 'CURVE', 'FONT'): continue
        e = o.evaluated_get(dg); me = e.to_mesh(); M = inv @ o.matrix_world; b = len(V); V += [tuple(M @ v.co) for v in me.vertices]; idx = [MS.index(x.material) if x.material in MS else (MS.append(x.material), len(MS) - 1)[1] for x in o.material_slots]
        for f in me.polygons: F.append([b + i for i in f.vertices]); MI.append((idx[min(f.material_index, len(idx) - 1)], f.use_smooth))
        e.to_mesh_clear()
    me = bpy.data.meshes.new('one'); me.from_pydata(V, [], F); [me.materials.append(m) for m in MS]; [(setattr(p, 'material_index', i), setattr(p, 'use_smooth', sm)) for p, (i, sm) in zip(me.polygons, MI)]; n = bpy.data.objects.new('one', me); bpy.context.collection.objects.link(n); [bpy.data.objects.remove(o) for o in list(g.children_recursive) + [g]]; return n
def ship(col='#8a5a34', s=1.0, par=None):
    """Little wooden wreck, bow at +x."""
    g = empty(parent=par); g.scale = (s,) * 3; W = mat('shp' + col, col, .8, bump=.5, bump_scale=14, vary=.2); S = mat('sal', '#e8e0cc', .9); h = blob([((-.16, 0, .10), (.12, .085, .09)), ((0, 0, .085), (.16, .09, .085)), ((.16, 0, .11), (.12, .06, .085)), ((-.22, 0, .20), (.06, .07, .06))], .02, 3, 'hul'); h.data.materials.append(W); h.parent = g; [cyl(.008, l, (x, 0, .14 + l / 2), W, .005, g, (0, a, 0)) for x, l, a in ((-.10, .36, -.05), (.08, .42, .06))]; [ball((.085, .016, w), (x + .01, 0, z), S, g, seg=16) for x, z, w in ((-.10, .36, .09), (.09, .42, .12))]; tube([(.22, 0, .17), (.36, 0, .25)], .007, W, g); return g
def copyrig(g):
    n = g.copy(); bpy.context.collection.objects.link(n)
    for c in g.children: q = copyrig(c); q.parent = n
    return n
def s_ships():
    """The ship aisle."""
    sea(); box((60, 160, .1), (0, 60, -.05), checker('sfl', '#e8dcc0', '#c8d8cc', 1.2)); T = [one(ship(c)) for c in ('#8a5a34', '#6a4a3a', '#a8703a', '#5a5a5a')]; [setattr(q, 'location', (0, 0, -60)) for q in T]; W = mat('shw2', '#3f7a8a', .6, bump=.3, bump_scale=6); R = random.Random(4)
    for q in (1, -1):
        for j in range(15):
            y = 1.0 + 1.55 * j; [box((.9, 1.5, .05), (q * 1.45, y, z), W) for z in (.35, 1.15, 1.95, 2.75, 3.55, 4.35)]; box((.9, .05, 4.4), (q * 1.45, y + .76, 2.2), W)
            for z in (.35, 1.15, 1.95, 2.75, 3.55): [(setattr(n, 'location', (q * 1.30, y + v, z + .03)), setattr(n, 'rotation_euler', (0, 0, pi / 2 * 0 + R.uniform(-.2, .2) + (pi - .55 if q > 0 else .55))), setattr(n, 'scale', (1.5,) * 3)) for v in (0,) for n in [copyrig(R.choice(T))]]
    o = Otto(-.18, 0); o.g.scale = (.72,) * 3; B = bubs(40); g = sailor(); pt((0, 1, 3.6), 120, '#fff0d8', .8); pt((0, 9, 3.6), 240, '#fff0d8', .8); pt((0, 19, 3.6), 300, '#d8f4ff', .8); area((-1, -3.6, 3.0), (0, 0, 1.3), 2.0, 110, '#fff4e4'); cam = Cam(30)
    def f(t, D):
        rise(B, t); u = ease((t - .9) / 2.4); o.g.location = (-.55, 1.0, .25); place(g, .45, .75, pi + .35 if t < 1.2 else lerp(pi + .35, 2 * pi, ease((t - 1.2) / .3)), .16 + .05 * math.sin(t * 2.6)); [arm(g, i, .6 + 1.2 * ease((t - 1.5) / .2), .1, 1.0) for i in (0, 1)]; blink_p(g, t, (.5,)); z0 = o.g.location.z; o.look(t, .6, 0, (.4, 2.0)); o.g.location.z += .25
        for i in range(8): q = 1 if i % 2 == 0 else -1; k = i // 2; b = o.g.location + Vector((q * .10, -.06, .86)); o.t[i].put(b, o.g.location + Vector((q * (.30 + .10 * k), -.1, .48 + .08 * k)), (q * .1, 0, .05), t, i, .05, q * .08) if i != 1 else o.t[i].put(b, o.g.location + Vector((-.55, -.1, 1.35)), (-.15, 0, .0), t, i, .05)
        cam.put(lerp((.15, -2.9, 1.4), (.0, -3.6, 2.7), u), lerp((0, 1, 1.35), (0, 9, 2.35), u), None, .008, t)
    return f
def container(col, s=1.0, par=None): g = empty(parent=par); g.scale = (s,) * 3; M = mat('ctn' + col, col, .5, bump=.1, coat=.2); box((1.2, .5, .52), (0, 0, 0), M, parent=g, bevel=.01); [box((.035, .53, .46), (-.52 + .13 * i, 0, 0), M, parent=g) for i in range(9)]; [box((.05, .05, .48), (x, -.26, 0), mat('ctd', '#3a3a44', .5), parent=g) for x in (-.58, .58)]; return g
CC = ('#e8483a', '#2f8fd8', '#ffb52a', '#3ab86a', '#b85ad8', '#f0f0ea')
def s_two():
    """Small problem."""
    shop(2); o = Otto(.18); p = captain(); B = bubs(); c = container('#e8483a', .26); cam = Cam(38)
    def f(t, D): rise(B, t); place(p, -.66, -.66, pi + .70); [arm(p, i, 1.1 + .05 * math.sin(t * 9), -.15, .7) for i in (0, 1)]; c.location = (hnd(p, 0) + hnd(p, 1)) / 2 + Vector((.02, -.04, .05)); c.rotation_euler.z = .5; p['head'].rotation_euler = (-.12, 0, .1 * math.sin(t * 3)); blink_p(p, t, (.5,)); o.look(t, -.7, -.15, (.8,)); [o.rest(i, t) for i in range(8)]; cam.put(lerp((.15, -4.4, 1.55), (.0, -4.0, 1.5), ease(t / D)), (-.08, 0, 1.38), None, .006, t)
    return f
def seabed(dark=0): sea(dark); surface(lambda x, y: .25 * noise.noise(Vector((x * .3, y * .3, 1))), np.linspace(-20, 20, 100), np.linspace(-6, 40, 110), mat('snd2', '#d8cc9a' if not dark else '#6a7a80', .95, bump=.6, bump_scale=6), 'snd2'); box((300, 200, .1), (0, 130, -.3), mat('snf2', '#6ab8c8' if not dark else '#0e2c48', .95))
def s_drop():
    """Oops. Oops. Oops."""
    seabed(); T0 = [one(container(c)) for c in CC]; C = [copyrig(T0[i % 6]) for i in range(16)]; [setattr(q, 'location', (0, 0, -30)) for q in T0]; [setattr(q, 'scale', (.95,) * 3) for q in C]; R = random.Random(3); V = [(R.uniform(-1.9, 1.9), R.uniform(.5, 5), R.uniform(0, 1.5), R.uniform(-1, 1), R.uniform(-1, 1)) for _ in C]; hl = blob([((x, 9, 8.0), (1.6, 1.4, .9)) for x in np.arange(-7, 7.1, 1.2)], .15, 3, 'hll'); hl.data.materials.append(mat('hlm', '#a8323a', .6)); B = [(nosh(ball(R.uniform(.03, .08), (0, 0, -9), mat('bb3', '#e8fbff', .05, coat=1, emit=.5), seg=10)), i % 16, R.uniform(-.5, .5), R.uniform(0, 1)) for i in range(70)]; area((0, -5, 6), (0, 2, 2), 3, 260, '#f0fbff'); cam = Cam(30)
    def f(t, D):
        for c, (x, y, d, a, b) in zip(C, V): z = 7.5 - 2.9 * (t + 1.3 - d); c.location = (x + .2 * a * t, y, max(.35 + .1 * abs(a), z)); k = 1 if z > .4 else 0; c.rotation_euler = (a * 1.1 * t + b, b * .9 * t + a * .5, a * 2) if k else (.25 * a, .3 * b, a * 2)
        for o, i, dx, ph in B: q = (ph + 1.2 * t) % 1; p = C[i].location; o.location = (p.x + dx, p.y - .2, p.z + .3 + 1.8 * q) if p.z > .6 else (0, 0, -9)
        cam.put(lerp((.2, -5.2, 1.9), (-.1, -5.6, 2.2), t / D), (0, 1, 2.75), None, .02, t)
    return f
def s_pile():
    """Over twenty thousand of them."""
    seabed(); R = random.Random(6); g = {c: one(container(c, .9)) for c in CC}; [setattr(q, 'scale', (.9,) * 3) for q in g.values()]; [setattr(q, 'location', (0, 0, -40)) for q in g.values()]; n = 0
    for k in range(9):
        for j in range(7):
            for z in range(max(1, 4 - abs(j - 3) + k // 2 - (k == 0) * 2)): q = copyrig(g[R.choice(CC)]); q.location = ((j - 3) * 1.15 + R.uniform(-.06, .06), 2.6 + k * 1.5 + R.uniform(-.1, .1), .22 + .49 * z); q.rotation_euler = (0, 0, R.uniform(-.10, .10)); n += 1
    F = container('#ffb52a', .9); p = captain(); place(p, -.45, .2, pi, .02); o = Otto(.55, .75); o.g.scale = (.8,) * 3; B = bubs(); area((-1, -5, 5), (0, 2, 1.5), 3, 260, '#fff6ec'); cam = Cam(34)
    def f(t, D):
        rise(B, t); place(p, -.50, .1, pi + .45, 0); arm(p, 0, .5, -.1, 1.3); arm(p, 1, 2.2, -.35, 1.3); p['head'].rotation_euler = (-.1, 0, .15 * math.sin(t * 3)); blink_p(p, t, (.6, 1.5)); F.location = (1.2, 2.0, max(.24, 4.5 - 4.5 * max(0, t - .7))); F.rotation_euler = (0, .1, .3); o.look(t, -.4 + .8 * ease((t - 1.3) / .2), .1, (.9, 1.9)); o.g.location.z += .0
        for i in range(8): q = 1 if i % 2 == 0 else -1; k = i // 2; b = o.g.location + Vector((q * .12, -.08, .96)); o.t[i].put(b, o.g.location + Vector((q * (.34 + .14 * k), -.2, .18 + .10 * k)), (q * .14, 0, .05), t, i, .06, q * .1)
        cam.put(lerp((.2, -4.2, 1.5), (.0, -5.4, 2.1), ease(t / D)), lerp((0, 1, 1.15), (0, 1, 1.65), ease(t / D)), None, .006 + .03 * (1.63 < t < 1.9), t)
    return f
def aisle(no, item, n=24, seed=1):
    """One stuffed shelf, straight on, with an aisle sign."""
    sea(); box((60, 80, .1), (0, 30, -.05), checker('sfl', '#e8dcc0', '#c8d8cc', 1.2)); W = mat('shw2', '#3f7a8a', .6, bump=.3, bump_scale=6); [box((3.2, .55, .05), (0, .8, .30 + .56 * i), W) for i in range(5)]; box((3.2, .05, 2.5), (0, 1.1, 1.4), W); R = random.Random(seed); it = []
    for z in range(4):
        for x in range(6): o = item(z * 6 + x); o.location = (-1.25 + .50 * x + R.uniform(-.03, .03), .70, .325 + .56 * z); o.rotation_euler.z = R.uniform(-.35, .35); it.append(o)
    board([('AISLE', .6), (str(no), 1.35)], (.50, .46), (-.52, .30, .62), '#1f6a8a', .05, .20, '#ffffff', '#ffb01e'); area((-1.5, -3.4, 2.8), (0, .6, 1.2), 2.0, 130, '#fff4e4'); pt((.8, -.8, 2.6), 40, '#fff0d8', .5); return it
def helmet(i): g = empty(); c = ('#ff4a4a', '#2f9fe8', '#ffc81e', '#4ac85a', '#ff7ac8', '#f4f4f0')[i % 6]; M = mat('hlt' + c, c, .25, coat=.8); ball((.16, .20, .15), (0, 0, .06), M, g, seg=24); [ball((.022, .15, .05), (x, -.02, .165 - abs(x) * .5), mat('hlk', '#20242c', .5), g, seg=12) for x in (-.07, 0, .07)]; tube([(-.14, 0, .04), (0, -.05, -.02), (.14, 0, .04)], .008, mat('hlk', '#20242c', .5), g); return g
def gun(i): g = empty(); c = ('#3ae05a', '#ff8a2a', '#3ab8ff', '#ff4a8a')[i % 4]; M = mat('gun' + c, c, .25, coat=.8); O = mat('gno', '#ffdc2a', .3, coat=.6); box((.30, .07, .09), (.0, 0, .22), M, parent=g, bevel=.025); box((.07, .06, .17), (-.10, 0, .10), M, (0, .2, 0), g, .02); ball((.085, .06, .065), (-.03, 0, .31), O, g, seg=18); cyl(.022, .07, (.18, 0, .225), O, parent=g, rot=(0, pi / 2, 0)); return g
def clog(i, col=None): g = empty(); c = col or ('#ff5a8a', '#3ac8a8', '#ffb01e', '#5a8aff', '#b86aff', '#8ad83a')[i % 6]; M = mat('clg' + c, c, .6); o = blob([((0, -.08, .07), (.085, .11, .065)), ((0, .07, .045), (.075, .10, .04)), ((0, .13, .06), (.07, .05, .045))], .014, 4, 'clg'); o.data.materials.append(M); o.parent = g; ball((.058, .07, .03), (0, .10, .098), mat('clk', '#3a3038', .8), g, seg=18); tube([(-.078, .03, .10), (-.06, .17, .115), (0, .20, .12), (.06, .17, .115), (.078, .03, .10)], .011, M, g); return g
def grab(o, to, t, i=1, b=(1.6, .2, .9), bow=(0, -.1, .25)): return o.put(b, to, bow, t, i, .05)
def s_helmets():
    """Aisle four."""
    it = aisle(4, helmet); B = bubs(); T = [Tent(.10), Tent(.10)]; f_ = [ball((.09, .035, .055), (0, 0, -9), mat('fsh%d' % i, c, .3, coat=.8), seg=14) for i, c in enumerate(('#ffd03a', '#ff6ac8'))]; cam = Cam(38)
    def f(t, D): rise(B, t); k = ease((t - .25) / .25); z = ease((t - .6) / .35); h = it[15]; h.location = lerp((.25, .70, 1.445), (.18, -.35, 1.30), z); h.rotation_euler = (.15 * z, 0, 5 * z * (1 - z) + .3); T[0].put((2.0, -.3, .6), Vector(h.location) + Vector((.13, .0, .02)) if k >= 1 else lerp((1.5, -.3, 1.0), (.38, .66, 1.46), k), (0, -.15, .30), t, 1, .05); q = ease((t - .9) / .3); T[1].put((2.0, -.5, 1.9), lerp((1.6, -.4, 2.2), (.30, -.38, 1.50), q), (0, -.1, .2), t, 2, .05); cam.put(lerp((.15, -3.9, 1.3), (.0, -3.3, 1.25), ease(t / D)), (.03, .5, 1.25), None, .006, t)
    return f
def s_guns():
    """Aisle nine."""
    it = aisle(9, gun, seed=2); B = bubs(); T = Tent(.10); m = mat('wtr', '#c8f4ff', .05, coat=1, emit=.6); J = [nosh(ball(.024, (0, 0, -9), m, seg=10)) for _ in range(26)]; cam = Cam(38)
    def f(t, D):
        rise(B, t); z = ease((t - .25) / .35); g = it[9]; g.location = lerp((.25, .70, .885), (-.25, -.30, 1.18), z); g.scale = (1 + .5 * z,) * 3; g.rotation_euler = (0, -.15 * z, .15); T.put((-2.0, -.3, .6), Vector(g.location) + Vector((-.15, -.05, .12)), (0, -.15, .25), t, 1, .05); w = t > .85
        for i, o in enumerate(J): q = (t * 2.2 + i / 26) % 1; a = .85 + q * .9; o.location = (-.25 + .33 + 1.5 * q, -.33, 1.18 + .36 + .45 * q - 1.0 * q * q) if w and t - .85 > q / 2.2 else (0, 0, -9); o.scale = (1 + q, 1, 1)
        cam.put(lerp((-.15, -3.9, 1.3), (.0, -3.3, 1.3), ease(t / D)), (.03, .5, 1.25), None, .006, t)
    return f
def s_clogs():
    """Aisle twelve."""
    it = aisle(12, clog, seed=3); [setattr(o, 'rotation_euler', (0, 0, pi + o.rotation_euler.z)) for o in it]; [setattr(o, 'scale', (1.5,) * 3) for o in it]; B = bubs(); T = [Tent(.10), Tent(.10)]; cam = Cam(38)
    def f(t, D):
        rise(B, t)
        for j, (i, x) in enumerate(((8, -.22), (15, .34))): z = ease((t - .25 - .2 * j) / .4); o = it[i]; h = (-1.25 + .5 * (i % 6), .70, .325 + .56 * (i // 6)); o.location = lerp(h, (x, -.35, 1.22 + .04 * math.sin(t * 6 + j)), z); o.rotation_euler = (-1.0 * z, 0, pi + .15 * (1 - 2 * j)); T[j].put((-2.0 if j == 0 else 2.0, -.3, .7), Vector(o.location) + Vector(((-.12, .12)[j], .0, .04)), (0, -.15, .25), t, j, .05)
        cam.put(lerp((.1, -3.9, 1.3), (.0, -3.3, 1.25), ease(t / D)), (.03, .5, 1.25), None, .006, t)
    return f
def s_match():
    """Not even close."""
    shop(2); o = Otto(); B = bubs(); S = [clog(0, c) for c in ('#ff5a8a', '#3ac8a8', '#ffb01e', '#5a8aff', '#8ad83a', '#b86aff')]; cam = Cam(42)
    def f(t, D):
        rise(B, t); o.look(t, .7 * math.sin(t * 7), .1, (.55,)); P = ((.50, 1.55), (-.50, 1.55), (.78, 1.22), (-.78, 1.22), (.74, 1.90), (-.74, 1.90))
        for i, (c, (x, z)) in enumerate(zip(S, P)): p = o.reach(i, (x, -.15, z + .05 * math.sin(t * 8 + i)), t, (.1 * (1 if x > 0 else -1), 0, .0)); c.location = p + Vector((0, -.08, .02)); c.rotation_euler = (-1.15, 0, pi + .3 * math.sin(t * 6 + i * 2)); c.scale = (1.15,) * 3
        o.rest(6, t); o.rest(7, t); cam.put(lerp((.05, -3.7, 1.6), (.0, -3.4, 1.55), t / D), (0, 0, 1.46), None, .008, t)
    return f
def s_three():
    """I'm a scientist."""
    shop(3); o = Otto(.18); p = scientist(); B = bubs(); cb = empty(); box((.22, .02, .30), (0, 0, 0), mat('clb', '#b8783a', .6, bump=.3, bump_scale=8), parent=cb); box((.19, .01, .25), (0, -.014, -.01), mat('ppr', '#ffffff', .8), parent=cb); cam = Cam(38)
    def f(t, D): rise(B, t); place(p, -.66, -.66, pi + .65); k = ease((t - .9) / .25); arm(p, 0, .55, .0, 1.0); cb.location = hnd(p, 0) + Vector((.03, -.06, .06)); cb.rotation_euler = (-.3, 0, .5); arm(p, 1, .3 + 1.5 * k, .05 + .25 * k, .9 - .6 * k); p['head'].rotation_euler = (0, 0, .3 * k); blink_p(p, t, (.6, 1.5)); o.look(t, -.7, -.05, (.4, 1.7)); [o.rest(i, t) for i in range(8)]; cam.put(lerp((.15, -4.5, 1.55), (.0, -4.0, 1.5), ease(t / D)), (-.08, 0, 1.40), None, .006, t)
    return f
def s_aisle():
    """The rest of the store goes on a bit."""
    sea(1); box((60, 300, .1), (0, 140, -.05), checker('sfl2', '#c8c4b0', '#9ab0a8', 1.2)); P = proto(); [shelf(P, q * 1.75, 1.0 + 1.95 * i, 1.85, 8, i * 2 + (q > 0), pi / 2 * q * -1 * -1, .50, .15, .9 if i < 5 else .5) for i in range(8) for q in (1, -1)]; M = mat('farsh2', '#1f4a60', .8); [box((.42, 1.8, 4.2), (q * 1.75, 17 + 2.0 * i, 2.1), M) for i in range(20) for q in (1, -1)]; L = [pt((0, 2.5 + 4.5 * i, 4.3), 0, '#ffe8c0', .3) for i in range(7)]; [(cyl(.25, .10, (0, 2.5 + 4.5 * i, 4.55), mat('lmp', '#2a3a44', .5), .08), ball(.08, (0, 2.5 + 4.5 * i, 4.47), mat('lmb', '#fff0c8', .5, emit=6), seg=14)) for i in range(7)]; area((0, -3, 3), (0, 1, 1.5), 1.6, 50, '#fff0dc'); B = bubs(30); cam = Cam(28)
    def f(t, D): rise(B, t); [setattr(l.data, 'energy', 210 * ease((t - .12 - .17 * i) / .08)) for i, l in enumerate(L)]; cam.put(lerp((.1, -3.0, 1.7), (.0, -1.0, 1.9), ease(t / D)), (0, 8, 2.1), None, .010, t)
    return f
def sub(par=None, s=1.0): g = empty(parent=par); g.scale = (s,) * 3; Y = mat('subm', '#ffc81e', .3, coat=.8); ball((.42, .26, .26), (0, 0, 0), Y, g); cyl(.10, .14, (-.02, 0, .30), Y, parent=g); ball((.15, .15, .15), (.30, 0, .03), mat('subg', '#bff0ff', .05, coat=1, emit=.6), g, seg=24); _torus(.15, .022, (.30, 0, .03), mat('subr', '#e8323c', .4), g, (0, pi / 2, 0)); [ball((.10, .02, .16), (-.42, 0, q * .10), mat('subr', '#e8323c', .4), g, seg=14) for q in (1, -1)]; cyl(.035, .06, (.22, 0, -.25), mat('sbl', '#ffffff', .3, emit=6), parent=g); return g
def s_deep():
    """One small light."""
    seabed(1); expo(1.15); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = 1.1; pt((-.4, -1.6, 2.9), 60, '#e8f6ff', .6); s = sub(None, .62); cone = spot((0, 0, 0), (1, 1, -2), 900, '#fff2cc', .8); R = random.Random(8); [ball((a, a * .8, a * .6), (x, y, .05), mat('rkd', '#8a98a0', .9, bump=.8, bump_scale=4), seg=18) for x, y, a in [(R.uniform(-4, 4), R.uniform(-1, 9), R.uniform(.1, .5)) for _ in range(40)]]; [tube([(x, y, 0), (x + .1, y, .3), (x - .05, y, .6)], .05, mat('tbw%d' % (i % 2), ('#ff7a5a', '#f0e0c8')[i % 2], .6), taper=[1, .9, 1.3]) for i, (x, y) in enumerate([(R.uniform(-1.6, 2.4), R.uniform(.5, 4)) for _ in range(18)])]; JF = [ball((.14, .14, .10), (x, y, z), mat('jly', '#ff9af0', .3, emit=1.6), seg=20) for x, y, z in ((-1.5, 4, 2.7), (1.6, 6, 3.4), (-.9, 8, 4.0))]; pt((0, -2, 2.2), 30, '#7ac0ff', .8); B = bubs(20); cam = Cam(32)
    def f(t, D): rise(B, t); x = lerp(-1.3, .25, ease(t / D)); s.location = (x, .6, 2.05 + .05 * math.sin(t * 2)); s.rotation_euler = (0, .10, -.2); cone.location = s.location + Vector((.14, 0, -.18)); aim(cone, tuple(cone.location), (x + .55, 1.4, 0)); [setattr(o.location, 'z', z + .15 * math.sin(t * 2 + i)) for i, (o, z) in enumerate(zip(JF, (2.7, 3.4, 4.0)))]; cam.put(lerp((.0, -4.4, 1.7), (.0, -5.0, 1.9), t / D), (0, .5, 1.72), None, .008, t)
    return f
def s_speck():
    """This is the whole deep sea floor. That is what we have seen."""
    sea(1); expo(.75); g = empty(); o = surface(lambda x, y: .28 * noise.noise(Vector((x * .55, y * .55, 1))) + .16 * noise.noise(Vector((x * 1.4, y * 1.4, 3))), np.linspace(-2.6, 2.6, 130), np.linspace(-4.4, 4.4, 220), mat('map', '#1f5a8a', .8, bump=.2), 'map'); paint(o, lambda c: _mix(rgb('#0c2c54')[:3], rgb('#2f7aa8')[:3], _ss(-.25, .25, c.z)), 'mapm', .7); F = mat('mpf', '#ffb01e', .5); [box(s, l, F, bevel=.03) for s, l in (((5.5, .12, .5), (0, 4.45, 0)), ((5.5, .12, .5), (0, -4.45, 0)), ((.12, 9, .5), (2.68, 0, 0)), ((.12, 9, .5), (-2.68, 0, 0)))]; dot = ball(.028, (.35, .5, .22), mat('dot', '#fff6b0', .4, emit=14), seg=16); rg = [_torus(1, .030, (.35, .5, .30), mat('rng', '#ffdc3a', .4, emit=2.5)) for _ in range(2)]; L = pt((.35, .5, .7), 8, '#ffe9a0', .1); area((-3, -3, 7), (0, 0, 0), 4, 500, '#cfe8ff'); ar = empty((.35, .5, .3)); tube([(.95, -1.25, .6), (.60, -.85, .5), (.14, -.20, .15)], .035, mat('rng', '#ffdc3a', .4, emit=2.5), ar); cyl(.10, .20, (.10, -.15, .12), mat('rng', '#ffdc3a', .4, emit=2.5), .004, ar, Vector((-.46, .65, -.35)).to_track_quat('Z', 'Y').to_euler()); tt = text('SEEN SO FAR', .46, (.95, -1.65, .5), mat('wht2', '#ffffff', .4, emit=1.3), (0, 0, 0), None, .012); cam = Cam(36)
    def f(t, D): k = ease(t / 1.9); [(setattr(r, 'scale', ((.10 + .45 * ((t * .9 + i * .5) % 1)),) * 3)) for i, r in enumerate(rg)]; L.data.energy = 8 + 4 * math.sin(t * 8); j = ease((t - 1.5) / .2); ar.scale = (max(.001, j),) * 3; tt.scale = (max(.001, j * (1 + .3 * math.exp(-max(0, t - 1.7) * 9))),) * 3; tt.location.x = .30; cam.put(lerp((.35, .0, 1.5), (.0, -2.6, 9.8), k), lerp((.35, .5, .2), (.0, -.1, 0), k), None, .006, t)
    return f
def s_door():
    """Still on the doormat."""
    sea(1); expo(.65); box((60, 300, .1), (0, 140, -.05), checker('sfl2', '#c8c4b0', '#9ab0a8', 1.2)); P = proto(); W = mat('dfr', '#ffb26a', .5, bump=.25, bump_scale=6, coat=.3); [box((.18, .30, 2.9), (q * .86, 0, 1.45), W, bevel=.03) for q in (1, -1)]; box((1.9, .30, .20), (0, 0, 2.95), W, bevel=.03); ma = box((1.15, .62, .04), (0, -.45, .02), mat('mat_', '#c8503a', .95, bump=.8, bump_scale=50), bevel=.01); text('WELCOME', .17, (0, -.47, .046), mat('wht', '#ffffff', .5, emit=.3), (0, 0, 0), None, .003); [shelf(P, x, 3.0 + 2.4 * j, 1.85, 7, j * 5 + i, 0, .50, .15, .9 if j < 1 else .5) for j in range(3) for i, x in enumerate((-4.2, -2.1, 2.1, 4.2))]; M = mat('farsh2', '#1f4a60', .8); [box((1.9, .42, 4.4 + (i * 7 % 5) * .5), (x, 11 + 2.6 * i, 2.2), M) for i in range(14) for x in (-6.6, -4.2, -2.1, 2.1, 4.2, 6.6)]; [(pt((0, 2.5 + 5 * i, 5.0), 260, '#ffe8c0', .3), ball(.10, (0, 2.5 + 5 * i, 5.1), mat('lmb', '#fff0c8', .5, emit=6), seg=14)) for i in range(6)]; p = scientist(); o = Otto(.0, 1.3); o.g.scale = (.8,) * 3; area((-1.4, -4, 3.0), (0, 0, 1.2), 1.8, 130, '#fff0dc'); B = bubs(30); cam = Cam(30)
    def f(t, D):
        rise(B, t); k = ease((t - 1.35) / .2); place(p, .0, -.45, pi, .04); [arm(p, i, .25 + .5 * k, .1, .3 + 1.2 * k) for i in (0, 1)]; p['head'].rotation_euler = (-.42 * k, 0, 0); blink_p(p, t, (.5, 1.3)); o.g.location = (.52, 1.0, .35); o.look(t, -.4, -.3, (.9, 1.9)); o.g.location.z += .30
        for i in range(8): q = 1 if i % 2 == 0 else -1; j = i // 2; b = o.g.location + Vector((q * .12, -.08, .96)); o.t[i].put(b, o.g.location + Vector((q * (.30 + .12 * j), -.15, .30 + .12 * j)), (q * .1, 0, .05), t, i, .06, q * .1)
        cam.put(lerp((.0, -3.3, 1.5), (.0, -6.3, 2.6), ease(t / D)), lerp((.05, 0, 1.45), (.0, 1, 1.95), ease(t / D)), None, .006, t)
    return f
def s_four():
    """Anybody there?"""
    shop(4); o = Otto(.42, .7); B = bubs(); p = kid(); H = [ball((.045, .05, .05), (x, -.42, 0), mat('skin', '#f0c8a4', .5, sss=.25), seg=14) for x in (-.16, .16)]; cam = Cam(40)
    def f(t, D): rise(B, t); k = ease((t - 1.0) / .25) + .12 * math.sin(pi * ease((t - 1.2) / .25)); place(p, -.34, -.58, pi, lerp(-.34, .26, k)); [setattr(h, 'location', (x - .34, -.40, lerp(.85, 1.01, ease((t - .85) / .12)))) for h, x in zip(H, (-.24, .24))]; [arm(p, i, .2, .1, .2) for i in (0, 1)]; o.look(t, .8 * math.sin(t * 5) * (t < .95), -.1 - .55 * ease((t - 1.05) / .2), (.5, 1.5)); o.g.location.y = .55; p['head'].rotation_euler = (-.0, 0, .1 * math.sin(t * 3)); blink_p(p, t, (1.6,)); [o.rest(i, t) for i in range(8)]; cam.put(lerp((.1, -4.2, 1.55), (.0, -3.6, 1.5), ease(t / D)), (0, 0, 1.36), None, .006, t)
    return f
def s_bucket():
    """It was red."""
    shop(4); o = Otto(.45, .7); B = bubs(); p = kid(); bx = box((.5, .4, .42), (-.12, -.80, .21), mat('cnt', '#ffb26a', .5, bump=.25, bump_scale=6, coat=.3), bevel=.02); th = empty(); M = soft('#ffffff', .9, .4); [nosh(ball((r, .02, r * .8), (x, .05, z), M, th, seg=22)) for x, z, r in ((0, 0, .20), (-.15, -.02, .14), (.15, -.02, .14), (.02, .08, .16))]; [nosh(ball(r, (x, .02, z), M, th, seg=12)) for x, z, r in ((-.02, -.24, .035), (-.07, -.33, .022))]; bk = bucket(.62, th); bk.location = (0, -.05, -.10); cam = Cam(42)
    def f(t, D): rise(B, t); place(p, -.12, -.80, pi + .12, .42); k = ease((t - .25) / .2); [arm(p, i, .9 * k + .2, .15, .9) for i in (0, 1)]; p['head'].rotation_euler = (-.08, .10 * math.sin(t * 2), .0); blink_p(p, t, (.5, 1.3)); th.location = (-.42, -.85, 1.72 + .02 * math.sin(t * 3)); th.scale = (max(.001, ease((t - .55) / .2)),) * 3; o.look(t, -.7, -.35, (.9,)); [o.rest(i, t) for i in range(8)]; cam.put(lerp((.1, -3.9, 1.45), (.0, -3.3, 1.42), ease(t / D)), (.02, 0, 1.36), None, .005, t)
    return f
def s_arms():
    """Go go go."""
    P = shop(4); o = Otto(); B = bubs(); R = random.Random(5); IT = []
    for i in range(16): c = P[i % len(P)].copy(); bpy.context.collection.objects.link(c); c.scale = tuple(v * 1.2 for v in c.scale); IT.append((c, c.rotation_euler.copy()))
    cam = Cam(36)
    def f(t, D):
        rise(B, t); o.look(t, .9 * math.sin(t * 17), .2 * math.sin(t * 11), (.7,))
        for i in range(8):
            q = 1 if i % 2 == 0 else -1; k = i // 2; a = t * 13 + i * 1.7; p = o.reach(i, (q * (.75 + .25 * k + .25 * math.sin(a)), .1 + .8 * abs(math.sin(a * .5)), 1.15 + .38 * k + .22 * math.cos(a * 1.1)), t, (q * .2, 0, .15 * math.sin(a)), .06, q * .1)
            for j in (0, 1): c, r0 = IT[i * 2 + j]; u = (t * 2.3 + i * .37 + j * .5) % 1; c.location = p + Vector((-q * 1.0 * u, -.3 - .5 * u, .10 + 1.1 * u - 1.9 * u * u)); c.rotation_euler = (r0.x + 9 * u, 7 * u, r0.z)
        cam.put(lerp((.0, -4.3, 1.6), (.0, -3.9, 1.55), t / D), (0, 0, 1.52), None, .03, t)
    return f
def s_this():
    """Ta-da."""
    shop(4); o = Otto(0, .75); B = bubs(); b = bucket(1.35); r = empty((0, -.05, 1.45)); m = mat('ray', '#fff6c8', .3, emit=4); [tube([(.42 * math.cos(a), 0, .42 * math.sin(a)), (.62 * math.cos(a), 0, .62 * math.sin(a))], .016, m, r) for a in [i * pi / 5 for i in range(10)]]; G = glints(16); cam = Cam(44)
    def f(t, D): rise(B, t); k = ease(t / .25); b.location = (.0, lerp(.2, -.42, k), 1.16 + .03 * math.sin(t * 5)); b.rotation_euler = (.12, .08 * math.sin(t * 7), 0); o.reach(0, Vector(b.location) + Vector((.20, .0, .22)), t, (.25, -.1, .0)); o.reach(1, Vector(b.location) + Vector((-.20, .0, .22)), t, (-.25, -.1, .0)); [o.rest(i, t) for i in range(2, 8)]; o.look(t, 0, -.15, (.6,)); r.location = (0, -.1, 1.40); r.rotation_euler.y = .6 * t; r.scale = (ease((t - .15) / .15) + .001,) * 3; burst(G, (0, -.5, 1.4), t, .22, .6, .6); cam.put(lerp((.0, -3.5, 1.5), (.0, -3.0, 1.48), ease(t / D)), (0, 0, 1.48), None, .006, t)
    return f
def s_cta():
    """Next!"""
    shop(5, False); P = None; o = Otto(.35, .6); B = bubs(40); p = kid('happy'); b = bucket(.9); M = mat('whl2', '#3f6f9a', .35, coat=.6, bump=.2, bump_scale=3); w = empty((9, 7.5, 2.2)); ball((4.2, 2.4, 2.0), (0, 0, 0), M, w, seg=64); ball((3.9, 2.35, 1.5), (-.15, -.12, -.72), mat('whb', '#e0ecf2', .4, coat=.4, bump=.3, bump_scale=2), w, seg=48); e = empty((-2.6, -1.75, .10), w); e.rotation_euler.z = -.55; ball((.30, .12, .30), (0, 0, 0), mat('bew', '#ffffff', .12, coat=1), e, seg=28); ball((.18, .07, .20), (-.02, -.09, 0), mat('bek', '#0a0a0e', .05, coat=1), e, seg=24); ball(.05, (.05, -.16, .07), mat('bes', '#ffffff', .2, emit=5), e, seg=10); tube([(-4.0, -.9, -.45), (-3.2, -1.65, -.55), (-2.1, -2.1, -.35)], .05, mat('whm', '#22445e', .6), w); area((2, -1, 5), (0, 7, 2), 3, 400, '#e8f8ff'); sb = board([('SUBSCRIBE', 1.0)], (1.25, .28), (.25, -.36, .52), '#e8202c', 0, .18, '#ffffff', '#ffffff'); bx = box((.5, .4, .36), (-.55, -.80, .18), mat('bxs', '#4ab0c0', .5), bevel=.02); cam = Cam(36); G = glints(12)
    def f(t, D):
        rise(B, t); k = ease((t - 1.35) / .9); w.location = (lerp(11, 4.55, k), 7.2, 2.95 + .08 * math.sin(t * 1.5)); place(p, -.55, -.80, pi + .05, .36); arm(p, 0, 1.0, -.15, 1.0); arm(p, 1, .15 + 2.3 * (1 - ease((t - 1.3) / .2)), .1 - .45 * (1 - ease((t - 1.3) / .2)) + .2 * math.sin(t * 14) * (t < 1.3), .2); b.location = hnd(p, 0) + Vector((.04, -.08, -.06)); j = ease((t - 1.9) / .25); p['head'].rotation_euler = (.25 * j, 0, -.9 * j); blink_p(p, t, (.6, 1.7, 2.9)); o.look(t, lerp(-.5, .7, ease((t - 1.6) / .25)) if t < 2.9 else .0, .2 * j, (.8, 2.0, 2.3)); i_ = ease((t - 1.75) / .12) * (1 - ease((t - 1.95) / .15)); o.reach(0, lerp((1.05, -.12, 1.35), (.98, -.14, 1.13), i_), t, (.1, 0, .2)); [o.rest(i, t) for i in range(1, 8)]; burst(G, (.98, -.2, 1.15), t, 1.88, .3, .5); sb.rotation_euler.y = .03 * math.exp(-t * 1.5) * math.sin(t * 14); cam.put(lerp((.15, -4.9, 1.6), (.0, -4.5, 1.65), ease(t / D)), (.05, 0, 1.45), None, .006, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
