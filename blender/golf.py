"""Episode: He Snuck a Golf Club to the Moon (Alan Shepard, Apollo 14, true story).  Usage: python golf.py SHOT OUT_DIR [first] [last] [step] [--draft]
The astronaut's visor is always closed. People face +Y at yaw 0. The golfer's ball leaves towards his own -X."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
FPS = 24
SHOTS = {'hook': 2.8, 'tv': 1.4, 'sock': 2.0, 'date': 2.35, 'done': 1.95, 'lm': 1.8, 'camera': 1.6, 'head': 2.4, 'snap': 1.35, 'scoop': 2.5, 'stiff': 2.05, 'onearm': 1.65, 'try1': 2.3, 'try2': 1.55, 'miles': 2.35, 'photos': 2.45, 'y24': 1.05, 'y40': .9, 'notm': .95, 'trophy': 2.3, 'crowd': 1.7, 'balls': 2.0, 'fore': 2.35, 'cta': 3.05}
FAST = {'hook', 'try2', 'snap', 'sock', 'onearm', 'try1'}
def put(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw; return p

# ---------- the astronaut ----------
def astro(stripe='#e0302a', s=1.0):
    """Puffy white suit with the commander's red stripes and a closed gold visor. Works with arm(), walk()."""
    p = person(shirt='#eeeee8', pants='#eeeee8', shoes='#8a8e98', style='short', scale=s)
    for o in p['root'].children_recursive:
        if o.type != 'EMPTY': o.hide_render = True
    w = mat('asu', '#f0f0ea', .85, sheen=.3, bump=.5, bump_scale=26); g = mat('agr', '#8d93a0', .7, bump=.3, bump_scale=40); r = mat('ared', stripe, .6); al = mat('aal', '#c4cad4', .3, .9); d = mat('adk', '#3a404c', .6); b = p['body']
    for i, q in ((0, 1), (1, -1)):
        a, e, l, k = p['arms'][i], p['elbows'][i], p['legs'][i], p['knees'][i]; a.location.x = q * .235
        tube([(0, 0, .02), (q * .025, 0, -.13), (q * .03, 0, -.27)], .088, w, a, [1.08, 1, .92]); cyl(.090, .045, (q * .018, 0, -.10), r, parent=a); tube([(0, 0, .02), (0, 0, -.10), (0, 0, -.20)], .078, w, e, [1.03, 1, .9]); _torus(.072, .012, (0, 0, -.205), al, e); ball((.060, .068, .072), (0, .008, -.265), g, e, seg=24); ball((.022, .03, .042), (-q * .05, .035, -.245), g, e, seg=16); [_torus(.082, .010, (0, 0, -.02 + .035 * j), w, e) for j in (-1, 0, 1)]
        l.location.x = q * .115; tube([(0, 0, .04), (0, .005, -.2), (0, 0, -.41)], .118, w, l, [1.1, 1, .9]); cyl(.121, .05, (0, .004, -.16), r, parent=l); tube([(0, 0, .02), (0, 0, -.18), (0, 0, -.34)], .102, w, k, [1, 1, .95]); [_torus(.100, .012, (0, 0, -.03 + .045 * j), w, k) for j in (-1, 0, 1)]; ball((.100, .165, .085), (0, .04, -.375), g, k, seg=32); ball((.104, .172, .030), (0, .04, -.428), d, k, seg=32)
    ball((.235, .185, .34), (0, 0, .26), w, b); ball((.225, .180, .13), (0, 0, .0), w, b); box((.44, .20, .66), (0, -.26, .33), w, parent=b, bevel=.05); box((.30, .05, .12), (0, -.36, .48), g, parent=b, bevel=.02); box((.24, .09, .15), (0, .185, .30), mat('arcu', '#d8dce4', .5), parent=b, bevel=.02); [ball(.016, (x, .235, .33), m, b, seg=12) for x, m in ((-.06, r), (0, mat('ablu', '#2a6fe0', .5)), (.06, al))]; [tube([(q * .10, .16, .22), (q * .22, .14, .12), (q * .24, -.05, .14), (q * .18, -.18, .2)], .016, mat('ahose', '#4a78c8' if q > 0 else '#c8484a', .5), b) for q in (1, -1)]; lathe([(.15, 0), (.17, .01), (.17, .05), (.15, .06)], al, (0, 0, .52), b, 40)
    h = p['head']; ball((.196, .200, .205), (0, 0, .175), w, h); ball((.172, .150, .135), (0, .075, .175), mat('avis', '#ffb028', .06, .95, coat=1), h); ball((.184, .140, .150), (0, .055, .175), al, h); box((.05, .30, .02), (0, -.02, .372), r, parent=h, bevel=.008).rotation_euler.x = 0; [cyl(.035, .03, (q * .195, 0, .17), al, parent=h, rot=(0, pi / 2, 0)) for q in (1, -1)]; stand(p); return p
def shaft(parent=None, L=.95):
    """Sampling tool: origin at the grip, pointing down -Z. Returns root and the socket at the end."""
    g = empty(parent=parent); al = mat('aal', '#c4cad4', .3, .9); [cyl(.014, L / 4 - .006, (0, 0, -L * (i + .5) / 4), al, parent=g) for i in range(4)]; [cyl(.019, .03, (0, 0, -L * i / 4), mat('adk', '#3a404c', .6), parent=g) for i in range(5)]; cyl(.022, .20, (0, 0, -.03), mat('agrip', '#e0702a', .7), parent=g); return g, empty((0, 0, -L), g)
def iron(parent=None, s=1.0):
    """Six-iron head hanging from its neck; the face looks at -X."""
    g = empty(parent=parent); g.scale = (s,) * 3; m = mat('iron', '#e8edf4', .28, .35, coat=.6, emit=.08); cyl(.016, .09, (0, 0, -.04), m, parent=g); o = blob([((0, .010, -.085), (.014, .020, .018)), ((0, .045, -.090), (.013, .035, .022)), ((0, .085, -.082), (.013, .035, .032)), ((0, .115, -.074), (.012, .022, .038))], .005, 3, 'iron'); o.data.materials.append(m); o.parent = g; o.rotation_euler.y = .35; [box((.002, .09, .0022), (-.018 + .0045 * i, .075, -.095 + .012 * i), mat('igr', '#5a6474', .5, .6), (0, .35, 0), g) for i in range(4)]; return g
def scoopend(parent=None): g = empty(parent=parent); m = mat('aal', '#c4cad4', .3, .9); box((.11, .005, .15), (0, -.03, -.07), m, (.15, 0, 0), g); [box((.005, .07, .13), (q * .055, .0, -.07), m, parent=g) for q in (1, -1)]; box((.11, .07, .005), (0, 0, -.01), m, parent=g); return g
def gball(r=.045, parent=None):
    g = empty(parent=parent); ball(r, (0, 0, 0), mat('gbl', '#ffffff', .3, coat=.6, emit=.12), g, seg=40); dm = mat('gdm', '#dde1ea', .6); n = 60
    for i in range(n): z = 1 - 2 * (i + .5) / n; a = i * 2.39996; q = math.sqrt(1 - z * z); v = Vector((q * math.cos(a), q * math.sin(a), z)); o = ball((r * .11, r * .11, r * .02), v * r, dm, g, seg=8); o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler()
    return g
def grip(p, i=0, L=.95, club=True):
    """Club in line with the forearm of hand i."""
    g, e = shaft(p['elbows'][i], L - .02); g.location = (0, .03, -.22); k = iron(e) if club else None; return g, e
def swing(p, out, up=.46): arm(p, 0, up + .75 * max(0, -out / 1.5) ** 1.5, out, 0); p['body'].rotation_euler = (-.05, .05 * out, -.22 * out); arm(p, 1, .55, .35, .6)
def sw(t, hit, back=1.55, thru=-1.5):
    """Lateral club angle: slow back, quick through at time hit."""
    if t < hit - .22: return back * ease((t - hit + 1.1) / .7)
    return lerp(back, thru, ease((t - hit + .22) / .5))

