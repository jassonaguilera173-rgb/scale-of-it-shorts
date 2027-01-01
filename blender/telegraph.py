"""Episode: The Night the Sun Powered the Telegraph (Carrington Event, 1859, true story).  Usage: python telegraph.py SHOT OUT_DIR [first] [last] [step] [--draft]
People face +Y at yaw 0. Night skies stay bright with red and green northern lights."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
FPS = 24
SHOTS = {'camp': 3.55, 'glow': 2.45, 'spot': 3.55, 'blast': 4.35, 'race': 4.1, 'cuba': 3.65, 'office': 4.05, 'poles': 1.3, 'shock': 1.75, 'two': 3.9, 'unplug': 1.65, 'talk': 2.5, 'power': 1.8, 'dark': 3.5, 'phone': 4.0, 'cta': 3.9}
FAST = {'poles', 'shock', 'blast'}
M1 = dict(skin='#e8b48c', hair='#6b3a1c', shirt='#c8403a', pants='#4a4038', shoes='#3a2618', style='short')
M2 = dict(skin='#8a5636', hair='#1a1210', shirt='#4a7fb0', pants='#5a4a38', shoes='#2a1c14', style='short')
M3 = dict(skin='#e2a080', hair='#f6f6f6', shirt='#7a9a4a', pants='#3f4450', shoes='#3a2618', style='short')
def miner(i=0, face='happy', b=True):
    k = (M1, M2, M3)[i]; p = person(face=face, **k); lids(p); stand(p); brim(p, ('#8a5a34', '#5a4a3a', '#c8a468')[i]); m = mat('susp', '#3a2a1c', .7); [tube([(s * .085, .118, .05), (s * .09, .132, .28), (s * .10, .085, .50)], .013, m, p['body']) for s in (1, -1)]
    if b: p['beard'] = beard(p['head'], k['hair'], (1.1, .8, 1.5)[i])
    return p
def put(p, x, y, yaw, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw; return p
def glowlight(k=1.0):
    """What the aurora does to the ground: green from behind, red from the front left."""
    return [sun((1.0, 0, .35), .9 * k, '#ff8a8a', .5), sun((1.0, 0, pi - .5), 1.5 * k, '#7dffb4', .5), sun((.2, 0, 0), .7 * k, '#b0a0ff', .6), sun((1.05, 0, -.5), 1.0 * k, '#ffe2c8', .5)]

# ---------- the camp ----------
def campfire(loc=(0, 0, 0)):
    g = empty(loc); R = random.Random(2); st = mat('fst', '#7a7f88', .9, bump=.6, bump_scale=8); [ball((.09, .08, .07), (.34 * math.cos(a), .34 * math.sin(a), .03), st, g, (0, 0, a), 16) for a in np.arange(0, 6.2, .52)]; lg = mat('flog', '#3a261a', .9, bump=.8, bump_scale=10); [cyl(.045, .5, (0, 0, .07), lg, parent=g, rot=(pi / 2 - .15, 0, a)) for a in (.3, 1.4, 2.5)]; fm = [mat('fl%d' % i, c, .5, emit=e) for i, (c, e) in enumerate((('#ff6a1a', 7), ('#ffb52e', 11)))]; F = [(ball((.07, .07, .15), (0, 0, 0), fm[i % 2], g, seg=14), 2 * pi * i / 8) for i in range(8)]; l = pt((0, 0, .45), 60, '#ff9a4a', .2, g)
    def go(t):
        for i, (o, a) in enumerate(F): o.location = (.11 * math.cos(a), .11 * math.sin(a), .17 + .03 * math.sin(t * 13 + i * 2)); o.scale = (1, 1, .7 + .5 * math.sin(t * 15 + i * 1.7) ** 2)
        l.data.energy = 60 + 12 * math.sin(t * 15) + 6 * math.sin(t * 23)
    return go
def pan(eggs=True):
    g = empty(name='pan'); m = mat('iron', '#1c1e22', .4, .6); lathe([(0, 0), (.13, 0), (.155, .035), (.148, .035), (.125, .008), (0, .008)], m, parent=g); cyl(.012, .20, (0, -.235, .03), m, parent=g, rot=(pi / 2, 0, 0))
    if eggs: [(blob([((x, y, .012), (.045, .04, .008)), ((x + .02, y - .015, .012), (.035, .035, .007))], .006, 3, 'egg').data.materials.append(mat('egw', '#ffffff', .35))) or ball((.019, .019, .014), (x, y, .020), mat('egy', '#ffb020', .2, coat=.6), g, seg=14) for x, y in ((-.05, .04), (.055, .03))]; [setattr(o, 'parent', g) for o in bpy.data.objects if o.name.startswith('egg')]; tube([(-.07, -.05, .016), (-.03, -.06, .024), (.02, -.05, .014), (.07, -.06, .022)], .014, mat('bac', '#c8403a', .4), g)
    return g
def tent(loc, yaw, col='#e8dcc0'):
    g = empty(loc); g.rotation_euler.z = yaw; m = mat('canvas', col, .9, bump=.3, bump_scale=12, vary=.1); me = bpy.data.meshes.new('tent'); me.from_pydata([(-1.1, -1.5, 0), (0, -1.5, 1.7), (1.1, -1.5, 0), (-1.1, 1.5, 0), (0, 1.5, 1.7), (1.1, 1.5, 0), (-.5, -1.5, 0), (.5, -1.5, 0)], [], [(0, 1, 4, 3), (1, 2, 5, 4), (3, 4, 5), (0, 6, 1), (7, 2, 1)]); me.materials.append(m); o = bpy.data.objects.new('tent', me); bpy.context.collection.objects.link(o); o.parent = g; cyl(.03, 1.9, (0, -1.52, .9), mat('pole', '#6b4a2c', .8), parent=g); return g
def camp(aur=True):
    stars(k=1.2, glow='#3a1838', base='#08102a'); A = Aurora(k=1.25) ; A.put(0); glowlight(); surface(lambda x, y: .05 * noise.noise(Vector((x, y, 0))) + .010 * max(0, y - 4) ** 1.4, [x * .5 - 12 for x in range(49)], [y * .6 - 5 for y in range(50)], mat('cgr', '#6a7a48', .95, bump=1, bump_scale=4, vary=.35)); mt = mat('mtn', '#4a5a86', .95, bump=1, bump_scale=.15, vary=.2); sn = mat('mtsn', '#dce8ff', .8)
    for x, h, w in ((-62, 34, 42), (-12, 44, 50), (46, 38, 46), (96, 30, 44)): lathe([(0, h), (w * .12, h * .80), (w * .3, h * .5), (w * .6, h * .18), (w, 0)], mt, (x, 150, -6), seg=14); lathe([(0, h + .4), (w * .125, h * .80 + .3), (w * .20, h * .68), (w * .17, h * .70)], sn, (x, 150, -6), seg=14)
    P = Copies(pine()); R = random.Random(5); [P.add((x, y, .010 * max(0, y - 4) ** 1.4 - .1), R.uniform(0, 6), R.uniform(.7, 1.3)) for x, y in [(R.choice((-1, 1)) * R.uniform(3.4, 11), R.uniform(5, 22)) for _ in range(34)]]; tent((-2.1, 4.2, 0), .5); tent((2.5, 5.2, 0), -.5, '#d8c8a8'); return A
def log(loc, yaw=0, l=1.1): g = empty(loc); g.rotation_euler.z = yaw; cyl(.17, l, (0, 0, .15), mat('log', '#6b4a30', .9, bump=1, bump_scale=9), parent=g, rot=(0, pi / 2, 0)); [cyl(.15, .01, (s * l / 2, 0, .15), mat('logend', '#d8b078', .8), parent=g, rot=(0, pi / 2, 0)) for s in (1, -1)]
def s_camp():
    """Miners cooking breakfast. The pan is the star, then the sky behind them."""
    A = camp(); fire = campfire((0, .1, 0)); a, b = miner(0), miner(1); log((-.72, .85, 0), -.5); log((.74, .9, 0), .5); pn = pan(); sp = empty(); cyl(.008, .26, (0, 0, .0), mat('steel', '#c8ccd0', .25, .9), parent=sp); box((.06, .006, .08), (0, 0, -.15), mat('steel', '#c8ccd0', .25, .9), parent=sp); pot = lathe([(0, 0), (.08, 0), (.085, .10), (.055, .17), (.06, .18), (0, .19)], mat('potb', '#3a6fa0', .35, coat=.5), (.42, -.12, .02)); st = soft('#ffffff', .28, .5); S = [(ball(.05, (0, 0, -9), st, seg=14), i / 6) for i in range(6)]; cam = Cam(28)
    for p in (a, b): sit(p)
    def f(t, D):
        A.put(t); fire(t); put(a, -.56, .72, pi + .55, -.52); put(b, .60, .76, pi - .55, -.52); u = abs(math.sin(t * 4)); hold(a, 0, pn, 1.05, .25, -.1, .25, .06 * math.sin(t * 8), .05, -.30); pn.scale = (1.2,) * 3; arm(a, 1, .6, .0, .9); arm(b, 0, .35, .1, 1.0); arm(b, 1, .9 + .2 * math.sin(t * 5), .0, .5); a['head'].rotation_euler = (.14, 0, -.25); b['head'].rotation_euler = (.06 - .22 * ease((t - 2) / .5), 0, .3); blink_p(a, t, (1.0, 2.8)); blink_p(b, t, (.6, 2.2)); bpy.context.view_layer.update(); c = pn.matrix_world.translation
        for o, q in S: v = (t * .5 + q) % 1; o.location = c + Vector((.05 * math.sin(v * 7 + q * 9), 0, .05 + .55 * v)); o.scale = (.5 + 1.6 * v,) * 3 if v < .97 else (.01,) * 3
        e = ease((t - .5) / 2.6); cam.put(lerp((-.22, -1.15, 1.02), (.0, -2.75, .95), e), lerp((-.18, .4, .58), (0, 1.5, 1.22), e), None, .005, t)
    return f
def s_glow():
    """One reads the newspaper by the light of the sky; he stretches as if it is morning."""
    A = camp(); a = miner(2); b = miner(0, 'wow'); pp = empty(); pm = mat('paper', '#f4ecd8', .8); box((.38, .006, .28), (0, 0, 0), pm, parent=pp); ik = mat('ink', '#2a2a2e', .8); text('THE NEWS', .05, (0, -.005, .10), ik, parent=pp, depth=.0005); text('THE NEWS', .05, (0, .005, .10), ik, rot=(pi / 2, 0, pi), parent=pp, depth=.0005); [box((.15, .008, .006), (x, 0, .05 - i * .022), ik, parent=pp) for x in (-.09, .09) for i in range(7)]; pt((-.4, -1.8, 1.9), 42, '#ffe2c8', .4); cam = Cam(24)
    def f(t, D):
        A.put(t + 4); put(a, -.42, .5, pi + .2); put(b, .45, .9, pi - .15); [arm(a, j, 1.0, .0, .62, .30) for j in (0, 1)]; pp.location = (-.42, .14, 1.16); pp.rotation_euler = (-.25, 0, .2); a['head'].rotation_euler = (.02 - .20 * ease((t - 1.1) / .4), 0, 0); k = ease(t / .7); q = .1 * math.sin(t * 3); [arm(b, j, .2 + 2.6 * k, -.35 * k + q * .3, .5 - .2 * k) for j in (0, 1)]; b['head'].rotation_euler = (-.16 * k, .12 * math.sin(t * 2), 0); blink_p(a, t, (.8, 1.9)); blink_p(b, t, (.4, 1.3)); e = ease(t / D); cam.put(lerp((.05, -2.0, .85), (.1, -2.9, .8), e), lerp((0, 1, 1.35), (0, 1, 1.72), e), None, .005, t)
    return f

# ---------- the Sun ----------
def bigsun(r=2.0, loc=(0, 0, 0)):
    g = empty(loc, None, 'sun'); m, nt, p = new_('plasma'); N = nt.nodes.new; L = nt.links.new; tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); L(tc.outputs['Object'], mp.inputs[0]); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 3.2 / r; n.inputs['Detail'].default_value = 8; n.inputs['Distortion'].default_value = 1.4; L(mp.outputs[0], n.inputs['Vector']); c = N('ShaderNodeValToRGB'); L(n.outputs[0], c.inputs[0]); e = c.color_ramp.elements; e[0].position = .33; e[0].color = rgb('#c43a08'); e[1].position = .72; e[1].color = rgb('#ffe07a'); x = e.new(.5); x.color = rgb('#ff8a1e'); L(c.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = 1.5; p.inputs['Base Color'].default_value = (0, 0, 0, 1); ball(r, (0, 0, 0), m, g, seg=96); gl = soft('#ff8a2a', .30, 2.0); [ball(r * k, (0, 0, 0), gl, g, seg=64) for k in (1.05, 1.14)]
    return g, mp
class Loop_:
    """Arch of hot gas on the Sun's rim."""
    def __init__(s, g, a, w, h, r, m, R_): s.o = tube([((R_ + h * math.sin(pi * u) - .05) * math.sin(a + w * (u - .5)), -.15, (R_ + h * math.sin(pi * u) - .05) * math.cos(a + w * (u - .5))) for u in np.linspace(0, 1, 15)], r, m, g, None)
