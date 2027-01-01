"""Episode: The Robot Vacuum That Cleaned the Whole Planet.  Usage: python vacuum.py SHOT OUT_DIR [first] [last] [step] [--draft]
The robot faces -Y (towards the camera) at yaw 0. Metres, except the globe scenes, where the planet is a few metres wide."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from mathutils import Quaternion, Matrix
FPS = 24
SHOTS = {'planet': 3.95, 'behind': 2.45, 'cookie': 2.25, 'crumbs': 1.9, 'press': 1.15, 'door': 1.8, 'kitchen': 2.1, 'street': 1.1, 'state': 1.1, 'sahara': 1.7, 'wind': 3.0, 'plume': 5.5, 'amazon': 2.5, 'letgo': 1.75, 'years': 1.95, 'done': 1.35, 'tink': 2.45, 'space': 4.75, 'look': 2.35, 'zero': 2.05, 'never': 2.2, 'cta': 4.3}
FAST = {'press', 'door', 'kitchen', 'street', 'state', 'years', 'done', 'behind', 'tink'}

# ---------- planet scenes ----------
def top(g, lon, lat, roll=0.0, spin=0.0):
    """Turn the globe so that (lon, lat) is on top; spin rolls it under a robot that drives towards -Y."""
    q = geo(lon, lat).rotation_difference(Vector((0, 0, 1))); g.rotation_mode = 'QUATERNION'; g.rotation_quaternion = Quaternion((1, 0, 0), -spin) @ Quaternion((0, 0, 1), roll) @ q
def planet(r=4.0, size=.34, dirty=None, k=1.0, lon=-100, lat=40, roll=0.6, sun_=(.95, 0, .9), e=3.6):
    bg = stars(k=k); g, o = globe(r, .10, 1.0, 0, dirty); g.location.z = -r; top(g, lon, lat, roll); sun(sun_, e, '#fff0d6', .012); sun((1.1, 0, sun_[2] + pi), 1.1, '#7fb0ff', .05); rb = robot(size); return g, o, rb, bg
def grain(r=.03, glow=3):
    g = empty(name='grain'); m = mat('grain', '#c8895a', .8, bump=1, bump_scale=40, emit=.15); b = blob([((0, 0, 0), (r, r * .8, r * .75)), ((r * .5, 0, r * .3), (r * .6,) * 3), ((-r * .4, r * .3, -r * .2), (r * .6,) * 3)], r * .14, 1, 'grain'); b.data.materials.append(m); b.parent = g; return g
def streak(L=.5, w=.01, col='#ffdf9a', e=9):
    """A falling speck with a bright tail pointing up (+Z)."""
    g = empty(name='streak'); m = mat('strk', col, .5, emit=e); tube([(0, 0, 0), (0, 0, L * .4), (0, 0, L)], w, m, g, [1, .6, .02]); ball(w * 1.6, (0, 0, 0), m, g, seg=10); return g
def drop(x, y): return math.sqrt(16 - x * x - y * y) - 4      # the planet curves away
def fall(o, t, t0, x, y, z0=3.0, d=.45, b=.28):
    """Drop to z = 0 at t0, then two little bounces. Returns seconds since landing."""
    u = t - t0
    if u < 0: o.location = (x, y, max(0, (-u / d)) * z0 + .01 + drop(x, y) if u > -d else 50)
    else:
        z = 0
        for s, T, h in ((0, b, .22), (b, b * .6, .08), (b * 1.6, b * .35, .03)):
            if s <= u < s + T: q = (u - s) / T; z = 4 * h * q * (1 - q)
        o.location = (x + .10 * min(u, b * 2), y, z + .02 + drop(x, y))
    return u
def sparkles(n, seed, spread, m=None):
    """Four-point twinkles lying in the camera plane (XZ)."""
    R = random.Random(seed); m = m or mat('twk', '#ffffff', .3, emit=12); out = []
    for i in range(n):
        g = empty(name='twk'); [ball(s, (0, 0, 0), m, g, seg=10) for s in ((.06, .006, .007), (.007, .006, .06))]; g.location = (R.uniform(-1, 1) * spread[0], R.uniform(-1, 1) * spread[1], R.uniform(.1, 1) * spread[2]); out.append((g, R.uniform(0, 1), R.uniform(.7, 1.5)))
    return out
def twinkle(S, t, rate=1.3, size=1.0):
    for g, o, s in S: k = (t * rate + o) % 1; g.scale = (max(.001, size * s * math.sin(pi * min(1, k * 2)) if k < .5 else .001),) * 3

def s_planet():
    """Nearly the whole globe shines; one dusty patch is left."""
    stars(); R_ = 1.55; g, o = globe(R_, .08, 1.0, 0, (-98, 22, .5 * R_)); g.location.z = -R_; sun((.85, 0, .75), 3.8, '#fff0d6', .012); sun((1.1, 0, .75 + pi), 1.3, '#7fb0ff', .05); rb = robot(.47); T = sparkles(12, 3, (1.3, .3, .1)); [setattr(q[0], 'location', Vector((math.sin(a) * (R_ + .03), -.95, math.cos(a) * R_ * .9 - R_))) for q, a in zip(T, [-.95, -.7, .8, 1.0, .55, -.5, 1.2, -1.2, .9, -.85, .7, -1.05])]; area((-2.5, -4, 1.5), (0, 0, 0), 2, 130, '#dfeaff'); cam = Cam(32)
    def f(t, D):
        top(g, -98, 62, 0, -.10 + .085 * t); o['dirt'].default_value = (.60 - .03 * t) * R_; o['dirt2'].default_value = o['dirt'].default_value + .05 * R_; drive(rb, t); rb['root'].rotation_euler = (.0, 0, .16 * math.sin(t * 2.2)); eyes(rb, t, look=(.5 * math.sin(t * 2.2), -.2), blinks=(1.1, 2.9), size=1.0 + .1 * ease((t - 1.5) / .3)); twinkle(T, t); e = ease(t / 2.9); cam.put(lerp((.7, -2.3, .62), (-.45, -5.2, .95), e), lerp((0, -.1, .18), (0, 0, -.42), e), None, .01, t)
    return f
def tink_set(near=True):
    g, o, rb, bg = planet(4.0, .34, lon=-60, lat=20); gr = grain(.045); st = streak(.9, .012); area((-1.5, -2.6, 1.6), (0, 0, .2), 1.5, 60, '#dfeaff'); P = [(ball(.008, (0, 0, -9), mat('pf', '#ffd9a0', .8, emit=2), seg=8), 2 * pi * i / 14, .5 + .5 * ((i * 37) % 10) / 10) for i in range(14)]; ring = _torus(1, .03, (0, 0, -9), mat('ring', '#ffe6b0', .5, emit=3)); return g, rb, gr, st, P, ring
def land_fx(t, t0, x, y, gr, st, P, ring):
    u = fall(gr, t, t0, x, y); gr.rotation_euler = (t * 7, t * 5, 0) if u < .6 else (1, 2, 0); st.location = gr.location if u < 0 else (0, 0, -60); k = u / .5
    for b, a, v in P: b.location = (x + .35 * v * min(1, k) * math.cos(a), y + .35 * v * k * math.sin(a), .5 * v * k * (1 - k) + .01 + drop(x, y)) if 0 < k < 1 else (0, 0, -9)
    ring.location = (x, y, drop(x, y) + .01); ring.scale = (.02 + .45 * k, .02 + .45 * k, .1 * (1 - k)) if 0 < k < 1 else (.001,) * 3; return u
def s_behind():
    """Front view: a speck lands behind the robot. It freezes, eyes wide, and looks back."""
    g, rb, *fx = tink_set(); cam = Cam(33, 5)
    def f(t, D):
        u = land_fx(t, 1.35, .60, .55, *fx); top(g, -60, 20, .6, .22 * min(t, 1.38) / 4); drive(rb, min(t, 1.4)); k = ease((t - 1.42) / .12); q = ease((t - 1.85) / .35); eyes(rb, min(t, 1.4), size=1 + .28 * k, look=(.55 * q, .15 * q), blinks=(.5, 1.75)); rb['body'].location.z += .12 * math.sin(pi * max(0, min(1, (t - 1.42) / .22))); rb['root'].rotation_euler.z = .38 * q; e = ease(t / D); cam.put(lerp((-.35, -1.75, .40), (-.45, -1.55, .46), e), (.14, .15, .20), (0, -.3, .2), .004, t)
    return f
def s_tink():
    """Side view after the celebration: tink."""
    g, rb, *fx = tink_set(); rb['root'].location.x = .13; cam = Cam(36, 5)
    def f(t, D):
        u = land_fx(t, .68, -.50, -.02, *fx); k = ease((t - .72) / .1); q = ease((t - 1.05) / .4); top(g, -60, 20, .6, 0); mood = 'n' if t < .72 else 'o'; eyes(rb, 0, mood, 1 + .25 * k, look=(-.35 * k, .05), blinks=(.98, 1.9)); rb['root'].rotation_euler.z = lerp(-.15, -.72, q); rb['body'].location.z = .14 * math.sin(pi * max(0, min(1, (t - .72) / .2))); rb['body'].rotation_euler.x = .10 * ease((t - 1.5) / .25); e = ease((t - .9) / 1.2); cam.put(lerp((.05, -1.95, .42), (-.14, -1.72, .32), e), lerp((-.08, 0, .2), (-.14, 0, .15), e), (-.1, -.15, .2), .004, t)
    return f

def s_years():
    """Time lapse: suns race round, the last dust disappears."""
    bg = stars(); R_ = 1.55; g, o = globe(R_, .10, 1.0, 0, (-30, 0, 1.6 * R_)); g.location.z = -R_; S = sun((.85, 0, .75), 4, '#fff0d6', .012); sun((1.1, 0, pi), 1.4, '#7fb0ff', .05); rb = robot(.40); SB = ball(.16, (0, 0, 0), mat('sunb', '#ffd870', .5, emit=14)); MB = ball(.10, (0, 0, 0), mat('moonb', '#eef3ff', .8, emit=2)); cam = Cam(31)
    def f(t, D):
        a = 2 * pi * t * 2.1; top(g, -30 - 100 * t / D, 30, .5, 1.5 * t * 2.2); k = ease(t / (D - .1)); o['dirt'].default_value = lerp(1.75, .05, k) * R_; o['dirt2'].default_value = o['dirt'].default_value + .05 * R_; drive(rb, t, 1.6); rb['root'].rotation_euler.z = .9 + .12 * math.sin(t * 9); eyes(rb, t, squint=.62); d = Vector((2.55 * math.cos(a), 1.6, 2.35 * math.sin(a) - .6)); SB.location = d; MB.location = Vector((-d.x, 1.6, -1.2 - d.z)); S.rotation_euler = (.85, 0, .75 + .8 * math.cos(a)); S.data.energy = 1.0 + 3.6 * max(0, math.sin(a) * .7 + .5); cam.put((0, -5.7, .6), (0, 0, -.38), None, .01, t)
    return f
def s_done():
    g, o, rb, bg = planet(4.0, .34, lon=-60, lat=20); T = sparkles(16, 5, (.85, .3, 1.0)); area((-1.5, -2.6, 1.6), (0, 0, .2), 1.5, 60, '#dfeaff'); cam = Cam(33, 6)
    def f(t, D):
        h = abs(math.sin(pi * (t - .1) / .42)) if .1 < t < .94 else 0; rb['root'].location.z = .26 * h; rb['root'].rotation_euler.z = 2 * pi * ease((t - .1) / .42) ; q = math.exp(-((t - .1) / .05) ** 2) + math.exp(-((t - .54) / .05) ** 2) + math.exp(-((t - .97) / .05) ** 2); rb['body'].scale = (1 + .06 * q, 1 + .06 * q, 1 - .12 * q); eyes(rb, t * .4, 'n'); twinkle(T, t, 1.6, 1.1); cam.put(lerp((.3, -1.9, .36), (.15, -1.75, .36), t / D), (0, 0, .27), (0, -.3, .2), .004, t)
    return f
def s_space():
    """Grains glide past the camera and rain down on the shining planet."""
    stars(); R_ = 2.0; g, o = globe(R_, .10, 1.0, 26); sun((.9, 0, .7), 4.2, '#fff0d6', .012); sun((1.2, 0, .7 + pi), .8, '#7fb0ff', .05); rb = robot(.16); rb['root'].location.z = R_; G = [Copies(grain(r)) for r in (.03, .05)]; R = random.Random(4); H = []
    for i in range(34): H.append((G[i % 2].add((0, 0, 0), 0, R.uniform(.5, 1.5)), R.uniform(-1.3, 1.3), R.uniform(-5.6, -1.2), R.uniform(0, 1), R.uniform(.7, 1.3)))
    S = Copies(streak(.34, .008, e=14)); F = []
    for i in range(90):
        n = geo(R.uniform(-180, 180), R.uniform(-85, 85)); n.y = -abs(n.y); e = S.add((0, 0, 0)); e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = n.to_track_quat('Z', 'Y'); F.append((e, n, R.uniform(0, 1), R.uniform(.8, 1.3)))
    cam = Cam(33); area((-1, -7.5, 4), (0, -4, 2.6), 2, 60, '#ffe2b8')
    def f(t, D):
        g.rotation_euler.z = .5 + .06 * t; eyes(rb, 0); k = ease((t - .9) / 1.6)
        for e, x, y, o_, v in H: z = 4.6 - ((t * v * .55 + o_) % 1) * 3.4; e.location = (x, y, z); e.rotation_euler = (t * v * 2 + o_ * 9, t * 1.3 * v, o_ * 5)
        for e, n, o_, v in F: u = (t * v * .75 + o_) % 1; e.location = n * (R_ + 1.9 * (1 - u) ** 1.0); e.scale = (1, 1, 1) if u < .96 else (.01,) * 3
        cam.put(lerp((.2, -6.6, 3.5), (0, -10.2, 2.2), k), lerp((0, 0, 3.6), (0, 0, .35), k), None, .01, t)
    return f
def s_look():
    """From behind: the little robot tilts up at an enormous sky."""
    g, o, rb, bg = planet(4.0, .34, lon=-60, lat=20, k=1.5); S = [streak(.6, .008, e=12) for _ in range(7)]; R = random.Random(6); L = [(R.uniform(-2.4, 2.4), R.uniform(3, 6), R.uniform(0, 1)) for _ in S]; area((-1.6, -2.2, 1.2), (0, 0, .2), 1.2, 30, '#9fc4ff'); pl = pt((0, .75, .30), 5, '#5ff2ff', .1); cam = Cam(24)
    def f(t, D):
        k = ease((t - .55) / .6); rb['root'].rotation_euler.z = pi - .5 * (1 - k) - .30; rb['body'].rotation_euler.x = -.34 * k; rb['body'].location.z = .22 * k; eyes(rb, 0, look=(0, .8 * k), size=1.15, blinks=(.4, 1.8))
        for s, (x, y, o_) in zip(S, L): u = (t * .8 + o_) % 1; s.location = (x + .9 * (1 - u), y, 4.2 * (1 - u) + .1); s.rotation_euler.y = .21
        e = ease((t - .2) / 1.7); cam.put(lerp((.55, -1.5, .42), (.45, -1.75, .26), e), lerp((0, 1, .45), (0, 1, 1.05), e), None, .006, t)
    return f
def s_zero():
    """Its own screen admits it: 0%."""
    g, o, rb, bg = planet(4.0, .34, lon=-60, lat=20); area((-1.3, -2.4, 1.5), (0, 0, .2), 1.3, 55, '#dfeaff'); rd = mat('zred', '#ff5a4a', .3, emit=5); z = text('0%', .62, (0, -1.115, .585), rd, (pi / 2, 0, 0), rb['body'], .01); S = [streak(.5, .007) for _ in range(5)]; cam = Cam(36, 5)
    def f(t, D):
        q = .82 <= t < 1.62; eyes(rb, 0, '-' if q else 'o', 1.05, look=(0, .9 * (1 - ease((t - .3) / .25))), blinks=(.74, 1.66), squint=1 if t < 1 else .55, tilt=0 if t < 1 else .42); z.scale = (1, 1, 1) if q else (.001,) * 3; rb['body'].rotation_euler.x = .18 * (1 - ease((t - .25) / .25)) * -1; rb['root'].rotation_euler.z = .08
        for i, s in enumerate(S): u = (t * .7 + i * .23) % 1; s.location = (-1.3 + i * .62, 1.6 + .2 * i, 2.6 * (1 - u))
        e = ease(t / D); cam.put(lerp((.05, -1.75, .40), (.03, -1.15, .27), e), lerp((0, 0, .25), (0, 0, .20), e), (0, -.35, .2), .003, t)
    return f
def s_never():
    g, o, rb, bg = planet(4.0, .34, lon=-60, lat=20, k=1.3); S = [streak(.5, .008) for _ in range(12)]; R = random.Random(8); L = [(R.uniform(-1.8, 1.8), R.uniform(-.2, 3.5), R.uniform(0, 1)) for _ in S]; gr = Copies(grain(.03)); G = [gr.add((R.uniform(-.8, .8), R.uniform(-.9, 1.2), .0)) for _ in range(12)]; area((-1.5, -2.2, 1.6), (0, .5, .2), 1.3, 50, '#dfeaff'); m = mat('tr', '#dff6ff', .04, coat=1, emit=.10); cam = Cam(27)
    [setattr(q, 'location', (q.location.x, q.location.y, -4 + math.sqrt(max(0, 16 - q.location.x ** 2 - q.location.y ** 2)) + .015)) for q in G]
    def f(t, D):
        y = -.55 + .95 * t; z = math.sqrt(16 - y * y) - 4; rb['root'].location = (.12 * math.sin(t * 3), y, z); rb['root'].rotation_euler = (0, 0, pi + .25 * math.cos(t * 3)); rb['body'].rotation_euler.x = 0; drive(rb, t, 1.4); eyes(rb, t)
        for s, (x, y_, o_) in zip(S, L): u = (t * .9 + o_) % 1; s.location = (x, y_, 2.6 * (1 - u))
        cam.put(lerp((.3, -2.3, .75), (.15, -2.5, .95), ease(t / D)), (0, 1.0, .15), None, .006, t)
    return f
def s_cta():
    """A speck lands on its head. Of course it does."""
    g, o, rb, bg = planet(4.0, .34, lon=-60, lat=20); area((-1.5, -2.6, 1.6), (0, 0, .2), 1.5, 65, '#dfeaff'); gr = grain(.04); st = streak(.8, .010); S = [streak(.5, .007) for _ in range(6)]; cam = Cam(34, 6)
    def f(t, D):
        h = abs(math.sin(t * 7.5)) * .05 * (t < 1.6); rb['root'].location.z = h; rb['root'].rotation_euler.z = .30 * math.sin(t * 3.75) * (1 - ease((t - 1.5) / .2)); z0 = .34 * 1.10 + .03; u = t - 2.1; k = ease(u / .1); q = ease((t - 3.0) / .3)
        gr.location = (.02, -.02, z0 + (max(0, -u) * 6 if u < 0 else .10 * abs(math.sin(u * 11)) * math.exp(-u * 5))) if t > 1.5 else (0, 0, -60); st.location = gr.location if t > 1.5 and u < 0 else (0, 0, -60); rb['body'].scale.z = 1 - .10 * math.exp(-((u - .04) / .06) ** 2)
        eyes(rb, t, 'n' if t < 1.55 or t > 3.15 else 'o', 1.0 + .2 * k, look=(0, .9 * k), blinks=(2.75,)); rb['body'].rotation_euler.y = .10 * math.sin(t * 9) * (t > 3.15)
        for i, s in enumerate(S): w = (t * .6 + i * .19) % 1; s.location = (-1.4 + i * .58, 1.3 + .25 * i, 2.8 * (1 - w))
        cam.put(lerp((.35, -1.85, .42), (.0, -1.7, .40), ease(t / D)), (0, 0, .25), (0, -.3, .2), .004, t)
    return f

# ---------- home ----------
LEO = dict(skin='#e8b48c', hair='#8a4a20', shirt='#3f8fe0', pants='#e0a030', style='messy', scale=.68, head=1.45)
def kitchen(dirty=True):
    """Kitchen with an open front door in the back wall (x .55 to 1.65, y = 2.6), sunlight pouring in."""
    sky(*DAY, 1.1); sun((.95, 0, 2.75), 5.5, '#ffe6bc', .01); area((-.5, -1.6, 2.5), (0, .4, 0), 2.2, 75, '#fff0dc'); area((1.1, 2.4, 1.4), (.6, 0, .2), 1.0, 30, '#fff3d8')
    F = checker('floor', '#c9b79a', '#8d7f6c', 2.5, .55, .1); box((6, 5.6, .1), (0, 0, -.05), F); W = mat('kwall', '#ffe2a8', .9, bump=.15, bump_scale=20); wt = mat('ktrim', '#fbf7ee', .5); [setattr(box(s, l, W), 'visible_shadow', False) for s, l in (((3.45, .12, 5), (-1.18, 2.66, 2.5)), ((.95, .12, 5), (2.13, 2.66, 2.5)), ((1.1, .12, 2.9), (1.1, 2.66, 3.55)), ((.12, 5.6, 5), (-2.55, 0, 2.5)), ((.12, 5.6, 5), (2.6, 0, 2.5)))]
    [box(s, l, wt, bevel=.01) for s, l in (((.10, .18, 2.15), (.50, 2.62, 1.07)), ((.10, .18, 2.15), (1.70, 2.62, 1.07)), ((1.3, .18, .10), (1.1, 2.62, 2.15)), ((3.3, .03, .12), (-1.2, 2.58, .06)))]; dr = empty((1.65, 2.55, 0)); dr.rotation_euler.z = -1.85; box((1.1, .05, 2.1), (-.55, 0, 1.05), mat('fdoor', '#d9473a', .35, coat=.5), parent=dr, bevel=.01); ball(.035, (-1.0, -.06, 1.0), mat('knob', '#ffc94a', .2, 1), dr)
    C = mat('cab', '#3f9f98', .45, coat=.3); tp = mat('ctop', '#f2e8d8', .25, coat=.5); box((2.6, .62, .82), (-1.25, 2.28, .46), C, bevel=.02); box((2.7, .68, .06), (-1.25, 2.27, .90), tp, bevel=.01); [(box((.6, .02, .66), (-2.2 + i * .64, 1.96, .46), mat('cabd', '#4fb5ad', .4, coat=.3), bevel=.02), ball(.018, (-1.98 + i * .64, 1.94, .62), mat('knob', '#ffc94a', .2, 1), seg=12)) for i in range(4)]; box((1.5, .06, .9), (-1.3, 2.62, 1.75), wt, bevel=.01); box((1.36, .05, .78), (-1.3, 2.59, 1.75), mat('kwin', '#bfe4ff', .1, emit=1.6)); box((.04, .07, .8), (-1.3, 2.57, 1.75), wt); box((.8, .7, 1.85), (-2.1, 1.3, .93), mat('fridge', '#f4f6f8', .25, coat=.7), bevel=.05); box((.03, .03, .5), (-1.68, 1.05, 1.2), mat('fh', '#aab4bc', .2, 1))
    wd = mat('twood', '#b9783e', .45, bump=.3, bump_scale=6, vary=.2); [cyl(.035, .72, (x, y, .36), wd) for x in (-1.9, -.95) for y in (-.35, .45)]; box((1.25, 1.1, .05), (-1.42, .05, .74), wd, bevel=.015); cyl(.045, .10, (-1.2, .1, .81), mat('jar', '#e0452e', .3, coat=.5))
    g = empty(); box((30, 30, .1), (1, 17.8, -.12), mat('lawn', '#6fbf3e', .9, bump=.8, bump_scale=3, vary=.3)); box((1.3, 9, .04), (1.1, 7, -.06), mat('path', '#e0d3ba', .9, bump=.3)); tree((3.2, 9, -.1), 5, g, 3, '#5aa33a'); tree((-1.2, 11, -.1), 5.5, g, 5, '#6ab83e'); house((1.5, 24, 0), '#a8cfd6', '#8e3f34', g, seed=3); return F
def crumb_mat(): return mat('crumb', '#c07a36', .85, bump=.8, bump_scale=60)
def crumbs(n, seed, cx, cy, r, lo=.006, hi=.022):
    R = random.Random(seed); m = crumb_mat(); out = []
    for i in range(n): a, q = R.uniform(0, 2 * pi), r * R.random() ** .6; b = ball((R.uniform(lo, hi), R.uniform(lo, hi), R.uniform(lo, hi) * .8), (cx + q * math.cos(a), cy + q * math.sin(a), .008), m, seg=8, rot=(R.uniform(0, 3), 0, R.uniform(0, 3))); out.append(b)
    return out
def biscuit(r=.05, parent=None, bite=False):
    g = empty(parent=parent, name='cookie'); m = mat('cookie', '#d99a50', .85, bump=.9, bump_scale=26, vary=.25); parts = [((0, 0, 0), (r, r, r * .24))]; R = random.Random(2); b = blob(parts + [((R.uniform(-.6, .6) * r, R.uniform(-.6, .6) * r, r * .10), (r * .26, r * .26, r * .16)) for _ in range(9)], r * .05, 3, 'cookie'); b.data.materials.append(m); b.parent = g; ch = mat('choc', '#3b1c0c', .3, coat=.5); [ball((r * .11, r * .11, r * .08), (r * .68 * math.cos(a) * q, r * .68 * math.sin(a) * q, r * .235), ch, g, seg=12) for a, q in ((.3, .9), (1.4, .7), (2.5, 1), (3.5, .75), (4.6, 1), (5.5, .8), (0, 0))]; return g

def s_cookie():
    """One cookie drops and breaks into crumbs, in front of a sleeping robot."""
    kitchen(); c = biscuit(.075); rb = robot(.17); rb['root'].location = (.34, .62, 0); rb['root'].rotation_euler.z = -.25; cr = crumbs(38, 4, 0, 0, .21, .004, .011); R = random.Random(3); V = [(o.location.copy(), R.uniform(.25, .55)) for o in cr]; area((-.5, -.7, .8), (0, 0, 0), .5, 7, '#fff0dc'); cam = Cam(40, 3.5)
    def f(t, D):
        h = .27; t0 = .42; u = t - t0; z = h * max(0, 1 - (t / t0) ** 2) if u < 0 else .05 * max(0, 4 * (u / .22) * (1 - u / .22)) if u < .22 else 0; c.location = (0, 0, z + .014); c.rotation_euler = (.5 * max(0, -u) * 5 + (.25 * math.exp(-u * 6) * math.cos(u * 30) if u > 0 else 0), .6 * max(0, -u), t * .6)
        for o, (p, q) in zip(cr, V): k = max(0, min(1, u / q)); o.location = Vector((p.x * k, p.y * k, p.z + 4 * .09 * k * (1 - k))) if u > 0 else Vector((0, 0, -1))
        eyes(rb, 0, 'o', 1, squint=.10 if t < 1.35 else lerp(.1, 1.15, ease((t - 1.35) / .2)), blinks=(1.95,), look=(-.5, -.5)); e = ease(t / D); cam.put(lerp((.0, -.62, .20), (-.04, -.86, .24), e), lerp((.02, .05, .05), (.08, .2, .085), e), lerp((0, 0, 0), (.25, .5, .1), ease((t - 1.1) / .4)), .002, t)
    return f
def s_crumbs():
    """Leo munches; crumbs rain on the floor."""
    kitchen(); p = person(face='happy', **LEO); lids(p); stand(p); p['root'].location = (.0, .45, 0); p['root'].rotation_euler.z = pi + .15; c = biscuit(.06); m = crumb_mat(); R = random.Random(2); K = [(ball(R.uniform(.007, .015), (0, 0, -5), m, seg=8), R.uniform(0, 1.3), R.uniform(-.10, .10), R.uniform(.7, 1.1)) for _ in range(34)]; rb = robot(.17); rb['root'].location = (.52, -.05, 0); rb['root'].rotation_euler.z = .2; cam = Cam(32, 6)
    def f(t, D):
        arm(p, 1, 1.12, 0, 1.55, .60); w = abs(math.sin(t * 9)); p['head'].rotation_euler = (.08 * w - .05, .05 * math.sin(t * 4), 0); bpy.context.view_layer.update(); h = p['elbows'][1].matrix_world @ Vector((0, .06, -.27)); c.location = h + Vector((0, -.02, .02)); c.rotation_euler = (1.35, .2 * math.sin(t * 9), .2); blink_p(p, t, (.5, 1.5)); arm(p, 0, .1, .15, .3)
        for o, t0, dx, v in K: u = t - t0; z = h.z - .03 - 4.0 * u * u * v if u > 0 else -5; o.location = (h.x + dx * (1 + 2 * max(0, u)), h.y - .06 - .15 * max(0, u) * v, max(.008, z)) if u > 0 else (0, 0, -5)
        eyes(rb, 0, 'o', 1, squint=1, look=(-.8, .9), blinks=(.9,)); e = ease(t / D); cam.put(lerp((.35, -1.95, .48), (.28, -1.7, .42), e), lerp((.1, .2, .62), (.14, .2, .50), e), (.1, .2, .6), .004, t)
    return f
def s_press():
    """A sneaker taps the Clean button; the robot lights up."""
    kitchen(); p = person(face='happy', **{**LEO, 'shoes': '#e0322b'}); stand(p); rb = robot(.17); rb['root'].location = (0, 0, 0); p['root'].location = (-.10, .33, 0); p['root'].rotation_euler.z = pi; cr = crumbs(30, 7, .1, -.1, .5); T = sparkles(10, 3, (.3, .05, .35)); cam = Cam(34, 4)
    def f(t, D):
        k = ease((t - .05) / .25) * (1 - ease((t - .55) / .25)); pr = ease((t - .28) / .05) * (1 - ease((t - .5) / .08)); p['legs'][1].rotation_euler = (.95 * k, 0, .0); p['knees'][1].rotation_euler = (-.72 * k, 0, 0); on = t > .36; rb['body'].scale.z = 1 - .08 * pr; eyes(rb, t if on else 0, 'o', 1.15 if on else 1, squint=lerp(.10, 1.1, ease((t - .36) / .12)), blinks=(.8,)); em(rb['btn'], 9 if on else 1); em(rb['glow'], 6 if on else 1.5); rb['body'].location.z = .05 * math.sin(pi * max(0, min(1, (t - .75) / .2))); twinkle(T if on else [(q[0], 9, 0) for q in T], t, 1.5, .5); cam.put(lerp((.32, -.86, .25), (.26, -.78, .22), t / D), (0, .03, .14), (0, -.15, .1), .003, t)
    return f
def s_door():
    """Leo runs out. The door stays open."""
    kitchen(); p = person(face='happy', **{**LEO, 'shoes': '#e0322b'}); rb = robot(.17); rb['root'].location = (.55, .05, 0); cr = crumbs(40, 9, .75, .6, .7); cam = Cam(28)
    def f(t, D):
        y = lerp(.7, 7.6, t / D); dz = walk(p, t, 3.6, .95); p['root'].location = (lerp(.75, 1.15, min(1, t / .5)), y, dz + .05 * abs(math.sin(t * 11))); p['root'].rotation_euler.z = -.08; p['body'].rotation_euler.x = -.14; arm(p, 0, 2.6 + .3 * math.sin(t * 12), .5, .3); arm(p, 1, 2.6 - .3 * math.sin(t * 12), .5, .3); k = ease((t - .7) / .5); rb['root'].rotation_euler.z = lerp(pi - .5, pi + .15, k); drive(rb, t * (t > .7)); eyes(rb, t); cam.put(lerp((.25, -1.5, .52), (.35, -1.25, .42), ease(t / D)), (.86, 1.6, .62), None, .006, t)
    return f
def s_kitchen():
    """Zigzag across the floor: dull tiles turn bright, crumbs vanish."""
    F = kitchen(); ck = checker('floorc', '#fffaf0', '#43b7ae', 2.5, .06, 1.0); pts = []; rows = 8
    for i in range(rows):
        y = -1.15 + i * .34; xs = np.linspace(-.28, 1.08, 30); xs = xs if i % 2 == 0 else xs[::-1]; pts += [(float(x), y) for x in xs]
        if i < rows - 1: pts += [(float(xs[-1]) + (.14 if i % 2 == 0 else -.14) * math.sin(a), y + .17 - .17 * math.cos(a)) for a in np.linspace(.3, pi - .3, 7)]
    T = Trail(pts, .345, ck, z=.004); rb = robot(.17); cr = crumbs(110, 5, .4, -.1, 1.3); cam = Cam(30); S = sparkles(14, 6, (1.2, 1.1, .05))
    def f(t, D):
        k = ease(.06 + .94 * t / (D - .15)) if t < D else 1; q, a = T.put(k); rb['root'].location = (q.x, q.y, 0); rb['root'].rotation_euler.z = a + pi / 2; drive(rb, t, 1.5); eyes(rb, t, squint=.8); n = k * (T.n - 1); twinkle([x for x in S if x[0].location.y < q.y] , t, 1.4, 1.6)
        for c in cr: d = np.hypot(T.P[:int(n) + 2, 0] - c.location.x, T.P[:int(n) + 2, 1] - c.location.y).min(); c.hide_render = bool(d < .18)
        cam.put(lerp((.5, -2.7, 1.45), (.35, -2.2, 1.75), t / D), lerp((.4, -.1, 0), (.4, .25, 0), t / D), None, .01, t)
    return f

# ---------- the wide world ----------
def s_street():
    from hole import street_set
    sky(*DAY, .95); street_set(5, False); sun((.82, 0, .55), 5, '#fff0d4', .01); [box((20, 160, .1), (s * 16.5, 30, .02), mat('lawn', '#62b334', .9, bump=.9, bump_scale=3, vary=.3)) for s in (1, -1)]; c = carm('#e0322b'); c.location = (-3.1, 6.5, 0); c2 = carm('#2f9be0'); c2.location = (3.1, 14, 0); rb = robot(.24); pts = [(.55 * math.sin(y * .5) + .25, y) for y in np.linspace(60, -6, 200)]; T = Trail(pts, .9, mat('shine', '#8fa3b5', .04, coat=1, emit=.05), z=.03); cam = Cam(25)
    def f(t, D):
        y = lerp(-.6, -3.0, t / D); k = (60 - y) / 66; q, a = T.put(k); rb['root'].location = (q.x, q.y, .02); rb['root'].rotation_euler.z = a + pi / 2; drive(rb, t, 1.8); eyes(rb, t, blinks=(.6,)); cam.put((q.x + .42, y - 1.55, .62), (q.x + .05, y + 1.2, .50), None, .02, t * 3)
    return f
def s_state():
    """From an airliner's height: a mown-lawn stripe across farms and towns."""
    sky(*DAY, .95); sun((.75, 0, .6), 5, '#fff0d4', .01); g, nt, p = new_('fields'); N = nt.nodes.new; tc = N('ShaderNodeNewGeometry'); vo = N('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = .012; vo.distance = 'CHEBYCHEV'; nt.links.new(tc.outputs['Position'], vo.inputs['Vector']); s = N('ShaderNodeSeparateColor'); nt.links.new(vo.outputs['Color'], s.inputs[0]); r = N('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements; e[0].color = rgb('#7f9a4a'); e[1].position = .3; e[1].color = rgb('#b79a5e'); [setattr(e.new(q), 'color', rgb(c)) for q, c in ((.5, '#5f8a3e'), (.7, '#9c8f62'), (.85, '#8aa850'))]; nt.links.new(s.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .95; haze(g, rgb('#cfe4f6'), .00022); box((9000, 9000, 1), (0, 2500, -.5), g)
    R = random.Random(3); wh = [mat('tw%d' % i, c, .7) for i, c in enumerate(('#f4ead8', '#e0705a', '#a8c4d0'))]; its = [[], [], []]
    for cx, cy in ((-170, 120), (190, 330), (-60, 520), (120, -60)):
        for _ in range(60): x, y = R.gauss(cx, 38), R.gauss(cy, 34); h = R.uniform(6, 22); its[R.randrange(3)].append(((R.uniform(8, 16), R.uniform(8, 16), h), (x, y, h / 2)))
    [boxes(i, m) for i, m in zip(its, wh)]; tr = Copies(tree((0, 0, 0), 16, None, 2, '#3f7f30')); [tr.add((R.uniform(-420, 420), R.uniform(-150, 1000), 0), R.uniform(0, 6), R.uniform(.8, 1.6)) for _ in range(160)]
    pts = []; rows = 9
    for i in range(rows):
        y = -40 + i * 78; xs = np.linspace(-300, 300, 30); xs = xs if i % 2 == 0 else xs[::-1]; pts += [(float(x), y) for x in xs] + [(float(xs[-1]) + (30 if i % 2 == 0 else -30) * math.sin(a), y + 39 - 39 * math.cos(a)) for a in np.linspace(.3, pi - .3, 7)]
    T = Trail(pts, 70, mat('cleanland', '#8fe0c0', .06, coat=1, emit=.25), z=1.5); rb = robot(40); cam = Cam(26)
    def f(t, D):
        q, a = T.put(.10 + .85 * (t / D)); rb['root'].location = (q.x, q.y, 1); rb['root'].rotation_euler.z = a + pi / 2; eyes(rb, t); cam.put(lerp((60, -430, 330), (20, -560, 620), ease(t / D)), lerp((0, 120, 0), (0, 190, 0), t / D), None, 1.5, t)
    return f
def dune(x, y):
    d = math.hypot(x * .7, y); q = noise.noise(Vector((x * .035, y * .05, 3.1))); a = 1 - abs(math.sin(y * .062 + x * .045 + 2.0 * q - .9)); z = 12.0 * a ** 1.5 * _ss(5, 30, y) * (.75 + .9 * _ss(20, 110, y)) + .5 * noise.noise(Vector((x * .2, y * .2, 0))) * _ss(1, 9, d); return z
def sahara():
    sky('#2f86dc', '#8fc6f2', '#fff0d0', 1.0); sun((1.12, 0, -1.45), 5.6, '#ffdca0', .01); xs = sorted([s * v for v in [.3 * 1.18 ** i for i in range(40)] for s in (1, -1)]); ys = [-8 + .5 * i for i in range(30)] + [7 + .8 * i for i in range(1, 110)]; m, nt, p = new_('sand'); N = nt.nodes.new; g = N('ShaderNodeNewGeometry'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.2, 7, 1); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.0; n.inputs['Detail'].default_value = 3; nt.links.new(g.outputs['Position'], mp.inputs[0]); nt.links.new(mp.outputs[0], n.inputs['Vector']); b = N('ShaderNodeBump'); b.inputs['Strength'].default_value = .55; b.inputs['Distance'].default_value = .06; nt.links.new(n.outputs[0], b.inputs['Height']); nt.links.new(b.outputs[0], p.inputs['Normal']); p.inputs['Base Color'].default_value = rgb('#eeb45c'); p.inputs['Roughness'].default_value = .95; haze(m, rgb('#ffe2b0'), .0022); surface(dune, xs, ys, m)
def s_sahara():
    """Over its shoulder: dunes to the horizon."""
    sahara(); rb = robot(.17); T = Trail([(0, y) for y in np.linspace(-6, 0, 40)], .34, mat('shine', '#cfe6ee', .05, coat=1), z=.03); k = mat('cac', '#4f9a4a', .8); cam = Cam(26)
    def f(t, D):
        y = -.9 + .9 * ease(t / .6); T.put((y + 6) / 6); k = ease((t - .6) / .1) * math.exp(-max(0, t - .6) * 6); rb['root'].location = (-.05, y, .03); rb['root'].rotation_euler.z = pi + .25; rb['body'].rotation_euler.x = .22 * k * math.cos((t - .6) * 24) - .22 * ease((t - .9) / .4); rb['body'].location.z = .15 * ease((t - .9) / .4); eyes(rb, t); e = ease(t / D); cam.put(lerp((.28, -1.55, .42), (.38, -2.0, .55), e), lerp((0, 3, .55), (0, 8, 2.2), e), None, .006, t)
    return f
def s_wind():
    """The wind takes the dust away faster than it can clean."""
    sahara(); rb = robot(.17); bpy.context.scene.cycles.transparent_max_bounces = 5; V = [veil((0, y, z), (sx, sz), '#f2bf72', a, sc, (1, 4.5), lo=lo, detail=2) for y, z, sx, sz, a, sc, lo in ((26, 9, 60, 16, .9, 3.2, .45), (9, 2.2, 22, 5, .85, 3.0, .40), (1.4, .6, 5.5, 2.0, .75, 2.6, .40), (-.7, .2, 2.6, 1.1, .5, 2.0, .44))]; R = random.Random(5); G = mat('sg', '#f6cf8a', .9, emit=.3); P = [(ball(R.uniform(.004, .012), (0, 0, 0), G, seg=6), R.uniform(0, 3), R.uniform(-1.1, 1.2), R.uniform(.03, 1.0), R.uniform(3, 6)) for _ in range(130)]; cam = Cam(32, 9)
    def f(t, D):
        for i, (o, mp, s) in enumerate(V): mp.inputs['Location'].default_value = (-t * (.35 + .18 * i), .04 * math.sin(t * 2), t * .15); s.default_value = (.9, .85, .75, .5)[i] * (.35 + .65 * ease(t / .5))
        for o, x, y, z, v in P: o.location = ((x + v * t) % 3.4 - 1.7, y, z + .05 * math.sin(t * 9 + x * 5))
        k = ease((t - .3) / .5); rb['root'].location = (-.10 + .16 * k + .05 * math.sin(t * 3.1), 0, .03); rb['root'].rotation_euler.z = .25 * math.sin(t * 1.7) - .1; rb['body'].rotation_euler = (.02 * math.sin(t * 21), .10 * k + .035 * math.sin(t * 17), 0); eyes(rb, t, 'o', 1, squint=lerp(1, .38, k), tilt=.3 * k, look=(-.6 * k, 0), blinks=(.9, 2.1)); e = ease(t / D); cam.put(lerp((-.25, -1.25, .30), (-.15, -1.7, .42), e), lerp((.0, .3, .2), (.0, .6, .52), e), (0, -.15, .1), .012, t * 3)
    return f
def s_plume():
    """The dust leaves Africa and crosses the Atlantic to South America."""
    sky('#0a1a40', '#1c3f86', '#3f7fc8', .55); R_ = 2.0; g, o = globe(R_, .35, .5, 14, ocean='#1f78d0'); sun((.55, .15, .2), 4.6, '#fff0d6', .012); A, B = geo(6, 21), geo(-62, -4); R = random.Random(3); pm = soft('#f6c878', .34, .55); bpy.context.scene.cycles.transparent_max_bounces = 24; pr = [Copies(nosh(ball((1, a_, .6), (0, 0, 0), pm, seg=16))) for a_ in (1, .8, .6)]; P = []
    for i in range(520): P.append((pr[i % 3].add((0, 0, 0), R.uniform(0, 6), 1, g), R.random(), R.gauss(0, .055), R.gauss(0, .5), R.uniform(.045, .11), R.uniform(.85, 1.15)))
    lab = mat('lab', '#ffffff', .5, emit=.9)
    def tag(s, lon, lat, sz):
        e = empty(geo(lon, lat) * R_ * 1.13, g); n = geo(lon, lat); up = Vector((0, 0, 1)); z = n; x = up.cross(z).normalized(); y = z.cross(x); e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = Matrix((x, y, z)).transposed().to_quaternion(); nosh(text(s, sz, (0, 0, 0), lab, (0, 0, 0), e, .006)); return e
    l1, l2 = tag('SAHARA', 9, 24, .17), tag('AMAZON', -60, -7, .17); cam = Cam(30); ax = A.cross(B).normalized()
    def f(t, D):
        u0 = ease((t - .2) / 4.6) * 1.12
        for e, a, w, h, s, v in P:
            u = min(1.0 + .04 * math.sin(a * 40), max(0, (u0 - .45 * a) / .62) * v) if t > .2 else 0; n = (A.slerp(B, max(0, min(1, u)))); spread = .10 + .09 * math.sin(pi * min(1, u)); q = (n + ax * (w * (1 + 1.3 * spread * 6) + .05 * math.sin(u * 9 + a * 5))).normalized(); arr = ease(u / .06); fade = 1 - ease((u - .93) / .08); e.location = q * R_ * (1.02 + .07 * math.sin(pi * min(1, u)) + .012 * h); e.scale = (max(.001, s * R_ * .85 * arr * (.25 + .75 * fade)),) * 3
        l1.scale = (max(.001, ease((t - .1) / .2)),) * 3; l2.scale = (max(.001, ease((t - 3.9) / .2)),) * 3; e_ = ease((t - .5) / 3.9); g.rotation_euler.z = math.radians(lerp(-98, -46, e_)); cam.put(lerp((.15, -6.0, 1.7), (0, -6.5, .35), e_), lerp((0, 0, .45), (0, 0, -.05), e_), None, .006, t)
    return f
def jungle():
    """Edge of the rainforest: a clearing in front, a wall of trees, golden dust in the air."""
    sky('#2f86dc', '#a8d8f0', '#fff3cf', .95); sun((.75, 0, .75), 4.6, '#ffe9b8', .015); P = protos(); R = random.Random(7); m = mat('jfloor', '#5f8f34', .95, bump=1, bump_scale=3, vary=.35); surface(lambda x, y: .25 * noise.noise(Vector((x * .5, y * .5, 2))) * _ss(.8, 3, math.hypot(x, y)) + .6 * _ss(3, 12, y), [x * .5 - 10 for x in range(41)], [y * .5 - 4 for y in range(50)], m)
    for i in range(34): s = (-1) ** i; x = s * R.uniform(1.0 + .12 * (i % 7), 7.5); y = R.uniform(3.4, 15); inst(P['palm' if i % 3 else 'tree'][i % 3], (x, y, .3), R.uniform(0, 6), R.uniform(.75, 1.35))
    for i in range(16): inst(P['tree'][i % 3], (-9 + i * 1.25, 16 + 2 * (i % 2), .2), i, 1.9)
    for i in range(70): a = R.uniform(-1.2, 1.2); x = R.uniform(-5, 5); y = R.uniform(1.0, 6); inst(P['fern'][i % 4], (x, y, .05), i, R.uniform(.5, 1.3)) if abs(x) > .7 or y > 2.6 else None
    w, mp = falls_mat('jfall', .07, 1.4, '#58c8e0', .50); em(w, .25, '#a8ecff'); box((2.6, .2, 7), (.3, 13, 3.6), w); G = mat('gold', '#ffd070', .5, emit=5); gm = [(ball(R.uniform(.008, .020), (0, 0, 0), G, seg=8), R.uniform(-1.6, 1.6), R.uniform(-.8, 3), R.uniform(0, 1), R.uniform(.5, 1)) for _ in range(110)]; return P, gm, mp
def motes(gm, t, H=2.6):
    for o, x, y, o_, v in gm: u = (t * .33 * v + o_) % 1; o.location = (x + .22 * math.sin(t * 1.5 + o_ * 20), y, H * (1 - u))
def s_amazon():
    """Dust falls like gold; the forest drinks it and grows."""
    P, gm, mp = jungle(); R = random.Random(2); S = []
    for i in range(16): x = R.uniform(-.85, .85); y = R.uniform(-.3, 1.5); S.append((inst(P['fern'][i % 4], (x, y, 0), i, .01), R.uniform(.35, .75) * (.8 if y < .3 else 1), .2 + .09 * i))
    fl = [mat('fl%d' % i, c, .5, sss=.2) for i, c in enumerate(('#ff4f7e', '#ffd23f', '#ff8a2a'))]; B = []
    for i in range(12):
        g = empty((R.uniform(-.8, .8), R.uniform(-.35, .9), 0)); cyl(.008, .3, (0, 0, .15), mat('stem', '#4a8a2c', .7), parent=g); [ball((.055, .03, .012), (.05 * math.cos(q), .05 * math.sin(q), .31), fl[i % 3], g, rot=(0, -.35, q), seg=12) for q in [2 * pi * j / 6 for j in range(6)]]; ball(.022, (0, 0, .32), mat('fmid', '#fff0a0', .5), g, seg=10); B.append((g, .7 + .11 * i, R.uniform(.7, 1.2)))
    from frozen import bird
    b, ws = bird('#e0322b'); b.scale = (2.2,) * 3; cam = Cam(27, 9)
    def f(t, D):
        motes(gm, t + 1); mp.inputs['Location'].default_value = (0, 0, t * .6)
        for o, s, t0 in S: k = ease((t - t0) / .5); o.scale = (max(.001, s * (k + .12 * math.sin(pi * k))),) * 3
        for o, t0, s in B: k = ease((t - t0) / .35); o.scale = (max(.001, s * (k + .2 * math.sin(pi * k))),) * 3
        b.location = (lerp(-2.2, 2.6, t / D), 2.2, 1.7 + .12 * math.sin(t * 5)); b.rotation_euler = (0, 0, -pi / 2); [setattr(w, 'rotation_euler', (0, s * .8 * math.sin(t * 24), 0)) for w, s in zip(ws, (1, -1))]; e = ease(t / D); cam.put(lerp((.3, -2.4, .55), (-.2, -2.7, 1.0), e), lerp((0, 1, .75), (0, 2, 1.35), e), (0, .3, .5), .008, t)
    return f
def s_letgo():
    """It reaches for the last puff, thinks, and lets it float off."""
    P, gm, mp = jungle(); rb = robot(.17); rb['root'].location = (0, -.55, .02); pf = blob([((0, 0, 0), (.05, .05, .04)), ((.05, .01, .01), (.04,) * 3), ((-.05, 0, .0), (.035,) * 3), ((.01, 0, .035), (.035,) * 3)], .007, 3, 'pf'); pf.data.materials.append(mat('pfm', '#ffcf7a', .9, emit=.9, sss=.4)); area((-.8, -1.8, 1.1), (0, -.5, .1), .8, 12, '#fff0d8'); cam = Cam(36, 5)
    def f(t, D):
        motes(gm, t + 3); mp.inputs['Location'].default_value = (0, 0, t * .6); k = ease((t - .45) / 1.1); x, z = lerp(-.24, .30, k), .26 + .25 * k + .012 * math.sin(t * 5); pf.location = (x, -.72 + .3 * k, z); pf.rotation_euler = (0, t, t * .6); eyes(rb, t if t < .4 else 0, 'o' if t < 1.15 else 'n', 1.1, look=(lerp(-.9, .9, k), .7), blinks=(.35,)); rb['root'].rotation_euler.z = lerp(-.28, .28, k); rb['body'].rotation_euler.x = -.14; rb['body'].location.z = .08; e = ease(t / D); cam.put(lerp((.0, -1.50, .30), (.0, -1.62, .34), e), (0, -.4, .24), (0, -.7, .15), .003, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
