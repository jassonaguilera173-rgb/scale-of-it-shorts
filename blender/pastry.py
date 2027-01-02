"""Episode: A Bakery Bill Started a War (the Pastry War, 1838).  Usage: python pastry.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. People face +Y at rest (cam_face yaw 0 faces the camera). Ships and smoke only, no fighting. Officials are general characters."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from kit2 import sailship, water_mat
from octopus import pt
from pizza import text
from beards import hnd, cam_face, tricorn
from meat import RR, bl
from prank import tails, cravat, cake, tart, clone_tree
from hiccups import env, copies
FPS = 24
SHOTS = {'fleet': 1.9, 'fort': 1.5, 'about': 1.35, 'started': 1.9, 'baker': 3.9, 'mexico': 2.7, 'looted': 2.15, 'worth': 2.7, 'asks': 1.9, 'no': 1.25, 'king': 1.8, 'adds': 2.3, 'bill': 2.0, 'six': 1.55, 'still': 1.35, 'ships': 1.8, 'port': 1.0, 'war': 1.5, 'pen': 1.5, 'shake': 1.65, 'never': 1.7, 'back': 1.65, 'angry': 1.95, 'tip': 1.85, 'cta': 4.1}
FAST = {'asks', 'bill', 'tip'}
gold = lambda: mat('gold', '#ffc62e', .2, .9)
INK = lambda: mat('ink', '#2a2018', .8)
RED = lambda: mat('red7', '#c8302a', .7)
# ---------- cast ----------
def chef(face='happy'):
    """Remontel: round, curled moustache, blue neckerchief, tall hat."""
    p = person(skin='#f0bf9c', hair='#5a3420', shirt='#fbf6ea', pants='#4a5a7a', shoes='#3a2618', style='bald', face=face, scale=.98); lids(p); b, h = p['body'], p['head']; w = mat('apw', '#ffffff', .9, sheen=.4); ball((.205, .165, .20), (0, .030, .16), mat('shirt', '#fbf6ea', .85), b); ball((.165, .05, .18), (0, .165, .15), w, b); o = lathe([(.19, .02), (.235, -.12), (.26, -.38), (.25, -.38), (.17, .0)], w, parent=b); o.scale.y = .9; _torus(.095, .030, (0, .01, .525), mat('nkr', '#2f6fd0', .8, sheen=.4), b); ball((.045, .03, .05), (0, .125, .495), mat('nkr', '#2f6fd0', .8, sheen=.4), b)
    c = mat('tqe', '#ffffff', .9, sheen=.4); cyl(.155, .13, (0, -.015, .31), c, .160, h); o = blob([((0, -.01, .44), (.20, .19, .09))] + [((.14 * math.cos(a), -.01 + .13 * math.sin(a), .46), (.085, .085, .085)) for a in [i * 2 * pi / 7 for i in range(7)]], .014, 5, 'tq'); o.data.materials.append(c); o.parent = h; m = mat('mst', '#5a3420', .6, bump=.6, bump_scale=70); [tube([(0, .176, .098), (q * .045, .172, .090), (q * .095, .146, .086), (q * .125, .125, .112), (q * .108, .128, .132)], .0155, m, h, [1, 1.15, .8, .5, .25]) for q in (1, -1)]; return p
def officer(face='happy', old=False):
    """French naval officer with a two-cornered hat."""
    p = person(skin='#f2c4a4', hair='#e8e4dc' if old else '#8a5a30', shirt='#24407e', pants='#f6f2e6', shoes='#15110e', style='curly', face=face, scale=1.06, stache='#e8e4dc' if old else '#8a5a30'); lids(p); tails(p, '#24407e', .38); cravat(p); b, h = p['body'], p['head']; [ball((.09, .075, .024), (q * .175, 0, .505), gold(), b, seg=24) for q in (1, -1)]; [ball(.014, (q * .055, .120, .14 + .09 * k), gold(), b, seg=10) for q in (1, -1) for k in range(4)]; k = mat('bic', '#1a1f33', .6, sheen=.5); o = ball((.265, .075, .155), (0, -.02, .315), k, h); ball((.27, .020, .150), (0, .050, .320), k, h); tube([(-.255, .068, .29), (-.16, .076, .42), (0, .078, .472), (.16, .076, .42), (.255, .068, .29)], .011, gold(), h); [ball((r, .012, r), (.0, .078 + .006 * i, .36), mat('cck%d' % i, c, .7), h, seg=20) for i, (r, c) in enumerate(((.050, '#d8303a'), (.034, '#ffffff'), (.018, '#2f5fc8')))]; old and bigb(h); return p
def bigb(h):
    from beards import bigbeard
    bigbeard(h, '#e8e4dc', .26)
def official(face='happy'):
    """Mexican official: green coat with gold, tricolour sash."""
    p = person(skin='#b87a50', hair='#15110e', shirt='#2f5f48', pants='#f0e8d4', shoes='#15110e', style='short', face=face, scale=1.03); lids(p); tails(p, '#2f5f48', .38); cravat(p); b, h = p['body'], p['head']; [tube([(.155, .062 + .004 * i, .47 - .030 * i), (.02, .145 + .004 * i, .27 - .030 * i), (-.155, .085 + .004 * i, .06 - .03 * i * .6)], .017, mat('ssh%d' % i, c, .6, sheen=.5), b) for i, c in enumerate(('#1f8a4a', '#ffffff', '#d0303a'))]; [ball((.082, .07, .022), (q * .175, 0, .505), gold(), b, seg=24) for q in (1, -1)]; [ball((.018, .05, .065), (q * .158, .03, .10), mat('hair', '#15110e', .6), h, seg=16) for q in (1, -1)]; return p
def king(face='happy'):
    p = person(skin='#f4ccb2', hair='#8a6a48', shirt='#b8283a', pants='#f6f2e6', shoes='#15110e', style='curly', face=face, scale=1.06); lids(p); cravat(p); b, h = p['body'], p['head']; w = mat('erm', '#fffdf6', .95, sheen=.8, bump=.6, bump_scale=30); _torus(.155, .055, (0, -.01, .49), w, b).scale = (1.25, .85, 1); o = lathe([(.19, .46), (.24, .1), (.31, -.5), (.30, -.5), (.2, .1)], mat('rob', '#b8283a', .8, sheen=.7), parent=b); o.scale.y = .8; [ball((.020, .010, .030), (.165 * math.cos(a) * 1.2, .165 * math.sin(a) * .9 + .0, .505), INK(), b, seg=10) for a in (.5, 1.2, 1.9, 2.6)]
    g = empty((0, -.01, .27), h); cyl(.165, .07, (0, 0, .035), gold(), .175, g); [(lathe([(.030, 0), (.0, .11)], gold(), (.168 * math.cos(a), .168 * math.sin(a), .065), g, 12), ball(.022, (.168 * math.cos(a), .168 * math.sin(a), .18), mat('rby', '#e0304a', .1, coat=1), g, seg=12)) for a in [i * 2 * pi / 8 for i in range(8)]]; ball((.145, .145, .09), (0, 0, .07), mat('vel', '#8a1f4a', .8, sheen=.8), g); return p
# ---------- goods ----------
def eclair(): g = empty(); ball((.13, .05, .042), (0, 0, .04), mat('chx', '#e0a050', .6, bump=.3, bump_scale=24), g, seg=24); ball((.118, .040, .024), (0, 0, .068), mat('cho', '#3f2015', .15, coat=1), g, seg=24); return g
def macaron(c='#ff9ab8'): g = empty(); m = mat('mc' + c, c, .5, sss=.3, bump=.15); [ball((.055, .055, .024), (0, 0, z), m, g, seg=20) for z in (.022, .062)]; cyl(.050, .020, (0, 0, .042), mat('mcr', '#fff6e4', .6), parent=g); return g
def croissant(): g = empty(); m = mat('crs', '#d8923f', .5, bump=.5, bump_scale=16, coat=.25, vary=.2); [ball((.050 - .010 * abs(k), .060 - .010 * abs(k), .046 - .009 * abs(k)), (.055 * k, .018 * k * k, .045), m, g, (0, 0, -.28 * k), 18) for k in (-2, -1, 0, 1, 2)]; return g
def slice_(s=1.0):
    """Wedge of cake, point towards -Y."""
    g = empty(); g.scale = (s,) * 3
    def wedge(z0, z1, m, r=.34, d=0): me = bpy.data.meshes.new('wg'); P = [(0, -.20 - d)] + [((r + d) * math.sin(a), -.20 + (r + d) * math.cos(a)) for a in (-.5, -.25, 0, .25, .5)]; n = 6; me.from_pydata([(x, y, z) for z in (z0, z1) for x, y in P], [], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]); me.materials.append(m); o = bpy.data.objects.new('wg', me); bpy.context.collection.objects.link(o); o.parent = g
    sp, cr = mat('spg', '#f2c878', .9, bump=.5, bump_scale=40), mat('icg', '#fffaf4', .4, coat=.4, sss=.2); wedge(0, .10, sp); wedge(.10, .125, mat('jam', '#e0304a', .2, coat=.8), .345); wedge(.125, .22, sp); wedge(.22, .27, cr, .35, .006); ball(.045, (0, .04, .31), mat('chr', '#e0203a', .1, coat=1), g, seg=20); tube([(0, .04, .35), (.02, .04, .42)], .005, mat('stm2', '#4f8a3a', .6), g); return g
def scroll(w=.5, h=.7, lines=(), rows=5, seal=True, z0=.1, prop=True):
    """Paper facing -Y, centre at origin."""
    g = empty(); pm = mat('prch', '#fbeecb', .9, bump=.15, bump_scale=8); box((w, .010, h), (0, 0, 0), pm, parent=g); [cyl(.018, w, (0, 0, q * h / 2), pm, parent=g, rot=(0, pi / 2, 0)) for q in (1, -1)]; [text(s, q, (0, -.010, z), m, parent=g, depth=.002) for s, q, z, m in lines]; [box((w * (.74 if k % 3 != 2 else .48), .002, .010), (0, -.007, z0 - k * .052), mat('gry2', '#a08a68', .9), parent=g) for k in range(rows)]; seal and ball((.045, .012, .045), (w * .3, -.01, -h * .38), mat('wax', '#b8202a', .25, coat=.8), g, seg=20); return g
def flag(cols, parent, w=.9, h=.6, vertical=True, emblem=False):
    """Waving flag; returns an update function."""
    L = []
    for i, c in enumerate(cols):
        n = 7; me = bpy.data.meshes.new('fl'); me.from_pydata([(w * (i + k / (n - 1)) / 3, 0, z) for z in (0, h) for k in range(n)], [], [(k, k + 1, n + k + 1, n + k) for k in range(n - 1)]); me.materials.append(mat('fg' + c, c, .8, sheen=.3)); o = bpy.data.objects.new('fl', me); bpy.context.collection.objects.link(o); o.parent = parent; L.append(o)
    em = ball((.075 * w, .02 * w, .075 * w), (w / 2, 0, h / 2), mat('egl', '#8a5a2a', .7), parent, seg=16) if emblem else None
    def up(t):
        for o in L:
            for v in o.data.vertices: v.co.y = .09 * (v.co.x / w) * math.sin(v.co.x / w * 7 - t * 7)
            o.data.update()
        if em: em.location.y = .045 * math.sin(3.5 - t * 7)
    return up
FR, MX = ('#2f5fc8', '#ffffff', '#d8303a'), ('#1f8a4a', '#ffffff', '#d0303a')
# ---------- places ----------
def day(e=.8): sky('#2f86e0', '#9fd0f4', '#fdf0dc', .95); sun((.80, .25, -.55), 4.2, '#ffe9c4', .02); bpy.context.scene.view_settings.exposure = e
def sea(y0=-20): m = water_mat('#1c86a8', .35, .6, .3, .10, 'seaw')[0]; box((900, 900, .2), (0, 430 + y0, -.1), m); cm = cloud_mat(); [cloud((x, 300, z), s, cm, i) for i, (x, z, s) in enumerate(((-90, 92, 26), (60, 120, 30), (120, 70, 22), (-20, 150, 20)))]
def ship(x, y, s=1.0, yaw=0): g = sailship(); g.location = (x, y, 0); g.scale = (s,) * 3; g.rotation_euler.z = yaw; f = empty((0, 2.4, 12.6), g); cyl(.05, 1.8, (0, 0, .4), mat('irn', '#23262c', .4), parent=f); q = empty((0, 0, -.2), f); up = flag(FR, q, 2.4, 1.5); [box((.06, .7, .5), (q_ * 2.24, y_, .95), mat('prt', '#1a1512', .9), parent=g) for q_ in (1, -1) for y_ in (-3.6, -1.8, 0, 1.8, 3.6)]; return g, up
def puffs(n, seed=1):
    R = RR(seed); m = mat('smk', '#f4f2ee', 1, sss=.4, emit=.08); C = [blob([((0, 0, 0), (.75, .6, .55))] + [((.7 * math.cos(a) * k, .5 * math.sin(a) * k, .35 * math.sin(a * 2.3 + j) * k), (.42, .40, .38)) for a, k in [(q * 2 * pi / 9 + j, .7 + .3 * ((q * 7 + j) % 3) / 2) for q in range(9)]], .09, 5, 'pf') for j in range(3)]; [(c.data.materials.append(m), setattr(c, 'location', (0, 0, -99))) for c in C]
    def cp(i): c = C[i % 3].copy(); bpy.context.collection.objects.link(c); c.rotation_euler = (0, .5 * math.sin(i), i * 1.7); return c
    return [(cp(i), R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(-1, 1), R.random()) for i in range(n)]
def fort(x=0, y=40, s=1.0):
    g = empty((x, y, 0)); g.scale = (s,) * 3; w = mat('frt', '#d8b988', .95, bump=1.0, bump_scale=1.6, vary=.3); box((22, 10, 5), (0, 5, 2.3), w, parent=g); boxes([((1.1, 1.0, .9), (-10.4 + 2.08 * i, .5, 5.2)) for i in range(11)], w, g); [(cyl(2.1, 7.2, (q * 11, .5, 3.4), w, 1.9, g), boxes([((.8, .6, .8), (q * 11 + 1.7 * math.cos(a), .5 + 1.7 * math.sin(a), 7.3)) for a in [k * pi / 4 for k in range(8)]], w, g)) for q in (1, -1)]; boxes([((.7, .1, .9), (-7.5 + 3 * i, -.02, 2.9)) for i in range(6)], mat('prt', '#1a1512', .9), g); box((26, 14, .8), (0, 4.5, .1), mat('rck', '#a8906a', .95, bump=1, bump_scale=1), parent=g, bevel=.2); cyl(.10, 7, (0, 3, 8), mat('irn', '#23262c', .4), parent=g); f = empty((.1, 3, 9.0), g); return g, flag(MX, f, 4.2, 2.6, True, True)
def shop(stock=True):
    """Inside the pastry shop: counter in front of the baker, shelves behind."""
    sky('#fff0d8', '#ffe6c4', '#f6dcb4', .6); bpy.context.scene.view_settings.exposure = .95; box((9, 9, .1), (0, 1, -.05), mat('tlf', '#c8683f', .6, bump=.2, vary=.25)); box((9, .2, 4.2), (0, 4.2, 2.1), mat('shw', '#f4b8a0', .9)); [box((.12, .03, 4.2), (-4.2 + .42 * i, 4.09, 2.1), mat('shs', '#fbd0bc', .9)) for i in range(21)]; wd = mat('shd', '#9a5f36', .5, coat=.3, bump=.15); [box((2.9, .36, .05), (0, 3.9, z), wd, bevel=.01) for z in (1.25, 1.75, 2.25)]; [box((.07, .38, 1.5), (q * 1.48, 3.9, 1.7), wd, bevel=.01) for q in (1, -1)]; box((2.6, .62, .92), (0, 2.1, .46), mat('ctr', '#2f8a94', .4, coat=.4), bevel=.02); box((2.75, .74, .06), (0, 2.08, .95), mat('mrb', '#fbf8f2', .15, coat=.8), bevel=.015); [box((.56, .02, .62), (-.95 + .635 * i, 1.78, .46), mat('ctr2', '#4fb0b4', .4, coat=.4), bevel=.01) for i in range(4)]; area((-1.8, -2.2, 3.2), (0, 2.4, 1), 2.0, 190, '#fff2da'); area((2.2, .2, 2.6), (0, 2.6, 1), 1.2, 60, '#ffd8a0'); area((0, 2.9, 3.4), (0, 3.9, 1.6), 1.2, 50, '#fff0d8')
    if stock:
        B = [croissant(), eclair(), macaron(), macaron('#8fd8b0'), tart(1.1), macaron('#ffd25a')]; [setattr(b, 'location', (0, 0, -60)) for b in B]
        for r, z in enumerate((1.275, 1.775, 2.275)):
            for i in range(9): o = clone_tree(B[(i // 3 + r * 2) % 6]); o.location = (-1.2 + .30 * i, 3.86, z); o.scale = (1.15,) * 3
def counter_goods(): c = cake(.75); c.location = (-.72, 2.05, .98); t = empty((.72, 2.05, .98)); lathe([(.06, 0), (.03, .05), (.03, .20), (.22, .22), (.22, .235), (0, .225)], mat('std', '#f0f4f6', .2, coat=.8), parent=t); E = [eclair() for _ in range(5)]; [(setattr(e, 'parent', t), setattr(e, 'location', ((-.06, .06, 0, -.03, .03)[i] * 1.3, (-.05, -.05, .07, .01, .01)[i] * 1.2, (.235, .235, .235, .32, .32)[i])), setattr(e, 'scale', (1, 1, 1))) for i, e in enumerate(E)]; return c, t
def plaza():
    """Colourful street near Mexico City, volcano behind."""
    day(.82); box((90, 120, .2), (0, 30, -.1), mat('cbl', '#d8b890', .95, bump=.8, bump_scale=3, vary=.3)); k = mat('vol', '#7a86a8', .95, bump=.8, bump_scale=.2); lathe([(70, 0), (42, 14), (20, 34), (6, 50), (4, 49), (0, 48)], k, (22, 190, -2)); lathe([(13.5, 41), (6.2, 50.3), (4, 49.3), (0, 48.5)], mat('sno', '#ffffff', .8), (22, 190, -2)); C = ('#e8743a', '#3f9ac8', '#f0c040', '#d8527a', '#5aa860'); td = mat('tlr', '#b8502f', .8, bump=.5, bump_scale=5)
    for i, (x, y, w, h) in enumerate(((-5.4, 9, 4, 3.6), (5.6, 9.5, 4.4, 3.4), (-6.2, 14, 4, 4.2), (6.4, 15, 4, 4.4))): c = C[(i + 1) % 5]; box((w, 4, h), (x, y, h / 2), mat('ado' + c, c, .95, bump=.4, bump_scale=3, vary=.15)); box((w + .4, 4.4, .25), (x, y, h + .1), td); [(box((.8, .1, 1.2), (x + d, y - 2.02, 1.9), mat('shtr', '#2f5f6a', .6)), box((.95, .08, .1), (x + d, y - 2.05, 1.25), mat('wht', '#ffffff', .7))) for d in (-1, 1)]
    g = empty((0, 7.5, 0)); box((3.8, 4, 3.3), (0, 2, 1.65), mat('adoS', '#f8d8c0', .95, bump=.4, bump_scale=3), parent=g); box((4.2, 4.4, .25), (0, 2, 3.4), td, parent=g); box((.95, .1, 2.1), (-.95, -.02, 1.05), mat('drs', '#2f8a94', .4, coat=.4), parent=g, bevel=.02); box((1.5, .08, 1.2), (.75, -.01, 1.45), mat('wly2', '#ffe2a0', .2, emit=.9), parent=g); [box(s, (.75 + a, -.05, 1.45 + b), mat('wht', '#ffffff', .7), parent=g) for s, a, b in (((1.6, .07, .08), 0, .62), ((1.6, .07, .08), 0, -.62), ((.08, .07, 1.3), .77, 0), ((.08, .07, 1.3), -.77, 0))]; n = 9; [box((2.0 / n, .75, .03), (.75 - 1.0 + 2.0 * (i + .5) / n, -.36, 2.28), mat('awn%d' % (i % 2), ('#e0453a', '#fff6e8')[i % 2], .8), (-.38 * -1, 0, 0), g) for i in range(n)]; box((2.5, .10, .52), (0, -.06, 2.85), mat('sgb', '#2f5f8a', .5, coat=.3), parent=g, bevel=.03); text('PASTELES', .34, (0, -.13, 2.85), mat('sgt', '#fff6d8', .5, emit=.4), parent=g, depth=.008)
    for j, (y, z) in enumerate(((5.5, 3.9), (4.2, 4.3))): tube([(-5, y, z + .5), (0, y, z), (5, y, z + .5)], .010, INK()); [box((.34, .01, .26), (x, y, z + .5 * (x / 5) ** 2 - .15), mat('pp%d' % (i % 5), ('#ff5a8a', '#ffd23f', '#4ac8e0', '#7adf7a', '#ff8a3a')[i % 5], .8)) for i, x in enumerate([-4.4 + .44 * q for q in range(21)])]
    [(lathe([(.16, 0), (.20, .05), (.27, .38), (.24, .38), (.1, .1)], mat('pot', '#c8683f', .8), (x, y, 0)), [tube([(x, y, .35), (x + .18 * math.cos(a), y + .18 * math.sin(a), .75), (x + .36 * math.cos(a), y + .36 * math.sin(a), .88)], .045, mat('agv', '#5a9a7a', .7), None, [1.2, 1, .1]) for a in [k * 2 * pi / 9 for k in range(9)]]) for x, y in ((-2.35, 6.6), (2.35, 6.6))]; return g
def palace(c='#3f5f9a'):
    sky('#fff0d8', '#ffe8cc', '#f4dcb8', .55); bpy.context.scene.view_settings.exposure = .95; box((10, 10, .1), (0, 1, -.05), mat('mfl', '#f0e4d0', .15, coat=.7, vary=.1)); boxes([((.7, .7, .012), (-3.5 + 1.4 * i + .7 * (j % 2), -2 + .7 * j, .0)) for i in range(6) for j in range(9)], mat('mfd', '#8a4a3a', .2, coat=.7)); box((10, .2, 5), (0, 4.3, 2.5), mat('pal' + c, c, .8)); g = gold(); [[box((w, .04, .05), (x, 4.17, z), g) for z in (.5, 3.4)] + [box((.05, .04, 2.9), (x + q * w / 2, 4.17, 1.95), g) for q in (1, -1)] for x, w in ((-2.3, 1.5), (0, 2.2), (2.3, 1.5))]; [cyl(.085, 3.7, (q * 1.28 + .115 * (k - 1.5), 4.03 + .03 * (k % 2), 1.9), mat('crt' + c, '#b8283a', .9, sheen=.6)) for q in (1, -1) for k in range(4)]; [cyl(.035, 1.0, (q * 1.28, 4.0, 3.72), gold(), rot=(0, pi / 2, 0)) for q in (1, -1)]; [box((.50, .22, .07), (q * 1.28, 4.03, 1.5), gold(), bevel=.02) for q in (1, -1)]; area((-1.8, -2.2, 3.4), (0, 2.4, 1), 2.0, 190, '#fff2da'); area((2.2, .2, 2.6), (0, 2.6, 1), 1.2, 60, '#ffd8a0')
def dsk(y=1.95, w=2.0): box((w, .8, .07), (0, y, .80), mat('dkt', '#6a3a20', .3, coat=.6, bump=.1), bevel=.02); box((w - .15, .68, .76), (0, y + .02, .39), mat('dkb', '#7a4526', .4, coat=.4), bevel=.02); [box((.52, .02, .5), (-.6 + .6 * i, y - .33, .40), mat('dkt', '#6a3a20', .3, coat=.6), bevel=.01) for i in range(3)]
# ---------- shots ----------
def s_fleet():
    """Ships in a line, smoke drifting."""
    day(); sea(); S = [ship(x, y, s, 1.35) for x, y, s in ((-7, 26, 1), (9, 40, 1), (-14, 58, 1))]; P = puffs(108); cam = Cam(36)
    def f(t, T):
        for i, (g, up) in enumerate(S): g.location.z = .12 * math.sin(t * 2 + i); g.rotation_euler.y = .02 * math.sin(t * 1.6 + i); up(t)
        for i, (o, a, b, c, q) in enumerate(P):
            j = i % 3; g = S[j][0]; v = t + .5 - (i // 3 % 6) * .32 - .12 * q; k = max(0, v); o.location = (g.location.x - 6 + 2.4 * (i // 3 % 6) + a * (.3 + k), g.location.y - 3.0 - 2.2 * (1 - math.exp(-2 * k)) + b, 1.4 + c * .5 + .9 * k) if v > 0 else (0, 0, -99); r = (.32 + .7 * (1 - math.exp(-1.6 * k))) * (.6 + .6 * q); o.scale = (r, r, r)
        cam.put(lerp((-3, -3, 4.2), (1.5, -1, 3.8), ease(t / T)), (1, 30, 6.2), None, .05, t)
    return f
def s_fort():
    day(); sea(); g, up = fort(0, 34, 1.0); P = puffs(64, 4); pm = mat('plm', '#8a6238', .9, bump=.6); cam = Cam(36)
    def f(t, T):
        up(t)
        for i, (o, a, b, c, q) in enumerate(P): k = t + 1.2 * q; o.location = (a * 15 + 1.2 * k, 27 + b * 2, 1.0 + .7 * k + .5 * c); r = .35 + .5 * q + .22 * k; o.scale = (r, r, r)
        cam.put(lerp((-4, 2, 3.2), (-1, 6, 3.6), ease(t / T)), (0, 34, 6.4), None, .05, t)
    return f
def s_about():
    """This. This is why."""
    day(); sea(); box((30, 12, 1), (0, 4, -.2), mat('dck', '#a8764a', .8, bump=.5, bump_scale=2, vary=.3)); g = empty((0, 2.4, .3)); cyl(.34, .9, (0, 0, .45), mat('mrb', '#fbf8f2', .15, coat=.8), .30, g); cyl(.42, .08, (0, 0, .94), mat('mrb', '#fbf8f2', .15, coat=.8), parent=g); s = slice_(1.55); s.parent = g; s.location = (0, -.02, .98); S = ship(-6, 46, 1, 1.5); S2 = ship(13, 60, 1, 1.5); P = puffs(44, 6); cam = Cam(33)
    def f(t, T):
        s.rotation_euler.z = .5 + 1.2 * t; S[1](t); S2[1](t)
        for o, a, b, c, q in P: k = t + q; o.location = (-6 + a * 9 + k, 41 + b, 2 + k + c); r = .4 + .6 * q + .25 * k; o.scale = (r, r, r)
        cam.put(lerp((.35, -.8, 1.75), (.0, .2, 1.72), ease(t / T)), (0, 2.4, 1.50), None, .006, t)
    return f
def s_started():
    shop(); counter_goods(); p = chef('happy'); s = slice_(.9); cam = Cam(33)
    def f(t, T): stand(p); cam_face(p, 0, 2.72, 0, .1 * math.sin(t * 2)); u = ease((t - .3) / .35); arm(p, 0, .6 + 1.2 * u, -.05, 1.1 - .7 * u); arm(p, 1, .55, .35, 1.7); h = hnd(p, 0, (0, .03, -.30)); s.location = (h.x, h.y - .02, h.z + .05); s.rotation_euler.z = -.6; p['head'].rotation_euler = (.03, .08 * math.sin(t * 5), -.15 * u); blink_p(p, t, (.5, 1.5)); cam.put(lerp((.3, -.9, 1.65), (.05, -.45, 1.6), ease(t / T)), (.02, 2.6, 1.34), None, .006, t)
    return f
def s_baker():
    """Meet Remontel: he decorates a cake."""
    shop(); c, t_ = counter_goods(); c.location = (.24, 1.95, .98); c.scale = (.68,) * 3; p = chef('happy'); b = empty(); lathe([(.0, 0), (.006, .0), (.055, .16), (.05, .20), (0, .22)], mat('ppg', '#fff0d0', .7), parent=b); D = [ball(.026, (0, 0, -9), mat('icp', '#ff9ab8', .4, coat=.4), seg=12) for _ in range(12)]; cam = Cam(33)
    def f(t, T):
        stand(p); a = -1.9 + t * .9; cam_face(p, -.18, 2.72, 0, 0); arm(p, 0, 1.45 + .06 * math.sin(t * 9), -.12, .55); arm(p, 1, 1.0, -.20, 1.0); h = hnd(p, 0, (0, .06, -.30)); b.location = (h.x - .03, h.y - .02, h.z - .10); b.rotation_euler = (.3, .25, 0); p['head'].rotation_euler = (.26 - .3 * ease((t - 2.5) / .3), .05 * math.sin(t * 2), .15 * math.sin(t * 1.5)); blink_p(p, t, (.7, 1.9, 3.2))
        for i, o in enumerate(D): w = i * 2 * pi / 12; k = ease((t - .3 - .2 * i) / .12); o.location = (.24 + .15 * math.cos(w - pi / 2), 1.95 + .15 * math.sin(w - pi / 2), .98 + .68 * .70) if k > 0 else (0, 0, -9); o.scale = (max(.001, k),) * 3
        cam.put(lerp((.45, -.7, 1.75), (-.1, -.25, 1.60), ease(t / T)), (.0, 2.5, 1.36), None, .006, t)
    return f
def s_mexico():
    plaza(); p = chef('happy'); cam = Cam(33)
    def f(t, T): z = stand(p); cam_face(p, -.35, 6.0, 0, .1); arm(p, 1, 2.7, -.25 - .2 * math.sin(t * 9), .25); arm(p, 0, .5, .35, 1.6); p['head'].rotation_euler = (-.03, .08 * math.sin(t * 4), 0); blink_p(p, t, (.6, 1.8)); cam.put(lerp((1.6, -2.8, 2.7), (.3, -.6, 2.1), ease(t / T)), lerp((.2, 8, 3.2), (0, 8, 2.05), ease(t / T)), None, .008, t)
    return f
def s_looted():
    """Everything gone, he says."""
    shop(False); p = chef('sad'); R = RR(3); cr = mat('crs', '#d8923f', .5); [ball((R.uniform(.008, .022),) * 3, (R.uniform(-1.2, 1.2), R.uniform(1.8, 2.3), .985), cr, seg=8) for _ in range(46)]; [ball((R.uniform(.01, .025),) * 3, (R.uniform(-1.3, 1.3), 3.8 + R.uniform(-.08, .1), (1.285, 1.785, 2.285)[i % 3]), cr, seg=8) for i in range(36)]; q = croissant(); q.location = (.9, 3.86, 1.775); q.rotation_euler.z = .6; pl = cyl(.24, .02, (-.6, 2.05, .99), mat('std', '#f0f4f6', .2, coat=.8)); [tube([(x, 4.06, z), (x + .18, 4.02, z + .10), (x + .36, 4.06, z)], .003, mat('web2', '#ffffff', .8, emit=.1)) for x, z in ((-1.4, 2.5),)]; cam = Cam(33)
    def f(t, T): stand(p); u = ease((t - .2) / .3); cam_face(p, .0, 2.72, 0, 0); [arm(p, i, .35 + .5 * u, .45 + .35 * u, .5 + .6 * u) for i in (0, 1)]; p['head'].rotation_euler = (.0, .0, .45 * math.sin(t * 3.2)); blink_p(p, t, (.4, 1.4)); cam.put(lerp((.15, -.15, 1.55), (.0, -.9, 1.70), ease(t / T)), (.0, 2.8, 1.38), None, .006, t)
    return f
def tag(s, sz=.30, w=1.35):
    g = empty(); c = mat('tg', '#ffe27a', .7); box((w, .035, .55), (0, 0, 0), c, parent=g, bevel=.03); _torus(.05, .014, (-w / 2 + .12, -.025, .14), gold(), g, (pi / 2, 0, 0)); text(s, sz, (.04, -.03, -.03), RED(), parent=g, depth=.012); return g
def s_worth():
    """Price tag on the whole shop."""
    plaza(); g = tag('1,000', .30); tube([(-.55, .0, .14), (-.35, .15, .65), (0, .25, .95)], .010, INK(), g); cam = Cam(33)
    def f(t, T): u = ease((t - .5) / .25); g.location = (0, 6.35, lerp(4.5, 1.25, u)); k = max(0, t - .75); a = .25 * math.exp(-1.6 * k) * math.sin(k * 9); g.rotation_euler = (0, a, 0); g.scale = (1.35,) * 3; cam.put(lerp((.5, .0, 2.0), (.1, .9, 1.9), ease(t / T)), (0, 8, 1.95), None, .006 + .03 * bl(t - .75, .12), t)
    return f
def s_asks():
    """Sixty times that."""
    shop(False); p = chef('happy'); w = .46; pm = mat('prch', '#fbeecb', .9, bump=.15, bump_scale=8); N = 26; L = []
    for i in range(N): b = box((w, .008, .105), (0, 0, -9), pm); i % 2 == 0 and box((w * .7, .002, .012), (0, -.006, 0), mat('gry2', '#a08a68', .9), parent=b); L.append(b)
    top = empty(); text('60,000', .115, (0, -.012, -.10), RED(), parent=top, depth=.003); cam = Cam(33)
    def f(t, T):
        stand(p); cam_face(p, 0, 2.72, 0, 0); [arm(p, i, 1.30, -.03, .85) for i in (0, 1)]; p['head'].rotation_euler = (-.06, .07 * math.sin(t * 7), 0); blink_p(p, t, (.3, 1.2)); top.location = (0, 1.985 + .22, 1.34); n = ease((t - .15) / .9) * N
        for i, b in enumerate(L): s = .10 * i; y, z, r = (2.22, 1.34 - s, 0) if s < .32 else ((2.22 - (s - .32), 1.0, pi / 2) if s < .85 else ((1.69, .97 - (s - .85), 0) if s < 1.78 else (1.69 - (s - 1.78), .02, pi / 2))); b.location = (0, y, z) if i < n else (0, 0, -9); b.rotation_euler = (-r, 0, 0)
        cam.put(lerp((.15, -.2, 1.65), (.35, -1.3, 1.95), ease(t / T)), lerp((0, 2.4, 1.50), (0, 2.2, 1.05), ease(t / T)), None, .006, t)
    return f
def stampno(big=False, face='sad', c='#7a3f3a'):
    palace(c); dsk(); p = official(face); s = scroll(.62, .86, [('BILL', .13, .30, INK()), ('600,000' if big else '60,000', .135, .12, RED())], 6, True, -.02); s.location = (0, 1.52, 1.02); s.rotation_euler.x = -.25; n = text('NO', .34, (0, 0, 0), mat('nos', '#c8202a', .5, emit=.35), depth=.014); n.parent = s; return p, s, n
def s_no():
    p, s, n = stampno(); cam = Cam(33)
    def f(t, T): stand(p); cam_face(p, 0, 2.55, 0, 0); u = ease((t - .25) / .14); arm(p, 1, lerp(2.6, 1.35, u), -.25, .25); arm(p, 0, .6, .25, 1.5); p['head'].rotation_euler = (.1, 0, .35 * math.sin(t * 7)); blink_p(p, t, (.15, .9)); k = lerp(2.2, 1, ease((t - .33) / .1)); n.scale = (k,) * 3; n.location = (0, -.03 - .5 * (k - 1), -.10); n.rotation_euler = (pi / 2, .2, 0); n.hide_render = t < .33; cam.put(lerp((.2, -.9, 1.65), (.05, -.6, 1.6), ease(t / T)), (0, 2.1, 1.36), None, .006 + .035 * bl(t - .42, .1), t)
    return f
def s_king():
    """Dear King."""
    palace(); p = king('wow'); th = empty((0, 2.75, 0)); [box(s, l, mat('thr', '#8a1f3a', .7, sheen=.6), parent=th, bevel=.04) for s, l in (((.9, .16, 1.9), (0, .30, 1.0)), ((.9, .7, .16), (0, -.05, .48)))]; [(box((.10, .18, 2.0), (q * .47, .30, 1.0), gold(), parent=th, bevel=.03), ball(.09, (q * .47, .30, 2.08), gold(), th), box((.10, .7, .10), (q * .47, -.05, .78), gold(), parent=th, bevel=.03)) for q in (1, -1)]; e = scroll(.40, .52, [], 7, False, .17); cam = Cam(33)
    def f(t, T): cam_face(p, 0, 2.62, -.30, 0); sit(p, .10, -1.45, 1.5); [arm(p, i, 1.15, -.22, .85) for i in (0, 1)]; e.location = (0, 2.06, 1.02 + .01 * math.sin(t * 6)); e.rotation_euler = (.25, 0, pi); p['head'].rotation_euler = (.16 - .2 * ease((t - 1.1) / .2), .0, .14 * math.sin(t * 9) * (t < 1.1)); blink_p(p, t, (.5, 1.25)); cam.put(lerp((.3, -.9, 1.55), (.05, -.4, 1.50), ease(t / T)), (0, 2.5, 1.20), None, .006, t)
    return f
def s_adds():
    """Everyone has something to add."""
    palace(); dsk(); p = officer('wow'); E = copies([env(i) for i in range(3)], 90); R = RR(5); Q = [(R.uniform(-.9, .9), 1.95 + R.uniform(-.28, .30), .85 + .0055 * i * (.6 + .8 * R.random()), R.uniform(0, 6)) for i in range(90)]; cam = Cam(33)
    def f(t, T):
        stand(p); cam_face(p, 0, 2.62, 0, 0); k = ease(t / 1.6); [arm(p, i, 1.0 + 1.3 * k + .2 * math.sin(t * 9 + i * 2), .15, .8) for i in (0, 1)]; p['head'].rotation_euler = (-.05, .05 * math.sin(t * 9), .35 * math.sin(t * 5)); blink_p(p, t, (.5, 1.5))
        for i, (o, (x, y, z, a)) in enumerate(zip(E, Q)): v = (t - .05 - .018 * i) / .35; o.location = (x * lerp(1.5, 1, ease(v)), y, lerp(3.4, z, ease(v))) if v > 0 else (0, 0, -9); o.scale = (1.25,) * 3; o.rotation_euler = (pi / 2 + .12 * math.sin(a * 7) + 2 * (1 - ease(v)), .12 * math.cos(a * 5), a)
        cam.put(lerp((.3, -1.1, 1.75), (.05, -.8, 1.7), ease(t / T)), (0, 2.1, 1.28), None, .006, t)
    return f
def s_bill():
    """The bill rolls down the stairs."""
    palace(); st = mat('str', '#7f97c4', .3, coat=.5); rd = mat('cpt', '#b8283a', .95, sheen=.6); N = 9; [box((4.6, .42, .20), (0, 3.9 - .40 * i, 1.86 - .20 * i), st, bevel=.01) for i in range(N)]; box((4.6, 1.2, .2), (0, 4.4, 1.86), st); pm = mat('prch', '#fbeecb', .9, bump=.15, bump_scale=8); P = [(0, 4.1 - .01, 1.98)]
    path = [(4.2, 1.975)];
    for i in range(N): y = 3.9 - .40 * i; z = 1.975 - .20 * i; path += [(y - .225, z), (y - .225, z - .20)]
    path += [(-1.6, .175 - .0)]; path[-2] = (path[-2][0], .03); path[-1] = (-1.6, .03); cum = [0]; [cum.append(cum[-1] + math.dist(a, b)) for a, b in zip(path, path[1:])]
    def at(s): i = next((j for j in range(1, len(cum)) if cum[j] >= s), len(cum) - 1); u = min(1, max(0, (s - cum[i - 1]) / max(1e-6, cum[i] - cum[i - 1]))); return path[i - 1][0] + (path[i][0] - path[i - 1][0]) * u, path[i - 1][1] + (path[i][1] - path[i - 1][1]) * u
    M = 110; D = cum[-1] / M; S = []
    for i in range(M): (y0, z0), (y1, z1) = at(i * D), at((i + 1) * D); b = box((1.1, math.dist((y0, z0), (y1, z1)) + .012, .010), (0, (y0 + y1) / 2, (z0 + z1) / 2 + .012), pm); b.rotation_euler.x = math.atan2(z1 - z0, y1 - y0); i % 3 == 0 and box((.8, .014, .004), (0, 0, .007), mat('gry2', '#a08a68', .9), parent=b); S.append(b)
    r = cyl(.16, 1.12, (0, 0, 0), pm, rot=(0, pi / 2, 0)); cam = Cam(33)
    def f(t, T): k = ease(t / 1.75) * .94 + .02; n = k * M; [setattr(o, 'hide_render', i > n) for i, b in enumerate(S) for o in (b, *b.children)]; y, z = at(k * cum[-1]); q = .30 - .18 * k; r.scale = (q / .16, q / .16, 1); r.location = (0, y - .02, z + q + .01); r.rotation_euler = (t * 14, pi / 2, 0) if 0 else (0, pi / 2, 0); cam.put(lerp((.7, -2.6, 2.3), (.3, -3.6, 1.7), ease(t / T)), lerp((0, 3.6, 1.8), (0, 1.5, .95), ease(t / T)), None, .008, t)
    return f
def s_six():
    """That number."""
    palace(); s = scroll(1.15, 1.5, [('LE BILL' if 0 else 'THE BILL', .15, .52, INK()), ('600,000', .245, .20, RED()), ('PESOS', .12, -.02, INK())], 7, True, -.18); cam = Cam(33)
    def f(t, T): s.location = (0, 1.9, 1.05); k = .9 + .1 * ease(t / .3) ; s.scale = (k,) * 3; s.rotation_euler = (-.05, 0, .05 * math.sin(t * 3)); cam.put(lerp((.3, -1.3, 1.2), (.0, -.85, 1.15), ease(t / T)), (0, 1.9, 1.12), None, .006, t)
    return f
def s_still():
    p, s, n = stampno(True); cam = Cam(33); L = [n] + [n.copy() for _ in range(3)]; [(bpy.context.collection.objects.link(o)) for o in L[1:]]; X = ((0, -.10, .2), (-.12, .22, -.25), (.13, -.30, -.1), (.02, .08, .35))
    def f(t, T):
        stand(p); cam_face(p, 0, 2.55, 0, 0); a = abs(math.sin((t - .05) * pi / .26)); arm(p, 1, 1.35 + .9 * a, -.25, .25); arm(p, 0, .6, .25, 1.5); p['head'].rotation_euler = (.1, 0, .45 * math.sin(t * 10)); blink_p(p, t, (.5,))
        for i, (o, (x, z, r)) in enumerate(zip(L, X)): h = .30 + .26 * i; k = .8 * lerp(2.0, 1, ease((t - h + .09) / .09)); o.scale = (k,) * 3; o.location = (x, -.03 - .012 * i, z); o.rotation_euler = (pi / 2, r, 0); o.hide_render = t < h - .09
        cam.put(lerp((.05, -.7, 1.6), (.2, -.9, 1.65), ease(t / T)), (0, 2.1, 1.36), None, .006 + .02 * sum(bl(t - .30 - .26 * i, .07) for i in range(4)), t)
    return f
def s_ships():
    """All sails up."""
    day(); sea(); S = [ship(x, y, 1, .12 + .05 * i) for i, (x, y) in enumerate(((.5, 30), (-11, 44), (12, 48), (-4, 66)))]; cam = Cam(34)
    def f(t, T):
        for i, (g, up) in enumerate(S): g.location.y = (30, 44, 48, 66)[i] - 3.2 * t; g.location.z = .25 * math.sin(t * 2.6 + i); g.rotation_euler.x = .03 * math.sin(t * 2.6 + i + 1); up(t)
        cam.put(lerp((-2.0, 2, 1.9), (-1.0, 3, 1.7), ease(t / T)), (.3, 30, 7.0), None, .05, t)
    return f
def s_port():
    """A new flag over the harbour."""
    day(); sea(); g, up = fort(0, 34, 1.0); [q.__setattr__('hide_render', True) for q in g.children_recursive if q.name.startswith('fl') or q.name.startswith('egl')]; h = empty((.1, 3, 5.5), g); u2 = flag(FR, h, 4.2, 2.6); [setattr(b, 'hide_render', True) for b in g.children_recursive if b.type == 'MESH' and b.data.materials and b.data.materials[0] and b.data.materials[0].name.startswith('egl')]; S = ship(-10, 24, .8, 1.2); cam = Cam(36)
    def f(t, T): u2(t); S[1](t); h.location.z = lerp(6.0, 9.0, ease(t / .6)); cam.put(lerp((-2, 8, 3.2), (-1, 10, 4.0), ease(t / T)), (0, 34, 7.8), None, .04, t)
    return f
def s_war():
    """A declaration, with a very firm seal."""
    palace('#7a3f3a'); dsk(); p = official('sad'); s = scroll(.95, 1.15, [('WAR', .30, .30, RED()), ('1838', .16, .06, INK())], 6, False, -.10); w = ball((.10, .03, .10), (0, 0, -9), mat('wax', '#b8202a', .25, coat=.8), seg=28); cam = Cam(33)
    def f(t, T): stand(p); cam_face(p, 0, 2.55, 0, 0); [arm(p, i, 1.9, .05, .35) for i in (0, 1)]; p['head'].rotation_euler = (.08, 0, .2 * math.sin(t * 5)); blink_p(p, t, (.3,)); s.location = (0, 1.95, 1.06 if 0 else 1.42 - .46); s.rotation_euler.x = -.05; u = ease((t - .55) / .12); w.location = (.28, lerp(1.2, 1.92, u), .58) if t > .5 else (0, 0, -9); cam.put(lerp((.25, -1.0, 1.5), (.05, -.65, 1.45), ease(t / T)), (0, 2.1, 1.28), None, .006 + .02 * bl(t - .67, .1), t)
    return f
def s_pen():
    """Sign here."""
    palace('#4f7a6a'); dsk(1.6, 2.2); s = scroll(1.15, 1.3, [('WE WILL PAY', .145, .44, INK()), ('600,000', .20, .17, RED())], 4, True, .0); q = empty(); ball((.045, .010, .24), (0, 0, .30), mat('fth', '#ffffff', .8, sheen=.5), q, (0, .1, 0), 20); cyl(.008, .18, (0, 0, .06), INK(), .003, q); P = [(-.38 + .050 * i, -.34 + .075 * math.sin(i * 1.9) * (1 if i % 3 else .4)) for i in range(15)]; D = [tube([(a[0], -.012, a[1]), (b[0], -.012, b[1])], .010, mat('blu7', '#1f4fb0', .7), s) for a, b in zip(P, P[1:])]; cam = Cam(33)
    def f(t, T): s.location = (0, 1.5, 1.45 - .1); s.rotation_euler.x = -.10; n = min(13.99, max(0, (t - .15) / 1.0 * 14)); [setattr(o, 'hide_render', i >= n) for i, o in enumerate(D)]; i = int(n); u = n - i; a, b = P[i], P[min(14, i + 1)]; x, z = lerp(a, b, u); q.location = (x, 1.45, 1.35 + z + .0); q.rotation_euler = (.5, .55, 0); cam.put(lerp((.2, -1.15, 1.45), (.0, -.8, 1.35), ease(t / T)), (0, 1.5, 1.34), None, .005, t)
    return f
def s_shake():
    palace('#4f7a6a'); a, b = officer('happy'), official('happy'); cam = Cam(33)
    def f(t, T): s = .07 * math.sin(t * 15) * (t < 1.1); stand(a); stand(b); cam_face(a, -.45, 2.5, 0, .95); cam_face(b, .45, 2.5, 0, -.95); arm(a, 1, 1.15 + s, -.12, .25); arm(b, 0, 1.15 + s, -.12, .25); a['head'].rotation_euler = (.03, .05 * math.sin(t * 8), -.3); b['head'].rotation_euler = (.03, 0, .3 - .9 * ease((t - 1.0) / .25)); blink_p(a, t, (.5,)); blink_p(b, t, (.8, 1.4)); cam.put(lerp((.2, -.95, 1.5), (.0, -.6, 1.48), ease(t / T)), (0, 2.5, 1.26), None, .006, t)
    return f
def s_never():
    """One moth."""
    palace('#4f7a6a'); dsk(1.9); g = empty((0, 1.8, .84)); w = mat('chst', '#8a5230', .5, bump=.3, coat=.3); [box(s, l, w, parent=g, bevel=.01) for s, l in (((.9, .05, .42), (0, -.28, .21)), ((.9, .05, .42), (0, .28, .21)), ((.05, .6, .42), (-.43, 0, .21)), ((.05, .6, .42), (.43, 0, .21)), ((.9, .6, .04), (0, 0, .02)))]; [box((.07, .60, .44), (x, -.005, .215), gold(), parent=g, bevel=.01) for x in ()]; [box((.08, .02, .42), (x, -.312, .21), gold(), parent=g) for x in (-.28, .28)]; box((.14, .03, .16), (0, -.315, .30), gold(), parent=g, bevel=.01); d = empty((0, .28, .42), g); box((.94, .62, .08), (0, -.31, .04), w, parent=d, bevel=.02); text('FRANCE', .12, (0, -.31, .14), mat('sgt', '#fff6d8', .5, emit=.3), parent=g, depth=.004); m = empty(); ball((.02, .05, .02), (0, 0, 0), mat('mth', '#b8a890', .9), m, seg=12); W = [empty((q * .015, 0, .01), m) for q in (1, -1)]; [ball((.055, .045, .005), (q * .055, .01, 0), mat('mtw', '#e8dcc8', .9), W[i], seg=16) for i, q in enumerate((1, -1))]; cam = Cam(33)
    def f(t, T): d.rotation_euler.x = -1.9 * ease((t - .15) / .35); v = max(0, t - .5); m.location = (.25 * math.sin(v * 4), 1.75 + .1 * math.cos(v * 5), .95 + .75 * v + .04 * math.sin(v * 17)); m.rotation_euler = (.5, 0, math.sin(v * 3)); m.scale = (1.7,) * 3; [setattr(x, 'rotation_euler', (0, (1, -1)[i] * .9 * math.sin(t * 40), 0)) for i, x in enumerate(W)]; cam.put(lerp((.3, -.7, 1.75), (.05, -.45, 1.75), ease(t / T)), (0, 1.9, 1.22), None, .006, t)
    return f
def s_back():
    """Years later, same ship."""
    day(); sea(); g, up = ship(1.5, 24, 1, .1); web = mat('web2', '#ffffff', .8, emit=.1); box((9, 6, .6), (0, 5, .0), mat('dck', '#a8764a', .8, bump=.5, bump_scale=2, vary=.3)); o = officer('sad', True); cam = Cam(33)
    def f(t, T): g.location.y = 24 - 1.5 * t; g.location.z = .2 * math.sin(t * 2.6); up(t); z = walk(o, t, 1.8, .35); cam_face(o, -.45, 4.6 - .9 * t, .33 + z, .1); o['head'].rotation_euler = (.0, .04 * math.sin(t * 7), 0); blink_p(o, t, (.6,)); cam.put(lerp((.3, -1.3, 1.7), (.1, -1.6, 1.7), ease(t / T)), (.1, 8, 2.9), None, .01, t)
    return f
def s_angry():
    """Still have the bill."""
    day(); sea(); box((9, 6, .6), (0, 5, .0), mat('dck', '#a8764a', .8, bump=.5, bump_scale=2, vary=.3)); ship(6, 40, 1, .4); o = officer('sad', True); s = scroll(.48, .60, [('BILL', .13, .18, INK()), ('600,000', .105, .03, RED())], 4, True, -.07); area((-.5, -2, 2.4), (0, 3, 1.5), 1.6, 120, '#fff0dc'); cam = Cam(33)
    def f(t, T): k = math.sin(t * 14) * (t < 1.3); stand(o); cam_face(o, .05, 3.0, .31, 0); arm(o, 0, 1.65 + .15 * k, .55, .30); arm(o, 1, .5, .35, 1.7); h = hnd(o, 0, (0, .05, -.33)); s.location = (h.x - .20, h.y - .06, h.z - .02); s.rotation_euler = (0, .10 * k, 0); o['head'].rotation_euler = (.05, 0, .12 * k); blink_p(o, t, (.3, 1.5)); cam.put(lerp((.2, -.6, 1.75), (.12, -.2, 1.75), ease(t / T)), (.12, 3, 1.62), None, .006, t)
    return f
def s_tip():
    """One coin."""
    shop(); counter_goods(); j = empty((.0, 1.85, .98)); gl = bpy.data.materials.get('jarx') or None; lathe([(.0, .005), (.15, .005), (.17, .03), (.17, .30), (.13, .36), (.135, .39), (.125, .39), (.12, .36), (.16, .30), (.16, .035), (0, .02)], glass('jar'), parent=j); box((.24, .012, .13), (0, -.178, .17), mat('ppr', '#fffdf6', .9), parent=j, bevel=.004); text('TIPS', .085, (0, -.188, .17), RED(), parent=j, depth=.003); [cyl(.045, .010, (.07 * math.cos(i * 2.4), .07 * math.sin(i * 2.4), .03 + .011 * i), gold(), parent=j, rot=(.15, .1, 0)) for i in range(6)]; c = cyl(.055, .012, (0, 0, 0), gold()); p = chef('happy'); cam = Cam(33)
    def f(t, T): u = (t - .45) / .32; c.location = (0, 1.85, lerp(2.1, 1.10, min(1, max(0, u)) ** 2)); c.rotation_euler = (t * 13 * (u < 1), .3, 0); stand(p); cam_face(p, .0, 2.72, 0, 0); k = ease((t - .8) / .25); [arm(p, i, .5 + 1.9 * k, lerp(.1, -.1, k), .6) for i in (0, 1)]; p['head'].rotation_euler = (.25 * (1 - k), .08 * math.sin(t * 8) * k, 0); blink_p(p, t, (.35, 1.4)); cam.put(lerp((.2, -.1, 1.45), (.0, -.35, 1.5), ease(t / T)), (0, 2.3, 1.30), None, .006, t)
    return f
def s_cta():
    """First slice is free."""
    shop(); counter_goods(); p = chef('happy'); s = slice_(.95); pl = cyl(.20, .018, (0, 0, 0), mat('std', '#f0f4f6', .2, coat=.8)); cam = Cam(33)
    def f(t, T): stand(p); u = ease((t - 1.3) / .45); cam_face(p, 0, lerp(2.72, 2.60, u), 0, .06 * math.sin(t * 2)); arm(p, 0, lerp(.5, 1.25, u), .12, lerp(.9, .25, u)); arm(p, 1, lerp(2.6, .6, u), -.2 - .2 * math.sin(t * 9) * (1 - u), .3 + .9 * u); h = hnd(p, 0, (0, .05, -.32)); q = (h.x + .02, h.y - .10, h.z + .05); pl.location = q; s.location = (q[0], q[1], q[2] + .01); s.rotation_euler.z = -.5 + .35 * math.sin(t * 1.5); p['head'].rotation_euler = (.04, .08 * math.sin(t * 4), 0); blink_p(p, t, (.7, 2.0, 3.3)); cam.put(lerp((.3, -.8, 1.65), (.05, -.45, 1.62), ease(t / T)), (.02, 2.6, 1.34), None, .006, t)
    return f
if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
