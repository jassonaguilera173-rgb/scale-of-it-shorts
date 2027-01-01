"""Episode: Grandpa's Snoring Got Louder Every Night.  Usage: python snore.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. Grandpa's armchair stands at the origin and faces the camera (-Y). His granddaughter is Mia."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from octopus import world, pt, see_through, blinkk
from pizza import text, earth, stars
from island import inst
from kit2 import carm
FPS = 24
SHOTS = {'globe': 1.75, 'nap': 2.0, 'cute': 1.55, 'louder': 2.95, 'four': 2.5, 'record': 2.95, 'five': 2.1, 'ten': 3.1, 'twelve': 3.7, 'miles': 1.45, 'fifteen': 2.5, 'limit': 2.6, 'wave': 1.95, 'army': 1.35, 'labs': 1.6, 'walk': 1.95, 'off': 1.45, 'hey': 1.65, 'family': 1.3, 'cta': 3.9}
FAST = {'five', 'ten', 'wave', 'fifteen', 'army', 'labs'}
RR = lambda s: random.Random(s)
def breath(t, f=.62):
    """Snore cycle: k rises 0..1 on the way in, b is the blast out."""
    c = (t * f) % 1; return (ease(c / .45) if c < .45 else 1 - ease((c - .45) / .25)), (math.sin(pi * (c - .45) / .55) if c > .45 else 0)
# ---------- people ----------
def grandpa():
    p = person(skin='#eab894', hair='#f1efe9', shirt='#c8402f', pants='#6b7480', shoes='#8a5a3a', style='bald', face='happy', stache='#f4f2ec', collar='#f4e6c8'); lids(p); h = p['head']; hm = mat('ghair', '#f1efe9', .8, bump=.8, bump_scale=50)
    for s in (1, -1): o = blob([((s * .15, -.03, .17), (.04, .08, .075)), ((s * .13, -.08, .11), (.05, .06, .06))], .012, 4, 'gh'); o.data.materials.append(hm); o.parent = h
    g = mat('gspec', '#3a2a1c', .3); [_torus(.043, .0055, (s * .062, .182, .135), g, h, (pi / 2, 0, -s * .22)) for s in (1, -1)]; [ball((.05, .02, .012), (s * .062, .165, .222), hm, h, (0, s * .15, 0)) for s in (1, -1)]; p['shut'] = [ball((.050, .034, .056), (q * .062, .140, .155), p['skin'], h, (0, 0, -q * .3), seg=28) for q in (1, -1)] + [tube([(q * (.062 - .036), .176, .146), (q * .062, .178, .134), (q * (.062 + .036), .160, .146)], .006, mat('lash', '#3a241a', .7), h) for q in (1, -1)]; p['m'] = ball((.034, .016, .03), (0, .158, .050), mat('mouth', '#5a1f1f', .7), h); st = [cyl(.172, .03, (0, 0, .10 + i * .09), mat('gstr', '#f4e6c8', .85), parent=p['body']) for i in range(4)]; [setattr(o, 'scale', (1, .70, 1)) for o in st]; return p
def asleep(p, t, loud=0, f=.62):
    sit(p, .12, -1.25, 1.42); k, b = breath(t, f); p['body'].rotation_euler.x = .30 - .05 * k; p['body'].scale = (1 + .05 * k, 1 + .10 * k, 1); p['head'].rotation_euler = (.22 * k - .10 - .12 * b * loud, .18, .05 * math.sin(t * 40) * b * loud); [arm(p, i, .42, .30, 1.15) for i in (0, 1)]; p['m'].scale = (.9 + .5 * b, 1, .7 + .9 * b); [setattr(o, 'hide_render', False) for o in p['shut']]; return k, b
def mia(face='happy', muffs=False):
    p = person(skin='#d99a6c', hair='#5a2f18', shirt='#ffcf3a', pants='#6a5ac8', shoes='#ff6f91', style='long', face=face, scale=.66, head=1.42); lids(p); h = p['head']; bw = mat('bow', '#ff5f8a', .6); [ball((.055, .025, .04), (.10 + s * .045, .02, .345), bw, h, (0, s * .4, 0), seg=20) for s in (1, -1)]; ball(.02, (.10, .02, .345), bw, h, seg=12)
    if muffs: ear(p)
    return p
def ear(p, col='#ffcf3a'):
    """Ear defenders."""
    h = p['head']; m, k = mat('muff' + col, col, .35, coat=.5), mat('mband', '#2a2d33', .5); g = empty(parent=h); [(ball((.045, .075, .085), (s * .185, -.005, .165), m, g, seg=28), ball((.03, .08, .09), (s * .165, -.005, .165), k, g, seg=24)) for s in (1, -1)]; tube([(.185 * math.cos(a), -.01, .17 + .225 * math.sin(a)) for a in (i * pi / 12 for i in range(13))], .016, k, g); p['ear'] = g; return g
# ---------- rooms ----------
def chair(parent=None):
    g = empty(parent=parent, name='chair'); m = mat('chairm', '#3f8f86', .85, sheen=.6, bump=.3, bump_scale=40); w = mat('cleg', '#6a4428', .5); o = blob([((0, .05, .34), (.44, .42, .17)), ((.44, .05, .48), (.12, .40, .17)), ((-.44, .05, .48), (.12, .40, .17)), ((0, .42, .80), (.42, .13, .42)), ((.26, .42, 1.12), (.18, .12, .13)), ((-.26, .42, 1.12), (.18, .12, .13))], .03, 6, 'chairb'); o.data.materials.append(m); o.parent = g; cu = ball((.36, .32, .10), (0, -.06, .47), mat('cush', '#56aba0', .85, sheen=.6), g); [cyl(.03, .16, (x, y, .08), w, parent=g) for x in (-.36, .36) for y in (-.28, .40)]; b = blob([((0, -.30, .60), (.38, .10, .10)), ((.10, -.44, .42), (.34, .06, .22)), ((-.14, -.45, .40), (.28, .06, .22))], .03, 6, 'blank'); b.data.materials.append(mat('blanket', '#f2a03a', .95, bump=.6, bump_scale=26, sheen=.5)); b.parent = g; return g
def sitdown(p, parent=None): p['root'].parent = parent; p['root'].location = (0, .10, -.28); p['root'].rotation_euler = (0, 0, pi)
def tv(loc, yaw=0, on=True):
    """Old wooden television; its screen faces local -Y."""
    g = empty(loc); g.rotation_euler.z = yaw; w = mat('tvw', '#8a5230', .4, bump=.2, coat=.4); box((.86, .46, .66), (0, 0, .78), w, parent=g, bevel=.05); [cyl(.022, .46, (x, y, .22), w, parent=g, rot=(0, x * .3, 0)) for x in (-.3, .3) for y in (-.14, .14)]; box((.60, .03, .48), (-.09, -.23, .79), mat('tvb', '#1a1c20', .4), parent=g, bevel=.03); s = ball((.27, .03, .205), (-.09, -.24, .79), mat('tvs', '#9fd4ff', .2, emit=3.0), g, seg=32); [cyl(.03, .03, (.31, -.24, .9 - i * .11), mat('tvk', '#e6c27a', .3, .8), parent=g, rot=(pi / 2, 0, 0)) for i in range(2)]; [tube([(0, 0, 1.11), (q * .28, 0, 1.55)], .007, mat('ant_', '#d9dde0', .2, .9), g) for q in (1, -1)]; l = pt((-.09, -.7, .8), 9, '#9fd4ff', .2, g); return g, s, l
def room(evening=True, roof=True, walls=True):
    world('#ffdcae' if evening else '#eaf4ff', .42 if evening else .7); bpy.context.scene.view_settings.exposure = .9; W = mat('wall', '#f0c98f', .9, vary=.04); box((7, 6, .1), (0, -.6, -.05), mat('floor', '#a5683a', .45, bump=.3, bump_scale=3, vary=.18)); R = ball((1.55, 1.15, .012), (0, -.35, .0), mat('rug', '#c8493a', .95, bump=.6, bump_scale=30)); ball((1.25, .9, .013), (0, -.35, .002), mat('rug2', '#f0d9a8', .95, bump=.6, bump_scale=30)); ob = []
    if walls: ob.append(box((7, .15, 4.2), (0, 1.35, 2.1), W)); st = mat('wst', '#e6b673', .9); ob.append(boxes([((.10, .02, 4.2), (-3.4 + i * .42, 1.265, 2.1)) for i in range(17)], st)); ob.append(box((7, .05, .16), (0, 1.25, .08), mat('sk', '#fff6e6', .5)))
    fr = mat('fr', '#8a5230', .4, coat=.3); P = []
    for x, z, w, h, c in ((-.95, 1.95, .42, .52, '#7fb8d8'), (1.0, 2.0, .50, .40, '#9ac98a'), (.95, 1.42, .30, .36, '#f2a6a0')): g = empty((x, 1.24, z)); box((w, .03, h), (0, 0, 0), fr, parent=g, bevel=.01); box((w - .07, .01, h - .07), (0, -.02, 0), mat('pic' + c, c, .6), parent=g); ball((.07, .01, .08), (0, -.024, -.02), mat('pf', '#eab894', .6), g, seg=20); ball((.11, .01, .07), (0, -.022, -.14), mat('ps' + c, '#c8402f', .7), g, seg=20); P.append(g)
    L = empty((-1.25, .55, 0)); cyl(.15, .03, (0, 0, .015), mat('lb', '#c9962e', .3, .8), parent=L); cyl(.016, 1.45, (0, 0, .74), mat('lb', '#c9962e', .3, .8), parent=L); lathe([(.24, 1.38), (.13, 1.68), (.125, 1.68), (.235, 1.38)], mat('shade', '#ffe3a8', .8, emit=1.3), parent=L); pt((0, -.05, 1.48), 26, '#ffcf8a', .12, L); T = empty((1.05, .28, 0)); cyl(.23, .03, (0, 0, .55), fr, parent=T); cyl(.025, .55, (0, 0, .28), fr, parent=T); cyl(.14, .03, (0, 0, .015), fr, parent=T); m = mug(T, '#f4f0e6'); m.location = (.02, -.03, .62); area((-2.2, -3.2, 2.9), (0, 0, .9), 1.8, 105, '#ffe7c4'); area((2.3, -2.4, 1.9), (0, 0, .9), 1.2, 36, '#ffd0a0'); return dict(walls=ob, pics=P, lamp=L, table=T, mug=m)
def scene(**k): r = room(**k); c = chair(); p = grandpa(); sitdown(p); return r, c, p
class Zs:
    """Letters drifting up from the sleeper."""
    def __init__(s, n=6, size=.16, col='#ffffff'): m = mat('zed', col, .5, emit=.9); s.o = [text('Z', size, (0, 0, -9), m, depth=size * .1) for _ in range(n)]
    def put(s, t, at=(.1, -.1, 1.5), rate=.5, rise=.9, grow=1.0):
        for i, o in enumerate(s.o): a = (t * rate + i / len(s.o)) % 1; o.location = (at[0] + .5 * a + .09 * math.sin(a * 9 + i), at[1] - .1 * a, at[2] + rise * a); q = (.35 + a) * grow * min(1, (1 - a) * 5); o.scale = (q,) * 3; o.rotation_euler.y = .3 * math.sin(a * 7 + i)
class Rings:
    """Sound rings that swell out of the mouth towards -Y."""
    def __init__(s, n=4, col='#ffffff', clear=.45, r=.25): m = mat('snd' + col, col, .5, emit=1.0); see_through(m, m.node_tree.nodes['Principled BSDF'].outputs[0], clear); s.o = [_torus(r, .016, (0, 0, -9), m, None, (pi / 2, 0, 0)) for _ in range(n)]; [setattr(o, 'visible_shadow', False) for o in s.o]
    def put(s, t, at, f=.62, grow=4, far=2.2, d=(0, -1, .1)):
        c = (t * f) % 1
        for i, o in enumerate(s.o): a = (c - .48 - i * .07) / .40; o.hide_render = not 0 < a < 1; a = max(.01, min(1, a)); o.location = Vector(at) + Vector(d) * far * a; o.scale = (.3 + grow * a,) * 3
def mouth(p): bpy.context.view_layer.update(); return p['head'].matrix_world @ Vector((0, .2, .06))
# ---------- outdoors ----------
def street(seed=2, dusk=False):
    sky('#2f7fd8', '#8cc4f2', '#e9f3fa', .95) if not dusk else sky('#26407a', '#c9789a', '#ffc98a', .9); sun((.8, .12, -.5), 4.8 if not dusk else 3.2, '#fff0d4' if not dusk else '#ffb98a', .015); bpy.context.scene.view_settings.exposure = .9; box((120, 120, .1), (0, 20, -.05), mat('lawn', '#62ad48', .95, vary=.3, bump=.5, bump_scale=6)); box((120, 5.5, .04), (0, -7.5, .02), mat('road', '#6f747b', .9)); [box((1.6, .18, .01), (-14 + i * 3.2, -7.5, .045), mat('dash', '#ffffff', .8)) for i in range(10)]; box((120, 1.4, .06), (0, -3.9, .03), mat('pave', '#d6d0c4', .9)); H = empty(); hs = [house((x, 6.5, 0), w, r, H, seed=i) for i, (x, w, r) in enumerate(((-12, '#8fc3d9', '#7a4a3a'), (12, '#f3d27a', '#5a5f66'), (-24, '#e8a0a0', '#5a4a4a'), (24, '#b8d99a', '#7a4a3a')))]; [tree((x, y, 0), 5, None, i, '#4a8a34') for i, (x, y) in enumerate(((-6.2, 2.5), (6.6, 3.2), (-17.5, 3), (18, 2.5)))]; return hs
def bare(roof=False, k=1.0):
    """What is left of Grandpa's house: floor, broken walls, and the chair."""
    box((7, 6, .25), (0, 1, .10), mat('floor', '#a5683a', .45, bump=.3, bump_scale=3, vary=.18)); W = mat('wall', '#f0c98f', .9); w2 = mat('wallo', '#f4ead6', .9); R = RR(4); its = [((.5, .2, h), (-3.25 + i * .5, 4.0, .22 + h / 2)) for i in range(14) for h in [(.5 + 1.8 * abs(math.sin(i * 1.7)) * (1 - .6 * math.exp(-((i - 7) / 3) ** 2))) * k]]; boxes(its, W); [boxes([((.2, .5, h), (q * 3.4, -1.7 + i * .5, .22 + h / 2)) for i in range(11) for h in [(.35 + 1.0 * i / 11 + .3 * abs(math.sin(i * 2.1 + q))) * k]], w2) for q in (1, -1)]