def s_spot():
    """A quiet Sun turning; a dark spot starts to spit loops of fire."""
    stars(k=.8); g, mp = bigsun(2.0); lm = mat('loop', '#ffb040', .5, emit=6); Ls = [Loop_(g, a, w, h, r, lm, 2.0).o for a, w, h, r in ((.28, .22, .42, .028), (.34, .30, .62, .022), (.22, .16, .25, .030), (-.6, .2, .25, .02), (.30, .38, .85, .016))]; dk = mat('spotd', '#3a0f02', .9, emit=.05); pe = mat('spotp', '#b03a08', .9, emit=.5); 
    for a, el, q in ((.30, .25, .16), (.52, .30, .09), (.16, .34, .07), (-.45, .1, .08)): v = Vector((math.sin(a) * math.cos(el), -math.sqrt(max(.02, 1 - (math.sin(a) * math.cos(el)) ** 2 - math.sin(el + .55) ** 2)), math.sin(el + .55))).normalized(); [setattr(o, 'rotation_mode', 'QUATERNION') or setattr(o, 'rotation_quaternion', v.to_track_quat('Z', 'Y')) for o in (ball((q * 1.6, q * 1.3, .012), v * 2.0, pe, g, seg=24), ball((q, q * .8, .02), v * 2.0, dk, g, seg=24))]
    cam = Cam(34)
    def f(t, D):
        mp.inputs['Location'].default_value = (.05 * t, 0, .12 * t); [setattr(o, 'scale', (1, 1, 1 + .05 * math.sin(t * 5 + i) + .25 * ease((t - 2.2) / 1.2) * (i != 3))) for i, o in enumerate(Ls)]; e = ease(t / D); cam.put(lerp((.3, -9.5, .9), (.5, -5.0, 1.9), e), lerp((0, 0, .2), (.4, 0, 1.75), e), None, .006 + .02 * ease((t - 2.4) / 1), t * 2)
    return f
