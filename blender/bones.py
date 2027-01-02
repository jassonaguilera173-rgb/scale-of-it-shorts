"""Episode: The Case of the Missing Bones.  Usage: python bones.py SHOT OUT_DIR [first] [last] [step] [--draft]
One office, one lamp, blinds. People and skeletons face +Y at yaw 0 (pi = towards the camera); the dog and bone buddies face -Y at yaw 0."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from penguin import paint, board
from bees import face_
from tooth import glints, burst, gold, place, hnd, fill
FPS = 24
SHOTS = {'door': 2.3, 'walkin': 2.25, 'tuesday': 2.85, 'born': 2.5, 'doctor': 3.1, 'robbed': 1.6, 'marrow': 1.3, 'case': 1.25, 'dog': 1.35, 'bone': 1.9, 'clean': 1.65, 'lean': 1.65, 'cracks': 1.5, 'baby': 2.5, 'closed': 2.55, 'see': 1.45, 'nobody': 2.15, 'team': 1.25, 'grow': 2.3, 'bigger': 1.7, 'thief': 2.2, 'every': .7, 'bill': 1.8, 'arm': 1.35, 'cta': 3.35}
FAST = {'door', 'walkin', 'robbed', 'case', 'team', 'bigger', 'arm', 'tuesday'}
def bm(c='#f6ecd2', e=.06): return mat('bn' + c, c, .45, coat=.35, bump=.12, bump_scale=18, emit=e)
# ---------- cast ----------
def bone(a, b, r, m, par=None, k=1.55):
    """Cartoon bone from a to b with two knobs at each end."""
    a, b = Vector(a), Vector(b); d = (b - a).normalized(); s = d.cross(Vector((0, 1, 0))); s = s.normalized() if s.length > .1 else Vector((1, 0, 0)); tube([a, a.lerp(b, .5), b], r, m, par, [1.1, .85, 1.1]); [ball(r * k, e + s * q * r * .95, m, par, seg=18) for e in (a, b) for q in (1, -1)]
def skull(par, m, r=.165, teeth=True):
    """Friendly skull on the +Y side; returns pupils."""
    D = mat('skd', '#1c1420', .9); ball((r, r * 1.04, r * .98), (0, .0, .19), m, par, seg=40); o = blob([((0, r * .42, .085), (r * .62, r * .50, r * .36)), ((0, r * .50, .035), (r * .48, r * .40, r * .24))], .012, 5, 'jawb'); o.data.materials.append(m); o.parent = par; P = []; W = mat('skp', '#ffffff', .2, emit=.8)
    for q in (1, -1): e = empty((q * r * .40, r * .80, .185), par); e.rotation_euler.z = -q * .38; ball((r * .33, r * .17, r * .38), (0, 0, 0), D, e, seg=24); p = empty((0, r * .14, 0), e); ball((r * .18, r * .07, r * .21), (0, 0, 0), W, p, seg=16); P.append(p)
    [ball((r * .055, r * .06, r * .11), (q * r * .07, r * 1.03, .125), D, par, (0, q * .35, 0), 12) for q in (1, -1)]
    tube([(r * .47 * math.sin(a), r * .45 + r * .50 * math.cos(a), .048 + .045 * abs(math.sin(a)) ** 1.6) for a in np.linspace(-1.15, 1.15, 11)], r * .034, D, par); teeth and [box((r * .020, r * .05, r * .10), (r * .47 * math.sin(a), r * .47 + r * .50 * math.cos(a), .058 + .045 * abs(math.sin(a)) ** 1.6), D, (0, 0, -a), par) for a in np.linspace(-.6, .6, 4)]
    return P
def skel(s=.98, head=1.32, hat=True, m=None, tie=True, teeth=True):
    """Same joints as person(), so arm(), walk(), sit() and place() all work."""
    m = m or bm(); root = empty(name='skel'); root.scale = (s,) * 3; L, K, A, E_ = [], [], [], []
    for q in (1, -1): l = empty((q * .085, 0, .86), root); L.append(l); bone((0, 0, -.02), (0, 0, -.37), .026, m, l); k = empty((0, 0, -.41), l); K.append(k); bone((-.012, 0, -.03), (-.012, 0, -.36), .020, m, k); ball((.050, .10, .032), (0, .05, -.42), m, k, seg=18); [ball((.014, .03, .016), ((i - 1.5) * .024, .14, -.43), m, k, seg=10) for i in range(4)]
    b = empty((0, 0, .86), root); o = blob([((q * .075, 0, .0), (.075, .055, .065)) for q in (1, -1)] + [((0, -.01, -.03), (.05, .04, .04))], .012, 5, 'pel'); o.data.materials.append(m); o.parent = b; [ball((.032, .034, .022), (0, -.03, .07 + .043 * i), m, b, seg=14) for i in range(11)]
    for i, (w, z) in enumerate(((.115, .20), (.140, .255), (.152, .31), (.150, .365), (.130, .42))): t = _torus(w, .0155, (0, .01, z), m, b, (.16, 0, 0)); t.scale = (1, .68, 1)
    box((.035, .018, .22), (0, .112, .325), m, parent=b, bevel=.008); bone((-.17, .03, .475), (.17, .03, .475), .017, m, b, 1.4)
    for q in (1, -1): a = empty((q * .195, 0, .47), b); A.append(a); bone((q * .01, 0, -.02), (q * .03, 0, -.24), .021, m, a); e = empty((q * .03, 0, -.27), a); E_.append(e); bone((0, 0, -.02), (0, 0, -.20), .017, m, e); ball((.030, .022, .035), (0, .005, -.245), m, e, seg=14); [tube([((i - 1.5) * .016, .005, -.265), ((i - 1.5) * .019, .012, -.315)], .0085, m, e) for i in range(4)]
    h = empty((0, 0, .545), b); h.scale = (head,) * 3; P = skull(h, m, .165, teeth)
    if tie: T = mat('skt', '#e03a3a', .6, sheen=.3); ball((.030, .022, .026), (0, .125, .455), T, b, seg=14); tube([(0, .130, .44), (0, .142, .34), (0, .135, .20)], .030, T, b, [.55, .9, 1.15]).scale.y = 1
    if hat: bowler(h, '#3a3a4a')
    return dict(root=root, body=b, head=h, arms=A, elbows=E_, legs=L, knees=K, pup=P, skin=m, shirt=m)
def skb(p, t, times=(), x=0, z=0): k = max([max(0, 1 - abs(t - b) / .09) for b in times] + [0]); [(setattr(o, 'scale', (1, 1, max(.08, 1 - k))), setattr(o, 'location', (x * .018, .023, z * .018))) for o in p['pup']]
def bowler(h, c): K = mat('bwl' + c, c, .6, sheen=.4); ball((.155, .16, .13), (0, -.01, .325), K, h, seg=32); o = _torus(.175, .018, (0, -.01, .315), K, h); o.scale = (1.06, 1.12, .9); _torus(.153, .014, (0, -.01, .335), mat('bwb', '#e0b03a', .5), h)
def fedora(h, c='#6a5038'): K = mat('fed' + c, c, .75, sheen=.4); o = lathe([(.0, .44), (.05, .43), (.10, .445), (.135, .42), (.158, .33), (.165, .275), (.15, .275)], K, parent=h, seg=40); o.scale = (.98, 1.08, 1); o.location = (0, -.015, .0); b = _torus(.215, .050, (0, .0, .272), K, h, (.10, 0, 0)); b.scale = (1.06, 1.16, .22); _torus(.163, .020, (0, -.014, .30), mat('fdb', '#2a2028', .5), h).scale = (1, 1.08, 1)
def marrow(face='happy', s=1.0):
    """The detective: fedora, trench coat, moustache."""
    p = person(skin='#e8b48c', hair='#3a2418', shirt='#d0a868', pants='#4a4038', shoes='#2a1e1a', style='short', face=face, scale=s, head=1.32, stache='#3a2418', collar='#e0bc80'); lids(p); stand(p); fedora(p['head']); b = p['body']; M = mat('tcoat', '#d0a868', .8, sheen=.5, bump=.25, bump_scale=50); o = lathe([(.178, .05), (.205, -.10), (.265, -.46), (.255, -.46), (.17, .05)], M, parent=b, seg=40); o.scale = (1, .80, 1); B = mat('tbelt', '#9a7440', .6); _torus(.182, .024, (0, 0, .03), B, b).scale = (1, .74, 1.3); box((.06, .02, .05), (0, .137, .03), gold(), parent=b, bevel=.008); [ball(.014, (q * .055, z2, z), mat('tbt', '#5a4028', .4), b, seg=10) for q in (1, -1) for z, z2 in ((.14, .124), (.24, .126))]; [box((.09, .022, .17), (q * .060, .110, .43), M, (-.12, q * .5, q * -.35), b, .012) for q in (1, -1)]; T = mat('mtie', '#3a5a9a', .6); tube([(0, .120, .47), (0, .134, .38), (0, .136, .30)], .020, T, b, [1.1, .8, 1.2]); return p
def docm(face='happy'): p = person(skin='#9a6844', hair='#1c1412', shirt='#ffffff', pants='#4a7a9a', shoes='#f0f0f0', style='bun', face=face, scale=.98, head=1.3, glasses=True); lids(p); stand(p); W = mat('lab', '#ffffff', .8, sheen=.3); o = lathe([(.17, .05), (.19, -.1), (.235, -.42), (.225, -.42), (.16, .05)], W, parent=p['body'], seg=40); o.scale = (1, .78, 1); tube([(-.10, .07, .52), (-.08, .125, .36), (0, .14, .26), (.08, .125, .36), (.10, .07, .52)], .012, mat('stm', '#2a3a4a', .4), p['body']); cyl(.03, .015, (0, .148, .24), mat('stc', '#c8d0d8', .2, .8), parent=p['body'], rot=(pi / 2, 0, 0)); return p
def hound(s=1.0):
    """Sitting dog, facing -Y, head about z .62."""
    g = empty(); g.scale = (s,) * 3; C = rgb('#c88a4a')[:3]; W_ = rgb('#fbf0dc')[:3]; o = blob([((0, .14, .15), (.19, .20, .16)), ((0, .04, .32), (.14, .14, .18)), ((0, -.02, .46), (.10, .10, .12)), ((.14, .06, .09), (.08, .14, .09)), ((-.14, .06, .09), (.08, .14, .09))], .02, 6, 'hnb'); paint(o, lambda c: _mix(C, W_, _ss(.02, -.08, c.y + .9 * abs(c.x) - .04)), 'hnm', .9); o.parent = g; M = mat('hnc', '#c88a4a', .9, sheen=.5); W = mat('hnw', '#fbf0dc', .9, sheen=.4); D = mat('hnd', '#7a4a26', .9, sheen=.5); [(tube([(q * .085, -.06, .34), (q * .09, -.10, .16), (q * .09, -.11, .04)], .052, M, g, [1.1, .9, .85]), ball((.06, .085, .04), (q * .09, -.14, .035), W, g, seg=16)) for q in (1, -1)]
    h = empty((0, -.05, .64), g); ball((.155, .145, .145), (0, 0, 0), M, h, seg=32); ball((.088, .11, .070), (0, -.14, -.055), W, h, seg=26); ball((.036, .026, .026), (0, -.242, -.022), mat('bek', '#0a0a0e', .05, coat=1), h, seg=16); pu, ey = face_(h, .150, .01); ear = []; [(ear.append((e, q)), ball((.035, .075, .135), (q * .01, 0, -.10), D, e, (0, q * .12, 0), 22)) for q in (1, -1) for e in [empty((q * .145, .01, .07), h)]]; tg = ball((.030, .045, .010), (0, -.18, -.118), mat('tng', '#ff7a8a', .4, coat=.5), h, (.35, 0, 0), 14); t = empty((0, .33, .12), g); tube([(0, 0, 0), (.02, .10, .06), (.02, .15, .18)], .030, M, t, [1.1, .9, .5]); _torus(.118, .020, (0, -.02, .50), mat('clr', '#e03a3a', .5), g, (.15, 0, 0)); ball(.026, (0, -.135, .465), gold(), g, seg=14); return dict(g=g, h=h, t=t, ear=ear, ey=ey, pu=pu, tg=tg)
def hlive(d, t, wag=1.0, bl=()): d['t'].rotation_euler.y = .7 * wag * math.sin(t * 16); k = max([max(0, 1 - abs(t - b) / .09) for b in bl] + [0]); [setattr(e, 'scale', (1, 1, max(.08, 1 - k))) for e in d['ey']]; [setattr(e, 'rotation_euler', (0, -q * (.10 + .06 * math.sin(t * 5)), 0)) for e, q in d['ear']]
def buddy(h=.5, r=.085, col='#f6ecd2', mask=False, arms=True, pants='#2f7fe0'):
    """A bone with a face, in shorts and sneakers, facing -Y."""
    g = empty(name='bud'); b = empty(parent=g); m = bm(col); L = r * 1.5; w = .72; tube([(0, 0, L + r * 1.1), (0, 0, L + h / 2), (0, 0, L + h - r * 1.1)], r, m, b, [.95, w, .95]); [ball(r * 1.12, (q * r * .88, 0, L + h - r), m, b, seg=24) for q in (1, -1)]
    P = mat('shrt' + pants, pants, .8); T = mat('strp', '#ffffff', .7); S = mat('snk', '#e8303a', .5, coat=.4); box((r * 3.0, r * 2.1, r * 1.5), (0, 0, L + r * .95), P, parent=b, bevel=r * .35); box((r * 3.06, r * 2.16, r * .34), (0, 0, L + r * 1.50), T, parent=b, bevel=r * .1)
    for q in (1, -1): box((r * 1.36, r * 2.0, r * .9), (q * r * .80, 0, L + r * .05), P, parent=b, bevel=r * .25); tube([(q * r * .8, 0, r * .3), (q * r * .8, 0, L)], r * .30, m, b); ball((r * .58, r * .95, r * .42), (q * r * .85, -r * .30, r * .40), S, b, seg=18); box((r * 1.12, r * 1.9, r * .16), (q * r * .85, -r * .30, r * .09), T, parent=b, bevel=r * .06)
    f = empty((0, 0, L + h * .62), b); pu, ey = face_(f, r * 1.25, r * .36); mk = None; a = []
    if mask: mk = empty((0, 0, 0), f); K = mat('msk', '#1a1a24', .6); [_torus(r * .50, r * .17, (q * r * .52, -r * .82, r * .20), K, mk, (pi / 2, 0, q * .35)) for q in (1, -1)]; [ball((r * .5, r * .12, r * .2), (q * r * 1.05, -r * .55, r * .22), K, mk, (0, 0, q * .7), 14) for q in (1, -1)]
    if arms: [(a.append((e, q)), tube([(0, 0, 0), (q * r * .7, 0, 0), (q * r * 1.25, 0, r * .1)], r * .20, m, e), ball(r * .28, (q * r * 1.35, 0, r * .1), m, e, seg=12)) for q in (1, -1) for e in [empty((q * r * .62, 0, L + h * .46), b)]]
    return dict(g=g, b=b, ey=ey, pu=pu, mk=mk, a=a, h=h)
def barm(u, k): [setattr(e, 'rotation_euler', (0, -q * k, 0)) for e, q in u['a']]
def squash(u, k): u['b'].scale = (1 / math.sqrt(k), 1 / math.sqrt(k), k)
# ---------- the office ----------
def blinds(k=1.0, tgt=(0, 1, 1.2)):
    """Warm evening sun, cut into stripes by slats that hang out of sight."""
    R = (1.02, 0, -.72); sun(R, 4.6 * k, '#ffc27a', .006); from mathutils import Euler; M = Euler(R).to_matrix(); d = M @ Vector((0, 0, -1)); g = empty(Vector(tgt) - d * 4.7); g.rotation_euler = R; m = mat('slt', '#2a2420', .9); [box((5.4, .125, .01), (0, -2.6 + .235 * i, 0), m, parent=g) for i in range(23)]
def office(stripes=1.0, board_=False, door=False, pic=True):
    sky('#1c2a48', '#2c3e62', '#3a4a6a', .62); blinds(stripes) if stripes else None; W = mat('owl', '#3a7078', .9, bump=.15, bump_scale=3, vary=.08); box((7, .1, 5), (0, 1.95, 2.5), W); D = mat('owd', '#7a4a2a', .6, bump=.35, bump_scale=6, vary=.2, coat=.2); box((7, .06, .95), (0, 1.89, .47), D); box((7, .10, .07), (0, 1.87, .97), D, bevel=.02); [box((.05, .08, .9), (-3.2 + .55 * i, 1.87, .47), D, bevel=.01) for i in range(13)]; [box((.30, 9, .05), (-3.1 + .31 * i, -1.5, -.025), mat('ofl%d' % (i % 3), ('#9a6a40', '#8a5c36', '#a8764a')[i % 3], .45, bump=.25, bump_scale=6, vary=.2, coat=.3)) for i in range(21)]
    area((1.9, -3.4, 2.9), (0, .3, 1.0), 2.4, 85, '#ffe6c8'); area((-2.2, -2.5, 2.2), (0, 1, 1), 2.0, 26, '#8ab8ff')
def desk(x=0, y=.35, w=1.5):
    D = mat('dsk', '#8a4e28', .35, bump=.3, bump_scale=6, vary=.2, coat=.5); box((w, .72, .07), (x, y, .74), D, bevel=.02); box((w - .12, .60, .66), (x, y + .03, .36), D, bevel=.01); [box((w / 2 - .12, .03, .50), (x + q * (w / 4 - .02), y - .28, .38), mat('dsk2', '#9a5c30', .4, bump=.3, bump_scale=6, coat=.4), bevel=.02) for q in (1, -1)]; return .775
def dlamp(x, y, z): g = empty((x, y, z)); G = mat('dlg', '#1f8a5a', .2, coat=1, emit=.25); B = gold(); cyl(.085, .02, (0, 0, .01), B, parent=g); cyl(.012, .30, (0, 0, .16), B, parent=g); o = lathe([(.05, .36), (.10, .33), (.13, .26), (.12, .26), (.09, .32), (.0, .35)], G, parent=g); o.scale = (1.5, .9, 1); L = pt((x, y - .02, z + .24), 11, '#ffdca0', .07); return g
def hang(z=2.55, e=170, x=0, y=0):
    """Swinging interrogation lamp."""
    g = empty((x, y, 3.6)); K = mat('hlk', '#2a3038', .4, coat=.4); cyl(.010, 3.6 - z, (0, 0, -(3.6 - z) / 2), K, parent=g); o = lathe([(.03, .14), (.07, .12), (.20, .0), (.19, .0), (.06, .10), (0, .11)], K, (0, 0, z - 3.6 - .10), parent=g); b = ball(.055, (0, 0, z - 3.6 - .07), mat('hlb', '#fff0c0', .3, emit=16), g, seg=18); nosh(b); s = spot((0, 0, z - 3.6 - .09), (0, 0, z - 3.6 - 3), e, '#ffe2a8', 1.5, .07); s.parent = g; s.location = (0, 0, z - 3.6 - .10); s.rotation_euler = (0, 0, 0); return g
def dark(): sky('#0c1424', '#141e34', '#1c2840', .55); box((9, .1, 4.4), (0, 1.95, 2.2), mat('owl2', '#2a4a5a', .9, bump=.15, bump_scale=3)); box((9, 9, .05), (0, -1.5, -.025), mat('ofk', '#5a4436', .5, bump=.3, bump_scale=6, coat=.2)); area((2.0, -3.2, 1.8), (0, .2, .9), 1.8, 40, '#8ab4ff'); area((-2.0, -3.2, 1.6), (0, .2, .9), 1.8, 58, '#ffc890')
def magn(s=1.0, par=None): g = empty(parent=par); g.scale = (s,) * 3; _torus(.115, .016, (0, 0, .20), gold(), g, (pi / 2, 0, 0)); cyl(.016, .18, (0, 0, -.005), mat('mgh', '#5a2a1a', .4, coat=.5), parent=g); gl = mat('mgl', '#dff4ff', .02, coat=1); gl.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .18; nosh(ball((.108, .012, .108), (0, 0, .20), gl, g, seg=32)); return g
def stampt(s, loc, sz=.3, col='#e02a2a', w=None, par=None, rot=-.18): g = empty(loc, par); g.rotation_euler.y = rot; M = mat('stp' + col, col, .6, emit=.5); text(s, sz, (0, 0, 0), M, (pi / 2, 0, 0), g, .012); w = w or sz * .78 * len(s); h = sz * 1.45; [box((w, .02, .028), (0, .004, q * h / 2), M, parent=g, bevel=.005) for q in (1, -1)]; [box((.028, .02, h), (q * w / 2, .004, 0), M, parent=g, bevel=.005) for q in (1, -1)]; return g
def slam(o, t, t0, s=1.0): k = (t - t0) / .10; o.scale = (max(.001, s * (1 + 1.6 * (1 - ease(k))) if k > 0 else .001),) * 3
# ---------- shots ----------
def s_door():
    """A shadow on the glass, then the whole problem."""
    sky('#1c2a48', '#2c3e62', '#3a4a6a', .5); W = mat('owl', '#3a7078', .9, bump=.15, bump_scale=3, vary=.08); D = mat('owd', '#7a4a2a', .6, bump=.35, bump_scale=6, vary=.2, coat=.2); [box((2.5, .12, 3.6), (q * 1.76, 1.0, 1.8), W) for q in (1, -1)]; box((1.1, .118, 1.3), (0, 1.0, 2.90), W); box((1.3, .10, 1.2), (0, 1.0, 2.95), W); [box((.11, .20, 2.3), (q * .55, .98, 1.13), D, bevel=.02) for q in (1, -1)]; box((1.2, .20, .11), (0, .98, 2.29), D, bevel=.02); box((9, 13, .05), (0, 1.0, -.025), mat('ofl0', '#9a6a40', .45, bump=.25, bump_scale=6, vary=.2, coat=.3)); box((6, .1, 4), (0, 4.5, 2), mat('hwl', '#f0c878', .9, emit=.35)); dr = empty((-.50, 1.0, 0)); [box((.13, .06, 2.24), (x, 0, 1.12), D, parent=dr, bevel=.01) for x in (.06, .94)]; [box((.80, .06, h), (.5, 0, z), D, parent=dr, bevel=.01) for z, h in ((.42, .84), (2.17, .14))]; gl = mat('frg', '#ffe2a0', .35, emit=.55); gl.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .72; box((.78, .02, 1.28), (.5, 0, 1.46), gl, parent=dr); T = mat('dtx', '#2a1a14', .6); text('DET. MARROW', .100, (.5, -.022, 1.95), T, (pi / 2, 0, 0), dr, .004); text('LOST THINGS FOUND', .050, (.5, -.022, 1.84), T, (pi / 2, 0, 0), dr, .003); ball(.04, (.90, -.06, 1.02), gold(), dr, seg=18); p = skel(); L = pt((0, 3.0, 1.9), 190, '#ffd28a', .15); area((1.6, -3.2, 2.6), (0, .6, 1.1), 2.0, 75, '#ffe6c8'); cam = Cam(40)
    def f(t, D_): k = ease((t - .75) / .30); dr.rotation_euler.z = -1.75 * k if False else 1.75 * k; rt = (1 - k) + .35; place(p, .03 + .010 * math.sin(t * 47) * rt, lerp(1.45, 1.18, k), pi); j = ease((t - 1.1) / .2); arm(p, 0, lerp(1.1, 1.0, j), lerp(.0, .55, j), lerp(1.2, .7, j) + .08 * math.sin(t * 40) * rt); arm(p, 1, lerp(1.1, 1.0, j), lerp(.0, .55, j), lerp(1.2, .7, j) + .08 * math.sin(t * 43) * rt); p['head'].rotation_euler = (.04 + .03 * math.sin(t * 45) * rt, .10 * j, .06 * math.sin(t * 38) * rt); skb(p, t, (1.35, 1.9)); cam.put(lerp((.15, -3.2, 1.35), (.0, -2.5, 1.35), ease(t / D_)), (.0, 1, 1.22), None, .005 + .02 * math.exp(-max(0, t - 1.0) * 8) * (t > 1.0), t)
    return f
def s_walkin():
    """Clack, clack, clack, oops."""
    office(); p = skel(); rb = empty(); bone((-.08, 0, 0), (.08, 0, 0), .014, bm(), rb); G = glints(6, '#ffffff', .01); cam = Cam(36)
    def f(t, D): k = min(1, t / 1.45); mv = t < 1.45; dz = walk(p, t, 2.2, .55) if mv else 0; mv or stand(p); place(p, lerp(-.75, .05, k), lerp(1.3, .2, k), pi + .42 * (1 - ease((t - 1.3) / .2)) * 1, dz); j = ease((t - 1.5) / .18); arm(p, 1, lerp(.1, 2.6, j), lerp(.1, -.12, j), lerp(.2, .85, j)) if j > 0 else None; p['head'].rotation_euler = (-.10 * ease((t - 1.9) / .12) + .02 * math.sin(t * 27) * mv, .06 * math.sin(t * 14) * mv, 0); skb(p, t, (.6, 1.7), 0, -ease((t - 1.9) / .1)); u = t - 1.55; z = max(.03, 1.0 - 4.9 * u * u) if u < .45 else .03 + .10 * abs(math.sin((u - .45) * 14)) * math.exp(-(u - .45) * 7); rb.location = (.22 + .10 * min(1, max(0, u)), .0, z) if u > 0 else (0, 0, -9); rb.rotation_euler = (0, 9 * min(.5, max(0, u)), .4); burst(G, (.3, -.05, .05), t, 2.0, .2, .3); cam.put(lerp((.2, -4.3, 1.25), (.0, -3.5, 1.2), ease(t / D)), (.0, .3, 1.08), None, .005, t)
    return f
def s_tuesday():
    """The calendar agrees."""
    office(); h = desk(0, .30, 1.7); p = marrow('happy'); dlamp(-.62, .40, h); g = empty((.48, 1.84, 1.72)); W = mat('cpg', '#fff8ea', .8); R = mat('cpr', '#e03a3a', .6); box((.66, .03, .80), (0, 0, 0), mat('cbk', '#c8b89a', .8), parent=g); pg = []
    for i in range(5): e = empty((0, -.03 - .030 * (4 - i), .38), g); box((.62, .006, .74), (0, 0, -.38), W, parent=e); box((.62, .008, .17), (0, -.002, -.09), R, parent=e); text('TUESDAY', .115, (0, -.009, -.09), mat('wh_', '#ffffff', .5, emit=.4), (pi / 2, 0, 0), e, .002); text(('5', '12', '19', '26', '2')[i], .34, (0, -.008, -.46), mat('cbt', '#2a2028', .7), (pi / 2, 0, 0), e, .002); pg.append(e)
    c = mug(None, '#e8e0d0'); c.location = (.45, .16, h); SM = [nosh(ball(1, (0, 0, -9), soft('#ffffff', .30, .4), seg=12)) for _ in range(6)]; cam = Cam(38)
    def f(t, D):
        place(p, -.10, .86, pi, .50 - .86 + .06 + .12); sit(p); arm(p, 0, .95, -.20, .80); arm(p, 1, .95, -.05, .75); p['head'].rotation_euler = (.02, .05 * math.sin(t * 2), lerp(0, .55, ease((t - .55) / .3)) * (1 - ease((t - 2.0) / .25))); blink_p(p, t, (.5, 1.5, 2.15))
        for i, e in enumerate(pg): u = (t - .75 - .32 * i) / .26; e.rotation_euler.x = (-2.9 * ease(u)) if i < 4 and u > 0 else 0; [setattr(o, 'hide_render', i < 4 and u > (.95 if o.type == 'MESH' else .42)) for o in e.children]
        [(setattr(o, 'location', (.45 + .03 * math.sin(u_ * 6 + i), .16, h + .14 + .35 * u_)), setattr(o, 'scale', (.02 + .05 * u_,) * 3 if u_ < .9 else (.001,) * 3)) for i, o in enumerate(SM) for u_ in [(t * .5 + i / 6) % 1]]; cam.put(lerp((-.1, -3.9, 1.5), (.12, -3.1, 1.5), ease(t / D)), (.08, .8, 1.26), None, .004, t)
    return f
def s_born():
    """Three hundred of them, all tiny."""
    sky('#9ad0f4', '#cfe8fb', '#f4f4ee', .9); sun((.8, 0, .5), 2.6, '#fff0d4', .03); box((7, .1, 4), (0, 1.9, 2), mat('nwl', '#ffd8c0', .9)); [ball((.10, .02, .10), (-2.4 + .6 * (i % 9) + .3 * (i // 9 % 2), 1.84, 1.1 + .5 * (i // 9)), mat('nst', '#ffffff', .8, emit=.1), seg=14) for i in range(36)]; box((9, 9, .05), (0, -1.5, -.025), mat('nfl', '#e8c89a', .6, bump=.2, bump_scale=6)); W = mat('crw', '#ffffff', .4, coat=.5); [box((1.5, .07, .07), (0, y, z), W, bevel=.02) for y, z in ((-.30, .42), (-.30, .76), (.60, .42), (.60, .98))]; [cyl(.020, hh, (-.70 + .14 * i, y, .42 + hh / 2), W) for i in range(11) for y, hh in ((-.30, .34), (.60, .56))]; [box((.08, .08, 1.15), (x, y, .56), W, bevel=.02) for x in (-.75, .75) for y in (-.30, .60)]; box((1.44, .86, .16), (0, .15, .50), mat('mtr', '#bfe0ff', .8, sheen=.4), bevel=.05); p = skel(.62, 2.35, False, None, False, False); bow = mat('bbw', '#6ab8ff', .5); [ball((.05, .025, .035), (q * .05, .07, .362), bow, p['head'], (0, q * .4, 0), 16) for q in (1, -1)]; rt = empty(); cyl(.011, .16, (0, 0, 0), W, parent=rt); ball(.055, (0, 0, .12), mat('rtl', '#ff6a8a', .3, coat=.6), rt, seg=20); _torus(.055, .010, (0, 0, .12), mat('rtl2', '#ffe04a', .4), rt); mb = empty((0, .15, 2.15)); [(cyl(.004, .3, (.34 * math.cos(a), .34 * math.sin(a), -.15), W, parent=mb), bone((.34 * math.cos(a) - .06, .34 * math.sin(a), -.34), (.34 * math.cos(a) + .06, .34 * math.sin(a), -.34), .018, mat('mb%d' % i, c, .4, coat=.5), mb)) for i, (a, c) in enumerate(((0, '#ff8a6a'), (1.57, '#6ad08a'), (3.14, '#6ab0ff'), (4.71, '#ffd04a')))]; fill((0, 0, 1.0), 60, -3.2, 2); cam = Cam(42)
    def f(t, D): place(p, 0, .15, pi, .58 - .86 * .62 + .06); sit(p, .35, -.5, 1.4); w = math.sin(t * 15); arm(p, 1, 2.0 + .3 * w, -.05, .35); arm(p, 0, 1.0 + .2 * math.sin(t * 11), .25, .5); h = hnd(p, 1, .29); rt.location = h + Vector((0, -.02, .05)); rt.rotation_euler = (0, .25 * w, 0); p['head'].rotation_euler = (.0, .10 * math.sin(t * 5), .12 * math.sin(t * 3)); skb(p, t, (.7, 1.8)); mb.rotation_euler.z = t * .8; cam.put(lerp((.3, -3.6, 1.4), (.0, -2.9, 1.3), ease(t / D)), (.0, .1, 1.08), None, .004, t)
    return f
def xray(loc, s=.72, n=True):
    """Light board with a glowing skeleton on it."""
    g = empty(loc); box((1.10, .06, 1.62), (0, .03, 0), mat('xfr', '#c8d0d8', .3, .6), parent=g, bevel=.02); box((1.0, .03, 1.5), (0, -.01, 0), mat('xpn', '#0c2c5c', .4, emit=.55), parent=g); p = skel(s * .98, 1.3, False, mat('xbn', '#cfeaff', .6, emit=1.5), False); p['root'].parent = g; p['root'].location = (0, -.05, -.86 * s * 1.0 + .0); p['root'].rotation_euler.z = pi; p['root'].scale.y = s * .12; stand(p); [arm(p, i, .0, .32, .0) for i in (0, 1)]; return g, p
def s_doctor():
    """One, two, three, skip a few."""
    office(.5); g, x = xray((.34, 1.80, 1.52), .88); p = docm('happy'); pt((.34, .9, 1.5), 22, '#a8d4ff', .3); R = empty(); cyl(.008, .55, (0, 0, .2), mat('ptr', '#f0e0c0', .5), parent=R); ball(.016, (0, 0, .48), mat('ptt', '#ff4a4a', .4, emit=1), R, seg=12); rg = _torus(.085, .010, (0, 0, -9), mat('rgg', '#ffe04a', .3, emit=5), None, (pi / 2, 0, 0)); nosh(rg); S = [(.34, 2.02), (.50, 1.72), (.20, 1.72), (.36, 1.55), (.28, 1.15), (.42, 1.15), (.28, .88), (.42, .88)]; cam = Cam(36)
    def f(t, D): place(p, -.42, .95, pi - .55); i = min(len(S) - 1, int(max(0, t - .25) / .28)); a = S[max(0, i - 1)]; b = S[i]; u = ease(((t - .25) % .28) / .12) if t > .25 and i < len(S) - 1 or t < .25 + .28 * len(S) else 1; c = lerp(a, b, min(1, u)); rg.location = (c[0], 1.68, c[1]); rg.scale = (1 + .12 * math.sin(t * 22),) * 3; arm(p, 0, .45, .1, .8); arm(p, 1, 1.35 + .30 * (c[1] - 1.4), .35, .15); R.location = hnd(p, 1); v = Vector((c[0], 1.62, c[1])) - R.location; R.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); p['head'].rotation_euler = (.05 + .1 * (c[1] - 1.4), 0, lerp(.25, -.45, ease((t - 2.45) / .2))); blink_p(p, t, (.6, 1.5, 2.6)); cam.put(lerp((-.1, -3.3, 1.5), (.04, -2.8, 1.5), ease(t / D)), (.03, 1, 1.42), None, .004, t)
    return f
def s_robbed():
    """Dramatic, and then some."""
    office(); h = desk(0, -.15, 1.5); p = skel(); AR = []; BU = bm()
    for q in (1, -1): e = empty(); bone((0, 0, 0), (0, 0, .22), .021, BU, e); bone((0, 0, .25), (0, 0, .43), .017, BU, e); ball((.030, .022, .035), (0, 0, .475), BU, e, seg=14); [tube([((i - 1.5) * .016, 0, .49), ((i - 1.5) * .024, 0, .55)], .0085, BU, e) for i in range(4)]; AR.append((e, q))
    dlamp(-.55, -.02, h); cam = Cam(38)
    def f(t, D): place(p, 0, .55, pi, .05 * abs(math.sin(t * 12)) * (t < .6)); k = ease((t - .12) / .16); [arm(p, i, lerp(.4, 2.7, k), lerp(.1, -.42, k), .15) for i in (0, 1)]; fly = t > .34; [setattr(o, 'hide_render', fly) for a in p['arms'] for o in a.children_recursive if o.type == 'MESH' or o.type == 'CURVE']; u = t - .34; [(setattr(e, 'location', (-q * (.28 + .42 * u), .5, 1.50 + 2.1 * u - 2.6 * u * u) if fly else (0, 0, -9)), setattr(e, 'rotation_euler', (0, -q * (.35 + 6.5 * u), 0))) for e, q in AR]; p['head'].rotation_euler = (.12 * k - .2 * ease((t - .9) / .2), 0, .35 * math.sin((t - .9) * 9) * (t > .9)); skb(p, t, (1.25,), .8 * math.sin((t - .9) * 9) * (t > .9), .6 * k); cam.put(lerp((.1, -3.6, 1.45), (.0, -3.2, 1.5), ease(t / D)), (0, .3, 1.45), None, .006, t)
    return f
def s_marrow():
    """That's me."""
    office(1.15); p = marrow('happy'); M = magn(1.0); cam = Cam(44)
    def f(t, D): k = ease(t / .45); place(p, lerp(-.5, 0, k), .5, pi + .35 * (1 - k)); j = ease((t - .5) / .18); arm(p, 1, lerp(.3, 2.35, j), lerp(.1, -.30, j), lerp(.2, .95, j)); arm(p, 0, .95, -.10, .95); M.location = hnd(p, 0) + Vector((.0, -.06, .04)); M.rotation_euler = (0, .2, 0); p['head'].rotation_euler = (-.10 * j * (1 - ease((t - .9) / .2)) + .03, .08 * j, 0); blink_p(p, t, (.75,)); cam.put(lerp((.2, -3.3, 1.35), (.0, -2.5, 1.5), ease(t / D)), (.0, .4, 1.42), None, .004, t)
    return f
