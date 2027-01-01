"""Episode: This Penguin Is a Real Major General.  Usage: python penguin.py SHOT OUT_DIR [first] [last] [step] [--draft]
The penguin faces -Y at yaw 0, people face +Y (yaw pi = towards the camera). One zoo path, 1972 to 2023."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
FPS = 24
SHOTS = {'inspect': 2.75, 'feathers': 1.85, 'rank': 2.5, 'march': 2.2, 'zoo': 2.2, 'meet': 1.85, 'name': 2.55, 'lance': 3.45, 'later': 1.8, 'stripes': 1.65, 'colonel': 1.3, 'king': 2.3, 'sword': 1.95, 'sir': 1.5, 'brig': 2.2, 'major': 2.3, 'fifty': 3.05, 'psst': .75, 'three': 1.05, 'pass': 2.7, 'map': 3.35, 'boots': 1.15, 'fish': 1.2, 'cta': 3.8}
FAST = {'inspect', 'march', 'brig', 'major', 'fish', 'three', 'later'}
# ---------- the penguin ----------
SL, WH, YE, OR, BK = [rgb(c)[:3] for c in ('#46566e', '#fbfaf4', '#ffe27a', '#ff9a1a', '#14181f')]
def paint(o, f, name, rough=.45):
    me = o.data; ca = me.color_attributes.new('pc', 'FLOAT_COLOR', 'POINT'); ca.data.foreach_set('color', [q for v in me.vertices for q in (*f(v.co), 1)]); m, nt, p = new_(name); a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'pc'; nt.links.new(a.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = rough; p.inputs['Sheen Weight'].default_value = .25; p.inputs['Coat Weight'].default_value = .12; me.materials.clear(); me.materials.append(m)
def chev(par, z, m, w=.045): return tube([(.0, -w, z + .020), (.0, 0, z - .012), (.0, w, z + .020)], .0062, m, par)
def star(par, loc, r, m):
    me = bpy.data.meshes.new('star'); P = [(r * (1 if i % 2 == 0 else .45) * math.sin(i * pi / 5), r * (1 if i % 2 == 0 else .45) * math.cos(i * pi / 5)) for i in range(10)]; V = [(d, x, z) for d in (-.006, .006) for x, z in P]; F = [tuple(range(9, -1, -1)), tuple(range(10, 20))] + [(i, (i + 1) % 10, 10 + (i + 1) % 10, 10 + i) for i in range(10)]; me.from_pydata(V, [], F); me.materials.append(m); o = bpy.data.objects.new('star', me); bpy.context.collection.objects.link(o); o.parent = par; o.location = loc; return o
RANKS = ('none', 'lance', 'corp', 'serg', 'col', 'brig', 'gen')
def penguin(rank='gen', s=1.3, medal=False):
    """King penguin, about 1 tall at s = 1, feet on z = 0. rank() swaps the marks on the band of flipper 0 (x > 0)."""
    root = empty(name='penguin'); root.scale = (s,) * 3; b = empty((0, 0, .05), root, 'pbody')
    def cb(c):
        a = math.atan2(abs(c.x), -(c.y - .03)); w = _ss(1.30, 1.22, a); k = _ss(1.42, 1.34, a) * (1 - w); base = _mix(_mix(SL, BK, k * .9), _mix(WH, YE, _ss(.47, .60, c.z)), w); return _mix(base, OR, w * _ss(.57, .66, c.z) * .8)
    o = blob([((0, .035, .14), (.185, .17, .15)), ((0, .025, .28), (.208, .182, .27)), ((0, .018, .39), (.190, .17, .24)), ((0, .005, .48), (.160, .148, .20)), ((0, -.005, .62), (.105, .105, .13)), ((0, .20, .05), (.06, .10, .035))], .0095, 7, 'pb'); paint(o, cb, 'pbod'); o.parent = b
    h = empty((0, -.005, .70), b, 'phead')
    def ch(c): d = min(math.dist((c.x, c.y, c.z), (q * .098, .035, .03)) for q in (1, -1)); d2 = min(math.dist((c.x, c.y, c.z), (q * .088, .0, -.035)) for q in (1, -1)); return _mix(BK, OR, max(_ss(.052, .044, d), _ss(.046, .038, d2), _ss(-.055, -.075, c.z) * _ss(.02, -.02, c.y)))
    o = blob([((0, 0, -.04), (.098, .098, .10)), ((0, -.005, .065), (.108, .112, .102))], .0075, 6, 'ph'); paint(o, ch, 'phd'); o.parent = h
    K = mat('pbeak', '#1a1d24', .2, coat=.9); O = mat('pbo', '#ff8a2a', .25, coat=.8); tube([(0, -.085, .055), (0, -.16, .050), (0, -.225, .035), (0, -.265, .012)], .024, K, h, [1.25, .95, .6, .2]); jw = empty((0, -.09, .035), h, 'jaw'); tube([(0, 0, 0), (0, -.075, -.004), (0, -.150, -.010)], .019, O, jw, [1.15, .9, .3])
    W = mat('pew', '#ffffff', .12, coat=1); P = mat('pek', '#0a0a0e', .05, coat=1); S = mat('pes', '#ffffff', .2, emit=5); L = mat('plid', '#2b3340', .5); pu, lid = [], []
    for q in (1, -1): e = empty((q * .058, -.086, .092), h); e.rotation_euler.z = q * .42; ball((.038, .026, .042), (0, 0, 0), W, e, seg=28); p = empty(parent=e); ball((.022, .012, .026), (0, -.0195, 0), P, p, seg=24); ball(.0065, (.006, -.031, .009), S, p, seg=10); l = ball((.042, .031, .046), (0, .001, 0), L, e, seg=24); pu.append(p); lid.append(l)
    fl = []
    for q in (1, -1): a = empty((q * .150, .0, .555), b, 'pfl'); o = blob([((q * .012, .005, -.03), (.030, .050, .05)), ((q * .022, .012, -.14), (.022, .062, .13)), ((q * .030, .020, -.27), (.017, .048, .11))], .0075, 4, 'pf'); paint(o, lambda c, q=q: _mix(SL, WH, _ss(.012, .002, c.x * q - .02)), 'pfm%d' % q); o.parent = a; fl.append(a)
    ft = []
    for q in (1, -1): f = empty((q * .085, -.03, 0), root, 'pft'); m = mat('pfeet', '#2c313a', .5, bump=.5, bump_scale=60); ball((.060, .085, .030), (0, -.02, .025), m, f, seg=24); [ball((.018, .035, .016), (x, -.095, .016), m, f, seg=14) for x in (-.034, 0, .034)]; ft.append(f)
    d = dict(root=root, body=b, head=h, jaw=jw, pup=pu, lids=lid, fl=fl, feet=ft, s=s)
    bn = empty((.022, .012, -.105), fl[0], 'band'); N = mat('pbn', '#b8202c', .7, sheen=.5); o = cyl(.5, .135, (0, 0, 0), N, parent=bn); o.scale = (.064, .142, 1); G = mat('pgold', '#ffc93a', .25, .7, coat=.4, emit=.15); fx = empty((.033, 0, 0), bn); [setattr(cyl(.5, .010, (0, 0, z), G, parent=bn), 'scale', (.068, .146, 1)) for z in (.066, -.066)]
    R_ = dict(none=[], lance=[chev(fx, 0, G)], corp=[chev(fx, .016, G), chev(fx, -.016, G)], serg=[chev(fx, .030, G), chev(fx, 0, G), chev(fx, -.030, G)], col=[star(fx, (0, y, 0), .022, G) for y in (-.042, 0, .042)], brig=[star(fx, (0, 0, 0), .042, G)], gen=[star(fx, (0, y, 0), .034, G) for y in (-.036, .036)]); d['marks'] = R_; d['band'] = bn; d['all'] = [bn] + [c for c in bn.children if c != fx]
    if medal: mg = empty((-.062, -.142, .47), b); mg.rotation_euler.x = -.14; box((.038, .012, .060), (0, 0, .03), mat('mrb', '#d8282c', .6), parent=mg); box((.012, .014, .061), (0, 0, .03), mat('mrb2', '#2f5fd0', .6), parent=mg); cyl(.030, .012, (0, -.004, -.022), G, parent=mg, rot=(pi / 2, 0, 0)); d['medal'] = mg
    rank_(d, rank); gaze(d, 0); flip(d, 0); flip(d, 1); return d
def rank_(p, r): [setattr(o, 'hide_render', r == 'none') for o in p['all']]; [setattr(o, 'hide_render', k != r) for k, v in p['marks'].items() for o in v]
def gaze(p, t, x=0, z=0, blinks=(), lid=.28):
    """lid: how far the lids hang, .28 looks dignified, 0 wide awake."""
    k = max([max(0, 1 - abs(t - b) / .09) for b in blinks] + [0]); k = lid + (1 - lid) * k
    for i, (q, l) in enumerate(zip(p['pup'], p['lids'])): q.location = (.013 * x, 0, .014 * z); l.location.z = .046 * (1 - k); l.scale = (1, 1, .3 + .7 * k); l.hide_render = k < .03
def flip(p, i, out=.12, fwd=0, tw=0): s = 1 if i == 0 else -1; p['fl'][i].rotation_euler = (-fwd, -s * out, s * tw)
def waddle(p, t, f=2.2, a=.13, lift=.05):
    w = pi * f * t; p['body'].rotation_euler.y = a * math.sin(w); p['body'].location.z = .05 + .012 * abs(math.cos(w))
    for i, q in enumerate((1, -1)): u = q * math.sin(w); p['feet'][i].location.z = lift * max(0, -u); p['feet'][i].location.y = -.03 + .05 * q * math.cos(w); flip(p, i, .30 + .12 * math.sin(w * 2 + i))
def psalute(p, k=1, i=1): flip(p, i, lerp(.12, 2.45, k), .55 * k, -.5 * k)
def jaw(p, k): p['jaw'].rotation_euler.x = .5 * k
# ---------- the guard ----------
def ghat(p):
    """Black felt hat with a horsehair plume, like the Norwegian King's Guard."""
    h = p['head']; K = mat('gh', '#171b26', .6, sheen=.5); ball((.180, .190, .165), (0, -.005, .245), K, h, seg=32); cyl(.245, .016, (0, .005, .238), K, parent=h).scale = (1, 1.05, 1); G = mat('pgold', '#ffc93a', .25, .7, coat=.4, emit=.15); ball((.030, .014, .034), (0, .187, .30), G, h, seg=16); o = blob([((.12 + .02 * i, -.01, .42 - .055 * i - .012 * i * i * .5), (.060 - .004 * i, .085 - .006 * i, .055)) for i in range(5)] + [((.04, -.005, .425), (.07, .06, .04))], .012, 3, 'plume'); o.data.materials.append(mat('plm', '#0c0e14', .9, bump=1, bump_scale=90, sheen=.6)); o.parent = h