def puffs(n, seed, m, lo=.10, hi=.34): R = random.Random(seed); return [(ball(R.uniform(lo, hi), (0, 0, -99), m[i % len(m)], seg=20), R.gauss(0, 1), R.gauss(0, 1), R.random(), R.uniform(.5, 1)) for i in range(n)]
def s_blast():
    """Eruption: a flash, then a bubble of glowing gas tears away towards us."""
    stars(k=.8); g, mp = bigsun(2.2, (-.9, 0, -1.9)); g.rotation_euler.z = .4; M = [soft('#ff7a1e', .42, 2.2), soft('#ffc04a', .40, 3.2), soft('#ff4a3a', .36, 1.8)]; P = puffs(110, 4, M); fl = ball(.5, (0, 0, 0), soft('#fff4c8', .9, 14), seg=32); lm = mat('loop', '#ffd060', .5, emit=8); T = [tube([(.0, 0, 0), (-.25 - .1 * i, 0, .5), (-.05, 0, .98 + .1 * i), (.35 + .1 * i, 0, .55), (.22, 0, 0)], .016, lm) for i in range(4)]; R = random.Random(8); dm = mat('pdot', '#ffe9a0', .5, emit=9); Q = Copies(ball(.016, (0, 0, 0), dm, seg=8)); I = [(Q.add((0, 0, -99)), R.gauss(0, 1), R.gauss(0, 1), R.uniform(.5, 1.3)) for _ in range(170)]; o0 = Vector((.15, -.9, -.15)); d = Vector((.62, -.50, .80)).normalized(); s1 = Vector((1, 0, -.6)).normalized(); s2 = d.cross(s1); cam = Cam(33)
    def f(t, D):
        u = max(0, t - .35); mp.inputs['Location'].default_value = (.05 * t, 0, .2 * t); k = ease(t / .35) * (1 - .8 * ease((t - .45) / .8)); fl.location = o0; fl.scale = (.1 + 2.2 * k,) * 3; r = 2.1 * (1 - math.exp(-u * .9)) + .25 * u
        for o, a, b, c, w in P: n = math.hypot(a, b) + .01; h = min(1.1, n) / n; q = .18 + .62 * r * .5; o.location = o0 + d * r * (.55 + .5 * c) + (s1 * a + s2 * b) * h * q * (.45 + .6 * c) if u > 0 else (0, 0, -99); o.scale = (min(1.9, .25 + 1.1 * u) * w,) * 3
        for o, a, b, w in I: o.location = o0 + d * r * 1.25 * w + (s1 * a + s2 * b) * .42 * r * w if u > 0 else (0, 0, -99)
        for i, o in enumerate(T): o.location = o0 + d * r * (.15 + .12 * i); o.scale = (.6 + .75 * r,) * 3; o.rotation_euler = (0, .55, -.2)
        cam.put(lerp((.3, -7.2, .9), (.9, -8.8, 1.6), ease(t / D)), lerp((-.2, 0, -.3), (.45, 0, .55), ease(t / D)), None, .05 * math.exp(-u) * (t > .3) + .005, t * 5)
    return f
def s_race():
    """The cloud reaches Earth and squeezes its magnetic field; the poles light up."""
    stars(k=1.0); g, o = globe(.72, .3, .5, 10); g.location = (.0, 0, .75); faceto(g, -80, 38); sun((.9, 0, -.9), 3.8, '#ffe0b0', .02); sun((.9, 0, 2.2), .7, '#6f9aff', .1); ms = soft('#7fc4ff', .5, 1.5); fm = mat('field', '#5fc8ff', .5, emit=1.6); F = empty((0, 0, .75)); 
    for a in np.linspace(0, pi, 6, endpoint=False):
        for L_ in (1.5, 2.0):
            for s in (1, -1): th = np.linspace(.18 + .45 / L_, pi - .18 - .45 / L_, 22); tube([(s * .72 * L_ * math.sin(q) ** 3 * math.cos(a), .72 * L_ * math.sin(q) ** 3 * math.sin(a), .72 * L_ * math.sin(q) ** 2 * math.cos(q)) for q in th], .007, fm, F)
    M = [soft('#ff7a1e', .17, 1.5), soft('#ffc04a', .14, 2.0), soft('#ff4a3a', .16, 1.3)]; P = [(o_, max(-1.2, min(1.2, a)), max(-1.2, min(1.2, b)), c, w) for o_, a, b, c, w in puffs(300, 6, M, .22, .46)]; au = mat('ring', '#4dffa0', .5, emit=6); ar = mat('ring2', '#ff4a6a', .5, emit=4); pole = empty((0, 0, .75)); rings = [_torus(.72 * math.sin(a) , .022, (0, 0, .72 * math.cos(a) + .01), m, pole) for a, m in ((.42, au), (.50, au), (.60, ar))]; cam = Cam(32)
    def f(t, D):
        fr = lerp(-6.2, 1.9, ease(t / 3.2)); faceto(g, -80 + 3 * t, 30); pole.rotation_euler = (.52, 0, 0); F.rotation_euler = (.35, 0, .2 * t); hit = ease((t - 2.1) / .5); F.scale = (1 - .16 * hit + .02 * math.sin(t * 24) * hit,) * 3; em(fm, 1.6 + 4 * hit)
        # the field pushes the gas aside
        for o_, a, b, c, w in P:
            x = fr - 2.8 * c; y, z = a * .75, b * .95; d = math.sqrt(x * x + y * y + z * z) + 1e-3; rr = 1.28
            if d < rr: x, y, z = (v * rr / d for v in (x, y, z))
            o_.location = (x, y, z + .75); o_.scale = (w * (1 + .1 * math.sin(t * 5 + a * 9)),) * 3
        [setattr(r_, 'scale', (max(.001, hit) * (1 + .03 * math.sin(t * 11 + i)),) * 2 + (1 + 1.5 * hit,)) for i, r_ in enumerate(rings)]; cam.put(lerp((-.7, -7.4, 1.1), (.0, -5.9, 1.25), ease(t / D)), lerp((-.9, 0, .7), (0, 0, .78), ease(t / D)), None, .004 + .03 * hit * (1 - ease((t - 2.8) / .5)), t * 5)
    return f

# ---------- Cuba ----------
def s_cuba():
    """A red sky over a palm beach."""
    stars(k=1.1, glow='#5a1430', base='#0a1028'); A = Aurora(k=1.5, low='#ff6a4a', high='#ff2a6a'); sea = Sea(.07, '#3a5a9a', '#1a1f4a'); [sun((1.05, 0, pi - .2), 1.9, '#ff8a86', .4), sun((.9, 0, .4), 1.0, '#ffc0a0', .4)]; surface(lambda x, y: .35 - .075 * (y + 1) - .012 * max(0, y + 1) ** 2 + .03 * noise.noise(Vector((x * .8, y, 0))), [x * .4 - 10 for x in range(51)], [y * .3 - 5 for y in range(40)], mat('sand', '#e8c890', .95, bump=.5, bump_scale=14, vary=.15)); P = protos(); pm = P['palm']; [inst(pm[i % 3], (x, y, .1), a, s) for i, (x, y, a, s) in enumerate(((-2.0, 2.2, .2, 1.0), (2.5, 3.2, 2.9, 1.1), (-3.2, 4.6, 1.0, 1.2), (3.6, 1.6, 2.2, .9)))]; bt = boat('#2fa89a', 2.6); p = person(face='wow', skin='#a86a42', hair='#1a1210', shirt='#ffffff', pants='#c8b080', shoes='#a86a42', style='short', scale=.95); lids(p); stand(p); brim(p, '#e8cf8a', '#c0403a', .31); k = person(face='wow', skin='#a86a42', hair='#1a1210', shirt='#ffd23a', pants='#3a6fa0', shoes='#a86a42', style='messy', scale=.62, head=1.45); lids(k); stand(k); bg = person(face='happy', skin='#a86a42', shirt='#e0e0e0'); bg['root'].location.z = -50; cam = Cam(25)
    def f(t, D):
        A.put(t + 2); sea.put(t, .2); put(p, -.38, .3, .15, .24); put(k, .34, .25, -.1, .25); q = ease((t - .5) / .4); arm(k, 0, .1 + 2.2 * q, -.1, .15); arm(p, 1, .1, .1, .2); arm(p, 0, .1, .1, .2); [x['head'].__setattr__('rotation_euler', (-.22, 0, .25 * math.sin(t * 1.5 + i))) for i, x in enumerate((p, k))]; bt.location = (.9, 9.5, .05 + .06 * math.sin(t * 2)); bt.rotation_euler = (.03 * math.sin(t * 1.7), .04 * math.sin(t * 2.1), .5); e = ease(t / D); cam.put(lerp((.0, -2.7, 1.25), (.0, -3.3, 1.15), e), lerp((0, 1, 1.45), (0, 1, 1.75), e), None, .006, t)
    return f

