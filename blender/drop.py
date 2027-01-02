"""Episode: This Drop of Water Is Older Than the Sun (job interview, what-if).  Usage: python drop.py SHOT OUT_DIR [first] [last] [step] [--draft]
Dot the drop, Ms. Reed the boss, Sam the kid. People and Dot face +Y at yaw 0. Metres, Dot is oversized on purpose."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from kit import _face
from yap import deep, school, swim, Sea
from funeral import suit
FPS = 24
SHOTS = {'hook': 3.0, 'sunq': 2.85, 'self': 1.95, 'well': 1.55, 'older': 1.95, 'file': 1.55, 'three': 1.6, 'ocean': 3.0, 'salty': 3.05, 'nine': 2.9, 'cloud': 1.95, 'gap': 2.6, 'froz': 2.6, 'anim': 2.0, 'dino': 2.1, 'talk': 3.05, 'close': 2.05, 'over': 1.85, 'glass': 3.55, 'start': 1.25, 'gulp': .7, 'cta': 2.85}
FAST = {'start', 'gulp'}
def put(p, x, y, yaw=pi, z=0): p['root'].location = (x, y, z); p['root'].rotation_euler.z = yaw; return p
def tear(m, R=.34, h=.50, parent=None, loc=(0, 0, 0)):
    """Drop shape, widest at its own origin height, point up."""
    P = []
    for a in np.linspace(pi, 0, 40): P.append((R / .80 * math.sin(a) * max(0, math.sin(a / 2)) ** 1.5, h * (math.cos(a) + .37)))
    return lathe(P, m, loc, parent, 64)
def rad(z, R=.34, h=.50): a = math.acos(max(-1, min(1, z / h - .37))); return R / .80 * math.sin(a) * max(0, math.sin(a / 2)) ** 1.5
def dot(face='happy', tie='#e8402e', col='#2fa8f0', s=1.0):
    """The drop, about 1.05 tall with legs. Works with arm(), lids() and blink_p()."""
    g = empty(name='dot'); g.scale = (s,) * 3; b = empty((0, 0, .50), g); m = mat('dot' + col, col, .10, coat=1, sss=.35); tear(m, parent=b); w = mat('dotw', '#ffffff', .3, emit=.5); hl = lambda z, a, s, r: ball(s, (-rad(z) * math.sin(a), rad(z) * math.cos(a), z), w, b, (r, 0, a), seg=16); hl(.30, .75, (.026, .010, .060), .38); hl(.20, .85, (.015, .009, .020), .3)
    hh = empty((0, .055, -.25), b); hh.rotation_euler.x = .22; h = empty((0, 0, 0), hh); h.scale = (1.90,) * 3; _face(h, m, face); dk = mat('dotd', '#1668b8', .15, coat=1); A, E_, L = [], [], []
    for q in (1, -1):
        a = empty((q * .31, .02, -.02), b); tube([(0, 0, 0), (q * .03, 0, -.10), (q * .03, 0, -.19)], .035, dk, a); e = empty((q * .03, 0, -.19), a); tube([(0, 0, 0), (0, 0, -.13)], .032, dk, e); ball((.055, .055, .06), (0, 0, -.17), mat('dglv', '#ffffff', .5), e, seg=20); A.append(a); E_.append(e)
        l = empty((q * .12, 0, -.28), b); tube([(0, 0, 0), (0, 0, -.19)], .035, dk, l); ball((.065, .11, .045), (0, .035, -.19), mat('dshoe', '#3a2418', .4, coat=.5), l, seg=20); L.append(l)
    if tie: t = mat('dtie' + tie, tie, .6); ball((.036, .025, .026), (0, .305, -.165), t, b, seg=16); o = box((.060, .02, .13), (0, .285, -.235), t, (-.35, 0, 0), b, .010)
    p = dict(root=g, body=b, head=h, skin=m, arms=A, elbows=E_, legs=L); lids(p); [arm(p, i, .1, .25, .3) for i in (0, 1)]; return p
def dsit(p, t=0, k=0): [setattr(l, 'rotation_euler', (1.45 + k * .3 * math.sin(t * 6 + i * pi), 0, 0)) for i, l in enumerate(p['legs'])]
def boss(face='happy'): p = person(face=face, skin='#8a5638', hair='#1a1210', shirt='#5a3a8a', pants='#3a2a5a', shoes='#1a1410', style='bun', glasses=True); lids(p); stand(p); return suit(p, '#5f3f98', '#ffc22e')
def sam(face='happy'): p = person(face=face, skin='#e0a882', hair='#8a4a24', shirt='#3fae5a', pants='#34507a', style='curly', scale=.72, head=1.45); lids(p); stand(p); return p
def room(wall='#f0a860', window=True):
    sky('#3f8fe0', '#a0d4f8', '#f0faff', .8); box((9, .1, 5), (0, 2.6, 2.5), mat('dwall', wall, .9)); box((9, .06, .9), (0, 2.53, .45), mat('dwains', '#fff0dc', .6)); box((9, .08, .05), (0, 2.51, .92), mat('dwains', '#fff0dc', .6)); box((9, 9, .1), (0, 0, -.05), mat('dfl', '#8a5a3c', .35, coat=.3, bump=.2, bump_scale=6, vary=.15)); ball((2.0, 1.3, .015), (0, .6, .0), mat('drug', '#2f9a98', .95, bump=.4, bump_scale=60)); area((-1.8, -2.6, 3.2), (0, .8, .9), 1.8, 120, '#fff0d8'); area((2.4, -1.2, 2.6), (.4, .8, 1), 1.5, 45, '#d8e8ff')
    if window:
        box((1.3, .04, 1.5), (-.95, 2.53, 2.25), mat('dwin', '#9ad8ff', .3, emit=.9)); [box((.16, .03, h), (-1.45 + .2 * i, 2.505, 1.5 + h / 2), mat('dcity', '#5a9ad0', .8, emit=.3)) for i, h in enumerate((.5, .8, .35, .65, .95, .5))]; fr = mat('dwains', '#fff0dc', .6); [box(s, l, fr, bevel=.01) for s, l in (((1.42, .08, .07), (-.95, 2.48, 3.02)), ((1.42, .08, .07), (-.95, 2.48, 1.48)), ((.07, .08, 1.6), (-1.63, 2.48, 2.25)), ((.07, .08, 1.6), (-.27, 2.48, 2.25)), ((.04, .07, 1.5), (-.95, 2.49, 2.25)))]
        frame((.62, 2.5, 2.25), .8, .95, '#ffd23f'); tear(mat('dot#2fa8f0', '#2fa8f0', .1, coat=1, sss=.35), .16, .24, None, (.62, 2.46, 2.22)).scale.y = .15; text('FLOW', .15, (.62, 2.44, 1.93), mat('ink', '#1a2440', .6))
def frame(loc, w, h, col): x, y, z = loc; box((w + .08, .05, h + .08), loc, mat('dfr', '#4a2a1a', .5), bevel=.01); box((w, .02, h), (x, y - .025, z), mat('dfc' + col, col, .8))
def plantpot(x, y, s=1.0):
    cyl(.16 * s, .30 * s, (x, y, .15 * s), mat('dpot', '#e0603a', .6), .20 * s); [ball((.05 * s, .02 * s, .32 * s), (x + .16 * s * math.sin(a), y + .1 * s * math.cos(a), (.58 + .08 * (i % 3)) * s), mat('dlf', '#2f9a4a', .6, coat=.3, sss=.2), rot=(-.5 * math.cos(a), .5 * math.sin(a), 0), seg=20) for i, a in enumerate(np.arange(0, 6.2, .7))]
def deskx(x=.25, y=.8, w=1.0, yaw=0): g = empty((x, y, 0)); g.rotation_euler.z = yaw; wd = mat('ddesk', '#b8703c', .35, coat=.5, bump=.25, bump_scale=5, vary=.15); box((w, .8, .06), (0, 0, .78), wd, parent=g, bevel=.015); box((w - .1, .7, .74), (0, 0, .38), mat('ddesk2', '#9a5a30', .5), parent=g, bevel=.01); return g
def chair(x, y, h=.62, col='#e04a5a', yaw=0): g = empty((x, y, 0)); g.rotation_euler.z = yaw; m = mat('dch' + col, col, .8, sheen=.4); box((.56, .54, .10), (0, 0, h - .05), m, parent=g, bevel=.04); box((.56, .10, .62), (0, -.27, h + .32), m, (.08, 0, 0), g, .04); [cyl(.022, h - .1, (q * .22, r * .2, (h - .1) / 2), mat('dleg', '#2a2a30', .4, .6), parent=g) for q in (1, -1) for r in (1, -1)]; return g
def folder(parent=None, op=False, w=.34, h=.44):
    """Fat personnel file, lying flat, or standing in the hands when rotated."""
    g = empty(parent=parent); m = mat('dfold', '#f0b83a', .8, bump=.2, bump_scale=40); pp = mat('dpap', '#fffdf4', .9); box((w, h, .012), (0, 0, -.03), m, parent=g, bevel=.003); [box((w - .02, h - .03, .006), (.004 * ((i * 7) % 3 - 1), .004 * ((i * 5) % 3 - 1), -.02 + .0075 * i), pp, (0, 0, .01 * ((i * 11) % 5 - 2)), g) for i in range(6)]; t = box((w, h, .012), (0, 0, .03), m, parent=g, bevel=.003); return g
def duo(D_face='happy', B_face='happy', desk=True):
    """Side-on interview: Dot on the left, boss on the right of a desk."""
    room(); plantpot(1.5, 2.1, 1.3); chair(-.72, .75, .52, yaw=-pi / 2 - .35); deskx(.42, .85, .78); d = dot(D_face); b = boss(B_face); put(d, -.68, .72, -pi / 2 - .75, .36); dsit(d); put(b, .98, 1.15, pi / 2 + .62, -.22); return d, b
def nod(p, t, a=.06, f=4): p['head'].rotation_euler.x = a * math.sin(t * f)
def s_hook():
    """A drop of water, sitting at a job interview."""
    d, b = duo(); f_ = folder(); f_.location = (.45, .72, .85); f_.rotation_euler.z = .5; cam = Cam(33)
    def f(t, D): dsit(d, t, 1); d['body'].location.z = .50 + .012 * abs(math.sin(t * 5)); [arm(d, i, .75, -.1, .7) for i in (0, 1)]; blink_p(d, t, (.7, 1.9)); arm(b, 0, .85, -.15, 1.1); arm(b, 1, .9, -.1, 1.0); nod(b, t); blink_p(b, t, (1.3, 2.6)); cam.put(lerp((-.55, -1.15, 1.10), (.05, -3.15, 1.5), ease(t / D * 1.15)), lerp((-.66, .7, .92), (.08, .9, 1.08), ease(t / D * 1.15)), None, .004, t)
    return f
def sunny(s=1.0, face='happy'):
    """A young Sun with a bow tie, facing +Y at yaw 0."""
    g = empty(); g.scale = (s,) * 3; m = mat('snb', '#ffb41a', .5, emit=.55); ball(.34, (0, 0, .5), m, g); h = empty((0, 0, .13), g); h.scale = (2.24,) * 3; _face(h, m, face); r = empty((0, -.06, .5), g); [ball((.05, .03, .11), (.46 * math.sin(a), 0, .46 * math.cos(a)), mat('snr', '#ff8a1a', .5, emit=.7), r, (0, a, 0), seg=16) for a in np.arange(0, 6.2, pi / 6)]; bt = mat('snt', '#2a5ad0', .6); [ball((.07, .025, .05), (q * .065, .32, .24), bt, g, (0, q * .3, 0), seg=16) for q in (1, -1)]; ball(.028, (0, .345, .24), bt, g, seg=12); p = dict(root=g, head=h, skin=m, rays=r); lids(p); return p
def s_sunq():
    """Waiting room: the Sun has one page, the drop's list of jobs runs off the bench."""
    room('#58b0a8', False); frame((0, 2.5, 2.3), 1.5, .42, '#fff6dc'); text('INTERVIEWS', .19, (0, 2.45, 2.3), mat('ink', '#1a2440', .6)); box((2.6, .5, .09), (0, .9, .48), mat('dbn', '#e08a3a', .5, coat=.3), bevel=.02); [box((.07, .4, .44), (x, .9, .22), mat('dleg', '#2a2a30', .4, .6)) for x in (-1, 1)]; d = dot(); put(d, -.42, .85, pi - .12, .30); s = sunny(); put(s, .50, .9, pi + .15, .32); pp = mat('dpap', '#fffdf4', .9); ln = mat('dln', '#4a5a7a', .8); c = empty((.5, .36, .44)); c.rotation_euler = (-.25, 0, .1); box((.24, .012, .30), (0, 0, 0), pp, parent=c, bevel=.004); [box((.16, .01, .012), (0, -.008, .09 - .035 * i), ln, parent=c) for i in range(3)]
    N = 46; R_ = [box((.30, .008, .066), (0, 0, -9), pp) for _ in range(N)]; L_ = [box((.20 + .05 * (i * 7 % 3 - 1), .006, .014), (0, -.007, 0), ln, parent=o) for i, o in enumerate(R_)]; cam = Cam(33)
    def f(t, D):
        dsit(d, t, 1); [arm(d, i, .75, -.45, .45) for i in (0, 1)]; blink_p(d, t, (1.0, 2.2)); s['rays'].rotation_euler.y = t * .6; s['root'].rotation_euler.z = pi + .15 + .25 * ease((t - 1.2) / .3); blink_p(s, t, (.8, 1.9)); n = N * ease((t - .15) / 1.5)
        for i, o in enumerate(R_):
            u = i * .062; on = i < n
            if u < .52: o.location = (-.42, .42, .66 - u); o.rotation_euler = (0, 0, -.1)
            elif u < .52 + .24: a = (u - .52) / .24 * pi / 2; o.location = (-.42, .42 - .15 * (1 - math.cos(a)), .14 - .11 * math.sin(a)); o.rotation_euler = (a, 0, -.1 * math.cos(a))
            else: o.location = (-.42 + .10 * math.sin((u - .76) * 3), .27 - (u - .76), .035 + .02 * abs(math.sin(u * 5))); o.rotation_euler = (pi / 2 + .2 * math.cos(u * 5), 0, 0)
            o.hide_render = not on; L_[i].hide_render = not on
        cam.put(lerp((-.1, -2.3, 1.5), (.02, -2.9, 1.65), ease(t / D)), (.02, .6, .88), None, .004, t)
    return f
