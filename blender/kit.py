"""3D story kit for Blender (bpy): materials, a furry cat, a child, houses, a city, a bedroom, a glass of water.
Characters keep one size (cat sits about 1.25 units tall); the world around them is scaled, so fur stays right."""
import bpy, math, random
from mathutils import Vector, noise

def reset(res=(720, 1280), samples=16, fps=24):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'
    c = s.cycles
    c.samples = samples
    c.use_adaptive_sampling = True
    c.adaptive_threshold = 0.05
    c.use_denoising = True
    c.denoiser = 'OPENIMAGEDENOISE'
    c.max_bounces = 6; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.transmission_bounces = 8; c.transparent_max_bounces = 6
    c.denoising_prefilter = 'FAST'
    c.sample_clamp_indirect = 4
    c.blur_glossy = 0.5
    c.caustics_reflective = False
    s.render.use_persistent_data = True
    s.render.resolution_x, s.render.resolution_y = res
    s.render.fps = fps
    s.view_settings.view_transform = 'AgX'
    s.view_settings.look = 'AgX - Punchy'; s.view_settings.exposure = .75
    return s

# ---------- materials ----------
def _new(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    return m, m.node_tree, m.node_tree.nodes['Principled BSDF']

def rgb(h):
    h = h.lstrip('#'); v = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + .055) / 1.055) ** 2.4 if x > .04 else x / 12.92 for x in v) + (1,)

def haze(m, color, density, strength=1.0):
    """Cheap air: fade the surface to `color` with distance from the camera (no slow volume render)."""
    nt = m.node_tree; out = nt.nodes['Material Output']; src = out.inputs[0].links[0].from_socket
    cam = nt.nodes.new('ShaderNodeCameraData'); mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = -density
    ex = nt.nodes.new('ShaderNodeMath'); ex.operation = 'EXPONENT'; em = nt.nodes.new('ShaderNodeEmission')
    em.inputs[0].default_value = color; em.inputs[1].default_value = strength
    mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(cam.outputs['View Distance'], mul.inputs[0]); nt.links.new(mul.outputs[0], ex.inputs[0])
    nt.links.new(ex.outputs[0], mix.inputs[0]); nt.links.new(em.outputs[0], mix.inputs[1]); nt.links.new(src, mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])

def mat(name, color, rough=.6, metal=0, bump=0, bump_scale=30, vary=0, emit=0, sheen=0, coat=0, sss=0):
    m, nt, p = _new(name)
    c = rgb(color) if isinstance(color, str) else color
    p.inputs['Base Color'].default_value = c; p.inputs['Roughness'].default_value = rough; p.inputs['Metallic'].default_value = metal
    p.inputs['Sheen Weight'].default_value = sheen; p.inputs['Coat Weight'].default_value = coat
    if sss:
        p.inputs['Subsurface Weight'].default_value = sss; p.inputs['Subsurface Scale'].default_value = .03
    if emit:
        p.inputs['Emission Color'].default_value = c; p.inputs['Emission Strength'].default_value = emit
    if bump or vary:
        tc = nt.nodes.new('ShaderNodeTexCoord'); n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bump_scale; n.inputs['Detail'].default_value = 5
        nt.links.new(tc.outputs['Object'], n.inputs['Vector'])
        if bump:
            b = nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump; b.inputs['Distance'].default_value = .01
            nt.links.new(n.outputs[0], b.inputs['Height']); nt.links.new(b.outputs[0], p.inputs['Normal'])
        if vary:
            r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[1].position = .7
            r.color_ramp.elements[0].color = tuple(x * (1 - vary) for x in c[:3]) + (1,); r.color_ramp.elements[1].color = tuple(min(1, x * (1 + vary)) for x in c[:3]) + (1,)
            nt.links.new(n.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], p.inputs['Base Color'])
    return m

def glass(name='glass', color='#ffffff', ior=1.45, dispersion=0.0, rough=0):
    m, nt, p = _new(name)
    p.inputs['Base Color'].default_value = rgb(color); p.inputs['Transmission Weight'].default_value = 1
    p.inputs['Roughness'].default_value = rough; p.inputs['IOR'].default_value = ior
    if dispersion: p.inputs['Transmission Dispersion Scale'].default_value = dispersion
    return m

