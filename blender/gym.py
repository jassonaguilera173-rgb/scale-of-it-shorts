"""Episode: An Ant Gets Big at the Gym.  Usage: python gym.py SHOT OUT_DIR [first] [last] [step] [--draft]
Gus faces -Y (the camera) at rest; six legs solved from hip to foot every frame. People are turned by pi."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from octopus import pt
from pizza import text
from beards import hnd, cam_face
from mathutils import Matrix, Euler
FPS = 24
SHOTS = {'flop': 3.5, 'push': 2.2, 'strong': 3.1, 'meet': 1.9, 'carry': 2.8, 'car': 1.65, 'ignored': 1.6, 'machine': 1.5, 'press': 1.5, 'double': 2.3, 'scale': 2.6, 'again': 3.5, 'cat': 0.5, 'dog': 0.7, 'man': 1.0, 'legs': 1.45, 'breath': 1.75, 'tubes': 2.6, 'stares': 2.75, 'small': 2.25, 'shrink': 1.0, 'lunch': 2.8, 'cta': 3.0}
FAST = {'press', 'double', 'again', 'legs', 'shrink'}
RR = lambda s: random.Random(s)
bl = lambda k, d=.1: max(0, 1 - abs(k) / d)
CAR = bool(0)
# ---------- cast ----------
class Gus:
    """An ant with a sweatband. About 1.5 long at s = 1."""
    HIP = [(q * .10, y, -.03) for y in (-.13, .0, .13) for q in (1, -1)]
    FT = [(.40, -.40), (-.40, -.40), (.55, .03), (-.55, .03), (.46, .50), (-.46, .50)]
    def __init__(g, s=1.0, band='#3f8fe0'):
        m = mat('gus', '#b8452a', .32, sss=.15, coat=.6); dk = mat('gusd', '#8a2f1e', .35, coat=.5); g.s = s; g.root = empty(name='gus'); g.root.scale = (s,) * 3; g.b = b = empty(parent=g.root)
        o = blob([((0, -.14, .02), (.135, .13, .125)), ((0, .03, 0), (.125, .13, .115)), ((0, .17, -.01), (.10, .10, .09))], .012, 7, 'thx'); o.data.materials.append(m); o.parent = b; ball((.050, .055, .065), (0, .285, .02), dk, b, seg=20)
        g.gas = empty((0, .31, .02), b); ball((.225, .31, .22), (0, .27, .03), m, g.gas); [_torus(.215 * math.sqrt(max(.05, 1 - ((y - .27) / .31) ** 2)) + .004, .012, (0, y, .03), dk, g.gas, (pi / 2, 0, 0)) for y in (.14, .27, .40)]
        g.head = h = empty((0, -.27, .12), b); ball((.215, .195, .205), (0, -.12, .05), m, h); g.eyes, g.pup = [], []
        for q in (1, -1): e = empty((q * .105, -.265, .085), h); g.eyes.append(e); ball((.068, .034, .082), (0, 0, 0), mat('eyew', '#ffffff', .12, coat=1), e, (0, 0, q * .36), 24); u = empty(parent=e); g.pup.append(u); ball((.036, .016, .046), (q * .004, -.027, -.004), mat('pupil', '#15121a', .1, coat=1), u, (0, 0, q * .3), 18); ball(.011, (q * .004 + .012, -.042, .018), mat('glint', '#ffffff', .1, emit=2), u, seg=8)
        g.brow = [tube([(q * .055, -.315, .190), (q * .105, -.315, .208), (q * .16, -.275, .195)], .013, mat('gbr', '#4a160e', .7), empty(parent=h), [.6, 1, .6]) for q in (1, -1)]; g.mouth = empty((0, -.305, -.030), h); ball((.050, .020, .040), (0, 0, 0), mat('mth', '#3a1620', .6), g.mouth, seg=18); ball((.030, .012, .014), (0, -.012, -.020), mat('tng', '#f07a80', .5), g.mouth, seg=12); [ball((.034, .012, .022), (q * .155, -.245, -.005), mat('chk2', '#f08a70', .8), h, (0, 0, q * .6), 14) for q in (1, -1)]
        bn = mat('band' + band, band, .95, sheen=.6, bump=.8, bump_scale=60); _torus(.196, .030, (0, -.12, .165), bn, h, (.16, 0, 0)).scale = (1, .93, 1.25); g.ant = []
        for q in (1, -1): a = empty((q * .07, -.20, .215), h); g.ant.append(a); tube([(0, 0, 0), (q * .05, -.02, .14), (q * .07, -.05, .22)], .014, dk, a, [1, .9, .8]); tube([(q * .07, -.05, .22), (q * .12, -.13, .27), (q * .16, -.22, .25)], .012, dk, a, [1, .8, 1.1]); ball(.020, (q * .16, -.22, .25), dk, a, seg=12)
        g.L = []
        for i in range(6): a = cyl(.034, 1, (0, 0, 0), m, .027, g.root); c = cyl(.026, 1, (0, 0, 0), dk, .018, g.root); g.L.append((a, c, ball(.034, (0, 0, 0), m, g.root, seg=14), ball((.036, .048, .024), (0, 0, 0), dk, g.root, seg=14)))
        g.sw = [(ball((.016, .016, .026), (0, 0, -9), mat('swt', '#8fd8ff', .05, coat=1, emit=.3), g.root, seg=8), i / 6, (-1) ** i * (.6 + .4 * ((i * .37) % 1))) for i in range(6)]
    def at(g, w, x, y, z, yaw): return tuple(Matrix.Rotation(-yaw, 3, 'Z') @ (Vector(w) - Vector((x, y, z))) / g.s)
    def pose(g, t, x, y, z=0, yaw=0, h=.42, pitch=0, roll=0, walk=0, feet={}, hp=0, hy=0, hr=0, mouth=.35, brow=0, look=(0, 0), blinks=(), sq=0, sweat=0, sag=0, splay=1.0):
        """pitch lifts the front; feet = {leg: (x, y, z)} in Gus's own space; walk = stride phase (0 stands)."""
        g.root.location = (x, y, z); g.root.rotation_euler = (0, 0, yaw); g.root.scale = (g.s,) * 3; g.b.location = (0, 0, h); g.b.rotation_euler = (-pitch, roll, 0); M = Matrix.Translation((0, 0, h)) @ Euler((-pitch, roll, 0)).to_matrix().to_4x4(); g.gas.rotation_euler = (pitch * .6 - sag, 0, .04 * math.sin(t * 3)); g.head.rotation_euler = (pitch + hp + .02 * math.sin(t * 2.3), hr, hy)
        k = max([bl(t - b, .09) for b in blinks] + [sq]); [setattr(e, 'scale', (1, 1, 1 - .88 * k)) for e in g.eyes]; [setattr(u, 'location', (look[0] * .022, -.002, look[1] * .026)) for u in g.pup]; g.mouth.scale = (1 + .2 * (mouth < .3), 1, max(.12, mouth * 1.6)); [(setattr(o, 'location', (0, 0, .025 * max(0, brow))), setattr(o, 'rotation_euler', (0, q * .30 * brow, 0))) for o, q in zip(g.brow, (1, -1))]; [setattr(a, 'rotation_euler', (.12 * math.sin(t * 5 + i), .10 * math.sin(t * 4 + 2 * i), 0)) for i, a in enumerate(g.ant)]
        for i, (a, c, kn, f) in enumerate(g.L):
            H = M @ Vector(g.HIP[i])
            if i in feet: F = Vector(feet[i])
            else: fx, fy = g.FT[i]; w = walk * 2 * pi + (pi if i in (0, 3, 4) else 0); F = Vector((fx * splay, fy * (1 + .12 * (splay - 1)) - (.13 * math.sin(w) if walk else 0), .02 + (.09 * max(0, math.cos(w)) if walk else 0)))
            d = F - H; n = d.length; lf = math.sqrt(max(.0016, .37 ** 2 - (n / 2) ** 2)); u = d.normalized(); up = Vector(((1 if i % 2 == 0 else -1) * .55, 0, 1)); up = (up - u * up.dot(u)).normalized(); K = (H + F) / 2 + up * lf
            for o, p, q in ((a, H, K), (c, K, F)): v = q - p; o.location = (p + q) / 2; o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); o.scale = (1, 1, v.length)
            kn.location = K; f.location = F + Vector((0, -.012, .0))
        for o, q, sx in g.sw: u = (q + t * 1.2) % 1; o.location = M @ Vector((sx * (.20 + .16 * u), -.40, .28 + .12 * u - .42 * u * u)); o.scale = (min(1, u * 5) * (1 - u ** 4) * sweat * 1.3 + .0001,) * 3
        return g
