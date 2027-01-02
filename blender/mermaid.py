"""Episode: A Mermaid Moved to the Dead Sea. Big Mistake.  Usage: python mermaid.py SHOT OUT_DIR [first] [last] [step] [--draft]
Floaters hang on a wrapper at the hip: put(m, x, y, z, lean, yaw). lean 0 = upright, pi / 2 = flat on the back. yaw pi faces the camera;
yaw -pi / 2 with a lean puts the head on the left of the picture. The water is solid at z = 0, so whatever is under it is hidden."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit3 import *
from kit3 import _ss, _mix, _torus
from kit2 import Copies, water_mat
from penguin import board
from bees import bloom, strawhat
from tooth import glints, burst, hnd, fill
from trex import eyes2
import octopus
FPS = 24
SHOTS = {'stuck': 3.5, 'cant': 2.208, 'ad': 2.375, 'tired': 2.083, 'sharks': 0.833, 'noise': 0.833, 'sees': 1.167, 'poster': 2.167, 'why': 1.875, 'dead': 1.083, 'dive': 1.042, 'bloop': 2.083, 'salt': 2.833, 'dense': 4.167, 'splash': 1.917, 'rock': 2.5, 'nofish': 1.625, 'fishno': 2.25, 'tourist': 2.875, 'first': 1.083, 'lies': 1.083, 'sky': 2.708, 'page': 2.25, 'cta': 3.292}
FAST = {'stuck', 'dive', 'bloop', 'splash', 'rock', 'noise'}
# ---------- cast ----------
def wrap(p, s): w = empty(name='hip'); p['root'].parent = w; p['root'].location = (0, 0, -.86 * s); p['w'] = w; p['s'] = s; return p
def put(p, x, y, z, lean=0, yaw=pi, roll=0): p['w'].location = (x, y, z); p['w'].rotation_euler = (lean, roll, yaw)
def coral(face='happy', s=.95):
    """Mermaid with coral hair, a purple top and a teal tail of five joints."""
    p = person(skin='#c98a62', hair='#ff5a6a', shirt='#8a4ae0', pants='#1fb0a8', shoes='#1fb0a8', style='long', face=face, scale=s, head=1.36); lids(p); stand(p); [setattr(o, 'hide_render', True) for l in p['legs'] for o in l.children_recursive]; b = p['body']; T = mat('tlm', '#17b0a6', .28, .25, coat=.8, bump=.5, bump_scale=34, vary=.15); F = mat('tlf', '#5ae0d0', .3, coat=.6, emit=.1); belt = [o for o in b.children if o.active_material and o.active_material.name.startswith('belt')]; [setattr(o, 'hide_render', True) for o in belt]; _torus(.158, .020, (0, 0, .03), mat('tlb', '#ffd23a', .3, .5, coat=.5), b).scale = (1, .72, 1); J = []; q = b
    for i, (r, l) in enumerate(((.165, .22), (.145, .22), (.115, .20), (.085, .18), (.058, .14))): j = empty((0, 0, 0 if i == 0 else -L0), q); blob_ = ball((r, r * .82, r * .9), (0, 0, 0), T, j, seg=26); tube([(0, 0, .02), (0, 0, -l)], r, T, j, [1.0, (.145, .115, .085, .058, .04)[i] / r]).scale.y = .84; J.append(j); q = j; L0 = l
    f = empty((0, 0, -.12), q); [ball((.085, .022, .20), (k * .10, 0, -.13), F, f, (0, k * .75, 0), 22) for k in (1, -1)]; p['tail'] = J; p['fin'] = f; h = p['head']; [bloom(.055, c, parent=h, loc=(x, .10, z), face=(-pi / 2 + .5, 0, 0), petals=5) for x, z, c in ((.12, .30, '#ffffff'), (.155, .25, '#ffd23a'))]; return wrap(p, s)
def tail(p, t, a=.25, f=1.2, curl=0): [setattr(j, 'rotation_euler', (curl / 5 + a * math.sin(2 * pi * f * t - i * .8) * (.35 + .25 * i), 0, 0)) for i, j in enumerate(p['tail'])]; p['fin'].rotation_euler.x = a * 1.3 * math.sin(2 * pi * f * t - 4)
def paper(head='SPORTS', par=None):
    """Open newspaper; the outside faces -Y."""
    g = empty(parent=par); W = mat('nwp', '#f8f4e8', .9, emit=.05); K = mat('nwk', '#2a2a30', .8); L = mat('nwl', '#b8b4a8', .9)
    for q in (1, -1): h = empty(parent=g); h.rotation_euler.z = q * .28; box((.34, .008, .50), (q * .17, 0, 0), W, parent=h); [box((.28, .004, .012), (q * .17, -.006, .06 - .05 * i), L, parent=h) for i in range(6)]; (q < 0) and text(head, .070, (-.17, -.007, .15), K, (pi / 2, 0, 0), h, .002); (q > 0) and box((.26, .004, .11), (.17, -.006, .155), mat('nwi', '#8ab8d8', .8), parent=h)
    return g
def tourist(s=.98):
    p = person(skin='#f0b898', hair='#d8d4cc', shirt='#ff7a3a', pants='#3a6ad8', shoes='#f0b898', style='short', face='happy', scale=s, sleeves=False, stache='#d8d4cc', head=1.28); lids(p); stand(p); strawhat(p); K = mat('sgl', '#14161c', .08, coat=1); h = p['head']; [ball((.055, .018, .042), (q * .062, .172, .158), K, h, seg=20) for q in (1, -1)]; box((.05, .012, .012), (0, .182, .168), K, parent=h); return wrap(p, s)
def fsh(col, s=.12): return octopus.fish(col, s)
# ---------- places ----------
def dead(far=True, pillars=True):
    """Calm turquoise water, white salt, tan hills."""
    sky('#2f86dc', '#8ccdf2', '#fff0d8', .9); sun((.85, 0, .65), 4.6, '#fff0d4', .015); m, mp = water_mat('#1fb0c0', 1.1, .35, .12, .10, 'dsw'); box((300, 260, .1), (0, 110, -.05), m); S = mat('slt', '#ffffff', .9, bump=.7, bump_scale=9, emit=.06); H = mat('dhl', '#d8a878', .95, bump=.5, bump_scale=.25, vary=.15)
    if far: R = random.Random(2); box((160, 5, .5), (0, 36, .0), S); [ball((R.uniform(9, 16), 7, R.uniform(4, 8)), (-50 + 11 * i, 52 + 5 * (i % 2), 0), H, seg=36) for i in range(10)]
    if pillars:
        R = random.Random(4); P = []
        for x, y, k in ((-2.6, 6, 1.0), (3.0, 8, 1.3), (-4.6, 12, 1.5), (1.7, 15, 1.2)): [ball((.5 * k * R.uniform(.7, 1.2), .5 * k, .22 * k), (x + R.uniform(-.3, .3) * k, y + R.uniform(-.2, .2), .14 * k * i), S, seg=20) for i in range(3)]
    return mp
def shore(y=1.1): S = mat('slt', '#ffffff', .9, bump=.7, bump_scale=9, emit=.06); return ball((7, 3.4, .28), (0, y + 2.4, .0), S, seg=60)
def rings(n=3): M = soft('#ffffff', .55, .4); return [nosh(_torus(1, .035, (0, 0, -9), M)) for _ in range(n)]
def ring_(R_, t, x, y, t0=0, s=1.0, f=.7):
    for i, o in enumerate(R_): u = ((t - t0) * f + i / len(R_)) % 1; on = t > t0; o.location = (x, y, .004) if on else (0, 0, -9); k = s * (.35 + .9 * u); o.scale = (k, k, max(.02, .25 * (1 - u)))
def drops(n=44, seed=1): R = random.Random(seed); M = mat('drp', '#c8f4ff', .05, coat=1, emit=.5); return [(nosh(ball(R.uniform(.018, .05), (0, 0, -9), M, seg=10)), R.uniform(0, 2 * pi), R.uniform(.3, 1), R.uniform(.6, 1)) for _ in range(n)]
def splash_(S, t, t0, c, s=1.0):
    for o, a, r, v in S: u = t - t0; z = v * 3.6 * math.sqrt(s) * u - 4.9 * u * u; o.location = (c[0] + math.cos(a) * r * s * u * 1.4 + .15 * s * math.cos(a), c[1] + math.sin(a) * r * s * u * 1.4, z) if u > 0 and z > 0 else (0, 0, -9)
def reefset(): from zoe import reef, bubbles; return reef(), bubbles
def fk(p, t, look=0, nod=0, tilt=0, T=()): p['head'].rotation_euler = (nod, tilt, look); blink_p(p, t, T)
def bob(t, a=.03, f=.6): return a * math.sin(2 * pi * f * t)
# ---------- shots ----------
def s_stuck():
    """Hook: a tail thrashes, then she shoots back out."""
    dead(); p = coral('sad'); R_ = rings(); S = drops(50, 1); S2 = drops(50, 2); fill((0, -1, .8), 90); cam = Cam(33)
    def f(t, D):
        u = t % 1.6
        if u < .85: k = ease(u / .12); put(p, .05 * math.sin(t * 30), 0, .10 - .10 * k, pi - .12 + .10 * math.sin(t * 22), pi); tail(p, t, .55, 3.2); [arm(p, i, 2.8, .1, .1) for i in (0, 1)]; c = .05
        else: v = u - .85; z = .30 + 2.0 * v - 3.6 * v * v; z = max(z, .12 + .05 * math.exp(-v * 4) * math.sin(v * 20)); put(p, 0, 0, z, .10 * math.sin(v * 14), pi); tail(p, t, .15, 1.5, .5); k = ease(v / .2); [arm(p, i, lerp(2.6, 1.1, k), -.6 * (1 - k) + .5 * k, .5) for i in (0, 1)]; fk(p, t, .2 * math.sin(t * 20) * math.exp(-v * 4), -.05, 0, (.95, 2.6))
        splash_(S, u, .0, (0, 0), .8); splash_(S2, u, .85, (0, 0), 1.2); ring_(R_, t, 0, 0, 0, 1.0, 1.2); cam.put(lerp((.3, -4.6, 1.25), (.05, -4.0, 1.15), ease(t / D)), (0, 0, .95), None, .010, t)
    return f
def s_cant():
    """Pushing down with both hands does nothing."""
    dead(); p = coral('sad'); R_ = rings(); S = drops(26, 3); S2 = drops(26, 4); fill((0, -1, .9), 90); cam = Cam(40)
    def f(t, D): u = (t % .75) / .75; d = ease(u / .35) * (1 - ease((u - .45) / .25)); put(p, 0, 0, .10 - .10 * d + .10 * math.exp(-max(0, u - .6) * 8) * (u > .6), .06, pi); tail(p, t, .2, 1.4, .8); [arm(p, i, .75 - .35 * d, .45, .5) for i in (0, 1)]; fk(p, t, .0, -.10 - .18 * d + .3 * ease((t - 1.9) / .2), .1 * math.sin(t * 8), (.7, 1.5, 2.1)); splash_(S, t % .75, .26, (.35, -.1), .35); splash_(S2, t % .75, .26, (-.35, -.1), .35); ring_(R_, t, 0, 0, 0, .8, 1.3); cam.put(lerp((.15, -3.1, 1.15), (0, -2.7, 1.1), ease(t / D)), (0, 0, .72), None, .005, t)
    return f
def s_ad():
    """The flyer, and her face."""
    dead(); p = coral('sad'); R_ = rings(); fill((0, -1, .9), 90); b = board([('PRIVATE SEA', .8), ('PEACEFUL', 1.0)], (.62, .34), (0, 0, 0), '#ffffff', 0, .085, '#1f8fb0', '#ffd23a'); cam = Cam(44)
    def f(t, D): put(p, 0, 0, .10 + bob(t), .05, pi); tail(p, t, .12, .8, .8); [arm(p, i, 1.05, -.10, .7) for i in (0, 1)]; h = (hnd(p, 0) + hnd(p, 1)) / 2; b.location = (h.x, h.y - .07, h.z - .04); b.rotation_euler = (-.1, .02 * math.sin(t * 3), 0); k = ease((t - .7) / .2); fk(p, t, 0, -.25 * (1 - k), .0, (.75, 1.3)); ring_(R_, t, 0, 0, 0, .8, .5); cam.put(lerp((.05, -2.7, 1.05), (0, -2.35, 1.02), ease(t / D)), (0, 0, .76), None, .003, t)
    return f
def s_tired():
    """Home in the reef, and had enough."""
    B, bub = reefset(); p = coral('sad'); F = [fsh(c, .15) for c in ('#ffb03a', '#ff6ab0', '#ffe04a', '#8a6aff', '#ff7a3a', '#4ae0b0')]; fill((0, -1.2, 1.2), 110); cam = Cam(36)
    def f(t, D):
        put(p, 0, .3, 1.02 + bob(t, .03), .08, pi); tail(p, t, .22, .9); arm(p, 0, 1.45, -.45, 1.9); arm(p, 1, .3, .15, .4); fk(p, t, .1, -.22 + .04 * math.sin(t * 3), .22, (.5, 1.2))
        for i, q in enumerate(F): a = t * (1.5 + .1 * i) + i * 1.05; fp = (1.05 * math.cos(a), .3 + .75 * math.sin(a), 1.35 + .14 * (i % 3) + .05 * math.sin(t * 5 + i)); fput(q, fp, a)
        bub(B, t); cam.put(lerp((.15, -3.9, 1.35), (0, -3.4, 1.4), ease(t / D)), (0, .2, 1.22), None, .004, t)
    return f
def fput(q, loc, a): r = q['root'] if isinstance(q, dict) else q; r.location = loc; r.rotation_euler = (0, 0, a + FISH0)
FISH0 = pi / 2
def shark(s=1.0):
    g = empty(name='shk'); g.scale = (s,) * 3; M = mat('shm', '#6a8aa8', .5, coat=.4, bump=.15, bump_scale=20); W = mat('shw', '#f4f8fa', .5, coat=.3); o = blob([((0, 0, 0), (.36, .75, .36)), ((0, -.62, -.02), (.28, .42, .26)), ((0, .8, .02), (.18, .5, .18)), ((0, 1.3, .04), (.08, .3, .09))], .04, 6, 'shb'); o.data.materials.append(M); o.parent = g; ball((.27, .68, .24), (0, -.32, -.14), W, g, seg=30); ball((.05, .24, .30), (0, .05, .40), M, g, (-.5, 0, 0), 20); [ball((.40, .16, .04), (q * .42, .0, -.14), M, g, (0, q * .45, q * .3), 20) for q in (1, -1)]; [ball((.035, .14, .30), (0, 1.55, q * .22 + .05), M, g, (q * -.5, 0, 0), 18) for q in (1, -1)]; ball((.19, .10, .075), (0, -.90, -.13), mat('amouth', '#4a1020', .5), g, seg=24); T = mat('tooth', '#fffbea', .3); [cyl(.026, .07, (x, -.975 + abs(x) * .28, -.085), T, 0, g, (pi, 0, 0), ) for x in np.linspace(-.13, .13, 6)]; E = eyes2(g, .075, (.20, -.72, .14)); return g, E
def s_sharks():
    """Sharks."""
    B, bub = reefset(); p = coral('wow'); g, E = shark(1.15); fill((0, -1.2, 1.4), 120); cam = Cam(32)
    def f(t, D): put(p, -.10, -.35, .98 + bob(t), .05, pi - .1); tail(p, t, .3, 1.6); [arm(p, i, .9, .2, 1.5) for i in (0, 1)]; fk(p, t, .5 * ease(t / .25), 0, 0, (.3,)); g.location = (lerp(.9, .42, ease(t / .6)), lerp(2.0, .75, ease(t / .6)), 1.95 + bob(t, .03, 1)); g.rotation_euler = (.10, .06 * math.sin(t * 8), -.25 + .06 * math.sin(t * 9)); bub(B, t); cam.put(lerp((.1, -3.9, 1.5), (.05, -3.6, 1.5), ease(t / D)), (.08, .2, 1.45), None, .010, t)
    return f
def crab(s=.5, col='#ff5a3a'):
    g = empty(name='crb'); g.scale = (s,) * 3; M = mat('crb' + col, col, .4, coat=.6); ball((.42, .30, .26), (0, 0, .36), M, g, seg=30); E = eyes2(g, .11, (.15, -.16, .66), .2); [cyl(.03, .16, (q * .15, -.12, .55), M, parent=g) for q in (1, -1)]; tube([(-.10, -.285, .33), (0, -.31, .28), (.10, -.285, .33)], .018, mat('bmo', '#3a1a10', .7), g); [tube([(q * .32, .05 - .1 * i, .30), (q * .55, .02 - .1 * i, .28), (q * .60, -.10 * i, .02)], .035, M, g, [1, .9, .5]) for q in (1, -1) for i in range(3)]; A = []
    for q in (1, -1): a = empty((q * .38, -.12, .42), g); tube([(0, 0, 0), (q * .16, -.10, .08)], .05, M, a); ball((.13, .09, .11), (q * .24, -.16, .14), M, a, seg=20); ball((.05, .05, .09), (q * .30, -.20, .26), M, a, (0, q * .4, 0), 14); cyl(.014, .46, (q * .14, -.30, .18), mat('stk2', '#f0d8a0', .7), parent=a, rot=(1.2, 0, q * .5)); A.append((a, q))
    return g, A, E
def note(s=.12, c='#ffffff'): g = empty(); M = mat('nte' + c, c, .4, emit=1.1); nosh(ball((.5 * s, .2 * s, .4 * s), (0, 0, 0), M, g, seg=16)); nosh(box((.12 * s, .1 * s, 1.6 * s), (.42 * s, 0, .8 * s), M, parent=g)); nosh(box((.6 * s, .1 * s, .22 * s), (.68 * s, 0, 1.5 * s), M, (0, .4, 0), g)); return g
def s_noise():
    """The neighbours drum."""
    B, bub = reefset(); p = coral('sad'); C = [crab(.62), crab(.55, '#ffa03a')]; DR = mat('drm', '#3a7ae8', .4, coat=.5); SK = mat('drs', '#ffffff', .6); [(cyl(.20, .24, (x, -.95, .15), DR, parent=None), cyl(.205, .03, (x, -.95, .28), SK)) for x in (-.55, .50)]; N = [note(.13, c) for c in ('#ffffff', '#ffe04a', '#ff8ab8', '#ffffff')]; C[0][0].location = (-.55, -.55, .0); C[1][0].location = (.50, -.55, .0); fill((0, -1.2, 1.2), 115); cam = Cam(34)
    def f(t, D):
        put(p, 0, .55, 1.12 + bob(t), .05, pi); tail(p, t, .15, 1); [arm(p, i, 2.35, -.02, 2.0) for i in (0, 1)]; fk(p, t, .12 * math.sin(t * 20), -.1, 0, (.25, .7))
        for k, (g, A, E) in enumerate(C): g.location.z = .05 * abs(math.sin(t * 14 + k)); [setattr(a, 'rotation_euler', (.55 * math.sin(t * 28 + q * 1.5 + k), 0, 0)) for a, q in A]
        for i, o in enumerate(N): u = (t * 1.1 + i * .25) % 1; o.location = ((-.9, .8, -.65, 1.0)[i] + .08 * math.sin(t * 9 + i), -.4, .8 + 1.5 * u); o.rotation_euler.y = .25 * math.sin(t * 8 + i)
        bub(B, t); cam.put((.05, -4.0, 1.3), (0, 0, 1.15), None, .014, t)
    return f
def rockp(): R = mat('rks', '#7a6a8a', .9, bump=.8, bump_scale=5, vary=.2); return ball((.75, .45, 1.2), (.62, 1.1, .7), R, seg=36)
def flyer(s=1.0): return board([('PRIVATE SEA', .92), ('NO NEIGHBORS', .80), ('VERY PEACEFUL', .76)], (.92 * s, .80 * s), (0, 0, 0), '#fff4d8', 0, .135 * s, '#1a5a8a', '#ffb03a')
def s_sees():
    """Then she sees it."""
    B, bub = reefset(); rockp(); b = flyer(.92); b.location = (.48, .58, 1.35); b.rotation_euler = (0, .05, 0); p = coral('wow'); G = glints(12); fill((0, -1.2, 1.3), 115); cam = Cam(36)
    def f(t, D): x = lerp(-1.5, -.42, ease(t / .6)); put(p, x, .05, 1.0 + bob(t), .05, pi + .45 * 1); tail(p, t, .35, 1.8); k = ease((t - .5) / .2); [arm(p, i, .6 + .7 * k, .1, 1.0) for i in (0, 1)]; fk(p, t, .45, .05, 0, (.45, .95)); burst(G, (.48, .4, 1.4), t, .6, .8, .6); bub(B, t); cam.put(lerp((.1, -3.9, 1.35), (.05, -3.5, 1.38), ease(t / D)), (.05, .2, 1.22), None, .004, t)
    return f
def s_poster():
    """The advertisement."""
    B, bub = reefset(); rockp(); b = flyer(1.15); b.location = (0, -.1, 1.36); W = mat('tlx', '#ffffff', .5); p = coral('happy'); fill((0, -1.6, 1.4), 105); cam = Cam(42)
    def f(t, D): b.rotation_euler = (0, .025 * math.sin(t * 3), 0); k = ease((t - .9) / .35); put(p, .42, .25, lerp(1.05, 1.38, k), .05, pi - .1); tail(p, t, .15, 1); [arm(p, i, 1.0, .1, .9) for i in (0, 1)]; fk(p, t, -.25, -.28, .12, (1.5,)); bub(B, t); cam.put(lerp((.1, -3.3, 1.5), (.02, -2.9, 1.52), ease(t / D)), (.02, 0, 1.52), None, .003, t)
    return f
def case_(par=None): g = empty(parent=par); M = mat('csm', '#e85a3a', .5, coat=.3); box((.46, .18, .32), (0, 0, -.20), M, parent=g, bevel=.03); tube([(-.07, 0, -.03), (-.06, 0, .02), (.06, 0, .02), (.07, 0, -.03)], .012, mat('csh', '#5a3020', .6), g); [box((.03, .19, .33), (x, 0, -.20), mat('csb', '#ffd23a', .5), parent=g) for x in (-.13, .13)]; return g
def s_why():
    """She doesn't ask why; she has packed."""
    B, bub = reefset(); p = coral('happy'); c = case_(); C, A, E = crab(.6); C.location = (-.75, -.2, 0); F = [fsh(x, .15) for x in ('#ffb03a', '#ff6ab0', '#8a6aff')]; fill((0, -1.2, 1.2), 110); cam = Cam(34)
    def f(t, D): x = lerp(-.45, 1.1, ease(t / D) ** 1.2); put(p, x, .2, 1.1 + .5 * ease(t / D) + bob(t), -.5, -pi / 2 - .6); tail(p, t, .45, 2.0); arm(p, 1, .25, .15, .2); arm(p, 0, .8, .1, .4); h = hnd(p, 1, .32); c.location = h; c.rotation_euler = (0, .15 * math.sin(t * 6), -.5); fk(p, t, .2, .2, 0, (.6,)); [fput(q, (-.95 + .5 * i, .9, .9 + .3 * i + .04 * math.sin(t * 5 + i)), pi) for i, q in enumerate(F)]; [setattr(a, 'rotation_euler', (0, q * .5 * math.sin(t * 9), 0)) for a, q in A]; bub(B, t); cam.put(lerp((-.1, -4.0, 1.3), (.1, -3.8, 1.4), ease(t / D)), (.1, .2, 1.25), None, .005, t)
    return f
