"""Episode: This Frog Dies Every Winter. Sort Of. (the wood frog, true story).  Usage: python frog.py SHOT OUT_DIR [first] [last] [step] [--draft]
The frog faces -Y at yaw 0 and is about 1.2 long; leaves are about .6, so the world is seen from frog height."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
FPS = 24
SHOTS = {'still': 3.4, 'hopaway': 2.2, 'chilly': 2.5, 'alaska': 1.65, 'pond': 2.85, 'leaves': 2.95, 'freeze': .95, 'skin': 2.3, 'organs': 1.85, 'eyes': 1.35, 'stop': 1.5, 'sugar': 3.4, 'cells': 1.45, 'notdead': .85, 'pause': 1.1, 'months': 1.35, 'spring': .95, 'melt': 1.85, 'heart': 1.05, 'how': 2.65, 'brain': .9, 'legs': 1.0, 'hop': .7, 'moral': 2.4, 'cta': 3.2}
FAST = {'hopaway', 'freeze', 'hop', 'cta', 'months'}
SKIN, BEL, ICE = '#b5713a', '#f6e2bc', '#a9d6f8'

# ---------- the frog ----------
def frostmat(name, col, rough=.38, scale=3.2):
    """Skin that turns to frost from patches outward. Returns material and set(k)."""
    m = mat(name, col, rough, coat=.45, sss=.12); nt = m.node_tree; p = nt.nodes['Principled BSDF']; N, L = nt.nodes.new, nt.links.new; tc = N('ShaderNodeTexCoord'); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 7; L(tc.outputs['Object'], n.inputs['Vector']); r = N('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; L(n.outputs[0], r.inputs[0]); x = N('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[6].default_value = rgb(col); x.inputs[7].default_value = rgb(ICE); L(r.outputs[0], x.inputs[0]); L(x.outputs[2], p.inputs['Base Color']); b = N('ShaderNodeBump'); b.inputs['Distance'].default_value = .02; n2 = N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 30; L(tc.outputs['Object'], n2.inputs['Vector']); L(n2.outputs[0], b.inputs['Height']); L(b.outputs[0], p.inputs['Normal'])
    def put(k): r.inputs[1].default_value = .80 - .75 * k; r.inputs[2].default_value = .98 - .75 * k; b.inputs['Strength'].default_value = .15 + .5 * k; p.inputs['Roughness'].default_value = rough + .25 * k
    put(0); return m, put
def clear(col='#bfe6ff', lo=.10, hi=.85, emit=.25):
    """See-through body: nearly clear face on, bright at the edges."""
    m = bpy.data.materials.new('clear'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes.new, nt.links.new; out, mx, tr, df, e, ad = [N('ShaderNode' + s) for s in ('OutputMaterial', 'MixShader', 'BsdfTransparent', 'BsdfDiffuse', 'Emission', 'AddShader')]; df.inputs[0].default_value = e.inputs[0].default_value = rgb(col); e.inputs[1].default_value = emit; L(df.outputs[0], ad.inputs[0]); L(e.outputs[0], ad.inputs[1]); w = N('ShaderNodeLayerWeight'); w.inputs[0].default_value = .35; r = N('ShaderNodeMapRange'); L(w.outputs['Facing'], r.inputs[0]); r.inputs[1].default_value = .05; r.inputs[2].default_value = .95; r.inputs[3].default_value = lo; r.inputs[4].default_value = hi; L(r.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(ad.outputs[0], mx.inputs[2]); L(mx.outputs[0], out.inputs[0]); return m
def seg_(r0, r1, m, parent):
    """Limb piece that can be placed between two points."""
    o = lathe([(0, -r0 * .9), (r0 * .7, -r0 * .6), (r0, 0), (r0 * 1.05, .3), ((r0 + r1) / 2, .65), (r1, 1), (r1 * .7, 1 + r1 * .6), (0, 1 + r1 * .9)], m, parent=parent, seg=24)
    def put(a, b): a, b = Vector(a), Vector(b); d = b - a; o.location = a; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); o.scale = (1, 1, d.length)
    return put
def foot_(m, parent, n=4, L=.26):
    g = empty(parent=parent); [(tube([(0, 0, .02), (math.sin(a) * L * .6, -math.cos(a) * L * .6, .03), (math.sin(a) * L, -math.cos(a) * L, .015)], .018, m, g, [1.3, 1, .8]), ball(.026, (math.sin(a) * L, -math.cos(a) * L, .018), m, g, seg=12)) for a in np.linspace(-.65, .65, n)]; ball((.05, .07, .03), (0, -.03, .025), m, g, seg=16); return g
HIP, KNEE, ANK, TOE = (Vector(v) for v in ((.27, .36, .26), (.47, -.06, .36), (.50, .40, .07), (.54, .34, 0)))
KN2, AN2 = Vector((.40, .86, .20)), Vector((.40, 1.34, .10))
def frog(see=False):
    """The wood frog: tan back, cream belly, dark mask. root, body, head, lids; p['frost'](k), p['eyes'](k), pose(p, hop), blinkf(p, t, times)."""
    g = empty(name='wfrog'); bd = empty(parent=g); hd = empty((0, -.20, .40), bd); F = []
    if see: sk = be = dk = clear(lo=.03, hi=.62); sk2 = clear(lo=.05, hi=.5)
    else: (sk, f1), (be, f2), (dk, f3) = frostmat('wsk', SKIN), frostmat('wbe', BEL), frostmat('wdk', '#4a2814'); F = [f1, f2, f3]; sk2 = sk
    b = blob([((0, .12, .34), (.33, .46, .25), (.22, 0, 0)), ((0, .42, .25), (.24, .26, .19)), ((0, -.14, .36), (.31, .30, .24))], .02, 8, 'wbod'); b.data.materials.append(sk); b.parent = bd
    h = blob([((0, -.10, .06), (.30, .30, .17)), ((0, -.26, .04), (.22, .18, .12)), ((.19, -.10, .20), (.115, .12, .11)), ((-.19, -.10, .20), (.115, .12, .11))], .016, 7, 'whd'); h.data.materials.append(sk); h.parent = hd
    lids_ = []; iris = []; E = {}
    if not see:
        c = blob([((0, -.15, .30), (.27, .26, .19)), ((0, .15, .24), (.29, .36, .17))], .02, 6, 'wbel'); c.data.materials.append(be); c.parent = bd; th = ball((.235, .20, .12), (0, -.20, -.035), be, hd, seg=32)
        for q in (1, -1):
            ball((.05, .20, .060), (q * .262, -.06, .060), dk, hd, (.06, 0, q * .10), 24); ball((.030, .30, .016), (q * .20, .22, .56), dk, bd, (-.35, 0, q * .05), 20); [ball((.035, .05, .012), (q * x, y, z), dk, bd, (-.3, q * .5, 0), 14) for x, y, z in ((.10, .10, .585), (.12, .30, .515), (.24, .20, .50))]
        tube([(-.26, -.16, -.005), (-.20, -.33, -.012), (-.09, -.425, -.005), (0, -.445, .0), (.09, -.425, -.005), (.20, -.33, -.012), (.26, -.16, -.005)], .010, mat('wmou', '#3a1e10', .6), hd); [ball(.010, (q * .045, -.425, .10), mat('wmou', '#3a1e10', .6), hd, seg=10) for q in (1, -1)]
        for q in (1, -1):
            e = empty((q * .205, -.155, .215), hd); e.rotation_euler.z = q * .42; gi, pu, sp = mat('wir', '#f0a92e', .12, coat=1), mat('wpu', '#0a0808', .05, coat=1), mat('wspk', '#ffffff', .2, emit=2.5); ball(.098, (0, 0, 0), gi, e, seg=32); ball((.072, .05, .080), (0, -.058, 0), pu, e, seg=28); E.setdefault('so', []).extend([ball((.022, .012, .024), (q * -.02 + .02, -.103, .035), sp, e, seg=12), ball((.010, .008, .010), (-.025, -.104, -.03), sp, e, seg=10)])
            l = empty(parent=e); o = ball(.108, (0, 0, 0), sk, l, seg=32); import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -.002 * 9], context='VERTS'); bm.to_mesh(o.data); bm.free(); lids_.append(l); iris += [gi, pu]; E.setdefault('spk', []).append(sp)
    else: [ball(.095, (q * .205, -.155, .215), clear('#ffffff', .25, .9), hd, seg=28) for q in (1, -1)]
    LEG = []
    for q in (1, -1): LEG.append((q, seg_(.135, .085, sk2, bd), seg_(.085, .045, sk2, bd), foot_(sk2, bd)))
    for q in (1, -1):
        if not see: tube([(q * .23, -.20, .26), (q * .35, -.18, .15), (q * .33, -.34, .03)], .055, sk, bd, [1.3, 1, .7])
        else: tube([(q * .23, -.20, .26), (q * .35, -.18, .15), (q * .33, -.34, .03)], .055, sk2, bd, [1.3, 1, .7])
        f = foot_(sk2, bd, 4, .15); f.location = (q * .33, -.34, 0); f.rotation_euler.z = q * .3
    p = dict(root=g, body=bd, head=hd, lids=lids_, leg=LEG); p['frost'] = lambda k: [f(k) for f in F]
    def eyesk(k):
        for m, a in zip(iris, ('#f0a92e', '#0a0808') * 2): c0, c1 = rgb(a), rgb('#f4fbff'); q = m.node_tree.nodes['Principled BSDF']; q.inputs['Base Color'].default_value = tuple(x + (y - x) * k for x, y in zip(c0, c1)); q.inputs['Roughness'].default_value = .1 + .5 * k; q.inputs['Coat Weight'].default_value = 1 - .8 * k
        [em(m, 2.5 * (1 - k)) for m in E.get('spk', ())]; [setattr(o, 'hide_render', k > .8) for o in E.get('so', ())]
    p['eyes'] = eyesk; pose(p, 0); blinkf(p, 0, ()); return p
def pose(p, k):
    """Back legs: 0 folded, 1 stretched out."""
    for q, a, b, f in p['leg']: S = Vector((q, 1, 1)); H = HIP * S if 0 else Vector((q * HIP.x, HIP.y, HIP.z)); K, A = KNEE.lerp(KN2, k), ANK.lerp(AN2, k); K, A = Vector((q * K.x, K.y, K.z)), Vector((q * A.x, A.y, A.z)); a(H, K); b(K, A); f.location = (A.x, A.y, A.z - .07 * (1 - k)); f.rotation_euler = (2.7 * k, 0, q * .5 * (1 - k))
def blinkf(p, t, times, base=0.0):
    k = max([max(0, 1 - abs(t - b) / .11) for b in times] + [base])
    for l in p['lids']: l.rotation_euler.x = -.85 + k * 2.05
def breathe(p, t, k=1): p['body'].scale = (1 + .018 * k * math.sin(t * 5), 1, 1 + .022 * k * math.sin(t * 5))
def crystals(pts, size=.12, seed=1, parent=None, m=None):
    """Ice needles in clusters: pts = [(position, outward direction)]. Returns put(k)."""
    R = random.Random(seed); m = m or icem(); O = []
    for a, d in pts:
        d = Vector(d).normalized()
        for _ in range(4): s = size * R.uniform(.5, 1.3); v = (d + Vector((R.uniform(-.6, .6), R.uniform(-.6, .6), R.uniform(-.6, .6)))).normalized(); o = cyl(s * .16, s, (0, 0, s / 2), m, 0, None, smooth=False); e = empty(a, parent); o.parent = e; e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = v.to_track_quat('Z', 'Y'); O.append((e, R.uniform(0, .5)))
    def put(k): [setattr(e, 'scale', (max(.001, ease((k * 1.5 - w) / 1.0)),) * 3) for e, w in O]
    put(0); return put
def icem(): return mat('icem', '#cfeaff', .12, coat=.8, emit=.18, sss=.2)
def organs(p):
    """Heart, liver, lungs, stomach, brain inside a see-through frog. Each: empty to scale, material."""
    bd, hd = p['body'], p['head']; O = {}
    def put(n, loc, parts, col, par=bd): e = empty(loc, par); b = blob(parts, .008, 5, n); m = mat('o' + n, col, .3, coat=.6, sss=.1, emit=.8); b.data.materials.append(m); b.parent = e; O[n] = (e, m); return e
    put('heart', (0, -.20, .27), [((-.03, 0, .03), (.055, .05, .06)), ((.03, 0, .03), (.055, .05, .06)), ((0, 0, -.02), (.05, .05, .065))], '#ff2a3a'); e = O['heart'][0]; [tube(P, .018, mat('otub', '#ff6a6a', .4, coat=.5, emit=.3), e) for P in ([(-.02, 0, .07), (-.03, .03, .14), (.0, .14, .17)], [(.03, 0, .07), (.05, -.03, .13), (.03, -.12, .15)])]
    put('liver', (0, .07, .27), [((-.07, 0, 0), (.11, .10, .06)), ((.08, .02, 0), (.10, .11, .06))], '#a8442a'); put('lungs', (0, .02, .42), [((.10, .04, 0), (.055, .15, .05)), ((-.10, .04, 0), (.055, .15, .05))], '#ffa0b0'); put('stomach', (.02, .32, .26), [((0, 0, 0), (.09, .12, .06)), ((-.06, .10, 0), (.06, .07, .05))], '#f0b070'); put('brain', (0, -.12, .12), [((.035, 0, 0), (.04, .06, .035)), ((-.035, 0, 0), (.04, .06, .035)), ((0, .07, 0), (.03, .05, .03))], '#ff9ad0', hd); tube([(0, -.2, .48), (0, .1, .55), (0, .45, .36)], .016, mat('onrv', '#ffe0a0', .4, emit=.4), bd); return O
def beatk(u): u = u % 1; return math.exp(-((u - .12) / .06) ** 2) + .6 * math.exp(-((u - .32) / .07) ** 2)

# ---------- places ----------
LC = ('#d8641e', '#c23a1e', '#e8a52a', '#8a5226', '#b8431c', '#d8c05a')
def leaf_(col, curl=.3, L=.62, W=.36):
    n, k = 14, 6; V = []; Fc = []
    for i in range(n + 1):
        u = i / n; w = W / 2 * math.sin(pi * u ** .8) ** .8 * (1 + .13 * math.sin(u * 40)) + .004
        for j in range(k + 1): v = j / k * 2 - 1; V.append((v * w, (u - .5) * L, curl * .35 * (v * v * w * 2 + (u - .5) ** 2 * .9) + .012 * math.cos(v * pi * 3) * (1 - abs(v))))
    Fc = [(i * (k + 1) + j, i * (k + 1) + j + 1, (i + 1) * (k + 1) + j + 1, (i + 1) * (k + 1) + j) for i in range(n) for j in range(k)]; me = bpy.data.meshes.new('leaf'); me.from_pydata(V, [], Fc); me.materials.append(mat('lf' + col, col, .55, coat=.15, vary=.25, bump=.4, bump_scale=14)); [setattr(q, 'use_smooth', True) for q in me.polygons]; o = bpy.data.objects.new('leaf', me); bpy.context.collection.objects.link(o); g = empty(); o.parent = g; d = mat('lfv', '#6a3a18', .7); tube([(0, -L * .66, .0), (0, -L * .45, curl * .07), (0, 0, .008), (0, L * .45, curl * .07)], .007, d, g); return g
class Leaves:
    def __init__(s, seed=1): s.P = [Copies(leaf_(c, k)) for c, k in zip(LC, (.3, .8, .5, 1.1, .2, .6))]; s.R = random.Random(seed)
    def one(s, loc, size=1, parent=None): R = s.R; e = R.choice(s.P).add(loc, 0, size * R.uniform(.75, 1.25), parent); e.rotation_euler = (R.uniform(-.25, .25), R.uniform(-.25, .25), R.uniform(0, 6.28)); return e
    def floor(s, n, x, y, keep=None, z=.02, hz=None):
        o = []
        for _ in range(n):
            a, b = s.R.uniform(*x), s.R.uniform(*y)
            if keep and keep(a, b): continue
            o.append(s.one((a, b, (hz(a, b) if hz else 0) + z + s.R.uniform(0, .05))))
        return o
def hills(x, y): return .9 * _ss(4, 16, y) * (1 + .5 * math.sin(x * .3)) + .05 * math.sin(x * 1.7) * math.cos(y * 1.3)
def woods(mood='fall', n=260, keep=None, seed=3):
    """Forest floor at frog height. mood: fall, frost, snow, spring."""
    S = dict(fall=('#5f8fd0', '#c8dcf0', '#ffe9c8', .75), frost=('#5a86c8', '#bcd4f0', '#eef4ff', .7), snow=('#4a78c0', '#b8d0ee', '#f4f8ff', .8), spring=('#3f8fe8', '#a8d8ff', '#f4fbff', .9))[mood]; sky(*S); gm = mat('gsoil', dict(fall='#6a4526', frost='#7a6048', snow='#f4f8ff', spring='#5f8a34')[mood], .9, bump=1, bump_scale=3, vary=.2); surface(hills, np.linspace(-22, 22, 90), np.concatenate([np.linspace(-6, 6, 50), np.linspace(6.4, 40, 40)]), gm); R = random.Random(seed); lv = Leaves(seed); mood != 'snow' and lv.floor(n, (-5, 5), (-2.6, 7), keep)
    bk = mat('birch', '#f2eee4', .8, bump=.5, bump_scale=6); bm = mat('birk', '#2a2622', .9)
    for x, y in ((-2.6, 4.2), (2.9, 5.0), (-5.0, 8.0), (4.9, 9.0), (1.2, 10.5), (-1.6, 12.0), (-7.5, 12), (7.6, 13)): r = .22; z = hills(x, y); cyl(r, 14, (x, y, z + 6.8), bk, r * .8); [box((r * 1.1, .03, .05), (x + R.uniform(-.06, .06), y - r * .93, z + .4 + .62 * i + R.uniform(-.2, .2)), bm, bevel=.01) for i in range(9)]
    P = Copies(pine(6, '#2f5f3a')); [P.add((x, y, hills(x, y) - .2), R.uniform(0, 6), R.uniform(.8, 1.4)) for x, y in [(R.uniform(-20, 20), R.uniform(15, 34)) for _ in range(46)]]
    if mood in ('fall', 'frost'): T = [Copies(tree((0, 0, 0), 6, None, 4 + i, c)) for i, c in enumerate(('#e8a02a', '#d8601e'))]; [R.choice(T).add((x, y, hills(x, y)), R.uniform(0, 6), R.uniform(.8, 1.3)) for x, y in [(R.uniform(-16, 16), R.uniform(13, 26)) for _ in range(18)]]
    sun((math.radians(50), math.radians(-28), math.radians(-25)), dict(fall=3.4, frost=2.8, snow=3.0, spring=4.0)[mood], dict(fall='#ffdcae', frost='#eaf2ff', snow='#fff4e4', spring='#fff2d4')[mood], .03); return lv
def flakes(n=160, box_=((-3, 3), (-.9, 5), 4.5), r=.028, seed=4):
    R = random.Random(seed); m = mat('flk', '#ffffff', .8, emit=.8); C_ = Copies(ball(r, (0, 0, 0), m, seg=8)); I = [(C_.add((0, 0, -9), 0, R.uniform(.6, 1.5)), R.uniform(*box_[0]), R.uniform(*box_[1]), R.uniform(0, box_[2]), R.uniform(.5, 1.0), R.uniform(0, 6)) for _ in range(n)]
    def put(t, v=1, k=1): [setattr(e, 'location', (x + .2 * math.sin(t * 1.4 + f), y, (z - t * s * v) % box_[2]) if i < k * n else (0, 0, -9)) for i, (e, x, y, z, s, f) in enumerate(I)]
    return put
def bedfrog(k=1, mood='snow', leaves_=True):
    """Frozen frog tucked in a hollow of leaves."""
    lv = woods(mood, 260, lambda a, b: a * a + (b + .1) ** 2 < .75); f = frog(); f['frost'](k); f['eyes'](k); R = random.Random(8)
    if leaves_:
        for i in range(34): a = R.uniform(-.5, pi + .5); d = R.uniform(.82, 1.25); e = lv.one((d * math.cos(a), .15 + d * 1.05 * math.sin(a), .06 + .30 * R.random() * (1.5 - d)), .95); e.rotation_euler = (-.55 * math.sin(a), .55 * math.cos(a), R.uniform(0, 6))
    return f, lv
SPK = [((.20, -.28, .60), (.3, -.6, 1)), ((-.22, -.25, .60), (-.3, -.6, 1)), ((0, .1, .60), (0, 0, 1)), ((.24, .15, .52), (1, 0, 1)), ((-.24, .2, .50), (-1, 0, 1)), ((.10, -.55, .46), (.2, -1, .6)), ((-.14, -.52, .44), (-.3, -1, .6)), ((.3, -.1, .35), (1, -.3, .2)), ((-.3, -.12, .35), (-1, -.3, .2)), ((.06, .42, .42), (0, .5, 1))]
def s_still():
    """No heartbeat, no breath: a frog of ice."""
    f, lv = bedfrog(1, 'snow'); c = crystals(SPK, .13, 2, f['body']); c(1); fl = flakes(); gm = mat('grn', '#39ff88', .4, emit=4); gl = empty((0, 1.25, 1.55)); pts = [(-1.3 + .0325 * i, 0, 0) for i in range(81)]; L_ = tube(pts, .012, gm, gl); nosh(L_); dot = ball(.035, (0, 0, 0), gm, gl, seg=14); nosh(dot); hs = mat('hrt', '#ff3a4a', .35, coat=.6, emit=.5); ht = empty((-.0, 0, .30), gl); [ball((.085, .04, .085), (q * .055, 0, .03), hs, ht, seg=20) for q in (1, -1)]; o = cyl(.132, .17, (0, 0, -.075), hs, .012, ht, (pi, 0, 0)); o.scale.y = .34; cam = Cam(40)
    def f_(t, D): fl(t, .5); dot.location.x = -1.3 + 2.6 * ((t * .55) % 1); k = .85 if t > .5 else 1; ht.scale = (k, k, k); ht.rotation_euler.y = .0; em(hs, .5 * (1 - ease(t / .5))); hs.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = _mix(rgb('#ff3a4a'), rgb('#9aa4b4'), ease(t / .5)); cam.put(lerp((.75, -2.3, .95), (.1, -2.75, 1.0), ease(t / D)), (0, .1, .80), None, .003, t)
    return f_
def hoparc(p, u, a, b, h=1.0):
    """One hop from a to b, u from 0 to 1, with a crouch before and a squash after."""
    a, b = Vector(a), Vector(b); v = max(0, min(1, u)); p['root'].location = a.lerp(b, v) + Vector((0, 0, h * 4 * v * (1 - v))); pose(p, max(0, min(1, v * 7)) * (1 - ease((v - .55) / .4)) if 0 < v < 1 else 0); p['body'].rotation_euler.x = (-.55 * (1 - 2.1 * v)) * (0 < v < 1); sq = .16 * math.exp(-((u + .08) / .07) ** 2) + .16 * math.exp(-((u - 1.1) / .09) ** 2); p['body'].scale = (1 + sq * .6, 1, 1 - sq)
def s_hopaway():
    """And then it hops away."""
    lv = woods('spring', 150, lambda a, b: abs(a) < 1.0 and b < 1.5); f = frog(); c = crystals(SPK, .13, 2, f['body']); R = random.Random(2); SH = [(ball(R.uniform(.02, .05), (0, 0, -9), icem(), seg=6), Vector((R.uniform(-1.6, 1.6), R.uniform(-2.0, .6), R.uniform(1.2, 3.2)))) for _ in range(40)]; flowers(R); cam = Cam(34)
    def f_(t, D):
        k = 1 - ease(t / .75); f['frost'](k); f['eyes'](k); c(k if t < .85 else 0); hoparc(f, (t - 1.15) / .75, (0, .5, 0), (.42, -2.3, .1), 1.05); blinkf(f, t, (.9, 1.05)); f['root'].rotation_euler.z = .12 * ease((t - 1.0) / .2); f['body'].rotation_euler.z = .03 * math.sin(t * 60) * (.4 < t < 1.0)
        for o, v in SH: u = t - .80; o.location = Vector((0, .3, .45)) + v * u - Vector((0, 0, 4.9 * u * u)) if u > 0 else (0, 0, -9)
        cam.put(lerp((.15, -2.5, .85), (-.1, -3.2, 1.0), ease((t - .6) / .9)), (0, 0, .62 + .15 * ease((t - 1.1) / .3)), None, .004, t)
    return f_
def flowers(R, n=26):
    st = mat('stem', '#4f9a34', .7)
    for i in range(n): x, y = R.uniform(-3, 3), R.uniform(-1.4, 5); q = .8 if abs(x) < .9 and y < 1.5 else 0; x += q * (2 if x > 0 else -2); h = R.uniform(.25, .6); c = ('#ffffff', '#ffd23a', '#b88aff', '#ff8ac0')[i % 4]; tube([(x, y, 0), (x + .02, y, h * .6), (x, y, h)], .012, st); [ball((.045, .07, .014), (x + .065 * math.sin(a), y + .065 * math.cos(a) * .6, h + .065 * math.cos(a) * .7), mat('pet' + c, c, .6, sss=.2), None, (.9, 0, -a), 12) for a in np.linspace(0, 2 * pi, 6)[:-1]]; ball(.035, (x, y - .02, h), mat('pcen', '#ffae1e', .6), seg=12)
def fallleaf(lv, n=9, seed=5):
    R = random.Random(seed); I = [(lv.one((0, 0, -9), .8), R.uniform(-2, 2), R.uniform(-.4, 3.5), R.uniform(0, 3.4), R.uniform(.45, .8), R.uniform(0, 6)) for _ in range(n)]
    def put(t):
        for e, x, y, z, s, f in I: e.location = (x + .35 * math.sin(t * 1.8 + f), y, (z - s * t) % 3.4); e.rotation_euler = (.7 * math.sin(t * 2 + f), .7 * math.cos(t * 1.7 + f), t + f)
    return put
def s_chilly():
    """Last fall, and it is getting cold: a shiver."""
    lv = woods('fall', 260, lambda a, b: a * a + (b + .1) ** 2 < .6); f = frog(); fl = fallleaf(lv); br = [nosh(ball(.06, (0, 0, -9), soft('#ffffff', .5, .5), seg=14)) for _ in range(6)]; cam = Cam(38)
    def f_(t, D):
        fl(t); s = .012 * math.sin(t * 62) * (.5 + .5 * math.sin(t * 3)); f['body'].location.x = s; f['body'].rotation_euler.z = s * .8; breathe(f, t, .8); blinkf(f, t, (.7, .95, 1.9), .12); f['head'].rotation_euler.z = .12 * math.sin(t * 2)
        for i, o in enumerate(br): u = (t * .8 + i / 6) % 1; o.location = (.05 + .25 * u, -.68 - .35 * u, .44 + .28 * u); o.scale = (.5 + 2 * u,) * 3 if u < .9 else (.001,) * 3
        cam.put(lerp((-.35, -2.9, .9), (.1, -2.35, .85), ease(t / D)), (0, 0, .62), None, .003, t)
    return f_
def s_alaska():
    """Alaska, in the cold sun of late fall."""
    sky('#3f7fd0', '#a8ccf0', '#fff0d8', .8); m = mat('tund', '#a86a2a', .95, bump=1, bump_scale=1, vary=.35); surface(lambda x, y: .6 * _ss(6, 26, y) * (1 + math.sin(x * .2)) + .05 * math.sin(x * 2) * math.cos(y), np.linspace(-60, 60, 110), np.linspace(-6, 70, 80), m); rk, sn = mat('mrk', '#6a7486', .9, bump=1, bump_scale=.3, vary=.2), mat('msn', '#f8fbff', .8); R = random.Random(4)
    for x, y, h, r in ((-26, 95, 42, 34), (8, 105, 58, 44), (42, 98, 38, 36), (-62, 100, 36, 40)):
        nz = lambda u, v: 1 + .30 * noise.noise(Vector((math.cos(u) * 2 + x, math.sin(u) * 2, v * 3))); ring = 200; V = [(x + r * (1 - v) * math.cos(u) * nz(u, v), y + r * (1 - v) * math.sin(u) * nz(u, v), h * v ** 1.15 * (.9 + .1 * nz(u, v))) for v in np.linspace(0, 1, 60) for u in np.linspace(0, 2 * pi, ring, endpoint=False)]; me = bpy.data.meshes.new('mt'); me.from_pydata(V, [], [(j * ring + i, j * ring + (i + 1) % ring, (j + 1) * ring + (i + 1) % ring, (j + 1) * ring + i) for j in range(59) for i in range(ring)]); me.materials.append(rk); me.materials.append(sn); o = bpy.data.objects.new('mt', me); bpy.context.collection.objects.link(o)
        for q in me.polygons: q.material_index = int(q.center.z > h * (.38 + .22 * noise.noise(Vector((q.center.x * .15, q.center.y * .15, 1))))); q.use_smooth = True
    P = Copies(pine(5, '#2a5638')); [P.add((x, y, .3), R.uniform(0, 6), R.uniform(.7, 1.3)) for x, y in [(R.uniform(-34, 34), R.uniform(16, 50)) for _ in range(110)] if abs(x) > y * .05]; ball((9, 7, .05), (1, 17, .52), mat('lake', '#6fb0e8', .5, emit=.25), seg=48); lv = Leaves(6); lv.floor(70, (-3, 3), (-2, 4), lambda a, b: a * a + b * b < .6); f = frog(); f['root'].rotation_euler.z = -.5; sun((math.radians(56), 0, math.radians(-40)), 3.6, '#ffe4bc', .03); cam = Cam(30)
    def f_(t, D): breathe(f, t); blinkf(f, t, (.6,)); f['head'].rotation_euler.z = .3 * ease((t - .7) / .3); cam.put(lerp((.5, -3.0, .75), (.1, -4.1, 1.45), ease(t / D)), lerp((0, .5, .7), (0, 4, 1.55), ease(t / D)), None, .003, t)
    return f_
def s_pond():
    """Most frogs spend winter underwater, on the bottom of the pond."""
    sky('#2f8ab0', '#3f9cbc', '#4fa8c4', .7); sd = mat('pbed', '#7a6a4a', .95, bump=1, bump_scale=3, vary=.25); surface(lambda x, y: .12 * math.sin(x * 1.3) * math.cos(y * 1.1) + .4 * _ss(3, 9, y), np.linspace(-9, 9, 70), np.linspace(-4, 12, 60), sd); ic = box((20, 18, .18), (0, 4, 3.5), mat('pice', '#9fdcf0', .3, emit=.35)); wl = soft('#5fb0c8', .0, 0); R = random.Random(3); st = mat('reed', '#4f8a3a', .6); rk = mat('pstn', '#7a8288', .8, bump=.6, bump_scale=3, vary=.2)
    W = []
    for i in range(26): x, y = R.uniform(-4.5, 4.5), R.uniform(1.6, 8); h = R.uniform(.9, 2.2); g = empty((x, y, 0)); tube([(0, 0, 0), (.06, 0, h * .4), (-.05, 0, h * .75), (.08, 0, h)], .05, st, g, [1, 1, .8, .1]); W.append((g, R.uniform(0, 6)))
    [ball((a, a * .9, a * .7), (x, y, .05), rk, seg=18) for x, y, a in ((-1.7, 1.4, .45), (1.9, 1.9, .55), (2.6, .4, .3), (-2.4, .1, .3), (.5, 2.9, .4))]; FR = []
    for i, (x, y, yaw, s) in enumerate(((-.75, .3, .35, 4.6), (.75, .05, -.4, 4.8), (.05, 1.25, .1, 4.6))):
        g = rfrog(); g.location = (x, y, .05); g.rotation_euler.z = yaw; g.scale = (s,) * 3; [ball((.033, .030, .034), (q * .05, -.088, .161), mat('flid', '#2f9a3c', .3, coat=.5), g, seg=18) for q in (1, -1)]; FR.append(g)
    z = [text('Z', .34, (0, 0, 0), mat('zzz', '#ffffff', .4, emit=1.3), depth=.02) for _ in range(5)]; bu = [ball(.035, (0, 0, -9), glass('bub', '#e8fbff', 1.1), seg=14) for _ in range(9)]; sun((math.radians(20), math.radians(10), 0), 1.6, '#cfeeff', .2); area((0, -3, 3.2), (0, .5, .3), 3, 260, '#c8f0ff'); cam = Cam(33)
    def f_(t, D):
        for i, g in enumerate(FR): g.scale.z = (4.6, 4.8, 4.6)[i] * (1 + .03 * math.sin(t * 2.4 + i * 2))
        [setattr(g.rotation_euler, 'y', .10 * math.sin(t * 1.2 + f)) for g, f in W]
        for i, o in enumerate(z): u = (t * .42 + i / 5) % 1; x, y = ((-.75, .1), (.75, -.15), (.05, 1.1), (-.7, .1), (.8, -.15))[i]; o.location = (x + .25 * math.sin(u * 5 + i), y - .2, 1.0 + 1.5 * u); k = math.sin(pi * u) * .9 + .001; o.scale = (k, k, k)
        for i, o in enumerate(bu): u = (t * .6 + i / 9) % 1; o.location = (-1.2 + .33 * i + .06 * math.sin(u * 9), .5 + .2 * (i % 4), .3 + 2.9 * u)
        cam.put(lerp((.2, -3.9, 2.2), (-.1, -3.4, 1.35), ease(t / D)), lerp((0, 1, 2.2), (0, .8, 1.0), ease(t / (D * .7))), None, .006, t)
    return f_
def s_leaves():
    """This one just crawls under some leaves."""
    lv = woods('frost', 240, lambda a, b: a * a + (b - .1) ** 2 < 1.1); f = frog(); R = random.Random(6); H = []
    for i in range(70): a = R.uniform(0, 2 * pi); d = 1.05 * math.sqrt(R.random()); z = .78 * math.sqrt(max(0, 1 - (d / 1.15) ** 2)); e = lv.one((d * math.cos(a), .75 + d * .9 * math.sin(a), z), .95); q = e.rotation_euler; e.rotation_euler = (-.8 * d * math.sin(a), .8 * d * math.cos(a), R.uniform(0, 6)); H.append((e, e.location.copy(), e.rotation_euler.copy(), R.uniform(0, .25), math.hypot(e.location.x, e.location.y - .2)))
    TOP = [(lv.one((0, 0, -9), .8), x, y, z, w) for x, y, z, w in ((-.16, -.02, .64, 1.5), (.14, .06, .66, 1.7), (.0, .22, .70, 1.9), (-.30, .2, .60, 1.6), (.32, .15, .60, 2.05), (.05, -.12, .67, 2.2))]; cam = Cam(36)
    def f_(t, D):
        for i, (e, x, y, z, w) in enumerate(TOP): v = 1 - ease((t - w) / .35); e.location = (x + .3 * v * math.sin(i), .18 + y, z + 1.6 * v) if t > w else (0, 0, -9); e.rotation_euler = (.9 * v - .15, .25 * math.sin(i) + v, i * 2.0)
        # backs in under the pile with small shuffles, then only the face shows
        k = ease(t / 1.9); st = t * 3.1; f['root'].location = (.0 + .03 * math.sin(st * 2) * (k < 1), lerp(-.75, .18, k), .025 * abs(math.sin(st * 2)) * (k < .98)); f['body'].rotation_euler.z = .07 * math.sin(st * 2) * (1 - k); pose(f, .10 * abs(math.sin(st * 2)) * (k < .98)); breathe(f, t); blinkf(f, t, (.5, 2.2, 2.5), .35 * ease((t - 2.4) / .3))
        for e, l, r, w, d in H: u = math.sin(pi * max(0, min(1, (t - .5 - w) / 1.6))) * max(0, 1 - d / 1.3); front = l.y < .45 and abs(l.x) < .5; e.location = l + Vector((l.x * .5 * u, 0, .35 * u)) + Vector((0, .36, .25)) * front * ease(t / 1.2); e.rotation_euler = (r[0] + .5 * u, r[1] + .4 * u * math.sin(t * 9 + w * 30), r[2])
        cam.put(lerp((.5, -3.3, 1.15), (.05, -2.5, .80), ease(t / D)), lerp((0, .0, .55), (0, .3, .58), ease(t / D)), None, .003, t)
    return f_
def s_freeze():
    """And freezes."""
    f, lv = bedfrog(0, 'frost'); c = crystals(SPK, .14, 2, f['body']); fl = flakes(90); cam = Cam(40)
    def f_(t, D): k = ease((t - .08) / .5); f['frost'](k); f['eyes'](.0); c(ease((t - .25) / .45)); fl(t); blinkf(f, t, (), .15); cam.put(lerp((.2, -2.5, .85), (.08, -2.1, .78), ease(t / D)), (0, 0, .56), None, .003 + .012 * (t < .6), t * 4)
    return f_

# ---------- inside ----------
def xray(): sky('#06182e', '#0c2c4c', '#123a5c', .9); nosh(ball((3.2, .1, 3.2), (0, 4.5, .5), soft('#2f7fb8', .7, .5))); area((-2, -3, 3), (0, 0, .4), 2, 160, '#dff2ff'); area((2.5, -1, 1), (0, 0, .4), 1.5, 50, '#8fd0ff'); box((40, 40, .02), (0, 0, -.12), mat('xfl', '#0c2a46', .25, coat=.5))
def s_skin():
    """Ice grows under the skin."""
    bedfrog_ = woods('frost', 200, lambda a, b: a * a + b * b < .9); f = frog(); R = random.Random(9); P = []
    for _ in range(60): a, b = R.uniform(-1.3, 1.3), R.uniform(-.25, 1.35); P.append(((.325 * math.sin(a) * math.cos(b * .3), .12 - .44 * math.cos(a) * math.cos(b) * .8 + .0, .36 + .245 * math.sin(b)), (math.sin(a), -.5, math.sin(b) + .2)))
    C_ = [crystals([p], .085, i, f['body']) for i, p in enumerate(P[:36])]; hc = crystals(SPK[:2] + SPK[5:7], .11, 3, f['body']); cam = Cam(52)
    def f_(t, D): k = t / (D * .85); f['frost'](.62 * ease(k)); [c(ease(k * 1.7 - .9 * i / 36)) for i, c in enumerate(C_)]; hc(ease(k * 1.3 - .3)); blinkf(f, t, (.5, 1.4), .15); breathe(f, t, .6 * (1 - ease(k))); cam.put(lerp((1.35, -1.55, .85), (.9, -1.75, .80), ease(t / D)), (.06, -.10, .47), None, .002, t)
    return f_
def inside(yaw=-1.05):
    xray(); f = frog(True); f['root'].rotation_euler.z = yaw; return f, organs(f)
def s_organs():
    """And around the organs."""
    f, O = inside(); R = random.Random(3); P = []
    for n in ('heart', 'liver', 'lungs', 'stomach'):
        l = O[n][0].location
        for i in range(7): a = R.uniform(0, 6.28); d = Vector((math.cos(a), R.uniform(-.8, .8), math.sin(a))); P.append((l + d * .13, d))
    C_ = [crystals([p], .075, i, f['body']) for i, p in enumerate(P)]; cam = Cam(44)
    def f_(t, D): k = t / D; [c(ease(k * 2.0 - .8 * i / len(C_))) for i, c in enumerate(C_)]; b = beatk(t * 1.0); O['heart'][0].scale = (1 + .2 * b,) * 3; [em(O[n][1], .35 + .25 * math.sin(t * 5 + i)) for i, n in enumerate(O)]; cam.put(lerp((.3, -2.5, .75), (-.1, -1.95, .62), ease(k)), (0, 0, .42), None, .002, t)
    return f_
def s_eyes():
    """Its eyes turn white."""
    f, lv = bedfrog(.9, 'frost'); c = crystals(SPK, .10, 2, f['body']); c(.8); cam = Cam(62)
    def f_(t, D): f['eyes'](ease((t - .15) / .7)); blinkf(f, t, (), .06); cam.put(lerp((.42, -1.9, .78), (.30, -1.5, .74), ease(t / D)), (.10, -.3, .60), None, .002, t)
    return f_
def s_stop():
    """Its heart stops."""
    f, O = inside(-.75); R = random.Random(3); P = [(O[n][0].location + d * .13, d) for n in ('heart', 'liver', 'stomach') for a in (0, .9, 1.8, 2.7, 3.6, 4.5, 5.4) for d in [Vector((math.cos(a), R.uniform(-.8, .8), math.sin(a)))]]; c = crystals(P, .075, 2, f['body']); c(1); gl = ball(.20, O['heart'][0].location, soft('#ff3040', .6, 1.6), f['body'], seg=24); nosh(gl); cam = Cam(50)
    def f_(t, D): b = beatk(t / .62) if t < .5 else .55 * beatk((t - .5) / .4) if t < .9 else 0; O['heart'][0].scale = (1.25 * (1 + .30 * b),) * 3; d = ease((t - .75) / .25); em(O['heart'][1], .5 + 1.2 * b if t < .9 else .05 * (1 - d)); O['heart'][1].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = _mix(rgb('#ff2a3a'), rgb('#7f8fa8'), d); gl.scale = (max(.001, .4 + b) if t < .9 else .001,) * 3; cam.put(lerp((.05, -1.75, .62), (-.05, -1.35, .55), ease(t / D)), (-.12, -.05, .34), None, .002 + .01 * b, t * 3)
    return f_
def s_sugar():
    """The liver pumps out sugar."""
    f, O = inside(-1.15); su = mat('sugr', '#fff0c0', .2, coat=.6, emit=.9); Lv = O['liver'][0].location; R = random.Random(4); C_ = Copies(box((.032,) * 3, (0, 0, 0), su, bevel=.004)); T = [(.0, -.26, .30), (0, -.34, .44), (.05, .42, .28), (-.05, .5, .22), (.25, .15, .36), (-.25, .1, .36), (.30, -.25, .18), (-.3, -.25, .18), (.42, .0, .32), (-.42, 0, .32), (0, -.30, .55), (.12, .2, .48)]
    I = [(C_.add((0, 0, -9), 0, R.uniform(.7, 1.2)), Vector(T[i % 12]) + Vector((R.uniform(-.07, .07), R.uniform(-.08, .08), R.uniform(-.05, .05))), R.uniform(0, 1), R.uniform(0, 6)) for i in range(150)]; [e.__setattr__('parent', f['body']) for e, *_ in I]; gl = ball(.22, Lv, soft('#ffc040', .7, 1.5), f['body'], seg=24); nosh(gl); tx = [nosh(ball((.05, .05, .05), (0, 0, 0), soft('#ffd060', .35, 1), f['body'], seg=12)) for _ in range(0)]; cam = Cam(42)
    def f_(t, D):
        b = .5 + .5 * math.sin(t * 7.5); k = ease(t / .6); O['liver'][0].scale = (1.15 + .18 * b * k,) * 3; em(O['liver'][1], .4 + 1.0 * b * k); gl.scale = (k * (.9 + .5 * b) + .001,) * 3; em(O['heart'][1], .02)
        for e, g, w, r in I: u = t * .75 - w * 1.1; v = ease(u); e.location = Lv.lerp(g, v) + Vector((0, 0, .10 * math.sin(pi * v))) if u > 0 else (0, 0, -9); e.rotation_euler = (r + 2 * v, r + 3 * v, r)
        cam.put(lerp((.1, -1.9, .65), (-.05, -2.6, .75), ease(t / D)), (0, 0, .40), None, .002, t)
    return f_
def s_cells():
    """Sugary cells keep the ice outside."""
    sky('#1c0a1e', '#4a1a38', '#6a2444', .8); cl = clear('#ffc878', .30, .95, .5); nu = mat('nucl', '#c0407a', .3, coat=.5, emit=.4); su = mat('sugr', '#fff0c0', .2, coat=.6, emit=.9); R = random.Random(2); G = []
    for x, z, r in ((0, .1, .62), (-1.05, .75, .50), (1.05, .72, .52), (-.95, -.75, .55), (1.0, -.68, .50), (0, 1.35, .48), (.05, -1.35, .52)):
        g = empty((x, .2 * abs(x), z)); ball(r, (0, 0, 0), cl, g, seg=48); ball(r * .30, (r * .15, 0, r * .1), nu, g, seg=24); [box((.055,) * 3, tuple(Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized() * r * R.uniform(.45, .8)), su, (R.uniform(0, 3), R.uniform(0, 3), 0), g, .007) for _ in range(16)]; G.append((g, R.uniform(0, 6)))
    ic = icem(); N = [];
    for i in range(22): a = 2 * pi * i / 22 + .1; d = Vector((math.cos(a), 0, math.sin(a) * 1.5)); g = empty(d * 2.6); o = cyl(.14, 1.1, (0, 0, .2), ic, 0, g, smooth=False); g.rotation_mode = 'QUATERNION'; g.rotation_quaternion = (-d).to_track_quat('Z', 'Y'); N.append((g, d, R.uniform(.9, 1.15)))
    area((-2, -4, 3), (0, 0, 0), 2.5, 260, '#fff0e0'); area((3, -2, -1), (0, 0, 0), 2, 90, '#9fd8ff'); cam = Cam(36)
    def f_(t, D): [setattr(g, 'scale', (1 + .03 * math.sin(t * 5 + f), 1, 1 + .03 * math.cos(t * 5 + f))) for g, f in G]; k = ease(t / .35) - .18 * math.sin(max(0, t - .35) * 14) * math.exp(-max(0, t - .35) * 4) * (t > .35); [setattr(g, 'location', d * (3.0 - .95 * k * q)) for g, d, q in N]; cam.put((.0, -5.2, .15), (0, 0, .05), None, .01, t)
    return f_
def s_notdead():
    """It isn't dead."""
    f, lv = bedfrog(1, 'snow'); c = crystals(SPK, .13, 2, f['body']); c(1); fl = flakes(); cam = Cam(44)
    def f_(t, D): fl(t, .5); cam.put(lerp((-.35, -2.3, .85), (-.2, -2.0, .80), ease(t / D)), (0, 0, .58), None, .002, t)
    return f_