def bro(i=0, face='happy'):
    """Gym regulars."""
    C = (dict(skin='#a86e48', hair='#1f1512', shirt='#f0b429', pants='#2a3242'), dict(skin='#f0c4a0', hair='#c8752c', shirt='#e0558a', pants='#3a3f5a', style='bun'), dict(skin='#dca27c', hair='#4a2e1c', shirt='#38b08a', pants='#3a3a3e', stache='#4a2e1c'), dict(skin='#7a4a30', hair='#15100e', shirt='#ffffff', pants='#c8402f'))[i % 4]; C = {'style': 'short', **C}; p = person(shoes='#f4f6fa', face=face, scale=(1.04, .96, 1.0, .98)[i % 4], sleeves=False, **C); lids(p); return p
# ---------- places ----------
def dumbbell(x, y, z, r=.10, w=.34, yaw=0, col='#2f343c', parent=None):
    g = empty((x, y, z + r), parent); g.rotation_euler.z = yaw; k = mat('dbk' + col, col, .5, coat=.3); cyl(r * .22, w, (0, 0, 0), mat('stl', '#d8dee6', .2, .95), parent=g, rot=(0, pi / 2, 0)); [(cyl(r, w * .26, (q * w * .40, 0, 0), k, parent=g, rot=(0, pi / 2, 0)), cyl(r * .72, w * .27, (q * w * .405, 0, 0), mat('dby', '#f0b429', .5), parent=g, rot=(0, pi / 2, 0)), cyl(r * .5, w * .275, (q * w * .41, 0, 0), k, parent=g, rot=(0, pi / 2, 0))) for q in (1, -1)]; return g
def barbell(p=None, n=2): g = empty(parent=p); cyl(.016, 1.9, (0, 0, 0), mat('stl', '#d8dee6', .2, .95), parent=g, rot=(0, pi / 2, 0)); [cyl(.20 - .035 * j, .05, (q * (.72 + .055 * j), 0, 0), mat('plt%d' % j, ('#e0453a', '#3f8fe0', '#f0b429')[j], .5, coat=.3), parent=g, rot=(0, pi / 2, 0)) for q in (1, -1) for j in range(n)]; return g
def gym(k=1.0, mac=False):
    """k scales the whole room; at k = 8 a Gus of s = 1 is ant-sized."""
    sky('#5aaef0', '#bfe4fa', '#f4f0e4', .9); sun((.62, .28, -.45), 3.4, '#fff2d8', .05); bpy.context.scene.view_settings.exposure = .72; G = empty()
    box((9, 9, .1), (0, 1.5, -.05), mat('gfl', '#5f7f96', .75, vary=.12, bump=.25, bump_scale=40), parent=G); box((9, .2, 3.4), (0, 5.2, 1.7), mat('gwl', '#ffe3a8', .9), parent=G); box((9, .22, .9), (0, 5.18, .45), mat('gwb', '#f08a4a', .8), parent=G); [box((.2, 9, 3.4), (q * 3.6, 1.5, 1.7), mat('gwl', '#ffe3a8', .9), parent=G) for q in (1, -1)]
    for x in (-2.0, 2.0): box((1.5, .06, 1.2), (x, 5.08, 2.15), mat('wnf', '#ffffff', .6), parent=G); box((1.36, .07, 1.06), (x, 5.07, 2.15), mat('wng', '#9fdcff', .1, emit=.55), parent=G); box((.05, .08, 1.06), (x, 5.06, 2.15), mat('wnf', '#ffffff', .6), parent=G)
    w = text('LIFT', .62, (0, 5.05, 2.05), mat('lft', '#e0453a', .5), parent=G, depth=.03); rk = mat('rck', '#2f343c', .5, .3)
    [box((2.1, .36, .05), (-2.0, 4.8, z), rk, (.25, 0, 0), G) for z in (.35, .78)]; [box((.06, .4, 1.0), (-2.0 + q * 1.05, 4.85, .5), rk, parent=G) for q in (1, -1)]; [dumbbell(-2.75 + .37 * i, 4.74, z, r, .30, pi / 2 * 0 + .0, c, G) for z, r in ((.39, .10), (.82, .08)) for i, c in zip(range(5), ('#2f343c', '#e0453a', '#3f8fe0', '#2f343c', '#38b08a'))]
    box((.42, 1.3, .12), (2.35, 3.7, .48), mat('bnc', '#e0453a', .5, coat=.3), parent=G, bevel=.04); [box((.06, .06, .45), (2.35, 3.7 + q * .5, .22), rk, parent=G) for q in (1, -1)]; [box((.06, .06, 1.1), (2.35 + q * .5, 4.3, .55), rk, parent=G) for q in (1, -1)]; b = barbell(G, 3); b.location = (2.35, 4.25, 1.12); G.scale = (k,) * 3; return G