def bossset(face='happy', f_=True):
    room(); plantpot(.95, 2.2, 1.35); deskx(0, .55, 1.9); b = boss(face); put(b, 0, 1.25, pi, -.20); g = folder(None) if f_ else None
    return b, g
def s_self():
    """The boss smiles: tell me about yourself."""
    b, g = bossset(); g.location = (.0, .50, .85); cam = Cam(36)
    def f(t, D): k = ease((t - .5) / .3); arm(b, 0, .9, -.3, 1.0); arm(b, 1, .9 + .25 * k, -.3 + .5 * k, 1.0 - .2 * k); b['head'].rotation_euler = (.04 * math.sin(t * 7), .05, .1 * math.sin(t * 2)); blink_p(b, t, (.9,)); cam.put(lerp((-.2, -1.5, 1.45), (-.1, -1.2, 1.42), ease(t / D)), (0, 1.1, 1.24), None, .004, t)
    return f
def s_well():
    """The drop, a little shy, before it says it."""
    room('#f0a860', False); frame((-.5, 2.5, 1.9), .7, .55, '#8ad0e8'); chair(0, .8, .52, yaw=pi); d = dot(); put(d, 0, .78, pi, .36); plantpot(.9, 2.1, 1.3); cam = Cam(36)
    def f(t, D): dsit(d, t, .6); [arm(d, i, .9, -.55, 1.0) for i in (0, 1)]; d['body'].rotation_euler.y = .07 * math.sin(t * 4); d['head'].rotation_euler.z = .12 * math.sin(t * 2.5); blink_p(d, t, (.45, 1.2)); cam.put(lerp((.15, -1.15, 1.10), (.05, -.85, 1.06), ease(t / D)), (0, .7, .93), None, .004, t)
    return f
