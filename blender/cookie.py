"""Episode: She Always Shared Exactly Half Her Cookie.  Usage: python cookie.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. One kitchen table, top at z = .72. The children stand behind it (+Y) and face the camera (-Y). Nia is on the left, her brother on the right."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from kit import _new as new_
from octopus import world, pt, see_through, blinkk
from pizza import text
FPS = 24
SHOTS = {'hook': 3.3, 'knife': 2.0, 'dessert': 2.45, 'rule': 3.3, 'cut': 2.95, 'again': 2.15, 'crumb': 2.05, 'speck': 2.65, 'blood': 2.75, 'virus': 2.75, 'atom': 2.05, 'hide': 1.9, 'split': 1.2, 'nothing': 2.4, 'tiny': 2.1, 'half': 3.1, 'fresh': 4.15, 'share': 2.1, 'cta': 5.65}
FAST = {'split', 'hide', 'cut', 'again'}
TOP = .72
# ---------- kitchen ----------
def kitchen(evening=False):
    world('#ffe9cf', .55); bpy.context.scene.view_settings.exposure = .85; W = mat('wall', '#8fcfc4', .9, vary=.04); box((9, .2, 4), (0, 2.6, 2), W); box((9, 9, .1), (0, 0, -.05), mat('floor', '#d9a566', .45, bump=.3, bump_scale=3, vary=.15)); cb = mat('cab', '#fff6e6', .5); hd = mat('hnd', '#c9962e', .3, .8); ct = mat('ctr', '#b87843', .4, bump=.2, vary=.1); box((9, .7, .86), (0, 2.2, .43), cb); box((9, .76, .06), (0, 2.18, .89), ct, bevel=.01)
    for i in range(9): x = -3.6 + i * .9; box((.82, .03, .70), (x, 1.84, .44), cb, bevel=.02); cyl(.018, .16, (x + .28, 1.80, .60), hd);
    for x in (-2.5, -1.6, 1.6, 2.5): box((.84, .45, .8), (x, 2.3, 2.15), cb, bevel=.02); cyl(.018, .16, (x + .28, 2.05, 1.88), hd)
    box((1.5, .08, 1.15), (0, 2.5, 1.85), mat('wf', '#ffffff', .6), bevel=.02); box((1.34, .06, 1.0), (0, 2.47, 1.85), mat('sky', '#bfe6ff' if not evening else '#ffc98a', .5, emit=1.5)); [box(s, (0, 2.43, 1.85), mat('wf2', '#ffffff', .6)) for s in ((.05, .05, 1.0), (1.34, .05, .05))]; cu = mat('cur', '#ff8a5c', .9, sheen=.4); [[tube([(q * (.62 + .07 * i), 2.38, 2.42), (q * (.64 + .075 * i), 2.36, 1.9), (q * (.66 + .07 * i), 2.38, 1.36)], .04, cu) for i in range(4)] for q in (1, -1)]; tl = mat('tl', '#ffffff', .25, coat=.5); boxes([((.145, .02, .145), (-4.3 + (i % 56) * .155, 2.49, 1.0 + (i // 56) * .155)) for i in range(168)], tl)
    [lathe([(0, 0), (r, 0), (r, h), (r * .9, h + .02), (0, h + .02)], mat('jar%d' % i, c, .35, coat=.3), (x, 2.15, .92)) for i, (x, r, h, c) in enumerate(((-1.15, .09, .22, '#e4572e'), (-.93, .075, .17, '#ffb52e'), (1.05, .08, .2, '#3fa7ff')))]; pl = mat('leafp', '#4fa35a', .6, sss=.2); [ball((.04, .012, .10), (.82 + .05 * math.cos(a), 2.15 + .05 * math.sin(a), 1.12), pl, rot=(.5 * math.sin(a), .5 * math.cos(a), a), seg=12) for a in range(6)]; cyl(.055, .1, (.82, 2.15, .97), mat('pot', '#c8693a', .8), .065)
    box((.44, .32, .10), (9, 9, .05), mat('stepm', '#e0a050', .5), bevel=.012).name = 'step'
    wd = mat('table', '#c98a4b', .35, bump=.25, bump_scale=4, vary=.18, coat=.3); box((1.7, .95, .05), (0, 0, TOP - .025), wd, bevel=.02); [box((.07, .07, TOP), (x * .76, y * .40, TOP / 2 - .02), wd, bevel=.01) for x in (1, -1) for y in (1, -1)]; area((-2.2, -2.6, 2.9), (0, .2, .9), 1.8, 110, '#fff2dc'); area((2.4, -1.8, 2.0), (0, .3, .9), 1.2, 38, '#ffd9b0'); area((0, 2.2, 2.3), (0, 0, .9), 1.0, 42, '#dff2ff')
def plate(loc=(0, 0, TOP), r=.19, parent=None): return lathe([(0, .0), (r * .6, .0), (r, .025), (r * 1.01, .031), (r * .97, .031), (r * .6, .010), (0, .010)], mat('plate', '#f7fbff', .12, coat=.8), loc, parent)
# ---------- children ----------
def nia(face='happy'):
    p = person(skin='#8a5636', hair='#1a1210', shirt='#ffc02e', pants='#3f6fb0', shoes='#e4572e', style='short', face=face, scale=.70, sleeves=False, head=1.38); lids(p); h = p['head']; hm = mat('puff', '#1a1210', .7, bump=1, bump_scale=35); [ball((.095, .095, .09), (s * .165, -.03, .315), hm, h, seg=32) for s in (1, -1)]; [_torus(.045, .016, (s * .125, -.02, .275), mat('tie%d' % s, '#ff5f8a', .6), h, (0, s * .8, 0)) for s in (1, -1)]; return p
def bro(face='happy', pot=False):
    p = person(skin='#8a5636', hair='#1a1210', shirt='#39a86b', pants='#7a4a2a', shoes='#f2f2f2', style='curly', face=face, scale=.60, sleeves=False, head=1.45); lids(p); st = mat('stripe', '#f7f3e2', .85); [cyl(.176 - .004 * i, .035, (0, 0, .12 + i * .12), st, parent=p['body']).__setattr__('scale', (1, .70, 1)) for i in range(3)]
    if pot: pm = mat('pan', '#c9d2d8', .2, .9); g = p['pot'] = empty((0, -.02, .22), p['head']); lathe([(.225, 0), (.225, .17), (.20, .20), (0, .205), (0, .20), (.19, .19), (.215, .17), (.215, 0)], pm, parent=g); _torus(.226, .010, (0, 0, .005), pm, g); [tube([(s * .225, -.05, .12), (s * .29, 0, .12), (s * .225, .05, .12)], .014, mat('ph', '#22262b', .5), g) for s in (1, -1)]
    return p
NX, BX, KY = -.38, .40, .74
KID = []
def step():
    """Keep the wooden step under the small child whenever they stand on it."""
    o = bpy.data.objects.get('step')
    if o and KID: q = KID[-1]['root'].location; o.hide_render = not .05 < q.z < .3; o.location = (q.x, q.y, .05)
def stand2(a, b): KID.append(b); stand(a); stand(b); a['root'].location = (NX, KY, 0); b['root'].location = (BX, KY, .10); a['root'].rotation_euler = b['root'].rotation_euler = (0, 0, pi)
def hand(p, i): return p['elbows'][i].matrix_world @ Vector((0, .02, -.30))
# ---------- cookie, knife, atom ----------
def cookie(a0=0, a1=2 * pi, r=.11, h=.022, seed=3, parent=None, chips=15):
    """Cookie, or the slice of it between angles a0 and a1."""
    R = random.Random(seed); n = max(6, int(48 * (a1 - a0) / (2 * pi))); pr = [(.0, h), (.5, h * 1.06), (.82, h * .95), (.95, h * .7), (1.0, h * .38), (.96, .06 * h), (.0, 0)]; full = a1 - a0 > 6.2; vs, fs = [], []; m = len(pr)
    for i in range(n + 1): a = a0 + (a1 - a0) * i / n; w = 1 + .035 * math.sin(a * 5 + 1) + .02 * math.sin(a * 11); vs += [(r * q * w * math.cos(a), r * q * w * math.sin(a), z) for q, z in pr]
    for i in range(n):
        for j in range(m - 1): a, b = i * m + j, (i + 1) * m + j; fs.append((a, a + 1, b + 1, b))
    if not full: fs += [tuple(range(m))[::-1], tuple(n * m + j for j in range(m))]
    g = empty(parent=parent, name='cookie'); me = bpy.data.meshes.new('cookie'); me.from_pydata(vs, [], fs); me.polygons.foreach_set('use_smooth', [i < n * (m - 1) for i in range(len(fs))]); me.materials.append(mat('dough', '#d9953f', .8, bump=1, bump_scale=70, vary=.28)); o = bpy.data.objects.new('cookie', me); bpy.context.collection.objects.link(o); o.parent = g; cm = mat('chip', '#4a2412', .35, coat=.4)
    for i in range(chips):
        q, a = r * math.sqrt(R.uniform(.03, .80)), R.uniform(0, 2 * pi); d = (a - a0) % (2 * pi); mg = .010 / max(q, .01)
        if full or mg < d < (a1 - a0) - mg: ball((.0105 * r / .11, .0105 * r / .11, .007 * r / .11), (q * math.cos(a), q * math.sin(a), h * 1.02), cm, g, seg=14)
    return g
def knife(parent=None, s=1.0):
    """Table knife, blade along +Y, edge down."""
    g = empty(parent=parent, name='knife'); g.scale = (s,) * 3; bl = mat('blade', '#e3e9ee', .12, .95); box((.010, .17, .030), (0, .115, 0), bl, parent=g, bevel=.004); ball((.005, .03, .015), (0, .20, 0), bl, g, seg=24); cyl(.014, .12, (0, -.03, 0), mat('kh', '#e0362c', .4, coat=.5), .012, g, (pi / 2, 0, 0)); cyl(.016, .012, (0, .03, 0), mat('kb', '#c9962e', .3, .8), parent=g, rot=(pi / 2, 0, 0)); return g
class Atom:
    """Cookie-coloured nucleus, glowing, with electrons on rings. halves: two groups that can move apart."""
    def __init__(s, r=.06, glow=6):
        s.g = empty(name='atom'); R = random.Random(2); A, B = mat('pr', '#ffb347', .3, coat=.6, emit=1.2), mat('ne', '#ff7a2f', .3, coat=.6, emit=.9); s.h = [empty(parent=s.g) for _ in (0, 1)]; n = 14
        for i in range(n): z = 1 - 2 * (i + .5) / n; a = i * 2.4; q = math.sqrt(1 - z * z); v = (.62 * r * q * math.cos(a), .62 * r * q * math.sin(a), .62 * r * z); ball(r * .44, v, A if i % 2 else B, s.h[v[0] > 0], seg=24)
        e = mat('ring', '#8fe6ff', .5, emit=2.2); el = mat('el', '#dffaff', .3, emit=10); s.r = []; s.e = []
        for i, (rx, ry) in enumerate(((1.25, 0), (1.25, 1.05), (1.25, -1.05))): o = empty(parent=s.g); o.rotation_euler = (rx, ry, 0); _torus(r * 2.5, r * .035, (0, 0, 0), e, o); s.r.append(o); s.e.append(ball(r * .17, (0, 0, 0), el, o, seg=16))
        s.R = r * 2.5; s.l = pt((0, 0, 0), glow, '#ffc070', r, s.g)
    def put(s, t, loc, gap=0, ring=1):
        s.g.location = loc; s.g.rotation_euler.z = .5 * t if not gap else 0
        for i, q in enumerate(s.h): q.location = ((i * 2 - 1) * gap, 0, 0)
        for i, (o, e) in enumerate(zip(s.r, s.e)): a = t * (5 + i) + i * 2; e.location = (s.R * math.cos(a), s.R * math.sin(a), 0); o.scale = (max(.001, ring),) * 3
def grip(k, p, i, tilt=0, yaw=0):
    """Put the knife in hand i, blade pointing away from the elbow."""
    k.location = hand(p, i); k.rotation_euler = (tilt, 0, yaw)
# ---------- shots ----------
def s_hook():
    kitchen(); a, b = nia('wow'), bro('wow'); plate(); A = Atom(.055, 5); cam = Cam(35, 7); k = knife()
    def f(t, D):
        stand2(a, b); z = TOP + .28 + .012 * math.sin(t * 3); A.put(t, (0, -.02, z)); ln = ease(t / 1.6); [setattr(p['body'].rotation_euler, 'x', -.16 - .14 * ln) for p in (a, b)]; a['root'].rotation_euler.z = pi + .22; b['root'].rotation_euler.z = pi - .22; a['head'].rotation_euler = (.0, 0, .42); b['head'].rotation_euler = (.04, 0, -.42); arm(b, 0, .95, .15, .9); arm(b, 1, .95, .05, .9); arm(a, 1, .95, .1, .9); arm(a, 0, .25, .2, .3); k.location = (0, 0, -5); blink_p(a, t, (1.3, 2.7)); blink_p(b, t, (.8, 1.45)); cam.put(lerp((-.25, -1.75, 1.20), (.10, -1.15, 1.08), ease(t / D)), lerp((0, .2, .98), (0, .2, 1.00), ease(t / D)), (0, 0, z), .008, t)
    return f
def s_knife():
    """She raises the knife. He would rather she did not."""
    kitchen(); a, b = nia('happy'), bro('sad'); plate(); A = Atom(.055, 5); k = knife(s=1.15); cam = Cam(33, 8)
    def f(t, D):
        stand2(a, b); A.put(t + 3, (0, -.02, TOP + .28)); u = ease((t - .15) / .35); arm(a, 0, .9, .1, .9); arm(a, 1, lerp(.9, 2.85, u), lerp(.1, -.45, u), .25); a['head'].rotation_euler = (.0, 0, .35); a['body'].rotation_euler.x = -.08; bpy.context.view_layer.update(); k.location = hand(a, 1) + Vector((0, 0, .03)); k.rotation_euler = (lerp(0, 1.25, u), 0, -1.15 + .05 * math.sin(t * 5)); s = ease((t - .55) / .25); arm(b, 0, 2.3 * s, -.1, 1.5 * s + .2); arm(b, 1, 2.3 * s, -.1, 1.5 * s + .2); b['root'].location.x = BX + .10 * s; b['head'].rotation_euler = (.05, .12 * s, -.35); blink_p(a, t, (1.1,)); blink_p(b, t, (.5, 1.6)); cam.put(lerp((.1, -1.85, 1.18), (-.02, -1.65, 1.12), ease(t / D)), (0, .2, 1.03), (-.2, .4, 1.1), .008, t)
    return f
def s_dessert():
    """One hour earlier. Milk, napkins, one very good cookie."""
    kitchen(); a, b = nia(), bro(); plate(); c = cookie(); c.location = (0, 0, TOP + .012); ml = mat('milk', '#ffffff', .3, sss=.3); gl = mat('gls', '#dff2fb', .05, coat=1); [(cyl(.032, .09, (x, -.10, TOP + .05), ml), _torus(.034, .004, (x, -.10, TOP + .105), gl)) for x in (-.34, .34)]; st = mat('steam', '#ffffff', 1, emit=.4); see_through(st, st.node_tree.nodes['Principled BSDF'].outputs[0], .80); S = [ball(.02, (0, 0, 0), st, seg=16) for _ in range(8)]; cam = Cam(36, 6)
    def f(t, D):
        stand2(a, b); w = .03 * math.sin(t * 9); [(arm(p, 0, .95, .1, .95), arm(p, 1, .95, .1, .95)) for p in (a, b)]; a['head'].rotation_euler = (-.25, 0, .25); b['head'].rotation_euler = (-.20, 0, -.25); b['root'].location.z = .10 + abs(w); a['body'].rotation_euler.x = b['body'].rotation_euler.x = -.15; blink_p(a, t, (.8, 1.9)); blink_p(b, t, (1.3,))
        for i, o in enumerate(S): q = (t * .5 + i / 8) % 1; o.location = (.05 * math.sin(i * 2 + t), .02, TOP + .04 + .22 * q); o.scale = (.6 + 1.4 * q,) * 3; o.hide_render = q > .85
        cam.put(lerp((.05, -.62, 1.10), (.0, -1.55, 1.20), ease(t / 1.9)), lerp((0, .02, .78), (0, .25, .98), ease(t / 1.9)), lerp((0, 0, .75), (0, .5, 1.1), ease(t / 1.9)), .006, t)
    return f
def s_rule():
    """Nia has one rule. She has even put it on the wall."""
    kitchen(); a, b = nia(), bro(); plate(); c = cookie(); c.location = (0, 0, TOP + .012); pn = box((.78, .03, .50), (-.02, 2.02, 1.72), mat('paper', '#fffdf4', .8, emit=.12), bevel=.004); P = empty((-.02, 2.0, 1.72)); text('RULE 1', .105, (0, 0, .135), mat('r1', '#e0362c', .6), parent=P, depth=.001); text('SHARE', .125, (0, 0, -.01), mat('r2', '#2f5fa8', .6), parent=P, depth=.001); text('HALF', .125, (0, 0, -.145), mat('r2', '#2f5fa8', .6), parent=P, depth=.001); pn.rotation_euler.y = P.rotation_euler.y = .04; cam = Cam(34, 9)
    def f(t, D):
        stand2(a, b); a['root'].location.x = -.52; b['root'].location.x = .52; w = ease((t - 1.1) / .25); arm(a, 0, .5, .5, 1.5); arm(a, 1, lerp(.3, 2.2, w), lerp(.3, -.05, w), lerp(.4, .7, w)); a['head'].rotation_euler = (.05, 0, .15 * math.sin(t * 2)); b['head'].rotation_euler = (-.12 * math.sin(t * 7) * (t > 1.7) - .05, 0, -.45); arm(b, 0, .95, .1, .95); arm(b, 1, .95, .1, .95); blink_p(a, t, (.7, 2.2)); blink_p(b, t, (1.2, 2.8)); e = ease(t / D); cam.put(lerp((.15, -2.2, 1.30), (-.02, -1.75, 1.34), e), lerp((0, .4, 1.15), (-.01, .5, 1.28), e), lerp((-.4, .6, 1.2), (-.2, .9, 1.3), e), .008, t)
    return f
def s_cut():
    """First cut. Half slides across the table."""
    kitchen(); a, b = nia(), bro(); plate(); L, R = cookie(pi / 2, 1.5 * pi), cookie(-pi / 2, pi / 2); k = knife(s=1.2); cam = Cam(36, 7)
    def f(t, D):
        stand2(a, b); h = ease(t / .25) * (1 - ease((t - .32) / .12)); dn = ease((t - .32) / .12) * (1 - ease((t - .75) / .2)); k.location = (0, .02, TOP + .22 + .12 * h - .175 * dn + 1.1 * ease((t - .9) / .35)); k.rotation_euler = (0, 0, 0); k.location.y = -.10; go = ease((t - 1.25) / .55); g = .012 * ease((t - .42) / .08); L.location = (-g, 0, TOP + .012); R.location = (g + .36 * go, .12 * go, TOP + .012 + .05 * math.sin(pi * go)); R.rotation_euler.z = -.5 * go
        arm(a, 0, .95, .1, .9); arm(a, 1, .95, .1, .9); a['body'].rotation_euler.x = b['body'].rotation_euler.x = -.14; a['head'].rotation_euler = (-.28, 0, .3 - .2 * go); ch = ease((t - 1.85) / .2); arm(b, 0, lerp(.95, 2.7, ch), lerp(.1, -.45, ch), lerp(.9, .15, ch)); arm(b, 1, lerp(.95, 2.7, ch), lerp(.1, -.45, ch), lerp(.9, .15, ch)); b['root'].location.z = .10 + .05 * abs(math.sin(t * 9)) * ch; b['head'].rotation_euler = (-.3 + .35 * ch, 0, -.3 * (1 - ch)); blink_p(a, t, (.5, 1.7)); blink_p(b, t, (1.1, 2.5)); e = ease((t - .7) / 1.2); cam.put(lerp((-.10, -.85, 1.22), (.12, -1.6, 1.20), e), lerp((0, .02, .78), (.05, .25, .98), e), lerp((0, 0, .75), (.1, .4, 1.0), e), .006, t)
    return f
def s_again():
    """Her half, halved. And again. The plate fills with sharing."""
    kitchen(); a, b = nia(), bro(); plate(); S = [cookie(pi / 2, pi), cookie(pi, 1.25 * pi), cookie(1.25 * pi, 1.5 * pi)]; k = knife(s=1.2); pl = plate((.42, .05, TOP), .17); pc = cookie(-pi / 2, pi / 2, seed=3); pc.location = (.40, .05, TOP + .012); cam = Cam(40, 6)
    def f(t, D):
        stand2(a, b); d1 = ease((t - .45) / .1) * (1 - ease((t - .75) / .15)); d2 = ease((t - 1.35) / .1) * (1 - ease((t - 1.62) / .15)); sw = ease((t - .85) / .3); k.location = lerp((-.05, -.02, TOP + .22 - .18 * d1), (-.055, -.055, TOP + .22 - .18 * d2), sw); k.rotation_euler = (0, 0, lerp(pi / 2, -.785 + pi / 2 + .785 * 0 + pi / 4 * 1.0, sw) if False else lerp(pi / 2, pi * .25 + pi / 2 * 0 - pi / 2, sw)); g1 = ease((t - .52) / .08); mv = ease((t - .95) / .3); S[0].location = (.0 + .34 * mv, .010 * g1 + .05 * mv, TOP + .012 + .09 * math.sin(pi * mv) + .02 * mv); S[0].rotation_euler.z = -1.2 * mv; g2 = ease((t - 1.42) / .08); m2 = ease((t - 1.75) / .3); S[1].location = (0, -.002 * g2, TOP + .012); S[2].location = (.008 * g2 + .36 * m2, -.008 * g2 + .05 * m2, TOP + .012 + .09 * math.sin(pi * m2) + .03 * m2)
        [(arm(p, 0, .95, .1, .9), arm(p, 1, .95, .1, .9)) for p in (a, b)]; a['body'].rotation_euler.x = b['body'].rotation_euler.x = -.2; a['head'].rotation_euler = (-.3, 0, .15); b['head'].rotation_euler = (-.25, 0, -.25 + .2 * mv); blink_p(a, t, (1.2,)); blink_p(b, t, (.7, 1.8)); cam.put(lerp((-.05, -.80, 1.32), (.08, -.95, 1.28), ease(t / D)), lerp((.02, .08, .80), (.12, .10, .82), ease(t / D)), (.1, .05, .75), .006, t)
    return f
def ant(hat=False):
    """Cartoon ant facing +X, about .3 long."""
    g = empty(name='ant'); m = mat('ant', '#3a1d14', .25, coat=.8); ball((.075, .05, .055), (-.12, 0, .075), m, g, seg=32); ball((.045, .034, .036), (-.02, 0, .07), m, g, seg=24); h = empty((.06, 0, .09), g); ball((.052, .050, .050), (.01, 0, 0), m, h, seg=32); w, d = mat('aw', '#ffffff', .1, coat=1), mat('ad', '#0a0a0a', .1, coat=1); [(ball(.020, (.036, s * .026, .022), w, h, seg=16), ball(.011, (.050, s * .029, .024), d, h, seg=12)) for s in (1, -1)]; an = [tube([(.03, s * .015, .04), (.06, s * .035, .10), (.11, s * .045, .11)], .005, m, h) for s in (1, -1)]; lg = []
    for i, x in enumerate((-.05, -.02, .01)):
        for s in (1, -1): o = empty((x, s * .025, .06), g); tube([(0, 0, 0), (.02 * (i - 1), s * .06, .05), (.05 * (i - 1), s * .11, -.06)], .007, m, o); lg.append(o)
    if hat: lathe([(0, .055), (.03, .05), (.052, .025), (.056, 0), (.075, -.004), (.075, .002), (0, .004)], mat('hh', '#ffc02e', .35, coat=.5), (0.005, 0, .035), h)
    return g, h, lg
def macro():
    """Table top seen from an ant's height; the children are blurred giants."""
    world('#bfe3da', .6); bpy.context.scene.view_settings.exposure = .85; box((60, 60, .2), (0, 10, -.3), mat('tab', '#c98a4b', .4, bump=.6, bump_scale=.8, vary=.2, coat=.2)); lathe([(0, -.05), (5, -.05), (7.5, .55), (7.6, .62), (7.3, .62), (5, .0), (0, .0)], mat('plt', '#f4f9fd', .15, coat=.7), (0, 2.5, -.0), seg=128); a, b = nia('wow'), bro('wow'); [setattr(p['root'], 'scale', (s,) * 3) for p, s in ((a, 7.5), (b, 6.8))]; a['root'].location = (-2.2, 15, -7.2); b['root'].location = (3.0, 15, -6.0); [setattr(p['root'].rotation_euler, 'z', pi) for p in (a, b)]; stand(a); stand(b); box((60, .2, 40), (0, 26, 5), mat('bw', '#8fcfc4', .9)); area((-3, -3, 5), (0, 0, 0), 3, 330, '#fff2dc'); area((0, 6, 12), (0, 14, 3), 6, 900, '#fff2dc'); return a, b