def s_case():
    """Slam."""
    office(); h = desk(0, .1, 1.6); p = marrow('happy'); dlamp(-.60, .28, h); g = empty(); F = mat('fld', '#e8c070', .8); box((.62, .025, .44), (0, 0, .013), F, parent=g, bevel=.008); box((.18, .02, .06), (-.18, .235, .013), F, parent=g, bevel=.008); box((.52, .03, .36), (.01, 0, .018), mat('cpg', '#fff8ea', .8), parent=g); st = empty(); K = mat('shd', '#8a3a24', .4, coat=.5); ball(.055, (0, 0, .17), K, st, seg=20); cyl(.022, .12, (0, 0, .10), K, parent=st); box((.22, .12, .05), (0, 0, .03), K, parent=st, bevel=.01); T = stampt('CASE 94', (.02, -.35, 1.02), .17); D_ = glints(10, '#fff0c0', .012); cam = Cam(40)
    def f(t, D): place(p, 0, .72, pi); k = ease((t - .0) / .16); g.location = (.02, lerp(.2, -.02, k), h + .25 * (1 - k)); g.rotation_euler = (.9 * (1 - k), 0, .04); d = ease((t - .30) / .22) - ease((t - .55) / .09); arm(p, 1, .85 + .85 * d, -.28, .62); arm(p, 0, .75, -.18, .72); st.location = (.05, -.04, h + .03 + .42 * d + .10 * ease((t - .8) / .2)); slam(T, t, .60); st.location.x += .38 * ease((t - .72) / .16); burst(D_, (.05, -.1, h + .06), t, .63, .4, .4); p['head'].rotation_euler = (-.16, 0, 0); blink_p(p, t, (.64,)); b = math.exp(-max(0, t - .63) * 9) * (t > .63); p['root'].location.z = .03 * b; cam.put(lerp((.05, -2.7, 1.9), (.0, -2.4, 1.9), ease(t / D)), (0, .22, 1.12), None, .004 + .03 * b, t)
    return f
