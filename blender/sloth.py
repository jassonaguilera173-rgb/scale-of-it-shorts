"""Episode: The Slowest Bank Robbery in History.  Usage: python sloth.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. Gary the sloth faces -Y. Lying down his torso points to -Y; sitting up it points to +Z."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from kit import _mix, _ss
from people import *
from people import _torus
from octopus import world, pt, see_through, pane, blinkk, tiles, ocean, flow, weed, rocks, fish, school
from pizza import text
from mathutils import Euler, Quaternion
FPS = 24
SHOTS = {'hook': 2.35, 'face': 1.85, 'days': 2.95, 'door': 1.75, 'meet': 1.25, 'plan': 1.8, 'radar': 2.55, 'chairs': 3.3, 'smart': 1.9, 'green': 4.55, 'climb': 2.8, 'gone': 1.0, 'search': 1.85, 'peek': 1.1, 'river': 1.65, 'swim': 3.45, 'breath': 2.8, 'divers': 2.05, 'free': 1.4, 'bag': 1.25, 'leaves': .95, 'salad': 1.8, 'cta': 3.9}
FAST = {'river', 'swim'}
RR = lambda s: random.Random(s)
BROWN, CRM, DK, GRN = (.30, .22, .145), (.80, .66, .47), (.085, .05, .03), (.16, .42, .07)
def blade(L, w, m, droop=.9, seg=7, parent=None):
    """A long arching leaf growing from its base along +Z, bending to +X."""
    v = []; x = z = 0
    for k in range(seg + 1):
        q = k / seg; a = .25 + droop * 1.5 * q ** 1.4; h = w * math.sin(pi * min(1, .12 + .88 * q)) ** .7 * (q < 1) + .001
        v += [(x + .25 * h, -h, z), (x, 0, z), (x + .25 * h, h, z)]; x += L / seg * math.sin(a); z += L / seg * math.cos(a)
    me = bpy.data.meshes.new('blade'); me.from_pydata(v, [], [(3 * k + j, 3 * k + j + 1, 3 * k + j + 4, 3 * k + j + 3) for k in range(seg) for j in (0, 1)]); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)); me.materials.append(m); o = bpy.data.objects.new('blade', me); bpy.context.collection.objects.link(o); o.parent = parent; return o
class Gary:
    def __init__(s, sc=1.25, hat=True, bag=True, dens=1.0):
        r = s.root = empty(name='gary'); r.scale = (sc,) * 3; b = s.b = empty(parent=r); s.mats = []
        def furry(o, n, L, c, l, k=24, seed=1): fur(o, int(n * dens), L, c, l, k, seed, .0032); s.mats += [o.data.materials[0], o.data.materials[1]]; return o
        nz = lambda c, f=5: .8 + .45 * noise.noise(Vector((c.x * f, c.y * f, c.z * f)))
        t = blob([((0, .01, .12), (.185, .165, .17)), ((0, .02, .30), (.18, .16, .21)), ((0, .01, .48), (.15, .13, .15)), ((0, -.01, .60), (.10, .10, .10))], .014, 8, 'torso')
        furry(t, 5200, .085, lambda c: tuple(x * nz(c) for x in _mix(BROWN, CRM, .55 * _ss(-.02, -.13, c.y))), lambda c: .55 + .45 * _ss(-.10, .05, c.y)); t.parent = b
        h = s.head = empty((0, -.01, .70), b); h.rotation_mode = 'QUATERNION'; EX, EZ = .088, .045
        hm = blob([((0, 0, .02), (.205, .19, .185)), ((0, -.11, -.035), (.125, .10, .085)), ((.09, -.07, -.03), (.10, .10, .09)), ((-.09, -.07, -.03), (.10, .10, .09))], .010, 6, 'ghead')
        def col(c):
            f = _ss(-.01, -.09, c.y) * _ss(.17, .12, abs(c.x)) * _ss(.175, .12, c.z); k = _mix(tuple(x * nz(c) for x in BROWN), CRM, f)
            d = min(math.hypot(abs(c.x) - EX - .055 * u, (c.z - EZ + .055 * u) * 1.15) for u in (0, .5, 1, 1.5)); return _mix(k, DK, _ss(.058, .040, d) * _ss(.02, -.05, c.y))
        def ln(c):
            d = math.dist((abs(c.x), c.y, c.z), (EX, -.150, EZ)); n = math.dist(c, (0, -.215, -.005))
            if d < .050 or n < .034 or (hat and c.z > .125 + .25 * max(0, c.y + .1)): return 0
            return .22 + .78 * _ss(-.05, .06, c.y)
        furry(hm, 4600, .065, col, ln, 26, 2).parent = h; bk = mat('gnose', '#17100d', .25, coat=.8); ball((.036, .026, .026), (0, -.212, -.005), bk, h); s.lids = []
        for q in (1, -1): e, l = kit.eye(h, (q * EX, -.142, EZ), .047, '#6a4022', '#2a150a'); e.rotation_euler = (0, 0, q * .22); l.data.materials.clear(); l.data.materials.append(mat('glid', '#5a3a24', .7)); s.lids.append(l)
        s.smile = tube([(-.082, -.170, -.045), (-.050, -.203, -.066), (0, -.216, -.072), (.050, -.203, -.066), (.082, -.170, -.045)], .0055, bk, h, [.6, 1, 1, 1, .6]); s.hat = None
        if hat: k = mat('knit', '#23262e', .9, bump=.9, bump_scale=45, sheen=.5); s.hat = empty((0, .025, .115), h); s.hat.rotation_euler.x = -.16; ball((.208, .200, .155), (0, 0, .0), k, s.hat); _torus(.196, .030, (0, 0, .0), k, s.hat); ball(.045, (0, 0, .165), mat('pom', '#d8433b', .9, bump=1, bump_scale=60), s.hat)
        s.J = []; cl = mat('claw', '#e9dcc0', .3, coat=.4)
        for (x, z, L1, L2, rr) in ((.155, .52, .30, .29, .060), (-.155, .52, .30, .29, .060), (.115, .07, .19, .19, .068), (-.115, .07, .19, .19, .068)):
            a = empty((x, 0, z), b); e = empty((0, 0, -L1), a); lc = lambda c: tuple(v * nz(c, 9) for v in BROWN); o = blob([((0, 0, -L1 * u), (rr * 1.05, rr * 1.05, rr * 1.2)) for u in (0, .33, .66, 1)], .012, 5, 'up'); furry(o, 900, .07, lc, lambda c: 1, 22, 3).parent = a
            o = blob([((0, 0, -L2 * u), (rr * .92, rr * .92, rr * 1.15)) for u in (0, .33, .66, 1)], .012, 5, 'lo'); furry(o, 900, .065, lc, lambda c: .5 + .5 * _ss(-L2, -L2 * .6, c.z), 22, 4).parent = e
            for j in (-1, 0, 1): tube([(j * .030, -.02, -L2 - .035), (j * .034, -.045, -L2 - .085), (j * .034, -.035, -L2 - .135), (j * .032, .0, -L2 - .165)], .0125, cl, e, [1, .95, .7, .15])
            s.J.append((a, e))
        s.bag = None
        if bag:
            g = s.bag = empty((0, .27, .22), b); m = mat('sack', '#d9b26a', .9, bump=.6, bump_scale=35, vary=.15); ball((.20, .17, .20), (0, 0, 0), m, g); lathe([(.085, 0), (.045, .05), (.05, .065), (.10, .13), (.085, .13), (.03, .06)], m, parent=g, loc=(0, .13, .05)).rotation_euler = (-pi / 2 + .5, 0, 0); _torus(.050, .012, (0, .178, .075), mat('rope', '#8a5a2a', .8), g, (-pi / 2 + .5, 0, 0)); text('$', .20, (0, .02, .197), mat('bagt', '#3a2a1c', .8), (0, 0, 0), g, .003)
        s.g = []
        for m in s.mats:
            nt = m.node_tree; p = nt.nodes['Principled BSDF']; L = p.inputs['Base Color'].links[0]; src = L.from_socket; mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(src, mx.inputs[6]); mx.inputs[7].default_value = GRN + (1,); nt.links.new(mx.outputs[2], p.inputs['Base Color']); mx.inputs[0].default_value = 0; s.g.append(mx)
        s.sleepy()
    def tint(s, k): [setattr(m.inputs[0], 'default_value', k) for m in s.g]
    def sleepy(s, k=.28): """0 wide open, 1 shut."""; [setattr(l.rotation_euler, 'x', lerp(.35, 1.70, k)) for l in s.lids]
    def j(s, i, x, out=0, bend=0, tw=0): a, e = s.J[i]; q = 1 if i % 2 == 0 else -1; a.rotation_euler = (x, q * out, q * tw); e.rotation_euler = (bend, 0, 0)
    def look(s, yaw=0, pitch=0, roll=0): R = s.root.rotation_euler.to_quaternion() @ s.b.rotation_euler.to_quaternion(); s.head.rotation_quaternion = R.inverted() @ Euler((pitch, roll, yaw), 'XYZ').to_quaternion()
    def crawl(s, t, f=.35, x=0, y=0, yaw=0, lift=0):
        """Belly down, one long arm after the other."""
        w = 2 * pi * f * t; s.root.location = (x, y, 0); s.root.rotation_euler = (0, 0, yaw); s.b.location = (0, 0, .20 + lift); s.b.rotation_euler = (1.38, 0, .06 * math.sin(w))
        for i, q in ((0, 0), (1, pi)): u = math.sin(w + q); s.j(i, -2.45 - .42 * u, .30, .55 - .35 * u); s.j(i + 2, .30 + .25 * u, -.75, -.5)
        s.look(yaw)
    def up(s, t=0, x=0, y=0, z=0, yaw=0):
        """Sitting up."""
        s.root.location = (x, y, z); s.root.rotation_euler = (0, 0, yaw); s.b.location = (0, 0, .12); s.b.rotation_euler = (.05, .03 * math.sin(t * 1.3), 0); [s.j(i, -.35, -.25, -.5) for i in (0, 1)]; [s.j(i, -1.35, -.45, .25) for i in (2, 3)]; s.look(yaw)
    def claw(s, i): bpy.context.view_layer.update(); return s.J[i][1].matrix_world @ Vector((0, -.02, -.40))
def cop(i=0, face='happy'):
    p = person(**[dict(skin='#eab894', hair='#8a5a2a', stache='#8a5a2a'), dict(skin='#7a4a2c', hair='#1a1210'), dict(skin='#e0a882', hair='#1a1210')][i % 3], shirt='#3f6fb8', pants='#22304e', shoes='#1d1d22', style='short', cap='#22304e', face=face, collar='#3f6fb8'); lids(p); g = mat('gold', '#ffc62e', .2, .9); ball((.030, .014, .034), (.085, .118, .42), g, p['body'], seg=16); ball((.030, .016, .030), (0, .178, .300), g, p['head'], (-.3, 0, 0), seg=16); tube([(0, .118, .52), (0, .130, .44), (0, .122, .30)], .016, mat('tie', '#18223a', .7), p['body'], [.8, 1, 1.3]); return p
def banker(face='wow'): p = person(skin='#f0c6a4', hair='#c9c3b6', shirt='#4a4e5a', pants='#3a3e48', shoes='#1d1d22', style='bald', stache='#c9c3b6', glasses=True, collar='#ffffff', face=face); lids(p); ball((.05, .02, .026), (0, .125, .50), mat('bow', '#b5342a', .5), p['body']); return p
def hnd(p, i): bpy.context.view_layer.update(); return p['elbows'][i].matrix_world @ Vector((0, .03, -.29))
# ---------- places ----------
def lobby(y=6.5, vault=True):
    sky('#fff0d8', '#ffe8c8', '#f4dcb8', .55); box((16, 20, .1), (0, 3, -.05), tiles('mar', '#efe3cc', '#d9c6a4', .8, .10, '#b59a70')); W = mat('wl', '#e8d2a6', .8); box((16, .2, 7), (0, y, 3.5), W); wd = mat('cwd', '#8a4f2a', .35, coat=.5, bump=.15); gd = mat('gold', '#ffc62e', .2, .9); wh = mat('col', '#fff8ea', .5); box((9, .7, 1.05), (-1, y - 1.5, .52), wd, bevel=.03); box((9.1, .85, .07), (-1, y - 1.5, 1.08), mat('mtop', '#fdf6e6', .15, coat=.6), bevel=.02); [cyl(.02, 1.0, (-5.2 + i * .30, y - 1.55, 1.6), gd) for i in range(29)]; box((9, .1, .08), (-1, y - 1.55, 2.12), gd); [cyl(.26, 5.4, (x, y - .6, 2.7), wh) for x in (-4.1, -1.35, 1.35, 4.1)]; [box((.75, .75, .3), (x, y - .6, z), wh, bevel=.03) for x in (-4.1, -1.35, 1.35, 4.1) for z in (.15, 5.1)]; text('BANK', .80, (0, y - .16, 3.55), gd, depth=.03)
    area((0, -3, 6), (0, 2, 0), 5, 420, '#fff0d8'); area((-5, 2, 5), (0, 2, 0), 3, 180, '#ffe2b0'); area((3, -4, 2.0), (0, 1, .5), 2, 60, '#ffffff'); bpy.context.scene.view_settings.exposure = .45
    if vault: g = empty((2.75, y - .25, 1.7)); st = mat('steel', '#aab4bd', .25, .9); cyl(1.15, .1, (0, .1, 0), mat('vin', '#2a2018', .8), parent=g, rot=(pi / 2, 0, 0)); _torus(1.2, .12, (0, 0, 0), st, g, (pi / 2, 0, 0))
class Alarm:
    def __init__(s, spots): r = mat('beac', '#ff3020', .2, emit=5); s.L = []; [(ball((.13, .13, .16), p, r, seg=20), s.L.append(pt((p[0], p[1] - .5, p[2]), 0, '#ff2a1a', .2))) for p in spots]
    def put(s, t, e=150): [setattr(l.data, 'energy', e * (.5 + .5 * math.sin(t * 11 + i * pi)) ** 2) for i, l in enumerate(s.L)]
def street():
    sky('#3a8ae0', '#a6d2f4', '#eaf4fa', .95); sun((.72, .15, -.55), 5.0, '#fff0d4', .015); bpy.context.scene.view_settings.exposure = .85; box((60, 9, .2), (0, 3, -.1), tiles('pav', '#d9d2c4', '#cfc6b4', .9, .8, '#a79c88')); box((60, 20, .2), (0, -11.5, -.22), mat('road', '#565b66', .95, bump=.4)); box((60, .2, .24), (0, -1.55, -.10), mat('kerb', '#bdb5a6', .9)); st = mat('stone', '#e9ddc4', .8, bump=.3, bump_scale=3, vary=.15); box((9, 1, 7), (0, 7.6, 3.5), st); gd = mat('gold', '#ffc62e', .2, .9); [cyl(.28, 4.2, (x, 6.7, 2.4), mat('col', '#fff8ea', .5)) for x in (-3.6, -1.35, 1.35, 3.6)]; box((9.4, 1.6, .8), (0, 6.9, 4.9), st, bevel=.04); text('BANK', .62, (0, 6.05, 4.9), mat('bkt', '#7a5320', .4), depth=.02); box((1.9, .1, 2.9), (0, 7.06, 1.5), mat('dw', '#6a3d22', .4, coat=.4)); [box((.75, .06, 2.2), (s * .44, 7.0, 1.6), mat('dgl', '#a6d8ea', .08, coat=1)) for s in (1, -1)]
    for i, (x, w, h, c) in enumerate(((-8.5, 7, 6, '#c97a5a'), (8.6, 7.2, 7, '#7fa6a8'), (-16, 7, 8, '#d9b06a'), (16, 7, 6, '#b58aa8'))): box((w, 1, h), (x, 8, h / 2), mat('bl%d' % i, c, .85, bump=.3)); [box((.9, .1, 1.2), (x - 2 + k * 2, 7.45, 1.8 + z * 2.2), mat('wn', '#dff2fa', .1, coat=1)) for k in range(3) for z in range(2)]
LG = lambda: [mat('lf%d' % i, c, .55, sss=.15, coat=.2) for i, c in enumerate(('#3f9a3a', '#55b548', '#2f7f34'))]
class Pot:
    """Big potted plant. front: leaves that swing across to hide somebody."""
    def __init__(s, loc, r=.46, h=.62, n=34, front=True, seed=4):
        g = s.g = empty(loc); lathe([(0, 0), (r * .72, 0), (r, h), (r * 1.08, h), (r * 1.08, h + .09), (r * .95, h + .09), (r * .93, h - .05), (0, h - .05)], mat('terra', '#c8643a', .7, bump=.25, vary=.15), parent=g); cyl(r * .9, .02, (0, 0, h - .03), mat('soil', '#4a3020', .95, bump=.9), parent=g); R = RR(seed); M = LG(); s.f = []
        for i in range(n): a = R.uniform(.05, .95) * pi if i % 4 else R.uniform(0, 2 * pi); o = blade(R.uniform(.9, 1.6), R.uniform(.055, .085), M[i % 3], R.uniform(.5, 1.0), parent=g); o.location = (.26 * math.cos(a), .10 + .2 * math.sin(a), h - .05); o.rotation_euler = (0, 0, a)
        if front:
            for i in range(30): a = -pi / 2 + (i - 14.5) / 14.5 * 1.35; o = blade(R.uniform(1.15, 1.6), R.uniform(.09, .13), M[i % 3], R.uniform(.16, .34), parent=g); o.location = (.30 * math.cos(a), -.10 + .24 * math.sin(a), h - .05); o.rotation_euler = (0, 0, a); s.f.append((o, a, R.uniform(-.2, .2)))
    def close(s, k, t=0, part=0):
        """k 0: front leaves lie open, 1: they stand up in front. part: parts them to peek."""
        for o, a, q in s.f: c = math.cos(a); o.rotation_euler = (0, lerp(1.35, -.28 + q * .7, k) + .03 * math.sin(t * 3 + a * 3) + part * .45, a + q + part * (1 if c > 0 else -1) * .5); o.scale = (1, 1, 1)
def chair(loc, yaw=0): g = empty(loc); g.rotation_euler.z = yaw; m, f = mat('frm', '#c9d2da', .3, .9), mat('fab', '#d8433b', .8); box((.50, .46, .04), (0, 0, .46), f, parent=g, bevel=.015); box((.50, .04, .38), (0, -.24, .86), f, (.12, 0, 0), g, .015); [tube([(x, -.28 * s, .0), (x, .22 * s, .47 if s > 0 else .47)], .016, m, g) for x in (-.26, .26) for s in (1, -1)]; [tube([(x, -.22, .46), (x, -.27, 1.05)], .016, m, g) for x in (-.26, .26)]; return g
def donut(): g = empty(); _torus(.042, .022, (0, 0, 0), mat('dough', '#d99a50', .7), g); _torus(.042, .020, (0, 0, .007), mat('ice', '#ff8fb8', .3, coat=.6), g); return g
# ---------- shots ----------
def s_hook():
    lobby(); A = Alarm([(-1.35, 5.5, 3.0), (1.35, 5.5, 3.0)]); G = Gary(1.45); C = [cop(0), cop(1), banker()]; M = [mug(), mug(None, '#d8433b')]; cam = Cam(30)
    def f(t, T):
        A.put(t, 320); G.crawl(t, .55, 0, 1.15 - .05 * t); G.sleepy(.22); G.look(0, -.05, .05 * math.sin(t * 2))
        for i, p in enumerate(C[:2]): w = walk(p, t, 1.5, .3); p['root'].location = ((-.85, .88)[i], 3.3 - .45 * t, w); p['root'].rotation_euler.z = pi + (.15, -.15)[i]; arm(p, i, .75, .0, 1.5); blink_p(p, t, (.7 + i * .4, 2.0)); p['head'].rotation_euler.z = (.25, -.25)[i]; M[i].location = hnd(p, i) + Vector((0, -.06, .05))
        p = C[2]; stand(p); p['root'].location = (.02, 4.3, .04 * abs(math.sin(t * 9))); p['root'].rotation_euler.z = pi; [arm(p, i, 2.8, -.35 - .25 * math.sin(t * 13 + i), .3) for i in (0, 1)]; cam.put(lerp((.30, -1.75, .42), (.12, -1.45, .40), ease(t / T)), lerp((0, 1.2, .92), (0, 1.2, .86), ease(t / T)), None, .012, t)
    return f
def s_face():
    lobby(); A = Alarm([(-1.0, 5.5, 2.3), (1.0, 5.5, 2.3)]); G = Gary(1.45); cam = Cam(38, 5)
    def f(t, T): A.put(t, 320); G.crawl(t, .3, 0, .9); k = ease((t - .5) / .35) * (1 - ease((t - 1.15) / .4)); G.sleepy(lerp(.25, 1, k)); G.look(.10 * math.sin(t * 1.6), -.02, .09 * math.sin(t * 1.3)); cam.put(lerp((.28, -1.75, .62), (.10, -1.45, .60), ease(t / T)), lerp((0, -.1, .62), (0, -.1, .58), t / T), (0, -.3, .55), .008, t)
    return f
def s_days():
    """Monday, Tuesday, Wednesday, Thursday. Same tile."""
    lobby(); G = Gary(1.45); B = empty((0, 3.6, 2.50)); box((1.75, .08, .95), (0, 0, 0), mat('cal', '#fffdf4', .7), parent=B, bevel=.03); box((1.75, .10, .26), (0, -.01, .40), mat('calr', '#d8342a', .5), parent=B, bevel=.02); D = [text(s, .46, (0, -.06, -.10), mat('ink', '#22262e', .6), parent=B) for s in ('MON', 'TUE', 'WED', 'THU')]; [cyl(.012, 4, (x, 0, 2.4), mat('wire', '#8a8f98', .4, .8), parent=B) for x in (-.7, .7)]; p = person(shirt='#3fa08a', pants='#3a5a66', skin='#c98a62', hair='#1a1210', style='bun'); lids(p); mp = empty(); cyl(.016, 1.35, (0, 0, .68), mat('stick', '#d9a25a', .6), parent=mp); ball((.20, .10, .06), (0, 0, .05), mat('mop', '#fff6e6', .95, bump=1, bump_scale=30), mp); L = area((0, -2, 4), (0, 2, 0), 3, 0, '#4a6aff'); cam = Cam(31); W = [1.55, 1.85, 2.15]; import itertools
    lights = [o for o in bpy.data.objects if o.type == 'LIGHT']; E = [o.data.energy for o in lights]; w = bpy.context.scene.world.node_tree.nodes; bg = [n for n in w if n.type == 'BACKGROUND'][0]; b0 = bg.inputs[1].default_value
    def f(t, T):
        d = sum(t > x for x in W); [setattr(o, 'hide_render', i != d) for i, o in enumerate(D)]; n = max([0] + [1 - abs(t - x) / .11 for x in W]); [setattr(o.data, 'energy', e * (1 - .8 * n)) for o, e in zip(lights, E)]; bg.inputs[1].default_value = b0 * (1 - .75 * n); G.crawl(t, .3 + .0 * t, .0, .95 - .10 * ease((t - 1.5) / .8)); G.sleepy(.25 + .7 * blinkk(t, .7, 2.5)); G.look(.35 * ease((t - .2) / .3) * (1 - ease((t - 1.0) / .3)), .0); x = 2.6 - 2.3 * t; w_ = walk(p, t, 2.0, .45, False); p['root'].location = (x, 2.5, w_); p['root'].rotation_euler.z = pi / 2; [arm(p, i, .95 - .25 * i, -.1, .55) for i in (0, 1)]; mp.location = (x - .50 - .10 * math.sin(t * 9), 2.45, 0); mp.rotation_euler.y = -.28; B.rotation_euler.y = .05 * math.sin(t * 3); cam.put((.25 - .1 * t / T, -2.35, .95), (0, 1.9, 1.15), None, .01, t)
    return f
def s_door():
    """Seen from outside the glass."""
    lobby(8.5); G = Gary(1.45); gd = mat('gold', '#ffc62e', .2, .9); fr = mat('dfr', '#6a3d22', .4, coat=.4); gl = pane(.975, (.97, 1, 1, 1)); [box((.14, .12, 3.4), (x, 0, 1.7), fr, bevel=.02) for x in (-1.1, 0, 1.1)]; [box((2.3, .15, .16), (0, 0, z), fr, bevel=.02) for z in (.08, 2.75)]; box((2.1, .02, 2.6), (0, 0, 1.4), gl).visible_shadow = False; [cyl(.022, .7, (x, -.10, 1.15), gd) for x in (-.14, .14)]; [text('EXIT', .22, (s * .55, -.03, 2.35), gd) for s in (1, -1)]; area((0, -3.5, 2.2), (0, 1, .4), 2.5, 120, '#eaf4ff'); cam = Cam(33)
    def f(t, T): u = ease(t / T); G.crawl(.0, .3, .55, 1.45); G.j(1, -2.62, .05, .25 - .22 * u); G.j(0, -2.2, .30, .75); G.b.rotation_euler.z = .0; G.sleepy(.12 + .6 * blinkk(t, .8)); G.look(-.12, .06 * math.sin(t * 2), -.08); cam.put(lerp((.75, -2.5, 1.0), (.66, -1.9, .78), u), lerp((.5, .5, .85), (.48, .5, .60), u), None, .008, t)
    return f
def s_meet():
    """Cut-out spotlight: hello, Gary."""
    lobby(); G = Gary(1.45, bag=True); cam = Cam(36, 8); pt((0, -1.2, 2.6), 60, '#fff2d0', .4)
    def f(t, T): G.up(t, 0, 1.2); G.sleepy(.18 + .8 * blinkk(t, .85)); G.look(0, .04, .10 * math.sin(t * 2.2)); u = ease((t - .1) / .9); G.j(0, lerp(-.5, -2.7, u), .25, -.3 + .15 * math.sin(t * 2)); cam.put(lerp((.1, -2.6, 1.15), (0, -1.9, 1.1), ease(t / T)), (0, 1.1, .95), (0, .95, 1.1), .008, t)
    return f
def s_plan():
    """Step 1: rob bank. Step 2: nap."""
    lobby(); G = Gary(1.45); B = empty(); box((1.05, .02, .82), (0, 0, 0), mat('blu', '#2f62b8', .8), parent=B, bevel=.008); w = mat('chalk', '#f4faff', .8, emit=.35); [text(s, z, (-.45, -.016, y), w, parent=B, depth=.001, align='LEFT') for s, z, y in (('THE PLAN', .135, .28), ('1. ROB BANK', .105, .08), ('2. NAP', .105, -.09), ('3. ESCAPE', .105, -.26))]; cam = Cam(36)
    def f(t, T):
        G.up(t, 0, 1.3); G.sleepy(.20 + .75 * blinkk(t, .9)); u = ease(t / .7); [G.j(i, lerp(-.8, -1.75, u), .05, -.05) for i in (0, 1)]; G.look(0, -.02, .14); a, b = G.claw(0), G.claw(1); B.location = (a + b) / 2 + Vector((0, -.06, -.40)); B.rotation_euler = (-.08, .03 * math.sin(t * 2), 0); cam.put(lerp((.2, -2.2, 1.12), (.05, -1.85, 1.12), ease(t / T)), (.02, 1, .84), None, .008, t)
    return f
def s_radar():
    street(); G = Gary(1.45); p = cop(0); g = empty(); k = mat('rg', '#2b2f38', .4); cyl(.065, .20, (0, .06, 0), k, parent=g, rot=(pi / 2, 0, 0)); cyl(.075, .03, (0, .17, 0), mat('rgl', '#ffcf3a', .3, emit=.6), parent=g, rot=(pi / 2, 0, 0)); box((.045, .06, .16), (0, -.02, -.12), k, (.15, 0, 0), g, .01); B = empty((-.05, 4.6, 2.62)); box((1.9, .1, .78), (0, 0, 0), mat('sgn', '#20242c', .5), parent=B, bevel=.04); text('0.09 MPH', .30, (0, -.07, -.10), mat('led', '#ffb020', .5, emit=2.2), parent=B); text('YOUR SPEED', .14, (0, -.07, .22), mat('ledw', '#ffffff', .5, emit=.5), parent=B); [cyl(.045, 2.3, (x, .03, -1.45), mat('frm', '#c9d2da', .3, .9), parent=B) for x in (-.7, .7)]; cam = Cam(31)
    def f(t, T):
        G.crawl(t, .4, -.12, 1.35 - .05 * t); G.sleepy(.22 + .7 * blinkk(t, 1.1)); stand(p); p['root'].location = (.78, 2.75, 0); p['root'].rotation_euler.z = pi + .38 * -1; arm(p, 1, .95, .0, .42); arm(p, 0, .4, .25, 1.9); p['head'].rotation_euler = (-.25, .1 * math.sin(t * 2), .10); blink_p(p, t, (.8, 1.9)); h = hnd(p, 1); g.location = h + Vector((0, -.02, .10)); g.rotation_euler = (-.30, 0, pi - .30); cam.put(lerp((.35, -2.1, .80), (.20, -1.85, 1.0), ease(t / T)), (.12, 1.8, 1.10), None, .01, t)
    return f
def s_chairs():
    """No hurry, officers."""
    street(); G = Gary(1.45); P = [cop(0), cop(1)]; X = (-.60, .60); H = [chair((x, 2.9, 0), pi) for x in X]; d = donut(); m = mug(None, '#ffffff'); cam = Cam(31)
    def f(t, T):
        G.crawl(t, .4, .0, .95 - .05 * t); G.sleepy(.22 + .7 * blinkk(t, 1.5)); G.look(0, 0, .05 * math.sin(t * 2))
        for i, p in enumerate(P):
            s = ease((t - 1.75 - .15 * i) / .45); k = ease((t - .55 - .12 * i) / .35); H[i].location.z = 1.6 * (1 - k) ** 2 * (k < 1); H[i].scale = (1, max(.05, k), 1); H[i].location.y = 2.9; sit(p, .12, -1.5 * s, 1.5 * s); p['root'].location = (X[i], lerp(2.50, 2.86, s), lerp(0, -.36, s)); p['root'].rotation_euler.z = pi; blink_p(p, t, (.6 + i * .5, 2.7)); p['head'].rotation_euler = (-.22, .05 * math.sin(t * 2 + i), (.12, -.12)[i])
            if s < .05: [arm(p, j, .4, .25, 1.9) for j in (0, 1)]
            else: arm(p, i, lerp(.5, 1.0 + .12 * math.sin(t * 5), s), .0, lerp(1.6, 1.75, s)); arm(p, 1 - i, lerp(.4, .85, s), .0, lerp(1.9, .4, s))
        d.location = hnd(P[0], 0) + Vector((0, -.06, .03)); d.rotation_euler.x = 1.2; m.location = hnd(P[1], 1) + Vector((0, -.05, .04)); d.scale = m.scale = (max(.01, ease((t - 2.0) / .2)) * 1.25,) * 3; cam.put(lerp((.2, -2.5, 1.75), (.05, -2.15, 1.85), ease(t / T)), (.0, 1.9, .86), None, .01, t)
    return f
def s_smart():
    street(); P = Pot((.95, 2.1, 0)); P.close(.35); G = Gary(1.45, bag=False); b = empty(); ball(.11, (0, 0, 0), mat('bulb', '#fff2a8', .1, coat=1, emit=3), b); cyl(.05, .09, (0, 0, -.13), mat('bb', '#aab4bd', .3, .9), parent=b); [cyl(.010, .09, (.20 * math.sin(a), 0, .20 * math.cos(a)), mat('ray', '#ffd23f', .5, emit=2), parent=b, rot=(0, a, 0)) for a in (-1.6, -.8, 0, .8, 1.6)]; cam = Cam(37, 8)
    def f(t, T): G.up(t, -.1, 1.2); u = ease(t / .7); G.j(1, lerp(-.5, -2.75, u), .42, lerp(-.3, -.15 + .12 * math.sin(t * 6), u)); wk = ease((t - 1.15) / .15) * (1 - ease((t - 1.6) / .15)); G.sleepy(.15); G.lids[1].rotation_euler.x = lerp(.55, 1.70, wk); G.look(-.10, .03, -.12 * u); k = ease((t - .75) / .2); b.location = (.02, 1.15, 1.72 + .03 * math.sin(t * 5)); b.scale = (max(.001, k * (1 + .2 * math.sin(pi * k))),) * 3; cam.put(lerp((.15, -2.3, 1.12), (-.02, -1.75, 1.12), ease(t / T)), (-.02, 1.1, 1.10), (-.1, .9, 1.05), .008, t)
    return f
def s_green():
    """Fur turns green and sprouts, until he matches the hedge behind him."""
    street(); R = RR(3); M = LG(); hb = blob([((R.uniform(-3, 3), 3.2 + R.uniform(-.2, .3), R.uniform(.3, 2.3)), (R.uniform(.35, .6),) * 3) for _ in range(46)], .07, 3, 'hedge'); hm = mat('hedge', '#3f8a34', .8, bump=1, bump_scale=9, vary=.45); hb.data.materials.append(hm); [(lambda o: (setattr(o, 'location', (R.uniform(-2.4, 2.4), 2.55 + R.uniform(-.25, .1), R.uniform(.1, 2.5))), setattr(o, 'rotation_euler', (R.uniform(-.4, .4), R.uniform(-.5, .9), -pi / 2 + R.uniform(-1.3, 1.3)))))(blade(R.uniform(.22, .40), R.uniform(.03, .055), M[i % 3], .8)) for i in range(420)]; G = Gary(1.45, bag=False); S = []
    for i in range(46): a = R.uniform(.15, pi - .15) * (1 if i % 2 else 1); z = R.uniform(.05, .58); q = blade(R.uniform(.12, .22), .026, M[i % 3], .7, parent=G.b); aa = R.choice((R.uniform(-.5, .4), pi - R.uniform(-.5, .4), R.uniform(.5, 2.6))); q.location = (.17 * math.cos(aa), .15 * math.sin(aa), z); q.rotation_euler = (0, .7, aa); S.append((q, R.random()))
    for i in range(12): a = i * 2.4; q = blade(R.uniform(.14, .24), .03, M[i % 3], .6, parent=G.hat); q.location = (.10 * math.cos(a), .10 * math.sin(a), .12); q.rotation_euler = (0, .35, a); S.append((q, R.random()))
    fl = [ball(.022, (0, 0, 0), mat('fly', '#ffffff', .6), S[46 + i][0], seg=10) for i in (2, 7)]; cam = Cam(38, 9)
    def f(t, T):
        G.up(t, 0, 1.55); G.tint(.92 * ease((t - .35) / 1.9)); [setattr(q, 'scale', (max(.001, ease((t - .7 - 1.6 * r) / .35)),) * 3) for q, r in S]; lk = ease((t - .5) / .4) * (1 - ease((t - 2.4) / .4)); G.j(0, lerp(-.5, -1.0, lk), -.05, lerp(-.3, -.35, lk)); G.look(.35 * lk, -.22 * lk, .06 * math.sin(t * 2)); sh = ease((t - 3.5) / .25); G.sleepy(max(.15 + .8 * blinkk(t, 1.3), .15 + .85 * sh * (1 - ease((t - 4.2) / .15)))); e = ease((t - 2.5) / 1.6); cam.put(lerp(lerp((.45, -.75, 1.15), (.25, -.55, 1.12), t / 2.5), (0, -2.9, 1.15), e), lerp((.05, 1.4, .92), (0, 1.5, 1.0), e), (0, 1.3, 1), .008, t)
    return f
def planter(): street(); P = Pot((0, 2.2, 0), .56, .62, 40); G = Gary(1.35, bag=False, hat=True); G.tint(.9); return P, G
def inpot(G, t=0, dz=0): G.up(t, 0, 2.08, .50 + dz); [G.j(i, -.45, -.1, -.5) for i in (0, 1)]; [G.j(i, -.25, -.05, .1) for i in (2, 3)]
def s_climb():
    """Two metres of pavement, one pot. It takes him most of Friday."""
    P, G = planter(); S = mat('stick', '#8a5a2a', .8); cam = Cam(32)
    def f(t, T): u = ease((t - .15) / (T - .5)); P.close(.05, t); inpot(G, t, lerp(-.42, 0, u)); G.root.location.y = lerp(1.35, 2.08, ease((t - 1.0) / 1.2)); G.root.location.z = lerp(.05, .50, ease((t - .3) / 1.5)); w = math.sin(t * 4.5); G.j(0, lerp(-2.3 - .25 * w, -.45, ease((t - 1.9) / .6)), .25, lerp(.2, -.5, ease((t - 1.9) / .6))); G.j(1, lerp(-2.3 + .25 * w, -.45, ease((t - 1.9) / .6)), .25, lerp(.2, -.5, ease((t - 1.9) / .6))); G.look(.25 * math.sin(t * 2.2), .03, .1 * w); G.sleepy(.2 + .7 * blinkk(t, 1.2)); cam.put(lerp((.5, -1.9, 1.1), (.1, -1.5, 1.2), ease(t / T)), (0, 2, 1.12), None, .01, t)
    return f
def s_gone():
    P, G = planter(); cam = Cam(32)
    def f(t, T): inpot(G, t); k = ease((t - .12) / .3); P.close(k, t); G.sleepy(.2 + .8 * ease((t - .1) / .15)); G.root.location.z = .50 - .12 * k; cam.put(lerp((.1, -1.5, 1.2), (.05, -1.35, 1.2), t / T), (0, 2, 1.12), None, .01, t)
    return f
def s_search():
    """They look everywhere but the plant."""
    P, G = planter(); C = [cop(0, 'sad'), cop(1, 'sad')]; m = empty(); _torus(.11, .016, (0, 0, .2), mat('frm', '#c9d2da', .3, .9), m, (pi / 2, 0, 0)); cyl(.10, .008, (0, 0, .2), pane(.75), parent=m, rot=(pi / 2, 0, 0)); cyl(.018, .16, (0, 0, .02), mat('dw', '#6a3d22', .4), parent=m); w = empty(); cn = mat('can', '#3fa0d8', .35, coat=.6); lathe([(0, 0), (.10, 0), (.09, .18), (.08, .18), (0, .02)], cn, parent=w); tube([(0, .08, .04), (0, .22, .12), (0, .30, .20)], .016, cn, w); _torus(.07, .012, (0, -.12, .11), cn, w, (0, pi / 2, 0)); dm = mat('sweat', '#a8e0ff', .05, coat=1); dr = [ball((.010, .010, .018), (0, 0, -9), dm, seg=8) for _ in range(12)]; cam = Cam(31)
    def f(t, T):
        inpot(G, t); P.close(1, t); G.sleepy(.2 + .8 * (1 - blinkk(t, 1.3))); G.root.location.z = .38
        a, b = C; stand(a); a['root'].location = (-.86, 1.35, 0); a['root'].rotation_euler.z = pi - .5 + .7 * math.sin(t * 2.6); arm(a, 0, 1.25, .0, .9); a['head'].rotation_euler = (-.2, 0, .5 * math.sin(t * 2.6)); blink_p(a, t, (.6, 1.4)); m.location = hnd(a, 0) + Vector((0, -.02, .02)); m.rotation_euler.z = a['root'].rotation_euler.z
        stand(b); b['root'].location = (.98, 2.0, 0); b['root'].rotation_euler.z = pi / 2 + .05; arm(b, 1, 1.7, .0, .15); arm(b, 0, .2, .1, .3); b['head'].rotation_euler = (.02, .1 * math.sin(t * 3), -.9); blink_p(b, t, (.9,)); w.location = hnd(b, 1) + Vector((-.13, 0, -.08)); w.rotation_euler = (-.35, 0, pi / 2); bpy.context.view_layer.update(); n = w.matrix_world @ Vector((0, .31, .20))
        for i, o in enumerate(dr): q = (t * 1.6 + i / 12) % 1; o.location = n + Vector((-.15 * q, .03 * math.sin(i * 2), -.55 * q * q))
        cam.put(lerp((.1, -2.1, 1.3), (.04, -1.75, 1.3), ease(t / T)), (.03, 2, 1.12), None, .01, t)
    return f
def s_peek():
    P, G = planter(); cam = Cam(44, 7)
    def f(t, T): inpot(G, t); k = ease((t - .05) / .25); P.close(1, t, .9 * k); G.root.location.z = .42; G.sleepy(max(.10, blinkk(t, .58) * 1.0)); G.look(.05, 0, .04); cam.put(lerp((.02, -.35, 1.45), (0, -.1, 1.45), t / T), (0, 2, 1.36), (0, 1.8, 1.4), .006, t)
    return f
# ---------- river ----------
def riverday(): sky('#3a8ae0', '#a6d2f4', '#eaf4fa', .95); sun((.75, .15, -.5), 5.0, '#fff0d4', .015); bpy.context.scene.view_settings.exposure = .85
def bankside(y=9, n=14, seed=2, run=60):
    g = empty(); R = RR(seed); m = mat('bnk', '#6fae45', .95, vary=.3, bump=.6, bump_scale=5); [ball((R.uniform(3, 5), 3.5, R.uniform(.9, 1.5)), (-run / 2 + i * run / n, y + 3, -.2), m, g, seg=32) for i in range(n)]; box((run * 1.4, 40, .6), (0, y + 24, .25), m, parent=g); [tree((-run / 2 + i * run / n + R.uniform(-1, 1), y + 4 + R.uniform(0, 5), .6), R.uniform(4, 6.5), g, i % 4, ('#4f9a34', '#68b040')[i % 2]) for i in range(n)]; M = LG(); return g
DM = lambda: mat('drop', '#dff6ff', .05, coat=1, emit=.25)
def s_river():
    """The slowest dive ever, then quite a splash."""
    from island import Sea
    riverday(); S = Sea(.03, '#2f9fb0', '#0f5f72', 300, 220); bankside(8); m = mat('bnk2', '#6fae45', .95, vary=.3, bump=.6, bump_scale=5); ball((1.9, 1.6, .75), (.1, 3.3, .0), m, seg=48); G = Gary(1.45); D = [(ball(R.uniform(.02, .06), (0, 0, -9), DM(), seg=12), R.uniform(-1.3, 1.3), R.uniform(-1.3, .6), R.uniform(2.2, 4.4)) for R in [RR(5)] for _ in range(60)]; cam = Cam(31)
    def f(t, T):
        S.put(t); h = .72; k = max(0, t - .45); q = min(1, k / .42); G.crawl(t, .5, 0, 1.9 - 1.15 * ease(q), 0); G.root.location.z = lerp(.62, -.14, q * q); G.root.rotation_euler.x = .55 * math.sin(pi * min(1, q * .9)) * (q < 1); G.look(0, -.05); G.sleepy(.2)
        if q >= 1: G.root.location.z = -.14 + .05 * math.sin((t - .87) * 7) * math.exp(-(t - .87) * 2)
        for o, x, y, v in D: a = t - .80; o.location = (x * a * .9, .75 + y * a * .9, .05 + v * a - 4.9 * a * a) if a > 0 else (0, 0, -9)
        cam.put(lerp((.35, -2.3, .75), (.15, -2.1, .70), ease(t / T)), (0, 1.2, .62), None, .015 + .04 * math.exp(-abs(t - .87) * 6), t * 2)
    return f
def s_swim():
    """Three times faster. Still overtakes a duck."""
    from island import Sea, duck
    riverday(); S = Sea(.035, '#2f9fb0', '#0f5f72', 300, 240); B = bankside(7, 26, 2, 110); G = Gary(1.45); gg = mat('ggf', '#ff8a2a', .3, coat=.5); [(_torus(.062, .013, (q * .088, -.178, .045), gg, G.head, (pi / 2, 0, q * .22))) for q in (1, -1)]; tube([(-.03, -.20, .05), (0, -.205, .055), (.03, -.20, .05)], .010, gg, G.head); d = duck(s=1.0); dz = d['root'] if isinstance(d, dict) else d; W = [(ball(R.uniform(.02, .05), (0, 0, -9), DM(), seg=10), R.random(), R.choice((-1, 1)), R.uniform(.6, 1.4)) for R in [RR(6)] for _ in range(60)]; cam = Cam(31)
    def f(t, T):
        v = 2.6; S.put(t, v); B.location.x = -v * t * 1.0 + 6; w = t * 7.5; G.root.location = (-.22, 1.5, -.12 + .03 * math.sin(w)); G.root.rotation_euler = (0, .05 * math.sin(w / 2), pi / 2 - .45); G.b.location = (0, 0, .20); G.b.rotation_euler = (1.30, 0, .10 * math.sin(w / 2))
        for i, q in ((0, 0), (1, pi)): u = math.sin(w / 2 + q); c = math.cos(w / 2 + q); G.j(i, -2.3 - .9 * u, .25 + .25 * c, .35); G.j(i + 2, .25 + .35 * math.sin(w + q), -.45, -.3)
        G.look(.55, -.05, .06 * math.sin(w / 2)); G.sleepy(.12 + .8 * blinkk(t, 1.9)); x = 1.35 - .95 * t; dz.location = (-x * 1.0 if 0 else 1.6 - 1.25 * t, 3.1, .02 + .02 * math.sin(t * 5)); dz.rotation_euler.z = -pi / 2 if 0 else dz.rotation_euler.z
        for o, r, q, k in W: a = (t * 1.5 + r) % 1; o.location = (.05 - 2.0 * a, 1.5 + q * (.25 + .55 * a) * k, .05 + 1.1 * k * a - 1.5 * a * a)
        cam.put(lerp((1.0, -2.7, 1.0), (.65, -2.4, .9), ease(t / T)), (.10, 1.5, .62), None, .02, t * 2)
    return f
def diver(i=0, wet=True):
    p = person(skin=('#eab894', '#8a5636')[i], hair=('#8a5a2a', '#1a1210')[i], shirt='#2b3038', pants='#2b3038', shoes='#ffcf3a', style='short', face='sad'); lids(p); y = mat('dy', '#ffcf3a', .4, coat=.4); k = mat('dk', '#15171c', .4, coat=.3); ball((.172, .172, .135), (0, -.02, .235), k, p['head']); [cyl(.075, .42, (s * .085, -.17, .27), y, parent=p['body']) for s in (1, -1)]; [ball((.075, .075, .05), (s * .085, -.17, .48), y, p['body'], seg=20) for s in (1, -1)]; [ball((.085, .20, .022), (0, .16, -.415), y, q) for q in p['knees']]; M = p['mask'] = empty((0, 0, 0), p['head']); box((.235, .05, .115), (0, .160, .158), mat('dm', '#ff8a2a', .4), parent=M, bevel=.03); box((.195, .02, .085), (0, .180, .158), pane(.55, (.8, .95, 1, 1)), parent=M, bevel=.02); return p
def s_breath():
    """Minute twenty-nine. Totally fine."""
    ocean(1.15, -.1); rocks([(-1.3, 2.3, .1, .5), (1.4, 2.8, .1, .6), (.9, .9, -.05, .2)], 3, '#6f8a78'); [weed((x, y, -.1), 1.1, i) for i, (x, y) in enumerate(((-1.0, 1.8), (1.05, 1.9), (-1.4, 3), (1.7, 3.4), (.2, 3.8)))]; F = [fish(('#ff9a3a', '#ffd23f', '#5fd0ff')[i % 3], .11) for i in range(9)]; G = Gary(1.45); [setattr(ball((.055, .05, .05), (q * .105, -.135, -.055), mat('chk', '#e0b58a', .7, sss=.3), G.head), 'name', 'chk%d' % q) for q in (1, -1)]; C = [o for o in bpy.data.objects if o.name.startswith('chk')]; P = [diver(0), diver(1)]; L = [pt((0, 0, 0), 25, '#fff2b0', .1) for _ in P]; bm = mat('bub', '#eafaff', .05, coat=1, emit=.35); B = [(ball(R.uniform(.012, .035), (0, 0, -9), bm, seg=10), R.random(), R.uniform(-1, 1), i % 3) for R in [RR(4)] for i in range(54)]; area((0, -3, 2.5), (0, 1.3, .8), 2, 120, '#e8fbff'); cam = Cam(33)
    def f(t, T):
        flow(t); school(F, t, (-3, 3, 2.6, 5, .5, 2.6), .6); G.up(t, 0, 1.3, -.02 + .03 * math.sin(t * 2)); G.look(.35 * math.sin(t * 1.5), .02, .05 * math.sin(t * 2)); G.sleepy(.15 + .8 * blinkk(t, 1.0, 2.2)); k = 1 + .12 * math.sin(t * 5); [setattr(o, 'scale', (k, k, k)) for o in C]; [G.j(i, -1.15, -.05, -1.05, -.35) for i in (0, 1)]
        for i, p in enumerate(P): d = (1, -1)[i]; x = d * (-1.9 + 1.25 * t) * .8; p['root'].location = (x, 3.3 + i * .5, 1.55 + i * .35 + .05 * math.sin(t * 2 + i)); p['root'].rotation_euler = (-1.25, 0, -d * pi / 2); [setattr(l.rotation_euler, 'x', .4 * math.sin(t * 7 + j * pi)) for j, l in enumerate(p['legs'])]; [arm(p, j, 2.7, -.1, .1) for j in (0, 1)]; p['head'].rotation_euler.x = .9; L[i].location = (x + d * 1.1, 3.0, 1.6)
        for o, r, q, s in B: a = (t * .55 + r) % 1; c = [(0, 1.0, 1.15), *[(p['root'].location.x + (1, -1)[i] * 1.4, p['root'].location.y, p['root'].location.z) for i, p in enumerate(P)]][s]; o.location = (c[0] + .12 * q + .04 * math.sin(a * 20), c[1], c[2] + 2.2 * a); (s == 0 and r > .35) and setattr(o, 'location', (0, 0, -9))
        cam.put(lerp((.3, -2.2, 1.2), (.05, -1.8, 1.15), ease(t / T)), (0, 1.3, 1.10), None, .015, t)
    return f
def s_divers():
    """Thirty minutes. They quit. He floats past."""
    from island import Sea
    riverday(); S = Sea(.03, '#2f9fb0', '#0f5f72', 300, 220); bankside(11); ball((2.4, 1.5, .55), (0, 1.4, -.1), mat('bnk2', '#6fae45', .95, vary=.3, bump=.6, bump_scale=5), seg=48); P = [diver(0), diver(1)]; [setattr(p['mask'], 'location', (0, -.02, .12)) for p in P]; G = Gary(1.45); dm = DM(); D = [(ball((.012, .012, .02), (0, 0, -9), dm, seg=8), i % 2, R.random(), R.uniform(-1, 1)) for R in [RR(3)] for i in range(16)]; cam = Cam(32)
    def f(t, T):
        S.put(t)
        for i, p in enumerate(P): sit(p, .15, -1.1, 1.35); p['root'].location = ((-.47, .47)[i], 1.25, -.36); p['root'].rotation_euler.z = pi + (-.12, .12)[i]; p['body'].rotation_euler.x = -.12 - .05 * math.sin(t * 6 + i); p['head'].rotation_euler = (-.10 - .10 * math.sin(t * 6 + i), 0, (.25, -.25)[i] + .2 * math.sin(t * 9) * (t > .7) * (t < 1.5)); blink_p(p, t, (.5 + i * .3, 1.5)); [arm(p, j, .75, .1, .5) for j in (0, 1)]
        bpy.context.view_layer.update()
        for o, i, r, q in D: a = (t * 1.4 + r) % 1; o.location = P[i]['head'].matrix_world @ Vector((q * .13, .14, .02)) + Vector((0, -.02, -.6 * a * a))
        G.crawl(t, .4, .55 - .35 * t, 4.3, .2, -.34 if 0 else 0); G.root.location.z = -.10 + .02 * math.sin(t * 3); G.look(.1, .05); G.sleepy(.2 + .7 * blinkk(t, 1.2)); cam.put(lerp((.15, -2.3, 1.55), (.05, -2.0, 1.5), ease(t / T)), (.03, 1.6, .78), None, .012, t)
    return f
# ---------- hill ----------
def hill(): sky('#4a5fc0', '#ff9a6a', '#ffd89a', 1.0); sun((1.05, 0, 2.6), 3.2, '#ffc080', .03); sun((.8, .1, -.5), 2.4, '#ffe2c0', .05); bpy.context.scene.view_settings.exposure = .85; m = mat('hl', '#7fae48', .95, vary=.3, bump=.6, bump_scale=5); ball((7, 5, 1.4), (0, 3, -1.4), m, seg=64); [ball((24, 12, 6 + 2 * (i % 2)), (-44 + i * 22, 60 + 6 * (i % 2), -6), mat('hh%d' % (i % 2), ('#6f8f6a', '#8a9a62')[i % 2], .95), seg=40) for i in range(5)]; ball(5, (-5, 90, 9), mat('sunb', '#ffe08a', .5, emit=3)); tree((1.9, 6.0, -.3), 3.6, None, 3, '#5f9a3a')
def sack(s=1.5):
    g = empty(); g.scale = (s,) * 3; m = mat('sack', '#d9b26a', .9, bump=.6, bump_scale=35, vary=.15); lathe([(0, 0), (.17, .0), (.24, .10), (.235, .24), (.15, .36), (.155, .40), (.20, .46), (.185, .46), (.14, .40), (.135, .36), (.21, .23), (0, .06)], m, parent=g); _torus(.150, .013, (0, 0, .365), mat('rope', '#8a5a2a', .8), g); text('$', .20, (0, -.243, .17), mat('bagt', '#3a2a1c', .8), (pi / 2, 0, 0), g, .004); return g
def s_free():
    hill(); G = Gary(1.45, bag=False); b = sack(); b.location = (.78, 1.6, .02); cam = Cam(33)
    def f(t, T): G.up(t, -.08, 1.6, .02); u = ease(t / 1.0); [G.j(i, lerp(-.6, -2.75, u), .38 * u, -.2) for i in (0, 1)]; G.look(0, .12 * u, .05 * math.sin(t * 2)); G.sleepy(.2 + .75 * u); cam.put(lerp((.3, -1.3, .9), (.1, -1.9, 1.0), ease(t / T)), (.1, 1.6, 1.08), None, .01, t)
    return f
def s_bag():
    hill(); G = Gary(1.45, bag=False); b = sack(1.7); b.location = (0, .62, .02); l = pt((0, .62, .95), 0, '#aaff6a', .15); cam = Cam(35)
    def f(t, T): G.up(t, 0, 1.55, .02); u = ease(t / .6); q = lerp(1, 1.28, ease((t - .6) / .3)); [G.j(i, -1.28, .12 + .15 * (q - 1) * 3, .05, -.16) for i in (0, 1)]; G.look(0, -.30, .04); G.sleepy(lerp(.3, .0, ease((t - .6) / .2))); b.scale = (1.7 * q, 1.7 * q, 1.7 / q ** .5); l.data.energy = 28 * ease((t - .6) / .3); cam.put(lerp((.15, -1.75, 1.35), (.05, -1.4, 1.4), ease(t / T)), (0, 1.1, .92), None, .008, t)
    return f
def s_leaves():
    hill(); G = Gary(1.45, bag=False); b = sack(1.9); b.location = (0, .62, .02); M = LG(); L = []; R = RR(2)
    for i in range(34): o = blade(R.uniform(.25, .45), R.uniform(.05, .09), M[i % 3], .6); L.append((o, R.uniform(-1, 1), R.uniform(-1, .4), R.uniform(2.0, 3.6), R.uniform(0, .25)))
    top = [blade(R.uniform(.22, .34), R.uniform(.06, .08), M[i % 3], 1.0, parent=b) for i in range(16)]; [(setattr(o, 'location', (.06 * math.cos(i * 2.4), .06 * math.sin(i * 2.4), .36)), setattr(o, 'rotation_euler', (0, .1, i * 2.4))) for i, o in enumerate(top)]; ml = blade(.42, .075, M[1], .5); cam = Cam(35)
    def f(t, T):
        G.up(t, 0, 1.45, .02); G.look(0, -.04, .08 * math.sin(t * 9)); G.sleepy(.28); [G.j(i, -1.0, .10, -.1) for i in (0, 1)]; bpy.context.view_layer.update(); ml.location = G.head.matrix_world @ Vector((-.05, -.20, -.065)); ml.rotation_euler = (0, 1.3 + .12 * math.sin(t * 22), -.2)
        for o, x, y, v, d in L: a = max(0, t - d + .1); o.location = (x * a * 1.1, .6 + y * a * .7, .85 + v * a - 3.2 * a * a); o.rotation_euler = (a * 5 * x, a * 6, x * 3)
        cam.put(lerp((.05, -1.5, 1.35), (.0, -1.35, 1.35), t / T), (0, 1.1, .98), None, .012, t * 2)
    return f
def s_salad():
    """Back at the bank: every bowl empty, one tomato left."""
    lobby(7.5, False); C = [banker('sad'), cop(0, 'sad'), cop(1, 'wow')]; wd = mat('cwd', '#8a4f2a', .35, coat=.5, bump=.15); box((2.1, .75, .78), (0, 1.9, .39), wd, bevel=.03); box((2.2, .85, .06), (0, 1.9, .81), mat('mtop', '#fdf6e6', .15, coat=.6), bevel=.02); gl = mat('bowl', '#dfe8ee', .12, coat=1); [lathe([(0, 0), (.10, 0), (.185, .12), (.172, .12), (.09, .015), (0, .015)], gl, loc=(x, 1.75, .84)) for x in (-.72, -.24, .24, .72)]; ball(.045, (.24, 1.72, .90), mat('tom', '#e0322a', .2, coat=.8)); M = LG(); R = RR(4); [(lambda o: (setattr(o, 'location', (R.uniform(-.95, .95), 1.52, .845)), setattr(o, 'rotation_euler', (R.uniform(-.3, .3), 1.35, R.uniform(-2.6, -.5)))))(blade(.14, .035, M[i % 3], .6)) for i in range(7)]; [cyl(.022, 1.6, (x, 2.2, 1.6), mat('gold', '#ffc62e', .2, .9)) for x in (-1.02, 1.02)]; box((2.25, .08, .46), (0, 2.18, 2.38), mat('sbs', '#2f8a3f', .5), bevel=.04); text('SALAD BAR', .30, (0, 2.12, 2.37), mat('sbt', '#ffffff', .6, emit=.3)); cam = Cam(31)
    def f(t, T):
        for i, p in enumerate(C): stand(p); p['root'].location = ((0, -.66, .66)[i], (2.75, 2.7, 2.7)[i], 0); p['root'].rotation_euler.z = pi + (0, -.2, .2)[i]; blink_p(p, t, (.5 + i * .25, 1.5)); p['head'].rotation_euler = (-.30, .05 * math.sin(t * 3 + i), 0)
        [arm(C[0], i, 2.45, .28, 2.05) for i in (0, 1)]; C[0]['head'].rotation_euler.z = .25 * math.sin(t * 7); arm(C[1], 1, 2.0, .15, 2.1); C[2]['head'].rotation_euler.z = .5 * ease((t - .8) / .2); cam.put(lerp((.25, -2.2, 1.65), (.05, -1.75, 1.6), ease(t / T)), (0, 2.1, 1.28), None, .01, t)
    return f
def s_cta():
    """Hanging around, in no hurry, with the officers still waiting."""
    riverday(); m = mat('hl', '#7fae48', .95, vary=.3, bump=.6, bump_scale=5); box((120, 120, .2), (0, 40, -.1), m); [tree((x, y, 0), h, None, i, ('#4f9a34', '#68b040')[i % 2]) for i, (x, y, h) in enumerate(((-5, 11, 6), (4.5, 13, 7), (0, 18, 7), (-9, 17, 7), (9, 18, 8)))]; bk = mat('bark', '#7a5232', .9, bump=.9, bump_scale=8, vary=.3); tube([(-2.6, 1.5, 1.95), (-1.2, 1.5, 2.06), (.2, 1.5, 2.04), (1.4, 1.5, 2.10), (2.8, 1.5, 2.25)], .075, bk, None, [1.3, 1.1, 1, .9, .8]); M = LG(); R = RR(5); [(lambda o, x: (setattr(o, 'location', (x, 1.5 + R.uniform(-.05, .1), 2.1)), setattr(o, 'rotation_euler', (R.uniform(-.5, .5), R.uniform(-.6, 1.2), R.uniform(0, 6)))))(blade(R.uniform(.25, .45), R.uniform(.04, .07), M[i % 3], .9), R.choice((R.uniform(-1.6, -.75), R.uniform(.75, 1.6)))) for i in range(44)]; G = Gary(1.35, bag=False); P = [cop(0), cop(1)]; H = [chair((x, 4.1, 0), pi) for x in (-.62, .62)]; d = donut(); d.scale = (1.25,) * 3; cam = Cam(32)
    def f(t, T):
        G.root.location = (.42, 1.5, 1.42 + .01 * math.sin(t * 2)); G.root.rotation_euler = (0, .04 * math.sin(t * 1.4), pi / 2); G.b.location = (0, 0, 0); G.b.rotation_euler = (-1.42, 0, 0); G.j(0, -1.45, .06, .05); u = ease((t - .5) / 1.2); G.j(1, lerp(-1.5, -1.15, u), 0, -.10 + .40 * math.sin(max(0, t - 1.5) * 2.4), .75 * u); [G.j(i, -1.75, .05, .35) for i in (2, 3)]; G.look(.05, .02, .10 * math.sin(t * 1.5)); G.sleepy(.18 + .8 * blinkk(t, 1.3, 3.1))
        for i, p in enumerate(P): sit(p, .12, -1.5, 1.5); p['root'].location = ((-.62, .62)[i], 4.06, -.36); p['root'].rotation_euler.z = pi; p['head'].rotation_euler = (.10, .05 * math.sin(t * 2 + i), (.15, -.15)[i]); blink_p(p, t, (.9 + i * .6, 2.8)); arm(p, i, 1.0 + .12 * math.sin(t * 4), .0, 1.75); arm(p, 1 - i, .85, 0, .4)
        d.location = hnd(P[0], 0) + Vector((0, -.06, .03)); d.rotation_euler.x = 1.2; cam.put(lerp((.15, -1.95, 2.05), (.0, -1.6, 2.05), ease(t / T)), (.02, 1.6, 1.22), None, .01, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