def troop(i=0): p = person(skin=('#e0a882', '#8a5636', '#c98a62')[i % 3], hair='#2a1a10', shirt='#6f8a4a', pants='#5f7540', shoes='#3a2c20', style='short', face='wow'); lids(p); h = p['head']; lathe([(.235, .0), (.215, .07), (.15, .135), (0, .155)], mat('helm', '#5a7038', .6, bump=.2), (0, -.005, .215), h); return p
def boffin(i=0, face='wow'): p = person(skin=('#f0c6a4', '#6b4226')[i % 2], hair=('#c8752c', '#1a1210')[i % 2], shirt='#fafcff', pants='#4a5568', shoes='#2a2a30', style=('messy', 'bun')[i % 2], face=face, glasses=True); lids(p); return p
# ---------- shots ----------
def s_globe():
    """A planet in ear defenders."""
    world('#0b1026', .35); bpy.context.scene.view_settings.exposure = .95; stars(300); g = earth(1.0); g.rotation_euler = (.35, 0, 1.0); E = empty(); m, k = mat('muffb', '#ffcf3a', .3, coat=.6), mat('mband', '#2a2d33', .5); [(ball((.20, .36, .42), (s * 1.06, 0, 0), m, E), ball((.13, .40, .46), (s * .95, 0, 0), k, E)) for s in (1, -1)]; tube([(1.10 * math.cos(a), 0, 1.24 * math.sin(a) + .05) for a in (i * pi / 24 for i in range(25))], .07, k, E); w, b = mat('ew', '#ffffff', .1, coat=1), mat('eb', '#101018', .1, coat=1); F = empty(); I = []; lm = mat('elid', '#3a78c8', .6); Ld = []
    for s in (1, -1): ball((.17, .07, .20), (s * .30, -.97, .18), w, F, (-.18, 0, s * .28)); I.append(ball((.085, .04, .10), (s * .30, -1.045, .18), b, F)); Ld.append(ball((.18, .08, .21), (s * .30, -.97, .18), lm, F, (-.18, 0, s * .28)))
    mo = tube([(-.16, -1.0, -.27), (-.06, -1.04, -.22), (.06, -1.04, -.27), (.16, -1.0, -.22)], .025, b, F); R = Rings(4, '#ffe08a', .35, .5); sun((.9, .2, -.5), 4.5, '#fff4e0', .01); pt((1.5, -3.5, 1.5), 160, '#bcd8ff', .8); cam = Cam(36)
    def f(t, L):
        s = .035 * math.sin(t * 44) * (.4 + .6 * abs(math.sin(t * 4))); E.location = (s, 0, .01 * math.sin(t * 50)); F.location = (s * .7, 0, 0); g.rotation_euler.z = 1.0 + .05 * t; g.location = (s * .6, 0, 0); [setattr(o, 'location', (q * .30 + .035 * math.sin(t * 2.6), -1.045, .18 + .02 * math.cos(t * 3))) for o, q in zip(I, (1, -1))]; k_ = blinkk(t, .75, 1.35); [(setattr(o, 'hide_render', k_ < .1), setattr(o, 'scale', (1, 1, max(.05, k_)))) for o in Ld]; R.put(t + .3, (0, 1.4, 0), .9, 5.5, 1.0, (0, .2, 0)); cam.put(lerp((.25, -6.3, .5), (0, -5.2, .25), ease(t / L)), (0, 0, lerp(.10, .05, t / L)), None, .01, t)
    return f