def windows_mat(name, wall, lit='#ffc36b', scale=(14, 30), share=.45, strength=4):
    """Facade with a grid of windows, some lit. Uses object coordinates (metres-like units, same on all buildings)."""
    m, nt, p = _new(name); N = nt.nodes.new; L = nt.links.new
    geo = N('ShaderNodeNewGeometry'); sep = N('ShaderNodeSeparateXYZ'); L(geo.outputs['Position'], sep.inputs[0])
    add = N('ShaderNodeMath'); add.operation = 'ADD'; L(sep.outputs[0], add.inputs[0]); L(sep.outputs[1], add.inputs[1])
    def cell(src, k):
        mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = k; L(src, mu.inputs[0])
        fr = N('ShaderNodeMath'); fr.operation = 'FRACT'; L(mu.outputs[0], fr.inputs[0]); fl = N('ShaderNodeMath'); fl.operation = 'FLOOR'; L(mu.outputs[0], fl.inputs[0])
        a = N('ShaderNodeMath'); a.operation = 'COMPARE'; a.inputs[1].default_value = .5; a.inputs[2].default_value = .3; L(fr.outputs[0], a.inputs[0])
        return a.outputs[0], fl.outputs[0]
    mx, fx = cell(add.outputs[0], scale[0]); mz, fz = cell(sep.outputs[2], scale[1])
    both = N('ShaderNodeMath'); both.operation = 'MULTIPLY'; L(mx, both.inputs[0]); L(mz, both.inputs[1])
    nz = N('ShaderNodeSeparateXYZ'); L(geo.outputs['Normal'], nz.inputs[0]); ab = N('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; L(nz.outputs[2], ab.inputs[0])
    side = N('ShaderNodeMath'); side.operation = 'LESS_THAN'; side.inputs[1].default_value = .5; L(ab.outputs[0], side.inputs[0])
    win = N('ShaderNodeMath'); win.operation = 'MULTIPLY'; L(both.outputs[0], win.inputs[0]); L(side.outputs[0], win.inputs[1])
    comb = N('ShaderNodeCombineXYZ'); L(fx, comb.inputs[0]); L(fz, comb.inputs[1]); wn = N('ShaderNodeTexWhiteNoise'); wn.noise_dimensions = '2D'; L(comb.outputs[0], wn.inputs[0])
    on = N('ShaderNodeMath'); on.operation = 'LESS_THAN'; on.inputs[1].default_value = share; L(wn.outputs[0], on.inputs[0])
    e = N('ShaderNodeMath'); e.operation = 'MULTIPLY'; L(on.outputs[0], e.inputs[0]); L(win.outputs[0], e.inputs[1])
    st = N('ShaderNodeMath'); st.operation = 'MULTIPLY'; st.inputs[1].default_value = strength; L(e.outputs[0], st.inputs[0])
    mix = N('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.inputs[6].default_value = rgb(wall); mix.inputs[7].default_value = (.03, .05, .08, 1); L(win.outputs[0], mix.inputs[0])
    L(mix.outputs[2], p.inputs['Base Color'])
    ro = N('ShaderNodeMapRange'); ro.inputs[3].default_value = .75; ro.inputs[4].default_value = .08; L(win.outputs[0], ro.inputs[0]); L(ro.outputs[0], p.inputs['Roughness'])
    p.inputs['Emission Color'].default_value = rgb(lit); L(st.outputs[0], p.inputs['Emission Strength'])
    return m

# ---------- objects ----------
def _obj(m=None, name=None, parent=None, smooth=False, bevel=0):
    o = bpy.context.object
    if name: o.name = name
    if m: o.data.materials.clear(); o.data.materials.append(m)
    if smooth: bpy.ops.object.shade_smooth()
    if bevel:
        b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = 3; b.limit_method = 'ANGLE'
    if parent: o.parent = parent
    return o

def empty(loc=(0, 0, 0), parent=None, name='rig'):
    o = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(o); o.location = loc; o.parent = parent
    return o

def box(size, loc, m, rot=(0, 0, 0), parent=None, bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); bpy.context.object.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return _obj(m, parent=parent, bevel=bevel)

def boxes(items, m, parent=None):
    """Many boxes [(size, centre)] as one mesh: fast to build and render."""
    vs, fs = [], []
    for (a, b, c), (x, y, z) in items:
        n = len(vs); vs += [(x + i * a / 2, y + j * b / 2, z + l * c / 2) for l in (-1, 1) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        fs += [tuple(n + q for q in f) for f in ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]
    me = bpy.data.meshes.new('boxes'); me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new('boxes', me)
    bpy.context.collection.objects.link(o); o.parent = parent; return o

def ball(r, loc, m, parent=None, rot=(0, 0, 0), seg=48):
    r = (r, r, r) if isinstance(r, (int, float)) else r
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, location=loc, rotation=rot); bpy.context.object.scale = r
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return _obj(m, parent=parent, smooth=True)

def cyl(r, h, loc, m, r2=None, parent=None, rot=(0, 0, 0), smooth=True):
    bpy.ops.mesh.primitive_cone_add(vertices=48, radius1=r, radius2=r if r2 is None else r2, depth=h, location=loc, rotation=rot)
    o = _obj(m, parent=parent)
    if smooth: bpy.ops.object.shade_smooth_by_angle(angle=.7)
    return o

def tube(pts, r, m, parent=None, taper=None):
    cu = bpy.data.curves.new('tube', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 6; cu.resolution_u = 16; cu.use_fill_caps = True
    sp = cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts) - 1)
    for i, (b, q) in enumerate(zip(sp.bezier_points, pts)):
        b.co = q; b.handle_left_type = b.handle_right_type = 'AUTO'; b.radius = taper[i] if taper else 1
    o = bpy.data.objects.new('tube', cu); bpy.context.collection.objects.link(o); o.parent = parent
    if m: cu.materials.append(m)
    return o

def to_mesh(o):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.convert(target='MESH'); return bpy.context.object

def lathe(profile, m, loc=(0, 0, 0), parent=None, seg=64):
    verts, faces, n = [], [], len(profile)
    for i in range(seg):
        a = 2 * math.pi * i / seg
        verts += [(r * math.cos(a), r * math.sin(a), z) for r, z in profile]
    for i in range(seg):
        for j in range(n - 1):
            a, b = i * n + j, ((i + 1) % seg) * n + j
            faces.append((a, b, b + 1, a + 1))
    me = bpy.data.meshes.new('lathe'); me.from_pydata(verts, [], faces); me.update()
    o = bpy.data.objects.new('lathe', me); bpy.context.collection.objects.link(o); o.location = loc; o.parent = parent
    me.materials.append(m)
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=1e-6)
    bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); bpy.ops.object.shade_smooth_by_angle(angle=.8)
    return o

def water_glass(loc, h=.13, parent=None):
    """A drinking glass with water: two real refracting volumes."""
    r = h * .32; t = h * .03
    g = lathe([(0, 0), (r * .85, 0), (r, h), (r - t, h), (r * .85 - t, t * 2.5), (0, t * 2.5)], glass('glassware', '#f6fffd', 1.5), loc, parent)
    k = .78; rw = (r * .85 - t) + (r - r * .85) * k
    w = lathe([(0, t * 2.6), (r * .85 - t * .8, t * 2.6), (rw - t * .05, h * k), (0, h * k)], glass('water', '#eafaff', 1.33), loc, parent)
    return g, w