# ---------- the Moon ----------
CR = [(-1.9, 2.6, .75, .16), (2.4, 4.4, 1.2, .25), (-3.5, 7.5, 1.9, .4), (1.2, 9.5, 1.5, .3), (5.5, 8.5, 2.4, .5), (-7, 14, 3.2, .7), (3, 18, 3.5, .7), (1.35, -1.2, .35, .07), (-1.25, -.9, .28, .06)]
def moonset(lander=True, earth=True, flag=True, craters=(), fill=1.0, clear=1.3):
    """Bright grey plain, black sky, blue Earth. Flat around the origin. Returns the height function."""
    C_ = CR + list(craters)
    def H(x, y):
        k = _ss(clear * .5, clear * 2.2, math.hypot(x, y)); z = k * (.10 * noise.noise(Vector((x * .5, y * .5, 1))) + .03 * noise.noise(Vector((x * 2.1, y * 2.1, 4)))) + .008 * noise.noise(Vector((x * 7, y * 7, 2))) + _ss(14, 46, y) * (4.2 * abs(noise.noise(Vector((x * .045 + 3, y * .03, 9)))) + .8)
        for cx, cy, r, d in C_: q = math.hypot(x - cx, y - cy) / r; z += -d * max(0, 1 - q * q) + .32 * d * math.exp(-((q - 1.03) / .16) ** 2) if q < 1.8 else 0
        return z
    m = mat('moong', '#a9abb4', .98, bump=.55, bump_scale=9, vary=.10); surface(H, np.linspace(-4, 4, 200), np.linspace(-5, 7, 260), m, 'near'); surface(lambda x, y: H(x, y) - (.06 if abs(x) < 3.9 and -4.9 < y < 6.9 else 0), np.linspace(-34, 34, 150), np.linspace(-6, 62, 170), m, 'far')
    stars(k=.7, glow='#0a1030', base='#020308'); sun((math.radians(50), 0, math.radians(-38)), 4.6, '#fff6e6', .008); area((1.5, -5.5, 2.5), (0, .5, .8), 4, 150 * fill, '#cfdcff'); R = random.Random(4); rk = mat('mrock', '#8e9099', .95, bump=.6, bump_scale=12)
    for i in range(46):
        x, y = R.uniform(-5, 5), R.uniform(-1.5, 12); s = R.uniform(.02, .09) * (1 + .12 * max(0, y))
        if math.hypot(x, y) > clear: ball((s, s * .8, s * .65), (x, y, H(x, y) + s * .3), rk, rot=(R.random(), R.random(), 3 * R.random()), seg=10)
    if earth: e = globe(1.7, .5, .3, 0)[0]; e.location = (2.5, 30, 15.2); e.rotation_euler = (.3, .2, 1.4); sp = spot((-6, 12, 20), (2.5, 30, 15.2), 9000, '#ffffff', .5, .5)
    if lander: l = lm(); l.location = (-2.3, 9.2, H(-2.3, 9.2) + .0); l.rotation_euler.z = .35
    if flag: usflag((1.55, 4.6, H(1.55, 4.6)))
    return H
def usflag(loc, s=1.0):
    g = empty(loc); g.scale = (s,) * 3; cyl(.016, 2.0, (0, 0, 1.0), mat('aal', '#c4cad4', .3, .9), parent=g); f = lambda u: .03 * math.sin(u * 9); W_, H_ = .95, .58
    for i in range(7 + 6): n = 14; me = bpy.data.meshes.new('fl'); zz = 1.96 - H_ * i / 13; V = [(W_ * j / n, f(j / n), z) for z in (zz, zz - H_ / 13) for j in range(n + 1)]; me.from_pydata(V, [], [(j, j + 1, n + 2 + j, n + 1 + j) for j in range(n)]); me.materials.append(mat('flr', '#d8303a', .8, emit=.1) if i % 2 == 0 else mat('flw', '#ffffff', .8, emit=.1)); o = bpy.data.objects.new('fl', me); bpy.context.collection.objects.link(o); o.parent = g
    box((.38, .012, H_ * 7 / 13), (.19, -.012, 1.96 - H_ * 3.5 / 13), mat('flb', '#23408e', .8, emit=.1), parent=g); [ball((.014, .006, .014), (.045 + .058 * i, -.022, 1.925 - .055 * j), mat('flw', '#ffffff', .8, emit=.1), g, seg=8) for i in range(6) for j in range(5)]; return g
def prism(r, h, loc, m, parent=None, n=8):
    V = [(r * math.cos(2 * pi * (i + .5) / n), r * math.sin(2 * pi * (i + .5) / n), z) for z in (-h / 2, h / 2) for i in range(n)]; me = bpy.data.meshes.new('prism'); me.from_pydata(V, [], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(n, 2 * n))]); me.materials.append(m); o = bpy.data.objects.new('prism', me); bpy.context.collection.objects.link(o); o.parent = parent; o.location = loc; return o
def lm(up=True):
    """Lunar lander, about 5 m tall, door and ladder on the -Y side."""
    g = empty(name='lm'); gd = mat('foil', '#e8a838', .28, .9, bump=1.0, bump_scale=9); gy = mat('lgy', '#c8ccd6', .55, .25, bump=.2, bump_scale=8); dk = mat('ldk', '#30343e', .6); al = mat('aal', '#c4cad4', .3, .9); prism(1.58, 1.08, (0, 0, 1.56), gd, g, 8); lathe([(.25, 1.0), (.55, .62), (.5, .62), (.2, 1.0)], dk, parent=g, seg=32)
    for a in (0, pi / 2, pi, -pi / 2):
        c, s = math.cos(a), math.sin(a); f = (2.45 * c, 2.45 * s, .12); [tube([v, f], .045, gd, g) for v in ((1.5 * c, 1.5 * s, 1.95),)]; [tube([(1.45 * c - q * .5 * s, 1.45 * s + q * .5 * c, 1.15), (2.15 * c, 2.15 * s, .75)], .03, gd, g) for q in (1, -1)]; lathe([(0, .10), (.36, .10), (.42, .16), (.40, .06), (0, .02)], gd, (f[0], f[1], 0), g, 28)
    for z in np.arange(.55, 2.0, .24): cyl(.016, .44, (0, -2.33 + (z - .12) * .47, z), al, parent=g, rot=(0, pi / 2, 0))
    [tube([(q * .22, -2.15, .5), (q * .22, -1.48, 2.0)], .018, al, g) for q in (1, -1)]
    if up:
        ball((1.05, .95, .95), (0, .1, 3.05), gy, g, seg=10); box((1.5, .9, 1.0), (0, -.35, 2.85), gy, parent=g, bevel=.18); [ball((.5, .42, .45), (q * 1.15, .25, 2.75), gd, g, seg=12) for q in (1, -1)]; [box((.34, .03, .30), (q * .40, -.82, 3.12), mat('lwin', '#182438', .1, coat=1), (0, q * .3, 0), g, .05) for q in (1, -1)]; box((.62, .04, .58), (0, -.82, 2.50), dk, parent=g, bevel=.04); [[cyl(.10, .16, (q * 1.35, r * .8 + .1, 3.1 + j * .14), dk, .05, parent=g) for j in (1,)] for q in (1, -1) for r in (1, -1)]; lathe([(0, 0), (.25, .05), (.42, .18), (.40, .18), (.22, .07), (0, .03)], gy, (.75, 0, 4.05), g, 32).rotation_euler = (-.9, .3, 0); tube([(.75, 0, 3.7), (.75, 0, 4.1)], .025, al, g); tube([(-.6, .2, 3.8), (-.7, .2, 4.6)], .012, al, g)
    return g