def lineup():
    dark(); W = mat('lnw', '#d8d2c0', .9); box((3.4, .05, 2.6), (0, 1.55, 1.3), W); K = mat('lnk', '#3a3a44', .7); [(box((3.4, .012, .012 if i % 2 else .022), (0, 1.52, .3 + .2 * i), K)) for i in range(11)]; [text("%d'" % (i + 1), .13, (q * .78, 1.515, .36 + .4 * i), K, (pi / 2, 0, 0), None, .002) for i in range(5) for q in (1, -1)]
def s_dog():
    """The usual suspect."""
    lineup(); L = hang(2.5, 190, 0, .5); d = hound(1.25); c = board([('SUSPECT 1', 1.0)], (.55, .20), (0, 0, 0), '#22222c', 0, .095); c.parent = d['g']; c.location = (0, -.20, .33); c.scale = (.8,) * 3; cam = Cam(40)
    def f(t, D): L.rotation_euler.y = .16 * math.sin(t * 4.2); d['g'].location = (0, .6, 0); hlive(d, t, .25, (.35, 1.0)); s = ease((t - .3) / .2) - 2 * ease((t - .75) / .2); d['h'].rotation_euler = (0, 0, .30 * s); [setattr(p, 'location', (.014 * s, 0, 0)) for p in d['pu']]; cam.put(lerp((.3, -2.9, 1.1), (.0, -2.4, 1.0), ease(t / D)), (0, .6, .84), None, .005, t)
    return f