def blob(parts, voxel, smooth=8, name='blob'):
    """Fuse ellipsoids ((loc),(radii)[,rot]) and raw objects into one smooth skin."""
    objs = []
    for q in parts:
        if isinstance(q, bpy.types.Object): objs.append(q); continue
        objs.append(ball(q[1], q[0], None, rot=q[2] if len(q) > 2 else (0, 0, 0), seg=32))
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    if len(objs) > 1: bpy.ops.object.join()
    o = bpy.context.object; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = voxel
    s = o.modifiers.new('s', 'SMOOTH'); s.factor = .5; s.iterations = smooth
    bpy.ops.object.convert(target='MESH'); o = bpy.context.object; o.name = name; bpy.ops.object.shade_smooth()
    return o

# ---------- fur ----------
def fur(o, count, length, colorf, lenf, density_children=30, seed=1, radius=.0022):
    """Hair on mesh o. colorf(co)->rgb, lenf(co)->0..1 (0 = bald)."""
    me = o.data
    col = me.color_attributes.new('Col', 'BYTE_COLOR', 'CORNER')
    vc = [colorf(v.co) for v in me.vertices]
    for l in me.loops: col.data[l.index].color = tuple(vc[l.vertex_index]) + (1,)
    gd = o.vertex_groups.new(name='den'); gl = o.vertex_groups.new(name='len')
    for v in me.vertices:
        k = lenf(v.co); gd.add([v.index], 1.0 if k > .02 else 0.0, 'REPLACE'); gl.add([v.index], max(k, .02), 'REPLACE')
    def shader(name, rough, root):
        m, nt, p = _new(name); a = nt.nodes.new('ShaderNodeAttribute'); a.attribute_name = 'Col'
        p.inputs['Roughness'].default_value = rough; p.inputs['Sheen Weight'].default_value = .3; p.inputs['Specular IOR Level'].default_value = .3
        if root:   # darker at the roots, brighter at the tips: depth in the coat
            h = nt.nodes.new('ShaderNodeHairInfo'); r = nt.nodes.new('ShaderNodeMapRange'); r.inputs[3].default_value = .45; r.inputs[4].default_value = 1.15
            mu = nt.nodes.new('ShaderNodeVectorMath'); mu.operation = 'SCALE'
            nt.links.new(h.outputs['Intercept'], r.inputs[0]); nt.links.new(r.outputs[0], mu.inputs['Scale']); nt.links.new(a.outputs[0], mu.inputs[0]); nt.links.new(mu.outputs[0], p.inputs['Base Color'])
        else: nt.links.new(a.outputs[0], p.inputs['Base Color'])
        return m
    me.materials.clear(); me.materials.append(shader('skin', .8, False)); me.materials.append(shader('hair', .45, True))
    mod = o.modifiers.new('fur', 'PARTICLE_SYSTEM'); ps = mod.particle_system; st = ps.settings; ps.seed = seed
    st.type = 'HAIR'; st.count = count; st.hair_length = length; st.material = 2; st.hair_step = 4; st.render_step = 4; st.display_step = 3
    st.use_advanced_hair = True
    st.normal_factor = .012; st.object_align_factor = (0, .004, -.014); st.factor_random = .005   # combed down and back
    st.child_type = 'INTERPOLATED'; st.rendered_child_count = density_children; st.child_percent = 1
    st.clump_factor = .35; st.roughness_1 = .008; st.roughness_1_size = .2; st.roughness_endpoint = .01; st.roughness_2 = .01; st.child_length = 1
    st.radius_scale = radius; st.root_radius = 1; st.tip_radius = .15
    ps.vertex_group_density = 'den'   # length is applied while baking
    return bake_fur(o, mod, [max(.02, lenf(v.co)) for v in me.vertices])

def bake_fur(o, mod, vlen):
    """Turn the particle hair into a curves object in the mesh's own space, so moving the character does not rebuild the fur."""
    import numpy as np
    from mathutils.kdtree import KDTree
    ps = mod.particle_system; st = ps.settings; st.child_percent = st.rendered_child_count
    dg = bpy.context.evaluated_depsgraph_get(); dg.update(); oe = o.evaluated_get(dg); pe = oe.particle_systems[-1]
    np_, nc = len(pe.particles), len(pe.child_particles); steps = 2 ** st.display_step + 1
    rng = range(np_, np_ + nc) if nc else range(np_)
    pts = np.array([pe.co_hair(oe, particle_no=i, step=s) for i in rng for s in range(steps)], 'f').reshape(-1, steps, 3)
    M = np.array(oe.matrix_world.inverted(), 'f'); pts = pts @ M[:3, :3].T + M[:3, 3]   # hairs are reported in world space
    me = o.data; kd = KDTree(len(me.vertices))
    for v in me.vertices: kd.insert(v.co, v.index)
    kd.balance(); near = np.array([kd.find(p)[1] for p in pts[:, 0]]); hl = np.array(vlen, 'f')[near]
    # trim each hair to its length and respace 4 points along it
    seg = np.linalg.norm(np.diff(pts, axis=1), axis=2); keep = seg.sum(1) > 1e-4; pts, seg, near, hl = pts[keep], seg[keep], near[keep], hl[keep]
    n, m = len(pts), 4; cum = np.concatenate([np.zeros((n, 1), 'f'), np.cumsum(seg, 1)], 1); new = np.empty((n, m, 3), 'f'); ii = np.arange(n)
    for q in range(m):
        d = cum[:, -1] * hl * q / (m - 1) * .9999; j = np.clip((cum <= d[:, None]).sum(1) - 1, 0, steps - 2); f = ((d - cum[ii, j]) / np.maximum(seg[ii, j], 1e-9))[:, None]
        new[:, q] = pts[ii, j] * (1 - f) + pts[ii, j + 1] * f
    pts = new
    cv = bpy.data.hair_curves.new('fur'); cv.add_curves([m] * n); cv.attributes['position'].data.foreach_set('vector', pts.ravel())
    r = cv.attributes.get('radius') or cv.attributes.new('radius', 'FLOAT', 'POINT')
    r.data.foreach_set('value', np.tile(np.linspace(1, .15, m, dtype='f') * st.radius_scale / 2, n))
    vc = np.zeros((len(me.vertices), 4), 'f'); lv = np.zeros(len(me.loops), 'i'); me.loops.foreach_get('vertex_index', lv)
    lc = np.zeros(len(me.loops) * 4, 'f'); me.color_attributes['Col'].data.foreach_get('color', lc); vc[lv] = lc.reshape(-1, 4)
    col = vc[near]
    cv.attributes.new('Col', 'FLOAT_COLOR', 'CURVE').data.foreach_set('color', col.ravel())
    cv.materials.append(me.materials[1]); f = bpy.data.objects.new('fur', cv); bpy.context.collection.objects.link(f); f.parent = o
    o.modifiers.remove(mod); return o

