"""Episode: This Prank Shut Down a London Street (Berners Street, 1810).  Usage: python prank.py SHOT OUT_DIR [first] [last] [step] [--draft]
The house stands at y = 6 with its door at x = 0, its front facing -Y. People face +Y at rest: yaw 0 in cam_face turns them to the camera, yaw pi to the house."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from octopus import pt
from pizza import text
from beards import hnd, cam_face, tricorn
from meat import RR, bl
from hiccups import env, copies
FPS = 24
SHOTS = {'bakers': 1.05, 'coffin': .75, 'duke': .9, 'all': 2.85, 'nobody': 2.0, 'window': 3.75, 'london': 2.0, 'points': 3.0, 'bet': 3.35, 'letters': 3.1, 'five': 1.45, 'knock': 1.1, 'sweeps': 1.35, 'didnt': 1.95, 'coal': .9, 'cakes': 1.0, 'pianos': .85, 'butchers': 1.2, 'lobsters': 1.0, 'tarts': 2.3, 'bank': 2.4, 'duketwo': 1.3, 'police': 1.8, 'wins': 1.4, 'caught': 1.5, 'novel': 2.8, 'cta': 3.7}
FAST = {'letters', 'tarts', 'knock', 'coal', 'pianos', 'lobsters', 'wins'}
# ---------- places ----------
def day(): sky('#3f8fe0', '#a8d4f2', '#f6ecd6', .95); sun((.80, .25, -.55), 4.0, '#ffeccb', .02); bpy.context.scene.view_settings.exposure = .78
def dawn(): sky('#23386e', '#6a6fae', '#f0b08a', .55); sun((1.15, .2, -.9), 1.3, '#ffc59a', .05); area((0, -2, 4.5), (0, 5, 1.5), 3, 150, '#aebcff'); bpy.context.scene.view_settings.exposure = .8
def house(x, col, door, w=4.4, y=6.0, n=3, seed=0, lit=False):
    wl = mat('brk' + col, col, .9, bump=.35, bump_scale=14, vary=.18); st = mat('stone', '#f2e8d4', .8); box((w, 1.0, 3.3 * n), (x, y + .5, 1.65 * n), wl); box((w + .04, 1.06, 1.25), (x, y + .5, 3.02 - .5), st) if 0 else None; box((w, 1.04, .16), (x, y + .48, 3.25), st); box((w + .1, 1.2, .24), (x, y + .44, 3.3 * n), st, bevel=.03)
    gl = mat('pgl' + str(lit), '#ffd98a' if lit else '#5f86a8', .15, coat=.8, emit=1.2 if lit else .12); fr = mat('wht', '#ffffff', .7); W = [(x + dx, 3.3 * f + 1.85, 1.0, 1.6) for f in range(n) for dx in ((-1.35, 1.35) if f == 0 else (-1.35, 0, 1.35))]
    boxes([((a, .05, h), (cx, y - .01, z)) for cx, z, a, h in W], gl); boxes([q for cx, z, a, h in W for q in (((a + .16, .10, .10), (cx, y - .035, z + h / 2)), ((a + .24, .14, .09), (cx, y - .05, z - h / 2)), ((.08, .08, h), (cx - a / 2, y - .03, z)), ((.08, .08, h), (cx + a / 2, y - .03, z)), ((.035, .07, h), (cx, y - .028, z)), ((a, .07, .035), (cx, y - .028, z)), ((a, .07, .035), (cx, y - .028, z + h / 4)), ((a, .07, .035), (cx, y - .028, z - h / 4)))], fr)
    g = empty((x, y, .36)); box((1.5, .12, 2.75), (0, -.02, 1.30), st, parent=g, bevel=.02); [cyl(.085, 2.3, (q * .62, -.14, 1.15), st, parent=g) for q in (1, -1)]; box((1.75, .42, .16), (0, -.16, 2.42), st, parent=g, bevel=.02); ball((.48, .05, .26), (0, -.09, 2.50), mat('fan', '#9fd0ee', .1, coat=1, emit=.3), g); dm = mat('dor' + door, door, .3, coat=.7); box((1.02, .06, 2.10), (0, -.08, 1.05), dm, parent=g, bevel=.01); [box((.36, .03, h), (q * .23, -.118, z), dm, parent=g, bevel=.012) for q in (1, -1) for z, h in ((.48, .62), (1.48, .85))]
    br = mat('brass', '#f0b83a', .2, .95); _torus(.060, .014, (0, -.16, 1.30), br, g, (pi / 2, 0, 0)); ball(.03, (0, -.15, 1.37), br, g, seg=16); ball(.032, (.40, -.14, 1.0), br, g, seg=16); [box((1.5 + .35 * i, .35 + .3 * i, .12), (0, -.28 - .15 * i, -.06 - .12 * i), st, parent=g, bevel=.015) for i in range(3)]; return g
def railing(x0, x1, y=5.35): k = mat('irn', '#23262c', .4, coat=.4); n = int((x1 - x0) / .16); boxes([((.022, .022, .95), (x0 + i * .16, y, .50)) for i in range(n + 1)] + [((x1 - x0, .03, .03), ((x0 + x1) / 2, y, .90)), ((x1 - x0, .03, .03), ((x0 + x1) / 2, y, .18))], k)
def street(light=day, far=True, lit=False):
    light(); box((90, 90, .2), (0, 0, -.1), mat('cob', '#a89c8c', .95, bump=1.0, bump_scale=3.2, vary=.35)); box((60, 1.9, .10), (0, 5.2, .03), mat('pvm', '#d8ccb6', .9, vary=.15, bump=.2), bevel=.02); D = house(0, '#c9694a', '#2f7a5a'); C = ('#d8b07a', '#b8583f', '#c98a5a', '#d9c29a', '#b56a4a', '#cf9a6a'); DC = ('#2f4f8a', '#8a2f3a', '#3a3a44', '#c8862f', '#2f6a7a', '#6a3f6a')
    [house(s * (4.4 * i), C[(i * 2 + (s > 0)) % 6], DC[(i * 2 + (s > 0)) % 6], lit=False) for i in (1, 2) for s in (1, -1)]; [railing(s * 4.4 * i - 2.1, s * 4.4 * i - .9) for i in (0, 1, 2) for s in (1, -1)]; [railing(s * 4.4 * i + .9, s * 4.4 * i + 2.1) for i in (0, 1, 2) for s in (1, -1)]; return D
def lamp(x, y): k = mat('irn', '#23262c', .4, coat=.4); cyl(.05, 2.6, (x, y, 1.3), k); cyl(.10, .3, (x, y, .15), k, .05); cyl(.10, .32, (x, y, 2.78), mat('lmg', '#ffe0a0', .2, emit=1.5), .15); cyl(.17, .12, (x, y, 3.0), k, .03)
def study():
    """Hook's room across the street: window behind, desk in front."""
    sky('#3f8fe0', '#a8d4f2', '#f6ecd6', .6); bpy.context.scene.view_settings.exposure = .75; w = mat('stw', '#3f7a78', .9); [box(s, l, w) for s, l in (((2.6, .2, 7), (-2.35, 4.6, 3)), ((2.6, .2, 7), (2.35, 4.6, 3)), ((2.3, .16, 1.05), (0, 4.61, .52)), ((2.3, .16, 3.8), (0, 4.61, 4.70)), ((.2, 8, 7), (-2.7, .6, 3)), ((.2, 8, 7), (2.7, .6, 3)))]; box((8, 9, .1), (0, 1, -.05), mat('stf', '#9a6238', .5, bump=.2, bump_scale=6, vary=.2, coat=.2)); fr = mat('wht', '#ffffff', .7); boxes([((2.1, .12, .09), (0, 4.5, z)) for z in (1.08, 1.95, 2.78)] + [((.08, .12, 1.75), (x, 4.5, 1.93)) for x in (-.98, 0, .98)], fr); [ball((.26, .09, 1.05), (q * 1.15, 4.36, 1.95), mat('crtn', '#c8402f', .9, sheen=.6), seg=24) for q in (1, -1)]; box((2.9, .14, .30), (0, 4.34, 2.92), mat('crtn', '#c8402f', .9, sheen=.6), bevel=.03)
    wl = mat('brk#c9694a', '#c9694a', .9, vary=.2); box((16, .4, 14), (0, 16, 3), wl); boxes([((1.1, .1, 1.7), (x, 15.7, z)) for x in (-5.4, -3.6, -1.8, 1.8, 3.6, 5.4) for z in (1.3, 4.6)] + [((1.1, .1, 1.7), (0, 15.7, 4.6))], mat('pgl0', '#8fb4d0', .2, emit=.3)); box((1.3, .12, 2.3), (0, 15.7, .9), mat('dor#2f7a5a', '#2f7a5a', .3)); area((.8, -1.6, 3.4), (0, 3, 1.1), 2.2, 190, '#fff0d6'); area((-1.9, 2.0, 2.9), (0, 3, 1.2), 1.2, 60, '#cfe4ff')