def crumb(r=.16, seed=2):
    R = random.Random(seed); o = blob([((R.uniform(-.5, .5) * r, R.uniform(-.4, .4) * r, r * R.uniform(.3, .8)), (r * R.uniform(.35, .6), r * R.uniform(.35, .55), r * R.uniform(.3, .5))) for _ in range(9)], r * .05, 2, 'crumb'); d = o.modifiers.new('d', 'DISPLACE'); tx = bpy.data.textures.new('cr', 'CLOUDS'); tx.noise_scale = r * .3; d.texture = tx; d.strength = r * .22; o.data.materials.append(mat('dough', '#d9953f', .85, bump=1, bump_scale=9 / r * .4, vary=.35)); ball((r * .22, r * .2, r * .14), (r * .25, -r * .35, r * .85), mat('chip', '#4a2412', .35, coat=.4), o, seg=16); return o
def s_crumb():
    """Ten cuts. An ant has been waiting for this."""
    a, b = macro(); c = crumb(.17); g, h, lg = ant(); cam = Cam(34, 1.6)
    def f(t, D):
        x = lerp(-1.1, -.42, ease(t / 1.1)); g.location = (x, -.08, 0); mv = t < 1.1; [setattr(o.rotation_euler, 'z', .45 * math.sin(t * 26 + i * 2.1) * mv) for i, o in enumerate(lg)]; h.rotation_euler = (0, -.25 * ease((t - 1.1) / .2) + .1 * math.sin(t * 9), 0); a['head'].rotation_euler = (-.15, 0, .15); b['head'].rotation_euler = (-.15, 0, -.2); blink_p(a, t, (.8,)); blink_p(b, t, (1.5,)); cam.put(lerp((-.35, -1.75, .62), (-.15, -1.45, .46), ease(t / D)), (-.15, 0, .28), (-.1, -.1, .15), .010, t)
    return f