# ---------- telegraph offices ----------
OP1 = dict(skin='#f0c9a4', hair='#5a3018', shirt='#ffffff', pants='#3f4450', shoes='#2a1c14', style='short', stache='#5a3018')
OP2 = dict(skin='#8a5636', hair='#1a1210', shirt='#dfe8f4', pants='#5a4030', shoes='#2a1c14', style='short', glasses=True)
def oper(i=0, face='happy'):
    p = person(face=face, **(OP1, OP2)[i]); lids(p); stand(p); v = mat('vest%d' % i, ('#2f5a8a', '#8a3a3a')[i], .85, sheen=.4); b = blob([((s * .095, .01, z), (.080, .118, .12)) for s in (1, -1) for z in (.14, .26, .38)], .013, 5, 'vest'); b.data.materials.append(v); b.parent = p['body']; b.scale = (1.06, 1.04, 1); box((.07, .012, .035), (0, .128, .50), mat('bow', '#c0302a', .6), parent=p['body'], bevel=.008); vz = mat('visor', '#3fb56a', .1, coat=1); ball((.19, .19, .03), (0, .06, .245), vz, p['head']); return p
def key_(parent):
    """Brass telegraph key. Returns the lever."""
    br = mat('brass', '#e0b050', .2, .95); box((.20, .13, .02), (0, 0, .01), mat('kbase', '#4a2a18', .35, coat=.5), parent=parent, bevel=.005); [cyl(.008, .05, (.0, s * .03, .045), br, parent=parent) for s in (1, -1)]; lv = empty((0, 0, .06), parent); box((.17, .014, .010), (0, 0, 0), br, parent=lv, bevel=.003); cyl(.022, .018, (.085, 0, .012), mat('kknob', '#1a1a1c', .2, coat=.8), parent=lv); cyl(.006, .03, (-.07, 0, -.012), br, parent=lv); cyl(.015, .03, (-.07, 0, .03), br, parent=parent); return lv
def sounder(parent):
    br = mat('brass', '#e0b050', .2, .95); cu = mat('coil', '#c8502a', .35, .6, bump=.9, bump_scale=70); box((.20, .13, .02), (0, 0, .01), mat('kbase', '#4a2a18', .35, coat=.5), parent=parent, bevel=.005); [cyl(.028, .07, (x, 0, .055), cu, parent=parent) for x in (-.03, .035)]; a = empty((-.08, 0, .11), parent); box((.18, .02, .010), (.08, 0, 0), br, parent=a, bevel=.003); [cyl(.007, .10, (x, 0, .06), br, parent=parent) for x in (-.08, .09)]; return a
def jar(loc, parent=None):
    """Glass battery jar with blue liquid."""
    g = empty(loc, parent, 'jar'); lathe([(0, 0), (.07, 0), (.072, .16), (.066, .16), (.064, .006), (0, .006)], glass('jgl', '#eafaff', 1.2), parent=g, seg=40); cyl(.060, .11, (0, 0, .063), mat('blue', '#2a8fe8', .1, coat=.6, emit=.35), parent=g); cyl(.026, .17, (0, 0, .10), mat('zinc', '#a8b0b8', .4, .8), parent=g); _torus(.05, .006, (0, 0, .13), mat('copr', '#d8703a', .3, .9), g); return g
def office(ox=0, sign=None, wall='#8fb8a8', seed=0, jars=True, wallw=2.6, top=3.0, front=-1.8, lamp=(-.3, -.9, 1.9, 26)):
    """Small 1859 telegraph office, open towards -Y, desk at y = 0. The operator sits behind it facing us."""
    g = empty((ox, 0, 0)); W = mat('owall' + wall, wall, .9, vary=.06); wd = mat('owood', '#7a4a2a', .45, coat=.3, bump=.3, bump_scale=8, vary=.2); hw = wallw / 2; [box(s, l, W, parent=g) for s, l in (((hw - .42, .1, top), (-(hw + .42) / 2, 1.5, top / 2)), ((hw - .42, .1, top), ((hw + .42) / 2, 1.5, top / 2)), ((.84, .1, 1.35), (0, 1.5, .67))) + ((((.84, .1, .55), (0, 1.5, 2.75)),) if top > 2.8 else ())]; box((wallw, .06, .75), (0, 1.47, .37), wd, parent=g); box((wallw, 1.8 - front, .1), (0, (1.8 + front) / 2, -.05), mat('ofl', '#9a6a40', .45, coat=.3, bump=.2, bump_scale=5, vary=.2), parent=g); wt = mat('owin', '#f4ead4', .5); [box(s, l, wt, parent=g, bevel=.008) for s, l in (((.94, .14, .07), (0, 1.46, 1.35)), ((.94, .14, .07), (0, 1.46, 2.48)), ((.07, .14, 1.2), (-.45, 1.46, 1.91)), ((.07, .14, 1.2), (.45, 1.46, 1.91)), ((.03, .1, 1.1), (0, 1.48, 1.91)), ((.86, .1, .03), (0, 1.48, 1.95))) if top > 2.8 or l[2] < 1.4]
    box((1.5, .7, .05), (0, 0, .76), wd, parent=g, bevel=.012); [box((.07, .07, .74), (x, y, .37), wd, parent=g) for x in (-.68, .68) for y in (-.28, .28)]; box((1.4, .03, .22), (0, -.30, .63), wd, parent=g, bevel=.01); kg = empty((-.05, -.10, .785), g); kg.scale = (1.5,) * 3; kg.rotation_euler.z = .0; sg = empty((.38, -.05, .785), g); sg.scale = (1.5,) * 3; lv, sa = key_(kg), sounder(sg); J = [jar((-.62 + i * .17, .02 - .12 * (i % 2), .785), g) for i in range(3)] if jars else []; cw = mat('cwire', '#2a1c14', .6); wr = mat('hotw', '#d8703a', .35, .6, emit=0)
    wires = [tube([(.38, -.02, .84), (.58, .25, .90), (.66, .9, 1.25), (.60, 1.40, min(2.0, top - .2)), (.60, 1.43, top - .03)], .010, wr, g), tube([(-.12, -.02, .83), (.1, .12, .80), (.30, .05, .83)], .009, wr, g)]; bl = tube([(-.28, .0, .94), (-.24, .03, 1.00), (-.18, .0, .90), (-.13, -.05, .84)], .009, cw, g) if jars else None
    if sign: box((.98, .03, .22), (0, 1.42, 2.72), mat('sgn', '#2a1c14', .5), parent=g, bevel=.01); text(sign, .15, (0, 1.40, 2.72), mat('sgt', '#ffd98a', .4, emit=.5), parent=g, depth=.003)
    lmp = empty((.62, .15, .785), g); lathe([(0, 0), (.05, 0), (.02, .03), (.045, .07), (.02, .11)], mat('brass', '#e0b050', .2, .95), parent=lmp, seg=32); ball((.016, .016, .035), (0, 0, .15), mat('flm', '#ffd070', .3, emit=14), lmp, seg=12); lathe([(.03, .11), (.045, .16), (.025, .28)], glass('lgl', '#fff4dc', 1.1), parent=lmp, seg=32); pt((.62, .0, 1.05), 11, '#ffc070', .12, g); pt(lamp[:3], lamp[3], '#ffe0b8', .35, g); R = random.Random(seed); [box((.16, .22, .003), (R.uniform(.05, .2), R.uniform(-.2, .0), .788 + i * .003), mat('paper', '#f4ecd8', .8), (0, 0, R.uniform(-.5, .5)), g) for i in range(4)]; cl = empty((-.85, 1.42, 2.1), g); cyl(.17, .05, (0, 0, 0), wd, parent=cl, rot=(pi / 2, 0, 0)); cyl(.145, .055, (0, -.002, 0), mat('cface', '#fffaf0', .5), parent=cl, rot=(pi / 2, 0, 0)); hd = [empty((0, -.034, 0), cl) for _ in (0, 1)]; [box((.012, .004, l), (0, 0, l / 2), mat('ink', '#2a2a2e', .8), parent=h_) for h_, l in zip(hd, (.08, .12))]; hd[0].rotation_euler.y = .55
    st = empty((0, .55, 0), g); cyl(.19, .05, (0, 0, .47), wd, parent=st); cyl(.04, .46, (0, 0, .23), wd, parent=st)
    return dict(g=g, lever=lv, arm=sa, jars=J, wires=wires, hot=wr, batt=bl, hands=hd)
