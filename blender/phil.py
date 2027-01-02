"""Episode: America's Worst Weatherman Is a Groundhog.  Usage: python phil.py SHOT OUT_DIR [first] [last] [step] [--draft]
Phil faces -Y at yaw 0 (towards the camera) and stands 1.1 units tall at s = 1. People face +Y at yaw 0 (pi = towards the camera)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from kit2 import Copies
from penguin import paint, board
from tooth import glints, burst, place, hnd, fill
from trex import eyes2
from eiffel import tophat
from army import flakes
FPS = 24
SHOTS = {'worst': 2.583, 'fired': 1.333, 'hog': 1.458, 'big': 2.333, 'sunrise': 2.875, 'hats': 4.458, 'lift': 2.375, 'shadow': 1.708, 'six': 2.833, 'years': 2.75, 'right': 1.958, 'thirty': 3.042, 'coin': 3.208, 'same': 2.833, 'punch': 2.833, 'seven': 2.208, 'most': 3.125, 'stump': 0.875, 'guess': 1, 'asking': 1.917, 'cta': 4.167}
FAST = {'coin', 'six'}
# ---------- cast ----------
def hog(s=.6, old=False, tie=True):
    g = empty(name='hog'); g.scale = (s,) * 3; b = empty((0, 0, 0), g); A, B, F = (rgb(x)[:3] for x in (('#a8764a', '#7a5232', '#e8c898') if not old else ('#b0aca4', '#8a8680', '#e8e4dc'))); K = 'o' if old else 'n'; M = mat('hgm' + K, '#a8764a' if not old else '#b0aca4', .95, sheen=.7, bump=.4, bump_scale=60); D = mat('hgd' + K, '#5a3c26' if not old else '#7a766e', .9, sheen=.4); C = mat('hgc' + K, '#f0d8b0' if not old else '#f4f0e8', .95, sheen=.5)
    o = blob([((0, .02, .28), (.33, .30, .30)), ((0, .0, .52), (.27, .25, .26)), ((.17, -.06, .10), (.13, .18, .10)), ((-.17, -.06, .10), (.13, .18, .10))], .03, 6, 'hogb'); paint(o, lambda c: _mix(_mix(A, B, _ss(.05, .30, c.y)), F, _ss(-.14, -.24, c.y) * _ss(.24, .12, abs(c.x))), 'hgp' + K, .95); o.parent = b; [ball((.10, .15, .055), (q * .17, -.20, .05), D, b, seg=18) for q in (1, -1)]; ball((.10, .24, .09), (0, .40, .14), D, b, (.5, 0, 0), 20)
    h = empty((0, -.02, .74), b); ball((.27, .25, .24), (0, 0, .10), M, h, seg=32); [ball((.15, .13, .13), (q * .12, -.14, .03), C, h, seg=22) for q in (1, -1)]; ball((.13, .12, .10), (0, -.19, .08), C, h, seg=22); ball((.055, .04, .042), (0, -.305, .13), mat('hgn', '#2a1a1a', .25, coat=.8), h, seg=18); [ball((.032, .014, .055), (q * .031, -.285, -.055), mat('hmt', '#ffffff', .35, coat=.4), h, seg=12) for q in (1, -1)]; [(ball((.075, .045, .08), (q * .20, .04, .29), D, h, seg=16), ball((.045, .03, .05), (q * .20, .005, .29), mat('hge', '#e8a898', .7), h, seg=14)) for q in (1, -1)]; E = eyes2(h, .078, (.115, -.20, .185)); Br = []
    for q in (1, -1): e = empty((q * .115, -.235, .30), h); tube([(-.05, 0, 0), (0, -.01, .012), (.05, 0, 0)], .013, D if not old else C, e); Br.append((e, q))
    AR = []
    for q in (1, -1): a = empty((q * .25, -.06, .60), b); tube([(0, 0, 0), (q * .07, -.05, -.12), (q * .05, -.12, -.22)], .065, M, a, [1.1, 1, .8]); ball((.062, .06, .06), (q * .05, -.13, -.235), D, a, seg=16); AR.append((a, q))
    if tie: t = empty((0, -.245, .655), b); R_ = mat('bow', '#e8303a', .5, sheen=.4); [cyl(.062, .12, (q * .065, 0, 0), R_, .018, t, (0, -q * pi / 2, 0)) for q in (1, -1)]; ball(.030, (0, -.01, 0), R_, t, seg=14)
    return dict(root=g, b=b, h=h, eyes=E, arms=AR, brow=Br, s=s)
def hp(h, x, y, z=0, yaw=0): h['root'].location = (x, y, z); h['root'].rotation_euler = (0, 0, yaw)
def live(h, t, look=0, nod=0, tilt=0, T=(), sh=0, wide=1.0, brow=0): h['h'].rotation_euler = (nod, tilt, look); k = max([max(0, 1 - abs(t - b) / .08) for b in T] + [sh]); [setattr(e, 'scale', (wide, 1, max(.08, wide * (1 - k)))) for e in h['eyes']]; [(setattr(e, 'rotation_euler', (0, q * brow, 0)), setattr(e.location, 'z', .30 + .03 * (wide - 1) * 5)) for e, q in h['brow']]; h['b'].scale = (1, 1, 1 + .012 * math.sin(t * 4))
def harm(h, i, up=0, out=0): a, q = h['arms'][i]; a.rotation_euler = (-up, -q * out, 0)
def gent(i=0, face='happy'): p = person(skin=('#f0c6a0', '#8a5636', '#e0a882', '#f2ccb0', '#c98a62')[i % 5], hair=('#8a8a8a', '#1a1210', '#5a3a24', '#d8d4cc', '#2a1a12')[i % 5], shirt='#20243a', pants='#20243a', shoes='#101018', style='short', face=face, scale=(.98, 1.02, .95, 1.0, .97)[i % 5], head=1.28, stache=('#8a8a8a', None, '#5a3a24', None, None)[i % 5], collar='#ffffff'); lids(p); stand(p); tophat(p); b = empty((0, .125, .50), p['body']); R_ = mat('bow', '#e8303a', .5, sheen=.4); [cyl(.036, .07, (q * .04, 0, 0), R_, .010, b, (0, -q * pi / 2, 0)) for q in (1, -1)]; box((.13, .02, .26), (0, .112, .30), mat('shf', '#ffffff', .7), parent=p['body'], bevel=.01); return p
# ---------- places ----------
def bare(x, y, h=4, seed=1, par=None):
    R = random.Random(seed); g = empty((x, y, 0), par); B = mat('brb', '#4a3a3a', .95, bump=.8, bump_scale=12); tube([(0, 0, -.1), (.05, 0, h * .4), (0, 0, h)], .11, B, g, [1.3, .9, .3]); [tube([(0, 0, z), (q * l * .6, 0, z + l * .5), (q * l, R.uniform(-.2, .2), z + l * 1.0)], .045, B, g, [1.2, .8, .3]) for q, z, l in [(R.choice((1, -1)), h * (.28 + .09 * i), h * R.uniform(.14, .26)) for i in range(7)]]; return g
def stumpm(loc=(0, 0, 0), h=.72, r=.52, door=True):
    g = empty(loc); B = mat('stb', '#7a5236', .95, bump=1, bump_scale=9, vary=.3); T = mat('stt', '#e8c08a', .8); cyl(r * 1.15, h, (0, 0, h / 2), B, r, g); [ball((r * .42, r * .30, .14), (r * 1.05 * math.cos(a), r * 1.05 * math.sin(a), .05), B, g, (0, 0, a), 16) for a in (.4, 1.9, 3.3, 4.4, 5.5)]; cyl(r * .96, .03, (0, 0, h), T, parent=g); [_torus(r * k, .010, (0, 0, h + .014), mat('str', '#b8844e', .8), g) for k in (.3, .52, .75)]
    if door: D = mat('std', '#4a2e1e', .7); cyl(.19, .05, (0, -r * 1.10, h * .42), D, parent=g, rot=(pi / 2 - .08, 0, 0)); _torus(.20, .025, (0, -r * 1.12, h * .42), mat('stt', '#e8c08a', .8), g, (pi / 2 - .08, 0, 0))
    ball((r * .7, r * .45, .05), (r * .25, r * .45, h + .02), mat('snw', '#f4f8ff', .9, sheen=.3), g, seg=20); return g
def knob(k='dawn', trees=True, seed=2):
    """The snowy hill. dawn: before sunrise; day: low sun behind the camera, long shadows away from us."""
    P = dict(dawn=('#26366e', '#a86a9a', '#ffb48a', .75), day=('#3a86e0', '#9ccdf4', '#fff0dc', .85), old=('#8a7a5a', '#c8b48a', '#f0dcb0', .8), summer=('#2b7fe0', '#8ecbf6', '#f0f7ff', .9), grey=('#6a7a94', '#a4b2c4', '#dce4ec', .85))[k]; sky(*P); sun(dict(dawn=(1.15, 0, -2.5), day=(1.15, 0, -.80), old=(.9, 0, .6), summer=(.8, 0, .6), grey=(.7, 0, .5))[k], dict(dawn=1.6, day=4.6, old=3.0, summer=4.6, grey=1.4)[k], dict(dawn='#ffb088', day='#ffe8c8', old='#ffe0a8', summer='#fff0d0', grey='#e8f0ff')[k], .02); S = mat('snw', '#f4f8ff', .9, sheen=.3) if k != 'summer' else mat('bg', '#62b03c', .95, bump=.9, bump_scale=3, vary=.3); surface(lambda x, y: .10 * noise.noise(Vector((x * .5, y * .5, 2))) - .012 * max(0, y - 6) ** 1.3 - .004 * x * x, np.linspace(-26, 26, 110), np.linspace(-9, 46, 120), S, 'hill'); [ball((a, 24, c), (x, y, -4), mat('hl2' + k, '#c8d4ec' if k != 'summer' else '#8cc088', .95), seg=36) for x, y, a, c in ((-34, 80, 36, 14), (30, 86, 40, 17), (0, 100, 50, 15))]
    if trees: R = random.Random(seed); T = [Copies(bare(0, 0, 4.4, i)) for i in range(3)]; [T[i % 3].add((s * R.uniform(3.4, 12), R.uniform(6, 18), -.3), R.uniform(0, 6), R.uniform(.8, 1.3)) for i, s in enumerate((1, -1) * 9)]
from kit2 import surface
def ground(x, y): return .10 * noise.noise(Vector((x * .5, y * .5, 2)))
def snowf(F, t): [setattr(o, 'location', (x + .12 * math.sin(t * 2 + z * 3), y, (z - v * t) % 4)) for o, x, y, z, v in F]
def sunic(loc, r=.16, par=None): g = empty(loc, par); M = mat('sni', '#ffd02a', .4, emit=.8); ball((r, r * .3, r), (0, 0, 0), M, g, seg=26); [box((r * .22, r * .2, r * .5), (r * 1.55 * math.sin(a), 0, r * 1.55 * math.cos(a)), M, (0, a, 0), g, .01) for a in np.linspace(0, 2 * pi, 8, endpoint=False)]; return g
def cldic(loc, r=.16, par=None, c='#ffffff'): g = empty(loc, par); M = mat('cli' + c, c, .6, emit=.25); [ball((r * a, r * .35, r * a), (x * r, 0, z * r), M, g, seg=20) for x, z, a in ((-.8, 0, .7), (0, .25, 1.0), (.85, 0, .75))]; return g
def studio():
    """A weather studio with a big map."""
    sky(*DAY, .7); box((9, .1, 7), (0, 1.9, 3), mat('stw', '#3a4ac8', .8, emit=.08)); box((9, 8, .1), (0, -1.5, -.05), mat('stf', '#2a2e4a', .25, coat=.5)); g = empty((0, 1.1, 1.95)); box((2.7, .10, 1.9), (0, .04, 0), mat('mpf', '#ffffff', .4, coat=.4), parent=g, bevel=.04); box((2.54, .12, 1.74), (0, .02, 0), mat('mps', '#5ac0f0', .5, emit=.2), parent=g); LD = mat('mpl', '#7ad06a', .6, emit=.12); o = blob([((x, 0, z), (a, .10, b)) for x, z, a, b in ((-.75, .25, .36, .34), (-.30, .28, .42, .36), (.20, .22, .42, .36), (.62, .20, .30, .30), (-.55, -.10, .32, .28), (-.05, -.12, .42, .34), (.42, -.10, .30, .28), (.60, -.38, .10, .16), (-.05, -.42, .16, .16), (.86, .42, .16, .14))], .04, 3, 'usm'); o.data.materials.append(LD); o.scale.y = .25; o.location = (0, -.05, .05); o.parent = g
    area((1.9, -3.4, 3.2), (0, .3, 1.4), 2.4, 190, '#fff0dc'); area((-2.3, -2.6, 2.6), (0, .4, 1.3), 2.0, 80, '#d0dcff'); return g
def podium(h=.55): box((.72, .62, h), (0, 0, h / 2), mat('pdm', '#ffb03a', .5, coat=.4), bevel=.04); box((.80, .70, .05), (0, 0, h), mat('pd2', '#ffffff', .5, coat=.3), bevel=.02)
# ---------- shots ----------
def s_worst():
    """Hook: he points at a sunny map while it snows on him."""
    g = studio(); [sunic((x, -.16, z), .13, g) for x, z in ((-.72, .30), (.10, .38), (.62, .0), (-.25, -.25))]; podium(.5); h = hog(1.02); F = flakes(90, 3, ((-.62, .62), (-.35, .35), (0, 3))); cl = cldic((0, -.05, 2.62), .30, None, '#c8d0e0'); cap_ = ball((.17, .15, .05), (0, 0, .33), mat('snw', '#f4f8ff', .9), h['h'], seg=20); st = tube([(0, 0, 0), (0, 0, .75)], .014, mat('ptr', '#ffffff', .4)); cam = Cam(36)
    def f(t, D): hp(h, 0, 0, .52); live(h, t, .30 * math.sin(t * 2.2), .02, .05 * math.sin(t * 3), (.7, 1.9), 0, 1, .15); harm(h, 1, 1.9 + .12 * math.sin(t * 9), .5); harm(h, 0, .5 + .1 * math.sin(t * 5), .25); bpy.context.view_layer.update(); a = h['arms'][1][0].matrix_world @ Vector((-.05, -.13, -.24)); st.location = a; st.rotation_euler = (-.25, -.45 + .08 * math.sin(t * 9), 0); [setattr(o, 'location', (x + .05 * math.sin(t * 3 + z), y, .55 + (z - v * t) % 2.0)) for o, x, y, z, v in F]; cap_.scale = (1, 1, 1 + .5 * t / D); cl.location.x = .04 * math.sin(t * 3); cam.put(lerp((.25, -4.6, 1.75), (0, -3.9, 1.7), ease(t / D)), (0, .1, 1.62), None, .004, t)
    return f
def frame_(x, z, w=.62, h=.74, c='#ffc93a', bg='#8ad0f0', y=.9): box((w + .12, .08, h + .12), (x, y, z), mat('gf' + c, c, .35, .4, coat=.4), bevel=.03); box((w, .10, h), (x, y - .01, z), mat('fb' + bg, bg, .8, emit=.08))
def s_fired():
    """Employee of the month, every month."""
    sky(*DAY, .7); box((9, .1, 7), (0, 1.0, 3), mat('wl3', '#f0785a', .9, emit=.08)); area((1.9, -3.4, 3.4), (0, .3, 1.8), 2.4, 180, '#fff0dc'); area((-2.3, -2.6, 2.6), (0, .4, 1.6), 2.0, 70, '#ffe0e8'); pr = Copies(hog(.50)['root']); board([('EMPLOYEE', .95), ('OF THE MONTH', .80)], (1.7, .46), (0, .88, 2.95), '#2a2e5a', 0, .19, '#ffffff', '#ffc93a'); X = (-.66, 0, .66); B = ('#8ad0f0', '#ffe08a', '#b8e88a', '#e0b0f0', '#ffb0b8', '#8ae0d0'); [(frame_(x, z, .48, .60, '#ffc93a', B[(i + 3 * j) % 6]), pr.add((x, .72, z - .28), 0, 1)) for j, z in enumerate((2.22, 1.42)) for i, x in enumerate(X)]; h = hog(.78); cam = Cam(38)
    def f(t, D): hp(h, .05, -.35, -.05); live(h, t, .2 * math.sin(t * 3), -.05, 0, (.5, 1.1), .0, 1, .12); harm(h, 0, .6, -.1); harm(h, 1, .6, -.1); cam.put(lerp((.1, -4.5, 1.7), (0, -4.1, 1.72), ease(t / D)), (0, .2, 1.68), None, .003, t)
    return f
def s_hog():
    """He's a groundhog."""
    studio(); podium(.5); h = hog(1.05); cam = Cam(44)
    def f(t, D): hp(h, 0, 0, .52); k = ease((t - .15) / .2); live(h, t, .10 * math.sin(t * 2), -.02, .12 * math.sin(t * 2.4), (.8,), 0, 1 + .15 * k, .2); harm(h, 0, .5, .2); harm(h, 1, .5, .2); cam.put(lerp((.05, -3.1, 1.62), (0, -2.35, 1.55), ease(t / .5)), (0, 0, 1.38), None, .004, t)
    return f
