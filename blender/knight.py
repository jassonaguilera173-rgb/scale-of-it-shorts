"""Episode: A Knight Goes Through Airport Security.  Usage: python knight.py SHOT OUT_DIR [first] [last] [step] [--draft]
Everyone, the horse included, faces +Y at yaw 0 (pi = towards the camera; pi + x turns to screen right)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from kit2 import surface, forest, Copies
from penguin import paint, board
from bees import face_
from tooth import glints, burst, gold, place, hnd, fill
from chair import airliner
FPS = 24
SHOTS = {'stuck': 3.083, 'forty': 3.625, 'five': 1.833, 'any': 1.208, 'look': 1.833, 'some': 1.042, 'beep1': 1.75, 'beep2': 1.75, 'line': 3.417, 'steel': 3.667, 'spread': 2.167, 'run': 1.75, 'lie': 1.542, 'mount': 2.958, 'lucky': 1, 'final': 2.042, 'don': 1.708, 'sprint': 1.917, 'shops': 1.125, 'over': 1.25, 'slide': 1.792, 'made': 0.958, 'horse': 3.375, 'cta': 3.292}
FAST = {'beep1', 'beep2', 'spread', 'run', 'lie', 'mount', 'don', 'sprint', 'shops', 'over', 'slide'}
# ---------- armour ----------
def steel(): return mat('stl', '#c6d0dc', .26, .55, coat=.5, emit=.07)
def dark(): return mat('std', '#20242c', .6)
def helm(par, s=1.0):
    """Open helmet with a hinged visor and a red plume, sized for a head rig. Returns the visor's hinge."""
    S = steel(); G = gold(); c = Vector((0, .005, .175)); R = Vector((.205, .208, .222)); A = np.linspace(-pi, pi, 61); E_ = np.linspace(-1.05, pi / 2, 30); V = [(R.x * math.sin(a) * math.cos(e), R.y * math.cos(a) * math.cos(e), R.z * math.sin(e)) for e in E_ for a in A]; n = 61; F = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(29) for i in range(60) if not (abs(A[i] + .05) < .92 and E_[j] < .42)]; me = bpy.data.meshes.new('helm'); me.from_pydata(V, [], F); me.materials.append(S); o = bpy.data.objects.new('helm', me); bpy.context.collection.objects.link(o); o.parent = par; o.location = c; [setattr(p, 'use_smooth', True) for p in me.polygons]; m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .016; m.offset = 1
    tube([(0, .20, .30), (0, .10, .395), (0, -.05, .405), (0, -.19, .27)], .014, G, par); P = mat('plm', '#e8283a', .9, sheen=.6); b = blob([((0, .06 - .07 * i, .44 + .045 * math.sin(.55 * i + .3) - .012 * i * i * .35), (.045, .06, .065 + .012 * (2 - abs(i - 2)))) for i in range(6)], .014, 4, 'plm'); b.data.materials.append(P); b.parent = par; v = empty(c, par); A2 = np.linspace(-1.0, 1.0, 25); E2 = np.linspace(-.72, .48, 12); pr = lambda a, e: 1.10 + .16 * math.exp(-(a / .30) ** 2) * math.exp(-((e + .15) / .45) ** 2); W = [(R.x * pr(a, e) * math.sin(a) * math.cos(e), R.y * pr(a, e) * math.cos(a) * math.cos(e), R.z * 1.05 * math.sin(e)) for e in E2 for a in A2]; me = bpy.data.meshes.new('vis'); me.from_pydata(W, [], [(j * 25 + i, j * 25 + i + 1, (j + 1) * 25 + i + 1, (j + 1) * 25 + i) for j in range(11) for i in range(24)]); me.materials.append(S); o = bpy.data.objects.new('vis', me); bpy.context.collection.objects.link(o); o.parent = v; [setattr(p, 'use_smooth', True) for p in me.polygons]; m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .012; m.offset = 1
    D = dark(); [tube([(R.x * 1.16 * math.sin(a) * math.cos(.16), R.y * (pr(a, .16) + .055) * math.cos(a) * math.cos(.16), R.z * 1.05 * math.sin(.16)) for a in np.linspace(q * .12, q * .72, 7)], .015, D, v) for q in (1, -1)]; [ball(.010, (R.x * 1.2 * math.sin(a), R.y * (pr(a, -.35) + .05) * math.cos(a) * math.cos(.35), R.z * 1.05 * math.sin(-.35 - .14 * k)), D, v, seg=8) for a in (-.36, -.20, .20, .36) for k in (0, 1)]; [cyl(.030, .03, (q * .222, 0, 0), G, parent=v, rot=(0, pi / 2, 0)) for q in (1, -1)]; return v
def breast(par):
    S = steel(); G = gold(); ball((.205, .158, .205), (0, .004, .30), S, par, seg=40); tube([(0, .150, .47), (0, .168, .32), (0, .145, .14)], .010, G, par); [setattr(lathe([(.185 + .018 * k, .10 - .07 * k), (.212 + .018 * k, .02 - .07 * k), (.200 + .018 * k, .02 - .07 * k), (.175 + .018 * k, .10 - .07 * k)], S, parent=par, seg=40), 'scale', (1, .78, 1)) for k in range(3)]; _torus(.085, .022, (0, 0, .525), S, par).scale = (1.05, .95, 1); _torus(.196, .010, (0, 0, .105), G, par).scale = (1, .78, 1)
def shoulder(par, q): S = steel(); ball((.098, .100, .092), (q * .025, 0, .005), S, par, seg=28); _torus(.090, .009, (q * .030, 0, -.045), gold(), par, (0, q * .15, 0)); tube([(q * .018, 0, -.07), (q * .03, 0, -.22)], .072, S, par, [1.05, .92])
def gaunt(par, q): S = steel(); o = lathe([(.050, -.06), (.075, -.05), (.060, -.16), (.056, -.22), (.045, -.22)], S, parent=par, seg=28); ball((.052, .060, .066), (0, .008, -.265), S, par, seg=22); ball((.022, .026, .038), (-q * .042, .032, -.25), S, par, seg=12); [ball((.012, .016, .013), ((i - 1.5) * .024, .060, -.262), gold(), par, seg=8) for i in range(4)]; ball((.062, .062, .058), (0, 0, .0), S, par, seg=20)
def cuisse(par): S = steel(); tube([(0, 0, -.05), (0, .005, -.2), (0, 0, -.36)], .098, S, par, [1.05, 1, .88])
def greave(par): S = steel(); tube([(0, .002, -.03), (0, 0, -.2), (0, 0, -.35)], .085, S, par, [1.0, 1.02, .85]); ball((.088, .092, .080), (0, .012, .0), S, par, seg=24); ball((.080, .150, .066), (0, .050, -.40), S, par, seg=26)
NAMES = ('helm', 'gl', 'gr', 'breast', 'sl', 'sr', 'cl', 'cr', 'vl', 'vr')
def knight(face='happy', s=.98, on=NAMES):
    """Sir Gregory. k['A'][piece] is a rig that can be hidden, moved away from or snapped back to the body."""
    p = person(skin='#f0c09a', hair='#d8963a', shirt='#c8402e', pants='#a8382a', shoes='#8a5a34', style='short', face=face, scale=s, head=1.34, stache='#d8963a'); lids(p); stand(p); Q = mat('qlt', '#f4d8a0', .8); [ball((.010, .006, .010), (.05 * i * (1 - .02 * j), .118 + .012 * (j % 2) - abs(i) * .012, .12 + .09 * j), Q, p['body'], seg=8) for i in (-2, -1, 0, 1, 2) for j in range(4)]; P = {}; f = lambda n, par: P.setdefault(n, empty(parent=par, name=n))
    p['vis'] = helm(f('helm', p['head'])); breast(f('breast', p['body']))
    for i, q, n in ((0, 1, 'l'), (1, -1, 'r')): shoulder(f('s' + n, p['arms'][i]), q); gaunt(f('g' + n, p['elbows'][i]), q); cuisse(f('c' + n, p['legs'][i])); greave(f('v' + n, p['knees'][i]))
    p['A'] = P; wear(p, on); visor(p, 1); return p
