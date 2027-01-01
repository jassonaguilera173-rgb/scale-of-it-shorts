"""Episode: He Threw the Ball Too Hard. His Dog Turned Around.  Usage: python ball.py SHOT OUT_DIR [first] [last] [step] [--draft]
One unit is half a metre, so the dog keeps its size. Ben faces +Y at yaw 0 and throws that way; Waffles faces -Y at yaw 0."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit2
kit2.TAN, kit2.GREY_, kit2.IVORY = (.90, .80, .64), (.78, .36, .07), (.95, .92, .84)          # cream with golden patches
from kit3 import *
from kit3 import _ss, _mix, _torus
from hole import ground_ring, blades
FPS = 24
SHOTS = {'head': 3.4, 'who': 1.5, 'fetch': 2.2, 'throwa': 1.1, 'backa': 1.55, 'throwb': 1.1, 'zip': 2.85, 'backb': 1.7, 'throwc': .8, 'map': 1.85, 'bus': 1.95, 'windup': 1.95, 'launch': 2.8, 'curve': 5.7, 'orbit': 2.2, 'stare': 1.9, 'turn': 2.75, 'wait': 1.65, 'catch': 1.1, 'trust': 1.7, 'cta': 3.9}
FAST = {'throwa', 'backa', 'throwb', 'zip', 'throwc', 'bus', 'launch', 'wait', 'catch', 'windup', 'backb'}

# ---------- characters ----------
def ben(face='happy', cap=True):
    p = person(skin='#e8b48c', hair='#6b3a1c', shirt='#2f9e6a', pants='#e6dcc6', shoes='#2b3a4a', style='short', face=face, scale=1.36, head=1.45, cap='#e0322b' if cap else None); lids(p); stand(p); W = mat('wh', '#ffffff', .6); t = lathe([(.187, .17), (.190, .21), (.186, .25)], W, parent=p['body']); t.scale.y = .70
    for o in p['head'].children:
        if o.type == 'MESH' and o.data.materials and o.data.materials[0].name.startswith('cap') and o.dimensions.z > .15: o.scale = (1.09, 1.08, 1.22)
    g = blob([((0, .03, -.27), (.085, .055, .09)), ((.05, .04, -.20), (.035, .035, .05)), ((-.05, .05, -.33), (.035, .04, .05)), ((0, .05, -.35), (.04, .04, .05)), ((.05, .05, -.33), (.035, .04, .05))], .010, 3, 'glove'); g.data.materials.append(mat('glove', '#8a4a20', .5, bump=.3, bump_scale=30)); g.parent = p['elbows'][0]; return p
def waffles(standing=False):
    d = dog(standing); z, y, r = (.80, -.07, .19) if not standing else (.80, -.42, .19); m = mat('collar', '#2f6fe0', .4, coat=.4); c = empty((0, y, z), d['root'], 'collar'); c.rotation_euler.x = .25; o = _torus(r, .034, (0, 0, 0), m, c); o.scale.z = 1.3; cyl(.055, .014, (0, -r - .03, -.07), mat('tag', '#ffc02e', .18, 1), parent=c, rot=(pi / 2, 0, 0)); return d
def baseball(r=.10):
    g = empty(name='baseball'); W = mat('bbw', '#fffdf6', .5, bump=.12, bump_scale=90); ball(r, (0, 0, 0), W, g, seg=40); R_ = mat('bbr', '#e0222a', .5)
    P = lambda a: Vector((math.cos(a) * .86 + .14 * math.cos(3 * a), math.sin(a) * .86 - .14 * math.sin(3 * a), .70 * math.sin(2 * a))).normalized() * r * 1.008
    n = 52; tube([P(2 * pi * i / 40) for i in range(41)], r * .018, R_, g)
    for i in range(n): a = 2 * pi * i / n; p, q = P(a), P(a + .02); d = (q - p).normalized(); s = d.cross(p.normalized()) * r * .11; tube([p - s - d * r * .05, p * 1.012, p + s - d * r * .05], r * .022, R_, g)
    return g
def mouth(d, b): b.parent = d['head']; b.location = (0, -.365, -.135); b.rotation_euler = (.4, .3, .2); d['tongue'].hide_render = True
def sitp(d, t, look=0, wag=.5, times=(.9, 2.2)): d['head'].rotation_euler = (.03 * math.sin(t * 2.1), .05 * math.sin(t * 1.3), look); d['tail'].rotation_euler.z = wag * math.sin(t * 14); blink(d, t, times); [setattr(e, 'rotation_euler', (0, s * -.08 * abs(math.sin(t * 2.3)), 0)) for e, s in zip(d['ears'], (1, -1))]
def gal(d, t, f=2.7, a=.75):
    """Gallop. Returns bounce height."""
    w = 2 * pi * f * t
    for l, q, k in zip(d['legs'], (0, .5, pi + .2, pi + .7), (1, 1, 1, 1)): l.rotation_euler.x = a * math.sin(w + q) * k
    d['root'].rotation_euler.x = .08 * math.sin(w + 1.2); d['head'].rotation_euler.x = -.08 * math.sin(w + 1.2); d['tail'].rotation_euler.z = .4 * math.sin(w * 1.5); [setattr(e, 'rotation_euler', (0, -s * (.35 + .35 * math.sin(w + 1)), 0)) for e, s in zip(d['ears'], (1, -1))]; return .12 * max(0, math.sin(w + .8))
def pitch(p, t, t0, k=1.0):
    """Wind-up ending in a release at t0. Returns True after the release."""
    a = ease((t - t0 + .62 * k) / (.42 * k)); b = ease((t - t0 + .14) / .17); c = ease((t - t0 - .12) / .35)
    arm(p, 1, lerp(lerp(.1, -1.15, a), lerp(2.5, .75, c), b) if b else lerp(.1, -1.15, a), .25 * a * (1 - b) + .08, lerp(.3, 1.2, a) * (1 - b) + .1)
    if 0 < b < 1: arm(p, 1, lerp(-1.15, 2.5, b), .2, lerp(1.2, .15, b))
    arm(p, 0, lerp(.1, 1.5, a) * (1 - .9 * b) + .1, .1, .5); p['body'].rotation_euler = (.14 * a * (1 - b) - .32 * b * (1 - .6 * c), 0, -.55 * a * (1 - b) + .35 * b * (1 - c)); p['head'].rotation_euler = (.05, 0, .45 * a * (1 - b) - .2 * b * (1 - c)); l = math.sin(pi * max(0, min(1, (t - t0 + .55 * k) / (.55 * k))))
    p['legs'][0].rotation_euler.x = 1.15 * l + .42 * b * (1 - .5 * c); p['knees'][0].rotation_euler.x = -1.4 * l - .1; p['legs'][1].rotation_euler.x = -.42 * b * (1 - .5 * c); return t >= t0
def hnd(p, i, d=.30): bpy.context.view_layer.update(); return p['elbows'][i].matrix_world @ Vector((0, .05, -d))

# ---------- places ----------
def field(seed=3, near=True, e=5.0, rot=(.80, 0, .75), col='#5fae38', s_=DAY):
    """Open park with trees and hills all the way round, so any camera direction works."""
    sky(*s_, .95); S = sun(rot, e, '#fff0d0', .01); m = mat('park', col, .9, bump=.8, bump_scale=1.2, vary=.3)
    if near: L = ground_ring(.02, mat('grass', '#58a834', .85, vary=.3, bump_scale=1.0, bump=.4), 11); L.location.z = .012; blades(L, 26000, .11, '#6cbc3a')
    bpy.ops.mesh.primitive_circle_add(vertices=64, radius=420, fill_type='NGON'); o = bpy.context.object; o.data.materials.append(m); R = random.Random(seed); sp = []
    while len(sp) < 120:
        a, r = R.uniform(0, 2 * pi), R.uniform(38, 120)
        if abs(r * math.cos(a)) > 9: sp.append((r * math.cos(a), r * math.sin(a), 0))
    forest(sp, 12, ('#4f9a34', '#6ab83e', '#3f8a30')); h = mat('hills', '#6aa65a', .95, vary=.2, bump_scale=.04); haze(h, rgb('#cfe4f6'), .0011)
    for i in range(16): a = 2 * pi * i / 16 + .1; ball((R.uniform(60, 110), R.uniform(60, 110), R.uniform(20, 46)), (290 * math.cos(a), 290 * math.sin(a), -2), h, seg=32)
    F = mat('dais', '#ffffff', .6); Y = mat('daic', '#ffc31a', .6)
    for _ in range(60):
        a, r = R.uniform(0, 2 * pi), R.uniform(1.8, 9); x, y = r * math.cos(a), r * math.sin(a); [ball((.035, .014, .008), (x + .035 * math.cos(q), y + .035 * math.sin(q), .135), F, rot=(0, 0, q), seg=8) for q in (0, 1.05, 2.1, 3.14, 4.2, 5.2)]; ball((.02, .02, .012), (x, y, .14), Y, seg=8)
    return S
def lines(n, L, spread, seed=1, col='#ffffff', e=2.5, r=.010):
    """Speed lines trailing towards -Y from the origin."""
    R = random.Random(seed); g = empty(name='lines'); m = mat('spd', col, .5, emit=e)
    for _ in range(n): a = R.uniform(0, 2 * pi); q = R.uniform(.3, 1) * spread; l = L * R.uniform(.4, 1); nosh(tube([(q * math.cos(a), -.1, q * math.sin(a)), (q * math.cos(a), -l * .5, q * math.sin(a)), (q * math.cos(a), -l, q * math.sin(a))], r, m, g, [.3, 1, .05]))
    return g
def rings(n, m=None): m = m or soft('#ffffff', .5, .6); return [nosh(_torus(1, .07, (0, 0, -60), m)) for _ in range(n)]
def fillf(at, e=130, back=False): area((at[0] - 2.6, at[1] + (4 if back else -4), at[2] + 2.2), at, 2.4, e, '#fff0dc')

# ---------- shots ----------
def s_head():
    """Ben shades his eyes at the horizon. Behind him a ball is coming, fast."""
    field(rot=(.80, 0, 2.5)); p = ben('happy'); p['root'].location = (-.25, 0, 0); d = waffles(); d['root'].location = (.85, -.25, 0); b = baseball(.11); l = lines(12, 3.4, .11, 2, e=2, r=.008); l.parent = b; fillf((0, 0, 1.6), 190, True); cam = Cam(38, 7)
    def f(t, D):
        k = (t / D) ** .8; b.location = lerp((1.5, -24, 5.0), (-.10, -1.0, 2.25), (t / D) ** 1.1); b.scale = (lerp(3.2, 1, min(1, k * 1.05)),) * 3; b.rotation_euler = (-t * 9, 0, 0); l.rotation_euler = (t * 9, 0, 0); arm(p, 1, 2.35, -.25, 1.5); arm(p, 0, .1, .35, .5); p['head'].rotation_euler = (.02, 0, .25 * math.sin(t * 1.1)); blink_p(p, t, (.8, 2.3)); d['root'].rotation_euler.z = pi; q = ease((t - .5) / .4); sitp(d, t, 0, .1); d['head'].rotation_euler = (.05, 0, 1.15 * q); e = ease(t / D); cam.put(lerp((.35, 5.2, 1.75), (.30, 4.3, 1.95), e), lerp((.2, 0, 1.50), (.10, 0, 1.68), e), lerp((0, 0, 1.9), (-.1, -1.2, 2.1), ease((t - 1.6) / 1)), .01, t)
    return f
def s_who():
    """Side on: a hand's width from his cap, almost frozen."""
    field(rot=(.80, 0, 1.2)); p = ben('happy'); b = baseball(.11); l = lines(26, 1.9, .13, 2, e=1.8); l.parent = b; R_ = rings(2); area((4, 2, 4), (0, 0, 2), 2, 170, '#fff0dc'); cam = Cam(44, 6)
    def f(t, D):
        b.location = (0, lerp(-1.35, -.60, t / D), 2.08); b.rotation_euler = (-t * 5, 0, 0); l.rotation_euler = (t * 5, 0, 0); arm(p, 1, 2.35, -.25, 1.5); arm(p, 0, .1, .1, .3); p['head'].rotation_euler = (0, 0, -.12); blink_p(p, t, (.7,))
        for i, r in enumerate(R_): u = (t * 1.2 + i * .5) % 1; r.location = (0, b.location.y - .1 - .5 * u, 2.08); r.rotation_euler = (pi / 2, 0, 0); r.scale = (.14 + .25 * u, .14 + .25 * u, .3 * (1 - u))
        e = ease(t / D); cam.put(lerp((4.6, -.4, 2.1), (3.9, -.5, 2.1), e), (0, -.22, 1.92), (0, -.3, 2), .006, t)
    return f