def s_dead():
    """The Dead Sea."""
    dead(); shore(-5.0); b = board([('DEAD SEA', 1.0)], (1.25, .32), (-.55, -1.6, 1.02), '#ffffff', .06, .25, '#1f6a90', '#d8a06a'); W = mat('psw', '#d8a06a', .8); [cyl(.04, 1.0, (-.55 + x, -1.56, .48), W) for x in (.42, -.42)]; p = coral('happy'); c = case_(); c.location = (.55, -2.1, .62); fill((0, -3, 1.2), 95); R_ = rings(); cam = Cam(30)
    def f(t, D): put(p, .62, -.1, .12 + bob(t), .0, pi); tail(p, t, .1, 1, .8); [arm(p, i, 2.4, -.5 + .1 * math.sin(t * 9 + i), .2) for i in (0, 1)]; fk(p, t, .15 * math.sin(t * 3), .05, 0, (.8,)); ring_(R_, t, .62, -.1, 0, .8, .7); cam.put(lerp((.5, -6.3, 2.3), (.2, -5.1, 2.0), ease(t / D)), (.05, 0, .95), None, .004, t)
    return f
def s_dive():
    """She dives in."""
    dead(); Rk = mat('slt', '#ffffff', .9, bump=.7, bump_scale=9, emit=.06); [ball((.62 - .06 * i, .5, .26), (-1.0, .3, .2 * i), Rk, seg=24) for i in range(5)]; p = coral('happy'); S = drops(56, 5); R_ = rings(); fill((0, -1, 1.0), 95); cam = Cam(32)
    def f(t, D): u = max(0, min(1, (t - .2) / .62)); x = lerp(-.85, .40, u); z = lerp(1.50, .35, u) + 1.15 * 4 * u * (1 - u) * .8; a = lerp(.0, 2.75, ease(u)); put(p, x, .1, z if u < 1 else max(-.9, .35 - 4.5 * (t - .82)), -a, -pi / 2 - .35); tail(p, t, .25, 1.5, -.5); k = ease((t - .1) / .2); [arm(p, i, lerp(.6, 2.95, k), .05, .1) for i in (0, 1)]; fk(p, t, .25, .1, 0, ()); splash_(S, t, .80, (.5, .1), 1.3); ring_(R_, t, .5, .1, .82, 1.2, 1.2); cam.put(lerp((.1, -5.0, 1.5), (.05, -4.7, 1.4), ease(t / D)), (-.1, .1, 1.35), None, .006, t)
    return f