def prints(H, pts, yaw=0):
    m = mat('mfoot', '#7c7e88', 1.0)
    for i, (x, y) in enumerate(pts): q = 1 if i % 2 else -1; ball((.075, .14, .006), (x + q * .11 * math.cos(yaw), y + q * .11 * math.sin(yaw), H(x, y) + .006), m, rot=(0, 0, yaw), seg=20)
def puff(n=14, seed=1, col='#a2a4ae', s=.045):
    """Moon dust thrown up; go(t, at, dir, v) with t since the hit. Every speck flies a clean low-gravity arc."""
    R = random.Random(seed); B = [(nosh(ball(s * R.uniform(.25, .8), (0, 0, -9), mat('dustp', col, 1.0), seg=10)), R.uniform(-.7, .7), R.uniform(.4, 1.3), R.uniform(.5, 1.2)) for _ in range(n)]
    def go(t, at, d=(0, -1), v=1.6):
        for o, a, k, u in B:
            z = at[2] + u * v * t - .8 * t * t; o.hide_render = t <= 0 or z < at[2] - .03; o.location = (at[0] + k * v * .6 * t * (d[0] * math.cos(a) - d[1] * math.sin(a)), at[1] + k * v * .6 * t * (d[1] * math.cos(a) + d[0] * math.sin(a)), z)
    return go
YG = 2.25
def tee(yaw=YG, x=0, y=0): dx, dy = .285, .66; c, s = math.cos(yaw), math.sin(yaw); return (x + dx * c - dy * s, y + dx * s + dy * c)
def aimd(yaw=YG): return (-math.cos(yaw), -math.sin(yaw))

# ---------- shots ----------
def s_hook():
    """One-armed swing, and the ball sails past the camera."""
    H = moonset(); p = astro(); grip(p); put(p, .42, .60, YG); b = gball(.07); bx, by = tee(YG, .42, .60); d = aimd(); pf = puff(16); cam = Cam(33); T = .95; prints(H, [(.1, 1.2), (.0, 1.5), (-.15, 1.8), (-.25, 2.15)], .2)
    def f(t, D):
        swing(p, sw(t, T)); p['root'].location.z = .10 * max(0, math.sin(pi * (t - T) / .9)) * (T < t < T + .9); q = max(0, t - T); b.location = (bx + d[0] * 1.15 * q, by + d[1] * 1.15 * q, .045 + 1.05 * q - .10 * q * q); b.rotation_euler = (9 * q, 4 * q, 0); pf(q, (bx, by, .02), d); p['head'].rotation_euler = (.28 - .45 * ease(q / .7), 0, .1); cam.put(lerp((.55, -2.1, .62), (.25, -3.1, 1.15), ease(t / D * 1.1)), lerp((.05, .4, .62), (.0, .6, 1.15), ease(t / D * 1.1)), None, .006, t)
    return f
def crt(loc, s=1.0):
    """Wooden 1971 TV set; the picture is a little Moon set inside. Returns the tiny golfer."""
    g = empty(loc); g.scale = (s,) * 3; wd = mat('tvw', '#7a4424', .4, coat=.5, bump=.2, bump_scale=6, vary=.15); [box(a, l, wd, parent=g, bevel=.02) for a, l in (((1.5, .6, .10), (0, 0, 1.15)), ((1.5, .6, .14), (0, 0, .25)), ((.10, .6, 1.0), (-.70, 0, .7)), ((.38, .6, 1.0), (.56, 0, .7)), ((1.5, .05, 1.0), (0, .3, .7)))]; [cyl(.03, .2, (q * .6, r * .2, .1), wd, .02, parent=g) for q in (1, -1) for r in (1, -1)]; [cyl(.06, .04, (.57, -.31, .95 - .2 * i), mat('tvk', '#e8d8b0', .3, .5), parent=g, rot=(pi / 2, 0, 0)) for i in range(2)]; [box((.24, .01, .012), (.57, -.305, .58 - .035 * i), mat('tvg', '#2a1a10', .6), parent=g) for i in range(6)]
    [tube([(0, 0, 1.2), (q * .35, 0, 1.75)], .010, mat('aal', '#c4cad4', .3, .9), g) for q in (1, -1)]; box((1.02, .02, .86), (-.14, .24, .7), mat('tvs', '#10141f', .9, emit=.2), parent=g); ball((.62, .30, .14), (-.14, .10, .27), mat('tvm', '#aeb2c0', .9, emit=.35, bump=.5, bump_scale=14), g); pt((-.14, -.15, 1.0), 5 * s * s, '#cfe0ff', .1, g); q = astro(s=.32); q['root'].parent = g; grip(q); put(q, -.16, .0, pi - .3, .40); return g, q
def lounge(wall='#e8a040'):
    """A 1971 living room."""
    sky('#402818', '#805030', '#c08850', .8); box((9, .1, 5), (0, 3.0, 2.5), mat('l7w', wall, .9)); R = (mat('l7a', '#d06a28', .9), mat('l7b', '#f6cf7a', .9)); [[_torus(.20, .045, (x + .32 * (j % 2), 2.94, .6 + .62 * j), R[(j) % 2], rot=(pi / 2, 0, 0)) for x in np.arange(-3.2, 3.3, .64)] for j in range(6)]; box((9, 9, .1), (0, 0, -.05), mat('l7f', '#8a5a34', .5, bump=.2, bump_scale=6, vary=.15)); ball((2.1, 1.6, .03), (0, .9, 0), mat('l7r', '#5a8a3a', .95, sheen=.5, bump=.7, bump_scale=50)); area((-2.2, -2.4, 3.2), (0, .8, .8), 1.8, 230, '#ffe6c4'); area((2.4, -1.5, 2.4), (0, .6, .9), 1.0, 90, '#ffd8b0')
def kin(n): a = (dict(skin='#e0a882', hair='#7a3a1a', shirt='#3f8fd0', pants='#a05a2a', style='short', scale=1.0), dict(skin='#e8b898', hair='#d09a3a', shirt='#e0503a', pants='#3a4a8a', style='curly', scale=.68, head=1.45), dict(skin='#e8b898', hair='#5a2a16', shirt='#3fa86a', pants='#6a3a7a', style='long', scale=.95))[n]; p = person(face='happy', **a); lids(p); stand(p); return p
def s_tv():
    """A family around the TV, the golfer on the screen."""
    lounge(); g, q = crt((0, 1.9, 0), 1.25); k = kin(1); put(k, -.42, .55, -.25); a = kin(0); put(a, .62, .50, .22); cam = Cam(33)
    def f(t, D): swing(q, sw(t, .55, 1.3, -1.2)); [arm(k, i, 2.6 * ease((t - .5) / .25), -.25, .3) for i in (0, 1)]; k['root'].location.z = .10 * abs(math.sin(max(0, t - .5) * 8)); arm(a, 1, 1.5 * ease(t / .5), -.1, .2); arm(a, 0, .1, .1, .3); cam.put(lerp((.05, -1.9, 1.35), (.0, -1.45, 1.25), ease(t / D)), (.0, 1.5, 1.0), None, .005, t)
    return f
def sockm(parent=None):
    """An athletic sock standing up like a vase, opening at the top, height .46."""
    g = empty(parent=parent); w = mat('skw', '#f8f6ee', .95, sheen=.5, bump=.6, bump_scale=60); lathe([(.085, 0), (.098, .04), (.092, .16), (.098, .30), (.112, .44), (.100, .44), (.085, .30), (.08, .16), (.08, .05)], w, parent=g, seg=40); [lathe([(.1015 + .002 * i, 0), (.1075 + .002 * i, .018), (.108 + .002 * i, .036)], mat(n, c, .95, sheen=.5), (0, 0, .31 + .045 * i), g, 40) for i, (n, c) in enumerate((('skr', '#e0302a'), ('skb', '#2a5ad0')))]; ball((.098, .17, .095), (0, -.10, .075), w, g); ball((.088, .07, .085), (0, -.215, .075), mat('skr', '#e0302a', .95, sheen=.5), g); return g