def wear(p, on): [setattr(o, 'hide_render', n not in on) for n, e in p['A'].items() for o in e.children_recursive]
def visor(p, k): p['vis'].rotation_euler.x = 1.25 * k      # 1 is open, 0 is shut
def loose(n, s=1.34):
    """A piece of armour on its own, centred near its middle."""
    g = empty(); c = {'helm': (0, 0, -.18), 'breast': (0, 0, -.25), 'gaunt': (0, 0, .2), 'greave': (0, 0, .2), 'shoulder': (0, 0, .05), 'cuisse': (0, 0, .2)}[n]; g.scale = (s,) * 3; e = empty(c, g); dict(helm=helm, breast=breast, gaunt=lambda e: gaunt(e, 1), greave=greave, shoulder=lambda e: shoulder(e, 1), cuisse=cuisse)[n](e); return g
# ---------- cast ----------
def guard(face='happy'):
    p = person(skin='#7a4e34', hair='#1c1412', shirt='#2f5fb8', pants='#22304a', shoes='#1a1a22', style='short', face=face, scale=.98, head=1.32, collar='#2f5fb8'); lids(p); stand(p); K = mat('cpg', '#1e3a7a', .7); ball((.178, .182, .10), (0, -.01, .285), K, p['head'], seg=28); ball((.13, .12, .014), (0, .165, .262), dark(), p['head'], (-.2, 0, 0)); ball((.022, .01, .026), (0, .168, .305), gold(), p['head'], seg=10); ball((.028, .012, .034), (.09, .118, .37), gold(), p['body'], seg=12); return p
def wand(par=None): g = empty(parent=par); cyl(.018, .16, (0, 0, .08), dark(), parent=g); box((.055, .025, .24), (0, 0, .28), mat('wnb', '#ffc81e', .4), parent=g, bevel=.01); return g
def horse(col='#a8683a', s=1.0, saddle=True):
    g = empty(name='horse'); g.scale = (s,) * 3; i_ = empty(parent=g); i_.rotation_euler.z = pi; M = mat('hrs' + col, col, .8, sheen=.5); K = mat('hrm', '#3a2418', .85, sheen=.4, bump=.6, bump_scale=40); W = mat('hrw', '#f6e8d4', .8, sheen=.4); o = blob([((0, .45, 1.02), (.27, .32, .28)), ((0, .05, 1.02), (.25, .36, .26)), ((0, -.32, 1.08), (.24, .25, .28)), ((0, -.50, 1.34), (.155, .17, .25)), ((0, -.60, 1.58), (.125, .14, .19))], .03, 6, 'hrb'); o.data.materials.append(M); o.parent = i_; L = []
    for q in (1, -1):
        for y in (-.34, .50): a = empty((q * .145, y, .88), i_); tube([(0, 0, .04), (0, .01, -.38), (0, 0, -.74)], .085, M, a, [1.25, .80, .72]); cyl(.068, .12, (0, 0, -.81), K, .080, a); L.append((a, q * (1 if y < 0 else -1)))
    h = empty((0, -.70, 1.80), i_); ball((.165, .185, .185), (0, 0, 0), M, h, seg=32); ball((.118, .185, .112), (0, -.17, -.105), W, h, seg=28); [ball((.016, .012, .020), (q * .045, -.345, -.075), K, h, seg=10) for q in (1, -1)]; pu, ey = face_(h, .165, .0); tube([(-.055, -.318, -.135), (0, -.345, -.155), (.055, -.318, -.135)], .007, K, h, [.6, 1, .6]); [tube([(q * .075, .03, .14), (q * .10, .03, .22), (q * .095, .02, .30)], .040, M, h, [1, .9, .2]) for q in (1, -1)]; ball((.055, .05, .10), (0, -.13, .135), K, h, (.5, 0, 0), 16); mn = tube([(0, .02, .17), (0, .15, .05), (0, .25, -.20), (0, .38, -.48), (0, .46, -.62)], .060, K, h, [.9, 1.2, 1.2, 1.0, .4]); mn.scale.x = .7; t = empty((0, .74, 1.14), i_); tube([(0, 0, 0), (0, .14, .02), (0, .22, -.22), (0, .20, -.50)], .058, K, t, [.6, 1.1, 1.4, .4])
    if saddle: R_ = mat('sdl', '#d8303a', .7, sheen=.4); o = ball((.285, .30, .20), (0, .06, 1.13), R_, i_, seg=32); _torus(.275, .016, (0, .06, 1.10), gold(), i_).scale = (1.04, 1.1, 1); ball((.15, .19, .07), (0, .05, 1.31), mat('sd2', '#6a3a20', .5, coat=.3), i_, seg=24)
    return dict(root=g, h=h, legs=L, tail=t, eyes=ey, pup=pu)
def hplace(c, x, y, yaw=pi, z=0): c['root'].location = (x, y, z); c['root'].rotation_euler.z = yaw
def hblink(c, t, T): k = max([max(0, 1 - abs(t - b) / .09) for b in T] + [0]); [setattr(e, 'scale', (1, 1, max(.08, 1 - k))) for e in c['eyes']]; c['tail'].rotation_euler.y = .25 * math.sin(t * 5)
LOOKS = (dict(skin='#f0c6a0', hair='#7a4a24', shirt='#ffb82e', pants='#3a5a8a', style='bun'), dict(skin='#8a5a3c', hair='#1c1412', shirt='#4ac08a', pants='#4a4a5a', style='curly'), dict(skin='#e0a882', hair='#c84a2a', shirt='#ff7a9a', pants='#6a4a8a', style='long'), dict(skin='#c98a62', hair='#2a1a14', shirt='#5ab0f0', pants='#8a6a4a', style='short'), dict(skin='#f4d0b0', hair='#d8d0c8', shirt='#9a7ae0', pants='#3a3a4a', style='messy'))
def folk(i, face='sad'): p = person(shoes='#f4f4f4', face=face, scale=.94 + .03 * (i % 3), head=1.3, **LOOKS[i % 5]); lids(p); stand(p); return p
def suitcase(par=None, col='#ff8a2a'): g = empty(parent=par); C = mat('sc' + col, col, .4, coat=.5); box((.52, .24, .62), (0, 0, .38), C, parent=g, bevel=.05); [box((.03, .25, .56), (x, 0, .38), mat('sc2', '#ffffff', .5), parent=g, bevel=.008) for x in (-.14, .14)]; tube([(-.10, 0, .69), (-.10, 0, .78), (.10, 0, .78), (.10, 0, .69)], .016, dark(), g); [ball(.04, (q * .2, 0, .04), dark(), g, seg=12) for q in (1, -1)]; return g
# ---------- airport ----------
def hall(sign='SECURITY', jet=True, sx=0):
    expo(.12); sky(*DAY, .95); sun((.95, 0, -.5), 3.6, '#fff0d8', .02); box((40, 24, .05), (0, 2, -.025), checker('flr', '#e6ecf2', '#d4dde6', .8, .22, .5)); W = mat('apw', '#f4f7fa', .5); [box((.10, .16, 5.4), (-12 + 1.9 * i, 7.0, 2.7), W) for i in range(14)]; [box((28, .18, .12), (0, 7.0, z), W) for z in (.35, 2.9, 5.3)]; box((28, .3, .4), (0, 7.0, .2), mat('apb', '#8aa0b4', .6)); box((200, 120, .1), (0, 67, -.3), mat('apr', '#9aa2aa', .9, vary=.08)); [box((12, .5, .02), (-30 + 15 * i, 22, -.22), mat('apy', '#ffd23a', .8)) for i in range(5)]; M = cloud_mat(); [cloud(l, s, M, i) for i, (l, s) in enumerate((((-16, 70, 24), 7), ((14, 75, 32), 8)))]
    if jet: j = airliner('#2fa08a'); j.location = (2, 34, 3.6); j.rotation_euler.z = .35
    if sign: B = board([(sign, 1.0)], (2.1, .42), (sx, 3.4, 3.35), '#1e3a7a', 0, .28, '#ffd84a', '#ffffff'); [cyl(.02, 2, (sx + q * .8, 3.45, 4.6), W) for q in (1, -1)]
    area((2.4, -3.6, 3.4), (0, .2, 1.1), 2.6, 130, '#fff2e0'); return None