def s_bloop():
    """Bloop."""
    dead(); p = coral('wow'); S = drops(60, 6); R_ = rings(); fill((0, -1, 1.0), 95); cam = Cam(34)
    def f(t, D): u = t - .30; z = -1.6 if u < 0 else max(-.9 + 5.2 * u - 5.6 * u * u, .10 + .10 * math.exp(-max(0, u - .7) * 3.5) * math.sin((u - .7) * 13)); put(p, 0, 0, z, .05 + .10 * math.sin(t * 7) * math.exp(-max(0, u - .7) * 2), pi + .15 * math.sin(t * 5) * (t < 1.2)); tail(p, t, .2, 1.5, .6); k = ease((u - .6) / .25); [arm(p, i, lerp(2.7, .7, k), lerp(-.3, .7, k), lerp(.1, .7, k)) for i in (0, 1)]; fk(p, t, .5 * math.sin((t - 1.3) * 8) * (1.3 < t < 1.72), .0, 0, (1.1, 1.7)); splash_(S, t, .32, (0, 0), 1.2); ring_(R_, t, 0, 0, .3, 1.0, 1.1); cam.put(lerp((.15, -4.4, 1.2), (.0, -3.5, 1.1), ease(t / D)), (0, 0, lerp(1.15, .80, ease((t - .8) / .5))), None, .006, t)
    return f