def vending(x, y, G=None, yaw=0):
    """A snack machine that sells sizes. The buttons sit low, where only an ant would look."""
    g = empty((x, y, 0), G); g.rotation_euler.z = yaw; m = mat('vnd', '#7a4fd0', .45, coat=.5); box((1.0, .7, 1.9), (0, .35, .95), m, parent=g, bevel=.05); box((.66, .03, .95), (-.10, -.005, 1.25), mat('vgl', '#1f2a44', .15, coat=1, emit=.0), parent=g, bevel=.02); R = RR(3); [cyl(.045, .15, (-.34 + .12 * i, -.03, .90 + .26 * j), mat('can%d' % ((i + j) % 4), ('#ff6a5a', '#ffd24a', '#5ad0a0', '#5ab0ff')[(i + j) % 4], .4, emit=.25), parent=g) for i in range(5) for j in range(3)]; text('SIZE', .17, (0, -.02, 1.79), mat('vtx', '#ffffff', .5, emit=.6), parent=g, depth=.012); box((.90, .03, .42), (0, -.01, .27), mat('vpn', '#fff4d8', .6), parent=g, bevel=.02); B = []
    for q, n, c in ((-1, 'BIGGER', '#2fc060'), (1, 'SMALLER', '#f0552f')): b = empty((q * .22, -.03, .30), g); B.append(b); cyl(.090, .05, (0, 0, 0), mat('btn' + n, c, .35, coat=.8, emit=.30), .080, b, (pi / 2, 0, 0)); cyl(.108, .02, (q * .22, -.025, .30), mat('stl', '#d8dee6', .2, .95), parent=g, rot=(pi / 2, 0, 0)); text(n, .075, (q * .22, -.03, .11), mat('ink', '#1d2440', .8), parent=g, depth=.003)
    return g, B
def shoe(x, y, s=1.0, col='#f4f6fa', yaw=0, pcol='#2a3242'): g = empty((x, y, 0)); g.scale = (s,) * 3; g.rotation_euler.z = yaw; o = blob([((0, -.05, .07), (.058, .13, .055)), ((0, .04, .085), (.060, .10, .075)), ((0, -.14, .055), (.055, .06, .040))], .008, 5, 'sho'); o.data.materials.append(mat('shc' + col, col, .7, bump=.3)); o.parent = g; ball((.066, .19, .022), (0, -.045, .022), mat('sol', '#ff8a5a', .6), g); tube([(0, .05, .10), (0, .05, .5), (0, .04, 1.1)], .060, mat('leg' + pcol, pcol, .9, sheen=.3), g, [1, 1.1, 1.4]); [tube([(-.03, y_, z_), (0, y_ - .004, z_ + .012), (.03, y_, z_)], .006, mat('wht', '#ffffff', .7), g) for y_, z_ in ((-.05, .125), (-.085, .112), (-.02, .142))]; return g
ARM = lambda w=.34, y=-.30, z=.62: {0: (w, y, z), 1: (-w, y, z)}
def trembling(t, a=.008): return a * math.sin(t * 61) + a * .6 * math.sin(t * 43)
def look_on(P, xy, t, face=0):
    for i, (p, (x, y, yaw)) in enumerate(zip(P, xy)): stand(p); cam_face(p, x, y, 0, yaw); blink_p(p, t, (.6 + .5 * i, 1.9 + .3 * i)); p['head'].rotation_euler = (-.28, 0, .06 * math.sin(t * 2 + i))
# ---------- shots ----------
def s_flop():
    """Leg day was a mistake."""
    gym(); g = Gus(1.15); P = [bro(0, 'wow'), bro(1, 'wow'), bro(2, 'wow')]; cam = Cam(33)
    def f(t, T): look_on(P, ((-.95, 3.9, .55), (.10, 4.25, 0), (1.05, 3.85, -.55)), t); arm(P[0], 0, .3, .5, 1.9); arm(P[0], 1, .3, .5, 1.9); [arm(P[1], i, 1.2, -.25, 2.1) for i in (0, 1)]; arm(P[2], 1, 1.3, .05, .2); q = .03 * math.sin(t * 5); g.pose(t, 0, 2.55, 0, .45, .17 + q, splay=1.45, hp=.10, hy=.15 * math.sin(t * 1.7) - .25, mouth=.55 + .3 * math.sin(t * 9), brow=.9, blinks=(.9, 2.2), look=(0, .3), sweat=1, sag=.12); cam.put(lerp((.15, -1.0, 1.9), (.05, -.3, 1.25), ease(t / T)), lerp((0, 3.0, .95), (0, 2.8, .62), ease(t / T)), None, .007, t)
    return f