# ---------- cat ----------
LID = .62   # resting upper eyelid angle
CREAM, ORANGE, DARK = (.93, .83, .68), (.90, .36, .075), (.42, .11, .018)
def _mix(a, b, k): k = max(0, min(1, k)); return tuple(x * (1 - k) + y * k for x, y in zip(a, b))
def _ss(a, b, x): t = max(0, min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t)

def eye(parent, loc, r=.088, iris='#8fc23a', iris2='#e2a21c'):
    rig = empty(loc, parent, 'eye'); m, nt, p = _new('iris'); N = nt.nodes.new; L = nt.links.new
    tc = N('ShaderNodeTexCoord'); sep = N('ShaderNodeSeparateXYZ'); L(tc.outputs['Object'], sep.inputs[0])
    cx = N('ShaderNodeCombineXYZ'); L(sep.outputs[0], cx.inputs[0]); L(sep.outputs[2], cx.inputs[1]); ln = N('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; L(cx.outputs[0], ln.inputs[0])
    dv = N('ShaderNodeMath'); dv.operation = 'DIVIDE'; dv.inputs[1].default_value = r; L(ln.outputs['Value'], dv.inputs[0])
    # fibres: noise stretched along the angle around the pupil
    at = N('ShaderNodeMath'); at.operation = 'ARCTAN2'; L(sep.outputs[0], at.inputs[0]); L(sep.outputs[2], at.inputs[1])
    sc = N('ShaderNodeCombineXYZ'); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 9; L(at.outputs[0], mu.inputs[0]); L(mu.outputs[0], sc.inputs[0]); L(dv.outputs[0], sc.inputs[1])
    nz = N('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 6; L(sc.outputs[0], nz.inputs['Vector'])
    ramp = N('ShaderNodeValToRGB'); L(dv.outputs[0], ramp.inputs[0]); e = ramp.color_ramp.elements
    e[0].position = .60; e[0].color = (.001, .001, .002, 1); e[1].position = .64; e[1].color = rgb(iris2)
    for q, cc in ((.76, rgb(iris)), (.89, tuple(x * .45 for x in rgb(iris)[:3]) + (1,)), (.95, (.004, .004, .004, 1))): x = e.new(q); x.color = cc
    mr = N('ShaderNodeMapRange'); mr.inputs[1].default_value = .3; mr.inputs[2].default_value = .7; mr.inputs[3].default_value = .45; mr.inputs[4].default_value = 1.5; L(nz.outputs[0], mr.inputs[0])
    vm = N('ShaderNodeVectorMath'); vm.operation = 'SCALE'; L(ramp.outputs[0], vm.inputs[0]); L(mr.outputs[0], vm.inputs['Scale'])
    L(vm.outputs[0], p.inputs['Base Color']); L(vm.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = .25
    p.inputs['Roughness'].default_value = .25; p.inputs['Coat Weight'].default_value = 1; p.inputs['Coat Roughness'].default_value = .0; p.inputs['Coat IOR'].default_value = 1.5
    ball(r, (0, 0, 0), m, rig, seg=64)
    lid = ball(r * 1.07, (0, 0, 0), mat('lid', (.55, .2, .05, 1), .8), rig, seg=48)
    me = lid.data; import bmesh; bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < -1e-4], context='VERTS'); bm.to_mesh(me); bm.free()   # back half stays; rotating it over the top closes the eye
    lid.modifiers.new('s', 'SOLIDIFY').thickness = .004
    lid.rotation_euler.x = LID
    return rig, lid

def head_rig(root, loc, children=30, density=1.0):
    head = empty(loc, root, 'head')
    ears = []
    for s in (1, -1):
        bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=.125, radius2=.012, depth=.27, location=(s * .19, .02, .25), rotation=(-.12, s * .42, s * -.2))
        o = bpy.context.object; o.scale = (1, .42, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); ears.append(o)
    hm = blob([((0, 0, 0), (.30, .25, .245)), ((.13, -.09, -.075), (.15, .13, .11)), ((-.13, -.09, -.075), (.15, .13, .11)),
               ((.045, -.215, -.085), (.062, .05, .046)), ((-.045, -.215, -.085), (.062, .05, .046)), ((0, -.2, -.05), (.05, .06, .05)), ((0, -.18, -.135), (.055, .05, .04))] + ears, .011, 5, 'headmesh')
    EY = (.125, -.172, .02)
    def headcol(c):
        n = noise.noise(Vector((c.x * 4, c.y * 4, c.z * 4))); k = ORANGE
        fore = _ss(.05, .1, c.z) * _ss(.35, .75, math.sin(c.x * 62 + n * 1.5 + 1.57)) * (abs(c.x) < .16)
        cheek = _ss(.14, .2, abs(c.x)) * _ss(.45, .85, math.sin((c.z * 1 + c.y * .4) * 48 + n * 3)) * (c.z < .12)
        k = _mix(k, DARK, max(fore, cheek) * .85)
        muz = max(_ss(.17, .1, math.hypot(c.x, (c.z + .1) * 1.15)) * _ss(-.1, -.16, c.y), _ss(-.1, -.16, c.z))
        blaze = _ss(.05, .015, abs(c.x) + max(0, c.z - .02) * .25) * _ss(-.1, -.16, c.y) * _ss(.2, .1, c.z)
        k = _mix(k, CREAM, max(muz, blaze))
        ring = min(math.dist(c, (s * EY[0], EY[1], EY[2])) for s in (1, -1))
        return _mix(k, (.05, .02, .012), _ss(.108, .092, ring) * .9)
    def headlen(c):
        ring = min(math.dist(c, (s * EY[0], EY[1], EY[2])) for s in (1, -1))
        if ring < .094 or math.dist(c, (0, -.262, -.052)) < .034: return 0
        front = _ss(-.05, -.2, c.y); ear = _ss(.2, .27, c.z)
        return max(.12, (1 - .72 * front) * (1 - .6 * ear)) * min(1, .35 + (ring - .094) * 8)
    fur(hm, int(5200 * density), .07, headcol, headlen, children, 2)
    hm.parent = head
    pink = mat('pink', '#e58a80', .4, sss=.4); dark = mat('mouth', '#2a0f0c', .6); wh = mat('whisker', '#ffffff', .3)
    for s in (1, -1):
        e = cyl(.075, .19, (s * .193, -.022, .255), pink, .006, head, (-.12, s * .42, s * -.2)); e.scale = (1, .28, 1)
    ball((.03, .02, .021), (0, -.265, -.05), pink, head); eyes, lids = [], []
    for s in (1, -1):
        r, l = eye(head, (s * EY[0], EY[1], EY[2])); r.rotation_euler = (0, 0, s * .16); eyes.append(r); lids.append(l)
        tube([(0, -.268, -.07), (0, -.268, -.095), (s * .03, -.262, -.113), (s * .062, -.243, -.105)], .0042, dark, head)
        for i in range(4):
            z = -.075 - i * .013
            tube([(s * .07, -.245, z), (s * .22, -.27, z + .03 - i * .012), (s * .40, -.2, z + .035 - i * .035)], .0016, wh, head, [1, .7, .15])
    return head, lids, eyes