class Arch:
    def __init__(s, x=0, y=0):
        g = s.g = empty((x, y, 0)); P = mat('arc', '#aebccb', .4, coat=.4); K = mat('ar2', '#5a6a7c', .5); [box((.16, .55, 2.35), (q * .68, 0, 1.175), P, parent=g, bevel=.03) for q in (1, -1)]; [box((.04, .57, 2.0), (q * .68, 0, 1.15), K, parent=g) for q in (1, -1)]; box((1.62, .58, .26), (0, 0, 2.45), P, parent=g, bevel=.04); s.red = [ball((.15, .15, .13), (0, -.1, 2.64), mat('arr', '#ff2a2a', .3, emit=5), g, seg=20), box((.9, .03, .13), (0, -.295, 2.45), mat('arr2', '#ff2a2a', .3, emit=3), parent=g)]; s.grn = [ball((.15, .15, .13), (0, -.1, 2.64), mat('arg', '#2ad06a', .3, emit=.8), g, seg=20), box((.9, .03, .13), (0, -.295, 2.45), mat('arg2', '#2ad06a', .3, emit=.9), parent=g)]; s.l = pt((0, -.8, 2.5), 1, '#ff3a3a', .15, g)
    def on(s, k): [setattr(o, 'hide_render', k < .5) for o in s.red]; [setattr(o, 'hide_render', k >= .5) for o in s.grn]; s.l.data.energy = 45 * k
def beeps(t, T, d=.34): return max([1. if 0 <= t - b < d and ((t - b) % .17) < .11 else 0. for b in T] + [0.])
def belt(x=1.55, w=1.5, y=-.25):
    g = empty((x, y, 0)); box((w, .72, .10), (0, 0, .74), mat('blt', '#2a2e36', .6), parent=g); [box((w, .05, .16), (0, q * .37, .76), mat('bls', '#c4ced8', .3, .6), parent=g, bevel=.01) for q in (1, -1)]; [box((.07, .6, .7), (q * (w / 2 - .1), 0, .35), mat('blg', '#8a98a8', .5), parent=g) for q in (1, -1)]; return g
def tray(par, loc): g = empty(loc, par); M = mat('try', '#5ab4e8', .5, coat=.3); box((.56, .44, .03), (0, 0, .02), M, parent=g); [box((.58, .03, .11), (0, q * .22, .06), M, parent=g, bevel=.01) for q in (1, -1)]; [box((.03, .44, .11), (q * .28, 0, .06), M, parent=g, bevel=.01) for q in (1, -1)]; return g
def pile(par, loc, n=6, seed=1, s=.62):
    R = random.Random(seed); g = empty(loc, par)
    for i in range(n): o = loose(('greave', 'shoulder', 'cuisse', 'gaunt', 'shoulder', 'greave')[i % 6], s * 1.3); o.parent = g; o.location = (R.uniform(-.16, .16), R.uniform(-.1, .1), .09 + .065 * i); o.rotation_euler = (1.57 + R.uniform(-.3, .3), R.uniform(-.5, .5), R.uniform(0, 6))
    return g
# ---------- shots ----------
BASE = ('breast', 'cl', 'cr', 'vl', 'vr', 'sl', 'sr')
def s_stuck():
    """Hook: beep, beep, beep."""
    hall(); A = Arch(0, .9); p = knight('sad', on=NAMES); g = guard(); b = belt(1.50, 1.3, .1); [pile(b, (x, 0, .80), 5, i, .6) for i, x in enumerate((-.25, .35))]; w = wand(); cam = Cam(36); G = glints(8)
    def f(t, D): B = [.15, .95, 1.75, 2.5]; k = beeps(t, B, .5); A.on(k); z = .02 * k; place(p, -.05, .55, pi + .12 * math.sin(t * 2.2), z); q = ease((t - .25) / .2) * (1 - ease((t - 2.2) / .3)); [arm(p, i, 2.6 * q + .1, -.55 * q + .1, .25) for i in (0, 1)]; visor(p, 1 - ease((t - .15) / .06) * (1 - ease((t - .7) / .25))); p['head'].rotation_euler = (-.05 * k, 0, .35 * ease((t - 1.9) / .25)); place(g, .74, -.35, pi - .95); arm(g, 1, 1.25, -.15 + .25 * math.sin(t * 7), .35); arm(g, 0, .15, .1, .5); h = hnd(g, 1, .3); w.location = h; w.rotation_euler = (.3, -.9 - .25 * math.sin(t * 7), 0); blink_p(p, t, (1.3, 2.3)); blink_p(g, t, (.8, 2.0)); cam.put(lerp((.15, -4.9, 1.75), (.1, -4.2, 1.7), ease(t / D)), (.12, .3, 1.42), None, .008 + .02 * k, t)
    return f
def s_forty():
    """Forty minutes of this."""
    hall(None); A = Arch(-.1, 3.0); A.on(0); b = belt(.0, 3.4, .55); T = [tray(b, (-1.1 + .72 * i, 0, .80)) for i in range(4)]; [pile(x, (0, 0, .02), 7, i + 3, .66) for i, x in enumerate(T[:3])]; h = loose('helm', 1.05); h.parent = T[3]; h.location = (0, 0, .24); h.rotation_euler = (0, 0, pi - .3); p = knight('sad', on=BASE); p2 = folk(0); p3 = folk(3); ck = empty((1.05, 3.2, 3.1)); cyl(.42, .08, (0, 0, 0), dark(), parent=ck, rot=(pi / 2, 0, 0)); cyl(.37, .09, (0, -.006, 0), mat('ckf', '#ffffff', .5, emit=.3), parent=ck, rot=(pi / 2, 0, 0)); H = [empty((0, -.06, 0), ck) for _ in range(2)]; [box((.03, .02, l), (0, 0, l / 2 - .03), dark(), parent=e) for e, l in zip(H, (.22, .32))]; cam = Cam(36)
    def f(t, D): place(p, -.35, 1.35, pi + .1); place(p2, .45, 2.1, pi, .0); place(p3, .98, 2.5, pi); k = (t * 1.3) % 1; arm(p, 0, .8 + .5 * math.sin(t * 8), .0, 1.1); arm(p, 1, .8 - .5 * math.sin(t * 8), .0, 1.1); p['head'].rotation_euler = (-.12, .08 * math.sin(t * 4), .1); [arm(q, i, .75, -.25, 1.5) for q in (p2, p3) for i in (0, 1)]; p2['head'].rotation_euler = (.28, .12 * math.sin(t * 1.6), 0); p3['head'].rotation_euler = (-.02, .16, .2 * math.sin(t * 2)); H[0].rotation_euler.y = 1.0 + t * .9; H[1].rotation_euler.y = t * 10.8; blink_p(p, t, (.6, 1.6)); blink_p(p3, t, (1.0, 1.15)); cam.put(lerp((-.35, -4.2, 2.0), (.25, -3.9, 1.95), ease(t / D)), (.08, 1, 1.58), None, .005, t)
    return f
def s_five():
    """Boarding in five minutes."""
    hall(None); K = mat('bdk', '#14181f', .3, coat=.6); box((2.3, .12, 1.75), (0, 2.2, 2.25), K, bevel=.04); Y = mat('bdy', '#ffd23a', .5, emit=1.6); W = mat('bdw', '#ffffff', .5, emit=1.0); R_ = mat('bdr', '#ff4a3a', .5, emit=2.2); text('DEPARTURES', .21, (0, 2.12, 2.92), Y); rows = (('ATLANTIS', 'DELAYED'), ('NARNIA' if 0 else 'OZVILLE', 'ON TIME'), ('CAMELOT', '5 MIN'), ('EL DORADO', 'LOST')); tx = []
    for i, (a, b) in enumerate(rows): m = R_ if i == 2 else W; z = 2.60 - .27 * i; text(a, .155, (-1.02, 2.12, z), m, align='LEFT'); tx.append(text(b, .155, (1.02, 2.12, z), m, align='RIGHT'))
    hb = box((2.2, .02, .25), (0, 2.135, 2.06), mat('bdh', '#4a1a1a', .5, emit=.5)); p = knight('wow'); cam = Cam(38)
    def f(t, D): on = (t % .5) < .34; tx[2].hide_render = not on; place(p, .0, .55, .0 + 2.7 * ease((t - 1.15) / .2)); k = ease((t - 1.2) / .2); [arm(p, i, lerp(.1, 1.0, k), lerp(.1, .55, k), lerp(.2, 1.5, k)) for i in (0, 1)]; p['head'].rotation_euler = (.25 * (1 - k), 0, .0); visor(p, 1); blink_p(p, t, (1.6,)); cam.put(lerp((.0, -4.4, 1.7), (.0, -3.9, 1.75), ease(t / D)), (0, 1, 1.80), None, .005, t)
    return f
