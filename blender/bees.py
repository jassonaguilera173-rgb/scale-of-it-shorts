"""Episode: Every Bee Vanished. So She Took the Job.  Usage: python bees.py SHOT OUT_DIR [first] [last] [step] [--draft]
Rosa and the other people face +Y at yaw 0 (pi = towards the camera); the bee and its friends face -Y. Metres; the bee is drawn large."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from penguin import paint, board, star
from oak import leaves, leafmat
FPS = 24
SHOTS = {'vault': 1.95, 'bar': 1.0, 'missing': 2.25, 'vanish': 4.1, 'picnic': 2.1, 'shelf': 3.3, 'choc': 1.65, 'cocoa': 2.75, 'four': 3.6, 'help': 2.7, 'brush': 2.8, 'climb': 1.2, 'job': 2.5, 'china': 2.55, 'sunset': 2.45, 'ear': 3.1, 'down': 2.45, 'hired': 1.1, 'cta': 4.5}
FAST = {'climb', 'vanish', 'job', 'sunset', 'hired', 'help'}
YL, BR = rgb('#ffc21a')[:3], rgb('#3a2414')[:3]
# ---------- little visitors ----------
def face_(h, r, y, s=1.0, white=True):
    """Two big eyes and a smile on the -Y side of a head of radius r."""
    W = mat('bew', '#ffffff', .12, coat=1); P = mat('bek', '#0a0a0e', .05, coat=1); S = mat('bes', '#ffffff', .2, emit=5); pu, ld = [], []
    for q in (1, -1): e = empty((q * r * .42, y - r * .78, r * .18), h); e.rotation_euler.z = q * .35; ball((r * .33, r * .20, r * .40), (0, 0, 0), W, e, seg=24); p = empty(parent=e); ball((r * .20, r * .10, r * .26), (0, -r * .14, 0), P, p, seg=20); ball(r * .065, (r * .06, -r * .235, r * .09), S, p, seg=10); pu.append(p); ld.append(e)
    m = tube([(-r * .24, y - r * .92, -r * .28), (0, y - r * .99, -r * .40), (r * .24, y - r * .92, -r * .28)], r * .045, mat('bmo', '#3a1a10', .7), h, [.6, 1, .6]); return pu, ld
def wingm(): m, nt, p = new_('wing'); p.inputs['Base Color'].default_value = rgb('#e8f6ff'); p.inputs['Alpha'].default_value = .55; p.inputs['Roughness'].default_value = .15; p.inputs['Coat Weight'].default_value = 1; p.inputs['Emission Color'].default_value = rgb('#ffffff'); p.inputs['Emission Strength'].default_value = .15; return m
def bee(s=.2, a=YL, b=BR, furry=True):
    """About 1.4 long at s = 1. Use fly() each frame."""
    root = empty(name='bee'); root.scale = (s,) * 3; g = empty(parent=root); ab = empty((0, .22, .0), g)
    o = blob([((0, .28, -.04), (.33, .44, .33)), ((0, .62, -.08), (.16, .18, .16))], .028, 5, 'bab'); paint(o, lambda c: _mix(a, b, _ss(-.25, .1, math.sin((c.y - .05) * 15))), 'babm', .5); o.parent = ab
    th = blob([((0, 0, .02), (.31, .29, .30))], .03, 4, 'bth'); th.parent = g
    paint(th, lambda c: _mix(a, (1, .93, .70), .45 + .3 * math.sin(c.x * 60) * math.sin(c.z * 55)) if furry else a, 'bthm', .9)
    h = empty((0, -.34, .08), g); o = ball((.30, .27, .28), (0, 0, 0), mat('bhd', '#ffcf3a' if a == YL else '#b8a890', .6, sheen=.5), h, seg=32); pu, ey = face_(h, .30, 0); K = mat('bkk', '#2a1a10', .6)
    for q in (1, -1): tube([(q * .10, -.10, .24), (q * .16, -.18, .42), (q * .24, -.30, .48)], .020, K, h); ball(.048, (q * .24, -.30, .48), K, h, seg=14)
    W = wingm(); wg = []
    for q in (1, -1):
        for L_, y in ((.62, .0), (.44, .16)): w = empty((q * .14, y, .26), g); o = ball((L_ / 2, L_ * .30, .010), (q * L_ * .50, .06, 0), W, w, seg=24); nosh(o); wg.append((w, q))
    arms = []
    for q in (1, -1): l = empty((q * .18, -.16, -.18), g); tube([(0, 0, 0), (q * .08, -.05, -.14), (q * .06, -.12, -.26)], .030, K, l); arms.append(l); [tube([(q * .16, y, -.20), (q * .26, y + .02, -.32), (q * .22, y + .06, -.46)], .026, K, g) for y in (.0, .14)]
    return dict(root=root, g=g, head=h, pup=pu, eyes=ey, wings=wg, arms=arms, ab=ab)
def fly(b, t, loc=None, yaw=None, blinks=(), look=(0, 0), hov=.03, tilt=0):
    if loc is not None: b['root'].location = Vector(loc) + Vector((hov * .5 * math.sin(t * 5.1), 0, hov * math.sin(t * 7.3)))
    if yaw is not None: b['root'].rotation_euler = (tilt, .10 * math.sin(t * 4.3), yaw)
    for i, (w, q) in enumerate(b['wings']): w.rotation_euler = (0, -q * (.35 + .65 * math.sin(t * 95 + i // 2 * .5)), q * (.25 if i % 2 == 0 else -.35))
    k = max([max(0, 1 - abs(t - x) / .09) for x in blinks] + [0]); [setattr(e, 'scale', (1, 1, max(.08, 1 - k))) for e in b['eyes']]; [setattr(p, 'location', (.02 * look[0], 0, .02 * look[1])) for p in b['pup']]; b['ab'].rotation_euler.x = -.12 + .08 * math.sin(t * 7)
def butterfly(s=.2, col='#ff7ab8'):
    root = empty(); root.scale = (s,) * 3; K = mat('bfk', '#3a2a3a', .6); ball((.07, .34, .07), (0, .05, 0), K, root, seg=20); h = empty((0, -.36, .05), root); ball(.15, (0, 0, 0), K, h, seg=24); pu, ey = face_(h, .15, 0); wg = []; [tube([(q * .05, -.06, .12), (q * .14, -.16, .34)], .014, K, h) for q in (1, -1)]
    for q in (1, -1): w = empty((q * .05, 0, .04), root); m = mat('bfw' + col, col, .5, emit=.1); o = blob([((q * .34, -.16, 0), (.32, .26, .025)), ((q * .26, .28, 0), (.24, .22, .025))], .025, 3, 'bw'); o.data.materials.append(m); o.parent = w; ball((.11, .09, .035), (q * .42, -.18, 0), mat('bfd', '#fff2b0', .5), w, seg=16); ball((.08, .07, .035), (q * .30, .30, 0), mat('bfd', '#fff2b0', .5), w, seg=16); wg.append((w, q))
    return dict(root=root, wings=wg, eyes=ey, pup=pu)
def flap(b, t, loc, yaw=0, f=14): b['root'].location = Vector(loc) + Vector((.04 * math.sin(t * 3), 0, .05 * math.sin(t * 5))); b['root'].rotation_euler.z = yaw; [setattr(w.rotation_euler, 'y', -q * (.5 + .75 * math.sin(t * f))) for w, q in b['wings']]
def beetle(s=.2):
    root = empty(); root.scale = (s,) * 3; R_ = mat('lbr', '#e8262c', .2, coat=1); K = mat('bkk', '#1a1410', .4, coat=.5); ball((.42, .46, .36), (0, .1, .18), R_, root); box((.014, .9, .02), (0, .1, .535), K, parent=root); [ball((.085, .085, .04), (q * x, y, z), K, root, (-.9 * (y - .1), q * x * 2, 0), 14) for q in (1, -1) for x, y, z in ((.17, -.05, .47), (.24, .22, .42), (.12, .36, .43))]; h = empty((0, -.38, .18), root); ball((.25, .2, .22), (0, 0, 0), K, h); pu, ey = face_(h, .24, 0); [tube([(q * .3, y, .05), (q * .48, y, -.02), (q * .52, y, -.16)], .03, K, root) for q in (1, -1) for y in (-.15, .1, .35)]; return dict(root=root, eyes=ey, pup=pu)
def humming(s=.3):
    root = empty(); root.scale = (s,) * 3; g = empty(parent=root); G, W, R_ = [rgb(c)[:3] for c in ('#1fa67a', '#f6f4ea', '#e8307a')]; o = blob([((0, .05, -.10), (.20, .22, .30)), ((0, -.02, .28), (.17, .18, .17)), ((0, .24, -.42), (.07, .10, .20))], .02, 5, 'hb'); paint(o, lambda c: _mix(G, _mix(W, R_, _ss(.05, .16, c.z)), _ss(-.02, -.08, c.y) * _ss(.30, .22, c.z)), 'hbm', .3); o.parent = g; tube([(0, -.16, .28), (0, -.40, .29), (0, -.62, .25)], .022, mat('bkk', '#1a1410', .4), g, [1.2, .8, .4]); h = empty((0, -.02, .30), g); pu, ey = face_(h, .17, .03); wg = []
    for q in (1, -1): w = empty((q * .15, .04, .08), g); o = ball((.34, .13, .016), (q * .32, .02, .0), mat('hbw', '#2fc08a', .4, sheen=.4), w, seg=24); wg.append((w, q))
    return dict(root=root, wings=wg, eyes=ey, pup=pu)
# ---------- plants ----------
def bloom(r=.06, col='#ffffff', eye_='#ffd23a', parent=None, loc=(0, 0, 0), face=(pi / 2 - .3, 0, 0), petals=5):
    """Flower whose face looks along its local +Z."""
    g = empty(loc, parent, 'bloom'); g.rotation_euler = face; P = mat('pet' + col, col, .55, sss=.3, emit=.08); [ball((r * .50, r * .36, r * .07), (r * .55 * math.cos(a), r * .55 * math.sin(a), .0), P, g, (0, -.35, a), 18) for a in [2 * pi * i / petals for i in range(petals)]]; ball((r * .22, r * .22, r * .14), (0, 0, r * .06), mat('pey' + eye_, eye_, .6), g, seg=16); [ball(r * .05, (r * .28 * math.cos(a), r * .28 * math.sin(a), r * .20), mat('pst', '#ff8a5a', .5), g, seg=8) for a in [2 * pi * i / 7 for i in range(7)]]; return g
def stem(x, y, h, r=.14, col='#ff8ab8', leaf=True):
    g = empty((x, y, 0)); S = mat('stm', '#4a9a3a', .7); tube([(0, 0, 0), (.02, 0, h * .5), (0, 0, h)], .012 + r * .05, S, g); f = bloom(r, col, parent=g, loc=(0, -.02, h), face=(pi / 2 - .45, 0, 0), petals=8); leaf and [ball((.10, .035, .012), (q * .09, 0, h * z), S, g, (0, -q * .5, 0), 16) for q, z in ((1, .35), (-1, .5))]; return g, f
def pear(n=2600, blossom=900, seed=1):
    """Pear tree in flower, about 3.6 tall."""
    g = empty(name='pear'); B = mat('pbark', '#7a5a42', .95, bump=1, bump_scale=14, vary=.4); tube([(0, 0, -.1), (.04, 0, .6), (0, 0, 1.3)], .15, B, g, [1.35, 1, .9]); cl = [((0, 0, 2.75), .68), ((.78, .05, 2.3), .56), ((-.78, .05, 2.3), .56), ((.4, -.5, 2.2), .48), ((-.4, -.5, 2.25), .48), ((0, .6, 2.4), .6), ((.45, .2, 3.15), .46), ((-.45, .2, 3.1), .46)]; [tube([(0, 0, 1.1), (c[0] * .5, c[1] * .5, 1.75), (c[0] * .95, c[1] * .95, c[2])], .075, B, g, [1.1, .8, .4]) for c, _ in cl]; IN = mat('plin', '#6fae4a', .9, vary=.3); [ball(r * .86, c, IN, g, seg=20) for c, r in cl]; leaves(cl, n, .060, leafmat('plf', '#5fa03a', '#a8d868'), g, seed); leaves([(c, r * 1.06) for c, r in cl], blossom * 4, .055, leafmat('pbl', '#ffffff', '#ffe4ee'), g, seed + 7); return g
def grass_(col='#62b03c'): box((240, 260, .1), (0, 100, -.05), mat('bg', col, .95, bump=.9, bump_scale=3, vary=.3))
def hills_(): [ball((a, b, c), (x, y, -c * .35), mat('bh%d' % i, k, .95, vary=.2, bump_scale=.3), seg=40) for i, (x, y, a, b, c, k) in enumerate(((-40, 120, 52, 30, 20, '#7fb878'), (36, 130, 60, 30, 24, '#8cc088'), (0, 150, 80, 30, 26, '#a0cca4')))]
def daylight(k='day'):
    c = dict(day=DAY, gold=('#3f6fc8', '#ffb07a', '#ffdca0'))[k]; sky(*c, .95); sun(dict(day=(.80, 0, .6), gold=(1.22, 0, .9))[k], dict(day=4.7, gold=4.6)[k], dict(day='#fff0d0', gold='#ffb060')[k], .012)
def fill(at, e, dy=-4, size=2.0): x, y, z = at; area((x - 1.9, y + dy, z + 1.7), at, size, e, '#fff0dc')
# ---------- people and things ----------
def rosa(face='happy'):
    """Teal overalls, striped shirt, red bandana."""
    p = person(skin='#c98a5e', hair='#2a1610', shirt='#fff4dc', pants='#17908a', shoes='#e8622a', style='long', face=face, scale=.80, head=1.45); lids(p); stand(p); b = p['body']; T = mat('ovr', '#17908a', .85, sheen=.4, bump=.3, bump_scale=70); o = blob([((0, .045, .20), (.125, .085, .13)), ((0, .02, .06), (.172, .118, .09))], .012, 4, 'bib'); o.data.materials.append(T); o.parent = b; [tube([(q * .085, .118, .30), (q * .10, .06, .50), (q * .09, -.10, .44), (q * .06, -.13, .18)], .018, T, b) for q in (1, -1)]; [ball(.016, (q * .083, .132, .29), mat('ovb', '#ffc93a', .25, .8), b, seg=12) for q in (1, -1)]; R_ = mat('bnd', '#e8323c', .7, sheen=.4); o = cyl(.181, .055, (0, -.012, .275), R_, .172, p['head']); o.rotation_euler.x = .18; o.scale.y = 1.02; [ball((.05, .03, .028), (q * .045, -.03, .36), R_, p['head'], (0, q * -.5, 0), 16) for q in (1, -1)]; return p
def brush(l=.50):
    """Paintbrush along local +Z, tip at z = l."""
    g = empty(name='brush'); cyl(.014, l * .66, (0, 0, l * .33), mat('bhn', '#e8622a', .35, coat=.6), .018, g); cyl(.022, l * .12, (0, 0, l * .70), mat('bfr', '#d9dfe6', .25, .9), parent=g); o = lathe([(.022, 0), (.032, l * .07), (.026, l * .16), (.004, l * .25)], mat('bbr', '#8a5a34', .9, bump=1, bump_scale=120), (0, 0, l * .755), g, 24); ball((.018, .018, .026), (0, 0, l * .955), mat('pol', '#ffd21f', .9, emit=.25), g, seg=14); return g
def hnd(p, i, d=.27): bpy.context.view_layer.update(); return p['elbows'][i].matrix_world @ Vector((0, .01, -d))
def point(o, a, b, l=None):
    d = Vector(b) - Vector(a); o.location = a; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y')
    if l: o.scale = (1, 1, d.length / l)
def place(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw
FOLK = (dict(skin='#e0a882', hair='#3a2418', shirt='#e8b730', style='short'), dict(skin='#8a5636', hair='#1a1210', shirt='#e0566a', style='curly'), dict(skin='#f0c6a4', hair='#c8752c', shirt='#3f8fd0', style='bun'), dict(skin='#c98a62', hair='#1a1210', shirt='#6fae4a', style='messy'))
def folk(i, face='happy', **kw): p = person(**{**FOLK[i % 4], **dict(face=face, scale=.98, head=1.3, pants='#4a5a7a'), **kw}); lids(p); stand(p); return p
def strawhat(p): h = p['head']; m = mat('strw', '#f0d48a', .8, bump=.7, bump_scale=60); ball((.185, .19, .15), (0, -.01, .255), m, h); o = cyl(.33, .014, (0, .0, .245), m, parent=h); cyl(.189, .035, (0, -.005, .275), mat('strb', '#c8443a', .7), parent=h); return o
def chocbar(par=None, s=1.0):
    """Bar standing upright facing -Y, .42 wide and .72 tall at s = 1, half out of its wrapper."""
    g = empty(parent=par); g.scale = (s,) * 3; C_ = mat('chc', '#5a2e16', .28, coat=.5, sss=.05); [box((.125, .07, .125), ((i - 1) * .132, 0, .30 - k * .132), C_, parent=g, bevel=.022) for i in range(3) for k in range(4)]; box((.40, .045, .54), (0, .012, .10), C_, parent=g); box((.42, .085, .34), (0, 0, -.19), mat('wrp', '#c8202c', .35, coat=.5), parent=g, bevel=.02); box((.425, .088, .05), (0, 0, .0), mat('foil', '#ffd76a', .18, 1), parent=g, bevel=.01); text('CHOCO', .11, (0, -.046, -.18), mat('chw', '#fff2c8', .5, emit=.2), (pi / 2, 0, 0), g, .003); return g
def case(z=1.0):
    """Stone pedestal with the last bar in a glass case."""
    S = mat('ped', '#e8e2d6', .5, bump=.15, bump_scale=8, vary=.1); box((.72, .72, .12), (0, 0, .06), S, bevel=.02); box((.54, .54, z - .2), (0, 0, z / 2), S, bevel=.02); box((.72, .72, .10), (0, 0, z - .05), S, bevel=.02); ball((.26, .22, .07), (0, 0, z + .03), mat('csh', '#7a1f4a', .8, sheen=.8)); b = chocbar(None, .72); b.location = (0, 0, z + .36); b.rotation_euler.x = -.08; from octopus import pane; G = pane(.94); o = box((.60, .60, .78), (0, 0, z + .40), G); nosh(o); F = mat('cfr', '#ffc93a', .25, .8); [box((.022, .022, .80), (x, y, z + .40), F) for x in (-.30, .30) for y in (-.30, .30)]; [box(q, (x, y, z + .80), F) for q, x, y in (((.62, .022, .022), 0, .30), ((.62, .022, .022), 0, -.30), ((.022, .62, .022), .30, 0), ((.022, .62, .022), -.30, 0))]; return b
# ---------- shots ----------
def vaultroom():
    sky(*NIGHT, .5); ST = mat('vst', '#8a97a8', .32, .7, bump=.1, bump_scale=10); box((9, 9, .1), (0, 0, -.05), checker('vf', '#d8dce2', '#9aa4b0', 1.4, .2, .4)); box((7, .1, 5), (0, 3.2, 2.5), mat('vbw', '#5a6a80', .5, .4)); BX = mat('vbx', '#c8a45a', .3, .7); [box((.50, .06, .36), (-2.6 + i * .58, 3.12, .4 + k * .44), BX, bevel=.02) for i in range(10) for k in range(9)]; [ball(.03, (-2.6 + i * .58, 3.07, .4 + k * .44), mat('vkb', '#f4e2b0', .2, .9), seg=10) for i in range(10) for k in range(9)]; area((0, -.6, 4.2), (0, 0, 1), 1.0, 170, '#ffe8b8'); area((-2.2, -3.4, 2.4), (0, 0, 1.2), 1.6, 120, '#cfe0ff'); return ST
def s_vault():
    """A round vault door swings open on one chocolate bar."""
    ST = vaultroom(); case(); D = mat('vdk', '#3a4656', .4, .6); wl = mat('vwl', '#aab6c4', .35, .6); th = bpy.data; R0 = 1.55
    me = bpy.data.meshes.new('wallhole'); n = 64; V, F = [], []
    for i in range(n): a = 2 * pi * i / n; c, s = math.cos(a), math.sin(a); k = 4.5 / max(abs(c), abs(s)); V += [(R0 * c, 0, R0 * s), (k * c, 0, k * s)]; j = (i + 1) % n; F.append((2 * i, 2 * i + 1, 2 * j + 1, 2 * j))
    me.from_pydata(V, [], F); me.materials.append(wl); o = bpy.data.objects.new('wallhole', me); bpy.context.collection.objects.link(o); o.location = (0, -1.5, 1.45); _torus(R0, .12, (0, -1.5, 1.45), ST, None, (pi / 2, 0, 0)); [ball(.05, (1.85 * math.cos(a), -1.52, 1.45 + 1.85 * math.sin(a)), D, seg=12) for a in [2 * pi * i / 16 for i in range(16)]]
    pv = empty((R0 + .08, -1.62, 1.45)); d = empty((-R0 - .08, 0, 0), pv); cyl(1.50, .30, (0, 0, 0), ST, parent=d, rot=(pi / 2, 0, 0)); cyl(1.30, .34, (0, 0, 0), D, parent=d, rot=(pi / 2, 0, 0)); cyl(1.05, .38, (0, 0, 0), ST, parent=d, rot=(pi / 2, 0, 0)); wh = empty((0, -.28, 0), d); _torus(.46, .04, (0, 0, 0), mat('vwh', '#ffc93a', .25, .8), wh, (pi / 2, 0, 0)); [cyl(.03, .92, (0, 0, 0), mat('vwh', '#ffc93a', .25, .8), parent=wh, rot=(0, a, 0)) for a in (0, pi / 3, 2 * pi / 3)]; LZ = mat('lzr', '#ff2a3a', .4, emit=9); [nosh(cyl(.006, 3.4, (0, -.55 - .12 * i, .55 + .34 * i), LZ, rot=(0, pi / 2 + q, 0))) for i, q in enumerate((.18, -.14, .1))]; cam = Cam(33)
    def f(t, D_): wh.rotation_euler.y = -4 * ease(t / .45); k = ease((t - .30) / 1.1); pv.rotation_euler.z = 1.95 * k; cam.put(lerp((-.1, -7.4, 1.5), (-.1, -5.6, 1.45), ease(t / D_)), (0, 0, 1.38), (0, 0, 1.4), .008 + .02 * (t < .3), t * 2)
    return f
def s_bar():
    """One bar. Guarded."""
    vaultroom(); case(); LZ = mat('lzr', '#ff2a3a', .4, emit=9); [nosh(cyl(.005, 3.4, (0, -.5 - .1 * i, .9 + .27 * i), LZ, rot=(0, pi / 2 + q, 0))) for i, q in enumerate((.22, -.18, .12))]; area((.9, -2, 1.9), (0, 0, 1.4), .8, 45, '#fff0d8'); cam = Cam(38)
    def f(t, D): cam.put(lerp((.45, -3.3, 1.55), (-.35, -2.9, 1.5), t / D), (0, 0, 1.34), None, .004, t)
    return f
def meadow(k='day', n=46, seed=3):
    daylight(k); from ball import field; sc = bpy.context.scene; grass_(); hills_(); R = random.Random(seed); forest([(s * R.uniform(7, 24), R.uniform(16, 50), 0) for s in (1, -1) for _ in range(13)], 5.5); G = mat('bld', '#5aa838', .9, vary=.3); vs, fs = [], []
    for _ in range(5200): x, y = R.uniform(-5, 5), R.uniform(-4, 9); h = R.uniform(.05, .15); a = R.uniform(0, pi); i = len(vs); w = .010; vs += [(x - w * math.cos(a), y - w * math.sin(a), 0), (x + w * math.cos(a), y + w * math.sin(a), 0), (x + R.uniform(-.04, .04), y + R.uniform(-.04, .04), h)]; fs.append((i, i + 1, i + 2))
    me = bpy.data.meshes.new('blades'); me.from_pydata(vs, [], fs); me.materials.append(G); o = bpy.data.objects.new('blades', me); bpy.context.collection.objects.link(o)
    for i in range(n):
        x, y = R.uniform(-4.5, 4.5), R.uniform(.9, 9)
        stem(x, y, R.uniform(.22, .5), R.uniform(.06, .10), R.choice(('#ff8ab8', '#ffffff', '#ffd23a', '#9a7af0', '#ff6a5a')))
def s_missing():
    """A flower with a dotted outline where the bee should be."""
    meadow(); g, fl = stem(0, 0, 1.0, .42, '#ff8ab8'); W = mat('dot', '#ffffff', .4, emit=3); O = []; P = lambda a: (.30 * math.cos(a) * (1.25 if math.cos(a) > 0 else 1), .20 * math.sin(a))
    dg = empty((.02, -.62, 1.42)); [O.append(nosh(ball(.013, (x, 0, z), W, dg, seg=10))) for x, z in [P(2 * pi * i / 22) for i in range(22)]]; [O.append(nosh(ball(.013, (.02 + .15 * math.cos(a) + s, 0, .28 + .13 * math.sin(a)), W, dg, seg=10))) for s in (-.10, .14) for a in [2 * pi * i / 12 for i in range(12)]]; [O.append(nosh(ball(.011, (-.30 - .05 * i, 0, .14 + .05 * i), W, dg, seg=10))) for i in range(3)]; text('?', .26, (0, -.01, -.01), mat('dotq', '#ffd21f', .4, emit=1.5), (pi / 2, 0, 0), dg, .02); fill((0, 0, 1), 110, -3); cam = Cam(38)
    def f(t, D): fl.rotation_euler = (pi / 2 - .45 + .05 * math.sin(t * 3), 0, .06 * math.sin(t * 2)); [setattr(o, 'scale', ((1.35 if (i + int(t * 10)) % 4 == 0 else .85),) * 3) for i, o in enumerate(O)]; dg.scale = (max(.001, ease((t - .1) / .2)),) * 3; dg.location.z = 1.42 + .03 * math.sin(t * 4); cam.put(lerp((.4, -4.2, 1.35), (.15, -3.3, 1.35), ease(t / D)), (0, 0, 1.12), (0, -.3, 1.2), .006, t)
    return f
def s_vanish():
    """Busy meadow. Pop, pop, pop: nobody."""
    meadow(); X = ((-.75, .2, .95, .34, '#ff8ab8'), (.15, -.1, 1.25, .36, '#ffd23a'), (.85, .3, .85, .32, '#9a7af0'), (-.2, .9, 1.65, .30, '#ffffff'), (.75, 1.1, 1.5, .28, '#ff6a5a')); ST = [stem(x, y, h, r, c) for x, y, h, r, c in X]; B = [bee(.25) for _ in range(4)]; U = [butterfly(.24, c) for c in ('#ff7ab8', '#5fb0ff')]; L = beetle(.16); A = B + U + [L]; HOME = [(-.72, -.25, 1.35), (.20, -.55, 1.66), (.88, -.15, 1.22), (-.15, .5, 2.0), (-.85, .1, 1.95), (.8, .5, 2.05), (-.05, -.42, .93)]; T0 = [1.15, 1.55, 1.9, 2.2, 2.5, 2.75, 3.0]; m = soft('#ffffff', .8, .6); PF = [[nosh(ball(.08, (0, 0, -9), m, seg=14)) for _ in range(6)] for _ in A]; fill((0, 0, 1.2), 200, -3.4); cam = Cam(36)
    def f(t, D):
        for i, (b, h, t0) in enumerate(zip(A, HOME, T0)):
            x, y, z = h; lp = (x + .22 * math.sin(t * 2.2 + i * 1.7), y + .12 * math.cos(t * 1.9 + i), z + .05 * math.sin(t * 3 + i))
            if b in B: fly(b, t + i * .3, lp, .6 * math.cos(t * 2.2 + i * 1.7), (.7,), (0, 0))
            elif b in U: flap(b, t + i, lp, .4 * math.sin(t + i))
            else: b['root'].location = h; b['root'].rotation_euler = (-.5, 0, .2 * math.sin(t * 4))
            s0 = (.25 if b in B else .24 if b in U else .16); k = ease((t - t0) / .10); b['root'].scale = (max(.0005, s0 * (1 + .3 * math.sin(pi * k)) * (1 - k)),) * 3; u = (t - t0) / .45
            for j, o in enumerate(PF[i]): a = j * pi / 3; o.location = Vector(lp) + Vector((math.cos(a), -.2, math.sin(a))) * (.08 + .28 * max(0, u)) if 0 < u < 1 else (0, 0, -9); o.scale = (max(.01, 1 - u),) * 3
        e = ease((t - 3.1) / .7); [setattr(f_, 'rotation_euler', (pi / 2 - .45 + .75 * e + .05 * math.sin(t * 3 + i), 0, .05 * math.sin(t * 2 + i))) for i, (g, f_) in enumerate(ST)]; cam.put(lerp((.5, -5.0, 1.6), (.15, -4.3, 1.5), ease(t / D)), (0, 0, 1.38), None, .007, t)
    return f
def s_picnic():
    """No more stings!"""
    meadow(n=30); BL = checker('pcn', '#ffffff', '#e8323c', 5, .9, 0); box((2.5, 1.7, .03), (0, .2, .03), BL); L = [folk(0), folk(2), folk(1)]; X = ((-.72, .55), (.72, .55), (0, 1.0)); [place(p, x, y, pi + .25 * x) for p, (x, y) in zip(L, X)]; B = mat('bsk', '#b87a3a', .8, bump=1, bump_scale=30); o = blob([((0, 0, .15), (.26, .18, .15))], .02, 2, 'bsk'); o.data.materials.append(B); o.location = (-.55, -.25, .04); tube([(-.24, 0, .2), (-.16, 0, .42), (.16, 0, .42), (.24, 0, .2)], .018, B, o); [ball(.07, (-.55 + x, -.25, .33), mat('apl', '#e02a2a', .25, coat=.7), seg=18) for x in (-.09, .07)]; lathe([(0, 0), (.06, 0), (.07, .2), (.06, .2), (.05, .02)], mat('jug', '#ffb84a', .2, coat=.7), (.45, -.25, .05)); fill((0, .2, 1.1), 230, -3.6); cam = Cam(34)
    def f(t, D):
        for i, p in enumerate(L): j = abs(math.sin(t * 7 + i * .9)); p['root'].location.z = .05 + .13 * j; [arm(p, k, 2.6 + .25 * math.sin(t * 14 + i + k), -.25, .2) for k in (0, 1)]; p['head'].rotation_euler = (.10, .08 * math.sin(t * 7 + i), 0); [setattr(p['legs'][k], 'rotation_euler', (.25 * (1 - j) + .1, 0, 0)) or setattr(p['knees'][k], 'rotation_euler', (-.5 * (1 - j), 0, 0)) for k in (0, 1)]; blink_p(p, t, (.6 + .4 * i,))
        cam.put(lerp((.4, -5.6, 1.5), (.15, -5.0, 1.4), ease(t / D)), (0, .3, 1.18), None, .008, t)
    return f
def market():
    sky('#cfe0f0', '#eef4f8', '#fff4e0', .7); box((9, .1, 5), (0, 2.0, 2.5), mat('mkw', '#f2dcb0', .9)); box((9, 8, .1), (0, -1, -.05), checker('mkf', '#ffffff', '#b8d8c8', 1.6, .2, .4)); area((-2.2, -3.4, 3.4), (0, .6, 1.2), 1.8, 210, '#fff0d8'); area((2.4, -2.2, 2.8), (0, .6, 1.2), 1.3, 70, '#dfeaff'); W = mat('mwd', '#a8703c', .6, bump=.4, bump_scale=7, vary=.2); S = [mat('aw%d' % i, c, .8) for i, c in enumerate(('#e8323c', '#fff8ec'))]; [box((.32, .9, .04), (-1.44 + i * .32, .75, 2.55), S[i % 2], (.45, 0, 0)) for i in range(10)]; [cyl(.03, 2.4, (x, .42, 1.2), W) for x in (-1.5, 1.5)]; return W
def crate(W, x, y, z, w=1.2, d=.6, h=.24, par=None): g = empty((x, y, z), par); g.rotation_euler.x = .35; box((w, d, .03), (0, 0, 0), W, parent=g); [box((w, .03, h), (0, s * d / 2, h / 2 - .01), W, parent=g, bevel=.006) for s in (1, -1)]; [box((.03, d, h), (s * w / 2, 0, h / 2 - .01), W, parent=g, bevel=.006) for s in (1, -1)]; return g
def melon(r=.17, par=None, loc=(0, 0, 0)):
    o = blob([((0, 0, 0), (r * 1.15, r, r))], r * .07, 3, 'mln'); paint(o, lambda c: _mix(rgb('#2f7f34')[:3], rgb('#9ad45a')[:3], _ss(-.2, .5, math.sin(math.atan2(c.z, c.y) * 9 + 3 * math.sin(c.x * 20)))), 'mlnm', .3); o.parent = par; o.location = loc; return o
def s_shelf():
    """Melons go, then kiwis. Only signs are left."""
    W = market(); C1, C2 = crate(W, 0, .75, .62, 2.6), crate(W, 0, 1.15, 1.18, 2.6); M = [melon(.19, C1, (-.95 + i * .47, .02 * (-1) ** i, .17)) for i in range(5)]; KM = mat('kiw', '#8a6234', .95, bump=1, bump_scale=120, sheen=.6); K = [ball((.085, .070, .070), (-1.1 + (i % 12) * .2, -.14 + (i // 12) * .2, .09), KM, C2, seg=18) for i in range(24)]; [box((2.7, .5, z), (0, 1.0, z / 2), W) for z in (.5,)]; S1, S2 = board([('SOLD OUT', 1.0)], (.92, .30), (-.05, .42, .92), '#e8323c', 0, .165), board([('SOLD OUT', 1.0)], (.92, .30), (-.05, .86, 1.52), '#e8323c', 0, .165); p = folk(2, 'sad'); place(p, .78, -.35, pi + .5); cam = Cam(33)
    def f(t, D):
        for i, m in enumerate(M): k = ease((t - .75 - i * .17) / .12); m.scale = (max(.001, (1 + .25 * math.sin(pi * k)) * (1 - k)),) * 3
        for i, m in enumerate(K): k = ease((t - 2.05 - (i % 12) * .05) / .10); m.scale = tuple(max(.0001, q * (1 - k)) for q in (.085, .070, .070)) if i < 0 else (max(.001, 1 - k),) * 3
        for s, t0 in ((S1, 1.65), (S2, 2.75)): k = ease((t - t0) / .15); s.scale = (max(.001, k),) * 3; s.rotation_euler.y = .12 * math.sin((t - t0) * 12) * math.exp(-max(0, t - t0) * 4)
        w = ease((t - 1.0) / .3); arm(p, 0, lerp(.3, 2.3, w), lerp(.1, -.35, w), lerp(.3, 1.4, w)); arm(p, 1, lerp(.3, 2.3, w), lerp(.1, -.35, w), lerp(.3, 1.4, w)); p['head'].rotation_euler = (.0, 0, .25 * math.sin(t * 3)); blink_p(p, t, (.6, 2.0)); cam.put(lerp((.3, -4.7, 1.55), (.1, -4.1, 1.5), ease(t / D)), (.05, .3, 1.2), None, .006, t)
    return f
def s_choc():
    """The chocolate shelf empties to one."""
    W = market(); [box((2.7, .42, .05), (0, .95, z), W, bevel=.01) for z in (.55, 1.15, 1.75)]; B = []
    for r, z in enumerate((.58, 1.18)):
        for i in range(6): b = chocbar(None, .62); b.location = (-1.1 + i * .44, .88, z + .25); b.rotation_euler.x = -.08; B.append(b)
    keep = B[8]; cam = Cam(34)
    def f(t, D):
        for i, b in enumerate(B):
            if b is keep: k = ease((t - 1.1) / .2); b.location.z = 1.43 + .06 * math.sin(pi * k); continue
            k = ease((t - .12 - ((i * 7) % 12) * .075) / .1); b.scale = (max(.001, .62 * (1 - k)),) * 3
        cam.put(lerp((.2, -4.3, 1.5), (-.15, -2.9, 1.45), ease((t - .3) / (D - .3))), lerp((0, .8, 1.2), (-.2, .8, 1.38), ease((t - .5) / .8)), None, .006, t)
    return f
def s_cocoa():
    """A cocoa tree, and the midge it is waiting for."""
    daylight(); grass_('#4a8f3a'); R = random.Random(4); P = protos(); F_ = P if isinstance(P, (list, tuple)) else list(P.values()); forest([(s * R.uniform(3.5, 12), R.uniform(5, 22), 0) for s in (1, -1) for _ in range(12)], 6); B = mat('cbk', '#8a6a4c', .95, bump=1, bump_scale=12, vary=.4); tube([(0, .1, -.1), (.05, .1, 1.2), (-.04, .1, 2.6), (.1, .1, 3.6)], .20, B, None, [1.3, 1, .95, .8]); leaves([((.9, .2, 3.0), .8), ((-.9, .2, 3.1), .8), ((0, 0, 3.7), .9)], 420, .24, leafmat('ccl', '#3f8a34', '#8cc84a'), None, 2)
    for i, (x, z, c) in enumerate(((-.25, 1.95, '#e8962a'), (.28, 1.45, '#d8482a'), (-.28, .95, '#f0c030'), (.27, 2.35, '#e8b02a'))): g = empty((x, -.08, z)); o = lathe([(0, .0), (.05, .01), (.115, .12), (.125, .22), (.09, .36), (.02, .46), (0, .47)], mat('pod' + c, c, .4, coat=.4, bump=.5, bump_scale=14), (0, 0, -.47), g, 10); cyl(.018, .07, (0, 0, .02), B, parent=g); g.rotation_euler.y = -.25 * (1 if x > 0 else -1)
    fl = bloom(.15, '#fff6ea', '#ffb0c0', None, (.02, -.14, 1.66), (pi / 2 - .15, 0, 0)); m = bee(.15, rgb('#a89a8a')[:3], rgb('#5a4a40')[:3], False); W = mat('dot', '#ffffff', .4, emit=3); fill((0, 0, 1.5), 130, -3); DT = [nosh(ball(.010, (0, 0, -9), W, seg=8)) for _ in range(20)]; cam = Cam(36)
    def f(t, D):
        k = ease((t - 1.35) / .25); loc = lerp((.55, -.55, 1.98), (.14, -.48, 1.78), ease(t / .9)); fly(m, t, loc, -.5, (.6, 1.2), (0, 0), .025); m['root'].scale = (max(.0005, .15 * (1 - k)),) * 3
        for i, o in enumerate(DT): a = 2 * pi * i / 20; o.location = Vector(loc) + Vector((.17 * math.cos(a), 0, .12 * math.sin(a))) if t > 1.55 and (i + int(t * 9)) % 5 else (0, 0, -9)
        fl.rotation_euler = (pi / 2 - .15 + .5 * ease((t - 1.8) / .5), 0, 0); cam.put(lerp((.5, -4.2, 1.75), (.2, -2.9, 1.72), ease(t / D)), lerp((0, 0, 1.95), (.05, 0, 1.72), ease(t / D)), (0, -.3, 1.7), .005, t)
    return f
def s_four():
    """Four crates. Three need visitors."""
    daylight(); grass_(); hills_(); R = random.Random(6); forest([(s * R.uniform(5, 18), R.uniform(12, 40), 0) for s in (1, -1) for _ in range(12)], 5.5); W = mat('mwd', '#a8703c', .6, bump=.4, bump_scale=7, vary=.2); box((3.0, .9, .07), (0, 0, .62), W, bevel=.02); [box((.09, .09, .6), (x, y, .3), W) for x in (-1.4, 1.4) for y in (-.35, .35)]; G = []
    for i in range(4): g = empty((-1.05 + i * .70, 0, .66)); box((.58, .5, .03), (0, 0, .02), W, parent=g); [box((.58, .03, .17), (0, s * .25, .10), W, parent=g, bevel=.006) for s in (1, -1)]; [box((.03, .5, .17), (s * .29, 0, .10), W, parent=g, bevel=.006) for s in (1, -1)]; G.append(g)
    A = mat('apl', '#e02a2a', .25, coat=.7); [(ball((.095, .095, .088), (x, y, z), A, G[0], seg=22), cyl(.006, .05, (x, y, z + .10), W, parent=G[0])) for x, y, z in ((-.15, -.1, .15), (.06, -.12, .15), (.19, .04, .15), (-.05, .08, .16), (.03, -.02, .30), (-.16, .1, .16))]; PK = mat('pmk', '#ff8a1f', .4, coat=.3); [ball((.10, .13, .15), (.10 * math.cos(a), .10 * math.sin(a), .24), PK, G[1], (0, 0, a), 18) for a in [2 * pi * i / 8 for i in range(8)]]; cyl(.022, .10, (0, 0, .40), mat('stm', '#4a9a3a', .7), .015, G[1]); AL = mat('alm', '#8a3fb0', .3, coat=.6); [ball((.062, .062, .062), (R.uniform(-.2, .2), R.uniform(-.17, .17), .14 + R.random() * .16), AL, G[2], seg=16) for _ in range(34)]; WH = mat('wht_', '#f0c860', .7); [(tube([(x, y, .05), (x * 1.3, y, .42)], .008, WH, G[3]), [ball((.020, .020, .034), (x * 1.3 + q * .022, y, .42 + k * .045), WH, G[3], (0, q * .4, 0), 10) for k in range(5) for q in (1, -1)]) for x, y in [(R.uniform(-.17, .17), R.uniform(-.14, .14)) for _ in range(13)]]
    HT = []; RG = mat('hrt', '#35c46a', .4, emit=.6)
    for i in range(3): b = bee(.20) if i == 0 else None; HT.append(b) if b else None
    HT += [butterfly(.24, '#ff7ab8'), beetle(.13)]; CK = []
    for i in range(3): c = empty((-1.05 + i * .70, -.30, .42)); cyl(.13, .03, (0, 0, 0), RG, parent=c, rot=(pi / 2, 0, 0)); tube([(-.06, -.03, .0), (-.015, -.03, -.05), (.07, -.03, .06)], .016, mat('wht', '#ffffff', .4, emit=.8), c); CK.append(c)
    fill((0, 0, 1), 220, -3.6); cam = Cam(33)
    def f(t, D):
        for i, g in enumerate(G): k = ease((t - .75 - i * .30) / .18) if i < 3 else 0; b = t - .75 - i * .30; g.location.z = .66 + (.16 * k + .05 * math.exp(-max(0, b) * 5) * math.sin(max(0, b) * 20) if i < 3 else -.0); g.scale = (1 + .06 * k,) * 3 if i < 3 else (1 - .12 * ease((t - 1.9) / .3),) * 3
        for i, (b, c) in enumerate(zip(HT, CK)):
            k = ease((t - .75 - i * .30) / .18); c.scale = (max(.001, k),) * 3; l = (-1.05 + i * .70 + .05 * math.sin(t * 2 + i), -.15, lerp(2.4, 1.50, ease((t - .5 - i * .30) / .4))); b['root'].hide_render = False
            if i == 0: fly(b, t, l, .2, (1.2, 2.8))
            elif i == 1: flap(b, t, l, .15)
            else: b['root'].location = (l[0], l[1] - .05, 1.19 + (l[2] - 1.5)); b['root'].rotation_euler = (-.3, 0, -.2 + .1 * math.sin(t * 5))
        cam.put(lerp((.3, -6.0, 1.7), (.1, -5.2, 1.6), ease(t / D)), (0, 0, 1.0), None, .006, t)
    return f
def s_help():
    """The helpers, close: bee, butterfly, beetle, hummingbird."""
    meadow(n=36); S = [stem(x, y, h, r, c)[1] for x, y, h, r, c in ((-.62, 0, .80, .30, '#ff8ab8'), (.62, .05, 1.0, .30, '#ffd23a'), (-.05, -.25, .55, .28, '#ffffff'), (.1, .5, 1.45, .28, '#ff6a5a'))]; B, U, L, H = bee(.26), butterfly(.30, '#5fb0ff'), beetle(.20), humming(.52); fill((0, 0, 1.2), 190, -3.2); cam = Cam(37)
    def f(t, D):
        e = [ease((t - .05 - i * .28) / .35) for i in range(4)]; fly(B, t, lerp((-2.4, -.4, 1.7), (-.52, -.45, 1.22), e[0]), .35, (.9, 2.0), (.2, 0)); flap(U, t, lerp((2.4, -.2, 2.2), (.62, -.35, 1.42), e[1]), -.3); L['root'].location = (-.05, -.55, .55 + .5 * abs(math.sin(pi * e[2])) * (e[2] < 1)); L['root'].scale = (max(.001, .20 * e[2]),) * 3; L['root'].rotation_euler = (-.35, .08 * math.sin(t * 9), .1); H['root'].location = Vector(lerp((.4, .2, 3.4), (.02, .0, 1.98), e[3])) + Vector((0, 0, .03 * math.sin(t * 6))); H['root'].rotation_euler.z = -.55 + .2 * math.sin(t * 2); [setattr(w.rotation_euler, 'y', -q * (.2 + .9 * math.sin(t * 90))) for w, q in H['wings']]; cam.put(lerp((.4, -5.0, 1.5), (.1, -4.4, 1.45), ease(t / D)), (0, 0, 1.28), None, .006, t)
    return f
def orchard(k='day', rows=(5, 9), gap=(3.6, 4.2), skip=()):
    daylight(k); grass_(); hills_(); g = pear(); C = Copies(g); R = random.Random(2)
    for i in range(-rows[0], rows[0] + 1):
        for j in range(rows[1]):
            if (i, j) not in skip: C.add((i * gap[0], 2.6 + j * gap[1], 0), R.uniform(0, 6), R.uniform(.92, 1.1))
    return C
def s_brush():
    """Rosa draws her paintbrush like a sword."""
    C = orchard(skip=((0, 0),)); p = rosa(); place(p, 0, 0, pi); b = brush(.62); st = star(None, (0, 0, -9), .10, mat('glow', '#ffffff', .3, emit=9)); st.rotation_euler.z = -pi / 2; fill((0, 0, 1.1), 130, -3); cam = Cam(37)
    def f(t, D):
        k = ease((t - 1.0) / .22); arm(p, 0, lerp(.35, 2.75, k), lerp(.1, .12, k), lerp(.9, .1, k)); q = ease((t - 1.5) / .2); arm(p, 1, lerp(.1, .55, q), lerp(.1, .55, q), lerp(.2, 1.9, q)); h = hnd(p, 0, .26); d = Vector(lerp((.25, -.5, .55), (-.10, -.12, 1), k)); point(b, h - d.normalized() * .12, h + d); p['head'].rotation_euler = (lerp(-.25, .06, k), 0, lerp(.35, 0, k)); p['body'].rotation_euler.x = .06 * k; blink_p(p, t, (.5, 1.9)); tip = h + d.normalized() * .50; u = max(0, math.sin(pi * min(1, max(0, (t - 1.25) / .5)))); st.location = tip + Vector((0, -.05, 0)); st.scale = (1, max(.001, u), max(.001, u)); st.rotation_euler.x = t * 2
        cam.put(lerp((.5, -3.6, 1.2), (.1, -3.9, .85), ease((t - .8) / 1.0)), lerp((0, 0, 1.02), (0, 0, 1.18), ease((t - .8) / 1.0)), None, .006 + .02 * math.exp(-max(0, t - 1.2) * 8) * (t > 1.2), t)
    return f
def ladder(a, b, w=.42, n=9): W = mat('ldr', '#d8a05a', .6, bump=.3, bump_scale=9); a, b = Vector(a), Vector(b); s = Vector((w / 2, 0, 0)); [tube([a + q * s, b + q * s], .028, W) for q in (1, -1)]; [tube([a.lerp(b, (i + .7) / n) - s, a.lerp(b, (i + .7) / n) + s], .020, W) for i in range(n)]
def s_climb():
    """Up the pear tree."""
    orchard(skip=((0, 0),)); T = pear(3600, 1200); T.location = (0, .9, 0); ladder((0, -.55, 0), (0, .25, 2.5)); p = rosa(); b = brush(.5); b.parent = p['body']; b.location = (.10, -.17, .12); b.rotation_euler = (0, -.5, 0); fill((0, 0, 1.5), 190, -3.4); cam = Cam(36)
    def f(t, D):
        u = t / D; w = t * 15; place(p, 0, lerp(-.72, -.25, u), 0, lerp(.25, 1.55, u)); p['root'].rotation_euler.x = -.28
        for i, q in ((0, 0), (1, pi)): arm(p, i, 2.35 + .35 * math.sin(w + q), .0, .35); p['legs'][i].rotation_euler.x = .75 + .5 * math.sin(w + q + pi); p['knees'][i].rotation_euler.x = -1.0 - .5 * math.sin(w + q + pi)
        p['head'].rotation_euler = (.25, 0, .1 * math.sin(w)); cam.put(lerp((1.5, -4.6, 1.2), (1.1, -4.4, 1.9), u), lerp((0, 0, 1.3), (0, 0, 2.1), ease(u)), None, .010, t * 2)
    return f
def branchset(k='day'):
    """High in the tree: one branch across the frame with four big flowers. Returns their rigs."""
    orchard(k, skip=((0, 0), (0, 1))); B = mat('pbark', '#7a5a42', .95, bump=1, bump_scale=14, vary=.4); tube([(1.7, .1, 2.0), (.8, -.1, 2.12), (-.2, -.2, 2.26), (-1.1, -.2, 2.55)], .055, B, None, [1.3, 1, .8, .5]); LM = leafmat('plf', '#5fa03a', '#a8d868'); leaves([((1.3, .2, 2.15), .28), ((.5, .1, 2.1), .18), ((-.5, .05, 2.28), .2), ((-1.1, 0, 2.5), .28)], 120, .085, LM, None, 3); F = [bloom(.15, '#ffffff', '#ffe28a', None, l, (pi / 2 - .25, 0, a)) for l, a in (((-.78, -.34, 2.52), -.2), ((-.28, -.36, 2.34), .1), ((.22, -.36, 2.26), -.1), ((.70, -.28, 2.20), .2))]; tube([(1.3, 1.1, -.2), (1.0, .9, 2.2), (.4, 1.2, 3.6)], .16, B, None, [1.2, 1, .7]); leaves([((1.2, 1.1, 3.4), .8), ((-.9, 1.3, 3.7), .8), ((.1, 1.4, 3.9), .8)], 700, .09, LM, None, 6); leaves([((1.2, 1.1, 3.4), .84), ((-.9, 1.3, 3.7), .84), ((.1, 1.4, 3.9), .84)], 900, .06, leafmat('pbl', '#ffffff', '#ffe4ee'), None, 8); return F
def onladder(p, x, y, yaw, z=1.27): place(p, x, y, yaw, z); ladder((x, y - .10, 0), (x + .10, y + .42, 3.1), .46, 12); box((.46, .20, .035), (x, y + .02, z - .02), mat('ldr', '#d8a05a', .6, bump=.3, bump_scale=9), bevel=.01)
def s_job():
    """One flower at a time: dab, dab, dab."""
    F = branchset(); p = rosa(); onladder(p, -.05, .22, pi); b = brush(.50); D_ = mat('pol', '#ffd21f', .9, emit=.25); R = random.Random(1); PO = [[nosh(ball(.012, (0, 0, -9), D_, seg=8)) for _ in range(9)] for _ in F]; V = [[Vector((R.uniform(-1, 1), R.uniform(-.8, -.1), R.uniform(-.2, 1.2))) for _ in range(9)] for _ in F]; PK = [mat('pk%d' % i, '#ffffff', .55, sss=.3, emit=.08) for i in range(4)]; fill((0, -.2, 2.1), 110, -2.8); cam = Cam(38)
    for m, fl in zip(PK, F): [o.data.materials.clear() or o.data.materials.append(m) for o in fl.children[:5]]
    T = [.28, .86, 1.44, 2.02]
    def f(t, D):
        n = max(0, min(3, int((t + .25) / .58))); a = Vector(F[max(0, n - 1)].location); c = Vector(F[n].location); u = ease((t - T[n] + .30) / .26) if n else ease((t + .1) / .3); tip = a.lerp(c, u) + Vector((0, -.05 - .14 * math.sin(pi * u) * (n > 0), .03 * math.sin(t * 40) * (u > .95))); R1 = n > 1; arm(p, 1 if R1 else 0, 2.05, -.45 + .55 * ((.70 - tip.x) if R1 else (tip.x + .78)), .05); arm(p, 0 if R1 else 1, 1.4, .0, .9); h = hnd(p, 1 if R1 else 0, .26); point(b, h, tip, .50); p['head'].rotation_euler = (-.02, 0, -.40 + .55 * (tip.x + .78) / 1.48); blink_p(p, t, (.6, 1.75))
        for i, (fl, t0) in enumerate(zip(F, T)):
            q = t - t0; k = ease(q / .2); fl.scale = (1 + .28 * math.exp(-max(0, q) * 6) * (q > 0),) * 3; PK[i].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*_mix((1, 1, 1), rgb('#ff9ac0')[:3], .75 * k), 1)
            for o, v in zip(PO[i], V[i]): o.location = Vector(fl.location) + Vector((0, -.08, 0)) + v * .55 * q * (1 - .3 * q) - Vector((0, 0, .5 * q * q)) if 0 < q < .8 else (0, 0, -9); o.scale = (max(.05, 1 - q * 1.2),) * 3
        cam.put(lerp((.2, -2.75, 2.5), (-.05, -2.5, 2.5), ease(t / D)), (-.02, 0, 2.44), None, .006, t)
    return f
def s_china():
    """Farmers on terraces with long feather brushes."""
    daylight(); G = mat('bg', '#6fb24a', .95, bump=.9, bump_scale=3, vary=.3); W = mat('trw', '#a08a68', .95, bump=1, bump_scale=3, vary=.3); [(box((60, 5.2, .9), (0, 2.4 + i * 5, -.45 + i * .9), W), box((60, 5.2, .06), (0, 2.45 + i * 5, .02 + i * .9), G)) for i in range(7)]; box((60, 8, .1), (0, -3.5, .0), G); ball((60, 30, 34), (-35, 90, 0), mat('bh0', '#8ab8a0', .95), seg=40); ball((60, 30, 42), (38, 105, 0), mat('bh1', '#9cc4b4', .95), seg=40); C = Copies(pear()); R = random.Random(5); [C.add((x + R.uniform(-.4, .4), 2.8 + j * 5, j * .9), R.uniform(0, 6), R.uniform(.85, 1.05)) for j in range(7) for x in [-14 + 3.3 * i + (j % 2) * 1.6 for i in range(9)] if not (j == 0 and abs(x) > 7)]; PL = mat('pole', '#c8a860', .7); FE = mat('fth', '#fff6d8', .9, sheen=.5); L = []
    for i, (x, y, z, yaw) in enumerate(((-1.35, .2, .05, -.3), (1.15, .5, .05, .35), (-2.6, 5.1, .95, .4), (2.6, 5.2, .95, -.3))): p = folk((3, 0, 1, 2)[i], skin=('#e0b088', '#d8a478', '#e8ba94', '#d0986c')[i], hair='#14100e', style='short', shirt=('#3f7fb8', '#d8563a', '#5a9a5a', '#b88a3a')[i], scale=.95); strawhat(p); place(p, x, y, yaw, z); q = empty(); cyl(.016, 2.2, (0, 0, 1.1), PL, parent=q); ball((.075, .075, .16), (0, 0, 2.25), FE, q, seg=16); L.append((p, q))
    fill((0, .5, 1.4), 330, -4.4, 2.6); cam = Cam(32)
    def f(t, D):
        for i, (p, q) in enumerate(L): a = .14 * math.sin(t * 9 + i * 1.3); arm(p, 0, 2.0 + a, .02, .3); arm(p, 1, 1.35 + a, -.25, .5); p['head'].rotation_euler = (.30, 0, .0); h = hnd(p, 1); k = hnd(p, 0); d = (Vector((0, .25, 1)) * .9 + (k - h)).normalized(); point(q, h - d * .35, h + d * 2)
        cam.put(lerp((-.6, -6.4, 1.5), (.5, -6.0, 1.9), t / D), lerp((0, 2, 1.9), (0, 2, 2.2), ease(t / D)), None, .006, t)
    return f
def s_sunset():
    """One tree done. Then the camera shows the rest."""
    C = orchard('gold', (9, 16), skip=((0, 0),)); T = pear(3600, 1300); T.location = (.2, .9, 0); ladder((.55, .0, 0), (.45, .7, 2.3)); p = rosa('sad'); place(p, -.15, -.25, pi, -.60); sit(p, .25, -.25, 1.45); b = brush(.5); b.location = (.35, -.55, .03); b.rotation_euler = (pi / 2, 0, .8); fill((0, -.2, 1), 150, -3); cam = Cam(34)
    def f(t, D): k = ease((t - .55) / 1.7); [arm(p, i, .35, .25, .2) for i in (0, 1)]; p['body'].rotation_euler.x = .05 + .03 * math.sin(t * 5); p['head'].rotation_euler = (lerp(-.1, -.35, ease(t / .6)), .12, 0); p['root'].scale = (.80, .80, .80 * (1 + .012 * math.sin(t * 5))); blink_p(p, t, (.3, 1.0)); cam.put(lerp((.4, -3.4, 1.0), (1.5, -15, 9.5), k), lerp((0, 0, .95), (0, 9, .8), k), None, .006, t)
    return f
def s_ear():
    """Leaning on a branch, half asleep. Bzzz."""
    F = branchset('gold'); p = rosa('happy'); onladder(p, -.15, .05, pi + .12); BE = bee(.15); fill((0, -.2, 2.3), 95, -2.6, 1.6); ZZ = [text('z' if k else 'b', .10 + .010 * k, (0, 0, -9), mat('bzt', '#ffd21f', .4, emit=1.2), (pi / 2, 0, 0), None, .008) for k in range(4)]; cam = Cam(44)
    def f(t, D):
        w = ease((t - 1.95) / .12); arm(p, 0, 1.55, -.20, 1.5); arm(p, 1, 1.5, -.15, 1.5); p['head'].rotation_euler = (lerp(-.12, .02, w), lerp(.12, 0, w), lerp(.05, .12, w)); bl = [.35 + .0 * t]
        for o in p['lids']: k = .62 * (1 - w) if t < 2.3 else max(0, 1 - abs(t - 2.55) / .09); o.hide_render = k < .15; o.scale = (1, 1, max(.05, k)); o.location.z = .155 + .046 * (1 - k)
        k = ease((t - .9) / .95); loc = lerp((1.6, -.1, 3.2), (.32, -.16, 2.48), k); fly(BE, t, Vector(loc) + Vector((.10 * math.sin(t * 9) * (1 - k), 0, .10 * math.sin(t * 7) * (1 - k))), -1.0 + .5 * w, (2.5,), (0, 0), .018)
        for i, o in enumerate(ZZ): q = t - 1.9 - .12 * i; o.location = (.13 + .070 * i, -.30, 2.70 + .035 * math.sin(t * 20 + i) + .03 * i) if q > 0 else (0, 0, -9); o.scale = (max(.001, ease(q / .1)),) * 3
        cam.put(lerp((.2, -2.7, 2.5), (.12, -2.0, 2.45), ease(t / D)), (.06, 0, 2.38), (0, 0, 2.4), .004, t)
    return f
def s_down():
    """She puts down the brush. They look at each other."""
    F = branchset('gold'); p = rosa('happy'); onladder(p, -.34, .0, pi + .62); BE = bee(.18); b = brush(.5); fill((0, -.2, 2.3), 100, -2.6, 1.6); cam = Cam(42)
    def f(t, D): k = ease((t - .25) / .35); q = ease((t - .7) / .15); arm(p, 0, lerp(1.5, .7, k), .05, lerp(.7, .4, k)); arm(p, 1, .2, .1, .3); h = hnd(p, 0, .26); fall_ = max(0, t - .72); point(b, h + Vector((0, 0, -3.2 * fall_ ** 2)), h + Vector((.15, -.35, .3 - .5 * q - 3.2 * fall_ ** 2))); p['head'].rotation_euler = (.0, .18 * math.sin(pi * ease((t - 1.3) / .6)), -.05); blink_p(p, t, (.9, 1.9)); fly(BE, t, (.38, -.18, 2.42), -.55, (1.1, 2.0), (0, .1), .022); BE['head'].rotation_euler = (0, .35 * math.sin(pi * ease((t - 1.45) / .6)), 0); cam.put(lerp((.1, -2.6, 2.48), (.05, -2.25, 2.45), ease(t / D)), (.0, 0, 2.36), (0, -.1, 2.4), .004, t)
    return f
def s_hired():
    """Hard hat on. Salute."""
    F = branchset('gold'); p = rosa('happy'); onladder(p, -.36, .05, pi + .55); BE = bee(.24); HH = empty(parent=BE['head']); Y = mat('hhat', '#ff7a1f', .25, coat=.8); ball((.27, .27, .22), (0, .02, .0), Y, HH, seg=30); cyl(.34, .03, (0, -.03, -.02), Y, parent=HH); box((.05, .5, .04), (0, .02, .205), Y, parent=HH, bevel=.015); G = mat('pgold', '#ffd23a', .3, emit=1.5); SP = [nosh(ball(.012, (0, 0, -9), G, seg=8)) for _ in range(14)]; fill((0, -.2, 2.3), 100, -2.6, 1.6); cam = Cam(42)
    def f(t, D):
        k = ease(t / .18); HH.location = (0, .03, lerp(1.6, .20, k * k)); b_ = max(0, t - .18); HH.scale = (1 + .2 * math.exp(-b_ * 10) * (b_ > 0),) * 2 + (1,); fly(BE, t, (.32, -.22, 2.36 - .05 * math.exp(-b_ * 8) * (b_ > 0)), -.3, (.5,), (0, .2), .02); s = ease((t - .45) / .12); BE['arms'][1].rotation_euler = (-2.3 * s, .5 * s, 0); arm(p, 0, 1.15, .10, .5); arm(p, 1, .9 + .5 * s, .0, 1.2 - .5 * s); p['head'].rotation_euler = (.03, -.1 * s, .05); blink_p(p, t, (.35,)); c = Vector((.32, -.30, 2.47))
        for i, o in enumerate(SP): a = i * 2 * pi / 14; o.location = c + Vector((math.cos(a), 0, math.sin(a))) * (.16 + .7 * b_) if b_ > 0 else (0, 0, -9); o.scale = (max(.001, 1 - 2 * b_),) * 3
        cam.put(lerp((.1, -2.5, 2.46), (.05, -2.2, 2.44), ease(t / D)), (.02, 0, 2.38), (0, -.1, 2.4), .004 + .02 * math.exp(-b_ * 10) * (b_ > 0), t)
    return f
def s_cta():
    """The bee back at work; a flower that says subscribe."""
    meadow('day', 40); p = rosa('happy'); place(p, -.62, .55, pi - .15); BE = bee(.24); HH = empty((0, .03, .20), BE['head']); Y = mat('hhat', '#ff7a1f', .25, coat=.8); ball((.27, .27, .22), (0, .02, .0), Y, HH, seg=30); cyl(.34, .03, (0, -.03, -.02), Y, parent=HH); g, fl = stem(.34, .0, 1.05, .01, '#ffffff'); hd = empty((.34, -.05, 1.12)); PT = mat('ptl', '#ffd23a', .5, sss=.2, emit=.1); [ball((.24, .13, .03), (.52 * math.cos(a) * 1.25, .02, .32 * math.sin(a) * 1.15), PT, hd, (pi / 2, -a, 0), 20) for a in [2 * pi * i / 16 for i in range(16)]]; bt = empty(parent=hd); box((1.12, .09, .34), (0, -.05, 0), mat('phr', '#e8202c', .35, coat=.5, emit=.3), parent=bt, bevel=.12); text('SUBSCRIBE', .165, (0, -.10, -.003), mat('wht', '#ffffff', .4, emit=.8), (pi / 2, 0, 0), bt, .005); B2 = [stem(x, y, h, r, c) for x, y, h, r, c in ((-1.05, -.2, .5, .2, '#ff8ab8'), (-.45, -.35, .4, .17, '#9a7af0'), (1.05, .5, .7, .2, '#ff6a5a'))]; C = [bee(.12), bee(.12)]; fill((0, 0, 1.1), 190, -3.4); cam = Cam(36)
    def f(t, D):
        k = ease(t / .9); land = .95; q = t - land; loc = lerp((-1.5, -.6, 2.3), (.34, -.14, 1.52), k); fly(BE, t, Vector(loc) + Vector((0, 0, .12 * math.sin(pi * k))) + Vector((0, 0, .10 * abs(math.sin(q * 6)) * math.exp(-max(0, q - .8) * 3) * (q > 0) * (q < 2.1))), lerp(-.9, .0, k), (1.5, 2.9), (0, 0), .012); b = math.exp(-max(0, q) * 5) * math.sin(max(0, q) * 24); hd.location.z = 1.12 - .07 * b * (q > 0); bt.scale = (1 + .06 * b,) * 3; hd.rotation_euler.y = .03 * math.sin(t * 2.5); s = ease((t - 2.1) / .2); BE['arms'][1].rotation_euler = (-2.3 * s, .4 * s + .25 * s * math.sin(t * 16), 0); w = ease((t - 1.2) / .25); arm(p, 0, lerp(.2, 2.6, w), -.35 + .22 * math.sin(t * 11) * w, .3); arm(p, 1, .15, .1, .25); p['head'].rotation_euler = (.0, .05 * math.sin(t * 3), lerp(-.35, .05, ease((t - 1.6) / .3))); blink_p(p, t, (.7, 2.3, 3.6)); [fly(c, t + i, ((.9 if i else -.95) + .25 * math.sin(t * 1.6 + i * 2), .3, 1.75 + .2 * i + .1 * math.cos(t * 2)), .5 * math.cos(t * 1.6), (), (0, 0)) for i, c in enumerate(C)]; cam.put(lerp((.3, -4.9, 1.35), (.1, -4.4, 1.35), ease(t / D)), (0, 0, 1.12), None, .006, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