def glassb(w=.9, d=.7, h=1.15, lv=.9, col='#2ab8d8', al=.38):
    """Glass tank with see-through water. Origin on the table."""
    g = empty(); G = mat('tkf', '#ffffff', .3, coat=.6); W = mat('tkw' + col, col, .1, coat=.5, emit=.12); W.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = al; nosh(box((w - .04, d - .04, lv), (0, 0, lv / 2 + .02), W, parent=g)); [box((.035, .035, h), (x * w / 2, y * d / 2, h / 2), G, parent=g) for x in (1, -1) for y in (1, -1)]; [box((w + .035, .035, .035), (0, y * d / 2, z), G, parent=g) for y in (1, -1) for z in (.02, h)]; [box((.035, d, .035), (x * w / 2, 0, z), G, parent=g) for x in (1, -1) for z in (.02, h)]; return g
def table_(y=0, w=2.3): W = mat('cb2', '#d89a5a', .6, bump=.25, bump_scale=6, coat=.3); box((w, .95, .08), (0, y, .70), W, bevel=.02); [box((.09, .09, .7), (x, y + k, .35), W) for x in (w / 2 - .12, .12 - w / 2) for k in (.36, -.36)]; return .74
def s_salt():
    """One scoop against nine."""
    dead(); shore(-4.6); shore(-1.5); z0 = table_(); S = mat('slc', '#ffffff', .35, coat=.5, emit=.12); K = mat('sle', '#a8dcf0', .4); Cb = []
    def cube(x, y, z, d): g = empty((x, y, z)); box((.20, .20, .20), (0, 0, .10), S, parent=g, bevel=.025); Cb.append((g, d))
    cube(-.56, 0, z0, .1); [cube(.50 + dx, dy, z0 + .205 * k, .55 + .15 * i) for i, (dx, dy, k) in enumerate(((-.22, .05, 0), (0, -.02, 0), (.22, .05, 0), (-.22, .05, 1), (0, -.02, 1), (.22, .05, 1), (-.22, .05, 2), (0, -.02, 2), (.22, .05, 2)))]; board([('OCEAN', 1.0)], (.72, .17), (-.56, -.50, .62), '#ffffff', 0, .125, '#1f6a90', '#4ab8e0'); board([('DEAD SEA', 1.0)], (.86, .17), (.50, -.50, .62), '#ffffff', 0, .125, '#1f6a90', '#ffb03a'); p = coral('wow'); put(p, -.02, .95, .98, 0, pi); fill((0, -1.6, 1.3), 95); cam = Cam(32)
    def f(t, D): tail(p, t, .1, 1); k = ease((t - .5) / 1.4); fk(p, t, .25 * k * 1.5 - .15, -.28 + .2 * k, 0, (.6, 1.9)); [arm(p, i, .9 + .5 * ease((t - 1.9) / .2), .1, 1.2) for i in (0, 1)]; [(setattr(g, 'scale', (max(.001, ease((t - d) / .08)),) * 3), setattr(g, 'rotation_euler', (0, 0, .1 * math.sin(i * 7)))) for i, (g, d) in enumerate(Cb)]; cam.put(lerp((.1, -3.9, 1.6), (.02, -3.5, 1.55), ease(t / D)), (0, .1, 1.22), None, .004, t)
    return f