def s_nap():
    """The reason."""
    r, c, p = scene(); Z = Zs(); R = Rings(); cam = Cam(36, 7)
    def f(t, L):
        k, b = asleep(p, t + .75, 1, .7); h = mouth(p); R.put(t + .75, h, .7, 4, 1.6); Z.put(t, h + Vector((.1, 0, .25))); q = .03 * b; r['mug'].location.z = .62 + .05 * b * abs(math.sin(t * 30)); [setattr(g.rotation_euler, 'y', .12 * b * math.sin(t * 30 + i)) for i, g in enumerate(r['pics'])]; r['lamp'].rotation_euler.y = .05 * b * math.sin(t * 28); cam.put(lerp((.25, -3.9, 1.35), (.05, -2.9, 1.2), ease(t / L)), lerp((0, 0, .98), (0, 0, 1.05), ease(t / L)), (0, 0, 1.1), .01 + q, t * 3)
    return f
def s_cute():
    """Night one: a tiny whistle, and a granddaughter who thinks it is sweet."""
    r, c, p = scene(); m = mia(); Z = Zs(4, .11); cam = Cam(40, 5)
    def f(t, L):
        asleep(p, t, 0, .5); h = mouth(p); Z.put(t, h + Vector((.1, 0, .2)), .45, .6); stand(m); m['root'].location = (-.82, -.25, 0); m['root'].rotation_euler.z = pi + .9 * 0 - .55; m['head'].rotation_euler = (.12, .18, -.45 + .35 * ease((t - .8) / .25)); arm(m, 0, .75, -.25, 1.5); arm(m, 1, .75, -.25, 1.5); blink_p(m, t, (.5, 1.2)); cam.put(lerp((-.45, -3.7, 1.15), (-.4, -3.2, 1.1), ease(t / L)), (-.42, 0, .95), (-.3, 0, 1.0), .006, t)
    return f
def s_louder():
    """A paper chart on the wall, one bar a night, each taller than the last."""
    world('#ffe2bd', .5); bpy.context.scene.view_settings.exposure = .9; box((5, .1, 4), (0, .06, 1.5), mat('wall', '#f0c98f', .9)); st = mat('wst', '#e6b673', .9); boxes([((.10, .02, 4), (-2.4 + i * .42, .0, 1.5)) for i in range(12)], st); box((1.46, .02, 1.62), (0, -.02, 1.5), mat('paper', '#fffdf4', .85)); ink = mat('ink', '#1f2a36', .6); text("GRANDPA'S SNORE", .118, (0, -.035, 2.19), ink, depth=.001); cs = ('#7ad04a', '#b6d83a', '#ffd23f', '#ffae2e', '#ff7a2e', '#e8362c'); B = [box((.155, .03, 1), (-.56 + i * .225, -.04, 0), mat('bar' + c, c, .6, emit=.2)) for i, c in enumerate(cs)]; [text(str(i + 1), .09, (-.56 + i * .225, -.035, .79), ink, depth=.001) for i in range(6)]; text('NIGHT', .065, (-.0, -.035, .715), ink, depth=.001); m = mia('wow'); area((-1.6, -2.6, 3.2), (0, 0, 1.6), 1.2, 90, '#fff0d6'); area((2, -2.2, 1.6), (0, 0, 1.3), 1.2, 28, '#ffd0a0'); cam = Cam(36, 6)
    def f(t, L):
        for i, o in enumerate(B): k = ease((t - .15 - i * .30) / .24); k = k * (1 + .12 * math.sin(pi * min(1, max(0, (t - .15 - i * .30) / .4)))); h = max(.004, (.16 + .155 * i) * k); o.dimensions.z = h; o.location.z = .87 + h / 2; o.hide_render = k <= 0
        stand(m); m['root'].location = (.28, -.75, -.36); m['root'].rotation_euler.z = lerp(.1, pi - .2, ease((t - 2.1) / .3)); m['head'].rotation_euler = (.25 * (1 - ease((t - 2.1) / .3)), 0, .1); [arm(m, i, .2 + 1.9 * ease((t - 2.2) / .2), .15, .3 + 1.6 * ease((t - 2.2) / .2)) for i in (0, 1)]; blink_p(m, t, (2.7,)); cam.put(lerp((.15, -4.0, 1.5), (.03, -3.3, 1.42), ease(t / L)), (0, 0, 1.38), (0, -.3, 1.5), .006, t)
    return f
def rattle(r, b, t, a=1.0):
    r['mug'].location = (.02 + .02 * a * math.sin(t * 37) * b, -.03, .62 + .09 * a * b * abs(math.sin(t * 26))); r['mug'].rotation_euler.x = .3 * a * b * math.sin(t * 31); [setattr(g.rotation_euler, 'y', .35 * a * b * math.sin(t * 24 + i * 2) + .12 * (i - 1)) for i, g in enumerate(r['pics'])]; r['lamp'].rotation_euler = (.07 * a * b * math.sin(t * 23), .10 * a * b * math.sin(t * 27), 0)
