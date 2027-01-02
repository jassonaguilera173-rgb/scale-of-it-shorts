"""Episode: This Mailman Is One Year Late (what-if).  Usage: python snail.py SHOT OUT_DIR [first] [last] [step] [--draft]
Walter the snail faces -Y at yaw 0; he is .62 long at size 1 (a cartoon snail, big enough to read next to people)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from hole import street_set
from switch import snowroofs
from frog import flowers, Leaves, fallleaf, flakes
FPS = 24
SHOTS = {'late': 3.1, 'best': 3.2, 'hes': 1.1, 'hat': 1.8, 'walter': 1.4, 'posy': 3.15, 'town': 2.65, 'invite': 3.0, 'map': 3.0, 'noprob': .9, 'eighty': 4.0, 'summer': 2.15, 'autumn': 2.1, 'winter': 1.95, 'spring': 1.65, 'ding': .95, 'opens': 1.7, 'cal': 1.3, 'june': 1.4, 'run': 1.95, 'first': 1.4, 'cta': 3.15}
FAST = {'run'}
GP = dict(skin='#ecc0a0', hair='#f2f2f4', shirt='#8a5ab0', pants='#6a5a4a', shoes='#4a3424', style='short', stache='#f2f2f4', glasses=True)
PO = dict(skin='#c98a62', hair='#2a1810', shirt='#ffd23a', pants='#ff7aa0', shoes='#ffffff', style='bun', scale=.66, head=1.45)
def put(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw; return p
def folk(k, face='happy'): p = person(face=face, **k); lids(p); stand(p); return p
def cap_(parent, s=1.0):
    """Blue mail cap with a brass badge; brim towards -Y."""
    g = empty(parent=parent); g.scale = (s,) * 3; b = mat('cap', '#2456b8', .7, sheen=.5, bump=.3, bump_scale=40); lathe([(0, .088), (.06, .086), (.098, .070), (.102, .052), (.080, .034), (.078, 0)], b, parent=g, seg=48); _torus(.079, .009, (0, 0, .010), mat('capb', '#16264e', .5), g); v = ball((.072, .060, .010), (0, -.062, .004), mat('capv', '#10182c', .15, coat=1), g); v.rotation_euler.x = .28; cyl(.020, .008, (0, -.088, .050), mat('brs', '#e8b53a', .25, .8, emit=.1), parent=g, rot=(pi / 2 - .2, 0, 0)); return g
def letter_(parent=None, s=1.0, front=True):
    """Envelope standing upright, face towards -Y."""
    g = empty(parent=parent); g.scale = (s,) * 3; w = mat('env', '#fff8ea', .85); box((.24, .010, .16), (0, 0, 0), w, parent=g, bevel=.003); box((.035, .004, .045), (.085, -.007, .045), mat('stmp', '#e0483a', .6), parent=g); ln = mat('ink_', '#3a4a7a', .7); [box((l, .003, .008), (-.02, -.0065, z), ln, parent=g) for l, z in ((.12, .0), (.10, -.022))]; h = mat('hrt', '#ff5a8a', .5); [ball((.014, .004, .014), (-.085 + q * .009, -.007, -.048), h, g, seg=12) for q in (1, -1)]; cyl(.022, .004, (-.085, -.007, -.060), h, .001, g, (pi / 2, 0, 0), False) if 0 else None; return g
def snail(mood='happy', hat=True, bag=True, scarf=False):
    """Walter. Returns root, neck (turns/tilts), stalks, lids, hat, shell."""
    g = empty(name='snail'); sk = mat('snk', '#e8b878', .35, coat=.5, sss=.3, bump=.35, bump_scale=26, vary=.1); b = blob([((0, -.02, .030), (.085, .24, .032)), ((0, .22, .022), (.045, .15, .022)), ((0, -.20, .05), (.075, .09, .05)), ((0, -.02, .07), (.07, .13, .05))], .010, 5, 'foot'); b.data.materials.append(sk); b.parent = g; nk = empty((0, -.22, .05), g); b = blob([((0, 0, .02), (.062, .060, .07)), ((0, -.022, .09), (.058, .055, .07)), ((0, -.040, .165), (.080, .074, .070))], .010, 5, 'neck'); b.data.materials.append(sk); b.parent = nk; h = empty((0, -.040, .165), nk); ST, LD = [], []
    for q in (1, -1):
        s = empty((q * .038, -.012, .050), h); tube([(0, 0, 0), (q * .012, -.008, .05), (q * .018, -.012, .085)], .013, sk, s, [1.1, .9, .9]); e = empty((q * .020, -.014, .112), s); ball(.042, (0, 0, 0), mat('sew', '#ffffff', .1, coat=1), e, seg=28); ball((.022, .014, .024), (-q * .004, -.034, .002), mat('ek', '#0c0d12', .05, coat=1), e, seg=18); ball(.007, (-q * .004 + .008, -.047, .011), mat('osp', '#ffffff', .2, emit=2), e, seg=10); l = ball((.046, .046, .046), (0, .002, .0), sk, e, seg=24); l.scale = (.001,) * 3; ST.append(s); LD.append(l); ball((.016, .008, .011), (q * .050, -.058, -.014), mat('chk', '#ff9a8a', .8), h, seg=14)
    k = mat('ek', '#0c0d12', .05, coat=1); w = dict(happy=1, sad=-1, wow=0)[mood]; tube([(.030 * math.sin(a), -.072 - .004 * math.cos(a), -.018 - w * .014 * math.cos(a)) for a in np.linspace(-1.2, 1.2, 9)], .0045, k, h) if w else ball((.012, .006, .016), (0, -.074, -.022), k, h, seg=14)
    sh = empty((0, .045, .215), g); sh.rotation_euler.x = -.12; P, T = [], []; n = 120; c1 = mat('shl', '#c8642a', .3, coat=.7, bump=.35, bump_scale=18, vary=.25)
    for i in range(n): u = i / (n - 1); a = -pi * .55 - u * 2 * pi * 2.6; r = .098 * (1 - u) ** .85; P.append((0, -r * math.cos(a) * 1.0, r * math.sin(a))); T.append(max(.10, (1 - u) ** .8))
    V, F = [], []; nn = 16
    for i in range(n):
        u = i / (n - 1); a = -pi * .55 - u * 2 * pi * 2.6; r = .100 * (1 - u) ** .9; w_ = .078 * max(.12, (1 - u) ** .8); c = Vector((0, -math.cos(a), math.sin(a)))
        for j in range(nn): b_ = 2 * pi * j / nn; V.append(c * (r + w_ * .92 * math.cos(b_)) + Vector((w_ * 1.25 * math.sin(b_) * (1 + .5 * u), 0, 0)))
    F = [(i * nn + j, i * nn + (j + 1) % nn, (i + 1) * nn + (j + 1) % nn, (i + 1) * nn + j) for i in range(n - 1) for j in range(nn)]; me = bpy.data.meshes.new('shell'); me.from_pydata(V, [], F); me.materials.append(c1); o = bpy.data.objects.new('shell', me); bpy.context.collection.objects.link(o); o.parent = sh; [setattr(p, 'use_smooth', True) for p in me.polygons]; me.materials.append(mat('shl2', '#f0b868', .3, coat=.7, vary=.15)); [setattr(p, 'material_index', int((p.index // nn) % 9 < 2)) for p in me.polygons]
    ball((.088, .078, .078), (0, .016, -.095), c1, sh, seg=24); hh = None
    if hat: hh = cap_(h, .86); hh.location = (0, .012, .060); hh.rotation_euler.x = .10
    if bag: lt = mat('bag', '#9a5a2a', .6, bump=.4, bump_scale=30); bg = empty((.118, .05, .15), g); box((.045, .15, .11), (0, 0, 0), lt, parent=bg, bevel=.015); box((.052, .155, .055), (.003, 0, .032), mat('bag2', '#7a4420', .6), parent=bg, bevel=.012); cyl(.010, .008, (.030, 0, .010), mat('brs', '#e8b53a', .25, .8, emit=.1), parent=bg, rot=(0, pi / 2, 0)); tube([(.10, -.01, .19), (.07, .02, .30), (0, .03, .405), (-.09, .03, .30), (-.11, .04, .12)], .010, lt, g)
    if scarf: sc = mat('scf', '#e0322e', .95, sheen=.6, bump=.8, bump_scale=60); _torus(.066, .022, (0, -.026, .088), sc, nk).rotation_euler.x = .2; box((.040, .016, .11), (.055, -.072, .030), sc, (.2, 0, -.1), nk, .006); [box((.006, .014, .018), (.043 + .012 * i, -.080, -.030), sc, (.2, 0, 0), nk) for i in range(3)]
    return dict(root=g, neck=nk, head=h, stalks=ST, lids=LD, hat=hh, shell=sh)
def crawl(s, t, x, y, yaw=0, size=1.0, z=0, sp=1):
    """Place Walter with a gentle crawl: stretch, shell sway, stalk bob."""
    a = math.sin(t * 5 * sp); s['root'].location = (x, y, z); s['root'].rotation_euler.z = yaw; s['root'].scale = (size, size * (1 + .05 * a * (sp > 0)), size); s['shell'].rotation_euler = (-.12 + .05 * a, .03 * math.sin(t * 2.5), 0); s['neck'].rotation_euler = (.05 * a, 0, .10 * math.sin(t * 1.4)); [setattr(k, 'rotation_euler', (.10 * math.sin(t * 3 + i * 1.5), (1, -1)[i] * (.12 + .08 * math.sin(t * 2.3 + i)), 0)) for i, k in enumerate(s['stalks'])]
def sblink(s, t, times): k = max([ease(1 - abs(t - a) / .10) for a in times] + [0]); [setattr(l, 'scale', (max(.001, 1 if k > .1 else 0),) * 2 + (max(.001, k),)) for l in s['lids']]
def slime(x0, y0, x1, y1, w=.05): return box((w, math.hypot(x1 - x0, y1 - y0), .004), ((x0 + x1) / 2, (y0 + y1) / 2, .012), mat('slm', '#dff4ff', .04, coat=1, emit=.12), (0, 0, math.atan2(y1 - y0, x1 - x0) - pi / 2))
def sunny(c=('#2f86e8', '#9ad4ff', '#f0faff'), e=4.4, a=42): sky(*c, 1.0); return sun((math.radians(a), math.radians(-22), math.radians(-28)), e, '#fff0d0', .02)
SEAS = dict(summer=('#62b334', '#5aa33a'), autumn=('#b8a03a', '#e07a2a'), winter=('#eef5ff', '#e8f2fc'), spring=('#7acb4a', '#f4a8c8'))
def town(season='summer', far=True):
    """Street seen from a low pavement: near at y<2 a kerb strip for Walter, houses behind."""
    dict(summer=lambda: sunny(), autumn=lambda: sunny(('#5a9ae0', '#ffd8a0', '#fff0d0'), 4.0, 56), winter=lambda: sunny(('#8ab0e0', '#c8dcf4', '#f4f8ff'), 2.6, 55), spring=lambda: sunny(('#3f9fe8', '#b8e4ff', '#fff4fa')))[season](); G, Lf = SEAS[season]; W_ = season == 'winter'; g = empty(); gr = mat('tgr' + season, G, .95, bump=1, bump_scale=4, vary=.25, sss=.2 if W_ else 0); box((90, 60, .1), (0, 36, -.06), gr); pv = mat('pv' + season, '#f0f5fc' if W_ else '#d4c8b4', .85, bump=.35, bump_scale=8, vary=.12); [box((.96, .96, .1), (-8 + i, -2.5 + j, -.05), pv, bevel=.02) for i in range(17) for j in range(4)]; box((90, .22, .16), (0, 1.15, -.02), mat('kb', '#b8b0a4', .85), bevel=.03); box((90, 3.4, .06), (0, 2.95, -.05), mat('rd' + season, '#dfe8f2' if W_ else '#565a64', .85, bump=.4, bump_scale=9, vary=.15)); [box((.9, .10, .01), (-9 + i * 2, 2.95, -.012), mat('ln', '#f7f3e2', .7)) for i in range(10) if not W_]; C_ = ('#f4d9a6', '#a8cfd6', '#e9a48d', '#dfe5cd', '#c3b5dc'); R_ = ('#8e3f34', '#4b5563', '#6b4a38')
    if far:
        for i, x in enumerate((-13, -4.2, 4.8, 14)): house((x, 13.5, 0), C_[i % 5], '#f4f9ff' if W_ else R_[i % 3], g, seed=i + 3)
        [tree((x, 8.6, 0), h, g, i, Lf) for i, (x, h) in enumerate(((-8.5, 4.5), (.4, 5), (9.4, 4.6)))]; fw = mat('fence', '#f8f4ea', .6); [box((.13, .03, .8), (-11 + i * .22, 6.3, .4), fw, bevel=.01) for i in range(100)]; [box((23, .03, .09), (0, 6.33, z), fw) for z in (.28, .58)]
    return g
def heart(s=.1, parent=None): m = mat('hrt', '#ff5a8a', .4, emit=.6); V = []; n = 40; g = empty(parent=parent); pts = [(16 * math.sin(a) ** 3, 13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) for a in np.linspace(0, 2 * pi, n, endpoint=False)]; me = bpy.data.meshes.new('ht'); me.from_pydata([(x * s / 16, 0, z * s / 16) for x, z in pts], [], [tuple(range(n))]); me.materials.append(m); o = bpy.data.objects.new('ht', me); bpy.context.collection.objects.link(o); md = o.modifiers.new('s', 'SOLIDIFY'); md.thickness = s * .35; o.parent = g; return g

# ---------- Grandpa's porch ----------
def porch(season='summer'):
    """Grandpa's front door and steps, street side; returns door hinge (opens inwards) and bell position."""
    sunny(); gr = mat('pgr', '#6abf3a', .95, bump=1, bump_scale=4, vary=.3); box((60, 30, .1), (0, -8, -.35), gr); w = mat('pwl', '#f6e0b0', .85, bump=.2, bump_scale=6, vary=.06); wh = mat('bwh', '#fffaf0', .5); [box(s, l, w) for s, l in (((3.5, .2, 4), (-2.27, 1.5, 2)), ((3.5, .2, 4), (2.27, 1.5, 2)), ((1.04, .2, 1.7), (0, 1.5, 3.0)))]; [box((3.5, .03, .03), (q * 2.27, 1.39, .25 + .25 * i), mat('pwl2', '#e4c890', .85)) for i in range(15) for q in (1, -1)]; [box(s, l, wh, bevel=.01) for s, l in (((.12, .28, 2.2), (-.56, 1.46, 1.08)), ((.12, .28, 2.2), (.56, 1.46, 1.08)), ((1.3, .28, .13), (0, 1.46, 2.2)))]; box((2.6, 1.7, .22), (0, .6, -.11), mat('pdk', '#b87a4a', .7, bump=.4, bump_scale=7, vary=.15), bevel=.02); box((1.6, .5, .12), (0, -.45, -.25), mat('pdk', '#b87a4a', .7, bump=.4, bump_scale=7, vary=.15), bevel=.02); [box((2.6, .012, .01), (0, -.1 + .2 * i, .002), mat('pdl', '#8a5630', .8)) for i in range(8)]; box((.9, .5, .025), (0, .85, .012), mat('matt', '#8a6a3a', 1, bump=1, bump_scale=40), bevel=.01); text('HELLO', .15, (0, .85, .03), mat('mti', '#3a2a1a', .9), (0, 0, 0), depth=.002); d = empty((-.49, 1.47, 0)); box((.98, .07, 2.12), (.49, 0, 1.07), mat('pdr', '#d8443a', .4, coat=.5), parent=d, bevel=.015); [box((.34, .02, .6), (.49 + q * .21, -.04, z), mat('pdr2', '#b8342c', .4, coat=.5), parent=d, bevel=.02) for q in (1, -1) for z in (.55, 1.45)]; ball(.045, (.87, -.08, 1.0), mat('brs', '#e8b53a', .25, .8, emit=.1), d); box((.44, .025, .09), (.49, -.045, .98), mat('brs', '#e8b53a', .25, .8, emit=.1), parent=d, bevel=.01); text('7', .18, (.49, -.045, 1.90), mat('brs', '#e8b53a', .25, .8, emit=.1), parent=d, depth=.01); bp = empty((.64, 1.30, .62)); box((.09, .03, .15), (0, 0, 0), mat('blp', '#3a3f4a', .4), parent=bp, bevel=.01); ball((.025, .02, .025), (0, -.018, 0), mat('blb', '#fff0b0', .3, emit=2), bp, seg=16); box((3, .1, 3), (0, 3.4, 1.5), mat('inr', '#e8a868', .9)); box((3, 2, .05), (0, 2.5, -.03), mat('inf', '#9a6a40', .6)); pt((0, 2.4, 2.2), 30, '#ffd8a0', .3)
    for q in (1, -1): pz = mat('potp', '#c8683a', .8); cyl(.15, .26, (q * .98, .95, .13), pz, .19); R = random.Random(4 + q); [ball(.075, (q * .98 + R.uniform(-.17, .17), .93 + R.uniform(-.12, .12), .36 + R.uniform(0, .16)), mat('pfl%d' % (i % 3), ('#ff6a9a', '#ffd23a', '#ffffff')[i % 3], .7), seg=14) for i in range(12)]; ball((.21, .18, .15), (q * .98, .96, .34), mat('bush', '#4f9a34', .95, bump=1, bump_scale=10), seg=20)
    area((-1.4, -2.6, 2.6), (0, .9, .7), 1.5, 40, '#fff4e0'); return d, bp