def cat(children=30, density=1.0):
    """Sitting kitten facing -Y. Returns dict of rigs: root, head, tail, lids, eyes."""
    root = empty(name='cat')
    body = blob([((0, .14, .27), (.29, .31, .27)), ((0, .02, .50), (.2, .19, .32)), ((0, -.03, .70), (.15, .14, .17)),
                 ((.105, -.15, .25), (.065, .075, .28)), ((-.105, -.15, .25), (.065, .075, .28)),
                 ((.105, -.22, .05), (.085, .11, .058)), ((-.105, -.22, .05), (.085, .11, .058)),
                 ((.23, .04, .2), (.13, .22, .2)), ((-.23, .04, .2), (.13, .22, .2)),
                 ((.27, -.14, .05), (.085, .16, .055)), ((-.27, -.14, .05), (.085, .16, .055))], .016, 10, 'body')
    def bodycol(c):
        n = noise.noise(Vector((c.x * 3, c.y * 3, c.z * 3))); st = math.sin((c.z * 1.0 + abs(c.x) * .55 + c.y * .5) * 34 + n * 4.5)
        k = _mix(ORANGE, DARK, _ss(.35, .8, st) * .8)
        chest = _ss(.15, .08, math.hypot(c.x * 1.15, (c.z - .55) * .42)) * _ss(.0, -.09, c.y)
        sock = _ss(.15, .1, c.z)
        return _mix(k, CREAM, max(chest, sock))
    fur(body, int(7500 * density), .075, bodycol, lambda c: .3 + .7 * _ss(.06, .32, c.z), children)
    body.parent = root
    head, lids, eyes = head_rig(root, (0, -.06, .93), children, density)
    tr = empty((0, .36, .08), root, 'tail')
    t = to_mesh(tube([(0, 0, 0), (.24, .10, -.02), (.46, -.1, -.02), (.50, -.38, -.01), (.34, -.58, 0)], .058, None, tr, [1.1, 1, 1, .95, .7]))
    fur(t, int(1500 * density), .08, lambda c: _mix(_mix(ORANGE, DARK, _ss(.2, .6, math.sin(c.y * 40 + c.x * 14))), CREAM, _ss(-.47, -.55, c.y)), lambda c: 1, children, 3)
    return dict(root=root, head=head, tail=tr, lids=lids, eyes=eyes, legs=[])