def s_older():
    """The Sun switches on while the drop is already floating there."""
    bg = stars(k=1.3, glow='#2a1450', base='#06041a'); h = empty((.15, 4.2, 1.3)); h.rotation_euler = (.42, .18, 0); sm = mat('ybs', '#ffb02e', .5, emit=.2); s = ball(.62, (0, 0, 0), sm, h); R = random.Random(4); C_ = [mat('yd%d' % i, c, .9, emit=e) for i, (c, e) in enumerate((('#ff8a5a', .35), ('#c86ad8', .35), ('#ffc07a', .4), ('#6a6ad8', .3)))]; rg = empty(parent=h); [ball(R.uniform(.02, .07) * (1 if i % 9 else 1.9), (q * math.cos(a), q * math.sin(a), R.gauss(0, .05)), C_[R.randrange(4)], rg, seg=10) for i in range(420) for q, a in [(R.uniform(.95, 2.7), R.uniform(0, 6.28))]]; V = [veil((.1, 5.6 + i, 1.6), (9, 9), c, .5, .7, (1, 1), emit=.5) for i, c in enumerate(('#a03a9a', '#3a3ab0'))]; d = dot('happy'); l = pt((.15, 3.4, 1.4), 0, '#ffc060', .5); area((-1.5, -2.5, 2.5), (-.2, 0, 1), 1.5, 170, '#c8d8ff'); fl = nosh(ball(1.2, (.15, 4.2, 1.3), soft('#ffd070', .35, 1.2))); cam = Cam(33)
    def f(t, D): k = ease((t - .55) / .35); em(sm, .15 + 2.2 * k); l.data.energy = 260 * k; rg.rotation_euler.z = .5 * t; s.scale = (.8 + .2 * k + .1 * math.sin(pi * k),) * 3; fl.scale = (.01 + 1.1 * k,) * 3; fl.hide_render = k < .03; put(d, -.32, .3, pi - .45 - .5 * k, .42 + .05 * math.sin(t * 2)); d['root'].rotation_euler.y = .12 * math.sin(t * 1.5); [setattr(q, 'rotation_euler', (.3 * math.sin(t * 2 + i), 0, 0)) for i, q in enumerate(d['legs'])]; arm(d, 0, 1.2, .5, .3); arm(d, 1, lerp(.5, 2.4, k), .3, .3); blink_p(d, t, (.3, .75)); cam.put(lerp((.1, -2.6, 1.15), (.0, -2.9, 1.25), ease(t / D)), (.0, 1, 1.18), None, .006, t)
    return f
def s_file():
    """The boss opens the file and raises her eyebrows."""
    b, g = bossset('wow'); cam = Cam(36)
    def f(t, D): arm(b, 0, 1.15, -.35, .75); arm(b, 1, 1.15, -.35, .75); g.location = (0, .80, 1.05 + .01 * math.sin(t * 5)); g.rotation_euler = (1.05, 0, 0); b['head'].rotation_euler = (-.22 + .10 * math.sin(t * 2.4), 0, .16 * math.sin(t * 4)); blink_p(b, t, (.6, 1.2)); cam.put(lerp((.2, -1.3, 1.5), (.1, -1.0, 1.48), ease(t / D)), (0, 1.0, 1.25), None, .004, t)
    return f