def s_four():
    """Night four. The furniture has started to walk."""
    r, c, p = scene(); R = Rings(5); m = mia('wow'); cam = Cam(34, 7)
    def f(t, L):
        k, b = asleep(p, t + .55, 1.2, .75); h = mouth(p); R.put(t + .55, h, .75, 6, 2.2); rattle(r, b, t, 1.2); stand(m); bl = ease(b * 2); m['root'].location = (-.95 - .05 * bl, -.55, 0); m['root'].rotation_euler.z = pi - .45; [arm(m, i, 2.25, -.05, 2.1) for i in (0, 1)]; m['body'].rotation_euler = (.0, -.16 * bl, 0); m['head'].rotation_euler = (.0, .1 * math.sin(t * 20) * b, -.3); blink_p(m, t, (.5, 1.4)); cam.put(lerp((-.3, -4.2, 1.25), (-.35, -3.7, 1.2), ease(t / L)), (-.35, 0, 1.0), (0, 0, 1.1), .01 + .05 * b, t * 5)
    return f
def s_record():
    """World record: 93. Grandpa, on 90, is given second place."""
    sky('#3a86dc', '#9ccdf5', '#eef6fb', .95); sun((.75, .15, -.5), 4.6, '#fff0d4', .02); bpy.context.scene.view_settings.exposure = .9; box((40, 40, .1), (0, 6, -.05), mat('lawn', '#62ad48', .95, vary=.3, bump=.4, bump_scale=5)); W = mat('pod', '#fffaf0', .5, coat=.2); gd, sv = mat('gold', '#ffc62e', .25, .8), mat('silver', '#d5dde4', .25, .8); box((1.1, 1.0, .95), (-.52, .4, .475), W, bevel=.03); box((1.1, 1.0, .55), (.60, .4, .275), W, bevel=.03); text('1', .42, (-.52, -.115, .50), gd, depth=.01); text('2', .30, (.60, -.115, .28), sv, depth=.01); q = person(skin='#c98a62', hair='#8a8a8a', shirt='#5a7fd0', pants='#8fa8dc', shoes='#f2f2f2', style='short', face='happy', stache='#8a8a8a'); lids(q); c = chair(); c.scale = (.80,) * 3; p = grandpa(); c.location = (.60, .42, .55); sitdown(p, c); cp = empty(); lathe([(0, 0), (.07, 0), (.07, .02), (.02, .04), (.02, .09), (.09, .15), (.11, .27), (.10, .27), (.08, .16), (0, .11)], gd, parent=cp); [_torus(.05, .011, (s * .115, 0, .20), gd, cp, (pi / 2, 0, 0)) for s in (1, -1)]; bd = box((.66, .03, .28), (0, 0, 0), mat('paper', '#fffdf4', .8), bevel=.01); bt = text('93 dB', .175, (0, 0, 0), mat('ink', '#1f2a36', .6), depth=.001); b2 = box((.66, .03, .28), (0, 0, 0), mat('paper', '#fffdf4', .8), bevel=.01); b3 = text('90 dB', .175, (0, 0, 0), mat('ink', '#1f2a36', .6), depth=.001); Z = Zs(5, .15); [cloud(l, s, cloud_mat(), i) for i, (l, s) in enumerate((((-5, 24, 8), 3), ((6, 30, 11), 4)))]; cam = Cam(34)
    def f(t, L):
        stand(q); q['root'].location = (-.52, .42, .95); q['root'].rotation_euler.z = pi; u = ease((t - .25) / .3); arm(q, 1, 2.9 * u, -.40 * u, .1); arm(q, 0, .2, .3, 1.5); q['head'].rotation_euler = (.06, .08 * math.sin(t * 3), .45 * ease((t - 1.5) / .25)); blink_p(q, t, (.9, 2.1)); bpy.context.view_layer.update(); cp.location = q['elbows'][1].matrix_world @ Vector((0, 0, -.30)); cp.location.z += .0; asleep(p, t, 1, .6); h = mouth(p); Z.put(t, h + Vector((.1, 0, .2)), .5, .8); e = ease((t - 1.9) / .2); bd.location = (-.52, -.18, 1.02); bt.location = (-.52, -.20, 1.02); e2 = ease((t - .5) / .2); b2.location = (.60, -.18, .68); b3.location = (.60, -.20, .68); [setattr(o, 'scale', (max(.001, e),) * 3) for o in (bd, bt)]; [setattr(o, 'scale', (max(.001, e2),) * 3) for o in (b2, b3)]; cam.put(lerp((.3, -5.0, 1.75), (.1, -4.3, 1.75), ease(t / L)), (.05, .3, 1.55), None, .012, t)
    return f
def s_five():
    """A real jackhammer, out of work, looking on."""
    r, c, p = scene(); R = Rings(5); w = person(skin='#8a5636', hair='#1a1210', shirt='#ff7a1f', pants='#3a4a66', shoes='#c98a3a', style='short', face='wow'); lids(w); lathe([(.235, .0), (.215, .07), (.15, .135), (0, .155)], mat('hard', '#ffd23f', .35, coat=.5), (0, -.005, .215), w['head']); ear(w, '#e8362c'); J = empty(); K = mat('jh', '#f2b01e', .4, coat=.3); dk = mat('jd', '#2d3036', .5, .5); cyl(.085, .50, (0, 0, .72), K, parent=J); cyl(.05, .22, (0, 0, .36), dk, parent=J); cyl(.024, .32, (0, 0, .14), dk, .006, J, (pi, 0, 0)); box((.56, .05, .05), (0, 0, 1.0), dk, parent=J, bevel=.015); R_ = RR(3); cr = mat('chipm', '#6a4020', .8); C = [(box((.05, .04, .03), (0, 0, 0), cr), R_.uniform(-1.2, 1.2), R_.uniform(-1.0, .2), R_.uniform(.8, 2.0), R_.uniform(0, .5)) for _ in range(18)]; cam = Cam(33, 8)
    def f(t, L):
        k, b = asleep(p, t + .7, 1.5, 1.0); z = .035 * abs(math.sin(t * 58)) * (.35 + .65 * b); c.location.z = z; p['root'].location.z = -.28 + z; h = mouth(p); R.put(t + .7, h, 1.0, 7, 2.4); rattle(r, .35 + .65 * b, t, 1.6); stand(w); w['root'].location = (-1.0, -.30, 0); w['root'].rotation_euler.z = pi - .35; J.location = (-.92, -.72, 0); J.rotation_euler.z = -.35; arm(w, 0, .95, -.02, .55); arm(w, 1, .95, -.02, .55); w['head'].rotation_euler = (-.05, 0, .25 + .65 * ease((t - .4) / .2)); blink_p(w, t, (1.1,))
        for i, (o, vx, vy, vz, d) in enumerate(C): a = (t + d) % .5; o.location = (vx * a * .8, -.35 + vy * a, .03 + vz * a - 4.9 * a * a); o.rotation_euler = (a * 20, a * 14, i)
        cam.put(lerp((-.1, -4.3, 1.35), (-.25, -3.8, 1.3), ease(t / L)), (-.30, 0, 1.02), (0, 0, 1.1), .03 + .05 * b, t * 7)
    return f