def s_dense():
    """Ocean: down she goes. Dead Sea: up she stays."""
    dead(); shore(-4.6); shore(-1.5); z0 = table_(0, 2.4); A = glassb(.98, .8, 1.35, 1.10, '#2a7ad8', .34); B = glassb(.98, .8, 1.35, 1.10, '#2ad0c8', .34); A.location = (-.56, 0, z0); B.location = (.56, 0, z0); a = coral('happy', .46); b = coral('wow', .46); board([('OCEAN', 1.0)], (.72, .17), (-.56, -.52, .60), '#ffffff', 0, .125, '#1f6a90', '#4ab8e0'); board([('DEAD SEA', 1.0)], (.86, .17), (.56, -.52, .60), '#ffffff', 0, .125, '#1f6a90', '#ffb03a'); M = mat('bb3', '#e8fbff', .05, coat=1, emit=.5); BB = [(nosh(ball(.012 + .006 * (i % 3), (0, 0, -9), M, seg=8)), i * .37 % 1, (i * .61 % 1 - .5) * .6) for i in range(12)]; G = mat('slg', '#ffffff', .6, emit=.5); R = random.Random(3); [box((.018,) * 3, (.56 + R.uniform(-.44, .44), R.uniform(-.33, .33), z0 + R.uniform(.05, 1.08)), G, (R.random() * 3, R.random() * 3, 0)) for _ in range(90)]; UP = mat('arw', '#ffe04a', .4, emit=.9); AR = []
    for x in (.24, .88): g = empty(); cyl(.022, .20, (0, 0, .0), UP, parent=g); cyl(.06, .11, (0, 0, .15), UP, .0, g); AR.append((g, x))
    fill((0, -1.6, 1.3), 85); cam = Cam(30)
    def f(t, D):
        k = ease((t - .25) / 1.1); put(a, -.56, 0, z0 + lerp(1.18, .42, k) + bob(t, .015), .05, pi); tail(a, t, .4, 1.6); [arm(a, i, .9 + .4 * math.sin(t * 6 + 3 * i), .5, .4) for i in (0, 1)]; fk(a, t, .1, .1, 0, (1.2,)); u = t - 1.3; z = 1.20 - (.30 * math.exp(-max(0, u) * 3.2) * math.sin(max(0, u) * 9) if u > 0 else 0); put(b, .56, 0, z0 + z, .15 * math.sin(t * 2), pi); tail(b, t, .25, 1.5, .9); [arm(b, i, 1.0, .5, .5) for i in (0, 1)]; fk(b, t, -.1, .05, 0, (2.1, 2.8))
        for o, ph, x in BB: q = (t * .8 + ph) % 1; o.location = (-.56 + x, -.1, z0 + .2 + .85 * q) if t > .5 else (0, 0, -9)
        for g, x in AR: q = (t * 1.1 + x) % 1; g.location = (x, -.15, z0 + .15 + .45 * q) if t > 1.5 else (0, 0, -9); g.scale = (math.sin(pi * q) + .01,) * 3
        cam.put(lerp((.1, -4.2, 1.65), (.02, -3.7, 1.6), ease(t / D)), (0, 0, 1.38), None, .003, t)
    return f