def page(rows, mark, art=None):
    """Résumé page seen from above; rows: (job, time). mark: row that gets circled in red."""
    sky('#5a7ab8', '#c8d8f0', '#ffffff', .7); box((6, 6, .1), (0, 0, -.06), mat('ddesk', '#b8703c', .35, coat=.5, bump=.25, bump_scale=5, vary=.15)); area((-1.5, -1.5, 3), (0, 0, 0), 1.5, 75, '#fff0d8'); box((1.62, 2.3, .01), (0, 0, -.004), mat('dfold', '#f0b83a', .8)); [box((1.44, 2.1, .004), (.01 * i, -.01 * i, .003 + .004 * i), mat('dpap', '#fffdf4', .9), (0, 0, .012 * (i - 1))) for i in range(3)]; ik = mat('ink', '#1a2440', .6); bl = mat('dbl', '#1f7ad0', .6); z = .018; F = (0, 0, 0); text('DOT', .20, (-.56, .86, z), bl, F, depth=.002, align='LEFT'); tear(mat('dot#2fa8f0', '#2fa8f0', .1, coat=1, sss=.35), .10, .15, None, (.48, .82, .02)).rotation_euler.x = -pi / 2 ; box((1.2, .012, .004), (0, .66, z), bl)
    for i, (a, b) in enumerate(rows): y = .42 - .52 * i; text(a, .135, (-.58, y, z), ik, F, depth=.002, align='LEFT'); text(b, .105, (-.58, y - .17, z), mat('dgy', '#6a7488', .7), F, depth=.002, align='LEFT')
    y = .42 - .52 * mark - .08; rd = mat('drd', '#e8302a', .5, emit=.2); C_ = [ball(.016, (.0 + .70 * math.cos(a) * (1 + .02 * a), y + .235 * math.sin(a), z + .008), rd, seg=10) for a in np.linspace(.6, 6.9, 240)]; pn = empty(); cyl(.03, .7, (0, 0, .45), mat('dpn', '#e8302a', .3, coat=.6), parent=pn); cyl(.002, .10, (0, 0, .05), mat('dpt', '#f0d0a0', .5), .03, pn); return C_, pn, y
def pageshot(rows, mark, t0=.3, dur=.7):
    C_, pn, y = page(rows, mark); cam = Cam(36)
    def f(t, D): n = len(C_) * ease((t - t0) / dur); [setattr(o, 'hide_render', i >= n) for i, o in enumerate(C_)]; q = C_[max(0, min(len(C_) - 1, int(n)))].location; pn.location = q; pn.rotation_euler = (-.5, .55, 0); cam.put(lerp((.05, -1.1, 2.9), (.0, y - .85, 2.75), ease(t / D)), (0, lerp(.05, y * .8, ease(t / D)), 0), None, .004, t)
    return f
def s_three(): return pageshot((('OCEAN', '3,000 YEARS'), ('CLOUD', '9 DAYS'), ('?', '100,000 YEARS')), 0)
def s_gap(): return pageshot((('CLOUD', '9 DAYS'), ('?', '100,000 YEARS'), ('DINOSAUR', 'SHORT TERM')), 1, .4, .8)
def s_ocean():
    """Three thousand years at the bottom of the sea: fish race by, the drop waits."""
    up = deep(); S = school(9); d = dot(); area((-1.5, -2.5, 2.8), (0, 1, .8), 1.5, 80, '#d8f6ff'); rk = mat('drk', '#6a7a8a', .9, bump=1, bump_scale=8, vary=.2); ball((.5, .4, .26), (0, 1.0, .06), rk); K = [[ball((.055 - .002 * j, .02, .09), (x, y, .07 + .12 * j), mat('dkl', '#2f9a5a', .6, coat=.3, sss=.2), seg=14) for j in range(16)] for x, y in ((-.95, 1.5), (-.72, 1.8), (.88, 1.6), (1.1, 1.2))]; cam = Cam(33)
    def f(t, D):
        up(t * 2.2); swim(S, t * 2.6); put(d, 0, .92, pi + .2 * math.sin(t * 1.3), .10 + .012 * math.sin(t * 3)); dsit(d, t, .8); [arm(d, i, .5, .1, .6) for i in (0, 1)]; arm(d, 0, 2.5, .2, .3 + .4 * math.sin(t * 9)); blink_p(d, t, (.5, 1.4, 2.3))
        for c, k in enumerate(K):
            n = 16 * ease((t + .4) / D)
            for j, o in enumerate(k): o.hide_render = j > n; o.location.x = (-.95, -.72, .88, 1.1)[c] + .012 * j * math.sin(t * 2.5 + j * .35 + c); o.rotation_euler.y = .25 * math.sin(t * 2.5 + j * .35 + c)
        cam.put(lerp((.3, -2.2, 1.5), (.0, -1.9, 1.1), ease(t / D)), (0, .9, .84), None, .01, t * .7)
    return f
def s_salty():
    """Great team, very salty: a salt shaker over the whole row."""
    sky('#2f86e8', '#8accff', '#f0faff', 1.0); sun((math.radians(46), math.radians(-24), math.radians(-28)), 4, '#fff0d0', .02); S = Sea(.06); P = [dot(f_, t_, c, .8) for f_, t_, c in (('happy', '#ffc22e', '#3fc0e0'), ('happy', '#e8402e', '#2fa8f0'), ('happy', '#3fae5a', '#4a8af0'))]; sh = empty((.0, .9, 2.05)); lathe([(0, -.30), (.16, -.30), (.17, -.28), (.13, .05), (.12, .12), (0, .12)], mat('dsg', '#dff4ff', .1, coat=1, sss=.2), parent=sh); lathe([(.125, .10), (.135, .12), (.13, .22), (.08, .29), (0, .31)], mat('dst', '#c8ccd4', .25, .8), parent=sh); text('SALT', .10, (0, -.165, -.13), mat('ink', '#1a2440', .6), parent=sh); sm = mat('dslt', '#ffffff', .5, emit=.5); R = random.Random(3); G = [(box((.022,) * 3, (0, 0, -9), sm), R.uniform(-.75, .75), R.uniform(-.2, .2), R.random()) for _ in range(70)]; cam = Cam(33)
    def f(t, D):
        S.put(t); kx = .55 * math.sin(t * 2.2); sh.location = (kx, 1.0, 2.12 + .05 * abs(math.sin(t * 11))); sh.rotation_euler = (0, 2.75 + .25 * math.sin(t * 11), 0)
        for i, p in enumerate(P): x = (-.58, 0, .58)[i]; y = (1.05, .85, 1.05)[i]; put(p, x, y, pi - .25 * (i - 1), float(S.h(x, y, t)) - .10 + .04 * abs(math.sin(t * 6 + i))); [arm(p, j, 2.5, .15, .3 + .2 * math.sin(t * 9 + i + j)) for j in (0, 1)]; blink_p(p, t, (.6 + .3 * i, 1.7 + .2 * i)); p['body'].rotation_euler.y = .08 * math.sin(t * 6 + i)
        for o, x, y, q in G: u = (t * 1.1 + q) % 1; o.location = (kx * .6 + x * (.3 + .7 * u), .95 + y, 1.85 - 1.9 * u * u - .1 * u); o.rotation_euler = (t * 5 + q * 9, t * 4 + q * 7, 0); o.hide_render = t < .15 + .3 * q
        cam.put(lerp((.1, -2.3, 1.15), (.0, -2.6, 1.25), ease(t / D)), (0, .9, 1.10), None, .008, t)
    return f