def s_any():
    """Any metal, sir?"""
    hall(); g = guard(); place(g, 0, 0, pi); w = wand(); A = Arch(.9, 2.2); A.on(0); cam = Cam(48)
    def f(t, D): k = ease((t - .1) / .25); arm(g, 1, .3 + .9 * k, .15, .8); arm(g, 0, .2, .12, .5); w.location = hnd(g, 1, .3); w.rotation_euler = (.1, .1 * math.sin(t * 5), 0); g['head'].rotation_euler = (.03, .12 * k, .18); blink_p(g, t, (.35, 1.1)); cam.put(lerp((.05, -2.8, 1.55), (0, -2.45, 1.55), t / D), (0, 0, 1.38), None, .004, t)
    return f
def s_look():
    """He looks down at himself."""
    hall(); p = knight(); A = Arch(0, 1.6); A.on(0); G = glints(12); cam = Cam(38)
    def f(t, D): place(p, 0, 0, pi); k = ease((t - .15) / .3) * (1 - ease((t - 1.35) / .2)); p['head'].rotation_euler = (-.42 * k, .0, .5 * math.sin((t - .5) * 5) * k); [arm(p, i, .25 * k, .1 + .45 * k, .5 * k) for i in (0, 1)]; p['body'].rotation_euler.x = -.06 * k; visor(p, 1); blink_p(p, t, (1.45,)); burst(G, (.0, -.3, 1.05), t, .55, .5, .7); cam.put(lerp((.1, -4.3, 1.2), (.0, -3.9, 1.25), ease(t / D)), (0, 0, 1.06), None, .005, t)
    return f
def s_some():
    """Some."""
    hall(None); p = knight(); place(p, 0, 0, pi); cam = Cam(58)
    def f(t, D): k = ease((t - .55) / .09); b = .12 * math.exp(-max(0, t - .64) * 14) * math.sin(max(0, t - .64) * 50); visor(p, 1 - k + b * (t > .64)); p['head'].rotation_euler = (.0, .12 * ease(t / .25), 0); arm(p, 0, .15, .1, .3); arm(p, 1, .9, .35, 1.3); blink_p(p, t, (.3,)); cam.put(lerp((.04, -2.5, 1.62), (0, -2.2, 1.62), t / D), (0, 0, 1.52), None, .004 + .02 * k * math.exp(-max(0, t - .6) * 8), t)
    return f
def beep(on, off, item, seed):
    hall(); A = Arch(0, .75); p = knight('sad', on=on); g = guard(); place(g, .86, .1, pi - .7); b = belt(-1.02, .9, -.35); T = tray(b, (.05, 0, .80)); seed and pile(T, (-.02, 0, .0), seed, 2, .6); L = [loose(n, 1.28) for n in item]; cam = Cam(38)
    def f(t, D):
        k = beeps(t, (.05,), .6) or beeps(t, (D - .35,), .5); A.on(k); z = walk(p, t, 2.0) if t < .0 else 0; place(p, .0, .55, pi + .10, .05 * k); q = ease((t - .55) / .25); w = ease((t - .95) / .35); wear(p, [n for n in on if n not in off or t < .85]); [arm(p, i, lerp(.2, (2.3, 2.3)[i] if 'helm' in off else 1.15, q) * (1 - w) + w * .2, lerp(.1, -.30 if 'helm' in off else -.45, q) * (1 - w) + .1 * w, lerp(.2, .9, q) * (1 - w) + .2 * w) for i in (0, 1)]; p['head'].rotation_euler = (-.05 + .1 * k, 0, .25 * w * -1)
        for i, o in enumerate(L):
            u = (t - .85 - .06 * i) / .50; a = Vector((-.05 + .18 * i * (len(L) > 1), .30, 1.85 if 'helm' in off else 1.25)); c = Vector((-.97 + .18 * (i - .5) * (len(L) > 1), -.38, 1.10 + .05 * i)); k2 = max(0, min(1, u)); o.location = a.lerp(c, k2) + Vector((0, 0, .9 * k2 * (1 - k2) * 2)) if u > 0 else (0, 0, -9); o.rotation_euler = (k2 * 2 * pi + (0 if 'helm' in off else 1.4), 0, pi + .4 * k2)
        arm(g, 1, .2 + 1.1 * ease((t - .1) / .2) * (1 - ease((t - .6) / .2)), .0, .4); arm(g, 0, .1, .1, .4); g['head'].rotation_euler = (0, .10, .05 * math.sin(t * 5)); blink_p(p, t, (.45, 1.4)); blink_p(g, t, (1.1,)); bb = math.exp(-max(0, t - 1.36) * 12) * (t > 1.36); cam.put(lerp((.05, -4.7, 1.7), (-.05, -4.3, 1.65), ease(t / D)), (-.05, .2, 1.36), None, .006 + .02 * k + .02 * bb, t)
    return f
def s_beep1():
    """Off comes the helmet."""
    return beep(NAMES, ('helm',), ('helm',), 0)
def s_beep2():
    """Off come the gloves."""
    return beep(tuple(n for n in NAMES if n != 'helm'), ('gl', 'gr'), ('gaunt', 'gaunt'), 6)
def s_line():
    """All the way to the parking lot."""
    hall(None, False); A = Arch(0, .2); A.on(0); p = knight('sad', on=BASE); P = []
    for i in range(5): q = folk(i, ('sad', 'sad', 'happy', 'sad', 'wow')[i]); [arm(q, j, *((.75, -.25, 1.5), (.1, .1, .2), (.1, .1, .2), (.9, .0, 1.3), (.1, .1, .2))[i]) for j in (0, 1)]; P.append(Copies(q['root']))
    S = Copies(suitcase(None, '#ff8a2a')), Copies(suitcase(None, '#4ab0e8')); R = random.Random(4); path = []; [path.append((1.6 + .0 * r, 0)) for r in range(0)]
    for r in range(5): xs = [-2.3 + .72 * i for i in range(7)]; xs = xs if r % 2 else xs[::-1]; path += [(x, 1.4 + 1.0 * r) for x in xs]
    path = [(.02, 1.0)] + path + [(-2.3 + .0 * i, 8.0 + .9 * i) for i in range(1)] ; [(P[R.randrange(5)].add((x + R.uniform(-.06, .06), y, 0), pi + R.uniform(-.25, .25)), R.random() < .35 and S[i % 2].add((x + .30, y - .12, 0), 0, .8)) for i, (x, y) in enumerate(path)]; [P[i % 5].add((1.9 - .8 * (i % 2) * 0 + .35 * math.sin(i), 8.6 + 1.0 * i, -.2), pi, 1) for i in range(34)]; C = [Copies(_car(c)) for c in ('#e8402a', '#4a8ae0', '#f4c43a')]; [C[(i * 2 + j) % 3].add((-9 + 3.4 * i + 1.6 * (i > 2), 20 + 6.5 * j, -.25), 0) for i in range(6) for j in range(3)]; PK = board([('P', 1.0)], (1.1, 1.1), (-3.4, 16, 4.2), '#2f6fe0', 0, .95, '#ffffff', '#ffffff'); cyl(.08, 4, (-3.4, 16.1, 1.8), steel()); st = [cyl(.03, .95, (x, y, .47), gold()) for x in (-2.7, 2.5) for y in (1.9, 2.9, 3.9, 4.9)]; RB = mat('rbb', '#d8303a', .6); [box((5.2, .03, .07), (-.1, y, .88), RB) for y in (1.9, 2.9, 3.9, 4.9)]; cam = Cam(30)
    def f(t, D): place(p, 0, -.45, pi); [arm(p, i, .2, .35, .8) for i in (0, 1)]; p['head'].rotation_euler = (-.0, 0, .5 * ease((t - .3) / .3) * (1 - ease((t - 1.3) / .3))); blink_p(p, t, (.25, 1.5)); k = ease((t - .25) / (D - .3)); cam.put(lerp((.1, -4.0, 1.7), (.9, -7.6, 7.6), k), lerp((0, .5, 1.45), (.2, 6.6, .0), k), None, .008, t)
    return f