def s_sock():
    """Packing for the Moon: two golf balls hop into a sock."""
    lounge('#7ab0c8'); box((2.6, 1.6, .5), (0, .9, .25), mat('bdq', '#e8703a', .95, sheen=.5, bump=.4, bump_scale=20), bevel=.12); cs = mat('cas', '#8a4a2a', .5, coat=.3, bump=.3, bump_scale=30); li = mat('cali', '#f0dcb0', .9); g = empty((0, .85, .52)); box((1.1, .7, .06), (0, 0, .03), cs, parent=g, bevel=.02); [box(a, l, cs, parent=g, bevel=.02) for a, l in (((1.1, .05, .20), (0, -.33, .12)), ((1.1, .05, .20), (0, .33, .12)), ((.05, .7, .20), (-.53, 0, .12)), ((.05, .7, .20), (.53, 0, .12)))]; box((1.1, .06, .72), (0, .42, .50), cs, (-.15, 0, 0), g, .02); box((1.0, .04, .62), (0, .375, .50), li, (-.15, 0, 0), g, .02); box((.44, .34, .10), (.27, .05, .12), mat('shrt', '#3f8fd0', .9, sheen=.4), (0, 0, .1), g, .04); box((.36, .30, .08), (.27, .05, .20), mat('shr2', '#f6cf4a', .9, sheen=.4), (0, 0, -.1), g, .03); text('MOON', .17, (0, .345, .60), mat('ink7', '#c83a2a', .6), (pi / 2 - .15, 0, 0), g); s = sockm(g); s.location = (-.20, .02, .07); B = [gball(.066), gball(.066)]; cam = Cam(36)
    def f(t, D):
        for i, b in enumerate(B):
            u = (t - .18 - .62 * i) / .5; x = lerp(.62 - .3 * i, -.20, max(0, min(1, u))); z = lerp(.16, .44, max(0, min(1, u))) + .46 * 4 * max(0, min(1, u)) * (1 - max(0, min(1, u))) * .5 - 1.6 * max(0, u - 1); b.location = (x, .87 - .12 * (1 - min(1, max(0, u))), .52 + max(.18 + .1 * i, z) if u > 0 else .52 + .30 + .02 * math.sin(t * 9)); b.rotation_euler = (t * 7, t * 3, 0)
        k = max(math.exp(-((t - .18 - .5 - .62 * i - .12) / .07) ** 2) for i in (0, 1)); s.scale = (1 + .14 * k, 1 + .14 * k, 1 - .12 * k); s.rotation_euler.z = .5 + .1 * math.sin(t * 2); cam.put(lerp((.05, -1.1, 1.45), (-.05, -.75, 1.35), ease(t / D)), (-.02, .9, .88), None, .004, t)
    return f
def s_date():
    """The wall calendar flips to February 6, 1971; the Moon is in the window."""
    lounge(); w = mat('dwn', '#fff0dc', .6); box((1.15, .06, 1.25), (-.45, 2.87, 2.35), mat('nwin', '#0c1a44', .4, emit=.5)); [box(s, l, w, bevel=.01) for s, l in (((1.3, .12, .09), (-.45, 2.83, 3.0)), ((1.3, .14, .09), (-.45, 2.83, 1.7)), ((.09, .12, 1.3), (-1.08, 2.83, 2.35)), ((.09, .12, 1.3), (.18, 2.83, 2.35)), ((.05, .1, 1.3), (-.45, 2.83, 2.35)))]; mo = ball((.26, .03, .26), (-.76, 2.83, 2.62), mat('wmoon', '#fff6d8', .9, emit=1.5)); [ball((r, .02, r), (x - .04, 2.805, z + .04), mat('wmc', '#d8d0b0', .9, emit=.8), seg=16) for r, x, z in ((.06, -.80, 2.62), (.045, -.64, 2.50), (.035, -.68, 2.70))]
    c = empty((.10, 1.9, 1.28)); box((.95, .03, 1.15), (0, .04, 0), mat('cbk', '#8a3a24', .7), parent=c, bevel=.01); pp = mat('dpap', '#fffdf4', .9); rd = mat('cred', '#e0402e', .7); ik = mat('ink', '#1a2440', .6)
    def page(n, y): g = empty((0, y, .52), c); box((.86, .008, 1.02), (0, 0, -.51), pp, parent=g); box((.86, .010, .26), (0, -.002, -.13), rd, parent=g); text('FEBRUARY', .135, (0, -.012, -.175), mat('t47', '#ffffff', .4, emit=.3), parent=g); text(n, .62, (0, -.010, -.70), ik, parent=g); text('1971', .15, (0, -.010, -.945), rd, parent=g); return g
    page('6', 0); a = page('5', -.02); [cyl(.022, .05, (q * .3, -.03, .53), mat('aal', '#c4cad4', .3, .9), parent=c, rot=(pi / 2, 0, 0)) for q in (1, -1)]; cam = Cam(34)
    def f(t, D): k = ease((t - .35) / .5); a.rotation_euler.x = -2.9 * k; a.location.z = .52 - .1 * k; a.hide_render = k > .97; [setattr(o, 'hide_render', k > .97) for o in a.children]; cam.put(lerp((-.1, -.9, 1.5), (.02, -.35, 1.45), ease(t / D)), lerp((-.1, 1.9, 1.55), (.0, 1.9, 1.45), ease(t / D)), None, .004, t)
    return f
def cart(parent=None):
    """Two-wheeled tool cart."""
    g = empty(parent=parent); al = mat('aal', '#c4cad4', .3, .9); [(_torus(.20, .04, (q * .34, 0, .22), mat('adk', '#3a404c', .6), g, (0, pi / 2, 0)), cyl(.06, .05, (q * .34, 0, .22), al, parent=g, rot=(0, pi / 2, 0)), [tube([(q * .34, 0, .22), (q * .34, .19 * math.cos(a), .22 + .19 * math.sin(a))], .008, al, g) for a in np.arange(0, 6.2, pi / 3)]) for q in (1, -1)]; box((.56, .7, .05), (0, 0, .38), al, parent=g, bevel=.01); R = random.Random(3); [ball((.12, .11, .09), (R.uniform(-.17, .17), R.uniform(-.25, .25), .46 + .06 * (i % 3)), mat('mrock2', '#7c7e8a', .95, bump=.8, bump_scale=12), g, (i, 2 * i, 0), seg=12) for i in range(8)]; box((.26, .14, .22), (.12, .2, .62), mat('bagw', '#f4f0e4', .9), parent=g, bevel=.03); text('ROCKS', .06, (.12, .125, .60), mat('ink', '#1a2440', .6), parent=g); [tube([(q * .22, .3, .40), (q * .1, .8, .72), (0, .95, .80)], .014, al, g) for q in (1, -1)]; return g
def s_done():
    """Bouncing home with the last cart of Moon rocks."""
    H = moonset(); p = astro(); c = cart(); cam = Cam(33)
    def f(t, D): y = 2.0 - .75 * t; u = (t * 1.25) % 1; z = .20 * 4 * u * (1 - u); put(p, -.28, y, pi + .25, z); walk(p, t, 1.25, .45, False); arm(p, 0, -.35, .1, .2); arm(p, 1, .6, .2, .5 + .2 * math.sin(t * 6)); p['body'].rotation_euler.x = -.06; c.location = (.22, y + .98, .03 * abs(math.sin(t * 7))); c.rotation_euler = (.03 * math.sin(t * 9), .03 * math.sin(t * 7), pi + .35); cam.put(lerp((1.5, -1.9, 1.45), (1.2, -2.3, 1.35), ease(t / D)), (.08, 1.1, .95), None, .006, t)
    return f