def desk(y=2.55, z=.78): box((1.9, .75, .06), (0, y, z), mat('dsk', '#7a4424', .35, coat=.5, vary=.1, bump=.1), bevel=.015); box((1.8, .66, z - .05), (0, y + .02, z / 2 - .03), mat('dsk2', '#6a3a20', .5, coat=.3), bevel=.02)
# ---------- cast ----------
def tails(p, col, L=.34): o = lathe([(.160, .12), (.188, -.05), (.235, -L), (.22, -L), (.15, 0)], mat('coat' + col, col, .8, sheen=.5), parent=p['body']); o.scale.y = .8; return p
def cravat(p, col='#ffffff'): ball((.065, .032, .055), (0, .100, .500), mat('crv' + col, col, .8, bump=.4), p['body']); return p
def tophat(p, col='#1f2126', h=.24, band='#8a2f3a'): m = mat('toph' + col, col, .35, sheen=.5, coat=.2); g = empty((0, -.012, .275), p['head']); cyl(.235, .018, (0, 0, 0), m, parent=g); cyl(.150, h, (0, 0, h / 2), m, .166, g); cyl(.155, .04, (0, 0, .03), mat('thb' + band, band, .6), parent=g); p['hat'] = g; return p
def hook(face='happy', hat=False): p = person(skin='#eebc98', hair='#4a2a18', shirt='#2f6a4a', pants='#e8dcc0', shoes='#2a1a12', style='messy', face=face); lids(p); tails(p, '#2f6a4a'); cravat(p); ball((.075, .03, .12), (0, .098, .34), mat('wsc', '#f0c040', .7), p['body']); hat and tophat(p, '#4a3426', .22, '#2a1a12'); return p
def friend(face='wow'): p = person(skin='#8a5a3c', hair='#1a120e', shirt='#3f5f9a', pants='#d9ceb4', shoes='#241812', style='curly', face=face, scale=1.03); lids(p); tails(p, '#3f5f9a'); cravat(p, '#fff4dc'); return p
def skirt(p, col, apron=None):
    sk = mat('skt' + col, col, .9, sheen=.5, bump=.4, bump_scale=50); o = lathe([(.165, .90), (.19, .80), (.25, .55), (.32, .25), (.36, .05), (.34, .04), (.1, .5)], sk, parent=p['root'])
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); k = 1 + .06 * math.sin(a * 11) * max(0, (.8 - v.co.z)); v.co.x *= k; v.co.y *= k * .9
    return p
def tott(face='wow'):
    """Mrs. Tottenham, who ordered nothing."""
    p = person(skin='#f2c8ac', hair='#a8a4a8', shirt='#8a5fa8', pants='#8a5fa8', shoes='#3a2c20', style='bun', face=face, scale=.98, collar='#ffffff'); lids(p); skirt(p, '#8a5fa8'); m = mat('mobc', '#fffaf0', .9, sheen=.4, bump=.3, bump_scale=20); h = p['head']; ball((.185, .180, .135), (0, -.025, .30), m, h); _torus(.180, .026, (0, -.02, .255), m, h); _torus(.172, .014, (0, -.02, .285), mat('mobr', '#e0708a', .7), h); return p
def apron(p, col='#fffaf0', stripe=None, L=.42):
    a = mat('apn' + col, col, .9, sheen=.4); b = p['body']; ball((.125, .03, .15), (0, .100, .33), a, b); o = lathe([(.172, .05), (.205, -.12), (.245, -L), (.235, -L), (.16, .0)], a, parent=b); o.scale.y = .80
    if stripe: [tube([(x * .7, .128 + .01 * (abs(x) < .05), .42), (x, .142 - 2.2 * x * x * .6, .05), (x * 1.25, .202 - 2.4 * x * x * .6, -L + .01)], .009, mat('aps' + stripe, stripe, .8), b) for x in (-.10, -.05, 0, .05, .10)]
    return p
def baker(i=0, face='happy'):
    p = person(skin=('#eab894', '#a8704a', '#f2c8ac')[i], hair=('#7a4a2a', '#1a120e', '#c8862f')[i], shirt='#f6efe2', pants='#6a7a8a', shoes='#3a2c20', style='short', face=face, scale=(1, 1.06, .95)[i], stache=('#7a4a2a', None, '#c8862f')[i]); lids(p); apron(p); m = mat('bkh', '#ffffff', .9, sheen=.4); h = p['head']; cyl(.165, .09, (0, -.015, .285), m, .175, h); ball((.215, .21, .11), (0, -.02, .375), m, h); return p
def butcher(i=0, face='happy'): p = person(skin=('#e8a888', '#f0c0a0', '#9a6444')[i], hair=('#3a2418', '#b8582c', '#1a120e')[i], shirt='#f4efe4', pants='#3a3f4a', shoes='#2a2018', style='short', face=face, scale=(1.08, 1, 1.03)[i], stache=('#3a2418', '#b8582c', None)[i]); lids(p); apron(p, '#4a6fb0', '#f4f6fa'); s = mat('strw', '#ecd08a', .8, bump=.5, bump_scale=40); h = p['head']; cyl(.27, .018, (0, -.01, .265), s, parent=h); cyl(.165, .10, (0, -.01, .315), s, .160, h); cyl(.169, .035, (0, -.01, .290), mat('hbd3', '#c8342a', .7), parent=h); return p
def sweep(i=0, face='happy'):
    p = person(skin=('#c89878', '#8a5a3c')[i], hair='#15110e', shirt='#2f2d30', pants='#262428', shoes='#15110e', style='messy', face=face, scale=(1.02, .92)[i]); lids(p); tophat(p, '#232126', .26, '#4a464c'); [ball((.030, .012, .018), (x, .150, z), mat('soot', '#3a3230', .95), p['head'], seg=14) for x, z in ((.095, .085), (-.10, .10), (.03, .225))]; g = empty((0, 0, 0)); cyl(.016, 1.7, (0, 0, .35), mat('otk', '#8a6238', .9), parent=g); k = mat('brs2', '#1c1a1c', .95)
    [tube([(0, 0, 1.17), (.26 * math.cos(a) * math.cos(b), .26 * math.sin(a) * math.cos(b), 1.17 + .26 * math.sin(b))], .010, k, g, [1, .5]) for b in (-.35, 0, .4, .9) for a in [j * 2 * pi / 14 + b for j in range(14)]]; p['brush'] = g; return p
def duke(face='happy', i=0):
    """A general duke in a red coat, not a likeness."""
    p = person(skin='#f4ccb2', hair='#e8e2d6', shirt='#c22a34', pants='#fbf6ea', shoes='#15110e', style='curly', face=face, scale=1.10); lids(p); tails(p, '#c22a34', .40); cravat(p); g = mat('gold', '#ffc62e', .2, .9); b = p['body']; tube([(.155, .06, .46), (.02, .140, .26), (-.155, .08, .05)], .030, mat('dsash', '#3f7fd8', .6, sheen=.5), b); [ball((.085, .07, .022), (s * .175, 0, .505), g, b, seg=24) for s in (1, -1)]; [tube([(s * .175 + q * .03, .06 - .0 * q, .50), (s * .19 + q * .03, .075, .43)], .008, g, b) for s in (1, -1) for q in (-1, 0, 1)]; ball((.036, .012, .036), (.07, .145, .36), g, b, seg=16); tricorn(p['head'], '#22252c', '#ffc62e', 1.08); return p
def banker(face='sad'): p = person(skin='#f0c0a0', hair='#d8d8dc', shirt='#2a2d38', pants='#3a3d48', shoes='#15110e', style='short', face=face, scale=1.05, stache='#d8d8dc', glasses=True); lids(p); tails(p, '#2a2d38', .40); cravat(p); tophat(p, '#1b1d22', .32, '#5a5f6a'); ball((.155, .10, .15), (0, .055, .14), mat('bwc', '#8a8f9a', .7), p['body']); return p
def charley(i=0, face='wow'):
    """Watchman in a long blue coat."""
    p = person(skin=('#e8b08c', '#9a6444')[i], hair=('#5a3a20', '#1a120e')[i], shirt='#2f4a86', pants='#2a2f3a', shoes='#15110e', style='short', face=face, scale=(1.05, 1.0)[i], stache=('#5a3a20', None)[i], collar='#ffffff'); lids(p); tails(p, '#2f4a86', .42); tophat(p, '#1b1d22', .20, '#2f4a86'); [ball(.013, (s * .05, .122, .14 + .09 * k), mat('gold', '#ffc62e', .2, .9), p['body'], seg=10) for s in (1, -1) for k in range(4)]; return p
def carter(i=0, face='happy'): p = person(skin=('#dca27c', '#eab894', '#8a5a3c')[i], hair=('#4a2e1c', '#c8a468', '#15110e')[i], shirt=('#b8653a', '#6a8a4a', '#8a7a5a')[i], pants='#5a4a3c', shoes='#3a2618', style='short', face=face); lids(p); m = mat('cpc%d' % i, ('#6a4a34', '#8a8f98', '#3f5a7a')[i], .9, bump=.4); h = p['head']; ball((.185, .185, .085), (0, -.02, .275), m, h); ball((.12, .10, .018), (0, .135, .255), m, h); return p
# ---------- goods ----------
def tray(kind='loaf'):
    g = empty(); w = mat('try', '#b88348', .8, bump=.3); box((.62, .40, .025), (0, 0, 0), w, parent=g, bevel=.006); [box(s, l, w, parent=g, bevel=.004) for s, l in (((.64, .02, .06), (0, .20, .02)), ((.64, .02, .06), (0, -.20, .02)), ((.02, .40, .06), (.31, 0, .02)), ((.02, .40, .06), (-.31, 0, .02)))]; c = mat('lof', '#d8923f', .6, bump=.4, bump_scale=18, vary=.2, coat=.15)
    [(ball((.085, .15, .070), (x, y, .07), c, g, (0, 0, .1 * i), 24), [tube([(x - .05, y + k * .06, .125), (x + .05, y + k * .06 + .02, .128)], .007, mat('lofs', '#f6d9a0', .8), g) for k in (-1, 0, 1)]) for i, (x, y) in enumerate(((-.2, 0), (0, .01), (.2, 0)))]; return g