def s_bone():
    """Exhibit A."""
    lineup(); L = hang(2.5, 190, 0, .5); d = hound(1.25); b = empty(); bone((-.16, 0, 0), (.16, 0, 0), .035, bm(), b); G = glints(12); p = marrow('wow', 1.0); M = magn(1.25); cam = Cam(40)
    def f(t, D): L.rotation_euler.y = .10 * math.sin(t * 4.2 + 2); d['g'].location = (.20, .6, 0); hlive(d, t, .8, (.9, 1.6)); k = ease((t - .15) / .2); b.location = Vector((.20, .22, .80)) if k > .0 else (0, 0, -9); bpy.context.view_layer.update(); m = d['h'].matrix_world.translation; b.location = m + Vector((.0, -.30, -.14)) if k > 0 else (0, 0, -9); b.scale = (max(.01, k * (1 + .25 * math.exp(-max(0, t - .35) * 8))),) * 3; burst(G, tuple(b.location), t, .35, .45, .6); d['tg'].hide_render = True; d['h'].rotation_euler = (.05, .12 * math.sin(t * 6), 0); j = ease((t - .55) / .4); place(p, lerp(-1.6, -.62, j), .35, pi + 1.15); p['body'].rotation_euler.x = -.45 * j; arm(p, 1, 1.15, -.05, .35); arm(p, 0, .2, .1, .3); M.location = hnd(p, 1) + Vector((.06, -.02, .04)); M.rotation_euler = (0, .6, .5); p['head'].rotation_euler = (.15, 0, .15); blink_p(p, t, (1.2,)); cam.put(lerp((.15, -2.8, 1.05), (.0, -2.6, 1.05), ease(t / D)), (.0, .6, .92), None, .005, t)
    return f