def s_nine():
    """Only nine days: the boss lowers her glasses over the file."""
    d, b = duo('sad', 'wow'); g = folder(); cam = Cam(34)
    def f(t, D): dsit(d, t, .4); [arm(d, i, .8, -.5, 1.0) for i in (0, 1)]; d['head'].rotation_euler.z = -.25 * ease((t - 1.5) / .3); blink_p(d, t, (.8, 1.7, 2.1)); arm(b, 0, 1.0, -.3, .9); arm(b, 1, 1.0, -.3, .9); q = pi / 2 + .62; g.location = (.98 - .42 * math.sin(q), 1.15 + .42 * math.cos(q), 1.06); g.rotation_euler = (1.0, 0, q + pi); k = ease((t - .5) / .3) - ease((t - 1.5) / .3); b['head'].rotation_euler = (-.25 * (1 - k), 0, 0); blink_p(b, t, (.45, 1.9)); cam.put(lerp((.35, -1.9, 1.40), (.06, -3.05, 1.45), ease(t / D)), lerp((.62, .95, 1.18), (.08, .9, 1.06), ease(t / D)), None, .004, t)
    return f
def cloudm(loc, s, seed=1): R = random.Random(seed); b = blob([((R.uniform(-.9, .9) * s, R.uniform(-.2, .3) * s, R.uniform(-.08, .12) * s), (R.uniform(.28, .45) * s,) * 2 + (R.uniform(.2, .3) * s,)) for _ in range(12)], .035 * s, 5, 'dcl'); b.data.materials.append(mat('dclm', '#ffffff', .95, emit=.25, sss=.3)); b.location = loc; return b
def s_cloud():
    """It falls out of the cloud."""
    sky('#1f6ad8', '#4aa8f4', '#8fd0fa', 1.05); sun((math.radians(40), math.radians(-24), math.radians(-28)), 4, '#fff0d0', .02); cloudm((0, 1.3, 1.75), 1.0, 3); [cloudm(l, s, i + 5) for i, (l, s) in enumerate((((-2.4, 6, .6), 1.2), ((2.6, 7, 2.6), 1.3), ((1.5, 5, -.8), 1.0)))]; A = [dot('happy', '#ffc22e', '#3fc0e0', .6), dot('wow', '#3fae5a', '#4a8af0', .6)]; d = dot('wow', s=.75); rn = [ball((.010, .010, .05), (0, 0, -9), mat('drn', '#4ab0f0', .1, coat=1), seg=8) for _ in range(24)]; R = random.Random(2); Q = [(R.uniform(-.9, .9), R.uniform(.9, 1.6), R.random()) for _ in rn]; cam = Cam(33)
    def f(t, D):
        for i, p in enumerate(A): put(p, (-.55, .55)[i], .95, pi + (.5, -.5)[i], 1.62); dsit(p, t, 1); arm(p, i, 1.2, .3, .3); arm(p, 1 - i, 2.2, .2, .4 + .4 * math.sin(t * 10)); blink_p(p, t, (.5 + .4 * i,)); p['body'].rotation_euler.x = .15
        q = max(0, t - .45); z = 1.66 - 1.5 * q * q; put(d, .0, .80, pi, z); d['root'].rotation_euler = (.5 * ease(q / .3) + .9 * q, .6 * q, pi); [arm(d, j, 2.7 + .4 * math.sin(t * 24 + j * 2), .5, .2) for j in (0, 1)]; [setattr(l, 'rotation_euler', (.5 * math.sin(t * 18 + i * pi), 0, 0)) for i, l in enumerate(d['legs'])]
        for o, (x, y, w) in zip(rn, Q): o.location = (x, y, 1.4 - 2.6 * ((t * .9 + w) % 1))
        cam.put(lerp((.1, -2.5, 1.9), (.1, -2.6, 1.15), ease(t / D)), lerp((0, 1, 1.85), (0, 1, 1.05), ease(t / D)), None, .006, t)
    return f
def pengu(s=1.0):
    """Little penguin facing +Y."""
    g = empty(); g.scale = (s,) * 3; k = mat('pgk', '#1a2030', .5, coat=.3); w = mat('pgw', '#ffffff', .7); o = mat('pgo', '#ff9a1e', .5); b = blob([((0, 0, .26), (.155, .14, .20)), ((0, 0, .42), (.125, .12, .14)), ((0, .0, .55), (.11, .11, .11))], .012, 5, 'pg'); b.data.materials.append(k); b.parent = g; ball((.118, .07, .20), (0, .095, .27), w, g); ball((.085, .05, .075), (0, .078, .545), w, g); [(ball(.020, (q * .04, .120, .57), k, g, seg=12), ball((.055, .09, .02), (q * .07, .05, .03), o, g, seg=14)) for q in (1, -1)]; cyl(.028, .07, (0, .155, .535), o, .004, g, (-pi / 2, 0, 0)); F = []
    for q in (1, -1): e = empty((q * .14, 0, .42), g); ball((.022, .06, .13), (q * .01, 0, -.11), k, e, seg=14); F.append(e)
    return dict(root=g, fl=F)