def s_lm():
    """The lander with its name, the golfer salutes beside it."""
    H = moonset(False, True, False); l = lm(); l.location = (.25, 4.2, .0); l.rotation_euler.z = -.2; box((1.9, .05, .42), (0, -.90, 3.72), mat('dpap', '#fffdf4', .9), parent=l, bevel=.03); text('APOLLO 14', .30, (0, -.935, 3.62), mat('cred', '#e0402e', .7), parent=l); p = astro(); put(p, -.72, .7, pi - .25); usflag((.95, 1.9, 0), .9); cam = Cam(30)
    def f(t, D): arm(p, 0, .1, .15, .2); arm(p, 1, 2.0 * ease(t / .45), .40, 1.55 * ease(t / .45)); cam.put(lerp((.15, -2.9, .75), (-.05, -2.6, 1.0), ease(t / D)), lerp((.05, 2, 1.95), (0, 2, 1.75), ease(t / D)), None, .005, t)
    return f
def tvcam(parent=None):
    g = empty(parent=parent); al = mat('aal', '#c4cad4', .3, .9); gd = mat('foil', '#e8a838', .28, .9, bump=1.0, bump_scale=9); [tube([(0, 0, 1.0), (.42 * math.cos(a), .42 * math.sin(a), 0)], .018, al, g) for a in (pi / 2, pi / 2 + 2.1, pi / 2 - 2.1)]; h = empty((0, 0, 1.14), g); box((.30, .52, .26), (0, 0, 0), mat('tcw', '#f0f0ea', .6), parent=h, bevel=.03); box((.31, .2, .27), (0, .1, 0), gd, parent=h, bevel=.02); cyl(.085, .22, (0, -.34, -.02), mat('adk', '#3a404c', .6), .07, h, (pi / 2, 0, 0)); cyl(.075, .01, (0, -.455, -.02), mat('tcl', '#3060c0', .03, coat=1), parent=h, rot=(pi / 2, 0, 0)); ld = ball(.028, (.10, -.27, .09), mat('tcled', '#ff2a20', .3, emit=6), h, seg=16); text('LIVE', .075, (-.045, -.268, .075), mat('t47r', '#e0302a', .5, emit=.4), parent=h); _torus(.085, .012, (0, -.455, -.02), mat('adk', '#3a404c', .6), h, (pi / 2, 0, 0)); ball((.045, .01, .045), (0, -.462, -.02), mat('tcd', '#0c1c50', .05, coat=1), h); ball((.014, .006, .014), (-.03, -.472, .01), mat('gbl', '#ffffff', .3, coat=.6, emit=.12), h, seg=12); return g, h, ld
def s_camera():
    """The TV camera, red light blinking, the astronaut behind it waves."""
    H = moonset(); g, h, ld = tvcam(); g.location = (.20, -.2, 0); g.rotation_euler.z = -.25; p = astro(); put(p, -.55, 1.7, pi - .1); cam = Cam(34)
    def f(t, D): em(ld.data.materials[0], 9 if (t * 2.6) % 1 < .55 else .3); h.rotation_euler = (.0, 0, .12 * math.sin(t * 1.5)); arm(p, 1, 2.5, -.3, .3 + .4 * math.sin(t * 9)); arm(p, 0, .1, .15, .3); cam.put(lerp((.35, -2.3, 1.1), (.10, -1.95, 1.3), ease(t / D)), (.02, .2, 1.13), None, .004, t)
    return f
def glint(parent=None, s=.12):
    g = empty(parent=parent); m = mat('gln', '#ffffff', .3, emit=9); [nosh(ball((s, .003, .0035) if i == 0 else (.0035, .003, s), (0, 0, 0), m, g, seg=12)) for i in (0, 1)]; return g
def s_head():
    """Out of the pocket comes a golf club head, held up to the camera."""
    H = moonset(); p = astro(); put(p, -.12, .8, pi); k = iron(None, 1.9); gl = glint(None, .09); cam = Cam(36)
    def f(t, D):
        q = ease((t - .5) / .8); arm(p, 1, lerp(.35, 1.72, q), lerp(.05, -.10, q), lerp(1.3, .85, q)); arm(p, 0, .15, .15, .3); p['head'].rotation_euler = (-.05 + .25 * (1 - q), 0, .28 * q); bpy.context.view_layer.update(); h = p['elbows'][1].matrix_world @ Vector((0, .03, -.30)); k.location = (h.x, h.y - .05, h.z + .20); k.rotation_euler = (0, .1, pi / 2 + .6 + .5 * math.sin(t * 2)); k.scale = (1.9 * max(.01, ease((t - .45) / .25)),) * 3; z = max(0, math.sin(pi * (t - 1.35) / .6)) if 1.35 < t < 1.95 else 0; gl.location = (h.x + .05, h.y - .2, h.z + .08); gl.scale = (max(.001, z),) * 3; gl.rotation_euler.y = t * 2; cam.put(lerp((.05, -1.45, 1.3), (.10, -1.15, 1.42), ease(t / D)), lerp((-.05, .8, 1.2), (.03, .8, 1.38), ease(t / D)), None, .004, t)
    return f
def s_snap():
    """Snap! The head clicks onto the end of the sampling tool."""
    H = moonset(); g, e = shaft(None, .9); g.location = (-.42, .1, 1.45); g.rotation_euler = (0, -.62, 0); k = iron(e, 1.5); p = astro(); put(p, -.25, 1.5, pi - .1); gl = glint(None, .3); R = [nosh(ball(.014, (0, 0, -9), mat('spk', '#ffd23f', .4, emit=6), seg=10)) for _ in range(12)]; cam = Cam(38)
    def f(t, D):
        q = ease(t / .45) ** 2; k.location = (0, 0, -.50 * (1 - q)); k.rotation_euler.z = pi / 2 + .2 + 2.5 * (1 - q); bpy.context.view_layer.update(); o = e.matrix_world.translation; z = t - .45
        for i, s in enumerate(R): a = i * .524; s.hide_render = not 0 < z < .4; s.location = (o.x + math.cos(a) * z * 1.2, o.y - .1, o.z + math.sin(a) * z * 1.2); s.scale = (max(.01, 1 - z / .4),) * 3
        gl.location = (o.x, o.y - .1, o.z); gl.scale = (max(.001, 1 - abs(z - .08) / .14),) * 3; g.rotation_euler.y = -.62 + .04 * math.sin(z * 30) * math.exp(-6 * z) * (z > 0); arm(p, 0, .1, .15, .3); arm(p, 1, 1.0, .2, 1.0); cam.put(lerp((.05, -1.5, 1.15), (.05, -1.3, 1.1), ease(t / D)), (.02, .1, .98), None, .005, t)
    return f
def s_scoop():
    """What the tool was really for: scooping Moon dust."""
    H = moonset(); p = astro(); g, e = grip(p, 0, .80, False); scoopend(e); put(p, -.38, .75, pi + .95); m = mat('dustp', '#c4c6ce', 1.0); hp = nosh(ball((.045, .035, .03), (0, .0, -.10), m, e, seg=16)); R = random.Random(2); S_ = [(nosh(ball(R.uniform(.006, .016), (0, 0, -9), m, seg=8)), R.uniform(-.05, .05), R.random()) for _ in range(40)]; cam = Cam(33)
    def f(t, D):
        u = ease((t - .35) / .5); v = ease((t - .9) / .7); arm(p, 0, lerp(.35, .62, u) + .62 * v, .05, .0); arm(p, 1, .7, .2, .7); p['body'].rotation_euler.x = -.10 - .10 * u + .14 * v; hp.scale = (1 if t > .8 else .01,) * 3; bpy.context.view_layer.update(); o = e.matrix_world @ Vector((0, 0, -.14))
        for b, x, ph in S_: w = (t * 1.1 + ph) % 1; b.hide_render = t < 1.0; b.location = (o.x + x + .04 * w * math.sin(ph * 40), o.y + x * .5, max(.01, o.z - .75 * w * w))
        p['head'].rotation_euler.x = .25; cam.put(lerp((.35, -2.0, 1.0), (.20, -1.75, .95), ease(t / D)), lerp((.24, .6, .75), (.24, .6, .88), ease(t / D)), None, .005, t)
    return f