def s_late():
    """One year late: Walter on the doorstep, letter stamped LATE."""
    porch(); s = snail(); l = letter_(s['root'], 1.25); st = empty((0, 0, 0), l); box((.20, .006, .07), (0, -.012, 0), mat('red', '#e0261e', .6), (0, 0, 0), st, .008); text('1 YEAR LATE', .028, (0, -.017, -.001), mat('wht_', '#ffffff', .5), parent=st, depth=.001); st.rotation_euler.y = -.18; cam = Cam(33)
    def f(t, D): crawl(s, t, lerp(.10, .0, ease(t / .8)), lerp(.55, .68, ease(t / .8)), .15, 1.75, 0, .6); s['neck'].rotation_euler.x = .06; l.location = (-.16, -.245, .13 + .006 * math.sin(t * 4)); l.rotation_euler = (0, .06 * math.sin(t * 3), .1); k = ease((t - 1.15) / .12); st.scale = (lerp(2.2, 1, k),) * 3 if k > 0 else (.001,) * 3; sblink(s, t, (.7, 2.2)); cam.put(lerp((.25, -1.9, .85), (.05, -1.35, .62), ease(t / D)), (-.05, .5, .46), None, .004 + .008 * math.exp(-max(0, t - 1.25) * 8) * (t > 1.25), t * 3)
    return f
