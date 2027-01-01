"""Episode: He Tried to Hibernate With a Bear.  Usage: python finn.py SHOT OUT_DIR [first] [last] [step] [--draft]
Plainly a cartoon: the bear gives lessons with a blackboard. Finn faces +Y at yaw 0 (pi = towards the camera); the bear's nose points to -Y at yaw 0."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from kit2 import surface, forest, Copies
from penguin import paint, board, fishy
from bear import bear, look
from tooth import glints, burst, gold, shut, place, hnd, fill
FPS = 24
SHOTS = {'read': 3.2, 'months': 2.5, 'plan': 2.55, 'winter': 1.1, 'ask': 3.85, 'eat': 2.15, 'great': 2.15, 'rules': 3.85, 'hand': 1.35, 'asleep': 1.2, 'heart': 2.3, 'weight': 1.85, 'muscle': 2.6, 'eleven': 2.7, 'day': 2.15, 'tells': 2.5, 'snow': .7, 'math': 1.25, 'spring': 2.8, 'again': 2.3, 'cta': 4.55}
FAST = {'eleven', 'day'}
FN = '#b0743c'
# ---------- the two of them ----------
def finn(face='happy', s=.72, hood=True):
    """A boy in a home-made bear suit."""
    p = person(skin='#f2c6a4', hair='#c8682c', shirt=FN, pants=FN, shoes='#6a4020', style='messy', face=face, scale=s, head=1.42); lids(p); stand(p); h = p['head']; F = mat('ons', FN, .95, sheen=.8, bump=.5, bump_scale=80); L = mat('onl', '#f0d4a0', .95, sheen=.8, bump=.4, bump_scale=80)
    if hood:
        o = blob([((0, -.05, .175), (.185, .165, .205)), ((0, -.03, .33), (.13, .13, .06))], .012, 4, 'hd'); o.data.materials.append(F); o.parent = h; [(ball((.060, .035, .060), (q * .125, -.03, .365), F, h, seg=22), ball((.036, .02, .036), (q * .125, -.002, .365), L, h, seg=18)) for q in (1, -1)]; tube([(.168 * math.sin(a), .078, .165 + .195 * math.cos(a)) for a in [(-2.5 + 5.0 * i / 14) for i in range(15)]], .020, F, h)
    p['belly'] = ball((.125, .055, .165), (0, .085, .24), L, p['body'], seg=28); ball(.05, (0, -.13, .0), F, p['body'], seg=18); return p
def bshut(b, k=1): [setattr(e, 'scale', (1, 1, max(.06, 1 - k))) for e, _ in b['eyes']]
def cap(b):
    """Nightcap."""
    g = empty((.02, .02, .17), b['head']); N = mat('ncp', '#3f6fd8', .9, sheen=.5); W = mat('ncw', '#ffffff', .9, sheen=.5); o = tube([(0, 0, .0), (.02, .02, .14), (.12, .04, .26), (.26, .03, .24)], .155, N, g, [1, .78, .42, .12]); _torus(.155, .040, (0, 0, .02), W, g); ball(.055, (.27, .03, .22), W, g, seg=18); return g
def sleeper(dens=.8, capped=True):
    """Bear flat on her belly, chin on the floor."""
    b = bear(True, dens); b['root'].location.z = -.36; b['head'].location = (0, -.98, .66); b['head'].rotation_euler = (.16, 0, 0)
    for l, (x, z) in zip(b['legs'], ((-1.25, -.35), (-1.25, .35), (1.25, -.5), (1.25, .5))): l.rotation_euler = (x, 0, z); l.location.z = .50
    bshut(b); capped and cap(b); return b
def breathe(b, t, f=.28): k = .5 - .5 * math.cos(2 * pi * f * t); b['root'].scale = (1 + .018 * k, 1, 1 + .035 * k); return k
def zzz(n=3): m = mat('zz', '#ffffff', .4, emit=1.2); return [text('Z', .16 + .05 * i, (0, 0, -9), m, (pi / 2, 0, 0), None, .012) for i in range(n)]
def zs(Z, t, at, d=(.18, 0, .42)):
    for i, o in enumerate(Z): q = (t * .55 + i / len(Z)) % 1; o.location = Vector(at) + Vector(d) * q * 1.6 + Vector((.05 * math.sin(q * 9), 0, 0)); o.scale = (max(.001, min(1, q * 5) * (1 - max(0, q - .75) * 4)),) * 3; o.rotation_euler = (pi / 2, .3 * math.sin(q * 8), 0)
def booko(s=1.0, col='#c8303a'):
    """Open book seen from the cover side; pages face +Y."""
    g = empty(); g.scale = (s,) * 3; C = mat('bkc' + col, col, .6); P = mat('pag', '#fff4d8', .9); [(box((.20, .012, .27), (q * .10, .0, 0), C, (0, 0, q * .22), g, .004), box((.185, .024, .25), (q * .095, .018, 0), P, (0, 0, q * .22), g, .004)) for q in (1, -1)]; return g
def holdbook(p, g, d=.30, z=.0): yaw = p['root'].rotation_euler.z; s = p['root'].scale.x; h = (hnd(p, 0) + hnd(p, 1)) / 2; g.location = h + Vector((-math.sin(yaw) * .04, math.cos(yaw) * .04, .05 + z)); g.rotation_euler = (.25, 0, yaw + pi)
# ---------- places ----------
def cave(out='snow', lamp=(.75, -.35), warm=150, mouth=(.5, .9)):
    """Rock dome with a round way out at the back."""
    (sky('#8fc0ea', '#d4e8f8', '#ffffff', .85) if out == 'snow' else sky('#4f9fe0', '#a8d8f4', '#fff4dc', .95) if out == 'spring' else sky('#1a2858', '#33509a', '#8a9ad0', .8, stars=1)); expo(1.2); N, K = 130, 200; V = []; nz = lambda q, s: noise.noise(Vector(q) * s)
    for i in range(N):
        f = .5 * pi * i / (N - 1) + .02
        for j in range(K): a = 2 * pi * j / K; d = Vector((math.sin(f) * math.cos(a), math.sin(f) * math.sin(a), math.cos(f))); r = 1 + .10 * nz(d, 3) + .05 * nz(d, 8); V.append((4.4 * r * d.x, .6 + 5.6 * r * d.y, 4.3 * r * d.z))
    c = Vector((math.sin(mouth[0]), math.cos(mouth[0]), .38)).normalized(); F = []
    for i in range(N - 1):
        for j in range(K):
            q = (i * K + j, i * K + (j + 1) % K, (i + 1) * K + (j + 1) % K, (i + 1) * K + j); v = Vector(V[q[0]]) - Vector((0, .6, 0)); u = Vector((v.x / 4.4, v.y / 5.6, v.z / 4.3)).normalized()
            if math.hypot((u - c).x, (u - c).z * 1.0, (u - c).y) > .40: F.append(q)
    me = bpy.data.meshes.new('cv'); me.from_pydata(V, [], F); me.materials.append(mat('cvm', '#8d8596', .95, bump=.9, bump_scale=2.5, vary=.35)); [setattr(p, 'use_smooth', True) for p in me.polygons]; o = bpy.data.objects.new('cv', me); bpy.context.collection.objects.link(o)
    e1 = c.cross(Vector((0, 0, 1))).normalized(); e2 = e1.cross(c); rim = []
    for i in range(41): a = 2 * pi * i / 40; d = (c + (e1 * math.cos(a) + e2 * math.sin(a)) * (.43 + .02 * math.sin(a * 5))).normalized(); rr = 1 + .10 * nz(d, 3) + .05 * nz(d, 8); rim.append((4.4 * rr * d.x, .6 + 5.6 * rr * d.y, 4.3 * rr * d.z))
    tube(rim, .25, mat('cvm', '#8d8596', .95, bump=.9, bump_scale=2.5, vary=.35))
    box((11, 14, .1), (0, .6, -.05), mat('cvf', '#a8927a', .95, bump=.8, bump_scale=3, vary=.3)); G = mat('cg', '#f4f9ff' if out == 'snow' else '#6fbf4a' if out == 'spring' else '#5a6a8a', .9, bump=.5, bump_scale=3); box((60, 50, .1), (6, 31, -.03), G); forest([(2.5 + i * 2.2, 13 + (i % 3) * 3, 0) for i in range(-2, 6)], 6, (('#dfeaf4', '#e8f2fa', '#d4e2f0') if out == 'snow' else ('#4f9f42', '#6ab83e', '#5aa83a') if out == 'spring' else ('#2f4a5a', '#34546a', '#2a4454')))
    sun((.9, 0, 2.7), 2.2 if out != 'night' else .6, '#fff4e0', .03); LX, LY = lamp; l = empty((LX, LY, 0)); M = mat('lnt', '#c8502c', .4, .4); cyl(.10, .05, (0, 0, .03), M, parent=l); ball((.075, .075, .10), (0, 0, .15), mat('lng', '#ffd68a', .2, emit=7), l, seg=20); cyl(.09, .04, (0, 0, .26), M, .05, l); _torus(.09, .008, (0, 0, .31), M, l, (pi / 2, 0, 0)); pt((LX, LY - .1, .45), 26, '#ffb866', .12); area((-1.7, -2.6, 2.6), (0, .3, .7), 1.5, warm, '#ffdcae'); area((1.9, -1.8, 2.2), (0, .5, .8), 1.2, warm * .28, '#a8c8ff'); return l
def autumn():
    sky('#4f94d8', '#b4d4ec', '#ffe8c4', .95); sun((1.0, 0, .7), 4.2, '#ffdca8', .012); box((200, 200, .1), (0, 60, -.05), mat('aug', '#b8a04a', .95, bump=.9, bump_scale=3, vary=.35)); R = random.Random(4); forest([(s * R.uniform(3.2, 15), R.uniform(3.5, 34), 0) for s in (1, -1) for _ in range(20)], 6, ('#e07a22', '#d8482a', '#e8b02c')); L = [mat('lf%d' % i, c, .8) for i, c in enumerate(('#e8702a', '#d83a2a', '#f0b82c'))]; [ball((.07, .045, .008), (R.uniform(-3, 3), R.uniform(-2, 7), .012), L[i % 3], rot=(0, 0, R.uniform(0, 6)), seg=10) for i in range(150)]; return [(nosh(ball((.07, .045, .008), (0, 0, -9), L[i % 3], seg=10)), R.uniform(-2, 2), R.uniform(-.8, 3), R.uniform(0, 3.5)) for i in range(16)]
def leaffall(L, t): [(setattr(o, 'location', (x + .25 * math.sin(t * 2 + z * 4), y, (z - .7 * t) % 3.5)), setattr(o, 'rotation_euler', (t * 2 + z, t * 1.5, z))) for o, x, y, z in L]
def pile(par=None, kind='all', n=40, seed=1, r=.8, h=.7):
    """A heap of snacks."""
    g = empty(parent=par); R = random.Random(seed); ber = [mat('b%d' % i, c, .25, coat=.6) for i, c in enumerate(('#c8203a', '#3a3a9a', '#8a2a7a'))]; f = Copies(fishy())
    for i in range(n):
        a = R.uniform(0, 2 * pi); q = R.uniform(0, 1) ** .6; x, y = r * q * math.cos(a), r * .7 * q * math.sin(a); z = h * (1 - q) ** 1.0 + .04
        if i % 4 == 0: o = f.add((x, y, z + .04), a, 1.6, g); o.rotation_euler = (R.uniform(-.5, .5), R.uniform(-.5, .5), a)
        elif i % 4 == 1: ball(.10, (x, y, z), mat('apl', '#e02a2a', .25, coat=.6), g, seg=20); cyl(.008, .05, (x, y, z + .11), mat('stk', '#5a3a1a', .8), parent=g)
        else: [ball(.045, (x + R.uniform(-.06, .06), y + R.uniform(-.06, .06), z + R.uniform(-.02, .05)), ber[i % 3], g, seg=14) for _ in range(5)]
    c = ball((r * .85, r * .60, h * .75), (0, 0, 0), mat('hny', '#e8a83a', .4, coat=.5), g, seg=30); return g
def honey(par=None, loc=(0, 0, 0), s=1.0): g = empty(loc, par); g.scale = (s,) * 3; M = mat('pot', '#c8703a', .4, coat=.4); lathe([(0, 0), (.13, 0), (.18, .10), (.17, .22), (.13, .27), (.15, .30), (.12, .30), (.11, .27), (0, .26)], M, parent=g, seg=40); tube([(.10, -.11, .29), (.11, -.155, .20), (.10, -.165, .12)], .03, mat('hny', '#e8a83a', .4, coat=.5), g, [1, 1.1, .6]); text('HONEY', .07, (0, -.182, .13), mat('hnt', '#fff4d8', .6), (pi / 2, 0, 0), g, .003); return g
def easel(lines, x, y, yaw=0): b = board(lines, (1.15, .85), (x, y, 1.28), '#24463a', yaw, .17, '#ffffff', '#c8894a'); W = mat('esl', '#c8894a', .6); [cyl(.022, 1.3, (x + q * .42, y + .05, .45), W, rot=(.06, -q * .05, 0)) for q in (1, -1)]; return b
# ---------- shots ----------
def s_read():
    """Hook: story time, month five."""
    cave('snow'); b = sleeper(); b['root'].location = (.35, 1.0, -.36); b['root'].rotation_euler.z = -.55; p = finn('happy'); place(p, -.62, -.10, pi - .55, .32 - .86 * .72 + .10); sit(p, .08, -1.5, 1.5); cyl(.20, .30, (-.62, -.06, .15), mat('log', '#9a6a3c', .9, bump=.8, bump_scale=8)); cyl(.19, .012, (-.62, -.06, .304), mat('log2', '#e0b87a', .8)); bk = booko(.95); Z = zzz(); cam = Cam(36)
    def f(t, D): breathe(b, t); bshut(b); [arm(p, i, .95, -.12, .75) for i in (0, 1)]; holdbook(p, bk); p['head'].rotation_euler = (-.15, .06 * math.sin(t * 3), .25 * math.sin(t * 1.6)); blink_p(p, t, (.8, 2.2)); zs(Z, t, (.25, -.1, .95)); cam.put(lerp((-.15, -3.2, 1.25), (-.05, -3.7, 1.45), ease(t / D)), (-.12, .3, .82), None, .006, t)
    return f
def s_months():
    """Books read so far, and a wall of tally marks."""
    cave('snow', (-.9, -.2)); R = random.Random(2); C = ('#c8303a', '#2f6fb8', '#2f9a5a', '#e0a82a', '#7a4ab0', '#e07a2a'); T = 0; S = []
    for i in range(26): w, d, h = R.uniform(.36, .46), R.uniform(.28, .34), R.uniform(.05, .09); g = empty((.55 + R.uniform(-.03, .03), .2, T + h / 2)); g.rotation_euler.z = R.uniform(-.25, .25); box((w, d, h), (0, 0, 0), mat('bkc' + C[i % 6], C[i % 6], .6), parent=g, bevel=.006); box((w - .02, d, h - .02), (.012, -.006, 0), mat('pag', '#fff4d8', .9), parent=g); T += h; S.append(g)
    K = mat('chk', '#ffffff', .8, emit=.5); sl = empty((-.55, .7, 1.25)); box((1.2, .07, 1.5), (0, 0, 0), mat('slt', '#3a4450', .9), parent=sl, bevel=.03); M = []
    for m in range(5):
        for i in range(5): o = tube([(-.45 + i * .07, -.045, .52 - m * .25), (-.445 + i * .07, -.045, .38 - m * .25)] if i < 4 else [(-.48, -.05, .41 - m * .25), (-.20, -.05, .49 - m * .25)], .010, K, sl); M.append(o)
    [text(n, .12, (.10, -.045, .45 - m * .25), K, (pi / 2, 0, 0), sl, .003, 'LEFT') for m, n in enumerate(('NOV', 'DEC', 'JAN', 'FEB', 'MAR'))]; p = finn('happy', .6); cam = Cam(36); place(p, .13, -.25, pi + .25)
    def f(t, D): [setattr(o, 'hide_render', t < .12 + .06 * i) for i, o in enumerate(M)]; arm(p, 0, 1.5 + .1 * math.sin(t * 9), .55, .1); arm(p, 1, .2, .2, .9); p['head'].rotation_euler = (.15, 0, -.2); blink_p(p, t, (.9, 1.9)); cam.put(lerp((.05, -3.2, .8), (.05, -3.5, 1.45), ease(t / D)), lerp((0, .3, .75), (0, .3, 1.20), ease(t / D)), None, .006, t)
    return f
def s_plan():
    """Ready to be a bear."""
    autumn(); p = finn('happy'); place(p, 0, 0, pi); fill((0, 0, 1.0), 60, -2.8, 1.6); G = glints(8); cam = Cam(44)
    def f(t, D): k = ease((t - .25) / .3); s = math.sin(t * 7); [arm(p, i, 1.1 * k + .15 * s * k, .75 * k + .1, 1.9 * k + .1) for i in (0, 1)]; p['root'].location.z = .05 * abs(math.sin(t * 7)) * k; p['head'].rotation_euler = (.06, .10 * s * k, 0); turn = ease((t - 1.35) / .6); p['root'].rotation_euler.z = pi + 2 * pi * turn; blink_p(p, t, (.6, 2.2)); cam.put(lerp((.1, -2.9, 1.0), (.0, -2.3, 1.05), ease(t / D)), (0, 0, .82), None, .006, t)
    return f
def s_winter():
    """Brr. No."""
    sky('#7aaee0', '#d0e4f6', '#ffffff', .9); sun((.9, 0, -.6), 3.2, '#fff6e8', .02); box((200, 200, .1), (0, 60, -.05), mat('snw', '#f2f7ff', .7, bump=.3, bump_scale=3)); R = random.Random(4); forest([(s * R.uniform(3, 14), R.uniform(4, 30), 0) for s in (1, -1) for _ in range(12)], 6, ('#dfeaf4', '#e8f2fa', '#d4e2f0')); p = finn('sad'); place(p, 0, 0, pi, -.22); S = mat('snw2', '#ffffff', .7); ball((.9, .6, .25), (0, 0, .02), S, seg=40); pl = ball((.17, .16, .10), (0, -.02, .385), S, p['head'], seg=24); m = mat('flk', '#ffffff', .6, emit=.6); F = [(nosh(ball(R.uniform(.012, .03), (0, 0, -9), m, seg=8)), R.uniform(-1.2, 1.2), R.uniform(-1, 2), R.uniform(0, 3)) for _ in range(70)]; fill((0, 0, 1.0), 50, -2.6, 1.5); cam = Cam(46)
    def f(t, D): [setattr(o, 'location', (x - .5 * t, y, (z - 1.3 * t) % 3)) for o, x, y, z in F]; p['root'].location.x = .012 * math.sin(t * 70); [arm(p, i, .9, -.35, 1.7) for i in (0, 1)]; p['head'].rotation_euler = (.04 * math.sin(t * 55), .03 * math.sin(t * 64), 0); blink_p(p, t, (.5,)); cam.put(lerp((.05, -2.5, 1.0), (0, -2.1, 1.0), t / D), (0, 0, .78), None, .004, t)
    return f
def s_ask():
    """Excuse me. Are you taking students?"""
    L = autumn(); b = bear(False, .85); b['root'].location = (.52, .5, 0); b['root'].rotation_euler.z = -.35; p = finn('happy'); place(p, -.52, .05, pi - .9); c = board([('BEAR', 1.0), ('LESSONS', 1.0), ('PLEASE', 1.0)], (.46, .42), (0, 0, 0), '#fff8dc', 0, .085, '#3a2a1a', '#e0b050'); fill((0, .2, .9), 110, -3.4, 2); cam = Cam(38)
    def f(t, D):
        leaffall(L, t); k = ease((t - 1.0) / .35); d = k; arm(p, 0, lerp(.3, 1.35, k), .05, .5); arm(p, 1, lerp(.3, 1.35, k), .05, .5); h = (hnd(p, 0) + hnd(p, 1)) / 2; c.location = h + Vector((.0, -.06, .16)); c.scale = (max(.001, k),) * 3; c.rotation_euler = (0, .03 * math.sin(t * 6), .15); p['head'].rotation_euler = (.18, .06 * math.sin(t * 4), .0); blink_p(p, t, (.6, 2.0, 3.1)); u = ease((t - 1.9) / .3); look(b, t, -.7 * u, -.4 * u, (.5, 1.7, 2.9), .6 * u); b['head'].rotation_euler = (.10 - .02 * u + .10 * math.sin(pi * 2 * ease((t - 2.7) / .7)) * (t > 2.7), .14 * math.sin(pi * ease((t - 2.0) / .8)), lerp(.35, -.35, u)); [setattr(a, 'rotation_euler', (.0, 0, 0)) for a in b['arms']]; cam.put(lerp((.2, -4.6, 1.15), (-.1, -3.9, 1.15), ease(t / D)), (-.12, .2, .86), None, .006, t)
    return f
def s_eat():
    """Lesson one."""
    L = autumn(); b = bear(False, .85); b['root'].location = (.62, .75, 0); b['root'].rotation_euler.z = -.15; p = finn('wow'); place(p, -.62, .55, pi - .25, .24 - .86 * .72 + .10); sit(p, .25, -.5, 1.45); g = pile(None, n=46); g.location = (0, -.12, 0); honey(None, (-.62, -.38, 0), 1.0); easel([('LESSON 1', 1.0), ('EAT', 1.25), ('EVERYTHING', .78)], .0, 1.75); fs = fishy(None, 1.7); ap = ball(.09, (0, 0, 0), mat('apl', '#e02a2a', .25, coat=.6), seg=20); fill((0, .2, .9), 120, -3.4, 2); cam = Cam(36)
    def f(t, D): leaffall(L, t); q = (t * 2.2) % 1; e = ease(q / .5) if q < .5 else 1 - ease((q - .5) / .4); [setattr(a, 'rotation_euler', (-1.0 - 1.0 * (e if i == 0 else 1 - e), 0, 0)) for i, a in enumerate(b['arms'])]; look(b, t, 0, -.5, (.7, 1.6)); b['head'].rotation_euler = (.12 + .10 * e, .05 * math.sin(t * 14), 0); b['tongue'].hide_render = e < .5; bpy.context.view_layer.update(); fs.location = b['arms'][0].matrix_world @ Vector((.02, -.18, -.50)); fs.rotation_euler = (0, .5, .3); [arm(p, i, .7 + .9 * (e if i else 1 - e), -.1, .6 + 1.2 * (e if i else 1 - e)) for i in (0, 1)]; ap.location = hnd(p, 1, .32); p['head'].rotation_euler = (.0, .06 * math.sin(t * 14), 0); blink_p(p, t, (.5, 1.5)); cam.put(lerp((.15, -4.2, 1.5), (.0, -3.7, 1.4), ease(t / D)), (0, .3, .92), None, .006, t)
    return f
def s_great():
    """Top of the class."""
    L = autumn(); p = finn('happy'); place(p, 0, .1, pi, .20 - .86 * .72 + .12); sit(p, .40, -.2, 1.45); BB = blob([((0, .10, .20), (.25, .22, .23))], .016, 3, 'bb2'); BB.data.materials.append(mat('onl', '#f0d4a0', .95, sheen=.8, bump=.4, bump_scale=80)); BB.parent = p['body']; J = mat('jam', '#c8203a', .3, coat=.4); [ball((r, .010, r * .8), (x, y, z), J, p['head'], seg=12) for x, y, z, r in ((.055, .158, .065, .016), (-.06, .158, .075, .013), (.0, .165, .040, .012))]; B = mat('bne', '#f6f2e4', .6)
    for x, y, r in ((-.72, -.15, .4), (.68, -.25, -.5), (.55, .35, .2), (-.58, -.45, 1.2)): g = empty((x, y, .03)); g.rotation_euler.z = r; tube([(-.16, 0, 0), (.14, 0, 0)], .010, B, g); [tube([(-.08 + .05 * i, -.045, 0), (-.06 + .05 * i, .045, 0)], .007, B, g) for i in range(4)]; ball((.05, .035, .02), (-.18, 0, 0), B, g, seg=14); [tube([(.13, 0, 0), (.20, q * .05, 0)], .008, B, g) for q in (1, -1)]
    honey(None, (.50, -.10, 0), .9); st = empty((0, 0, 1.62)); from tooth import star5; G_ = [star5(st, (x, 0, .04 * (x == 0)), .11, mat('wst', '#ffd23a', .3, emit=1.2)) for x in (-.27, 0, .27)]; fill((0, 0, .7), 70, -2.8, 1.6); cam = Cam(42)
    def f(t, D): leaffall(L, t); BB.scale = (1 + .04 * math.sin(t * 5), 1 + .05 * math.sin(t * 5), 1); pat = math.sin(t * 9); arm(p, 0, .75 + .08 * pat, .10, 1.05); arm(p, 1, .75 - .08 * pat, .10, 1.05); p['body'].rotation_euler.x = -.14; p['head'].rotation_euler = (.14, .08 * math.sin(t * 3), 0); blink_p(p, t, (.5, 1.2, 1.9)); [setattr(o, 'scale', (max(.001, ease((t - .35 - .22 * i) / .14) * (1 + .5 * math.exp(-max(0, t - .45 - .22 * i) * 9))),) * 3) for i, o in enumerate(G_)]; cam.put(lerp((.1, -3.0, 1.15), (.0, -2.6, 1.10), ease(t / D)), (0, 0, .88), None, .006, t)
    return f
def nosign(par, loc, r=.15): g = empty(loc, par); M = mat('nos', '#ff3a3a', .5, emit=.5); _torus(r, r * .11, (0, 0, 0), M, g, (pi / 2, 0, 0)); tube([(-r * .7, 0, r * .7), (r * .7, 0, -r * .7)], r * .10, M, g); return g
def s_rules():
    """Lesson two. Three icons, three crosses."""
    cave('night', (1.05, -.3), 170); b = bear(False, .85); b['root'].location = (.72, .85, 0); b['root'].rotation_euler.z = -.35; cap(b); E = board([('LESSON 2', 1.0), (' ', .5), (' ', .5), (' ', .5)], (1.15, 1.35), (-.48, .85, 1.18), '#24463a', .12, .16, '#ffffff', '#c8894a'); K = []
    for i, z in enumerate((.22, -.10, -.42)):
        g = empty((-.28, -.07, z), E); K.append((g, nosign(g, (0, -.05, 0), .125)))
        if i == 0: fishy(g, .75)
        elif i == 1: ball((.055, .03, .06), (0, 0, -.02), mat('drp', '#5ab8ff', .15, coat=1, emit=.3), g, seg=20); cyl(.050, .09, (0, 0, .055), mat('drp', '#5ab8ff', .15, coat=1, emit=.3), .002, g)
        else: W = mat('wc', '#ffffff', .2, coat=1); ball((.06, .05, .045), (0, 0, -.01), W, g, seg=20); cyl(.035, .06, (0, 0, -.06), W, parent=g); box((.11, .03, .09), (0, .03, .06), W, parent=g, bevel=.01)
        text(('FOOD', 'WATER', 'BATHROOM')[i], .10 if i < 2 else .088, (.18, .0, 0), mat('btx', '#ffffff', .5, emit=.5), (pi / 2, 0, 0), g, .003, 'LEFT')
    ptx = cyl(.014, .8, (0, 0, 0), mat('pole', '#e0b060', .6)); T = (.86, 1.38, 2.16); cam = Cam(36)
    def f(t, D):
        n = max([0] + [i for i, q in enumerate(T) if t > q - .2]); look(b, t, -.5, .1, (.6, 1.9, 3.2)); k = ease((t - .35) / .3); b['arms'][1].rotation_euler = (-1.35 * k - .05 * n, 0, -.45 * k); bpy.context.view_layer.update(); a = b['arms'][1].matrix_world @ Vector((-.02, -.12, -.50)); tg = E.matrix_world @ Vector((.42, -.15, (.22, -.10, -.42)[n])); q = (tg - a); ptx.location = a + q.normalized() * .3; ptx.rotation_euler = q.to_track_quat('Z', 'Y').to_euler(); b['head'].rotation_euler = (.05, 0, -.3 + .06 * math.sin(t * 9)); b['tongue'].hide_render = math.sin(t * 16) < 0
        for (g, s), t0 in zip(K, T): u = ease((t - t0 + .25) / .12); g.scale = (max(.001, u),) * 3; v = ease((t - t0 - .1) / .1); s.scale = (max(.001, v * (1 + .8 * math.exp(-max(0, t - t0 - .1) * 12))),) * 3
        cam.put(lerp((.15, -3.7, 1.3), (-.15, -3.2, 1.28), ease(t / D)), (.02, .5, 1.05), None, .005, t)
    return f
def s_hand():
    """Sorry. Question."""
    cave('night', (.8, .2), 150); p = finn('wow'); place(p, 0, 0, pi, .16 - .86 * .72 + .12); sit(p, .45, -.9, 1.35); honey(None, (-.62, .15, 0), .8); cam = Cam(42)
    def f(t, D): k = ease((t - .1) / .2); arm(p, 0, 2.9 * k + .2, -.05 + .10 * math.sin(t * 14) * k, .1); arm(p, 1, .55, .05, .9); p['body'].rotation_euler.y = .05 * k; p['head'].rotation_euler = (.14, .05 * math.sin(t * 7), 0); blink_p(p, t, (.55, .8)); cam.put(lerp((.05, -2.7, 1.1), (.0, -2.35, 1.1), ease(t / D)), (0, 0, .80), None, .005, t)
    return f
def s_asleep():
    """Gone."""
    cave('night', (.95, -.35), 150); b = sleeper(); b['root'].location = (.0, .75, -.36); b['root'].rotation_euler.z = -.35; Z = zzz(4); cam = Cam(38)
    def f(t, D): k = breathe(b, t, .5); bshut(b); b['head'].rotation_euler.x = .16 - .03 * k; zs(Z, t + .9, (-.20, -.45, .75)); cam.put(lerp((.0, -3.0, .95), (-.1, -2.5, .85), ease(t / D)), (0, .1, .52), None, .005, t)
    return f
def s_heart():
    """Thump. ... Thump."""
    cave('night', (1.0, -.35), 75, (.5, .9)); b = sleeper(); b['root'].location = (.35, .75, -.36); b['root'].rotation_euler.z = -1.15; M = mat('hrt', '#ff3a4a', .3, coat=.5, emit=1.6); H = empty((.15, .05, 1.55)); o = blob([((.14, 0, .12), (.17, .10, .16)), ((-.14, 0, .12), (.17, .10, .16)), ((0, 0, -.02), (.22, .11, .16)), ((0, 0, -.14), (.13, .09, .12)), ((0, 0, -.24), (.05, .06, .07))], .018, 3, 'heart'); o.data.materials.append(M); o.parent = H; Ls = pt((.15, -.4, 1.5), 20, '#ff6a6a', .2); ln = []; G = mat('ecg', '#ff6a78', .4, emit=2.5); xs = [-1.05 + 2.3 * i / 44 for i in range(45)]; dots = [ball(.017, (x, .0, .95), G, seg=8) for x in xs]; cam = Cam(36); beats = (.20, 1.75)
    def f(t, D):
        breathe(b, t, .2); bshut(b); k = max(math.exp(-(t - q) * 5) * (t > q) + .6 * math.exp(-(t - q - .2) * 7) * (t > q + .2) for q in beats); k = min(1.2, k); H.scale = (1 + .28 * k,) * 3; M.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = .9 + 2.2 * k; Ls.data.energy = 8 + 50 * k
        for x, d in zip(xs, dots):
            u = (x + 1.05) / 2.3 * 2.3; z = sum(.22 * math.exp(-((u - q - .06) / .035) ** 2) - .12 * math.exp(-((u - q - .14) / .035) ** 2) for q in beats); d.location = (x, -.05, .95 + z); d.hide_render = u > t
        cam.put(lerp((.1, -3.5, 1.3), (.1, -3.2, 1.25), ease(t / D)), (.1, .2, .98), None, .004, t)
    return f
def s_weight():
    """The scales, all winter long."""
    cave('night', (1.15, -.3), 150); S = mat('scl', '#e8433b', .3, coat=.6); box((1.05, .95, .16), (0, .6, .08), S, bevel=.05); cyl(.05, 1.3, (-.72, .95, .65), mat('scm', '#c8d0d8', .25, .8)); d = empty((-.72, .80, 1.45)); cyl(.34, .10, (0, 0, 0), S, parent=d, rot=(pi / 2, 0, 0)); cyl(.29, .11, (0, -.005, 0), mat('ckf', '#fffdf4', .5), parent=d, rot=(pi / 2, 0, 0)); K = mat('ckk', '#1c2230', .5); [box((.014, .01, .05), (.24 * math.sin(a), -.065, .24 * math.cos(a)), K, (0, a, 0), d) for a in [i * pi / 6 for i in range(12)]]; h = empty((0, -.075, 0), d); box((.022, .01, .22), (0, 0, .09), mat('red', '#e02020', .4), parent=h); b = bear(False, .85); b['root'].location = (.0, .62, .16); cap(b); body = [o for o in b['root'].children if o.type == 'MESH']; cam = Cam(36)
    def f(t, D): k = ease((t - .2) / 1.25); bshut(b); b['root'].scale = (1.16 - .34 * k, 1.12 - .26 * k, 1.0 - .02 * k); b['head'].scale = (1 / (1.10 - .22 * k), 1 / (1.10 - .20 * k), 1); b['head'].rotation_euler = (.30, .18, 0); [setattr(a, 'rotation_euler', (-.1, 0, 0)) for a in b['arms']]; h.rotation_euler.y = lerp(4.4, 4.4 * .66, k); cam.put(lerp((.05, -3.6, 1.35), (-.1, -3.2, 1.3), ease(t / D)), (-.12, .5, .90), None, .005, t)
    return f
def s_muscle():
    """Dreaming of the gym, and it works."""
    cave('snow', (1.1, -.2), 170); b = bear(False, .85); b['root'].location = (.0, .5, 0); hb = empty(parent=b['head']); _torus(.245, .03, (0, .02, .19), mat('swb', '#ff3a5a', .9), hb, (.12, 0, 0)).scale = (1.05, 1.0, 1); bar = empty(); cyl(.022, 1.75, (0, 0, 0), mat('brb', '#c8d0d8', .2, .9), parent=bar, rot=(0, pi / 2, 0)); [cyl(r, .09, (q * x, 0, 0), mat('brw', '#2a3040', .4), parent=bar, rot=(0, pi / 2, 0)) for q in (1, -1) for r, x in ((.24, .72), (.18, .81))]; G = glints(16); cam = Cam(36)
    def f(t, D): k = .5 - .5 * math.cos(2 * pi * .95 * t); u = ease(t / .4); look(b, t, 0, .2, (.9, 1.9), .7); [setattr(a, 'rotation_euler', (-1.5 - .95 * k, s * (.10 + .10 * k), s * .1)) for a, s in zip(b['arms'], (-1, 1))]; bpy.context.view_layer.update(); h = [a.matrix_world @ Vector((.03, -.12, -.52)) for a in b['arms']]; bar.location = (h[0] + h[1]) / 2; bar.rotation_euler = (0, .04 * math.sin(t * 5), 0); b['head'].rotation_euler = (-.05 - .12 * k, 0, .08 * math.sin(t * 3)); cam.put(lerp((.15, -3.9, 1.15), (.0, -3.5, 1.2), ease(t / D)), (0, .3, .98), None, .005, t)
    return f
def s_eleven():
    """Eyes shut. Eyes shut. Eyes shut. No."""
    cave('night', (1.05, -.5), 150); b = sleeper(); b['root'].location = (.35, 1.35, -.36); b['root'].rotation_euler.z = -.9; g = empty((-.15, .0, .19)); p = finn('wow'); q = ball((.30, .20, .09), (-.72, .0, .09), mat('pil', '#ffffff', .9, sheen=.4)); Z = zzz(3); st = empty((.62, .15, .0)); cyl(.17, .07, (0, 0, .19), mat('ckr', '#e8433b', .3, coat=.6), parent=st, rot=(pi / 2, 0, 0)); cyl(.145, .08, (0, -.004, .19), mat('ckf', '#fffdf4', .5), parent=st, rot=(pi / 2, 0, 0)); tx = text('11:00', .095, (0, -.05, .19), mat('ckk', '#1c2230', .5), (pi / 2, 0, 0), st, .002); cam = Cam(38); place(p, 0, 0)
    def f(t, D):
        breathe(b, t); bshut(b); up = ease((t - 1.15) / .22); zs(Z, t, (.15, .6, .9)); rx = pi / 2 * (1 - up)
        if up < .5: p['root'].rotation_mode = 'XYZ'; p['root'].rotation_euler = (pi / 2, 0, -pi / 2); p['root'].location = (.45, .0, .13); stand(p); p['root'].location.x += .02 * math.sin(t * 20) * (t > .5)
        else: place(p, -.25, .0, pi + .1, .16 - .86 * .72 + .12 + .25 * math.sin(pi * ease((t - 1.25) / .3))); sit(p, .35, -.6, 1.4)
        kk = 1 if up < .5 else 0
        if kk: shut(p); w = .6 * (t > .55 and t < .8); [setattr(o, 'scale', (1.05, 1.5, 1 - w)) for o in p['lids']]; [arm(p, i, .1, .05, .1) for i in (0, 1)]; p['head'].rotation_euler = (0, 0, -.5)
        else: blink_p(p, t, (1.9, 2.1)); [arm(p, i, .5 + .3 * math.sin(t * 20 + i) * math.exp(-max(0, t - 1.3) * 3), .7 - .4 * ease((t - 1.8) / .3), .9) for i in (0, 1)]; p['head'].rotation_euler = (.05, .05, .35 * math.sin((t - 1.5) * 3.2))
        st.rotation_euler.y = .18 * math.sin(t * 60) * (t > 1.05) * math.exp(-max(0, t - 1.05) * 1.5); cam.put(lerp((-.15, -3.3, 1.15), (-.10, -2.9, 1.05), ease(t / D)), lerp((-.14, .1, .45), (-.10, .1, .66), up), None, .005, t)
    return f
def s_day():
    """Same path, every day."""
    sky('#7aaee0', '#d0e4f6', '#ffffff', .9); sun((.9, 0, -.6), 3.4, '#fff6e8', .02); box((200, 200, .1), (0, 60, -.05), mat('snw', '#f2f7ff', .7, bump=.3, bump_scale=3)); R = random.Random(4); forest([(s * R.uniform(3, 14), R.uniform(5, 30), 0) for s in (1, -1) for _ in range(12)], 6, ('#dfeaf4', '#e8f2fa', '#d4e2f0')); p = finn('happy'); bks = empty(parent=p['body']); [box((.34, .25, .07), (0, .24, .10 + .075 * i), mat('bkc' + c, c, .6), (0, 0, .1 * (i % 2)), bks, .006) for i, c in enumerate(('#c8303a', '#2f6fb8', '#2f9a5a', '#e0a82a'))]; S = mat('scf', '#ff4a3a', .8, sheen=.5); _torus(.11, .045, (0, .0, .52), S, p['body']); K = mat('ftp', '#c8d8ec', .8); FP = [ball((.05, .09, .006), ((i % 2 - .5) * .16, 2.3 - .30 * i, .002), K, seg=12) for i in range(12)]; rk = ball((2.0, 1.3, 1.7), (1.9, 4.2, .2), mat('cvm', '#8d8596', .95, bump=.9, bump_scale=2.5, vary=.35)); ball((1.0, .3, 1.05), (1.6, 3.05, .2), mat('blk', '#1c1a24', 1)); m = mat('flk', '#ffffff', .6, emit=.6); F = [(nosh(ball(R.uniform(.012, .03), (0, 0, -9), m, seg=8)), R.uniform(-2, 2), R.uniform(-1, 3), R.uniform(0, 3)) for _ in range(60)]; fill((0, 0, 1.0), 60, -3.2, 1.8); cam = Cam(38)
    def f(t, D): [setattr(o, 'location', (x - .2 * t, y, (z - .8 * t) % 3)) for o, x, y, z in F]; y = 1.5 - .95 * t; d = walk(p, t, 2.2, .6, False); place(p, 0, y, pi, d * .7); [arm(p, i, .85, -.12, .75) for i in (0, 1)]; p['head'].rotation_euler = (.05, .07 * math.sin(t * 7), 0); blink_p(p, t, (.7, 1.6)); [setattr(o, 'hide_render', o.location.y < y + .1) for o in FP]; cam.put(lerp((.5, -3.2, 1.2), (.2, -3.4, 1.1), ease(t / D)), (.1, .5, .82), None, .010, t)
    return f
def telling(face='happy', light=160): cave('snow', (1.05, -.5), light); b = sleeper(); b['root'].location = (.50, 1.05, -.36); b['root'].rotation_euler.z = -.55; p = finn(face); place(p, -.42, .0, pi - .25, .16 - .86 * .72 + .12); sit(p, .45, -.9, 1.35); return b, p
def s_tells():
    """News from the surface."""
    b, p = telling('wow'); Z = zzz(); cam = Cam(38)
    def f(t, D): breathe(b, t); bshut(b); zs(Z, t, (.35, 0, .85)); s = math.sin(t * 7); [arm(p, i, 1.5 + .5 * s * (1 if i else -1), .5 + .3 * math.sin(t * 5 + i), .5) for i in (0, 1)]; p['body'].rotation_euler.y = .06 * s; p['head'].rotation_euler = (.08, .08 * math.sin(t * 6), .3 * math.sin(t * 2.4)); blink_p(p, t, (.6, 1.5)); cam.put(lerp((-.05, -3.5, 1.15), (-.10, -3.1, 1.05), ease(t / D)), (-.10, .2, .72), None, .006, t)
    return f
def s_snow():
    """Exhibit A."""
    b, p = telling('happy'); W = mat('snw2', '#ffffff', .7); g = empty(); ball(.12, (0, 0, .10), W, g, seg=24); ball(.085, (0, 0, .27), W, g, seg=24); K = mat('bek', '#0a0a0e', .05, coat=1); [ball(.012, (q * .03, -.078, .29), K, g, seg=10) for q in (1, -1)]; cyl(.014, .07, (0, -.115, .265), mat('crt', '#ff8a2a', .6), .002, g, (pi / 2, 0, 0)); cyl(.07, .07, (0, 0, .375), K, parent=g); cyl(.10, .01, (0, 0, .345), K, parent=g); cam = Cam(42)
    def f(t, D): breathe(b, t); bshut(b); k = ease(t / .15); [arm(p, i, 1.35 * k, -.02, .55) for i in (0, 1)]; h = (hnd(p, 0) + hnd(p, 1)) / 2; g.location = h + Vector((.03, -.08, .0)); g.rotation_euler.y = .08 * math.sin(t * 12); p['head'].rotation_euler = (.12, .08, .0); cam.put(lerp((-.1, -2.6, 1.1), (-.15, -2.3, 1.05), t / D), (-.20, 0, .78), None, .005, t)
    return f
def s_math():
    """Exhibit B. Less proud."""
    b, p = telling('sad'); c = board([('MATH TEST', .8), ('3 x 4 = 7', .8), ('D-', 1.7)], (.52, .58), (0, 0, 0), '#fffdf4', 0, .09, '#d82020', '#e8e4d8'); c.scale = (.66,) * 3; cam = Cam(44)
    def f(t, D): breathe(b, t); bshut(b); [arm(p, i, 1.05, .05, .75) for i in (0, 1)]; h = (hnd(p, 0) + hnd(p, 1)) / 2; c.location = h + Vector((.0, -.07, -.13)); c.rotation_euler = (0, .03 * math.sin(t * 6), -.1); p['head'].rotation_euler = (.0, .0, .22 * math.sin(pi * 2 * ease((t - .3) / .8))); blink_p(p, t, (.4, .95)); cam.put(lerp((-.1, -2.5, 1.05), (-.15, -2.15, 1.0), t / D), (-.20, 0, .74), None, .005, t)
    return f
def wakeset(): cave('spring', (1.25, .9), 150, (.25, .9)); b = sleeper(1.0); b['root'].location = (.15, .95, -.36); b['root'].rotation_euler.z = -.15; return b
def s_spring():
    """One eye."""
    b = wakeset(); from bees import butterfly, flap; B = butterfly(.13, '#ffb02a'); Z = zzz(2); cam = Cam(42)
    def f(t, D):
        k = breathe(b, t); bshut(b); u = ease((t - 1.45) / .35); e, p = b['eyes'][0]; e.scale = (1, 1, max(.06, .85 * u)); p.location = (.012 * math.sin((t - 1.9) * 5) * (t > 1.9), 0, 0); b['brows'][0].location.z = .035 * u; b['head'].rotation_euler.x = .16 - .05 * u; c = b['head'].matrix_world @ Vector((.0, -.47, .03)); flap(B, t, lerp((-1.2, -.6, 1.5), tuple(c + Vector((0, -.02, .03))), ease(t / 1.15)), .3, 14 if t < 1.1 else 4); zs(Z, t, (-.2, -.4, .8)) if t < 1.3 else [setattr(o, 'location', (0, 0, -9)) for o in Z]; cam.put(lerp((.1, -3.1, .95), (.06, -1.75, .62), ease((t - .2) / 1.5)), lerp((.1, .2, .65), (.08, 0, .44), ease((t - .2) / 1.5)), None, .004, t)
    return f
def s_again():
    """From the top, please."""
    b = wakeset(); b['root'].location.x = .40; b['root'].rotation_euler.z = -.45; p = finn('wow'); place(p, -.60, -.05, pi - .55); bks = [box((.34, .25, .07), (0, 0, -9), mat('bkc' + c, c, .6), bevel=.006) for c in ('#c8303a', '#2f6fb8', '#2f9a5a')]; cam = Cam(38)
    def f(t, D):
        breathe(b, t); look(b, t, -.7, .3, (1.0,), .3); talk = (t < .85 or 1.0 < t < 1.75); b['tongue'].hide_render = not (talk and math.sin(t * 22) > 0); b['head'].rotation_euler = (.02 + .03 * math.sin(t * 20) * talk, .05, -.25); k = ease((t - .5) / .3); [arm(p, i, lerp(.95, .1, k), .05, lerp(.7, .1, k)) for i in (0, 1)]; p['body'].rotation_euler.x = -.22 * k; p['head'].rotation_euler = (-.25 * k * (t > 1.2) + .05, 0, .2); blink_p(p, t, (.3, 1.3, 1.9))
        for i, o in enumerate(bks): q = max(0, t - .55); z = .58 + .075 * i; zf = .035 + .07 * i; o.location = (-.50 + .1 * i * ease(q / .3), -.33 - .05 * i * ease(q / .3), max(zf, z - 4.9 * q * q)); o.rotation_euler = (0, 0, .2 + .3 * i * ease(q / .3))
        cam.put(lerp((-.2, -3.7, 1.15), (-.15, -3.3, 1.05), ease(t / D)), (-.16, .2, .72), None, .005, t)
    return f
def s_cta():
    """Her turn to read."""
    cave('night', (1.15, -.55), 170, (-.5, .9)); b = bear(False, .9); b['root'].location = (.30, .55, 0); b['root'].rotation_euler.z = .0; bk = booko(1.5, '#2f6fb8'); g = empty(); p = finn('happy', .66); place(p, -.50, .12, pi - .15, .16 - .86 * .66 + .12); sit(p, .25, -.3, 1.45); shut(p); p['body'].rotation_euler = (-.05, -.35, 0); p['head'].rotation_euler = (-.1, -.30, .1); [arm(p, i, .3, .05, .5) for i in (0, 1)]; NC = empty((.0, .0, .33), p['head']); o = tube([(0, 0, .0), (.02, -.02, .10), (-.08, -.02, .19), (-.17, 0, .17)], .11, mat('ncp', '#3f6fd8', .9, sheen=.5), NC, [1, .78, .42, .12]); ball(.035, (-.18, 0, .16), mat('ncw', '#ffffff', .9, sheen=.5), NC, seg=16); bt = empty((.0, -.55, .22)); box((1.16, .09, .32), (0, 0, 0), mat('phr', '#e8202c', .35, coat=.5, emit=.3), parent=bt, bevel=.12); text('SUBSCRIBE', .165, (0, -.05, -.003), mat('wht', '#ffffff', .4, emit=.8), (pi / 2, 0, 0), bt, .005); Z = zzz(3); cam = Cam(38)
    def f(t, D):
        zs(Z, t, (-.62, -.1, 1.15), (-.12, 0, .4)); w = ease((t - 2.2) / .25) * (1 - ease((t - 3.5) / .25)); look(b, t, .3 * math.sin(t * 2.2) * (1 - w), -.7 * (1 - w), (.7, 2.15, 3.6), .2); b['head'].rotation_euler = (.16 - .14 * w, .04 * math.sin(t * 3), .18 * (1 - w)); [setattr(a, 'rotation_euler', (-1.15 + .03 * math.sin(t * 3), 0, s * .28)) for a, s in zip(b['arms'], (-1, 1))]
        bpy.context.view_layer.update(); h = [a.matrix_world @ Vector((.03, -.12, -.54)) for a in b['arms']]; bk.location = (h[0] + h[1]) / 2 + Vector((0, -.05, .10)); bk.rotation_euler = (.45, 0, 0); p['body'].scale = (1, 1 + .04 * math.sin(t * 2), 1); k = math.exp(-max(0, t - .5) * 4) * math.sin(max(0, t - .5) * 18); bt.scale = (1 + .07 * k,) * 3; cam.put(lerp((.15, -4.1, 1.35), (.0, -3.6, 1.25), ease(t / D)), (0, .1, .88), None, .005, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