def s_stiff():
    """The suit is as stiff as a balloon: two hands will not meet on the club."""
    H = moonset(); p = astro(); put(p, 0, .8, pi); grip(p); cam = Cam(33); [o.__setattr__('scale', (1.13, 1.13, 1)) for o in p['arms'] + p['legs']]
    def f(t, D): w = math.sin(t * 11) * (.5 + .5 * math.sin(t * 2.6)); k = ease(t / .4); arm(p, 0, .95 * k, .42 - .10 * w, .05); arm(p, 1, .95 * k, .42 - .12 * w, .05); p['body'].rotation_euler = (.02, .07 * w, .10 * math.sin(t * 7)); p['root'].location.z = .03 * abs(w); p['root'].rotation_euler.y = .05 * math.sin(t * 5.5); p['head'].rotation_euler = (.15, 0, .2 * math.sin(t * 3)); cam.put(lerp((.15, -2.0, 1.2), (0, -1.6, 1.25), ease(t / D)), (.0, .8, 1.08), None, .005, t)
    return f
def s_onearm():
    """So: one arm. A practice swing."""
    H = moonset(); p = astro(); put(p, -.05, .9, pi - .15); grip(p); pf = puff(10, 4); cam = Cam(31)
    def f(t, D): swing(p, sw(t, .95)); arm(p, 1, .2, .7, 1.3); bx, by = tee(pi - .15, -.05, .9); pf(t - .95, (bx, by, .01), aimd(pi - .15), 1.0); cam.put(lerp((-.2, -2.3, 1.15), (.1, -2.1, 1.25), ease(t / D)), (.0, .8, 1.05), None, .005, t)
    return f
def s_try1():
    """It dribbles along the dust and drops into a crater."""
    C0 = (.25, -.75, .42, .17); H = moonset(craters=(C0,), clear=.8); p = astro(); grip(p); Y = pi / 2 + .15; put(p, .50, 1.75, Y); b = gball(.055); bx, by = tee(Y, .50, 1.75); pf = puff(18, 6); cam = Cam(32); T = .42
    def f(t, D):
        swing(p, sw(t, T, 1.3, -.9)); q = max(0, t - T); u = min(1, q / 1.15); s = 1 - (1 - u) ** 1.5; x, y = lerp(bx, C0[0], s), lerp(by, C0[1], s); w = max(0, q - 1.15); x += .10 * math.sin(w * 6) * math.exp(-3 * w); b.location = (x, y, H(x, y) + .055 + .06 * abs(math.sin(q * 9)) * max(0, 1 - q / .9)); b.rotation_euler = (8 * s, 0, 3 * w); pf(q, (bx, by, .02), (0, -1), 1.3); p['head'].rotation_euler = (.3, 0, -.5 * ease(q)); cam.put(lerp((-.25, -2.3, .85), (-.05, -2.05, .95), ease(t / D)), lerp((.15, .6, .7), (.15, .0, .42), ease((t - .3) / 1.3)), None, .005, t)
    return f
def s_try2():
    """Contact, close up, low to the ground."""
    H = moonset(); p = astro(); grip(p); Y = pi - .25; put(p, .28, 1.0, Y); b = gball(.05); bx, by = tee(Y, .28, 1.0); d = aimd(Y); pf = puff(34, 8, s=.06); T = .80; gl = glint(None, .35); cam = Cam(30)
    def f(t, D): swing(p, sw(t, T)); q = max(0, t - T); b.location = (bx + d[0] * 2.4 * q, by + d[1] * 2.4 * q - .9 * q, .05 + 1.7 * q - .2 * q * q); b.rotation_euler.y = 14 * q; pf(q, (bx, by, .02), d, 2.0); gl.location = (bx, by - .1, .07); gl.scale = (max(.001, 1 - abs(t - T - .04) / .12),) * 3; p['head'].rotation_euler.x = .3; cam.put(lerp((.0, -1.15, .28), (.1, -1.75, .50), ease((t - .5) / .9)), lerp((-.05, .6, .42), (.0, .8, .90), ease((t - .5) / .9)), None, .012 if t > T else .004, t)
    return f
def s_miles():
    """The ball shrinks towards the Earth while he watches, hand on visor."""
    H = moonset(True, True, False); p = astro(); put(p, -.38, .5, -.25); g, e = grip(p, 0); b = gball(.07); tr = [nosh(ball(.02, (0, 0, -9), soft('#ffffff', .5, 2), seg=10)) for _ in range(14)]; cam = Cam(30)
    def P(u): return (lerp(.25, 2.1, u), lerp(-.6, 24, u), 1.5 + 11.0 * u - 1.4 * u * u)
    def f(t, D):
        u = ((t + .12) / D) ** 1.5 * .9; b.location = P(u); b.rotation_euler.x = t * 9
        for i, o in enumerate(tr): w = u - .012 * (i + 1); o.hide_render = w < 0; o.location = P(max(0, w)); o.scale = ((1 - i / 15) * (1 + 3 * u),) * 3
        arm(p, 1, 2.2, -.35, 1.1); arm(p, 0, .25, .15, .1); p['head'].rotation_euler.x = .22 * ease(t / D); p['body'].rotation_euler.x = .05; cam.put(lerp((.15, -2.5, 1.15), (.15, -2.9, 1.1), ease(t / D)), lerp((.05, 2, 1.55), (.1, 2, 2.15), ease(t / D)), None, .005, t)
    return f
def topmap(parent=None, R0=0, zoom=1.0):
    """The Moon from above: 1 unit is 10 yards, up is +Y."""
    m = mat('moong', '#a9abb4', .98, bump=.55, bump_scale=9, vary=.10); cs = [(-.9, .6, .35, .10), (.8, 1.6, .28, .08), (-.75, 2.9, .42, .12), (.95, 3.7, .36, .10), (.35, 2.42, .26, .09), (-1.3, 4.6, .5, .14), (.9, -.3, .3, .08), (-.3, -.9, .4, .1), (.2, 5.2, .5, .14), (-.2, 1.3, .12, .04)]
    def H(x, y):
        z = .05 * noise.noise(Vector((x * 1.2, y * 1.2, 1))) + .012 * noise.noise(Vector((x * 6, y * 6, 4)))
        for a, b, r, d in cs: q = math.hypot(x - a, y - b) / r; z += -d * max(0, 1 - q * q) + .32 * d * math.exp(-((q - 1.03) / .16) ** 2) if q < 1.8 else 0
        return z
    surface(H, np.linspace(-4, 4, 240), np.linspace(-3, 8, 320), m); stars(k=.4, glow='#0a1030', base='#020308'); sun((math.radians(55), 0, math.radians(-50)), 4.6, '#fff6e6', .008); area((0, -2, 5), (0, 2, 0), 4, 130, '#cfdcff'); return H