def s_best():
    """The best delivery of his life: confetti hearts on the porch."""
    d, _ = porch(); s = snail(); gp = folk(GP, 'happy'); H = [heart(.05 + .02 * (i % 3)) for i in range(14)]; l = letter_(None, .9); d.rotation_euler.z = 1.7; cam = Cam(32)
    def f(t, D):
        put(gp, .26, 1.12, pi + .1, .02 + .04 * abs(math.sin(t * 7)) * (t > .8)); [arm(gp, j, 1.15, -.34, 1.15, .3) for j in (0, 1)]; l.location = (.26, .78, 1.13 + .04 * abs(math.sin(t * 7)) * (t > .8)); l.rotation_euler.y = .08 * math.sin(t * 5); blink_p(gp, t, (.9, 2.3)); gp['head'].rotation_euler = (.12, .07 * math.sin(t * 3), .2); crawl(s, t, -.42, .42, .25, 1.45, 0, .5); s['root'].location.z = .05 * abs(math.sin(t * 7)) * (t > .8); sblink(s, t, (1.4,))
        for i, h in enumerate(H): u = (t * .45 + i / 14) % 1; h.location = (-.9 + 1.8 * ((i * .37) % 1) + .08 * math.sin(t * 3 + i), .35 + .5 * ((i * .61) % 1), .4 + 1.9 * u); h.rotation_euler = (0, .3 * math.sin(t * 3 + i), .4 * math.sin(t * 2 + i)); h.scale = (min(1, u * 6, (1 - u) * 6),) * 3
        cam.put(lerp((-.25, -2.3, .9), (.05, -3.0, 1.2), ease(t / D)), lerp((-.2, .6, .7), (-.02, .8, 1.02), ease(t / D)), None, .004, t)
    return f
def s_hes():
    """He's a snail: side view, leaving a shiny trail."""
    town(); s = snail(); tr = slime(-2, .1, .0, .1, .12); cam = Cam(34)
    def f(t, D): x = -.05 + .06 * t; crawl(s, t, x, .1, pi / 2, 1.9, 0, 1); s['neck'].rotation_euler.z = -.75; tr.location.x = x - 1.3; sblink(s, t, (.9,)); cam.put(lerp((.05, -1.9, .55), (.0, -2.4, .7), ease(t / D)), (.0, .1, .48), None, .004, t)
    return f
def s_hat():
    """He's very proud of the hat: he admires himself in a hand mirror."""
    town(); s = snail(); m = empty((-.30, -.30, .0)); cyl(.030, .5, (0, 0, .25), mat('mrh', '#e8b53a', .25, .8, emit=.1), parent=m); _torus(.25, .030, (0, 0, .70), mat('mrh', '#e8b53a', .25, .8, emit=.1), m, (pi / 2, 0, 0)); cyl(.25, .012, (0, 0, .70), mat('mirr', '#f4f8ff', .02, 1), parent=m, rot=(pi / 2, 0, 0)); cyl(.14, .03, (0, 0, .015), mat('mrh', '#e8b53a', .25, .8, emit=.1), parent=m); m.rotation_euler.z = -.95 + pi; SP = [star_(.05) for _ in range(5)]; cam = Cam(34)
    def f(t, D): crawl(s, t, .22, .12, -.30, 1.85, 0, .4); k = math.sin(t * 7) * (t > .3) * (t < 1.1); s['hat'].rotation_euler = (.10 + .05 * k, .16 * k, 0); s['hat'].location.z = .060 + .012 * max(0, k); s['neck'].rotation_euler.z = -.35 + .5 * ease((t - 1.05) / .25); s['head'].rotation_euler.x = -.12; sblink(s, t, (1.35,)); [(setattr(o, 'location', (.16 + .26 * math.cos(i * 1.3 + .4), -.45, 1.02 + .15 * math.sin(i * 1.3 + .4))), setattr(o, 'scale', (max(.001, math.sin(pi * max(0, min(1, (t - .35 - .2 * i) / .45)))),) * 3)) for i, o in enumerate(SP)]; cam.put(lerp((.05, -2.2, .85), (.10, -1.8, .78), ease(t / D)), (.02, .0, .62), None, .004, t)
    return f