def s_splash():
    """A bigger splash. Bloop."""
    dead(); Rk = mat('slt', '#ffffff', .9, bump=.7, bump_scale=9, emit=.06); [ball((.95 - .05 * i, .75, .34), (-1.5 + .03 * i, .9, .30 * i), Rk, seg=24) for i in range(11)]; p = coral('happy'); S = drops(80, 7); S2 = drops(50, 8); R_ = rings(); fill((0, -1, 1.4), 120); cam = Cam(28)
    def f(t, D):
        t *= 1.25
        if t < 1.28: u = max(0, min(1, (t - .25) / 1.0)); x = lerp(-1.1, .15, ease(u * 1.2)); z = 3.75 + 1.7 * u - 5.1 * u * u; put(p, x, .2, z, -.35 - 5.6 * ease(u), -pi / 2 - .5); tail(p, t, .15, 2, 2.6); [arm(p, i, 1.4, .1, .8) for i in (0, 1)]
        else: v = t - 1.75; z = -1.6 if v < 0 else max(-.9 + 4.6 * v - 5.2 * v * v, .10 + .08 * math.exp(-max(0, v - .6) * 3.5) * math.sin((v - .6) * 13)); put(p, .15, .2, z, .05, pi); tail(p, t, .2, 1.5, .6); k = ease((v - .5) / .2); [arm(p, i, lerp(2.7, .6, k), lerp(-.3, .3, k), .5) for i in (0, 1)]
        fk(p, t, 0, 0, 0, (2.5,)); splash_(S, t, 1.24, (.15, .2), 2.6); splash_(S2, t, 1.77, (.15, .2), 1.0); ring_(R_, t, .15, .2, 1.25, 1.6, 1.0); k = ease((t - 1.5) / .5); cam.put(lerp((.3, -6.2, 2.1), (.15, -4.6, 1.4), k), (lerp(-.25, .1, k), .2, lerp(2.15, .95, k)), None, .006 + .05 * math.exp(-max(0, t - 1.25) * 6) * (t > 1.25), t)
    return f
def s_rock():
    """A rock. Bloop."""
    dead(); p = coral('happy'); R0 = mat('rk1', '#7a7468', .95, bump=1, bump_scale=6, vary=.3); r = ball((.25, .20, .20), (0, 0, -9), R0, seg=24); S = drops(50, 9); S2 = drops(60, 10); R_ = rings(); M = mat('bb3', '#e8fbff', .05, coat=1, emit=.5); BB = [nosh(ball(.03 + .012 * (i % 3), (0, 0, -9), M, seg=10)) for i in range(7)]; fill((0, -1, 1.0), 95); cam = Cam(36)
    def f(t, D):
        k = ease((t - .55) / .35)
        if t < 1.45: z = .12 - 1.75 * k; put(p, 0, 0, z, .05, pi); [arm(p, i, 1.15, -.22, .7) for i in (0, 1)]; h = (hnd(p, 0) + hnd(p, 1)) / 2; r.location = (h.x, h.y - .08, h.z - .20); fk(p, t, 0, -.12, 0, (.4,))
        else: v = t - 1.45; r.location = (0, 0, -9); z = max(-1.2 + 5.6 * v - 5.6 * v * v, .10 + .10 * math.exp(-max(0, v - .7) * 3.5) * math.sin((v - .7) * 13)); put(p, 0, 0, z, .05, pi); q = ease((v - .5) / .2); [arm(p, i, lerp(2.7, .9, q), lerp(-.3, -.15, q), lerp(.1, 1.5, q)) for i in (0, 1)]; fk(p, t, 0, .0, .12 * q, (2.2,))
        tail(p, t, .2, 1.5, .6); splash_(S, t, .62, (0, 0), .7); splash_(S2, t, 1.47, (0, 0), 1.3); ring_(R_, t, 0, 0, 0, .9, 1.0); [setattr(o, 'location', (.12 * math.sin(i * 2.4), .1 * math.cos(i * 2), .01 + .05 * ((t * 4 + i * .3) % 1)) if .85 < t < 1.45 else (0, 0, -9)) for i, o in enumerate(BB)]; cam.put(lerp((.15, -4.2, 1.25), (.0, -3.7, 1.15), ease(t / D)), (0, 0, .95), None, .005, t)
    return f