def s_push():
    """Zero."""
    gym(); g = Gus(1.3); p = bro(0, 'happy'); cam = Cam(34)
    def f(t, T): u = ease((t - .25) / .7) * (1 - ease((t - 1.45) / .12)); q = trembling(t, .010) * u; look_on([p], ((.95, 3.9, -.3),), t); arm(p, 1, .4, .05, 1.2 + .5 * math.sin(t * 6) * 0); g.pose(t, -.08 + q, 2.75, 0, .30, .155 + .10 * u + q - .02 * bl(t - 1.6, .1), splay=1.35 - .12 * u, hp=.05 + .12 * ease((t - 1.5) / .1), mouth=.25 + .5 * (t > 1.5), sq=.55 * u + .8 * bl(t - 1.6, .25), brow=.9 - 1.5 * u * (t < 1.45), sweat=1, sag=.1, roll=q * 2); cam.put(lerp((.35, .2, .85), (.10, .45, .72), ease(t / T)), (-.02, 2.75, .42), None, .006 + .02 * bl(t - 1.58, .15), t)
    return f
K8 = 9.0
def s_strong():
    """Gym record, pound for pound."""
    gym(K8); g = Gus(1.0); dumbbell(-2.0, 8.0, 0, .9, 3.2, .5, '#2f343c'); gr = ball((.42, .42, .46), (0, 0, 0), mat('grp', '#8a4fc0', .2, coat=.8, sss=.3)); st = tube([(0, 0, .42), (.03, 0, .56)], .03, mat('stmg', '#7a9a3a', .8), gr); shoe(2.5, 8.5, K8, yaw=.3); shoe(4.6, 9.5, K8, yaw=.1); cam = Cam(34)
    def f(t, T): u = .06 * math.sin(t * 5); z = .30 * ease((t - .2) / .35); ft = {0: (.27, -.20, .98 + z + u), 1: (-.27, -.20, .98 + z + u)}; g.pose(t, 0, 3.0, 0, .12, .46, .75, feet=ft, hp=-.10, mouth=.75, brow=.3, blinks=(1.3,), look=(.2, .6)); gr.location = (0, 2.82, 1.40 + z + u); gr.rotation_euler = (0, .1 * math.sin(t * 5), 0); cam.put(lerp((.5, -.6, .55), (.05, -.3, .75), ease(t / T)), (.03, 3, .95), None, .007, t)
    return f
def s_meet():
    """Hello from the grip section."""
    gym(K8); d = dumbbell(0, 3.3, 0, .62, 2.4, 0, '#e0453a'); g = Gus(.72); cam = Cam(33)
    def f(t, T): w = ease((t - .3) / .3); g.pose(t, 0, 3.22, .74, .05, .40, .62, feet={1: (-.44, -.24, 1.16 + .12 * math.sin(t * 11)) if w > .5 else (-.34, -.30, .50), 0: (.28, -.36, .46)}, hp=-.05, hr=.12 * math.sin(t * 4), mouth=.6, blinks=(.5, 1.5), brow=.3); cam.put(lerp((.5, -.4, 1.6), (.05, .35, 1.45), ease(t / T)), (0, 3.2, 1.20), None, .007, t)
    return f
def s_carry():
    """Twenty of him, neatly stacked. Protein bar, mostly."""
    gym(K8); g = Gus(.85); b = empty(); box((1.9, .80, .46), (0, 0, 0), mat('bar', '#7a4a2a', .6, bump=1.0, bump_scale=9), parent=b, bevel=.10); R = RR(4); [ball((.07, .05, .05), (R.uniform(-.85, .85), R.uniform(-.3, .3), .23), mat('nut', '#e8c080', .7), b, (0, 0, R.uniform(0, 3)), 12) for _ in range(22)]; o = box((1.15, .86, .52), (.42, 0, 0), mat('wrp', '#3fc0e0', .25, .6, bump=.5, bump_scale=5), parent=b, bevel=.10); text('PROTEIN', .20, (.42, -.442, -.02), mat('wht', '#ffffff', .6), parent=b, depth=.006); [shoe(x, 9.5, K8, yaw=a) for x, a in ((-3.5, .1), (-1.6, -.1))]; cam = Cam(33)
    def f(t, T): x = lerp(.9, -.35, t / T); h = .44 + .02 * math.sin(t * 17); g.pose(t, x, 3.1, 0, -.95, h, 0, walk=t * 2.2, mouth=.4, blinks=(.8, 1.9), brow=-.3, sweat=.6, hy=.45); b.location = (x, 3.15, .85 * h + .47 + .012 * math.sin(t * 34)); b.rotation_euler = (0, .035 * math.sin(t * 17), -.10); cam.put(lerp((.5, -.7, .9), (-.1, -.5, 1.05), ease(t / T)), (x * .6, 3.1, .68), None, .007, t)
    return f
def s_car():
    """Please don't."""
    gym(); from kitten import car as kcar; p = bro(0, 'happy'); g = empty(); kcar((0, 0, 0), '#e0453a', g); k = .58; g.scale = (k,) * 3; cam = Cam(36)
    def f(t, T): stand(p); q = trembling(t, .006); [arm(p, i, 2.75, -.32, .30) for i in (0, 1)]; cam_face(p, q, 3.5, 0, 0); p['head'].rotation_euler = (.0, .05 * math.sin(t * 20), .1 * math.sin(t * 3)); [setattr(l, 'rotation_euler', (0, -s * .16, 0)) for l, s in zip(p['legs'], (1, -1))]; blink_p(p, t, (.5, 1.2)); g.location = (q, 3.5, 2.06 + .02 * math.sin(t * 9)); g.rotation_euler = (0, .03 * math.sin(t * 4.5), pi / 2 + .22); cam.put(lerp((.4, -1.6, 1.3), (.05, -1.35, 1.25), ease(t / T)), (0, 3.5, 1.62), None, .008, t)
    return f