def s_fetch():
    field(); p = ben('happy'); p['root'].location = (-.62, .2, 0); p['root'].rotation_euler.z = -1.95; d = waffles(); d['root'].location = (.72, 0, 0); b = baseball(); fillf((0, 0, 1.3)); cam = Cam(36, 9)
    def f(t, D):
        d['root'].rotation_euler.z = -.72; j = .12 * abs(math.sin(t * 8)) * (.4 < t < 1.7); d['root'].location.z = j; sitp(d, t, 0, .7, (1.2,)); h = .28 * math.sin(t * 5); arm(p, 1, 1.75 + h, .05, .2); arm(p, 0, .1, .15, .3); b.location = hnd(p, 1, .36) + Vector((0, 0, .02)); d['head'].rotation_euler = (-.30 - .55 * h, 0, -.35); p['head'].rotation_euler = (-.05, .05 * math.sin(t * 5), 0); blink_p(p, t, (.5, 1.7)); e = ease(t / D); cam.put(lerp((.3, -6.4, 1.7), (.1, -5.5, 1.6), e), (.05, 0, 1.28), (0, 0, 1.3), .012, t)
    return f
def s_throwa():
    field(rot=(.80, 0, 2.3)); p = ben('happy'); b = baseball(); d = waffles(True); d['root'].location = (1.25, .2, 0); d['root'].rotation_euler.z = pi; fillf((0, 0, 1.3), 170, True); cam = Cam(34, 9); h0 = [Vector()]
    def f(t, D):
        r = pitch(p, t, .48, .75); h = hnd(p, 1, .36); u = t - .48
        if not r: h0[0] = h; b.location = h
        else: b.location = Vector((.1, .9, 2.5)) + Vector((.2 * u, 8 * u, 2.2 * u - 4 * u * u))
        b.rotation_euler = (-t * 14, 0, 0); k = ease((u - .05) / .3); d['root'].location = (1.25, .2 + 5.0 * max(0, u - .1) ** 1.2, gal(d, t) * k); blink_p(p, t, (.9,)); cam.put(lerp((2.5, 6.6, 1.5), (2.2, 6.2, 1.5), t / D), (.45, 0, 1.45), None, .015, t)
    return f