def _car(c): g = empty(); M = mat('car' + c, c, .25, coat=.8); box((1.8, 3.9, .7), (0, 0, .65), M, parent=g, bevel=.18); box((1.5, 2.0, .6), (0, .2, 1.2), mat('cgl', '#1e2e40', .05, coat=1), parent=g, bevel=.2); box((1.44, 1.7, .08), (0, .2, 1.50), M, parent=g, bevel=.03); [cyl(.34, .22, (q * .85, y, .34), dark(), parent=g, rot=(0, pi / 2, 0)) for q in (1, -1) for y in (-1.2, 1.2)]; return g
def s_steel():
    """Fifty pounds, one big suitcase."""
    hall(None); S = mat('blc', '#e8b83a', .35, .4, coat=.4); cyl(.50, .10, (0, .6, .05), S, .42); cyl(.055, 1.75, (0, .6, .9), S); ball(.10, (0, .6, 1.80), S, seg=20); bm = empty((0, .6, 1.72)); box((2.1, .07, .08), (0, 0, 0), S, parent=bm, bevel=.02); PN = []
    for q in (1, -1): e = empty((q * .98, 0, 0), bm); pn = empty((0, 0, 0), e); [tube([(0, 0, 0), (.36 * math.cos(a), .30 * math.sin(a), -.72)], .010, S, pn) for a in (.8, 2.35, 3.9, 5.5)]; cyl(.47, .05, (0, 0, -.74), S, .40, pn); PN.append(pn)
    ar = empty((0, 0, -.72), PN[1]); pile(ar, (0, 0, .0), 7, 5, .60); h = loose('helm', .95); h.parent = ar; h.location = (-.03, -.06, .66); h.rotation_euler = (0, 0, pi - .2); br = loose('breast', .9); br.parent = ar; br.location = (.08, .1, .45); br.rotation_euler = (.3, .2, pi + .5); sc = suitcase(None, '#ff5a7a'); g = guard('happy'); place(g, .36, 1.5, pi); cam = Cam(36); GL = glints(10)
    def f(t, D): t0 = 1.35; k = ease((t - t0) / .5); w = math.exp(-max(0, t - t0 - .3) * 2.2) * math.sin(max(0, t - t0 - .3) * 9) * .14 * (t > t0 + .3); a = -.24 * (1 - k) + w; bm.rotation_euler.y = a; [setattr(pn, 'rotation_euler', (0, -a, 0)) for pn in PN]; bpy.context.view_layer.update(); b = PN[0].matrix_world @ Vector((0, 0, -.71)); d = max(0, 1 - ease(min(1, t / t0)) ** 1.5) if t < t0 else 0; sc.location = b + Vector((0, 0, 2.3 * (1 - min(1, max(0, (t - .85) / .5)) ** 2))); sc.scale = (1.15, 1.15, 1.15); arm(g, 0, .9 * ease((t - 2.1) / .2), .15, 1.0); arm(g, 1, .1, .1, .3); g['head'].rotation_euler = (.0, .1 * math.sin(t * 3), -.35 * (1 - ease((t - .9) / .2)) + .35 * ease((t - .9) / .2) * (1 - ease((t - 2.1) / .3))); blink_p(g, t, (.7, 1.9, 2.7)); burst(GL, (1.0, .2, 1.1), t, 1.36, .5, .5); cam.put(lerp((.05, -5.0, 1.6), (.0, -4.4, 1.55), ease(t / D)), (0, .6, 1.25), None, .005 + .02 * math.exp(-abs(t - 1.38) * 9), t)
    return f
OFF = dict(helm=(0, .0, .75), breast=(0, 1.0, .1), sl=(.75, 0, .35), sr=(-.75, 0, .35), gl=(.8, 0, -.2), gr=(-.8, 0, -.2), cl=(.75, 0, 0), cr=(-.75, 0, 0), vl=(.8, 0, -.05), vr=(-.8, 0, -.05))
def snap(p, t, t0, gap, d=.22, order=('vl', 'vr', 'cl', 'cr', 'breast', 'sl', 'sr', 'gl', 'gr', 'helm')):
    """Pieces fly in and land one after another."""
    on = []
    for i, n in enumerate(order):
        u = (t - t0 - gap * i) / d; k = ease(u) ** 2; p['A'][n].location = Vector(OFF[n]) * (1 - k); u > 0 and on.append(n)
    wear(p, on); return [t0 + gap * i + d for i in range(len(order))]
def field(x=0):
    sky(*DAY, .95); sun((.85, 0, .55), 4.4, '#fff0d0', .012); box((240, 240, .1), (0, 70, -.05), mat('mdw', '#6cb844', .95, bump=.9, bump_scale=3, vary=.3)); forest([(-9, 13, 0), (-6.3, 17, 0), (7.5, 14, 0), (11, 19, 0), (15, 15, 0), (-15, 18, 0), (20, 22, 0), (-3, 30, 0)], 6, ('#4f9a3a', '#5aae40', '#3f8a34')); S = mat('cst', '#c8c0b4', .9, bump=.5, bump_scale=3, vary=.12); R_ = mat('csr', '#c8402e', .7); g = empty((2, 32, 0))
    for a, h, r in ((-6, 8, 1.6), (-2, 10.5, 1.9), (3, 9, 1.7), (7, 7.5, 1.5)): cyl(r, h, (a, 0, h / 2), S, parent=g); cyl(r * 1.25, r * 1.9, (a, 0, h + r * .95), R_, .02, g); box((.5, .1, 1.1), (a, -r, h * .7), dark(), parent=g)
    box((14, 2, 5.5), (.5, .5, 2.75), S, parent=g); [box((.8, 2.1, .8), (-6 + 1.5 * i, .5, 5.8), S, parent=g) for i in range(10)]; M = cloud_mat(); [cloud(l, s, M, i) for i, (l, s) in enumerate((((-9, 50, 20), 4.5), ((12, 55, 24), 5)))]; Y = mat('flw', '#ffe04a', .7); W = mat('fl2', '#ffffff', .7); rn = random.Random(3); [ball((.05, .05, .035), (rn.uniform(-6, 9), rn.uniform(-1.5, 7), .12), rn.choice((Y, W)), seg=10) for _ in range(70)]
def s_spread():
    """Spread out, it isn't so bad."""
    field(); p = knight(); place(p, 0, 0, pi); G = glints(10); cam = Cam(36)
    def f(t, D): T = snap(p, t, .05, .13, .26); arm(p, 0, .25, .42, .25); arm(p, 1, .25, .42, .25); visor(p, 1); h = max([math.exp(-(t - a) * 14) * (t > a) for a in T]); p['root'].location.z = .0; p['root'].scale = (.98 * (1 + .015 * h), .98 * (1 + .015 * h), .98 * (1 - .02 * h)); k = ease((t - 1.75) / .2); [arm(p, i, lerp(.25, .75, k), lerp(.42, .62, k), lerp(.25, 1.9, k)) for i in (0, 1)]; blink_p(p, t, (.6, 1.6)); burst(G, (0, -.3, 1.9), t, T[-1], .6, .5); cam.put(lerp((.1, -4.9, 1.25), (0, -4.5, 1.25), ease(t / D)), (0, 0, 1.08), None, .004 + .012 * h, t)
    return f
