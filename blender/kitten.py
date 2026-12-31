"""Sample episode: the kitten that doubled every night. Usage: python kitten.py SHOT OUT_DIR [first] [last] [step] [--draft]
Safe to stop and rerun: finished frames are skipped. Use step 2 for the daily render.
World units: the cat always sits 1.25 units tall; every place is built in metres and scaled around it."""
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
FPS = 24
SHOTS = {'window': 3.6, 'table': 6.5, 'street': 2.85, 'city': 3.55, 'bed': 2.8}   # seconds, matched to the narration
DAY = ('#1f6fd6', '#6fb3f0', '#dcefff')

def life(c, t, look=(0, 0), blinks=(1.1, 2.9), sway=1.0):
    c['head'].rotation_euler = (look[1] + .03 * math.sin(t * 1.7), .05 * math.sin(t * 1.1 + 1), look[0] + .05 * math.sin(t * .9))
    c['tail'].rotation_euler = (0, 0, sway * .16 * math.sin(t * 2.3)); b = 1 + .008 * math.sin(t * 2.6); z = c.get('size', 1); c['root'].scale = (b * z, z, z)
    blink(c, t, blinks)

def room(k, parent=None):
    """Bedroom in metres (scale k). Window wall at y=0, room extends to -y; window centred at x=0, z=1.45."""
    g = empty(name='room'); g.scale = (k,) * 3
    W = mat('plaster', '#8fb7c9', .9, bump=.15, bump_scale=8); T = mat('wtrim', '#fbf6ea', .35); F = mat('boards', '#a9713f', .35, bump=.15, bump_scale=4, vary=.25)
    ww, z0, z1 = .75, .85, 2.15
    for s in (1, -1): box((3, .15, 3), (s * (ww + 1.5), 0, 1.5), W, parent=g)
    box((ww * 2, .15, z0), (0, 0, z0 / 2), W, parent=g); box((ww * 2, .15, 3 - z1), (0, 0, (3 + z1) / 2), W, parent=g)
    for i in range(24): box((.205, 6, .04), (-2.4 + i * .21, -3, -.02), F, parent=g, bevel=.004)
    for s in (1, -1): box((.09, .24, z1 - z0 + .1), (s * (ww + .02), -.03, (z0 + z1) / 2), T, parent=g, bevel=.012)
    box((ww * 2 + .2, .24, .09), (0, -.03, z1 + .03), T, parent=g, bevel=.012); box((ww * 2 + .4, .42, .06), (0, -.13, z0), T, parent=g, bevel=.015)
    box((.045, .06, z1 - z0), (0, .02, (z0 + z1) / 2), T, parent=g, bevel=.006); box((ww * 2, .064, .045), (0, .02, 1.62), T, parent=g, bevel=.006)
    C = mat('curtain', '#f0605a', .85, sheen=.5, sss=.1)
    for s in (1, -1):
        vs, fs, n, m = [], [], 60, 14
        for i in range(n):
            for j in range(m):
                u, v = i / (n - 1), j / (m - 1); pinch = 1 - .45 * math.exp(-((v - .55) / .16) ** 2)
                vs.append((s * (1.32 - u * .62 * pinch), -.2 - .05 * math.sin(u * 34) * (.6 + .4 * v), 2.5 - v * 2.35))
        for i in range(n - 1):
            for j in range(m - 1): a = i * m + j; fs.append((a, a + 1, a + m + 1, a + m))
        me = bpy.data.meshes.new('cur'); me.from_pydata(vs, [], fs); me.materials.append(C); o = bpy.data.objects.new('cur', me); bpy.context.collection.objects.link(o); o.parent = g
        for p in me.polygons: p.use_smooth = True
    cyl(.018, 3, (0, -.2, 2.52), mat('rod', '#b98a3a', .25, 1), parent=g, rot=(0, math.pi / 2, 0))
    return g

def book(g, loc, col, rot, sz=(.2, .28, .035)):
    box(sz, loc, mat('cover', col, .5), (0, 0, rot), g, .004); box((sz[0] - .01, sz[1] - .01, sz[2] * .7), (loc[0] + .008, loc[1], loc[2]), mat('page', '#f5ecd6', .9), (0, 0, rot), g)