def s_speck():
    """Thirty cuts. Even the magnifying glass gives up."""
    kitchen(); a, b = nia('happy'), bro('wow'); plate(); M = empty(); rm = mat('rim', '#c9962e', .25, .9); _torus(.125, .012, (0, 0, 0), rm, M, (pi / 2, 0, 0)); cyl(.014, .17, (0, 0, -.22), mat('mh', '#7a3a1c', .4, coat=.4), parent=M); E = empty((0, .01, 0), M); ball((.112, .035, .112), (0, .02, 0), mat('bigs', '#8a5636', .5, sss=.2), E); ball((.088, .03, .098), (0, -.005, 0), mat('bw', '#ffffff', .12, coat=1), E); I = empty(parent=E); ball((.055, .02, .058), (0, -.026, 0), mat('iris', '#5a2f16', .15, coat=1), I); ball((.032, .014, .034), (0, -.040, 0), mat('pup', '#0c0604', .1, coat=1), I); ball(.011, (.018, -.052, .022), mat('spk', '#ffffff', emit=1.5), I, seg=12); cam = Cam(38, 7)
    def f(t, D):
        stand2(a, b); up = ease(t / .35); arm(a, 0, .9, .1, .9); arm(a, 1, .8, .1, 1.5); a['body'].rotation_euler.x = -.25; a['head'].rotation_euler = (-.12, 0, .22); M.location = lerp((-.25, .1, .80), (-.235, .215, 1.10), up); M.rotation_euler = (-.1, .12 * math.sin(t * 2), .1); I.location = (.025 * math.sin(t * 3.5), 0, -.022 + .012 * math.sin(t * 2.7)); q = blinkk(t, 1.35, 2.2); E.scale = (1, 1, max(.08, 1 - .9 * q)); bpy.context.view_layer.update(); b['body'].rotation_euler.x = -.3; b['head'].rotation_euler = (-.1, .2 * math.sin(t * 2), -.3); arm(b, 0, .95, .1, .9); arm(b, 1, .95, .1, .9); blink_p(b, t, (.8, 1.0, 1.9)); blink_p(a, t, (1.35, 2.2)); cam.put(lerp((.12, -1.35, 1.10), (.0, -1.05, 1.06), ease(t / D)), (.02, .2, 1.0), (-.2, .2, 1.05), .006, t)
    return f