def s_run():
    """Run."""
    field(); p = knight(); cam = Cam(36); V = 4.2; D_ = mat('dst', '#e8dcb0', 1, sss=.3); P = [nosh(ball(.10, (0, 0, -9), D_, seg=14)) for _ in range(8)]
    def f(t, D):
        x = -2.4 + V * t; z = walk(p, t, 4.6, .95); place(p, x, 0, -pi / 2 - .45, z + .10 * abs(math.sin(t * 2 * pi * 2.3))); [arm(p, i, .9 * math.sin(t * 2 * pi * 2.3 + pi * i), .12, 1.4) for i in (0, 1)]; p['body'].rotation_euler.x = -.14; visor(p, 1 - .15 * abs(math.sin(t * 14)))
        for i, o in enumerate(P): t0 = .16 * i; u = t - t0; o.location = (-2.4 + V * t0 - .2, .1 * (-1) ** i, .08 + .25 * u) if 0 < u < .6 else (0, 0, -9); o.scale = (max(.01, (.5 + 1.6 * u) * (1 - u / .6)),) * 3
        cam.put((x + .15, -4.4, 1.35), (x + .25, 0, 1.0), None, .03, t)
    return f
def s_lie():
    """Lie down. Get up."""
    field(); p = knight(); cam = Cam(36); G = glints(12)
    def f(t, D): a = ease((t - .10) / .38) ** 1.6; b = ease((t - 1.05) / .32); k = a * (1 - b); h = .55 * math.sin(pi * min(1, max(0, (t - 1.05) / .42))); p['root'].rotation_euler = (1.50 * k, 0, pi - .95 * 1); p['root'].location = (lerp(.1, -.85, k), .2, .16 * k + h); y = ease((t - .6) / .2) * (1 - b); [arm(p, i, .1 + 2.7 * y * (i == 0) + 2.7 * y * (i == 1), -.5 * y + .1, .2) for i in (0, 1)]; e = ease((t - 1.45) / .15); e > 0 and [arm(p, i, 2.6 * e, -.55 * e, .2) for i in (0, 1)]; visor(p, 1); j = math.exp(-max(0, t - .48) * 9) * (t > .48) + math.exp(-max(0, t - 1.47) * 9) * (t > 1.47); blink_p(p, t, (.48, .8)); burst(G, (.2, -.3, .4), t, .48, .8, .5, .3); cam.put(lerp((.1, -4.9, 1.5), (0, -4.6, 1.45), ease(t / D)), (.02, 0, 1.0), None, .005 + .04 * j, t)
    return f
def s_mount():
    """And climb on a horse, all by himself."""
    field(); h = horse(); p = knight(); cam = Cam(34); G = glints(12)
    def f(t, D):
        hplace(h, .15, .5, -pi / 2 - .35, 0); k = max(0, min(1, (t - .55) / .55)); e = k * k * (3 - 2 * k); sq = ease((t - .25) / .25) * (1 - ease((t - .52) / .08)); land = math.exp(-max(0, t - 1.10) * 7) * (t > 1.10); seat = Vector((.10, .46, 1.34 - .86 * .98 + .11)); a = Vector((-.95, -.35, 0)); p['root'].location = a.lerp(seat, e) + Vector((0, 0, 1.5 * k * (1 - k) * 2 - .10 * sq - .04 * land)); p['root'].rotation_euler = (0, 2 * pi * e * 0, lerp(-pi / 2 - .5, -pi / 2 - .35, e)); s = ease((t - .8) / .25); [(setattr(p['legs'][i], 'rotation_euler', (1.0 * s + .5 * sq, q * -.62 * s * -1 * -1, 0)), setattr(p['knees'][i], 'rotation_euler', (-1.1 * s - 1.0 * sq, 0, 0))) for i, q in ((0, 1), (1, -1))]
        r = ease((t - .5) / .2); w = ease((t - 1.3) / .25); arm(p, 0, lerp(.2, 2.0, r) * (1 - w) + .8 * w, .15, .6); arm(p, 1, lerp(.2, 2.0, r) * (1 - w) + 2.7 * w, lerp(.1, -.35 + .2 * math.sin(t * 9), w), .25); visor(p, 1); p['head'].rotation_euler = (.03, 0, -.5 * w); h['root'].location.z = -.05 * land; h['h'].rotation_euler = (.05 * math.sin(t * 3) + .25 * land, 0, .35 * ease((t - 1.4) / .25)); hblink(h, t, (.6, 1.12, 2.2)); blink_p(p, t, (1.7, 2.4)); burst(G, (.1, -.2, 1.8), t, 1.12, .9, .5); cam.put(lerp((.05, -5.9, 1.7), (.05, -5.3, 1.75), ease(t / D)), (.12, .2, 1.45), None, .005 + .02 * land, t)
    return f
def s_lucky():
    """Which is lucky."""
    hall(); p = knight(on=()); place(p, 0, 0, pi); A = Arch(0, 1.5); A.on(0); b = belt(1.1, .8, .1); pile(b, (0, 0, .80), 8, 7, .62); cam = Cam(42)
    def f(t, D): [arm(p, i, .15, .75, 1.3, 1.1) for i in (0, 1)]; p['head'].rotation_euler = (.05, .05, .15 * math.sin(t * 2)); p['root'].location.z = .02 * abs(math.sin(t * 7)); blink_p(p, t, (.5,)); cam.put(lerp((.05, -3.9, 1.4), (0.03, -3.5, 1.42), t / D), (.05, 0, 1.18), None, .004, t)
    return f
def s_final():
    """Final call."""
    hall(None); K = mat('bdk', '#14181f', .3, coat=.6); box((2.1, .12, .78), (0, 1.6, 2.35), K, bevel=.04); R_ = mat('bdr', '#ff4a3a', .5, emit=2.6); W = mat('bdw', '#ffffff', .5, emit=1.2); a = text('FINAL CALL', .28, (0, 1.52, 2.50), R_); text('CAMELOT   GATE 9', .15, (0, 1.52, 2.17), W); sp = empty((-.0, 1.3, 3.42)); cyl(.20, .28, (0, 0, 0), mat('spk', '#f4f7fa', .4), .34, sp, (pi / 2, 0, 0)); cyl(.28, .02, (0, -.145, 0), dark(), parent=sp, rot=(pi / 2, 0, 0)); O = mat('rng', '#ffe08a', .5, emit=2); RG = [nosh(_torus(1, .016, (0, 0, -9), O, None, (pi / 2, 0, 0))) for _ in range(4)]; p = knight('wow', on=()); cam = Cam(38)
    def f(t, D):
        for i, o in enumerate(RG): u = (t * 1.5 + i / 4) % 1; o.location = (0, 1.35 - .2 * u, 3.42); o.scale = (.25 + .42 * u,) * 3 if u < .95 else (.001,) * 3
        sp.scale = (1 + .05 * math.sin(t * 40),) * 3; a.hide_render = (t % .44) > .30; place(p, 0, .1, pi, .22 * max(0, math.sin(pi * (t - .55) / .3)) * (.55 < t < .85)); k = ease((t - .55) / .15); [arm(p, i, lerp(.15, 1.0, k), lerp(.1, .55, k), lerp(.2, 1.7, k)) for i in (0, 1)]; p['head'].rotation_euler = (.28 * ease((t - .2) / .2) * (1 - ease((t - 1.1) / .2)), 0, .55 * math.sin((t - 1.2) * 12) * (t > 1.2)); blink_p(p, t, (.3, 1.25)); cam.put(lerp((.0, -5.0, 1.85), (.0, -4.5, 1.85), ease(t / D)), (0, .6, 1.85), None, .006, t)
    return f
