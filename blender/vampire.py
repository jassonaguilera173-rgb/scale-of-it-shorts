"""Episode: A Vampire Moved to Alaska. Then Summer Came.  Usage: python vampire.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. Vlad and the neighbours face +Y at rest and are turned to the camera at -Y."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from octopus import pt, see_through, pane
from pizza import text
from beards import hnd, cam_face, snowfall, SN
FPS = 24
SHOTS = {'freezer': 4.05, 'sunup': 2.5, 'paradise': 2.1, 'brochure': 1.65, 'utq': 2.2, 'sets': 2.35, 'sixty': 2.3, 'packs': 2.5, 'noon': 2.1, 'choir': 1.75, 'friends': 3.45, 'sliver': 3.3, 'risen': 2.6, 'eighty': 2.3, 'page2': 2.45, 'knock': 1.95, 'soup': 2.3, 'see': 1.6, 'cta': 4.0}
FAST = {'packs', 'noon', 'friends', 'risen', 'eighty'}
RR = lambda s: random.Random(s)
def grid(f, nu, nv, m, parent=None):
    me = bpy.data.meshes.new('grid'); me.from_pydata([f(i / (nu - 1), j / (nv - 1)) for j in range(nv) for i in range(nu)], [], [(j * nu + i, j * nu + i + 1, (j + 1) * nu + i + 1, (j + 1) * nu + i) for j in range(nv - 1) for i in range(nu - 1)]); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.materials.append(m); o = bpy.data.objects.new('grid', me); bpy.context.collection.objects.link(o); o.parent = parent; return o
def vlad(face='happy', cape=True, s=1.14):
    p = person(skin='#dcd6ea', hair='#15121c', shirt='#1f1b2a', pants='#1f1b2a', shoes='#0e0c14', style='short', face=face, scale=s, head=1.24, collar='#ffffff'); lids(p); h = p['head']; hr = mat('hair', '#15121c', .35, coat=.5); ball((.035, .030, .045), (0, .128, .285), hr, h, (-.5, 0, 0)); fg = mat('fang', '#ffffff', .2, coat=1); [cyl(.0085, .026, (s_ * .020, .164, .050 if face != 'sad' else .066), fg, .001, h, (pi, 0, 0)) for s_ in (1, -1)]; [cyl(.022, .07, (s_ * .160, .0, .185), p['skin'], .004, h, (0, s_ * .45, 0)) for s_ in (1, -1)]
    rd = mat('bow', '#d8223a', .5, sheen=.4); b = p['body']; [ball((.042, .016, .026), (s_ * .036, .118, .515), rd, b, (0, s_ * .3, 0), seg=16) for s_ in (1, -1)]; ball((.055, .03, .10), (0, .095, .40), mat('vst', '#ffffff', .8), b)
    if cape:
        ou, inn = mat('capeo', '#14111d', .7, sheen=.5), mat('capei', '#b81a32', .7, sheen=.5)
        def sh(d): return lambda u, v: ((lambda a, r, z: (r * math.sin(a) * (1 + .03 * math.cos(a * 7) * v), -r * math.cos(a) * .80 - .015, z))((u - .5) * 2 * (1.72 - .25 * v), .225 + .15 * v ** .8 + d, .50 - 1.16 * v))
        grid(sh(.008), 40, 14, ou, b); grid(sh(0), 40, 14, inn, b); co = lambda d: (lambda u, v: ((lambda a, r, z: (r * math.sin(a), -r * math.cos(a) * .9 - .02, z))((u - .5) * 2 * 2.05, .135 + .115 * v + d, .47 + (.24 - .06 * math.cos((u - .5) * 2 * 2.05 * 1.5)) * v))); grid(co(.007), 30, 6, ou, b); grid(co(0), 30, 6, inn, b)
    return p
def local(i=0, face='happy', hood=True, s=1.0):
    """A neighbour in a parka with a fur ruff."""
    c = ('#e0453a', '#2f8fb8', '#f0a52e', '#5fae5a')[i % 4]; p = person(skin=('#c98a62', '#d9a07a', '#b87850', '#eab894')[i % 4], hair=('#17100d', '#17100d', '#d8d2c8', '#8a4a22')[i % 4], shirt=c, pants='#3a4358', shoes='#e8dcc8', style=('short', 'long', 'bun', 'messy')[i % 4], face=face, scale=s); lids(p); f = mat('ruff', '#f2e6d0', .95, bump=1.3, bump_scale=40, sheen=.7); o = lathe([(.17, .10), (.20, -.05), (.24, -.24), (.225, -.24), (.15, 0)], mat('park' + c, c, .85, sheen=.5, bump=.2), parent=p['body']); o.scale.y = .8; t = _torus(.232, .026, (0, 0, -.24), f, p['body']); t.scale = (1, .8, 1); [cyl(.056, .05, (0, 0, -.19), f, parent=e) for e in p['elbows']]
    if hood: t = _torus(.190, .046, (0, .015, .165), f, p['head'], (pi / 2, 0, 0)); t.scale = (1, 1.05, 1.0); ball((.195, .16, .20), (0, -.055, .17), mat('park' + c, c, .85, sheen=.5, bump=.2), p['head'])
    else: _torus(.11, .045, (0, -.01, .50), f, p['body'])
    return p
# ---------- places ----------
def gable(x, y, c, w=3.0, d=3.2, h=2.1, yaw=0, lit=True, snow=True):
    g = empty((x, y, 0)); g.rotation_euler.z = yaw; m = mat('hs' + c, c, .8, bump=.2); box((w, d, h), (0, 0, h / 2 + .25), m, parent=g); me = bpy.data.meshes.new('gb'); z = h + .25; a = w * .42; me.from_pydata([(-w / 2, -d / 2, z), (w / 2, -d / 2, z), (0, -d / 2, z + a), (-w / 2, d / 2, z), (w / 2, d / 2, z), (0, d / 2, z + a)], [], [(0, 1, 2), (5, 4, 3)]); me.materials.append(m); o = bpy.data.objects.new('gb', me); bpy.context.collection.objects.link(o); o.parent = g; L = math.hypot(w / 2, a) + .22; an = math.atan2(a, w / 2); [box((L, d + .4, .09), (s * (w / 4 + .06), 0, z + a / 2 - .01), mat('hrf', '#4a4f5c', .8), (0, s * an, 0), g) for s in (1, -1)]; snow and [box((L * 1.02, d + .5, .16), (s * (w / 4 + .07), 0, z + a / 2 + .11), SN(), (0, s * an, 0), g, .07) for s in (1, -1)]
    wn = mat('hwn%d' % lit, '#ffcf6a' if lit else '#7fa8c8', .3, emit=3.0 if lit else .1); tr = mat('htr', '#fffaf0', .6); [(box((.62, .05, .66), (q * w * .27, -d / 2 - .03, 1.45), wn, parent=g), box((.78, .04, .82), (q * w * .27, -d / 2 - .015, 1.45), tr, parent=g), box((.04, .06, .66), (q * w * .27, -d / 2 - .045, 1.45), tr, parent=g)) for q in (1, -1)]; box((.62, .06, 1.35), (0, -d / 2 - .02, .95), mat('hdr', '#5a3a2a', .7), parent=g); [cyl(.07, .3, (q * w * .4, r * d * .4, .12), mat('hdr', '#5a3a2a', .7), parent=g) for q in (1, -1) for r in (1, -1)]; return g
class Aurora:
    def __init__(s, n=3, y=60, k=1.0):
        s.B = []
        for i in range(n):
            m = bpy.data.materials.new('au'); m.use_nodes = True; nt = m.node_tree; N = nt.nodes.new; L = nt.links.new; em = N('ShaderNodeEmission'); em.inputs[1].default_value = 1.5 * k; uv = N('ShaderNodeAttribute'); uv.attribute_name = 'v'; cr = N('ShaderNodeValToRGB'); e = cr.color_ramp.elements; e[0].color = rgb('#5affa0'); e[1].color = rgb('#b05aff'); e.new(.45).color = rgb('#3fe0c8'); L(uv.outputs[2], cr.inputs[0]); L(cr.outputs[0], em.inputs[0]); mx = see_through(m, em.outputs[0], .5); ar = N('ShaderNodeValToRGB'); q = ar.color_ramp.elements; q[0].color = (.75, .75, .75, 1); q[0].position = .0; q[1].color = (1, 1, 1, 1); q[1].position = .95; x = q.new(.12); x.color = (.25, .25, .25, 1); L(uv.outputs[2], ar.inputs[0]); L(ar.outputs[0], mx.inputs[0])
            nu, nv = 90, 8; me = bpy.data.meshes.new('au'); me.from_pydata([(0, 0, 0)] * (nu * nv), [], [(j * nu + i_, j * nu + i_ + 1, (j + 1) * nu + i_ + 1, (j + 1) * nu + i_) for j in range(nv - 1) for i_ in range(nu - 1)]); a = me.attributes.new('v', 'FLOAT', 'POINT'); a.data.foreach_set('value', [j / (nv - 1) for j in range(nv) for _ in range(nu)]); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.materials.append(m); o = bpy.data.objects.new('au', me); bpy.context.collection.objects.link(o); o.visible_shadow = False; s.B.append((me, y + 6 * i, 15 + 5 * i, i * 2.1))
    def put(s, t):
        for me, y, z, q in s.B: me.vertices.foreach_set('co', [c for j in range(8) for i in range(90) for c in ((i - 45) * .95, y + 3 * math.sin(i * .13 + t * .8 + q), z + 3 * math.sin(i * .07 + q + t * .3) + (j / 7) * (9 + 2 * math.sin(i * .31 + t * 2 + q)))]); me.update()
def night(k=1.0, aur=True): sky('#0a1640', '#22407f', '#4a74a8', .75 * k); R = RR(4); [ball(R.uniform(.05, .13), (R.uniform(-45, 45), 95, R.uniform(8, 62)), mat('st3', '#ffffff', emit=6), seg=8) for _ in range(110)]; sun((.85, 0, .6), 1.5, '#9fc0ff', .05); bpy.context.scene.view_settings.exposure = .85; return Aurora() if aur else None
def polar(y=130): box((400, 300, .2), (0, 190, -.28), mat('ice', '#dcecf6', .35, coat=.4, bump=.3, bump_scale=.5))
def town(dark=True, snow=True, sign=True, gap=3.0):
    A = night() if dark else None
    if not dark: sky('#3f93e8', '#a8dcf6', '#fff0c8', .95); bpy.context.scene.view_settings.exposure = .55
    g = SN() if snow else mat('tun', '#9fb05a', .95, vary=.35, bump=.8, bump_scale=2); box((120, 70, .2), (0, 30, -.1), g); polar(); C = ('#d8503f', '#3f8fb8', '#f0b03a', '#5fa86a', '#e88a4a', '#7a6ac0'); [gable(s * (gap + 1.5 + .2 * (i % 2)), 5.0 + i * 4.8, C[(i * 2 + (s > 0)) % 6], yaw=-s * .28, lit=dark, snow=snow) for s in (1, -1) for i in range(3)]; bn = mat('bone', '#efe6d0', .6, bump=.3); [tube([(s * 2.5, 17, -.2), (s * 2.3, 17, 2.4), (s * 1.3, 17, 4.5), (s * .1, 17, 5.1)], .17, bn, None, [1.2, 1.1, .9, .6]) for s in (1, -1)]
    if sign: q = empty((-1.75, 4.0, 1.5)); box((1.7, .07, .42), (0, 0, 0), mat('sgg', '#2f6a4a', .6), parent=q, bevel=.02); box((1.78, .05, .50), (0, .012, 0), mat('htr', '#fffaf0', .6), parent=q, bevel=.02); text('UTQIAGVIK', .235, (0, -.042, -.01), mat('wht', '#ffffff', .6, emit=.4), parent=q, depth=.003); [cyl(.035, 1.9, (-1.75 + a, 4.06, .75), mat('pst', '#8a8f98', .5, .4)) for a in (-.6, .6)]
    if dark: [pt((s * 1.6, 3.6 + i * 4, 1.5), 42, '#ffc070', .3) for s in (1, -1) for i in range(2)]; area((-.8, -2.6, 2.6), (0, 2, 1.1), 2, 95, '#cfe0ff')
    if snow: [ball((R.uniform(.5, .9), R.uniform(.4, .7), R.uniform(.2, .4)), (s * (gap - .1 + R.uniform(-.1, .4)), 2.2 + i * 2.4, .0), SN(), seg=20) for R in [RR(6)] for s in (1, -1) for i in range(5)]
    return A
def bigsun(loc, r=2.2, faces=True):
    g = empty(loc); y = mat('sunb', '#ffd028', .6, emit=2.6); ball((r, r * .4, r), (0, 0, 0), y, g); g2 = empty((0, 0, 0), g); ra = mat('sunr', '#ffb01f', .6, emit=2.0); [cyl(r * .16, r * .5, (r * 1.38 * math.sin(a), 0, r * 1.38 * math.cos(a)), ra, .01, g2, (0, a, 0)) for a in (i * pi / 6 for i in range(12))]
    if faces: dk = mat('pupil', '#1c0f0a', .2); [ball((r * .09, r * .05, r * .14), (s * r * .30, -r * .39, r * .12), dk, g, seg=20) for s in (1, -1)]; tube([(-r * .34, -r * .36, -r * .14), (0, -r * .40, -r * .32), (r * .34, -r * .36, -r * .14)], r * .045, dk, g, [.6, 1, .6]); [ball((r * .12, r * .03, r * .07), (s * r * .56, -r * .32, -r * .08), mat('chk', '#ff8a4a', .6, emit=1), g, seg=16) for s in (1, -1)]
    return g, g2
def castle():
    sky('#141030', '#2a2450', '#3f3a70', .5); st = mat('stone', '#6f6a86', .95, bump=1, bump_scale=4, vary=.25); box((9, 8, .1), (0, 1, -.05), mat('stf', '#4f4a64', .8, bump=.5, bump_scale=3)); [box(s, c, st) for s, c in (((3.4, .3, 4.5), (-2.45, 3.6, 2.25)), ((3.4, .3, 4.5), (2.45, 3.6, 2.25)), ((1.6, .3, 1.2), (0, 3.6, .6)), ((1.6, .3, 1.6), (0, 3.6, 3.7)))]; ball((1.1, .1, 1.1), (.25, 20, 3.3), mat('moon', '#fff4d6', .9, emit=1.6)); [cyl(.03, 1.8, (x, 3.6, 2.05), mat('irn', '#1a1822', .5)) for x in (-.4, 0, .4)]; rd = mat('crt', '#8a1a30', .9, sheen=.5); [tube([(s * (.95 + i * .11), 3.35 + .03 * (i % 2), 3.3), (s * (1.0 + i * .12), 3.35, 1.6), (s * (.95 + i * .13), 3.35 + .03 * (i % 2), .05)], .07, rd) for s in (1, -1) for i in range(4)]
    F = []
    for x in (-1.35, 1.35): cyl(.03, 1.5, (x, 2.7, .75), mat('irn', '#1a1822', .5)); [(cyl(.025, .2, (x + a, 2.7, 1.6), mat('wax', '#f8f0dc', .5, sss=.3)), F.append(ball((.016, .016, .04), (x + a, 2.7, 1.74), mat('flm', '#ffb84a', .5, emit=14), seg=12))) for a in (-.16, 0, .16)]; box((.38, .03, .03), (x, 2.7, 1.49), mat('irn', '#1a1822', .5)); pt((x, 2.5, 1.9), 55, '#ffb060', .08)
    area((1.0, -2.0, 2.4), (0, 1.6, 1.3), 1.4, 90, '#e8dcff'); bpy.context.scene.view_settings.exposure = .7; return F
def brochure(page=1, w=.50):
    g = empty(); box((w, .006, w * 1.3), (0, 0, 0), mat('brp%d' % page, '#16285a' if page == 1 else '#bfe6fb', .5, coat=.3), parent=g, bevel=.002); wt = mat('wht', '#ffffff', .6, emit=.4); yl = mat('brY', '#ffd23f', .5, emit=.5); ik = mat('ink', '#1d2440', .8)
    if page == 1: text('VISIT', w * .11, (0, -.005, w * .50), yl, parent=g, depth=.0006); text('UTQIAGVIK', w * .155, (0, -.005, w * .33), wt, parent=g, depth=.0006); text('65 DAYS', w * .15, (0, -.005, -w * .36), yl, parent=g, depth=.0006); text('OF NIGHT!', w * .13, (0, -.005, -w * .51), wt, parent=g, depth=.0006); ball((w * .15, .003, w * .15), (0, -.004, w * .03), mat('mnb', '#fff4d6', .8, emit=.5), g); ball((w * .13, .003, w * .13), (w * .07, -.0065, w * .07), mat('brp1', '#16285a', .5), g); [ball((w * .012, .002, w * .012), (w * x, -.004, w * z), wt, g, seg=8) for x, z in ((-.35, .15), (.35, .2), (-.28, -.1), (.34, -.12), (-.4, 0), (.2, -.2))]
    else: text('PAGE 2', w * .10, (0, -.005, w * .54), ik, parent=g, depth=.0006); text('SUMMER', w * .17, (0, -.005, w * .36), mat('redt', '#d8322a', .6), parent=g, depth=.0006); q = empty((0, -.006, w * .02), g); ball((w * .13, .003, w * .13), (0, 0, 0), yl, q); [box((w * .03, .002, w * .08), (w * .20 * math.sin(a), 0, w * .20 * math.cos(a)), yl, (0, a, 0), q) for a in (i * pi / 5 for i in range(10))]; text('SUN ALL DAY.', w * .105, (0, -.005, -w * .32), ik, parent=g, depth=.0006); text('SUN ALL NIGHT.', w * .105, (0, -.005, -w * .47), ik, parent=g, depth=.0006); g['sun'] = 1; return g, q
    return g
def home(dark=False, door=True):
    """A bright kitchen: freezer at the front, door at the back (y = 3.6)."""
    sky('#3f93e8', '#a8dcf6', '#fff0c8', .2 if dark else 1.0); w = mat('kw', '#ffd98a', .9); box((9, 8, .1), (0, 1, -.05), mat('kf', '#d9a866', .5, bump=.2, coat=.2)); [box(s, c, w) for s, c in (((2.6, .2, 4), (-2.15, 3.6, 2)), ((.75, .2, 4), (.475, 3.6, 2)), ((2.5, .2, 4), (2.95, 3.6, 2)), ((.95, .2, 1.7), (-.375, 3.6, 3.15)), ((.85, .2, .95), (1.275, 3.6, .475)), ((.85, .2, 1.7), (1.275, 3.6, 3.15)))]; wh = mat('htr', '#fffaf0', .6); [box(s, c, wh, bevel=.01) for s, c in (((.09, .26, 2.35), (-.89, 3.56, 1.17)), ((.09, .26, 2.35), (.14, 3.56, 1.17)), ((1.15, .24, .09), (-.375, 3.57, 2.35)), ((1.05, .24, .08), (1.275, 3.57, .93)), ((1.05, .24, .08), (1.275, 3.57, 2.35)), ((.08, .22, 1.4), (.83, 3.58, 1.63)), ((.08, .22, 1.4), (1.72, 3.58, 1.63)))]
    D = empty((-.83, 3.50, 0)); box((.90, .06, 2.28), (.45, 0, 1.15), mat('kdr', '#3f8fb8', .6), parent=D, bevel=.01); ball(.04, (.80, -.06, 1.1), mat('goldx', '#f0b429', .22, .95), D); gr = mat('tun', '#9fb05a', .95, vary=.35); box((60, 30, .1), (0, 19, -.1), gr); gable(3.5, 12, '#d8503f', lit=False, snow=False); gable(-3.5, 14, '#3f8fb8', lit=False, snow=False)
    if not dark: sun((-.95, 0, .25), 4.5, '#ffe9b0', .02)
    area((1.2, -2.2, 3.0), (0, 1.3, .9), 1.8, 40 if dark else 120, '#cfe0ff' if dark else '#fff2dc'); bpy.context.scene.view_settings.exposure = .7 if dark else .5; return D
def freezer(x=0, y=1.35, op=1.25):
    """Chest freezer, lid hinged at the back."""
    g = empty((x, y, 0)); w = mat('fzw', '#f8fbff', .3, coat=.6); [box(s, c, w, parent=g, bevel=.02) for s, c in (((1.5, .07, .85), (0, -.36, .425)), ((1.5, .07, .85), (0, .36, .425)), ((.07, .79, .85), (-.72, 0, .425)), ((.07, .79, .85), (.72, 0, .425)))]; box((1.4, .7, .05), (0, 0, .12), w, parent=g); [box((1.42, .012, .03), (0, -.40, z), mat('fzs', '#8fb8d8', .4), parent=g) for z in (.12, .70)]; text('FROZEN FOOD', .125, (0, -.400, .43), mat('fzt', '#2f6fb0', .6), parent=g, depth=.002); L = empty((0, .36, .87), g); box((1.56, .80, .09), (0, -.38, .03), w, parent=L, bevel=.03); L.rotation_euler.x = -op; R = RR(5); B = ('#3f8f4a', '#e0453a', '#3f7fd0', '#ffc83a'); [box((.26, .10, .18), (R.uniform(-.55, .55), R.choice((-.24, .24)), .80 + R.uniform(-.06, .02)), mat('fb%d' % (i % 4), B[i % 4], .6), (R.uniform(-.3, .3), R.uniform(-.3, .3), R.uniform(-.4, .4)), g, .006) for i in range(9)]; fr = mat('frst', '#e8f6ff', .9, sss=.3, bump=.6, bump_scale=20); [ball((R.uniform(.06, .12), .03, R.uniform(.02, .04)), (-.68 + i * .125, -.37, .86), fr, g, seg=14) for i in range(12)]; g.name = 'fz'; return g, L
def frost(p): fr = mat('frst', '#e8f6ff', .9, sss=.3, bump=.6, bump_scale=20); [ball((.035, .03, .02), (x, .10 + .03 * (1 - abs(x) * 8), .318), fr, p['head'], seg=12) for x in (-.09, -.04, .02, .07)]; cyl(.010, .06, (0, .178, .088), mat('ici', '#bfe6ff', .1, coat=1), .001, p['head'], (pi, 0, 0)); [cyl(.007, .035, (s * .05, .165, .195), mat('ici', '#bfe6ff', .1, coat=1), .001, p['head'], (pi, 0, 0)) for s in (1, -1)]
def infz(p, x=0, y=1.42, z=-.62): p['root'].location = (x, y, z); p['root'].rotation_euler.z = pi
# ---------- shots ----------
def s_freezer():
    home(); g, L = freezer(op=.1); p = vlad('wow', True); frost(p); m = mat('fog', '#ffffff', 1, emit=.5); see_through(m, m.node_tree.nodes['Principled BSDF'].outputs[0], .90); R = RR(3); F = [(ball(1, (0, 0, -9), m, seg=14), R.uniform(-.7, .7), R.random(), R.uniform(.10, .2)) for _ in range(16)]; cam = Cam(33)
    def f(t, T):
        k = ease((t - .15) / .45); L.rotation_euler.x = -lerp(.02, 1.45, k); sh = .010 * math.sin(t * 46); infz(p, sh, 1.38, lerp(-1.25, -.60, ease((t - .25) / .5))); stand(p); [arm(p, i, 1.05, -.42, 1.75) for i in (0, 1)]; look = math.sin(max(0, t - 1.2) * 2.6); p['head'].rotation_euler = (-.03, 0, .5 * look); blink_p(p, t, (1.1, 2.4, 3.5))
        for o, x, q, r in F: a = (q + t * .45) % 1; o.location = (x + .2 * math.sin(a * 5 + q), .93 - .25 * a, .88 - .55 * a * a); o.scale = (r * (.35 + .6 * a),) * 3 if a < .9 else (.001,) * 3
        cam.put(lerp((.35, -1.9, 1.75), (.05, -1.25, 1.55), ease(t / T)), lerp((0, 1.3, .95), (0, 1.3, 1.12), ease(t / T)), None, .01, t)
    return f
def s_sunup():
    """It goes round. It does not go down."""
    town(False, False); S, rays = bigsun((0, 45, 20), 4.2); l = sun((.9, 0, -.6), 4.5, '#ffe2a0', .02); cam = Cam(31)
    def f(t, T): a = 1.2 - t * 2.3; S.location = (11 * math.sin(a), 46, 20 + 3.4 * math.cos(a)); rays.rotation_euler.y = t * .8; l.rotation_euler = (.9 - .2 * math.cos(a), 0, .9 * math.sin(a)); cam.put(lerp((.4, -4.2, 1.9), (.0, -3.0, 1.9), ease(t / T)), lerp((0, 10, 5.2), (0, 10, 5.0), ease(t / T)), None, .008, t)
    return f
def s_paradise():
    F = castle(); p = vlad('happy'); b = brochure(1, .40); b.rotation_euler = (0, 0, 0); from barrel import heartp; H = [heartp(.06 + .02 * (i % 2)) for i in range(5)]; cam = Cam(33)
    def f(t, T):
        stand(p); cam_face(p, 0, 2.1, 0, .12 * math.sin(t * 2.4)); k = ease((t - .5) / .4); [arm(p, i, lerp(.80, .75, k), lerp(-.10, -.25, k), lerp(.9, 1.25, k)) for i in (0, 1)]; c = (hnd(p, 0) + hnd(p, 1)) / 2; b.location = c + Vector((0, -.07, -.04)); b.rotation_euler = (-.15, .1 * math.sin(t * 3), pi * 0); p['head'].rotation_euler = (lerp(-.2, .15, k), .12 * math.sin(t * 3), 0); blink_p(p, t, (.3, 1.3, 1.45))
        for i, h in enumerate(H): a = t - .5 - .22 * i; h.location = ((i - 2) * .22 + .05 * math.sin(a * 5), 1.9, 1.85 + .5 * a) if a > 0 else (0, 0, -9); h.scale = (max(.001, ease(a / .2)),) * 3
        [setattr(o, 'scale', (1, 1, 1 + .2 * math.sin(t * 19 + i))) for i, o in enumerate(F)]; cam.put(lerp((.3, -1.6, 1.6), (.05, -.8, 1.6), ease(t / T)), (0, 2, 1.50), None, .008, t)
    return f
def s_brochure():
    F = castle(); b = brochure(1, .62); b.location = (0, .9, 1.45); cam = Cam(36)
    def f(t, T): b.rotation_euler = (0, .03 * math.sin(t * 3), .5 - .55 * ease(t / .5)); cam.put(lerp((.05, -.55, 1.5), (0, -.30, 1.46), ease(t / T)), (0, .9, 1.45), None, .004, t)
    return f
def s_utq():
    A = town(True); sf = snowfall(); p = vlad('happy'); cam = Cam(31)
    def f(t, T): A.put(t); sf(t); stand(p); cam_face(p, .55, 3.4, .0, .15); k = ease((t - .6) / .4); [arm(p, i, lerp(.3, 1.9, k), .75, .25) for i in (0, 1)]; p['head'].rotation_euler = (.12, .05 * math.sin(t * 3), .1); blink_p(p, t, (.9, 1.9)); cam.put(lerp((.5, -2.6, 1.9), (.05, -1.5, 1.75), ease(t / T)), lerp((0, 10, 4.2), (-.1, 10, 2.9), ease(t / T)), None, .01, t)
    return f
def s_sets():
    """Goodbye, Sun. See you in two months."""
    sky('#2a3f8a', '#e8784a', '#ffc46a', .8); bpy.context.scene.view_settings.exposure = .55; w0 = bpy.context.scene.world; box((120, 70, .2), (0, 30, -.1), SN()); polar(); S, rays = bigsun((0, 120, 9), 9); [gable(s * 5.6, 9 + i * 6, c, yaw=-s * .28) for s, i, c in ((1, 0, '#d8503f'), (-1, 0, '#3f8fb8'), (1, 1, '#f0b03a'), (-1, 1, '#5fa86a'))]; L = [local(0), local(1)]; l = sun((1.35, 0, pi), 2.6, '#ffa060', .03); area((0, -3, 3), (0, 3, 1), 3, 90, '#ffd0b0'); bg = next(n for n in w0.node_tree.nodes if n.type == 'BACKGROUND'); cam = Cam(32)
    def f(t, T):
        k = ease((t - .2) / 1.75); S.location.z = lerp(13, -14.5, k); rays.rotation_euler.y = t * .5; bg.inputs[1].default_value = lerp(.9, .36, k); l.data.energy = 2.6 * (1 - k)
        for i, p in enumerate(L): stand(p); p['root'].location = ((-.55, .55)[i], 4.2, 0); p['root'].rotation_euler.z = (-.1, .1)[i]; arm(p, i == 0 and 1 or 0, 2.7, -.2 - .25 * math.sin(t * 9 + i), .2)
        cam.put(lerp((.2, -1.6, 2.0), (0, -.8, 1.9), ease(t / T)), (0, 20, 4.0), None, .008, t)
    return f
def s_sixty():
    A = town(True); sf = snowfall(); C = empty((0, 3.0, 1.55)); box((1.05, .05, 1.10), (0, 0, 0), mat('cal', '#fffdf4', .8), parent=C, bevel=.01); box((1.05, .06, .24), (0, -.003, .43), mat('nv', '#2f4fb0', .7), parent=C, bevel=.01); text('NIGHT', .17, (0, -.035, .43), mat('wht', '#ffffff', .6, emit=.4), parent=C, depth=.002); N = [text(str(n), .62, (0, -.03, -.11), mat('ink', '#1d2440', .8), parent=C, depth=.002) for n in range(1, 66, 4)]; pg = [box((1.0, .004, .84), (0, -.06, -.1), mat('cal', '#fffdf4', .8)) for _ in range(4)]; cam = Cam(33)
    def f(t, T):
        A.put(t * 3); sf(t * 2); k = ease(t / 1.75); n = min(16, int(k * 16.99)); [setattr(o, 'hide_render', i != n) for i, o in enumerate(N)]; C.rotation_euler = (0, .03 * math.sin(t * 14) * (t < 1.7), 0); u = 1 + .12 * math.exp(-max(0, t - 1.75) * 8) * (t > 1.72); C.scale = (u,) * 3
        for i, o in enumerate(pg): a = (t * 2.4 + i / 4) % 1; o.hide_render = t > 1.75; o.location = ((.35 + .9 * a) * (1 if i % 2 else -1), 2.95 - .3 * a, 1.45 + 1.1 * a); o.rotation_euler = (-1.4 * a, a * (2 if i % 2 else -2), 0); o.scale = (.42 * (1 - .4 * a),) * 3
        cam.put(lerp((.3, -1.3, 1.6), (.03, -.9, 1.6), ease(t / T)), (0, 3, 1.72), None, .008, t)
    return f
def coffin(parent=None):
    g = empty(parent=parent); w = mat('cfw', '#6a3a22', .35, coat=.5, bump=.2, vary=.1); P = [(-.20, 0), (.20, 0), (.33, 1.30), (.20, 1.85), (-.20, 1.85), (-.33, 1.30)]
    for d0, d1, k, m in ((-.20, .10, 1, w), (-.25, -.20, 1.06, mat('cfl2', '#7a4628', .35, coat=.5))): me = bpy.data.meshes.new('cf'); v = [(x * k, d0, .925 + (z - .925) * k) for x, z in P] + [(x * k, d1, .925 + (z - .925) * k) for x, z in P]; me.from_pydata(v, [], [(0, 1, 2, 3, 4, 5), (11, 10, 9, 8, 7, 6)] + [(i, i + 6, (i + 1) % 6 + 6, (i + 1) % 6) for i in range(6)]); me.materials.append(m); o = bpy.data.objects.new('cf', me); bpy.context.collection.objects.link(o); o.parent = g
    gd = mat('goldx', '#f0b429', .22, .95); [cyl(.09, .06, (s * .2, .02, -.06), mat('tyr', '#1d1f24', .8), parent=g, rot=(0, pi / 2, 0)) for s in (1, -1)]; Y = -.262; cyl(.13, .006, (-.10, Y, 1.25), mat('sk1', '#ffd23f', .5), parent=g, rot=(pi / 2, 0, 0)); text('ALASKA', .062, (-.10, Y - .005, 1.25), mat('ink', '#1d2440', .8), parent=g, depth=.001); box((.30, .006, .17), (.06, Y, .90), mat('sk2', '#e0453a', .5), (0, .2, 0), g); text('FRAGILE', .062, (.06, Y - .005, .90), mat('wht', '#ffffff', .6, emit=.4), (pi / 2, -.2, 0), g, .001); cyl(.10, .006, (-.03, Y, .52), mat('sk3', '#5fc4e0', .5), parent=g, rot=(pi / 2, 0, 0)); ball((.045, .004, .05), (-.03, Y - .004, .52), mat('wht', '#ffffff', .6, emit=.4), g, seg=16); tube([(-.14, -.1, 1.85), (-.14, -.1, 2.1), (.14, -.1, 2.1), (.14, -.1, 1.85)], .02, gd, g); return g
def s_packs():
    """One bag."""
    A = night(); [o for o in []]; box((120, 90, .2), (0, 30, -.1), mat('moor', '#4a5f6a', .95, vary=.3, bump=.6)); st = mat('cst', '#4a4466', .95); [(cyl(r, h, (x, 24, h / 2), st), cyl(r * 1.25, r * 2.4, (x, 24, h + r * 1.2), mat('csr', '#332e4f', .9), .02)) for x, r, h in ((-4, 1.1, 8), (-1.4, .9, 10.5), (1.6, 1.2, 7), (4.2, .9, 9))]; box((8, 2, 5.5), (0, 24.5, 2.7), st); [box((.35, .1, .7), (x, 22.9 if abs(x) < 9 else 0, z), mat('hwn1', '#ffcf6a', .3, emit=3)) for x, z in ((-4, 6), (-1.4, 8.4), (1.6, 5), (4.2, 7), (-.3, 3.4))]; ball((2.4, .2, 2.4), (5, 70, 27), mat('moon', '#fff4d6', .9, emit=1.5)); area((-1.5, -2.5, 2.6), (0, 2, 1), 2, 150, '#dfe6ff'); pt((1.6, .9, 1.8), 30, '#ffc890', .2); p = vlad('happy'); c = coffin(); bat = []; cam = Cam(31)
    def f(t, T): A.put(t); x = -.9 + .62 * t; dz = walk(p, t, 1.7, .5); p['root'].location = (x + .35, 2.0, dz); p['root'].rotation_euler.z = -pi / 2 - .45; arm(p, 1, -.75, .15, .1); arm(p, 0, .6 * math.sin(t * 5), .1, .4); p['head'].rotation_euler = (.05, .07 * math.sin(t * 5), -.35); blink_p(p, t, (.8, 1.9)); h = hnd(p, 1); c.rotation_euler = (0, .72 + .02 * math.sin(t * 21), 0); top = c.rotation_euler.to_matrix() @ Vector((0, -.1, 2.1)); c.location = h - top; c.location.z = max(.12, c.location.z); cam.put((lerp(-.5, .1, t / T), -2.6, 1.45), (lerp(-.55, .15, t / T), 2, 1.22), None, .01, t)
    return f
def s_noon():
    """Lunch break, in the dark."""
    A = town(True, sign=False); sf = snowfall(); p = vlad('happy'); q = local(0, 'happy'); g = empty((1.25, 3.6, 0)); cyl(.06, 2.5, (0, 0, 1.25), mat('irn', '#22262c', .5), parent=g); cyl(.34, .12, (0, 0, 2.55), mat('irn', '#22262c', .5), parent=g, rot=(pi / 2, 0, 0)); cyl(.30, .13, (0, -.004, 2.55), mat('clf', '#fff6d8', .5, emit=1.2), parent=g, rot=(pi / 2, 0, 0)); ik = mat('ink', '#1d2440', .8); [box((.014, .004, .05), (.25 * math.sin(a), -.072, 2.55 + .25 * math.cos(a)), ik, (0, a, 0), g) for a in (i * pi / 6 for i in range(12))]; box((.022, .006, .22), (0, -.075, 2.65), ik, parent=g); box((.030, .006, .15), (0.0, -.078, 2.615), ik, parent=g); text('NOON', .17, (0, -.05, 2.05), mat('wht', '#ffffff', .6, emit=.8), parent=g, depth=.003); pt((1.1, 3.0, 2.5), 20, '#ffe8b0', .1); cam = Cam(32)
    def f(t, T): A.put(t); sf(t); y = 3.9 - .95 * t; dz = walk(p, t, 1.6, .5); cam_face(p, -.25, y, dz, .05); arm(p, 0, 2.6, -.25 - .2 * math.sin(t * 9), .3); p['head'].rotation_euler = (.08, .09 * math.sin(t * 5), .1); blink_p(p, t, (.7, 1.6)); dz = walk(q, t + .3, 1.5, .4); cam_face(q, -1.25, 2.9 + .2 * t, dz, .55); arm(q, 1, 2.4, -.2 - .2 * math.sin(t * 8), .3); cam.put(lerp((.35, -2.6, 1.6), (.05, -2.5, 1.65), ease(t / T)), lerp((.15, 3, 1.75), (.12, 3, 1.55), ease(t / T)), None, .012, t)
    return f
def s_choir():
    sky('#3a2a3a', '#5a3f4a', '#3a2a30', .5); w = mat('hall', '#a86a3c', .8, bump=.5, bump_scale=3, vary=.15); box((9, .2, 5), (0, 4.4, 2.5), w); box((9, 7, .1), (0, 1, -.05), mat('kf', '#d9a866', .5)); [box((3.4, .5, .22 * (i + 1)), (0, 2.5 + .55 * i, .11 * (i + 1)), mat('ris', '#8a3040', .9, sheen=.4)) for i in range(2)]; [(box((.7, .05, 1.3), (x, 4.28, 2.6), mat('hwn1', '#ffcf6a', .3, emit=3)), box((.84, .04, 1.44), (x, 4.29, 2.6), mat('htr', '#fffaf0', .6))) for x in (-1.9, 1.9)]; area((0, -1.5, 3.4), (0, 2.5, 1.2), 2.2, 260, '#ffe2b8'); bpy.context.scene.view_settings.exposure = .5; L = [(local(0, 'wow', False), -.72, 2.35, .22), (local(1, 'wow', False), .72, 2.35, .22), (local(2, 'wow', False), -.42, 1.75, 0), (local(3, 'wow', False), .44, 1.75, 0)]; p = vlad('wow'); bk = [(box((.26, .03, .20), (0, 0, 0), mat('sb%d' % (i % 2), ('#2f5fa8', '#b83a4a')[i % 2], .6)), q) for i, q in enumerate([l[0] for l in L] + [p])]; nt = [text('\u266A' if 0 else 'la', .15, (0, 0, -9), mat('brY', '#ffd23f', .5, emit=1.2), depth=.004) for _ in range(5)]; cam = Cam(33)
    def f(t, T):
        for i, (q, x, y, z) in enumerate(L + [(p, 0, 2.95, .42)]): stand(q); cam_face(q, x, y, z, -.1 * x); [arm(q, j, 1.0, -.15, .95) for j in (0, 1)]; q['head'].rotation_euler = (.16, .13 * math.sin(t * 5.5), 0); blink_p(q, t, (.5 + .23 * i,)); bk[i][0].location = (hnd(q, 0) + hnd(q, 1)) / 2 + Vector((0, -.05, .05)); bk[i][0].rotation_euler = (.6, 0, 0)
        for i, o in enumerate(nt): a = (t * .8 + i / 5) % 1; o.location = ((-.95, -.45, .1, .55, 1.0)[i] + .06 * math.sin(a * 9), 2.2, 1.75 + .75 * a); o.scale = (max(.001, math.sin(pi * a)),) * 3
        cam.put(lerp((.3, -1.9, 1.6), (.03, -1.3, 1.65), ease(t / T)), lerp((0, 2.5, 1.45), (0, 2.5, 1.50), ease(t / T)), None, .008, t)
    return f
def s_friends():
    """First time in four hundred years."""
    A = town(True, sign=False); sf = snowfall(); cyl(2.9, .04, (0, 2.9, .005), mat('rink', '#a8d4ee', .05, coat=1)); _torus(2.95, .12, (0, 2.9, .03), SN()); L = [vlad('happy'), local(0), local(1), local(2)]; sk = mat('skt', '#c9d2da', .2, .9); [box((.012, .26, .04), (0, .05, -.475), sk, parent=k) for p in L for k in p['knees']]; cam = Cam(31)
    def f(t, T):
        A.put(t); sf(t); w0 = t * .75 + 1.9
        for i, p in enumerate(L):
            a = w0 + (0, 1.55, 3.1, 4.65)[i]; x, y = 1.02 * math.sin(a), 2.9 - 1.02 * math.cos(a); stand(p); p['root'].location = (x, y, .07); p['root'].rotation_euler.z = a; [arm(p, j, .55, 1.15, .1) for j in (0, 1)]; u = .25 * math.sin(t * 4 + i); p['legs'][0].rotation_euler.x = u; p['legs'][1].rotation_euler.x = -u; p['knees'][0].rotation_euler.x = -.25; p['knees'][1].rotation_euler.x = -.25; p['head'].rotation_euler = (.06, .07 * math.sin(t * 3 + i), 0); blink_p(p, t, (.7 + .4 * i, 2.5 + .2 * i))
        cam.put(lerp((.5, -2.3, 2.35), (.1, -1.7, 2.0), ease(t / T)), lerp((0, 3, 1.35), (0, 3, 1.15), ease(t / T)), None, .01, t)
    return f
def s_sliver():
    """Uh oh."""
    sky('#101c4a', '#3a4f92', '#c8785a', .7); bpy.context.scene.view_settings.exposure = .7; box((120, 70, .2), (0, 30, -.1), SN()); polar(); gable(-4.2, 9, '#d8503f', yaw=.3); gable(-6, 15, '#3f8fb8', yaw=.3); S, rays = bigsun((6, 120, -11), 9, False); rays.scale = (.001,) * 3; p = vlad('sad'); ll = pt((2.6, 3.4, 1.0), 0, '#ffb050', .2); area((-.5, -2.5, 2.4), (0, 2, 1.2), 2, 130, '#b8c8ff'); m = mat('smk', '#e8e4f0', 1, emit=.3); see_through(m, m.node_tree.nodes['Principled BSDF'].outputs[0], .55); P = [(ball(1, (0, 0, -9), m, seg=12), i / 7) for i in range(7)]; cam = Cam(33)
    def f(t, T):
        k = ease((t - 1.2) / 1.5); S.location.z = lerp(-11, -7.0, k); ll.data.energy = 130 * k; stand(p); p['root'].location = (-.35, 2.0, 0); tu = ease((t - .9) / .5); p['root'].rotation_euler.z = lerp(pi - .1, pi + .75, 0) + 0 * tu; sh = ease((t - 1.9) / .3); [arm(p, i, lerp(.4, 1.3, sh), lerp(.2, -.05, sh), lerp(.6, 2.0, sh)) for i in (0, 1)]; p['head'].rotation_euler = (.05 * (1 - tu) - .05 * sh, 0, .95 * tu * (1 - .55 * sh)); blink_p(p, t, (.5, 1.7, 1.95, 2.9)); n = p['head'].matrix_world @ Vector((0, .19, .13))
        for o, q in P: a = (t * .9 + q) % 1; on = t > 1.7; o.location = n + Vector((.05 * math.sin(a * 7), -.02, .5 * a)); o.scale = (max(.001, (.015 + .06 * a) * (1 - a) * 2.2 * on),) * 3
        cam.put(lerp((.3, -1.9, 1.5), (.05, -1.1, 1.55), ease(t / T)), lerp((.15, 2, 1.5), (.0, 2, 1.45), ease(t / T)), None, .008, t)
    return f
def s_risen():
    """And there it is."""
    town(False, True, sign=False); S, rays = bigsun((0, 75, -6), 6.5); l = sun((1.2, 0, pi), .3, '#ffd080', .02); sun((.8, .1, -.4), 2.6, '#ffeac0', .03); p = vlad('wow'); m = mat('smk', '#e8e4f0', 1, emit=.3); see_through(m, m.node_tree.nodes['Principled BSDF'].outputs[0], .5); P = [(ball(1, (0, 0, -9), m, seg=12), i / 9) for i in range(0)]; cam = Cam(31)
    def f(t, T):
        k = ease((t - .25) / .9); S.location.z = lerp(-8, 21, k) + .6 * math.sin(t * 6) * k; rays.rotation_euler.y = t; y = 5.2 - 1.55 * t; w_ = 2 * pi * 1.4 * t; cam_face(p, .15 * math.sin(t * 4), y, .05 * abs(math.sin(w_)), .12 * math.sin(t * 5))
        for i, q in ((0, 0), (1, pi)): p['legs'][i].rotation_euler.x = .8 * math.sin(w_ + q); p['knees'][i].rotation_euler.x = -(.2 + 1.0 * max(0, math.cos(w_ + q)))
        [arm(p, i, 2.75 + .15 * math.sin(t * 17 + i * 2), -.18, .35) for i in (0, 1)]; p['head'].rotation_euler = (.02, .08 * math.sin(t * 13), 0); blink_p(p, t, (1.1, 2.1)); h = p['head'].matrix_world @ Vector((0, 0, .33))
        for o, q in P: a = (t * 1.6 + q) % 1; o.location = h + Vector((.10 * math.sin(q * 40), .5 * a, .30 * a)); o.scale = (.02 + .03 * a * (1 - a) * 3,) * 3
        cam.put((.15, y - 4.4, 1.45), (0, y + 2, 2.15), None, .02, t * 2)
    return f
def s_eighty():
    """Round and round the shady side of a flagpole."""
    sky('#3f93e8', '#a8dcf6', '#fff0c8', .9); bpy.context.scene.view_settings.exposure = .5; box((120, 120, .2), (0, 30, -.1), mat('tun', '#a8b860', .95, vary=.3, bump=.6, bump_scale=2)); gable(-4.6, 9, '#d8503f', yaw=.3, lit=False, snow=False); gable(4.6, 10, '#3f8fb8', yaw=-.3, lit=False, snow=False); gable(0, 17, '#f0b03a', lit=False, snow=False); box((.62, .62, 2.3), (0, 2.6, 1.15), mat('htr', '#fffaf0', .6), bevel=.02); box((.82, .82, .1), (0, 2.6, 2.34), mat('redp', '#e0453a', .6), bevel=.02); [box((.64, .64, .22), (0, 2.6, z), mat('redp', '#e0453a', .6)) for z in (.5, 1.2, 1.9)]; l = sun((1, 0, 0), 5, '#ffe6b0', .01); S, rays = bigsun((0, 0, 0), .42); p = vlad('wow', True, .98); cam = Cam(31)
    def f(t, T):
        a = .9 + t * 3.3; d = Vector((math.sin(a), -math.cos(a), 0)); S.location = Vector((0, 2.6, 3.15)) - d * 1.35; rays.rotation_euler.y = t * 2; v = Vector((d.x * .75, d.y * .75, -.60)); l.rotation_euler = v.to_track_quat('-Z', 'Y').to_euler(); q = Vector((0, 2.6, 0)) + d * .72; w_ = t * 22; p['root'].location = (q.x, q.y, .03 * abs(math.sin(w_))); p['root'].rotation_euler.z = pi + .5 * math.cos(a)
        for i, z in ((0, 0), (1, pi)): p['legs'][i].rotation_euler.x = .6 * math.sin(w_ + z); p['knees'][i].rotation_euler.x = -(.2 + .7 * max(0, math.cos(w_ + z)))
        [arm(p, i, 1.2, -.1, 1.9) for i in (0, 1)]; p['head'].rotation_euler.z = -.5 * math.sin(a) * 0; blink_p(p, t, (1,)); cam.put(lerp((.3, -3.4, 3.4), (.1, -3.0, 3.2), ease(t / T)), (0, 2.6, 1.45), None, .01, t)
    return f
def s_page2():
    F = castle(); b = brochure(1, .62); c, q = brochure(2, .62); b.location = (-.31, .9, 1.45); pv = empty((-.31, .893, 1.45)); b.parent = pv; b.location = (.31, 0, 0); c.location = (0, .905, 1.45); cam = Cam(36)
    def f(t, T): pv.rotation_euler.z = -2.6 * ease((t - .15) / .5); q.rotation_euler.y = t * 1.2; cam.put(lerp((.05, -.45, 1.5), (0, -.22, 1.46), ease(t / T)), (0, .9, 1.45), None, .004, t)
    return f
def outside(P, t, xs, y=4.05):
    for i, (p, x) in enumerate(zip(P, xs)): stand(p); cam_face(p, x, y + .35 * (i == 1), .0, 0); p['head'].rotation_euler = (.0, .07 * math.sin(t * 3 + i), 0); blink_p(p, t, (.8 + i * .4, 2.0))
def s_knock():
    D = home(); g, L = freezer(.55, 1.15, .22); ey = [(ball((.05, .03, .065), (.55 + s * .075, .80, .885), mat('eyew', '#ffffff', .15, coat=1)), ball((.030, .02, .045), (.55 + s * .075, .775, .885), mat('pupil', '#1c0f0a', .08, coat=1))) for s in (1, -1)]; P = [local(0), local(1), local(2)]; cam = Cam(31)
    def f(t, T):
        k = ease((t - .5) / .35); D.rotation_euler.z = 1.75 * k; outside(P, t, (-.58, -.15, -.72)); P[2]['root'].location = (-1.2, 4.6, 0); arm(P[0], 0, 1.5, .0, .9 + .5 * max(0, math.sin(t * 20)) * (t < .6)); arm(P[1], 1, 2.5, -.2 - .2 * math.sin(t * 8), .3); L.rotation_euler.x = -(.20 + .03 * math.sin(t * 9) + .05 * (t > .05) * math.exp(-t * 6)); lk = lerp(0, -.018, ease((t - .1) / .15))
        for s, (a, b) in zip((1, -1), ey): a.location.z = b.location.z = .905; b.location.x = .55 + s * .075 + lk
        cam.put(lerp((.5, -2.2, 1.55), (.2, -1.6, 1.45), ease(t / T)), lerp((.1, 2.4, 1.2), (0, 2.4, 1.15), ease(t / T)), None, .01 + .02 * (t < .5), t * 3)
    return f
def soup(): g = empty(); lathe([(0, 0), (.05, 0), (.10, .07), (.105, .085), (.095, .085), (.045, .012)], mat('bwl', '#e0453a', .3, coat=.5), parent=g); cyl(.093, .01, (0, 0, .072), mat('sop', '#f0a03a', .2, coat=1), parent=g); [ball(.014, (.045 * math.cos(a), .045 * math.sin(a), .080), mat('veg%d' % (i % 2), ('#5fae4a', '#ff7a2a')[i % 2], .5), g, seg=10) for i, a in enumerate((0, 1.3, 2.6, 3.9, 5.1))]; return g
def steam(at, n=5): m = mat('smk', '#ffffff', 1, emit=.5); see_through(m, m.node_tree.nodes['Principled BSDF'].outputs[0], .62); P = [(ball(1, (0, 0, -9), m, seg=12), i / n) for i in range(n)]; return lambda t, c: [(setattr(o, 'location', Vector(c) + Vector((.03 * math.sin(a * 8 + q * 9), 0, .09 + .28 * a))), setattr(o, 'scale', (max(.001, .028 * math.sin(pi * a)),) * 3)) for o, q in P for a in [(t * .8 + q) % 1]]
def s_soup():
    """Nobody asked questions."""
    D = home(); D.rotation_euler.z = 1.75; g, L = freezer(.28, 1.25, 1.45); p = vlad('happy'); frost(p); a, b = local(1), local(0); s = soup(); st = steam(0); cu = empty(); rc = mat('crt', '#5a2a8a', .9, sheen=.5); cyl(.15, .95, (0, 0, 0), rc, parent=cu, rot=(0, pi / 2, 0)); [cyl(.155, .05, (x, 0, 0), mat('goldx', '#f0b429', .22, .95), parent=cu, rot=(0, pi / 2, 0)) for x in (-.25, .25)]; [cyl(r, .96, (0, 0, 0), m, parent=cu, rot=(0, pi / 2, 0)) for r, m in ((.10, mat('crt2', '#7a45b0', .9)),)]; cam = Cam(32)
    def f(t, T):
        infz(p, .28, 1.28, -.60); stand(p); k = ease((t - .25) / .45); got = ease((t - .7) / .25); [arm(p, i, .98, -.12 + .05 * got, 1.0) for i in (0, 1)]; p['head'].rotation_euler = (lerp(0, -.12, got), .05 * math.sin(t * 3), lerp(-.55, 0, ease((t - 1.1) / .3))); blink_p(p, t, (.5, 1.5)); stand(a); a['root'].location = (-.82, 1.55, 0); a['root'].rotation_euler.z = pi + .85; arm(a, 0, lerp(1.0, 1.35, k), .0, lerp(1.0, .35, k)); arm(a, 1, .9, 0, .9); a['head'].rotation_euler.z = .2; blink_p(a, t, (.9, 1.9)); c0 = hnd(a, 0) + Vector((.02, -.02, .04)); c1 = (hnd(p, 0) + hnd(p, 1)) / 2 + Vector((0, -.08, -.02)); s.location = c0.lerp(c1, got); st(t, s.location); stand(b); cam_face(b, 1.15, 2.2, 0, -.3); w = ease((t - 1.1) / .35); [arm(b, i, lerp(1.0, 1.35, w), .1, .7) for i in (0, 1)]; cu.location = (hnd(b, 0) + hnd(b, 1)) / 2 + Vector((0, -.10, .06)); cu.rotation_euler.z = -.3; b['head'].rotation_euler.z = -.2; blink_p(b, t, (1.3,)); cam.put(lerp((.35, -2.0, 1.7), (.12, -1.45, 1.6), ease(t / T)), (.1, 1.5, 1.12), None, .01, t)
    return f
def s_see():
    """Dark at last."""
    D = home(True); D.rotation_euler.z = 1.2; g, L = freezer(.28, 1.25, 1.45); p = vlad('happy'); rc = mat('crt', '#5a2a8a', .9, sheen=.5); [tube([(.75 + i * .10, 3.33 + .03 * (i % 2), 2.5), (.75 + i * .10, 3.33, 1.6), (.75 + i * .10, 3.33 + .03 * (i % 2), .7)], .066, rc) for i in range(11)]; s = soup(); st = steam(0); q = local(1); pt((.9, .6, 1.9), 24, '#ffb870', .12); pt((-.35, 4.6, 1.9), 30, '#ffe0a0', .2); cam = Cam(33)
    def f(t, T): infz(p, .28, 1.28, -.60); stand(p); arm(p, 0, .98, .0, 1.0); k = ease((t - .2) / .3); arm(p, 1, lerp(1.2, 2.6, k), -.15 - .2 * math.sin(t * 9) * k, lerp(1.1, .3, k)); s.location = hnd(p, 0) + Vector((.03, -.05, .03)); st(t, s.location); p['head'].rotation_euler = (.03, .09 * math.sin(t * 3), -.15); blink_p(p, t, (.5, .65, 1.3)); stand(q); cam_face(q, -.42, 3.95, 0, .1); arm(q, 1, 2.6, -.2 - .2 * math.sin(t * 8), .3); cam.put(lerp((.3, -1.8, 1.6), (.12, -1.3, 1.52), ease(t / T)), (.08, 1.6, 1.18), None, .008, t)
    return f
def s_cta():
    A = town(True, sign=True); sf = snowfall(); p = vlad('happy'); L = [local(0), local(1), local(2)]; cam = Cam(32)
    def f(t, T):
        A.put(t); sf(t); stand(p); cam_face(p, .05, 2.5, .02 * abs(math.sin(t * 5))); arm(p, 0, 2.65, -.22 - .22 * math.sin(t * 8), .3); arm(p, 1, .4, .35, .3); p['head'].rotation_euler = (.05, .06 * math.sin(t * 2.2), 0); blink_p(p, t, (.9, 2.4, 3.5))
        for i, (q, x, y) in enumerate(zip(L, (-.72, .78, 1.3), (2.2, 2.25, 3.3))): stand(q); cam_face(q, x, y, .03 * abs(math.sin(t * 6 + i)), -.15 * x); arm(q, int(x < 0), 2.6, -.2 - .25 * math.sin(t * 9 + i), .3); q['head'].rotation_euler = (.04, .07 * math.sin(t * 2.6 + i), 0); blink_p(q, t, (1.1 + .4 * i, 3.0 + .2 * i))
        cam.put(lerp((.35, -2.4, 1.65), (.05, -1.8, 1.6), ease(t / T)), lerp((0, 3, 1.5), (0, 3, 1.45), ease(t / T)), None, .01, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
