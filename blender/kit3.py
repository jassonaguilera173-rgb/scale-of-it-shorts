"""Shared pieces for week 2: a painted globe, soft dust veils, trails, checker floors, star skies, the robot vacuum and the bath toys. Metres."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from kit2 import *
from kit2 import _ss, _mix
from people import *
from people import _torus
from kit import _new as new_
from island import Sea, inst, palm, fern, protos, rock_m
pi = math.pi
DAY, GOLD, NIGHT = ('#1f6fd6', '#6fb3f0', '#dcefff'), ('#4f86d0', '#ffc98a', '#ffe3b8'), ('#050a1e', '#0e1c44', '#24386e')
LANDF = os.environ.get('LAND', os.path.expanduser('~/.cache/land/land.json'))

_area0 = area
def area(*a, **k): o = _area0(*a, **k); o.visible_glossy = False; return o      # no white squares reflected in shiny things
def em(m, v, c=None):
    p = m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Strength'].default_value = v
    if c: p.inputs['Emission Color'].default_value = rgb(c)
def expo(v): bpy.context.scene.view_settings.exposure = v
def pt(loc, e, col, r=.3, parent=None): l = bpy.data.lights.new('pt', 'POINT'); l.energy = e; l.color = rgb(col)[:3]; l.shadow_soft_size = r; o = bpy.data.objects.new('pt', l); bpy.context.collection.objects.link(o); o.location = loc; o.parent = parent; return o
def spot(loc, at, e, col, ang=.7, r=.08):
    l = bpy.data.lights.new('spot', 'SPOT'); l.energy = e; l.color = rgb(col)[:3]; l.spot_size = ang; l.spot_blend = .5; l.shadow_soft_size = r; o = bpy.data.objects.new('spot', l); bpy.context.collection.objects.link(o); aim(o, loc, at); return o
def aim(o, loc, at): o.location = loc; o.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()

def stars(base='#02040c', k=1.0, glow='#0c1a3c', scale=120, size=.085):
    """Full starry sky with a faint blue glow low down. Returns the background node (input 1 = brightness)."""
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new
    out = N('ShaderNodeOutputWorld'); bg = N('ShaderNodeBackground'); L(bg.outputs[0], out.inputs[0]); tc = N('ShaderNodeTexCoord'); vo = N('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = scale; L(tc.outputs['Generated'], vo.inputs['Vector'])
    r = N('ShaderNodeMapRange'); r.inputs[1].default_value = 0; r.inputs[2].default_value = size; r.inputs[3].default_value = 1; r.inputs[4].default_value = 0; L(vo.outputs['Distance'], r.inputs[0]); se = N('ShaderNodeSeparateColor'); L(vo.outputs['Color'], se.inputs[0]); pw = N('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 4; L(se.outputs[0], pw.inputs[0]); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L(r.outputs[0], mu.inputs[0]); L(pw.outputs[0], mu.inputs[1]); m2 = N('ShaderNodeMath'); m2.operation = 'MULTIPLY'; m2.inputs[1].default_value = 16; L(mu.outputs[0], m2.inputs[0])
    sp = N('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'], sp.inputs[0]); cr = N('ShaderNodeValToRGB'); L(sp.outputs[2], cr.inputs[0]); e = cr.color_ramp.elements; e[0].position = .0; e[0].color = rgb(glow); e[1].position = .55; e[1].color = rgb(base)
    nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 2.2; nz.inputs['Detail'].default_value = 7; L(tc.outputs['Generated'], nz.inputs['Vector']); mr = N('ShaderNodeMapRange'); mr.inputs[1].default_value = .5; mr.inputs[2].default_value = .8; mr.inputs[4].default_value = .16; L(nz.outputs[0], mr.inputs[0])
    ad = N('ShaderNodeVectorMath'); ad.operation = 'ADD'; L(cr.outputs[0], ad.inputs[0]); a2 = N('ShaderNodeMath'); a2.operation = 'ADD'; L(m2.outputs[0], a2.inputs[0]); a2.inputs[1].default_value = 0; cb = N('ShaderNodeCombineXYZ'); [L(a2.outputs[0], cb.inputs[i]) for i in range(3)]; L(cb.outputs[0], ad.inputs[1])
    a3 = N('ShaderNodeVectorMath'); a3.operation = 'ADD'; c3 = N('ShaderNodeCombineXYZ'); mm = [N('ShaderNodeMath') for _ in range(3)]
    for i, q in enumerate((.35, .45, 1.0)): mm[i].operation = 'MULTIPLY'; mm[i].inputs[1].default_value = q; L(mr.outputs[0], mm[i].inputs[0]); L(mm[i].outputs[0], c3.inputs[i])
    L(ad.outputs[0], a3.inputs[0]); L(c3.outputs[0], a3.inputs[1]); L(a3.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = k; return bg

def checker(name, a, b, scale=2, rough=.25, coat=.4):
    m, nt, p = new_(name); g = nt.nodes.new('ShaderNodeNewGeometry'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (.013, .013, .31); c = nt.nodes.new('ShaderNodeTexChecker'); c.inputs['Color1'].default_value = rgb(a); c.inputs['Color2'].default_value = rgb(b); c.inputs['Scale'].default_value = scale; nt.links.new(g.outputs['Position'], mp.inputs[0]); nt.links.new(mp.outputs[0], c.inputs[0]); nt.links.new(c.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = rough; p.inputs['Coat Weight'].default_value = coat; return m

def veil(loc, size, col='#f0c070', alpha=.6, scale=2.0, stretch=(1, 1), rot=(pi / 2, 0, 0), emit=.35, parent=None, lo=.42, detail=6):
    """A soft drifting sheet of dust or mist: a plane that is see-through except for noise. Returns object, mapping node (move Location), strength input."""
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.scale = (size[0], size[1], 1); o.parent = parent; o.visible_shadow = False
    m = bpy.data.materials.new('veil'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new; out = N('ShaderNodeOutputMaterial'); mx = N('ShaderNodeMixShader'); tr = N('ShaderNodeBsdfTransparent'); df = N('ShaderNodeBsdfDiffuse'); df.inputs[0].default_value = rgb(col); e = N('ShaderNodeEmission'); e.inputs[0].default_value = rgb(col); e.inputs[1].default_value = emit; ad = N('ShaderNodeAddShader'); L(df.outputs[0], ad.inputs[0]); L(e.outputs[0], ad.inputs[1])
    tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (stretch[0], stretch[1], 1); L(tc.outputs['Object'], mp.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = detail; L(mp.outputs[0], n.inputs['Vector']); r = N('ShaderNodeMapRange'); r.inputs[1].default_value = lo; r.inputs[2].default_value = lo + .28; L(n.outputs[0], r.inputs[0])
    ln = N('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; L(tc.outputs['Object'], ln.inputs[0]); f = N('ShaderNodeMapRange'); f.interpolation_type = 'SMOOTHSTEP'; f.inputs[1].default_value = .12; f.inputs[2].default_value = .49; f.inputs[3].default_value = 1; f.inputs[4].default_value = 0; L(ln.outputs['Value'], f.inputs[0]); a = N('ShaderNodeMath'); a.operation = 'MULTIPLY'; L(r.outputs[0], a.inputs[0]); L(f.outputs[0], a.inputs[1]); b = N('ShaderNodeMath'); b.operation = 'MULTIPLY'; L(a.outputs[0], b.inputs[0]); b.inputs[1].default_value = alpha; L(b.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(ad.outputs[0], mx.inputs[2]); L(mx.outputs[0], out.inputs[0]); o.data.materials.append(m); return o, mp, b.inputs[1]

def nosh(o): o.visible_shadow = False; return o
def soft(col, alpha=.5, emit=.3):
    """Smoke-like material for balls: clear at the rim, fuller in the middle."""
    m = bpy.data.materials.new('soft'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new; out = N('ShaderNodeOutputMaterial'); mx = N('ShaderNodeMixShader'); tr = N('ShaderNodeBsdfTransparent'); df = N('ShaderNodeBsdfDiffuse'); df.inputs[0].default_value = rgb(col); e = N('ShaderNodeEmission'); e.inputs[0].default_value = rgb(col); e.inputs[1].default_value = emit; ad = N('ShaderNodeAddShader'); L(df.outputs[0], ad.inputs[0]); L(e.outputs[0], ad.inputs[1])
    g = N('ShaderNodeNewGeometry'); d = N('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; L(g.outputs['Normal'], d.inputs[0]); L(g.outputs['Incoming'], d.inputs[1]); p = N('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = 2.2; a = N('ShaderNodeMath'); a.operation = 'ABSOLUTE'; L(d.outputs['Value'], a.inputs[0]); L(a.outputs[0], p.inputs[0]); q = N('ShaderNodeMath'); q.operation = 'MULTIPLY'; q.inputs[1].default_value = alpha; L(p.outputs[0], q.inputs[0]); b = N('ShaderNodeMath'); b.operation = 'SUBTRACT'; b.inputs[0].default_value = 1; L(g.outputs['Backfacing'], b.inputs[1]); z = N('ShaderNodeMath'); z.operation = 'MULTIPLY'; L(q.outputs[0], z.inputs[0]); L(b.outputs[0], z.inputs[1]); L(z.outputs[0], mx.inputs[0]); L(tr.outputs[0], mx.inputs[1]); L(ad.outputs[0], mx.inputs[2]); L(mx.outputs[0], out.inputs[0]); return m

class Trail:
    """Flat ribbon along points, revealed up to fraction k."""
    def __init__(s, pts, w, m, parent=None, z=0):
        P = np.array([tuple(p) + ((z,) if len(p) == 2 else ()) for p in pts], 'f'); d = np.gradient(P, axis=0); nr = np.stack([-d[:, 1], d[:, 0], 0 * d[:, 0]], 1); nr /= np.maximum(np.linalg.norm(nr, axis=1, keepdims=True), 1e-9); s.A = np.stack([P - nr * w / 2, P + nr * w / 2], 1); s.n = len(P); s.A[..., 2] += np.linspace(0, .003, s.n)[:, None]
        me = bpy.data.meshes.new('trail'); me.from_pydata(s.A.reshape(-1, 3).tolist(), [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(s.n - 1)]); me.materials.append(m); s.me = me; s.o = bpy.data.objects.new('trail', me); bpy.context.collection.objects.link(s.o); s.o.parent = parent; s.P = P
    def put(s, k):
        u = max(0, min(1, k)) * (s.n - 1); i = int(u); f = u - i; B = s.A.copy(); j = min(s.n - 1, i + 1); tip = s.A[i] * (1 - f) + s.A[j] * f; B[j:] = tip; s.me.vertices.foreach_set('co', B.ravel()); s.me.update(); a = s.P[max(0, min(i, s.n - 2))]; b = s.P[min(s.n - 1, max(0, min(i, s.n - 2)) + 1)]; q = s.P[i] * (1 - f) + s.P[j] * f; return Vector(q.tolist()), math.atan2(float(b[1] - a[1]), float(b[0] - a[0]))

_MASK = {}
def landmask(w=2048):
    """Boolean land map, row 0 = north pole, column 0 = 180 W."""
    if w in _MASK: return _MASK[w]
    from PIL import Image, ImageDraw
    im = Image.new('L', (w, w // 2), 0); d = ImageDraw.Draw(im)
    for ft in json.load(open(LANDF))['features']:
        q = ft['geometry']
        for p in ([q['coordinates']] if q['type'] == 'Polygon' else q['coordinates']): d.polygon([((x + 180) / 360 * w, (90 - y) / 180 * w / 2) for x, y in p[0]], fill=255)
    _MASK[w] = np.array(im) > 0; return _MASK[w]

def geo(lon, lat, r=1.0): a, b = math.radians(lon), math.radians(lat); return Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))) * r
def globe(r=1.0, rough=.35, coat=.4, clouds=0, dirty=None, ocean='#1565b8', polar=True, parent=None, metal=0.0):
    """Earth with real coastlines. dirty=(lon, lat, radius): a dusty patch; returns root, material dict (dirt radius input under 'dirt')."""
    w = 2048; M = landmask(w)[:, ::-1]; h = w // 2; lat = np.linspace(90, -90, h)[:, None] * np.ones((1, w)); rs = np.random.default_rng(2); nz = np.zeros((h, w))
    from PIL import Image
    for k, a in ((16, .5), (48, .3), (160, .2)): nz += a * np.array(Image.fromarray((rs.random((k // 2, k)) * 255).astype('uint8')).resize((w, h), Image.BICUBIC), 'f') / 255
    A = np.abs(lat) + (nz - .5) * 26; lon = -(np.arange(w) / w * 360 - 180)[None, :] * np.ones((h, 1)); C = np.zeros((h, w, 4), 'f'); C[..., 3] = 1; col = lambda c: np.array(rgb(c)[:3], 'f')
    C[..., :3] = col(ocean) * (.85 + .3 * nz[..., None]); dry = ((A > 14) & (A < 36)) & ((lon > -20) & (lon < 75) & (lat > 8) | (lon > 112) & (lat < 0) | (lon < -95) & (lat > 20)); L = np.where((A > 62)[..., None] & (np.abs(lat) > 58)[..., None], col('#eef4f8'), np.where(dry[..., None], col('#e0b566'), np.where((A < 14)[..., None], col('#3f9440'), col('#6fae4c')))); C[..., :3] = np.where(M[..., None], L * (.8 + .4 * nz[..., None]), C[..., :3])
    if polar: C[..., :3] = np.where((A > 78)[..., None], col('#f4f9fd'), C[..., :3])
    im = bpy.data.images.new('earthmap', w, h, float_buffer=True); im.colorspace_settings.name = 'Linear Rec.709'; im.pixels.foreach_set(C[::-1].ravel()); im.pack() if False else None
    g = empty(parent=parent, name='globe'); m, nt, p = new_('earth'); N = nt.nodes.new; Lk = nt.links.new; tc = N('ShaderNodeTexCoord'); t = N('ShaderNodeTexEnvironment'); t.image = im; Lk(tc.outputs['Object'], t.inputs[0]); p.inputs['Roughness'].default_value = rough; p.inputs['Coat Weight'].default_value = coat; p.inputs['Coat Roughness'].default_value = .03; p.inputs['Metallic'].default_value = metal; out = dict(mat=m, p=p)
    if dirty:
        d = N('ShaderNodeVectorMath'); d.operation = 'DISTANCE'; Lk(tc.outputs['Object'], d.inputs[0]); d.inputs[1].default_value = geo(dirty[0], dirty[1], r); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 6 / r; n.inputs['Detail'].default_value = 6; Lk(tc.outputs['Object'], n.inputs['Vector']); a = N('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; Lk(n.outputs[0], a.inputs[0]); a.inputs[1].default_value = .35 * r; Lk(d.outputs['Value'], a.inputs[2]); q = N('ShaderNodeMapRange'); q.inputs[1].default_value = dirty[2]; q.inputs[2].default_value = dirty[2] + .04 * r; q.inputs[3].default_value = 1; q.inputs[4].default_value = 0; Lk(a.outputs[0], q.inputs[0]); mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; Lk(q.outputs[0], mx.inputs[0]); Lk(t.outputs[0], mx.inputs[6]); cr = N('ShaderNodeValToRGB'); Lk(n.outputs[0], cr.inputs[0]); cr.color_ramp.elements[0].position = .35; cr.color_ramp.elements[0].color = rgb('#6b5238'); cr.color_ramp.elements[1].position = .65; cr.color_ramp.elements[1].color = rgb('#a98b62'); Lk(cr.outputs[0], mx.inputs[7]); Lk(mx.outputs[2], p.inputs['Base Color']); rr = N('ShaderNodeMapRange'); rr.inputs[3].default_value = rough; rr.inputs[4].default_value = .95; Lk(q.outputs[0], rr.inputs[0]); Lk(rr.outputs[0], p.inputs['Roughness']); cw = N('ShaderNodeMapRange'); cw.inputs[3].default_value = coat; cw.inputs[4].default_value = 0; Lk(q.outputs[0], cw.inputs[0]); Lk(cw.outputs[0], p.inputs['Coat Weight']); out['dirt'] = q.inputs[1]; out['dirt2'] = q.inputs[2]
    else: Lk(t.outputs[0], p.inputs['Base Color'])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=192, ring_count=96); o = bpy.context.object; o.scale = (r,) * 3; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(m); o.parent = g; bpy.ops.object.shade_smooth(); out['ball'] = o
    if clouds:
        cm = mat('cl', '#ffffff', .9, sss=.3); R = random.Random(5)
        for i in range(clouds):
            n = geo(R.uniform(-180, 180), R.uniform(-65, 65)); q = empty(n * r * 1.03, g); q.rotation_mode = 'QUATERNION'; q.rotation_quaternion = n.to_track_quat('Z', 'Y'); [ball((R.uniform(.03, .07) * r, R.uniform(.02, .04) * r, .012 * r), (R.uniform(-.07, .07) * r, R.uniform(-.03, .03) * r, 0), cm, q, seg=14) for _ in range(4)]
    return g, out

# ---------- the robot vacuum ----------
def arcpatch(r, a0, a1, z0, z1, m, parent=None, n=40, bulge=.0):
    vs, fs = [], []; K = 8
    for i in range(n + 1):
        u = i / n; a = lerp(a0, a1, u); q = (abs(2 * u - 1)) ** 6; zz0, zz1 = z0 + (z1 - z0) * .22 * q, z1 - (z1 - z0) * .22 * q
        for j in range(K + 1): v = j / K; rr = r + bulge * math.sin(pi * v) * (1 - q); vs.append((rr * math.sin(a), -rr * math.cos(a), lerp(zz0, zz1, v)))
    for i in range(n):
        for j in range(K): k = i * (K + 1) + j; fs.append((k, k + K + 1, k + K + 2, k + 1))
    me = bpy.data.meshes.new('patch'); me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new('patch', me); bpy.context.collection.objects.link(o); o.parent = parent; [setattr(p, 'use_smooth', True) for p in me.polygons]; return o

def robot(size=.17, parent=None, glow='#5ff2ff', lightup=5):
    """Round robot vacuum facing -Y with two light-up eyes. size = radius in metres. Use eyes(rb, ...) each frame."""
    root = empty(parent=parent, name='robot'); g = empty(parent=root, name='rbody'); root.scale = (size,) * 3; W = mat('rwhite', '#f6f4ee', .22, coat=.8); T = mat('rcoral', '#ff6b4a', .3, coat=.6); K = mat('rblack', '#0b0e14', .08, coat=1); G = mat('rgrey', '#3a4350', .5)
    lathe([(0, .10), (.86, .10), (.95, .15), (.985, .24), (1.0, .42), (.99, .66), (.95, .80), (.86, .90), (.70, .945), (0, .955)], W, parent=g, seg=96); lathe([(.96, .14), (1.035, .17), (1.05, .215), (1.035, .26), (.98, .28)], G, parent=g, seg=96); lathe([(.60, .945), (.66, .965), (.74, .955), (.78, .925)], T, parent=g, seg=96)
    lathe([(0, 1.10), (.20, 1.10), (.27, 1.075), (.29, 1.03), (.29, .94)], T, parent=g); lathe([(.292, .98), (.298, 1.0), (.292, 1.03)], K, parent=g); bt = mat('rbtn', '#7dff9a', .3, emit=2.5); cyl(.10, .03, (0, -.44, .955), bt, parent=g); _torus(.135, .012, (0, -.44, .955), G, g)
    arcpatch(1.006, -.80, .80, .33, .84, K, g, bulge=.035); lm = mat('reye', glow, .2, emit=lightup); ey, hp = [], []
    for s in (1, -1):
        a = s * .34; e = empty((1.045 * math.sin(a), -1.045 * math.cos(a), .585), g, 'reye'); e.rotation_euler.z = a; ball((.115, .022, .165), (0, 0, 0), lm, e, seg=32); ball((.03, .012, .04), (.035, -.02, .07), mat('rspark', '#ffffff', .2, emit=9), e, seg=12); ey.append(e)
        h = empty((1.05 * math.sin(a), -1.05 * math.cos(a), .56), g, 'rhappy'); h.rotation_euler.z = a; tube([(-.13, .01, -.04), (-.07, 0, .06), (0, -.008, .09), (.07, 0, .06), (.13, .01, -.04)], .032, lm, h); hp.append(h)
    br = []
    for s in (1, -1):
        b = empty((s * .78, -.70, .05), g, 'brush'); [tube([(0, 0, .02), (.20 * math.cos(q), .20 * math.sin(q), .0), (.40 * math.cos(q + .25), .40 * math.sin(q + .25), -.03)], .022, T, b) for q in (0, 2.1, 4.2)]; cyl(.07, .06, (0, 0, .03), G, parent=b); br.append(b)
    [cyl(.14, .10, (s * .55, 0, .10), K, parent=g, rot=(0, pi / 2, 0)) for s in (1, -1)]
    return dict(root=root, body=g, eyes=ey, happy=hp, brush=br, glow=lm, btn=bt, base=[Vector(e.location) for e in ey])
def eyes(rb, t, mood='o', size=1.0, look=(0, 0), blinks=(), squint=1.0, tilt=0):
    """mood: 'o' round eyes, 'n' happy arcs, '-' none. look: sideways and up, about -1..1."""
    k = max([max(0, 1 - abs(t - b) / .10) for b in blinks] + [0])
    for e, h, b, s in zip(rb['eyes'], rb['happy'], rb['base'], (1, -1)):
        o = mood == 'o'; e.scale = (size, 1, max(.06, size * squint * (1 - k))) if o else (.001,) * 3; h.scale = (1, 1, 1) if mood == 'n' else (.001,) * 3; a = s * .34 + .13 * look[0]; e.location = (1.045 * math.sin(a), -1.045 * math.cos(a), .585 + .07 * look[1]); e.rotation_euler = (0, s * tilt, a)
    for i, b in enumerate(rb['brush']): b.rotation_euler.z = (1, -1)[i] * t * 17
def drive(rb, t, amp=1.0): rb['body'].location.z = .012 * amp * abs(math.sin(t * 19)); rb['body'].rotation_euler = (.012 * amp * math.sin(t * 13), .012 * amp * math.sin(t * 17), 0)

# ---------- bath toys ----------
def rduck(col='#ffc81e', parent=None, m=None):
    """Rubber duck facing -Y, about .3 m long here, waterline at z = 0. Returns root, body material."""
    g = empty(parent=parent, name='rduck'); m = m or mat('rubber', col, .28, coat=.5, sss=.25)
    b = blob([((0, .0, .035), (.105, .135, .078)), ((0, .09, .075), (.07, .07, .05)), ((0, .145, .115), (.035, .04, .03)), ((0, -.07, .09), (.068, .068, .07)), ((0, -.075, .185), (.078, .08, .076))], .006, 6, 'duck'); b.data.materials.append(m); b.parent = g
    for s in (1, -1): w = blob([((s * .098, .02, .065), (.022, .07, .042)), ((s * .100, .075, .088), (.016, .035, .022))], .005, 4, 'wing'); w.data.materials.append(m); w.parent = g; ball((.013, .010, .020), (s * .036, -.143, .205), mat('deye', '#0a0a0c', .06, coat=1), g, seg=20, rot=(0, 0, s * .4)); ball(.0045, (s * .034 + .004, -.152, .213), mat('dspk', '#ffffff', .2, emit=2), g, seg=8)
    O = mat('dbill', '#ff7a1a', .3, coat=.5); bl = blob([((0, -.155, .172), (.036, .030, .010)), ((0, -.165, .180), (.026, .026, .009)), ((0, -.158, .160), (.028, .024, .007))], .0035, 3, 'bill'); bl.data.materials.append(O); bl.parent = g; return g, m
def rfrog(parent=None):
    g = empty(parent=parent, name='rfrog'); m = mat('frog', '#3fb54a', .28, coat=.5, sss=.2); b = blob([((0, .02, .05), (.11, .125, .07)), ((0, -.06, .09), (.095, .085, .065)), ((.05, -.06, .15), (.036, .036, .036)), ((-.05, -.06, .15), (.036, .036, .036)), ((.11, .06, .045), (.05, .075, .045)), ((-.11, .06, .045), (.05, .075, .045)), ((.10, -.07, .025), (.03, .045, .03)), ((-.10, -.07, .025), (.03, .045, .03))], .006, 5, 'frog'); b.data.materials.append(m); b.parent = g
    for s in (1, -1): ball((.024, .018, .026), (s * .05, -.085, .160), mat('few', '#ffffff', .15, coat=1), g, seg=20); ball((.013, .010, .016), (s * .05, -.100, .161), mat('deye', '#0a0a0c', .06, coat=1), g, seg=16)
    tube([(-.055, -.128, .085), (-.03, -.142, .070), (0, -.147, .066), (.03, -.142, .070), (.055, -.128, .085)], .004, mat('fmouth', '#1d5a26', .5), g); return g
def rturtle(parent=None):
    g = empty(parent=parent, name='rturtle'); m = mat('turt', '#2f8fe0', .28, coat=.5, sss=.2); d = mat('shell', '#1a5fb0', .3, coat=.5); s_ = blob([((0, .02, .055), (.115, .13, .075))], .006, 3, 'shell'); s_.data.materials.append(d); s_.parent = g; b = blob([((0, -.15, .085), (.052, .055, .05)), ((0, -.10, .05), (.04, .05, .03)), ((.11, -.06, .02), (.055, .035, .015)), ((-.11, -.06, .02), (.055, .035, .015)), ((.10, .11, .02), (.045, .035, .015)), ((-.10, .11, .02), (.045, .035, .015)), ((0, .01, .025), (.125, .14, .025))], .006, 5, 'turt'); b.data.materials.append(m); b.parent = g
    for x, y in ((0, .02), (.055, -.025), (-.055, -.025), (.055, .07), (-.055, .07)): z = .055 + .077 * math.sqrt(max(0, 1 - (x / .117) ** 2 - ((y - .02) / .132) ** 2)); ball((.026, .026, .006), (x, y, z), m, g, seg=14, rot=(-(y - .02) * 5, x * 6, 0))
    for s in (1, -1): ball((.011, .009, .016), (s * .026, -.192, .10), mat('deye', '#0a0a0c', .06, coat=1), g, seg=16)
    return g
def rbeaver(parent=None):
    g = empty(parent=parent, name='rbeaver'); m = mat('beav', '#d8402e', .28, coat=.5, sss=.2); b = blob([((0, .02, .05), (.10, .13, .075)), ((0, -.09, .12), (.075, .075, .07)), ((0, -.145, .105), (.042, .035, .032)), ((.055, -.07, .185), (.02, .016, .022)), ((-.055, -.07, .185), (.02, .016, .022)), ((.085, -.08, .03), (.028, .045, .028)), ((-.085, -.08, .03), (.028, .045, .028))], .006, 5, 'beav'); b.data.materials.append(m); b.parent = g; ball((.055, .10, .012), (0, .20, .06), mat('btail', '#8f2418', .4, coat=.4, bump=.6, bump_scale=60), g, rot=(.35, 0, 0)); ball((.015, .011, .011), (0, -.178, .118), mat('deye', '#0a0a0c', .06, coat=1), g, seg=14); box((.026, .006, .026), (0, -.172, .078), mat('tooth', '#ffffff', .3), parent=g, bevel=.003)
    for s in (1, -1): ball((.011, .009, .016), (s * .034, -.152, .148), mat('deye', '#0a0a0c', .06, coat=1), g, seg=16)
    return g

# ---------- added for the telegraph story ----------
class Aurora:
    """Curtains of northern lights. bands: (distance, height, base z, x offset, phase). put(t) makes them sway; level(k) dims them."""
    def __init__(s, bands=((240, 95, 26, 0, 0), (300, 130, 40, 60, 2), (210, 70, 18, -70, 4)), low='#3dff9a', high='#ff3a5a', k=1.5, span=520, n=120):
        s.B = []; s.k = k
        for j, (d, h, z0, dx, ph) in enumerate(bands):
            us = np.linspace(-1, 1, n); X = dx + us * span / 2; me = bpy.data.meshes.new('aur'); me.from_pydata([(0, 0, 0)] * (2 * n), [], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)]); uv = me.uv_layers.new(name='UV'); c = []
            for i in range(n - 1): c += [(us[i], 0), (us[i + 1], 0), (us[i + 1], 1), (us[i], 1)]
            uv.data.foreach_set('uv', np.array(c, 'f').ravel()); o = bpy.data.objects.new('aur', me); bpy.context.collection.objects.link(o); o.visible_shadow = False
            m = bpy.data.materials.new('aur'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new; out = N('ShaderNodeOutputMaterial'); ad = N('ShaderNodeAddShader'); tr = N('ShaderNodeBsdfTransparent'); e = N('ShaderNodeEmission'); L(tr.outputs[0], ad.inputs[0]); L(e.outputs[0], ad.inputs[1]); L(ad.outputs[0], out.inputs[0])
            tc = N('ShaderNodeUVMap'); sp = N('ShaderNodeSeparateXYZ'); L(tc.outputs[0], sp.inputs[0]); r = N('ShaderNodeValToRGB'); L(sp.outputs[1], r.inputs[0]); E = r.color_ramp.elements; E[0].position = 0; E[0].color = (0, 0, 0, 1); E[1].position = 1; E[1].color = (0, 0, 0, 1); g, h_ = rgb(low), rgb(high)
            for p, col, q in ((.06, g, .9), (.14, g, 1), (.34, tuple(g[i] * .45 + h_[i] * .55 for i in range(3)), .65), (.62, h_, .42)): x = E.new(p); x.color = (*(v * q for v in col[:3]), 1)
            mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (16, .25, 1); L(tc.outputs[0], mp.inputs[0]); nz = N('ShaderNodeTexNoise'); nz.inputs['Detail'].default_value = 4; nz.inputs['Scale'].default_value = 1.6; L(mp.outputs[0], nz.inputs['Vector']); mr = N('ShaderNodeMapRange'); mr.inputs[1].default_value = .36; mr.inputs[2].default_value = .68; mr.inputs[3].default_value = .12; L(nz.outputs[0], mr.inputs[0]); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L(mr.outputs[0], mu.inputs[0]); mu.inputs[1].default_value = k; L(r.outputs[0], e.inputs[0]); L(mu.outputs[0], e.inputs[1]); me.materials.append(m); s.B.append((me, mp, mu, X, us, d, h, z0, ph))
    def put(s, t, k=None):
        for me, mp, mu, X, us, d, h, z0, ph in s.B:
            y = d + 26 * np.sin(us * 7 + ph + .55 * t) + 11 * np.sin(us * 17 - .8 * t + ph); z = z0 + 9 * np.sin(us * 5 + ph - .4 * t); H = h * (.8 + .25 * np.sin(us * 9 + ph * 2 + .9 * t)); P = np.concatenate([np.stack([X, y, z], 1), np.stack([X + 6 * np.sin(us * 4 + ph), y + 8, z + H], 1)]); me.vertices.foreach_set('co', P.astype('f').ravel()); me.update(); mp.inputs['Location'].default_value = (.16 * t + ph, .05 * t, 0)
            if k is not None: mu.inputs[1].default_value = s.k * k
def faceto(g, lon, lat, turn=0):
    """Turn a globe so that this place looks at a camera on the -Y side."""
    from mathutils import Quaternion
    g.rotation_mode = 'QUATERNION'; g.rotation_quaternion = Quaternion((1, 0, 0), math.radians(lat)) @ Quaternion((0, 0, 1), -pi / 2 - math.radians(lon) + turn)
def pine(h=6, col='#2f5f3a', snow=False):
    g = empty(name='pine'); cyl(h * .03, h * .3, (0, 0, h * .12), mat('bark', '#4a3524', .9, bump=.6), parent=g); m = mat('pine' + col, col, .85, bump=1, bump_scale=4, vary=.4); R = random.Random(2)
    for i in range(5): z = h * (.18 + .155 * i); r = h * (.20 - .034 * i); o = lathe([(0, z + h * .24), (r * .45, z + h * .12), (r, z), (r * .6, z + h * .02), (0, z + h * .03)], m, parent=g, seg=36); [setattr(v, 'co', Vector((v.co.x * (1 + .16 * math.sin(math.atan2(v.co.y, v.co.x) * 9 + i)), v.co.y * (1 + .16 * math.sin(math.atan2(v.co.y, v.co.x) * 9 + i)), v.co.z))) for v in o.data.vertices]
    return g
def brim(p, col='#8a5a34', band='#3a2418', r=.27):
    """Wide felt hat on a person's head."""
    m = mat('felt' + col, col, .9, sheen=.4, bump=.3, bump_scale=50); g = empty((0, -.01, .265), p['head'], 'hat'); g.rotation_euler.x = -.06; o = lathe([(0, .17), (.07, .175), (.125, .15), (.145, .03), (.16, .0), (r * .8, -.008), (r, .012), (r, .004), (r * .8, -.018), (.15, -.012)], m, parent=g, seg=48); cyl(.150, .035, (0, 0, .03), mat('hband', band, .7), .146, g); return g
def hold(p, i, o, up, bend, out=0, twist=0, tilt=0, y=.0, z=-.30):
    """Arm pose with an object kept level in the hand (body upright)."""
    arm(p, i, up, out, bend, twist); o.parent = p['elbows'][i]; o.location = (0, y, z); o.rotation_euler = (-(up + bend) + tilt, 0, 0)
def zap(m, n=7, r=.010):
    """A jagged spark; returns a function put(a, b, seed) that redraws it, or hides it when a is None."""
    cu = bpy.data.curves.new('zap', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 1; sp = cu.splines.new('POLY'); sp.points.add(n - 1); cu.materials.append(m); o = bpy.data.objects.new('zap', cu); bpy.context.collection.objects.link(o); nosh(o)
    def put(a, b=None, seed=0, amp=.18):
        o.hide_render = a is None
        if a is None: return
        a, b = Vector(a), Vector(b); R = random.Random(seed); l = (b - a).length
        for i, q in enumerate(sp.points): u = i / (n - 1); w = amp * l * (0 < i < n - 1); q.co = (*(a.lerp(b, u) + Vector((R.uniform(-w, w), R.uniform(-w, w) * .5, R.uniform(-w, w)))), 1); q.radius = 1 - .6 * u
    return put