def s_don():
    """All of it. Back on."""
    hall(); p = knight('sad', on=()); place(p, 0, 0, pi); A = Arch(0, 1.6); A.on(0); G = glints(10); cam = Cam(36)
    def f(t, D): T = snap(p, t, .02, .125, .20, ('vr', 'vl', 'cr', 'cl', 'breast', 'sr', 'sl', 'gr', 'gl', 'helm')); h = max([math.exp(-(t - a) * 14) * (t > a) for a in T]); p['root'].rotation_euler.z = pi + .12 * math.sin(t * 24) * (t < 1.35); [arm(p, i, .55 + .35 * math.sin(t * 20 + 3 * i), .45, .7) for i in (0, 1)]; visor(p, 1 - ease((t - 1.5) / .07)); p['head'].rotation_euler = (-.05, 0, .1 * math.sin(t * 15)); burst(G, (0, -.3, 1.9), t, T[-1], .6, .5); cam.put(lerp((.1, -4.7, 1.3), (0, -4.3, 1.3), ease(t / D)), (0, 0, 1.10), None, .006 + .02 * h, t)
    return f
def s_sprint():
    """Clank, clank, clank."""
    hall('GATES', True, 0); [box((.5, .5, 3.4), (q * 3.0, y, 1.7), mat('clm', '#f0f4f8', .4, coat=.3), bevel=.05) for q in (1, -1) for y in (-1, 3)]; p = knight('wow'); F = [folk(i, 'wow') for i in (0, 1, 2)]; cam = Cam(34)
    for q, (x, y, r) in zip(F, ((-1.35, 1.2, pi + .9), (1.45, .2, pi - .9), (1.3, 3.2, pi - .8))): place(q, x, y, r); [arm(q, i, 2.3, -.5, .5) for i in (0, 1)]
    def f(t, D): y = 5.2 - 3.0 * t; z = walk(p, t, 5.0, .95); s = abs(math.sin(t * 2 * pi * 2.5)); place(p, .12 * math.sin(t * 5), y, pi, z + .10 * s); [arm(p, i, .9 * math.sin(t * 2 * pi * 2.5 + pi * i), .15, 1.4) for i in (0, 1)]; p['body'].rotation_euler.x = -.16; visor(p, 1 - .22 * s); p['head'].rotation_euler = (.08, .05 * math.sin(t * 15), 0); [q['root'].__setattr__('location', (q['root'].location.x, q['root'].location.y, .06 * abs(math.sin(t * 9 + i)))) for i, q in enumerate(F)]; blink_p(p, t, (.9,)); cam.put((.1, y - 4.4 - .3 * t, 1.35), (0, y, 1.20), None, .035, t, .02 * math.sin(t * 2 * pi * 2.5))
    return f
def shop(x, name, col, item):
    g = empty((x, 2.6, 0)); W = mat('shw' + col, col, .7); box((3.3, .2, 3.4), (0, .9, 1.7), W, parent=g); box((2.7, .1, 1.7), (0, .78, 1.45), mat('shi', '#fff2d8', .6, emit=.5), parent=g); b = board([(name, 1.0)], (2.2, .46), (0, .55, 2.85), '#ffffff', 0, .30, '#2a2a3a', col); b.parent = g; n = 9; [box((3.3 / n, .8, .04), (-1.65 + 3.3 * (i + .5) / n, .45, 2.42), mat('sha%d' % (i % 2), ('#ffffff', col)[i % 2], .8), (.35, 0, 0), g) for i in range(n)]; box((2.9, .5, .9), (0, .35, .45), mat('shc', '#c89a64', .6), parent=g, bevel=.03); [item(g, (-1.1 + .44 * i, .32, .95)) for i in range(6)]
def s_shops():
    """Past the shops."""
    hall(None, False); I = mat('it1', '#ff7ab8', .5); shop(-4.6, 'SNACKS', '#ff9a3a', lambda g, l: ball((.14, .14, .12), (l[0], l[1], l[2] + .08), mat('dnt', '#ff8ac0', .4, coat=.4), g, seg=18)); shop(-1.0, 'HATS', '#5ab86a', lambda g, l: (ball((.17, .17, .03), l, I, g, seg=20), ball((.10, .10, .10), (l[0], l[1], l[2] + .05), I, g, seg=18))); shop(2.6, 'SOCKS', '#5a9ae8', lambda g, l: tube([(l[0], l[1], l[2] + .30), (l[0], l[1], l[2] + .08), (l[0] + .13, l[1], l[2] + .04)], .05, mat('sck', '#ffd23a', .8), g)); shop(6.2, 'NAPS', '#a86ae0', lambda g, l: box((.3, .2, .14), (l[0], l[1], l[2] + .08), mat('plw', '#ffffff', .9), parent=g, bevel=.06)); p = knight('wow'); cam = Cam(32); V = 5.2; L = mat('spl', '#ffffff', .5, emit=1.0); S = [nosh(box((.9, .012, .02), (0, 0, -9), L)) for _ in range(10)]
    def f(t, D): x = -4.2 + V * t; z = walk(p, t, 5.0, .95); s = abs(math.sin(t * 2 * pi * 2.5)); place(p, x, 0, -pi / 2 - .35, z + .10 * s); [arm(p, i, .9 * math.sin(t * 2 * pi * 2.5 + pi * i), .15, 1.4) for i in (0, 1)]; p['body'].rotation_euler.x = -.18; visor(p, 1 - .2 * s); [setattr(o, 'location', (x - .9 - ((i * .37 + t * 3) % 1) * 1.6, .1 * (i % 3), .3 + .17 * i)) for i, o in enumerate(S)]; cam.put((x + .15, -4.7, 1.55), (x + .2, 0, 1.25), None, .03, t)
    return f
def s_over():
    """Over a suitcase."""
    hall(); sc = suitcase(None, '#ff5a7a'); sc.location = (0, 0, 0); q = folk(3, 'wow'); place(q, .95, .95, pi - .5); p = knight('wow'); cam = Cam(36)
    def f(t, D): k = t / D; x = -2.9 + 5.6 * k; u = max(0, min(1, (t - .32) / .62)); h = 4 * u * (1 - u) * 1.05; air = 0 < u < 1; z = walk(p, t, 5.0, .95); place(p, x, 0, -pi / 2 - .35, h + (0 if air else z)); air and [(setattr(p['legs'][i], 'rotation_euler', ((1.25, -1.0)[i] * math.sin(pi * u) ** .5, 0, 0)), setattr(p['knees'][i], 'rotation_euler', ((-.3, -.5)[i], 0, 0)), arm(p, i, (2.4, 2.4)[i], -.5, .2)) for i in (0, 1)]; not air and [arm(p, i, .9 * math.sin(t * 2 * pi * 2.5 + pi * i), .15, 1.4) for i in (0, 1)]; p['body'].rotation_euler.x = -.15; visor(p, 1); sc.rotation_euler = (0, .08 * math.sin(t * 30) * (.5 < t < .9), 0); [arm(q, i, 2.2, -.5, .5) for i in (0, 1)]; q['head'].rotation_euler = (.1, 0, .6 - 1.0 * k); cam.put(lerp((-.25, -4.9, 1.25), (.15, -4.9, 1.25), k), (lerp(-.35, .30, k), 0, 1.30), None, .02, t)
    return f
def s_slide():
    """Through the door."""
    hall(None); W = mat('gtw', '#dfe7ee', .6); [box((2.4, .2, 3.6), (q * 1.95, 2.4, 1.8), W) for q in (1, -1)]; box((1.5, .2, 1.1), (0, 2.4, 3.05), W); box((1.5, 3.5, .04), (0, 4.2, .01), mat('jbf', '#7a8a9a', .8)); [box((.08, 3.5, 2.5), (q * .78, 4.2, 1.25), mat('jbw', '#b8c8d8', .7, emit=.15), parent=None) for q in (1, -1)]; box((1.6, .1, 2.5), (0, 5.9, 1.25), mat('jbe', '#ffe6b0', .7, emit=1.0)); B = board([('GATE 9', 1.0)], (1.5, .40), (0, 2.15, 2.95), '#1e3a7a', 0, .27, '#ffd84a', '#ffffff'); dr = [box((.74, .08, 2.45), (0, 2.28, 1.23), mat('gdr', '#4a9ad8', .4, coat=.4), bevel=.02) for _ in (0, 1)]; p = knight('wow'); S = glints(16, '#ffd070', .016); cam = Cam(34)
    def f(t, D): k = 1 - (1 - min(1, t / 1.05)) ** 1.8; y = lerp(-3.3, 4.3, k); place(p, 0, y, 0, -.38); sit(p, .18, -.25, 1.35); p['root'].location.z = .17 - .86 * .98 + .05; p['body'].rotation_euler.x = .55; [arm(p, i, 2.5, -.5, .2) for i in (0, 1)]; visor(p, 1); c = ease((t - .35) / .75); [setattr(d, 'location', (q * lerp(1.12, .37, c), 2.28, 1.23)) for d, q in zip(dr, (1, -1))]; [setattr(o, 'location', (.35 * math.sin(i * 2.4) * (1 + 2 * ((t * 3 + i * .17) % 1)), y - .3 - 1.2 * ((t * 3 + i * .17) % 1), .05 + .35 * ((t * 3 + i * .17) % 1) * abs(math.cos(i * 1.7)))) if k < .98 else setattr(o, 'location', (0, 0, -9)) for i, o in enumerate(S)]; cam.put(lerp((.35, -6.2, 1.5), (.1, -4.2, 1.6), ease(t / 1.2)), (0, 1.5, 1.35), None, .02, t)
    return f