def chunk(r=.25, seed=5): return crumb(r, seed)
def micro(c0, c1, c2): sky(c0, c1, c2, 1.0); bpy.context.scene.view_settings.exposure = .8; area((-2.5, -3, 3), (0, 0, 0), 2, 170, '#fff4e6'); area((3, 1, -1.5), (0, 0, 0), 2, 90, '#ffd0d8')
def s_blood():
    """Forty cuts. Blood cells drift past the cookie."""
    micro('#5a0d16', '#a82733', '#f2a39a'); m = mat('rbc', '#d2202c', .35, coat=.5, sss=.25); haze(m, rgb('#c8474c'), .05); P = lathe([(0, .030), (.10, .034), (.20, .075), (.31, .105), (.40, .095), (.455, .05), (.47, 0), (.455, -.05), (.40, -.095), (.31, -.105), (.20, -.075), (.10, -.034), (0, -.030)], m); P.location = (0, 0, -90); R = random.Random(3); C = []
    for i in range(46): o = bpy.data.objects.new('rbc', P.data); bpy.context.collection.objects.link(o); y = R.uniform(-.4, 9); C.append((o, R.uniform(-3.5, 3.5) * (1 + y * .14), y, R.uniform(-3.2, 3.2) * (1 + y * .12), R.uniform(0, 6), R.uniform(0, 6), R.uniform(.7, 1.3)))
    c = chunk(.20); k = knife(s=5.5); cam = Cam(34, 2.2)
    def f(t, D):
        for o, x, y, z, a, b, v in C:
            X = (x + 1.1 * v * t + 4.5) % 9 - 4.5; d = math.hypot(X, z)
            if y < 1.3 and d < 1.0: z = z / max(d, .01) * 1.0; X = X / max(d, .01) * 1.0
            o.location = (X, y, z + .08 * math.sin(t * 2 + a)); o.rotation_euler = (a + .6 * t * v, b + .5 * t, 0)
        dn = ease((t - .35) / .14) * (1 - ease((t - .75) / .3)); k.location = (.02, -.75, 1.9 - 1.5 * dn); k.rotation_euler = (.0, 0, 0); k.hide_render = False; c.location = (0, 0, -.16); c.rotation_euler = (.3 * math.sin(t), .2, .6 * t); q = lerp(1.25, .85, ease((t - .48) / .1)); c.scale = (q,) * 3; cam.put(lerp((.5, -4.4, .5), (-.1, -2.9, .15), ease(t / D)), (0, 0, .02), (0, 0, 0), .03, t)
    return f