def runback(tired=False):
    field(); d = waffles(True); b = baseball(); mouth(d, b); fillf((0, 0, .8), 120); cam = Cam(34, 9); R = random.Random(2); G = mat('clip', '#4f9a30', .8); tf = [(tube([(0, 0, 0), (.02, 0, .08), (.05, 0, .14)], .008, G, d['head'], [1, .8, .2]), R.uniform(-.12, .12), R.uniform(-.05, .12)) for _ in range(9)] if tired else []; [setattr(o, 'location', (x, y, .20)) for o, x, y in tf]
    if tired: lf = tree((0, 0, 0), .5, d['head'], 2, '#5aa33a'); lf.location = (.05, .05, .16); lf.scale = (.6,) * 3
    p = ben('happy'); p['root'].location = (-1.0, -1.1, 0); p['root'].rotation_euler.z = -.5
    return d, p, cam
def s_backa():
    d, p, cam = runback()
    def f(t, D): y = lerp(8.5, .35, min(1, t / 1.45)); z = gal(d, t); d['root'].location = (.35, y, z * (y > .6)); blink(d, t, (.6,)); arm(p, 1, .9, .2, .2); cam.put(lerp((.5, -3.6, .95), (.5, -3.2, .9), t / D), lerp((.15, 3, .95), (.2, 0, .95), t / D), (.3, max(0, y - .6), .8), .012, t)
    return f
def s_backb():
    """Back again, with half a tree on his head."""
    d, p, cam = runback(True)
    def f(t, D): y = lerp(7.0, .1, ease(t / 1.35 * .55 + .25) if t < 1.35 else 1); y = max(.1, 7 - 5.3 * t); z = gal(d, t * .9, 2.3, .65 if y > .1 else 0); d['root'].location = (.35, y, z * (y > .2)); k = ease((t - 1.3) / .2); d['root'].rotation_euler.y = .22 * math.sin(t * 38) * k * (1 - ease((t - 1.6) / .1)); d['head'].rotation_euler.z = -.3 * k; blink(d, t, (.4, 1.5)); arm(p, 1, .9, .2, .2); cam.put(lerp((.5, -3.5, 1.0), (.45, -2.9, 1.0), t / D), lerp((.15, 3, 1.05), (.25, 0, 1.0), ease(t / 1.2)), (.3, max(0, y - .6), .9), .012, t)
    return f