def s_pause():
    """It's on pause."""
    f, lv = bedfrog(1, 'snow'); c = crystals(SPK, .13, 2, f['body']); c(1); fl = flakes(); g = empty((0, .55, 1.42)); m = mat('paus', '#ffffff', .3, coat=.5, emit=.9); cyl(.40, .07, (0, .05, 0), mat('pbg', '#2f8fe8', .3, coat=.6, emit=.3), parent=g, rot=(pi / 2, 0, 0)); [box((.11, .09, .38), (q * .11, -.02, 0), m, parent=g, bevel=.02) for q in (1, -1)]; cam = Cam(40)
    def f_(t, D): fl(.5 if t > .25 else t + .25); k = ease(t / .2); g.scale = (max(.001, k * (1 + .35 * math.sin(pi * k))),) * 3; cam.put((.05, -2.8, 1.05), (0, .1, .88), None, .002, t)
    return f_
def s_months():
    """Up to eight months."""
    f, lv = bedfrog(1, 'snow'); c = crystals(SPK, .13, 2, f['body']); c(1); fl = flakes(260); sn = mat('snw', '#f8fbff', .75, sss=.3, bump=.6, bump_scale=6); cap = blob([((0, .05, .0), (.95, .95, .62)), ((.5, .3, .05), (.6, .6, .4)), ((-.55, .2, .0), (.6, .6, .4))], .04, 8, 'cap'); cap.data.materials.append(sn); hc = ball((.27, .25, .09), (0, -.28, .68), sn, seg=24); sl = [o for o in bpy.data.objects if o.type == 'LIGHT' and o.data.type == 'SUN'][0]; bg = [n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'][0]; cam = Cam(37)
    def f_(t, D): u = t * 3.2; d = .5 + .5 * math.cos(2 * pi * u); fl(t, 5); k = ease(t / 1.1); cap.location = (0, .38, -.60 + .60 * k); cap.scale = (1.1, 1, 1); hc.scale = (1, 1, max(.02, k * 1.2)); sl.rotation_euler = (math.radians(50), math.radians(-60 + 120 * (u % 1)), math.radians(-25)); sl.data.energy = 3.4 * d; bg.inputs[1].default_value = .16 + .66 * d; cam.put(lerp((.15, -2.7, .95), (.0, -2.9, 1.0), ease(t / D)), (0, .1, .72), None, .002, t)
    return f_
def s_spring():
    """Then spring comes."""
    lv = woods('spring', 120, lambda a, b: a * a + b * b < .8); f = frog(); f['frost'](.9); f['eyes'](1); c = crystals(SPK, .13, 2, f['body']); flowers(random.Random(2)); sn = mat('snw', '#f8fbff', .75, sss=.3, bump=.6, bump_scale=6); P = [(ball((a, a * .8, a * .3), (x, y, .0), sn, seg=24)) for x, y, a in ((-1.1, .5, .7), (1.2, .8, .8), (0, 1.5, .9), (-1.9, 1.8, .8), (1.7, -.4, .45))]; d = [ball((.02, .02, .032), (0, 0, -9), mat('wdr', '#bfe8ff', .05, coat=1, emit=.2), seg=12) for _ in range(8)]; cam = Cam(37)
    def f_(t, D): k = ease(t / D); [setattr(o.scale, 'z', o.scale.z) or setattr(o.location, 'z', -.22 * k) for o in P]; c(1 - .8 * k); f['frost'](.95 - .25 * k); [setattr(o, 'location', (-.28 + .08 * i, -.30 - .05 * (i % 3), .55 - 1.6 * ((t * 1.3 + i * .27) % .6) ** 2)) for i, o in enumerate(d)]; cam.put(lerp((-.2, -2.9, 1.3), (.1, -2.5, .9), k), (0, 0, lerp(.95, .62, k)), None, .002, t)
    return f_
def s_melt():
    """Melting from the inside out."""
    f, O = inside(-1.05); R = random.Random(3); P = sorted([(Vector((x, y, z)), Vector((x, y * .5, z - .35))) for x, y, z in [(R.uniform(-.26, .26), R.uniform(-.35, .5), R.uniform(.16, .52)) for _ in range(60)]], key=lambda q: (q[0] - Vector((0, 0, .32))).length); C_ = [crystals([p], .08, i, f['body']) for i, p in enumerate(P)]; gl = ball(1, (0, .0, .32), soft('#ffb040', .75, 1.3), f['body'], seg=32); nosh(gl); d = [ball((.018, .018, .028), (0, 0, -9), mat('wdr', '#bfe8ff', .05, coat=1, emit=.4), seg=12) for _ in range(12)]; cam = Cam(44)
    def f_(t, D): k = t / (D * .9); [c(1 - ease(k * 1.9 - .9 * i / len(C_))) for i, c in enumerate(C_)]; r = .08 + .42 * ease(k); gl.scale = (r, r * 1.15, r * .75); [em(O[n][1], .2 + .6 * ease(k * 2)) for n in O]; em(O['heart'][1], .1); [setattr(o, 'location', (-.45 + .08 * i, -.25, .2 - 1.5 * ((t + i * .17) % .45) ** 2) if t > .5 else (0, 0, -9)) for i, o in enumerate(d)]; cam.put(lerp((.0, -2.0, .60), (.1, -2.45, .70), ease(t / D)), (0, 0, .40), None, .002, t)
    return f_
def s_heart():
    """And the heart just starts again."""
    f, O = inside(-.75); gl = ball(.26, O['heart'][0].location, soft('#ff3040', .8, 2.2), f['body'], seg=24); nosh(gl); W = [nosh(_torus(.14, .006, (0, 0, 0), mat('pulw', '#ff6a78', .4, emit=3), None, (pi / 2, 0, 0))) for _ in range(3)]; cam = Cam(50)
    def f_(t, D):
        d = ease((t - .12) / .1); b = beatk((t - .15) / .42) if t > .15 else 0; O['heart'][0].scale = (1.35 * (1 + .36 * b),) * 3; em(O['heart'][1], .1 + d * (.6 + 1.6 * b)); O['heart'][1].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = _mix(rgb('#7f8fa8'), rgb('#ff2a3a'), d); gl.scale = (max(.001, d * (.5 + b)),) * 3
        for i, o in enumerate(W): u = (t - .18 - .42 * i) / .42; o.location = (-.14, -.35, .28); k = .8 + 1.0 * u if 0 < u < 1 else .001; o.scale = (k, k, k * (1 - u) if 0 else k)
        cam.put(lerp((-.05, -1.35, .52), (-.02, -1.6, .58), ease(t / D)), (-.12, -.05, .34), None, .002 + .012 * b, t * 3)
    return f_
def s_how():
    """Scientists still don't know what gives the first spark."""
    sky('#cfd8e8', '#e8eef4', '#ffffff', .4); box((8, .1, 4), (0, 1.7, 2), mat('lw2', '#9fc8d0', .9)); box((8, 7, .1), (0, -1, -.05), checker('lf2', '#f4f6f8', '#c8d8dc', 1.8)); bb = empty((0, 1.6, 2.02)); box((1.5, .05, .8), (0, 0, 0), mat('wfr', '#c8ccd4', .3, .6), parent=bb, bevel=.015); box((1.42, .06, .72), (0, 0, 0), mat('wbd', '#fdfdfd', .3, coat=.5), parent=bb); text('HEART + ??? = HOP', .13, (0, -.035, .12), mat('wmk', '#d0281e', .6), parent=bb, depth=.002); Q = text('?', .30, (0, -.035, -.16), mat('wmk2', '#2f5fd0', .6), parent=bb, depth=.002); wd = mat('ltb', '#f4f4f0', .3, coat=.4); box((1.5, .6, .05), (0, .05, .90), wd, bevel=.01); [cyl(.03, .9, (x, .05, .45), mat('tin', '#d8dde4', .2, .95)) for x in (-.65, .65)]; f = frog(); f['root'].scale = (.34,) * 3; f['root'].location = (0, -.05, .925); P = []
    for (x, yaw, k) in ((-.50, pi + .55, dict(skin='#8a5636', hair='#1a1210', style='bun', glasses=True)), (.52, pi - .55, dict(skin='#f4cba8', hair='#d8d4cc', style='short', stache='#d8d4cc'))): p = person(face='wow', shirt='#f8fafc', pants='#3a4458', shoes='#1a1410', **k); lids(p); stand(p); p['root'].location = (x, .68, 0); p['root'].rotation_euler.z = yaw; P.append(p)
    hg = ball(.014, (0, -.05, 1.0), soft('#ff3040', .8, 2), seg=14); area((-1.8, -2.4, 3.0), (0, 0, 1), 1.8, 140, '#fff6ea'); area((2.2, -1.6, 2.0), (0, 0, 1), 1.0, 40, '#dcebff'); cam = Cam(33)
    def f_(t, D):
        breathe(f, t, 1.5); blinkf(f, t, (.5, 1.3, 2.2)); u = ease((t - .9) / .25)
        for i, p in enumerate(P): d = .06 * math.sin(t * 5 + i * 2); [arm(p, j, lerp(.5, .85, u), lerp(.0, .30, u), lerp(1.5, 1.45, u), .9 * u) for j in (0, 1)]; p['head'].rotation_euler = (.22 * (1 - u), (.14 if i else -.14) * u, d); blink_p(p, t, (.7 + .2 * i, 1.9 + .2 * i))
        f['head'].rotation_euler.z = .5 * math.sin(t * 2.6); cam.put(lerp((.1, -2.1, 1.42), (0, -2.75, 1.50), ease(t / D)), lerp((0, 0, 1.15), (0, .4, 1.36), ease(t / D)), None, .003, t)
    return f_
def s_brain():
    """Then the brain."""
    f, O = inside(-.75); gl = ball(.22, O['brain'][0].location, soft('#ff8ae0', .8, 2), f['head'], seg=24); nosh(gl); Z = [zap(mat('zpy', '#fff0a0', .4, emit=8), 6, .004) for _ in range(4)]; cam = Cam(50)
    def f_(t, D):
        k = ease((t - .08) / .12); fl = k * (.7 + .3 * math.sin(t * 40)); em(O['brain'][1], .1 + 1.8 * fl); O['brain'][0].scale = (1.25 * (1 + .2 * k * math.exp(-t * 3)),) * 3; gl.scale = (max(.001, fl),) * 3; b = beatk(t / .5); O['heart'][0].scale = (1 + .25 * b,) * 3; bpy.context.view_layer.update(); w = O['brain'][0].matrix_world.translation
        for i, z in enumerate(Z): a = i * 1.6 + int(t * 12) * .7; z(w if t > .1 and (int(t * 24) + i) % 3 else None, w + Vector((.26 * math.cos(a), -.05, .26 * math.sin(a))), int(t * 24) + i, .05)
        cam.put(lerp((-.1, -1.75, .72), (-.15, -1.45, .68), ease(t / D)), (-.14, -.1, .48), None, .003, t * 3)
    return f_
def s_legs():
    """Then the legs."""
    lv = woods('spring', 150, lambda a, b: abs(a) < 1.0 and -1.3 < b < 1.5); flowers(random.Random(2)); f = frog(); f['frost'](.12); f['root'].rotation_euler.z = -1.0; cam = Cam(44)
    def f_(t, D): k = .30 * abs(math.sin(t * 11)) * ease((t - .1) / .1) * (1 - ease((t - .75) / .15)); pose(f, k); blinkf(f, t, (.3, .8)); breathe(f, t); f['body'].location.z = .05 * k; f['body'].rotation_euler.x = .12 * k; cam.put(lerp((.4, -3.5, .95), (.3, -3.1, .85), ease(t / D)), (.12, .1, .50), None, .003, t)
    return f_
def s_hop():
    """Hop."""
    lv = woods('spring', 150, lambda a, b: abs(a) < 1.0 and b < 1.5); flowers(random.Random(2)); f = frog(); cam = Cam(32)
    def f_(t, D): u = (t - .06) / .62; hoparc(f, u, (-.1, 1.0, 0), (.1, -2.0, .15), 1.15); blinkf(f, t, (.05,)); cam.put((.1, -3.3, .75), (0, 0, .85 + .25 * math.sin(pi * max(0, min(1, u)))), None, .004, t)
    return f_
def s_moral():
    """Sometimes winter isn't the end."""
    lv = woods('spring', 110, lambda a, b: a * a + b * b < .8); flowers(random.Random(7), 40); f = frog(); f['root'].rotation_euler.z = .25; bm = [mat('bf%d' % i, c, .5, emit=.25) for i, c in enumerate(('#ff8a2e', '#4fa8ff'))]; B = []
    for i in range(2): g = empty(); w = []; [(w.append(empty(parent=g)), ball((.075, .006 + .05, .004), (q * .07, 0, 0), bm[i], w[-1], seg=16)) for q in (1, -1)]; ball((.012, .05, .012), (0, 0, 0), mat('bbd2', '#22201e', .6), g, seg=12); B.append((g, w))
    cam = Cam(36)
    def f_(t, D):
        breathe(f, t); blinkf(f, t, (.8, 2.0))
        for i, (g, w) in enumerate(B): a = t * 1.5 + i * 3; g.location = ((.75 * math.cos(a), .2 + .4 * math.sin(a), 1.05 + .15 * math.sin(t * 4 + i)) if i else lerp((.9, -.6, 1.3), (.0, -.64, .50), ease(t / 1.3))); g.rotation_euler = (.3, 0, a if i else .4); fa = .9 * math.sin(t * (22 if i or t < 1.3 else 5)) * (1 if i or t < 1.3 else .6); w[0].rotation_euler.y = -fa; w[1].rotation_euler.y = fa
        k = ease((t - 1.2) / .3); f['head'].rotation_euler.x = -.06 * k; cam.put(lerp((.5, -2.6, .8), (0, -3.1, 1.05), ease(t / D)), (0, 0, lerp(.60, .78, ease(t / D))), None, .003, t)
    return f_
def s_cta():
    """Warmer stories: a happy frog in the sun, hopping off."""
    lv = woods('spring', 110, lambda a, b: abs(a) < .9 and b < 1.4); flowers(random.Random(7), 40); f = frog(); sg = empty((0, .0, .53), f['head']); dk = mat('sgl', '#14161c', .08, coat=1); wh = mat('sglw', '#ffffff', .3, emit=1.0); rm = mat('sgr', '#ffd23a', .3, coat=.5); [(box((.27, .03, .19), (q * .185, -.300, -.325), rm, (-.1, q * .10, q * .22), sg, .05), box((.235, .034, .155), (q * .185, -.304, -.325), dk, (-.1, q * .10, q * .22), sg, .04), box((.018, .006, .075), (q * .185 - .05, -.330, -.310), wh, (0, .5, q * .22), sg)) for q in (1, -1)]; box((.14, .03, .035), (0, -.325, -.290), rm, parent=sg, bevel=.01); cam = Cam(35)
    def f_(t, D):
        k = ease((t - .55) / .35); sg.location.z = lerp(1.9, .53, k); b = abs(math.sin(t * 5.2)) * (t > 1.0) * (t < 2.35); f['body'].location.z = .07 * b; breathe(f, t); blinkf(f, t, (.3,)); f['head'].rotation_euler.y = .10 * math.sin(t * 5.2) * (t > 1); pose(f, .12 * b); u = (t - 2.45) / .6
        if t > 2.3: hoparc(f, u, (0, 0, 0), (.1, -2.9, .6), 1.2)
        cam.put(lerp((.2, -2.9, .85), (0, -2.7, .95), ease(t / 2)), (0, 0, .75 + .3 * ease(u)), None, .003, t)
    return f_

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