def s_clean():
    """Chicken."""
    lineup(); L = hang(2.5, 190, 0, .5); d = hound(1.25); g = empty(); bone((0, 0, -.16), (0, 0, .02), .022, bm(), g); o = blob([((0, 0, .10), (.075, .07, .09)), ((0, 0, .03), (.045, .045, .06)), ((.02, 0, .17), (.06, .06, .05))], .012, 5, 'drm'); o.data.materials.append(mat('drmm', '#c8702a', .35, coat=.6, bump=.5, bump_scale=22, vary=.3)); o.parent = g; g.scale = (1.6,) * 3; S = stampt('CLEAN', (.0, -.30, 1.48), .22, '#1fae5a'); ck = [glints(8)]; cam = Cam(40)
    def f(t, D): L.rotation_euler.y = .08 * math.sin(t * 4.2 + 1); d['g'].location = (0, .6, .05 * abs(math.sin(t * 9)) * (t > .75)); hlive(d, t, 1.2 if t > .7 else .5, (.5, 1.2)); d['h'].rotation_euler = (.0, .15 * math.sin(t * 7), 0); g.location = (.0, .05, .62 + .02 * math.sin(t * 5)); g.rotation_euler = (0, .5, t * 2.0); slam(S, t, .78); cam.put(lerp((.1, -2.8, 1.1), (.0, -2.5, 1.1), ease(t / D)), (0, .5, 1.02), None, .004 + .02 * math.exp(-max(0, t - .85) * 9) * (t > .85), t)
    return f
def sutures(par, r=.165, c='#4a2a20'):
    """Zigzag seams over the top of a skull (+Y front); returns pieces with their reveal order."""
    M = mat('sut' + c, c, .8); O = []; z0 = .19; R = random.Random(2)
    def line(f, n, off): P = []; [P.append(Vector(f(i / n)).normalized() * 1.0) for i in range(n + 1)]; Q = [Vector((p.x * r * 1.008, p.y * r * 1.048, z0 + p.z * r * .99)) + Vector((R.uniform(-.006, .006), R.uniform(-.007, .007), R.uniform(-.006, .006))) for p in P]; [O.append((tube([Q[i], Q[i + 1]], .0034, M, par), off + i / n)) for i in range(n)]
    line(lambda u: (math.sin((u - .5) * 2.7), .42, math.cos((u - .5) * 2.7)), 26, 0); line(lambda u: (.02, math.cos(.45 + u * .75), math.sin(.45 + u * .75)), 12, .3); line(lambda u: (.02, math.cos(1.1 + u * 1.2), math.sin(1.1 + u * 1.2)), 14, .6); return O
def s_lean():
    """Talk."""
    dark(); L = hang(2.35, 230, .12, .0); D_ = mat('dsk', '#8a4e28', .35, bump=.3, bump_scale=6, vary=.2, coat=.5); cyl(.52, .05, (.12, .05, .80), D_, parent=None); cyl(.05, .8, (.12, .05, .4), D_); h = empty((.18, .0, .80)); h.scale = (1.75,) * 3; P = skull(h, bm()); h.rotation_euler.z = pi; p = marrow('sad'); q = skel(.95); [setattr(o, 'hide_render', True) for o in q['head'].children_recursive]; cam = Cam(40)
    def f(t, D): L.rotation_euler.y = .22 * math.sin(t * 4.4); k = ease((t - .1) / .5); place(p, -.52, .42, pi + .75); p['body'].rotation_euler.x = -.30 * k; arm(p, 1, .9, .05, .15); arm(p, 0, 1.0, -.1, .9); p['head'].rotation_euler = (.15, .05, .10); blink_p(p, t, (.9,)); place(q, .78, 1.05, pi - .3); w = math.sin(t * 8); arm(q, 0, .9, -.1, 1.1 + .1 * w); arm(q, 1, .9, -.1, 1.1 - .1 * w); skb(dict(pup=P), t, (.5, 1.25), .8 * math.sin(t * 7), .2); h.location.x = .18 + .006 * math.sin(t * 50); h.rotation_euler = (0, .03 * math.sin(t * 41), pi + .25 * (1 - k)); cam.put(lerp((.25, -2.9, 1.5), (.06, -2.5, 1.42), ease(t / D)), (.02, .2, 1.18), None, .005, t)
    return f