def s_froz():
    """A hundred thousand years in Antarctic ice, with penguins looking on."""
    sky('#3a8ae0', '#a8dcf8', '#f4fbff', .9); sun((math.radians(58), math.radians(-20), math.radians(-34)), 3.4, '#fff0dc', .03); surface(lambda a, b: .10 * noise.noise(Vector((a * .5, b * .5, 0))), np.linspace(-14, 14, 70), np.linspace(-4, 24, 70), mat('dsnw', '#f0f8ff', .8, bump=.4, bump_scale=9, sss=.2)); ic = mat('dberg', '#a8dcf4', .25, coat=.6, bump=.6, bump_scale=1.5, vary=.15, sss=.2); [box((w, 2.5, h), (x, y, h / 2 - .2), ic, (.06, .08 * q, .4 * q), bevel=.15) for x, y, w, h, q in ((-3.2, 12, 4, 3.4, 1), (3.0, 14, 5, 4.4, -1), (.2, 18, 4, 2.6, .5))]
    d = dot('sad'); gl = soft('#bfeaff', .62, .25); cu = empty((0, .9, .62)); o = box((1.02, .9, 1.24), (0, 0, 0), glass('dice', '#dff6ff', 1.06), parent=cu, bevel=.07); ed = mat('dice2', '#ffffff', .3, emit=.5); [box((.02, .02, 1.1), (q * .50, r * .44, 0), ed, parent=cu, bevel=.008) for q in (1, -1) for r in (1, -1)]; [box((.9, .02, .02), (0, r * .44, z * .61), ed, parent=cu, bevel=.008) for r in (1, -1) for z in (1, -1)]; ball((.53, .46, .09), (0, .9, 1.25), mat('dsnw', '#f0f8ff', .8, bump=.4, bump_scale=9, sss=.2)); P = [pengu(.95), pengu(1.05), pengu(.7)]; sn = [nosh(ball(.014, (0, 0, -9), mat('dfk', '#ffffff', .8, emit=.5), seg=8)) for _ in range(40)]; R = random.Random(6); Q = [(R.uniform(-1.5, 1.5), R.uniform(-1, 3), R.random()) for _ in sn]; cam = Cam(33)
    def f(t, D):
        put(d, .007 * math.sin(t * 46), .9, pi, .05); [arm(d, i, .9, -.55, 1.0) for i in (0, 1)]; blink_p(d, t, (.7, 1.6, 1.85)); d['head'].rotation_euler.z = .3 * math.sin(t * 2.2)
        for i, p in enumerate(P): x, y, yw = ((-.86, .55, -1.0), (.88, .75, 1.1), (.66, .15, .55))[i]; p['root'].location = (x, y, .02 + .03 * abs(math.sin(t * 6 + i * 2)) * (i != 1)); p['root'].rotation_euler = (0, .10 * math.sin(t * 5 + i), yw); [setattr(e.rotation_euler, 'y', (-1, 1)[j] * (.35 + .35 * math.sin(t * 9 + i))) for j, e in enumerate(p['fl'])]
        for o, (x, y, w) in zip(sn, Q): o.location = (x + .2 * math.sin(t + w * 9), y, 2.6 * ((w - t * .25) % 1))
        cam.put(lerp((.3, -1.9, 1.35), (.05, -2.6, 1.4), ease(t / D)), (0, .8, .88), None, .004, t)
    return f
def s_anim():
    """Any work with animals?"""
    d, b = duo(); m = mug(None, '#ff6a8a'); m.scale = (1.3,) * 3; m.location = (.50, .72, .875); ball((.046, .046, .004), (.50, .72, .93), mat('dcof', '#4a2818', .2, coat=1)); cam = Cam(34)
    def f(t, D): dsit(d, t, 1); [arm(d, i, .75, -.1, .7) for i in (0, 1)]; blink_p(d, t, (.6, 1.5)); k = ease((t - .25) / .3); arm(b, 0, .9, -.1, 1.0); arm(b, 1, .9 + .3 * k, .1 + .3 * k, 1.0); nod(b, t, .07, 5); b['head'].rotation_euler.y = .1 * k; blink_p(b, t, (1.1,)); cam.put(lerp((.05, -3.2, 1.5), (.06, -2.9, 1.42), ease(t / D)), lerp((.08, .9, 1.05), (.09, .9, 1.06), ease(t / D)), None, .004, t)
    return f
def s_dino():
    """A dinosaur lowers its head to the pond where the drop is floating."""
    sky('#3f90d8', '#ffd8a0', '#fff4d8', .95); sun((math.radians(50), math.radians(-28), math.radians(-24)), 4, '#ffe8c0', .02); gr = mat('dgr', '#6aa83a', .95, bump=1, bump_scale=5, vary=.3); surface(lambda a, b: .25 * _ss(1.6, 2.6, math.hypot(a, (b - 1.0) * 1.3)) - .12 + .05 * noise.noise(Vector((a * .6, b * .6, 0))), np.linspace(-16, 16, 120), np.linspace(-5, 34, 130), gr); box((7, 7, .02), (0, 1, -.02), mat('dpd', '#2a9ac8', .06, coat=1, bump=.25, bump_scale=3)); [cyl(.10, 2.6, (x, y, 1.2), mat('dtk', '#7a5030', .9, bump=.6, bump_scale=14), .06) for x, y in ((-3.2, 9), (3.4, 8), (-4.6, 12), (5, 13))]; [ball((.16, .9, .05), (x + .8 * math.sin(a), y + .8 * math.cos(a), 2.45), mat('dlf', '#2f9a4a', .6, coat=.3, sss=.2), rot=(-.45, 0, -a), seg=14) for x, y in ((-3.2, 9), (3.4, 8), (-4.6, 12), (5, 13)) for a in np.arange(0, 6.2, .8)]; [cyl(4, 5, (x, 40, 1.5), mat('dvl', '#8a6a8a', .9, vary=.2), 1, smooth=True) for x in (-9, 8)]
    sk = mat('ddn', '#5fbf6a', .7, bump=.5, bump_scale=26, vary=.15, sss=.1); bl = mat('ddb', '#d8f0a8', .8); body = blob([((.9, 5.0, 1.55), (1.0, 1.25, .85)), ((.9, 6.3, 1.5), (.6, .9, .55)), ((.9, 7.4, 1.3), (.3, .8, .28))], .07, 5, 'dnb'); body.data.materials.append(sk); [cyl(.26, 1.4, (.9 + q * .62, y, .55), sk, .30) for q in (1, -1) for y in (4.3, 5.8)]; N = 15; nk = [ball(.28, (0, 0, 0), sk, seg=28) for _ in range(N)]; h = empty(); hb = blob([((0, 0, .02), (.23, .25, .20)), ((0, -.27, -.05), (.17, .22, .12)), ((0, -.42, -.06), (.14, .12, .095))], .018, 5, 'dhd'); hb.data.materials.append(sk); hb.parent = h; ey = mat('eyew', '#ffffff', .15, coat=1); dk = mat('pupil', '#1c0f0a', .08, coat=1); [(ball(.085, (q * .15, -.12, .15), ey, h), ball(.046, (q * .165, -.185, .155), dk, h), ball(.014, (q * .18, -.222, .175), mat('spark', '#ffffff', .2, emit=1.2), h, seg=10), ball(.016, (q * .055, -.525, -.02), dk, h, seg=10)) for q in (1, -1)]; tg = empty((0, -.42, -.10), h); ball((.07, .20, .022), (0, -.10, -.02), mat('dtg', '#ff6a8a', .4, coat=.6), tg)
    d = dot('wow', s=.62); rp = [_torus(1, .012, (0, 0, -9), mat('drp', '#c8f0ff', .2, emit=.3)) for _ in range(3)]; cam = Cam(32)
    def f(t, D):
        k = ease((t - .1) / .9); hd = Vector(lerp((.55, 2.6, 2.9), (.12, 1.25, .78), k)); a = Vector((.9, 4.1, 2.0)); c = Vector(lerp((.9, 3.5, 3.4), (.55, 2.7, 2.1), k))
        for i, o in enumerate(nk): u = i / (N - 1); o.location = a * (1 - u) ** 2 + c * 2 * u * (1 - u) + (hd + Vector((0, .12, .02))) * u * u; o.scale = (lerp(1.45, .68, u),) * 3
        h.location = hd; h.rotation_euler = (.15 + .35 * k, 0, .05); lk = max(0, math.sin((t - 1.0) * 9)) * (t > 1.0); tg.rotation_euler.x = .9 - .6 * lk; tg.location.y = -.34 - .12 * (t > .9) ; put(d, -.20, .62, pi + 2.6 * ease((t - .35) / .3) + .0, -.30 + .02 * math.sin(t * 4)); d['root'].rotation_euler.z = pi - .5 + .0 - .25 * ease((t - .3) / .2); d['body'].rotation_euler.x = -.25 * k; [arm(d, j, 2.4, .35 + .15 * math.sin(t * 20), .3) for j in (0, 1)]; blink_p(d, t, (.9,))
        for i, o in enumerate(rp): u = (t * .8 + i / 3) % 1; o.location = (-.20, .62, .0); o.scale = (.2 + .7 * u, .2 + .7 * u, .4 * (1 - u) + .01)
        cam.put(lerp((-.25, -2.3, .85), (-.15, -2.0, .80), ease(t / D)), lerp((.1, 1.5, 1.3), (.0, 1.0, .72), ease(t / D)), None, .006, t)
    return f