def window(end=False):
    """Hook: a giant eye fills the bedroom window, bent through a glass of water on the sill."""
    sky(*DAY, 1.0); c = cat(density=1.6); k = .20; g = room(k)
    # put the window in front of the cat's right eye
    ex, ey, ez = .125, -.232, .95; g.location = (ex - (0 if not end else 0), ey - .115, ez - 1.47 * k)
    gl, wt = water_glass((.36, -.15, .885), .26, g); book(g, (-.45, -.14, .90), '#2e6fb0', .3); book(g, (-.44, -.13, .937), '#f2b134', .1, (.17, .25, .03))
    girl = child(.98); girl['root'].parent = g; girl['root'].location = (-.42, -.85, 0)
    sun((.75, .1, .35), 3.2, '#fff0d8'); w = Vector(g.location)
    area(w + Vector((.0, -.62, .62)), w + Vector((0, 0, .25)), .35, 1.5, '#ffd2a0'); area(w + Vector((.45, -.35, .5)), w + Vector((.1, 0, .3)), .2, .6, '#cfe4ff')
    cam = Cam(25, 1.6)
    def f(t, D):
        e = ease(t / D); life(c, t, (0, 0), (1.25,) if not end else (.5, 2.3), 0); c['head'].rotation_euler = (.012 * math.sin(t * 1.5), 0, .02 * math.sin(t * 1.2))
        if end:
            for l in c['lids']: l.rotation_euler.x = LID + (1.62 - LID) * (.45 * ease(t / 1.0) + .55 * ease((t - 1.6) / .9))   # drifting off to sleep
        for r, s in zip(c['eyes'], (1, -1)): r.rotation_euler = (.10 * ease((t - .4) / .5) - (.05 if t < .4 else 0), 0, .16 * s - .30 * (1 - ease((t - .3) / .4)) + .10)
        girl['head'].rotation_euler = (-.22 * ease((t - .2) / .6), 0, -.12); girl['arms'][0].rotation_euler = (.5 * ease((t - .6) / .7), 0, 0)
        if end: cam.put(w + Vector(lerp((.34, -1.9, 1.2), (.24, -1.35, 1.3), e)) * k, w + Vector((.06, 0, 1.36)) * k, w + Vector((.2, -.1, 1.3)) * k, .003, t); return
        cam.put(w + Vector(lerp((.16, -2.75, 1.30), (.10, -2.15, 1.36), e)) * k, w + Vector(lerp((-.02, 0, 1.30), (.0, 0, 1.36), e)) * k, w + Vector((.2, -.1, 1.3)) * k, .004, t)
    return f

def table():
    """Night zero: an ordinary cat beside a glass of water in the sun; rainbow light on the table."""
    sky(*DAY, .75); c = cat(density=1.15); k = 2.7   # a real sitting cat is ~0.46 m, so 1 m = 2.7 units
    g = room(k); g.location = (-.5, 2.3, -.85 * k + .25)
    top = mat('table', '#8a5228', .28, bump=.12, bump_scale=3, vary=.35, coat=.3); box((8, 7, .12), (0, -1.8, -.06), top, bevel=.03).cycles.is_caustics_receiver = True
    gl, wt = water_glass((.60, -.52, .0), .52); gl.cycles.is_caustics_caster = wt.cycles.is_caustics_caster = True
    # dispersion: a small prism pendant scatters a spectrum over the wood (light streaks painted by spot gels)
    pr = cyl(.11, .42, (-.78, -.5, .11), glass('prism', '#ffffff', 1.55, 1.0), rot=(math.pi / 2, 0, .5), smooth=False); pr.data = pr.data.copy()
    bpy.data.objects.remove(pr); bpy.ops.mesh.primitive_cylinder_add(vertices=3, radius=.15, depth=.5, location=(-.74, -.5, .076), rotation=(math.pi / 2, math.pi, .55)); pr = bpy.context.object; pr.data.materials.append(glass('prism2', '#ffffff', 1.55, 1.0))
    for i, col in enumerate(['#ff2a1a', '#ff8a10', '#ffe21a', '#35e04a', '#22a8ff', '#6a3cff']):
        l = bpy.data.lights.new('ray', 'AREA'); l.shape = 'RECTANGLE'; l.size = .07; l.size_y = .5; l.energy = .25; l.color = rgb(col)[:3]; l.spread = .12
        o = bpy.data.objects.new('ray', l); bpy.context.collection.objects.link(o); o.location = (-.62 + i * .052, -.86 - i * .012, .5); o.rotation_euler = (0, 0, -.35); o.visible_camera = o.visible_glossy = o.visible_transmission = False
    lamp = sun((.95, 0, 2.75), 5.5, '#ffe3b8', .012); lamp.data.cycles.is_caustics_light = True
    area((-1.8, -3, 2.4), (0, 0, .7), 2, 130, '#ffeedd'); area((2.6, -1.2, 1.6), (0, 0, .6), 1, 22, '#bcd8ff')
    gl.modifiers.clear(); cam = Cam(52, 1.6)
    def f(t, D):
        e = ease(t / 3.6); u = ease((t - .8) / .6) - ease((t - 2.7) / .6); z = 1; g2 = ease((t - 3.6) / 2.1)
        for i, b in enumerate((3.95, 4.75, 5.35)):   # each night: a quick springy jump to 1.26x (double the weight)
            q = max(0, t - b); z *= 1 + .26 * (1 - math.exp(-q * 11) * math.cos(q * 17)) * (q > 0)
        c['size'] = z; lamp.rotation_euler = (.95, 0, 2.75 + .9 * g2); life(c, t, (.40 * u, .16 * u), (.5, 2.75, 3.95, 4.75, 5.35)); c['root'].location = (-.1 * g2, .35 * g2, 0)
        wt.location.z = 0; cam.put(lerp(lerp((-.75, -4.1, 1.35), (.38, -3.5, .85), e), (.30, -6.3, 1.15), g2), lerp(lerp((.12, 0, .56), (.2, 0, .60), e), (.12, 0, 1.42), g2), (.0, -.3, .9), .02, t)
    return f