def star_(r): m = mat('stk', '#fff2a0', .4, emit=4); me = bpy.data.meshes.new('st'); P = [((r if i % 2 == 0 else r * .28) * math.sin(i * pi / 4), 0, (r if i % 2 == 0 else r * .28) * math.cos(i * pi / 4)) for i in range(8)]; me.from_pydata(P, [], [tuple(range(8))]); me.materials.append(m); o = bpy.data.objects.new('st', me); bpy.context.collection.objects.link(o); return o
def office():
    """Little post office: pigeonholes full of letters and a counter."""
    sky('#5a7ab8', '#a8c0e8', '#e8f0ff', .8); wl = mat('owl_', '#3f6ab0', .9); wd = mat('ofw', '#c8884a', .6, bump=.3, bump_scale=6, vary=.15); box((6, .1, 4), (0, 2.2, 2), wl); box((3.2, .36, 1.9), (0, 2.0, 1.75), mat('ofd', '#8a5628', .7)); R = random.Random(2); [box((.05, .40, 1.95), (-1.55 + .44 * i, 1.97, 1.75), wd) for i in range(8)]; [box((3.2, .40, .05), (0, 1.97, .82 + .37 * i), wd) for i in range(6)]; E_ = [mat('e%d' % i, c, .8) for i, c in enumerate(('#fff8ea', '#ffe0e8', '#e0f0ff', '#fff0b8'))]; [box((.03, .22, R.uniform(.16, .26)), (-1.40 + .44 * i + .055 * k, 1.84, .96 + .37 * j), R.choice(E_), (0, R.uniform(-.2, .2), 0)) for i in range(7) for j in range(5) for k in range(R.randrange(1, 6))]; box((5, .8, .08), (0, .5, .58), wd, bevel=.02); box((5, .06, .6), (0, .2, .28), wd); box((6, 5, .1), (0, 0, -.05), mat('off', '#d8c8b0', .5)); area((-1.4, -2.4, 2.8), (0, .5, .9), 1.5, 90, '#fff0d8')
def s_walter():
    """His name is Walter."""
    office(); s = snail(); n = empty((-.02, .20, .705)); box((.52, .05, .17), (0, 0, 0), mat('npl', '#2a3a5a', .4, coat=.4), parent=n, bevel=.015); text('WALTER', .10, (0, -.03, -.003), mat('brs', '#e8b53a', .25, .8, emit=.1), parent=n, depth=.004); cam = Cam(34)
    def f(t, D): crawl(s, t, .0, .74, .10, 1.5, .62, .5); s['neck'].rotation_euler.y = .10 * math.sin(t * 6); sblink(s, t, (.7,)); k = ease((t - .15) / .2); n.scale = (max(.001, k * (1 + .2 * math.sin(pi * k))),) * 3; cam.put(lerp((.15, -1.5, 1.30), (.05, -1.15, 1.18), ease(t / D)), (0, .5, 1.00), None, .004, t)
    return f
def s_posy():
    """Posy hands Walter his first letter."""
    town(); s = snail(); p = folk(PO); l = letter_(None, 1.3); bx = mat('ppb', '#e0392e', .35, coat=.6); cyl(.26, 1.15, (1.15, .55, .57), bx); ball((.28, .28, .16), (1.15, .55, 1.15), bx); box((.26, .05, .05), (1.15, .29, .95), mat('blk', '#14161c', .4)); cyl(.29, .10, (1.15, .55, .05), mat('blk', '#14161c', .4)); cam = Cam(33)
    def f(t, D):
        put(p, .34, .55, pi - .75, .02); k = ease((t - .3) / .8); sit_ = .0; arm(p, 0, .3, .1, .5); arm(p, 1, lerp(1.5, .95, k), -.12, .15); p['body'].rotation_euler.x = .25 * k; p['head'].rotation_euler = (.15 * k, 0, .1); blink_p(p, t, (1.0, 2.5)); crawl(s, t, -.50, .22, .80, 1.6, 0, .4); s['neck'].rotation_euler.x = -.22 * k; sblink(s, t, (1.5,)); q = ease((t - 1.9) / .5); a, b = lerp(Vector((.10, .12, .95)), Vector((.04, .06, .66)), k), Vector((-.20, -.02, .34)); l.location = lerp(a, b, q); l.rotation_euler = (0, .1 * math.sin(t * 3), .1); l.scale = (lerp(1.3, 1.0, q),) * 3; s['root'].location.z = .05 * abs(math.sin((t - 2.2) * 9)) * (t > 2.3)
        cam.put(lerp((.0, -3.1, 1.1), (-.05, -2.5, .95), ease(t / D)), lerp((.0, .3, .78), (-.06, .3, .68), ease(t / D)), None, .004, t)
    return f
def s_town():
    """Grandpa lives on the other side of town: a very long street."""
    sunny(); street_set(6, False); [box((22, 200, .12), (s * 17.6, 50, .03), mat('grass', '#62b334', .9, bump=.9, bump_scale=3, vary=.3)) for s in (1, -1)]; s = snail(); g = empty(); house((0, 86, 0), '#f6e0b0', '#8e3f34', g, seed=4); pin = empty((0, 80, 15)); r = mat('pinr', '#ff3a3a', .2, coat=.8, emit=.7); ball(3.0, (0, 0, 3), r, pin); cyl(.05, 5, (0, 0, -1.2), r, 2.2, pin); ball(1.2, (0, -2.4, 3), mat('wht_', '#ffffff', .5, emit=.8), pin); tx = text('GRANDPA', 4.6, (0, 79, 24), mat('t47', '#ffffff', .4, emit=.9), depth=.3); cam = Cam(30)
    def f(t, D): crawl(s, t, .0, -1.6 + .05 * t, pi, 1.0, .01, 1); pin.location.z = 15 + 1.2 * abs(math.sin(t * 4)); k = ease((t - .5) / .25); tx.scale = (max(.001, k * (1 + .2 * math.sin(pi * k))),) * 3; cam.put(lerp((.15, -3.2, .75), (.3, -5.0, 1.7), ease(t / D)), lerp((0, 4, .95), (0, 12, 2.0), ease(t / D)), None, .005, t)
    return f
def balloon(c, parent=None): g = empty(parent=parent); ball((.15, .15, .18), (0, 0, .6), mat('bln' + c, c, .15, coat=1, sss=.2), g); cyl(.02, .04, (0, 0, .41), mat('bln' + c, c, .15, coat=1, sss=.2), .008, g); tube([(0, 0, .40), (.02, 0, .2), (0, 0, -.2)], .004, mat('str', '#ffffff', .8), g); return g
def cake(parent=None, s=1.0):
    g = empty(parent=parent); g.scale = (s,) * 3; a, b = mat('ck1', '#ffb0cc', .5, sss=.3), mat('ck2', '#fff4e0', .6, sss=.3); cyl(.24, .16, (0, 0, .09), a, parent=g); cyl(.245, .03, (0, 0, .175), b, parent=g); cyl(.16, .13, (0, 0, .25), a, parent=g); cyl(.165, .03, (0, 0, .32), b, parent=g); [ball(.022, (.235 * math.cos(x), .235 * math.sin(x), .175), b, g, seg=12) for x in np.arange(0, 6.2, .42)]; F = []
    for i in range(6): x = i * pi / 3; cyl(.010, .10, (.10 * math.cos(x), .10 * math.sin(x), .38), mat('cnd%d' % (i % 3), ('#4fa8f0', '#ffd23a', '#5ad07a')[i % 3], .5), parent=g); F.append(ball((.012, .012, .022), (.10 * math.cos(x), .10 * math.sin(x), .445), mat('flm', '#ffb040', .4, emit=14), g, seg=10))
    return g, F