def s_made():
    """Made it."""
    expo(.4); sky('#d8dce4', '#e4e8f0', '#f0f4f8', .95); box((2.6, 6, .05), (0, 1, -.02), mat('jbf', '#5a6a7c', .8)); [box((.08, 6, 2.8), (q * 1.1, 1, 1.4), mat('jbw', '#c8d6e4', .6)) for q in (1, -1)]; [box((2.3, .08, 2.8), (0, 2.6, 1.4), mat('jbe', '#4a9ad8', .4, coat=.4))]; [box((.06, .10, 2.8), (q * .02, 2.54, 1.4), dark()) for q in (1,)]; p = knight(); G = glints(14); area((1.2, -3, 2.9), (0, 0, 1.2), 2, 110, '#fff0dc'); cam = Cam(42)
    def f(t, D): place(p, 0, 0, pi, .10 * abs(math.sin(t * 8)) * (t > .3)); k = ease((t - .15) / .15); [arm(p, i, lerp(.2, 2.7, k), lerp(.1, -.50, k), .25) for i in (0, 1)]; visor(p, 1); p['head'].rotation_euler = (.1 * k, 0, 0); burst(G, (0, -.3, 1.9), t, .2, .8, .6); blink_p(p, t, (.6,)); cam.put(lerp((.05, -3.9, 1.4), (0, -3.5, 1.45), t / D), (0, 0, 1.32), None, .006, t)
    return f
def cabin():
    """Two seats facing us, another row behind."""
    expo(.45); sky('#e8dcc8', '#f0e8dc', '#f8f0e4', .95); W = mat('cbw', '#f2f5f8', .5); box((6, .1, 3.4), (0, 3.4, 1.7), mat('cbb', '#c8d8e6', .7)); box((6, 8, .05), (0, 0, -.02), mat('cbf', '#3a5a8a', .9)); [box((.1, 8, 3.2), (q * 1.95, 0, 1.6), W) for q in (1, -1)]; M = mat('cwn', '#bfe4ff', .3, emit=1.6); [(ball((.02, .17, .23), (q * 1.90, y, 1.55), M, seg=24), setattr(_torus(.19, .03, (q * 1.885, y, 1.55), W, None, (0, pi / 2, 0)), 'scale', (1.3, 1, 1))) for q in (1, -1) for y in (-.5, .5, 1.5)]; [box((1.3, 6, .5), (q * 1.45, .8, 2.62), W, bevel=.15) for q in (1, -1)]; B = mat('sea', '#2f6fd0', .8, sheen=.4, bump=.2, bump_scale=60); H = mat('sh', '#ffffff', .8)
    def seat(x, y): box((.66, .60, .18), (x, y - .25, .46), B, bevel=.07); box((.66, .18, 1.0), (x, y + .12, .95), B, (-.10, 0, 0), bevel=.08); box((.44, .03, .22), (x, y + .02, 1.34), H, (-.10, 0, 0), bevel=.02); [box((.08, .50, .07), (x + q * .36, y - .2, .68), mat('sar', '#8a98a8', .5), bevel=.02) for q in (1, -1)]
    [seat(x, y) for x in (-.55, .55) for y in (.3, 1.9)]; box((6, 9, .1), (0, 0, 3.15), W); [box((.5, 5, .03), (q * .55, .5, 3.08), mat('cbl', '#fff6e0', .5, emit=3)) for q in (1, -1)]; area((1.2, -3.2, 2.9), (0, 0, 1.2), 2.2, 150, '#fff2e0'); area((-1.5, -2.5, 2.4), (0, 0, 1.2), 1.6, 40, '#d0e4ff')
def seated(p, x, y=.02, z=.55): place(p, x, y, pi, z - .86 * .98 + .09); sit(p, .10, -1.45, 1.45)
def s_horse():
    """One more thing, sir."""
    cabin(); p = knight('happy'); h = horse(saddle=False); a = guard('happy'); a['root'].scale = (.9,) * 3; cam = Cam(36); SB = mat('blt2', '#ffc81e', .6); b = tube([(-.33, .22, 0), (-.25, -.05, .0), (0, -.17, .0), (.25, -.05, 0), (.33, .22, 0)], .028, SB)
    def f(t, D): seated(p, -.55); hplace(h, .55, .62, pi, -.34); [setattr(l, 'rotation_euler', (-.9 if i % 2 == 0 else .2, 0, 0)) for i, (l, _) in enumerate(h['legs'])]; h['h'].rotation_euler = (.06 * math.sin(t * 2), .12 * math.sin(t * 1.7), .35 * ease((t - 1.9) / .2)); b.location = (.55, .10, .84); k = ease((t - .15) / .25); place(a, .02, 1.25, pi + .0, .12); arm(a, 0, 1.25 * k, .25, .4); arm(a, 1, .2, .1, .4); a['head'].rotation_euler = (-.06, .1, .25 * k); [arm(p, i, .55, .05, .9) for i in (0, 1)]; p['head'].rotation_euler = (.05 * 1, 0, .55 * ease((t - .9) / .25) * (1 - ease((t - 2.3) / .2))); visor(p, 1 - ease((t - 2.35) / .08)); hblink(h, t, (.5, 1.3, 2.05, 2.25)); blink_p(p, t, (.7, 1.6)); blink_p(a, t, (1.0, 2.4)); cam.put(lerp((.05, -4.0, 1.7), (.02, -3.5, 1.62), ease(t / D)), (.02, .2, 1.30), None, .005, t)
    return f
def s_cta():
    """Have a safe knight."""
    cabin(); p = knight('happy'); h = horse(saddle=False); hd = loose('helm', 1.0); cam = Cam(36); G = glints(12); MK = mat('msk', '#6a4ae0', .8, sheen=.4); mk = [ball((.100, .060, .082), (q * .078, -.148, .030), MK, h['h'], seg=18) for q in (1, -1)]; hd.location = (0, 0, -9)
    def f(t, D): seated(p, -.55); hplace(h, .55, .62, pi, -.34); [setattr(l, 'rotation_euler', (-.9 if i % 2 == 0 else .2, 0, 0)) for i, (l, _) in enumerate(h['legs'])]; s = ease((t - 1.7) / .3); [setattr(o, 'hide_render', t < 1.75) for o in mk]; h['h'].rotation_euler = (-.10 * s + .05 * math.sin(t * 2.4), (.10 * math.sin(t * 2)) * (1 - s) + .30 * s, 0); w = ease((t - .1) / .2) * (1 - ease((t - 2.5) / .2)); arm(p, 0, .5, .05, .9); arm(p, 1, lerp(.5, 2.5, w), lerp(.05, -.40, w) + .20 * math.sin(t * 9) * w, lerp(.9, .25, w)); p['head'].rotation_euler = (.03, .08 * math.sin(t * 3), 0); visor(p, 1); hblink(h, t, (.6, 1.4)); blink_p(p, t, (.5, 1.6, 2.6)); burst(G, (-.5, -.4, 1.7), t, .15, .6, .6); cam.put(lerp((.05, -3.9, 1.65), (.0, -3.5, 1.6), ease(t / D)), (.0, .2, 1.28), None, .005, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