def s_throwb():
    """Harder. A flat blast of a throw right past the camera."""
    field(rot=(.80, 0, 2.3)); p = ben('happy'); b = baseball(.11); l = lines(10, 2.4, .13, 4, r=.006); d = waffles(); d['root'].location = (1.15, -.3, 0); d['root'].rotation_euler.z = pi; R_ = rings(3); fillf((0, 0, 1.3), 180, True); cam = Cam(30, 9)
    def f(t, D):
        r = pitch(p, t, .62, 1.0); u = t - .62; b.location = Vector((.1, .9, 2.35)) + Vector((1.0 * u, 26 * u, -.9 * u)) if r else hnd(p, 1, .36); l.location = b.location if u > .03 else (0, 0, -60); b.rotation_euler = (-t * 30, 0, 0); sitp(d, t, 0, .2); d['head'].rotation_euler = (0, 0, 0); [setattr(e, 'rotation_euler', (0, -s * 1.1 * ease(u / .1), 0)) for e, s in zip(d['ears'], (1, -1))]
        for i, o in enumerate(R_): w = (u - i * .05) / .4; o.location = (.1, 1.2 + i * 1.3, 2.3) if 0 < w < 1 else (0, 0, -60); o.rotation_euler = (pi / 2, 0, 0); o.scale = (.2 + 1.3 * w, .2 + 1.3 * w, 1 - w) if 0 < w < 1 else (1, 1, 1)
        blink_p(p, t, ()); cam.put((1.5, 6.4, 1.35), (.4, 0, 1.5), None, .01 + .09 * (u > 0) * math.exp(-max(0, u) * 5), t * 4)
    return f
def s_zip():
    """Chasing the ball across the park at record speed."""
    field(7, near=False); b = baseball(.13); l = lines(13, 2.6, .17, 4, e=1.6, r=.006); R_ = rings(4); R = random.Random(3); G = mat('tuft', '#6cbc3a', .8); tg = empty(); [tube([(.03 * i, .03 * (i % 3), 0), (.045 * i, .03 * (i % 3) + .01 * i, .14), (.085 * i, .05 * (i % 3) + .02 * i, .26 - .012 * i * i)], .016, G, tg, [1, .8, .1]) for i in range(-3, 4)]; tu = Copies(tg); [tu.add((R.uniform(-5, 5), R.uniform(-5, 110), 0), R.uniform(0, 6), R.uniform(.7, 1.6)) for _ in range(900)]; F = Copies(ball((.07, .07, .07), (0, 0, .2), mat('pop', '#ff5a4a', .6), seg=12)); [F.add((R.uniform(-5, 5), R.uniform(-5, 110), 0)) for _ in range(160)]; W = mat('wpost', '#f6f1e6', .6); [(box((.16, .16, 1.5), (s * 3.2, y, .75), W), box((.06, 6, .12), (s * 3.2, y + 3, 1.2), W), box((.06, 6, .12), (s * 3.2, y + 3, .7), W)) for s in (1, -1) for y in range(-6, 112, 6)]; area((-3, 20, 4), (0, 20, 1), 2, 1, '#ffffff'); cam = Cam(27)
    def f(t, D):
        y = 30 * t; b.location = (.0, y, 1.35 + .03 * math.sin(t * 20)); b.rotation_euler = (-t * 22, .2, 0); l.location = b.location; e = ease(t / D); cam.put((lerp(1.7, -1.1, e), y - lerp(1.0, 2.3, e), lerp(1.25, 1.85, e)), (0, y + .5, 1.30), None, .05, t * 5)
        for i, o in enumerate(R_): u = (t * 2.2 + i / 4) % 1; o.location = (0, y - .2 - 2.8 * u, 1.35); o.rotation_euler = (pi / 2, 0, 0); o.scale = (.16 + .30 * u, .16 + .30 * u, .3 * (1 - u))
    return f
def s_throwc():
    """Five thousand: a shock cone and a flattened lawn."""
    field(rot=(.80, 0, 2.3)); p = ben('wow'); b = baseball(.11); l = lines(40, 6, .2, 4, '#fff0c0', 5); d = waffles(); d['root'].location = (1.15, -.3, 0); d['root'].rotation_euler.z = pi; R_ = rings(6); fillf((0, 0, 1.3), 180, True); cam = Cam(27, 9)
    def f(t, D):
        r = pitch(p, t, .30, .6); u = t - .30; b.location = Vector((.1, .9, 2.35)) + Vector((.5 * u, 70 * u, 5 * u)) if r else hnd(p, 1, .36); l.location = b.location if r else (0, 0, -60); sitp(d, t, 0, .2); k = ease(u / .08); d['root'].rotation_euler.x = .10 * k; [setattr(e, 'rotation_euler', (0, -s * 1.5 * k, 0)) for e, s in zip(d['ears'], (1, -1))]
        for i, o in enumerate(R_): w = (u - i * .03) / .42; o.location = (.1, 1.0 + i * 1.6, 2.3 + i * .1) if 0 < w < 1 else (0, 0, -60); o.rotation_euler = (pi / 2, 0, 0); o.scale = (.2 + 2.4 * w, .2 + 2.4 * w, 2 * (1 - w)) if 0 < w < 1 else (1, 1, 1)
        cam.put((1.7, 6.6, 1.2), (.4, 0, 1.6), None, .01 + .16 * (u > 0) * math.exp(-max(0, u) * 4), t * 5)
    return f
