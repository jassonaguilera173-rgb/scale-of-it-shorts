"""Episode: He Sold the Eiffel Tower. It Wasn't His.  Usage: python eiffel.py SHOT OUT_DIR [first] [last] [step] [--draft]
Paris, 1925. People face +Y at yaw 0 (pi = towards the camera)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from penguin import board, star
FPS = 24
SHOTS = {'gift': 3.4, 'notsale': 2.2, 'paris': 2.25, 'reads': 3.15, 'rust': 2.35, 'idea': 1.6, 'print': 3.05, 'invite': 2.4, 'meeting': 2.25, 'reveal': 1.9, 'sale': 1.05, 'shh': 1.5, 'bite': 1.15, 'pays': 1.25, 'bribe': 1.35, 'train': 1.9, 'wait': 3.0, 'shame': 3.05, 'return': 1.45, 'again': 1.9, 'walk': 2.8, 'cta': 4.6}
FAST = {'train', 'return', 'notsale', 'sale', 'pays'}
# ---------- the tower ----------
def struts(items, m, parent=None):
    """Square bars (a, b, half width) as one mesh."""
    V, F = [], []
    for a, b, r in items:
        a, b = Vector(a), Vector(b); d = (b - a).normalized(); u = d.orthogonal().normalized(); w = d.cross(u); k = len(V); V += [tuple(p + (u * x + w * y) * r) for p in (a, b) for x, y in ((1, 1), (-1, 1), (-1, -1), (1, -1))]; F += [(k, k + 1, k + 5, k + 4), (k + 1, k + 2, k + 6, k + 5), (k + 2, k + 3, k + 7, k + 6), (k + 3, k, k + 4, k + 7), (k + 3, k + 2, k + 1, k), (k + 4, k + 5, k + 6, k + 7)]
    me = bpy.data.meshes.new('struts'); me.from_pydata(V, [], F); me.materials.append(m); o = bpy.data.objects.new('struts', me); bpy.context.collection.objects.link(o); o.parent = parent; return o
def tower(h=1.0, parent=None, n=26, col='#9a6a42', thick=1.0):
    """Eiffel Tower, h tall, feet on z = 0."""
    g = empty(parent=parent, name='tower'); g.scale = (h,) * 3; M = mat('iron' + col, col, .55, .25, vary=.12, bump_scale=8); W = lambda z: .004 + .186 * math.exp(-z * 4.1) * (1 - z * .6); L = lambda z: max(.0, .078 * (1 - z / .56)); S = []; zs = [.56 * (i / 14) for i in range(15)]; q = .0042 * thick
    for sx in (1, -1):
        for sy in (1, -1):
            P = lambda z: [(sx * (W(z) - a * L(z)), sy * (W(z) - b * L(z)), z) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]
            for z0, z1 in zip(zs, zs[1:]):
                A, B = P(z0), P(z1); S += [(A[i], B[i], q) for i in range(4)]
                if z0 < .5: S += [(A[i], B[(i + 1) % 4], q * .5) for i in range(4)] + [(A[(i + 1) % 4], B[i], q * .5) for i in range(4)] + [(B[i], B[(i + 1) % 4], q * .5) for i in range(4)]
    zs = [.56 + .36 * i / 12 for i in range(13)]
    for z0, z1 in zip(zs, zs[1:]): A, B = [[(sx * W(z), sy * W(z), z) for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1))] for z in (z0, z1)]; S += [(A[i], B[i], q * .8) for i in range(4)] + [(A[i], B[(i + 1) % 4], q * .5) for i in range(4)] + [(A[(i + 1) % 4], B[i], q * .5) for i in range(4)]
    for side in range(4):       # arches
        for r in (0, .012):
            pts = [((.108 - r) * math.cos(a), (.108 - r) * math.sin(a) * .95 + .045) for a in [pi * i / 18 for i in range(19)]]; T = lambda x, z: {0: (x, -W(z) + .004, z), 1: (x, W(z) - .004, z), 2: (-W(z) + .004, x, z), 3: (W(z) - .004, x, z)}[side]; S += [(T(*a), T(*b), q * .8) for a, b in zip(pts, pts[1:])]
    struts(S, M, g); [box((2 * W(z) + e, 2 * W(z) + e, t), (0, 0, z), M, parent=g) for z, e, t in ((.175, .03, .016), (.190, .018, .010), (.375, .02, .012), (.388, .01, .008), (.92, .016, .012))]; cyl(.007, .05, (0, 0, .945), M, .006, g); cyl(.0022, .05, (0, 0, .985), M, parent=g); [box((.07, .07, .016), (sx * .151, sy * .151, .006), mat('tbase', '#d8cdb8', .9), parent=g) for sx in (1, -1) for sy in (1, -1)]; return g
# ---------- people ----------
def suit(p, shirt='#fbfaf4', tie='#d8282c', bow=True, vest=None):
    """White shirt front, lapels and a tie."""
    b = p['body']; W = mat('sfr', shirt, .7); o = blob([((0, .088, .40), (.055, .036, .10)), ((0, .100, .30), (.035, .026, .09))], .010, 3, 'sfr'); o.data.materials.append(W); o.parent = b; T = mat('tie' + tie, tie, .5, sheen=.5)
    if bow: [ball((.036, .016, .024), (s * .034, .120, .500), T, b, (0, s * .3, 0), 16) for s in (1, -1)]; ball(.013, (0, .126, .500), T, b, seg=10)
    else: o = blob([((0, .126, .49), (.018, .014, .018)), ((0, .136, .40), (.020, .012, .07)), ((0, .134, .33), (.026, .012, .04))], .007, 3, 'tie'); o.data.materials.append(T); o.parent = b
    return p
def tophat(p, col='#1c1f2c', band='#d8282c', h=.22): g = empty((0, -.012, .262), p['head']); K = mat('th' + col, col, .4, sheen=.5, coat=.2); cyl(.168, h, (0, 0, h / 2), K, .178, g); cyl(.262, .014, (0, 0, .004), K, parent=g).scale = (1, 1.05, 1); cyl(.172, .045, (0, 0, .034), mat('thb' + band, band, .6), parent=g); g.rotation_euler = (.0, .06, 0); return g
def bowler(p, col='#5a3f2e'): h = p['head']; K = mat('bw' + col, col, .6, sheen=.5); ball((.178, .186, .165), (0, -.008, .250), K, h, seg=32); cyl(.235, .016, (0, 0, .245), K, parent=h).scale = (1, 1.08, 1); cyl(.181, .035, (0, -.005, .270), mat('bwb', '#2a1c14', .7), parent=h)
def flatcap(p, col='#7a7468'): h = p['head']; K = mat('fc' + col, col, .9, bump=.4, bump_scale=70); ball((.185, .195, .09), (0, .005, .275), K, h, seg=28); ball((.11, .09, .014), (0, .175, .255), K, h, (-.2, 0, 0), 20)
def lustig(face='happy', hat=True): p = person(skin='#f0c6a0', hair='#15100e', shirt='#2f3a63', pants='#2f3a63', shoes='#15131a', style='short', face=face, scale=1.0, head=1.28, stache='#15100e'); lids(p); stand(p); suit(p); p['hat'] = tophat(p) if hat else None; return p
def buyer(face='happy', **k): p = person(**{**dict(skin='#e8a888', hair='#8a5a38', shirt='#8a6a3a', pants='#6a5030', shoes='#2a1c14', style='short', face=face, scale=.90, head=1.42, stache='#8a5a38'), **k}); lids(p); stand(p); suit(p, tie='#2f8f6a', bow=False); bowler(p); o = blob([((0, .05, .14), (.155, .12, .15))], .014, 4, 'belly'); o.data.materials.append(p['shirt']); o.parent = p['body']; return p
DL = (dict(skin='#e0a882', hair='#3a2418', shirt='#4a7a5a', stache='#3a2418'), dict(skin='#8a5636', hair='#1a1210', shirt='#a8503a'), dict(skin='#f0c6a4', hair='#c8c4bc', shirt='#5a6a8a', stache='#c8c4bc', glasses=True), dict(skin='#c98a62', hair='#1a1210', shirt='#7a5a8a'), dict(skin='#e8b894', hair='#a8502c', shirt='#3f7f8f', stache='#a8502c'))
def dealer(i, face='happy'): p = person(**{**dict(pants='#4a4440', shoes='#1c1814', style='short', face=face, scale=.97, head=1.3, collar='#fbfaf4'), **DL[i % 5]}); lids(p); stand(p); (flatcap(p, ('#7a7468', '#5a4a3a', '#8a7a5a')[i % 3]) if i % 2 == 0 else bowler(p, ('#3a3a44', '#5a3f2e')[i // 2 % 2])); return p
def place(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw
def hnd(p, i, d=.27): bpy.context.view_layer.update(); return p['elbows'][i].matrix_world @ Vector((0, .01, -d))
# ---------- places ----------
def fill(at, e, dy=-4, size=2.0, c='#fff0dc'): x, y, z = at; area((x - 1.9, y + dy, z + 1.7), at, size, e, c)
def haus(x, y, yaw=0, w=9, h=11, seed=0):
    """Cream Paris apartment block with a grey mansard roof; the front faces -Y at yaw 0."""
    g = empty((x, y, 0)); g.rotation_euler.z = yaw; R = random.Random(seed); C_ = mat('hs%d' % (seed % 3), ('#f0e2c4', '#ead6b4', '#f6ead2')[seed % 3], .85, vary=.08, bump=.1, bump_scale=3); RF = mat('hrf', '#6f7f96', .5, .2); WN = mat('hwn', '#4a6a8c', .15, coat=.8); SH = mat('hsh', '#fbfaf2', .6); IR = mat('hir', '#2a3038', .5); box((w, 7, h), (0, 3.5, h / 2), C_, parent=g); o = box((w, 6.6, 2.2), (0, 3.5, h + 1.1), RF, parent=g); box((w + .3, 7.3, .3), (0, 3.5, h), SH, parent=g); n = int(w / 1.8); wi, fr, rl = [], [], []
    for k in range(int((h - 3.4) / 2.5) + 1):
        for i in range(n): X = (i - (n - 1) / 2) * 1.75; Z = 4.6 + k * 2.5; wi.append(((.82, .1, 1.5), (X, -.02, Z))); fr += [((1.06, .12, .14), (X, -.03, Z + .84)), ((.10, .12, 1.6), (X - .48, -.03, Z)), ((.10, .12, 1.6), (X + .48, -.03, Z)), ((.04, .13, 1.5), (X, -.03, Z))]; rl += [((1.1, .06, .05), (X, -.24, Z - .42)), ((1.1, .3, .05), (X, -.12, Z - .80))] + [((.03, .03, .36), (X + (q - 3) * .17, -.24, Z - .60)) for q in range(7)]
    boxes(wi + [((.9, .1, 1.2), ((i - (n - 1) / 2) * 1.75, .15, h + 1.1)) for i in range(n)], WN, g); boxes(fr, SH, g); boxes(rl, IR, g); box((w, .12, 2.2), (0, -.02, 1.6), mat('shop%d' % (seed % 4), ('#2f7f5a', '#b8402e', '#2f5f9a', '#c88a2a')[seed % 4], .5), parent=g); boxes([((1.5, .14, 1.5), ((i - (n - 1) / 2) * 1.75, -.04, 1.4)) for i in range(n)], mat('shw', '#ffe6a8', .3, emit=.5), g); S = [mat('aw0', '#fbf6ea', .8), mat('aw%d_' % (seed % 4), ('#2f7f5a', '#b8402e', '#2f5f9a', '#c88a2a')[seed % 4], .8)]; [box((w / 12, 1.1, .05), ((i - 5.5) * w / 12, -.55, 2.75), S[i % 2], (.38, 0, 0), g) for i in range(12)]; return g
def paris(light='day', houses=True, ty=70, th=46, tx=0):
    c = dict(day=('#2f7fd8', '#8cc4f2', '#f4ead8'), gold=('#4f78c0', '#ffb98a', '#ffe0b0'), dusk=('#1c2a5c', '#5a5a9a', '#f0a078'))[light]; sky(*c, dict(day=.95, gold=.95, dusk=.8)[light], stars=light == 'dusk'); sun(dict(day=(.80, 0, .6), gold=(1.15, 0, .9), dusk=(1.3, 0, .9))[light], dict(day=4.6, gold=4.3, dusk=1.2)[light], dict(day='#fff0d0', gold='#ffbe78', dusk='#ff9a70')[light], .012); box((260, 300, .1), (0, 100, -.06), mat('pv', '#d8c8a8', .85, bump=.5, bump_scale=6, vary=.16)); T = tower(th); T.location = (tx, ty, 0); G = mat('pgr', '#6fb24a', .95, bump=.9, bump_scale=3, vary=.3); [box((9, 48, .06), (s * 8.5, 40, .0), G) for s in (1, -1)]; forest([(s * (13.5 + 3 * (i % 2)), 18 + i * 5.5, 0) for s in (1, -1) for i in range(9)], 5.5, ('#4f9a34', '#6ab83e', '#5aa83a'))
    if houses: [haus(s * 13.0, 9 + i * 9.5, s * -pi / 2, 9, 11 + (i % 2), i + (s > 0) * 2) for s in (1, -1) for i in range(2)]
    return T
def oldcar(col='#c8302e'):
    """1920s car, nose towards -Y, 3.6 long."""
    g = empty(); P, K = mat('oc' + col, col, .25, coat=.8), mat('ock', '#1a1a1e', .5); C_ = mat('occ', '#ffe0a0', .2, .9); box((.78, 1.25, .52), (0, -.85, .82), P, parent=g, bevel=.08); box((1.28, 1.5, .62), (0, .45, .86), P, parent=g, bevel=.08); box((1.22, 1.35, .62), (0, .5, 1.45), mat('ocw', '#9fd0e8', .1, coat=1), parent=g, bevel=.03); box((1.34, 1.6, .09), (0, .5, 1.82), K, parent=g, bevel=.03); [box((.05, .05, .7), (x, y, 1.46), P, parent=g) for x in (-.62, .62) for y in (-.18, .5, 1.17)]; box((.66, .06, .56), (0, -1.50, .84), C_, parent=g, bevel=.02); [ball((.13, .10, .13), (s * .40, -1.52, .98), mat('ocl', '#fff6d0', .2, emit=2), g, seg=20) for s in (1, -1)]
    for x in (-.68, .68):
        for y in (-1.05, 1.0): cyl(.40, .13, (x, y, .40), K, parent=g, rot=(0, pi / 2, 0)); cyl(.27, .14, (x, y, .40), mat('ocs', '#f4ead0', .5), parent=g, rot=(0, pi / 2, 0)); cyl(.07, .17, (x, y, .40), C_, parent=g, rot=(0, pi / 2, 0)); tube([(x, y - .55, .52), (x, y - .30, .84), (x, y + .30, .84), (x, y + .60, .50)], .055, K, g)
    return g
def cafe(x=0, y=0, col='#ffffff'): M = mat('cft', col, .35, coat=.4); I = mat('cfi', '#2a3038', .4, .5); cyl(.36, .03, (x, y, .74), M); cyl(.025, .72, (x, y, .37), I); cyl(.20, .03, (x, y, .02), I); g = mug(None, '#ffffff'); g.location = (x + .17, y - .08, .805); g.scale = (.85,) * 3; return g
def chairp(x, y, yaw=0): g = empty((x, y, 0)); g.rotation_euler.z = yaw; W = mat('chw', '#a8642c', .5, coat=.3); cyl(.21, .035, (0, 0, .47), W, parent=g); [cyl(.016, .46, (.15 * a, .15 * b, .23), W, parent=g) for a in (1, -1) for b in (1, -1)]; tube([(-.17, .16, .48), (-.18, .22, .85), (0, .24, 1.0), (.18, .22, .85), (.17, .16, .48)], .018, W, g); return g
def newspaper(head, sub=None, pic=None):
    """Open newspaper, about .78 by .60, printed side towards -Y."""
    g = empty(name='paper'); P = mat('npp', '#f6f0de', .85); K = mat('npk', '#2a2622', .8); [box((.39, .006, .56), (s * .195, 0, 0), P, (0, 0, s * -.06), g) for s in (1, -1)]; text('LE JOURNAL', .055, (0, -.020, .235), K, (pi / 2, 0, 0), g, .001); box((.70, .004, .006), (0, -.018, .20), K, parent=g); hs = head if isinstance(head, tuple) else (head,); [text(s, .088 if len(s) < 13 else .074, (0, -.020, .145 - i * .085), K, (pi / 2, 0, 0), g, .001) for i, s in enumerate(hs)]; [box((.15, .003, .008), (-.27 + c_ * .18, -.016, -.06 - r * .024), mat('npl', '#9a9488', .9), parent=g) for c_ in range(4) for r in range(9) if not (pic and c_ in (1, 2))]
    if pic: box((.30, .003, .24), (0, -.014, -.15), mat('npi', '#d8d0bc', .9), parent=g); t = tower(.22, g, col='#4a4640', thick=1.6); t.location = (0, -.03, -.265); t.scale = (.22, .03, .22)
    return g
def hold(p, o, d=.42, z=1.08, up=1.15, bend=.45, out=-.08): x, y, _ = p['root'].location; yaw = p['root'].rotation_euler.z; o.location = (x - d * math.sin(yaw), y + d * math.cos(yaw), z + p['root'].location.z); o.rotation_euler = (0, 0, yaw - pi); [arm(p, i, up, out, bend) for i in (0, 1)]
def salon(model=True):
    """Hotel meeting room: red wallpaper, panels, chandelier, long table, a window with the tower at dusk."""
    sky('#1c2a5c', '#5a5a9a', '#f0a078', .8); box((9, .1, 5.4), (0, 2.6, 2.7), mat('slw', '#9a2f3a', .8, bump=.2, bump_scale=16)); W = mat('slp', '#7a4a28', .45, bump=.25, bump_scale=5, coat=.3, vary=.15); box((9, .16, 1.0), (0, 2.55, .5), W); [box((.95, .06, .7), (-3.6 + i * 1.2, 2.46, .5), W, bevel=.03) for i in range(7)]; box((9, 9, .1), (0, -.5, -.05), checker('slf', '#c89a5a', '#8a5a34', 2, .25, .4)); G = mat('pgold', '#ffc93a', .25, .7, coat=.4, emit=.15); box((1.7, .10, 2.0), (0, 2.55, 2.35), G, bevel=.02); box((1.52, .12, 1.82), (0, 2.54, 2.35), mat('slk', '#e89a78', .9, emit=.75)); t = tower(1.55, None, col='#4a3a4a', thick=1.5); t.location = (0, 2.46, 1.46); t.scale = (1.55, .05, 1.55); [box((.04, .14, 1.84), (x, 2.53, 2.35), G) for x in (0,)]; box((1.54, .14, .04), (0, 2.53, 2.55), G); CU = mat('slc', '#b8893a', .8, sheen=.6); [tube([(s * 1.02, 2.42, 3.45), (s * 1.06, 2.40, 2.3), (s * .98, 2.42, 1.15)], .16, CU, None, [1, .8, 1.15]) for s in (1, -1)]
    CH = empty((0, .5, 3.35)); _torus(.46, .025, (0, 0, 0), G, CH); cyl(.02, 1.2, (0, 0, .6), G, parent=CH); [(cyl(.022, .11, (.46 * math.cos(a), .46 * math.sin(a), .07), mat('cndl', '#fffaf0', .6), parent=CH), ball((.020, .020, .036), (.46 * math.cos(a), .46 * math.sin(a), .155), mat('flm', '#ffd27a', .4, emit=16), CH, seg=10)) for a in [i * pi / 4 for i in range(8)]]; area((0, .0, 3.2), (0, .4, .9), 1.3, 230, '#ffdca8'); area((-2.2, -3.4, 2.4), (0, .4, 1.2), 1.7, 240, '#ffe8cc'); D = mat('slt', '#8a4a28', .3, bump=.2, bump_scale=5, coat=.5, vary=.15); box((2.5, 1.0, .07), (0, .35, .78), D, bevel=.02); [cyl(.05, .76, (x, y, .38), D) for x in (-1.1, 1.1) for y in (0, .7)]; cyl(.5, .006, (0, .3, .82), mat('doily', '#f6efe0', .9))
    if model: m = tower(.95, None, col='#b8803e', thick=1.3); m.location = (0, .3, .822); return m
def round_(n=5, face='happy', off=0, x=(-1.15, 1.15, -1.5, 1.5, .78), y=(.55, .55, 1.35, 1.35, 1.45)): L = [dealer(i + off, face) for i in range(n)]; [place(p, x[i], y[i], pi + (.55 if x[i] < 0 else -.55)) for i, p in enumerate(L)]; return L
def note(par, loc, rot=(0, 0, 0), n=1, col='#8fc89a'): N = mat('fr' + col, col, .8); B = mat('frb', '#f8f0d8', .8); g = empty(loc, par); g.rotation_euler = rot; [box((.20, .10, .035 * n), (0, 0, .0175 * n), N, parent=g, bevel=.004), box((.05, .104, .036 * n + .002), (0, 0, .0175 * n), B, parent=g)]; return g
# ---------- shots ----------
def bow(par, s=1.0, col='#e8222c'):
    g = empty(parent=par); g.scale = (s,) * 3; R_ = mat('rib', col, .35, coat=.5, sheen=.3); [(ball((.42, .16, .26), (q * .42, 0, .08), R_, g, (0, q * -.3, 0), 28), ball((.10, .05, .42), (q * .24, -.02, -.42), R_, g, (0, q * -.45, 0), 20)) for q in (1, -1)]; ball((.15, .16, .15), (0, -.06, 0), R_, g, seg=24); return g
def receipt(): return board([('SOLD', 1.0), ('1 TOWER', .62)], (.62, .44), (0, 0, 0), '#fff8e4', 0, .18, '#c8202c', '#c8202c')
def s_gift():
    """A proud new owner. The tower wears a bow."""
    T = paris(houses=False, ty=44, th=40); b = bow(None, 7.5); b.location = (0, 37, 9.5); RB = mat('rib', '#e8222c', .35, coat=.5, sheen=.3); [box((15 + .6, .3, 1.1), (0, 44 - 6.6, 8.7), RB)]; p = buyer(); place(p, -.20, 0, pi); rc = receipt(); rc.scale = (.72,) * 3; R = random.Random(8); CF = []
    for i in range(90): c = R.choice(('#ff4a5a', '#ffd21f', '#3fb0ff', '#4fd06a', '#ff8ad0')); o = box((.045, .004, .032), (0, 0, -9), mat('cf' + c, c, .5, emit=.3)); CF.append((o, R.uniform(-1.6, 1.6), R.uniform(-1.2, 2), R.uniform(0, 1), R.uniform(0, 6)))
    fill((0, 0, 1.2), 150, -3.2); cam = Cam(33)
    def f(t, D):
        j = abs(math.sin(t * 6)); k = ease((t - 1.0) / .25); p['root'].location.z = .05 * j; arm(p, 1, lerp(2.6, 1.45, k), lerp(-.35, -.15, k), .25); arm(p, 0, 2.65 + .2 * math.sin(t * 12), -.4, .2); h = hnd(p, 1); rc.location = h + Vector((lerp(.05, .26, k), -.06, lerp(.20, .02, k))); rc.rotation_euler = (0, .08 * math.sin(t * 7), 0); p['head'].rotation_euler = (.05, .08 * math.sin(t * 6), 0); blink_p(p, t, (.8, 2.2))
        for o, x, y, q, a in CF: u = (t * .36 + q) % 1; o.location = (x + .15 * math.sin(t * 5 + a), y, 3.4 * (1 - u)); o.rotation_euler = (t * 6 + a, t * 4, a)
        cam.put(lerp((.3, -3.6, 1.15), (.1, -5.0, 1.0), ease(t / D)), lerp((.0, 0, 1.3), (0, 4, 2.35), ease(t / D)), (0, 0, 1.3), .007, t)
    return f
def s_notsale():
    """A sign comes down. It was never for sale."""
    T = paris(houses=False, ty=44, th=40); p = buyer('sad'); place(p, -.50, 0, pi); g = board([('NOT', 1.0), ('FOR SALE', .72)], (1.15, .82), (0, 0, 0), '#e8322c', 0, .31); W = mat('zpo', '#8a6240', .8); [cyl(.035, 1.1, (x, .05, -.9), W, parent=g) for x in (-.35, .35)]; m = soft('#e8d8b8', .6, .3); DU = [nosh(ball(.14, (0, 0, -9), m, seg=14)) for _ in range(8)]; rc = receipt(); rc.scale = (.66,) * 3; fill((0, 0, 1.2), 150, -3.2); cam = Cam(33)
    def f(t, D):
        d = max(0, min(1, (t - .42) / .22)); b = max(0, t - .64); g.location = (.52, -.10, lerp(4.2, 1.42, d * d)); g.rotation_euler = (0, .10 * math.exp(-b * 6) * math.sin(b * 30) * (b > 0), -.12); k = ease((t - .75) / .2); p['root'].location.z = .10 * math.sin(pi * min(1, b / .2)) * (b > 0)
        for i, o in enumerate(DU): a = i * pi / 4; o.location = (.52 + math.cos(a) * (.25 + .8 * b), -.1 + .4 * math.sin(a) * (.3 + b), .10) if 0 < b < .6 else (0, 0, -9); o.scale = (max(.01, 1 - b / .6) * 1.3,) * 3
        arm(p, 0, lerp(.2, .15, k), .1, .2); arm(p, 1, lerp(1.45, .35, k), -.1, lerp(.25, .2, k)); h = hnd(p, 1); rc.location = h + Vector((.05, -.10, -.12 * k)); rc.rotation_euler = (0, .5 * k, 0); p['head'].rotation_euler = (lerp(.1, -.22, ease((t - 1.3) / .3)), 0, .55 * k * (1 - ease((t - 1.3) / .3))); blink_p(p, t, (.3, 1.2, 1.9)); cam.put(lerp((.2, -4.5, 1.15), (.1, -4.0, 1.15), ease(t / D)), (0, .4, 1.42), (0, 0, 1.3), .006 + .05 * math.exp(-b * 9) * (b > 0), t)
    return f
def s_paris():
    """Paris, 1925."""
    paris(ty=60, th=46); c1, c2 = oldcar(), oldcar('#2f6fa8'); P = [dealer(1), dealer(3), lustig()]; fill((0, 0, 1.4), 330, -5, 3); cam = Cam(30)
    def f(t, D):
        c1.location = (2.3, 9 - 4.6 * t, .0); c2.location = (-2.5, 3 + 3.6 * t, 0); c2.rotation_euler.z = pi
        for i, p in enumerate(P): s = (1, -1, 1)[i]; dz = walk(p, t + i * .3, 1.9, .42); place(p, (-3.9 + 1.0 * t, 3.7 - 1.0 * t, -2.2 + 1.1 * t)[i], (2.5, 3.0, -1.0)[i], -s * pi / 2, dz)
        cam.put(lerp((.3, -11, 5.2), (.1, -8.2, 1.9), ease(t / D)), lerp((0, 20, 9), (0, 20, 8.2), ease(t / D)), None, .008, t)
    return f
def s_reads():
    """A newspaper comes down; two very interested eyes come up."""
    paris(ty=60, th=40, tx=-5); cafe(.50, -.30); p = lustig(); chairp(0, .12); place(p, 0, .08, pi, -.38); sit(p); n = newspaper(('TOWER COSTS', 'A FORTUNE!'), None, False); fill((0, -.3, 1.0), 140, -3); cam = Cam(36)
    def f(t, D):
        k = ease((t - 1.35) / .45); hold(p, n, .46, lerp(1.50, 1.13, k), lerp(1.50, .88, k), .35); n.rotation_euler = (lerp(0, -.30, k), .012 * math.sin(t * 9), 0); p['head'].rotation_euler = (lerp(-.1, .04, k), 0, .0); u = ease((t - 2.15) / .2); blink_p(p, t, (1.9, 2.1, 2.9)); [setattr(p['hat'].rotation_euler, 'x', .12 * u)]; p['head'].rotation_euler.z = .22 * u; cam.put(lerp((.2, -2.5, 1.45), (.1, -2.75, 1.35), ease(t / D)), lerp((0, 0, 1.42), (0, 0, 1.28), ease(t / D)), (0, -.3, 1.3), .005, t)
    return f
def s_rust():
    """Painters hang on the tower while the money pours out."""
    paris(houses=False, ty=14, th=13.5); L = []; PB = mat('pbk', '#aab4bc', .3, .7)
    for i, (x, y, z) in enumerate(((-.95, 12.1, 3.45), (1.05, 12.05, 4.05), (.10, 12.6, 5.4))): p = dealer((1, 0, 3)[i]); p['root'].scale = (.52,) * 3; place(p, x, y - .55, 0, z); cyl(.012, 8, (x - .12, y - .6, z + 4.6), mat('rpe', '#e8d8b0', .8)); cyl(.012, 8, (x + .12, y - .6, z + 4.6), mat('rpe', '#e8d8b0', .8)); box((.5, .22, .05), (x, y - .6, z - .02), mat('zpo', '#8a6240', .8)); br = empty(parent=p['elbows'][0]); box((.10, .05, .16), (0, .0, -.38), mat('ldr', '#d8a05a', .6), parent=br); box((.15, .06, .10), (0, 0, -.50), mat('pnt', '#c87838', .5), parent=br); L.append(p)
    CN = mat('coin', '#ffcf3a', .2, .85, coat=.5, emit=.2); R = random.Random(3); CO = [(cyl(.17, .04, (0, 0, -9), CN), R.uniform(-1, 1), R.uniform(0, 1), R.uniform(0, 6)) for _ in range(80)]; pile = [cyl(.17, .05, (R.gauss(0, 1.5), 10.0 + R.gauss(0, .5), .05 + .05 * (i % 6)), CN, rot=(R.uniform(-.3, .3), R.uniform(-.3, .3), 0)) for i in range(120)]; cam = Cam(33)
    def f(t, D):
        for i, p in enumerate(L): arm(p, 0, 1.9 + .5 * math.sin(t * 9 + i * 2), .0, .2); arm(p, 1, .6, .2, .6); p['head'].rotation_euler = (.2, 0, 0)
        for o, x, q, a in CO: u = (t * .8 + q) % 1; o.location = (x * (.5 + 2.1 * u), 11.3 - 1.2 * u, 5.0 * (1 - u * u) + .1); o.rotation_euler = (t * 7 + a, t * 5, a)
        cam.put(lerp((.5, .5, 1.3), (.2, -.8, 1.6), ease(t / D)), lerp((0, 13, 3.8), (0, 13, 4.9), ease(t / D)), None, .008, t)
    return f
def s_idea():
    """A light bulb."""
    paris(ty=60, th=40, tx=-5); cafe(.50, -.30); p = lustig(); chairp(0, .12); place(p, 0, .08, pi, -.38); sit(p); n = newspaper(('TOWER COSTS', 'A FORTUNE!'), None, False); B = empty(); bm = mat('blb', '#ffe680', .15, coat=1, emit=1); o = lathe([(0, .17), (.07, .15), (.10, .08), (.085, .0), (.045, -.06), (.04, -.09), (0, -.09)], bm, parent=B); cyl(.042, .07, (0, 0, -.125), mat('blc', '#b8c0c8', .3, .9), parent=B); RY = [nosh(tube([(.16 * math.cos(a), 0, .05 + .16 * math.sin(a)), (.23 * math.cos(a), 0, .05 + .23 * math.sin(a))], .011, mat('ray', '#ffe14a', .4, emit=4), B)) for a in [pi * i / 6 for i in range(-1, 8)]]; PL = pt((0, -.2, 2.2), 0, '#ffe08a', .2); fill((0, -.3, 1.0), 130, -3); cam = Cam(40)
    def f(t, D): k = ease((t - .35) / .14); hold(p, n, .44, 1.0, .95, .35); n.rotation_euler = (-.5, 0, 0); arm(p, 0, lerp(.95, 2.3, k), lerp(-.08, -.30, k), lerp(.35, .9, k)); B.location = (.0, -.05, 2.16 + .02 * math.sin(t * 5)); B.scale = (max(.001, k * (1 + .3 * math.exp(-max(0, t - .5) * 9) * math.sin(t * 30))),) * 3; em(bm, 1 + 9 * k); PL.data.energy = 40 * k; [setattr(r, 'hide_render', t < .5 or (int(t * 8) + i) % 4 == 0) for i, r in enumerate(RY)]; p['head'].rotation_euler = (lerp(-.15, .12, k), .12 * k, 0); blink_p(p, t, (.25, 1.1)); cam.put(lerp((.1, -2.6, 1.45), (.05, -2.35, 1.5), ease(t / D)), (0, 0, 1.48), None, .005, t)
    return f
def card(s=1.0):
    g = empty(name='card'); g.scale = (s,) * 3; box((.78, .012, .50), (0, 0, 0), mat('cdp', '#fffaf0', .6), parent=g, bevel=.02); box((.78, .014, .10), (0, -.002, .20), mat('cdb', '#1f3f8a', .5), parent=g, bevel=.01); W = mat('wht', '#ffffff', .4, emit=.8); K = mat('npk', '#2a2622', .8); text('MINISTRY', .070, (0, -.011, .20), W, (pi / 2, 0, 0), g, .001); text('DEPUTY', .068, (.13, -.009, .08), K, (pi / 2, 0, 0), g, .001); text('DIRECTOR', .068, (.13, -.009, .0), K, (pi / 2, 0, 0), g, .001); text('V. LUSTIG', .046, (.13, -.009, -.10), K, (pi / 2, 0, 0), g, .001); box((.24, .006, .30), (-.24, -.008, -.03), mat('cdk', '#bcd4ec', .7), parent=g); ball((.055, .01, .065), (-.24, -.014, .0), mat('cdf', '#f0c6a0', .6), g, seg=20); box((.10, .012, .09), (-.24, -.012, .09), mat('cdh', '#1c1f2c', .5), parent=g); box((.15, .012, .014), (-.24, -.013, .046), mat('cdh', '#1c1f2c', .5), parent=g); ball((.10, .008, .06), (-.24, -.010, -.13), mat('cds', '#2f3a63', .6), g, seg=20); return g
def s_print():
    """A small printing press stamps out an important job."""
    sky(*NIGHT, .7); box((7, .1, 4.5), (0, 1.9, 2.2), mat('pw1', '#3f5f6a', .9, bump=.2, bump_scale=12)); box((7, 6, .1), (0, 0, -.05), mat('pf1', '#8a5a34', .6, bump=.3, bump_scale=5, vary=.2)); D = mat('odesk', '#a8703c', .4, bump=.25, bump_scale=6, vary=.15, coat=.3); box((2.3, .95, .07), (0, 0, .80), D, bevel=.02); [box((.1, .1, .78), (x, y, .39), D) for x in (-1.05, 1.05) for y in (-.4, .4)]; area((-1.6, -2.6, 2.7), (0, 0, 1.1), 1.3, 120, '#ffe2b0'); area((1.9, -1.4, 2.0), (0, .2, 1.1), .9, 30, '#a8c8ff'); I = mat('prs', '#2f7f6a', .35, .2, coat=.5); G = mat('pgold', '#ffc93a', .25, .7, coat=.4, emit=.15); g = empty((-.38, .12, .835)); box((.95, .62, .10), (0, 0, .05), I, parent=g, bevel=.03); [box((.10, .16, .80), (x, .10, .48), I, parent=g, bevel=.02) for x in (-.42, .42)]; box((.98, .20, .14), (0, .10, .90), I, parent=g, bevel=.04); pl = empty(parent=g); box((.74, .42, .08), (0, 0, 0), mat('prk', '#3a424c', .4, .6), parent=pl, bevel=.02); cyl(.05, .42, (0, .10, .22), G, parent=pl); wh = empty((0, -.03, .95), g); [(tube([(-.34 * math.cos(a), 0, -.34 * math.sin(a)), (.34 * math.cos(a), 0, .34 * math.sin(a))], .018, G, wh), [ball(.045, (s * .34 * math.cos(a), 0, s * .34 * math.sin(a)), mat('knb', '#c8302e', .3, coat=.7), wh, seg=16) for s in (1, -1)]) for a in (0, pi / 2)]; c = card(.92); p = lustig(hat=True); place(p, .68, .62, pi + .30); cam = Cam(36)
    def f(t, D):
        k = ease(t / .30) * (1 - ease((t - .55) / .25)); pl.location = (0, 0, lerp(.50, .17, k)); wh.rotation_euler.y = 2.4 * ease(t / .30) - 2.4 * ease((t - .55) / .25); a = ease((t - .75) / .45); u = ease((t - 1.55) / .35); c.location = lerp(lerp((-.38, .0, .96), (-.35, -.50, 1.00), a), (-.02, -.62, 1.28), u); c.rotation_euler = (lerp(-pi / 2 + .05, 0, u), 0, lerp(0, .0, u)); c.hide_render = t < .3; arm(p, 1, lerp(1.1, 1.0, u), .0, .5); arm(p, 0, lerp(1.35, 1.0, a), -.45 * (1 - u), .3); p['head'].rotation_euler = (-.20 + .15 * u, 0, lerp(-.5, -.15, u)); blink_p(p, t, (.9, 2.3)); cam.put(lerp((.2, -3.0, 1.75), (.02, -2.25, 1.45), ease((t - .8) / 1.4)), lerp((-.05, .2, 1.22), (0, -.3, 1.28), ease((t - .8) / 1.4)), (0, -.5, 1.3), .004 + .02 * math.exp(-max(0, t - .3) * 9) * (t > .3), t)
    return f
def envelope(s=1.0, secret=True): g = empty(); g.scale = (s,) * 3; P = mat('env', '#fff4dc', .7); box((.60, .02, .40), (0, 0, 0), P, parent=g, bevel=.01); K = mat('envl', '#d8c8a4', .8); tube([(-.29, -.012, .19), (0, -.014, -.02), (.29, -.012, .19)], .005, K, g); ball((.055, .016, .055), (0, -.014, -.01), mat('seal', '#d8282c', .35, coat=.5), g, seg=20); secret and text('SECRET', .085, (0, -.014, -.125), mat('ink2', '#c8202c', .7), (pi / 2, 0, 0), g, .002); return g
def s_invite():
    """Secret envelopes flutter out over the city to five dealers."""
    paris('gold', ty=60, th=46); E = [envelope(1.0) for _ in range(5)]; L = [dealer(i, 'wow') for i in (0, 1, 2)]; [place(p, x, y, pi) for p, x, y in zip(L, (-.85, .85, 0), (.2, .2, .8))]; fill((0, 0, 1.3), 190, -3.6); cam = Cam(33)
    def f(t, D):
        for i, o in enumerate(E):
            k = ease((t - .10 - i * .13) / .85); tg = ((-.85, -.35, 1.18), (.85, -.35, 1.18), (.0, .25, 1.30), (-2.6, 2, 2.4), (2.8, 2, 2.6))[i]; s0 = ((-.3 + .2 * i), 8, 7.5); o.location = Vector(lerp(s0, tg, k)) + Vector((.5 * math.sin(t * 6 + i) * (1 - k), 0, .3 * math.sin(t * 7 + i) * (1 - k))); o.rotation_euler = ((1 - k) * 4 * math.sin(t * 3 + i), (1 - k) * 2.5 * math.cos(t * 4 + i), .2 * (1 - k)); o.scale = (lerp(1.6, .68, k),) * 3
        for i, p in enumerate(L): k = ease((t - .55 - i * .13) / .3); [arm(p, j, 1.15 * k + .1, -.14, .38) for j in (0, 1)]; p['head'].rotation_euler = (lerp(.25, -.18, ease((t - .9 - i * .13) / .2)), 0, .5 * ease((t - 1.7) / .2) * (-1 if i == 1 else 1) * (i < 2)); blink_p(p, t, (.5, 1.5 + .2 * i))
        cam.put(lerp((.3, -5.6, 1.6), (.1, -4.5, 1.5), ease(t / D)), lerp((0, 2, 2.6), (0, .3, 1.5), ease(t / D)), None, .007, t)
    return f
def s_meeting():
    """Five dealers around a table, something tall under a cloth."""
    m = salon(False); L = round_(5); p = lustig(); place(p, -.45, 1.55, pi - .2); CL = mat('clth', '#3f5fb8', .7, sheen=.7, bump=.3, bump_scale=14); c = lathe([(.0, .96), (.02, .955), (.05, .7), (.11, .36), (.20, .08), (.25, .0), (.24, .0)], CL, (0, .3, .825), None, 48); tx = bpy.data.textures.new('w', 'CLOUDS'); tx.noise_scale = .12; d = c.modifiers.new('d', 'DISPLACE'); d.texture = tx; d.strength = .03; cam = Cam(33)
    def f(t, D):
        for i, q in enumerate(L): a = ease((t - .5 - .15 * i) / .2); q['head'].rotation_euler = (-.08, 0, lerp((.35, -.35, .5, -.5, -.3)[i], (-.25, .25, -.1, .1, .2)[i], a)); blink_p(q, t, (.4 + .25 * i, 1.8)); [arm(q, j, .75, .0, .9) for j in (0, 1)]
        [arm(p, j, .9 + .05 * math.sin(t * 3), -.3, 1.3) for j in (0, 1)]; p['head'].rotation_euler = (-.05, 0, .4 * math.sin(t * 2)); blink_p(p, t, (.9,)); cam.put(lerp((.6, -5.4, 1.9), (.2, -4.5, 1.7), ease(t / D)), (0, .7, 1.42), None, .006, t)
    return f
def table2(face='wow', off=0): m = salon(); L = round_(4, face, off); p = lustig(); place(p, -.52, 1.25, pi - .15); return m, L, p
def s_reveal():
    """The model tower tips over at a touch."""
    m, L, p = table2(); CL = mat('clth', '#3f5fb8', .7, sheen=.7); cam = Cam(33)
    def f(t, D):
        b = t - .95; a = 0 if b < 0 else min(1.50, 5.5 * b * b * 3); a -= .10 * math.exp(-max(0, b - .35) * 7) * abs(math.sin((b - .35) * 18)) * (b > .35); m.location = (.05 + .12 * min(1, a), .3, .822 + .10 * math.sin(min(1.5, a))); m.rotation_euler = (0, a, 0); k = ease((t - .55) / .3); arm(p, 1, lerp(.5, 1.20, k), lerp(.1, -.15, k), lerp(1.2, .15, k)); arm(p, 0, .4, .1, .8); p['head'].rotation_euler = (-.10, 0, .15); blink_p(p, t, (.4, 1.6))
        for i, q in enumerate(L): u = ease((t - 1.05) / .12); q['root'].location.z = .06 * math.sin(pi * min(1, max(0, (t - 1.05) / .2))); [arm(q, j, lerp(.7, 2.3, u), lerp(0, -.3, u), lerp(.9, 1.1, u)) for j in (0, 1)]; q['head'].rotation_euler = (-.1, 0, 0); blink_p(q, t, (.5 + .1 * i,))
        cam.put(lerp((.4, -4.3, 1.75), (.15, -3.7, 1.65), ease(t / D)), (0, .6, 1.38), None, .005 + .02 * math.exp(-max(0, t - 1.3) * 8) * (t > 1.3), t)
    return f
def tagp(): g = empty(); box((.40, .03, .24), (.05, 0, 0), mat('tg', '#ffd21f', .5, emit=.15), parent=g, bevel=.03); text('FOR SALE', .068, (.05, -.02, 0), mat('npk', '#2a2622', .8), (pi / 2, 0, 0), g, .002); return g
def s_sale():
    """A price tag."""
    m, L, p = table2(); m.scale = (1.15,) * 3; tg = tagp(); tg.scale = (1.35,) * 3; S = tube([(-.0, 0, .0), (-.12, .02, .12), (-.2, .05, .26)], .008, mat('strg', '#e8322c', .7), tg); cam = Cam(36)
    def f(t, D): k = ease(t / .22); b = max(0, t - .22); tg.location = lerp((.9, -1.0, 2.0), (.24, .05, 1.15), k); tg.rotation_euler = (0, .35 * math.exp(-b * 4) * math.sin(b * 18), 0); arm(p, 1, 1.3, -.1, .3); arm(p, 0, 1.3, .0, .8); p['head'].rotation_euler = (-.05, 0, .1); blink_p(p, t, (.6,)); [(blink_p(q, t, (.5 + .1 * i,)), [arm(q, j, .7, 0, .9) for j in (0, 1)], setattr(q['head'], 'rotation_euler', (-.1, 0, 0))) for i, q in enumerate(L)]; cam.put(lerp((.25, -3.1, 1.6), (.1, -2.7, 1.55), ease(t / D)), (.05, .4, 1.42), None, .005, t)
    return f
def s_shh():
    """Shh. They all agree."""
    m, L, p = table2('happy'); [o for o in ()]; m.location.x = .9; m.hide_render = True; cam = Cam(38)
    for o in m.children: o.hide_render = True
    def f(t, D):
        k = ease(t / .2); arm(p, 0, lerp(.6, .95, k), 0, lerp(.8, 2.05, k), .72 * k); arm(p, 1, .9, .0, 1.0); p['body'].rotation_euler.x = -.14 * k; p['head'].rotation_euler = (-.02, 0, .30 * math.sin(t * 4)); blink_p(p, t, (.9,))
        for i, q in enumerate(L): u = ease((t - .55 - .10 * i) / .18); arm(q, 0, lerp(.6, .95, u), 0, lerp(.8, 2.05, u), .72 * u); arm(q, 1, .5, .0, .9); q['head'].rotation_euler = (-.04 - .1 * u * abs(math.sin((t - .6) * 8)), 0, 0); blink_p(q, t, (.4 + .2 * i,))
        cam.put(lerp((.2, -4.4, 1.7), (.0, -3.9, 1.68), ease(t / D)), (-.05, .8, 1.52), None, .005, t)
    return f
def s_bite():
    """One hand goes up."""
    salon(False); p = buyer(); place(p, 0, .95, pi); L = [dealer(i, 'sad') for i in (0, 1, 3)]; [place(q, x, y, pi + (.3 if x < 0 else -.3)) for q, x, y in zip(L, (-1.05, 1.05, -.6), (1.2, 1.2, 1.9))]; cam = Cam(36)
    def f(t, D): k = ease((t - .18) / .15); arm(p, 0, lerp(.6, 2.95, k), -.05, .1); arm(p, 1, lerp(.6, .9, k), 0, .9); p['root'].location.z = .10 * k + .03 * abs(math.sin(t * 14)) * k; p['head'].rotation_euler = (.06, .06 * math.sin(t * 14) * k, 0); blink_p(p, t, (.1, .8)); [(setattr(q['head'], 'rotation_euler', (-.05, 0, ((-.7, .7, -.5)[i]) * ease((t - .35) / .2))), [arm(q, j, .7, -.3, 1.2) for j in (0, 1)], blink_p(q, t, (.6 + .1 * i,))) for i, q in enumerate(L)]; cam.put(lerp((.2, -3.6, 1.55), (.05, -3.0, 1.6), ease(t / D)), (0, .9, 1.52), None, .005, t)
    return f
def s_pays():
    """A case full of banknotes slides over."""
    salon(False); p, q = lustig(), buyer(); place(p, .75, 1.0, pi - .3); place(q, -.75, 1.0, pi + .3); g = empty(); L_ = mat('cse', '#7a4220', .45, coat=.4, bump=.2, bump_scale=30); box((.74, .50, .13), (0, 0, .065), L_, parent=g, bevel=.02); ld = empty((0, .25, .13), g); box((.74, .50, .05), (0, .25, .0), L_, parent=ld, bevel=.02); ld.rotation_euler.x = 1.25; [note(g, (-.25 + i * .25, -.14 + j * .14, .12), (0, 0, 0), 2) for i in range(3) for j in range(3)]; cam = Cam(36)
    def f(t, D): k = ease((t - .1) / .4); g.location = (lerp(-.62, .30, k), .02, .822); arm(q, 1, lerp(.95, 1.25, k), lerp(0, -.3, k), .2); arm(q, 0, .5, .1, .6); u = ease((t - .55) / .2); [arm(p, j, lerp(.9, 1.15, u) + .1 * math.sin(t * 20 + j * pi) * (1 - u), .05, lerp(1.3, .35, u)) for j in (0, 1)]; p['head'].rotation_euler = (-.28, 0, -.2); q['head'].rotation_euler = (-.15, 0, .2); blink_p(p, t, (.3, 1.0)); blink_p(q, t, (.7,)); cam.put(lerp((.15, -3.4, 1.95), (.1, -2.8, 1.8), ease(t / D)), (0, .5, 1.28), None, .005, t)
    return f
def s_bribe():
    """And a second envelope, under the table."""
    sky(*NIGHT, .7); box((9, .1, 5), (0, 2.6, 2.5), mat('slw', '#9a2f3a', .8, bump=.2, bump_scale=16)); box((9, 9, .1), (0, -.5, -.05), checker('slf', '#c89a5a', '#8a5a34', 2, .25, .4)); area((-1.9, -3.2, 2.0), (0, .2, .7), 1.5, 210, '#ffe2b8'); area((0, -3, 3.4), (0, 2.4, 1.8), 2, 170, '#ffd8b0'); area((1.6, -2.2, .7), (0, .2, .6), .9, 35, '#ffe2b8'); D = mat('slt', '#8a4a28', .3, bump=.2, bump_scale=5, coat=.5, vary=.15); box((2.6, .9, .08), (0, .45, 1.02), D, bevel=.02); [cyl(.05, 1.0, (x, .45, .5), D) for x in (-1.2, 1.2)]; p, q = lustig(), buyer(); place(p, .62, .45, pi / 2 + .6); place(q, -.62, .45, -pi / 2 - .6); e = envelope(.62, False); text('THANKS', .07, (0, -.014, -.125), mat('ink2', '#c8202c', .7), (pi / 2, 0, 0), e, .002); [note(e, (-.12 + .12 * i, .0, .17 + .02 * i), (pi / 2, 0, pi / 2 * 0), 1) for i in range(3)]; cam = Cam(36)
    def f(t, D): k = ease((t - .15) / .45); arm(q, 1, lerp(.5, .95, k), .0, .15); arm(q, 0, .1, .1, .2); arm(p, 0, lerp(.3, .85, ease((t - .35) / .3)), .0, .15); arm(p, 1, .1, .1, .2); e.location = (lerp(-.42, .08, k), -.02, .74 + .03 * math.sin(t * 6)); e.rotation_euler = (0, .1 * math.sin(t * 7), 0); [setattr(o['head'], 'rotation_euler', (0, 0, s * (.6 - .9 * ease((t - .7) / .2)))) for o, s in ((p, 1), (q, -1))]; blink_p(p, t, (.5,)); blink_p(q, t, (.9,)); cam.put(lerp((.15, -3.6, 1.1), (.05, -3.1, 1.15), ease(t / D)), (0, .3, 1.12), None, .005, t)
    return f
def carriage(x, par, lit=True, col='#2f6a4f'):
    g = empty((x, 0, 0), par); P = mat('crg' + col, col, .35, coat=.5); G = mat('pgold', '#ffc93a', .25, .7, coat=.4, emit=.15); WN = mat('cwl' if lit else 'cwd', '#ffd890' if lit else '#9fd0ee', .4, emit=1.1 if lit else .3); box((6.2, 1.9, .95), (0, 0, 1.30), P, parent=g, bevel=.05); box((6.2, 1.9, .42), (0, 0, 2.86), P, parent=g, bevel=.05); box((6.1, .2, 1.0), (0, .6, 2.2), WN, parent=g); [box((.34, 1.9, .95), (-2.93 + i * 1.465, 0, 2.2), P, parent=g) for i in range(5)]; box((6.4, 2.1, .16), (0, 0, 3.12), mat('crf', '#c8ccd0', .5), parent=g, bevel=.06); [box((6.22, .03, .04), (0, -.965, z), G, parent=g) for z in (1.70, .98)]; K = mat('cwk', '#1a1c22', .5, .4); [(cyl(.42, .14, (X, -.72, .42), K, parent=g, rot=(pi / 2, 0, 0)), cyl(.16, .17, (X, -.73, .42), G, parent=g, rot=(pi / 2, 0, 0))) for X in (-2.3, -1.3, 1.3, 2.3)]; box((6.0, 1.5, .2), (0, 0, .72), K, parent=g); return g
def railway(night=True):
    if night: sky('#0e1c4c', '#2a4a98', '#6a86c8', 1.0, stars=1); sun((.8, 0, .7), 1.7, '#b8ccff', .03); nosh(ball(6, (26, 150, 62), mat('moonm', '#fff6d8', .9, emit=2.2), seg=40))
    else: sky(*DAY, .95); sun((.8, 0, .6), 4.6, '#fff0d0', .012)
    box((500, 260, .1), (0, 100, -.05), mat('rg', '#4a7a5a' if night else '#6fb24a', .95, bump=.9, bump_scale=2, vary=.3)); [box((300, .09, .12), (0, y, .06), mat('rl', '#b8c0c8', .25, .9)) for y in (-.72, .72)]; boxes([((.24, 2.3, .07), (-40 + i * .7, 0, .02)) for i in range(120)], mat('slp_', '#6a4a30', .9)); g = empty(); R = random.Random(4); [ball((R.uniform(10, 20), 8, R.uniform(5, 11)), (-60 + i * 14, 60 + 12 * (i % 3), -1), mat('rh%d' % (i % 2), ('#3a6a5a', '#4a7a6a')[i % 2] if night else ('#7fb878', '#98c88c')[i % 2], .95), g, seg=28) for i in range(12)]; pl = empty(); [(cyl(.09, 6, (-40 + i * 7, 3.2, 3), mat('zpo', '#8a6240', .8), parent=pl), box((1.5, .1, .1), (-40 + i * 7, 3.2, 5.6), mat('zpo', '#8a6240', .8), parent=pl)) for i in range(14)]; return g, pl
def ride(night=True, d=1):
    g, pl = railway(night); T = empty(); [carriage(x, T, night) for x in (-6.5, 0, 6.5)]; p = lustig('happy'); p['root'].parent = T; p['root'].location = (.73, -.42, .88); p['root'].rotation_euler.z = pi; cs = box((.5, .25, .36), (-.30, -.35, 1.95), mat('cse', '#7a4220', .45, coat=.4), parent=T, bevel=.03); note(T, (-.33, -.45, 2.13), (.3, 0, .2), 1); note(T, (-.2, -.42, 2.12), (.2, .2, -.3), 1); return g, pl, T, p
def s_train():
    """The night train to the border."""
    g, pl, T, p = ride(); area((-1, -5.5, 3.0), (.5, -.5, 2.1), 2, 260, '#ffe2b8'); L = pt((.6, .1, 2.75), 30, '#ffdca0', .2, T); cam = Cam(33)
    def f(t, D): T.location = (-7 + 7 * ease((t + .25) / 1.2), 0, .012 * math.sin(t * 40)); g.location.x = -3 * t; pl.location.x = -9 * t; arm(p, 0, 2.6, -.35 + .25 * math.sin(t * 12), .3); arm(p, 1, .9, 0, .8); p['head'].rotation_euler = (.0, 0, .3 * math.sin(t * 3)); blink_p(p, t, (1.2,)); cam.put(lerp((.9, -9.5, 1.9), (.75, -5.6, 2.1), ease(t / 1.5)), (.6, 0, 2.15), None, .012, t * 2)
    return f
def s_wait():
    """Another city, another cafe. No headline at all."""
    sky('#3f8fd8', '#a8d4f0', '#f4f0e0', .95); sun((.8, 0, -.6), 4.4, '#fff0d8', .012); box((200, 200, .1), (0, 80, -.06), mat('pv2', '#d4ccc0', .85, bump=.5, bump_scale=6, vary=.16)); [haus(-15 + i * 9.2, 13, 0, 9, 10 + (i % 2), i + 1) for i in range(4)]; forest([(-5.5, 9, 0), (5.2, 9.5, 0)], 4.5); cafe(.52, -.28); p = lustig(); chairp(0, .12); place(p, 0, .08, pi, -.38); sit(p); N = [newspaper(h, None, False) for h in (('SUNNY', 'TOMORROW'), ('CAT FOUND', 'IN TREE'), ('NOTHING', 'HAPPENED'))]; fill((0, -.3, 1.0), 140, -3); cam = Cam(37)
    def f(t, D):
        n = 0 if t < .9 else 1 if t < 1.75 else 2; q = t - (0, .9, 1.75)[n]; e = math.exp(-q * 8)
        for i, o in enumerate(N):
            hold(p, o, .48, 1.10, .86, .35); o.rotation_euler = (-.22, .2 * e * math.sin(q * 30), .0)
            if i != n: o.location = (0, 0, -9)
        o = N[n]; o.scale = (1, 1, lerp(.5, 1, ease(q / .12))); k = ease((t - 2.45) / .2); p['head'].rotation_euler = (-.22 + .28 * k, .10 * k, .16 * math.sin(t * 7) * (1 - k)); blink_p(p, t, (.8, 1.65, 2.5)); cam.put(lerp((.2, -2.9, 1.5), (.08, -2.5, 1.42), ease(t / D)), (0, 0, 1.24), (0, -.3, 1.2), .005, t)
    return f
def s_shame():
    """The buyer gets as far as the police station door."""
    sky('#3f6fc0', '#9ab8e0', '#f0e0d0', .9); sun((.85, 0, .7), 3.8, '#ffe8c8', .012); box((200, 200, .1), (0, 80, -.06), mat('pv', '#d8c8a8', .85, bump=.5, bump_scale=6, vary=.16)); ST = mat('pst', '#d8d0c0', .85, bump=.3, bump_scale=3, vary=.1); box((12, 1, 9), (0, 3.4, 4.5), ST); [box((2.4 + .5 * i, .4, .16), (.3, 2.75 - .3 * i, .40 - .16 * i), ST) for i in range(3)]; box((1.25, .1, 2.3), (.3, 2.88, 1.60), mat('pdr', '#2f4f8a', .4, coat=.4), bevel=.03); box((1.5, .14, 2.5), (.3, 2.94, 1.65), mat('pdf', '#fbfaf2', .6)); ball(.05, (.74, 2.78, 1.55), mat('pgold', '#ffc93a', .25, .7, coat=.4, emit=.15)); board([('POLICE', 1.0)], (2.1, .56), (.3, 2.80, 3.35), '#1f3f8a', 0, .40); [ball(.17, (.3 + s * 1.3, 2.6, 2.7), mat('plm', '#8fc8ff', .2, emit=1.6)) for s in (1, -1)]; p = buyer('sad'); CK = mat('blsh', '#ff6a5a', .8); cks = [ball((.040, .014, .028), (s * .095, .140, .100), CK, p['head'], (0, 0, -s * .55), 16) for s in (1, -1)]; rc = receipt(); rc.scale = (.7,) * 3; fill((0, .3, 1.2), 190, -3.6); cam = Cam(33)
    def f(t, D):
        w = min(t, .95); m = t < .95 or 2.1 < t; tn = ease((t - 1.45) / .35); dz = walk(p, t, 2.0, .42) if m else 0; 
        if not m: stand(p)
        y = -.5 + 1.35 * w - 1.25 * max(0, t - 2.1); place(p, -.05 - .35 * max(0, t - 2.1), y, lerp(0, pi - .25, tn), dz if m else 0); u = ease((t - 1.0) / .2) * (1 - ease((t - 1.4) / .2)); arm(p, 0, .2 + 1.3 * u, .0, .3); k = ease((t - 1.6) / .3); arm(p, 1, .25 + .95 * k, .0 - .15 * k, .3 + .2 * k); arm(p, 0, .25 + .95 * k, -.15 * k, .5) if k > 0 else None; p['head'].rotation_euler = (-.22 * k, 0, .3 * math.sin(t * 5) * (k > .9)); [setattr(c, 'scale', (1 + .25 * k,) * 3) for c in cks]; rc.location = p['root'].location + Vector((.05, -.42, 1.0)) if k > .5 else (0, 0, -9); blink_p(p, t, (1.9, 2.6)); cam.put(lerp((.4, -5.6, 1.7), (.1, -4.9, 1.5), ease(t / D)), (.05, 1, 1.72), None, .006, t)
    return f
def s_return():
    """Same train, other direction."""
    g, pl, T, p = ride(False); fill((.6, -.6, 2.1), 260, -4.5); cam = Cam(33)
    def f(t, D): T.location = (7 - 7 * ease((t + .2) / 1.0), 0, .012 * math.sin(t * 40)); g.location.x = 3 * t; pl.location.x = 9 * t; arm(p, 0, .9, 0, .8); arm(p, 1, 2.6, -.35 + .25 * math.sin(t * 12), .3); p['head'].rotation_euler = (.0, 0, -.3); blink_p(p, t, (.9,)); cam.put(lerp((.5, -9.0, 1.9), (.65, -5.8, 2.1), ease(t / 1.3)), (.6, 0, 2.15), None, .012, t * 2)
    return f
def s_again():
    """Same model, same tag, new dealers. One of them has a whistle."""
    m, L, p = table2('happy', 1); tg = tagp(); tg.scale = (1.25,) * 3; tg.location = (.24, .08, 1.10); cp = person(skin='#e0a882', hair='#3a2418', shirt='#1f3f8a', pants='#1f2f5a', shoes='#15131a', style='short', face='happy', scale=1.0, head=1.3, stache='#3a2418', collar='#fbfaf4'); lids(cp); stand(cp); K = mat('kpi', '#1f3f8a', .6); h = cp['head']; cyl(.182, .15, (0, -.01, .30), K, .175, h); ball((.12, .10, .014), (0, .17, .24), mat('kpv', '#101218', .2, coat=1), h, (-.25, 0, 0)); cyl(.185, .025, (0, -.01, .25), mat('pgold', '#ffc93a', .25, .7, coat=.4, emit=.15), parent=h); place(cp, 1.05, 2.0, pi - .3); cam = Cam(33)
    def f(t, D): k = ease((t - .15) / .2); arm(p, 1, lerp(.6, 1.3, k), -.2, .25); arm(p, 0, .9, -.2, 1.2); p['head'].rotation_euler = (.02, .10 * math.sin(t * 5), .1); blink_p(p, t, (.6,)); [(setattr(q['head'], 'rotation_euler', (-.08, 0, .15 * math.sin(t * 3 + i))), [arm(q, j, .7, 0, .9) for j in (0, 1)], blink_p(q, t, (.5 + .3 * i,))) for i, q in enumerate(L)]; u = ease((t - .85) / .3); cp['root'].location = (lerp(2.6, 1.0, u), 1.95, 0); cp['root'].rotation_euler.z = pi - .35; cp['head'].rotation_euler = (-.05, .2 * u, -.2); arm(cp, 0, 1.0, .1, 1.5); arm(cp, 1, .1, .1, .2); blink_p(cp, t, (1.4,)); tg.rotation_euler = (0, .1 * math.sin(t * 6), 0); cam.put(lerp((.3, -4.3, 1.7), (.15, -3.9, 1.65), ease(t / D)), (.1, .6, 1.42), None, .005, t)
    return f
def s_walk():
    """Offered a bridge, the buyer keeps walking."""
    paris('gold', ty=60, th=46); p = lustig('sad'); place(p, .85, .35, pi - .2); q = buyer(); ST = mat('brg', '#c8b898', .8, bump=.3, bump_scale=8); tb = empty((.55, -.30, 0)); D = mat('odesk', '#a8703c', .4, bump=.25, bump_scale=6, vary=.15, coat=.3); box((.95, .5, .06), (0, 0, .78), D, parent=tb, bevel=.02); [cyl(.03, .76, (x, y, .38), D, parent=tb) for x in (-.4, .4) for y in (-.18, .18)]; o = blob([((x, 0, .97 + .10 * (1 - (x / .4) ** 2)), (.07, .09, .035)) for x in [-.4 + .05 * i for i in range(17)]] + [((x, 0, .88), (.045, .085, .09)) for x in (-.4, -.135, .135, .4)], .012, 2, 'bridge'); o.data.materials.append(ST); o.parent = tb; s = board([('SECRET', .8), ('BRIDGE DEAL', .55)], (.74, .32), (.55, -.60, .58), '#ffd21f', 0, .15, '#2a2622', '#c8202c'); fill((0, 0, 1.2), 200, -3.8); cam = Cam(33)
    def f(t, D):
        k = ease((t - .8) / .2); st = .8 < t < 1.45; x = -1.9 + 1.55 * min(t, .8) + (0 if t < 1.45 else -1.05 * (t - 1.45)); tn = ease((t - 1.2) / .25); dz = 0 if st else walk(q, t, 2.1, .45); stand(q) if st else None; place(q, x, -.25, lerp(-pi / 2, pi / 2 + .25, tn), dz); q['head'].rotation_euler = (.04, .0, -.6 * k * (1 - tn)); q['root'].location.y = -.25
        if st: arm(q, 0, 1.5 * k, -.2, .4 + .3 * math.sin(t * 18) * k); arm(q, 1, .2, .1, .2)
        blink_p(q, t, (.5, 1.9)); arm(p, 0, lerp(1.2, .3, ease((t - 1.7) / .3)), -.3, .5); arm(p, 1, lerp(1.1, .2, ease((t - 1.7) / .3)), -.1, .3); p['head'].rotation_euler = (-.25 * ease((t - 1.8) / .3), 0, -.35); blink_p(p, t, (1.0, 2.2)); cam.put(lerp((.2, -5.3, 1.5), (.0, -4.9, 1.45), ease(t / D)), (-.05, 0, 1.40), None, .006, t)
    return f
def s_cta():
    """Selling the button. It's free."""
    paris('day', ty=60, th=46); p = lustig(); place(p, -.55, .35, pi - .25); g = empty((.30, -.25, .98)); D = mat('odesk', '#a8703c', .4, bump=.25, bump_scale=6, vary=.15, coat=.3); [cyl(.035, .9, (x, .05, -.5), D, parent=g) for x in (-.5, .5)]; bt = empty(parent=g); box((1.42, .11, .44), (0, 0, 0), mat('phr', '#e8202c', .35, coat=.5, emit=.3), parent=bt, bevel=.12); text('SUBSCRIBE', .205, (0, -.06, -.004), mat('wht', '#ffffff', .4, emit=.8), (pi / 2, 0, 0), bt, .005); tg = empty((.62, -.08, .24), g); box((.50, .03, .28), (.08, 0, 0), mat('tg', '#ffd21f', .5, emit=.15), parent=tg, bevel=.04); text('FREE', .15, (.08, -.022, 0), mat('npk', '#2a2622', .8), (pi / 2, 0, 0), tg, .003); q = buyer(); R = random.Random(2); fill((0, 0, 1.2), 190, -3.6); cam = Cam(34)
    def f(t, D):
        k = ease((t - .1) / .3); arm(p, 1, lerp(.4, 1.25, k), lerp(.1, -.35, k), .2); w = ease((t - 2.9) / .2); arm(p, 0, lerp(.9, 2.45, w), lerp(-.1, -.15, w), lerp(1.2, 1.1, w)); p['hat'].location.z = .262 + .14 * w * (1 - ease((t - 3.7) / .25)); p['head'].rotation_euler = (-.05 - .18 * w * (1 - ease((t - 3.7) / .25)), .08 * math.sin(t * 4), .25 * (1 - w)); blink_p(p, t, (.7, 2.0, 3.5)); tg.rotation_euler = (0, .18 * math.sin(t * 4.5) * math.exp(-t * .3), 0); b = t - 2.0; bt.scale = (1 - .07 * math.exp(-max(0, b) * 6) * math.cos(b * 25) * (b > 0),) * 3
        a = min(t, 1.45); m = t < 1.45; dz = walk(q, t, 2.1, .45) if m else 0; stand(q) if not m else None; place(q, 2.3 - .62 * a, .35, pi / 2 if m else pi + .35 * 0 - .2, dz)
        if not m: u = ease((t - 1.65) / .2) * (1 - ease((t - 2.25) / .25)); arm(q, 0, .2 + 1.05 * u, .25 * u, .3); arm(q, 1, .15, .1, .2); v = ease((t - 2.5) / .2); arm(q, 1, .2 + 2.3 * v, -.35 * v, .2); q['head'].rotation_euler = (-.2 * (1 - v), .08 * math.sin(t * 8) * v, .35 * (1 - v)); q['root'].location.z = .07 * abs(math.sin(t * 8)) * v
        blink_p(q, t, (1.6, 2.7, 3.9)); cam.put(lerp((.3, -5.0, 1.4), (.1, -4.5, 1.35), ease(t / D)), (.12, 0, 1.38), None, .006, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