def s_ignored():
    """Excuse me. Hello. Down here."""
    gym(K8); g = Gus(.8); S = [shoe(0, 0, 5.5, '#f4f6fa', 0, '#2a3242'), shoe(0, 0, 5.5, '#ffd24a', 0, '#c8402f')]; cam = Cam(34)
    def f(t, T):
        for i, s in enumerate(S): u = (t - .1 - .5 * i) / .75; s.location = (lerp(-3.6, 3.8, u) if i == 0 else lerp(3.6, -3.8, u), 3.9 + .9 * i, 1.0 * max(0, math.sin(pi * min(1, max(0, u))))); s.rotation_euler = (0, 0, pi / 2 if i == 0 else -pi / 2)
        g.pose(t, 0, 2.7, 0, .1, .44, .30, feet={0: (.45, -.35, .78 + .1 * math.sin(t * 13))}, hp=-.15, hy=.5 * math.sin(t * 5), mouth=.7, brow=.8, blinks=(1.1,)); cam.put((.1, -.4, .8), (0, 3, .92), None, .01 + .03 * (bl(t - .85, .08) + bl(t - 1.35, .08)), t)
    return f
def s_machine():
    """Insert ambition."""
    gym(4.2); v, B = vending(.1, 1.45); v.scale = (4.2,) * 3; v.location = (.25, 5.4, 0); g = Gus(.55); cam = Cam(33)
    def f(t, T): w = ease(t / 1.1); g.pose(t, lerp(-1.3, -.55, w), lerp(2.6, 3.5, w), 0, lerp(2.0, 2.75, w), .42, .25 * ease((t - 1.1) / .3), walk=t * 2.6 if t < 1.1 else 0, hp=-.2 * ease((t - 1.1) / .3), hy=.25 * math.sin(t * 4)); cam.put(lerp((-.6, -1.6, 1.0), (-.35, -.9, .8), ease(t / T)), lerp((.15, 5, 3.6), (-.1, 5, 1.75), ease((t - .25) / 1.0)), None, .007, t)
    return f
def s_press(which=0):
    """Terms and conditions not read."""
    gym(4.2); v, B = vending(0, 0); v.scale = (4.2,) * 3; v.location = ((.92, -.92)[which], 4.0, 0); g = Gus(.85); b = B[which]; y0 = b.location.y; cam = Cam(33)
    def f(t, T): k = ease((t - .55) / .10) * (1 - ease((t - .85) / .15)); w = ease((t - .15) / .3); g.pose(t, -.46, 3.22, 0, 2.25, .46, .62 * w, feet={1: g.at((-.05, 3.80 + .05 * k - .16 * (1 - k), 1.20), -.46, 3.22, 0, 2.25), 0: (.34, -.50, .72)} if w > .3 else {}, hp=-.1, hy=-.75, mouth=.5 + .4 * k, brow=.3, blinks=(.35, 1.2)); b.location.y = y0 + .014 * k; cam.put(lerp((-.1, -.4, 1.5), (-.02, .1, 1.35), ease(t / T)), (-.05, 4, 1.08), None, .006 + .02 * bl(t - .65, .1), t)
    return f
def growrings(n=3): m = mat('grg', '#ffe27a', .5, emit=3.0); L = [_torus(1, .012, (0, 0, 0), m) for _ in range(n)]; return L
def s_double():
    """Ding."""
    gym(5.0); g = Gus(.7); L = growrings(); d = dumbbell(1.75, 6.2, 0, .55, 2.0, .6, '#3f8fe0'); cam = Cam(34)
    def f(t, T):
        k = ease((t - .45) / .28); s = lerp(.55, 1.1, k) * (1 + .12 * bl(t - .76, .1) + .03 * math.sin(t * 50) * (t < .5)); g.s = s; fl = ease((t - .95) / .25); g.pose(t, 0, 3.1, 0, .18, .46, .70 * fl, feet={0: (.46, -.16, .95 + .05 * math.sin(t * 9)), 1: (-.46, -.16, .95 + .05 * math.sin(t * 9))} if fl > .4 else {}, hp=-.05, mouth=.5 + .4 * k, brow=.5 * (1 - fl) - .5 * fl, sq=.6 * bl(t - .5, .15), blinks=(1.5,))
        for i, o in enumerate(L): u = (t - .45 - .13 * i) / .6; r = .3 + 1.5 * max(0, u); o.location = (0, 3.1, .25 + .35 * i); o.scale = (r, r, r * (0 < u < 1) + .0001); o.hide_render = not 0 < u < 1
        cam.put(lerp((.3, -.9, .9), (.05, -.7, 1.0), ease(t / T)), lerp((0, 3.1, .50), (0, 3.1, .78), k), None, .007, t)
    return f
def s_scale():
    """Arithmetic, undefeated."""
    gym(1.0); pv = empty((0, 3.0, 1.02)); w = mat('wdp', '#f0a84a', .6, bump=.2); box((2.3, .30, .07), (0, 0, 0), w, parent=pv, bevel=.02); cyl(.20, 1.0, (0, 3.0, .50), mat('vnd', '#7a4fd0', .45, coat=.5), .06); R = []; L = []
    for q, n, sz, c, l in ((-1, 'x4', .46, '#2fc060', 'STRONGER'), (1, 'x8', .66, '#e0453a', 'HEAVIER')): g = empty((q * .80, 0, .035), pv); (L if q < 0 else R).append(g); box((sz, .34, sz), (0, 0, sz / 2), mat('sb' + c, c, .5, coat=.4), parent=g, bevel=.05); text(n, sz * .46, (0, -.185, sz * .5), mat('wht', '#ffffff', .6, emit=.3), parent=g, depth=.006); text(l, .115, (0, -.185, sz + .09), mat('ink', '#1d2440', .8), parent=g, depth=.004)
    gg = Gus(.42); cam = Cam(29)
    def f(t, T): a = ease((t - .35) / .15); b = ease((t - 1.30) / .15); L[0].location.z = .035 + 1.8 * (1 - a); R[0].location.z = .035 + 1.8 * (1 - b); tl = -.20 * a * (1 - ease((t - 1.43) / .18)) + .26 * ease((t - 1.43) / .18) + .05 * math.sin((t - 1.5) * 18) * math.exp(-max(0, t - 1.5) * 5) * (t > 1.5); pv.rotation_euler.y = tl; gg.pose(t, 0, 3.0, 1.06, .1, .42, .55, feet=ARM(.42, -.25, .72), mouth=.5, hy=lerp(-.5, .5, ease((t - 1.2) / .2)), brow=.9 * b, blinks=(1.0, 2.1)); cam.put(lerp((.2, -1.3, 1.5), (.02, -1.15, 1.45), ease(t / T)), (0, 3, 1.32), None, .006 + .02 * bl(t - 1.5, .1), t)
    return f