def s_invite():
    """The letter: Come to my birthday party! June first!"""
    sunny(); box((8, .1, 6), (0, 1.2, 1), mat('ivb', '#8ad0f0', .9)); area((-1.4, -2.5, 2.6), (0, 0, 1), 1.5, 60, '#fff4e4'); g = empty((0, 0, 1.0)); box((1.12, .03, 1.5), (0, 0, 0), mat('crd', '#fff8ea', .85), parent=g, bevel=.02); C_ = ('#e0483a', '#2f8fd8', '#2fa860', '#e08a1e', '#8a5ac8'); I = [mat('cr%d' % i, c, .8) for i, c in enumerate(C_)]; T = []
    for i, (s, z, q) in enumerate((('COME TO MY', .52, .135), ('BIRTHDAY', .34, .17), ('PARTY!', .14, .20), ('JUNE 1!', -.58, .20))): e = empty((0, -.022, z), g); text(s, q, (0, 0, 0), I[i], parent=e, depth=.004); e.rotation_euler.y = (-.03, .03, -.04, .05)[i]; T.append(e)
    ce = empty((0, -.03, -.40), g); [box((w, .012, h), (0, 0, z), I[k], parent=ce, bevel=.01) for w, h, z, k in ((.50, .18, .08, 0), (.32, .14, .24, 1))]; [(box((.02, .012, .09), (x, 0, .355), I[3], parent=ce), ball((.014, .008, .024), (x, 0, .42), mat('flm', '#ffb040', .4, emit=3), ce, seg=10)) for x in (-.1, 0, .1)]; B = [balloon(c) for c in ('#ff5a6a', '#ffd23a', '#5ad07a', '#4fa8f0')]; cam = Cam(33)
    def f(t, D): g.rotation_euler = (-.04, .02 * math.sin(t * 2), .12 * math.sin(t * 1.3)); [(lambda k: setattr(e, 'scale', (max(.001, k * (1 + .25 * math.sin(pi * k))),) * 3))(ease((t - a) / .22)) for e, a in zip(T, (.05, .6, 1.05, 1.75))]; [setattr(b, 'location', ((-.72, .74, -.66, .70)[i] + .03 * math.sin(t * 2 + i), (.1, .2, -.15, -.1)[i], (.75, .95, -.10, .0)[i] + .05 * math.sin(t * 2.4 + i))) for i, b in enumerate(B)]; cam.put(lerp((.1, -2.7, 1.1), (0, -2.45, 1.05), ease(t / D)), (0, 0, 1.02), None, .004, t)
    return f
def s_map():
    """Walter checks a map: five and a half miles."""
    town(); s = snail('wow'); g = empty((.0, -.10, .62)); box((1.15, .02, .80), (0, 0, 0), mat('mpp', '#f4ecd0', .9), parent=g, bevel=.01); gm = mat('mpg', '#b8dc9a', .9); [box((w, .006, h), (x, -.012, z), gm, parent=g, bevel=.01) for w, h, x, z in ((.32, .26, -.36, .22), (.30, .26, .02, .22), (.28, .26, .38, .22), (.32, .30, -.36, -.14), (.30, .30, .02, -.14), (.28, .30, .38, -.14))]; box((1.13, .007, .05), (0, -.013, -.325), mat('mpb', '#8ac8f0', .6), parent=g); P = [(-.46, -.30), (-.185, -.30), (-.185, .035), (.205, .035), (.205, .33), (.46, .33)]; L = [0]; [L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1])) for a, b in zip(P, P[1:])]
    def at(u):
        d = u * L[-1]
        for i in range(5):
            if d <= L[i + 1] + 1e-9: k = (d - L[i]) / (L[i + 1] - L[i]); return lerp(P[i][0], P[i + 1][0], k), lerp(P[i][1], P[i + 1][1], k)
        return P[-1]
    rd = mat('rt', '#ff3a2a', .5, emit=.6); DT = [ball((.014, .008, .014), (at(i / 47)[0], -.018, at(i / 47)[1]), rd, g, seg=10) for i in range(48)]; hs = empty((.46, -.02, .33), g); box((.08, .02, .07), (0, 0, 0), rd, parent=hs); cyl(.07, .05, (0, 0, .06), mat('rt2', '#8a2a20', .6), .002, hs, smooth=False); tx = text('5.5 MILES', .20, (0, -.05, .53), mat('t48', '#c8281e', .5, emit=.3), parent=g, depth=.01); cam = Cam(33)
    def f(t, D): crawl(s, t, .0, .72, 0, 1.75, .0, .3); s['neck'].rotation_euler.z = .25 * math.sin(t * 2.5); s['root'].location.z = .44; g.location.z = .46; g.rotation_euler = (-.12, 0, .03 * math.sin(t * 2)); k = ease((t - .5) / 1.2); [setattr(o, 'hide_render', i / 47 > k) for i, o in enumerate(DT)]; q = ease((t - 1.7) / .22); tx.scale = (max(.001, q * (1 + .25 * math.sin(pi * q))),) * 3; tx.location.z = .80; sblink(s, t, (.4, 2.4)); cam.put(lerp((.1, -2.4, .95), (0, -2.15, .85), ease(t / D)), (0, .0, .66), None, .004, t)
    return f
def s_noprob():
    """No problem: a very confident snail."""
    town(); s = snail(); cam = Cam(36)
    def f(t, D): crawl(s, t, 0, .1, .15, 2.0, 0, .5); k = ease((t - .1) / .2); s['neck'].rotation_euler = (-.10 * k, 0, .1); s['hat'].rotation_euler.y = -.22 * k; l = s['lids'][0]; w = ease((t - .35) / .1) * (1 - ease((t - .7) / .1)); l.scale = (1, 1, w) if w > .05 else (.001,) * 3; cam.put(lerp((.1, -1.9, .75), (.04, -1.5, .68), ease(t / D)), (0, -.2, .58), None, .004, t)
    return f
def s_eighty():
    """On a good day: eighty feet, along a tape measure, overtaken by everybody."""
    town(); s = snail(); y_ = mat('tpy', '#ffd23a', .5); k_ = mat('blk', '#14161c', .4); tp = box((9, .16, .012), (0, -.42, .012), y_, bevel=.003); [box((.012, .08 if i % 5 else .14, .004), (-4.4 + .1 * i, -.42, .021), k_) for i in range(88)]; [text(str(n), .11, (-3.2 + .8 * i, -.60, .03), mat('t47', '#ffffff', .4, emit=.9), (.6, 0, 0), depth=.004) for i, n in enumerate(range(0, 90, 10))]; tr = slime(-3, 0, 0, 0, .12); tt = rturtle(); tt = tt if not isinstance(tt, tuple) else tt[0]; tt.scale = (1.6,) * 3; an = [ball((.018, .026, .018), (0, 0, 0), k_, seg=12) for _ in range(9)]; fl = [ball((.055, .008, .04), (0, 0, 0), mat('btf', '#4fb0ff', .6, emit=.3), seg=14) for _ in (0, 1)]; tx = text('80 FT A DAY', .30, (0, 1.2, 1.46), mat('t49', '#1a3a9a', .5, emit=.2), depth=.01); cam = Cam(33)
    def f(t, D):
        x = lerp(-.9, .25, t / D); crawl(s, t, x, .0, pi / 2, 1.6, 0, 1.3); s['neck'].rotation_euler.z = -.45 + .2 * math.sin(t * 1.3); tr.location.x = x - 1.75; sblink(s, t, (1.0, 2.9)); tt.location = (-2.2 + .95 * t, .62, .02 + .02 * abs(math.sin(t * 9))); tt.rotation_euler.z = TY + .06 * math.sin(t * 9); [setattr(o, 'location', (-2.9 + .17 * i + 1.05 * t, -.22 + .02 * math.sin(t * 20 + i), .022)) for i, o in enumerate(an)]
        b = Vector((-1.4 + .8 * t, .25, .98 + .12 * math.sin(t * 4))); w = .9 * math.sin(t * 26); [(setattr(o, 'location', b + Vector((0, q * .045 * math.cos(w), .045 * math.sin(w)))), setattr(o, 'rotation_euler', (q * w, 0, pi / 2))) for o, q in zip(fl, (1, -1))]; k = ease((t - 2.5) / .25); tx.scale = (max(.001, k * (1 + .2 * math.sin(pi * k))),) * 3; cx = lerp(-.45, .05, t / D); cam.put((cx + .1, lerp(-2.6, -2.9, t / D), .95), (cx, .1, .64), None, .004, t)
    return f