def s_nofish():
    """Hello? Nobody."""
    dead(); p = coral('sad'); R_ = rings(); fill((0, -1, .9), 95); cam = Cam(40); Q = [text('?', .22 + .04 * i, (0, 0, -9), mat('qst', '#ffffff', .4, emit=1.2), (pi / 2, 0, 0), None, .012) for i in range(2)]
    def f(t, D): put(p, 0, 0, .10 + bob(t), .0, pi + .2); p['body'].rotation_euler.x = -.25; tail(p, t, .1, 1, .6); arm(p, 1, 1.9, -.25, 1.9); arm(p, 0, .7 + .15 * math.sin(t * 9) * (t < 1), .35, .4); fk(p, t, .6 * math.sin(t * 2.6 + .4), -.18, 0, (.6, 1.4)); ring_(R_, t, .3, -.25, 0, .6, 1.0); [setattr(o, 'location', ((.50, -.58)[i], 0, 1.35 + .1 * i + .03 * math.sin(t * 5 + i)) if t > .5 + .3 * i else (0, 0, -9)) for i, o in enumerate(Q)]; cam.put(lerp((.1, -3.3, 1.2), (0, -2.9, 1.15), ease(t / D)), (0, 0, .80), None, .003, t)
    return f
def s_fishno():
    """A fish in a bowl says no."""
    dead(); shore(-4.6); shore(-1.5); z0 = table_(0, 1.5); gl = mat('bwl', '#dff4ff', .03, coat=1); gl.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .07; lathe([(.14, .0), (.32, .10), (.40, .30), (.34, .50), (.25, .58), (.27, .60)], gl, (0, 0, z0)); W = mat('bww', '#3aa8e8', .1, coat=.5, emit=.1); W.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .16; nosh(lathe([(0, .02), (.13, .02), (.31, .11), (.385, .30), (.345, .44), (0, .44)], W, (0, 0, z0))); R = random.Random(2); [ball(.025, (R.uniform(-.14, .14), R.uniform(-.12, .12), z0 + .04), mat('pb%d' % (i % 3), ('#ff8ab8', '#ffd23a', '#ffffff')[i % 3], .5), seg=10) for i in range(30)]; b = board([('NO THANKS', 1.0)], (.84, .20), (0, -.50, z0 + .02), '#ffffff', 0, .135, '#e8303a', '#ffc93a'); fg = empty(); O = mat('gfm', '#ff8a1e', .35, coat=.6); F2 = mat('gff', '#ffb04a', .4, coat=.4); ball((.17, .15, .14), (0, 0, 0), O, fg, seg=30); E = eyes2(fg, .055, (.075, -.105, .05)); tube([(-.05, -.143, -.045), (0, -.15, -.03), (.05, -.143, -.045)], .009, mat('bmo', '#3a1a10', .7), fg); tl = empty((0, .12, 0), fg); [ball((.02, .10, .07), (0, .08, q * .05), F2, tl, (q * .5, 0, 0), 16) for q in (1, -1)]; fn = [empty((q * .15, 0, -.02), fg) for q in (1, -1)]; [ball((.07, .03, .045), (q * .05, 0, 0), F2, e, seg=14) for q, e in zip((1, -1), fn)]; ball((.02, .07, .05), (0, .0, .15), F2, fg, seg=14); p = coral('sad'); put(p, .95, 2.9, .32, 0, pi + .3); fill((0, -1.6, 1.3), 95); cam = Cam(46)
    def f(t, D): fg.location = (0, .0, z0 + .27 + .02 * math.sin(t * 4)); fg.rotation_euler = (0, 0, .55 * math.sin(t * 9) * (.25 < t < 1.5)); tl.rotation_euler.z = .5 * math.sin(t * 14); [setattr(e, 'rotation_euler', (0, .5 * math.sin(t * 12 + i), 0)) for i, e in enumerate(fn)]; [setattr(e, 'scale', (1, 1, .1 if abs(t - 1.62) < .07 else 1)) for e in E]; arm(p, 0, .3, .1, .3); arm(p, 1, .3, .1, .3); tail(p, t, .1, 1, .6); fk(p, t, -.2, -.1, 0, (1,)); cam.put(lerp((.12, -2.9, 1.35), (.03, -2.5, 1.28), ease(t / D)), (0, 0, 1.10), None, .003, t)
    return f
def tset(tx=.45, lean=1.12):
    dead(); p = tourist(); n = paper('NEWS'); return p, n
def tfloat(p, n, t, x, y, yaw=-pi / 2 - .55, lean=1.05, low=0, look=0):
    put(p, x, y, .06 + bob(t, .02, .5), lean, yaw); [setattr(l, 'rotation_euler', (.55 + .05 * math.sin(t * 3 + i), 0, 0)) for i, l in enumerate(p['legs'])]; [setattr(k, 'rotation_euler', (-.25, 0, 0)) for k in p['knees']]; [arm(p, i, 1.15 - .25 * low, -.02, .75) for i in (0, 1)]; h = (hnd(p, 0) + hnd(p, 1)) / 2; f_ = Vector((-math.sin(yaw), math.cos(yaw), 0)); n.location = h + f_ * .11 + Vector((0, 0, .10 - .10 * low)); n.rotation_euler = (-.55, 0, yaw + pi); p['head'].rotation_euler = (-.42 + .15 * low, 0, look)
def s_tourist():
    """A tourist drifts past."""
    p, n = tset(); c = coral('wow'); R_ = rings(); R2 = rings(2); fill((0, -1, 1), 105); cam = Cam(33)
    def f(t, D): x = lerp(-1.9, -.10, ease(t / D) ** .8); tfloat(p, n, t, x, -.55); put(c, .28, 1.15, .10 + bob(t), .05, pi); tail(c, t, .1, 1, .8); [arm(c, i, .5, .4, .6) for i in (0, 1)]; fk(c, t, lerp(-.75, -.1, ease(t / D)), -.05, 0, (.8, 1.7)); ring_(R_, t, x + .2, -.55, 0, 1.0, .5); ring_(R2, t, .28, 1.15, 0, .7, .5); cam.put(lerp((.1, -5.0, 1.5), (.0, -4.5, 1.4), ease(t / D)), (.02, 0, .82), None, .003, t)
    return f