def s_virus():
    """Sixty cuts. The neighbours have spikes."""
    micro('#071a33', '#14507a', '#4fb8b0'); R = random.Random(4); V = []; Q = [('#7ad04a', '#d8ff6a'), ('#c05ae0', '#ffb0f0'), ('#ff8a3a', '#ffe08a')]
    for i in range(3):
        g = empty((0, 0, -90)); m, n = mat('vb%d' % i, Q[i][0], .4, coat=.3, sss=.2, bump=.6, bump_scale=6), mat('vs%d' % i, Q[i][1], .4); ball(.42, (0, 0, 0), m, g)
        for j in range(34): z = 1 - 2 * (j + .5) / 34; a = j * 2.4; w = math.sqrt(1 - z * z); v = Vector((w * math.cos(a), w * math.sin(a), z)); o = cyl(.018, .16, v * .49, n, parent=g); o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); ball((.05, .05, .032), v * .575, n, g, seg=12).rotation_euler = v.to_track_quat('Z', 'Y').to_euler()
        V.append(g)
    from island import inst
    C = [(inst(V[i % 3], (0, 0, 0)), x, y, z, R.uniform(0, 6), s) for i, (x, y, z, s) in enumerate(((-.85, .3, .75, 1.0), (.95, .5, .45, 1.15), (.75, .2, -.95, .9), (-.95, .6, -.7, 1.1), (-2.2, 3, .2, 1.3), (2.3, 3.5, 1.9, 1.4), (.2, 4, 2.4, 1.3), (-.4, 4.5, -2.4, 1.4), (2.6, 4.5, -.8, 1.3), (-2.6, 5, 2.6, 1.5)))]; c = chunk(.13, 8); k = knife(s=4.5); cam = Cam(34, 2.4)
    def f(t, D):
        for o, x, y, z, a, s in C: o.location = (x + .08 * math.sin(t * 1.3 + a), y, z + .10 * math.sin(t * 1.7 + a)); o.rotation_euler = (a + .35 * t, .3 * t, a); o.scale = (s,) * 3
        dn = ease((t - .35) / .14) * (1 - ease((t - .75) / .3)); k.location = (.02, -.60, 1.75 - 1.5 * dn); c.location = (0, 0, -.10); c.rotation_euler = (.2 * math.sin(t), .2, .7 * t); q = lerp(1.25, .85, ease((t - .48) / .1)); c.scale = (q,) * 3; cam.put(lerp((-.5, -4.0, .5), (.1, -2.8, .1), ease(t / D)), (0, 0, 0), (0, 0, 0), .03, t)
    return f