def guard(face='happy', hat_=True, **kw):
    p = person(**{**dict(skin='#eab592', hair='#8a5a30', shirt='#2b4378', pants='#22335c', shoes='#101218', style='short', face=face, scale=1.0, head=1.26, collar='#e8283a'), **kw}); lids(p); stand(p); b = p['body']; W = mat('gw', '#fafaf6', .5); G = mat('gg', '#2f8f5a', .7, sheen=.5); cyl(.172, .05, (0, 0, .035), W, parent=b).scale = (1, .71, 1); box((.05, .016, .05), (0, .125, .035), mat('pgold', '#ffc93a', .25, .7, coat=.4, emit=.15), parent=b)
    for s in (1, -1): o = ball((.075, .07, .030), (s * .165, 0, .525), G, b, seg=20); o.rotation_euler.y = s * .25; [cyl(.0075, .05, (s * (.225 + .0), .045 * (i - 1.5) / 1.5, .487), W, parent=b) for i in range(4)]; [box((.018, .006, .36), (s * .078, .003, -.20 - .0), W, parent=p['legs'][0 if s > 0 else 1]) if 0 else 0]
    [ball(.011, (0, .128 - .006 * (i == 3), .14 + .09 * i), W, b, seg=12) for i in range(4)]
    if hat_: ghat(p)
    return p