def s_first():
    """First time?"""
    p, n = tset(); R_ = rings(); fill((0, -1.4, 1), 100); cam = Cam(44)
    def f(t, D): k = ease(t / .25); tfloat(p, n, t, .25, 0, -pi / 2 - .9, .95, k, -.25 * k); n.location.z -= .10 * k; p['head'].rotation_euler.x = -.30 + .08 * k + .05 * math.sin(t * 12) * (t < .8); ring_(R_, t, .4, 0, 0, 1.0, .5); cam.put(lerp((.1, -3.0, 1.15), (.05, -2.7, 1.1), ease(t / D)), (.0, 0, .62), None, .003, t)
    return f
def lie(c, t, x, y, yaw=-pi / 2 - .5, lean=1.2, look=0): put(c, x, y, .07 + bob(t, .02, .5), lean, yaw); [setattr(j, 'rotation_euler', (.20 + .05 * math.sin(t * 2.5 - i * .7), 0, 0)) for i, j in enumerate(c['tail'])]; c['fin'].rotation_euler.x = .2 * math.sin(t * 2.5 - 3); c['head'].rotation_euler = (-.15, 0, look)
def s_lies():
    """She lies back."""
    dead(); c = coral('happy'); R_ = rings(); fill((0, -1, .9), 105); cam = Cam(36)
    def f(t, D): k = ease((t - .15) / .7); lie(c, t, lerp(0, -.10, k), 0, lerp(-pi, -pi / 2 - .5, k), lerp(.1, 1.25, k)); q = ease((t - .8) / .3); arm(c, 0, lerp(.5, 2.75, q), lerp(.3, -.25, q), lerp(.5, 1.9, q)); arm(c, 1, lerp(.5, 2.75, q), lerp(.3, -.25, q), lerp(.5, 1.9, q)); blink_p(c, t, (.6, 1.5)); ring_(R_, t, .1, 0, 0, 1.0, .6); cam.put(lerp((.1, -4.0, 1.5), (0, -3.6, 1.35), ease(t / D)), (.02, 0, .62), None, .003, t)
    return f
def s_sky():
    """From above, with clouds on the water."""
    dead(False, False); c = coral('happy'); R_ = []; fill((0, -.5, 2.0), 130, -1.5); cam = Cam(36); M = soft('#ffffff', .30, .4); BD = [(tube([(-.13, 0, .03), (-.05, 0, .0), (0, 0, -.02), (.05, 0, .0), (.13, 0, .03)], .012, mat('brd2', '#ffffff', .6)), i) for i in range(0)]
    def f(t, D):
        put(c, 0, .25, .02 + bob(t, .015), pi / 2 - .06, pi + .25 + .18 * t / D); [setattr(j, 'rotation_euler', (.02 + .06 * math.sin(t * 2.5 - i * .7), 0, 0)) for i, j in enumerate(c['tail'])]; c['head'].rotation_euler = (.0, 0, .1 * math.sin(t)); arm(c, 0, 2.7, -.35, 1.6); arm(c, 1, 2.7, -.35, 1.6); blink_p(c, t, (.7, 1.6)); ring_(R_, t, 0, .2, 0, 1.3, .35); [setattr(o, 'location', (-1.3 + .9 * t + .26 * i, -.95 + .25 * t - .22 * (i % 2), .9)) for o, i in BD]; cam.put(lerp((.0, -.9, 4.4), (.0, -.8, 3.6), ease(t / D)), (0, .05, 0), None, .003, t)
    return f
def s_page():
    """Could I borrow the sports page?"""
    p, n = tset(); c = coral('happy'); R_ = rings(); R2 = rings(2); fill((0, -1, 1), 110); cam = Cam(33)
    def f(t, D): tfloat(p, n, t, .42, .75, -pi / 2 - .55, 1.05, .6 * ease((t - 1.1) / .25), .2 * ease((t - 1.1) / .25)); lie(c, t, -.20, -.55, -pi / 2 - .5, .95); k = ease((t - .35) / .3); arm(c, 0, lerp(.6, 1.7, k) + .08 * math.sin(t * 9) * k, .15, .3); arm(c, 1, .5, .3, .5); c['head'].rotation_euler = (-.1, 0, .55 * k); blink_p(c, t, (.5, 1.5)); ring_(R_, t, 0, -.55, 0, 1.0, .5); ring_(R2, t, .6, .75, 0, 1.0, .5); cam.put(lerp((.1, -4.9, 1.7), (.02, -4.5, 1.6), ease(t / D)), (.02, 0, .70), None, .003, t)
    return f
def s_cta():
    """Two newspapers, afloat."""
    p, n = tset(); c = coral('happy'); m = paper('SPORTS'); R_ = rings(); R2 = rings(2); fill((0, -1, 1), 110); cam = Cam(33); dk = empty(); from kit3 import rduck; d = rduck('#ffc81e', dk); dk.scale = (1.6,) * 3
    def f(t, D): tfloat(p, n, t, .45, .85, -pi / 2 - .55, 1.05, .0, .0); lie(c, t, -.15, -.50, -pi / 2 - .6, .95); k = ease((t - 1.6) / .25); arm(c, 0, lerp(1.15, 2.5, k) + .18 * math.sin(t * 9) * k, lerp(.0, -.4, k), lerp(.75, .2, k)); arm(c, 1, 1.15, -.02, .75); h = hnd(c, 1); yw = -pi / 2 - .6; m.location = h + Vector((.16, -.06, .08)); m.rotation_euler = (-.5, 0, yw + pi); c['head'].rotation_euler = (-.35 + .25 * k, 0, -.45 * k); blink_p(c, t, (.8, 2.3)); dk.location = (-.75 + .25 * t, -1.35, .03 + .02 * math.sin(t * 4)); dk.rotation_euler = (0, .08 * math.sin(t * 4), 0); ring_(R_, t, 0, -.5, 0, 1.0, .5); ring_(R2, t, .6, .85, 0, 1.0, .5); cam.put(lerp((.1, -5.0, 1.7), (.02, -4.4, 1.55), ease(t / D)), (.02, 0, .70), None, .003, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {})