def s_ten():
    """Night ten. Off goes the roof."""
    street(); W = mat('hwall', '#f4ead6', .85, vary=.05); box((8, .2, 4.2), (0, 6.4, 2.1), W); [box((.2, 7, 4.2), (q * 3.9, 2.9, 2.1), W) for q in (1, -1)]; [box((2.6, .2, 4.2), (q * 2.7, -.6, 2.1), W) for q in (1, -1)]; box((2.9, .2, 1.5), (0, -.6, 3.45), W); dr = box((1.1, .1, 2.6), (-.75, -.62, 1.3), mat('door', '#3f8f86', .4)); gl = mat('wlit', '#ffcf8a', .3, emit=2.0); [box((1.3, .06, 1.3), (q * 2.6, -.72, 2.1), gl) for q in (1, -1)]; box((1.0, .06, 2.0), (.75, -.6, 1.7), gl); wf = mat('sk', '#fff6e6', .5); [box(s, l, wf) for s, l in (((1.5, .05, .1), (-2.6, -.76, 1.4)), ((1.5, .05, .1), (2.6, -.76, 1.4)), ((.07, .05, 1.3), (-2.6, -.76, 2.1)), ((.07, .05, 1.3), (2.6, -.76, 2.1)))]; RF = empty((0, 2.9, 4.2)); rm = mat('rooft', '#b5452e', .8, bump=.7, bump_scale=5, vary=.3); [box((9.2, 4.9, .25), (0, q * 2.0, 1.3), rm, (-q * .62, 0, 0), RF) for q in (1, -1)]; gb = bpy.data.meshes.new('g'); gb.from_pydata([(x, y, z) for x in (-3.9, 3.9) for y, z in ((-3.5, 0), (3.5, 0), (0, 2.45))], [], [(0, 1, 2), (5, 4, 3)]); gb.materials.append(W); o = bpy.data.objects.new('g', gb); bpy.context.collection.objects.link(o); o.parent = RF; box((.8, .8, 1.6), (2.2, .6, 2.4), mat('brick', '#a5573a', .9), parent=RF); R_ = RR(5); D = [(box((.5, .3, .06), (0, 0, 0), rm), R_.uniform(-4, 4), R_.uniform(-3, 1), R_.uniform(5, 11), R_.uniform(0, .25)) for _ in range(34)]; dm = mat('dst', '#f4ead6', 1, sss=.3, emit=.1); see_through(dm, dm.node_tree.nodes['Principled BSDF'].outputs[0], .35); P = [(ball(1, (0, 0, -99), dm, seg=20), i * 2 * pi / 46 * 3.1) for i in range(46)]; R = Rings(5, '#ffffff', .4, 1.0); cam = Cam(28)
    def f(t, L):
        go = max(0, t - 1.45); pre = .05 * math.sin(t * 60) * ease(t / 1.4) * (go == 0); RF.location = (pre + .9 * go, 2.9 + 2 * go, 4.2 + .12 * abs(math.sin(t * 22)) * ease(t / 1.2) * (go == 0) + 13 * go - 2.2 * go * go); RF.rotation_euler = (.5 * go, .55 * go, .9 * go); dr.rotation_euler = (0, 0, .03 * math.sin(t * 50))
        for i, (o, x, y, z, d) in enumerate(D): a = max(0, go - d * .4); o.hide_render = a <= 0; o.location = (x * (.6 + a * 1.1), 2.9 + y * (.6 + a), 4.3 + z * a - 4.9 * a * a); o.rotation_euler = (a * 7 + i, a * 5, i)
        for o, a in P: k = min(1, go / 1.3); o.hide_render = go <= 0; r = 3.4 + (2.4 + 1.6 * math.sin(a * 11)) * (1 - (1 - k) ** 2); o.location = (r * math.cos(a), 2.9 + r * .8 * math.sin(a), 4.3 + .6 * k); o.scale = ((.25 + (.35 + .5 * abs(math.sin(a * 7.3))) * k) * max(.05, 1 - k ** 3),) * 3; o.location.z += .5 * math.sin(a * 5.1) * k
        for i, o in enumerate(R.o): a = (go * 1.5 - i * .18); o.hide_render = not 0 < a < 1; a = max(.01, min(1, a)); o.rotation_euler = (0, 0, 0); o.location = (0, 2.9, 4.4 + 8 * a); o.scale = (1 + 4 * a,) * 3
        cam.put(lerp((1.2, -15.5, 2.6), (.4, -13.8, 2.9), ease(t / L)), (0, 2, lerp(3.9, 6.8, ease((t - 1.4) / .9))), None, .03 + .35 * math.exp(-go * 3.5) * (go > 0), t * 5)
    return f
def s_twelve():
    """Night twelve. The neighbourhood leans away."""
    street(3); bare(); g = empty((0, .6, .22)); c = chair(g); p = grandpa(); sitdown(p, g); R = Rings(5, '#ffffff', .45, .5); T = [tree((x, y, 0), 4.2, None, 20 + i, '#4a8a34') for i, (x, y) in enumerate(((-4.9, -1.8), (5.0, -1.5)))]; N = [person(shirt=s, skin=k, hair=h, face='wow', style=st) for s, k, h, st in (('#2f6fd0', '#8a5636', '#1a1210', 'curly'), ('#ff8a3a', '#f0c6a4', '#c8752c', 'bun'))]; [(lids(q), ear(q, c_)) for q, c_ in zip(N, ('#e8362c', '#ffcf3a'))]; ca = carm('#4aa3e0'); R_ = RR(8); L_ = [(ball((.07, .05, .01), (0, 0, 0), mat('leafs%d' % (i % 2), ('#5a9a3a', '#8ab84a')[i % 2], .8), seg=8), R_.uniform(-4, 4), R_.uniform(-3, 3), R_.uniform(.3, 4), R_.uniform(0, 1)) for i in range(50)]; cam = Cam(38)
    def f(t, L):
        k, b = asleep(p, t + .6, 1.5, .62); h = mouth(p); R.put(t + .6, h, .62, 8, 5.0, (0, -1, .05)); [(setattr(o.rotation_euler, 'x', .12 + .34 * b + .03 * math.sin(t * 20)), setattr(o.rotation_euler, 'y', q * (.05 + .22 * b))) for o, q in zip(T, (-1, 1))]; ca.location = (2.75, -7.2 - .5 * b, .04 + .07 * b * abs(math.sin(t * 25))); ca.rotation_euler = (.05 * b, 0, pi / 2)
        for i, q in enumerate(N): stand(q); s = (-1, 1)[i]; q['root'].location = ((-2.0, -1.0)[i], -5.3 - .3 * b, .06); q['root'].rotation_euler = (.34 * b, 0, (.0, .1)[i]); [arm(q, j, 1.0 + .5 * b, .4, .3) for j in (0, 1)]; q['legs'][0].rotation_euler.x = .35 * b
        for o, x, y, z, d in L_: a = (t * .9 + d) % 1; o.location = (x, .5 - 8 * a, z + .5 * math.sin(a * 9 + d * 7)); o.rotation_euler = (a * 20, a * 13, d * 6)
        cam.put(lerp((1.0, -14.6, 3.0), (.3, -12.9, 2.6), ease(t / L)), lerp((-.3, 0, 1.75), (-.25, 0, 1.55), ease(t / L)), None, .02 + .10 * b, t * 5)
    return f