def s_atom():
    """Eighty cuts. One atom, humming over the plate."""
    kitchen(True); A = Atom(.07, 9); plate(); a, b = nia('wow'), bro('wow'); cam = Cam(45, 3.2)
    def f(t, D):
        stand2(a, b); e = ease(t / .4); A.put(t, (0, -.02, TOP + .22 + .012 * math.sin(t * 3))); A.g.scale = (e * (1 + .1 * math.sin(min(pi, max(0, t - .3) * 10))) + .001,) * 3; [(arm(p, 0, .95, .1, .9), arm(p, 1, .95, .1, .9), setattr(p['body'].rotation_euler, 'x', -.28)) for p in (a, b)]; a['head'].rotation_euler = (-.1, 0, .35); b['head'].rotation_euler = (-.1, 0, -.35); blink_p(a, t, (1.1,)); blink_p(b, t, (.7, 1.6)); cam.put(lerp((.1, -.95, 1.0), (-.06, -1.25, 1.06), ease(t / D)), (0, .05, .97), (0, -.02, .94), .006, t)
    return f
def s_hide():
    """Under the table, pot on."""
    kitchen(True); A = Atom(.055, 5); plate(); a, b = nia('happy'), bro('wow', True); k = knife(s=1.15); cam = Cam(28, 9); pt((.1, -1.3, .5), 14, '#ffe2c0', .3)
    def f(t, D):
        stand2(a, b); A.put(t, (.12, -.02, TOP + .26)); q = ease(t / .45); b['root'].location = lerp((.85, .15, .1), (.20, -.02, -.50), q); b['root'].rotation_euler = (0, 0, pi - .1 + .5 * (1 - q)); sh = .012 * math.sin(t * 48) * (t > .5); b['root'].location.x += sh; [setattr(b['legs'][i], 'rotation_euler', (2.75, 0, (-.2, .2)[i])) for i in (0, 1)]; [setattr(b['knees'][i], 'rotation_euler', (-2.5, 0, 0)) for i in (0, 1)]; b['body'].rotation_euler.x = -.25; [arm(b, i, 2.1, .1, 1.7) for i in (0, 1)]; b['head'].rotation_euler = (.1, sh * 2, .25 * math.sin(t * 3)); blink_p(b, t, (.7, .95, 1.5)); a['root'].location.x = -.40; arm(a, 0, .8, .1, .8); arm(a, 1, 2.75, -.45, .25); a['head'].rotation_euler = (-.05, 0, .25); bpy.context.view_layer.update(); k.location = hand(a, 1) + Vector((0, 0, .03)); k.rotation_euler = (1.25, 0, -1.15); blink_p(a, t, (1.2,)); cam.put(lerp((.25, -2.15, .72), (.10, -1.85, .62), ease(t / D)), lerp((0, .1, .66), (.02, .1, .62), ease(t / D)), (.2, -.1, .4), .010, t)
    return f
def s_split():
    """Eighty-one. Blade, atom, white light."""
    kitchen(True); A = Atom(.085, 12); k = knife(s=2.0); plate(); a = nia('wow'); b = bro(); b['root'].location = (9, 9, 0); fl = bpy.data.materials.new('flash'); fl.use_nodes = True; em = fl.node_tree.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = rgb('#fff6e0'); em.inputs[1].default_value = 3; mx = see_through(fl, em.outputs[0], 1); S = ball(.1, (0, 0, 0), fl, seg=32); S.visible_shadow = False; cam = Cam(50, 4)
    def f(t, D):
        stand2(a, b); b['root'].location = (9, 9, 0); z = TOP + .25; d = ease((t - .22) / .30); hit = max(0, t - .44); A.put(t * .35, (0, -.02, z), .05 * ease(hit / .3), 1 - ease(hit / .12)); k.location = (0, -.22, lerp(z + .33, z - .02, d)); k.rotation_euler = (0, 0, 0); fx = ease(hit / .22); S.location = (0, -.02, z); S.scale = (.01 + 16 * fx,) * 3; mx.inputs[0].default_value = 1 - min(1, fx * 1.15); S.hide_render = hit <= 0; a['root'].location.x = -.05; a['head'].rotation_euler = (-.1, 0, 0); a['body'].rotation_euler.x = -.2; blink_p(a, t, (.5,)); cam.put(lerp((.35, -.95, z + .12), (.22, -.80, z + .06), ease(t / D)), (0, 0, z + .02), (0, -.02, z), .004 + .02 * (hit > 0), t * 5)
    return f