def cake(s=1.0, n=3):
    g = empty(); g.scale = (s,) * 3; i_ = mat('icg', '#fffaf4', .4, coat=.4, sss=.2); pk = mat('icp', '#ff9ab8', .4, coat=.4); z = 0; cyl(.36, .02, (0, 0, .01), mat('plt2', '#dfe6ea', .15, .5), parent=g)
    for k in range(n): r = .30 - .08 * k; h = .22; cyl(r, h, (0, 0, .02 + z + h / 2), i_, parent=g); _torus(r, .018, (0, 0, .03 + z), pk, g); [ball(.026, (r * math.cos(a), r * math.sin(a), .02 + z + h), pk if j % 2 else i_, g, seg=12) for j, a in enumerate([q * 2 * pi / (16 - 3 * k) for q in range(16 - 3 * k)])]; z += h
    ball((.05, .03, .06), (.025, 0, z + .07), mat('hrt', '#e0304a', .3, coat=.6), g, (0, .6, 0)); ball((.05, .03, .06), (-.025, 0, z + .07), mat('hrt', '#e0304a', .3, coat=.6), g, (0, -.6, 0)); return g
def piano(s=1.0):
    """Upright piano, keys towards -Y."""
    g = empty(); g.scale = (s,) * 3; w = mat('pno', '#5a2a1a', .2, coat=.9, vary=.08); box((1.45, .48, 1.05), (0, .10, .66), w, parent=g, bevel=.02); box((1.52, .56, .05), (0, .10, 1.21), w, parent=g, bevel=.012); box((1.45, .34, .10), (0, -.28, .66), w, parent=g, bevel=.015); boxes([((1.26, .22, .03), (0, -.31, .722))], mat('kyw', '#fffdf6', .3, coat=.6), g); boxes([((.026, .13, .035), (-.60 + .0485 * k * 1.0, -.27, .74)) for k in range(25) if k % 7 not in (2, 6)], mat('kyb', '#15151a', .3, coat=.6), g); [cyl(.045, .58, (q * .62, -.38, .33), w, .03, g) for q in (1, -1)]; [box((.50, .02, .55), (q * .33, -.145, .93), mat('pnp', '#7a3f24', .25, coat=.8), parent=g, bevel=.01) for q in (1, -1)]; [cyl(.018, .05, (q * .5, -.17, 1.0), mat('gold', '#ffc62e', .2, .9), parent=g, rot=(pi / 2, 0, 0)) for q in (1, -1)]; return g
def lobster(s=1.0):
    """Faces -Y."""
    g = empty(); g.scale = (s,) * 3; r, d = mat('lbs', '#e0382a', .3, coat=.6, bump=.15, bump_scale=30), mat('lbd', '#b82a20', .4, coat=.4); ball((.085, .15, .07), (0, 0, .09), r, g); [ball((.075 - .007 * k, .045, .055 - .005 * k), (0, .13 + .055 * k, .085 - .004 * k), r if k % 2 else d, g, seg=20) for k in range(5)]; [ball((.045, .05, .012), (q * .045, .42, .06), d, g, (0, 0, q * -.5), 16) for q in (1, 0, -1)]; C = []
    for q in (1, -1): a = empty((q * .07, -.09, .09), g); C.append(a); tube([(0, 0, 0), (q * .09, -.05, .02), (q * .11, -.15, .03)], .020, r, a); ball((.055, .085, .035), (q * .10, -.22, .04), r, a, (0, 0, q * .25)); ball((.022, .055, .022), (q * .045, -.25, .04), d, a, (0, 0, q * -.45)); tube([(q * .02, -.13, .11), (q * .10, -.30, .22), (q * .22, -.42, .20)], .006, d, g); ball(.020, (q * .035, -.135, .155), mat('eyew', '#ffffff', .12, coat=1), g, seg=14); ball(.011, (q * .037, -.152, .158), mat('pupil', '#15121a', .1, coat=1), g, seg=10); [tube([(q * .06, y, .07), (q * .15, y + .01, .09), (q * .19, y + .02, .0)], .010, d, g) for y in (-.03, .03, .09)]
    return g, C
def tart(s=1.0): g = empty(); g.scale = (s,) * 3; lathe([(0, 0), (.065, 0), (.090, .035), (.082, .038), (.0, .028)], mat('tcr', '#e0a050', .6, bump=.3, bump_scale=30, vary=.15), parent=g, seg=20); ball((.074, .074, .022), (0, 0, .032), mat('rsp', '#d81f4f', .15, coat=1), g, seg=16); [ball(.020, (.035 * math.cos(a), .035 * math.sin(a), .05), mat('rsb', '#b81240', .35, coat=.5, bump=.5, bump_scale=60), g, seg=8) for a in (0, 2.1, 4.2)]; return g
def sack(x, y, s=1.0, rot=0): o = blob([((0, 0, .22), (.20, .17, .22)), ((.05, 0, .10), (.20, .18, .12)), ((-.06, .02, .10), (.19, .17, .12)), ((0, 0, .44), (.10, .09, .07))], .025, 6, 'sack'); o.data.materials.append(mat('sck', '#5a5048', .95, bump=.8, bump_scale=35)); o.location = (x, y, 0); o.scale = (s,) * 3; o.rotation_euler.z = rot; return o
def coal(n, seed=1): R = RR(seed); m = mat('coal', '#1a1b20', .25, coat=.5, bump=.8, bump_scale=8); return [ball((R.uniform(.045, .085), R.uniform(.045, .085), R.uniform(.04, .07)), (0, 0, -9), m, seg=7) for _ in range(n)]
def coffin():
    g = empty(); w = mat('cfw', '#7a4628', .35, coat=.5, bump=.2, vary=.1); P = [(-.20, -.92), (.20, -.92), (.33, .40), (.20, .92), (-.20, .92), (-.33, .40)]
    for d0, d1, k in ((0, .32, 1), (.32, .38, 1.05)): me = bpy.data.meshes.new('cf'); me.from_pydata([(x * k, y * k, d) for d in (d0, d1) for x, y in P], [], [(5, 4, 3, 2, 1, 0), (6, 7, 8, 9, 10, 11)] + [(i, (i + 1) % 6, (i + 1) % 6 + 6, i + 6) for i in range(6)]); me.materials.append(w); o = bpy.data.objects.new('cf', me); bpy.context.collection.objects.link(o); o.parent = g
    gd = mat('gold', '#ffc62e', .2, .9); box((.10, .26, .01), (0, .35, .386), gd, parent=g); box((.24, .07, .01), (0, .41, .388), gd, parent=g); return g
def crowdset():
    """One of each trade, for copying."""
    return [baker(0, 'wow'), baker(1), butcher(0), butcher(2, 'wow'), sweep(0, 'wow'), carter(0), carter(1, 'wow'), carter(2), friend('wow')]
def gather(n, place, seed=3, arms=True):
    """n people looking at the door; place(i, R) gives x, y."""
    R = RR(seed); B = crowdset(); [setattr(b['brush'], 'location', (0, 0, -60)) for b in B if 'brush' in b]; L = []
    for i in range(n): p = B[i] if i < len(B) else clone_p(B[i % len(B)]); x, y = place(i, R); L.append((p, x, y, R.uniform(0, 6)))
    return L
def mob(L, t, yaw=lambda x, y: pi + math.atan2(x, 6 - y), up=True, z=0):
    for i, (p, x, y, q) in enumerate(L): cam_face(p, x, y, z + .05 * abs(math.sin(t * 7 + q)), yaw(x, y)); i < 9 and stand(p); up and [arm(p, j, (2.3 + .25 * math.sin(t * 9 + q + j)) if (i + j) % 3 == 0 else .5, -.15, .5) for j in (0, 1)]; p['head'].rotation_euler.y = .08 * math.sin(t * 5 + q)