def s_talk():
    """We don't talk about how that ended: the boss looks into her coffee and puts it down."""
    d, b = duo('sad', 'wow'); m = mug(None, '#ff6a8a'); m.scale = (1.3,) * 3; cam = Cam(34); ck = mat('cheek', '#e2806a', .8)
    def f(t, D):
        dsit(d, t, .3); d['head'].rotation_euler.z = .55 * ease((t - .2) / .3) - .35 * ease((t - 1.9) / .3); d['body'].rotation_euler.y = .05 * math.sin(t * 3); [arm(d, i, .8, -.55, 1.1) for i in (0, 1)]; blink_p(d, t, (.9, 1.5, 2.0, 2.6)); k = ease((t - 1.5) / .8); q = pi / 2 + .62; A = Vector((.98 - .30 * math.sin(q), 1.15 + .30 * math.cos(q) - .02, 1.20)); B = Vector((.50, .72, .875)); m.location = A.lerp(B, k); arm(b, 0, .9, -.1, 1.0); arm(b, 1, lerp(1.15, 1.0, k), lerp(-.35, .05, k), lerp(1.25, .75, k)); b['head'].rotation_euler.x = -.30 * ease((t - .8) / .3) + .22 * ease((t - 2.2) / .3); blink_p(b, t, (1.1, 1.3, 2.5)); cam.put(lerp((-.35, -1.5, 1.2), (.06, -3.0, 1.45), ease((t - .5) / 1.6)), lerp((-.55, .75, .95), (.09, .9, 1.06), ease((t - .5) / 1.6)), None, .004, t)
    return f
def s_close():
    """The file slams shut; dust of 4.6 billion years."""
    b, g = bossset(); g.location = (0, .42, .85); cv = empty((-.19, 0, .035), g); o = box((.36, .46, .012), (.19, 0, .0), mat('dfold', '#f0b83a', .8, bump=.2, bump_scale=40), parent=cv, bevel=.003); text('DOT', .11, (.19, 0, .010), mat('ink', '#1a2440', .6), (0, 0, 0), cv, .002); g.scale = (1.35,) * 3; du = [nosh(ball(1, (0, 0, -9), soft('#e8d8b8', .5, .3), seg=20)) for _ in range(12)]; cam = Cam(35)
    def f(t, D):
        k = ease((t - .55) / .18); cv.rotation_euler.y = -2.6 * (1 - k); q = max(0, t - .7); arm(b, 0, .85, -.3, .9); arm(b, 1, lerp(1.7, .9, k), -.25, lerp(.6, .8, k)); b['head'].rotation_euler.x = -.18 + .16 * ease((t - 1.1) / .3); blink_p(b, t, (.72, 1.5))
        for i, o in enumerate(du): a = i / 12 * 6.28; r = .25 + .55 * (1 - math.exp(-q * 3)); o.location = (r * math.cos(a) * 1.2, .42 + r * math.sin(a) * .7, .92 + .22 * q + .05 * (i % 3)); o.scale = (.10 + .12 * q,) * 3; o.hide_render = q <= 0 or q > 1.1
        cam.put(lerp((.1, -1.7, 1.75), (.0, -1.55, 1.6), ease(t / D)), lerp((0, .6, 1.0), (0, .9, 1.14), ease((t - .8) / .8)), None, .004 + .03 * math.exp(-q * 8) * (q > 0), t * 3)
    return f
def s_over():
    """Overqualified: the drop's face falls."""
    room('#f0a860', False); frame((-.5, 2.5, 1.9), .7, .55, '#8ad0e8'); chair(0, .8, .52, yaw=pi); d = dot('sad'); put(d, 0, .78, pi, .36); plantpot(.9, 2.1, 1.3); cam = Cam(36)
    def f(t, D): k = ease((t - .5) / .6); dsit(d, t, .2); [arm(d, i, .3, .05, .5) for i in (0, 1)]; d['body'].rotation_euler.x = .14 * k; d['body'].scale = (1 + .05 * k, 1 + .05 * k, 1 - .08 * k); d['head'].rotation_euler.z = .15 * math.sin(t * 2); blink_p(d, t, (.45, 1.3)); cam.put(lerp((.05, -1.0, 1.10), (.05, -1.3, 1.18), ease(t / D)), (0, .7, .93), None, .004, t)
    return f
