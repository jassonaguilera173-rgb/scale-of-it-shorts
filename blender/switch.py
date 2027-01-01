"""Episode: He Found the Switch That Turns Off the Sun.  Usage: python switch.py SHOT OUT_DIR [first] [last] [step] [--draft]
Grandma's hallway: the wall with forty switches stands at y = 0 and faces -Y. People face +Y at yaw 0. Stars stay lit when the Sun is off."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from hole import street_set
FPS = 24
SHOTS = {'freeze': 3.1, 'find': 2.2, 'hall': 4.4, 'flip': 2.15, 'sandwich': 1.5, 'out': 3.65, 'light': 3.1, 'moon': 4.6, 'therm': 2.6, 'fountain': 2.6, 'remember': 3.2, 'forty': 3.6, 'blender': .83, 'garage': .65, 'xmas': .95, 'click': 1.47, 'wait': 2.4, 'rise': 1.5, 'labels': 2.9, 'cta': 5.1}
FAST = {'blender', 'garage', 'xmas', 'out', 'rise', 'hall'}
MAX = dict(skin='#c98a62', hair='#1f1410', shirt='#3fb56a', pants='#3a4f7a', shoes='#f4f4f4', style='messy', scale=.68, head=1.45, hood=True)
GRAN = dict(skin='#f0c9a4', hair='#dcdce2', shirt='#9a5fc0', pants='#5a4a6a', shoes='#c0506a', style='bun', scale=.90, head=1.36, glasses=True, collar='#ffffff')
def kid(face='happy', **kw): p = person(face=face, **{**MAX, **kw}); lids(p); stand(p); return p
def gran(face='happy', **kw): p = person(face=face, **{**GRAN, **kw}); lids(p); stand(p); return p
def put(p, x, y, yaw, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw; return p
def bgnode(): return [n for n in bpy.context.scene.world.node_tree.nodes if n.type == 'BACKGROUND'][0]
def torch(parent=None):
    """Flashlight pointing along +Y, with its own beam. Returns root, spot lamp."""
    g = empty(parent=parent, name='torch'); m = mat('torch', '#e0322b', .35, coat=.5); cyl(.020, .13, (0, 0, 0), m, parent=g, rot=(-pi / 2, 0, 0)); cyl(.022, .05, (0, .085, 0), mat('tor2', '#2a2f36', .4), .034, g, (-pi / 2, 0, 0)); ball((.030, .010, .030), (0, .112, 0), mat('tlens', '#fff6d8', .2, emit=14), g, seg=20)
    l = bpy.data.lights.new('spot', 'SPOT'); l.energy = 60; l.color = (1, .86, .62); l.spot_size = .80; l.spot_blend = .45; l.shadow_soft_size = .03; o = bpy.data.objects.new('spot', l); bpy.context.collection.objects.link(o); o.parent = g; o.location = (0, .13, 0); o.rotation_euler = (pi / 2, 0, 0); return g, o
def wrap(p, col='#c0483a', w=1.0):
    """A blanket around a person's shoulders."""
    m = mat('blanket', col, .95, sheen=.8, bump=.8, bump_scale=40, vary=.12); o = lathe([(.215 * w, -.50), (.235 * w, -.30), (.235 * w, .05), (.225 * w, .32), (.19 * w, .47), (.11 * w, .56), (.095 * w, .575)], m, parent=p['body'], seg=48); o.scale = (1.12, .92, 1); o.modifiers.new('s', 'SOLIDIFY').thickness = .025; return o