# ---------- shots ----------
def s_bakers():
    """Fifty bakers, all at once."""
    street(); R = RR(4); B = [baker(i, ('wow', 'happy', 'happy')[i]) for i in range(3)]; TR = tray(); L = []
    for i in range(20): p = B[i] if i < 3 else clone_p(B[i % 3]); tr = copies([TR], 1)[0] if 0 else None; L.append((p, (i % 4 - 1.5) * .72 + .2 * ((i // 4) % 2) + R.uniform(-.06, .06), 2.2 + (i // 4) * .75, R.uniform(0, 6)))
    TT = [TR] + [clone_tree(TR) for _ in range(19)]; cam = Cam(32)
    def f(t, T):
        for i, (p, x, y, q) in enumerate(L): z = walk(p, t + q, 2.8, .5, False); cam_face(p, x, y - .9 * t, z + .03, .06 * math.sin(q)); [arm(p, j, 2.72, -.20, .25) for j in (0, 1)]; p['head'].rotation_euler = (.02, .05 * math.sin(t * 9 + q), 0); TT[i].location = (x, y - .9 * t - .02, (2.06 + .03 * math.sin(t * 17 + q)) * p['root'].scale.x + .05); TT[i].rotation_euler = (.04 * math.sin(t * 9 + q), .05 * math.sin(t * 11 + q), 0)
        cam.put(lerp((.35, -1.9, 1.75), (.1, -2.3, 1.9), t / T), (0, 3.2, 1.50), None, .02, t)
    return f
def clone_tree(o, par=None):
    c = o.copy(); bpy.context.collection.objects.link(c); c.parent = par; [clone_tree(k, c) for k in o.children]; return c
def s_coffin():
    """Closed, and only passing by."""
    street(); c = coffin(); P = [carter(0, 'sad'), carter(1, 'sad')]; cam = Cam(33)
    def f(t, T): x = .35 - .55 * t; c.location = (x, 3.22, 1.98 + .02 * math.sin(t * 13)); c.rotation_euler = (0, -.55, pi / 2); [(cam_face(p, x + (-.62, .62)[i], 3.3, walk(p, t + i * .3, 2.0, .45, False) + .03, pi / 2 - .9), [arm(p, j, 2.9, -.05, .1) for j in (0, 1)], setattr(p['head'], 'rotation_euler', (-.05, 0, .5)), blink_p(p, t, (.4,))) for i, p in enumerate(P)]; cam.put(lerp((.25, -1.5, 1.35), (.1, -1.3, 1.35), t / T), (0, 3.3, 1.45), None, .012, t)
    return f
def s_duke():
    street(); d = duke('wow'); s = mat('scr', '#fff4d8', .8); cam = Cam(34)
    def f(t, T): z = walk(d, t, 1.8, .22); cam_face(d, .0, 3.2 - .35 * t, z + .03, .12); arm(d, 1, .25, .55, 1.9); arm(d, 0, .3 * math.sin(t * 5), .1, .3); d['head'].rotation_euler = (.10, 0, .1 * math.sin(t * 4)); blink_p(d, t, (.45,)); cam.put(lerp((.3, -.2, 1.15), (.1, .35, 1.3), ease(t / T)), (0, 3.1, 1.30), None, .010, t)
    return f
def s_all():
    """From above: everybody, one door."""
    street(); lamp(-2.6, 4.0); lamp(2.6, 4.0); cf = coffin(); pn = piano(.9); D = duke('wow'); CK = [cake(.8), clone_tree(cake(.8))] ; L = gather(54, lambda i, R: ((lambda a, r: (r * math.sin(a) * .62, 4.9 - r * math.cos(a) * .95))(R.uniform(-1.15, 1.15), 1.0 + (i / 54) ** .7 * 6.2)), 5); m = tott('wow'); cam = Cam(30)
    def f(t, T):
        k = 1 + .10 * (1 - t / T); [None for _ in ()]; mob([(p, x * k, 5 - (5 - y) * k, q) for p, x, y, q in L], t, lambda x, y: pi + math.atan2(-x, 6 - y) * .8); cam_face(m, 0, 5.55, .36, 0); stand(m); [arm(m, i, 2.3, -.3, 1.5 + .2 * math.sin(t * 8)) for i in (0, 1)]; cam_face(D, -1.15, 3.0, .03, pi - .2); stand(D); cf.location = (1.2, 2.3, 1.95 + .04 * math.sin(t * 7)); cf.rotation_euler = (0, 0, .15); pn.location = (-1.5, 1.0, .9 + .04 * math.sin(t * 6)); pn.rotation_euler = (0, .05 * math.sin(t * 5), .2); CK[0].location = (.55, .9, 1.95 + .03 * math.sin(t * 8)); CK[1].location = (-.35, 3.7, 1.95 + .03 * math.sin(t * 8 + 1)); cam.put(lerp((.3, -1.6, 3.6), (.0, -7.0, 8.0), ease(t / T)), lerp((0, 5.6, 1.6), (0, 4.4, .9), ease(t / T)), None, .010, t)
    return f
def s_nobody():
    """She has checked. Nothing."""
    street(); m = tott('wow'); W = [baker(0, 'happy'), butcher(0, 'happy')]; cam = Cam(34)
    def f(t, T): cam_face(m, 0, 5.2, .15, 0); stand(m); u = ease((t - .35) / .25); [arm(m, i, .5 + .5 * u, .35 + .25 * u, 1.45) for i in (0, 1)]; m['head'].rotation_euler = (-.05, 0, .5 * math.sin(t * 4.2)); blink_p(m, t, (.3, 1.2)); [(cam_face(p, (-.72, .74)[i], 4.0, .03, pi + (-.5, .5)[i]), stand(p), arm(p, 1 - i, 1.5, 0, .9 + .1 * math.sin(t * 7 + i))) for i, p in enumerate(W)]; cam.put(lerp((.2, 1.9, 1.75), (.05, 2.5, 1.70), ease(t / T)), (.0, 5.2, 1.50), None, .008, t)
    return f
def s_window():
    """Front row seat."""
    light = day(); w = mat('brk#d8b07a', '#d8b07a', .9, bump=.35, bump_scale=14, vary=.18); fr = mat('wht', '#ffffff', .7); [box(s, l, w) for s, l in (((3, .3, 7), (-2.15, 3, 1.5)), ((3, .3, 7), (2.15, 3, 1.5)), ((1.4, .26, 2), (0, 3.0, .05)), ((1.4, .26, 3), (0, 3.0, 3.75)))]; box((1.7, .5, .10), (0, 2.85, 1.07), fr, bevel=.02); [box(s, l, fr, bevel=.008) for s, l in (((.09, .2, 1.3), (-.66, 2.86, 1.7)), ((.09, .2, 1.3), (.66, 2.86, 1.7)), ((1.5, .22, .10), (0, 2.85, 2.32)))]; box((3, .1, 3), (0, 5.2, 1.7), mat('rmw', '#3f7a78', .9)); [ball((.14, .06, .66), (q * .56, 3.12, 1.72), mat('crtn', '#c8402f', .9, sheen=.6), seg=24) for q in (1, -1)]; pt((.3, 3.6, 2.6), 30, '#ffe0b0', .3); area((.6, -.5, 2.6), (0, 3.2, 1.6), 1.6, 45, '#fff0d6'); p = hook('happy'); [ball((.16, .12, .10), (x, 2.68, 1.16), mat('lef', '#4f9a3a', .9, bump=.8), seg=20) for x in (-.5, .5)]; [ball(.035, (sx + .07 * math.cos(a), 2.60, 1.22 + .05 * math.sin(a)), mat('flw', '#ff5a6a', .6), seg=10) for sx in (-.5, .5) for a in (0, 1.6, 3.1)]; cam = Cam(36)
    def f(t, T): sh = .018 * math.sin(t * 34) * (.5 + .5 * math.sin(t * 3)) ; stand(p); cam_face(p, 0, 3.45, .36 + sh, .08 * math.sin(t * 2)); u = ease((t - 1.9) / .25); arm(p, 0, lerp(.9, 1.45, u), lerp(.05, -.30, u), lerp(1.4, 2.25, u), .5 * u); arm(p, 1, lerp(.9, 1.45, u), lerp(.05, -.30, u), lerp(1.35, 2.25, u), .5 * u); p['body'].rotation_euler.x = -.10 - .05 * abs(math.sin(t * 9)); p['head'].rotation_euler = (-.05 - .12 * u + .03 * math.sin(t * 30) * u, .06 * math.sin(t * 6), .15 * math.sin(t * 1.7)); blink_p(p, t, (.7, 2.3, 3.2)); cam.put(lerp((.5, -.9, 1.35), (.05, .55, 1.62), ease(t / T)), (0, 3.2, 1.72), None, .006, t)
    return f
def s_london():
    """Chimneys, and a dome."""
    day(); R = RR(6); box((300, 300, 1), (0, 80, -6), mat('cty', '#b8a890', .95)); C = ('#c9694a', '#d8b07a', '#b8583f', '#cf9a6a'); rf = mat('rof', '#5f6474', .85, bump=.4); sm = []
    for j in range(5):
        for i in range(-5, 6): w, h = R.uniform(2.6, 3.6), R.uniform(3.5, 6.0); x, y = i * 3.7 + R.uniform(-.4, .4), 8 + j * 6.5; col = C[R.randrange(4)]; box((w, 3, h), (x, y, h / 2 - 5.5), mat('ct' + col, col, .9, vary=.2)); box((w * .78, 3.1, w * .78), (x, y, h - 5.5), rf, (0, pi / 4, 0)); box((.5, .5, 1.5), (x + w * .28, y, h - 5.5 + w * .5), mat('chy', '#9a4a34', .9)); boxes([((.5 * .9, .08, .6), (x + d, y - 1.53, h - 6.6)) for d in (-.8, .8)], mat('pgl0', '#8fb4d0', .2, emit=.3)); (i + j) % 4 == 0 and sm.append((x + w * .28, y, h - 5.5 + w * .5 + .8))
    st = mat('ston2', '#eee6d6', .8); g = empty((1.2, 46, -3)); cyl(4.6, 9, (0, 0, 4.5), st, parent=g); [cyl(.28, 5, (4.9 * math.cos(a), 4.9 * math.sin(a), 6.0), st, parent=g) for a in [k * 2 * pi / 20 for k in range(20)]]; cyl(5.3, .5, (0, 0, 8.7), st, parent=g); ball((4.3, 4.3, 5.2), (0, 0, 9.0), mat('dom', '#8fa0b4', .6, coat=.2), g); cyl(.8, 2, (0, 0, 14.6), st, parent=g); ball(.7, (0, 0, 15.9), mat('gold', '#ffc62e', .2, .9), g); [(cyl(1.2, 11, (q * 8, -4, 5), st, parent=g), cyl(1.2, 3, (q * 8, -4, 12), mat('dom', '#8fa0b4', .6), .1, g)) for q in (1, -1)]
    sk = mat('smk', '#f0f0f4', 1, sss=.4, emit=.1); S = [(ball(1, (0, 0, -99), sk, seg=14), x, y, z, k / 4) for x, y, z in sm[:9] for k in range(4)]; cm = cloud_mat(); [cloud((x, 120, z), s, cm, i) for i, (x, z, s) in enumerate(((-22, 34, 9), (20, 42, 11)))]; cam = Cam(33)
    def f(t, T):
        for o, x, y, z, q in S: u = (t * .22 + q) % 1; r = .16 + .45 * u; o.scale = (r, r, r); o.location = (x + 1.6 * u * u, y, z + 4 * u)
        cam.put(lerp((-1.5, -8, 4.5), (.5, -4, 3.2), ease(t / T)), (.4, 40, 3.2), None, .03, t)
    return f
def s_points():
    """That one. The boring one."""
    street(); h = hook('happy', True); g = friend('happy'); R_ = [_torus(1, .035, (0, 0, -9), mat('rng', '#ffd23f', .5, emit=1.5), None, (pi / 2, 0, 0)) for _ in range(2)]; cam = Cam(32)
    def f(t, T):
        stand(h); stand(g); cam_face(h, .48, 2.3, .03, pi - .55 + .25); cam_face(g, -.48, 2.35, .03, pi + .35); u = ease((t - .5) / .25); arm(h, 1, .2 + 1.55 * u, .30 * u, .05); arm(h, 0, .6, .25, 1.6); h['head'].rotation_euler = (.05, 0, .75 * (1 - ease((t - 1.9) / .3)) * 0 + .9 * ease((t - 1.9) / .3)); arm(g, 1, .9 * ease((t - 1.6) / .3), .1, 2.0 * ease((t - 1.6) / .3)); g['head'].rotation_euler = (.06, .2 * ease((t - 1.5) / .3), .0)
        for i, o in enumerate(R_): v = (t - .85 - .3 * i) / .8; r = .5 + 1.5 * max(0, v); o.location = (0, 5.3, 1.5) if 0 < v < 1 else (0, 0, -9); o.scale = (r, r, r)
        blink_p(h, t, (1.0,)); cam.put(lerp((.35, -1.9, 1.75), (.0, -1.0, 1.65), ease(t / T)), (.0, 5, 1.70), None, .008, t)
    return f
def s_bet():
    """The most famous address in the city."""
    street(); h = hook('happy', True); g = friend('wow'); S = empty((0, 5.3, 3.55)); S.scale = (.001,) * 3; gd = mat('gold', '#ffc62e', .2, .9); box((2.7, .12, .95), (0, 0, 0), mat('sgr', '#b8202f', .5, coat=.3), parent=S, bevel=.03); text('MOST FAMOUS', .30, (0, -.07, .20), mat('sgt', '#fff6d8', .5, emit=.5), parent=S, depth=.01); text('DOOR IN LONDON', .235, (0, -.07, -.18), mat('sgt', '#fff6d8', .5, emit=.5), parent=S, depth=.01); bm = mat('blb', '#ffe27a', .3, emit=3.5); B = [ball(.045, (x, -.08, z), bm, S, seg=10) for z in (.44, -.44) for x in [-1.3 + .26 * i for i in range(11)]]; cam = Cam(31)
    def f(t, T):
        stand(h); stand(g); cam_face(h, .46, 3.0, .03, -.95); cam_face(g, -.46, 3.0, .03, .95); s = .05 * math.sin(t * 16) * (t < 1.5); arm(h, 0, 1.25 + s, -.10, .2); arm(g, 1, 1.25 + s, -.10, .2); u = ease((t - 1.5) / .3); arm(h, 1, 2.6 * u, -.2, .3); arm(h, 0, lerp(1.25 + s, 2.6, u), -.2, .3); g['head'].rotation_euler = (.25 * u, 0, -.3 * u); h['head'].rotation_euler = (.0, 0, .55 * u); blink_p(h, t, (.9, 2.4)); blink_p(g, t, (1.2, 2.7)); k = ease((t - 1.5) / .22) * (1 + .15 * bl(t - 1.75, .12)); S.scale = (max(.001, k),) * 3; [setattr(o, 'scale', (1.25, 1.25, 1.25) if (i + int(t * 8)) % 2 else (.8, .8, .8)) for i, o in enumerate(B)]; cam.put(lerp((.15, -.6, 1.35), (.0, -2.6, 1.9), ease((t - .6) / 1.4)), lerp((0, 3, 1.3), (0, 5, 2.15), ease((t - .6) / 1.4)), None, .008, t)
    return f
def s_letters():
    """At least a thousand."""
    study(); desk(); p = hook('happy'); q = empty(); [(ball((.018, .006, .15), (0, 0, .12), mat('fth', '#ffffff', .8, sheen=.5), q, (0, .2, 0), 16), cyl(.005, .12, (-.015, 0, -.03), mat('ink', '#1d2440', .8), .002, q))]; cyl(.045, .07, (.52, 2.40, .845), mat('inkp', '#22304a', .2, coat=.8)); R = RR(3); E = copies([env(i) for i in range(3)], 190); Q = []
    for i in range(190):
        if i < 72: k = i % 4; Q.append(((-.78, -.50, .76, .98)[k] + R.uniform(-.02, .02), 2.50 + R.uniform(-.03, .03), .82 + (i // 4) * .016 * 2.2, pi / 2, 0, R.uniform(-.2, .2)))
        else: a = R.uniform(0, 6); Q.append((R.gauss(0, .95), 1.75 + R.uniform(-.5, .7), .01 + .20 * R.random() ** 2, pi / 2 + R.uniform(-.25, .25), R.uniform(-.2, .2), a))
    cam = Cam(31)
    def f(t, T):
        cam_face(p, 0, 3.15, -.10, 0); stand(p); arm(p, 1, 1.0, .05 + .06 * math.sin(t * 15), .75 + .06 * math.sin(t * 22)); arm(p, 0, 1.0, .12, .6); p['body'].rotation_euler.x = -.18; p['head'].rotation_euler = (-.16 + .03 * math.sin(t * 11), .05 * math.sin(t * 5), .12 * math.sin(t * 3)); blink_p(p, t, (.6, 1.7, 2.6)); q.location = hnd(p, 1) + Vector((0, -.05, .0)); q.rotation_euler = (.1, -.45 + .1 * math.sin(t * 15), 0)
        for i, (o, (x, y, z, a, b, c)) in enumerate(zip(E, Q)):
            la = .1 + (T - .5) * ((i % 95) / 95) ** .8; u = t - la; k = ease((u + .35) / .35); o.hide_render = u < -.35; [setattr(e, 'hide_render', u < -.35) for e in o.children]; o.location = lerp((.42 if x > 0 else -.42, 2.35, .95), (x, y, z), k); o.location.z += .35 * math.sin(pi * k); o.rotation_euler = (a + 5 * (1 - k), b + 3 * (1 - k), c)
        cam.put(lerp((.3, -.5, 1.55), (.0, -1.35, 1.95), ease(t / T)), lerp((0, 3.0, 1.15), (0, 2.8, .98), ease(t / T)), None, .007, t)
    return f
def s_five():
    """Nobody up but the lamps."""
    street(dawn); lamp(-1.75, 4.2); lamp(1.75, 4.2); [pt((x, 4.1, 2.8), 45, '#ffc46a', .15) for x in (-1.75, 1.75)]; ball((1.0, .1, 1.0), (-3.2, 30, 15), mat('moon', '#fff4d6', .9, emit=1.6)); W = [sweep(0), sweep(1)]; cam = Cam(31)
    def f(t, T):
        for i, p in enumerate(W): z = walk(p, t + i * .3, 1.8, .5); x, y = -1.1 + .95 * t - i * .65, 3.2 + i * .25; cam_face(p, x, y, z + .03, pi / 2 * -1 + .2); arm(p, 0, 1.0, .1, 1.8); p['brush'].location = hnd(p, 0) + Vector((0, 0, -.1)); p['brush'].rotation_euler = (0, -.5, 0)
        cam.put(lerp((.5, -3.2, 1.5), (.1, -2.5, 1.5), ease(t / T)), (0, 5, 2.0), None, .007, t)
    return f
def s_knock():
    """Knock, knock."""
    D = street(dawn); p = sweep(0); pt((-.8, 3.9, 2.3), 35, '#ffc890', .2); R_ = [_torus(1, .025, (0, 0, -9), mat('rng', '#ffd23f', .5, emit=1.5), None, (pi / 2, 0, 0)) for _ in range(2)]; K = (.15, .62); cam = Cam(36)
    def f(t, T):
        k = max(bl(t - a, .13) for a in K); cam_face(p, -.50, 5.02, .36, pi - .55); stand(p); arm(p, 0, 1.55 + .25 * (1 - k), .0, .35 + .55 * (1 - k)); arm(p, 1, .6, .1, 1.7); p['head'].rotation_euler = (0, 0, .45); p['brush'].location = hnd(p, 1); p['brush'].rotation_euler = (0, -.15, 0)
        for o, a in zip(R_, K): u = (t - a) / .4; r = .1 + .5 * max(0, u); o.location = (.02, 5.70, 1.62) if 0 < u < 1 else (0, 0, -9); o.scale = (r, r, r)
        cam.put(lerp((.75, 3.2, 1.75), (.6, 3.5, 1.72), ease(t / T)), (-.10, 5.5, 1.62), None, .006 + .025 * k, t)
    return f
def s_sweeps():
    street(dawn); W = [sweep(0), sweep(1)]; W.append(clone_p(W[0])); bs = [W[0]['brush'], W[1]['brush'], clone_tree(W[0]['brush'])]; area((.5, 0, 3), (0, 3, 1.3), 1.5, 70, '#ffd9b0'); cam = Cam(33)
    def f(t, T):
        for i, p in enumerate(W): cam_face(p, (-.05, .60, -.68)[i], (2.9, 3.2, 3.3)[i], .03 + .03 * abs(math.sin(t * 8 + i)), (0, .25, -.25)[i]); stand(p); arm(p, 0, .95, .15, 1.9); arm(p, 1, 2.5 + .2 * math.sin(t * 12 + i) if i != 1 else .5, -.15, .4); p['head'].rotation_euler = (0, .1 * math.sin(t * 6 + i), .1 * math.sin(t * 3 + i)); i < 2 and blink_p(p, t, (.4 + .3 * i,)); bs[i].location = hnd(p, 0) + Vector((.02, -.03, -.15)); bs[i].rotation_euler = (0, .15 * math.sin(t * 5 + i), 0)
        cam.put(lerp((.3, -.9, 1.35), (.05, -.55, 1.45), ease(t / T)), (0, 3, 1.35), None, .008, t)
    return f
def s_didnt():
    """In her nightcap. At five."""
    street(dawn); m = tott('sad'); pt((.5, 4.2, 2.2), 40, '#ffcf90', .2); c = empty(); cyl(.016, .14, (0, 0, .07), mat('cnd', '#fff6e0', .6, sss=.4), parent=c); cyl(.06, .015, (0, 0, 0), mat('brass', '#f0b83a', .2, .95), parent=c); fl = ball((.012, .012, .03), (0, 0, .165), mat('flm', '#ffb040', .5, emit=14), c, seg=12); W = [sweep(0), sweep(1)]; cam = Cam(35)
    def f(t, T):
        cam_face(m, 0, 5.15, .15, 0); stand(m); arm(m, 0, 1.0, .2, 1.3); u = ease((t - .5) / .2); arm(m, 1, 1.3 * u, -.1, 1.7 * u); m['arms'][1].rotation_euler.y += .4 * math.sin(t * 13) * u; m['head'].rotation_euler = (-.05, 0, .35 * math.sin(t * 9) * u); blink_p(m, t, (.3, .45, 1.4)); c.location = hnd(m, 0) + Vector((0, -.03, .02)); fl.scale.z = 1 + .2 * math.sin(t * 30)
        for i, p in enumerate(W): cam_face(p, (-.70, .72)[i], 4.0, .03, pi + (-.4, .4)[i]); stand(p); arm(p, i, .9, .15, 1.9); p['brush'].location = hnd(p, i) + Vector((0, 0, -.15)); p['brush'].rotation_euler = (0, (-.15, .15)[i], 0)
        cam.put(lerp((.2, 1.8, 1.7), (.05, 2.35, 1.68), ease(t / T)), (0, 5.2, 1.48), None, .007, t)
    return f
def s_coal():
    street(); C = coal(90); R = RR(5); Q = [(R.gauss(0, .36), 3.0 + R.gauss(0, .28), R.random(), R.uniform(0, 6)) for _ in C]; [sack(x, y, 1.15, r) for x, y, r in ((-.95, 3.5, .3), (.95, 3.4, 1.0), (1.05, 2.5, 2.0), (-1.0, 2.6, .8))]; p = carter(0, 'happy'); m = tott('wow'); s = sack(0, 0, 1.0); cam = Cam(33)
    def f(t, T):
        for i, (o, (x, y, q, a)) in enumerate(zip(C, Q)): h = .50 * math.exp(-((x / .42) ** 2 + ((y - 3.0) / .36) ** 2)) * (i / 90) ** .5 + .05; u = t - .7 * i / 90 + .15; z = h if u > .3 else h + (.3 - u) * 5; o.location = (x * (1 if u > .3 else .5 + .5 * max(0, u) / .3), y, z); o.rotation_euler = (a, a * 2, 0) if u > .3 else (a + t * 9, a, t * 7); o.hide_render = z > 1.9
        cam_face(p, .10, 3.75, .10, 0); stand(p); [arm(p, i, 2.6, -.15, .15) for i in (0, 1)]; p['head'].rotation_euler = (-.1, 0, .1); s.location = (.05, 3.35, 2.25); s.rotation_euler = (2.5, .2 * math.sin(t * 20), 0); cam_face(m, .55, 5.25, .15, 0); stand(m); [arm(m, i, 2.3, -.35, 1.5) for i in (0, 1)]; cam.put(lerp((.2, -.6, 1.45), (.05, -.3, 1.45), t / T), (0, 3.2, 1.22), None, .016, t)
    return f
def s_cakes():
    street(); B = [baker(0), baker(1, 'wow'), baker(2)]; K = [cake(1.0, 3), cake(1.05, 4), cake(.95, 3)]; cam = Cam(32)
    def f(t, T):
        for i, p in enumerate(B): x, y = (-.72, .0, .74)[i], (3.5, 2.9, 3.4)[i]; w = math.sin(t * 7 + i * 2); z = walk(p, t + i * .2, 2.0, .35, False); cam_face(p, x, y - .5 * t, z + .03, .05 * w); [arm(p, j, 1.05, -.08, .25) for j in (0, 1)]; p['head'].rotation_euler = (.1, .1 * w, (.3, -.2, -.3)[i]); K[i].location = (x, y - .60 - .5 * t, .94); K[i].rotation_euler = (.03 * w, .07 * w, i)
        cam.put(lerp((.3, -1.2, 1.9), (.1, -1.5, 1.95), t / T), (0, 3, 1.38), None, .012, t)
    return f
def s_pianos():
    street(); A = [piano(1.0), None, None]; A[1:] = [clone_tree(A[0]) for _ in range(2)]; N = [text('♪', .1, (0, 0, -9), mat('ink', '#1d2440', .8))] if 0 else []; p = carter(1, 'wow'); q = carter(0, 'sad'); cam = Cam(32)
    def f(t, T):
        for i, o in enumerate(A): u = t - (-.1, .18, .42)[i]; z = max(0, 3.0 - 16 * max(0, u) ** 2 - 1.2 * max(0, u)) if u > 0 else 3.5; zb = .10 * math.sin(min(1, max(0, (u - .40) / .16)) * pi); o.location = ((-.15, .10, -.05)[i], (3.1, 3.15, 3.1)[i], .02 + 1.24 * i + z + zb); o.rotation_euler = (0, .04 * math.sin(t * 9 + i), (.05, -.10, .12)[i]); [setattr(c, 'hide_render', o.location.z > 4.5) for c in o.children]
        for i, h in enumerate((p, q)): cam_face(h, (1.05, -1.1)[i], 2.7, .03 + .05 * abs(math.sin(t * 9)), (.3, -.3)[i]); stand(h); [arm(h, j, 2.5, -.25, .5) for j in (0, 1)]; h['head'].rotation_euler = (.25, 0, (.4, -.4)[i])
        cam.put(lerp((.2, -2.6, 1.9), (.05, -2.8, 2.0), t / T), (0, 3, 1.75), None, .010 + .03 * max(bl(t - a, .1) for a in (.32, .6, .84)), t)
    return f
def s_butchers():
    """Forty."""
    street(); B = [butcher(0), butcher(1, 'wow'), butcher(2)]; S = []; mt = mat('ham', '#e0727a', .4, coat=.4); bn = mat('bne', '#fff4e0', .6)
    L = [(B[i] if i < 3 else clone_p(B[i % 3]), (i % 5 - 2) * .70 + .22 * ((i // 5) % 2), 2.6 + (i // 5) * .78, i * 1.7) for i in range(40)]
    for i in range(40): g = empty(); ball((.10, .09, .16), (0, 0, .16), mt, g, seg=16); cyl(.018, .14, (0, 0, -.02), bn, parent=g); ball(.03, (0, 0, -.09), bn, g, seg=10); S.append(g)
    cam = Cam(32)
    def f(t, T):
        for (p, x, y, q), g in zip(L, S): up = .5 + .5 * math.sin(t * 10 + q); cam_face(p, x, y, .03 + .05 * up, .04 * math.sin(q)); stand(p) if p in B else None; arm(p, 1, 2.55 + .3 * up, -.1, .25); arm(p, 0, .5, .1, 1.3); p['head'].rotation_euler.y = .08 * math.sin(t * 5 + q); g.location = Vector((x + .22, y - .22, (1.86 + .09 * up) * p['root'].scale.x)); g.rotation_euler = (-.2, .15 * math.sin(t * 10 + q), 0)
        cam.put(lerp((.2, -.9, 1.7), (.0, -2.4, 3.1), ease(t / T)), lerp((0, 3, 1.35), (0, 4.4, 1.2), ease(t / T)), None, .010, t)
    return f
def s_lobsters():
    street(); A = [lobster(1.5 if i == 0 else 1.15) for i in range(9)]; c = carter(2, 'wow'); bx = mat('crt2', '#b88348', .85, bump=.4); [box(s, l, bx, bevel=.006) for s, l in (((.9, .03, .34), (.1, 2.75, .17)), ((.9, .03, .34), (.1, 3.35, .17)), ((.03, .6, .34), (-.35, 3.05, .17)), ((.03, .6, .34), (.55, 3.05, .17)))]; text('LOBSTERS', .15, (.1, 2.73, .18), mat('ink', '#1d2440', .8), depth=.002); cam = Cam(33)
    def f(t, T):
        for i, (g, C) in enumerate(A): a = i * .74; x, y = ((-.5, 1.75), (.48, 1.8), (-.95, 2.4), (1.0, 2.3), (-.1, 3.0), (.3, 3.1), (.0, 1.45), (-.75, 3.2), (.85, 3.1))[i]; g.location = (x + .10 * math.sin(t * 6 + a), y - .5 * t, (.22 if i in (4, 5) else .0) + .012 * abs(math.sin(t * 25 + i))); g.rotation_euler = (-.1, .05 * math.sin(t * 18 + i), .25 * math.sin(a * 3) + .12 * math.sin(t * 7 + a)); [setattr(k, 'rotation_euler', (.45 + .3 * math.sin(t * 9 + i + j * 2), 0, (1, -1)[j] * .25 * math.sin(t * 11 + i))) for j, k in enumerate(C)]
        cam_face(c, .1, 4.1, .03 + .22 * abs(math.sin(t * 9)), 0); stand(c); [arm(c, j, 2.4, -.4, 1.2) for j in (0, 1)]; [setattr(l, 'rotation_euler', (.9 * max(0, math.sin(t * 9 + j * pi)), 0, 0)) for j, l in enumerate(c['legs'])]; c['head'].rotation_euler = (-.2, 0, .1); cam.put(lerp((.15, -.9, .75), (.05, -1.1, .95), t / T), (.02, 3, .82), None, .012, t)
    return f
def s_tarts():
    """Two and a half thousand."""
    street(); b = tart(1.15); from marathon import merge; b = merge_deep(b); R = RR(7); O = []; N = 1500
    for i in range(N): o = b.copy(); bpy.context.collection.objects.link(o); O.append(o)
    Q = []
    for i in range(N): r = 1.9 * math.sqrt(R.random()); a = R.uniform(0, 2 * pi); x, y = r * math.cos(a) * .95, 3.6 + r * math.sin(a) * .8; Q.append((x, y, 1.45 * math.exp(-(x * x + (y - 3.6) ** 2) / .95), R.random(), R.uniform(-.5, .5), R.uniform(-.5, .5), R.uniform(0, 6)))
    Q.sort(key=lambda q: q[2] * .6 + q[3] * .5); m = tott('wow'); b.location = (0, 0, -60); cam = Cam(32)
    def f(t, T):
        g = ease(t / (T * .85))
        for i, (o, (x, y, h, q, a, c, d)) in enumerate(zip(O, Q)): la = -.35 + (T - .25) * i / N; u = t - la; z = h * (.55 + .45 * q if i % 3 else 1) * min(1, .25 + i / N) + .01; o.location = (x, y, z if u > 0 else z - u * 5.5); o.rotation_euler = (a, c, d) if u > 0 else (a + u * 9, c + u * 7, d); o.hide_render = o.location.z > 4.3
        up = 1.15 * ease((t - .4) / 1.4); cam_face(m, 0, 3.75, .05 + up, .1 * math.sin(t * 3)); stand(m); [arm(m, i, 2.55, -.25 - .15 * math.sin(t * 9 + i), .4) for i in (0, 1)]; m['head'].rotation_euler = (.12, .08 * math.sin(t * 7), .3 * math.sin(t * 4)); blink_p(m, t, (.6, 1.5)); cam.put(lerp((.3, -.7, 1.3), (.0, -1.9, 2.2), ease(t / T)), lerp((0, 3.6, 1.05), (0, 3.7, 1.45), ease(t / T)), None, .009, t)
    return f
def merge_deep(g):
    """Bake an empty's children into one mesh, scale included, at the origin."""
    import bmesh
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new(); ms = []
    for c in list(g.children): me = bpy.data.meshes.new_from_object(c.evaluated_get(dg)); me.transform(c.matrix_world); q = me.materials[0]; q in ms or ms.append(q); [setattr(f, 'material_index', ms.index(q)) for f in me.polygons]; bm.from_mesh(me); bpy.data.objects.remove(c)
    me = bpy.data.meshes.new('mg'); bm.to_mesh(me); [me.materials.append(m) for m in ms]; [setattr(f, 'use_smooth', True) for f in me.polygons]; o = bpy.data.objects.new('mg', me); bpy.context.collection.objects.link(o); return o
def s_bank():
    """Important, and annoyed."""
    street(); p = banker('sad'); g = empty(); o = blob([((0, 0, .15), (.17, .14, .16)), ((0, 0, .32), (.07, .06, .06))], .02, 6, 'mbg'); o.data.materials.append(mat('mny', '#d8b46a', .9, bump=.5)); o.parent = g; text('£', .17, (0, -.148, .15), mat('ink', '#1d2440', .8), parent=g, depth=.003); L = gather(14, lambda i, R: ((-1, 1)[i % 2] * (.95 + .25 * (i // 2 % 3)), 2.9 + (i // 2) * .45), 8); cam = Cam(34)
    def f(t, T): mob(L, t, lambda x, y: -.5 * x, False); z = walk(p, t, 1.6, .35); y = 4.6 - .75 * t; cam_face(p, .0, y, z + .03, .0); u = ease((t - 1.45) / .2); arm(p, 1, .25, .1, .2); arm(p, 0, 1.0 * u, .1, 1.9 * u); g.location = hnd(p, 1) + Vector((-.02, -.02, -.36)); p['head'].rotation_euler = (-.06, 0, .25 * math.sin(t * 3) * u); blink_p(p, t, (.7, 1.7)); cam.put(lerp((.3, .1, 1.1), (.05, -.45, 1.35), ease(t / T)), (0, 3.4, 1.36), None, .008, t)
    return f
def s_duketwo():
    """An actual duke."""
    street(); d = duke('wow'); m = tott('wow'); L = gather(10, lambda i, R: ((-1, 1)[i % 2] * (1.05 + .22 * (i // 2 % 2)), 3.2 + (i // 2) * .5), 9); cam = Cam(33)
    def f(t, T): mob(L, t, lambda x, y: -.9 * x, False); stand(d); cam_face(d, -.34, 3.35, .03, .55); arm(d, 0, 1.45, -.05, 1.0); arm(d, 1, .35, .1, .3); d['head'].rotation_euler = (.0, 0, .45); blink_p(d, t, (.8,)); u = ease((t - .25) / .3) * (1 - ease((t - 1.0) / .25)); stand(m); cam_face(m, .46, 3.35, .03 - .18 * u, -.75); [setattr(l, 'rotation_euler', (.5 * u, 0, 0)) for l in m['legs']]; [arm(m, i, .2, .55, .3) for i in (0, 1)]; m['head'].rotation_euler = (-.30 * u, 0, -.3); blink_p(m, t, (.5,)); cam.put(lerp((.15, -.4, 1.3), (.05, -.1, 1.35), ease(t / T)), (.03, 3.3, 1.28), None, .007, t)
    return f
def s_police():
    """Street closed."""
    street(); P = [charley(0), charley(1)]; L = gather(40, lambda i, R: (R.uniform(-2.9, 2.9), 3.9 + 1.0 * R.random() + (i % 3) * .2), 4); w = mat('wht', '#ffffff', .7); bar = [box((.42, .06, .17), (-1.47 + .42 * i, 2.5, .98), mat('brr', '#d8302a', .6) if i % 2 else w) for i in range(8)]; [box((.08, .08, 1.0), (x, 2.55, .5), mat('otk', '#8a6238', .9)) for x in (-1.3, 1.3)]; s = empty((0, 2.44, .66)); box((1.3, .04, .36), (0, 0, 0), mat('sgn', '#fff6e0', .8), parent=s, bevel=.015); text('CLOSED', .25, (0, -.028, .0), mat('redt', '#d8322a', .6), parent=s, depth=.003); cam = Cam(32)
    def f(t, T): mob(L, t, lambda x, y: -.2 * x); [(stand(p), cam_face(p, (-.62, .62)[i], 3.05, .03, (.15, -.15)[i]), arm(p, 1 - i, 1.5, -.1, .2), arm(p, i, 2.5 + .15 * math.sin(t * 10), -.2, .3), setattr(p['head'], 'rotation_euler', (0, 0, .5 * math.sin(t * 5 + i * 2))), blink_p(p, t, (.5 + i * .4,))) for i, p in enumerate(P)]; cam.put(lerp((.3, -1.1, 1.5), (.0, -1.9, 2.1), ease(t / T)), (0, 3.4, 1.25), None, .010, t)
    return f
def s_wins():
    study(); p = hook('happy'); g = friend('sad'); R = RR(3); m = mat('gold', '#ffc62e', .2, .9); c = cyl(.11, .016, (0, 0, -9), m); K = [(ball(.022, (0, 0, -9), mat('cf%d' % (i % 4), ('#ff5a5a', '#ffd23f', '#5ac8ff', '#7adf7a')[i % 4], .6), seg=8), R.uniform(-1.2, 1.2), R.uniform(0, 1), R.uniform(0, 6)) for i in range(60)]; cam = Cam(34)
    def f(t, T):
        j = .16 * abs(math.sin(t * 7)); stand(p); cam_face(p, .36, 3.0, .03 + j, .1); [arm(p, i, 2.75, -.3, .2) for i in (0, 1)]; p['head'].rotation_euler = (.08, .1 * math.sin(t * 7), 0); blink_p(p, t, (.5,)); stand(g); cam_face(g, -.48, 3.1, .03, -.2); arm(g, 0, 1.15, .0, .9); g['head'].rotation_euler = (-.12, 0, -.3); blink_p(g, t, (.8,)); u = t / .9; c.location = (lerp(-.35, .12, min(1, u)), 2.6, 1.15 + 2.6 * u - 2.1 * u * u if u < 1.25 else -9); c.rotation_euler = (pi / 2 + t * 14, 0, 0)
        for o, x, q, a in K: v = t - .05 - .2 * q; o.location = (x + .1 * math.sin(v * 7 + a), 2.5, 2.6 - 1.2 * v) if v > 0 else (0, 0, -9)
        cam.put(lerp((.2, -.4, 1.4), (.05, -.1, 1.42), ease(t / T)), (0, 3, 1.38), None, .008, t)
    return f
def s_caught():
    """Just out for a walk."""
    street(); h = hook('happy', True); P = [charley(0, 'happy'), charley(1, 'happy')]; mg = empty(); _torus(.10, .014, (0, 0, .12), mat('brass', '#f0b83a', .2, .95), mg, (pi / 2, 0, 0)); cyl(.095, .006, (0, 0, .12), mat('lns', '#bfe8ff', .05, coat=1, emit=.2), parent=mg, rot=(pi / 2, 0, 0)); cyl(.014, .16, (0, 0, -.05), mat('otk', '#8a6238', .9), parent=mg); nt = [text('♪', .2, (0, 0, -9), mat('ink', '#1d2440', .8)) for _ in range(0)]; cam = Cam(32)
    def f(t, T): z = walk(h, t, 1.7, .5); x = .95 - 1.15 * t; cam_face(h, x, 2.4, z + .03, pi / 2 - .75); [arm(h, i, -.6, -.1, .5) for i in (0, 1)]; h['head'].rotation_euler = (.14, .1 * math.sin(t * 6), .35); blink_p(h, t, (.5, 1.1)); [(stand(p), cam_face(p, (-.75, .15)[i], 4.0, .03, (-.9, .9)[i] + .3 * math.sin(t * 3)), setattr(p['head'], 'rotation_euler', (-.1, 0, .3 * math.sin(t * 5 + i)))) for i, p in enumerate(P)]; arm(P[0], 0, 1.4, -.1, 1.0); arm(P[1], 1, .8, .1, 2.0); mg.location = hnd(P[0], 0) + Vector((0, -.05, .05)); cam.put(lerp((.2, -1.3, 1.4), (.0, -1.2, 1.45), ease(t / T)), (-.02, 3, 1.28), None, .008, t)
    return f
def s_novel():
    """It is in the book."""
    study(); desk(2.3, .80); p = hook('happy'); pg = mat('pge', '#fff8e6', .8); ld = mat('lth', '#8a2f2a', .5, coat=.3); B = empty((0, 2.22, 1.02)); B.rotation_euler = (.38, 0, 0); S = [empty((0, 0, 0), B) for _ in range(2)]; [(box((.50, .03, .68), (q * .26, .02, 0), ld, parent=s, bevel=.01), box((.46, .05, .63), (q * .245, -.012, 0), pg, parent=s, bevel=.012)) for q, s in zip((-1, 1), S)]; ik = mat('ink', '#1d2440', .8); boxes([((.34 if k % 4 else .24, .004, .016), (-.25, -.040, .22 - .055 * k)) for k in range(9)], mat('lin', '#a89c88', .9), S[0]); T_ = [text(s, z_, (.25, -.042, h), mat('redt', '#d8322a', .6) if i == 1 else ik, parent=S[1], depth=.001) for i, (s, z_, h) in enumerate((('CHAPTER 9', .058, .22), ('IT WAS ME', .078, .06)))]; fc = [ball((.055, .006, .055), (.25, -.040, -.14), mat('sml', '#ffd23f', .6), S[1], seg=24)]; [ball((.008, .006, .012), (.25 + q * .02, -.047, -.125), ik, S[1], seg=10) for q in (1, -1)]; tube([(.25 - .028, -.047, -.150), (.25, -.048, -.168), (.25 + .028, -.047, -.150)], .004, ik, S[1]); cam = Cam(35)
    def f(t, T): o = ease((t - .55) / .5); S[0].rotation_euler.z = (1 - o) * 1.35; S[1].rotation_euler.z = -(1 - o) * 1.35; stand(p); cam_face(p, 0, 2.95, .05, 0); [arm(p, i, 1.05, .28 * o + .02, .75) for i in (0, 1)]; u = ease((t - 2.0) / .2); p['head'].rotation_euler = (-.10 - .05 * u, 0, .12 * math.sin(t * 2.5)); blink_p(p, t, (.5, 2.15)); [setattr(x_, 'scale', (max(.001, ease((t - 1.2 - .5 * i) / .2)),) * 3) for i, x_ in enumerate(T_)]; cam.put(lerp((.25, -.2, 1.62), (.03, .55, 1.50), ease(t / T)), lerp((0, 2.9, 1.35), (0, 2.6, 1.24), ease(t / T)), None, .005, t)
    return f
def s_cta():
    """One more delivery."""
    street(); h = hook('happy'); m = tott('sad'); pn = piano(1.0); P = [carter(0, 'happy'), carter(1, 'happy')]; rb = mat('rbn', '#e0304a', .5, sheen=.5); box((.10, .60, 1.28), (0, .09, .62), rb, parent=pn, bevel=.01); [ball((.13, .05, .075), (q * .12, -.02, 1.30), rb, pn, (0, q * -.4, 0), 24) for q in (1, -1)]; cam = Cam(31)
    def f(t, T):
        u = ease((t - 1.35) / .7); y = lerp(5.5, 2.75, u) if 0 else 2.9; x = lerp(3.4, .05, u); pn.location = (x, 2.55, .05 + .03 * abs(math.sin(t * 14)) * (u < 1)); pn.rotation_euler = (0, .03 * math.sin(t * 9) * (u < 1), .0); stand(h); cam_face(h, -.38, 3.45, .03, 0); [arm(h, i, 2.5 + .15 * math.sin(t * 9 + i) if t < 1.4 else .5, -.2, .4 if t < 1.4 else 1.5) for i in (0, 1)]; h['head'].rotation_euler = (.0, .07 * math.sin(t * 5), lerp(0, .3, u)); blink_p(h, t, (.6, 2.0, 3.0)); stand(m); cam_face(m, .46, 3.5, .03, 0); k = ease((t - 2.1) / .2); [arm(m, i, lerp(.5, 1.45, k), lerp(.1, -.05, k), lerp(1.5, 2.1, k)) for i in (0, 1)]; m['head'].rotation_euler = (-.05 - .15 * k, 0, (-.35 if t < 1.4 else .1) + .25 * math.sin(t * 10) * k); blink_p(m, t, (.9, 2.4, 3.2))
        for i, p in enumerate(P): walk(p, t, 2.2, .45, False) if u < 1 else stand(p); cam_face(p, x + (1.02, 1.5)[i], 2.75 + .5 * i, .03, pi / 2 - .5 if u < 1 else .2); [arm(p, j, 1.35, -.1, .3) for j in (0, 1)]
        cam.put(lerp((.2, -1.5, 1.5), (.0, -1.95, 1.6), ease(t / T)), (.02, 3.2, 1.18), None, .008, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