def arcpts(a0, a1, h, r, n=40): return [(math.sin(lerp(a0, a1, i / n)) * (r + h * math.sin(pi * i / n)), 0, math.cos(lerp(a0, a1, i / n)) * (r + h * math.sin(pi * i / n))) for i in range(n + 1)]
def grow(o, k): o.data.bevel_factor_end = max(.0001, min(1, k))
def s_map():
    """Three hundred miles on the map, drawn as a hop between two pins."""
    from vacuum import top
    stars(); r = 12.0; g, o = globe(r, .5, .2); g.location.z = -r; top(g, -82, 30, 0, 0); sun((.6, 0, .6), 4.0, '#fff0d6', .012); a1 = 316 / 3959; P = arcpts(-a1 / 2, a1 / 2, .42, r); Y = mat('path', '#ffd21f', .4, emit=2.2); pt_ = tube([(x, y, z - r + .012) for x, y, z in P], .014, Y); b = baseball(.06); pr = mat('pin', '#ff3b30', .3, coat=.6, emit=.3); pins = []
    for s in (-1, 1): q = empty((s * r * math.sin(a1 / 2), 0, r * math.cos(a1 / 2) - r)); cyl(.0, .17, (0, 0, .085), pr, .035, q); ball(.06, (0, 0, .20), pr, q); ball(.025, (0, -.05, .20), mat('pinw', '#ffffff', .4), q); pins.append(q)
    R_ = rings(2, mat('dust', '#ffe9b0', .6, emit=.8)); area((-1.5, -2.5, 2), (0, 0, 0), 1.5, 50, '#fff0dc'); cam = Cam(33)
    def f(t, D):
        k = ease((t - .10) / .85); grow(pt_, k); i = k * 40; j = min(39, int(i)); q = Vector(P[j]).lerp(Vector(P[j + 1]), i - j); b.location = (q.x, 0, q.z - r + .03); b.rotation_euler = (0, t * 20, 0); pins[0].scale = (ease(t / .15) + .001,) * 3; u = t - .95; pins[1].scale = ((ease(u / .2) * (1 + .3 * math.exp(-max(0, u) * 7) * math.sin(u * 22)) if u > 0 else .001),) * 3
        for n_, o_ in enumerate(R_): w = (u - .1 * n_) / .5; o_.location = (pins[1].location.x, 0, pins[1].location.z + .01) if 0 < w < 1 else (0, 0, -60); o_.scale = (.05 + .4 * w, .05 + .4 * w, .1) if 0 < w < 1 else (1, 1, 1)
        e = ease(t / D); cam.put(lerp((-.5, -2.0, 1.25), (.15, -1.75, 1.15), e), (0, .12, .08), None, .003, t)
    return f
def s_bus():
    """Waffles at the bus window, ball in his mouth, like any commuter."""
    sky(*DAY, .95); sun((.80, 0, .55), 4.8, '#fff0d0', .01); B = mat('busy', '#ffb81f', .25, coat=1); W = mat('busw', '#fff8ea', .4); K = mat('busk', '#20242a', .5); ST = mat('seat', '#2f8f8a', .8, bump=.3, bump_scale=50); g = empty()
    def bx(s, l, m, v=.03): return box(s, l, m, parent=g, bevel=v)
    bx((9, .12, 1.3), (0, 0, .05), B); bx((9, .14, .14), (0, -.01, .45), mat('buss', '#e0322b', .3, coat=.6)); bx((9, .12, .62), (0, 0, 2.75), B); [bx((.20, .12, 1.9), (x, 0, 1.55), B) for x in (-3.6, -1.15, 1.15, 3.6)]; [bx((w_, .16, .07), (x, 0, z), K, .01) for x, w_ in ((-2.375, 2.24), (0, 2.08), (2.375, 2.24)) for z in (.73, 2.42)]; bx((9, 2.6, .1), (0, 1.4, -.35), K); [bx((1.5, .30, 1.75), (x, .95 + .2, .55), ST, .10) for x in (-2.35, 0, 2.35)]; bx((9, .10, .12), (0, 2.5, .8), B); bx((9, .1, .6), (0, 2.5, 2.75), B); [bx((.2, .1, 2), (x, 2.5, 1.6), B) for x in (-3.4, -1.1, 1.3, 3.6)]
    d = waffles(); d['root'].parent = g; d['root'].location = (.06, .52, .46); d['root'].rotation_euler.z = -.30; b = baseball(.105); mouth(d, b); p = person(skin='#f0c9a4', hair='#8a8f98', shirt='#3b4a66', pants='#2b3244', style='bald', face='happy', stache='#8a8f98', glasses=True, scale=1.5, head=1.25); lids(p); p['root'].parent = g; p['root'].location = (1.72, .75, -.62); p['root'].rotation_euler.z = pi; n = box((.9, .02, .62), (1.72, .22, 1.35), mat('news', '#f4f1e8', .8), (.25, 0, 0), g); arm(p, 0, 1.1, .1, .6); arm(p, 1, 1.1, .1, .6)
    T = empty(); R = random.Random(4); [tree((x, R.uniform(9, 16), -2), R.uniform(6, 9), T, i % 5, ('#5aa33a', '#6ab83e', '#4b9636')[i % 3]) for i, x in enumerate(range(-20, 60, 5))]; box((300, 80, .1), (0, 42, -2.1), mat('park', '#6ab83c', .9, bump=.6, bump_scale=1, vary=.3)); area((-1.5, -4.5, 3), (0, .5, 1.3), 2, 150, '#fff0dc'); cam = Cam(40, 8)
    def f(t, D): T.location.x = -9 * t; g.location.z = .02 * math.sin(t * 21) + .03 * abs(math.sin(t * 5)); sitp(d, t, .1, .2, (.7, 1.5)); d['head'].rotation_euler = (.02, .06 * math.sin(t * 5), .12 + .25 * math.sin(t * 1.6)); p['head'].rotation_euler.z = .55 * ease((t - .7) / .4); blink_p(p, t, (1.25,)); e = ease(t / D); cam.put(lerp((.5, -6.2, 1.6), (.35, -5.2, 1.6), e), lerp((.45, 0, 1.45), (.30, 0, 1.48), e), (0, .2, 1.4), .01, t)
    return f