TY = pi / 2
def car(c='#3f8fe0'):
    """Small rounded car facing -X, 2.6 long."""
    g = empty(); m = mat('cr' + c, c, .25, .1, coat=1); b = blob([((0, 0, .42), (1.25, .58, .26)), ((-.6, 0, .40), (.7, .56, .24)), ((.15, 0, .78), (.66, .50, .34))], .04, 5, 'car'); b.data.materials.append(m); b.parent = g; gl = mat('cgl', '#bfe4f8', .05, coat=1, emit=.15); ball((.60, .505, .24), (.15, 0, .84), gl, g); ball((.52, .46, .36), (.17, 0, .80), m, g) if 0 else None; [(cyl(.25, .16, (x, q * .50, .25), mat('tyre', '#1a1a1c', .8), parent=g, rot=(pi / 2, 0, 0)), cyl(.13, .17, (x, q * .505, .25), mat('hub', '#d8dde4', .3, .7), parent=g, rot=(pi / 2, 0, 0))) for x in (-.72, .74) for q in (1, -1)]; [ball((.05, .10, .09), (-1.22, q * .34, .48), mat('hdl', '#fff6d0', .3, emit=2.5), g) for q in (1, -1)]; return g
def s_summer():
    """Summer: he crosses one street while the traffic waits."""
    town('summer'); [box((.34, 3.2, .012), (-1.19 + .0 + .6 * i, 2.95, -.008), mat('zbr', '#ffffff', .7)) for i in range(5)]; C_ = [car(c) for c in ('#3f8fe0', '#ffb02a', '#5ac07a')]; s = snail(); tr = slime(0, .8, 0, 2, .12); hk = [text('BEEP', .17, (0, 0, -9), mat('t47', '#ffffff', .4, emit=.9), depth=.006) for _ in range(3)]; sn = ball(.45, (-2.2, 20, 9.0), mat('snn', '#ffe27a', .5, emit=4)); cam = Cam(31)
    def f(t, D):
        y = lerp(2.0, 2.35, t / D); crawl(s, t, -.0, y, pi * .92, 1.55, .0, 1.2); tr.location.y = y - .75; [(setattr(c, 'location', (2.75 + 2.9 * i + .015 * math.sin(t * 40 + i), 3.3, 0)), setattr(c, 'rotation_euler', (.01 * math.sin(t * 30 + i), 0, 0))) for i, c in enumerate(C_)]; [(lambda u: (setattr(o, 'location', (1.3 + .5 * i, 2.5, 1.25 + .5 * u + .25 * i)), setattr(o, 'scale', (max(.001, math.sin(pi * u)),) * 3)))((t * 1.1 + i * .33) % 1) for i, o in enumerate(hk)]; cam.put(lerp((-.5, -.5, 1.35), (-.3, -.9, 1.45), ease(t / D)), (.34, 2.8, .72), None, .004, t)
    return f
def s_autumn():
    """Autumn: he's passed by a leaf."""
    town('autumn'); lv = Leaves(3); R = random.Random(4); [lv.one((R.uniform(-2.5, 2.5), R.uniform(-1.4, 1.0), .03), .42) for _ in range(34)]; fa = fallleaf(lv, 8); s = snail('wow'); big = lv.one((0, 0, 0), .85); tr = slime(-3, 0, 0, 0, .12); cam = Cam(33)
    def f(t, D): fa(t); x = -.10 + .05 * t; crawl(s, t, x, .1, pi / 2, 1.7, 0, 1); s['neck'].rotation_euler.z = lerp(-.1, -.95, ease((t - .6) / .4)); tr.location.x = x - 1.55; u = t / D; big.location = (lerp(-1.5, 1.35, u), -.42, .16 + .07 * abs(math.sin(t * 6))); big.rotation_euler = (1.0 + .25 * math.sin(t * 6), .5 * math.sin(t * 5), -t * 2.2); sblink(s, t, (1.1,)); cam.put(lerp((.1, -2.5, .75), (.05, -2.25, .7), ease(t / D)), (.0, .0, .52), None, .004, t)
    return f
def s_winter():
    """Winter: he gets a tiny scarf."""
    town('winter'); R = random.Random(6); F = [(o, R.uniform(-2.4, 2.4), R.uniform(-1.3, 4), R.uniform(0, 3), R.uniform(.4, .8), R.uniform(0, 6)) for o in [ball(R.uniform(.010, .022), (0, 0, 0), mat('flake', '#ffffff', .6, emit=.6), seg=8) for _ in range(110)]]; s = snail('happy', scarf=True); sn = mat('snowb', '#f6faff', .75, sss=.35, bump=.7, bump_scale=9); ball((.088, .088, .035), (0, .0, .090), sn, s['hat']); ball((.09, .10, .040), (0, 0, .165), sn, s['shell']); [ball((a * 1.6, a, a * .45), (x, y, 0), sn, seg=24) for x, y, a in ((-.95, .6, .3), (.95, .8, .36), (.1, .95, .25), (-1.0, -.7, .18))]; BR = [nosh(ball(.05, (0, 0, -9), soft('#ffffff', .6, .4), seg=12)) for _ in range(5)]; cam = Cam(34)
    def f(t, D): [setattr(o, 'location', (x + .15 * math.sin(t * 1.5 + q), y, (z - v * t) % 3)) for o, x, y, z, v, q in F]; crawl(s, t, .0, .15, .45, 1.95, 0, .8); s['neck'].location.x = .003 * math.sin(t * 60); sblink(s, t, (.8,)); [(setattr(o, 'location', (-.22 - .25 * u, -.55 - .2 * u, .50 + .18 * u)), setattr(o, 'scale', ((.5 + 1.2 * u) * (1 if u < .85 else .01),) * 3)) for i, o in enumerate(BR) for u in [(t * .7 + i * .11) % 1]]; cam.put(lerp((.1, -2.1, .78), (.0, -1.75, .68), ease(t / D)), (.0, -.02, .52), None, .004, t)
    return f