def burrow():
    """Phil's warm room under the stump."""
    sky('#2a1a14', '#3a241a', '#4a2e20', .5); W = mat('bww2', '#a8704a', .95, bump=1, bump_scale=3, vary=.2); box((7, .2, 5), (0, 1.3, 2), W); box((7, 6, .1), (0, -1, -.05), mat('bwf', '#8a5a38', .9, bump=.6, bump_scale=4)); cyl(.95, .02, (0, -.1, .01), mat('rug3', '#c83a4a', .95, sheen=.5)); cyl(.75, .025, (0, -.1, .012), mat('rug4', '#ffc86a', .95, sheen=.5)); [tube([(x, 1.15, 3.6), (x + .2 * a, 1.1, 2.9), (x - .15 * a, 1.1, 2.4 - .1 * a)], .05, mat('rot', '#6a452c', .9), taper=[1.2, .9, .3]) for x, a in ((-1.3, 1), (-.4, -1), (.7, 1.2), (1.4, -.8))]; area((1.8, -3.0, 2.6), (0, .2, .9), 2.2, 120, '#ffd8a8'); area((-2.0, -2.4, 2.0), (0, .4, .9), 1.8, 70, '#ffb880'); expo(.35)
def s_big():
    """Today is his big day."""
    burrow(); h = hog(.92); b = board([('FEB', .62), ('2', 1.5)], (.62, .74), (.66, .98, 1.62), '#ffffff', 0, .26, '#e8303a', '#e8303a'); fr = empty((-.82, .45, 0)); fr.rotation_euler.z = .55; F = mat('bgh', '#ffc93a', .3, .6); _torus(.36, .035, (0, 0, .85), F, fr, (pi / 2, 0, 0)).scale.y = 1.35; ball((.35, .015, .47), (0, 0, .85), mat('mir', '#b8dcf4', .08, .9, coat=1), fr, seg=40); cyl(.03, .4, (0, .02, .2), F, parent=fr); cyl(.18, .03, (0, .02, .02), F, parent=fr); cam = Cam(38)
    def f(t, D): hp(h, .05, 0, 0, -.35 + .5 * ease((t - 1.3) / .25)); w = math.sin(t * 11) * (t < 1.2); harm(h, 0, 1.25 + .08 * w, -.35); harm(h, 1, 1.25 - .08 * w, -.35); live(h, t, -.25 * (t < 1.3) + .1, -.10 * (t < 1.3), .08 * w, (.6, 1.4, 1.9), 0, 1, .2 * (t > 1.3)); b.rotation_euler.y = .02 * math.sin(t * 3); cam.put(lerp((.1, -3.9, 1.25), (0, -3.4, 1.2), ease(t / D)), (-.02, .1, 1.05), None, .003, t)
    return f
