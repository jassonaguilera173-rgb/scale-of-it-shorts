"""Episode: The Hole That Drank a Lake (Lake Peigneur, 1980). Usage: python lake.py SHOT OUT_DIR [first] [last] [step] [--draft]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit2 import *
from kit2 import _ss
from mathutils import Matrix
FPS = 24
SHOTS = {'whirl': 4.25, 'angler': 3.0, 'calm': 3.65, 'rig': 3.4, 'off': 1.9, 'mine': 4.0, 'hole': 3.9, 'grow': 2.0, 'run': 4.0, 'eats': 2.75, 'land': 1.8,
         'canal': 2.65, 'falls': 2.8, 'pop': 2.85, 'alive': 3.15, 'outro': 5.0}
FAST = {'off', 'run', 'pop'}
SAMPLES = {}
DAY = ('#1f6fd6', '#6fb3f0', '#dcefff')
D0, R0 = 26, 13
fz = lambda r: -D0 / (1 + (r / R0) ** 2) ** .8

def fisher(face='happy', sit=True):
    p = person('#e0a987', '#8a8f94', '#c43a30', '#3d5a80', face, 'straw', '#c9cdd1')
    if sit: [setattr(l, 'rotation_euler', (1.45, 0, 0)) for l in p['legs']]
    return p
def rod(p):
    a = p['arms'][0]; B = mat('rod', '#6b4a2a', .5); tube([(.07, .06, -.32), (.05, .75, .25), (0, 1.75, .75)], .012, B, a, [1.6, 1, .5])

def ride(o, r, a, dip=0, tilt=0):
    """Put a boat on the funnel wall at radius r, angle a, pointing along the current."""
    n = Vector((math.cos(a), math.sin(a), 0)); s = (fz(r + 1) - fz(r - 1)) / 2; X = Vector((n.x, n.y, s)).normalized(); Y = Vector((-n.y, n.x, 0)); Z = X.cross(Y); M = Matrix((X, Y, Z)).transposed().to_4x4()
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (M @ Matrix.Rotation(tilt, 4, 'Y')).to_quaternion(); o.location = (r * n.x, r * n.y, fz(r) - dip)

def shore(r0=112, trees=70, seed=3, gap=None):
    H = lambda r, a: (-1.5 + 4.2 * _ss(r0, r0 + 16, r) + 5 * _ss(r0 + 30, 420, r) * (1 + .8 * noise.noise(Vector((math.cos(a) * 3, math.sin(a) * 3, r * .012))))) + .5 * noise.noise(Vector((math.cos(a) * r * .1, math.sin(a) * r * .1, 0)))
    rf = lambda r, a: H(r + 7 * noise.noise(Vector((math.cos(a) * 2.2, math.sin(a) * 2.2, 5))), a); disc(rf, r0 - 6, 430, mat('land', '#5f9d38', .95, bump=.8, bump_scale=.35, vary=.35), 46, 150, 1.5)
    R = random.Random(seed); sp = []
    for i in range(trees):
        a = R.uniform(0, 2 * pi); r = r0 + 18 + 130 * R.random() ** 1.5
        if gap and abs((a - gap + pi) % (2 * pi) - pi) < .3: continue
        sp.append((r * math.cos(a), r * math.sin(a), rf(r, a) - .3))
    forest(sp, 13, seed=seed); return rf

def whirl_set(barges=11, near=(20, 78), sc=1.0):
    sky(*DAY, .95); w = disc(lambda r, a: fz(r), .03, 132, swirl_mat(hole=9, reach=95), 90, 190, 1.7); shore(118, 80); sun((.85, 0, .55), 4.6, '#fff0d0', .01)
    R = random.Random(8); B = [barge(c) for c in ('#a5482f', '#2f6f8f', '#8a8f3a')]; P = [Copies(b) for b in B]; its = []
    for i in range(barges): r = lerp(*near, (i / max(1, barges - 1)) ** .8); its.append((P[i % 3].add((0, 0, 0), size=sc), r, i * 2.4 + .4))
    def go(t):
        w.rotation_euler.z = .50 * t
        for o, r, a in its: rr = r - .9 * t; ride(o, rr, a + 7.5 / r ** .72 * t * .55, .1, .10 * math.sin(t * 2 + a * 3))
    return go

def s_whirl():
    go = whirl_set(); b = boat(); b.scale = (2.1,) * 3; m = fisher('wow'); m['root'].parent = b; m['root'].location = (0, -.55, -.13); m['root'].rotation_euler.z = 0; tg = tug(); cam = Cam(25)
    def f(t, D):
        go(t); a = -1.45 + .05 * t; ride(b, 47, a, -.2, .1 * math.sin(t * 3)); b.rotation_quaternion = b.rotation_quaternion @ Matrix.Rotation(.45, 3, 'Z').to_quaternion(); ride(tg, 30, -.5 + .35 * t, .2, .15)
        m['head'].rotation_euler = (0, 0, 1.0 + .5 * math.sin(t * 2.4)); m['arms'][1].rotation_euler = (0, 1.4 + .5 * math.sin(t * 9), 0); m['arms'][0].rotation_euler = (.6, 0, 0)
        e = ease(t / D); cam.put(lerp((3, -66, 13), (12, -78, 30), e), lerp((3, -22, -5), (0, -6, -8), e), None, .25, t)
    return f

def s_angler():
    go = whirl_set(8, (18, 48)); b = boat(); m = fisher('wow'); m['root'].parent = b; m['root'].location = (0, -.55, -.13); cam = Cam(33, 5)
    sp = [ball(random.Random(_).uniform(.01, .032), (0, 0, -9), mat('spray', '#ffffff', .4), seg=8) for _ in range(70)]; R = random.Random(2); S = [(R.uniform(-1, 1), R.uniform(0, 1), R.uniform(1.6, 3.6)) for _ in sp]; area((-4, -84, 7), (0, -74, 1), 3, 900, '#fff2e0')
    def f(t, D):
        go(t + 4); bz = .16 * math.sin(t * 5); b.location = (.12 * math.sin(t * 2), -74, .1 + bz); b.rotation_euler = (.07 * math.sin(t * 5 + 1), .08 * math.sin(t * 3.7), pi + .28)
        lk = ease((t - .5) / .3) - ease((t - 1.5) / .3); m['head'].rotation_euler = (.05, 0, .1 + 2.2 * lk); m['arms'][0].rotation_euler = (-.5, 0, 0); m['arms'][1].rotation_euler = (.9 + .15 * math.sin(t * 8), 0, 0)
        for o, (x, p, v) in zip(sp, S): q = (t * 1.3 + p) % 1; o.location = (x * (1 + 1.5 * q), -75.6 - q * .5, .2 + v * q - 3.4 * q * q)
        e = ease(t / D); cam.put(lerp((1.7, -79.2, 2.5), (1.0, -77.9, 2.1), e), lerp((.1, -70, .75), (.1, -70, .85), e), (0, -73.5, 1.2), .05, t * 2)
    return f

def calm_set(col='#2f8f9d', r=118):
    m, mp = water_mat(col, .35, .55, .3, .06); bpy.ops.mesh.primitive_plane_add(size=300); bpy.context.object.data.materials.append(m); shore(r, 80); return mp

def s_calm():
    sky('#4f8fd8', '#ffd9a8', '#ffe9c8', 1.0); mp = calm_set(); rg = rig_tower(); rg.location = (-19, 34, 0); sun((1.2, 0, 2.2), 3.5, '#ffd49a', .02); sun((.9, 0, .5), 2.4, '#ffe8cc', .05)
    b = boat(); m = fisher(); m['root'].parent = b; m['root'].location = (0, -.55, -.13); rod(m); b.rotation_euler.z = -1.05; [boat('#2f6f8f') and None for _ in ()]
    fl = ball(.09, (0, 0, 0), mat('bob', '#ff3b2e', .3)); ln = tube([(0, 0, 0), (0, 0, 1), (0, 0, 2)], .006, mat('line', '#ffffff', .5)); cam = Cam(30, 6)
    def f(t, D):
        mp.inputs['Location'].default_value = (t * .25, t * .1, t * .2); b.location = (0, 0, .04 * math.sin(t * 1.8)); b.rotation_euler.x = .02 * math.sin(t * 1.5); m['head'].rotation_euler = (-.05, .08 * math.sin(t * 2.2), .06 * math.sin(t)); m['arms'][0].rotation_euler = (.9 + .05 * math.sin(t * 1.6), 0, 0); m['arms'][1].rotation_euler = (.75, 0, 0)
        bpy.context.view_layer.update(); p = m['arms'][0].matrix_world @ Vector((0, 1.75, .75)); fl.location = (4.6, 2.4, .04 + .03 * math.sin(t * 3)); q = ln.data.splines[0].bezier_points
        for i, k in enumerate((0, .5, 1)): v = p.lerp(Vector(fl.location), k); v.z -= .35 * (k == .5); q[i].co = v
        e = ease(t / D); cam.put(lerp((1.9, -4.2, 1.5), (2.7, -6.6, 2.2), e), lerp((-1.9, 5, 1.75), (-2.5, 5, 3.0), e), (0, 0, 1.2), .03, t)
    return f

def crew(n=3, face='wow'): return [person(s, h, '#e8772e', '#3c4a5a', face, 'hard', scale=1.9) for s, h in (('#c98a62', '#2a1710'), ('#7a4a2c', '#120b08'), ('#f0c9a4', '#a05a2c'))[:n]]

def rig_set():
    sky(*DAY, .95); mp = calm_set('#2b8794'); g = rig_tower(); sun((.8, 0, .6), 4.6, '#fff0d0', .01); C = crew()
    for i, c in enumerate(C): c['root'].parent = g; c['root'].location = (-3.2 + 3.3 * i, -5.2, 5.4); c['root'].rotation_euler.z = pi
    sw = disc(lambda r, a: .06 - .3 * math.exp(-(r / 8) ** 2) - .1 * _ss(24, 34, r), .5, 34, swirl_mat('#1a6f7c', '#2b8794', '#f4fffb', 1.5, 30, 2.6, .5), 50, 130, 1.3)
    def go(t, k):
        mp.inputs['Location'].default_value = (t * .3, 0, t * .5); g.rotation_euler = (.10 * k, .30 * k + .012 * math.sin(t * 23) * (k > .02), 0); g.location.z = -3.2 * k
        sw.rotation_euler.z = .5 * t; sw.scale = (.3 + .7 * min(1, k * 1.5),) * 2 + (1,); sw.location.z = -.25 * (1 - min(1, k * 6))
    return go, g, C

def s_rig():
    go, g, C = rig_set(); cam = Cam(26)
    def f(t, D):
        k = .06 * ease((t - .9) / .3) + .94 * ease((t - 1.9) / 1.9) ** 1.4; go(t, k)
        for i, c in enumerate(C):
            w = ease((t - 1.0) / .3); c['head'].rotation_euler = (0, 0, w * .7 * math.sin(t * 5 + i * 2)); c['root'].rotation_euler.y = -.25 * k
            for a, s in zip(c['arms'], (1, -1)): a.rotation_euler = (.3, -s * w * (1.5 + .5 * math.sin(t * 11 + i * 2 + s)), 0)
        e = ease(t / D); cam.put(lerp((9, -31, 3.0), (6, -25, 3.6), e), lerp((0, 0, 14), (1.5, 0, 10.5), e), None, .12 + .5 * k, t * (1 + 3 * k))
    return f

def s_off():
    go, g, C = rig_set(); b = boat('#ff8c1a', 5.2); b.scale = (1.7,) * 3; b.location = (1.5, -15.5, .1); b.rotation_euler.z = pi / 2; cam = Cam(28)
    seats = [(-1.2, -15.6), (1.6, -15.4), (4.4, -15.7)]; bpy.context.view_layer.update()
    for c in C: c['root'].parent = None; c['root'].rotation_euler = (0, 0, pi)
    def f(t, D):
        go(t + 3.4, .62 + .2 * t / D); b.location.z = .1 + .12 * math.sin(t * 6)
        for i, c in enumerate(C):
            q = (t - .12 - i * .22) / .75; x0 = -3.0 + 3.3 * i; a = (x0, -6.0, 3.6 - i * .75); z = (seats[i][0], seats[i][1], .35)
            if q < 0: c['root'].location = a; continue
            k = min(1, q); p = lerp(a, z, k); c['root'].location = (p[0], p[1], p[2] + 4 * 3.0 * k * (1 - k)); s = 1.9 * (1 - .22 * math.exp(-(q - 1) * 7) * math.cos((q - 1) * 16) * (q > 1)); c['root'].scale = (1.9, 1.9, s); u = 1 if q < 1 else .3
            for o, sg in zip(c['arms'], (1, -1)): o.rotation_euler = (0, -sg * u * (2.2 + .5 * math.sin(t * 20 + i)), 0)
            for o, sg in zip(c['legs'], (1, -1)): o.rotation_euler = (sg * .6 * math.sin(t * 16 + i) * (q < 1), 0, 0)
        cam.put((8.5, -31, 4.6), (1, -8, 4.2), None, .2, t * 3)
    return f

# ---------- the cut-away: lake, mud, rock, salt ----------
def cutaway(crewface='happy'):
    sky(*DAY, .8); W, D = 90, 16; y = D / 2; L = lambda n, c, v=.2, b=.8: mat(n, c, .95, bump=b, bump_scale=.7, vary=v)
    lake, mp = water_mat('#1f8fa0', .5, .4, .2, .08); box((W, D, 3.6), (0, y, -1.8), lake); box((W, D, 7), (0, y, -7.1), L('mud', '#6b4a2f')); box((W, D, 6), (0, y, -13.6), L('clay', '#a8683a')); box((W, D, 5), (0, y, -19.1), L('rock', '#7d7f86', .3))
    salt = mat('salt', '#f2ece6', .55, bump=1, bump_scale=.9, vary=.12, coat=.2); box((W, D, 5), (0, y, -24.1), salt); box((W, 1, 34), (0, D - .5, -43), salt); box((W, D, 3), (0, y, -38), salt); box((W, D, 12), (0, y, -55.5), salt)
    for x in (-36, -21, 6.5, 21, 36): box((5, D, 10), (x, y, -31.6), salt, bevel=.5)
    for x in (-29, -13, 14, 29): box((5, D, 10), (x, y, -44.5), salt, bevel=.5)
    lamp = mat('lamp', '#ffcf7a', .3, emit=16)
    for x in (-28, -14, -3, 13.5, 28): box((1.6, .3, .25), (x, 6, -26.9), lamp); area((x, 5, -27.6), (x, 6, -36), 4, 900, '#ffcf90')
    for x in (-21, 0, 21): box((1.6, .3, .25), (x, 6, -39.8), lamp); area((x, 5, -40.6), (x, 6, -49), 4, 700, '#ffcf90')
    tr = empty((-11.5, 6, -36.5)); T = mat('truck', '#ffb81c', .4, coat=.4); box((6, 3, 1.6), (0, 0, 1.6), T, parent=tr, bevel=.2); box((1.8, 2.6, 2), (-2.0, 0, 3.2), T, parent=tr, bevel=.15); ball((1.9, 1.4, 1), (1.2, 0, 2.6), salt, tr); [cyl(.85, .6, (x, s * 1.4, .8), mat('ty', '#1b1b1b', .9), parent=tr, rot=(pi / 2, 0, 0)) for x in (-2, 2) for s in (1, -1)]
    M = [person(s, '#2a1710', c, '#3a4654', crewface, 'lamp', scale=2.6, vest='#ff7a1a') for s, c in (('#c98a62', '#2f78d6'), ('#7a4a2c', '#3f8f5a'), ('#f0c9a4', '#b8443a'))]
    for p, (x, a) in zip(M, ((-5.2, 1.0), (3.4, -1.0), (13.5, .4))): p['root'].location = (x, 4.6, -36.5); p['root'].rotation_euler.z = pi + a * .5
    g = rig_tower(); g.location = (0, 5, 0); g.scale = (.8,) * 3; pipe = cyl(.3, 60, (0, -.3, 0), mat('string', '#dfe4e8', .25, .9)); bit = empty((0, -.3, 0)); cyl(.62, 1.6, (0, 0, .6), mat('bit', '#ff9d1e', .3, .7), .42, bit); [ball(.32, (.36 * math.cos(a), .36 * math.sin(a), -.25), mat('cone', '#6e757c', .3, .9), bit, seg=14) for a in (0, 2.1, 4.2)]
    sun((.62, 0, .35), 4.2, '#fff2dc', .02)
    return mp, M, pipe, bit, g

def s_mine():
    mp, M, pipe, bit, g = cutaway(); cam = Cam(30); R = random.Random(1); ch = [(ball(R.uniform(.12, .34), (0, 0, 0), mat('chip', '#f7f2ec', .6), seg=8), R.uniform(-1.6, 1.6), R.uniform(0, .5), R.uniform(.3, 1)) for _ in range(24)]
    def f(t, D):
        k = ease((t - .2) / 1.6); z = lerp(-9, -26.4, ease(t / 1.9)) - 1.9 * ease((t - 2.55) / .22); bit.location.z = z; bit.rotation_euler.z = t * 14; pipe.location.z = z + 31
        for o, x, d, v in ch: q = max(0, t - 2.62 - d * .5); o.location = (x * q * 1.4, -.4 - q * .3, -27 - 9 * q * q * v) if 0 < q < 1.1 else (0, 60, 0)
        for i, p in enumerate(M):
            u = ease((t - 2.8 - i * .1) / .25); p['head'].rotation_euler = (.5 * u, .05 * math.sin(t * 3 + i), (-.55, .55, .7)[i] * u); p['arms'][0].rotation_euler = (.7 + .5 * math.sin(t * 7 + i) * (1 - u), -1.2 * u, 0); p['arms'][1].rotation_euler = (.6, 1.2 * u, 0)
        cam.put(lerp((5, -47, 8), (1.5, -25, -30), k), lerp((0, 0, 3), (0, 3, -31.2), k), None, .06, t)
    return f

def pour(M_):
    c = cyl(1, 1, (0, 0, 0), M_, 1.0); return c
def s_hole(grow=False):
    mp, M, pipe, bit, g = cutaway('wow'); fm, fmp = falls_mat('jet', .12, 1.6, '#4fb8c6', .40); j = cyl(1, 1, (0, 0, 0), fm); lip = [ball((.5, .5, .4), (0, 0, 0), mat('chip', '#f7f2ec', .7), seg=12) for _ in range(14)]; pool, pm = water_mat('#35a3b5', .8, .8, .4, .1, 'pool'); po = box((85, 14, 1), (0, 8, 0), pool); foam = [ball((1, 1, .6), (0, 0, 0), mat('foam', '#f6ffff', .8), seg=12) for _ in range(14)]
    [setattr(o, 'location', (0, 70, 0)) for o in (pipe, bit)]; cam = Cam(30); g.rotation_euler.y = .3; g.location.z = -3; cone = cyl(1, 1, (0, 0, 0), fm, 1)
    def f(t, D):
        T = t + (3.9 if grow else 0); r = .42 + .10 * ease((T - 1.5) / .8) + .75 * ease((T - 2.5) / .9) + 1.6 * ease((T - 3.7) / .7) + 5.0 * ease((T - 4.75) / 1.1); top = -22 if not grow else -1; bot = -36.6
        j.location = (0, -.2 + (r * .5 if not grow else r * .3), (top + bot) / 2); j.scale = (r, r, top - bot); fmp.inputs['Location'].default_value = (0, 0, T * 2.2); lv = .05 + .5 * T / 4 + 3.4 * ease((T - 3.7) / 2.2); po.location.z = -36.5 + lv / 2; po.scale.z = lv; pm.inputs['Location'].default_value = (T, 0, T)
        cone.location = (0, 1, -2.2) if grow else (0, 80, 0); cone.scale = (r * 1.8, r * 1.8, 3.2)
        for i, o in enumerate(lip): a = i * .449; o.location = ((r + .25) * math.cos(a), -.3 + (r + .2) * .35 * math.sin(a), -26.5); o.scale = (.35 + r * .28,) * 3
        for i, o in enumerate(foam): a = i * .449 + T; o.location = ((r + .5 + .3 * math.sin(T * 9 + i * 2)) * math.cos(a), 1 + (r + .3) * math.sin(a), -36.3 + lv); o.scale = (.4 + r * .3,) * 3
        for i, p in enumerate(M):
            x0 = (-5.2, 3.9, 13.5)[i]; w = ease((T - 3.2) / 1.5) * 7; d = -1 if x0 < 0 else 1; p['root'].location = (x0 + d * w, 3.4, -36.5); m_ = ease((T - 3.2) / .2); p['root'].rotation_euler.z = lerp((pi + .5, pi - .5, pi + .2)[i], pi - d * pi / 2 if 0 else -d * pi / 2, m_)
            if m_ > .5: p['root'].location.z += run(p, T, 3.4, ph=i)
            else: p['head'].rotation_euler = (.25, 0, (.6, -.6, -.5)[i] * -1); [setattr(a, 'rotation_euler', (0, -s * (1.9 + .5 * math.sin(T * 12 + i)), 0)) for a, s in zip(p['arms'], (1, -1))]
        if not grow: e = ease(t / D); cam.put(lerp((-3.5, -9.5, -34), (1, -19, -31.5), e), lerp((0, 0, -28.6), (0, 2, -31), e), None, .06, t)
        else: e = ease(t / 1.3); cam.put(lerp((2, -30, -28), (3, -62, -17), e), lerp((0, 2, -29), (0, 4, -17), e), None, .5 * e, t * 4)
    return f
def s_grow(): return s_hole(True)

def s_run():
    """Miners sprint towards us through a salt tunnel, the lake right behind them."""
    sky('#0a1420', '#142438', '#1a2c40', .25); salt = mat('salt', '#efe4da', .6, bump=1, bump_scale=.8, vary=.18, coat=.2); vs, fs, n, k = [], [], 90, 40
    for i in range(n):
        y = -14 + i * 1.3
        for j in range(k): a = 2 * pi * j / k; x, z = 5.2 * math.copysign(abs(math.cos(a)) ** .55, math.cos(a)), 3.2 * math.copysign(abs(math.sin(a)) ** .55, math.sin(a)); q = 1 + (.16 * noise.noise(Vector((x * .5, y * .35, z * .5))) + .05 * noise.noise(Vector((x * 1.8, y * 1.4, z * 1.8)))) * (z > -2.4); vs.append((x * q, y, 3 + z * q))
    for i in range(n - 1):
        for j in range(k): q = (j + 1) % k; fs.append((i * k + j, i * k + q, (i + 1) * k + q, (i + 1) * k + j))
    me = bpy.data.meshes.new('tun'); me.from_pydata(vs, [], fs); me.materials.append(salt); o = bpy.data.objects.new('tun', me); bpy.context.collection.objects.link(o)
    lamp = mat('lamp', '#ffd28a', .3, emit=22)
    for i in range(9): y = -8 + i * 11; box((1.2, .35, .16), (0, y, 5.7), lamp); area((0, y, 5.4), (0, y, 0), 2.2, 420, '#ffcf90')
    cols = [('#c98a62', '#2f78d6'), ('#7a4a2c', '#3f8f5a'), ('#f0c9a4', '#b8443a'), ('#e0a987', '#6b57b8'), ('#5a3420', '#d99a2b'), ('#d9a077', '#2b8f8f'), ('#f3d3b8', '#8a4a2c')]; P = [person(s, '#2a1710', c, '#3a4654', 'wow', 'lamp', scale=1.35, vest='#ff7a1a') for s, c in cols]; pos = [(-.9, 0), (1.0, .7), (.05, 2.0), (-2.1, 2.3), (2.2, 2.7), (-1.0, 4.0), (1.2, 4.6)]
    fm, mp = falls_mat('wave', .5, .7, '#0f7fa0', .55); wv = blob([((x, 0, z), (1.5, 1.6, 1.4)) for x in (-3.6, -1.8, 0, 1.8, 3.6) for z in (.8, 2.4, 4.0)] + [((x * 1.3, -1.5 + abs(x) * .4, .7), (1.2, 1.7, .9)) for x in (-2.4, -.8, .8, 2.4)], .16, 5, 'wave'); d = wv.modifiers.new('d', 'DISPLACE'); tx = bpy.data.textures.new('w', 'CLOUDS'); tx.noise_scale = .9; d.texture = tx; d.strength = .9; d.texture_coords = 'GLOBAL'; wv.data.materials.append(fm)
    R = random.Random(6); dr = [(ball(R.uniform(.05, .16), (0, 0, 0), mat('foam', '#f6ffff', .5), seg=8), R.uniform(-3.6, 3.6), R.uniform(.3, 4.5), R.uniform(0, 1), R.uniform(2, 5)) for _ in range(70)]; key = area((0, 0, 0), (0, 1, 0), 2.5, 260, '#fff0dc'); blue = area((0, 0, 0), (0, 1, 0), 3, 500, '#bfe6ff'); cam = Cam(27, 6)
    def f(t, D):
        y = 62 - 8.6 * t
        for i, (p, (x, d)) in enumerate(zip(P, pos)): z = run(p, t, 5.0 + .25 * (i % 3), 1.0, i * 1.3); p['root'].location = (x + .1 * math.sin(t * 3 + i), y + d, z); p['root'].rotation_euler = (-.12, 0, pi); p['head'].rotation_euler = (0, 0, 2.0 * (ease((t - 1.2) / .2) - ease((t - 1.9) / .2)) if i == 1 else .15 * math.sin(t * 6 + i))
        w = y + 9.5 - 2.2 * ease(t / D); wv.location = (0, w, 0); mp.inputs['Location'].default_value = (0, -t * 3, -t)
        for o, x, z, ph, v in dr: q = (t * 1.8 + ph) % 1; o.location = (x, w - 1.6 - v * q, z + 1.2 * q - 2.6 * q * q)
        blue.location = (0, w - 4.5, 5.2); blue.rotation_euler = (1.0, 0, 0); key.location = (1.5, y - 5.5, 3.6); key.rotation_euler = (1.15, 0, 0); cam.put((.35 + .1 * math.sin(t * 2), y - 4.3, 1.25), (0, y + 2, 1.55), (0, y, 1.3), .12, t * 5)
    return f

def s_eats():
    go = whirl_set(9, (34, 80)); g = rig_tower(); tg = tug(); tg.scale = (1.5,) * 3; cam = Cam(30)
    def f(t, D):
        go(t + 6); a = 1.2 + .5 * t; r = lerp(15, 5, ease(t / 2.1)); g.location = (r * math.cos(a), r * math.sin(a), fz(r) - 2 - 24 * ease((t - .6) / 1.7) ** 1.5); g.rotation_euler = (.75 * ease(t / 1.6), .45, a); b = -2.3 + 1.0 * t; ride(tg, lerp(29, 15, ease((t - .8) / 1.9)), b, .4 + 3 * ease((t - 2.1) / .7), .35 * ease(t / 2))
        e = ease(t / D); cam.put(lerp((10, -50, 22), (4, -42, 25), e), lerp((0, 2, 2), (0, 0, -11), e), None, .35, t * 2)
    return f

def s_land():
    """A slice of Jefferson Island, with a house and trees, slides into the water."""
    go = whirl_set(6, (30, 70)); g = empty(); so = mat('soil', '#6b4527', .95, bump=1, bump_scale=.6, vary=.4); gr = mat('turf', '#5f9d38', .95, bump=.8, bump_scale=.8, vary=.3); bl = blob([((x, y, -7), (9, 8, 8)) for x in (-16, -6, 6, 16) for y in (0, 9)], .7, 3, 'soil'); bl.data.materials.append(so); bl.parent = g; top = blob([((x, y, .4), (10, 9, 1.6)) for x in (-16, -6, 6, 16) for y in (0, 9)], .45, 5, 'turf'); top.data.materials.append(gr); top.parent = g
    house((2, 4, 1.4), '#f4d9a6', '#8e3f34', g, seed=4, rot=.2); tr = [tree((x, y, 1.2), h, g, i, c) for i, (x, y, h, c) in enumerate(((-13, 1, 10, '#4f8f2f'), (-8, 9, 12, '#6aa838'), (13, 3, 11, '#3f7a2c'), (18, 8, 9, '#5a9c34')))]; cam = Cam(30)
    R = random.Random(3); ck = [(ball(R.uniform(.4, 1.3), (0, 0, 0), so, seg=8), R.uniform(-20, 20), R.uniform(0, .8), R.uniform(3, 9)) for _ in range(30)]; fo = [ball((R.uniform(.7, 1.9), 1.2, .7), (0, 0, 0), mat('foam', '#f6ffff', .8), seg=12) for _ in range(44)]
    def f(t, D):
        go(t + 9); k = (t / D) ** 1.7; g.location = (0, 86 - 20 * k, 1.8 - 9 * k); g.rotation_euler = (.62 * k, .10 * k, 0); [setattr(q, 'rotation_euler', (.5 * k + .06 * math.sin(t * 9 + i), .1 * math.sin(t * 7 + i), 0)) for i, q in enumerate(tr)]
        for o, x, d, v in ck: q = max(0, t - d); o.location = (x, 78 - 14 * k - v * q, 1 + 4 * q - 9 * q * q)
        for i, o in enumerate(fo): o.location = (-26 + i * 1.25, 77 - 16 * k + 1.6 * math.sin(i * 2.3), -1.0 + .7 * math.sin(t * 8 + i * 1.7)); o.scale = (.4 + .9 * k,) * 3
        e = ease(t / D); cam.put(lerp((-8, 38, 13), (-5, 42, 12), e), (0, 88 - 12 * k, 2.5 - 3 * k), None, .5, t * 4)
    return f

def canal_set():
    """A canal (along Y) that ends in a cliff at y=0: water runs towards -y and drops 46 m into the empty lake."""
    sky(*DAY, .95); m, mp = water_mat('#2b8f96', .45, 1.0, .5, .1, 'canal'); mp.inputs['Scale'].default_value = (1, .25, 1); box((16, 300, 2), (0, 150, -1), m); G = mat('bank', '#5f9d38', .95, bump=.8, bump_scale=.5, vary=.35)
    for s in (1, -1): surface(lambda x, y: .4 + 2.2 * _ss(8, 14, abs(x)) + .5 * noise.noise(Vector((x * .15, y * .1, 3))) + 3 * _ss(40, 140, abs(x)), sorted(s * (7.6 + 150 * (i / 18) ** 2) for i in range(19)), [i * 6 for i in range(50)], G)
    R = random.Random(4); forest([(s * R.uniform(20, 70), R.uniform(8, 220), 2.0) for s in (1, -1) for _ in range(30)], 12, seed=9); sun((.85, 0, .5), 4.6, '#fff0d0', .01); return m, mp

def s_canal():
    m, mp = canal_set(); b = boat('#f2c12e'); b.scale = (2.2,) * 3; p = person('#f0c9a4', '#c8752c', '#58a65c', '#3b4d6b', 'wow', scale=1.3); p['root'].parent = b; p['root'].location = (0, -.4, -.1); br = barge('#2f6f8f'); br.scale = (.6,) * 3; fo = [ball((R_, R_ * 4, .05), (0, 0, 0), mat('foam', '#f4fffb', .8), seg=10) for R_ in [random.Random(i).uniform(.06, .22) for i in range(70)]]; cam = Cam(27)
    def f(t, D):
        v = 9.5 * t; mp.inputs['Location'].default_value = (0, v * .11, 0); b.location = (-1.6 + .3 * math.sin(t * 2), 44 - v, .25 + .1 * math.sin(t * 6)); b.rotation_euler = (.04 * math.sin(t * 5), .06 * math.sin(t * 4), .15 * math.sin(t * 2.2)); br.location = (2.6, 74 - v, .2); br.rotation_euler.z = .06 * math.sin(t)
        run(p, t, 5, .0); p['arms'][0].rotation_euler = (1.2 + .8 * math.sin(t * 13), -.5, 0); p['arms'][1].rotation_euler = (1.2 - .8 * math.sin(t * 13), .5, 0)
        for i, o in enumerate(fo): o.location = (-6.5 + (i * 5.3) % 13, 4 + (i * 9.7 - v * 1.1) % 95, .04); o.scale = (.001,) * 3 if o.location.y < 44 - v else (1, 1, 1)
        cam.put((-3.5 + .5 * t, 30 - 8.6 * t, 3.9), (-.6, 60 - 8.6 * t, 1.2), None, .15, t * 3)
    return f

def s_falls():
    m, mp = canal_set(); H = 46; fm, fp = falls_mat('fall', .05, .55, '#4fb3bd', .40); rock = mat('cliff', '#7a4f30', .95, bump=1, bump_scale=.35, vary=.4); vs, fs = [], []; n, k = 30, 40
    for j in range(k):
        q = j / (k - 1)
        for i in range(n): u = i / (n - 1) * 2 - 1; vs.append((8 * u * (1 + .15 * q), -7.5 * math.sqrt(q) - .5 + .5 * noise.noise(Vector((u * 4, q * 3, 1))) - 1.2 * (1 - u * u), -.02 - H * q ** 1.0))
    for j in range(k - 1):
        for i in range(n - 1): a = j * n + i; fs.append((a, a + n, a + n + 1, a + 1))
    me = bpy.data.meshes.new('fall'); me.from_pydata(vs, [], fs); me.materials.append(fm); o = bpy.data.objects.new('fall', me); bpy.context.collection.objects.link(o); [setattr(p, 'use_smooth', True) for p in me.polygons]
    surf = lambda x, z: 2.8 * noise.noise(Vector((x * .06, z * .08, 2))) + 1.2 * noise.noise(Vector((x * .2, z * .25, 5))); vs, fs = [], []; nx, nz = 90, 30
    for j in range(nz):
        for i in range(nx): x = -110 + 220 * i / (nx - 1); z = 2.2 - (H + 5) * j / (nz - 1); vs.append((x, -.2 + 5 * _ss(9, 7, abs(x)) + surf(x, z) * _ss(7, 13, abs(x)) - .16 * (2 - z) * _ss(8, 14, abs(x)), z if abs(x) > 8.2 or z < 0 else min(z, -.3)))
    for j in range(nz - 1):
        for i in range(nx - 1): a = j * nx + i; fs.append((a, a + nx, a + nx + 1, a + 1))
    me = bpy.data.meshes.new('cliff'); me.from_pydata(vs, [], fs); me.materials.append(rock); o = bpy.data.objects.new('cliff', me); bpy.context.collection.objects.link(o)
    pl, pm = water_mat('#2b8f96', .3, 1, .7, .12, 'pool'); bpy.ops.mesh.primitive_plane_add(size=400, location=(0, -100, -H)); bpy.context.object.data.materials.append(pl)
    F = windows_mat('tower', '#f0a04a', '#ffe0a0', (.35, .333), .3, 1.0); bt = box((13, 11, 45), (0, 0, 22.5), F); tp = box((13.6, 11.6, .8), (0, 0, 45.4), mat('tw', '#fbf6ea', .6)); tp.parent = bt; tp.location = (0, 0, 22.9)
    R = random.Random(5); ms = mat('mist', '#ffffff', .9); mi = [(ball(1, (0, 0, 0), ms, seg=12), R.uniform(-10, 10), R.uniform(-16, -7), R.uniform(0, 6), R.uniform(.6, 2.2)) for _ in range(90)]; b = barge('#a5482f'); b.scale = (.55,) * 3; cam = Cam(24)
    def f(t, D):
        mp.inputs['Location'].default_value = (0, t * 1.0, 0); fp.inputs['Location'].default_value = (0, 0, t * 1.5); pm.inputs['Location'].default_value = (0, t * .8, t); up = ease((t - .75) / .7); bt.location = (19, -16, -H - 24 + 46.5 * up + 1.2 * math.sin(max(0, t - 1.45) * 12) * math.exp(-max(0, t - 1.45) * 5) * (t > 1.45))
        for o, x, y, ph, s in mi: q = .5 + .5 * math.sin(t * 5 + ph); o.location = (x * 1.15, y, -H + .3 + q * 1.6); o.scale = (s * (.8 + .3 * q),) * 3
        q = max(0, t - .5); b.location = (-2, 6 - 9 * t if t < .75 else -.75 - 5.5 * (t - .75), .4 - (16 * max(0, t - .8) ** 2)); b.rotation_euler.x = 1.3 * ease((t - .65) / .9)
        e = ease(t / D); cam.put(lerp((-14, -62, -26), (-6, -84, -24), e), lerp((0, 0, -14), (6, 0, -21), e), None, .2, t)
    return f

def s_pop():
    sky(*DAY, .95); mp = calm_set('#2f9aa6'); sun((.8, 0, .55), 4.8, '#fff0d0', .01); P = [Copies(barge(c)) for c in ('#a5482f', '#2f6f8f', '#8a8f3a')]; spots = [(-6, 4), (9, 10), (-16, 22), (2, 26), (20, 30), (-28, 42), (-6, 48), (14, 54), (34, 58)]; fm = mat('foam', '#f6ffff', .5); R = random.Random(2); I = []
    for i, (x, y) in enumerate(spots): I.append((P[i % 3].add((x, y, -20), R.uniform(-1.2, 1.2), .8), x, y, .22 + i * .21, [(ball(R.uniform(.25, .6), (0, 0, -50), fm, seg=8), R.uniform(0, 6.28), R.uniform(3, 7), R.uniform(7, 13)) for _ in range(14)]))
    cam = Cam(25)
    def f(t, D):
        mp.inputs['Location'].default_value = (t * .2, 0, t * .5)
        for e, x, y, t0, S in I:
            q = t - t0
            if q < 0: e.location.z = -20
            else: e.location.z = -.1 + 3.6 * math.exp(-q * 3.2) * math.sin(min(q, .001) * 0 + q * 9 + .2) - 9 * math.exp(-q * 14); e.rotation_euler.x = .35 * math.exp(-q * 2.6) * math.cos(q * 8)
            for o, a, v, u in S: o.location = (x + v * q * math.cos(a), y + v * q * math.sin(a), .2 + u * q - 14 * q * q) if 0 < q < 1.2 else (0, 0, -50)
        e = ease(t / D); cam.put(lerp((2, -27, 8), (0, -34, 15), e), lerp((0, 12, 1), (1, 20, -1), e), None, .08, t)
    return f

def s_alive():
    sky(*DAY, .95); calm_set('#2f9aa6', 160); sun((.78, 0, .55), 4.8, '#fff0d0', .01); area((-3, -7, 4), (0, 0, 1), 4, 500, '#fff0e4'); g = mat('grass', '#5f9d38', .9, bump=.8, bump_scale=2, vary=.3); disc(lambda r, a: .12 - .5 * _ss(7, 12, r), .05, 14, g, 20, 60, 1); [setattr(b, 'location', p) for b, p in ((barge('#a5482f'), (-16, 44, 0)), (barge('#2f6f8f'), (12, 58, 0)))]
    F = fisher('happy', False); F['root'].location = (0, -.4, .1); L = []; sk = ['#c98a62', '#7a4a2c', '#f0c9a4', '#e0a987', '#5a3420', '#d9a077', '#f3d3b8', '#8a5a3c']; cs = ['#2f78d6', '#3f8f5a', '#b8443a', '#6b57b8', '#d99a2b', '#2b8f8f', '#8a4a2c', '#d8433b']
    for i, (x, y) in enumerate(((-.95, .15), (.95, .15), (-1.75, .8), (1.75, .8), (-.5, 1.2), (.55, 1.25), (-1.25, 2.0), (1.3, 2.0), (0, 2.3), (-2.3, 2.1), (2.3, 2.2))): p = person(sk[i % 8], '#2a1710', cs[i % 8], '#3a4654', 'happy', 'hard' if i in (2, 5, 8) else 'lamp', vest=None if i in (2, 5, 8) else '#ff7a1a', scale=1.3); p['root'].location = (x, y, .1); L.append(p)
    for p in L + [F]: p['root'].rotation_euler.z = pi
    fi = empty(name='fish'); fm = mat('fish', '#8fb7c9', .25, .4); ball((.05, .16, .09), (0, 0, 0), fm, fi); cyl(.09, .1, (0, .19, 0), fm, .01, fi, rot=(pi / 2, 0, 0)); ball(.016, (.05, -.1, .02), mat('fe', '#101010', .1), fi); ball(.016, (-.05, -.1, .02), mat('fe', '#101010', .1), fi); tube([(0, -.15, 0), (0, -.1, .2), (0, 0, .34)], .006, mat('ln', '#ffffff', .5), fi); cam = Cam(29, 5)
    def f(t, D):
        for i, p in enumerate(L): cheer(p, t, i * 1.3, .1)
        u = ease((t - 1.75) / .3); F['root'].location.z = .1 + .05 * abs(math.sin(t * 5)); F['arms'][0].rotation_euler = (1.5 * u, -.2 * u, 0); F['arms'][1].rotation_euler = (0, 2.5 + .2 * math.sin(t * 9), 0); F['head'].rotation_euler = (.05, .08 * math.sin(t * 4), 0)
        bpy.context.view_layer.update(); h = F['arms'][0].matrix_world @ Vector((.07, .06, -.34)); fi.location = h + Vector((0, 0, -.33)); fi.scale = (1.15 * max(.01, u),) * 3; fi.rotation_euler = (1.2, .3 * math.sin(t * 8), .9)
        e = ease((t - 1.5) / .8); cam.put(lerp((.2, -6.6, 1.7), (-.35, -3.6, 1.55), e), lerp((0, 0, 1.25), (-.12, 0, 1.22), e), (0, -.4, 1.2), .03, t)
    return f

def s_outro():
    sky(*DAY, .95); mp = calm_set('#2f9aa6'); sun((.78, 0, .55), 4.6, '#fff0d0', .01); area((-3, -6, 4), (0, 0, 1), 3, 320, '#fff0e4'); b = boat(); A, B = fisher('happy'), fisher('wow'); sw = disc(lambda r, a: -.02 + .07 * _ss(.5, 6, r) - .1 * _ss(6.6, 7.5, r), .03, 7.5, swirl_mat('#2b919d', '#2f9aa6', '#f4fffb', .25, 7.5, 2.4, .75), 40, 90, 1.3); cam = Cam(33, 5)
    for m in (A, B): m['root'].parent = b; m['root'].rotation_euler.z = 0
    rod(A); rod(B)
    def f(t, D):
        k = ease((t - 3.0) / 1.4); mp.inputs['Location'].default_value = (t * .15, 0, t * .3); on = t > 3.35; A['root'].location = (0, -.55, -.13) if not on else (0, 0, -40); B['root'].location = (0, -.55, -.13) if on else (0, 0, -40)
        sw.scale = (max(.01, k),) * 2 + (1,); sw.location.z = -.05 + .13 * k - .25 * (k < .02); sw.rotation_euler.z = 1.6 * max(0, t - 3) ** 1.5; b.rotation_euler = (.02 * math.sin(t * 1.6), .03 * math.sin(t * 1.9) + .10 * k * math.sin(t * 6), pi - .35 + .9 * max(0, t - 3.4) ** 2); b.location.z = .04 * math.sin(t * 1.8)
        w = ease((t - 1.9) / .3) - ease((t - 3.2) / .2)
        for m in (A, B): m['arms'][0].rotation_euler = (.9, 0, 0); m['arms'][1].rotation_euler = (0, w * (2.5 + .3 * math.sin(t * 11)), 0) if not on else (.4, 1.3 + .4 * math.sin(t * 15), 0)
        A['head'].rotation_euler = (0, .12 * math.sin(t * 2.4), .30); B['head'].rotation_euler = (-.35 * (ease((t - 3.4) / .15) - ease((t - 4.1) / .2)), 0, .3)
        e = ease(t / D); cam.put(lerp((-.9, -5.6, 1.9), (-.4, -5.0, 2.6), e), lerp((0, 0, 1.0), (0, 0, .8), e), (0, 0, 1.1), .03, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, SAMPLES)