# ---------- Grandma's hallway ----------
ROWS, COLS = 5, 8
SUN_I = 19                                                 # row 2, column 3
def spos(i): return ((i % COLS) * .175 - .6125, .82 + (i // COLS) * .205)
def hallway(dark=False, labels=False):
    """Returns toggle pivots, lamp light, label objects."""
    m, nt, p = new_('wallp'); g = nt.nodes.new('ShaderNodeNewGeometry'); w = nt.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value = 1.9; w.bands_direction = 'X'; r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; r.color_ramp.elements[0].color = rgb('#f2d79a'); r.color_ramp.elements[1].position = .5; r.color_ramp.elements[1].color = rgb('#f9e9c4'); nt.links.new(g.outputs['Position'], w.inputs['Vector']); nt.links.new(w.outputs['Color'], r.inputs[0]); nt.links.new(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .9
    wall = box((9, .1, 3.2), (0, .05, 1.6), m); wd = mat('wood', '#8a4f2a', .45, coat=.3, bump=.3, bump_scale=8, vary=.2); box((9, .05, .16), (0, -.02, .08), wd); box((9, .05, .05), (0, -.02, .62), wd, bevel=.01); [box((.55, .03, .40), (-4 + i * .68, -.005, .36), wd, bevel=.015) for i in range(13)]; box((9, 5, .1), (0, -2.4, -.05), mat('hfl', '#b97a45', .3, coat=.4, bump=.15, bump_scale=5, vary=.15)); rug = box((3.4, 1.1, .02), (0, -.95, .01), mat('rug', '#b03a4a', .95, sheen=.5), bevel=.008); box((3.2, .92, .022), (0, -.95, .012), mat('rug2', '#e8c27a', .95), bevel=.008); box((3.05, .78, .024), (0, -.95, .014), mat('rug3', '#3f6f8a', .95), bevel=.008)
    gm = mat('gframe', '#d8a83a', .25, .9); pic = [mat('pic%d' % i, c, .6) for i, c in enumerate(('#7fb4d8', '#e0907a', '#8fc08a'))]
    for i, (x, z, s) in enumerate(((-1.22, 1.72, .36), (1.24, 1.66, .42), (-1.20, 1.18, .30), (1.95, 1.3, .34))): _ = [box((s, .03, s * 1.15), (x, -.02, z), gm, bevel=.012), box((s * .8, .032, s * .95), (x, -.022, z), pic[i % 3]), ball((s * .16, .01, s * .18), (x, -.040, z + s * .10), mat('ps', '#f0c9a4', .7), seg=16), ball((s * .25, .01, s * .18), (x, -.039, z - s * .24), mat('pb', '#9a5fc0', .7), seg=16)]
    box((1.62, .018, 1.16), (0, -.006, 1.23), mat('board', '#6b3f24', .5, coat=.3, vary=.15), bevel=.01); pl = mat('plate', '#fffaf0', .25, coat=.5); br = mat('brassp', '#d8b060', .25, .9); tm = mat('toggle', '#ffffff', .2, coat=.6); tr = mat('tred', '#ffffff', .2, coat=.6); T, L = [], []; lm = mat('label', '#fffdf4', .8); ik = mat('link', '#23262c', .6); red = mat('lred', '#e0322b', .5); R = random.Random(4)
    names = ['LAMP', 'FAN', 'OVEN', 'RADIO', 'PORCH', 'ATTIC', 'PUMP', 'TV', 'HALL', 'SHED', 'IRON', 'POND', 'GATE', 'BELL', 'TOAST', 'DEN', 'HEAT', 'POOL', 'FISH', 'SUN', 'CLOCK', 'BARN', 'SINK', 'ROOF', 'GNOME', 'STAIRS', 'PIANO', 'CAT', 'DISCO', 'TREE', 'BATH', 'LIFT', 'GARAGE', 'BLEND', 'XMAS', 'MAIL', 'SWING', 'SAUNA', 'MOAT', '???']
    for i in range(ROWS * COLS):
        x, z = spos(i); box((.085, .016, .125), (x, -.020, z), pl if i % 3 else br, bevel=.006); box((.020, .006, .046), (x, -.029, z), ik); t = empty((x, -.028, z), None, 'tog'); cyl(.0075, .042, (0, -.021, 0), tr if i == SUN_I else tm, .0095, t, (pi / 2, 0, 0)); ball(.0105, (0, -.042, 0), tr if i == SUN_I else tm, t, seg=14); t.rotation_euler.x = -.55; T.append(t)
        if labels: g = empty((x, -.024, z - .083)); big = i == SUN_I; box((.155 if big else .125, .004, .040 if big else .030), (0, 0, 0), red if big else lm, parent=g, bevel=.002); text('THE SUN' if big else names[i], .027 if big else .020, (0, -.0035, 0), pl if big else ik, parent=g, depth=.0008); L.append(g)
    if dark: stars(k=.0); lamp = None; area((-2, -3, 2.4), (0, 0, 1.2), 2, 7, '#7fa8ff')
    else: sky('#9cc4f0', '#d8e8f8', '#fff6e4', .55); lamp = area((-1.6, -2.4, 2.9), (0, -.2, 1.0), 1.5, 95, '#fff0d4'); area((2.4, -2.0, 1.6), (0, 0, 1.1), 1.0, 26, '#ffe2b0')
    return T, lamp, L
def up(t): return .55 * (2 * t - 1)                        # toggle angle: 0 = down, 1 = up
def reach(p, i, k, z=1.25): arm(p, i, lerp(.1, 1.75 if z > 1 else 1.4, k), .0, lerp(.2, .25, k))

def s_hall():
    """Max urgently looks for a bathroom; the hallway only has switches."""
    T, *_ = hallway(); p = kid('wow'); cam = Cam(31)
    def f(t, D):
        k = t / 2.3; x = lerp(-1.25, .15, min(1, k)); go = ease((2.3 - t) / .25); w = math.sin(t * 15); put(p, x, -.95, lerp(-pi / 2, pi + .15, ease((t - 2.15) / .35)), .05 * abs(w)); [(setattr(p['legs'][j], 'rotation_euler', ((.45 * w * (1, -1)[j]) * go, 0, (.14, -.14)[j])), setattr(p['knees'][j], 'rotation_euler', (-.25 - .55 * max(0, w * (-1, 1)[j]), 0, 0))) for j in (0, 1)]; p['body'].rotation_euler = (-.18, .07 * w * (1 - go), 0); arm(p, 0, .55, .0, .95, .75); arm(p, 1, .55, .0, .95, .75); q = t - 2.5; p['head'].rotation_euler = (0, 0, .75 * math.sin(q * 4.6) * ease(q / .3)); blink_p(p, t, (.9, 2.4, 3.6)); e = ease(t / 3.4); cam.put(lerp((-.55, -3.6, 1.05), (.10, -3.0, 1.12), e), lerp((-.45, -.4, .92), (.06, -.4, .98), e), None, .006, t)
    return f
def s_flip():
    """Click. Nothing. Shrug."""
    T, *_ = hallway(); p = kid('happy'); X, Z = spos(SUN_I); cam = Cam(36, 7); aimp = empty()
    def f(t, D):
        put(p, X - .30, -.46, lerp(-.30, pi + .45, ease((t - .95) / .35))); k = ease(t / .30) * (1 - ease((t - .85) / .25)); arm(p, 0, .1 + 1.30 * k, -.12 * k, .2 + .15 * k, .35 * k); T[SUN_I].rotation_euler.x = lerp(-.55, .55, ease((t - .42) / .06)); sh = ease((t - 1.35) / .2) * (1 - ease((t - 1.95) / .2)); 
        if t > 1.2: [arm(p, j, .55 * sh + .1, .50 * sh + .08, 1.35 * sh + .2, -.5 * sh) for j in (0, 1)]
        p['head'].rotation_euler = (0, .18 * sh, lerp(0, .0, k)); blink_p(p, t, (1.1, 1.75)); e = ease((t - .55) / .5); cam.put(lerp((X + .30, -.62, Z + .12), (X + .12, -1.75, 1.10), e), lerp((X + .0, 0, Z), (X - .22, -.3, 1.02), e), lerp((X, -.05, Z), (X - .3, -.45, 1.05), e), .003, t)
    return f
def table_set():
    sky(*DAY, 1.0); box((6, .1, 3.4), (0, 2.2, 1.7), mat('kw', '#8fd0c4', .9)) if False else None; W = mat('kw', '#ffd9c0', .9); [box(s, l, W) for s, l in (((2.2, .1, 3.6), (-1.75, 1.6, 1.8)), ((2.2, .1, 3.6), (1.75, 1.6, 1.8)), ((1.3, .1, 1.05), (0, 1.6, .52)), ((1.3, .1, 1.2), (0, 1.6, 3.0)))]; wt = mat('kt', '#ffffff', .4); [box(s, l, wt, bevel=.01) for s, l in (((1.4, .14, .08), (0, 1.58, 1.06)), ((1.4, .14, .08), (0, 1.58, 2.40)), ((.08, .14, 1.4), (-.66, 1.58, 1.73)), ((.08, .14, 1.4), (.66, 1.58, 1.73)), ((.04, .10, 1.3), (0, 1.6, 1.73)))]; c = mat('curt', '#e0524a', .9, sheen=.5); [tube([(s * .80, 1.50, 2.5), (s * .74, 1.48, 1.8), (s * .84, 1.50, 1.05)], .13, c) for s in (1, -1)]; box((1.9, 1.0, .06), (0, -.15, .70), mat('tb', '#a8683a', .35, coat=.4, bump=.2, bump_scale=6, vary=.15), bevel=.02); [cyl(.045, .7, (x, y, .35), mat('tb', '#a8683a', .5)) for x in (-.85, .85) for y in (-.55, .25)]; box((6, 5, .1), (0, 0, -.05), mat('kf', '#d8c4a0', .5)); g = empty(); tree((2.2, 9, -.5), 5, g, 3, '#5aa33a'); box((40, 40, .1), (0, 22, -.5), mat('kl', '#6fbf3e', .9))
def sandwich(parent=None):
    """A ridiculous sandwich. Returns root, top slice, height."""
    g = empty(parent=parent, name='sand'); br, cr = mat('bread', '#e8b56a', .8, bump=.5, bump_scale=50, vary=.1), mat('crumbm', '#fbe6bd', .9); z = 0
    def slice_(z, p): b = blob([((0, 0, z), (.125, .11, .020)), ((.03, .02, z), (.10, .10, .022)), ((-.03, .02, z), (.10, .10, .022))], .008, 2, 'slice'); b.data.materials.append(br); b.parent = p; return b
    slice_(.02, g); z = .045; R = random.Random(2)
    for i, (k, h) in enumerate((('let', .022), ('tom', .020), ('che', .012), ('ham', .018), ('let', .022), ('egg', .020), ('tom', .020), ('che', .012), ('ham', .018), ('let', .022), ('tom', .020), ('che', .012))):
        if k == 'let': o = lathe([(0, 0), (.09, .004), (.135, .010), (.150, .0)], mat('let', '#6cc04a', .5, sss=.2), (0, 0, z), g, 60); [setattr(v.co, 'z', v.co.z + .012 * math.sin(math.atan2(v.co.y, v.co.x) * 11 + i) * (math.hypot(v.co.x, v.co.y) > .08)) for v in o.data.vertices]; o.modifiers.new('s', 'SOLIDIFY').thickness = .004
        if k == 'tom': [cyl(.055, h * .8, (x, y, z + h / 2), mat('tom', '#e23a2a', .2, coat=.6), parent=g) for x, y in ((-.055, .0), (.055, .02))]
        if k == 'che': box((.215, .205, .008), (0, 0, z + h / 2), mat('che', '#ffc02e', .35, sss=.3), (0, 0, .5 * i), g, .002)
        if k == 'ham': cyl(.118, .012, (0, 0, z + h / 2), mat('ham', '#f08a8a', .4, sss=.3), parent=g)
        if k == 'egg': cyl(.10, .010, (0, 0, z + .006), mat('egw', '#ffffff', .35), parent=g); ball((.035, .035, .016), (.05, -.07, z + .012), mat('egy', '#ffb020', .2, coat=.6), g, seg=16)
        z += h
    t = empty((0, 0, z), g); slice_(.018, t); ball(.016, (0, 0, .10), mat('olive', '#7a9a3a', .3, coat=.5), t, seg=14); cyl(.003, .09, (0, 0, .06), mat('pick', '#e8d0a0', .6), parent=t); return g, t, z
def s_sandwich():
    table_set(); sun((.75, 0, 2.6), 4.5, '#fff0cc', .01); area((-1.4, -2.0, 2.2), (0, 0, 1), 1.2, 60, '#fff4e4'); p = kid('happy'); put(p, 0, .56, pi, .20); g, tp, h = sandwich(); g.location = (0, -.22, .735); cyl(.17, .012, (0, -.22, .735), mat('pl', '#4a8fd0', .2, coat=.6)); ball(.9, (-3.2, 40, 14.5), mat('sunb', '#ffe070', .5, emit=18)); cam = Cam(36, 7)
    def f(t, D):
        k = ease((t - .15) / .45); q = math.exp(-max(0, t - .60) * 8) * math.sin(max(0, t - .60) * 26) * .10; tp.location.z = h + .34 * (1 - k); g.scale = (1 + q * .6, 1 + q * .6, 1 - q); [arm(p, j, 1.35 - .25 * k, .0, .55 + .3 * k, .30) for j in (0, 1)]
        if t > .75: s = ease((t - .75) / .2); [arm(p, j, 1.1 + 1.5 * s, .25 * s, .85 - .5 * s, .30 - .3 * s) for j in (0, 1)]
        p['head'].rotation_euler = (.10 * (t < .7) - .04, .08 * math.sin(t * 7), 0); blink_p(p, t, (.75,)); cam.put(lerp((.25, -1.75, 1.18), (.0, -1.45, 1.10), ease(t / D)), (0, .1, 1.05), (0, -.1, 1), .004, t)
    return f

# ---------- the street ----------
def starballs(n=260, r=700, seed=2):
    m = mat('starb', '#ffffff', .5, emit=6); P = Copies(ball(1, (0, 0, 0), m, seg=8)); R = random.Random(seed); g = empty(name='stars')
    for _ in range(n): a, b = R.uniform(0, pi), R.uniform(.04, 1.25); P.add((r * math.cos(a) * math.cos(b), r * math.sin(a) * math.cos(b), r * math.sin(b)), 0, R.uniform(.5, 1.5) ** 1.6, g)
    return g, m
def neighbourhood(snow=False):
    g = street_set(5, False); sn = mat('snow', '#eef5ff', .7, sss=.2, bump=.6, bump_scale=3); gr = mat('grass', '#62b334', .9, bump=.9, bump_scale=3, vary=.3); [box((22, 160, .12), (s * 17.6, 30, .03), sn if snow else gr) for s in (1, -1)]
    if snow: box((8.9, 160, .04), (0, 30, .02), mat('icy', '#c4dcf0', .12, coat=.6, bump=.4, bump_scale=2, vary=.08)); [box((2.1, 160, .08), (s * 5.6, 30, .18), sn, bevel=.03) for s in (1, -1)]
    return g
def snowroofs():
    """White caps and icicles on every house near the camera."""
    sn = mat('snowr', '#f4f9ff', .7, sss=.2); ic = mat('icicle', '#d8f0ff', .08, coat=1, sss=.2); R = random.Random(3); rise = 2.6; sl = math.hypot(4.5, rise); an = math.atan2(rise, 4.5)
    for i in range(5):
        for s in (1, -1):
            g = empty((s * 13, -2 + i * 12, .1)); g.rotation_euler.z = -s * pi / 2; [box((sl + .1, 10, .26), (q * 2.25, 0, 5.2 + rise / 2 + .13), sn, (0, q * an, 0), g, .1) for q in (1, -1)]
            if i < 4: [cyl(.07, R.uniform(.5, 1.3), (q * 4.35, -4.5 + j * .8, 5.0 - .35), ic, .005, g, (pi, 0, 0)) for q in (1, -1) for j in range(12)]
def barrel(loc):
    g = empty(loc); lathe([(.0, 0), (.27, 0), (.30, .02), (.28, .28), (.30, .30), (.28, .32), (.28, .60), (.30, .62), (.28, .64), (.29, .88), (.26, .88), (.24, .5), (0, .5)], mat('rust', '#7a4a34', .6, .5, vary=.3, bump=.4, bump_scale=8), parent=g); fm = [mat('fl%d' % i, c, .5, emit=e) for i, (c, e) in enumerate((('#ff7a1a', 9), ('#ffc02e', 14)))]; F = [(ball((.10, .10, .22), (0, 0, 0), fm[i % 2], g, seg=14), 2 * pi * i / 7) for i in range(7)]; l = pt((0, 0, 1.25), 130, '#ff9a4a', .25, g)
    def up_(t):
        for i, (o, a) in enumerate(F): o.location = (.11 * math.cos(a), .11 * math.sin(a), .98 + .05 * math.sin(t * 13 + i * 2)); o.scale = (1, 1, .8 + .4 * math.sin(t * 17 + i * 1.7) ** 2)
        l.data.energy = 130 + 22 * math.sin(t * 15) + 12 * math.sin(t * 23)
    return up_
def crystals(n=120, seed=3, span=(3.5, -3, 8, 4)):
    m = mat('flake', '#e8f4ff', .5, emit=1.2); R = random.Random(seed); return [(ball(R.uniform(.006, .018), (0, 0, 0), m, seg=6), R.uniform(-span[0], span[0]), R.uniform(span[1], span[2]), R.random(), R.uniform(.6, 1.2)) for _ in range(n)]
def drift(C, t, H=4): [setattr(o, 'location', (x + .25 * math.sin(t + o_ * 9), y, H * (1 - (t * .16 * v + o_) % 1))) for o, x, y, o_, v in C]
def s_freeze():
    """From the stars down to a frozen street and a few neighbours round a fire."""
    stars(k=1.5, glow='#13264e'); neighbourhood(True); snowroofs(); sun((.7, 0, .5), .55, '#8fb4ff', .3); fire = barrel((.15, .5, .05)); C = crystals(); N = [gran('sad'), person(face='sad', skin='#8a5636', hair='#1a1210', shirt='#d8a030', pants='#3a3f4a', style='short', scale=.98), kid('sad', shirt='#e0607a', hair='#8a4a20', style='long')]; [wrap(p, c) for p, c in zip(N, ('#4a7fc0', '#c0483a', '#e0a83a'))]; X = [(-.75, .75, -pi / 2 - .5), (.95, .9, pi / 2 + .6), (-.24, 1.55, pi)]; c_ = carm('#8fb0c8'); c_.location = (3.0, 7, .1); cam = Cam(26)
    for p, (x, y, a) in zip(N, X): put(p, x, y, a, .05); [lids(p)]; arm(p, 0, 1.15, .0, .5); arm(p, 1, 1.15, .0, .5)
    def f(t, D):
        fire(t); drift(C, t)
        for i, p in enumerate(N): s = .012 * math.sin(t * 46 + i); p['root'].location.x = X[i][0] + s; p['head'].rotation_euler = (.10, .02 * math.sin(t * 40 + i), .1 * math.sin(t + i)); blink_p(p, t, (.6 + .5 * i, 2.1 + .3 * i))
        e = ease(t / 2.5); cam.put(lerp((.2, -5.6, 3.4), (.05, -3.3, 1.35), e), lerp((0, 6, 5.0), (.08, 2, 1.12), e), None, .01, t)
    return f
def s_find():
    """In the dark hallway, one finger reaches for one switch."""
    T, *_ = hallway(True); p = kid('wow'); wrap(p, '#e0a83a'); X, Z = spos(SUN_I); tg, tl = torch(); pt((X + .25, -.95, 1.45), 6, '#ffd9a0', .2); cam = Cam(32, 7)
    def f(t, D):
        put(p, X - .30, -.52, -.42); bpy.context.view_layer.update(); k = ease((t - .5) / 1.3); arm(p, 0, 1.05 + .68 * k, -.10, .30 - .15 * k, .32); arm(p, 1, 1.05, .05, .55, .1); tg.location = (X - .42, -.34, 1.02); aimq = (Vector((X, 0, Z)) - tg.location).to_track_quat('Y', 'Z'); tg.rotation_mode = 'QUATERNION'; tg.rotation_quaternion = aimq; tl.data.energy = 42; tl.data.spot_size = .62; p['head'].rotation_euler = (-.05, 0, -.45); blink_p(p, t, (.9,)); e = ease(t / D); cam.put(lerp((X + .95, -1.75, 1.42), (X + .75, -1.40, 1.38), e), lerp((X - .24, -.30, 1.14), (X - .20, -.25, 1.18), e), (X - .2, -.35, 1.2), .004, t)
    return f
def s_out():
    """Lunch in the sunshine. Then somebody turns off the day."""
    sky(*DAY, .95); S = sun((.95, 0, pi - .12), 5, '#fff0cc', .01); F = sun((.8, 0, .4), 1.5, '#e4eeff', .1); neighbourhood(); st, sm = starballs(); SB = ball(26, (-40, 560, 275), mat('sunb', '#ffe680', .5, emit=26)); p = kid('happy'); put(p, -.1, .2, pi, .0); g, tp, h = sandwich(); g.scale = (.55,) * 3; c = carm('#f0c030'); c.location = (-3.0, 7, 0); b = bgnode(); fill = pt((.6, -1.5, 1.4), 0, '#8fb4ff', .5); win = [m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'] for m in bpy.data.materials if m.name.startswith('lit')]; cam = Cam(25); wow = kid('wow'); put(wow, 0, 0, pi, -30)
    def f(t, D):
        k = 1 - ease((t - 2.93) / .10); b.inputs[1].default_value = .030 + .92 * k; S.data.energy = 5 * k; F.data.energy = .55 + 1.0 * k; em(SB.data.materials[0], 26 * k + .002); SB.location.z = 275 if k > .01 else -900; em(sm, 9 * (1 - k)); fill.data.energy = 34 * (1 - k); [setattr(i, 'default_value', 3.5 if k > .5 else 7) for i in win]; off = t > 3.05; q = wow if off else p; put(p, -.1, .2, pi, -30 if off else 0); put(wow, -.1, .2, pi, 0 if off else -30); w = abs(math.sin(t * 8)) * (t < 2.7); [arm(q, j, .72 + .10 * w, .02, 1.25, .34) for j in (0, 1)]; bpy.context.view_layer.update(); hnd = (q['elbows'][0].matrix_world @ Vector((0, .03, -.28)) + q['elbows'][1].matrix_world @ Vector((0, .03, -.28))) / 2; g.location = hnd + Vector((0, -.03, -.02)); g.rotation_euler = (.25, 0, .2); q['head'].rotation_euler = (.07 * w - .03, 0, .12 * math.sin(t * 2) if not off else .5 * math.sin((t - 3.05) * 9)); blink_p(q, t, (.8, 2.0, 3.3)); e = ease(t / 2.9); cam.put(lerp((.35, -2.1, 1.0), (.1, -2.6, 1.0), e), lerp((-.05, .6, 1.15), (0, 3, 2.1), e), None, .008, t)
    return f
def s_light():
    """The last of the sunlight is still on its way."""
    stars(); S = ball(3.2, (0, 0, -3.9), mat('sunm', '#ffb02e', .6, emit=7, vary=.35, bump_scale=1.1), seg=64); H = ball(3.5, (0, 0, -3.9), soft('#ffb040', .35, 3)); g, o = globe(.62, .3, .5, 14); g.location = (0, 0, 2.55); g.rotation_euler = (.3, 0, -1.2); E = sun((pi * .86, 0, 0), 5, '#ffe2a8', .05); F = sun((.9, 0, .5), .45, '#7fa4ff', .1); m = mat('ray', '#ffb52e', .5, emit=3.2); P = Copies(ball((.011, .011, .10), (0, 0, 0), m, seg=10)); R = random.Random(3); I = [(P.add((0, 0, 0)), R.uniform(-.42, .42), R.uniform(-.3, .3), R.random()) for _ in range(230)]; sp = S.data.materials[0]; hm = [n for n in H.data.materials[0].node_tree.nodes if n.type == 'EMISSION'][0]; hd = H.data.materials[0].node_tree.nodes; cam = Cam(33)
    sp.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = rgb('#1a0f0a')
    def f(t, D):
        k = 1 - ease((t - .75) / .12); em(sp, .02 + 7 * k); hm.inputs[1].default_value = 3 * k; H.scale = (max(.001, k),) * 3; tail = lerp(-.8, 1.95, max(0, (t - .80) / 2.05)); hit = tail < 1.94; E.data.energy = 5 if hit else .0; S.rotation_euler.z = t * .1; g.rotation_euler.z = -1.2 + .1 * t
        for e, x, y, o_ in I: u = (t * .55 + o_) % 1; z = -.8 + 2.75 * u; w = 1 - .25 * u; e.location = (x * w, y * w, z); e.scale = (1, 1, 1) if z > tail else (.001,) * 3
        cam.put(lerp((.5, -9.2, .1), (.2, -8.4, .7), ease(t / D)), lerp((0, 0, .1), (0, 0, .55), ease(t / D)), None, .004, t)
    return f
def moonball(loc, r):
    g = empty(loc, None, 'moon'); a = mat('moon', '#f4ecd0', .95, emit=1.5); c = mat('crater', '#cfc4a4', .95, emit=1.1); ball(r, (0, 0, 0), a, g); R = random.Random(3)
    for i in range(26):
        x, z = R.uniform(-.85, .85), R.uniform(-.85, .85)
        if x * x + z * z > .8: continue
        v = Vector((x, -math.sqrt(1 - x * x - z * z), z)); q = R.uniform(.05, .2); o = ball((r * q, r * q, r * .012), v * r, c, g, seg=20); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = v.to_track_quat('Z', 'Y')
    return g, a, c
def lantern(loc, e=26):
    g = empty(loc); m = mat('lan', '#3a3f46', .4, .7); cyl(.06, .03, (0, 0, .015), m, parent=g); cyl(.06, .03, (0, 0, .20), m, .02, g); ball((.036, .036, .060), (0, 0, .105), mat('lglow', '#ffd080', .3, emit=18), g, seg=20); [cyl(.004, .17, (.05 * math.cos(a), .05 * math.sin(a), .11), m, parent=g) for a in (.8, 2.4, 3.9, 5.5)]; _torus(.05, .004, (0, 0, .25), m, g, (pi / 2, 0, 0)); return g, pt((0, 0, .32), e, '#ffc070', .08, g)
def hilltop():
    """Grassy rise with a dark skyline of hills: people stand on it with their backs to us."""
    surface(lambda x, y: -.10 * max(0, y - .6) ** 1.35 + .03 * noise.noise(Vector((x, y, 0))), [x * .4 - 8 for x in range(41)], [y * .4 - 4 for y in range(50)], mat('hgr', '#3f7a3a', .95, bump=1, bump_scale=5, vary=.3)); m = mat('hfar', '#1c3a4a', .95); [ball((60, 30, R_), (x, 260, -18), m, seg=32) for x, R_ in ((-120, 40), (-45, 30), (40, 44), (120, 34))]; R = random.Random(4); w = mat('hwin', '#ffcf80', .4, emit=5); [box((1.2, .2, 1.5), (R.uniform(-60, 60), 170, R.uniform(-10, 4)), w) for _ in range(30)]
def s_moon():
    """They look up. The Moon goes out too. The stars do not."""
    bg = stars(k=1.5, glow='#152a58'); hilltop(); g, a, c = moonball((-8, 300, 108), 32); ML = sun((1.1, 0, pi - .05), 1.1, '#cfe0ff', .02); sun((.7, 0, .4), .30, '#8fb0ff', .3); p, q = kid('happy'), gran('happy'); put(p, .34, .35, .12); put(q, -.28, .30, -.10); ln, ll = lantern((.05, -.10, 0), 20); cam = Cam(27); dk = [x.node_tree.nodes['Principled BSDF'].inputs['Base Color'] for x in (a, c)]; b0 = [tuple(d.default_value) for d in dk]
    def f(t, D):
        k = 1 - ease((t - 1.22) / .35); em(a, 1.5 * k); em(c, 1.1 * k); ML.data.energy = 1.1 * k; [setattr(d, 'default_value', tuple(v * (k * .97 + .006) for v in b[:3]) + (1,)) for d, b in zip(dk, b0)]; pnt = ease((t - .35) / .3); arm(p, 0, .1 + 2.15 * pnt, .05, .2); arm(p, 1, .1, .12, .2); u = ease((t - 1.65) / .3); [p['head'].rotation_euler.__setitem__(i, v) for i, v in enumerate((-.32, 0, .75 * u * (1 - ease((t - 3.1) / .4))))]; q['head'].rotation_euler = (-.30, 0, -.75 * u * (1 - ease((t - 3.3) / .4))); arm(q, 0, .12, .1, .25); arm(q, 1, .12 + .9 * u, .1, .25 + 1.5 * u); arm(p, 0, .1 + 2.15 * pnt * (1 - .9 * u), .05, .2); ll.data.energy = 20 + 2 * math.sin(t * 9); e = ease(t / D); cam.put(lerp((.05, -2.5, 1.15), (.05, -2.95, 1.05), e), lerp((0, 1, 1.52), (0, 1, 1.66), e), None, .006, t)
    return f
def s_therm():
    """A porch thermometer slides below zero while frost creeps over it."""
    stars(k=1.4, glow='#13264e'); neighbourhood(True); snowroofs(); sun((.7, 0, .5), .7, '#8fb4ff', .3); C = crystals(120, 4); g = empty((-.08, -1.0, 1.35)); W = mat('tw', '#fffaf0', .5); box((.36, .05, 1.0), (0, 0, 0), mat('tbk', '#c0483a', .45, coat=.4), parent=g, bevel=.04); box((.30, .055, .93), (0, -.004, 0), W, parent=g, bevel=.03); ik = mat('ti', '#23262c', .6); z_ = lambda F: -.27 + (F + 40) / 120 * .64
    for F in range(-40, 81, 20): box((.05, .004, .007), (.075, -.033, z_(F)), ik, parent=g); text(str(F), .055, (-.085, -.033, z_(F)), mat('t0', '#2f6fd0', .5) if F <= 0 else ik, parent=g, depth=.001)
    text('°F', .05, (.10, -.033, .425), ik, parent=g, depth=.001); gl = mat('tg', '#ffffff', .05, coat=1); cyl(.024, .74, (0, -.040, .05), gl, parent=g); red = mat('merc', '#ff2a2a', .2, coat=.6, emit=.7); ball(.052, (0, -.045, -.36), red, g); col = cyl(.016, 1, (0, 0, .5), red); cp = empty((0, -.056, -.36), g); col.parent = cp; ice = mat('icicle', '#d8f0ff', .08, coat=1, sss=.2); R = random.Random(2); IC = [(cyl(.018, 1, (0, 0, -.5), ice, .002, empty((-.16 + i * .032, -.02, -.50), g), (pi, 0, 0)).parent, R.uniform(.06, .22), R.uniform(0, 1.2)) for i in range(11)]; sn = blob([((-.1, 0, .52), (.13, .05, .045)), ((.06, 0, .53), (.15, .05, .05))], .012, 3, 'sn'); sn.data.materials.append(mat('snowr', '#f4f9ff', .7, sss=.2)); sn.parent = g; area((-.7, -2.4, 1.9), (0, -1, 1.35), .5, 11, '#ffdcae'); box((.14, .14, 5), (-.08, -.89, 1.3), mat('post', '#f4f0e6', .6), bevel=.02); cam = Cam(33, 6)
    def f(t, D):
        drift(C, t); F = lerp(57, -4, ease((t - .1) / 1.9)); cp.scale.z = z_(F) + .36; [setattr(e, 'scale', (1, 1, max(.01, h * ease((t - a) / .9)))) for e, h, a in IC]; g.rotation_euler = (0, .008 * math.sin(t * 40), 0); e = ease(t / D); cam.put(lerp((.15, -2.25, 1.35), (.35, -2.45, 1.45), e), lerp((.0, -1, 1.35), (.08, -1, 1.38), e), (0, -1.05, 1.35), .004, t)
    return f
def s_fountain():
    """The town fountain froze mid-splash; the neighbours skate."""
    stars(k=1.4, glow='#13264e'); sun((.7, 0, .5), .75, '#8fb4ff', .3); ice = mat('iceb', '#a8d8f4', .08, coat=1, sss=.3, emit=.08); st = mat('stone', '#8f97a4', .8, bump=.5, bump_scale=5); box((60, 60, .1), (0, 10, -.05), mat('icy', '#b8d4ec', .10, coat=.8, bump=.25, bump_scale=2, vary=.08)); lathe([(1.25, 0), (1.3, .42), (1.42, .46), (1.42, .52), (1.18, .52), (1.15, .40), (0, .40)], st, (0, 2.2, 0)); lathe([(.14, .4), (.12, .9), (.16, 1.05), (.62, 1.22), (.66, 1.28), (.55, 1.28), (.1, 1.2), (.08, 1.6), (0, 1.62)], st, (0, 2.2, 0)); lathe([(0, .44), (1.16, .44)], ice, (0, 2.2, 0)); R = random.Random(5)
    for i in range(26): a = 2 * pi * i / 26 + R.uniform(-.1, .1); r0 = .62; h = R.uniform(-.1, .1); tube([(r0 * math.cos(a), 2.2 + r0 * math.sin(a), 1.27), ((r0 + .16) * math.cos(a), 2.2 + (r0 + .16) * math.sin(a), 1.12 + h * .3), ((r0 + .26) * math.cos(a), 2.2 + (r0 + .26) * math.sin(a), .46)], .030, ice, None, [1, 1.1, .8])
    for i in range(14): a = 2 * pi * i / 14; r = R.uniform(.25, .5); tube([(0, 2.2, 1.6), (r * .5 * math.cos(a), 2.2 + r * .5 * math.sin(a), R.uniform(1.95, 2.25)), (r * math.cos(a), 2.2 + r * math.sin(a), 1.55), (r * 1.1 * math.cos(a), 2.2 + r * 1.1 * math.sin(a), 1.28)], .022, ice, None, [1, 1, .9, .6])
    P = [person(face='happy', skin='#8a5636', hair='#1a1210', shirt='#e0a030', pants='#3a3f4a', style='short', cap='#c0483a', scale=.98), kid('happy', shirt='#e0607a', hair='#8a4a20', style='long'), gran('wow')]; [wrap(p, c) for p, c in zip(P, ('#4a7fc0', '#e0c04a', '#c0483a'))]; lw = mat('lw', '#ffcf80', .4, emit=5); hb = mat('hb', '#2a3a5a', .9); sn = mat('snowr', '#f4f9ff', .7, sss=.2); lp = []
    for i in range(9): x = -16 + i * 4; h = 4 + (i * 7 % 4); box((3.6, 3, h), (x, 15, h / 2), hb); box((3.8, 3.2, .3), (x, 15, h + .1), sn, bevel=.1); [box((.6, .1, .8), (x + q, 13.48, z), lw) for q in (-.9, .9) for z in np.arange(1.2, h - .6, 1.5) if R.random() < .7]
    for x in (-1.9, 1.9): cyl(.04, 2.6, (x, 3.6, 1.3), mat('post', '#1c2228', .5)); ball(.13, (x, 3.6, 2.7), mat('bulb', '#ffd890', .3, emit=16)); pt((x, 3.4, 2.5), 45, '#ffc880', .15)
    pt((.3, -.9, 1.9), 20, '#ffd0a0', .3); C = crystals(110, 6); cam = Cam(27)
    def f(t, D):
        drift(C, t)
        for i, p in enumerate(P): a = -2.2 + i * .72 + t * (.42); r = 2.05; x, y = r * math.sin(a + 2.0), 2.2 - r * math.cos(a + 2.0); put(p, x * .80, y, a + 2.0 - pi / 2, .01); w = math.sin(t * 5 + i * 2); p['legs'][0].rotation_euler = (.35 * w, 0, 0); p['legs'][1].rotation_euler = (-.35 * w, 0, 0); p['knees'][0].rotation_euler.x = p['knees'][1].rotation_euler.x = -.25; arm(p, 0, .3, 1.0 + .2 * w, .2); arm(p, 1, .3, 1.0 - .2 * w, .2); p['body'].rotation_euler.x = -.12
        e = ease(t / D); cam.put(lerp((.5, -3.3, 1.55), (-.3, -3.1, 1.35), e), (0, 2, 1.28), None, .006, t)
    return f
def s_remember():
    """Blankets, a lantern... and then it hits him."""
    stars(k=.0); W = mat('lw', '#6a5a7a', .9); box((6, .1, 4), (0, 1.3, 2), W); box((6, 6, .1), (0, 0, -.05), mat('lf', '#6b4630', .5)); box((1.7, .5, .9), (0, .85, .45), mat('sofa', '#3f7a8a', .9, sheen=.6), bevel=.12); box((1.7, .8, .42), (0, .45, .21), mat('sofa', '#3f7a8a', .9, sheen=.6), bevel=.1); ww = mat('winf', '#e8e4dc', .6); box((.95, .06, 1.1), (0, 1.24, 1.95), ww, bevel=.01); box((.85, .07, 1.0), (0, 1.235, 1.95), mat('ngl', '#0a1634', .1, coat=1)); R = random.Random(2); [ball(R.uniform(.004, .009), (R.uniform(-.4, .4), 1.195, R.uniform(1.5, 2.4)), mat('ws', '#ffffff', .5, emit=8), seg=8) for _ in range(46)]; [box(s, l, ww) for s, l in (((.04, .08, 1.0), (0, 1.23, 1.95)), ((.85, .08, .04), (0, 1.23, 1.95)))]
    p, p2, q = kid('sad'), kid('wow'), gran('sad'); [wrap(a, c, w) for a, c, w in ((p, '#e0a83a', 1.1), (p2, '#e0a83a', 1.1), (q, '#4a7fc0', 1.1))]; ln, ll = lantern((.02, -.42, .30), 24); box((.5, .35, .3), (.02, -.42, .15), mat('stool', '#8a5a34', .5), bevel=.02); pt((.2, -1.2, 1.5), 9, '#ffc890', .3); area((-1.5, -1.5, 2.2), (0, .4, .8), 1, 7, '#8fb0ff'); bl = empty((.27, .30, 1.62)); ball(.065, (0, 0, .06), mat('bulbm', '#ffe890', .2, emit=9), bl); cyl(.03, .05, (0, 0, -.02), mat('bs', '#c8ccd0', .3, .9), parent=bl); bp = pt((0, -.05, .06), 0, '#ffe8a0', .1, bl); cam = Cam(33, 7)
    for a in (p, p2, q): sit(a, .08, -1.5, 1.5)
    def f(t, D):
        on = t > 1.35; u = ease((t - 1.35) / .16); a, b = (p2, p) if on else (p, p2); put(b, 0, 0, pi, -40); put(a, .30, .42, pi + .1, -.14 + .10 * math.sin(pi * u) * 1); put(q, -.34, .44, pi - .12, -.30); sh = .006 * math.sin(t * 50) * (not on); a['root'].location.x += sh; q['root'].location.x += .006 * math.sin(t * 47); [arm(z, j, 1.0, .0, 1.3, .5) for z in (a, q) for j in (0, 1)]
        if on: arm(a, 0, lerp(1.0, 2.75, u), .25, lerp(1.3, .2, u))
        a['head'].rotation_euler = (.12 * (1 - u) - .06 * u, 0, 0); q['head'].rotation_euler = (.10, 0, -.7 * ease((t - 1.75) / .25)); blink_p(a, t, (.7, 1.3, 2.4)); blink_p(q, t, (.9, 2.1)); k = ease((t - 1.38) / .12); bl.scale = (max(.001, k * (1 + .25 * math.sin(pi * k))),) * 3; bp.data.energy = 9 * k; ll.data.energy = 24 + 3 * math.sin(t * 11); e = ease(t / D); cam.put(lerp((.05, -2.3, 1.15), (.10, -1.95, 1.18), e), lerp((0, .4, .92), (.06, .4, 1.06), e), (.1, .3, 1), .005, t)
    return f
def s_forty():
    """The torch beam wanders over row after row of identical switches."""
    T, *_ = hallway(True); p = kid('sad'); wrap(p, '#e0a83a'); tg, tl = torch(); cam = Cam(29); pt((-.7, -1.5, 1.7), 11, '#9db8ff', .3); pt((.9, -1.2, 1.5), 4, '#ffd9a0', .3)
    def f(t, D):
        put(p, -.12, -1.02, 0); arm(p, 0, 1.30, .05, .2); arm(p, 1, .1, .1, .2); ax = .62 * math.sin(t * 2.3 - 1.2); az = 1.25 + .36 * math.sin(t * 3.4); hx = .06; tg.location = (hx, -.60, 1.02); tg.rotation_mode = 'QUATERNION'; tg.rotation_quaternion = (Vector((ax, 0, az)) - tg.location).to_track_quat('Y', 'Z'); tl.data.energy = 60; tl.data.spot_size = .95; p['head'].rotation_euler = (-.18, 0, -.6 * ax); e = ease((t - .7) / 2.2); cam.put(lerp((.42, -1.55, 1.42), (.10, -2.9, 1.28), e), lerp((.1, 0, 1.28), (0, 0, 1.16), e), None, .006, t)
    return f
def s_blender():
    stars(k=.0); box((4, .1, 3), (0, .8, 1.5), mat('bw', '#35507a', .9)); box((4, 1.4, .1), (0, .1, .85), mat('bc', '#d8c8a8', .3, coat=.4)); g = empty((0, 0, .90)); cyl(.13, .15, (0, 0, .075), mat('bb', '#e0322b', .3, coat=.6), .11, g); ball((.02, .01, .02), (0, -.125, .08), mat('bbn', '#7dff9a', .3, emit=8), g); lathe([(.085, .15), (.125, .48), (.13, .50), (.12, .50), (.080, .16), (0, .16)], glass('bjar', '#eafaff', 1.2), parent=g); sm = mat('smoo', '#ff5f8a', .25, coat=.5, emit=.12); sw = lathe([(0, .17), (.078, .17), (.105, .40), (.07, .36), (.02, .27), (0, .26)], sm, parent=g); R = random.Random(2); D_ = [(ball(R.uniform(.010, .03), (0, 0, 0), sm, seg=10), R.uniform(0, 2 * pi), R.uniform(.3, 1), R.uniform(0, .5)) for _ in range(60)]; area((-.9, -1.3, 1.9), (0, 0, 1.2), .6, 38, '#ffe4c0'); pt((.5, -.4, 1.3), 6, '#7fa8ff', .2); cam = Cam(36, 8)
    def f(t, D):
        v = .010 * (t > .08); g.location = (v * math.sin(t * 90), v * math.cos(t * 77), .90); sw.rotation_euler.z = t * 40; sw.scale = (1, 1, 1 + .12 * math.sin(t * 50))
        for o, a, s, t0 in D_: u = t - .10 - t0; o.location = (.45 * s * u * math.cos(a) * 1.6, .45 * s * u * math.sin(a), 1.38 + 1.9 * s * u - 4.5 * u * u) if u > 0 else (0, 0, -9)
        cam.put(lerp((.1, -1.5, 1.35), (.0, -1.25, 1.32), t / D), (0, 0, 1.24), (0, 0, 1.2), .012, t * 6)
    return f
def s_garage():
    stars(k=1.3, glow='#13264e'); sn = mat('snowr', '#f4f9ff', .7, sss=.2); W = mat('gw', '#a8cfd6', .85); [box(s, l, W) for s, l in (((.6, .3, 3), (-1.9, 3, 1.5)), ((.6, .3, 3), (1.9, 3, 1.5)), ((4.4, .3, .7), (0, 3, 2.85)), ((4.4, .2, 3), (0, 8, 1.5)))]; box((4.9, 5.4, .3), (0, 5.4, 3.3), sn, bevel=.12); box((30, 30, .1), (0, 0, -.05), sn); box((3.2, 9, .04), (0, -1.5, .01), mat('icy', '#b8d4ec', .12, coat=.6)); box((3.2, 5, .05), (0, 5.5, .02), mat('gf', '#6a6f78', .7)); dr = mat('gdoor', '#f4efe2', .5); P = [box((3.2, .08, .58), (0, 2.95, .3 + i * .6), dr, bevel=.02) for i in range(4)]; c = carm('#e0322b'); c.location = (0, 5.6, .05); l = area((0, 4.2, 2.7), (0, 5, 0), 2.2, 0, '#ffe2a8'); l2 = pt((0, 2.2, 1.4), 0, '#ffd890', .5); sun((.7, 0, .5), .8, '#8fb4ff', .3); cam = Cam(28)
    def f(t, D):
        k = ease((t - .03) / .42); [(setattr(o.location, 'z', .3 + i * .6 + 2.5 * k), setattr(o, 'hide_render', .3 + i * .6 + 2.5 * k > 2.75)) for i, o in enumerate(P)]; l.data.energy = 420 * ease((t - .03) / .08); l2.data.energy = 110 * k; cam.put(lerp((.5, -2.6, 1.3), (.3, -2.0, 1.25), t / D), (0, 4, 1.35), None, .01, t * 3)
    return f
def s_xmas():
    stars(k=1.3, glow='#13264e'); g = empty(); house((0, 0, 0), '#e9a48d', '#6b4a38', g, seed=4); sn = mat('snowr', '#f4f9ff', .7, sss=.2); rise = 2.6; sl = math.hypot(4.5, rise); an = math.atan2(rise, 4.5); [box((sl + .1, 10, .26), (q * 2.25, 0, 5.2 + rise / 2 + .13), sn, (0, q * an, 0), None, .1) for q in (1, -1)]; box((60, 60, .1), (0, 0, -.05), sn); sun((.7, 0, .5), .8, '#8fb4ff', .3); cols = ('#ff3a3a', '#3aff6a', '#3a9aff', '#ffd23a', '#ff5ae0'); M = [mat('xl%d' % i, c, .3, emit=0) for i, c in enumerate(cols)]; P = [Copies(ball(.085, (0, 0, 0), m, seg=12)) for m in M]; pts = []
    for q in (1, -1): pts += [(q * 4.6 * (1 - i / 16), -5.05, 5.15 + rise * i / 16) for i in range(17)]; pts += [(q * 4.05, -4.6, .3 + i * .36) for i in range(14)]
    for z in (.35, 2.75, 5.05): pts += [(-3.9 + i * .36, -4.62 - .05 * (i % 2), z + .10 * math.sin(i * 1.6)) for i in range(22)]
    for x0 in (-2.4, 0, 2.4): pts += [(x0 + .85 * math.cos(a), -4.7, 4.0 + .85 * math.sin(a)) for a in [2 * pi * j / 14 for j in range(14)]]
    [P[i % 5].add(p) for i, p in enumerate(pts)]; tr = lathe([(0, 3.6), (.5, 2.5), (.35, 2.5), (.85, 1.5), (.6, 1.5), (1.2, .4), (0, .4)], mat('xt', '#1f6b3a', .8, bump=1, bump_scale=5), (3.4, -7.2, 0)); [P[i % 5].add((3.4 + (1.15 - z * .30) * math.cos(a), -7.2 + (1.15 - z * .30) * math.sin(a), .4 + z)) for i, (z, a) in enumerate((j * .075, j * .9) for j in range(40))]; st = ball(.22, (3.4, -7.2, 3.75), mat('xs', '#ffe05a', .3, emit=0), seg=5); L = [pt((x, -7.2, 2.2), 0, c, .5) for x, c in ((-3, '#ff6a5a'), (0, '#ffd27a'), (3, '#6aa8ff'))]; cam = Cam(27)
    def f(t, D):
        k = ease((t - .04) / .08) * (1 - .6 * (.14 < t < .20)); [em(m, 16 * k * (1 if (int(t * 7) + i) % 3 else .35)) for i, m in enumerate(M)]; em(st.data.materials[0], 16 * k); [setattr(l.data, 'energy', 210 * k) for l in L]; cam.put(lerp((1.2, -17.0, 1.7), (.7, -14.8, 1.7), t / D), (.2, 0, 3.7), None, .02, t * 2)
    return f
def s_click():
    """One last click. Silence."""
    T, *_ = hallway(True); p = kid('wow'); ps = kid('sad'); [wrap(a, '#e0a83a') for a in (p, ps)]; X, Z = spos(SUN_I); tg, tl = torch(); pt((X + .3, -.85, 1.35), 2.6, '#ffd9a0', .2); cam = Cam(34, 5)
    def f(t, D):
        sad = t > .85; a, b = (ps, p) if sad else (p, ps); put(b, 0, 0, 0, -30); put(a, X - .28, -.50, lerp(-.42, -1.35, ease((t - .55) / .25))); k = 1 - ease((t - .35) / .25); arm(a, 0, .2 + 1.25 * k, -.1 * k, .35, .3 * k); arm(a, 1, .9, .05, .55, .1); T[SUN_I].rotation_euler.x = lerp(.55, -.55, ease((t - .10) / .06)); tg.location = (X - .42, -.32, .98); tg.rotation_mode = 'QUATERNION'; tg.rotation_quaternion = (Vector((X, 0, Z)) - tg.location).to_track_quat('Y', 'Z'); tl.data.energy = 42; tl.data.spot_size = .7; a['head'].rotation_euler = (.18 * ease((t - .9) / .3), 0, -.35); blink_p(a, t, (.75, 1.2)); e = ease(t / D); cam.put(lerp((X + .72, -1.05, 1.40), (X + .55, -1.20, 1.28), e), lerp((X - .10, -.15, 1.22), (X - .26, -.35, 1.10), e), (X - .25, -.4, 1.1), .003, t)
    return f
def porch():
    """Porch steps with a view down the street; the sun will come up at the far end."""
    hilltop()
def s_wait():
    """Two blankets, one lantern, one stopwatch."""
    stars(k=1.5, glow='#152a58'); hilltop(); g = empty(); house((-4.5, 7.5, -1.2), '#f4d9a6', '#4b5563', g, seed=2, rot=.3); sun((.7, 0, .4), .40, '#8fb0ff', .3); box((1.5, .4, .07), (0, .42, .40), mat('bench', '#9a6236', .6, bump=.4, bump_scale=8), bevel=.015); [box((.07, .34, .4), (x, .42, .2), mat('bench', '#9a6236', .6)) for x in (-.62, .62)]; p, q = kid('sad'), gran('happy'); [wrap(a, c, 1.1) for a, c in ((p, '#e0a83a'), (q, '#4a7fc0'))]; [sit(a) for a in (p, q)]; ln, ll = lantern((.04, .02, 0), 26); pt((.2, -1.0, 1.35), 7, '#ffc890', .3); w = empty(name='watch'); cyl(.055, .02, (0, 0, 0), mat('wcase', '#d8a83a', .25, .9), parent=w, rot=(pi / 2, 0, 0)); cyl(.046, .022, (0, -.002, 0), mat('wface', '#fffdf4', .4, emit=.35), parent=w, rot=(pi / 2, 0, 0)); cyl(.01, .02, (0, 0, .065), mat('wcase', '#d8a83a', .25, .9), parent=w); hd = empty((0, -.014, 0), w); box((.005, .002, .038), (0, 0, .017), mat('whand', '#e0322b', .5), parent=hd); C = crystals(70, 8, (2, -1.2, 5, 3)); cam = Cam(33, 8)
    def f(t, D):
        drift(C, t, 3); put(p, .27, .44, pi + .1, -.17); put(q, -.30, .46, pi - .1, -.355); [arm(a, j, .95, .0, 1.35, .45) for a in (p, q) for j in (0, 1)]; arm(p, 0, .80, .02, 1.05, .35); bpy.context.view_layer.update(); w.location = p['elbows'][0].matrix_world @ Vector((0, .05, -.30)) + Vector((-.02, -.05, .05)); w.scale = (1.35,) * 3; hd.rotation_euler.y = t * 5; p['head'].rotation_euler = (.16, 0, -.12); q['head'].rotation_euler = (-.02, .06 * math.sin(t * 2), -.30 * ease((t - .8) / .3)); blink_p(p, t, (.6, 1.7)); blink_p(q, t, (1.1,)); ll.data.energy = 26 + 3 * math.sin(t * 11); e = ease(t / D); cam.put(lerp((.05, -2.2, 1.0), (.05, -1.8, 1.02), e), (0, .3, .88), (.1, .3, .9), .005, t)
    return f
def s_rise():
    """And the day comes back on."""
    sky('#3f86d8', '#ffc07a', '#ffe6b0', 1.1); b = bgnode(); st, sm = starballs(200); surface(lambda x, y: -.10 * max(0, y - .6) ** 1.25 + .03 * noise.noise(Vector((x, y, 0))), [x * .4 - 8 for x in range(41)], [y * .4 - 4 for y in range(50)], mat('hgr', '#7ac050', .95, bump=1, bump_scale=5, vary=.3)); hm = mat('hfar', '#5f9a5a', .95, vary=.3, bump_scale=.05); haze(hm, rgb('#ffe0b0'), .0016); hz = [n for n in hm.node_tree.nodes if n.type == 'EMISSION'][0]; [ball((70, 30, R_), (x, 260, -18), hm, seg=32) for x, R_ in ((-120, 40), (-45, 30), (40, 42), (120, 34))]; SB = ball(20, (-10, 420, 44), mat('sunb', '#ffe98a', .5, emit=24)); S = sun((1.28, 0, pi + .03), 5.0, '#ffd890', .02); F = sun((.8, 0, .4), 2.2, '#ffe8cc', .2); p, q = kid(), gran(); ln, ll = lantern((.02, .0, 0), 12); cam = Cam(27); N = [(x, y) for x, y in ((-2.4, 3.0), (2.5, 3.6))]
    def f(t, D):
        k = ease((t - .55) / .18); b.inputs[1].default_value = .015 + 1.1 * k; S.data.energy = 5 * k; F.data.energy = .25 + 2.0 * k; em(SB.data.materials[0], 24 * k); SB.location.z = lerp(6, 46, ease((t - .5) / .8)) if k > 0 else -900; em(sm, 8 * (1 - k)); hz.inputs[1].default_value = .02 + k; ll.data.energy = 16 * (1 - k); c = ease((t - .72) / .2)
        for a, x, yaw, s in ((p, .36, .08, 1), (q, -.30, -.08, .6)): h = .16 * s * abs(math.sin((t - .72) * 9)) * c; put(a, x, .4, yaw, h); [arm(a, j, lerp(.15, 2.75, c), .1 - .60 * c, .2 + .1 * math.sin(t * 20)) for j in (0, 1)]; a['head'].rotation_euler = (-.12, 0, 0)
        cam.put(lerp((.05, -2.5, 1.10), (.05, -2.9, 1.05), ease(t / D)), (0, 1, 1.20), None, .012 * k, t * 4)
    return f
def s_labels():
    """Label maker to the rescue."""
    T, lamp, L = hallway(labels=True); q = gran('happy'); p = kid('happy'); R = random.Random(3); O = list(range(40)); O.remove(SUN_I); R.shuffle(O); O = [SUN_I] + O; rank = {i: n for n, i in enumerate(O)}; X, Z = spos(SUN_I); cam = Cam(34, 9)
    def f(t, D):
        for i, g in enumerate(L): a = .55 if i == SUN_I else 1.05 + rank[i] * .032; k = ease((t - a) / .10); g.scale = (max(.001, k * (1 + .35 * math.sin(pi * k))),) * 3
        k = ease((t - .15) / .3) * (1 - ease((t - .95) / .3)); put(q, X - .44, -.55, lerp(-.45, pi + .75, ease((t - 1.15) / .4))); arm(q, 0, .2 + 1.15 * k, -.05 * k, .25, .30 * k); arm(q, 1, .35, .2, 1.5) if t > 1.3 else arm(q, 1, .1, .1, .2); u = ease((t - 1.5) / .25); arm(q, 0, .2 + 1.15 * k + .3 * u, .1 + .25 * u, .25 + 1.9 * u, .30 * k); q['head'].rotation_euler = (0, .06 * math.sin(t * 5) * u, 0); put(p, X + .50, -.52, lerp(.35, pi - .6, ease((t - 1.5) / .35)), .05 * abs(math.sin(t * 8)) * (t > 1.9)); arm(p, 0, .1, .1, .2); arm(p, 1, .1 + 2.3 * u, .2 - .7 * u, .2); blink_p(q, t, (1.2, 2.2)); blink_p(p, t, (1.6, 2.5)); e = ease((t - .55) / 1.1); cam.put(lerp((X + .10, -.72, Z + .02), (X + .05, -3.05, 1.22), e), lerp((X, 0, Z - .03), (X + .03, -.2, 1.10), e), lerp((X, -.03, Z), (X, -.3, 1.2), e), .003, t)
    return f
def s_cta():
    """The kitten has found the one labelled THE SUN."""
    T, lamp, L = hallway(labels=True); X, Z = spos(SUN_I); k_ = cat(22, .55); s = .30; k_['root'].scale = (s,) * 3; k_['root'].location = (X + .165, -.20, Z - .30); k_['root'].rotation_euler.z = .45; sh = mat('shelf', '#8a4f2a', .4, coat=.4); box((.62, .26, .03), (X + .15, -.17, Z - .315), sh, bevel=.008); [box((.03, .2, .10), (X + .15 + q * .22, -.13, Z - .37), sh, bevel=.006) for q in (1, -1)]; paw = empty((X + .125, -.24, Z - .155), None, 'paw'); om = mat('pawm', (.90, .36, .075, 1), .9, sheen=1, bump=1, bump_scale=90); tube([(0, 0, 0), (-.02, .0, .05), (-.02, .0, .105)], .019, om, paw, [1.15, 1, .95]); ball((.022, .024, .024), (-.02, 0, .118), mat('pawt', (.93, .83, .68, 1), .9, sheen=1, bump=1, bump_scale=90), paw); p = kid('wow'); LS = [(o, o.data.energy) for o in bpy.data.objects if o.type == 'LIGHT']; b = bgnode(); b0 = b.inputs[1].default_value; key = area((X - .5, -1.3, Z + .5), (X + .1, 0, Z - .1), .5, 9, '#fff0d8'); cam = Cam(36, 6)
    def f(t, D):
        r = ease((t - 1.2) / .4) * .55 + ease((t - 3.35) / .25) * .45; w = .05 * math.sin(t * 6) * (1.6 < t < 3.3); paw.rotation_euler = (0, lerp(1.1, -.62, r) + w, 0); paw.location = (X + .125 - .03 * r, -.24 + .13 * r, Z - .155 + .035 * r); off = t > 3.72; T[SUN_I].rotation_euler.x = lerp(-.55, .55, ease((t - 3.68) / .05)); lk = ease((t - 2.1) / .25) * (1 - ease((t - 3.1) / .2)); k_['head'].rotation_euler = (.03 - .10 * r * (1 - lk), .12 * math.sin(t * 2), lerp(-.75, -.30, lk)); k_['tail'].rotation_euler.z = .3 * math.sin(t * 4); blink(k_, t, (.8, 2.5, 4.3)); g = 1 - .93 * ease((t - 3.95) / .12); [setattr(o.data, 'energy', e * g) for o, e in LS]; key.data.energy = 9 * g; b.inputs[1].default_value = b0 * g; y = ease((t - 2.5) / .7); put(p, lerp(X - 1.35, X - .42, y), -.42, lerp(-pi / 2, -.9, y), .03 * abs(math.sin(t * 13)) * (y < 1)); [arm(p, j, lerp(1.2, 2.5, ease((t - 2.9) / .3)), lerp(.25, -.35, ease((t - 2.9) / .3)), .3) for j in (0, 1)]; blink_p(p, t, (3.0, 4.2)); e = ease((t - 2.2) / .9); cam.put(lerp((X + .10, -1.02, Z + .02), (X - .04, -1.42, Z + .02), e), lerp((X + .08, 0, Z - .06), (X - .06, 0, Z - .10), e), (X + .05, -.2, Z), .003, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