def s_sunrise():
    """Before sunrise: a hill, a stump, lanterns coming."""
    knob('dawn'); stumpm((0, .6, 0), .8, .58); L = [gent(i) for i in range(4)]; LN = []
    for i, p in enumerate(L): l = empty(); cyl(.06, .14, (0, 0, -.12), mat('lng', '#ffd27a', .3, emit=5), parent=l); [cyl(.07, .02, (0, 0, z), mat('lnk', '#2a2a30', .5), parent=l) for z in (-.20, -.04)]; pt((0, 0, -.12), 14, '#ffc070', .08, l); LN.append(l)
    fill((0, -1, 1.2), 55, -4); F = flakes(60, 4); sn = ball((5, 1, 5), (7, 95, 1.5), mat('snr', '#ffe0a0', .5, emit=2.5), seg=40); cam = Cam(30)
    def f(t, D):
        for i, p in enumerate(L): s = (1, -1)[i % 2]; x0 = s * (2.6 + .7 * (i // 2)); k = ease(t / (D * 1.05)); x = lerp(x0, s * (1.0 + .55 * (i // 2)), k); y = 1.2 + .8 * (i // 2); z = walk(p, t + i * .2, 1.6, .4); place(p, x, y, (pi / 2 if s > 0 else -pi / 2) + .5 * s, z); arm(p, (0, 1)[s < 0], .9, .1, .4); LN[i].location = hnd(p, (0, 1)[s < 0], .3); LN[i].rotation_euler.y = .2 * math.sin(t * 5 + i)
        snowf(F, t); sn.location.z = -2.5 + 2.2 * t / D; cam.put(lerp((.4, -6.6, 1.6), (.1, -5.6, 1.7), ease(t / D)), (0, .6, 1.45), None, .003, t)
    return f
def ring5(y0=.6, n=5, face='happy'): L = [gent(i, face) for i in range(n)]; P = ((-1.25, .75), (1.25, .75), (-.75, 1.65), (.75, 1.65), (0, 2.0)); [place(p, x, y, pi + .35 * (-1 if x < 0 else 1) * (abs(x) > .2)) for p, (x, y) in zip(L, P)]; return L
def s_hats():
    """Men in top hats around a stump."""
    knob('dawn', seed=5); S = stumpm((0, .2, 0), .80, .55); L = ring5(); F = flakes(70, 5); b = board([('PENNSYLVANIA', 1.0)], (1.35, .26), (0, -1.0, .36), '#ffffff', 0, .155, '#2a3a6a', '#c8894a'); fill((0, -1, 1.5), 130); cam = Cam(31); G = [0]
    def f(t, D):
        for i, p in enumerate(L): p['head'].rotation_euler = (-.22 * ease((t - .5 - .15 * i) / .25), 0, .25 * math.sin(t * 1.5 + i * 2)); blink_p(p, t, (.6 + .3 * i, 2.4 + .25 * i)); u = ease((t - 2.5 - .12 * i) / .2) * (1 - ease((t - 3.4 - .1 * i) / .25)); arm(p, 0, .15 + 2.3 * u, .1 - .25 * u, .2 + 1.2 * u); arm(p, 1, .1, .08, .2)
        snowf(F, t); cam.put(lerp((1.3, -5.4, 2.5), (-.25, -4.9, 1.75), ease(t / D)), (0, .6, 1.22), None, .003, t)
    return f
def s_lift():
    """Up he comes."""
    knob('dawn', seed=6); stumpm((0, .2, 0), .80, .55); L = ring5(n=5); p = L[4]; h = hog(.66); F = flakes(60, 6); G = glints(20, '#ffe8a0', .02); fill((0, -1, 1.6), 140); cam = Cam(34)
    def f(t, D):
        place(p, 0, .95, pi); k = ease((t - .25) / .7); z = lerp(.25, 1.28, k); hp(h, 0, .28, z); [arm(p, i, .9 + .75 * k, -.12, .35) for i in (0, 1)]; p['head'].rotation_euler = (.05 + .1 * k, 0, 0); live(h, t, .2 * math.sin((t - 1) * 3) * k, .05, .05, (1.3, 2.0), 1 - ease((t - .7) / .15), 1, -.1); harm(h, 0, 1.0 + .2 * math.sin(t * 7), .6 * k); harm(h, 1, 1.0 - .2 * math.sin(t * 7), .6 * k); burst(G, (0, 0, 1.8), t, .85, 1.0, .8)
        for i, q in enumerate(L[:4]): u = ease((t - .9 - .08 * i) / .2); [arm(q, j, .1 + 2.3 * u, .08 - .6 * u, .2) for j in (0, 1)]; q['head'].rotation_euler = (0, 0, (-.4 if i % 2 else .4)); blink_p(q, t, (.5 + .2 * i,))
        snowf(F, t); cam.put(lerp((.15, -4.8, 1.6), (0, -4.2, 1.7), ease(t / D)), (0, .4, 1.55), None, .004, t)
    return f
def s_shadow():
    """His shadow."""
    knob('day', seed=7, trees=False); expo(-.25); stumpm((0, 0, 0), .55, .46, False); h = hog(.95); cam = Cam(36)
    def f(t, D): k = ease((t - .45) / .18); hp(h, 0, 0, .56, .15 + 2.5 * k * 0); live(h, t, 1.0 * k, -.16 * k, .05 * k, (.3,), 0, 1 + .22 * ease((t - .7) / .12), -.25 * k); harm(h, 0, .5 + 1.4 * ease((t - .75) / .12), .5); harm(h, 1, .5 + 1.4 * ease((t - .75) / .12), .5); h['root'].location.z += .10 * math.sin(pi * min(1, max(0, (t - .75) / .25))); cam.put(lerp((.5, -4.6, 2.9), (.45, -4.2, 2.7), ease(t / D)), (.55, .45, .80), None, .004, t)
    return f
def s_six():
    """Six more weeks of winter."""
    knob('grey', seed=8); stumpm((0, .1, 0), .6, .5); h = hog(.80); F = flakes(150, 7, ((-2, 2), (-1.6, 3), (0, 4))); C = []
    for i in range(6): g = board([('%d' % (i + 1), 1.0)], (.34, .34), (0, 0, -9), '#ffffff', 0, .25, '#2a7ad8', '#8ac8ff'); C.append(g)
    drift = [ball((1.2, .8, .5), (x, y, -.5), mat('snw', '#f4f8ff', .9, sheen=.3), seg=30) for x, y in ((-.9, -.5), (.9, -.45), (0, -.7))]; fill((0, -1.2, 1.4), 120); cam = Cam(34)
    def f(t, D):
        hp(h, 0, .0, .62); s = .03 * math.sin(t * 50); h['root'].location.x = s * .5; live(h, t, s * 2, .08, 0, (.9, 2.0), .25, 1, -.25); harm(h, 0, .9, -.55); harm(h, 1, .9, -.55)
        for i, g in enumerate(C): u = t - .35 - .28 * i; k = ease(u / .15); g.location = (-.50 + .50 * (i % 3), -.1, 2.62 - .48 * (i // 3)) if u > 0 else (0, 0, -9); g.scale = (max(.01, k * (1 + .2 * math.exp(-max(0, u - .1) * 9))),) * 3
        [setattr(o, 'location', (x + .6 * math.sin(t * 2 + z) - .8 * (t % 1) * 0, y, (z - 2.2 * v * t) % 4)) for o, x, y, z, v in F]; [setattr(o.location, 'z', -.5 + .40 * ease(t / D)) for o in drift]; cam.put(lerp((.15, -4.9, 1.6), (0, -4.4, 1.62), ease(t / D)), (0, 0, 1.48), None, .006, t)
    return f
def oldphoto(): expo(.0)
def s_years():
    """Since the eighteen eighties."""
    knob('old', seed=9); stumpm((0, .2, 0), .78, .52); L = ring5(n=5, face='neutral' if 0 else 'happy'); h = hog(.62); b = board([('1887', 1.0)], (.72, .30), (0, -.62, .45), '#3a2a1a', 0, .22, '#ffe8b8', '#a8743a'); tb = empty((1.05, -1.3, 0)); K = mat('cmk', '#2a1a12', .6); [tube([(0, 0, 1.0), (.3 * math.cos(a), .3 * math.sin(a), 0)], .02, mat('cb', '#8a5a34', .7), tb) for a in (.5, 2.6, 4.7)]; box((.32, .36, .30), (0, 0, 1.15), K, parent=tb, bevel=.02); cyl(.08, .14, (0, .24, 1.15), mat('bgh', '#ffc93a', .3, .6), parent=tb, rot=(pi / 2, 0, 0)); fl = pt((.7, -1.0, 1.9), 0, '#ffffff', .2); fill((0, -1, 1.5), 100); cam = Cam(33)
    def f(t, D): e = math.exp(-max(0, t - 1.0) * 9) * (t > 1.0); fl.data.energy = 900 * e if hasattr(fl, 'data') else 0; expo(.1 + 1.0 * e); hp(h, 0, .2, .80); live(h, t, 0, -.02, .04, (1.08, 1.9), 0, 1, .15); harm(h, 0, .4, .1); harm(h, 1, .4, .1); [blink_p(p, t, (1.08, 1.8 + .1 * i)) for i, p in enumerate(L)]; cam.put(lerp((.1, -5.1, 1.5), (0, -4.7, 1.5), ease(t / D)), (.05, .6, 1.28), None, .002, t)
    return f
def s_right():
    """How often is he right?"""
    studio(); podium(.5); h = hog(1.0); cam = Cam(40); Q = [text('?', .34, (0, 0, -9), mat('qst', '#ffe04a', .4, emit=1.2), (pi / 2, 0, 0), None, .02) for _ in range(3)]
    def f(t, D): hp(h, 0, 0, .52); live(h, t, .55 * math.sin(t * 3.2), -.02, 0, (.5, 1.2), 0, 1, -.15); harm(h, 0, 1.5, -.45); harm(h, 1, 1.5, -.45); [setattr(o, 'location', ((-.58, 0, .58)[i], -.1, (2.05, 2.28, 2.05)[i] + .04 * math.sin(t * 5 + i)) if t > .15 + .2 * i else (0, 0, -9)) for i, o in enumerate(Q)]; cam.put(lerp((.1, -3.9, 1.65), (0, -3.5, 1.62), ease(t / D)), (0, 0, 1.55), None, .003, t)
    return f
def s_thirty():
    """Thirty-five percent: a wall of twenty forecasts, seven right."""
    studio(); g = empty((0, .75, 2.0)); box((1.9, .10, 1.62), (0, .06, 0), mat('tbk', '#1a2048', .6), parent=g, bevel=.04); OK = mat('okk', '#4af08a', .4, emit=.9); NO = mat('nok', '#ff4a4a', .4, emit=.6); R = random.Random(8); good = {1, 4, 6, 9, 13, 16, 18}; T = []
    for i in range(20):
        q = empty((-.72 + .36 * (i % 5), -.04, .56 - .37 * (i // 5)), g); box((.30, .03, .30), (0, .02, 0), mat('tcl2', '#ffffff', .7), parent=q, bevel=.015)
        if i in good: tube([(-.08, -.02, .0), (-.02, -.02, -.07), (.10, -.02, .09)], .022, OK, q)
        else: [tube([(-.08, -.02, -.08 * k), (.08, -.02, .08 * k)], .022, NO, q) for k in (1, -1)]
        T.append(q)
    h = hog(.72); cam = Cam(36)
    def f(t, D): [setattr(q, 'scale', (max(.001, ease((t - .12 - .07 * i) / .10)),) * 3) for i, q in enumerate(T)]; k = ease((t - 1.9) / .25); hp(h, .0, -.35, .0); live(h, t, .35 * math.sin(t * 2) * (1 - k), .22 * (1 - k) + .0, .12 * k, (1.2, 2.3, 3.0), 0, 1, -.2 * k); harm(h, 0, .5 + .5 * k, .2 + .7 * k); harm(h, 1, .5 + .5 * k, .2 + .7 * k); cam.put(lerp((.1, -4.9, 1.6), (0, -4.3, 1.58), ease(t / D)), (0, .2, 1.56), None, .003, t)
    return f
def s_coin():
    """A coin beats him."""
    knob('day', seed=10); stumpm((.48, .2, 0), .6, .44); h = hog(.72); c = empty(); Y = mat('cng', '#ffc83a', .22, .85, coat=.4); cyl(.34, .06, (0, 0, 0), Y, parent=c, rot=(pi / 2, 0, 0)); [_torus(.29, .018, (0, y, 0), mat('cn2', '#e8a01e', .3, .7), c, (pi / 2, 0, 0)) for y in (.033, -.033)]; sunic((0, -.045, 0), .11, c); q = cldic((0, .045, -.02), .11, c, '#3a7ae8'); q.rotation_euler.z = pi; tr = empty((-.55, -.1, 0)); box((.70, .5, .5), (0, 0, .25), mat('pdm', '#ffb03a', .5, coat=.4), parent=tr, bevel=.04); tp = empty((-.55, -.1, 1.52)); [(box((.16, .10, .12), (x * .30, 0, 0), Y, parent=tp),) for x in ()]; M = board([('50%', 1.0)], (.58, .22), (-.55, -.38, .26), '#ffffff', 0, .17, '#1a8a4a', '#ffffff'); N = board([('35%', 1.0)], (.58, .22), (.50, -.50, .26), '#ffffff', 0, .17, '#e8303a', '#ffffff'); G = glints(16, '#ffe14a', .025); fill((0, -1, 1.4), 90); cam = Cam(34)
    def f(t, D): u = min(1, t / 1.25); z = .86 + 4 * 1.25 * u * (1 - u); c.location = (-.55, -.05, z); c.rotation_euler.x = 2 * pi * 4 * u; l = math.exp(-max(0, t - 1.25) * 7) * (t > 1.25); c.rotation_euler.y = .15 * math.sin(t * 30) * l; burst(G, (-.55, -.15, 1.0), t, 1.27, .7, .6); hp(h, .48, .15, .61); w = ease((t - 1.3) / .2); live(h, t, -.45, lerp(.35 * math.sin(pi * u), -.02, w), .0, (1.6, 2.1), .0, 1 + .1 * (1 - w), -.28 * w); harm(h, 0, .5, .1); harm(h, 1, .5, .1); cam.put(lerp((.1, -5.0, 1.55), (0, -4.5, 1.5), ease(t / D)), (0, 0, 1.38), None, .003, t)
    return f
def s_same():
    """Portraits through the years, one groundhog."""
    sky(*DAY, .7); box((9, .1, 8), (0, 1.0, 3), mat('wl4', '#2f8a7a', .9, emit=.08)); [box((.05, .02, 8), (-3 + .45 * i, .94, 3), mat('wl5', '#3aa08e', .9)) for i in range(14)]; area((1.9, -3.4, 3.6), (0, .3, 2.0), 2.4, 190, '#fff0dc'); area((-2.3, -2.6, 2.6), (0, .4, 1.8), 2.0, 70, '#e0f0ff'); Y = ((-.50, 2.86, '1887', '#d8b88a'), (.50, 2.86, '1929', '#c8c8d0'), (-.50, 1.66, '1975', '#ffb05a'), (.50, 1.66, 'TODAY', '#8ad0f0')); H = []
    for i, (x, z, y, c) in enumerate(Y):
        frame_(x, z, .78, .92, '#ffc93a', c); h = hog(.62); hp(h, x, .66, z - .44); H.append(h); board([(y, 1.0)], (.46, .14), (x, .70, z - .54), '#ffffff', 0, .11, '#3a2a1a', '#ffc93a'); hd = h['h']
        if i == 0: K = mat('tht', '#1c1f2c', .4, sheen=.5); cyl(.17, .24, (0, .02, .42), K, .18, hd); cyl(.28, .02, (0, .02, .31), K, parent=hd); cyl(.172, .05, (0, .02, .335), mat('bow', '#e8303a', .5, sheen=.4), parent=hd)
        if i == 1: K = mat('flc', '#8a7a6a', .9, sheen=.4); ball((.27, .27, .11), (0, .0, .36), K, hd); ball((.19, .15, .025), (0, -.24, .325), K, hd)
        if i == 2: ball((.33, .28, .25), (0, .07, .25), mat('afr', '#4a2a1a', .95, bump=1, bump_scale=30), hd); ball((.17, .03, .16), (0, .0, .0), mat('zz0', '#000000', .5), None).location = (0, 0, -9); K = mat('sgl2', '#ffb03a', .1, coat=1); [_torus(.10, .014, (q * .115, -.275, .19), K, hd, (pi / 2, 0, 0)) for q in (1, -1)]
    cam = Cam(36)
    def f(t, D): [live(h, t, .12 * math.sin(t * 2.0), -.02, .10 * math.sin(t * 2.5), (.8, 2.1, 2.9), 0, 1, .12) for h in H]; cam.put(lerp((.05, -4.2, 2.3), (0, -3.9, 2.22), ease(t / D)), (0, .6, 2.14), None, .002, t)
    return f
def punchbowl(loc, lit=True): g = empty(loc); GL = mat('pbg', '#e8f4ff', .05, coat=1); GL.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .30; lathe([(.10, 0), (.05, .06), (.20, .12), (.34, .30), (.35, .36)], GL, parent=g); P = mat('pnc', '#ff4a8a', .15, coat=.8, emit=.5); lathe([(0, .09), (.17, .12), (.31, .28), (0, .28)], P, parent=g); [cyl(.05, .012, (x, y, .29), mat('org', '#ffa82a', .4), parent=g) for x, y in ((.12, -.08), (-.14, .05), (.02, .15))]; return g
def s_punch():
    """Every summer, a secret punch."""
    knob('summer', seed=11, trees=False); from kit2 import forest; forest([(-6, 14, 0), (7, 16, 0), (-10, 20, 0), (11, 22, 0), (4, 24, 0)], 5); W = mat('tbr', '#d89a5a', .6, bump=.25, bump_scale=6, coat=.2); box((1.7, .8, .07), (.05, -.1, .62), W, bevel=.02); [box((.08, .08, .6), (.05 + x, -.1 + y, .3), W) for x in (.7, -.7) for y in (.28, -.28)]; b = punchbowl((.34, -.12, .655)); h = hog(.95); K = mat('sgl', '#14161c', .08, coat=1); [ball((.092, .03, .070), (q * .115, -.275, .19), K, h['h'], seg=20) for q in (1, -1)]; box((.06, .02, .02), (0, -.30, .20), K, parent=h['h']); st = tube([(0, 0, 0), (.20, 0, .02), (.40, 0, -.25)], .016, mat('stw2', '#ffffff', .5)); sg = board([('SECRET', 1.0)], (.60, .17), (.34, -.53, .52), '#ffffff', 0, .125, '#8a3ae0', '#ffc93a'); B = [ball(.02, (0, 0, -9), mat('pnb', '#ff9ac0', .2, coat=1, emit=.4), seg=10) for _ in range(8)]; fill((0, -1, 1.4), 95); cam = Cam(38)
    def f(t, D): hp(h, -.36, .55, .02, .25); s = 1 if .4 < t < 1.7 else 0; live(h, t, .40, -.18 - .03 * math.sin(t * 14) * s, 0, (), 0, 1, .2); harm(h, 0, 1.0, -.1); harm(h, 1, .4, .15); st.location = (-.16, .22, 1.02); st.rotation_euler = (0, 0, -.5); [setattr(o, 'location', (.34 + .2 * math.sin(i * 2.3), -.12 + .15 * math.cos(i * 1.9), .96 + .5 * ((t * .9 + i / 8) % 1))) for i, o in enumerate(B)]; cam.put(lerp((.15, -3.7, 1.5), (.02, -3.2, 1.4), ease(t / D)), (.02, .1, 1.05), None, .003, t)
    return f
def s_seven():
    """Plus seven years."""
    knob('summer', seed=12, trees=False); stumpm((0, .1, 0), .5, .5); h = hog(.95); G = glints(40, '#ffe14a', .028); T = text('+7', .55, (0, 0, -9), mat('pl7', '#ffe04a', .3, emit=1.2), (pi / 2, 0, 0), None, .03); HL = [nosh(_torus(.5, .018, (0, 0, -9), mat('hlo', '#ffe88a', .4, emit=2))) for _ in range(3)]; fill((0, -1, 1.3), 110); cam = Cam(36)
    def f(t, D): j = .28 * math.sin(pi * min(1, max(0, (t - .35) / .5))); hp(h, 0, 0, .52 + j, 2 * pi * ease((t - .35) / .5)); live(h, t, 0, .03, .08 * math.sin(t * 8), (1.3,), 0, 1.1, .25); k = ease((t - .3) / .2); harm(h, 0, .5 + 1.9 * k, .5 * k); harm(h, 1, .5 + 1.9 * k, .5 * k); burst(G, (0, -.2, 1.2), t, .5, 1.5, 1.1); u = ease((t - .5) / .15); T.location = (0, -.1, 2.10 + .05 * math.sin(t * 5)); T.scale = (max(.001, u * (1 + .3 * math.exp(-max(0, t - .62) * 9))),) * 3; [setattr(o, 'location', (0, 0, .55 + 1.3 * ((t * 1.1 + i / 3) % 1)) if t > .3 else (0, 0, -9)) for i, o in enumerate(HL)]; cam.put(lerp((.1, -4.4, 1.55), (0, -4.0, 1.5), ease(t / D)), (0, 0, 1.42), None, .004, t)
    return f
def s_most():
    """Fourteen is very old."""
    burrow(); h = hog(.92, True); sp = mat('sgo', '#c8a03a', .3, .6); [_torus(.088, .010, (q * .112, -.285, .185), sp, h['h'], (pi / 2, 0, 0)) for q in (1, -1)]; ck = empty((.55, -.35, 0)); cyl(.05, .5, (0, 0, .25), mat('cb', '#8a5a34', .7), parent=ck); cyl(.36, .05, (0, 0, .52), mat('cb', '#8a5a34', .7), parent=ck); cyl(.27, .20, (0, 0, .645), mat('cke', '#ffd8e4', .6), parent=ck); _torus(.265, .03, (0, 0, .745), mat('ckf', '#ffffff', .5), ck); [cyl(.28, .03, (0, 0, .60), mat('ckj', '#e8507a', .5), parent=ck)]; t1 = text('14', .30, (0, -.02, .86), mat('ckn', '#3a7ae8', .4, emit=.5), (pi / 2, 0, 0), ck, .025); FL = [ball((.018, .018, .035), (x, -.02, 1.14), mat('flm', '#ffc040', .4, emit=6), ck, seg=12) for x in (-.09, .09)]; cn = tube([(0, 0, 0), (0, 0, .60), (.05, -.02, .68), (.12, -.04, .64)], .022, mat('cnw', '#6a4026', .5, coat=.3)); hl = pt((.55, -.5, 1.15), 10, '#ffc070', .1); cam = Cam(38)
    def f(t, D): hp(h, -.25, .15, 0, .2); s = .02 * math.sin(t * 22); live(h, t, .35, -.12 + .04 * math.sin(t * 2), s, (.7, 1.5, 2.6), .25, 1, -.1); harm(h, 1, .8 + s, .05); harm(h, 0, .5, .1); cn.location = (-.60 + s, -.10, 0); cn.rotation_euler = (0, .05 * math.sin(t * 2), pi); [setattr(o, 'scale', (1, 1, 1 + .25 * math.sin(t * 17 + i * 2))) for i, o in enumerate(FL)]; cam.put(lerp((.15, -3.9, 1.25), (.05, -3.4, 1.15), ease(t / D)), (.05, .0, .92), None, .003, t)
    return f
def s_stump():
    """Same stump."""
    knob('dawn', seed=13); stumpm((0, .1, 0), .85, .62); F = flakes(60, 9); fill((0, -1, .9), 90); cam = Cam(38)
    def f(t, D): snowf(F, t); cam.put(lerp((.3, -3.6, 1.35), (0, -3.1, 1.2), ease(t / D)), (0, .1, .85), None, .003, t)
    return f
def s_guess():
    """Same guess."""
    knob('grey', seed=14); stumpm((0, .1, 0), .6, .52); h = hog(.92); b = board([('MORE', .9), ('WINTER', 1.0)], (.72, .42), (0, 0, 0), '#ffffff', 0, .17, '#2a7ad8', '#8ac8ff'); F = flakes(60, 8); fill((0, -1, 1.3), 110); cam = Cam(38)
    def f(t, D): hp(h, 0, .05, .62); k = ease((t - .05) / .15); live(h, t, .0, -.02, 0, (.7,), .35, 1, 0); [harm(h, i, 1.1, -.1) for i in (0, 1)]; b.location = (0, -.42, lerp(.6, 1.02, k)); b.rotation_euler.y = .03 * math.sin(t * 8); snowf(F, t); cam.put(lerp((.1, -3.9, 1.5), (0, -3.5, 1.45), ease(t / D)), (0, 0, 1.28), None, .003, t)
    return f
def s_asking():
    """And we all keep asking: microphones."""
    knob('dawn', seed=15); stumpm((0, .1, 0), .6, .52); h = hog(.92); F = flakes(60, 10); M = []; C = ('#e8303a', '#3a7ae8', '#ffc93a', '#4ad07a', '#ff8a3a', '#a06af0', '#ffffff')
    for i in range(7): g = empty(); cyl(.030, .40, (0, 0, -.20), mat('mck2', '#20242a', .4, coat=.4), .024, g); ball((.062, .062, .078), (0, 0, .05), mat('mcg', '#4a5058', .6, .5, bump=.6, bump_scale=120), g, seg=18); box((.11, .11, .09), (0, 0, -.07), mat('mcc' + C[i], C[i], .5), parent=g, bevel=.01); M.append(g)
    fl = [pt((x, -2.2, 2.0), 0, '#ffffff', .15) for x in (-1.2, 1.2)]; fill((0, -1, 1.4), 110); cam = Cam(38)
    def f(t, D):
        hp(h, 0, .05, .62); live(h, t, .45 * math.sin(t * 4), .0, 0, (.5, 1.3), 0, 1.12, -.12); harm(h, 0, .6, .2); harm(h, 1, .6, .2)
        for i, g in enumerate(M): a = -1.15 + 2.3 * i / 6; k = ease((t - .05 - .06 * i) / .2); r = lerp(1.5, .62, k); g.location = (r * math.sin(a) * 1.05, -r * math.cos(a) * .9 - .05, 1.0 + .06 * (i % 2) + .02 * math.sin(t * 8 + i)); g.rotation_euler = (-.9 * math.cos(a), -.9 * math.sin(a), 0)
        for i, l in enumerate(fl): l.data.energy = 420 * max([math.exp(-max(0, t - x) * 16) * (t > x) for x in ((.3, 1.1, 1.55), (.65, .9, 1.4))[i]])
        snowf(F, t); cam.put(lerp((.1, -4.0, 1.55), (0, -3.5, 1.5), ease(t / D)), (0, 0, 1.28), None, .004, t)
    return f
def s_cta():
    """A forecast for you."""
    g = studio(); [sunic((x, -.16, z), .13, g) for x, z in ((-.72, .30), (.62, .35))]; podium(.5); h = hog(1.02); F = flakes(80, 11, ((-.62, .62), (-.35, .35), (0, 3))); cl = cldic((0, -.05, 2.62), .30, None, '#c8d0e0'); u = empty(); tube([(0, 0, 0), (0, 0, 1.15)], .016, mat('ptr', '#ffffff', .4), u); lathe([(0, 1.18), (.30, 1.08), (.52, .88), (.50, .88), (.29, 1.05), (0, 1.15)], mat('umb2', '#ff4a8a', .5, coat=.3), parent=u, seg=10); cam = Cam(36)
    def f(t, D): hp(h, 0, 0, .52); k = ease((t - .5) / .25); live(h, t, .15 * math.sin(t * 2), .02, .08 * math.sin(t * 3), (.8, 2.0, 2.9), 0, 1, .2); harm(h, 1, 1.35, .1); w = .2 * math.sin(t * 10); harm(h, 0, lerp(.5, 2.3, k), lerp(.2, .55, k) + w * k); bpy.context.view_layer.update(); a = h['arms'][1][0].matrix_world @ Vector((-.05, -.13, -.24)); u.location = a + Vector((0, 0, -.1)); u.scale = (max(.05, k), max(.05, k), 1); u.rotation_euler = (0, .28, 0); [setattr(o, 'location', (x + .05 * math.sin(t * 3 + z), y - .2, .55 + (z - v * t) % 2.0)) for o, x, y, z, v in F]; cl.location.x = .04 * math.sin(t * 3); cam.put(lerp((.2, -4.5, 1.75), (0, -4.0, 1.7), ease(t / D)), (0, .1, 1.62), None, .003, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