def tumbler(parent=None, h=.34, r=.11, fill=.8):
    """Glass of water: clear rim, blue water inside."""
    g = empty(parent=parent); w = mat('dwtr', '#5cc4f8', .05, coat=1, sss=.4, emit=.12); nosh(lathe([(0, 0), (r * .82, 0), (r, h), (r * .95, h), (r * .78, .02), (0, .02)], glass('dgl', '#f4fcff', 1.12), parent=g)); o = lathe([(0, .025), (r * .77, .025), (lerp(r * .78, r * .95, fill), h * fill), (0, h * fill)], w, parent=g); return g, o
def s_glass():
    """All we've got is a glass of water, for a kid named Sam."""
    room('#f0a860', True); deskx(0, .7, 2.2); g, w = tumbler(None, .46, .15); g.location = (-.17, .62, .81); fr = empty((.30, .74, 1.05)); fr.rotation_euler = (-.12, 0, -.22); box((.40, .03, .48), (0, 0, 0), mat('dfg', '#e8b53a', .3, .7), parent=fr, bevel=.01); box((.33, .01, .41), (0, -.016, 0), mat('dfp', '#8ad0f0', .8), parent=fr); box((.22, .012, .085), (0, -.115, -.15), mat('dpap', '#fffdf4', .9), parent=fr, bevel=.004); text('SAM', .07, (0, -.124, -.15), mat('ink', '#1a2440', .6), parent=fr); p = sam(); p['root'].parent = fr; p['root'].scale = (.30,) * 3; p['root'].location = (0, -.05, -.50); p['root'].rotation_euler.z = pi
    for o in p['legs']: o.scale = (.001,) * 3
    d = dot('wow'); sp = spot((-.3, -.6, 3.4), (.0, .65, .9), 220, '#fff0c0', .4, .1); cam = Cam(35)
    def f(t, D): k = ease((t - 2.2) / .5); put(d, -.56, 1.05, pi - .25, lerp(-.35, .36, ease((t - .9) / .4))); d['head'].rotation_euler.z = -.35; [arm(d, j, 1.3, -.2, .9) for j in (0, 1)]; blink_p(d, t, (1.6, 2.7)); arm(p, 0, 2.5, -.45, .3 + .3 * math.sin(t * 9)); blink_p(p, t, (2.9,)); cam.put(lerp((-.1, -1.5, 1.45), (-.02, -1.12, 1.28), ease(t / D)), lerp((-.05, .7, 1.08), (-.06, .7, 1.08), ease(t / D)), None, .003, t)
    return f
def s_start():
    """When can I start? The drop leaps."""
    room('#f0a860', True); chair(0, 1.35, .52, yaw=pi); d = dot('happy'); R = random.Random(2); C_ = [mat('cf%d' % i, c, .6, emit=.3) for i, c in enumerate(('#ffd23f', '#ff5a7a', '#4ae08a', '#ffffff'))]; K = [(box((.03, .006, .05), (0, 0, -9), C_[i % 4]), R.uniform(-1, 1), R.uniform(.2, 1), R.uniform(1.6, 3.2)) for i in range(36)]; cam = Cam(34)
    def f(t, D):
        q = max(0, t - .12); z = max(0, 2.6 * q - 4.4 * q * q) if q < .6 else .10 * abs(math.sin((q - .6) * 9)); put(d, 0, .65, pi, .02 + z); [arm(d, j, 2.75, .30 + .15 * math.sin(t * 18), .15) for j in (0, 1)]; [setattr(l, 'rotation_euler', (.5 * (z > .02) * (1, -1)[i], 0, 0)) for i, l in enumerate(d['legs'])]; s = .10 * math.sin(pi * min(1, t / .14)) if t < .14 else 0; d['body'].scale = (1 + s, 1 + s, 1 - 1.5 * s + .08 * min(1, z * 3))
        for o, x, y, v in K: u = max(0, t - .2); o.location = (x * u * 1.5, .5 + y * .3, .7 + v * u - 2.2 * u * u); o.rotation_euler = (t * 9 + x * 5, t * 7 + y * 4, 0); o.hide_render = u <= 0
        cam.put((.05, -1.75, .95), (0, .6, .84 + .35 * min(.38, z)), None, .004, t)
    return f
def kitchen(): room('#8ad0c0', True); plantpot(1.0, 2.2, 1.2)
def s_gulp():
    """Gulp."""
    kitchen(); p = sam('wow'); put(p, 0, .7); g, w = tumbler(None, .26, .085); cam = Cam(36)
    def f(t, D): k = ease(t / .3); [arm(p, j, 1.42 + .12 * k, .33, .80) for j in (0, 1)]; p['head'].rotation_euler.x = .18 * k; q = 1.25 + .5 * k; g.location = (0, .515 - .27 * math.sin(q), 1.10 + .03 * k - .27 * math.cos(q)); g.rotation_euler = (-q, 0, 0); w.scale.z = max(.05, 1 - 1.3 * t); w.location.z = .208 * (1 - w.scale.z) + .04 * k; blink_p(p, t, (.2, .3, .4, .5)); cam.put(lerp((.95, -.60, 1.22), (.85, -.50, 1.20), ease(t / D)), (0, .5, 1.10), None, .004, t)
    return f
def s_cta():
    """Employee of the month: the drop waves from the picture, Sam holds up the glass."""
    room('#8ad0c0', False); p = sam('happy'); g, w = tumbler(None, .22, .07, .12); box((1.06, .05, 1.26), (.38, 2.48, 2.0), mat('dfg', '#e8b53a', .3, .7), bevel=.02); box((.94, .02, 1.14), (.38, 2.45, 2.0), mat('dfp2', '#fff0c0', .8)); box((.94, .03, .24), (.38, 2.43, 1.50), mat('dbl', '#1f7ad0', .6)); text('BEST DROP', .125, (.38, 2.40, 1.50), mat('t47', '#ffffff', .4, emit=.5)); d = dot('happy', s=.72); cam = Cam(33)
    def f(t, D): put(d, .38, 2.20, pi, 1.60); d['root'].rotation_euler.z = pi + .1 * math.sin(t * 3); arm(d, 0, .4, .2, .5); arm(d, 1, 2.5, .25, .3 + .5 * math.sin(t * 9)); blink_p(d, t, (.8, 2.0)); put(p, -.34, .75, pi - .12, .03 * abs(math.sin(t * 6)) * (t < 1.2)); arm(p, 0, .1, .15, .3); hold(p, 1, g, 2.3, .35, -.45, y=.03, z=-.40); arm(p, 0, 1.0, -.25, 1.2); p['head'].rotation_euler.y = .08 * math.sin(t * 4); blink_p(p, t, (.5, 1.6)); cam.put(lerp((.0, -1.25, 1.2), (.05, -1.65, 1.3), ease(t / D)), (.04, 1.2, 1.34), None, .004, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