def s_nothing():
    """Nothing."""
    kitchen(True); A = Atom(.05, 3); plate(); a, b = nia('wow'), bro('wow', True); k = knife(s=1.15); cam = Cam(39, 8)
    def f(t, D):
        stand2(a, b); A.put(0, (0, -.02, TOP + .22 + .008 * math.sin(t * 3)), .045, .001); arm(a, 0, .9, .1, .9); arm(a, 1, .95, .05, .75); a['body'].rotation_euler.x = -.15; bpy.context.view_layer.update(); k.location = hand(a, 1) + Vector((.0, 0, .02)); k.rotation_euler = (.0, 0, -2.0); op = ease((t - .55) / .1); a['head'].rotation_euler = (.0, 0, .30 * ease((t - .6) / .2) - .6 * ease((t - 1.25) / .15) * 0 + .15 * math.sin(t * 2)); kk = 1 - op
        for o in a['lids']: o.hide_render = kk < .15; o.scale = (1, 1, max(.05, kk)); o.location.z = .155 + .046 * (1 - kk)
        if t > .8: blink_p(a, t, (1.3, 1.5))
        up = ease((t - .95) / .5); b['root'].location = (BX, KY - .02, lerp(-.75, -.14, up) + .0); arm(b, 0, 1.6, .05, 1.3); arm(b, 1, 1.6, .05, 1.3); b['head'].rotation_euler = (-.05, 0, -.45 * ease((t - 1.5) / .2)); blink_p(b, t, (1.75, 1.95)); cam.put(lerp((.0, -1.75, 1.10), (.02, -1.55, 1.08), ease(t / D)), (.0, .2, 1.03), (0, .3, 1.0), .006, t)
    return f
def s_tiny():
    """An ant in a hard hat, standing at ground zero, is fine."""
    a, b = macro(); g, h, lg = ant(True); A = Atom(.09, 0); A.l.data.energy = 3; pm = mat('pf', '#ffffff', 1, emit=.5); see_through(pm, pm.node_tree.nodes['Principled BSDF'].outputs[0], .5); P = [ball(.03, (0, 0, 0), pm, seg=16) for _ in range(7)]; cam = Cam(29, 1.8)
    def f(t, D):
        g.location = (-.32, -.05, 0); A.put(0, (.30, 0, .30 + .02 * math.sin(t * 3)), .06 + .05 * ease(t / .3), .001); q = max(0, t - .45)
        for i, o in enumerate(P): an = i * 2 * pi / 7; o.location = (.30 + .25 * math.cos(an) * (1 - math.exp(-q * 6)), 0, .30 + .25 * math.sin(an) * (1 - math.exp(-q * 6))); o.scale = (max(.001, (1 - q / .5) * (1 + q * 3)) if q > 0 else .001,) * 3
        h.rotation_euler = (.0, -.45 * ease((t - .5) / .15) * (1 - ease((t - .95) / .2)), -.95 * ease((t - 1.15) / .2)); [setattr(o.rotation_euler, 'z', .03 * math.sin(t * 5 + i)) for i, o in enumerate(lg)]; a['head'].rotation_euler = (-.15, 0, .1); b['head'].rotation_euler = (-.15, 0, -.1); blink_p(a, t, (1.0,)); blink_p(b, t, (.6, 1.4)); cam.put(lerp((-.05, -1.75, .52), (-.02, -1.45, .44), ease(t / D)), (-.02, 0, .25), (-.1, 0, .2), .010, t)
    return f
def s_half():
    """She holds out his half. He looks for it."""
    kitchen(True); a, b = nia('happy'), bro('wow', True); plate(); s = ball(.010, (0, 0, 0), mat('dot', '#ffd070', emit=14), seg=16); l = pt((0, 0, 0), .6, '#ffc070', .02); R_ = [_torus(.05, .003, (0, 0, 0), mat('hr', '#ffe9a8', emit=3), None, (pi / 2, 0, 0)) for _ in range(2)]; cam = Cam(37, 7)
    def f(t, D):
        stand2(a, b); k = ease((t - 1.35) / .4); a['root'].rotation_euler.z = pi + .55; a['body'].rotation_euler.x = -.1 * k; arm(a, 0, lerp(.3, 1.45, k), lerp(.2, .05, k), lerp(.6, .12, k)); arm(a, 1, .4, .5, 1.5); a['head'].rotation_euler = (.05, 0, .15); b['root'].location = (BX + .07, KY, -.02); ln = ease((t - 2.0) / .4); b['root'].rotation_euler.z = pi - .6; b['body'].rotation_euler.x = -.1 - .22 * ln; b['head'].rotation_euler = (-.15 * ln, .22 * math.sin(t * 3) * ln, -.1); arm(b, 0, .6, .1, 1.3); arm(b, 1, .6, .1, 1.3); blink_p(a, t, (.9, 2.4)); blink_p(b, t, (1.0, 1.9, 2.1, 2.3)); bpy.context.view_layer.update(); h = hand(a, 0) + Vector((.02, -.02, .065)); s.location = h; s.scale = (k * (1 + .25 * math.sin(t * 8)) + .001,) * 3; l.location = h + Vector((0, -.03, .03)); l.data.energy = .8 * k
        for i, o in enumerate(R_): q = (t * .8 + i * .5) % 1; o.location = h; o.scale = (k * (.3 + .9 * q) * (1 - q * .2) + .001,) * 3; o.hide_render = q > .9 or k < .5
        cam.put(lerp((-.05, -1.75, 1.18), (.05, -1.35, 1.12), ease(t / D)), lerp((0, .3, 1.02), (.06, .3, 1.03), ease(t / D)), (.05, .3, 1.0), .006, t)
    return f
def s_fresh():
    """From behind his back: a whole new cookie. Snap."""
    kitchen(True); a, b = nia('wow'), bro('happy', True); plate(); L, R = cookie(pi / 2, 1.5 * pi, r=.15, h=.03), cookie(-pi / 2, pi / 2, r=.15, h=.03); cm = mat('cr', '#d9953f', .8); C = [(ball(random.Random(i).uniform(.004, .010), (0, 0, 0), cm, seg=8), random.Random(i + 9)) for i in range(26)]; C = [(o, r.uniform(-.5, .5), r.uniform(-.4, .1), r.uniform(.2, 1.0)) for o, r in C]; cam = Cam(36, 8)
    def f(t, D):
        stand2(a, b); b['root'].location = (BX - .05, KY, .06); up = ease((t - .55) / .35); br = ease((t - 2.65) / .12); gv = ease((t - 3.15) / .45); [arm(b, i, lerp(-.7, 1.42, up), lerp(.25, -.10 + .28 * br + (.10 * gv), up), lerp(.9, .55, up)) for i in (0, 1)]; arm(b, 1, lerp(-.7, 1.42, up), lerp(.25, -.10 + .28 * br + .55 * gv, up), lerp(.9, .55 - .3 * gv, up)); b['root'].rotation_euler.z = pi - .15 * up; b['body'].rotation_euler = (-.05, 0, .25 * math.sin(pi * ease((t - .1) / .5))); b['head'].rotation_euler = (.0, .08 * math.sin(t * 4), -.25 * (1 - gv) - .25 * gv); ju = ease((t - 1.0) / .2); arm(a, 0, lerp(.3, 2.5, ju) * (1 - gv) + 1.3 * gv, -.35 * ju * (1 - gv), lerp(.3, .6, ju)); arm(a, 1, lerp(.3, 2.5, ju) * (1 - gv) + .6 * gv, -.35 * ju * (1 - gv), lerp(.3, .6, ju)); a['root'].rotation_euler.z = pi + .35; a['head'].rotation_euler = (.0, 0, .2); a['root'].location.z = .04 * abs(math.sin(t * 10)) * (1.0 < t < 1.9); blink_p(a, t, (.8, 2.3, 3.3)); blink_p(b, t, (1.5, 3.5)); bpy.context.view_layer.update(); h0, h1 = hand(b, 0), hand(b, 1); c = (h0 + h1) / 2 + Vector((0, -.05, .05)); g = .04 * br
        for o, s, h in ((L, -1, None), (R, 1, None)): o.location = c + Vector((s * g, 0, .0)) + (Vector((-.34, -.05, .02)) * gv if s < 0 else Vector((.06, 0, 0)) * gv); o.rotation_euler = (1.25, s * .18 * br * 0, 0); o.rotation_euler.z = -s * .12 * br; o.scale = (ease((t - .5) / .15) + .001,) * 3
        q = t - 2.70
        for o, x, y, z in C: o.hide_render = q <= 0 or q > .7; u = max(0, q); o.location = c + Vector((x * u, y * u, z * u - 2.6 * u * u))
        cam.put(lerp((.1, -1.75, 1.18), (.04, -1.5, 1.12), ease(t / D)), (.02, .3, 1.02), (.2, .3, 1.0), .006 + .015 * (0 < q < .12), t * 3)
    return f