def runner(children=30, density=1.0):
    """The same kitten on four legs, facing -Y. legs = [front L, front R, back L, back R] pivots to swing."""
    root = empty(name='run')
    body = blob([((0, .02, .55), (.165, .34, .145)), ((0, -.2, .56), (.165, .17, .17)), ((0, .24, .55), (.18, .18, .165)), ((0, -.33, .68), (.125, .13, .15))], .016, 10, 'rbody')
    def col(c):
        n = noise.noise(Vector((c.x * 3, c.y * 3, c.z * 3))); st = math.sin((c.y + abs(c.x) * .3) * 36 + n * 4)
        return _mix(_mix(ORANGE, DARK, _ss(.35, .8, st) * .8), CREAM, _ss(.48, .41, c.z) if c.y > -.3 else _ss(.72, .6, c.z))
    fur(body, int(5200 * density), .07, col, lambda c: .85, children, 5); body.parent = root
    legs = []; first = None
    for y, s in ((-.25, 1), (-.25, -1), (.27, 1), (.27, -1)):
        p = empty((s * .105, y, .47), root, 'leg'); legs.append(p)
        if first is None:
            g = blob([((0, 0, -.05), (.08, .09, .13)), ((0, 0, -.24), (.055, .06, .17)), ((0, -.035, -.415), (.068, .092, .05))], .014, 8, 'leg')
            fur(g, int(1100 * density), .05, lambda c: _mix(ORANGE, CREAM, _ss(-.26, -.32, c.z)), lambda c: .7 if c.z > -.3 else .4, children, 6); first = g
        else: g = _copy(first)
        g.parent = p
    head, lids, eyes = head_rig(root, (0, -.44, .86), children, density)
    tr = empty((0, .4, .62), root, 'tail')
    t = to_mesh(tube([(0, 0, 0), (0, .16, .08), (0, .24, .28), (0, .2, .48), (0, .1, .58)], .055, None, tr, [1.1, 1, 1, .9, .6]))
    fur(t, int(1400 * density), .075, lambda c: _mix(_mix(ORANGE, DARK, _ss(.2, .6, math.sin(c.z * 34))), CREAM, _ss(.46, .54, c.z)), lambda c: 1, children, 3)
    return dict(root=root, head=head, tail=tr, lids=lids, eyes=eyes, legs=legs)

def _copy(o, coll=None, linked=True):
    n = o.copy(); (coll or bpy.context.collection).objects.link(n)
    for c in o.children: d = _copy(c, coll); d.parent = n; d.matrix_parent_inverse = c.matrix_parent_inverse
    return n

def clone(rig, coll=None):
    """A second kitten that shares all geometry with the first (costs almost no memory)."""
    m = {}
    def cp(o):
        n = o.copy(); m[o] = n; (coll or bpy.context.collection).objects.link(n)
        for c in o.children: d = cp(c); d.parent = n
        return n
    cp(rig['root']); f = lambda v: [m[x] for x in v] if isinstance(v, list) else m[v]
    return {q: f(v) for q, v in rig.items()}

def bell(rig, z=.735, y=-.015, r=.215, tilt=.25):
    """Red collar with a gold bell."""
    root = rig['root']; c = empty((0, y, z), root, 'collar'); c.rotation_euler.x = tilt
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=.024, major_segments=64, minor_segments=16); o = _obj(mat('collar', '#d81f2f', .45, coat=.3), parent=c, smooth=True); o.scale = (1, .95, 1.5)
    G = mat('gold', '#ffc02e', .16, 1); b = ball(.062, (0, -r - .035, -.055), G, c); ball((.064, .064, .009), (0, -r - .035, -.055), mat('gold2', '#d8901a', .2, 1), c)
    box((.012, .07, .05), (0, -r - .062, -.1), mat('slot', '#1a0d02', .6), parent=c); ball(.016, (0, -r - .035, .008), G, c); return b

class Crowd:
    """Many copies of a kitten as instances. poses: list of rigs already moved into hidden collections."""
    def __init__(s, rigs):
        s.colls = []
        for i, g in enumerate(rigs):
            c = bpy.data.collections.new(f'pose{i}'); s.colls.append(c)
            def mv(o):
                for u in list(o.users_collection): u.objects.unlink(o)
                c.objects.link(o)
                for q in o.children: mv(q)
            mv(g['root'])
        s.items = []
    def add(s, loc, yaw=0, size=.28, pose=0):
        e = bpy.data.objects.new('k', None); e.instance_type = 'COLLECTION'; e.instance_collection = s.colls[pose % len(s.colls)]; bpy.context.collection.objects.link(e)
        e.location = loc; e.rotation_euler.z = yaw; e.scale = (size,) * 3; s.items.append(e); return e

# ---------- child ----------
def child(scale=1.0, skin='#c98a62', hair='#2a1710', dress='#f4c542', face=None, sit=False, bow=True):
    """Girl about 1.2 units tall facing +Y (we see her from behind when the camera looks along +Y)."""
    root = empty(name='child'); root.scale = (scale,) * 3
    sk = mat('skin', skin, .5, sss=.25); cl = mat('dress', dress, .85, sheen=.6, bump=.3, bump_scale=60); hr = mat('hair', hair, .38, bump=.7, bump_scale=45, sheen=.2)
    for s in (1, -1):
        if sit:   # seat at z = .32, shins hanging down in front
            tube([(s * .07, 0, .36), (s * .08, .22, .36), (s * .08, .27, .32), (s * .08, .28, .05)], .046, sk, root); ball((.055, .09, .04), (s * .08, .32, .03), mat('sock', '#ffffff', .9), root); continue
        cyl(.042, .34, (s * .07, 0, .19), sk, .05, root); ball((.055, .09, .04), (s * .07, .03, .04), mat('sock', '#ffffff', .9), root)
    d = lathe([(0, .30), (.215, .30), (.20, .36), (.15, .55), (.115, .72), (.12, .80), (.07, .86), (0, .87)], cl, parent=root)
    for v in d.data.vertices:   # folds at the hem
        a = math.atan2(v.co.y, v.co.x); f = 1 + .06 * math.sin(a * 9) * _ss(.75, .3, v.co.z); v.co.x *= f; v.co.y *= f * .85
    arms = []
    for s in (1, -1):
        a = empty((s * .115, 0, .79), root, 'arm'); arms.append(a)
        tube([(0, 0, 0), (s * .07, .01, -.12), (s * .08, .06, -.30)], .036, sk, a); tube([(0, 0, .0), (s * .055, .01, -.09)], .056, cl, a, [.9, 1]); ball(.043, (s * .08, .07, -.33), sk, a)
    h = empty((0, 0, .9), root, 'chead'); cyl(.04, .1, (0, 0, -.01), sk, parent=h)
    ball((.155, .16, .17), (0, .01, .16), sk, h)
    if face:
        _face(h, sk, face)
    fy = -.035 if face else 0
    bob = blob([((0, -.02 + fy, .19), (.178, .172, .172)), ((0, -.005, .285), (.15, .15, .062)), ((0, -.06, .08), (.17, .13, .13)), ((.12, -.01, .07), (.06, .1, .13)), ((-.12, -.01, .07), (.06, .1, .13))], .012, 6, 'bob')
    bob.data.materials.append(hr); bob.parent = h
    if not bow: return dict(root=root, head=h, arms=arms)
    rib = mat('ribbon', '#d93b4a', .5)
    for s in (1, -1): ball((.05, .02, .035), (s * .05, -.13, .32), rib, h, (0, s * .4, 0))
    ball(.02, (0, -.14, .32), rib, h)
    return dict(root=root, head=h, arms=arms)