def s_again():
    """One more won't hurt."""
    gym(2.2); v, B = vending(0, 0); v.scale = (2.2,) * 3; v.location = (.48, 4.0, 0); g = Gus(.62); b = B[0]; y0 = b.location.y; L = growrings(); cam = Cam(33)
    def f(t, T):
        n = [.6, 1.3, 2.4]; k = max(bl(t - a, .11) for a in n); s = .56 + sum(.14 * ease((t - a - .07) / .12) for a in n); g.s = s; g.pose(t, -.34, 3.38, 0, 2.3, .44, .40, feet={1: g.at((-.03, 3.90 - .12 * (1 - k), .66), -.34, 3.38, 0, 2.3)}, hp=-.1, hy=-.75, mouth=.6 + .3 * k, brow=-.3, blinks=(.95, 1.9, 3.0)); b.location.y = y0 + .014 * k
        for i, o in enumerate(L[:2]): u = (t - (n[i] if i == 0 or t < 2.3 else n[2]) - .05) / .5; r = .3 + 1.1 * max(0, u); o.location = (-.34, 3.38, .35); o.scale = (r, r, r); o.hide_render = not 0 < u < 1
        cam.put(lerp((.35, -.1, 1.15), (.1, -.25, 1.05), ease(t / T)), (-.05, 4, .68), None, .006 + .02 * k, t)
    return f
def sizer(other, s, h, cap):
    gym(); g = Gus(s); cam = Cam(33)
    def f(t, T): p = ease(t / .16); g.s = s * (lerp(.72, 1, p) + .08 * bl(t - .18, .1)); other(t); g.pose(t, -.16 - .33 * s, 3.0, 0, .40, .42, hp=0, hy=-.1, mouth=.3, brow=.8, blinks=(.6,), sweat=.8 * (s > .6), roll=trembling(t, .012) * (s > .9)); cam.put((.1, 3.0 - .5 - h * 2.35, h * .95), (.0, 3, h * .62), None, .006, t)
    return f
def s_cat(): from mayor import stubbs; c = stubbs(.5, False, .8); c['root'].location = (.24, 3.05, 0); c['root'].rotation_euler.z += pi * 0 - .2; return sizer(lambda t: setattr(c['head'], 'rotation_euler', (0, 0, -.35 + .1 * math.sin(t * 5))), .42, .62, 'CAT')
def s_dog(): from marathon import mutt; d = mutt(.78); d['root'].location = (.42, 3.15, 0); return sizer(lambda t: setattr(d['head'], 'rotation_euler', (0, 0, .35 + .1 * math.sin(t * 5))) if 'head' in d else None, .72, .95, 'DOG')
def s_man(): p = bro(2, 'wow'); return sizer(lambda t: (stand(p), cam_face(p, .55, 3.2, 0, .35), arm(p, 0, .5, .4, 1.9), arm(p, 1, .5, .4, 1.9), blink_p(p, t, (.5, 1.1)), setattr(p['head'], 'rotation_euler', (-.15, 0, .15))), 1.10, 1.65, 'MAN')
def s_legs():
    """Load-bearing optimism."""
    gym(); g = Gus(1.3); cam = Cam(34)
    def f(t, T): k = ease((t - .75) / .16); q = trembling(t, .014) * (1 - k) * ease(t / .5); g.pose(t, q, 2.9, 0, .38, lerp(.42, .155, k) - .03 * bl(t - .95, .08), splay=lerp(.95, 1.45, k), roll=q * 3, mouth=.35 + .5 * k, brow=.9, sq=.9 * bl(t - .95, .18), sweat=1, hp=.12 * k, sag=.12 * k, hy=-.1); cam.put(lerp((.3, .0, .75), (.15, .1, .62), ease(t / T)), (0, 2.9, lerp(.50, .36, k)), None, .007 + .035 * bl(t - .92, .14), t)
    return f
def s_breath():
    """Cardio."""
    gym(); g = Gus(1.5); m = mat('puf', '#ffffff', .9, emit=.4); P = [(ball(1, (0, 0, -9), m, seg=12), i * .25, (-1) ** i) for i in range(4)]; cam = Cam(33)
    def f(t, T):
        b = math.sin(t * 9); g.pose(t, 0, 3.0, 0, .12, .20 + .02 * b, splay=1.4, hp=.10 + .10 * b, mouth=.55 + .45 * b, brow=.9, sq=.35 + .15 * b, sweat=1, look=(0, .5)); g.gas.scale = (1 + .06 * b,) * 3
        for o, q, s in P: u = (q + t * 1.45) % 1; o.location = (-.08 + s * .16 * u + .15, 3.0 - .62 - .35 * u, .36 + .10 * u); o.scale = (.055 * u * (1 - u) * 4,) * 3
        cam.put(lerp((.2, .2, .75), (.05, .55, .62), ease(t / T)), (.0, 3, .44), None, .007, t)
    return f