def seat(p, x, yaw=pi, face_y=.50): sit(p, .1); put(p, x, face_y, yaw, -.33)
def clicks(o, t, on=True, seed=0):
    k = on and math.sin(t * 31 + seed) + .7 * math.sin(t * 19.3 + seed * 2) > .1; o['lever'].rotation_euler.y = .10 if k else -.02; o['arm'].rotation_euler.y = .10 if k else -.06; return k
def nightout(k=1.0): stars(k=1.1, glow='#3a1838', base='#08102a'); A = Aurora(k=1.5 * k); A.put(0); return A
def sheets(n, seed=3): R = random.Random(seed); m = mat('paper', '#f4ecd8', .8); return [(box((.15, .21, .002), (0, 0, -9), m), R.uniform(-.7, .7), R.uniform(-.5, .5), R.uniform(0, 6), R.uniform(.5, 1.1), R.uniform(0, .5)) for _ in range(n)]
def s_office():
    """The key clicks by itself and the whole office goes mad."""
    A = nightout(); o = office(0, 'TELEGRAPH'); p = oper(0, 'wow'); S = sheets(16); z = [zap(mat('zapm', '#bfe8ff', .3, emit=14), r=.006) for _ in range(3)]; zl = pt((.1, -.2, 1.1), 0, '#9fdcff', .1); cam = Cam(27)
    def f(t, D):
        A.put(t + 1); seat(p, 0); bk = ease((t - .5) / .25); p['body'].rotation_euler.x = -.05 - .12 * bk; u = math.sin(t * 9); [arm(p, j, lerp(.95, 2.1, bk) + .15 * bk * math.sin(t * 13 + j * 2), lerp(.05, .25, bk), lerp(.5, .9, bk), .1) for j in (0, 1)]; p['head'].rotation_euler = (.05, 0, .35 * math.sin(t * 5) * bk); blink_p(p, t, (.3, 1.9, 3.2)); k = clicks(o, t * 1.5); o['hands'][1].rotation_euler.y = t * 9; sp = k and t > .5; zl.data.energy = 22 * sp; s = int(t * 24)
        for i, q in enumerate(z): q(*(((-.02, -.10, .90), (-.02 + .22 * math.sin(s * 2.1 + i * 2), -.16, .98 + .16 * math.cos(s * 1.7 + i)), s * 7 + i, .25) if sp and (s + i) % 3 else (None,)))
        for b, x, y, a, v, t0 in S: w = t - .5 - t0; b.location = (x * (1 + .4 * w), y * .5 - .05, .85 + 2.1 * v * w - 1.1 * w * w) if w > 0 and .85 + 2.1 * v * w - 1.1 * w * w > .02 else (x * 1.8, y - .6, -9); b.rotation_euler = (a + w * 4, a * 2 + w * 3, a)
        e = ease(t / D); cam.put(lerp((.25, -2.1, 1.35), (.0, -2.9, 1.32), e), lerp((.0, 0, 1.05), (0, .5, 1.38), e), None, .010, t * 2)
    return f
def polerow(n=7, gap=7, x=1.0):
    wd = mat('tpole', '#6b4a30', .9, bump=.8, bump_scale=8); gl = mat('insul', '#5fd0c8', .08, coat=1, emit=.15); w = mat('twire', '#c8703a', .35, .6, emit=0)
    for i in range(n): y = 3 + i * gap; cyl(.10, 5.2, (x, y, 2.6), wd, .07); box((1.5, .10, .12), (x, y, 4.75), wd, bevel=.01); [ball((.055, .055, .08), (x + q, y, 4.88), gl, seg=16) for q in (-.62, .62)]
    for q in (-.62, .62): P = [(x + q, -6, 4.9)] + [(x + q, 3 + (i - 1 + u) * gap, 4.92 - .55 * 4 * u * (1 - u) * 1.0) for i in range(n) for u in np.linspace(0, .92, 7)]; tube(P, .016, w)
    return w