def s_cracks():
    """It was under a lot of pressure."""
    dark(); L = hang(2.35, 230, 0, -.1); cyl(.60, .05, (0, .05, .80), mat('dsk', '#8a4e28', .35, bump=.3, bump_scale=6, vary=.2, coat=.5)); h = empty((0, .0, .80)); h.scale = (2.1,) * 3; h.rotation_euler.z = pi; P = skull(h, bm()); O = sutures(h); SW = mat('swt', '#7ad0ff', .05, coat=1, emit=.4); S = [cyl(.014, .035, (0, 0, -9), SW, .001) for _ in range(5)]; B = [ball(.014, (0, 0, -9), SW, seg=12) for _ in range(5)]; cam = Cam(50)
    def f(t, D):
        L.rotation_euler.y = .10 * math.sin(t * 4.4 + 1); sh = .012 * math.sin(t * 52) * (1 + ease((t - .2) / .3)); h.location.x = sh; h.rotation_euler = (.0, sh * 2, pi); k = (t - .28) / .75 * 1.7; [setattr(o, 'hide_render', v > k) for o, v in O]; skb(dict(pup=P), t, (.2, 1.2), .0, 1.2 * ease((t - .35) / .15))
        for i, (o, b) in enumerate(zip(S, B)): u = (t * .9 + i * .21) % 1; q = (.27, -.22, .33, -.31, .12)[i]; zz = 1.32 - .42 * u; p_ = (q * (1.05 if i < 4 else 1) + .02 * u, -.30 - .03 * (i == 4), zz + .05 * (i == 4)); b.location = p_; o.location = (p_[0], p_[1], p_[2] + .018)
        cam.put(lerp((.10, -2.5, 1.85), (.0, -2.0, 1.85), ease(t / D)), (0, 0, 1.20), None, .005, t)
    return f
def plates(par, r=.165, col=None):
    """The top of a skull in separate plates; spread() opens the gaps."""
    sd = [(.42, .80, .42), (-.42, .80, .42), (.72, -.12, .68), (-.72, -.12, .68), (0, -.95, .15), (.97, .15, -.20), (-.97, .15, -.20)]; cs = col or ['#ffb0a0', '#ffd08a', '#9ad8ff', '#a8e8a0', '#d8b0ff', '#ffe68a', '#a0ecd8']; sd = [Vector(s).normalized() for s in sd]; n, m = 150, 84; V = []; F = {i: [] for i in range(7)}
    for j in range(m + 1):
        for i in range(n): a, b = 2 * pi * i / n, pi * j / m; V.append(Vector((math.sin(b) * math.cos(a), math.sin(b) * math.sin(a), math.cos(b))))
    for j in range(m):
        for i in range(n):
            q = (j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i); c = sum((V[k] for k in q), Vector()) / 4
            if c.z < -.45 or (c.y > .15 and c.z < .44 and abs(c.x) < .86) or (c.y > .6 and c.z < .44): continue
            d = c + .10 * Vector((noise.noise(c * 9), noise.noise(c * 9 + Vector((5, 0, 0))), noise.noise(c * 9 + Vector((0, 5, 0))))); s = [d.dot(v) for v in sd]; F[max(range(7), key=lambda k: s[k])].append(q)
    O = []
    for k in range(7):
        us = sorted({v for q in F[k] for v in q}); ix = {v: i for i, v in enumerate(us)}; me = bpy.data.meshes.new('plt'); me.from_pydata([(V[v].x * r, V[v].y * r * 1.04, V[v].z * r * .98) for v in us], [], [tuple(ix[v] for v in q) for q in F[k]]); me.materials.append(mat('plt' + cs[k], cs[k], .4, coat=.4, emit=.10)); o = bpy.data.objects.new('plt', me); bpy.context.collection.objects.link(o); o.parent = par; [setattr(p, 'use_smooth', True) for p in me.polygons]; md = o.modifiers.new('s', 'SOLIDIFY'); md.thickness = r * .13; bv = o.modifiers.new('b', 'BEVEL'); bv.width = r * .03; bv.segments = 2; O.append((o, sd[k]))
    return O
def spread(O, g, z0=.19): [setattr(o, 'location', (v.x * g, v.y * g, z0 + v.z * g)) for o, v in O]
def plsk(z=.95, s=2.3):
    """Skull with plates instead of a solid cap."""
    h = empty((0, 0, z)); h.scale = (s,) * 3; h.rotation_euler.z = pi; P = skull(h, bm()); c = [o for o in h.children if o.type == 'MESH'][0]; c.scale = (.95, .95, .95); O = plates(h); return h, P, O
def memory():
    """Soft pink nowhere, for looking back."""
    sky('#ff9ab8', '#ffc8c0', '#fff0dc', .95); sun((.7, 0, .5), 2.8, '#fff4e0', .05); box((12, 12, .05), (0, 1, -.03), mat('mmf', '#ffd8c8', .7, coat=.3)); M = cloud_mat(); [cloud((x, y, z), s, M, i) for i, (x, y, z, s) in enumerate(((-2.0, 4, .4, 1.2), (1.9, 4.6, .5, 1.4), (-1.6, 5.5, 3.2, .8), (1.9, 6, 3.7, .9), (.2, 5.5, .2, 1.3)))]; fill((0, 0, 1.2), 60, -3.4, 2)
def s_baby():
    """All the plates, none of the glue."""
    memory(); h, P, O = plsk(.62, 2.5); b = mat('bbw', '#6ab8ff', .5); pc = empty(parent=h); _torus(.030, .010, (0, .175, .055), mat('pcr', '#ff8ab0', .3, coat=.6), pc, (pi / 2, 0, 0)); ball((.038, .014, .026), (0, .165, .065), mat('pcb', '#6ad0ff', .3, coat=.6), pc, seg=20); cam = Cam(42)
    def f(t, D): k = ease((t - .10) / .25); g = .012 + .022 * k + .050 * ease((t - 1.30) / .45) + .004 * math.sin(t * 6); spread(O, g); h.rotation_euler.z = pi + .55 * math.sin((t - .3) * 1.5); h.location.z = .62 + .04 * math.sin(t * 3); skb(dict(pup=P), t, (.6, 1.7), .4 * math.sin(t * 2), .2); pc.location.z = .004 * math.sin(t * 14); cam.put(lerp((.1, -3.3, 1.75), (.0, -2.8, 2.1), ease(t / D)), (0, 0, 1.12), None, .004, t)
    return f
def s_closed():
    """Click, click, click."""
    memory(); h, P, O = plsk(.62, 2.5); G = glints(16); cam = Cam(42)
    def f(t, D):
        for i, (o, v) in enumerate(O): k = ease((t - .35 - .17 * i) / .22); g = lerp(.084, .0015, k) + .004 * math.sin(t * 6 + i) * (1 - k); o.location = (v.x * g, v.y * g, .19 + v.z * g)
        h.rotation_euler.z = pi + lerp(.50, 0, ease(t / 1.9)); h.location.z = .62 + .04 * math.sin(t * 3); s = 2.5 * (1 + .16 * ease((t - .4) / 1.4) + .05 * math.exp(-max(0, t - 1.75) * 8) * (t > 1.75)); h.scale = (s,) * 3; burst(G, (0, -.5, 1.25), t, 1.78, 1.0, .6); skb(dict(pup=P), t, (1.1, 2.2), 0, .9 * ease((t - 1.8) / .2)); cam.put(lerp((.0, -2.9, 2.1), (.0, -3.1, 2.0), ease(t / D)), (0, 0, 1.14), None, .004, t)
    return f