def _face(h, sk, mood):
    """Simple cartoon face on the +Y side of a child's head. mood: happy, sad, wow."""
    ey = mat('eyew', '#ffffff', .15, coat=1); dk = mat('pupil', '#1c0f0a', .08, coat=1); hl = mat('spark', '#ffffff', .2, emit=1.2); br = mat('brow', '#2a1710', .7); lip = mat('lip', '#7a2a24', .5); ch = mat('cheek', '#e2806a', .8)
    for s in (1, -1):
        x = s * .06; ball((.036, .018, .044), (x, .147, .155), ey, h, (0, 0, -s * .3)); ball((.023, .012, .031), (x * .96, .162, .152), dk, h, (0, 0, -s * .3)); ball((.007, .005, .009), (x * .96 + .008, .173, .165), hl, h)
        up = {'happy': (.012, -.002), 'wow': (.012, .012), 'sad': (.022, -.010)}[mood]   # inner end, outer end
        tube([(s * .032, .160, .213 + up[0]), (s * .062, .152, .222 + (up[0] + up[1]) / 2), (s * .092, .128, .211 + up[1])], .0058, br, h, [.8, 1, .5])
        ball((.022, .008, .014), (s * .094, .128, .098), ch, h, (0, 0, -s * .6))
    ball((.016, .016, .013), (0, .172, .118), sk, h)
    if mood == 'wow': ball((.017, .01, .022), (0, .156, .068), lip, h)
    else: c = .016 if mood == 'happy' else -.013; tube([(-.036, .150, .07 + c * .6), (0, .160, .07 - c * .6), (.036, .150, .07 + c * .6)], .0058, lip, h, [.6, 1, .6])

# ---------- places ----------
def house(loc, wall, roof, parent, hz=None, w=8, d=9, h=5.2, seed=0, rot=0):
    """Two-storey gabled house in metres; parent is scaled."""
    R = random.Random(seed); g = empty(loc, parent, 'house'); g.rotation_euler.z = rot
    W = mat('wall', wall, .85, bump=.25, bump_scale=6, vary=.12); T = mat('trim', '#f1ebe0', .6); F = mat('roof', roof, .8, bump=.6, bump_scale=5, vary=.35)
    lit = mat('lit', '#ffb65c', .3, emit=3.5); off = mat('off', '#0f1a28', .06, coat=1); D = mat('door', R.choice(['#7d2b2b', '#23505a', '#3d5a34']), .4)
    box((w, d, h), (0, 0, h / 2), W, parent=g, bevel=.04)
    rise = 2.6; sl = math.hypot(w / 2 + .5, rise); an = math.atan2(rise, w / 2 + .5)
    for s in (1, -1):
        box((sl + .1, d + 1, .22), (s * (w / 4 + .25), 0, h + rise / 2 - .05), F, (0, s * an, 0), g, .03)
    me = bpy.data.meshes.new('gable'); hw = w / 2
    me.from_pydata([(-hw, y, h) if k == 0 else (hw, y, h) if k == 1 else (0, y, h + rise * hw / (hw + .5)) for y in (-d / 2, d / 2) for k in range(3)], [], [(0, 1, 2), (5, 4, 3), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)])
    o = bpy.data.objects.new('gable', me); bpy.context.collection.objects.link(o); o.parent = g; me.materials.append(W)
    for x in (-2.4, 0, 2.4):
        for z in (1.6, 4.0):
            y = -d / 2
            if x == 0 and z < 2:
                box((1.2, .12, 2.3), (0, y - .05, 1.15), D, parent=g, bevel=.03); box((1.5, .1, 2.5), (0, y, 1.25), T, parent=g); box((2.2, 1.3, .15), (0, y - .7, 2.7), F, (.15, 0, 0), g); continue
            box((1.45, .12, 1.45), (x, y, z), T, parent=g, bevel=.02); box((1.2, .1, 1.2), (x, y - .05, z), lit if R.random() < .55 else off, parent=g)
            box((.07, .1, 1.2), (x, y - .1, z), T, parent=g); box((1.2, .1, .07), (x, y - .1, z), T, parent=g)
    box((.8, .8, 2), (w * .28, d * .2, h + rise * .8), mat('brick', '#7a4536', .9, bump=.5), parent=g)
    return g

def tree(loc, h, parent, seed=0, leaf='#3f6a2c'):
    R = random.Random(seed); g = empty(loc, parent, 'tree')
    cyl(h * .035, h * .5, (0, 0, h * .25), mat('bark', '#4a3524', .9, bump=.6), h * .025, g)
    m = mat('leaf', leaf, .75, bump=1, bump_scale=3, vary=.5)
    b = blob([((R.uniform(-.16, .16) * h, R.uniform(-.16, .16) * h, h * R.uniform(.5, .88)), (h * R.uniform(.13, .2),) * 3) for _ in range(9)], h * .03, 2, 'leaves')
    dsp = b.modifiers.new('d', 'DISPLACE'); tx = bpy.data.textures.new('t', 'CLOUDS'); tx.noise_scale = h * .05; dsp.texture = tx; dsp.strength = h * .09
    b.data.materials.append(m); b.parent = g
    return g