def s_tubes():
    """Plumbing designed for someone smaller."""
    sky('#2a5a8a', '#3f7fb8', '#2a4a6a', .75); bpy.context.scene.view_settings.exposure = .55; box((12, .1, 12), (0, 5, 1), mat('bpb', '#2f6fa8', .9)); [box((.012, .02, 12), (-3 + .4 * i, 4.93, 1), mat('bpl', '#5a9ad0', .9)) for i in range(16)]; [box((12, .02, .012), (0, 4.93, -2 + .4 * i), mat('bpl', '#5a9ad0', .9)) for i in range(18)]; area((-1.5, -1, 4), (0, 3, 1.3), 2, 170, '#fff4e0'); from octopus import pane; G = empty((.03, 3.0, 1.42)); G.scale = (.88,) * 3; gm = pane(.78, (1, .62, .5, 1)); [ball(r, l, gm, G) for r, l in (((.34, .30, .32), (-.62, 0, .12)), ((.26, .22, .20), (-.10, 0, .0)), ((.50, .34, .36), (.56, 0, .06)))]; tb = mat('trc', '#8ff0ff', .3, emit=.5, coat=.4); [tube(P, r, tb, G) for P, r in (([(-.80, 0, .05), (-.3, 0, .02), (.2, 0, .0), (.95, 0, .05)], .020), ([(-.80, 0, .20), (-.5, 0, .17), (-.2, 0, .02)], .014))]; [tube([(x, 0, .01), (x + .05, -.05, q * .12), (x + .02, -.08, q * l)], .011, tb, G, [1, .8, .5]) for x, l in ((-.68, .24), (-.52, .22), (-.18, .15), (-.02, .15), (.30, .26), (.46, .32), (.62, .33), (.80, .26)) for q in (1, -1)]; A = [(ball(.022, (0, 0, -9), mat('air', '#ffffff', .4, emit=2.5), G, seg=10), i / 12) for i in range(12)]; [ball((.05, .03, .07), (-.80 + .0, -.24, .20), mat('eyew', '#ffffff', .12, coat=1), G, seg=16), ball((.026, .02, .036), (-.81, -.265, .19), mat('pupil', '#15121a', .1, coat=1), G, seg=12)]; dk = mat('gusd', '#8a2f1e', .35, coat=.5); [tube([(x, -.05, -.15), (x + .14 * s, -.1, -.34), (x + .20 * s, -.1, -.62)], .028, dk, G, [1, .9, .6]) for x, s in ((-.20, -1), (-.10, .2), (.02, 1))]; [tube([(-.72, q * .08, .40), (-.84, q * .1, .60), (-1.02, q * .1, .62)], .016, dk, G) for q in (1, -1)]; w = text('NO LUNGS', .24, (0, 2.9, 2.36), mat('wht', '#ffffff', .5, emit=.8), depth=.01); cam = Cam(36)
    def f(t, T):
        for o, q in A: u = (q + t * .30) % 1; o.location = (-.80 + 1.75 * u, 0, .035 + .012 * math.sin(u * 20)); o.scale = (min(1, (1 - u) * 1.6) + .01,) * 3
        s = ease((t - .15) / .18) * (1 + .12 * bl(t - .34, .1)); w.scale = (max(.001, s),) * 3; G.rotation_euler = (0, .02 * math.sin(t * 2), .10 * math.sin(t * .9)); cam.put(lerp((.2, -1.0, 1.7), (.0, -.7, 1.6), ease(t / T)), (0, 3, 1.60), None, .006, t)
    return f
def s_stares():
    """Fame."""
    gym(); g = Gus(1.1); P = [bro(3, 'wow'), bro(0, 'wow'), bro(1, 'wow'), bro(2, 'wow')]; ph = empty(); box((.09, .015, .17), (0, 0, 0), mat('pho', '#1d2126', .3), parent=ph, bevel=.01); cam = Cam(35)
    def f(t, T): look_on(P, ((-1.2, 3.5, .75), (-.48, 4.1, .25), (.42, 4.15, -.2), (1.15, 3.55, -.75)), t); [arm(P[0], i, .4, .5, 1.9) for i in (0, 1)]; arm(P[1], 0, 1.35, -.1, .9); [arm(P[2], i, 1.25, -.3, 2.1) for i in (0, 1)]; arm(P[3], 1, .3, -.2, 2.0); ph.location = hnd(P[1], 0) + Vector((.02, -.05, .05)); ph.rotation_euler = (-.3, 0, .2); g.pose(t, 0, 2.6, 0, .12, .18, splay=1.4, hp=-.05, hy=.75 * math.sin(t * 2.1), mouth=.18, brow=1.0, look=(.7 * math.sin(t * 2.1), .5), blinks=(.5, 1.0, 2.0), sweat=1, sag=.1); cam.put(lerp((.15, .0, 1.05), (.0, -.7, 1.35), ease(t / T)), lerp((0, 3.0, .55), (0, 3.2, .92), ease(t / T)), None, .006, t)
    return f
def s_small():
    """Customer service."""
    gym(1.0); v, B = vending(0, 0); v.location = (-.02, 3.75, 0); g = Gus(.92); b = B[1]; y0 = b.location.y; cam = Cam(33)
    def f(t, T): w = ease(t / 1.0); k = ease((t - 1.42) / .09) * (1 - ease((t - 1.75) / .15)); rc = ease((t - 1.0) / .35); g.pose(t, lerp(1.15, .80, w), lerp(2.75, 3.12, w), 0, lerp(-1.9, -2.1, w), .18 + .02 * abs(math.sin(t * 8)) * (1 - rc), .10 * rc, splay=1.35, walk=t * 1.6 if t < 1.0 else 0, feet={0: g.at((.24, 3.66 - .10 * (1 - k) - .18 * (1 - rc), lerp(.05, .30, rc)), .80, 3.12, 0, -2.1)} if t > 1.0 else {}, hp=-.10, hy=.7, mouth=.4, brow=.9, sweat=1, sag=.1, blinks=(.6, 1.3)); b.location.y = y0 + .014 * k; cam.put(lerp((-.25, .0, 1.05), (-.55, .9, .80), ease(t / T)), lerp((.2, 3.4, .75), (.30, 3.5, .36), ease((t - .2) / .9)), None, .006 + .02 * bl(t - 1.5, .1), t)
    return f