def grass(size, loc, parent, n, seed=1):
    bpy.ops.mesh.primitive_plane_add(size=1, location=loc); o = _obj_lawn = bpy.context.object; o.scale = (size[0], size[1], 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    m = mat('grass', '#4f9a2e', .8, vary=.35, bump_scale=1.5, bump=.4); o.data.materials.append(m); o.parent = parent
    ps = o.modifiers.new('g', 'PARTICLE_SYSTEM').particle_system; st = ps.settings; st.type = 'HAIR'; st.count = n; st.hair_length = .22; st.hair_step = 2; st.render_step = 2
    st.use_advanced_hair = True; st.normal_factor = .035; st.factor_random = .02; st.child_type = 'SIMPLE'; st.rendered_child_count = 14; st.child_radius = .5; st.radius_scale = .018; ps.seed = seed
    return o

def car(loc, col, g, rot=0):
    e = empty(loc, g, 'car'); e.rotation_euler.z = rot; P = mat('paint', col, .22, .25, coat=1); G = mat('cglass', '#0c141c', .04, coat=1); K = mat('tyre', '#141414', .8)
    b = box((1.8, 4.3, .62), (0, 0, .62), P, parent=e, bevel=.16); box((1.55, 2.2, .6), (0, .15, 1.18), G, parent=e, bevel=.2); box((1.45, 1.5, .08), (0, .15, 1.49), P, parent=e, bevel=.04)
    for x in (.85, -.85):
        for y in (1.35, -1.35): cyl(.34, .24, (x, y, .34), K, parent=e, rot=(0, math.pi / 2, 0)); cyl(.2, .26, (x, y, .34), mat('hub', '#c8ccd2', .25, 1), parent=e, rot=(0, math.pi / 2, 0))
    for x in (.62, -.62): box((.4, .08, .16), (x, -2.14, .72), mat('hl', '#fff6dd', .1, emit=1.5), parent=e, bevel=.03); box((.4, .08, .14), (x, 2.14, .76), mat('tl', '#c01010', .2, emit=.8), parent=e, bevel=.03)
    return e

def street():
    """Night 11: x2^(11/3)=12.7 longer. 1.25 units = 5.8 m, so 1 m = 0.215 units."""
    sky(*DAY, .9); c = cat(density=1.0); k = .215; g = empty(); g.scale = (k,) * 3
    box((9, 160, .1), (0, 30, -.05), mat('road', '#50545c', .85, bump=.4, bump_scale=9, vary=.15), parent=g)
    for i in range(14): box((.16, 2.2, .02), (0, -22 + i * 5, .01), mat('line', '#f7f3e2', .7), parent=g)
    for s in (1, -1):
        box((2, 160, .22), (s * 5.6, 30, .06), mat('walk', '#c4beb2', .85, bump=.25, vary=.08), parent=g, bevel=.03); grass((22, 70), (s * 17.6, 14, .1), g, 9000, 3 + s)
    cols = ['#f4d9a6', '#a8cfd6', '#e9a48d', '#dfe5cd', '#c3b5dc', '#f2efe6']; roofs = ['#8e3f34', '#4b5563', '#6b4a38']
    for i in range(5):
        for s in (1, -1):
            house((s * 14, -5 + i * 13, .1), cols[(i * 2 + (s > 0)) % 6], roofs[(i + (s > 0)) % 3], g, seed=i * 2 + (s > 0), rot=-s * math.pi / 2)
            tree((s * 8.4, 1.5 + i * 13, .1), 5.4 + (i * 7 % 3) * .7, g, i * 2 + (s > 0), ['#4f8f2f', '#6a9c33'][i % 2])
    car((-3.1, -7.5, 0), '#e0322b', g, .04); car((3.2, 9.5, 0), '#2f78d6', g, math.pi)
    for i in range(3): p = cyl(.07, 6, (-6.3, -8 + i * 16, 3), mat('pole', '#3a4148', .4, .8), parent=g); box((1.3, .22, .14), (-5.7, -8 + i * 16, 6), mat('pole2', '#3a4148', .4, .8), parent=g, bevel=.03)
    c['root'].location = (0, .3, 0); m = child(1.0); m['root'].parent = g; m['root'].location = (1.0, -7.2, 0); m['root'].rotation_euler.z = .08
    sun((.72, 0, .62), 5, '#fff1d6', .01); area((-1.5, -3, 2), (0, 0, .7), 1.6, 26, '#dbeaff'); cam = Cam(27, 5)
    def f(t, D):
        e = ease(t / D); life(c, t, (-.12, .22 * ease((t - .5) / .9)), (.35, 2.4)); m['head'].rotation_euler = (.28 * ease(t / .7) * 1, 0, 0)
        cam.put(lerp((.52, -2.62, .15), (.30, -2.2, .24), e), lerp((.05, 0, .44), (.0, 0, .64), e), (.1, -.5, .6), .02, t)
    return f

def city():
    """Night 24: x2^8=256 longer. 1.25 units = 118 m, so 1 m = 0.0106 units."""
    sky('#2a5fae', '#8fbfe8', '#ffe2b8', .9); c = cat(density=1.0); R = random.Random(5); hz = rgb('#bcd6ea')
    fac = [windows_mat(f'f{i}', w, '#ffd48a', sc, sh, 1.6) for i, (w, sc, sh) in enumerate([('#c9b8a2', (32, 26), .16), ('#8fa6b8', (24, 28), .12), ('#b8715a', (36, 24), .18), ('#e8e2d6', (28, 26), .1), ('#5f7f97', (20, 30), .14), ('#d9a868', (34, 27), .15)])]
    tops = mat('roofg', '#8b8f92', .9); gr = mat('ground', '#6d7278', .9, vary=.1, bump_scale=8); box((60, 60, .02), (0, 14, -.01), gr); hs = fac + [tops, gr]
    P = .42; bx = {}; add = lambda sz, loc, m: bx.setdefault(m, []).append((sz, loc))
    for i in range(-15, 16):
        for j in range(-6, 34):
            x, y = i * P, j * P + .1
            if math.hypot(x / 1.0, (y - .05) / 1.05) < .62 or (i == 0 and j < 0): continue          # where he sits, and the avenue to the camera
            near = y < -.4; h = (R.uniform(.10, .30) if near else R.uniform(.16, .62) if y < 3 else R.uniform(.3, 1.2)) * (1.35 if R.random() < .12 and not near else 1)
            for q in range(R.choice([1, 1, 2, 2])):
                w = R.uniform(.12, .17); d = R.uniform(.12, .17); ox, oy = (0, 0) if q == 0 else (R.choice([-1, 1]) * .085, R.choice([-1, 1]) * .085); hh = h if q == 0 else h * R.uniform(.4, .85)
                m = R.choice(fac); add((w * 1.6 / (1 + q * .7), d * 1.6 / (1 + q * .7), hh), (x + ox, y + oy, hh / 2), m)
                if q == 0:
                    add((w * 1.0, d * 1.0, .02), (x, y, hh + .01), tops); add((.03, .04, .025), (x + .03, y - .02, hh + .03), tops)
                    if hh > .5: add((w * .9, d * .9, hh * .22), (x, y, hh * 1.11), m); add((.006, .006, .16), (x, y, hh * 1.22 + .08), tops)
    for m, l in bx.items(): boxes(l, m)
    green = mat('park', '#4d8a35', .9, vary=.4, bump_scale=30, bump=.8); hs.append(green)
    for i in range(70): a = R.uniform(0, 6.28); r = R.uniform(.5, .64); ball(R.uniform(.012, .022), (r * math.cos(a), .05 + r * math.sin(a), .015), green, seg=12)
    paints = [mat('p%d' % i, x, .3, coat=1) for i, x in enumerate(['#e0322b', '#f2c12e', '#ffffff', '#2f78d6', '#222222'])]
    cars = [(box((.016, .036, .013), (-.03 if i % 2 else .03, 0, .008), R.choice(paints), bevel=.003), R.uniform(0, 3), 1 if i % 2 else -1) for i in range(26)]
    for m in hs: haze(m, hz, .055)
    heli = empty(name='heli'); hm = mat('helim', '#d8262c', .3, coat=1); ball((.016, .034, .017), (0, 0, 0), hm, heli, seg=20); box((.005, .06, .006), (0, .055, .004), hm, parent=heli); box((.003, .014, .022), (0, .085, .012), hm, parent=heli); ball((.0145, .015, .013), (0, -.021, .002), mat('hg', '#101820', .05, coat=1), heli, seg=16)
    rot = box((.12, .006, .0015), (0, 0, .021), mat('blade', '#222222', .5), parent=heli)
    for i in range(40): box((.006, .06, .004), (0, -4.6 + i * .11, .002), tops)
    sun((.85, 0, -.75), 5.2, '#ffdca0', .012); area((2, -3, 2.2), (0, 0, .7), 2, 30, '#d6e6ff'); cam = Cam(31, 9)
    def f(t, D):
        e = ease(t / D); a = 2.5 - t * .55; hp = Vector((math.sin(a) * .52, -.55 - .32 * math.cos(a - .4) , 1.02 + .04 * math.sin(t * 2))); nx = Vector((math.sin(a - .05) * .52, -.55 - .32 * math.cos(a - .45), 0)) - hp
        heli.location = hp; heli.rotation_euler = (.12, 0, math.atan2(nx.y, nx.x) + math.pi / 2); rot.rotation_euler.z = t * 47
        life(c, t, (max(-.45, min(.45, hp.x * .55)), .10), (1.9, 3.7), 1.2)
        for o, p, s in cars: o.location.y = -3.6 + ((p + t * .09 * s) % 3)
        cam.put(lerp((-.42, -3.0, .42), (.22, -2.3, .84), e), lerp((.0, 0, .56), (.0, 0, .72), e), (0, -.25, .8), .012, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; shot, out = a[0], a[1]; draft = '--draft' in sys.argv
    s = reset((360, 640) if draft else (608, 1080), 8 if draft else 6, FPS); D = SHOTS[shot]; n = round(D * FPS)
    first, last, step = (int(a[2]) if len(a) > 2 else 0), (int(a[3]) if len(a) > 3 and int(a[3]) >= 0 else n - 1), (int(a[4]) if len(a) > 4 else 1)
    t0 = time.time(); fn = window(True) if shot == 'bed' else globals()[shot](); print('BUILD', round(time.time() - t0, 1), flush=True); os.makedirs(out, exist_ok=True)
    for i in sorted({*range(first, last + 1, step), last}):   # finish.py fills skipped frames in
        p = f'{out}/{shot}_{i:04d}.png'
        if os.path.exists(p) and '--force' not in sys.argv: continue
        t0 = time.time(); fn(i / FPS, D); s.cycles.seed = i; tmp = f'{out}/_{shot}.png'; s.render.filepath = tmp; bpy.ops.render.render(write_still=True); os.replace(tmp, p); print('FRAME', shot, i, round(time.time() - t0, 1), flush=True)