def gsal(p, k=1): arm(p, 0, lerp(.05, 2.12, k), lerp(.08, -.12, k), lerp(.15, 1.62, k))
SK = ('#eab592', '#c98a62', '#f2c6a4', '#8a5a3e', '#e0a882'); HR = ('#8a5a30', '#1e1612', '#d8b060', '#14100e', '#a8502c')
def squad(n, face='happy'): L = [guard(face if isinstance(face, str) else face[i % len(face)], skin=SK[i], hair=HR[i]) for i in range(min(n, 3))]; return L + [clone_p(L[i % len(L)]) for i in range(len(L), n)]
def place(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw
# ---------- the zoo ----------
def fill(at, e, dy=-4, size=2.0): x, y, z = at; area((x - 1.9, y + dy, z + 1.7), at, size, e, '#fff0dc')
def castle(x=0, y=105, s=1.0):
    g = empty((x, y, 0)); g.scale = (s,) * 3; C_ = mat('crag', '#7f8f98', .95, bump=1, bump_scale=.35, vary=.25); W = mat('cst', '#b8b4b0', .9, vary=.15, bump=.3, bump_scale=.8); o = blob([((0, 0, 3), (26, 12, 11)), ((-12, 0, 4), (13, 10, 11)), ((14, 0, 2), (16, 10, 9))], 1.1, 3, 'crag'); o.data.materials.append(C_); o.parent = g
    for q, l in (((22, 7, 7), (-4, 0, 16)), ((9, 8, 12), (-12, 0, 18)), ((8, 7, 10), (6, 0, 16)), ((14, 6, 5), (14, 0, 12.5)), ((5, 5, 15), (0, 1, 19))): box(q, l, W, parent=g); boxes([((1.1, q[1] + .1, 1.0), (x - 4 * 0, 0, 0)) for x in ()], W) if 0 else None; [box((1.2, q[1], 1.1), (l[0] - q[0] / 2 + .6 + i * 2.3, l[1], l[2] + q[2] / 2 + .5), W, parent=g) for i in range(int((q[0] - .6) / 2.3) + 1)]
    cyl(.18, 7, (0, 1, 30), W, parent=g); box((5, .1, 2.8), (2.6, 1, 32), mat('flg', '#2f6fd8', .7), parent=g); [box((5.6, .12, .55), (2.6, .98, 32), mat('flg2', '#ffffff', .7), (0, a, 0), g) for a in (.5, -.5)]
def zoo(light='day', castle_=True, seed=1):
    """Grass, a paved path along Y, hedges, trees and the castle on its crag."""
    c = dict(day=DAY, gold=GOLD, pale=('#5f9fd8', '#a8cdea', '#f0f4f2'))[light]; sky(*c, .95); sun(dict(day=(.82, 0, .6), gold=(1.1, 0, .8), pale=(.8, 0, -.5))[light], dict(day=4.6, gold=4.4, pale=4.2)[light], dict(day='#fff0d0', gold='#ffc080', pale='#fff4e0')[light], .012); box((240, 260, .1), (0, 100, -.06), mat('zg', '#6fb24a', .95, bump=.9, bump_scale=3, vary=.3)); m = mat('zp', '#e2cfae', .85, bump=.35, bump_scale=5, vary=.14); box((4.4, 90, .06), (0, 30, -.032), m); ST = mat('zs', '#a8a49c', .9, bump=.8, bump_scale=5, vary=.3); R = random.Random(seed); [ball((.30 + .1 * R.random(), .24, .16 + .05 * R.random()), (s * 2.35, -7 + i * .52, .03), ST, seg=14) for s in (1, -1) for i in range(70)]; HG = mat('hdg', '#3f8a3a', .95, bump=1, bump_scale=9, vary=.35); [ball((.62, .8, .62), (s * 3.5, -5 + i * 1.15, .45), HG, seg=20) for s in (1, -1) for i in range(26)]; forest([(s * R.uniform(5.5, 17), R.uniform(5, 50), 0) for s in (1, -1) for _ in range(16)], 6.5)
    if castle_: castle(-9, 130, 1.25)
def rocks(items, m=None): m = m or mat('rk', '#9aa3ad', .9, bump=1, bump_scale=3, vary=.3); [ball(r, l, m, seg=26, rot=(.1 * i, .13 * i, i)) for i, (l, r) in enumerate(items)]; return m
def pool():
    """The penguin pool: pale rocks, blue water, a low wall in front."""
    w = water_mat('#1f9fd0', 1.6, .35, .12, .06, 'pl'); w = w[0] if isinstance(w, tuple) else w; box((8, 5, .1), (0, 3.4, .16), w); rocks([((-2.9, 4.8, .2), (1.5, 1.2, .9)), ((-1.1, 5.9, .2), (1.7, 1.1, 1.2)), ((1.4, 5.8, .2), (1.8, 1.2, .95)), ((3.2, 4.6, .2), (1.4, 1.3, 1.25)), ((0, 4.0, .1), (1.0, .7, .32))]); W = mat('zs', '#a8a49c', .9, bump=.8, bump_scale=5, vary=.3); box((8.4, .32, .55), (0, .85, .27), W, bevel=.05); box((8.5, .42, .10), (0, .85, .58), mat('cap2', '#d8d2c4', .8, bump=.3, bump_scale=8), bevel=.03)
def cushion(par=None): g = empty(parent=par); o = ball((.20, .15, .07), (0, 0, 0), mat('csh', '#7a2fb0', .7, sheen=.8), g); G = mat('pgold', '#ffc93a', .25, .7, coat=.4, emit=.15); [ball(.022, (s * .17, q * .12, 0), G, g, seg=12) for s in (1, -1) for q in (1, -1)]; return g
def crown(par=None, s=1.0): g = empty(parent=par); g.scale = (s,) * 3; G = mat('pgold', '#ffc93a', .25, .7, coat=.4, emit=.15); lathe([(.10, 0), (.112, 0), (.118, .05), (.106, .05), (.10, 0)], G, parent=g, seg=40); [(tube([(.108 * math.cos(a), .108 * math.sin(a), .04), (.125 * math.cos(a), .125 * math.sin(a), .10), (.06 * math.cos(a), .06 * math.sin(a), .155), (0, 0, .15)], .010, G, g), ball(.014, (.128 * math.cos(a), .128 * math.sin(a), .10), mat('pearl', '#ffffff', .15, coat=1), g, seg=12)) for a in [i * pi / 3 for i in range(6)]]; ball(.025, (0, 0, .175), G, g, seg=14); ball((.092, .092, .09), (0, 0, .05), mat('csh2', '#b8202c', .8, sheen=.6), g, seg=24); return g
def fishy(par=None, s=1.0): g = empty(parent=par); g.scale = (s,) * 3; o = blob([((0, 0, 0), (.14, .032, .050)), ((-.06, 0, 0), (.08, .034, .045)), ((.15, 0, 0), (.045, .012, .022)), ((.20, 0, .028), (.032, .009, .032)), ((.20, 0, -.028), (.032, .009, .032)), ((.02, 0, .05), (.05, .008, .018))], .006, 3, 'fish'); paint(o, lambda c: _mix(rgb('#f4f8fb')[:3], rgb('#3f8fc8')[:3], _ss(-.012, .018, c.z)), 'fsh', .2); o.parent = g; [ball((.011, .006, .011), (-.105, q * .030, .010), mat('pek', '#0a0a0e', .05, coat=1), g, seg=10) for q in (1, -1)]; return g
def board(lines, size, loc, col='#2f5fa8', rot=0, fs=.2, tc='#ffffff', frame='#ffc93a'):
    g = empty(loc); g.rotation_euler.z = rot; w, h = size; box((w + .10, .06, h + .10), (0, .01, 0), mat('bf' + frame, frame, .4, .3), parent=g, bevel=.03); box((w, .07, h), (0, -.005, 0), mat('bb' + col, col, .5), parent=g, bevel=.02); T = mat('bt' + tc, tc, .5, emit=.25); n = len(lines); [text(s, fs * (k if isinstance(k, float) else 1), (0, -.045, h / 2 - h * (i + .5) / n), T, (pi / 2, 0, 0), g, .004) for i, (s, k) in enumerate(l if isinstance(l, tuple) else (l, 1) for l in lines)]; return g
# ---------- shots ----------
def rows(n=5, d=1.25, gap=1.25, y0=.2, face='happy'):
    L = squad(2 * n, face); [place(p, s * gap, y0 + d * i, pi / 2 * s) for k, s in enumerate((1, -1)) for i, p in enumerate(L[k * n:(k + 1) * n])]; return L
def s_inspect():
    """Down the middle of two rows of guards comes something short."""
    zoo(); L = rows(5); [gsal(p) for p in L]; g = penguin('gen', 1.35, True); fill((0, -1, 1.1), 260); cam = Cam(33)
    def f(t, D):
        y = 2.6 - 1.15 * t; g['root'].location = (0, y, 0); waddle(g, t, 2.5); k = math.sin(t * 2.6); g['head'].rotation_euler = (0, 0, .75 * k); gaze(g, t, .6 * k, 0, (1.1,), .30)
        for i, p in enumerate(L): p['head'].rotation_euler = (-.10, 0, 0); blink_p(p, t, (.5 + .37 * (i % 5),))
        cam.put(lerp((.35, -3.5, .95), (.2, -3.4, .75), ease(t / D)), lerp((0, 1, 1.12), (0, 0, .92), ease(t / D)), (0, y, 1), .01, t)
    return f
def s_feathers():
    """Nothing but feathers."""
    zoo(); g = penguin('gen', 1.35, True); L = squad(2, 'wow'); place(L[0], -1.0, 1.35, pi - .2); place(L[1], 1.0, 1.35, pi + .2); fill((0, -.4, 1.1), 130, -3); dr = ball((.014, .010, .022), (0, 0, 0), mat('swt', '#8fd8ff', .05, coat=1, emit=.4), L[1]['head']); cam = Cam(38)
    def f(t, D):
        k = ease((t - .55) / .35); g['body'].rotation_euler = (-.10 * k, 0, 0); g['head'].rotation_euler = (-.28 * k, 0, .1 * math.sin(t * 2)); gaze(g, t, 0, 0, (.35, 1.5), .34); [flip(g, i, .15 + .35 * k + .18 * k * math.sin(t * 22)) for i in (0, 1)]; [(gsal(p), blink_p(p, t, (.7 + i * .2,)), setattr(p['head'], 'rotation_euler', (-.16, 0, (-.12 if i else .12)))) for i, p in enumerate(L)]; dr.location = (.09, .15, .24 - .14 * ((t * .8) % 1)); cam.put(lerp((.35, -3.5, .95), (.15, -2.75, 1.0), ease(t / D)), (0, 0, 1.0), (0, 0, 1.1), .008, t)
    return f
def s_rank():
    """His sign says it too."""
    zoo(castle_=False); rocks([((-1.9, 1.2, .1), (1.3, .9, .8)), ((1.9, 1.5, .1), (1.3, .9, 1.0)), ((0, 2.1, .1), (1.5, .8, .6))]); board([('MAJOR GENERAL', .82), ('SIR NILS OLAV', 1.0), ('PENGUIN', .8)], (1.85, 1.10), (.22, .55, 1.82), '#1f3f8a', -.05, .225); [cyl(.05, 1.4, (x, .62, .7), mat('zpo', '#8a6240', .8)) for x in (-.5, .9)]; g = penguin('gen', 1.35, True); g['root'].location = (-.25, -.35, 0); g['root'].rotation_euler.z = .25; fill((0, -.4, 1.3), 170, -3.4); cam = Cam(33)
    def f(t, D): k = ease((t - .5) / .25); flip(g, 0, lerp(.15, 2.3 + .14 * math.sin(t * 11), k), .2 * k); flip(g, 1, .2); g['head'].rotation_euler = (-.12, 0, lerp(.5, -.25, ease((t - 1.2) / .25))); gaze(g, t, lerp(.8, 0, ease((t - 1.2) / .2)), .3, (.9, 1.9), .30); g['body'].rotation_euler = (0, .03 * math.sin(t * 5), 0); cam.put(lerp((.4, -5.6, 1.35), (.2, -4.8, 1.3), ease(t / D)), (.02, 0, 1.28), None, .008, t)
    return f
def s_march():
    """1972: the guards march in under the zoo sign."""
    zoo('gold'); W = mat('zga', '#3f7f5a', .6); [(box((.35, .35, 3.6), (s * 2.0, 5.0, 1.8), mat('zs', '#a8a49c', .9, bump=.8, bump_scale=5, vary=.3), bevel=.03), ball(.26, (s * 2.0, 5.0, 3.75), mat('zs', '#a8a49c', .9, bump=.8, bump_scale=5, vary=.3))) for s in (1, -1)]; board([('EDINBURGH', .85), ('ZOO', 1.25)], (3.3, 1.25), (0, 4.9, 3.25), '#2f8f5a', 0, .42); L = squad(6); fill((0, -1.5, 1.2), 420, -4.5, 3); cam = Cam(30)
    def f(t, D):
        for i, p in enumerate(L): x, r = (-.55, .55)[i % 2], i // 2; q = t + 0; dz = walk(p, q, 2.6, .50); place(p, x, 4.0 + 1.25 * r - 1.35 * t, pi, dz); arm(p, 0, .9 * math.sin(2 * pi * 1.3 * q + pi), .04, .1); arm(p, 1, .9 * math.sin(2 * pi * 1.3 * q), .04, .1); blink_p(p, t, (.6 + .3 * i,))
        cam.put(lerp((1.0, -5.6, .9), (.4, -5.3, 1.3), ease(t / D)), lerp((0, 2, 2.15), (0, 1, 1.75), ease(t / D)), (0, 2, 1.5), .012, t)
    return f
def s_zoo():
    """Penguins on the rocks; one of them is already standing at attention."""
    zoo('gold', False); pool(); g = penguin('none', 1.35); g['root'].location = (0, 3.85, .40); O = [penguin('none', s) for s in (1.2, 1.25, 1.1)]; P = ((-1.75, 4.7, .98), (1.55, 4.95, 1.02), (-.75, 5.2, 1.22)); [(setattr(o['root'], 'location', q), setattr(o['root'].rotation_euler, 'z', a)) for o, q, a in zip(O, P, (1.3, -1.0, -2.2))]; L = squad(2); place(L[0], -.80, -.15, .18); place(L[1], .80, -.15, -.18); fill((0, 1.2, 1.5), 330, -3, 2.5); cam = Cam(33)
    def f(t, D):
        k = ease((t - .7) / .2); g['body'].rotation_euler.x = lerp(.10, -.05, k); g['head'].rotation_euler = (lerp(.35, -.10, k), 0, 0); gaze(g, t, 0, .1, (.55, 1.6), .20); [flip(g, i, lerp(.45, .04, k)) for i in (0, 1)]; [(waddle(o, t + i, 1.3, .08, .02), gaze(o, t, 0, 0, (.5 + .4 * i,), .1)) for i, o in enumerate(O)]
        for i, p in enumerate(L): arm(p, 1 - i, .8 + (1.0 if i else .0) * ease((t - 1.0) / .25), -.05, .4); p['head'].rotation_euler = (-.05, 0, (.45 if i else -.45) * ease((t - 1.3) / .3)); blink_p(p, t, (.9,))
        cam.put(lerp((.5, -5.4, 2.6), (.1, -3.9, 2.3), ease(t / D)), lerp((0, 3, 1.05), (0, 3.6, 1.15), ease(t / D)), None, .008, t)
    return f
def s_meet():
    """Nose to beak. They tilt the same way."""
    zoo('gold', False); rocks([((-1.9, 2.6, .1), (1.3, .9, .9)), ((1.9, 2.9, .1), (1.3, .9, 1.1))]); g = penguin('none', 1.35); g['root'].location = (-.48, 0, 0); g['root'].rotation_euler.z = pi / 2 - .28; p = guard(); place(p, .66, .05, pi / 2 + .22); p['root'].location.z = -.36; fill((0, -.3, 1.1), 150, -3); cam = Cam(36)
    def f(t, D): k = ease((t - .5) / .25) - 2 * ease((t - 1.1) / .25); q = ease((t - .68) / .25) - 2 * ease((t - 1.28) / .25); [setattr(p['legs'][i], 'rotation_euler', (h, 0, 0)) or setattr(p['knees'][i], 'rotation_euler', (n, 0, 0)) for i, h, n in ((0, 1.45, -1.55), (1, -.05, -1.25))]; p['body'].rotation_euler = (-.16, 0, 0); p['head'].rotation_euler = (-.05, .34 * k, 0); g['head'].rotation_euler = (-.10, .42 * q, 0); gaze(g, t, 0, .2, (.3, 1.6), .12); blink_p(p, t, (.35, 1.5)); [flip(g, i, .15 + .05 * math.sin(t * 6)) for i in (0, 1)]; arm(p, 0, .7, .0, .9); arm(p, 1, .75, .0, .9); cam.put(lerp((.15, -4.2, 1.15), (.05, -3.5, 1.1), ease(t / D)), (.08, 0, .98), None, .006, t)
    return f
def s_name():
    """They hang a name tag on him."""
    zoo('gold', False); rocks([((-1.9, 2.6, .1), (1.3, .9, .9)), ((1.9, 2.9, .1), (1.3, .9, 1.1))]); g = penguin('none', 1.45); L = squad(2); place(L[0], -.72, .75, pi - .35); place(L[1], .72, .75, pi + .35); tg = empty(); box((.50, .035, .25), (0, 0, 0), mat('ntg', '#fff8e4', .6), parent=tg, bevel=.03); box((.52, .03, .27), (0, .006, 0), mat('ntr', '#d8282c', .5), parent=tg, bevel=.03); text('NILS', .105, (0, -.022, .055), mat('ntt', '#1f3f8a', .6), (pi / 2, 0, 0), tg, .003); text('OLAV', .105, (0, -.022, -.055), mat('ntt', '#1f3f8a', .6), (pi / 2, 0, 0), tg, .003); ST = mat('nts', '#d8282c', .7); [tube([(s * .18, .01, .11), (s * .16, .06, .24), (s * .09, .17, .36)], .010, ST, tg) for s in (1, -1)]; fill((0, -.3, 1.2), 150, -3); cam = Cam(36)
    def f(t, D):
        k = ease((t - .25) / .45); b = max(0, t - .7); tg.location = (0, lerp(-.42, -.285, k), lerp(1.75, .76, k)); tg.rotation_euler = (-.10, .16 * math.exp(-b * 3) * math.sin(b * 15) * (b > 0), 0); tg.hide_render = False
        for i, p in enumerate(L): arm(p, 1 - i, lerp(1.5, .55, ease((t - .7) / .2)) + .55 * (1 if t > 1.1 else 0) * abs(math.sin((t - 1.1) * 11)), -.15, lerp(.1, .9, ease((t - .7) / .2))); arm(p, i, .3, .05, .6); p['head'].rotation_euler = (-.22, 0, (.25 if i else -.25)); blink_p(p, t, (.8 + .4 * i,))
        u = ease((t - .9) / .2) - ease((t - 1.7) / .2); g['head'].rotation_euler = (.50 * u - .05, 0, .15 * math.sin(t * 3)); gaze(g, t, 0, -.8 * u, (.6, 1.75), .18); [flip(g, i, .2 + .3 * ease((t - 1.7) / .2) * abs(math.sin(t * 13))) for i in (0, 1)]; cam.put(lerp((.35, -4.3, 1.2), (.15, -3.5, 1.15), ease(t / D)), (0, 0, 1.08), None, .006, t)
    return f
def s_lance():
    """The band slides onto his flipper: one stripe. Salutes."""
    zoo('gold', False, 4); rocks([((-1.9, 3.6, .1), (1.3, .9, .9)), ((1.9, 3.9, .1), (1.3, .9, 1.1))]); g = penguin('lance', 1.45); g['root'].location = (-.32, 0, 0); g['root'].rotation_euler.z = .55; p = guard(); place(p, .80, .25, pi / 2 + .45); fill((0, -.3, 1.2), 160, -3); bn = g['band']; z0 = bn.location.z; cam = Cam(36)
    def f(t, D):
        k = ease((t - .35) / .5); bn.location.z = lerp(-.62, z0, k); bn.scale = (1 + .4 * (1 - k),) * 2 + (1,); [setattr(o, 'hide_render', t < .05) for o in g['all']]; flip(g, 0, lerp(.95, .25, ease((t - .9) / .3)), .1); s = ease((t - 1.75) / .2); psalute(g, s, 1); gsal(p, ease((t - 1.35) / .2)); arm(p, 1, lerp(1.25, .1, ease((t - .9) / .3)), .05, lerp(.3, .15, ease((t - .9) / .3)))
        if t < 1.3: arm(p, 0, lerp(1.2, .1, ease((t - .9) / .3)), .05, .3)
        g['head'].rotation_euler = (-.10 * s, 0, lerp(.35, -.35, ease((t - .95) / .25))); gaze(g, t, .5 - .5 * s, lerp(-.5, .1, s), (.7, 1.5, 2.7), lerp(.1, .34, s)); g['body'].rotation_euler = (-.07 * s, 0, 0); p['head'].rotation_euler = (-.22, 0, 0); blink_p(p, t, (.6, 2.2)); cam.put(lerp((1.15, -3.5, 1.35), (.55, -4.3, 1.25), ease((t - .9) / 1.2)), lerp((-.02, 0, 1.0), (.12, 0, 1.15), ease((t - .9) / 1.2)), None, .006, t)
    return f
def s_later():
    """Ten years later: they march back in, with a cushion."""
    zoo('pale'); g = penguin('lance', 1.35); g['root'].location = (-.15, -1.55, 0); g['root'].rotation_euler.z = pi - .5; L = squad(4); cu = cushion(); fill((0, -.5, 1.2), 320, -4); cam = Cam(33)
    def f(t, D):
        for i, p in enumerate(L): u = min(t, 1.25); y = 3.2 - 1.9 * u + 1.2 * (i // 2); m = t < 1.25; dz = walk(p, t, 2.8, .50 if m else 0); place(p, (-.55, .55)[i % 2], y, pi, dz if m else 0); blink_p(p, t, (.7 + .2 * i,)); [arm(p, j, 1.15, -.28, .35) for j in (0, 1)] if i == 1 else None
        p = L[1]; cu.location = (p['root'].location.x, p['root'].location.y - .50, 1.22 + p['root'].location.z); k = ease((t - .5) / .3); g['head'].rotation_euler = (-.12, 0, .2 * math.sin(t * 2)); [flip(g, i, .15 + .4 * k * abs(math.sin(t * 14))) for i in (0, 1)]; gaze(g, t); cam.put(lerp((.8, -5.2, 1.1), (.55, -4.5, 1.15), ease(t / D)), (.05, 0, 1.30), None, .010, t)
    return f
def s_stripes():
    """Two stripes. Three."""
    zoo('pale', False); g = penguin('corp', 1.45); g['root'].rotation_euler.z = -.95; fill((.3, -.5, 1.1), 100, -2.6, 1.5); p = guard(); place(p, .9, 1.9, pi + .2); gsal(p); G = mat('glow', '#ffd23a', .4, emit=6); SP = [nosh(ball(.016, (0, 0, -9), G, seg=10)) for _ in range(14)]; cam = Cam(42)
    def f(t, D):
        a = .72; k = ease(t / .15) if t < a else ease((t - a) / .15); rank_(g, 'corp' if t < a else 'serg'); q = t if t < a else t - a; g['band'].scale = (1 + .35 * math.exp(-q * 7),) * 3; flip(g, 0, .30 + .10 * math.exp(-q * 6), -.15); flip(g, 1, .2); u = ease((t - a) / .3); g['body'].rotation_euler = (-.09 * u, 0, 0); g['head'].rotation_euler = (-.2 * u, 0, lerp(.75, .2, ease((t - 1.0) / .2))); gaze(g, t, .2, -.5 * (1 - u), (.55, 1.35), lerp(.05, .36, u)); blink_p(p, t, (.5,)); bpy.context.view_layer.update(); c = g['band'].matrix_world.translation
        for i, o in enumerate(SP): an = i * 2 * pi / 14; o.location = c + Vector((math.cos(an) * (.16 + .7 * q), -.12, math.sin(an) * (.16 + .7 * q))); o.scale = (max(.001, 1 - q * 2.2),) * 3
        cam.put(lerp((.35, -2.6, 1.05), (.25, -2.9, 1.1), ease(t / D)), (.12, 0, .98), (.2, -.2, .9), .008, t)
    return f
def s_colonel():
    """Colonel-in-chief: up on a stone, and everybody salutes at once."""
    zoo('pale'); cyl(.62, .62, (0, .9, .31), mat('pln', '#d8d2c4', .8, bump=.4, bump_scale=6), .55); g = penguin('col', 1.35, True); g['root'].location = (0, .85, .62); L = squad(6); [place(p, x, y, pi + (x > 0) * .25 - (x < 0) * .25) for p, (x, y) in zip(L, ((-1.1, .2), (1.1, .2), (-1.55, 1.5), (1.55, 1.5), (-1.0, 2.6), (1.0, 2.6)))]; fill((0, 0, 1.5), 300, -4, 2.6); cam = Cam(32)
    def f(t, D): k = ease((t - .25) / .12); [(gsal(p, k), blink_p(p, t, (.8,)), setattr(p['head'], 'rotation_euler', (.10, 0, 0))) for p in L]; u = ease((t - .5) / .25); g['body'].rotation_euler = (-.10 * u, 0, 0); g['head'].rotation_euler = (-.24 * u, 0, 0); gaze(g, t, 0, -.2, (.4,), .36); [flip(g, i, .12 + .5 * u) for i in (0, 1)]; cam.put(lerp((.5, -5.0, .75), (.2, -5.4, .95), ease(t / D)), (0, .6, 1.38), None, .006 + .02 * math.exp(-max(0, t - .35) * 8) * (t > .35), t)
    return f
def scroll(par=None, s=1.0):
    g = empty(parent=par); g.scale = (s,) * 3; P = mat('parch', '#fbeecb', .8, bump=.3, bump_scale=6, vary=.06); box((.62, .012, .86), (0, 0, 0), P, parent=g, bevel=.004); [cyl(.045, .70, (0, -.01, z), P, parent=g, rot=(0, pi / 2, 0)) for z in (.44, -.44)]; [ball(.055, (q * .36, -.01, z), mat('pgold', '#ffc93a', .25, .7, coat=.4, emit=.15), g, seg=16) for q in (1, -1) for z in (.44, -.44)]; K = mat('ink', '#3a2a5a', .8); c = crown(g, 1.0); c.location = (0, -.06, .17); c.scale = (1, .35, 1); text('KNIGHTHOOD', .078, (0, -.012, .06), K, (pi / 2, 0, 0), g, .002); text('APPROVED', .098, (0, -.012, -.06), mat('ink2', '#c8202c', .7), (pi / 2, 0, 0), g, .002); [box((.42, .004, .010), (0, -.010, -.15 - i * .05), K, parent=g) for i in range(2)]; ball((.06, .018, .06), (0, -.014, -.315), mat('seal', '#d8282c', .35, coat=.5), g, seg=20); return g
def s_king():
    """2008: a royal letter."""
    zoo('day'); p = guard(skin=SK[2], hair='#c8c4bc', stache='#c8c4bc'); place(p, .52, .55, pi + .12); g = penguin('col', 1.35, True); g['root'].location = (-.62, -.05, 0); g['root'].rotation_euler.z = -.35; d = scroll(None, .84); fill((0, -.3, 1.3), 170, -3.2); cam = Cam(36)
    def f(t, D): k = ease((t - .2) / .3); d.location = (.50, -.06, lerp(.80, .92, k)); d.scale = (.84, .84, .84 * max(.06, k)); d.rotation_euler = (0, .02 * math.sin(t * 4), .10); [arm(p, i, lerp(.4, .92, k), -.10, .30) for i in (0, 1)]; p['head'].rotation_euler = (-.12, 0, .10 * math.sin(t * 2.5)); blink_p(p, t, (.7, 1.7)); g['head'].rotation_euler = (-.15, .0, lerp(.9, .15, ease((t - 1.45) / .25))); u = ease((t - 1.45) / .25); gaze(g, t, .5 * (1 - u), .4 * (1 - u), (.9, 1.5), lerp(.05, .32, u)); [flip(g, i, .15 + .1 * math.sin(t * 9) * (1 - u)) for i in (0, 1)]; cam.put(lerp((.3, -4.5, 1.35), (.12, -3.75, 1.3), ease(t / D)), (.02, 0, 1.15), None, .006, t)
    return f
def s_sword():
    """Left shoulder, right shoulder."""
    zoo('day'); g = penguin('col', 1.45, True); rk = ball((.42, .36, .10), (0, 0, .03), mat('csh', '#7a2fb0', .7, sheen=.8)); g['root'].location = (0, 0, .11); p = guard(skin=SK[2], hair='#c8c4bc', stache='#c8c4bc'); place(p, .98, -.22, pi / 2 + .05); sw = empty(); S = mat('swd2', '#f4f8ff', .2, .3, coat=.8, emit=.5); box((.066, .03, .86), (0, 0, .50), S, parent=sw, bevel=.004); G = mat('pgold', '#ffc93a', .25, .7, coat=.4, emit=.15); box((.19, .03, .03), (0, 0, .07), G, parent=sw, bevel=.01); cyl(.017, .14, (0, 0, 0), mat('grp', '#7a2f28', .6), parent=sw); ball(.026, (0, 0, -.08), G, sw, seg=14); L = squad(2); place(L[0], -1.25, 1.9, pi - .3); place(L[1], .2, 2.3, pi); [gsal(q) for q in L]; fill((0, -.3, 1.3), 170, -3.2); cam = Cam(35)
    def f(t, D):
        bow = ease(t / .25) * (1 - ease((t - 1.55) / .25)); g['head'].rotation_euler = (.42 * bow, 0, 0); g['body'].rotation_euler = (.10 * bow, 0, 0); gaze(g, t, 0, -.5 * bow, (), .30 + .55 * bow); [flip(g, i, .10) for i in (0, 1)]; [blink_p(q, t, (.8,)) for q in L]
        xs = lerp(.20, -.20, ease((t - .72) / .32)); up = .22 * math.sin(pi * max(0, min(1, (t - .70) / .36))) + .30 * (1 - ease((t - .15) / .2)) + .4 * ease((t - 1.45) / .25); tip = Vector((xs, -.34, 1.10 + up)); arm(p, 0, 1.28 + .25 * up, .0, .12); arm(p, 1, .1, .1, .2); p['head'].rotation_euler = (-.16, 0, 0); blink_p(p, t, (.5,)); bpy.context.view_layer.update(); h = p['elbows'][0].matrix_world @ Vector((0, .01, -.27)); sw.location = h; sw.rotation_mode = 'QUATERNION'; sw.rotation_quaternion = (tip - h).to_track_quat('Z', 'Y'); cam.put(lerp((.3, -4.3, 1.35), (.1, -3.7, 1.3), ease(t / D)), (.14, 0, 1.15), None, .006, t)
    return f
def s_sir():
    """Sir Nils Olav."""
    zoo('day'); g = penguin('col', 1.45, True); G = mat('glow', '#ffd23a', .4, emit=6); R = random.Random(3); SP = [(nosh(ball(.014, (0, 0, -9), G, seg=10)), R.uniform(0, 2 * pi), R.uniform(.45, .95), R.uniform(0, 1)) for _ in range(34)]; board([('SIR', 1.0)], (.86, .36), (0, -.34, .24), '#b8202c', 0, .30); L = squad(2); place(L[0], -1.15, 1.7, pi - .2); place(L[1], 1.15, 1.7, pi + .2); [gsal(q) for q in L]; fill((0, -.3, 1.2), 130, -3); cam = Cam(36)
    def f(t, D):
        k = ease(t / .3); g['body'].rotation_euler = (-.10 * k, .03 * math.sin(t * 5), 0); g['head'].rotation_euler = (-.30 * k, 0, .35 * math.sin(t * 2.4)); gaze(g, t, 0, -.2, (.9,), .40); [flip(g, i, .12 + .75 * k + .08 * math.sin(t * 8)) for i in (0, 1)]; [blink_p(q, t, (.7 + .2 * i,)) for i, q in enumerate(L)]
        for o, a, r, q in SP: u = (t * .8 + q) % 1; o.location = (r * math.cos(a) * 1.0, .35, 1.0 + r * math.sin(a) + .2 * u); o.scale = (math.sin(pi * u),) * 3
        cam.put(lerp((.3, -3.9, 1.0), (.1, -3.3, 1.0), ease(t / D)), (0, 0, .96), None, .006, t)
    return f
def s_brig():
    """2016. Brigadier. A bigger parade."""
    zoo('day'); L = rows(6, 1.1, 1.2); g = penguin('brig', 1.35, True); fill((0, -1.4, 1.1), 280); cam = Cam(33)
    def f(t, D):
        y = .9 - .95 * t; g['root'].location = (0, y, 0); g['root'].rotation_euler.z = -.6 * ease((t - 1.1) / .3); waddle(g, t, 2.4); flip(g, 0, .5 + .5 * ease((t - 1.1) / .3)); g['head'].rotation_euler = (-.12, 0, .4 * ease((t - 1.1) / .3)); gaze(g, t, 0, 0, (.7, 1.8), .32)
        for i, p in enumerate(L): r = i % 6; gsal(p, ease((t - .55 + .10 * r) / .15)); p['head'].rotation_euler = (-.12, 0, 0); blink_p(p, t, (.5 + .3 * r,))
        cam.put(lerp((-.5, -4.3, .8), (.45, -3.6, .95), ease(t / D)), lerp((0, 1, 1.15), (0, -.6, 1.0), ease(t / D)), (0, y, 1), .008, t)
    return f
def s_major():
    """2023. Major general: brass, flags and confetti."""
    zoo('day'); cyl(.75, .30, (0, .6, .15), mat('pln', '#d8d2c4', .8, bump=.4, bump_scale=6), .70); g = penguin('gen', 1.45, True); g['root'].location = (0, .5, .30); L = squad(6); B = mat('brs', '#ffc23a', .18, .9, coat=.5); H = []; X = ((-1.05, .35), (1.05, .35), (-1.5, 1.5), (1.5, 1.5), (-.85, 2.6), (.85, 2.6))
    for p, (x, y) in zip(L, X): place(p, x, y, pi + .5 * (1 if x > 0 else -1) * .6)
    for p in L[:2]: h = empty(); tube([(0, .02, 0), (0, .22, 0), (0, .42, .0)], .016, B, h); lathe([(.016, 0), (.022, .08), (.045, .15), (.095, .20), (.088, .20), (.014, .02)], B, (0, .40, 0), h, 32).rotation_euler = (-pi / 2, 0, 0); _torus(.05, .010, (0, .24, -.055), B, h, (0, pi / 2, 0)); H.append(h)
    R = random.Random(8); CF = []
    for i in range(110): c = R.choice(('#ff4a5a', '#ffd21f', '#3fb0ff', '#4fd06a', '#ff8ad0')); o = box((.045, .004, .032), (0, 0, -9), mat('cf' + c, c, .5, emit=.3)); CF.append((o, R.uniform(-1.7, 1.7), R.uniform(-1.2, 2), R.uniform(0, 1), R.uniform(0, 6)))
    fill((0, -.2, 1.4), 290, -4, 2.6); cam = Cam(33)
    def f(t, D):
        k = ease((t - 1.3) / .2); g['body'].rotation_euler = (-.09, .05 * math.sin(t * 9), 0); g['head'].rotation_euler = (-.16, 0, .2 * math.sin(t * 3)); gaze(g, t, 0, -.1, (.8, 1.9), .34); flip(g, 0, .6 + .3 * math.sin(t * 9)); psalute(g, k, 1)
        for i, p in enumerate(L):
            blink_p(p, t, (.6 + .2 * i,))
            if i < 2: [arm(p, j, 1.75 + .06 * math.sin(t * 18), -.38, .55) for j in (0, 1)]; bpy.context.view_layer.update(); H[i].matrix_world = p['head'].matrix_world @ __import__('mathutils').Matrix.Translation((0, .17, .085)); p['head'].rotation_euler = (.12 + .05 * math.sin(t * 18), 0, 0)
            else: gsal(p); p['root'].location.z = .0
        for o, x, y, q, a in CF: u = (t * .42 + q) % 1; o.location = (x + .15 * math.sin(t * 5 + a), y, 3.6 * (1 - u)); o.rotation_euler = (t * 6 + a, t * 4, a)
        cam.put(lerp((.5, -5.2, 1.1), (.2, -4.5, 1.2), ease(t / D)), (0, .3, 1.32), None, .010, t)
    return f
def s_fifty():
    """Fifty years: the guard gets old. The penguin does not."""
    zoo('day'); g = penguin('gen', 1.45, True); g['root'].location = (-.42, 0, 0); g['root'].rotation_euler.z = .1; A = [guard(hair='#8a5a30'), guard(hair='#9a948c', stache='#9a948c', glasses=True), guard('happy', False, hair='#f2f0ea', style='long', glasses=True, shirt='#a8543a', pants='#7a6a54', shoes='#5a4030', collar='#f4e8d0')]; beard(A[2]['head'], '#f2f0ea', 1.0); [place(p, .55, .25, pi + .15) for p in A]; cn = empty(); cyl(.014, .86, (0, 0, -.43), mat('axh', '#8a5a34', .5), parent=cn); m = soft('#ffffff', .75, .5); PF = [nosh(ball(.3, (0, 0, -9), m, seg=18)) for _ in range(12)]; fill((0, -.3, 1.2), 170, -3.2); cam = Cam(36)
    def f(t, D):
        n = 0 if t < 1.0 else 1 if t < 2.0 else 2
        def show(o, v): o.hide_render = not v; [show(c, v) for c in o.children]
        [show(p['root'], i == n) for i, p in enumerate(A)]; show(cn, n == 2); p = A[n]; blink_p(p, t, (.5, 1.5, 2.6)); gsal(p) if n < 2 else arm(p, 0, .55, .05, .5); arm(p, 1, .05, .08, .15) if n < 2 else arm(p, 1, 2.3, -.35, .5 + .3 * math.sin(t * 13)); p['body'].rotation_euler.x = (0, -.03, -.16)[n]; p['head'].rotation_euler = ((-.05, -.05, .05)[n], 0, -.1); bpy.context.view_layer.update(); cn.location = p['elbows'][0].matrix_world @ Vector((0, .01, -.27)); q = t - n
        for i, o in enumerate(PF): a = i * 2.4; o.location = (.55 + (.15 + .9 * q) * math.cos(a), -.12 - .1 * (i % 3), .3 + .13 * i + .5 * q) if n and q < .5 else (0, 0, -9); o.scale = (max(.01, 1 - q * 2) * 1.2,) * 3
        k = ease((t - 2.3) / .2); g['head'].rotation_euler = (-.1, 0, -.55 * k); gaze(g, t, -.9 * ease((t - 2.55) / .15) + .4 * (t < 2.3), 0, (.7, 1.7, 2.35), .30); [flip(g, i, .12) for i in (0, 1)]; cam.put(lerp((.3, -4.5, 1.25), (.1, -3.7, 1.2), ease(t / D)), (0, 0, 1.12), None, .006, t)
    return f
def s_psst():
    """He doesn't."""
    zoo('day'); g = penguin('gen', 1.45, True); fill((0, -.3, 1.2), 100, -2.6, 1.6); cam = Cam(44)
    def f(t, D): x = -1 if t < .22 else 1 if t < .46 else 0; gaze(g, t, x * 1.1, 0, (.20, .46), .05); g['head'].rotation_euler = (.0, 0, .18 * x); [flip(g, i, .1) for i in (0, 1)]; cam.put((.1, -2.5 + .25 * t, 1.25), (0, 0, 1.12), None, .004, t)
    return f
def s_three():
    """There have been three."""
    zoo('day'); P = [penguin(r, 1.35, r == 'gen') for r in ('gen', 'serg', 'lance')]; P[1]['root'].rotation_euler.z = -.1; fill((0, -.3, 1.1), 190, -3.2); cam = Cam(33)
    def f(t, D):
        for i, (g, x) in enumerate(zip(P, (0, -.66, .66))): k = ease((t - .08 - .18 * (i - 1)) / .2) if i else 1; g['root'].location = (x * k, .55 * (i > 0), .12 * math.sin(pi * k) * (i > 0)); g['head'].rotation_euler = (-.08, .25 * (x < 0) * k - .25 * (x > 0) * k, 0); gaze(g, t, 0, 0, (.6 + .08 * i,), .15 if i else .30); [flip(g, j, .12 + (.8 * k * abs(math.sin(t * 9)) if i else 0)) for j in (0, 1)]
        cam.put(lerp((.2, -4.2, 1.0), (.1, -4.5, 1.05), ease(t / D)), (0, 0, .98), None, .006, t)
    return f
def s_pass():
    """Portraits of the first two; the third gets the band."""
    sky('#8fb0d0', '#dfe8f0', '#fff0d8', .6); box((10, .1, 6), (0, 1.6, 3), mat('pw', '#2f5f58', .9, bump=.15, bump_scale=14)); box((10, .14, .9), (0, 1.56, .45), mat('pw2', '#e8dcc0', .6)); box((10, 9, .1), (0, -2, -.05), checker('pf', '#f2e8d4', '#8a5a44', 1.6, .25, .4)); area((-2.2, -3.4, 3.4), (0, .8, 1.3), 1.8, 210, '#fff0d8'); area((2.4, -2, 2.6), (0, .8, 1.4), 1.2, 50, '#cfe0ff'); G = mat('pgold', '#ffc93a', .25, .7, coat=.4, emit=.15); BK_ = mat('pbk', '#8fb8d8', .9)
    for i, x in enumerate((-.62, .62)): box((.98, .05, 1.22), (x, 1.53, 2.62), G, bevel=.03); box((.80, .06, 1.04), (x, 1.52, 2.62), BK_); q = penguin(('serg', 'col')[i], 1.02, i == 1); q['root'].location = (x, 1.46, 2.08); q['root'].scale = (1.0, .16, 1.0); q['root'].rotation_euler.z = 0; box((.52, .03, .13), (x, 1.50, 1.88), G, bevel=.01); text(('NILS I', 'NILS II')[i], .09, (x, 1.475, 1.88), mat('ink', '#3a2a18', .8), (pi / 2, 0, 0), None, .002); tube([(x + .30, 1.48, 3.24), (x + .42, 1.47, 3.14), (x + .50, 1.48, 3.02)], .03, mat('blk', '#15161c', .7), None)
    g = penguin('gen', 1.35); p = guard(); place(p, .78, .35, pi / 2 + .45); g['root'].rotation_euler.z = .5; bn = g['band']; z0 = bn.location.z; cam = Cam(33)
    def f(t, D):
        w = min(t, .8); g['root'].location = (lerp(-1.6, -.22, w / .8), .15, 0); waddle(g, t, 2.6) if t < .8 else waddle(g, .0); k = ease((t - .95) / .4); [setattr(o, 'hide_render', t < .9) for o in g['all'] + g['marks']['gen']]; bn.location.z = lerp(-.60, z0, k); flip(g, 0, .9 - .6 * k if t > .75 else .3, .1); s = ease((t - 1.75) / .2); psalute(g, s, 1); [arm(p, j, lerp(1.15, .1, ease((t - 1.4) / .25)), .05, .3) for j in (0, 1)]
        if t > 1.55: gsal(p, ease((t - 1.6) / .2))
        g['head'].rotation_euler = (-.12 * s, 0, lerp(.3, -.35, ease((t - 1.4) / .2))); gaze(g, t, .3, .2 * s, (.6, 1.45, 2.3), lerp(.08, .32, s)); p['head'].rotation_euler = (-.2, 0, 0); blink_p(p, t, (.8, 1.9)); cam.put(lerp((.3, -5.0, 1.6), (.15, -4.5, 1.6), ease(t / D)), (.03, .5, 1.72), None, .006, t)
    return f
def s_map():
    """War council. The only thing captured is the fish."""
    sky(*NIGHT, .8); box((9, .1, 6), (0, 2.4, 3), mat('tw', '#9a7a4c', .95, bump=.5, bump_scale=5, vary=.15)); box((9, 9, .1), (0, 0, -.05), mat('tf', '#7a8a4a', .95, bump=.6, bump_scale=4)); area((0, -1.8, 3.4), (0, .2, .9), 1.3, 130, '#ffe2b0'); area((-2.2, -3.2, 2.0), (0, .4, 1.2), 1.6, 100, '#ffe8cc'); area((2.3, -1, 2.3), (0, .8, 1.3), 1, 35, '#a8c8ff'); D = mat('odesk', '#a8703c', .4, bump=.25, bump_scale=6, vary=.15, coat=.3); box((2.3, 1.15, .07), (0, 0, .80), D, bevel=.02); [box((.1, .1, .78), (x, y, .39), D) for x in (-1.05, 1.05) for y in (-.48, .48)]; box((1.95, .9, .010), (0, 0, .842), mat('mp1', '#58b0d8', .8)); M = mat('mp2', '#e8d08a', .8); [ball((a, b, .012), (x, y, .846), M, seg=30) for x, y, a, b in ((-.55, .05, .34, .3), (-.3, .22, .25, .16), (.62, -.05, .28, .34), (.45, .2, .2, .14))]; T = mat('toy', '#3f7f4a', .4); [(cyl(.030, .012, (x, y, .864), T), cyl(.012, .07, (x, y, .90), T), ball(.016, (x, y, .948), T, seg=12)) for x, y in ((-.62, -.05), (-.5, .08), (-.7, .1), (.6, -.1), (.72, .02), (.55, .08))]; cyl(.19, .016, (.0, -.16, .858), mat('plt', '#ffffff', .2, coat=.8)); fs = fishy(None, 1.15); box((.8, .6, .46), (0, 1.0, .23), D, bevel=.02); g = penguin('gen', 1.35, True); g['root'].location = (0, .92, .46); L = squad(2, 'sad'); place(L[0], -.95, 1.15, pi - .35); place(L[1], .95, 1.15, pi + .35); cam = Cam(35)
    def f(t, D):
        a = 1.50; k = ease((t - a) / .16) * (1 - ease((t - a - .24) / .2)); got = t > a + .18; g['body'].rotation_euler = (.10 + .58 * k, 0, 0); g['head'].rotation_euler = (.28 * (t < a) + .25 * k - .30 * ease((t - a - .5) / .2) * (1 - ease((t - 2.6) / .2)), 0, .35 * math.sin(t * 2.4) * (t < a - .2)); g['root'].location = (0, .92 - .12 * k, .46); [flip(g, i, .15 + .5 * k) for i in (0, 1)]; jaw(g, .8 * (k > .15) + .25 * (got and t < 2.6)); gaze(g, t, .4 * math.sin(t * 2.4) * (t < a), -.5 if t < a else 0, (.6, 2.5, 3.0), .30 if t < a or t > 2.5 else .02)
        bpy.context.view_layer.update()
        if not got: fs.location = (0, -.16, .895); fs.rotation_euler = (pi / 2 - .15, 0, .25); fs.scale = (1.15,) * 3
        else: b = g['head'].matrix_world @ Vector((0, -.235, .03)); u = ease((t - 2.25) / .3); fs.location = b + Vector((0, .15 * u, .0)); fs.rotation_euler = (0, .12 * math.sin(t * 20) * (1 - u), 0); fs.scale = (1.15 * max(.001, 1 - u),) * 3
        for i, p in enumerate(L): w = ease((t - a - .1) / .2); arm(p, 0, .9 * (1 - w) + .2, .0, 1.5 * (1 - w) + .2); arm(p, 1, .6, .0, .8); p['head'].rotation_euler = (-.28 + .15 * w, 0, (.1 if i else -.1) + (.35 if i else -.35) * w); blink_p(p, t, (.8 + .3 * i, a + .5))
        cam.put(lerp((.3, -3.9, 1.95), (.1, -3.2, 1.75), ease(t / D)), (0, .45, 1.27), None, .006, t)
    return f
def s_boots():
    """Dress well: he checks a boot."""
    zoo('day', False); p = guard('wow'); place(p, .30, .35, pi + .1); q = clone_p(p); place(q, -1.0, .45, pi - .1); g = penguin('gen', 1.35, True); g['root'].location = (-.38, -.32, 0); g['root'].rotation_euler.z = 1.15; fill((0, -.3, .9), 150, -3); gs = mat('glow', '#ffffff', .3, emit=9); st = star(None, (.22, -.02, .17), .09, gs); st.rotation_euler.z = -pi / 2; cam = Cam(33)
    def f(t, D): k = ease(t / .25) * (1 - ease((t - .75) / .2)); g['body'].rotation_euler = (.34 * k, 0, 0); g['head'].rotation_euler = (.35 * k - .15 * (1 - k), 0, 0); gaze(g, t, 0, -.6 * k, (.7,), .30); [flip(g, i, .12 + .3 * k) for i in (0, 1)]; gsal(p); p['head'].rotation_euler = (-.30, 0, .1 * math.sin(t * 20) * .4); blink_p(p, t, (.5,)); gsal(q); u = max(0, math.sin(pi * min(1, max(0, (t - .35) / .4)))); st.scale = (1, max(.001, u), max(.001, u)); st.rotation_euler.x = t * 2; cam.put(lerp((.35, -4.4, .95), (.2, -4.0, .9), ease(t / D)), (0, 0, 1.02), None, .006, t)
    return f
def s_fish():
    """Eat your fish."""
    zoo('day', False); g = penguin('gen', 1.45, True); g['root'].location = (-.28, 0, 0); g['root'].rotation_euler.z = .55; p = guard(); place(p, .85, .45, pi / 2 + .5); fs = fishy(None, 1.25); cyl(.15, .24, (.78, -.18, .12), mat('bkt', '#aab4bc', .3, .8), .18); fill((0, -.3, 1.2), 160, -3); cam = Cam(35)
    def f(t, D):
        u = max(0, min(1, (t - .15) / .42)); arm(p, 0, lerp(.5, 1.7, ease(t / .2)), .0, .2); arm(p, 1, .2, .05, .4); bpy.context.view_layer.update(); h = p['elbows'][0].matrix_world @ Vector((0, .03, -.30)); b = g['head'].matrix_world @ Vector((0, -.22, .045)); w = ease((t - .58) / .14); g['head'].rotation_euler = (lerp(0, -.75, ease((t - .1) / .25)) * (1 - ease((t - .82) / .15)), 0, -.35 * (1 - w)); jaw(g, ease((t - .25) / .15) * (1 - ease((t - .66) / .08))); q = h.lerp(b, u); fs.location = q + Vector((0, 0, .85 * math.sin(pi * u))); fs.rotation_euler = (0, -2.5 * u * 2, 0); fs.scale = (1.25 * max(.001, 1 - w),) * 3; gaze(g, t, .3 * (1 - w), .8 * (t < .7), (.85,), .05 if t < .75 else .34); g['body'].rotation_euler = (-.08, 0, 0); [flip(g, i, .2 + .6 * (1 - w) * ease(t / .2) + .5 * w * abs(math.sin(t * 16))) for i in (0, 1)]; p['head'].rotation_euler = (-.1, 0, 0); blink_p(p, t, (.8,)); cam.put(lerp((.3, -4.3, 1.3), (.1, -3.8, 1.3), ease(t / D)), (.1, 0, 1.25), None, .006, t)
    return f
def s_cta():
    """That's an order."""
    zoo('day'); g = penguin('gen', 1.45, True); L = squad(4); [place(p, x, y, pi) for p, (x, y) in zip(L, ((-.55, 1.0), (.55, 1.0), (-1.4, 1.9), (1.4, 1.9)))]; sg = empty((0, .55, 1.98)); box((1.72, .07, .50), (0, 0, 0), mat('phr', '#e8202c', .35, coat=.5, emit=.3), parent=sg, bevel=.12); text('SUBSCRIBE', .25, (0, -.042, -.005), mat('wht', '#ffffff', .4, emit=.8), (pi / 2, 0, 0), sg, .006); fill((0, -.5, 1.3), 220, -3.6, 2.4); cam = Cam(33)
    def f(t, D):
        k = ease((t - .12) / .25); o = ease((t - 1.45) / .18); sg.location.z = lerp(1.0, 2.02, k) + .012 * math.sin(t * 7); sg.scale = (1 + .05 * math.exp(-max(0, t - 1.6) * 5) * math.sin(t * 40) * (t > 1.6),) * 3
        for i, p in enumerate(L):
            if i < 2: [arm(p, j, lerp(.6, 2.45, k), -.22, .25) for j in (0, 1)]
            else: gsal(p, o)
            p['head'].rotation_euler = (-.05, 0, 0); blink_p(p, t, (.6 + .2 * i, 2.1))
        w = ease(t / .9); g['root'].location = (0, lerp(.0, -.75, w), 0); waddle(g, t, 2.6, .13 * (1 - ease((t - .8) / .15))) if t < .95 else waddle(g, 0); g['body'].rotation_euler.x = -.06; e = ease((t - 2.6) / .2); flip(g, 0, lerp(.2, 1.45, o) * (1 - e) + .2 * e, 1.25 * o * (1 - e)); psalute(g, e, 1) if t > 2.5 else flip(g, 1, .2); g['head'].rotation_euler = (-.05 + .12 * math.exp(-max(0, t - 1.5) * 5) * math.sin(t * 20) * (t > 1.5), .0, 0); gaze(g, t, 0, 0, (.5, 1.3, 2.5, 3.3), .36); jaw(g, .5 * (t > 1.45) * abs(math.sin(t * 12)) * (t < 2.3)); cam.put(lerp((.35, -5.2, 1.1), (.12, -4.7, 1.15), ease(t / D)), (0, 0, 1.28), None, .006, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