def s_shrink():
    """Much better."""
    gym(); g = Gus(1.0); L = growrings(); d = dumbbell(.55, 3.5, 0, .10, .34, .4, '#3f8fe0'); cam = Cam(34)
    def f(t, T):
        k = ease((t - .25) / .35); g.s = lerp(1.05, .22, k); g.pose(t, 0, 2.9, 0, .2, lerp(.20, .42, k), splay=lerp(1.4, 1, k), mouth=.8, brow=.6, sq=.5 * bl(t - .3, .2)); k2 = ease((t - .45) / .4)
        for i, o in enumerate(L): u = (t - .2 - .1 * i) / .45; r = 1.3 * (1 - min(1, max(0, u))) + .05; o.location = (0, 2.9, .15 + .15 * i); o.scale = (r, r, r); o.hide_render = not 0 < u < 1
        cam.put(lerp((.25, .0, .8), (.06, 2.05, .24), k2), lerp((0, 2.9, .38), (0, 2.9, .13), k2), None, .004, t)
    return f
def s_lunch():
    """Whole sandwich. No help."""
    sky('#3f97ea', '#aadcf8', '#f6f0da', .95); sun((.75, .30, -.6), 4.2, '#fff0cc', .02); bpy.context.scene.view_settings.exposure = .85; cn = mat('pvm', '#cfc8bc', .95, vary=.15, bump=.6, bump_scale=14); [box((5.9, 5.9, .4), (-9 + 6 * i, 3.2, -.2), cn, bevel=.10) for i in range(4)]; gz = mat('lwn', '#7fb84a', .95, vary=.3, bump=.9, bump_scale=3); box((80, 60, .3), (0, 36.2, -.17), gz); R = RR(5); [tube([(x, y, 0), (x + R.uniform(-.1, .1), y, h * .6), (x + R.uniform(-.4, .4), y - .1, h)], .055, mat('bld%d' % (i % 3), ('#7fc04a', '#5fa83a', '#98cf5a')[i % 3], .8), None, [1, .8, .1]) for i, (x, y, h) in enumerate((R.uniform(-6, 6), R.uniform(6.4, 8.5), R.uniform(.7, 1.7)) for _ in range(120))]; bk = box((14, 9, .10), (2, 17, .1), mat('blk1', '#e0453a', .9)); [box((1, 9, .12), (-4 + 2 * i, 17, .1), mat('wht', '#ffffff', .8)) for i in range(7)]; bs = lathe([(0, 0), (2.0, 0), (2.5, 2.0), (2.35, 2.0), (1.9, .1)], mat('bskt', '#b8803f', .9, bump=1.2, bump_scale=8), loc=(3.2, 16, .2)); [ball((3.2, 3.0, 3.2), (x, y, 5 + 2 * i), mat('ltr%d' % i, ('#5fa83f', '#6fb84a')[i], .9, bump=1, bump_scale=2), seg=24) for i, (x, y) in enumerate(((-13, 34), (11, 40)))]
    g = Gus(.9); S = empty(); tri = lambda z, h, m, k=1.0: (lambda me: (me.from_pydata([(-1.15 * k, -.75 * k, z), (1.15 * k, -.75 * k, z), (0, .95 * k, z), (-1.15 * k, -.75 * k, z + h), (1.15 * k, -.75 * k, z + h), (0, .95 * k, z + h)], [], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]), me.materials.append(m), (lambda o: (bpy.context.collection.objects.link(o), setattr(o, 'parent', S), (lambda b: (setattr(b, 'width', .05), setattr(b, 'segments', 3)))(o.modifiers.new('b', 'BEVEL'))))(bpy.data.objects.new('tr', me))))(bpy.data.meshes.new('tr')); br = mat('brd_', '#f4dcae', .95, bump=.6, bump_scale=24); tri(0, .22, br); tri(.22, .07, mat('ltc', '#6fc04a', .6), 1.06); tri(.29, .07, mat('tmt', '#e8503a', .4), .98); tri(.36, .06, mat('chz', '#ffc93a', .5), 1.07); tri(.42, .22, br); S.scale = (.72,) * 3; cam = Cam(32)
    def f(t, T): x = lerp(1.0, -.45, t / T); h = .44 + .02 * math.sin(t * 17); g.pose(t, x, 3.2, 0, -.75, h, walk=t * 2.3, hy=.35, hp=.1, mouth=.6, blinks=(.7, 1.9), brow=.2); S.location = (x, 3.2, .9 * h + .33 + .012 * math.sin(t * 34)); S.rotation_euler = (0, .035 * math.sin(t * 17), -.12); cam.put(lerp((.5, -1.0, 1.0), (-.1, -.9, 1.15), ease(t / T)), (x * .6, 3.2, .80), None, .007, t)
    return f
def s_cta():
    """Small still counts."""
    gym(K8); d = dumbbell(0, 3.5, 0, .55, 2.2, 0, '#3f8fe0'); g = Gus(.92); shoe(-3.3, 8.5, K8, yaw=.2); cam = Cam(33)
    def f(t, T): a = ease((t - .1) / .25); c = .10 * abs(math.sin(t * 4)); q = {0: (.48, -.10, .86 + c), 1: (-.48, -.10, .86 + c)} if t < 1.7 else {0: (.34, -.30, .62), 1: (-.42, -.34, .98 + .12 * math.sin(t * 12))}; g.pose(t, 0, 2.55, 0, .06, .46, .78, feet=q, hp=-.02, hr=.10 * math.sin(t * 4), mouth=.7, brow=-.3 * (t < 1.7) + .2, blinks=(1.0, 2.2), sq=0); cam.put(lerp((.3, -.5, .9), (.03, -.2, .85), ease(t / T)), (0, 2.8, .68), None, .006, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