def s_miles():
    """Krakatoa, a hundred miles from anyone's ears."""
    sky('#2b5fb0', '#9cc6ea', '#ffe0b0', .95); sun((.9, .2, -.6), 4.6, '#fff0d4', .015); bpy.context.scene.view_settings.exposure = .9; from kit2 import water_mat; box((900, 900, 1), (0, 200, -.5), water_mat('#1c7fa8', .12, .5, 1.0, .12, 'sea')[0]); v = lathe([(0, 9.2), (1.6, 9.4), (2.3, 10.2), (4.2, 7.5), (7.5, 4), (12, 1.2), (16, 0)], mat('volc', '#6a5346', .95, bump=1, bump_scale=.6, vary=.45), (0, 60, 0)); lv = mat('lava', '#ff6a1f', .5, emit=5); cyl(1.7, .4, (0, 60, 9.5), lv); [tube([(x * .35, 58.2, 9.8), (x, 55.5, 6.2), (x * 1.6, 52.2, 3.2)], .32, lv) for x in (-1.3, .6)]; sm = mat('smk', '#8a7f7c', 1, sss=.2); s2 = mat('smk2', '#d8cfc8', 1, sss=.3); P = [ball(1, (0, 0, -99), (sm, s2)[i % 2], seg=24) for i in range(26)]; R = [_torus(1, .009, (0, 0, -99), mat('shk', '#ffffff', .5, emit=.8), None) for _ in range(3)]; gr = mat('isl', '#4f8a3a', .95, bump=.6, bump_scale=1); [ball((r, r * .7, r * .2), (x, y, -.1), gr) for x, y, r in ((-16, 50, 6), (18, 64, 8))]; cam = Cam(36)
    def f(t, L):
        for i, o in enumerate(P): a = (t * .5 + i / 26) % 1; an = i * 2.4; r = 1 + 7 * a ** 1.2; o.location = (r * .55 * math.cos(an), 60 + r * .4 * math.sin(an), 10 + 16 * a ** .7); o.scale = (1.5 + 3.6 * a,) * 3
        for i, o in enumerate(R): a = (t * .8 + i / 3) % 1; o.location = (0, 60, .3); o.scale = (14 + 45 * a,) * 2 + (1,)
        cam.put((lerp(2, 0, t / L), -6, 4.2), (0, 60, 9.0), None, .25, t * 4)
    return f
def s_fifteen():
    """Night fifteen: the gauge."""
    world('#23324a', .5); bpy.context.scene.view_settings.exposure = .9; g = empty(); br = mat('brass', '#d9a63a', .25, .95); o = lathe([(0, -.10), (1.06, -.10), (1.12, -.03), (1.10, .06), (1.0, .06), (1.0, .0), (0, .0)], br, parent=g); o.rotation_euler = (pi / 2, 0, 0); f_ = cyl(1.0, .01, (0, -.006, 0), mat('gface', '#fff8e6', .5, emit=.15), parent=g, rot=(pi / 2, 0, 0)); ink, rd = mat('ink', '#1f2a36', .6), mat('gred', '#e0362c', .5, emit=.3); A = lambda v: -2.1 + 4.2 * (v - 60) / 150
    for v in range(60, 201, 10): a = A(v); box((.02 if v % 20 else .035, .01, .09 if v % 20 else .14), (.90 * math.sin(a), -.02, .90 * math.cos(a)), rd if v > 190 else ink, (0, a, 0), g)
    for v in (60, 100, 140, 180): a = A(v); text(str(v), .15, (.68 * math.sin(a), -.02, .68 * math.cos(a)), ink, parent=g, depth=.002)
    tube([(.955 * math.sin(a), -.02, .955 * math.cos(a)) for a in (A(194) + i * (A(210) - A(194)) / 10 for i in range(11))], .028, rd, g); text('DECIBELS', .11, (0, -.02, -.42), ink, parent=g, depth=.002); n = empty((0, -.05, 0), g); me = bpy.data.meshes.new('nd'); me.from_pydata([(-.05, 0, -.15), (.05, 0, -.15), (.012, 0, .84), (-.012, 0, .84)], [], [(0, 1, 2, 3)]); me.materials.append(rd); ob = bpy.data.objects.new('nd', me); bpy.context.collection.objects.link(ob); ob.parent = n; ball((.09, .04, .09), (0, -.02, 0), br, n); m = mat('steam', '#ffffff', 1, emit=.4); see_through(m, m.node_tree.nodes['Principled BSDF'].outputs[0], .5); S = [ball(.1, (0, 0, -9), m, seg=16) for _ in range(14)]; area((-2, -3, 3), (0, 0, 0), 1.5, 170, '#fff0d8'); area((2.5, -2, -1), (0, 0, 0), 1.2, 45, '#9fc4ff'); pt((1.3, -.8, .2), 14, '#ff6a4a', .2); cam = Cam(36)
    def f(t, L):
        v = 180 + 14 * ease((t - .2) / 1.5); j = ease((t - .9) / .6); n.rotation_euler.y = A(v) + .02 * math.sin(t * 60) * j; g.location = (.015 * j * math.sin(t * 55), 0, .015 * j * math.sin(t * 47)); g.rotation_euler.y = .02 * j * math.sin(t * 50)
        for i, o in enumerate(S): a = (t * 1.6 + i / 14) % 1; s = (1, -1)[i % 2]; o.hide_render = t < 1.1; o.location = (s * (1.1 + .7 * a), 0, .55 + .5 * a); o.scale = (.4 + 2 * a,) * 3
        cam.put(lerp((.15, -5.4, .25), (.25, -3.9, .2), ease(t / L)), lerp((0, 0, .05), (.15, 0, .15), ease(t / L)), None, .01 + .02 * j, t * 5)
    return f
def s_limit():
    """Air squeezed into waves; the gaps empty out and it can go no further."""
    sky('#0d2a5c', '#1f5aa8', '#3f8fd0', .9); bpy.context.scene.view_settings.exposure = .9; sun((.8, .1, -.5), 4, '#fff4e0', .03); R_ = RR(2); m = [mat('air%d' % i, c, .25, coat=.5, emit=.15) for i, c in enumerate(('#ffffff', '#9fe0ff', '#ffb35a'))]; B = [(ball(R_.uniform(.065, .10), (0, 0, 0), m[i % 3], seg=14), R_.uniform(0, 1), R_.uniform(-1.3, 1.3), R_.uniform(-.5, .9)) for i in range(330)]; text('194', .55, (0, .9, 1.85), mat('lim', '#ffd23f', .5, emit=1.2), depth=.03); text('THE LIMIT IN AIR', .17, (0, .9, 1.42), mat('limw', '#ffffff', .6, emit=.8), depth=.004); cam = Cam(36)
    def f(t, L):
        k = .15 + .80 * ease(t / 2.0); n = 3.0
        for o, u, z, y in B: q = (u - t * .30) % 1; x = q - k / (2 * pi * n) * math.sin(2 * pi * n * q); o.location = ((x - .5) * 4.6, y, z * .95 - .35)
        cam.put(lerp((.3, -6.2, .6), (0, -5.4, .5), ease(t / L)), (0, 0, .42), None, .01 + .03 * k, t * 4)
    return f