def s_windup():
    """The big one: low camera, wind rising, leaves circling him."""
    field(s_=('#1f57b0', '#79aee0', '#ffe2b0')); p = ben('happy'); b = baseball(.11); R = random.Random(5); G = [mat('lf%d' % i, c, .7) for i, c in enumerate(('#6cbc3a', '#a8d84a', '#ffffff'))]; L = [(ball((.05, .03, .008), (0, 0, 0), G[i % 3], seg=8), R.uniform(0, 2 * pi), R.uniform(1.0, 2.6), R.uniform(0, 3.4), R.uniform(2, 4)) for i in range(90)]; p['root'].rotation_euler.z = -2.2; fillf((0, 0, 1.3), 150); gl = mat('glw', '#fff0a0', .5, emit=7); bm = b.children[0].data.materials[0]; cam = Cam(25, 10)
    def f(t, D):
        k = ease(t / 1.6); arm(p, 1, lerp(.2, -1.25, k), .35 * k, lerp(.2, 1.1, k)); arm(p, 0, lerp(.1, 1.7, k), .1, .5); p['body'].rotation_euler = (.20 * k, 0, -.65 * k); p['head'].rotation_euler = (.05, 0, .55 * k); p['legs'][0].rotation_euler.x = 1.35 * k; p['knees'][0].rotation_euler.x = -1.5 * k; j = .012 * math.sin(t * 60) * ease((t - 1.0) / .5); p['root'].location = (j, 0, 0); b.location = hnd(p, 1, .36); em(bm, 2.2 * ease((t - .9) / .9), '#ffd98a'); blink_p(p, t, (.5,))
        for o, a, r, z, v in L: q = a + v * t * (.4 + k); o.location = (r * math.cos(q), r * math.sin(q), (z + .8 * t * k) % 3.6 * k + .1); o.rotation_euler = (t * v * 2 + a, t * v, a)
        e = ease(t / D); cam.put(lerp((1.6, -5.2, .75), (.9, -4.3, .45), e), lerp((0, 0, 1.35), (0, 0, 1.55), e), (0, 0, 1.5), .008 + .03 * k, t * 3)
    return f
def s_launch():
    """Release: shock rings tear over the grass and the ball is gone over the horizon."""
    field(s_=('#1f57b0', '#79aee0', '#ffe2b0')); p = ben('wow', cap=True); d = waffles(); d['root'].location = (1.0, -.1, 0); d['root'].rotation_euler.z = pi; b = baseball(.13); l = lines(50, 16, .3, 4, '#fff0c0', 7, .02); R_ = rings(8); tr = tube([(0, 1, 2.4), (.2, 60, 4.5), (.4, 400, 13)], .09, mat('trail', '#fff3c8', .5, emit=2.5)); fillf((0, 0, 1.3), 120); cp = [o for o in p['head'].children if o.data and o.data.materials and o.data.materials[0].name.startswith('cap')]; c0 = [o.location.copy() for o in cp]; cam = Cam(24)
    def f(t, D):
        r = pitch(p, t, .28, .5); u = t - .28; b.location = (Vector((.0, 1.0, 2.35)) + Vector((.1 * u, 150 * u, 4 * u)) if r else hnd(p, 1, .36)); l.location = b.location if r else (0, 0, -90); grow(tr, u / .8); tr.hide_render = not r; tr.data.bevel_depth = .09 * max(.05, 1 - u / 2.2); k = ease(u / .1); w = k * math.exp(-max(0, u - .1) * 1.2); sitp(d, t, 0, .2, (1.2,)); [setattr(e, 'rotation_euler', (0, -s * 1.3 * w * (1 + .15 * math.sin(t * 50)), 0)) for e, s in zip(d['ears'], (1, -1))]; d['root'].rotation_euler.x = .12 * w; d['head'].rotation_euler.z = .8 * ease((t - 1.7) / .3)
        for o, z in zip(cp, c0): h = max(0, u - .02); o.location = z + Vector((.2 * h, -1.6 * h, 1.9 * h - 1.3 * h * h)) if h < 1.2 else Vector((0, -3, -3)); o.rotation_euler.x = -3 * h
        for i, o in enumerate(R_): q = (u - i * .05) / .8; o.location = (.0, 1.0 + i * 3.2, 2.3 - .9 * (i % 2)) if 0 < q < 1 else (0, 0, -90); o.rotation_euler = (pi / 2, 0, 0); o.scale = (.3 + 5 * q, .3 + 5 * q, 3 * (1 - q)) if 0 < q < 1 else (1, 1, 1)
        if u > .45: arm(p, 1, 2.0 * (1 - ease((u - .6) / .5)) * .4 + .1, .3, .2); p['body'].rotation_euler = (0, 0, 0)
        e = ease((t - .3) / 2); cam.put(lerp((.9, -4.2, 1.25), (.5, -5.0, 1.9), e), lerp((.3, 4, 1.75), (.3, 4, 1.95), e), None, .012 + .22 * (u > 0) * math.exp(-max(0, u) * 3.5), t * 5)
    return f

def mini(r, k=.06):
    """Tiny Ben and Waffles on top of the globe."""
    p = ben('happy'); p['root'].scale = (1.36 * k,) * 3; p['root'].location = (-.03, 0, r - .004); p['root'].rotation_euler.z = -pi / 2; return p
def space(r=2.0):
    stars(k=1.1); g, o = globe(r, .42, .3, 0); sun((.85, 0, .55), 4.2, '#fff0d6', .012); sun((1.2, 0, .55 + pi), .9, '#7fb0ff', .05); g.rotation_euler = (.35, 0, .2); return g