# ---------- camera, light, animation ----------
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)

class Cam:
    def __init__(s, lens=35, fstop=None):
        c = bpy.data.cameras.new('cam'); c.lens = lens; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.clip_start = .001; c.clip_end = 5000
        s.o = bpy.data.objects.new('cam', c); bpy.context.collection.objects.link(s.o); bpy.context.scene.camera = s.o
        if fstop: c.dof.use_dof = True; c.dof.aperture_fstop = fstop
    def put(s, loc, at, focus=None, shake=0, t=0, roll=0):
        loc, at = Vector(loc), Vector(at)
        at = at + Vector((noise.noise(Vector((t * .9, 0, 7))), noise.noise(Vector((t * .8, 3, 1))), noise.noise(Vector((t, 9, 2))))) * shake   # handheld drift
        s.o.location = loc; q = (at - loc).to_track_quat('-Z', 'Y'); s.o.rotation_mode = 'QUATERNION'
        from mathutils import Quaternion
        s.o.rotation_quaternion = q @ Quaternion((0, 0, 1), roll)
        if focus is not None: s.o.data.dof.focus_distance = (Vector(focus) - loc).length

def lerp(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b)) if hasattr(a, '__len__') else a + (b - a) * k

def sun(rot, energy, color='#ffd9a8', angle=.02):
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = energy; l.color = rgb(color)[:3]; l.angle = angle
    o = bpy.data.objects.new('sun', l); bpy.context.collection.objects.link(o); o.rotation_euler = rot; return o

def area(loc, at, size, power, color='#ffffff'):
    l = bpy.data.lights.new('area', 'AREA'); l.energy = power; l.size = size; l.color = rgb(color)[:3]
    o = bpy.data.objects.new('area', l); bpy.context.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; return o

def sky(top, mid, low, strength=1.0, stars=0, horizon=.0):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; N = nt.nodes.new; L = nt.links.new
    nt.nodes.clear(); out = N('ShaderNodeOutputWorld'); bg = N('ShaderNodeBackground'); L(bg.outputs[0], out.inputs[0]); bg.inputs[1].default_value = strength
    tc = N('ShaderNodeTexCoord'); sep = N('ShaderNodeSeparateXYZ'); L(tc.outputs['Generated'], sep.inputs[0])
    # wispy clouds, stretched along the horizon
    mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.2, 1.2, 6); L(tc.outputs['Generated'], mp.inputs[0])
    n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 2.2; n.inputs['Detail'].default_value = 8; n.inputs['Distortion'].default_value = .4; L(mp.outputs[0], n.inputs['Vector'])
    ramp = N('ShaderNodeValToRGB'); L(sep.outputs[2], ramp.inputs[0]); e = ramp.color_ramp.elements
    e[0].position = max(0, horizon); e[0].color = rgb(low); e[1].position = .75; e[1].color = rgb(top); x = e.new(.18 + horizon); x.color = rgb(mid)
    cr = N('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = .52; cr.color_ramp.elements[1].position = .75; L(n.outputs[0], cr.inputs[0])
    mx = N('ShaderNodeMix'); mx.data_type = 'RGBA'; fac = N('ShaderNodeMath'); fac.operation = 'MULTIPLY'; fac.inputs[1].default_value = .55; L(cr.outputs[0], fac.inputs[0]); L(fac.outputs[0], mx.inputs[0])
    L(ramp.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = tuple(min(1, a * 1.5) for a in rgb(low)[:3]) + (1,); L(mx.outputs[2], bg.inputs[0])
    return w

def blink(rig, t, times):
    k = max([max(0, 1 - abs(t - b) / .11) for b in times] + [0])
    for l in rig['lids']: l.rotation_euler.x = LID + k * (1.62 - LID)

def render_cli(a, SHOTS, build, fps, fast=(), calm={}, samples={}):
    """SHOT OUT_DIR [first] [last] [step]. Finished frames are skipped, so it can be stopped and rerun. step 0 = automatic."""
    import sys, os, time
    draft = '--draft' in sys.argv; shot, out = a[0], a[1]; D = SHOTS[shot]; n = round(D * fps); g = lambda i, d: int(a[i]) if len(a) > i and int(a[i]) >= 0 else d
    first, last, step = g(2, 0), g(3, n - 1), g(4, 0) or (1 if shot in fast else 2); os.makedirs(out, exist_ok=True)
    todo = [i for i in sorted({*range(first, last + 1, step), last}) if not os.path.exists(f'{out}/{shot}_{i:04d}.png')]
    if not g(4, 0): todo = [i for i in todo if not (shot in fast and i % 2 and i != last and any(a_ <= (i - 1) / fps and (i + 1) / fps <= b_ for a_, b_ in calm.get(shot, ())))]
    if not todo: return
    H = int(os.environ.get('RENDER_H', 1920)); s = reset((304, 540) if draft else (round(H * 9 / 16 / 2) * 2, H), int(os.environ.get('RENDER_SPP', 0)) or min(4, samples.get(shot, 4)), fps); t0 = time.time(); fn = build(shot); print('BUILD', shot, round(time.time() - t0, 1), flush=True)
    for i in todo:
        t0 = time.time(); fn(i / fps, D); s.cycles.seed = i; tmp = f'{out}/_{shot}.png'; s.render.filepath = tmp
        bpy.ops.render.render(write_still=True); os.replace(tmp, f'{out}/{shot}_{i:04d}.png'); print('FRAME', shot, i, round(time.time() - t0, 1), flush=True)