def s_spring():
    """Spring: he can see the house."""
    sunny(('#3f9fe8', '#b8e4ff', '#fff4fa')); surface(lambda x, y: .9 * _ss(5, 13, y) + .04 * noise.noise(Vector((x * .6, y * .6, 0))) - .03, np.linspace(-16, 16, 70), np.linspace(-4, 30, 70), mat('sgr', '#7acb4a', .95, bump=1, bump_scale=4, vary=.25)); flowers(random.Random(3), 46); pa = mat('path', '#e8dcc4', .9, bump=.3, bump_scale=6); [ball((.42, .34, .04), (.3 * math.sin(y * .5), y, .9 * _ss(5, 13, y) + .01), pa, seg=16) for y in np.arange(-1.5, 14, .55)]; g = empty(); house((.3, 18.5, .9), '#f6e0b0', '#8e3f34', g, seed=4); [tree((x, y, z), h, g, i, '#f4a8c8') for i, (x, y, z, h) in enumerate(((-4.0, 12, .8, 4.2), (4.4, 13, .9, 4.6)))]; s = snail('happy', scarf=False); H = [heart(.06) for _ in range(4)]; cam = Cam(31)
    def f(t, D): crawl(s, t, -.15, .1, pi - .25, 1.5, .02, .8); k = ease((t - .3) / .2); [setattr(q, 'scale', (1, 1, 1 + .45 * k)) for q in s['stalks']]; s['root'].location.z = .02 + .06 * abs(math.sin((t - .5) * 9)) * (t > .5); [(setattr(o, 'location', (-.15 + .2 * (i - 1.5), .0, .85 + .6 * u)), setattr(o, 'scale', (max(.001, math.sin(pi * u)),) * 3)) for i, o in enumerate(H) for u in [max(0, min(1, (t - .5 - .15 * i) / .8))]]; cam.put(lerp((.35, -2.3, .9), (.25, -2.9, 1.3), ease(t / D)), lerp((.0, 2, .95), (.1, 6, 1.9), ease(t / D)), None, .004, t)
    return f
def s_ding():
    """Ding-dong."""
    d, bp = porch(); bp.location = (.28, .62, .78); cyl(.02, .80, (.28, .66, .38), mat('blp', '#3a3f4a', .4)); s = snail(); W = [nosh(_torus(.07, .006, (0, 0, -9), mat('rngw', '#ffe27a', .4, emit=2), None, (pi / 2, 0, 0))) for _ in range(3)]; cam = Cam(34)
    def f(t, D): k = math.sin(pi * max(0, min(1, (t - .05) / .3))) + math.sin(pi * max(0, min(1, (t - .45) / .3))); crawl(s, t, -.20, .78, 1.75, 1.75, 0, 0); s['neck'].rotation_euler.x = .30 * k; [(setattr(o, 'location', (.28, .57, .78)), setattr(o, 'scale', (1 + 3 * u, 1 + 3 * u, 1 - u)) if 0 < u < 1 else setattr(o, 'scale', (.001,) * 3)) for i, o in enumerate(W) for u in [(t - (.18, .58, .68)[i]) / .35]]; cam.put(lerp((.25, -1.7, .85), (.15, -1.45, .8), ease(t / D)), (.02, .7, .60), None, .004, t)
    return f
def s_opens():
    """Grandpa opens the door and looks down."""
    d, _ = porch(); s = snail(); g = folk(GP, 'wow'); l = letter_(s['root'], 1.0); cam = Cam(32)
    def f(t, D): d.rotation_euler.z = 1.75 * ease(t / .35); put(g, .05, lerp(2.3, 1.45, ease((t - .1) / .4)), pi + .05, .02); k = ease((t - .75) / .25); g['head'].rotation_euler = (.42 * k, 0, .55 * math.sin(t * 7) * (t < .75)); [arm(g, j, lerp(.15, .5, k), .05, lerp(.3, .9, k)) for j in (0, 1)]; g['body'].rotation_euler.x = .12 * k; blink_p(g, t, (.95,)); crawl(s, t, -.12, .45, pi - .35, 1.5, 0, .3); s['neck'].rotation_euler.x = -.35; l.location = (.17, -.24, .15); l.rotation_euler.z = pi; cam.put(lerp((.55, -2.9, 1.0), (.45, -2.6, 1.05), ease(t / D)), (.0, .9, 1.00), None, .004, t)
    return f