def s_photos():
    """Fifty years later: a big magnifying glass over the old Moon photos."""
    sky('#1a2030', '#2a3448', '#3a4860', .5); box((9, .1, 5), (0, 2.6, 2.5), mat('pw', '#3f7a8a', .9)); [box((.42, .03, .52), (x, 2.52, z), mat('pfr', '#f4f0e4', .8), (0, r, 0)) for x, z, r in ((-.85, 2.2, .04), (.80, 2.3, -.05), (.85, 1.65, .03), (-.9, 1.6, -.03))]; [(box((.36, .02, .44), (x, 2.49, z), mat('pbk', '#05070e', .9), (0, r, 0)), box((.36, .02, .16), (x, 2.48, z - .14), mat('pgr', '#a0a4b0', .9), (0, r, 0))) for x, z, r in ((-.85, 2.2, .04), (.80, 2.3, -.05), (.85, 1.65, .03), (-.9, 1.6, -.03))]; box((2.6, 1.0, .07), (0, .55, .90), mat('ddesk', '#b8703c', .35, coat=.5, bump=.25, bump_scale=5, vary=.15), bevel=.015); [(box((.40, .32, .006), (x, y, .94 + .004 * i), mat('pfr', '#f4f0e4', .8), (0, 0, r)), box((.35, .27, .006), (x, y, .943 + .004 * i), mat('pgr', '#a0a4b0', .9), (0, 0, r)), ball((.012, .012, .006), (x + .03, y + .03, .95 + .004 * i), mat('gbl', '#ffffff', .3, coat=.6, emit=.12), seg=12)) for i, (x, y, r) in enumerate(((-.52, .32, .2), (.02, .28, -.1), (.50, .36, -.3)))]
    p = person(face='wow', skin='#c98a62', hair='#2a1a14', shirt='#f0b83a', pants='#3a4a6a', style='bun', glasses=False); lids(p); stand(p); put(p, 0, 1.15, pi); area((-1.6, -1.6, 2.8), (0, .9, 1.2), 1.4, 90, '#ffe8c8'); area((1.8, -1.0, 2.2), (0, 1, 1.2), 1.0, 36, '#a8d0ff'); g = empty(); al = mat('aal', '#c4cad4', .3, .9); _torus(.15, .018, (0, 0, .30), al, g, (pi / 2, 0, 0)); cyl(.018, .20, (0, 0, .05), mat('mhn', '#2a1a14', .4, coat=.5), parent=g); ball((.145, .006, .145), (0, 0, .30), soft('#cfe8ff', .14, .2), g); EY = [o for o in p['head'].children if abs(o.location.x - .06) < .035 and o.location.y > .1 and o.location.z > .12 and o not in p['lids']]; E0 = [(o, o.scale.copy(), o.location.copy()) for o in EY]; cam = Cam(35)
    def f(t, D):
        k = ease((t - .5) / .6); z = 1 + .75 * k
        for o, s, l in E0: o.scale = s * z; o.location = (.06 + (l.x - .06) * z, l.y + .02 * k, .155 + (l.z - .155) * z)
        p['head'].rotation_euler = (.30 * (1 - k) + .02, 0, .1 * math.sin(t * 2)); hold(p, 0, g, .9, lerp(.7, 1.05, k), 0, .27 * k, 0, .05, -.30); arm(p, 1, .8, -.1, .75); cam.put(lerp((.1, -1.3, 1.65), (.0, -.75, 1.55), ease(t / D)), lerp((0, .9, 1.25), (0, 1.1, 1.47), ease(t / D)), None, .004, t)
    return f
def yards(a, b):
    """Measured from above: a yellow line from the footprints to the ball."""
    H = topmap(); m = mat('ylw', '#ffd23f', .5, emit=1.6); rd = mat('t47r', '#e0302a', .5, emit=.4); [ball((.035, .07, .006), (.0 + q * .05, .0, H(0, 0) + .02), mat('mfoot2', '#5c5e68', 1.0), seg=16) for q in (1, -1)]; p = astro(s=.30); put(p, -.18, -.05, pi - .3); p['root'].rotation_euler.x = 0; grip(p); tg = {24: (.35, 2.38), 40: (-.10, 4.0)}; out = {}
    for n, (x, y) in tg.items(): bl = gball(.085); bl.location = (x, y, H(x, y) + .08); L = math.hypot(x, y); an = math.atan2(-x, y); ln = empty((0, 0, .09)); ln.rotation_euler.z = an; ds = [box((.035, .11, .012), (0, .2 * i + .12, .0), m, parent=ln, bevel=.004) for i in range(int((L - .1) / .2))]; out[n] = (ds, bl, text(f'{n} YD', .36, (x + (.0), y + .22, .22), m, (.5, 0, 0)))
    cam = Cam(33); swing(p, -1.0)
    def f(t, D):
        for n, (ds, bl, tx) in out.items(): k = 1 if n < b else ease(t / .45); N = len(ds); [setattr(o, 'hide_render', n > b or i / N > k) for i, o in enumerate(ds)]; tx.hide_render = n > b or k < .8; bl.hide_render = False
        if b == 24: cam.put(lerp((.10, -1.6, 2.9), (.15, -1.0, 3.2), ease(t / D)), (.10, 1.25, .1), None, .003, t)
        else: cam.put(lerp((.15, -1.0, 3.2), (.02, -.9, 4.9), ease(t / .6)), lerp((.10, 1.25, .1), (.0, 2.05, .1), ease(t / .6)), None, .003, t)
    return f
def s_y24(): return yards(0, 24)
def s_y40(): return yards(24, 40)
def s_notm():
    """A big stiff shrug."""
    H = moonset(); p = astro(); put(p, 0, .7, pi); cam = Cam(36)
    def f(t, D): k = ease(t / .3); [arm(p, i, .55 * k, .55 * k, 1.15 * k, -.75 * k) for i in (0, 1)]; p['head'].rotation_euler = (0, .28 * k, 0); p['body'].location.z = .86 + .05 * k; cam.put((0, lerp(-2.1, -1.9, t / D), 1.3), (0, .7, 1.25), None, .004, t)
    return f
def s_trophy():
    """The leaderboard of the Moon: first and second place are the same man."""
    H = moonset(); b = empty((.0, 2.1, .62)); gr = mat('lbg', '#1f6a3a', .6); box((1.75, .08, 1.25), (0, 0, 2.02), gr, parent=b, bevel=.03); box((1.62, .02, .28), (0, -.045, 2.44), mat('lby', '#ffd23f', .6), parent=b); text('MOON OPEN', .19, (0, -.06, 2.375), mat('ink', '#1a2440', .6), parent=b); w = mat('dpap', '#fffdf4', .9); ik = mat('ink', '#1a2440', .6); [cyl(.03, 2.3, (q * .75, .03, .35), mat('aal', '#c4cad4', .3, .9), parent=b) for q in (1, -1)]
    for i, (n, y) in enumerate((('1  SHEPARD', '40'), ('2  SHEPARD', '24'))): z = 2.12 - .32 * i; box((1.18, .02, .25), (-.21, -.045, z), w, parent=b); box((.36, .02, .25), (.62, -.045, z), w, parent=b); text(n, .145, (-.21, -.06, z - .05), ik, parent=b); text(y, .17, (.62, -.06, z - .06), mat('cred', '#e0402e', .7), parent=b)
    p = astro(); put(p, -.18, .9, pi); gd = mat('gldt', '#ffbe2e', .18, .95, coat=.5); c = empty(); lathe([(0, 0), (.10, 0), (.10, .03), (.03, .06), (.025, .13), (.09, .18), (.13, .30), (.14, .36), (.125, .36), (.10, .22), (0, .17)], gd, parent=c, seg=40); [_torus(.055, .012, (q * .145, 0, .27), gd, c, (pi / 2, 0, 0)) for q in (1, -1)]; cf = [(nosh(box((.03, .004, .045), (0, 0, -9), mat('cf' + k, k, .6, emit=.5))), i) for i, k in enumerate(['#e8402e', '#ffd23f', '#3fae5a', '#3a8ae0'] * 8)]; gl = glint(c, .2); gl.location = (.05, -.14, .3); cam = Cam(31)
    def f(t, D):
        k = ease(t / .5); hold(p, 0, c, 2.35 * k + .2, .35, -.45, 0, 0, .0, -.30); arm(p, 1, 2.4 * k, -.35, .3 + .2 * math.sin(t * 9)); p['root'].location.z = .14 * abs(math.sin(t * 2.6)); gl.scale = (.2 + .8 * abs(math.sin(t * 3)),) * 3; gl.rotation_euler.y = t
        for o, i in cf: o.location = (-.9 + 1.8 * ((i * .618) % 1) + .05 * math.sin(t * 3 + i), .3 + .9 * ((i * .37) % 1), 3.1 - ((i * .23) % 1) * 1.6 - .35 * t); o.rotation_euler = (t * 3 + i, i, t * 2)
        cam.put(lerp((.1, -2.3, 1.35), (.0, -2.6, 1.5), ease(t / D)), lerp((0, 1, 1.5), (0, 1, 1.72), ease(t / D)), None, .005, t)
    return f
