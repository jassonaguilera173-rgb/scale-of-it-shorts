"""Episode: This Octopus Walked Out of His Aquarium (Inky, New Zealand, 2016).  Usage: python octopus.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. The big tank stands at the back wall, its glass faces -Y. Octopuses face +Y in their own space, like people."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
import bmesh
from people import _torus
from kit import _new as new_
FPS = 24
SHOTS = {'hook': 3.0, 'hearts': 2.95, 'room': 2.3, 'pair': 4.5, 'lid': 3.0, 'beak': 4.5, 'squeeze': 2.7, 'climb': 1.2, 'floor': 2.6, 'drain': 3.1, 'pipe': 3.55, 'sea': 2.6, 'tracks': 3.15, 'search': 3.15, 'stayed': 2.1, 'free': 2.85, 'cta': 4.35}
FAST = {'pipe', 'sea', 'squeeze', 'drain', 'climb', 'floor'}
# ---------- materials and light ----------
def world(c, s=1.0):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    o = next((n for n in w.node_tree.nodes if n.type == 'OUTPUT_WORLD'), None) or w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(b.outputs[0], o.inputs[0]); b.inputs[0].default_value = rgb(c); b.inputs[1].default_value = s
def pt(loc, e, col='#ffffff', r=.1, parent=None):
    l = bpy.data.lights.new('pt', 'POINT'); l.energy = e; l.color = rgb(col)[:3]; l.shadow_soft_size = r; o = bpy.data.objects.new('pt', l); bpy.context.collection.objects.link(o); o.location = loc; o.parent = parent; return o
def see_through(m, src, k, tint=(1, 1, 1, 1)):
    """Mix a shader output with plain transparency; returns the mix node (input 0 = how clear)."""
    nt = m.node_tree; out = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); mx = nt.nodes.new('ShaderNodeMixShader'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = tint; nt.links.new(src, mx.inputs[1]); nt.links.new(tr.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0]); mx.inputs[0].default_value = k; return mx
def pane(k=.94, tint=(.92, .98, 1, 1)):   # clean glass without slow refraction
    m = bpy.data.materials.new('pane'); m.use_nodes = True; g = m.node_tree.nodes.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .04; see_through(m, g.outputs[0], k, tint); return m
CAU = []
def caustic(m, k=1.0, scale=3.2, col='#bff2ff'):
    """Moving net of light, as in shallow water."""
    nt = m.node_tree; N = nt.nodes.new; L = nt.links.new; p = nt.nodes['Principled BSDF']; g = N('ShaderNodeNewGeometry'); mp = N('ShaderNodeMapping'); L(g.outputs['Position'], mp.inputs[0]); nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.5; L(mp.outputs[0], nz.inputs['Vector'])
    ad = N('ShaderNodeVectorMath'); ad.operation = 'MULTIPLY_ADD'; L(nz.outputs['Color'], ad.inputs[0]); ad.inputs[1].default_value = (.5,) * 3; L(mp.outputs[0], ad.inputs[2]); v = N('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = scale; L(ad.outputs[0], v.inputs['Vector'])
    r = N('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].color = (1, 1, 1, 1); e[1].position = .12; e[1].color = (0, 0, 0, 1); L(v.outputs['Distance'], r.inputs[0]); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY_ADD'; mu.inputs[1].default_value = k; mu.inputs[2].default_value = p.inputs['Emission Strength'].default_value; L(r.outputs[0], mu.inputs[0]); L(mu.outputs[0], p.inputs['Emission Strength'])
    p.inputs['Emission Color'].default_value = rgb(col); CAU.append(mp); return m
def flow(t):
    for m in CAU: m.inputs['Location'].default_value = (.12 * t, .09 * t, .22 * t)
def tiles(name, a, b, size=.4, rough=.12, grout='#1d2b36'):
    m, nt, p = new_(name); N = nt.nodes.new; L = nt.links.new; g = N('ShaderNodeNewGeometry'); br = N('ShaderNodeTexBrick'); br.offset = 0; br.squash = 1
    for k, v in (('Scale', 1), ('Brick Width', size), ('Row Height', size), ('Mortar Size', .006), ('Color1', rgb(a)), ('Color2', rgb(b)), ('Mortar', rgb(grout))): br.inputs[k].default_value = v
    L(g.outputs['Position'], br.inputs['Vector']); L(br.outputs['Color'], p.inputs['Base Color']); p.inputs['Roughness'].default_value = rough; return m
# ---------- octopus ----------
class Octo:
    """Cartoon octopus with eight posable arms and suckers; about 1 m across when spread."""
    def __init__(s, col='#e0592a', col2='#8f2414', sc=1.0, n=17):
        s.root = empty(name='octo'); s.root.scale = (sc,) * 3; s.n = n; m, nt, p = new_('octoskin'); N = nt.nodes.new; L = nt.links.new; tc = N('ShaderNodeTexCoord'); nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 13; nz.inputs['Detail'].default_value = 4; L(tc.outputs['Object'], nz.inputs['Vector'])
        r = N('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .36; e[0].color = rgb(col2); e[1].position = .60; e[1].color = rgb(col); L(nz.outputs[0], r.inputs[0]); L(r.outputs[0], p.inputs['Base Color'])
        n2 = N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 60; L(tc.outputs['Object'], n2.inputs['Vector']); b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = .5; b.inputs['Distance'].default_value = .006; L(n2.outputs[0], b.inputs['Height']); L(b.outputs[0], p.inputs['Normal'])
        for k, v in (('Roughness', .28), ('Coat Weight', .5), ('Subsurface Weight', .2), ('Subsurface Scale', .03)): p.inputs[k].default_value = v
        s.skin, s.p = m, p; sm = mat('sucker', '#ffd2b0', .4, coat=.4); B = s.body = empty((0, 0, .10), s.root)
        o = blob([((0, .02, .055), (.125, .115, .10)), ((0, -.05, .15), (.125, .13, .125)), ((0, -.12, .25), (.145, .15, .15)), ((0, -.17, .33), (.11, .115, .12)), ((.062, .085, .12), (.055, .05, .055)), ((-.062, .085, .12), (.055, .05, .055)), ((0, 0, -.01), (.15, .15, .05))], .011, 7, 'mantle'); o.data.materials.append(m); o.parent = B; s.mantle = o
        ew, dk, hl = mat('ew', '#fff6dc', .1, coat=1), mat('pu', '#120a10', .05, coat=1), mat('hl', '#ffffff', .2, emit=1.5); s.eyes, s.lids = [], []
        for q in (1, -1):
            E = empty((q * .064, .115, .135), B); E.rotation_euler.z = -q * .22; ball(.050, (0, 0, 0), ew, E, seg=32); P = empty(parent=E); ball((.030, .014, .030), (0, .040, 0), dk, P, seg=24); ball(.008, (.010, .0535, .013), hl, P, seg=12); s.eyes.append(P)
            l = ball(.0545, (0, 0, 0), m, E, seg=32); bm = bmesh.new(); bm.from_mesh(l.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y > 1e-4], context='VERTS'); bm.to_mesh(l.data); bm.free(); s.lids.append(l)
        s.mouth = tube([(-.03, .136, .062), (0, .142, .052), (.03, .136, .062)], .0055, mat('om', '#4a120c', .5), B, [.6, 1, .6]); s.cu, s.su = [], []
        for i in range(8):
            cu = bpy.data.curves.new('tent', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 1; cu.bevel_resolution = 5; cu.use_fill_caps = True; sp = cu.splines.new('POLY'); sp.points.add(n - 1); sp.use_smooth = True; cu.materials.append(m)
            a = bpy.data.objects.new('tent', cu); bpy.context.collection.objects.link(a); a.parent = s.root; s.cu.append(cu); s.su.append([ball((1, 1, .5), (0, 0, 0), sm, s.root, seg=12) for _ in range((n - 3) * 2)])
        s.look(); s.lid(0)
    def look(s, x=0, z=0):
        for e in s.eyes: e.rotation_euler = (.5 * z, 0, -.6 * x)
    def lid(s, k):   # 0 open, .45 sly, 1 closed
        for l in s.lids: l.rotation_euler.x = -(.25 + 1.45 * k)
    def arm(s, i, yaw, p0, p1, curl=0, L=.62, wv=.25, t=0, sp=3.0, floor=True, r0=.046, base=None):
        """Arm i leaves the body at angle yaw and bends from pitch p0 to p1; wv is a travelling wave. floor keeps it above z = 0."""
        n = s.n; d = L / (n - 1); pos = Vector(base or (.085 * math.cos(yaw), .085 * math.sin(yaw), .095))
        for k in range(n):
            u = k / (n - 1); r = r0 * (1 - u) ** .8 + .006; y = yaw + curl * u ** 1.6 + wv * u * math.sin(t * sp - u * 4.2 + i * 1.7); q = lerp(p0, p1, ease(u * 1.15))
            if floor and pos.z < r * .9: pos.z = r * .9; q = max(q, 0)
            s.cu[i].splines[0].points[k].co = (*pos, 1); s.cu[i].splines[0].points[k].radius = r; dn = Vector((math.sin(q) * math.cos(y), math.sin(q) * math.sin(y), -math.cos(q))); sd = Vector((-math.sin(y), math.cos(y), 0))
            if 1 <= k < n - 2:
                for j, o in enumerate(s.su[i][(k - 1) * 2:k * 2]): w = (dn + sd * (.55 if j else -.55)).normalized(); o.location = pos + w * r * .96; o.scale = (r * .36,) * 3; o.rotation_euler = w.to_track_quat('Z', 'Y').to_euler()
            pos = pos + Vector((math.cos(y) * math.cos(q), math.sin(y) * math.cos(q), math.sin(q))) * d
    def crawl(s, t, sp=5.0, amp=1.0, L=.62):
        """Tiptoe walk towards +Y in its own space."""
        s.body.location.z = .17 + .018 * math.sin(t * sp * 2)
        for i in range(8):
            a = pi / 8 + i * pi / 4; w = math.sin(t * sp + i * 2.4); l = max(0, math.cos(t * sp + i * 2.4)); s.arm(i, a + .22 * w * amp * (1 if math.cos(a) < 0 else -1), .45 + .5 * l * amp, -1.35 + .5 * l * amp, .9 * (1 if i % 2 else -1), L, .12, t, base=(.085 * math.cos(a), .085 * math.sin(a), .155))
    def rest(s, t, L=.62):
        s.body.location.z = .10 + .006 * math.sin(t * 2)
        for i in range(8): s.arm(i, pi / 8 + i * pi / 4, .35, -.6, 1.7 if i % 2 else -1.5, L, .25, t, 1.6)
    def swim(s, t, sp=5.0, L=.62):
        k = .5 + .5 * math.sin(t * sp); s.body.location.z = .10
        for i in range(8): s.arm(i, pi / 8 + i * pi / 4, lerp(-.25, -.95, k), -1.50 + .25 * (1 - k), .3, L, .25, t, 4, floor=False)
        s.mantle.scale = (1 - .05 * k, 1 - .05 * k, 1 + .05 * k)
    def at(s, x, y, z=0, yaw=0, rx=0, ry=0): s.root.location = (x, y, z); s.root.rotation_euler = (rx, ry, yaw)
def inky(**k): return Octo(**k)
def blotchy(**k): return Octo('#c79ad8', '#5d3a86', **k)
# ---------- aquarium ----------
FC = ['#ffb52e', '#ff6f3c', '#3fa7ff', '#ffe14a', '#f45ba0']
def fish(col, s=.10, parent=None):
    g = empty(parent=parent, name='fish'); m = mat('fish', col, .3, coat=.5); ball((.28 * s, .9 * s, .5 * s), (0, 0, 0), m, g, seg=20); ball((.06 * s, .38 * s, .45 * s), (0, -1.05 * s, 0), m, g, seg=12); ball((.05 * s, .3 * s, .3 * s), (0, -.1 * s, .5 * s), m, g, seg=10)
    [ball(.10 * s, (q * .2 * s, .55 * s, .12 * s), mat('fe', '#0c0c12', .1, coat=1), g, seg=10) for q in (1, -1)]; ball((.285 * s, .10 * s, .49 * s), (0, .12 * s, 0), mat('fs', '#ffffff', .4), g, seg=16); return g
def school(F, t, b, v=.35):
    x0, x1, y0, y1, z0, z1 = b
    for i, o in enumerate(F):
        R = random.Random(i * 7); d = 1 if i % 2 else -1; w = x1 - x0; o.location = ((R.random() * w + d * v * R.uniform(.7, 1.3) * t) % w + x0, R.uniform(y0, y1), R.uniform(z0, z1) + .04 * math.sin(t * 2 + i)); o.rotation_euler = (0, 0, -d * pi / 2 + .18 * math.sin(t * 9 + i))
def weed(loc, h=.6, seed=0):
    R = random.Random(seed); m = mat('weed', '#2fa060', .5, vary=.3, sss=.2)
    for j in range(5): tube([(loc[0] + R.uniform(-.08, .08) + .05 * math.sin(k * 1.6 + j), loc[1] + R.uniform(-.06, .06), loc[2] + h * R.uniform(.7, 1) * k / 4) for k in range(5)], .013, m, None, [1, 1.2, 1, .8, .3])
def rocks(pts, seed=1, col='#6f7f8c'):
    R = random.Random(seed); m = caustic(mat('rk', col, .9, bump=1, bump_scale=6, vary=.3), .28)
    for x, y, z, r in pts: o = ball((r * R.uniform(.9, 1.3), r, r * R.uniform(.6, .9)), (x, y, z), m, rot=(0, 0, R.uniform(0, 3)), seg=32); d = o.modifiers.new('d', 'DISPLACE'); tx = bpy.data.textures.new('rt', 'CLOUDS'); tx.noise_scale = r * .6; d.texture = tx; d.strength = r * .4
def tank(x=0, w=2.6, z0=.75, z1=1.95, y0=0, y1=1.15, lit=1.0, fishn=5, seed=1):
    """Glass front at y0. Returns the fish and the two lid halves (the right one is the loose one)."""
    fr = mat('frame', '#1b2733', .35, .6); ym, zm = (y0 + y1) / 2, (z0 + z1) / 2; box((w + .16, y1 - y0 + .1, z0), (x, ym, z0 / 2), mat('cab', '#24465c', .6, vary=.05)); [box((w + .2, .08, h), (x, y0 - .03, z), fr, bevel=.01) for z, h in ((z0, .09), (z1 + .03, .06))]; [box((.07, .08, z1 - z0), (x + q * (w / 2 + .05), y0 - .03, zm), fr) for q in (1, -1)]; [box((.05, y1 - y0, z1 - z0), (x + q * (w / 2 + .05), ym, zm), mat('tside', '#1f7fb0', .5)) for q in (1, -1)]
    box((w, .05, z1 - z0), (x, y1, zm), caustic(mat('tback', '#1a86c4', .7, emit=.10), .5 * lit, col='#8fe0ff')); box((w, y1 - y0, .08), (x, ym, z0 + .04), caustic(mat('sand', '#f2dfae', .9, bump=.5, bump_scale=60, vary=.1), .5 * lit)); g = box((w, .012, z1 - z0), (x, y0, zm), pane(.975)); g.visible_shadow = False
    area((x, ym, z1 + .02), (x, ym, z0), min(w, 1.0), 75 * lit, '#d2f4ff'); R = random.Random(seed); [weed((x + R.uniform(-.45, .45) * w, y1 - .15, z0 + .06), .7, seed + i) for i in range(3)]; rocks([(x - w * .36, y1 - .3, z0 + .12, .2), (x + w * .40, y1 - .25, z0 + .1, .17)], seed)
    lm = mat('lid', '#3a4c5a', .4, .5); L = [box((w / 2 + .05, y1 - y0 + .1, .035), (x + q * w / 4, ym, z1 + .08), lm, bevel=.01) for q in (-1, 1)]; return [fish(FC[(i + seed) % 5], R.uniform(.05, .08)) for i in range(fishn)], L
def hall(day=False, hole=None, side=True):
    world('#8cc4e6' if day else '#16395e', .5 if day else .55); CAU.clear(); fl = tiles('floor', *(('#8fb4c4', '#9cc0cf') if day else ('#3d6f8c', '#467b98')))
    if hole: lathe([(hole, -.3), (hole, -.02), (hole * 1.12, 0), (14, 0)], fl, seg=96)
    else: box((26, 24, .1), (0, -6, -.05), fl)
    box((26, .2, 4.5), (0, 1.35, 2.25), mat('wall', '#2f6f8f' if day else '#1f4f70', .8, vary=.06, bump_scale=2)); box((26, .22, .12), (0, 1.3, 3.1), mat('stripe', '#ffb52e', .5, emit=.2)); F = []
    for i, x in enumerate((-6.4, -3.3, 3.3, 6.4) if side else ()): f, _ = tank(x, 2.1, .9, 2.0, .25, 1.2, .9, 4, 3 + i); F.append((f, (x - .9, x + .9, .5, 1.0, 1.15, 1.8)))
    if day: area((0, -4, 4.2), (0, 0, .5), 7, 330, '#fff4e0')
    else: area((-4, -5, 4), (0, -.5, .3), 3, 190, '#8fc8ff'); area((4.5, -2.5, 3.2), (0, -1.2, .2), 2, 120, '#ffc98a')
    return F
def life(F, t):
    flow(t); [school(f, t, b) for f, b in F]
MAIN = (-1.15, 1.15, .45, .95, 1.1, 1.75)
def scene(day=True, one=False, lit=None, fishn=4, **k):
    F = hall(day, **k); f, L = tank(lit=lit or (1.0 if day else 1.1), fishn=fishn); F.append((f, MAIN)); return F, L, (None if one else inky()), blotchy()
def ajar(L): L[1].rotation_euler.y = -.12; L[1].location.z += .075
def plate(s, x, z=.52, y=-.06): box((.62, .03, .20), (x, y, z), mat('pl', '#fdf6e3', .5), bevel=.02); o = text(s, .125, (x, y - .022, z), mat('pt', '#1b2a3a', .5)); o.data.offset = 0; o.data.bevel_depth = .0045
def heart(s):
    m = mat('heart', '#ff2f4a', .25, coat=.8, emit=.9); g = empty(); o = blob([((.2 * s, 0, .14 * s), (.27 * s, .2 * s, .27 * s)), ((-.2 * s, 0, .14 * s), (.27 * s, .2 * s, .27 * s)), ((0, 0, -.08 * s), (.27 * s, .18 * s, .22 * s)), ((0, 0, -.26 * s), (.14 * s, .13 * s, .2 * s))], .045 * s, 14, 'heart'); o.data.materials.append(m); o.parent = g; return g
def blinkk(t, *b): return max([0] + [1 - abs(t - x) / .1 for x in b])
# ---------- shots ----------
def s_hook():
    F = hall(); f, L = tank(lit=1.2); F.append((f, MAIN)); ajar(L); o = inky(sc=1.15); pt((.9, -3.6, .9), 26, '#ffd9b0', .3); cam = Cam(30, 3.5)
    def f(t, D):
        life(F, t); y = -.9 - .47 * (t - .12 * math.sin(t * 5)); lk = math.sin(t * 2.3); o.at(.05 * math.sin(t * 2.5), y, 0, pi + .12 * math.sin(t * 2.5)); o.crawl(t); o.look(lk, .1); o.lid(.42 * (1 - blinkk(t, 1.6)) + blinkk(t, 1.6)); o.body.rotation_euler = (.06 * math.sin(t * 10), 0, .35 * lk); e = ease(t / D); cam.put(lerp((.75, -3.9, .34), (-.30, -3.95, .30), e), lerp((0, -1.2, .52), (0, -2.4, .34), e), (0, y - .1, .3), .012, t)
    return f
def s_hearts():
    """Three hearts, no bones, and a plan."""
    F = hall(); f, L = tank(); F.append((f, MAIN)); o = inky(sc=1.15); o.at(0, -2.3, 0, pi); pt((.9, -3.8, 1.0), 26, '#ffd9b0', .3); H = [heart(.20) for _ in range(3)]; cam = Cam(36, 4)
    def f(t, D):
        life(F, t); o.crawl(t * .5, 3, amp=.4); o.lid(.5 if t > 1.9 else .15 + .8 * blinkk(t, 1.35)); o.look(0 if t < 1.9 else .6 * math.sin((t - 1.9) * 5), .1)
        for i, h in enumerate(H): k = ease((t - .12 - i * .17) / .2) * (1 + .16 * math.sin(t * 9 + i) ** 4) * (1 - ease((t - 1.0) / .2)); h.scale = (max(.001, k),) * 3; h.location = ((i - 1) * .27, -2.42, .82 + .07 * (i == 1) + .02 * math.sin(t * 3 + i))
        w = ease((t - 1.0) / .2) * (1 - ease((t - 1.8) / .2)); o.body.rotation_euler = (0, .35 * math.sin(t * 10) * w, .25 * math.sin(t * 7) * w); o.body.scale = (1 + .22 * math.sin(t * 13) * w, 1, 1 - .2 * math.sin(t * 13) * w); cam.put(lerp((.25, -4.35, .62), (.05, -3.75, .55), ease(t / D)), (0, -2.3, .50), (0, -2.4, .4), .01, t)
    return f
def s_room():
    F, L, a, b = scene(True, lit=1.1); look = [dict(shirt='#f2b134', hair='#3a2418', skin='#e0a882', scale=.62), dict(shirt='#e4572e', hair='#1a1210', skin='#7a4a2c', style='curly', scale=.56), dict(shirt='#5aa9a0', hair='#8a4a2a', skin='#f0c6a4', style='long')]; K = [person(**k) for k in look]; cam = Cam(30)
    for p, q in zip(K, ((-.95, -1.0, 0), (.55, -.95, 0), (1.35, -1.25, 0))): stand(p); p['root'].location = q
    box((2.9, .06, .46), (0, 1.1, 2.62), mat('sg', '#0f3550', .5), bevel=.03); text('NEW ZEALAND', .27, (0, 1.05, 2.62), mat('sgt', '#ffe14a', .5, emit=1.2))
    def f(t, D):
        life(F, t); a.at(-.35, .35, .83, pi + .2); a.rest(t); a.look(.3 * math.sin(t * 2)); b.at(.5, .5, .83, pi - .2); b.rest(t + 2); arm(K[0], 1, 1.7 + .12 * math.sin(t * 8), .1, .15); K[1]['root'].location.z = .09 * abs(math.sin(t * 7)); arm(K[1], 0, 2.7, .3, .2); arm(K[1], 1, 2.7, .3, .2); e = ease(t / D); cam.put(lerp((1.2, -6.9, 1.9), (.25, -4.9, 1.5), e), lerp((0, 0, 1.55), (0, 0, 1.45), e), None, .02, t)
    return f
def s_pair():
    """Roommates. Inky waves; Blotchy does not."""
    F, L, a, b = scene(); plate('INKY', -.52); plate('BLOTCHY', .52); cam = Cam(36)
    def f(t, D):
        life(F, t); a.at(-.50, .32, .83, pi); b.at(.52, .36, .83, pi + .1); a.rest(t); b.rest(t + 1.3); w = ease((t - 1.7) / .3); a.arm(1, 2.1 - .9 * w, lerp(.35, .9, w), lerp(-.6, 1.3, w), .5 * math.sin(t * 9) * w, .62, .2, t); a.look(-.9 * ease((t - .8) / .2) + .9 * ease((t - 1.6) / .2)); a.lid(blinkk(t, 1.5)); b.look(.9 * ease((t - 2.9) / .2)); b.lid(.25 + .75 * blinkk(t, 3.6)); e = ease(t / D); cam.put(lerp((-.50, -2.5, 1.35), (.0, -3.55, 1.42), e), lerp((-.42, 0, 1.12), (.02, 0, 1.13), e), None, .008, t)
    return f
def s_lid():
    F, L, a, b = scene(False); ajar(L); pt((.15, .5, 2.02), 5, '#ffe9b0', .03); g = box((1.1, .02, .016), (.72, -.085, 2.062), mat('gl', '#fff0b8', .5, emit=6)); g.rotation_euler.y = -.06; cam = Cam(34, 6)
    def f(t, D):
        life(F, t); k = ease((t - .5) / 1.3); a.at(.45, .30, lerp(.83, 1.20, k), pi); a.swim(t, 4) if k > .05 else a.rest(t); a.look(0, lerp(0, 1.0, ease(t / .5))); a.lid(.42 * ease((t - 2.3) / .2)); b.at(-.62, .45, .83, pi + .15); b.rest(t); b.lid(.85); e = ease(t / D); cam.put(lerp((.9, -2.5, 2.25), (.62, -1.75, 1.95), e), lerp((.35, 0, 1.55), (.50, .1, 1.75), e), (.5, .1, 1.8), .008, t)
    return f
def s_beak():
    """His skin turns to jelly, and the one hard part shows."""
    F = hall(); f, L = tank(lit=1.2); F.append((f, MAIN)); o = inky(sc=1.2); o.at(0, -2.3, 0, pi); pt((1.1, -3.9, 1.2), 30, '#ffe2c0', .3); mx = see_through(o.skin, o.p.outputs[0], 0, (1, .80, .72, 1)); g = mat('bk', '#2a1a14', .2, coat=1); B = empty((0, .035, .05), o.body); ball((.030, .045, .022), (0, 0, .010), g, B, (-.35, 0, 0)); cyl(.022, .05, (0, .045, -.002), g, .002, B, (-1.9, 0, 0)); ball((.026, .035, .015), (0, 0, -.016), g, B); rg = _torus(.085, .007, (0, .14, .05), mat('rg', '#ffe14a', .4, emit=5), o.body, (pi / 2, 0, 0)); cam = Cam(38, 5)
    def f(t, D):
        life(F, t); o.crawl(t * .5, 3, amp=.3); k = ease((t - 2.1) / .4) * (1 - ease((t - 4.15) / .25)); mx.inputs[0].default_value = .80 * k; B.scale = (max(.001, k) * 1.25,) * 3; o.mouth.hide_render = k > .3; q = ease((t - 3.2) / .25) * (1 - ease((t - 4.1) / .2)); rg.scale = (max(.001, q * (1 + .08 * math.sin(t * 8))),) * 3; o.look(.5 * ease((t - .2) / .2) * (1 - ease((t - 1.5) / .2)), .9 * ease((t - .2) / .2) * (1 - ease((t - 1.5) / .2)) - .9 * k); o.lid(.45 * ease((t - 1.0) / .2) * (1 - ease((t - 1.9) / .2)) + .5 * blinkk(t, 1.75)); e = ease((t - .6) / 2.2); cam.put(lerp((.25, -4.0, .70), (.12, -3.35, .52), e), lerp((0, -2.3, .50), (0, -2.35, .44), e), (0, -2.5, .42), .006, t)
    return f
def s_squeeze():
    """He pours himself through a gap as tall as two fingers."""
    F, L, a, b = scene(False); L[1].location.z += .10; pt((.4, -1.3, 2.7), 30, '#ffd9a8', .3); cam = Cam(36, 6); ed = L[1].location.z
    def f(t, D):
        life(F, t); b.at(-.62, .45, .83, pi + .15); b.rest(t); b.look(.9, .8); k = ease((t - .55) / 1.55); th = 1 - .72 * math.sin(pi * min(1, max(0, (k - .05) / .9))); a.at(.55, lerp(.28, -.30, k), lerp(1.36, 2.02, ease(k * 2.2 + .0)) - .12 * ease((k - .75) / .25), pi); a.body.scale = (1 + .55 * (1 - th), 1.15, th); a.body.location.z = .03 + .04 * th
        for i in range(8):
            an = pi / 8 + i * pi / 4; bx = .085 * math.cos(an)
            if math.sin(an) > 0: a.arm(i, pi / 2 + (an - pi / 2) * .84, lerp(.3, 0, k), lerp(.1, -1.25, ease(t / .5)), .5 if i % 2 else -.5, .62, .18, t, 4, floor=False, base=(bx, .06, .05), r0=.04)
            else: a.arm(i, an, lerp(-.9, -.1, ease((k - .5) / .5)), lerp(-1.3, -.05, ease((k - .4) / .5)), .4, .62, .15, t, 3, floor=False, base=(bx, -.06, .05), r0=.04)
        a.look(.3 * math.sin(t * 3)); a.lid(.1 + .5 * math.sin(pi * k)); L[1].location.z = ed + .02 * math.sin(pi * k); e = ease(t / D); cam.put(lerp((1.25, -2.2, 2.45), (.75, -1.75, 2.25), e), lerp((.5, 0, 1.95), (.55, -.15, 2.0), e), (.55, -.2, 2.05), .008, t)
    return f
def s_climb():
    """Down the front of the glass, suckers first."""
    F, L, a, b = scene(False); ajar(L); pt((-.9, -2.2, 1.7), 34, '#ffd9a8', .3); cam = Cam(32, 6)
    def f(t, D):
        life(F, t); b.at(-.62, .30, .83, pi - .5); b.rest(t); b.look(-.9, .3); z = lerp(1.75, .55, t / D * .8 - .05 * math.sin(t * 9)); a.root.location = (.45, -.02, z); a.root.rotation_euler = (pi / 2, pi + .1 * math.sin(t * 8), 0); a.body.location.z = .12
        for i in range(8): an = pi / 8 + i * pi / 4; w = math.sin(t * 8 + i * 2.4); a.arm(i, an + .2 * w, .3 + .3 * max(0, w), -.9, .8 if i % 2 else -.8, .66, .15, t, 5)
        a.look(0, .2); a.lid(.25); cam.put(lerp((1.35, -2.1, 1.75), (1.0, -2.3, .85), ease(t / D)), (.25, 0, z * .8 + .2), (.45, -.2, z), .01, t)
    return f
def trail(pts, m):
    R = random.Random(4); return [(cyl(R.uniform(.022, .045), .003, (x + q * R.uniform(.08, .24), y + R.uniform(-.05, .05), .002), m), i) for i, (x, y) in enumerate(pts) for q in (1, -1)]
def path(k): return (.55 - 1.0 * k + .22 * math.sin(k * 7), -.35 - 2.5 * k)
def drain_at(x, y): cyl(.10, .006, (x, y, .003), mat('dh', '#05080c', .9)); _torus(.105, .014, (x, y, .006), mat('dr', '#c9d2d8', .25, .9))
def s_floor():
    """From above: eight feet of tiles, and a dotted line behind him."""
    F, L, a, b = scene(False); W = trail([path(i / 24) for i in range(25)], mat('wet', '#a8e4ff', .04, coat=1, emit=.25)); drain_at(*path(1.06)); pt((-1.5, -2.5, 2.3), 60, '#ffd9a8', .4); cam = Cam(28)
    def f(t, D):
        life(F, t); k = min(.93, .10 + .83 * t / D); x, y = path(k); x2, y2 = path(k + .02); a.at(x, y, 0, math.atan2(y2 - y, x2 - x) - pi / 2); a.crawl(t, 7); [setattr(o, 'hide_render', i / 24 > k - .05) for o, i in W]; b.at(.3, .25, .83, pi); b.rest(t); cam.put(lerp((.95, -2.75, 3.5), (.45, -3.9, 2.9), ease(t / D)), lerp((.15, -1.0, 0), (-.05, -1.9, 0), ease(t / D)), None, .012, t)
    return f
def s_drain():
    F = hall(hole=.10); o = inky(); pt((.9, -1.3, 1.1), 40, '#ffd9a8', .25); pt((-1.0, -.6, .9), 34, '#7fd0ff', .3); cyl(.10, 1.2, (0, 0, -.9), mat('dk', '#0a1218', .7)); _torus(.115, .016, (0, 0, .004), mat('dr', '#c9d2d8', .25, .9)); g = empty((.36, .12, .012)); cyl(.105, .012, (0, 0, 0), mat('gr', '#aab6be', .3, .9), parent=g); boxes([((.014, .15, .004), (-.06 + i * .03, 0, .008)) for i in range(5)], mat('gs', '#141c22', .8), g); trail([(.05 * math.sin(i), .25 + i * .09) for i in range(9)], mat('wet', '#a8e4ff', .04, coat=1, emit=.25)); cam = Cam(36, 5)
    def f(t, D):
        life(F, t); k = ease((t - 1.15) / 1.5); th = ease((t - .95) / .7); o.at(0, .48 * (1 - ease(t / .9)), -.62 * k, pi)
        if t < .9: o.crawl(t, 7)
        else:
            o.body.location.z = lerp(.17, .22, th); rb = lerp(.085, .045, th)
            for i in range(8): an = pi / 8 + i * pi / 4; lg = i % 2; o.arm(i, an, lerp(.45, .25 if lg else -1.2, th), lerp(-1.35, -.9 if lg else -1.55, th), .5 if lg else .1, .61 * (1 - .55 * ease((k - .3) / .7)), .12 * (1 - .5 * th), t, 5, floor=bool(lg) and k < .25, r0=lerp(.046, .026, th), base=(rb * math.cos(an), rb * math.sin(an), lerp(.155, .12, th)))
        sq = lerp(1, .54, ease((k - .08) / .45)); o.body.scale = (sq, sq, 1 + .75 * (1 - sq)); o.body.rotation_euler.z = .3 * math.sin(t * 9) * th * (1 - k); o.look(0 if t > .9 else .5 * math.sin(t * 6), -.6 if t < 1.6 else .3); o.lid(blinkk(t, 1.75)); e = ease(t / D); cam.put(lerp((.75, -1.75, .85), (.35, -1.15, .95), e), lerp((0, .1, .25), (0, 0, .06), e), (0, 0, .15), .006, t)
    return f
def s_pipe():
    """Water slide. The pipe runs past; he and the camera stay put."""
    world('#06121c', .4); CAU.clear(); R_ = .36; cyl(R_, 60, (0, 22, 0), mat('pv', '#3f8fa8', .22, coat=.6, bump=.5, bump_scale=7, vary=.25), rot=(pi / 2, 0, 0)); rg = [_torus(R_ - .005, .022, (0, 0, 0), mat('rng', '#ffd34a', .4) if i % 4 == 0 else mat('rn2', '#1d5266', .4), None, (pi / 2, 0, 0)) for i in range(26)]; wm = mat('wat', '#bff0ff', .05, coat=1, emit=.12); dr = [ball((.008, .035, .008), (0, 0, 0), wm, seg=8) for i in range(70)]; o = inky(sc=.92); cyl(.345, .1, (0, 24, 0), mat('end', '#9fe6ff', emit=7), rot=(pi / 2, 0, 0)); pt((0, -.75, .2), 13, '#fff0d8', .1); pt((0, 1.6, .2), 14, '#8fe0ff', .1); cam = Cam(19); box((.40, 60, .02), (0, 22, -.305), caustic(mat('wt', '#7fdcf5', .05, coat=1), .5, 9))
    def f(t, D):
        v = 9.0; CAU[0].inputs['Location'].default_value = (0, -v * t, 0)
        for i, r in enumerate(rg): r.location.y = (i + v * t) % 26 - 3
        for q, d in enumerate(dr): d.location = (.30 * math.cos(q * 2.4), (q * .37 + v * .6 * t) % 9 - 1.2, .30 * math.sin(q * 2.4)); d.scale.y = 1 + 2 * (q % 2)
        sw = .5 * math.sin(t * 3.1); o.root.location = (.10 * math.sin(sw), .35, -.15 + .01 * math.sin(t * 17)); o.root.rotation_euler = (0, sw * .7, pi); o.body.location.z = .09; o.body.scale = (.92, .92, .86)
        for i in range(8):
            an = pi / 8 + i * pi / 4; up = i in (0, 3); o.arm(i, (pi / 2 - .9 if i == 0 else pi / 2 + .9) if up else -pi / 2 + (an - 1.5 * pi) * .35, 1.0 if up else .05, 1.35 if up else -.05, .3 * math.sin(t * 13 + i), .36 if up else .6, .35, t, 12, floor=False, r0=.038)
        o.look(); o.lid(blinkk(t, 1.2, 2.9)); cam.put((.04 * math.sin(t * 2), -.60, .10), (.02 * math.sin(t * 3), .6, .03), None, .03, t * 4, roll=.35 * sw)
    return f
def ocean(bright=1.0, floor=-1.6):
    sky('#1d9ad6', '#0f6fb4', '#0a4f92', 1.0 * bright); CAU.clear(); m = caustic(mat('sb', '#d9cfa0', .95, bump=.8, bump_scale=3, vary=.2), .6, 1.1); haze(m, rgb('#0f6fb4'), .11); box((90, 90, .2), (0, 20, floor - .1), m); sun((.35, .15, 0), 3.6, '#dff6ff', .02); R = random.Random(2); rm = bpy.data.materials.new('ray'); rm.use_nodes = True; em = rm.node_tree.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = rgb('#d8f5ff'); em.inputs[1].default_value = 1.3; see_through(rm, em.outputs[0], .972)
    for _ in range(9): cyl(R.uniform(.5, 1.0), 16, (R.uniform(-7, 7), R.uniform(3, 12), 4), rm, R.uniform(.15, .3), rot=(0, .25, 0)).visible_shadow = False
def s_sea():
    """Out of the pipe like a cork."""
    ocean(); rocks([(-1.25, .5, -.9, .95), (-1.9, -.2, -1.2, .7), (-1.1, 1.3, -.3, .8), (2.6, 3.5, -1.5, .8), (-.6, -.3, -1.55, .35)], 3, '#5f7680'); c = lathe([(.22, -1), (.22, .55), (.27, .55), (.27, -1)], mat('pp', '#8fa3ab', .5, .3, bump=.4)); c.location = (-.72, .25, .15); c.rotation_euler = (0, pi / 2 - .1, 0); cyl(.215, .05, (-.45, .25, .12), mat('in', '#020608', .9), rot=(0, pi / 2 - .1, 0)); o = inky(sc=.9); F = [fish(FC[i % 5], .09) for i in range(14)]; bm = mat('bub', '#eafaff', .05, coat=1, emit=.35); B = []
    for i in range(46): r = random.Random(i); B.append((ball(r.uniform(.012, .035), (0, 0, 0), bm, seg=12), r.uniform(.6, 2.2), r.uniform(-.5, .5), r.uniform(-.3, .5), r.uniform(0, .5)))
    [weed((1.4 + i * .5, 1.5 + i * .4, -1.6), 1.2, i) for i in range(4)]; cam = Cam(30)
    def f(t, D):
        flow(t); school(F, t, (-4, 6, 2.0, 5, -.8, 1.6), .7); k = max(0, t - .18); o.root.location = (-.60 + 1.75 * (1 - math.exp(-k * 2.1)), .2, .12 + .28 * ease(k / 2)); o.root.rotation_euler = (0, -lerp(pi / 2, .5, ease((k - .6) / 1.3)), pi); o.swim(t, 7, .6); e = max(.02, ease(k / .12)); q = .45 + .55 * ease(k / .4); o.root.scale = (.9 * q * e, .9 * q * e, .9 * (1.3 - .3 * ease(k / .4)) * e); o.look(0, .3)
        for b, vx, vy, vz, d in B: q = t - .15 - d; b.hide_render = q < 0; q = max(0, q); b.location = (-.42 + vx * (1 - math.exp(-q * 2)), .25 + vy * q, .1 + vz * q + .25 * q * q)
        cam.put(lerp((.35, -2.7, .25), (.70, -3.0, .35), ease(t / D)), lerp((-.05, .2, .10), (.55, .2, .30), ease(t / 1.4)), None, .03, t)
    return f
def keeper(i): p = person(shirt='#1fa39a', pants='#2b3a4a', hair=('#3a2418', '#c8752c')[i], skin=('#c98a62', '#f0c6a4')[i], style=('short', 'bun')[i], face='wow', collar='#ffffff', glasses=i == 0); lids(p); stand(p); return p
def s_tracks():
    """Morning. Two keepers, one dotted line on the floor."""
    F, L, a, b = scene(True, True); ajar(L); trail([path(i / 24) for i in range(25)], mat('wet2', '#1f6f96', .05, coat=1)); drain_at(*path(1.06)); K = [keeper(0), keeper(1)]; K[0]['root'].location = (1.15, -1.3, 0); K[1]['root'].location = (-1.2, -.75, 0); cam = Cam(30)
    def f(t, D):
        life(F, t); b.at(-.2, .3, .83, pi); b.rest(t); b.look(.5 * math.sin(t * 2), -.5); b.lid(.3); k = ease(t / 1.6)
        for i, p in enumerate(K): p['root'].rotation_euler.z = (1.9, -2.1)[i] + (.5, -.4)[i] * k; p['body'].rotation_euler.x = -.35 - .08 * math.sin(t * 2 + i); p['head'].rotation_euler = (-.35, 0, (.35, -.35)[i] * math.sin(k * 3)); blink_p(p, t, (.7 + i * .5, 2.4))
        arm(K[0], 0, 1.25 * ease((t - .5) / .25), .1, .15); [arm(K[1], i, 2.5 * ease((t - 1.3) / .25), .25, 2.1) for i in (0, 1)]; cam.put(lerp((.5, -5.0, 2.7), (-.35, -4.3, 2.5), ease(t / D)), lerp((0, -.5, .85), (-.1, -1.0, .75), ease(t / D)), None, .02, t)
    return f
def s_search():
    """From down in the drain: two worried faces and a torch."""
    world('#9fc4d6', .5); CAU.clear(); lathe([(.30, -3), (.30, 0), (.34, .03), (6, .03)], mat('dw', '#1a3038', .25, coat=.5, bump=.8, bump_scale=9, vary=.3), seg=96); [_torus(.298, .012, (0, 0, -.35 - i * .45), mat('dr2', '#4a6a74', .3, .5)) for i in range(5)]; K = [keeper(0), keeper(1)]; box((8, 8, .1), (0, 0, 4.2), mat('ceil', '#e9f2f4', .8, emit=.5)); area((1.5, -1, 3.9), (0, 0, 1), 1.5, 90, '#fff4e0'); tl = empty(); cyl(.045, .24, (0, 0, .1), mat('th', '#f2b134', .4), parent=tl); cyl(.06, .03, (0, 0, -.03), mat('tg', '#fff6d0', .2, emit=9), parent=tl); pt((0, 0, -.35), 2.2, '#dff0ff', .2); cam = Cam(24)
    def f(t, D):
        for i, p in enumerate(K): s = (-1, 1)[i]; p['root'].rotation_euler = (-1.9, 0, (0, pi)[i]); p['root'].location = (.03 * s, s * 1.36, 1.10 + .03 * math.sin(t * 2 + i) - .10 * ease(t / 1.2)); p['head'].rotation_euler = (-.10, 0, .35 * math.sin(t * 2.2 + i * 2)); blink_p(p, t, (.6 + i * .7, 2.2)); arm(p, 0, 1.0, .5, .6); arm(p, 1, 1.0, .5, .6)
        tl.location = (.24 * math.cos(t * 1.3), .10 * math.sin(t * 2), .34); tl.rotation_euler = (.3 * math.sin(t * 2), .4 * math.cos(t * 1.3), 0); cam.put((.03, -.02, -1.05 - .25 * ease(t / D)), (0, 0, .5), None, .02, t, roll=.1 * math.sin(t))
    return f
def s_stayed():
    F, L, a, b = scene(True, True); plate('BLOTCHY', 0); cam = Cam(40)
    def f(t, D):
        life(F, t); b.at(0, .32, .83, pi); b.rest(t); b.look(-.8 * ease((t - .75) / .12) + 1.6 * ease((t - 1.15) / .12) - .8 * ease((t - 1.6) / .12)); b.lid(.35 + .65 * blinkk(t, 1.95)); w = ease((t - .9) / .25) * (1 - ease((t - 1.8) / .2)); [b.arm(i, y, lerp(.35, .7, w), lerp(-.6, .5, w), (.6 if i else -.6) * w, .60, .15, t) for i, y in ((0, .35), (3, pi - .35))]; b.body.location.z -= .02 * w; cam.put((0, lerp(-2.6, -2.1, ease(t / D)), 1.18), (0, .2, 1.05), None, .006, t)
    return f
def s_free():
    """Out at sea, with company."""
    ocean(1.15, -3.5); o = inky(); F = [fish(FC[i % 5], .09) for i in range(26)]; rocks([(-3, 4, -3.3, 1.2), (3, 5, -3.4, 1.5)], 2); area((0, -3, 2.5), (0, 0, 0), 2, 130, '#fff0da'); cam = Cam(30)
    def f(t, D):
        flow(t)
        for i, q in enumerate(F): a = i * 2.4 + t * .8; r = 1 + .25 * (i % 3); q.location = (1.5 * r * math.cos(a), 1.1 * r * math.sin(a) + 1.45, -1.0 + i * .085 + .1 * math.sin(t + i)); q.rotation_euler.z = a
        z = -.55 + .32 * t; o.at(.05 * math.sin(t), 0, z + .05 * math.sin(t * 5), pi + .5 * math.sin(t * 1.2), 0, .12 * math.sin(t * 2)); o.swim(t, 5, .66); w = ease((t - 1.1) / .25); o.arm(0, .25, lerp(-.5, .8, w), lerp(-1.4, 1.3, w), .5 * math.sin(t * 10) * w, .6, .2, t, floor=False); o.lid(blinkk(t, .9)); cam.put((.4 - .2 * t, -2.6, z - .05), (0, 0, z + .12), None, .02, t)
    return f
def s_cta():
    """Night again. Blotchy looks at the lid."""
    F, L, a, b = scene(False, True); pt((.3, .4, 2.0), 3, '#ffe9b0', .03); lz = L[1].location.z; cam = Cam(33, 7)
    def f(t, D):
        life(F, t); up = ease((t - 1.5) / .9); b.at(.5, .32, lerp(.83, 1.36, up), pi); b.swim(t, 4) if up > .05 else b.rest(t); b.look(0, ease((t - .8) / .2) * (1 - ease((t - 3.2) / .15))); b.lid(.35 * (1 - ease((t - .8) / .2)) + .45 * ease((t - 3.3) / .2) + .6 * blinkk(t, .55)); h = ease((t - 2.5) / .5)
        if up > .6: k = ease((up - .6) / .4); [b.arm(i, y, lerp(-.3, 1.2, k), lerp(-1, 1.5, k), 0, .5, .1, t, 4, floor=False) for i, y in ((0, .45), (3, pi - .45))]
        L[1].location.z = lz + .11 * h; L[1].rotation_euler.y = -.06 * h; e = ease(t / D); cam.put(lerp((.3, -2.9, 1.5), (.55, -2.35, 1.85), e), lerp((.25, .2, 1.25), (.5, .2, 1.70), e), (.5, .2, 1.5), .006, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