def s_share():
    """Crunch."""
    kitchen(True); a, b = nia('happy'), bro('happy', True); plate(); L, R = cookie(0, pi, r=.13, h=.028), cookie(0, pi, r=.13, h=.028, seed=5); pt((0, 1.6, 1.9), 30, '#ffc880', .3); cam = Cam(38, 7)
    def f(t, D):
        stand2(a, b); a['root'].location.x = -.26; b['root'].location.x = .26; b['root'].location.z = .12; cl = math.sin(pi * ease((t - .25) / .35)); bt = ease((t - .75) / .3)
        for p, s, c, i in ((a, 1, L, 0), (b, -1, R, 1)): arm(p, i, lerp(1.20, 1.10, bt), .05 - .20 * cl - .15 * bt, lerp(.75, 1.45, bt)); arm(p, 1 - i, .5, .35, 1.2); p['root'].rotation_euler.z = pi + s * .18; p['head'].rotation_euler = (.05 + .06 * math.sin(t * 16) * bt, 0, s * (.25 - .15 * bt)); bpy.context.view_layer.update(); h = hand(p, i); c.location = h + Vector((.0, -.03, .035)); c.rotation_euler = (1.35, 0, .15 * s); blink_p(p, t, (.6, 1.3 + .1 * s))
        cam.put(lerp((.05, -1.45, 1.20), (0, -1.15, 1.16), ease(t / D)), (0, .3, 1.10), (0, .5, 1.15), .006, t)
    return f
def s_cta():
    """An empty cookie jar. Two detectives. One suspect: you."""
    kitchen(); a, b = nia('sad'), bro('sad'); J = empty((0, .02, TOP)); gm = mat('jarb', '#3f8fd0', .25, coat=.8); lathe([(0, 0), (.10, 0), (.135, .05), (.14, .16), (.11, .21), (.115, .225), (.10, .225), (.125, .15), (.12, .05), (0, .02)], gm, parent=J); setattr(text('COOKIES', .046, (0, -.143, .105), mat('jt', '#ffffff', .4, emit=.3), parent=J, depth=.002), 'name', 'lbl'); ld = empty(parent=J); lathe([(0, .05), (.03, .05), (.035, .02), (.11, .012), (.118, 0), (0, 0)], gm, parent=ld); ball(.022, (0, 0, .06), mat('kn', '#ffc02e', .3, coat=.5), ld); cm = mat('cr', '#d9953f', .8); R = random.Random(3); [ball(R.uniform(.004, .010), (R.uniform(-.28, .28), R.uniform(-.30, -.10), TOP + .004), cm, seg=8) for _ in range(40)]; mg = empty(); _torus(.075, .009, (0, 0, 0), mat('rim', '#c9962e', .25, .9), mg, (pi / 2, 0, 0)); cyl(.010, .12, (0, 0, -.14), mat('mh', '#7a3a1c', .4), parent=mg); gls = ball((.07, .004, .07), (0, 0, 0), None, mg, seg=32); gmm = bpy.data.materials.new('lens'); gmm.use_nodes = True; e = gmm.node_tree.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value = rgb('#dff6ff'); see_through(gmm, e.outputs[0], .78); gls.data.materials.append(gmm); cam = Cam(35, 7)
    def f(t, D):
        stand2(a, b); o = ease(t / .3); lk = ease((t - .35) / .25) * (1 - ease((t - 1.5) / .2)); st = ease((t - 1.55) / .2); ld.location = lerp((0, 0, .225), (.27, -.05, .012), o) if t < .3 else (.27, -.05, .012); ld.location.z += .25 * math.sin(pi * o); [setattr(p['body'].rotation_euler, 'x', -.12 - .26 * lk) for p in (a, b)]; a['head'].rotation_euler = (-.35 * lk, 0, .40 * lk - .0 * st); b['head'].rotation_euler = (-.30 * lk, 0, -.40 * lk); arm(b, 0, .95, .1, .9); arm(b, 1, .95, .1, .9); arm(a, 0, .95, .1, .9); m2 = ease((t - 2.0) / .3); arm(a, 1, lerp(.95, 1.35, m2), lerp(.1, .0, m2), lerp(.9, 1.15, m2)); pn = ease((t - 3.0) / .25); arm(b, 0, lerp(.95, 1.5, pn), .0, lerp(.9, .1 + .1 * math.sin(t * 9), pn)); bpy.context.view_layer.update(); h = hand(a, 1); mg.location = h + Vector((.02, -.03, .15)); mg.rotation_euler = (0, .15 * math.sin(t * 2), 0); mg.scale = (m2 + .001,) * 3; ti = .16 * math.sin(t * 1.6) * st; a['head'].rotation_euler.y = ti; b['head'].rotation_euler.y = -ti; blink_p(a, t, (1.2, 2.7, 4.4)); blink_p(b, t, (1.3, 3.6, 4.9)); e_ = ease((t - 1.5) / 3.6); cam.put(lerp((.15, -1.75, 1.22), (.0, -1.35, 1.14), e_), lerp((0, .2, .98), (0, .25, 1.03), e_), (0, .4, 1.05), .006, t)
    return f
def shot(s):
    f = globals()['s_' + s]()
    def g(t, D): f(t, D); step()
    return g
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, shot, FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
