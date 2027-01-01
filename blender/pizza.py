"""Episode: He Delivered a Pizza to Space. By Ladder.  Usage: python pizza.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. The ladder stands in the plane y = 0 and rungs are .3 apart. Theo climbs on its -Y side, facing +Y; for talking shots he turns round.
He never floats: gravity at the station's height is still about 90 percent of normal."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from kit import _new as new_
from octopus import world, pt, see_through, pane, blinkk
from people import text as text_
FPS = 24
SHOTS = {'hook': 2.65, 'come': 2.6, 'face': 2.75, 'phone': 3.75, 'up': 1.6, 'climb': 3.15, 'everest': 2.3, 'boil': 4.55, 'suit': 1.4, 'space': 3.25, 'fall': 3.85, 'hold': 2.7, 'pass': 2.8, 'orbit': 3.4, 'catch': 1.55, 'star': 2.75, 'cta': 3.95}
FAST = {'come', 'pass', 'catch', 'suit', 'face', 'climb'}
RUNG = .3
def text(*a, bold=.034, **k):   # thicker letters without the holes that curve offset makes in this font
    o = text_(*a, **k); o.data.offset = 0; o.data.bevel_depth = a[1] * bold; o.data.bevel_resolution = 1; return o
def earth(r=1.0):
    """Globe with painted continents and drifting-looking clouds, all in one material."""
    import json, numpy as np, cv2
    w = 4096; A = np.zeros((w // 2, w), 'uint8')
    for ft in json.load(open(os.environ.get('LAND', os.path.expanduser('~/.cache/land/land.json'))))['features']:
        q = ft['geometry']
        for p in ([q['coordinates']] if q['type'] == 'Polygon' else q['coordinates']): cv2.fillPoly(A, [np.array([((x + 180) / 360 * w, (90 - y) / 180 * w / 2) for x, y in p[0]], 'int32')], 255)
    rng = np.random.default_rng(1); N = lambda k: cv2.resize(rng.random((k // 2, k)).astype('f'), (w, w // 2), interpolation=cv2.INTER_CUBIC); f = sum(N(2 ** i) * .5 ** (i - 3) for i in range(4, 11)); f = (f - f.min()) / (f.max() - f.min()); A = (cv2.GaussianBlur(A.astype('f') / 255, (0, 0), 5) + (f - .5) * .9 > .5).astype('f'); L_ = cv2.GaussianBlur(A, (0, 0), 1.2)[..., None]; near = cv2.GaussianBlur(A, (0, 0), 26)[..., None]
    lat = np.abs(np.linspace(1, -1, w // 2))[:, None]; c = lambda h: np.array(rgb(h)[:3], 'f'); mix = lambda a, b, k: a * (1 - k) + b * k; st = lambda a, b, x: np.clip((x - a) / (b - a), 0, 1)[..., None]; g = mix(c('#3f8f3a'), c('#1f6a34'), st(.35, .65, f)); dry = st(.05, .12, lat * 1.0 + (f - .5) * .25 - .05) * (1 - st(.30, .42, lat + (f - .5) * .3)); g = mix(g, c('#d9b36a'), dry * .9); g = mix(g, c('#8a7350'), st(.60, .72, f) * .7); g = mix(g, c('#f7fbff'), st(.74, .80, lat + (f - .5) * .12)); sea = mix(c('#0a3f8f'), c('#1f8fc0'), np.clip(near * 1.6, 0, 1)); im = mix(sea, g, L_)
    I = bpy.data.images.new('earth', w, w // 2, float_buffer=True); I.colorspace_settings.name = 'Linear Rec.709'; I.pixels.foreach_set(np.concatenate([im, np.ones_like(im[..., :1])], 2)[::-1, ::-1].astype('f').ravel()); I.pack(); m, nt, p = new_('globe'); Nn = nt.nodes.new; L = nt.links.new; tc = Nn('ShaderNodeTexCoord'); e = Nn('ShaderNodeTexEnvironment'); e.image = I; L(tc.outputs['Object'], e.inputs[0]); mp = Nn('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / r, 1 / r, 1.7 / r); L(tc.outputs['Object'], mp.inputs[0]); nz = Nn('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 3.2; nz.inputs['Detail'].default_value = 11; nz.inputs['Roughness'].default_value = .62; nz.inputs['Distortion'].default_value = .9; L(mp.outputs[0], nz.inputs['Vector']); rr = Nn('ShaderNodeValToRGB'); rr.color_ramp.elements[0].position = .53; rr.color_ramp.elements[1].position = .68; L(nz.outputs[0], rr.inputs[0]); mx = Nn('ShaderNodeMix'); mx.data_type = 'RGBA'; L(rr.outputs[0], mx.inputs[0]); L(e.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (.95, .97, 1, 1); L(mx.outputs[2], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .55; bu = Nn('ShaderNodeBump'); bu.inputs['Strength'].default_value = .5; bu.inputs['Distance'].default_value = r * .01; L(rr.outputs[0], bu.inputs['Height']); L(bu.outputs[0], p.inputs['Normal']); g = empty(name='globe'); o = ball(r, (0, 0, 0), m, g, seg=160); return g
def visor():
    """Clear in the middle, bright at the rim, so the helmet reads against black."""
    m = bpy.data.materials.new('visor'); m.use_nodes = True; nt = m.node_tree; g = nt.nodes.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .05; em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = rgb('#cfeaff'); em.inputs[1].default_value = .55; ad = nt.nodes.new('ShaderNodeAddShader'); nt.links.new(g.outputs[0], ad.inputs[0]); nt.links.new(em.outputs[0], ad.inputs[1]); mx = see_through(m, ad.outputs[0], 1); lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .3; mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = .25; mr.inputs[2].default_value = .95; mr.inputs[3].default_value = .95; mr.inputs[4].default_value = .25; nt.links.new(lw.outputs['Facing'], mr.inputs[0]); nt.links.new(mr.outputs[0], mx.inputs[0]); return m
# ---------- Theo ----------
def boxed(parent=None, label='PIZZA'):
    """Pizza box, flat, label on top, hinge at the back (+Y)."""
    g = empty(parent=parent, name='pbox'); w = mat('card', '#fbf3e2', .7); rd = mat('red', '#e0362c', .6); box((.44, .44, .05), (0, 0, 0), w, parent=g, bevel=.006); l = empty((0, .22, .026), g); box((.45, .45, .012), (0, -.22, .004), w, parent=l, bevel=.004); box((.38, .09, .002), (0, -.13, .0115), rd, parent=l); box((.38, .03, .002), (0, -.36, .0115), rd, parent=l); setattr(text(label, .105, (0, -.25, .0115), rd, (0, 0, 0), l).data, 'offset', .002); g['lid'] = 0; return g, l
def theo(face='happy', suit=False, helmet=True, **k):
    if suit: p = person(skin='#d9a077', hair='#2a1710', style='bald', shirt='#f4f5f7', pants='#eceef2', shoes='#c9ccd4', cap='#e0362c', face=face, **k)
    else: p = person(skin='#d9a077', hair='#2a1710', style='bald', shirt='#e0362c', pants='#2b3a55', shoes='#f4f4f4', cap='#e0362c', face=face, sleeves=False, **k)
    lids(p); cyl(.038, .012, (0, .166, .305), mat('logo', '#ffe14a', .5), parent=p['head'], rot=(pi / 2 + .25, 0, 0)).rotation_euler.x = -(pi / 2 - .30); o = blob([((0, -.045, .15), (.166, .15, .13)), ((0, -.07, .06), (.13, .11, .07)), ((.135, .03, .17), (.03, .05, .06)), ((-.135, .03, .17), (.03, .05, .06))], .012, 5, 'hair'); o.data.materials.append(mat('hair', '#2a1710', .6, bump=.7, bump_scale=45)); o.parent = p['head']
    if suit:
        o = mat('or', '#ff8a2a', .6); gr = mat('pk', '#d5d9e0', .5); box((.34, .16, .46), (0, -.19, .28), gr, parent=p['body'], bevel=.03); _torus(.13, .028, (0, 0, .565), mat('ring', '#aab2bf', .3, .7), p['body']); [cyl(.064, .04, (0, 0, -.12), o, parent=a) for a in p['arms']]; [cyl(.083, .05, (0, 0, -.2), o, parent=l) for l in p['legs']]; [ball((.05, .058, .066), (0, .008, -.265), mat('glove', '#ff8a2a', .6), e) for e in p['elbows']]; box((.13, .03, .10), (0, .115, .30), gr, parent=p['body'], bevel=.01); [ball(.011, (q * .035, .133, .32), mat('bt%d' % q, c, .4, emit=.6), p['body'], seg=12) for q, c in ((-1, '#39d06a'), (0, '#ffd23a'), (1, '#ff4a4a'))]
        p['helm'] = empty((0, .02, .20), p['head']); h = ball((.245, .265, .245), (0, 0, 0), visor(), p['helm'], seg=64); h.visible_shadow = False
        if not helmet: p['helm'].scale = (.001,) * 3
    return p
def ladder(z0=-12, z1=30, col='#ffc21f'):
    """Rails and rungs as one mesh; slide the returned object by less than one rung to fake any height."""
    m = mat('ladder', col, .35, .25, coat=.4); n = int((z1 - z0) / RUNG); return boxes([((.055, .06, z1 - z0), (q * .27, 0, (z0 + z1) / 2)) for q in (1, -1)] + [((.52, .04, .04), (0, 0, z0 + i * RUNG)) for i in range(n)], m)
def climb(p, t, rate=2.0):
    """Climbing in place, facing the ladder; rate in rungs a second. Box on his back."""
    w = pi * rate * t / 2
    for i in (0, 1): k = .5 + .5 * math.sin(w * 2 + i * pi); arm(p, i, lerp(1.95, 2.75, k), .02, lerp(.55, .10, k)); q = 1 - k; p['legs'][i].rotation_euler = (lerp(.30, 1.25, q), 0, (-.06, .06)[i]); p['knees'][i].rotation_euler = (-lerp(.45, 1.75, q), 0, 0)
    p['body'].rotation_euler = (0, .05 * math.sin(w * 2), 0); return .03 * math.sin(w * 4)
def onback(p): g, l = boxed(p['body']); g.location = (0, -.17, .30); g.rotation_euler = (pi / 2, 0, 0); return g
def perch(p, z=0.0, feet=True):
    """Standing on a rung with his back to the ladder, facing -Y (the camera); left arm (screen right) hooks the rail."""
    p['root'].location = (0, -.20, z); p['root'].rotation_euler = (0, 0, pi); stand(p)
# ---------- space ----------
def atmos(r, parent, col='#58b4ff'):
    m = bpy.data.materials.new('atm'); m.use_nodes = True; nt = m.node_tree; em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = rgb(col); em.inputs[1].default_value = 1.6; mx = see_through(m, em.outputs[0], 1); lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .22; pw = nt.nodes.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 2.2; nt.links.new(lw.outputs['Facing'], pw.inputs[0]); iv = nt.nodes.new('ShaderNodeMath'); iv.operation = 'MULTIPLY_ADD'; iv.inputs[1].default_value = -.9; iv.inputs[2].default_value = 1; nt.links.new(pw.outputs[0], iv.inputs[0]); nt.links.new(iv.outputs[0], mx.inputs[0]); o = ball(r, (0, 0, 0), m, parent, seg=96); o.visible_shadow = False; return o
def stars(n=420, seed=3):
    """Real little lights far away: they stay sharp at every size."""
    world('#020307', .5); R = random.Random(seed); m = mat('st', '#ffffff', emit=7); it = []
    for _ in range(n): v = Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized() * 1500; q = R.uniform(1.6, 3.4) * (1.7 if R.random() < .08 else 1); it.append(((q, q, q), tuple(v)))
    boxes(it, m)
def globe(h=9, R=70, rot=(.5, .3, 1.2)):
    """Earth far below: its surface is h under the origin."""
    stars(); g = earth(R); g.location = (0, R * .15, -R - h); g.rotation_euler = rot; atmos(R * 1.022, g); sun((.95, .15, -.5), 5.2, '#fff4e2', .01); area((-3.5, -5, 2.5), (0, 0, 1), 3, 300, '#c4dcff'); return g
def station(s=1.0):
    """Space station, long axis X, about 24 m wide at s = 1."""
    g = empty(name='iss'); W = mat('issw', '#f2f4f7', .35, .15, coat=.3); G = mat('issg', '#9aa4b0', .4, .6); Y = mat('issy', '#ffb52e', .4); P = mat('pan', '#1f3f9a', .2, .3, coat=.6, emit=.06); F = mat('panf', '#e7b04a', .4, .5); D = mat('iwin', '#10202e', .05, coat=1)
    box((22, .55, .55), (0, 0, 1.3), G, parent=g, bevel=.05); boxes([((.09, .6, .6), (-10.5 + i * 1.5, 0, 1.3)) for i in range(15)], W, g)
    for x in (-9.6, -6.6, 6.6, 9.6):
        for q in (1, -1): box((2.1, 6.4, .05), (x, q * 4.0, 1.3), P, parent=g); boxes([((2.16, .05, .09), (x, q * (1.0 + i * 1.07), 1.3)) for i in range(7)] + [((.06, 6.4, .09), (x + d, q * 4.0, 1.3)) for d in (-1.05, 0, 1.05)], F, g)
    for y, l, r in ((0, 7.5, 1.0),): c = cyl(r, l, (0, y, 0), W, parent=g, rot=(pi / 2, 0, 0)); [_torus(r + .01, .05, (0, y - l / 2 + .4 + i * (l - .8) / 4, 0), G, g, (pi / 2, 0, 0)) for i in range(5)]
    cyl(.85, 6.2, (0, .8, 0), W, parent=g, rot=(0, pi / 2, 0)); [cyl(.87, .25, (q * 2.9, .8, 0), Y, parent=g, rot=(0, pi / 2, 0)) for q in (1, -1)]; cyl(1.0, .5, (0, -3.95, 0), G, .7, g, (pi / 2, 0, 0)); [cyl(.22, .06, (q * 1.7, -.06, .1), D, parent=g, rot=(pi / 2, 0, 0)) for q in (1, -1)]; [box((.06, .06, 1.5), (q * 4.5, 0, 2.2), G, parent=g) for q in (1, -1)]; g.scale = (s,) * 3; return g
def astro(face='happy', **k): return person(skin='#8a5636', hair='#1a1210', style='curly', shirt='#2f6fd0', pants='#2b3550', shoes='#f2f2f2', face=face, **k)
def dish(loc, box_rot, g): g.location = loc; g.rotation_euler = box_rot
def serve(p, i, out=1.35, up=.55):
    """Arm i held out sideways, palm up."""
    arm(p, i, up, out, .25)
# ---------- shots ----------
def s_hook():
    """One hand on a rung, feet swinging, 250 miles of nothing below."""
    globe(); L = ladder(); p = theo('wow', True); g, _ = boxed(); cam = Cam(24)
    def f(t, D):
        sw = math.sin(t * 2.6); p['root'].location = (-.03 + .04 * sw, -.24, -.62); p['root'].rotation_euler = (.10 * math.sin(t * 2.1), .16 * sw + .10, pi + .15); arm(p, 0, .0, 0, 0); arm(p, 1, 3.0, -.16 + .1 * sw, .06); serve(p, 0, 1.30, .35); [setattr(p['legs'][i], 'rotation_euler', (.55 * math.sin(t * 6.5 + i * pi), 0, 0)) for i in (0, 1)]; [setattr(p['knees'][i], 'rotation_euler', (-.55 - .35 * math.sin(t * 6.5 + i * pi + .6), 0, 0)) for i in (0, 1)]
        p['head'].rotation_euler = (lerp(-.45, .30, ease((t - 1.15) / .25)), 0, .25 * math.sin(t * 2) * (1 - ease((t - 1.15) / .25))); blink_p(p, t, (.8, 1.2, 2.2)); bpy.context.view_layer.update(); h = p['elbows'][0].matrix_world @ Vector((0, .05, -.30)); g.location = h + Vector((.10, -.05, .05)); g.rotation_euler = (.1 * sw, -.08 + .1 * math.sin(t * 5), .3); e = ease(t / D); cam.put(lerp((-1.5, -3.0, 2.5), (-.8, -2.7, 1.25), e), lerp((.15, 0, .2), (.12, 0, .45), e), None, .05, t, roll=.14 - .1 * e)
    return f
def s_come():
    """A bright dot over the curve of the Earth turns into a space station."""
    globe(7, rot=(.9, .2, 2.0)); S = station(); sun((1.15, 0, .25), 3.2, '#fff6ea', .02); cam = Cam(30); R = random.Random(3); sm = mat('strk', '#dff0ff', emit=2.2); st = [(box((.02, 3.0, .02), (0, 0, 0), sm), R.uniform(-5, 5), R.uniform(-3, 6), R.uniform(0, 1)) for _ in range(34)]
    def f(t, D):
        k = (t / D); d = 130 * (1 - k) ** 1.7 + 10; S.location = (1.0 * math.sin(t), d, lerp(6, 2.6, k)); S.rotation_euler = (.10, .20 * math.sin(t * 1.3) + .1, 0)
        for o, x, z, a in st: o.location = (x + (1.2 if x > 0 else -1.2), 40 - ((t * 2.0 + a) % 1) * 46, z)
        cam.put((0, -3, 2.0), (0, 30, lerp(3.2, 7.2, k)), None, .05 + .25 * k, t * (1 + 3 * k), roll=.1 * math.sin(t))
    return f
def s_face():
    """His visor fills with the thing that is coming."""
    globe(9, rot=(.4, .6, 1.0)); ladder(); p = theo('wow', True); perch(p, -1.32); S = station(.028); S.parent = p['helm']; cam = Cam(50, 4); g, _ = boxed()
    def f(t, D):
        k = t / D; sh = .006 * math.sin(t * 50) * k; p['head'].rotation_euler = (.0, sh, .12 * math.sin(t * 2)); arm(p, 1, 2.75, -.50, .15); arm(p, 0, 1.55, .1, .9); S.location = (lerp(-.10, -.06, k), .262, lerp(.06, .09, k)); q = lerp(.10, 1.0, k ** 1.6); S.scale = (.010 * q * 1.2,) * 3; S.rotation_euler = (pi / 2, .2, 0); g.location = (-.22, -.62, .05 + .02 * math.sin(t * 20) * k); g.rotation_euler = (.15, .05, .3); blink_p(p, t, (.5, .75)); cam.put(lerp((.35, -2.6, .40), (.10, -1.75, .32), ease(k)), (-.0, -.2, .29), (0, -.42, .3), .012 + .02 * k, t * 2)
    return f
def pizza(r=.19, parent=None, slice_=None):
    g = empty(parent=parent, name='pizza'); cr = mat('crust', '#d99a4a', .7, bump=.6, bump_scale=12, vary=.25); ch = mat('cheese', '#ffcf52', .35, bump=.7, bump_scale=9, vary=.15, coat=.3); pp = mat('pep', '#b8281c', .4, coat=.4, vary=.15); cyl(r, .018, (0, 0, .009), cr, parent=g); _torus(r - .012, .016, (0, 0, .018), cr, g); cyl(r - .02, .008, (0, 0, .022), ch, parent=g); [cyl(r * .17, .006, (r * d * math.cos(a), r * d * math.sin(a), .029), pp, parent=g) for d, a in [(.0, 0)] + [(.58, i * 2 * pi / 7 + .2) for i in range(7)]]; return g
def s_phone():
    """The order comes in. Nobody reads the address twice, except Theo."""
    world('#ffdcae', .55); area((-1.5, -2, 2.5), (0, 0, .5), 1.4, 60, '#fff0d8'); area((2, .5, 2), (0, 0, .5), 1, 34, '#ffb066'); ct = box((4, 1.6, .08), (0, .35, -.04), mat('counter', '#c9854a', .35, bump=.2, bump_scale=3, vary=.15, coat=.4), bevel=.02); box((6, .2, 4), (0, 3.2, 1.2), mat('pwall', '#b8432f', .8)); tl = mat('ptile', '#fff4e2', .3, coat=.4); boxes([((.46, .05, .22), (-2.6 + (i % 11) * .5 + .25 * ((i // 11) % 2), 3.07, .2 + (i // 11) * .26)) for i in range(88)], tl); hp = [ball(.14, (x, 2.0, 2.0), mat('lamp', '#ffe2a0', emit=8), seg=24) for x in (-.9, .1, 1.1)]
    pz = pizza(.30); pz.location = (-.38, .28, .0); p = theo('happy'); p['root'].location = (.34, 1.05, -.95); p['root'].rotation_euler.z = pi + .25; G = empty((.03, -.28, .30)); G.rotation_euler = (-.22, 0, .0); bd = box((.30, .022, .58), (0, 0, 0), mat('pb', '#15181e', .2, coat=1), parent=G, bevel=.02); sc = box((.272, .004, .545), (0, -.0125, 0), mat('ps', '#fffdf6', .4, emit=.55), parent=G); K = mat('pk', '#1b2030', .5); Rr = mat('pr', '#e0362c', .5, emit=.3); box((.272, .004, .10), (0, -.0145, .222), Rr, parent=G); text('NEW ORDER', .036, (0, -.018, .222), mat('wh', '#ffffff', emit=1), parent=G, depth=.0005); ln = [text('1 LARGE', .044, (0, -.016, .125), K, parent=G, depth=.0005), text('PEPPERONI', .040, (0, -.016, .070), K, parent=G, depth=.0005)]; ad = empty((0, -.016, -.05), G); text('ADDRESS:', .030, (0, 0, .035), K, parent=ad, depth=.0005); text('UP', .125, (-.028, 0, -.055), Rr, parent=ad, depth=.0008); ar = empty((.088, 0, -.055), ad); cyl(.028, .002, (0, 0, .018), Rr, parent=ar, rot=(pi / 2, 0, 0)); cam = Cam(44, 5)
    bpy.data.objects.remove(ar.children[0]); tri = bpy.data.meshes.new('tri'); tri.from_pydata([(-.034, 0, .0), (.034, 0, .0), (0, 0, .046), (-.013, 0, -.045), (.013, 0, -.045), (.013, 0, 0), (-.013, 0, 0)], [], [(0, 1, 2), (3, 4, 5, 6)]); tri.materials.append(Rr); o = bpy.data.objects.new('tri', tri); bpy.context.collection.objects.link(o); o.parent = ar
    def f(t, D):
        k = ease((t - 2.95) / .22); ov = 1 + .22 * math.sin(min(pi, max(0, t - 3.1) * 9)); ad.scale = (max(.001, k * ov),) * 3; ar.location.z = -.055 + .012 * math.sin(t * 14); b = 1 - ease(t / .3); G.location = (.03 + .004 * math.sin(t * 60) * (t < .45), -.28, .30 - .5 * b); arm(p, 0, 1.0, .1, 1.2); arm(p, 1, 1.0, .1, 1.2); p['head'].rotation_euler = (-.22 + .55 * ease((t - 3.3) / .25), 0, .1 * math.sin(t * 2)); blink_p(p, t, (1.2, 3.2)); e = ease(t / D); cam.put(lerp((-.05, -1.45, .50), (.03, -1.12, .42), e), lerp((.05, 0, .36), (.04, 0, .33), e), (.03, -.29, .30), .004, t)
    return f
def street(n=12):
    from frozen import cafe_street
    return cafe_street(n)[0]
def s_up():
    """Camera tips back: the ladder just keeps going."""
    from frozen import step
    C = street(8); L = ladder(0, 400); L.location = (0, 1.6, 0); p = theo('wow'); g = onback(p); p['root'].location = (-.55, .55, 0); p['root'].rotation_euler.z = .2; cam = Cam(20)
    def f(t, D):
        step(C, t); k = ease((t - .35) / .9); p['head'].rotation_euler = (lerp(0, .75, ease((t - .1) / .5)), 0, 0); arm(p, 0, 2.2 * ease((t - .4) / .4), .35, 1.9 * ease((t - .4) / .4)); cam.put(lerp((-.2, -2.5, 1.3), (-.2, -2.0, .8), k), lerp((0, 1.6, 2.0), (0, 3.4, 9.5), k), None, .02, t)
    return f
def s_climb():
    """One rung a second, past the awnings."""
    from frozen import step
    C = street(12); L = ladder(0, 400); L.location = (0, 1.6, 0); p = theo('happy'); g = onback(p); [q[0]['head'].rotation_euler.__setattr__('x', .6) for q in C]; cam = Cam(26)
    def f(t, D):
        step(C, t, .35); dz = climb(p, t, 1.3); p['root'].location = (0, 1.18, .30 + .36 * t + dz); p['head'].rotation_euler = (.35, 0, .25 * math.sin(t * 2.2)); e = ease(t / D); z = p['root'].location.z; cam.put(lerp((1.5, -1.9, 1.1), (1.9, -1.8, 3.3), e), lerp((0, 1.4, 1.5), (0, 1.4, z + .8), e), None, .02, t)
    return f
def peak():
    """Everest: a steep snowy pyramid with ridges. Summit at the origin of the returned object."""
    import numpy as np
    n = 230; u = np.linspace(-1, 1, n); g = np.sign(u) * np.abs(u) ** 1.35 * 46; X, Y = np.meshgrid(g, g); r = np.hypot(X, Y); a = np.arctan2(Y, X); rid = np.abs(np.sin(a * 1.5 + .4)) * .30 + np.abs(np.sin(a * 3.5 + r * .05)) * .10; Z = -(r ** .93) * (.72 + rid)
    Z += np.array([noise.fractal(Vector((x * .16, y * .16, 3)), 1, 2, 5) for x, y in zip(X.ravel(), Y.ravel())]).reshape(n, n) * np.minimum(r * .16, 3.2); idx = np.arange(n * n).reshape(n, n); F = np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], -1).reshape(-1, 4); me = bpy.data.meshes.new('peak'); me.from_pydata(np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1).tolist(), [], F.tolist()); me.polygons.foreach_set('use_smooth', [True] * len(F))
    m, nt, p = new_('snow'); ge = nt.nodes.new('ShaderNodeNewGeometry'); se = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(ge.outputs['Normal'], se.inputs[0]); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .5; nz.inputs['Detail'].default_value = 7; nt.links.new(ge.outputs['Position'], nz.inputs['Vector']); ad = nt.nodes.new('ShaderNodeMath'); ad.operation = 'MULTIPLY_ADD'; ad.inputs[1].default_value = .55; nz.inputs['Scale'].default_value = 1.1; nt.links.new(nz.outputs[0], ad.inputs[0]); nt.links.new(se.outputs[2], ad.inputs[2]); rr = nt.nodes.new('ShaderNodeValToRGB'); e = rr.color_ramp.elements; e[0].position = .93; e[0].color = rgb('#4b5468'); e[1].position = .97; e[1].color = rgb('#fbfdff'); nt.links.new(ad.outputs[0], rr.inputs[0]); nt.links.new(rr.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .6; haze(m, rgb('#a9d2f7'), .0035); me.materials.append(m); o = bpy.data.objects.new('peak', me); bpy.context.collection.objects.link(o); return o
def s_everest():
    """Higher than the top of the world. The climber who just got there is not pleased."""
    from chair import clouds_below
    sky('#0b46a8', '#3f8fe6', '#cfe8ff', .95); clouds_below(-34, 60); sun((.85, 0, .7), 5, '#fff3dc', .01); area((-2, -5, 2), (0, 0, 1), 3, 160, '#dbeaff'); M = peak(); M.location = (4.3, 5.2, -1.5); L = ladder(-40, 60); p = theo('happy'); g = onback(p); q = person(shirt='#ff8a2a', pants='#2f4f9a', skin='#f0c6a4', hair='#3a2418', hood=True, face='wow', cap='#ff8a2a'); lids(q); stand(q); q['root'].location = (4.1, 4.9, -1.75); q['root'].scale = (1.15,) * 3; q['root'].rotation_euler.z = pi * .80; fl = empty((4.95, 5.1, -1.9)); cyl(.03, 2.3, (0, 0, 1.15), mat('pole', '#dfe3e8', .3, .7), parent=fl); fg = box((.9, .02, .5), (.47, 0, 2.0), mat('flag', '#ffe14a', .7), parent=fl); cam = Cam(27)
    def f(t, D):
        dz = climb(p, t, 2.4); L.location.z = -(.72 * t % RUNG); p['root'].location = (0, -.42, -.2 + dz); p['head'].rotation_euler = (.0, 0, -.75 * ease((t - .5) / .25) * (1 - ease((t - 1.9) / .2))); q['head'].rotation_euler = (.25, 0, .1); arm(q, 0, 2.4 * ease((t - .7) / .25), .5, .5); arm(q, 1, 2.4 * ease((t - .7) / .25), .5, .5); blink_p(q, t, (.9,)); fg.rotation_euler.z = .25 * math.sin(t * 11); e = ease(t / D); cam.put(lerp((-1.9, -5.2, 2.6), (-1.6, -4.6, 2.2), e), lerp((1.1, 1, .1), (1.2, 1, .0), e), None, .02, t)
    return f
def thin(h=9, R=70):
    """Edge of space by day: nearly black above, bright blue rim."""
    sky('#01030c', '#06164a', '#3f9cf0', 1.0, horizon=.0); g = earth(R); g.location = (0, R * .22, -R - h); g.rotation_euler = (.9, .1, .4); atmos(R * 1.03, g, '#8fd0ff'); sun((.9, 0, -.55), 5, '#fff4e2', .01); area((-3, -5, 2.5), (0, 0, 1), 3, 240, '#bcd8ff'); return g
def s_boil():
    """One drop leaves his lip, and boils before it can fall."""
    thin(); L = ladder(); p = theo('wow'); perch(p, -1.05); g = onback(p); g.location.y = -.14; dm = bpy.data.materials.new('drop'); dm.use_nodes = True; b = dm.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = rgb('#9fe0ff'); b.inputs['Roughness'].default_value = .03; b.inputs['Coat Weight'].default_value = 1; see_through(dm, b.outputs[0], .45, (.8, .95, 1, 1)); d = ball(.11, (0, 0, 0), dm, seg=48); bm = mat('bb', '#ffffff', .05, coat=1, emit=.6); R = random.Random(4); B = [(ball(1, (0, 0, 0), bm, d, seg=16), R.uniform(0, 1), Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized() * R.uniform(.02, .075), R.uniform(.010, .024)) for _ in range(26)]; sm = mat('stm', '#f4fbff', 1, sss=.3, emit=.25); see_through(sm, sm.node_tree.nodes['Principled BSDF'].outputs[0], .45); S = [(ball(1, (0, 0, 0), sm, seg=20), Vector((R.gauss(0, 1), R.gauss(0, .5), R.gauss(.35, 1))).normalized() * R.uniform(.25, .75), R.uniform(.05, .13)) for _ in range(16)]; cam = Cam(40, 5)
    def f(t, D):
        arm(p, 0, .5, .5, .3); arm(p, 1, 2.5, -.62, .2); k = max(0, t - 1.9); q = ease(k / .45); P0, P1 = Vector((0, -.60, .36)), Vector((.16, -1.0, .15)); dp = P0.lerp(P1, q) + Vector((0, 0, .10 * math.sin(pi * q))); pop_ = t > 3.95; d.location = dp + Vector((.01 * math.sin(t * 40), 0, .01 * math.cos(t * 37))) * ease((t - 2.8) / .5); w = .14 * ease((t - 2.7) / .8); d.scale = tuple((.25 + .75 * q) * (1 + w * math.sin(t * v + o)) for v, o in ((31, 0), (27, 2), (35, 4))); d.hide_render = k <= 0 or pop_
        for o, a, v, r in B: u = (t * 2.6 + a) % 1; o.hide_render = pop_ or t < 2.6; o.location = v + Vector((0, 0, .05 * u)); o.scale = (r * u * ease((t - 2.6) / .8) + 1e-4,) * 3
        for o, v, r in S: u = t - 3.95; o.hide_render = u <= 0; u = max(0, u); o.location = P1 + v * (1 - math.exp(-u * 4)); o.scale = (r * (1 + 2 * u) * max(0, 1 - u / .62) + 1e-4,) * 3
        p['head'].rotation_euler = (-.12 * ease((t - 2.0) / .3) + .15 * ease((t - 4.0) / .1), 0, .55 * math.sin(t * 1.6) * (1 - ease((t - 1.5) / .3))); blink_p(p, t, (.9, 2.4, 4.1)); e = ease((t - 1.4) / 1.3); cam.put(lerp((-.7, -4.2, .9), (.10, -2.9, .42), e), lerp((0, 0, .25), (.04, -.3, .28), e), lerp((0, -.3, .3), (.16, -1.0, .15), e), .01, t)
    return f
def s_suit():
    """Helmet on. Clunk."""
    thin(); ladder(); p = theo('happy', True); perch(p, -1.05); g = onback(p); g.location.y = -.30; cam = Cam(40, 5)
    def f(t, D):
        k = ease((t - .12) / .42); b = .04 * math.sin(min(pi, max(0, t - .54) * 12)); p['helm'].location = (0, .02, lerp(.95, .20, k) - b); [arm(p, i, lerp(2.95, 2.45, k), -.34, lerp(.15, .55, k)) for i in (0, 1)]
        if t > .75: q = ease((t - .75) / .2); arm(p, 0, lerp(2.45, .9, q), lerp(-.34, .5, q), lerp(.55, 1.9, q)); arm(p, 1, lerp(2.45, 2.5, q), lerp(-.34, -.62, q), lerp(.55, .2, q))
        p['head'].rotation_euler = (.06 - b * 2, 0, 0); blink_p(p, t, (.56,)); cam.put(lerp((.25, -3.3, .60), (.05, -2.75, .5), ease(t / D)), (0, -.2, .36), (0, -.4, .4), .008, t)
    return f
def s_space():
    """He leans out, waiting to float. Nothing."""
    globe(9, rot=(.3, .5, .2)); ladder(); p = theo('happy', True); g = onback(p); g.location.y = -.30; cam = Cam(27)
    def f(t, D):
        k = ease((t - .9) / .5) * (1 - ease((t - 2.3) / .25)); perch(p, -.90); s = .10 * math.sin(t * 9) * k; arm(p, 1, lerp(2.5, 2.6, k), -.62, .2); arm(p, 0, lerp(.4, .5, k), lerp(.2, 1.45, k) + s * 2, .2); p['legs'][0].rotation_euler = (.9 * k + s, 0, -.25 * k); p['knees'][0].rotation_euler = (-.5 * k, 0, 0); p['root'].rotation_euler.y = .14 * k; p['head'].rotation_euler = (-.5 * ease((t - 2.35) / .2) + .1, 0, .35 * math.sin(t * 2)); blink_p(p, t, (.5, 2.3)); e = ease(t / D); cam.put(lerp((-2.6, -4.6, 2.0), (-1.9, -4.2, 1.2), e), lerp((.1, 0, -.1), (.1, 0, .0), e), None, .03, t)
    return f
def s_fall():
    """A slice of pepperoni slips off and drops straight down. Then his foot does."""
    globe(13, rot=(.7, .5, 2.6)); L = ladder(-14, 30); p = theo('wow', True); g, l = boxed(); l.rotation_euler.x = -1.9; pz = pizza(.19, g); pz.location.z = .02; pm = mat('pep2', '#c22a1c', .4, coat=.4); pe = [cyl(.085, .014, (0, 0, 0), pm) for _ in range(3)]; cam = Cam(23)
    def f(t, D):
        sl = ease((t - 2.9) / .16); sw = math.sin(max(0, t - 2.9) * 7) * math.exp(-max(0, t - 2.9) * .8) * sl; perch(p, -.92 - .30 * sl); arm(p, 1, lerp(2.5, 2.95, sl), lerp(-.6, -.25, sl), .15); serve(p, 0, 1.15 + .15 * sl, .75); p['root'].rotation_euler.y = .18 * sw
        for i in (0, 1): p['legs'][i].rotation_euler = ((.5 * math.sin(t * 13 + i * pi)) * sl, 0, 0); p['knees'][i].rotation_euler = (-(.5 + .4 * math.sin(t * 13 + i * pi)) * sl, 0, 0)
        bpy.context.view_layer.update(); h = p['elbows'][0].matrix_world @ Vector((0, .05, -.30)); g.location = h + Vector((.02, -.10, .05)); g.rotation_euler = (.10, .12, -.1)
        for i, o in enumerate(pe): u = t - .55 - i * .48; q = max(0, u); o.hide_render = u < 0; s0 = Vector((h.x + .18, h.y - .22, h.z + .06)); o.location = s0 + Vector((.22 * min(q, .35), -.1 * min(q, .35), .25 * min(q, .2) - 3.2 * q * q)); o.rotation_euler = (q * 7 + i, q * 4, 0)
        p['head'].rotation_euler = (-.55, 0, lerp(-.5, .2, sl)); blink_p(p, t, (.45, 1.9)); e = ease((t - .5) / 1.6); cam.put(lerp((.3, -2.1, 2.1), (.25, -1.9, 2.5), e), lerp((.25, -.3, -.2), (.25, -.45, -1.6), e), None, .03, t)
    return f
def s_hold():
    """Day sixteen. A dot on the horizon. He gets the box ready."""
    globe(8, rot=(.5, .3, 3.4)); ladder(); p = theo('happy', True); g, _ = boxed(); S = station(); gl = ball(1.9, (0, 0, 0), mat('glint', '#ffffff', emit=14), S, seg=16); cam = Cam(27)
    def f(t, D):
        k = ease((t - 1.9) / .4); p['root'].location = (0, -.20, -.92); p['root'].rotation_euler = (0, 0, pi / 2 * .9); stand(p); arm(p, 0, 2.3, -.15, .3); arm(p, 1, lerp(1.0, 1.62, k), .1, lerp(1.3, .05, k)); bpy.context.view_layer.update(); h = p['elbows'][1].matrix_world @ Vector((0, .02, -.31)); g.location = h + Vector((-.14, 0, .06)); g.rotation_euler = (0, 0, pi / 2); S.location = (lerp(-46, -37, t / D), 46, lerp(6, 10.5, t / D)); S.rotation_euler = (.2, 0, .5); gl.scale = (1 + .5 * math.sin(t * 12),) * 3; p['head'].rotation_euler = (.05, 0, .12 * math.sin(t * 2)); blink_p(p, t, (.7, 1.8)); e = ease(t / D); cam.put(lerp((2.1, -3.6, .9), (1.7, -3.3, .7), e), lerp((-1.0, 2, .15), (-1.05, 2, .15), e), None, .02, t)
    return f
def s_pass():
    """Whoosh. Seventeen thousand miles an hour does not stop for a pizza."""
    globe(8, rot=(.5, .3, 3.4)); ladder(); p = theo('wow', True); g, _ = boxed(); S = station(.55); R = random.Random(6); sm = mat('strk', '#dff0ff', emit=3); st = [(box((R.uniform(2, 5), .015, .015), (0, 0, 0), sm), R.uniform(-3, 5), R.uniform(-2, 3), R.uniform(-3, 3)) for _ in range(26)]; cam = Cam(25)
    def f(t, D):
        x = (t - 1.66) / .30; S.location = (lerp(-34, 34, x), 2.6, 1.1); S.rotation_euler = (.5, .0, .25); S.hide_render = False; hit = max(0, t - 1.78); w = math.exp(-hit * 2.2) * (hit > 0); sp = ease(hit / .9)
        for o, y, z, a in st: o.location = (lerp(-20, 34, (t - 1.60) / .34) + a * 2, y, z); o.hide_render = not -.2 < (t - 1.60) / .34 < 1.2
        p['root'].location = (0, -.20, -.92); p['root'].rotation_euler = (0, 0, pi / 2 * .9 + .9 * ease(hit / .12) * 1.0); stand(p); arm(p, 0, 2.3, -.15, .3); arm(p, 1, 1.62 + .25 * w * math.sin(t * 40), .1, .05); p['body'].rotation_euler = (-.25 * w * math.sin(t * 30), .2 * w, 0); bpy.context.view_layer.update(); h = p['elbows'][1].matrix_world @ Vector((0, .02, -.31)); g.location = h + Vector((-.14 * math.cos(.9 * ease(hit / .12)), 0, .06)); g.rotation_euler = (0, 0, pi / 2 + 14 * (1 - math.exp(-hit * 2.2)))
        p['head'].rotation_euler = (.0, .1 * w * math.sin(t * 35), -1.0 * ease((hit - .05) / .15) + 1.0 * ease((hit - .62) / .2)); blink_p(p, t, (.6, 2.25, 2.55)); cam.put(lerp((.6, -3.7, .75), (.35, -3.3, .6), ease(t / D)), (-.25, 0, .10), None, .015 + .35 * w, t * (1 + 8 * (w > .1)))
    return f
def s_orbit():
    """The whole planet, one very tall ladder, and a very fast customer."""
    stars(); g = earth(1.0); g.rotation_euler = (.35, .1, 4.3); atmos(1.03, g); sun((1.0, .1, -.55), 5, '#fff4e2', .01); area((-3, -4, 2), (0, 0, 0), 2, 60, '#a8ccff'); P = empty(); m = mat('ld', '#ffc21f', .4, emit=.5); boxes([((.016, .016, .36), (q * .034, 0, 1.17)) for q in (1, -1)] + [((.07, .012, .010), (0, 0, 1.0 + i * .035)) for i in range(11)], m, P); P.rotation_euler = (.30, .22, 0); S = station(.022); ring = _torus(1.36, .004, (0, 0, 0), mat('rg', '#ffe14a', .5, emit=2.5)); tr = [ball(.030 * (1 - i / 16), (0, 0, 0), mat('tr%d' % i, '#ffe14a', emit=3), seg=10) for i in range(14)]; O = empty(); O.rotation_euler = (1.25, .22, 0); ring.parent = O; S.parent = O; [setattr(o, 'parent', O) for o in tr]; cam = Cam(30)
    th = theo('wow', True, scale=.15); th['root'].parent = P; th['root'].location = (0, -.04, 1.32); th['root'].rotation_euler.z = pi; stand(th)
    def f(t, D):
        a = .9 - 2 * pi * (t / D) * 1.15; S.location = (1.36 * math.cos(a), 1.36 * math.sin(a), 0); S.rotation_euler = (pi / 2, 0, a)
        for i, o in enumerate(tr): b = a + .07 * (i + 1.2); o.location = (1.36 * math.cos(b), 1.36 * math.sin(b), 0)
        arm(th, 0, 2.6, .3 + .2 * math.sin(t * 10), .1); g.rotation_euler.z = 4.3 + .05 * t; cam.put(lerp((.6, -4.2, 1.2), (.3, -4.7, 1.1), ease(t / D)), (.04, 0, .16), None, .01, t)
    return f
def s_catch():
    """An astronaut leans out of the hatch. Got it."""
    globe(8, rot=(.5, .3, 3.4)); ladder(); p = theo('happy', True); g, _ = boxed(); S = station(.8); a = theo('happy', True); [c for c in ()]; a['root'].parent = None; H = empty(); hm = mat('hat', '#9aa4b0', .4, .6); _torus(.62, .09, (0, 0, 0), mat('hy', '#ffb52e', .4), H, (0, pi / 2, 0)); cyl(.60, .1, (.12, 0, 0), mat('hd', '#0c1420', .8), parent=H, rot=(0, pi / 2, 0)); cyl(.72, 3.2, (1.75, 0, 0), mat('hw', '#f2f4f7', .35, .15, coat=.3), parent=H, rot=(0, pi / 2, 0)); box((7, .3, .3), (3.5, 0, 1.0), hm, parent=H); [box((1.9, .05, 3.2), (3.2 + i * 2.1, 0, 2.9), mat('pn', '#1f3f9a', .2, .3, coat=.6, emit=.06), parent=H) for i in range(3)]; bpy.data.objects.remove(S) if False else setattr(S, 'location', (0, 0, -500)); cam = Cam(25)
    def f(t, D):
        v = (t - .78); x = -.95 - (v * 11 if v < 0 else v * 11) * -1.0; hx = lerp(-11, -1.90, ease((t + .15) / .95) ** 1.3) if t < .80 else -1.90; go = max(0, t - 1.0); hx -= 16 * go * go; H.rotation_euler = (0, 0, pi); H.location = (hx, -.2, .25 + .03 * math.sin(t * 6)); got = t > .86
        a['root'].location = (hx + .15, -.22, -.18 + H.location.z - .25); a['root'].rotation_euler = (0, .9, 0); a['root'].rotation_euler = (-.75, 0, -pi / 2); stand(a); arm(a, 0, 2.2, .05, .1); arm(a, 1, 2.2, .05, .1); a['head'].rotation_euler = (.55, 0, .3); [setattr(q, 'rotation_euler', (-.1, 0, 0)) for q in a['legs']]; blink_p(a, t, (.5,))
        p['root'].location = (.35, -.20, -.92); p['root'].rotation_euler = (0, 0, pi / 2 * .9 + .75 * ease((t - 1.0) / .2)); stand(p); arm(p, 0, 2.3, -.15, .3); arm(p, 1, lerp(1.62, 2.7, ease((t - .95) / .15)), .1, .05); p['head'].rotation_euler = (.05, 0, 0); blink_p(p, t, (.3,)); bpy.context.view_layer.update(); h = p['elbows'][1].matrix_world @ Vector((0, .02, -.31)); q = (a['elbows'][0].matrix_world @ Vector((0, .02, -.31)) + a['elbows'][1].matrix_world @ Vector((0, .02, -.31))) / 2; g.location = h + Vector((-.14, 0, .06)) if not got else q + Vector((.12, 0, .04)); g.rotation_euler = (0, 0, pi / 2); cam.put(lerp((.3, -4.3, .9), (.2, -3.9, .75), ease(t / D)), (-.72, 0, .12), None, .02 + .1 * (got and t < 1.1), t * 4)
    return f
def starry(r, m, parent, loc):
    me = bpy.data.meshes.new('star'); vs = [(0, -.012, 0)] + [(r * (1 if i % 2 == 0 else .45) * math.sin(i * pi / 5), 0, r * (1 if i % 2 == 0 else .45) * math.cos(i * pi / 5)) for i in range(10)]; me.from_pydata(vs, [], [(0, i + 1, (i + 1) % 10 + 1) for i in range(10)]); me.materials.append(m); o = bpy.data.objects.new('star', me); bpy.context.collection.objects.link(o); o.parent = parent; o.location = loc; return o
def s_star():
    """Inside the station, drifting, holding a stiff slice. One star."""
    world('#dfe8f2', .45); W = mat('cabin', '#e6eaf0', .5, vary=.04); tb = cyl(1.5, 13, (0, 1, .2), W, rot=(pi / 2, 0, 0)); [_torus(1.48, .05, (0, -1.5 + i * 1.3, .2), mat('cr', '#9fb0c2', .4, .4), None, (pi / 2, 0, 0)) for i in range(6)]; cyl(.55, .1, (0, 6.0, .3), mat('win', '#2f86e0', emit=2.2), rot=(pi / 2, 0, 0)); _torus(.58, .07, (0, 5.9, .3), mat('wr', '#7f8fa2', .4, .5), None, (pi / 2, 0, 0)); R = random.Random(2); cs = ['#ffb52e', '#3fa7ff', '#e0362c', '#39b06a', '#f2f2f2']
    for i in range(26): a = R.choice((.2, .9, 2.2, 2.95, 3.6, 5.8)) + R.uniform(-.12, .12); box((R.uniform(.2, .45), R.uniform(.25, .6), .12), (1.38 * math.cos(a), R.uniform(0, 5), .2 + 1.38 * math.sin(a)), mat('kit%d' % i, cs[i % 5], .6), (0, -a + pi / 2, 0), bevel=.02)
    area((0, -1.0, 1.55), (0, .5, 0), 1.0, 60, '#fff6ea'); area((-1.0, -2, .5), (0, .3, .2), .8, 24, '#bcd8ff'); p = astro('sad'); lids(p); sl = empty(); me = bpy.data.meshes.new('sl'); me.from_pydata([(0, 0, 0), (-.09, .26, 0), (.09, .26, 0), (0, 0, .02), (-.09, .26, .02), (.09, .26, .02)], [], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]); me.materials.append(mat('ch', '#ffcf52', .4, coat=.3)); so = bpy.data.objects.new('sl', me); bpy.context.collection.objects.link(so); so.parent = sl; cyl(.022, .2, (0, .265, .012), mat('cr2', '#d99a4a', .7), parent=sl, rot=(0, pi / 2, 0)); [cyl(.026, .008, q, mat('pp', '#b8281c', .4), parent=sl) for q in ((0, .2, .024), (.02, .12, .024))]; fm = mat('ice', '#dff4ff', .1, coat=1, emit=.3); [ball(.011, (R.uniform(-.05, .05), R.uniform(.1, .25), .026), fm, sl, seg=8) for _ in range(14)]
    C = empty(); box((.84, .03, .46), (0, 0, 0), mat('card', '#ffffff', .5, emit=.35), parent=C, bevel=.03); Y, G = mat('sy', '#ffb81f', .4, emit=.8), mat('sg', '#c7cdd6', .6); ST = [starry(.072, Y if i == 0 else G, C, (-.30 + i * .15, -.022, .10)) for i in range(5)]; text('PIZZA WAS COLD.', .078, (0, -.02, -.09), mat('ct', '#1b2030', .5), parent=C, depth=.001); cam = Cam(33)
    def f(t, D):
        p['root'].location = (.02, .35, -1.0 + .04 * math.sin(t * 1.5)); p['root'].rotation_euler = (.10 * math.sin(t), .10 * math.sin(t * 1.2), pi); arm(p, 1, 1.0, .25, 1.45); arm(p, 0, .5, .9, .5); [setattr(p['legs'][i], 'rotation_euler', (.5 + .1 * math.sin(t * 1.6 + i), 0, 0)) for i in (0, 1)]; [setattr(p['knees'][i], 'rotation_euler', (-.9, 0, 0)) for i in (0, 1)]; p['head'].rotation_euler = (-.1, .12 * math.sin(t * 2), .2 * math.sin(t * 1.3)); blink_p(p, t, (.4, 1.5)); bpy.context.view_layer.update(); h = p['elbows'][1].matrix_world @ Vector((0, .05, -.30)); sl.location = h + Vector((0, -.05, .20)); sl.rotation_euler = (-1.2, .2 * math.sin(t * 2), .4)
        k = ease((t - .25) / .25); C.scale = (max(.001, k * (1 + .12 * math.sin(min(pi, max(0, t - .4) * 9)))),) * 3; C.location = (.02, -.25, 1.10 + .015 * math.sin(t * 2)); C.rotation_euler = (-.05, .05 * math.sin(t * 1.7), 0); q = ease((t - .6) / .15); ST[0].scale = (1 + .5 * math.sin(min(pi, max(0, t - .6) * 8)),) * 3; cam.put(lerp((.1, -2.85, .40), (0, -2.55, .42), ease(t / D)), (0, 0, .40), None, .01, t)
    return f
def s_cta():
    """He turns the box round: TIPS. Then he remembers the way down."""
    globe(9, rot=(.5, .2, 4.6)); ladder(); p = theo('happy', True); g, _ = boxed(None, 'TIPS?'); cam = Cam(27)
    def f(t, D):
        perch(p, -.92); arm(p, 1, 2.5, -.62, .2); k = ease((t - .1) / .3); dn = ease((t - 2.75) / .25); arm(p, 0, 1.15, .12, .9); g.location = (.14, -.66, .05 + .02 * math.sin(t * 6)); g.rotation_euler = (lerp(.2, 1.35, k), 0, lerp(1.4, .06, k) + .05 * math.sin(t * 4)); p['head'].rotation_euler = (.05 - .75 * dn, .12 * math.sin(t * 3) * (1 - dn), .0); blink_p(p, t, (.6, 1.9, 3.4)); e = ease(t / 2.5); z = ease((t - 2.7) / 1.2); loc = lerp((.3, -2.9, .70), (.05, -2.7, .5), e); cam.put(lerp(loc, (.5, -3.4, 4.6), z), lerp((0, -.2, .22), (.05, -.2, -1.2), z), None, .02, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