OR = 2.30
def s_curve():
    """The ball flies straight on; the ground bends away underneath it."""
    g = space(); p = mini(2.0, .10); b = baseball(.075); l = lines(18, .55, .08, 3, '#fff0c0', 3, .005); N = 60; A = 1.75; path = tube([(OR * math.sin(A * i / N), 0, OR * math.cos(A * i / N)) for i in range(N + 1)], .014, mat('path', '#ffd21f', .4, emit=3)); W = mat('strt', '#ffffff', .4, emit=2.5); dots = [ball(.020, (.12 * i, 0, OR), W, seg=10) for i in range(1, 32)]; ar = mat('arr', '#ff5a4a', .4, emit=2); AR = []
    for i in range(1, 6): a = empty((0, 0, 0)); tube([(0, 0, 0), (0, 0, -.5), (0, 0, -1)], .014, ar, a); q = empty(parent=None); cyl(.0, .09, (0, 0, .045), ar, .0, q); cyl(.045, .09, (0, 0, 0), ar, 0, q, (pi, 0, 0)); AR.append((a, q, i * .30))
    veil_ = ball(2.22, (0, 0, 0), soft('#8fd0ff', .0, .5), seg=96); nosh(veil_); cam = Cam(33)
    at = mat('airr', '#8fd4ff', .5, emit=1.4); air_ = _torus(2.13, .07, (0, .0, 0), at, rot=(pi / 2, 0, 0)); nosh(air_)
    def f(t, D):
        u = max(0, t - .9); a = min(A, .05 + .36 * u); k = a / A; grow(path, k); b.location = (OR * math.sin(a), 0, OR * math.cos(a)); b.rotation_euler = (0, t * 9, 0); l.location = b.location; l.rotation_euler = (a, 0, -pi / 2) if False else (0, a, -pi / 2); w = 1 - ease((t - .35) / .7); air_.scale = (1 + .25 * (1 - w),) * 3; em(at, 1.4 * w); air_.hide_render = w < .02; air_.data.materials[0] = at
        for i, o in enumerate(dots): o.scale = (ease((t - 1.3 - .05 * i) / .2) + .001,) * 3
        for o, q, x in AR:
            s = ease((t - 2.1 - x) / .4); z1 = math.sqrt(max(.01, 4.04 - x * x * 1.6 * 1.6)); X = x * 1.6; z1 = math.sqrt(max(.01, 4.04 - X * X)) if X < 2 else 0; L = (OR - .05 - z1 - .08) * s; vis = s > .01 and a > math.asin(min(.99, X / OR)) - .2 and X < 1.95; o.location = (X, 0, OR - .05) if vis else (0, 0, -90); o.scale = (1, 1, max(.001, L)); q.location = (X, 0, OR - .05 - L) if vis else (0, 0, -90)
        stand(p); arm(p, 1, 1.7, .1, .1); e = ease((t - .5) / 4.2); cam.put(lerp((.10, -3.0, 2.45), (.75, -7.6, 1.7), e), lerp((.25, 0, 2.28), (.75, 0, 1.05), e), None, .004, t)
    return f
def s_orbit():
    """One lap, seen from space."""
    g = space(1.7); b = baseball(.11); N = 90; r = 1.98; path = tube([(r * math.sin(2 * pi * i / N), 0, r * math.cos(2 * pi * i / N)) for i in range(N + 1)], .016, mat('path', '#ffd21f', .4, emit=3)); H = empty(); path.parent = H; b.parent = H; H.rotation_euler = (.55, 0, .25); cam = Cam(31)
    def f(t, D): k = .12 + .86 * t / D; grow(path, k); a = 2 * pi * k; b.location = (r * math.sin(a), 0, r * math.cos(a)); b.rotation_euler = (0, t * 12, 0); g.rotation_euler.z = .2 + .35 * t; e = ease(t / D); cam.put(lerp((.4, -6.9, .5), (-.3, -7.8, .8), e), (0, 0, .25), None, .01, t)
    return f
def duo(face='happy', rot=(.80, 0, 2.5), cap=True):
    S = field(rot=rot); p = ben(face, cap); p['root'].location = (-.45, 0, 0); d = waffles(); d['root'].location = (.72, -.05, 0); d['root'].rotation_euler.z = pi; fillf((0, 0, 1.5), 190, True); return S, p, d
def s_stare():
    S, p, d = duo(); cam = Cam(36, 8)
    def f(t, D): arm(p, 1, 2.35, -.25, 1.5); arm(p, 0, .1, .35, .6); p['head'].rotation_euler = (.0, 0, .35 * math.sin(t * 1.9)); blink_p(p, t, (.9,)); sitp(d, t, -.0, .15, (.6, 1.4)); d['head'].rotation_euler.z = .25 * math.sin(t * 1.9 - .5); e = ease(t / D); cam.put(lerp((.1, 6.1, 1.35), (.1, 5.5, 1.5), e), lerp((.1, 0, 1.35), (.1, 0, 1.35), e), (0, 0, 1.5), .01, t)
    return f
def s_turn():
    """Waffles thinks it over, then turns right round."""
    S, p, d = duo(); cam = Cam(40, 8)
    def f(t, D):
        arm(p, 1, 2.35, -.25, 1.5); arm(p, 0, .1, .35, .6); p['head'].rotation_euler = (0, 0, -.15); blink_p(p, t, (1.3,)); q = ease((t - .05) / .25) - ease((t - .55) / .2); k = ease((t - .75) / .65); sitp(d, t, 0, .15 + .4 * (t > 1.7), (.5,)); d['head'].rotation_euler = (-.1 * q, .28 * q, -.9 * q + 1.0 * math.sin(pi * max(0, min(1, (t - .6) / .8))) + .35 * ease((t - 1.7) / .4) * math.sin(t * 2.5)); d['root'].rotation_euler.z = pi + pi * k; d['root'].location.z = .14 * abs(math.sin(pi * 2 * k)); [setattr(e, 'rotation_euler', (0, s * .25 * ease((t - 1.7) / .2), 0)) for e, s in zip(d['ears'], (1, -1))]; e = ease(t / D); cam.put(lerp((.25, 5.6, 1.35), (.45, 4.9, 1.3), e), lerp((.15, 0, 1.25), (.25, 0, 1.2), e), (.3, 0, 1.2), .01, t)
    return f
def s_wait():
    """Eighty-four minutes: the sun slides over, clouds race, nobody moves."""
    S, p, d = duo(); m = cloud_mat(); cl = [cloud((x, -60 - 9 * i, 26 + 5 * (i % 3)), 7 + i % 3 * 2, m, i) for i, x in enumerate((-46, -24, 2, 24, 48))]; cam = Cam(33)
    def f(t, D): k = t / D; S.rotation_euler = (lerp(.95, .75, k), 0, lerp(1.7, 3.3, k)); [setattr(o.location, 'x', (-46, -24, 2, 24, 48)[i] - 46 * k) for i, o in enumerate(cl)]; arm(p, 1, 2.35, -.25, 1.5); arm(p, 0, .1, .35, .6); p['body'].rotation_euler.y = .05 * math.sin(t * 9); d['root'].rotation_euler.z = 0; sitp(d, t, .1 * math.sin(t * 8), .5, ()); cam.put(lerp((.15, 7.6, 1.7), (.15, 7.0, 1.6), k), (.1, 0, 1.95), None, .006, t)
    return f