def s_crowd():
    """Back on Earth the whole family jumps off the couch."""
    lounge(); so = mat('sofa', '#4a8a5a', .9, sheen=.5, bump=.3, bump_scale=30); box((2.5, .8, .40), (0, 2.0, .28), so, bevel=.08); box((2.5, .28, .6), (0, 2.38, .68), so, bevel=.10); P = [kin(0), kin(1), kin(2)]; [put(p, x, y, pi + w) for p, x, y, w in zip(P, (-.62, .0, .60), (1.25, .95, 1.3), (.1, 0, -.1))]; l = pt((0, -.9, 1.0), 20, '#a8c8ff', .4); pc = [(ball(.022, (0, 0, -9), mat('popc', '#fff4c8', .8), seg=8), i) for i in range(26)]; cam = Cam(32)
    def f(t, D):
        for i, p in enumerate(P): u = t * 7 + i * 1.3; p['root'].location.z = .16 * abs(math.sin(u)); [arm(p, j, 2.6 + .15 * math.sin(u * 2 + j), -.28, .25) for j in (0, 1)]; blink_p(p, t, (.5 + .2 * i,)); p['head'].rotation_euler.y = .1 * math.sin(u)
        for o, i in pc: a = i * 2.4; v = .5 + (i % 5) * .16; z = 1.0 + (2.4 + .3 * (i % 4)) * t - 3.0 * t * t; o.location = (v * math.cos(a) * t, .55 + .3 * v * math.sin(a) * t, z)
        l.data.energy = 20 + 8 * math.sin(t * 17); cam.put(lerp((.0, -1.75, 1.15), (0, -2.05, 1.25), ease(t / D)), (0, 1.1, 1.05), None, .006, t)
    return f
def s_balls():
    """Two little balls alone in the dust, the Earth above."""
    H = moonset(False, True, False, craters=((-.35, .30, .40, .12),)); l = lm(False); l.location = (-1.6, 9.5, H(-1.6, 9.5)); a, b = gball(.075), gball(.075); a.location = (-.25, .30, H(-.25, .30) + .07); b.location = (.20, .05, H(.20, .05) + .07); b.rotation_euler.x = 1; cam = Cam(33)
    def f(t, D): cam.put(lerp((.25, -1.35, .62), (-.05, -1.1, .42), ease(t / D)), lerp((.0, .4, .28), (.0, .4, .36), ease(t / D)), None, .003, t)
    return f
def s_fore():
    """FORE! in big letters, tumbling down in slow motion on an empty Moon."""
    H = moonset(False, True, True); l = lm(False); l.location = (-2.0, 9.0, H(-2, 9)); m = mat('fore', '#ffd23f', .35, coat=.6, emit=.35); L_ = []; b = gball(.07); b.location = (.35, -.35, .07)
    for i, c in enumerate('FORE!'): g = empty(); text(c, .50, (0, .03, -.18), m, parent=g, depth=.06); L_.append(g)
    pf = [puff(8, 20 + i) for i in range(5)]; cam = Cam(33)
    def f(t, D):
        for i, g in enumerate(L_): x = (i - 2) * .325 + (.0 if i == 4 else -.01); T = .85 + .10 * i; q = max(0, t - T); k = ease((t - .03 * i) / .25); z = 1.55 + .0 * i - .9 * q * q; zf = .20; land = math.sqrt((1.55 - zf) / .9); g.location = (x, .9, max(zf, z)); g.scale = (max(.001, k * (1 + .25 * math.sin(pi * min(1, k)))),) * 3; g.rotation_euler = (0, (.25 if i % 2 else -.3) * ease(q / land), (.2 - .1 * i) * ease(q / land)); pf[i](q - land, (x, .8, .03), (0, -1), .8)
        cam.put(lerp((.05, -2.0, 1.05), (.0, -2.35, 1.0), ease(t / D)), lerp((0, .9, 1.35), (0, .9, .95), ease((t - .6) / 1.3)), None, .004, t)
    return f
def gcart(parent=None):
    """A little golf cart, nose towards +Y."""
    g = empty(parent=parent); rd = mat('gcr', '#e0402e', .25, coat=1); w = mat('gcw', '#fff8ea', .35, coat=.5); dk = mat('adk', '#3a404c', .6); al = mat('aal', '#c4cad4', .3, .9); box((1.15, 1.9, .16), (0, 0, .38), rd, parent=g, bevel=.06); box((1.10, .42, .46), (0, .78, .60), rd, parent=g, bevel=.14); box((1.0, .5, .30), (0, -.35, .58), w, parent=g, bevel=.08); box((1.0, .14, .55), (0, -.62, .90), w, parent=g, bevel=.06); box((1.3, 1.7, .07), (0, -.05, 2.38), w, parent=g, bevel=.03); [tube([(q * .55, r, .5), (q * .55, r * .95, 2.36)], .022, al, g) for q in (1, -1) for r in (.72, -.75)]; [ball((.10, .04, .10), (q * .36, .985, .66), mat('gcl', '#fff6c8', .3, emit=3), g, seg=20) for q in (1, -1)]; W_ = []
    for q in (1, -1):
        for y in (.68, -.62): o = empty((q * .55, y, .25), g); cyl(.25, .17, (0, 0, 0), dk, parent=o, rot=(0, pi / 2, 0)); cyl(.13, .19, (0, 0, 0), al, parent=o, rot=(0, pi / 2, 0)); [box((.18, .05, .52), (0, 0, 0), dk, (a, 0, 0), o) for a in (0, pi / 3, -pi / 3)]; W_.append(o)
    _torus(.17, .018, (-.24, .36, 1.05), dk, g, (.9, 0, 0)); tube([(-.24, .36, 1.05), (-.24, .62, .8)], .02, dk, g); return g, W_
def s_cta():
    """A short drive: he rolls up in a golf cart and waves."""
    H = moonset(); g, W_ = gcart(); p = astro(s=.86); p['root'].parent = g; sit(p); put(p, -.24, -.30, 0, .0); p['root'].location.z = .02; fl = empty((.50, -.8, .9), g); cyl(.012, 1.9, (0, 0, .6), mat('aal', '#c4cad4', .3, .9), parent=fl); pf = [puff(16, 30), puff(16, 31)]; cam = Cam(31)
    def f(t, D):
        k = ease(t / 1.25); y = lerp(5.2, 1.15, k); g.location = (.02, y, .06 * abs(math.sin(y * 2.6)) * (1 - k ** 4)); g.rotation_euler = (.04 * math.sin(y * 3) * (1 - k ** 4), .03 * math.sin(y * 4) * (1 - k ** 4), pi + .28 * k); [setattr(o.rotation_euler, 'x', y / .25) for o in W_]; arm(p, 1, 1.15, -.15, .55); arm(p, 0, 1.0, .1, .5) if t < 1.1 else arm(p, 0, lerp(1.0, 2.3, ease((t - 1.1) / .3)), -.40, .35 + .4 * math.sin(t * 9)); p['head'].rotation_euler.z = -.2 * k
        [q(t - .9, (x, 1.5, .05), (0, -1), 1.3) for q, x in zip(pf, (-.6, .6))]; cam.put(lerp((-.2, -2.3, 1.15), (.0, -2.45, 1.45), ease(t / D)), lerp((0, 1.5, 1.05), (0, 1.0, 1.28), ease(t / 1.4)), None, .005, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