def s_see():
    """Elementary."""
    office(1.1); p = marrow('wow'); M = magn(1.6); e = empty(); W = mat('bew', '#ffffff', .12, coat=1); ball((.155, .03, .165), (0, 0, 0), W, e, seg=40); I = empty((0, -.03, 0), e); ball((.082, .012, .088), (0, 0, 0), mat('iri', '#4a8a5a', .3, coat=1), I, seg=30); ball((.050, .012, .055), (0, -.008, 0), mat('bek', '#0a0a0e', .05, coat=1), I, seg=26); ball(.018, (.025, -.022, .032), mat('bes', '#ffffff', .2, emit=5), I, seg=12); lid = ball((.160, .034, .17), (0, 0, 0), p['skin'], e, seg=30); G = glints(12); cam = Cam(50)
    def f(t, D): place(p, .05, .5, pi + .04); k = ease((t - .15) / .22); arm(p, 1, lerp(.9, 1.95, k), lerp(.1, -.28, k), lerp(.5, .85, k)); arm(p, 0, .2, .1, .3); p['head'].rotation_euler = (.02, .05, 0); bpy.context.view_layer.update(); c = p['head'].matrix_world @ Vector((-.060, .30, .165)); M.location = c + Vector((.0, -.05, -.32)); M.scale = (1.6,) * 3; M.rotation_euler = (0, 0, 0); e.location = c + Vector((0, -.02, 0)); e.scale = (max(.001, k),) * 3; b = max(0, 1 - abs(t - .62) / .09); lid.scale = (1, 1, max(.01, b)); lid.location = (0, -.012, .165 * (1 - b)); lid.hide_render = b < .05; I.location.x = .03 * math.sin(t * 6) * (t < .9); I.scale = (1 + .25 * ease((t - .85) / .1),) * 3; burst(G, tuple(c), t, .85, .6, .5); cam.put(lerp((.1, -2.7, 1.55), (.06, -1.9, 1.57), ease(t / D)), (.07, .4, 1.53), None, .004, t)
    return f
def s_nobody():
    """Masks off."""
    lineup(); L = hang(2.6, 200, 0, .3); B = [buddy(h, .10, '#f6ecd2', True) for h in (.66, .80, .60)]; expo(.15); G = glints(10); cam = Cam(38)
    def f(t, D):
        L.rotation_euler.y = .10 * math.sin(t * 4)
        for i, (u, x) in enumerate(zip(B, (-.50, .02, .52))): k = ease((t - 1.0 - .12 * i) / .25); u['g'].location = (x, .45 + .1 * (i % 2), .03 * abs(math.sin(t * 8 + i)) * (k > .9)); u['mk'].location = (0, -.02 * k, -.62 * k * k); u['mk'].rotation_euler = (-.9 * k, .5 * k * (1 if i else -1), 0); [setattr(o, 'hide_render', t > 1.0 + .12 * i + .27) for o in u['mk'].children]; barm(u, lerp(1.25, -.5 + .15 * math.sin(t * 7 + i), ease((t - 1.3 - .1 * i) / .2)) + .06 * math.sin(t * 20 + i) * (k < .5)); [setattr(e, 'scale', (1, 1, max(.08, 1 - max(0, 1 - abs(t - .5 - .2 * i) / .09)))) for e in u['ey']]; u['b'].rotation_euler.y = .05 * math.sin(t * 5 + i)
        cam.put(lerp((.15, -3.2, 1.0), (.0, -2.8, .95), ease(t / D)), (.01, .5, .72), None, .004, t)
    return f
def warm(): expo(.12); sky('#1f6ad0', '#3f9ae8', '#8fd0f8', .85); sun((.8, 0, .5), 3.4, '#ffe8c0', .02); box((12, 12, .05), (0, 2, -.03), mat('wmf', '#f0742a', .6, coat=.3)); M = cloud_mat(); [cloud((x, y, z), s, M, i) for i, (x, y, z, s) in enumerate(((-2.2, 7, 2.6, 1.1), (2.0, 8, 3.6, 1.2), (.2, 9, 1.0, 1.6), (-3, 9, 5, 1.3)))]; fill((0, 0, .9), 30, -3.4, 2)
def s_team():
    """High five."""
    warm(); B = [buddy(h, .10, c) for h, c in ((.50, '#fff0c8'), (.58, '#f6ecd2'), (.44, '#ffe8d0'), (.54, '#f6ecd2'))]; G = glints(14, '#fff2b0', .018); cam = Cam(38)
    def f(t, D):
        for i, (u, x, y) in enumerate(zip(B, (-.27, .27, -.62, .64), (.0, .0, .5, .5))): k = ease((t - .05) / .35); j = abs(math.sin(max(0, t - .1) * 7.4 + (i > 1) * .8)) * .34 * (1 if i < 2 else .7); s = 1 if x > 0 else -1; u['g'].location = (x + s * 1.1 * (1 - k), y, j); u['g'].rotation_euler.z = -s * .35 * (i < 2); barm(u, lerp(.2, 1.15, k) + .15 * math.sin(t * 18 + i)); squash(u, 1 + .16 * math.cos(max(0, t - .1) * 14.8) * -.6)
        burst(G, (0, -.1, .78), t, .42, .8, .6); cam.put(lerp((.1, -3.3, .95), (.0, -2.9, .95), ease(t / D)), (0, .2, .66), None, .004 + .015 * math.exp(-max(0, t - .42) * 9) * (t > .42), t)
    return f
def s_grow():
    """Three become one, and a good deal taller."""
    warm(); m = bm(); mid = empty(); tube([(-.24, 0, 0), (0, 0, 0), (.24, 0, 0)], .085, m, mid, [1.05, .95, 1.05]); face_(empty((0, 0, .01), mid), .10, .0); cap = []
    for q in (1, -1): e = empty(); [ball(.105, (q * .03, 0, s * .085), m, e, seg=26) for s in (1, -1)]; ball((.06, .09, .10), (-q * .03, 0, 0), m, e, seg=22); face_(empty((0, 0, .02), e), .085, .035); cap.append((e, q))
    full = buddy(1.18, .125, '#fff4d8'); R = empty((.72, .45, 0)); W = mat('rlr', '#ffdc3a', .5); box((.16, .03, 1.8), (0, 0, .9), W, parent=R, bevel=.01); K = mat('rlk', '#3a3020', .7); [box((.08 if i % 2 else .12, .01, .012), (.02, -.02, .1 * i), K, parent=R) for i in range(1, 18)]; G = glints(16, '#fff2b0', .018); S2 = [buddy(.34, .06, '#ffe8d0') for _ in range(3)]; cam = Cam(36)
    def f(t, D):
        k = ease((t - .55) / .40); j = t > .97; u = t - .97; [setattr(o, 'hide_render', j) for o in mid.children_recursive]; [setattr(o, 'hide_render', j) for e, _ in cap for o in e.children_recursive]; [setattr(o, 'hide_render', not j) for o in full['g'].children_recursive]; g = lerp(.20, .0, k); z = lerp(1.0, .62, k) + .03 * math.sin(t * 6) * (1 - k); mid.location = (-.05, 0, z); mid.rotation_euler.y = .08 * math.sin(t * 9) * (1 - k); [setattr(e, 'location', (-.05 + q * (.30 + g), 0, z + .04 * math.sin(t * 10 + q) * (1 - k))) for e, q in cap]; h = lerp(.55, 1.0, ease(u / 1.0)) * (1 + .10 * math.exp(-max(0, u) * 5) * math.sin(u * 18)) if j else .01; full['g'].location = (-.05, 0, 0); full['g'].scale = (lerp(.8, 1, ease(u / 1.0)),) * 2 + (h,); barm(full, .6 + .35 * math.sin(t * 9)); burst(G, (-.05, -.15, .7), t, .97, .9, .6); [(setattr(b['g'], 'location', (x, y, .10 * abs(math.sin(t * 8 + i)))), barm(b, 1.0)) for i, (b, x, y) in enumerate(zip(S2, (-.72, -.58, .48), (.35, -.15, -.2)))]; cam.put(lerp((.1, -3.6, 1.0), (.0, -3.8, 1.15), ease(t / D)), (.02, .2, .86), None, .004, t)
    return f
def s_bigger():
    """Flex."""
    warm(); u = buddy(1.15, .15, '#fff4d8', pants='#7a3ad0'); S = [buddy(.34, .06, c) for c in ('#ffe8d0', '#f6ecd2', '#fff0c8', '#ffe8d0')]; CF = [box((.04, .004, .025), (0, 0, -9), mat('cf%d' % (i % 4), ('#ff5a6a', '#4ab8ff', '#ffd23a', '#5ad07a')[i % 4], .5, emit=.3)) for i in range(40)]; R = random.Random(4); CP = [(R.uniform(-1.1, 1.1), R.uniform(-.6, 1), R.uniform(0, 1), R.uniform(0, 6)) for _ in CF]; mus = [ball((.055, .05, .050), (q * .10, 0, .075), bm('#fff4d8'), e, seg=18) for e, q in u['a']]; cam = Cam(36)
    def f(t, D): s = abs(math.sin(t * 6.0)); u['g'].location = (0, .1, 0); squash(u, 1 + .05 * math.cos(t * 12)); barm(u, .85 + .30 * s); [setattr(m, 'scale', (1 + .6 * s,) * 3) for m in mus]; u['b'].rotation_euler.y = .09 * math.sin(t * 6); [(setattr(b['g'], 'location', (x, y, .22 * abs(math.sin(t * 7.5 + i * .9)))), barm(b, 1.0 + .3 * math.sin(t * 16 + i))) for i, (b, x, y) in enumerate(zip(S, (-.68, -.48, .48, .70), (.35, -.25, -.25, .35)))]; [(setattr(o, 'location', (x + .1 * math.sin(t * 5 + p), y, 2.5 - 2.5 * ((t * .55 + z) % 1))), setattr(o, 'rotation_euler', (t * 6 + p, t * 5, p))) for o, (x, y, z, p) in zip(CF, CP)]; cam.put(lerp((.15, -3.5, .8), (.0, -3.2, .9), ease(t / D)), (0, .2, .92), None, .005, t)
    return f