def s_catch():
    """Side on: a leap, a snap, a centimetre from the cap."""
    field(rot=(.80, 0, 1.2)); p = ben('happy'); p['root'].location = (0, .95, 0); d = waffles(True); b = baseball(.11); l = lines(26, 3, .13, 2, e=2.2); R_ = rings(3); area((5, -1, 4), (0, 0, 1.6), 2.5, 260, '#fff0dc'); cam = Cam(37); T = .42
    def f(t, D):
        u = t - T; arm(p, 1, 2.35, -.25, 1.5); arm(p, 0, .1, .1, .4); q = ease((u - .2) / .2); p['head'].rotation_euler = (.02, 0, 1.2 * q); p['body'].rotation_euler.x = -.08 * math.sin(pi * min(1, max(0, u) / .4)); blink_p(p, t, (.46,)); s = .35 + .65 * 1; h = 1.25 * math.sin(pi * max(0, min(1, (t - .05) / .85))) ; d['root'].location = (0, -.02 - .25 * min(1, t / .4) + .22 * ease(u / .1) * (u > 0), h); d['root'].rotation_euler = (-.55 * math.cos(pi * max(0, min(1, (t - .05) / .85))) * (h > .01), 0, 0); [setattr(o, 'rotation_euler', (v, 0, 0)) for o, v in zip(d['legs'], (.9, 1.1, -.8, -.6) if h > .05 else (0, 0, 0, 0))]; d['tail'].rotation_euler.z = .6 * math.sin(t * 18); [setattr(o, 'rotation_euler', (0, -s_ * .9 * (h > .1), 0)) for o, s_ in zip(d['ears'], (1, -1))]; blink(d, t, (T + .06,))
        bpy.context.view_layer.update(); M = d['head'].matrix_world @ Vector((0, -.39, -.10)); d['tongue'].hide_render = u > 0
        b.location = M + Vector((0, 15 * u, .6 * u)) if u < 0 else M; l.location = b.location if u < .03 else (0, 0, -60); b.rotation_euler = (min(t, T) * 25, 0, 0)
        for i, o in enumerate(R_): w = (u - .04 * i) / .35; o.location = M if 0 < w < 1 else (0, 0, -60); o.rotation_euler = (0, pi / 2, 0); o.scale = (.2 + 1.3 * w, .2 + 1.3 * w, 1 - w) if 0 < w < 1 else (1, 1, 1)
        cam.put((7.6, -.25, 1.6), (0, -.28, 1.45), None, .012 + .14 * (u > 0) * math.exp(-max(0, u) * 7), t * 5)
    return f
def s_trust():
    """Waffles, ball in mouth, unbothered. Ben, not."""
    field(); p = ben('wow'); p['root'].location = (-.62, .25, 0); d = waffles(); d['root'].location = (.55, -.25, 0); b = baseball(.105); mouth(d, b); sm = soft('#e9edf2', .6, .3); S = [nosh(ball(.06, (0, 0, -9), sm, seg=14)) for _ in range(6)]; fillf((0, 0, 1.3), 150); cam = Cam(38, 7)
    def f(t, D):
        p['root'].rotation_euler.z = -2.2; arm(p, 1, .9, .1, 2.0); arm(p, 0, .2, .2, .3); p['head'].rotation_euler = (-.22, 0, 0); blink_p(p, t, (.5, .8)); d['root'].rotation_euler.z = -.12; sitp(d, t, -.05, .7, (.9,)); d['head'].rotation_euler.x = -.06; bpy.context.view_layer.update(); M = b.matrix_world.translation
        for i, o in enumerate(S): u = (t * .9 + i / 6) % 1; o.location = M + Vector((.05 * math.sin(i * 2 + t * 3), -.05, .1 + .7 * u)); o.scale = (.5 + 1.4 * u,) * 3
        e = ease(t / D); cam.put(lerp((.2, -5.4, 1.5), (.25, -4.3, 1.35), e), lerp((.02, 0, 1.3), (.15, 0, 1.2), e), (.4, -.5, 1.1), .01, t)
    return f
def s_cta():
    """He drops the ball and noses it to you."""
    field(); p = ben('happy'); p['root'].location = (-.68, .35, 0); d = waffles(); d['root'].location = (.45, .1, 0); b = baseball(.11); fillf((0, 0, 1.2), 150); cam = Cam(33, 9)
    def f(t, D):
        stand(p); p['root'].rotation_euler.z = pi - .15; w = math.sin(t * 9); arm(p, 1, 2.7, -.45 - .22 * w, .2) if False else arm(p, 1, .2, .15, .3); arm(p, 0, 2.7, -.35 - .2 * w, .2); p['head'].rotation_euler = (.04, .06 * math.sin(t * 5), 0); blink_p(p, t, (.9, 2.5)); p['root'].location.z = .10 * abs(math.sin(t * 6)) * (t < 2.4); d['root'].rotation_euler.z = -.08; sitp(d, t, 0, .8, (1.6, 3.0)); n = math.sin(pi * max(0, min(1, (t - .95) / .6))); d['head'].rotation_euler.x = .55 * n - .03; d['root'].location.z = .10 * abs(math.sin(t * 10)) * (t > 2.0); d['tongue'].hide_render = t < .35; bpy.context.view_layer.update(); M = d['head'].matrix_world @ Vector((0, -.38, -.12)); u = t - .35; v = max(0, t - 1.25)
        if u < 0: b.location = M
        else:
            z = max(.11, M.z - 4.9 * u * u) if u < .45 else .11 + .25 * max(0, math.sin((u - .45) * 9)) * math.exp(-(u - .45) * 6); y = -.55 - 2.2 * (1 - math.exp(-v * 1.3)); b.location = (.45 - .22 * (1 - math.exp(-v * 1.3)), y, z); b.rotation_euler = (-(y) / .11, 0, 0)
        e = ease(t / D); cam.put(lerp((.05, -5.6, 1.35), (.05, -5.3, 1.1), e), lerp((0, 0, 1.25), (0, 0, 1.05), e), lerp((0, 0, 1.2), (.2, -2, .3), ease((t - 1.4) / 1)), .01, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {'*': 4})