def calendar(loc):
    g = empty(loc); box((.78, .03, .92), (0, 0, 0), mat('pg', '#ffffff', .8, emit=.15), parent=g, bevel=.01); box((.78, .034, .22), (0, -.002, .35), mat('clr', '#e0483a', .5), parent=g); text('JUNE', .17, (0, -.022, .345), mat('wht_', '#ffffff', .5, emit=.3), parent=g, depth=.004); k = mat('ink_', '#22304a', .6); [text(str(i + 1), .078, (-.31 + .1035 * (i % 7), -.018, .13 - .125 * (i // 7)), k, parent=g, depth=.002) for i in range(30)]; c = _torus(.062, .009, (-.31, -.024, .13), mat('red', '#e0261e', .6, emit=.4), g, (pi / 2, 0, 0)); return g, c
def hall_():
    sunny(); box((6, .1, 4), (0, 1.6, 2), mat('hwl2', '#a8d0b0', .9)); box((6, .06, .12), (0, 1.53, .06), mat('bwh', '#fffaf0', .5)); box((6, 5, .1), (0, 0, -.05), mat('inf', '#9a6a40', .6)); area((-1.3, -2.5, 2.8), (0, .6, 1.3), 1.5, 60, '#fff0d8')
def s_cal():
    """Grandpa reads the letter and checks the calendar."""
    hall_(); g, c = calendar((.42, 1.52, 1.68)); p = folk(GP, 'wow'); l = letter_(None, 1.2); s = snail(); c.hide_render = True; cam = Cam(33)
    def f(t, D): put(p, -.36, .85, pi - .15 + .0, .02); arm(p, 0, .2, .1, .3); arm(p, 1, 1.15, .0, .75); hold(p, 1, l, 1.1, .8, .0, y=.0, z=-.38); k = ease((t - .55) / .25); p['head'].rotation_euler = (.25 * (1 - k), 0, lerp(-.1, 1.0, k) * 1); p['root'].rotation_euler.z = pi - .15 + .75 * k; blink_p(p, t, (.5,)); crawl(s, t, .55, .5, .3, 1.25, 0, .3); s['neck'].rotation_euler.x = -.2; cam.put(lerp((.1, -2.9, 1.35), (.1, -2.6, 1.4), ease(t / D)), (.02, .9, 1.18), None, .004, t)
    return f
def s_june():
    """June first. It is today."""
    hall_(); g, c = calendar((0, 1.45, 1.5)); t_ = text('TODAY!', .17, (.06, 1.36, 1.86 - .78), mat('red', '#e0261e', .6, emit=.4), depth=.01); cam = Cam(34)
    def f(t, D): k = ease((t - .15) / .2); c.scale = (lerp(3.5, 1, k),) * 3 if k > 0 else (.001,) * 3; q = ease((t - .6) / .2); t_.scale = (max(.001, q * (1 + .3 * math.sin(pi * q))),) * 3; t_.rotation_euler = (pi / 2, .08 + .04 * math.sin(t * 9), 0); cam.put(lerp((.05, -1.1, 1.5), (-.06, -.35, 1.52), ease(t / .9)), (-.0, 1.4, 1.46), None, .004 + .006 * (q > 0), t)
    return f
def s_run():
    """He grabs his hat and runs, Walter on top."""
    town('summer'); p = folk(GP, 'happy'); b = mat('hatb', '#6a4a2a', .8, sheen=.4); h = empty((0, 0, .245), p['head']); lathe([(0, .13), (.10, .135), (.135, .10), (.145, .02), (.25, .0), (.25, -.012), (.14, -.012)], b, parent=h, seg=48); _torus(.147, .012, (0, 0, .035), mat('hbd', '#e0483a', .7), h); s = snail('wow'); s['root'].parent = h; DU = [nosh(ball(.09, (0, 0, -9), soft('#e8dcc4', .5, .3), seg=12)) for _ in range(8)]; sp = [box((.5, .008, .010), (0, 0, -9), mat('spd', '#ffffff', .6, emit=.6)) for _ in range(9)]; cam = Cam(31)
    def f(t, D):
        x = -1.3 + 1.25 * t; z = walk(p, t, 2.9, .95); put(p, x, .1, pi / 2 + pi * 0 - pi, .02 + .07 * abs(math.sin(t * 2.9 * pi)) + z); p['root'].rotation_euler.z = -pi / 2 + 0; p['body'].rotation_euler.x = .18; p['head'].rotation_euler.z = -.30; crawl(s, t, 0, .03, pi, .72, .125 + .03 * abs(math.sin(t * 2.9 * pi + 1)), 0); s['neck'].rotation_euler.x = .25
        [(setattr(o, 'location', (x - .35 - .5 * u, .1, .06 + .18 * u)), setattr(o, 'scale', ((.5 + 1.4 * u) * (1 if u < .85 else .01),) * 3)) for i, o in enumerate(DU) for u in [(t * 2 + i / 8) % 1]]; [setattr(o, 'location', (x + 1.3 - ((t * 4 + i * .37) % 2.6), -.1 + .1 * (i % 4), .3 + .19 * i)) for i, o in enumerate(sp)]; cx = lerp(x, 0, .25); cam.put((cx + .15, -3.5, 1.25), (cx + .05, .2, 1.12), None, .010, t * 2)
    return f
def garden():
    """Posy's garden party: table, cake, bunting, balloons."""
    sunny(); box((60, 50, .1), (0, 18, -.05), mat('grass', '#68b53a', .9, bump=.9, bump_scale=3, vary=.35)); g = empty(); house((-4, 15, 0), '#a8cfd6', '#6b4a38', g, seed=5); house((6, 16, 0), '#e9a48d', '#4b5563', g, seed=6); [tree((x, y, 0), h, g, i, '#5aa33a') for i, (x, y, h) in enumerate(((1.2, 11, 5), (-9, 11, 6)))]; fw = mat('fence', '#f8f4ea', .6); [box((.13, .03, .85), (-7 + i * .22, 6.4, .42), fw, bevel=.01) for i in range(66)]; [box((15, .03, .09), (0, 6.43, z), fw) for z in (.3, .62)]; C_ = ('#ff5a6a', '#ffd23a', '#5ad07a', '#4fa8f0', '#b88aff'); tube([(x, 2.6, 2.55 - .5 * (1 - (x / 2.2) ** 2)) for x in np.linspace(-2.2, 2.2, 24)], .008, mat('str', '#ffffff', .8))
    for i in range(13): x = -1.95 + .325 * i; z = 2.55 - .5 * (1 - (x / 2.2) ** 2); me = bpy.data.meshes.new('fl'); me.from_pydata([(-.12, 0, 0), (.12, 0, 0), (0, 0, -.24)], [], [(0, 1, 2)]); me.materials.append(mat('bn%d' % (i % 5), C_[i % 5], .7)); o = bpy.data.objects.new('fl', me); bpy.context.collection.objects.link(o); o.location = (x, 2.6, z)
    [cyl(.03, 2.6, (q * 2.2, 2.6, 1.3), fw) for q in (1, -1)]; cyl(.62, .04, (0, 1.55, .72), mat('tcl', '#ffffff', .8)); cyl(.66, .22, (0, 1.55, .62), mat('tcl2', '#ffe0ec', .9), .63); cyl(.05, .6, (0, 1.55, .3), fw); k, F = cake(None, 1.1); k.location = (0, 1.55, .74); B = [balloon(C_[i % 5]) for i in range(6)]; return F, B
def s_first():
    """And he's the first one there."""
    F, B = garden(); p, q = folk(GP, 'happy'), folk(PO, 'happy'); s = snail(); b = mat('hatb', '#6a4a2a', .8, sheen=.4); h = empty((0, 0, .245), p['head']); lathe([(0, .13), (.10, .135), (.135, .10), (.145, .02), (.25, .0), (.25, -.012), (.14, -.012)], b, parent=h, seg=48); _torus(.147, .012, (0, 0, .035), mat('hbd', '#e0483a', .7), h); s['root'].parent = h; cam = Cam(32)
    def f(t, D): u = ease(t / .3); put(p, lerp(-1.3, -.40, u), .85, pi + .35 + .5 * (1 - u), .02); put(q, .42, .70, pi - .45, .02 + .10 * abs(math.sin(t * 8))); [arm(q, j, 2.5, -.42 + .15 * math.sin(t * 13), .2) for j in (0, 1)]; [arm(p, j, lerp(.3, 1.25 if j == 0 else 2.5, u), (-.1, -.35)[j], .3) for j in (0, 1)]; crawl(s, t, 0, -.0, 0, .72, .125, .5); [setattr(o, 'location', ((-1.1, 1.1, -1.35, 1.35, -.95, .98)[i] + .03 * math.sin(t * 2 + i), 1.7 + .2 * (i % 3), (1.0, 1.1, .7, .75, 1.5, 1.45)[i] + .03 * math.sin(t * 3 + i))) for i, o in enumerate(B)]; blink_p(q, t, (.8,)); cam.put(lerp((.1, -3.3, 1.35), (0, -2.9, 1.3), ease(t / D)), (0, 1, 1.18), None, .004, t)
    return f
def s_cta():
    """Party: Posy, Grandpa and Walter wave by the cake."""
    F, B = garden(); p, q = folk(GP, 'happy'), folk(PO, 'happy'); s = snail(); CF = [(box((.03, .004, .02), (0, 0, 0), mat('cf%d' % (i % 4), ('#ff5a6a', '#ffd23a', '#5ad07a', '#4fa8f0')[i % 4], .6, emit=.2)), random.Random(i).uniform(-1.3, 1.3), random.Random(i + 99).uniform(.1, 1.8), i / 60) for i in range(60)]; cam = Cam(33); st = cyl(.20, .30, (0, .25, .15), mat('potp', '#ff8a5a', .7), .18)
    def f(t, D): put(p, -.60, .95, pi + .15, .02); put(q, .58, .70, pi - .2, .02); arm(p, 1, 2.6, -.35 + .22 * math.sin(t * 9), .2); arm(p, 0, .2, .1, .4); arm(q, 0, 2.6, -.40 + .22 * math.sin(t * 9 + 1), .2); arm(q, 1, .9, -.1, 1.5); [(setattr(a['head'], 'rotation_euler', (0, .07 * math.sin(t * 3 + i), 0)), blink_p(a, t, (.8 + .3 * i, 2.3))) for i, a in enumerate((p, q))]; crawl(s, t, .0, .25, 0, 1.35, .30, .7); s['neck'].rotation_euler.y = .18 * math.sin(t * 5); s['hat'].location.z = .060 + .03 * max(0, math.sin(t * 5)) * (t > 1.4); sblink(s, t, (1.2, 2.6)); [setattr(o, 'location', ((-1.15, 1.15, -1.4, 1.4, -1.0, 1.03)[i] + .03 * math.sin(t * 2 + i), 1.7 + .2 * (i % 3), (1.0, 1.1, .7, .75, 1.5, 1.45)[i] + .03 * math.sin(t * 3 + i))) for i, o in enumerate(B)]; [(setattr(o, 'location', (x + .1 * math.sin(t * 3 + k * 20), y, 2.8 * (1 - (t * .4 + k) % 1))), setattr(o, 'rotation_euler', (t * 5 + k * 9, t * 4, k * 30))) for o, x, y, k in CF]; cam.put(lerp((.1, -3.0, 1.3), (.02, -2.65, 1.2), ease(t / D)), (0, .9, 1.02), None, .004, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