def s_wave():
    """A dome of pressed air rolls out over the town."""
    street(5); bare(k=.6); g = empty((0, 1, .22)); c = chair(g); p = grandpa(); sitdown(p, g); m = bpy.data.materials.new('dome'); m.use_nodes = True; fr = m.node_tree.nodes.new('ShaderNodeEmission'); fr.inputs[0].default_value = rgb('#eaf6ff'); fr.inputs[1].default_value = 1.6; mx = see_through(m, fr.outputs[0], .8); lw = m.node_tree.nodes.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .25; iv = m.node_tree.nodes.new('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = .97; m.node_tree.links.new(lw.outputs[1], iv.inputs[1]); m.node_tree.links.new(iv.outputs[0], mx.inputs[0]); S = ball(1, (0, 1, .5), m, seg=96); S.visible_shadow = False; dm = mat('dst', '#e9dfc8', 1, sss=.3, emit=.08); D = [(ball(1, (0, 0, -99), dm, seg=16), i * 2 * pi / 110) for i in range(110)]; C = [carm(q) for q in ('#4aa3e0', '#e0452e')]; H = [o for o in bpy.data.objects if o.name.startswith('house')]; cam = Cam(26)
    def f(t, L):
        asleep(p, t + 1.0, 1.5, .5); a = max(0, t - .2); r = .6 + 15 * (1 - math.exp(-a * 1.5)) + 3 * a; S.scale = (r, r, r * .8); S.hide_render = a <= 0
        for i, (o, q) in enumerate(D): o.location = ((r + .9 * math.sin(i * 2.7)) * math.cos(q), 1 + (r + .9 * math.sin(i * 2.7)) * math.sin(q), .3 + .2 * math.sin(i * 3)); o.scale = ((.2 + .035 * r) * (.5 + 1.1 * abs(math.sin(i * 1.9))),) * 3; o.hide_render = a <= 0
        for i, o in enumerate(C): x = (-3.5, 4)[i]; d = math.hypot(x, 8.5); hit = max(0, a - .48 - i * .05); o.location = (x, -7.5 - 3.5 * (1 - math.exp(-hit * 2.5)), .04 + max(0, 3.2 * hit - 5 * hit * hit)); o.rotation_euler = (1.6 * min(hit, .6), .6 * hit, pi / 2 + hit)
        for h in H: d = math.hypot(h.location.x, 5.5); hit = max(0, a - .75); h.rotation_euler.y = (1 if h.location.x > 0 else -1) * .16 * ease(hit / .2) * math.exp(-hit * .6)
        cam.put(lerp((0, -24, 11), (0, -29, 15), ease(t / L)), (0, 0, lerp(1.5, 2.4, ease(t / L))), None, .05 + .5 * math.exp(-a * 2.5) * (a > 0), t * 6)
    return f
def yard(seed=2): street(seed); bare(k=.45); g = empty((0, .6, .22)); c = chair(g); p = grandpa(); sitdown(p, g); return g, p
def s_army():
    """Trumpet, megaphone, tank-sized bell. Nothing."""
    g, p = yard(); A = [troop(i) for i in range(3)]; br = mat('brass', '#f2b93a', .2, .9); wh = mat('mega', '#ffffff', .4, coat=.4); rd = mat('megr', '#e0362c', .4); T = empty(); tube([(0, 0, 0), (0, .35, 0), (0, .62, .0)], .018, br, T); o = lathe([(.016, 0), (.03, .10), (.10, .22), (.105, .22), (.03, .09), (.0, 0)], br, parent=T); o.rotation_euler = (-pi / 2, 0, 0); o.location = (0, .60, 0); _torus(.07, .014, (0, .34, -.05), br, T, (0, pi / 2, 0)); M = empty(); o = lathe([(.04, 0), (.05, .12), (.16, .42), (.165, .42), (.05, .10), (0, 0)], wh, parent=M); o.rotation_euler = (-pi / 2, 0, 0); _torus(.163, .018, (0, .42, 0), rd, M, (pi / 2, 0, 0)); cym = [cyl(.19, .012, (0, 0, 0), br, rot=(0, pi / 2, 0)) for _ in (0, 1)]; R = Rings(4, '#ffe08a', .35, .2); R2 = Rings(4, '#ffe08a', .35, .2); Z = Zs(5, .17); cam = Cam(34)
    def f(t, L):
        asleep(p, t, .6, .7); h = mouth(p); Z.put(t, h + Vector((.1, 0, .25)), .6, .9); k = .06 * abs(math.sin(t * 16))
        for i, q in enumerate(A): stand(q); q['root'].location = ((-1.15, 1.15, .05)[i], (.1, .1, 1.75)[i], .22 + k * (i != 2)); q['root'].rotation_euler.z = (-1.35, 1.35, pi)[i]; q['head'].rotation_euler = (.1, 0, 0); blink_p(q, t, (.7 + i * .1,))
        [arm(A[0], i, 1.55, -.28, .25) for i in (0, 1)]; [arm(A[1], i, 1.55, -.28, .25) for i in (0, 1)]; cl = abs(math.sin(t * 12)); [arm(A[2], i, 2.2, -.05 - .0 * cl, .55) for i in (0, 1)]; A[2]['arms'][0].rotation_euler.y = -.55 * cl + .05; A[2]['arms'][1].rotation_euler.y = .55 * cl - .05; bpy.context.view_layer.update()
        for q, o, y in ((A[0], T, .30), (A[1], M, .28)): o.matrix_world = q['head'].matrix_world @ __import__('mathutils').Matrix.Translation((0, y * .62, .06)); o.scale = (1, 1, 1)
        for i, o in enumerate(cym): o.location = A[2]['elbows'][i].matrix_world @ Vector(((-.03, .03)[i], 0, -.30)); o.rotation_euler = (0, pi / 2 + (-.5, .5)[i] * cl, 0)
        for rr, x, s in ((R, -.62, 1), (R2, .62, -1)): rr.put(t * 1.3, (x, .45, 1.55), 2.2, 1.6, .55, (s, 0, 0)); [setattr(o, 'rotation_euler', (0, pi / 2, 0)) for o in rr.o]
        cam.put(lerp((.1, -4.9, 1.75), (0, -4.3, 1.65), ease(t / L)), (0, .6, 1.38), None, .03, t * 5)
    return f
def s_labs():
    """Feather, clipboard, gigantic alarm clock. Also nothing."""
    g, p = yard(4); A = [boffin(i) for i in range(2)]; ck = empty(); rd = mat('clk', '#e8362c', .3, coat=.7); o = cyl(.50, .28, (0, 0, .68), rd, parent=ck, rot=(pi / 2, 0, 0)); cyl(.43, .02, (0, -.15, .68), mat('clf', '#fffdf4', .5, emit=.2), parent=ck, rot=(pi / 2, 0, 0)); ink = mat('ink', '#1f2a36', .6); [box((.03, .01, .08), (.36 * math.sin(a), -.165, .68 + .36 * math.cos(a)), ink, (0, a, 0), ck) for a in (i * pi / 6 for i in range(12))]; box((.035, .012, .27), (0, -.17, .81), ink, parent=ck); box((.035, .012, .20), (.08, -.172, .73), ink, (0, .9, 0), ck); br = mat('brass', '#f2b93a', .2, .9); [ball((.20, .20, .13), (s * .27, 0, 1.22), br, ck, (0, s * .5, 0)) for s in (1, -1)]; hm = empty((0, 0, 1.20), ck); cyl(.02, .2, (0, 0, .08), ink, parent=hm); ball(.055, (0, 0, .2), ink, hm); [tube([(s * .25, 0, .3), (s * .38, 0, 0)], .035, br, ck) for s in (1, -1)]; fe = empty(); ball((.035, .012, .20), (0, 0, .22), mat('fea', '#ffffff', .8, sss=.3), fe); cyl(.006, .2, (0, 0, 0), mat('fq', '#e6c27a', .5), parent=fe); Z = Zs(5, .17); R = Rings(4, '#ffe08a', .35, .3); cam = Cam(34)
    def f(t, L):
        k, b = asleep(p, t + .2, .6, .7); h = mouth(p); Z.put(t, h + Vector((.1, 0, .25)), .6, .9); ck.location = (-1.25 + .03 * math.sin(t * 60), .35, .22 + .07 * abs(math.sin(t * 24))); ck.rotation_euler = (0, .06 * math.sin(t * 50), .45); hm.rotation_euler.y = .7 * math.sin(t * 60); R.put(t * 1.2, (-1.25, .1, 1.5), 1.8, 3.2, .4, (0, -.5, .3)); q = A[0]; stand(q); q['root'].location = (1.05, .15, .22); q['root'].rotation_euler.z = 1.25; arm(q, 0, 1.45, .0, .25); arm(q, 1, .5, .3, 1.5); q['body'].rotation_euler.x = -.12; bpy.context.view_layer.update(); fe.location = q['elbows'][0].matrix_world @ Vector((0, .03, -.29)); fe.rotation_euler = (0, -1.1 + .35 * math.sin(t * 15), 0); q['head'].rotation_euler = (-.1, 0, .1); q = A[1]; stand(q); q['root'].location = (.42, 1.75, .22); q['root'].rotation_euler.z = pi - .1; [arm(q, i, 2.3, -.05, 2.1) for i in (0, 1)]; q['head'].rotation_euler = (-.1, .1 * math.sin(t * 9), .1); [blink_p(q, t, (.4 + .3 * i, 1.2)) for i, q in enumerate(A)]; cam.put(lerp((-.1, -4.9, 1.75), (-.1, -4.3, 1.65), ease(t / L)), (-.08, .6, 1.35), None, .025, t * 5)
    return f
def s_walk():
    """Mia, entirely calm, walks past everyone."""
    g, p = yard(6); A = [troop(0), boffin(1), troop(2), boffin(0)]; m = mia('happy', True); T, s_, l = tv((1.45, -1.6, .225), pi * .78); Z = Zs(4, .16); cam = Cam(34)
    def f(t, L):
        asleep(p, t, .6, .6); h = mouth(p); Z.put(t, h + Vector((.1, 0, .25)))
        for i, q in enumerate(A): stand(q); q['root'].location = ((-1.35, -2.15, 1.35, 2.15)[i], (1.5, 1.0, 1.7, 1.2)[i], .22); q['root'].rotation_euler.z = pi + (-.35, -.5, .35, .5)[i]; [arm(q, j, .5, .35, 1.0) for j in (0, 1)]; q['head'].rotation_euler = (-.08, 0, lerp((-.9, -1.0, .2, .2)[i], (.5, .6, -.3, -.2)[i], ease(t / L)) * -.6); blink_p(q, t, (.5 + i * .3,))
        x = lerp(-1.9, .72, t / L); z = walk(m, t, 2.3, .6); m['root'].location = (x, -1.5, .235 + z); m['root'].rotation_euler.z = -pi / 2 - .25; m['head'].rotation_euler = (.0, 0, -.35); blink_p(m, t, (.9,)); cam.put(lerp((-.35, -6.1, 1.45), (.2, -5.5, 1.35), ease(t / L)), lerp((-.25, 0, 1.2), (.12, 0, 1.15), ease(t / L)), None, .015, t)
    return f
def s_off():
    """Click."""
    g, p = yard(6); m = mia('happy', True); T, s_, l = tv((.35, -.9, .225), .12); e = s_.data.materials[0].node_tree.nodes['Principled BSDF']; cam = Cam(40, 5)
    def f(t, L):
        k = ease((t - .55) / .12); e.inputs['Base Color'].default_value = tuple(x * (1 - .93 * k) for x in rgb('#9fd4ff')[:3]) + (1,); e.inputs['Emission Strength'].default_value = 3.2 * (1 - k) * (1 + .15 * math.sin(t * 30)); s_.scale = (1, 1, 1); l.data.energy = 9 * (1 - k); asleep(p, t, .5, .6); stand(m); m['root'].location = (-.42, -1.05, .225); m['root'].rotation_euler.z = -pi / 2 - .55; r = ease((t - .15) / .3) * (1 - ease((t - .85) / .25)); arm(m, 0, .2 + 1.15 * r, .0, .3); arm(m, 1, .2, .1, .3); m['head'].rotation_euler = (.0, 0, .1 - .55 * ease((t - .8) / .2)); blink_p(m, t, (.5, 1.25)); cam.put(lerp((.05, -4.3, 1.4), (.02, -3.8, 1.35), ease(t / L)), (.02, -.5, 1.12), (0, -1, .9), .006, t)
    return f
def s_hey():
    """Wide awake, instantly."""
    world('#eaf4ff', .5); street(6); bare(k=.45); g = empty((0, .6, .22)); c = chair(g); p = grandpa(); sitdown(p, g); cam = Cam(44, 5)
    def f(t, L):
        sit(p, .12, -1.25, 1.42); u = ease(t / .12); p['body'].rotation_euler.x = lerp(.30, -.06, u) + .05 * math.exp(-t * 6) * math.sin(t * 40); p['head'].rotation_euler = (.06, .05 * math.sin(t * 9), .15 * math.sin(t * 5)); pn = ease((t - .3) / .2); arm(p, 0, .5, .35, 1.2); arm(p, 1, lerp(.5, 1.35, pn), .25, lerp(1.1, .25 + .2 * math.sin(t * 16), pn)); p['m'].scale = (1, 1, .5 + 1.1 * abs(math.sin(t * 13)) * (t < 1.3)); [setattr(o, 'hide_render', True) for o in p['shut']]; blink_p(p, t, (.9,)); z = math.exp(-t * 9); cam.put(lerp((.1, -2.9, 1.72), (.0, -2.5, 1.66), ease(t / L)), (0, .6, 1.42), (0, .3, 1.5), .01 + .05 * z, t * 4)
    return f
def s_family():
    """Everyone else, one shared look."""
    street(6); bare(k=.45); A = [boffin(1, 'happy'), troop(1), boffin(0, 'happy')]; m = mia(); cam = Cam(38, 5)
    def f(t, L):
        for i, q in enumerate(A): stand(q); q['root'].location = ((-.66, .0, .66)[i], (.3, .62, .3)[i], .22); q['root'].rotation_euler.z = pi + (-.15, 0, .15)[i]; [arm(q, j, .15, .1, .25) for j in (0, 1)]; n = .14 * math.sin(t * 8 + i * .7) * ease((t - .3) / .3); q['head'].rotation_euler = (n, .0, 0); blink_p(q, t, (.7 + .1 * i,))
        stand(m); m['root'].location = (0, -.35, .22); m['root'].rotation_euler.z = pi; u = ease((t - .15) / .2); [arm(m, j, .25 + .25 * u, .12 + .45 * u, .4 + 1.1 * u) for j in (0, 1)]; m['head'].rotation_euler = (.02, .16 * u, 0); blink_p(m, t, (.55, 1.1)); cam.put(lerp((.05, -4.2, 1.6), (0, -3.6, 1.55), ease(t / L)), (0, .2, 1.40), (0, 0, 1.4), .006, t)
    return f
def s_cta():
    """Asleep again. Tiptoe."""
    street(7, True); bare(k=.45); g = empty((0, .6, .22)); c = chair(g); p = grandpa(); sitdown(p, g); m = mia('happy', True); L_ = empty((-1.15, .9, .22)); cyl(.016, 1.45, (0, 0, .74), mat('lb', '#c9962e', .3, .8), parent=L_); cyl(.15, .03, (0, 0, .015), mat('lb', '#c9962e', .3, .8), parent=L_); lathe([(.24, 1.38), (.13, 1.68), (.125, 1.68), (.235, 1.38)], mat('shade', '#ffe3a8', .8, emit=1.8), parent=L_); pt((0, -.05, 1.48), 30, '#ffcf8a', .12, L_); area((1.2, -4, 2.6), (0, .5, 1), 1.5, 150, '#ffe0c0'); Z = Zs(6, .17); R = Rings(4, '#ffffff', .5, .25); cam = Cam(36)
    def f(t, L):
        k, b = asleep(p, t, .8, .5); h = mouth(p); sn = t > 2.1; Z.put(t, h + Vector((.1, 0, .25)), .5, .9, 1.0 if sn else .55); R.put(t, h, .5, 4 if sn else 1.2, 1.4); stand(m); m['root'].location = (-.62, -.55, .0); m['root'].rotation_euler.z = pi - .05; m['root'].location.z = .225; s = ease((t - 1.0) / .25); arm(m, 0, lerp(.3, 1.05, s), .0, lerp(.3, 1.75, s), .55 * s); arm(m, 1, .2, .2, .4); tr = ease((t - 2.15) / .25) * (1 - ease((t - 3.1) / .25)); m['head'].rotation_euler = (.0, .1 * math.sin(t * 2), .75 * tr); blink_p(m, t, (.7, 1.9, 3.4)); q = .02 * b * sn; cam.put(lerp((-.1, -5.2, 1.65), (-.15, -4.1, 1.5), ease(t / L)), lerp((-.1, .4, 1.3), (-.15, .4, 1.25), ease(t / L)), None, .008 + q, t * 3)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