def prairie(): A = nightout(1.1); glowlight(1.1); surface(lambda x, y: .12 * noise.noise(Vector((x * .2, y * .2, 0))), [x * 1.2 - 30 for x in range(51)], [y * 1.6 - 8 for y in range(60)], mat('pgr', '#6f8048', .95, bump=1, bump_scale=3, vary=.35)); m = mat('phill', '#33406a', .95); [ball((70, 24, r), (x, 170, -5), m, seg=32) for x, r in ((-80, 18), (10, 13), (90, 20))]; return A
def s_poles():
    A = prairie(); w = polerow(); z = [zap(mat('zapm', '#bfe8ff', .3, emit=16), 8, .018) for _ in range(6)]; l = pt((1, 2.4, 5.0), 0, '#9fdcff', .2); R = random.Random(3); m = mat('sprk', '#ffd070', .3, emit=14); S = [(ball(R.uniform(.012, .03), (0, 0, -9), m, seg=8), R.choice((-.62, .62)), R.uniform(-1, 1), R.uniform(.2, 1), R.uniform(0, .9), R.randrange(2)) for _ in range(90)]; cam = Cam(24)
    def f(t, D):
        A.put(t + 3); s = int(t * 24); on = (s % 7) < 4; l.data.energy = 260 * on
        for i, q in enumerate(z): y = 3 + 7 * (i // 3); x = 1 + (-.62, .62, -.62)[i % 3]; q(*(((x, y, 4.9), (x + .8 * math.sin(s * 2.3 + i), y - .2, 4.9 + .8 * math.cos(s * 1.9 + i * 2)), s * 5 + i, .22) if on and (s + i) % 4 else (None,)))
        for o, x, a, v, t0, j in S: u = t - t0 * .9; o.location = (1 + x + 1.3 * a * u, 3 + 7 * j - .6 * v * u, 4.9 + 1.6 * v * u - 4.9 * u * u) if 0 < u < .95 else (0, 0, -9)
        cam.put(lerp((-.6, -2.2, 1.5), (-.5, -1.6, 1.6), t / D), (.75, 4, 4.0), None, .03, t * 5)
    return f
def s_shock():
    """Zap! Hair on end."""
    A = nightout(); o = office(0, None); p = oper(0, 'wow'); sp = empty((0, 0, .27), p['head']); hm = mat('hair', '#5a3018', .6); R = random.Random(2); [cyl(.030, .20, Vector((math.sin(a) * math.cos(b), math.cos(a) * math.cos(b) * .8, math.sin(b))) * .15, hm, .002, sp, Vector((math.sin(a) * math.cos(b), math.cos(a) * math.cos(b) * .8, math.sin(b))).to_track_quat('Z', 'Y').to_euler()) for a in np.arange(0, 6.2, .52) for b in (.25, .75, 1.25)]; z = [zap(mat('zapm', '#bfe8ff', .3, emit=14), 8, .007) for _ in range(5)]; l = pt((0, -.1, 1.15), 0, '#9fdcff', .1); st = soft('#d8d8e0', .45, .2); S = [(ball(.07, (0, 0, -9), st, seg=14), R.uniform(-.12, .12), i * .06) for i in range(9)]; cam = Cam(32)
    def f(t, D):
        A.put(t + 5); seat(p, 0); k = .22 < t < .85; s = int(t * 24); a_ = ease((t - .0) / .2); arm(p, 0, 1.05, -.05, .45, .2); arm(p, 1, 1.05, -.05, .45, .2); j = .02 * k; p['root'].location.x = j * math.sin(s * 2.4); p['body'].rotation_euler.x = -.14 * ease((t - .2) / .1); 
        if t > .9: [arm(p, i, 1.0, .1, .8 + .1 * math.sin(t * 9), .1) for i in (0, 1)]
        sp.scale = (max(.001, ease((t - .24) / .08)),) * 3; l.data.energy = 60 * (k and s % 2); clicks(o, t, k); bpy.context.view_layer.update(); H = [p['elbows'][i].matrix_world @ Vector((0, 0, -.28)) for i in (0, 1)]
        for i, q in enumerate(z): q(*(((-.02, -.1, .9), H[i % 2] + Vector((R.uniform(-.1, .1), 0, R.uniform(-.05, .25))), s * 5 + i, .25) if k and (s + i) % 3 else (None,)))
        for o_, x, t0 in S: u = t - .8 - t0; o_.location = (x + .06 * math.sin(u * 6 + x * 40), .42, 1.55 + .6 * u) if u > 0 else (0, 0, -9); o_.scale = (.5 + 1.2 * max(0, u),) * 3
        p['head'].rotation_euler = (0, .05 * math.sin(s * 2) * k, 0); blink_p(p, t, (1.05, 1.3)); cam.put((0, -1.85, 1.30), (0, .3, 1.20), None, .03 * k + .003, t * 9)
    return f
UP = 1.76
def duo():
    """Two offices stacked like a doll's house: Boston above, Portland below, one wire between them."""
    A = nightout(); a = office(0, None, '#8fb8a8', 1, True, 2.3, 1.72, -.42, (-.2, -1.0, 1.35, 34)); b = office(0, None, '#d8a888', 4, True, 2.3, 1.72, -.42, (-.2, -1.0, 1.35, 34)); a['g'].location.z = UP; sl = mat('slab', '#f4ead4', .7); [box((2.5, 2.0, .08), (0, .58, z), sl) for z in (UP - .04, 2 * UP)]; box((2.5, 2.0, .5), (0, .58, -.30), mat('stone', '#6a6f80', .8, bump=.5, bump_scale=5)); box((2.7, 2.2, .12), (0, .58, 2 * UP + .10), mat('roofd', '#7a3a34', .8), bevel=.02); [box((.08, 2.0, 2 * UP), (x, .58, UP), sl) for x in (-1.2, 1.2)]; box((60, 30, .3), (0, 13, -.55), mat('dgr', '#4f7a48', .95, bump=1, bump_scale=3, vary=.3)); box((60, .1, 3), (0, -1.0, -2.2), mat('dgr', '#4f7a48', .95)); sun((1.0, 0, .4), .9, '#b8ffd8', .5); w = mat('linew', '#5a3a28', .5); P = [(.52, -.33, UP + .83), (.84, -.36, UP + .76), (.84, -.40, UP + .3), (.84, -.40, 1.2), (.84, -.36, .76), (.52, -.33, .83)]; tube(P, .013, w)
    for z, n in ((UP, 'BOSTON'), (0, 'PORTLAND')): box((.86, .02, .17), (-.05, -.335, z + .62), mat('sgn', '#2a1c14', .5), bevel=.01); text(n, .125, (-.05, -.348, z + .62), mat('sgt', '#ffd98a', .4, emit=.8), depth=.003)
    def along(u): u = max(0, min(.999, u)) * (len(P) - 1); i = int(u); return Vector(P[i]).lerp(Vector(P[i + 1]), u - i)
    return A, a, b, w, along
def s_two():
    """Same idea at both ends of the line."""
    A, a, b, w_, along = duo(); p, q = oper(0), oper(1); cam = Cam(52); bl = empty((-.42, .3, UP + 1.36)); ball(.075, (0, 0, .06), mat('bulbm', '#ffe890', .2, emit=8), bl); cyl(.034, .05, (0, 0, -.02), mat('bs', '#c8ccd0', .3, .9), parent=bl); wm = mat('pulse', '#8fe8ff', .3, emit=14); P = [ball(.030, (0, 0, -9), wm, seg=14) for _ in range(5)]
    def f(t, D):
        A.put(t + 2); seat(p, 0); seat(q, 0); p['root'].location.z += UP; [arm(z, j, 1.0, .05, .55, .1) for z in (p, q) for j in (0, 1)]; u = ease((t - 1.6) / .3); arm(p, 1, lerp(1.0, 2.3, u), lerp(.05, -.3, u), lerp(.55, .3, u)); v = ease((t - 2.9) / .3); n = .18 * math.sin((t - 2.9) * 11) * (t > 2.9); arm(q, 1, lerp(1.0, 2.0, v), .1, lerp(.55, .8, v)); p['head'].rotation_euler = (.05, 0, .2 * math.sin(t * 2)); q['head'].rotation_euler = (.05 + n * v, 0, -.2 * math.sin(t * 2.3)); clicks(a, t, t < 1.6 or t > 2); clicks(b, t, t > 2.1, 2); k = ease((t - 1.65) / .15); bl.scale = (max(.001, k * (1 + .2 * math.sin(pi * k))),) * 3; blink_p(p, t, (.9, 2.3, 3.5)); blink_p(q, t, (1.4, 2.9))
        for i, o in enumerate(P): w = (t * .9 + i / 5) % 1; o.location = along(w) if t > 1.9 else (0, 0, -9)
        e = ease(t / D); cam.put(lerp((.0, -6.2, UP + .55), (.0, -7.6, UP - .12), e), lerp((0, 0, UP + .72), (0, 0, UP - .12), e), None, .004, t)
    return f
def s_unplug():
    """A hand pulls the wire off the battery."""
    A = nightout(); o = office(0, None); p = oper(0); J = o['jars']; w = mat('cwire2', '#e0322b', .4); pl = empty(); cyl(.014, .05, (0, 0, .02), w, parent=pl); cyl(.006, .03, (0, 0, -.015), mat('brass', '#e0b050', .2, .95), parent=pl); z = zap(mat('zapm', '#bfe8ff', .3, emit=14), 6, .004); cu = bpy.data.curves.new('lead', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .009; sp = cu.splines.new('BEZIER'); sp.bezier_points.add(1); cu.materials.append(w); lo = bpy.data.objects.new('lead', cu); bpy.context.collection.objects.link(lo); o['batt'].hide_render = True; cam = Cam(38, 7)
    def f(t, D):
        A.put(t); seat(p, -.12); k = ease((t - .45) / .25); tip = Vector((-.28, .02, .95)) + Vector((.13, -.05, .24)) * k; pl.location = tip; pl.rotation_euler = (0, .5 * k, 0); up = .98 + .30 * k; arm(p, 1, up, .0, .40, .05); arm(p, 0, .8, .1, .7); bpy.context.view_layer.update(); H = p['elbows'][1].matrix_world @ Vector((0, .0, -.27)); pl.location = H + Vector((.0, -.03, -.01)); tip = pl.location; a_, b_ = sp.bezier_points; a_.co = tip + Vector((0, 0, .04)); a_.handle_left = a_.handle_right = tip + Vector((.05, -.05, .20)); b_.co = (-.12, -.10, .83); b_.handle_left = b_.handle_right = (-.14, -.08, 1.0); s = int(t * 24); z(*((tip, (-.28, .02, .95), s, .2) if .45 < t < .8 and s % 2 else (None,))); p['head'].rotation_euler = (.22, 0, .1); blink_p(p, t, (1.1,)); cam.put(lerp((-.55, -1.25, 1.22), (-.30, -1.45, 1.30), ease(t / D)), lerp((-.30, .0, .95), (-.18, .1, 1.06), ease(t / D)), (-.28, 0, 1), .004, t)
    return f
def s_talk():
    """No batteries, still talking: pulses run between the two desks."""
    A, a, b, w_, along = duo(); p, q = oper(0), oper(1); [setattr(c, 'hide_render', True) for o in (a, b) for j in o['jars'] for c in (j, *j.children_recursive)]; [setattr(o['batt'], 'hide_render', True) for o in (a, b)]; cam = Cam(52); wm = mat('pulse', '#8dffb8', .3, emit=14); P = [ball(.034, (0, 0, -9), wm, seg=14) for _ in range(8)]; em(w_, 2.5, '#7dffb0')
    def f(t, D):
        A.put(t * 1.3 + 2, 1.15); seat(p, 0); seat(q, 0); p['root'].location.z += UP; s = math.sin(t * 9); [arm(z, 1, 1.0, .05, .55 + .05 * math.sin(t * 27), .1) for z in (p, q)]; arm(p, 0, 2.1 + .2 * s, -.1, .5); arm(q, 0, lerp(1, 2.5, ease((t - 1.0) / .3)), -.3, .3); [setattr(z['head'], 'rotation_euler', (-.05, .10 * math.sin(t * 6 + i), 0)) for i, z in enumerate((p, q))]; clicks(a, t * 1.3); clicks(b, t * 1.3, True, 2); em(a['hot'], 2.2 + math.sin(t * 20)); em(b['hot'], 2.2 + math.sin(t * 20 + 1)); blink_p(p, t, (.8, 2.0)); blink_p(q, t, (1.2,))
        for i, o in enumerate(P): w = (t * .9 + i / 8) % 1; o.location = along(w if i % 2 else 1 - w)
        e = ease(t / D); cam.put(lerp((.0, -6.9, UP - .1), (.0, -7.6, UP - .12), e), lerp((0, 0, UP - .1), (0, 0, UP - .12), e), None, .004, t)
    return f
def s_power():
    """The wires glow under the lit-up sky."""
    A = prairie(); w = polerow(9); em(w, 2.5); pm = mat('pulse', '#8dffb8', .3, emit=16); P = [(ball((.05, .22, .05), (0, 0, 0), pm, seg=14), q, i / 7) for i in range(7) for q in (-.62, .62)]; cam = Cam(23)
    def f(t, D):
        A.put(t * 1.5 + 6, 1.15)
        for o, q, a in P: y = -4 + 60 * ((t * .32 + a + .07 * (q > 0)) % 1); u = ((y - 3) / 7) % 1; o.location = (1 + q, y, 4.92 - 2.2 * u * (1 - u))
        cam.put(lerp((-1.5, -3.4, 1.6), (-1.1, -1.2, 2.3), t / D), (.2, 14, 6.2), None, .006, t)
    return f
CITIES = [(-74, 40.7, 9), (-77, 38.9, 5), (-71, 42.4, 5), (-87.6, 41.9, 8), (-79.4, 43.7, 5), (-73.6, 45.5, 4), (-84.4, 33.7, 6), (-80.2, 25.8, 6), (-81.5, 28.5, 4), (-95.4, 29.8, 6), (-96.8, 32.8, 7), (-98.5, 29.4, 3), (-90.1, 30, 3), (-90.2, 38.6, 4), (-83, 42.3, 5), (-81.7, 41.5, 4), (-80, 40.4, 4), (-75.2, 40, 5), (-86.2, 39.8, 4), (-94.6, 39.1, 4), (-93.3, 45, 4), (-105, 39.7, 5), (-112, 33.4, 5), (-118.2, 34, 9), (-122.4, 37.8, 7), (-122.3, 47.6, 5), (-122.7, 45.5, 3), (-115.1, 36.2, 3), (-111.9, 40.8, 3), (-99.1, 19.4, 8), (-103.3, 20.7, 4), (-100.3, 25.7, 4), (-82.4, 23.1, 3), (-123.1, 49.3, 3), (-114, 51, 3), (-97.1, 49.9, 2), (-80.8, 35.2, 4), (-86.8, 36.2, 4), (-90, 35.1, 3), (-82.5, 27.9, 4), (-97.5, 35.5, 3), (-106.5, 31.8, 3), (-89.6, 20.9, 2), (-90.5, 14.6, 3), (-84.1, 9.9, 3), (-69.9, 18.5, 3), (-66.1, 18.4, 2)]
def s_dark():
    """Earth at night: the lights of a continent go out in a wave."""
    stars(k=1.0); R_ = 1.9; g, o = globe(R_, .45, .2, 0, ocean='#0f3f7a'); g.location = (0, 0, -.4); faceto(g, -95, 30); sun((1.2, 0, -.5), .9, '#6f9aff', .3); sun((1.2, 0, 2.2), .8, '#7dffb4', .3); R = random.Random(4); m = mat('city', '#ffcf70', .4, emit=11); C_ = Copies(ball(.0085, (0, 0, 0), m, seg=8)); I = []
    for lo, la, n in CITIES:
        for _ in range(n * 6): a, b = lo + R.gauss(0, .75 + .09 * n), la + R.gauss(0, .55 + .07 * n); I.append((C_.add(geo(a, b, R_ * 1.003), 0, R.uniform(.5, 1.25), g), a, b, R.uniform(-.14, .14)))
    M = landmask(1024); w_ = M.shape[1]; h_ = M.shape[0]
    for _ in range(900):
        a, b = R.uniform(-125, -67), R.uniform(15, 50)
        if a < -98 and R.random() < .6 or not M[int((90 - b) / 180 * h_), int((a + 180) / 360 * w_)]: continue
        I.append((C_.add(geo(a, b, R_ * 1.002), 0, R.uniform(.3, .6), g), a, b, R.uniform(-.14, .14)))
    au = mat('ring', '#4dffa0', .5, emit=3.5); ar = mat('ring2', '#ff4a6a', .5, emit=2.5); W = [soft('#4dffa0', .22, 2.5), soft('#ff4a6a', .20, 2.0)]; B = [(ball((.085, .085, .07), geo(a, la + 2 * math.sin(a * .12), R_ * 1.04), W[j], g, seg=14), a, j) for j, la in ((0, 57), (1, 53)) for a in range(-175, 0, 4)]; cam = Cam(33)
    def f(t, D):
        faceto(g, -95 + 2 * t, 32)
        for e, a, b, j in I: t0 = 1.0 + 1.5 * ((a + 125) / 60 * -.5 + .5 + (50 - b) / 35 * .5) + j; k = 1 if t < t0 else (.9 if int(t * 24) % 2 and t < t0 + .15 else 0); e.hide_render = k == 0
        for o_, a, j in B: o_.scale = (1, 1, 1 + .5 * math.sin(a * .3 + t * 4 + j))
        cam.put(lerp((0, -7.9, .6), (0, -6.9, .3), ease(t / D)), (0, 0, -.25), None, .004, t)
    return f
def s_phone():
    """Today: a kid sees green light in the window and plugs in every phone in the house."""
    A = nightout(); W = mat('bdw', '#8fa8e0', .9, vary=.05); [box(s, l, W) for s, l in (((1.5, .1, 3.2), (-1.5, 1.6, 1.6)), ((1.5, .1, 3.2), (1.5, 1.6, 1.6)), ((1.5, .1, 1.0), (0, 1.6, .5)), ((1.5, .1, .7), (0, 1.6, 2.85)))]; wt = mat('bdt', '#ffffff', .5); [box(s, l, wt, bevel=.01) for s, l in (((1.6, .16, .08), (0, 1.55, 1.0)), ((1.6, .16, .08), (0, 1.55, 2.5)), ((.08, .16, 1.5), (-.76, 1.55, 1.75)), ((.08, .16, 1.5), (.76, 1.55, 1.75)), ((.04, .1, 1.4), (0, 1.58, 1.75)))]; box((5, 5, .1), (0, 0, -.05), mat('bdf', '#a8784a', .5)); wd = mat('bdesk', '#e8c89a', .5, coat=.2); box((1.9, .6, .05), (0, .0, .62), wd, bevel=.015); [box((.06, .5, .6), (x, 0, .3), wd) for x in (-.88, .88)]; p = person(face='wow', skin='#c98a62', hair='#2a1710', shirt='#ff8a3a', pants='#3a4f7a', style='curly', scale=.70, head=1.45); lids(p); stand(p); ps = []; bm = mat('pbody', '#1a1c22', .2, coat=.8); gr = mat('batt', '#3fe06a', .4, emit=4); rd = mat('battr', '#ff4a3a', .4, emit=3); wc = mat('cab', '#ffffff', .5)
    for i in range(5): x = -.68 + i * .34; g = empty((x, -.10, .655)); g.scale = (1.3,) * 3; g.rotation_euler = (-.28, 0, 0); box((.155, .018, .30), (0, 0, .15), bm, parent=g, bevel=.012); sc = box((.140, .004, .275), (0, -.0095, .15), mat('pscr', '#12203a', .1, coat=1, emit=.3), parent=g, bevel=.004); box((.07, .003, .035), (0, -.013, .16), wt, parent=g, bevel=.004); q = empty((-.031, -.0155, .16), g); b = box((.062, .002, .027), (.031, 0, 0), gr, parent=q); cb = tube([(0, 0, .0), (0, -.05, -.005), (.02 * (i - 2), .15, .0), (.05 * (2 - i), .33, -.02)], .006, wc, g); bolt = text('+', .05, (0, -.014, .215), gr, parent=g, depth=.001); ps.append((g, q, cb, bolt, .5 + .5 * i))
    pt((-.9, -1.7, 1.9), 115, '#ffd9b0', .3); area((0, 1.2, 2.0), (0, -.3, .8), 1.2, 22, '#7dffb4'); cam = Cam(30)
    def f(t, D):
        A.put(t); i = min(4, max(0, (t - .3) / .5)); x = lerp(-.68, .68, i / 4); put(p, x * .8, .52, pi, .0 + .03 * abs(math.sin(t * 12)) * (t < 2.8)); k = abs(math.sin((t - .3) * 2 * pi)) * (t < 2.9); arm(p, 0, .9 + .5 * k, .0, .6); arm(p, 1, .9, .0, .6); u = ease((t - 2.95) / .25); [arm(p, j, lerp(.9, 2.7, u), -.4 * u, .5) for j in (0, 1)] if u > 0 else None; p['head'].rotation_euler = (.12 * (1 - u), 0, .6 * math.sin(t * 1.1) * (t < .4)); blink_p(p, t, (.9, 2.1, 3.4))
        for g, q, cb, bolt, t0 in ps: k = ease((t - t0) / .12); q.scale.x = lerp(.12, 1, ease((t - t0) / .9)); cb.hide_render = k < .1; bolt.scale = (max(.001, k),) * 3
        e = ease(t / D); cam.put(lerp((.1, -2.3, 1.15), (.0, -2.65, 1.2), e), lerp((0, .3, .98), (0, .5, 1.22), e), None, .005, t)
    return f
def s_cta():
    """Back at the camp: coffee, and a pocket watch that says one in the morning."""
    A = camp(); fire = campfire((0, -.05, 0)); a, b = miner(2, 'wow'), miner(1); log((-.66, .75, 0), -.4); log((.68, .8, 0), .4); w = empty(); cyl(.085, .02, (0, 0, 0), mat('gold', '#f0b840', .2, .95), parent=w, rot=(pi / 2, 0, 0)); cyl(.072, .023, (0, -.001, 0), mat('wface', '#fffdf4', .4, emit=.5), parent=w, rot=(pi / 2, 0, 0)); [box((.007, .003, .016), (.060 * math.sin(q), -.0135, .060 * math.cos(q)), mat('ink', '#2a2a2e', .8), (0, q, 0), w) for q in np.arange(0, 6.2, pi / 6)]; [box((.008, .003, l), (l / 2 * math.sin(q), -.0145, l / 2 * math.cos(q)), mat('ink', '#2a2a2e', .8), (0, q, 0), w) for q, l in ((pi / 6, .036), (0.02, .055))]; _torus(.018, .005, (0, 0, .10), mat('gold', '#f0b840', .2, .95), w, (pi / 2, 0, 0)); mg = mug(None, '#4aa3e0'); cam = Cam(28)
    for p in (a, b): sit(p)
    def f(t, D):
        A.put(t + 7); fire(t); put(a, -.50, .62, pi + .35, -.52); put(b, .54, .66, pi - .35, -.52); u = ease((t - 1.0) / .35); hold(a, 0, w, lerp(.5, .82, u), lerp(.4, .75, u), -.05, .2, 0, .03, -.31); w.rotation_euler.z = 0; w.scale = (1.35,) * 3; arm(a, 1, .5, .05, .7); s = ease((t - .3) / .4) * (1 - ease((t - 1.6) / .4)); hold(b, 1, mg, .75 + .30 * s, 1.05 + .55 * s, .0, .1, -.3 * s, .03, -.30); arm(b, 0, .5, .05, .6); a['head'].rotation_euler = (.16 * u - .40 * ease((t - 2.5) / .35), 0, -.1); b['head'].rotation_euler = (.0 - .32 * ease((t - 2.8) / .35), 0, -.45 * ease((t - 1.8) / .3) * (1 - ease((t - 2.7) / .3))); blink_p(a, t, (.7, 1.9, 2.2)); blink_p(b, t, (1.3, 3.2)); e = ease(t / D); cam.put(lerp((-.05, -2.1, .98), (.0, -2.55, .92), e), lerp((0, 1, 1.08), (0, 1, 1.30), e), None, .005, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