def s_thief():
    """Caught at the door frame, one pencil mark at a time."""
    office(.7); F = mat('dfw', '#f4ead8', .6); box((.20, .10, 2.5), (.62, 1.0, 1.25), F, bevel=.02); K = mat('pnc', '#3a3a44', .7); mk = []
    for a, z in (('1', .72), ('5', 1.02), ('10', 1.30), ('15', 1.60), ('20', 1.80)): mk.append((box((.14, .012, .014), (.60, .945, z), K), text('AGE ' + a, .105, (.30, .94, z + .0), mat('agt', '#ffe8b0', .5, emit=.9), (pi / 2, 0, 0), None, .003), z))
    p = skel(1.0, 1.32, False, None, False); hg = empty(parent=p['head']); bowler(hg, '#3a3a4a'); G = glints(12); cam = Cam(36)
    def f(t, D):
        n = min(4, int(max(0, t - .12) / .36)); u = ((t - .12) - .36 * n); k = ease(u / .16) if n else 1; H = (.38, .55, .71, .88, .98); HD = (2.3, 1.95, 1.65, 1.45, 1.32); a = max(0, n - 1); s = lerp(H[a], H[n], k) * (1 + .05 * math.sin(u * 22) * math.exp(-u * 8)); p['root'].scale = (s,) * 3; place(p, -.12, .78, pi, 0); p['head'].scale = (lerp(HD[a], HD[n], k),) * 3; [setattr(o, 'hide_render', n < 4) for o in hg.children_recursive]; [(setattr(b, 'hide_render', i > n), setattr(w, 'hide_render', i > n)) for i, (b, w, z) in enumerate(mk)]; j = ease((t - 1.65) / .2); arm(p, 1, .3, .15, .6); arm(p, 0, lerp(.2, 1.0, j), lerp(.15, .50, j), lerp(.3, .8, j)); arm(p, 1, lerp(.2, 1.0, j), lerp(.15, .50, j), lerp(.3, .8, j)); p['head'].rotation_euler = (.03, .12 * j, 0); skb(p, t, (.9, 1.9), .3, 0); n == 4 and burst(G, (-.12, .4, 1.5), t, 1.58, .8, .5); cam.put(lerp((.15, -3.2, 1.1), (.1, -3.3, 1.2), ease(t / D)), (.10, .8, 1.06), None, .004, t)
    return f
def s_every():
    """Even me."""
    office(.8); p = marrow('wow'); g, x = xray((0, 0, 0), .62); sc = .58; g.scale = (sc,) * 3; x['root'].location.z = -.55; fedora(x['head'], '#cfeaff'); cam = Cam(44)
    def f(t, D): place(p, 0, .55, pi); k = ease(t / .18); [arm(p, i, 1.15, .02, .40) for i in (0, 1)]; h = (hnd(p, 0) + hnd(p, 1)) / 2; g.location = (0, h.y - .10, lerp(.55, .92, k)); p['head'].rotation_euler = (-.25, 0, 0); blink_p(p, t, (.4,)); cam.put(lerp((.05, -2.9, 1.35), (.0, -2.6, 1.35), t / D), (0, .4, 1.25), None, .004, t)
    return f
def s_bill():
    """Itemised."""
    office(); h = desk(0, .0, 1.6); p = marrow('happy'); dlamp(-.62, .15, h); g = empty(); box((.50, .012, .74), (0, 0, 0), mat('cpg', '#fff8ea', .8), parent=g); K = mat('cbt', '#2a2028', .7); text('BILL', .13, (0, -.009, .27), mat('stp#e02a2a', '#e02a2a', .6, emit=.4), (pi / 2, 0, 0), g, .003); [(text(a, .052, (-.21, -.009, z), K, (pi / 2, 0, 0), g, .002, 'LEFT'), text(b, .052, (.21, -.009, z), K, (pi / 2, 0, 0), g, .002, 'RIGHT')) for a, b, z in (('1 DOG', '$5', .12), ('1 SKULL', '$9', .03), ('COFFEE', '$94', -.06))]; box((.42, .004, .008), (0, -.008, -.12), K, parent=g); text('TOTAL: OUCH', .066, (0, -.009, -.21), K, (pi / 2, 0, 0), g, .002); cam = Cam(44)
    def f(t, D): place(p, 0, .66, pi); k = ease((t - .15) / .3); arm(p, 0, lerp(.6, 1.35, k), -.06, .25); arm(p, 1, lerp(.6, 1.35, k), -.06, .25); q = (hnd(p, 0) + hnd(p, 1)) / 2; g.location = (q.x, q.y - .07, q.z - .22); g.rotation_euler = (-.10, .03 * math.sin(t * 6), 0); p['head'].rotation_euler = (.02, .10 * ease((t - .8) / .2), 0); blink_p(p, t, (.9, 1.4)); cam.put(lerp((.05, -2.9, 1.45), (.0, -2.45, 1.40), ease(t / D)), (0, .2, 1.22), None, .004, t)
    return f
def s_arm():
    """Payment in full."""
    office(); p = skel(); q = marrow('wow'); m = bm(); A = empty(); bone((0, 0, 0), (0, 0, .22), .021, m, A); bone((0, 0, .25), (0, 0, .43), .017, m, A); ball((.030, .022, .035), (0, 0, .475), m, A, seg=14); [tube([((i - 1.5) * .016, 0, .49), ((i - 1.5) * .024, 0, .55)], .0085, m, A) for i in range(4)]; LG = empty(); bone((0, 0, 0), (0, 0, .35), .026, m, LG); bone((0, 0, .41), (0, 0, .74), .020, m, LG); ball((.05, .03, .10), (.05, 0, .80), m, LG, (0, .9, 0), 16); [setattr(o, 'hide_render', True) for o in list(p['arms'][1].children_recursive) + list(p['legs'][1].children_recursive)]; cam = Cam(36)
    def f(t, D): b = abs(math.sin(t * 9.0)); place(p, -.38, .35, pi + .30, .12 * b); arm(p, 0, 1.25, -.35, .65); [setattr(o, 'location', (x, -.02, z + .12 * b)) or setattr(o, 'rotation_euler', (0, r, 0)) for o, x, z, r in ((A, -.10, .98, .45), (LG, -.16, .86, .25))]; p['root'].rotation_euler.y = .05 * math.sin(t * 9); p['head'].rotation_euler = (.05, .08 * math.sin(t * 9), 0); skb(p, t, (.5, 1.1)); place(q, .58, .55, pi - .55); k = ease((t - .35) / .2); [arm(q, i, lerp(.2, 1.25, k), lerp(.1, .15, k), lerp(.3, .7, k)) for i in (0, 1)]; q['head'].rotation_euler = (-.05, 0, .1); blink_p(q, t, (.7,)); cam.put(lerp((.15, -3.9, 1.25), (.04, -3.5, 1.25), ease(t / D)), (.06, .4, 1.14), None, .005, t)
    return f
def s_cta():
    """Case closed. Good dog."""
    office(); h = desk(0, .30, 1.7); p = marrow('happy'); q = skel(); d = hound(1.0); sb = board([('SUBSCRIBE', 1.0)], (1.05, .25), (.0, -.16, .46), '#e8202c', 0, .16, '#ffffff', '#ffffff'); S = stampt('CASE CLOSED', (.02, -.55, 1.92), .15, '#e02a2a', 1.22, None, -.10); G = glints(12); ball((.19, .16, .05), (.0, 0, 0), mat('cush', '#d84a4a', .9, sheen=.6), None); cam = Cam(37); cu = bpy.data.objects[bpy.context.collection.objects[-1].name] if False else None
    def f(t, D): place(p, -.36, .90, pi + .10); w = math.sin(t * 9); a = 1 - ease((t - 2.5) / .3) * .0; arm(p, 1, 2.5, -.36 + .25 * w, .2); arm(p, 0, .5, .1, .8); p['head'].rotation_euler = (.03, .08 * math.sin(t * 3), 0); blink_p(p, t, (.6, 1.7, 2.8)); place(q, .42, .92, pi - .12); k = ease((t - 1.35) / .2); arm(q, 0, lerp(.4, 2.5, k), lerp(.1, -.35, k) + .22 * math.sin(t * 9 + 1) * k, .2); arm(q, 1, .5, .1, .8); q['head'].rotation_euler = (.02, -.08 * math.sin(t * 3 + 1), 0); skb(q, t, (.9, 2.1)); d['g'].location = (.04, .26, h + .0); d['g'].scale = (.78,) * 3; hlive(d, t, 1.2, (1.0, 2.4)); d['h'].rotation_euler = (0, .14 * math.sin(t * 4), .1 * math.sin(t * 2)); slam(S, t, 1.20); burst(G, (.02, -.5, 1.9), t, 1.28, .8, .5); sb.rotation_euler.y = .05 * math.exp(-t * 1.5) * math.sin(t * 14); b = math.exp(-max(0, t - 1.29) * 9) * (t > 1.29); cam.put(lerp((.2, -4.2, 1.35), (.0, -3.7, 1.3), ease(t / D)), (.0, .3, 1.10), None, .004 + .025 * b, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
