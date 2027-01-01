"""Episode: George Washington's Library Book Is 221 Years Late.  Usage: python library.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. One library, three centuries: shelves at y = 4, desk at y = 1.2. People face +Y at rest and are turned to the camera at -Y."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from people import *
from people import _torus
from octopus import pt, see_through, pane
from pizza import text
from beards import tricorn, hnd, cam_face
FPS = 24
SHOTS = {'owe': 4.0, 'died': 2.65, 'visit': 2.7, 'york': 1.8, 'office': 3.2, 'borrow': 1.4, 'name': 3.0, 'never': 1.5, 'invent': 4.3, 'heap': 3.7, 'found': 2.9, 'sign': 1.2, 'shelf': 2.4, 'shock': 2.25, 'copy': 4.5, 'fine': 2.05, 'forgiven': 2.1, 'return': 1.05, 'cta': 4.1}
FAST = {'heap', 'invent', 'office'}
RR = lambda s: random.Random(s)
GOLD = lambda: mat('goldx', '#f0b429', .22, .95)
BC = ('#8a2f2a', '#2f5a8a', '#3f7a4a', '#c8963a', '#6a3f7a', '#d9cfb8', '#2a3a4a', '#b8582f')
def george(face='happy', s=1.12):
    p = person(skin='#f0c6a4', hair='#eeeae2', shirt='#243a66', pants='#e8d9b0', shoes='#1d1712', style='short', face=face, scale=s, head=1.2); lids(p); h = p['head']; w = mat('wig', '#f4f1ea', .9, bump=.6, bump_scale=30, sheen=.3); [ball((.052, .085, .040), (q * .168, -.02, z), w, h) for q in (1, -1) for z in (.15, .215)]; ball((.06, .05, .12), (0, -.19, .06), w, h); ball((.05, .03, .03), (0, -.20, .15), mat('bow', '#1d1a22', .7), h)
    bf = mat('buff', '#ead9a8', .8, sheen=.3); o = lathe([(.165, .12), (.19, -.05), (.25, -.36), (.235, -.36), (.15, 0)], mat('gcoat', '#243a66', .8, sheen=.5), parent=p['body']); o.scale.y = .8; [tube([(q * .075, .118, .47), (q * .060, .134, .25), (q * .055, .138, .05)], .026, bf, p['body']) for q in (1, -1)]; [ball(.012, (q * .085, .135, .10 + k * .09), GOLD(), p['body'], seg=10) for q in (1, -1) for k in range(4)]; [cyl(.054, .055, (0, 0, -.19), bf, parent=e) for e in p['elbows']]; ball((.055, .03, .075), (0, .11, .48), mat('jab', '#ffffff', .8, bump=.5), p['body']); return p
def librarian(era=0, face='happy'):
    p = person(**[dict(skin='#eab894', hair='#8a7a6a', shirt='#5a3a30', pants='#3a2f2a', style='short', collar='#ffffff'), dict(skin='#f0c6a4', hair='#5a3a22', shirt='#6a8a5a', pants='#4a4238', style='bun', collar='#ffffff'), dict(skin='#8a5636', hair='#1a1210', shirt='#e0684a', pants='#2f4a6a', style='curly')][era], shoes='#2a1e18', glasses=True, face=face); lids(p); return p
def room(era=0, gap=False, y=4.0, win=True):
    """Bookshelves with a window. era: 0 candlelit 1789, 1 warm 1934, 2 bright 2010."""
    sky('#6fb4ec', '#cfe6f6', '#f6f0e0', .7); wd = mat('shelf%d' % era, ('#6a3d22', '#7a4a2a', '#e6dcc8')[era], .5, bump=.25, coat=.2); wl = mat('wall%d' % era, ('#35604f', '#8a4a3a', '#7fb8c8')[era], .9); box((9, 8, .1), (0, 1, -.05), mat('fl%d' % era, ('#9a6a3e', '#a87a4a', '#c9b48a')[era], .4, bump=.2, coat=.3)); box((3.0, 4.4, .012), (0, .9, .006), mat('rug%d' % era, ('#8a2f3a', '#3a5a4a', '#e0a03a')[era], .95, sheen=.5)); W = .62 if win else 0
    [box(s, c, wl) for s, c in (((3.9, .2, 4.4), (-(W + 1.95), y + .25, 2.2)), ((3.9, .2, 4.4), (W + 1.95, y + .25, 2.2)))]; win and [box(s, c, wl) for s, c in (((1.24, .2, 1.15), (0, y + .25, .575)), ((1.24, .2, 1.6), (0, y + .25, 3.6)))]; R = RR(4 + era); B = {c: [] for c in BC}; S = []
    for s in (1, -1):
        x0 = W + .22; S += [((.06, .36, 3.0), (s * x0, y, 1.5)), ((.06, .36, 3.0), (s * (x0 + 1.9), y, 1.5))] + [((1.9, .35, .05), (s * (x0 + .95), y - .003, .08 + k * .48)) for k in range(7)]
        for k in range(6):
            x = .06
            while x < 1.80:
                w = R.uniform(.045, .085); h = R.uniform(.27, .38); hole = gap and s == 1 and k == 2 and .5 < x < .78; x += w / 2
                if not hole and R.random() > .05: B[R.choice(BC)].append(((w * .94, .22, h), (s * (x0 + x), y - .05, .105 + k * .48 + h / 2)))
                x += w / 2 + .004
    boxes(S, wd); [boxes(v, mat('bk' + c, c, .6), None) for c, v in B.items() if v]
    if win: wh = mat('wfr', '#fffaf0', .5); [box(s, c, wh, bevel=.01) for s, c in (((1.36, .16, .09), (0, y + .12, 1.16)), ((1.34, .13, .09), (0, y + .13, 2.79)), ((.09, .14, 1.6), (.62, y + .125, 1.98)), ((.09, .14, 1.6), (-.62, y + .125, 1.98)), ((.045, .05, 1.6), (0, y + .15, 1.98)), ((1.2, .045, .045), (0, y + .155, 1.98)))]
    area((1.6, -2.4, 3.2), (0, 1.5, 1.1), 2.4, (170, 180, 230)[era], ('#ffe0b0', '#ffe8c8', '#fff8f0')[era]); area((-2.4, 1.0, 3.2), (0, 2.5, 1), 1.6, 70, '#ffd8a8' if era < 2 else '#ffffff'); bpy.context.scene.view_settings.exposure = .45; return y
def desk(era=0, y=1.2): w = mat('desk%d' % era, ('#7a4526', '#6a3d22', '#f2ece0')[era], .35, coat=.5, bump=.15); box((2.5, .75, .96), (0, y, .48), w, bevel=.02); box((2.62, .85, .05), (0, y, .985), mat('dtop%d' % era, ('#8f5a34', '#8a5230', '#d99a50')[era], .3, coat=.5), bevel=.012); [box((.72, .02, .62), (x, y - .385, .50), mat('pnl%d' % era, ('#8f5a34', '#8a5230', '#e0684a')[era], .5), bevel=.02) for x in (-.8, 0, .8)]; return 1.012
def book(c='#8a2f2a', s=1.0, t='', parent=None): g = empty(parent=parent, name='book'); g.scale = (s,) * 3; m = mat('bk' + c, c, .55, coat=.2); pg = mat('pgs', '#f6ecd2', .9); box((.19, .035, .27), (0, 0, .135), m, parent=g, bevel=.006); box((.165, .037, .25), (.016, 0, .135), pg, parent=g); [box((.19, .006, .27), (0, q * .020, .135), m, parent=g, bevel=.002) for q in (1, -1)]; box((.11, .003, .05), (0, -.0245, .19), GOLD(), parent=g); [box((.15, .003, .006), (0, -.0245, z), GOLD(), parent=g) for z in (.03, .245)]; return g
def candle(loc): g = empty(loc); cyl(.05, .015, (0, 0, .008), GOLD(), parent=g); cyl(.016, .16, (0, 0, .09), mat('wax', '#f8f0dc', .5, sss=.3), parent=g); f = ball((.012, .012, .030), (0, 0, .20), mat('flm', '#ffb84a', .5, emit=14), g, seg=12); pt((loc[0], loc[1] - .05, loc[2] + .25), 5, '#ffb060', .04); return f
def computer(loc): g = empty(loc); k = mat('pcb', '#2a2f38', .4); box((.46, .03, .30), (0, 0, .28), k, parent=g, bevel=.01); box((.05, .05, .14), (0, .02, .07), k, parent=g); box((.20, .14, .015), (0, 0, .008), k, parent=g); return g
def quill(L=.20): g = empty(); tube([(0, 0, 0), (.02, .01, L * .5), (.07, .02, L)], .006, mat('quill', '#fffaf0', .6), g, [.3, 1, 1]); ball((.022, .005, .075), (.045, .016, L * .72), mat('quill', '#fffaf0', .6), g, (0, .45, 0), seg=16); return g
def strip(n=60, w=.34):
    """A very long receipt, laid along a path by put(points)."""
    me = bpy.data.meshes.new('rc'); me.from_pydata([(0, 0, 0)] * (2 * n), [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)]); me.polygons.foreach_set('use_smooth', [True] * (n - 1)); me.materials.append(mat('rcpt', '#fffdf6', .8, emit=.05)); o = bpy.data.objects.new('rc', me); bpy.context.collection.objects.link(o); L = [(me2, a) for a, me2 in ((0, me),)]
    ink = bpy.data.meshes.new('ri'); ink.from_pydata([(0, 0, 0)] * (4 * (n - 1)), [], [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n - 1)]); ink.materials.append(mat('rink', '#3a3f4a', .8)); q = bpy.data.objects.new('ri', ink); bpy.context.collection.objects.link(q); R = RR(2); W = [R.uniform(.35, .85) for _ in range(n)]
    def put(path, k=1.0):
        P = [Vector(path(i / (n - 1) * k)) for i in range(n)]; me.vertices.foreach_set('co', [c for p in P for s in (-w / 2, w / 2) for c in (p.x + s, p.y, p.z)]); I = []
        for i in range(n - 1): a, b = P[i], P[i + 1]; N = (b - a).cross(Vector((1, 0, 0))); N = N.normalized() * .003 if N.length > 1e-9 else Vector((0, -.003, 0)); N = N if (N.y < 0 or N.z > 0) else -N; c1, c2 = a.lerp(b, .3) + N, a.lerp(b, .62) + N; x0, x1 = -w * .40, -w * .40 + w * .8 * W[i]; I += [c1.x + x0, c1.y, c1.z, c1.x + x1, c1.y, c1.z, c2.x + x1, c2.y, c2.z, c2.x + x0, c2.y, c2.z]
        ink.vertices.foreach_set('co', I); me.update(); ink.update()
    return put
def frame_(w=.95, h=1.25):
    """A gilt frame round a hole; whoever stands behind it is the portrait."""
    g = empty(); gd = GOLD(); [box(s, c, gd, parent=g, bevel=.03) for s, c in (((w + .22, .09, .12), (0, 0, h / 2 + .04)), ((w + .22, .09, .12), (0, 0, -h / 2 - .04)), ((.12, .085, h + .1), (w / 2 + .04, 0, 0)), ((.12, .085, h + .1), (-w / 2 - .04, 0, 0)))]; box((3, .02, 3), (0, .78, 0), mat('pbk', '#5a4a34', .9, vary=.3, bump_scale=3), parent=g); return g
def portraitwall(era=2, x=0, z=1.55, y=2.6, w=.95, h=1.25): m = mat('wall%d' % era, '#7fb8c8', .9); [box(s, c, m) for s, c in (((4, .1, 5), (x - 2 - w / 2, y + .04, 2.5)), ((4, .1, 5), (x + 2 + w / 2, y + .04, 2.5)), ((w, .1, 3), (x, y + .04, z + h / 2 + 1.5)), ((w, .1, z - h / 2), (x, y + .04, (z - h / 2) / 2)))]; g = frame_(w, h); g.location = (x, y, z); return g
# ---------- shots ----------
def s_owe():
    """The bill keeps coming."""
    room(2, win=False); portraitwall(); p = george('wow'); z = desk(2, 1.0); q = librarian(2, 'sad'); pr = empty((.15, .98, z)); box((.46, .32, .22), (0, 0, .11), mat('prn', '#2a2f38', .4), parent=pr, bevel=.03); box((.38, .02, .02), (0, -.165, .15), mat('slot', '#0a0c10', .5), parent=pr); g = ball(.012, (.17, -.165, .19), mat('led', '#5aff8a', .5, emit=6), pr); put = strip(90, .36); tot = empty(); box((.74, .012, .20), (0, 0, 0), mat('redt', '#d8322a', .6), parent=tot, bevel=.01); text('$300,000', .145, (0, -.010, 0), mat('wht', '#ffffff', .6, emit=.4), parent=tot, depth=.002); cam = Cam(31)
    L = [(0, 0), (.10, -.02), (.30, -.32), (1.2, -.52), (1.45, -.95), (3.2, -2.1)]
    def path(s):   # arc length s in metres from the slot: out, over the edge, down, along the floor
        x = .15; A = (.10, 1.165 - .0, .0)
        if s < .22: return (x, .81 - s, z + .15 - 2.2 * s * s)
        if s < 1.12: u = s - .22; return (x + .03 * math.sin(u * 7), .585 - .05 * math.sin(u * 5), z + .045 - u)
        u = s - 1.12; return (x - .10 * u + .05 * math.sin(u * 4), .57 - u, max(.022, .155 - .5 * u) + .035 * abs(math.sin(u * 6)))
    def f(t, T):
        k = .55 + 2.9 * ease(t / 3.3); put(path, k); pr.location.z = z + .004 * abs(math.sin(t * 40)) * (t < 3.3); cam_face(p, 0, 3.02, 1.55 - 1.42 * 1.12 + .03); stand(p); p['head'].rotation_euler = (-.16 * ease((t - .7) / .4), 0, .45 * math.sin(t * 1.7) * ease(t / .6)); blink_p(p, t, (.9, 2.3, 3.4)); stand(q); cam_face(q, .88, 1.75, 0, -.55); arm(q, 0, 1.0, -.1, 1.5); arm(q, 1, 1.0, -.1, 1.5); q['head'].rotation_euler = (-.12, 0, -.1); blink_p(q, t, (.6, 2.0, 3.2)); u = ease((t - 2.25) / .25); tot.scale = (max(.001, u * (1 + .3 * math.sin(pi * u))),) * 3; tot.location = (.13, .47, .70); tot.rotation_euler = (0, -.05, 0); cam.put(lerp((.35, -1.9, 1.75), (.05, -2.5, 1.45), ease(t / T)), lerp((0, 2, 1.45), (.05, 1.5, 1.05), ease(t / T)), None, .01, t)
    return f
def s_died():
    """A small brass plaque with bad news on it."""
    room(2, win=False); g = portraitwall(); p = george('sad'); box((.62, .03, .20), (0, -.03, -.80), GOLD(), parent=g, bevel=.01); text('1732 - 1799', .085, (0, -.048, -.80), mat('ink', '#2a1e16', .8), parent=g, depth=.001); dr = ball((.014, .010, .022), (0, 0, -9), mat('swt', '#8fd8ff', .1, coat=1, emit=.2), seg=14); cam = Cam(36)
    def f(t, T): cam_face(p, 0, 3.02, 1.55 - 1.42 * 1.12 + .03); stand(p); k = ease((t - .4) / .3); p['head'].rotation_euler = (-.20 * ease((t - 1.2) / .3), 0, lerp(.35, -.3, ease((t - .9) / .5))); blink_p(p, t, (.5, .75, 1.9)); m = p['head'].matrix_world @ Vector((-.115, .135, .235)); dr.location = m + Vector((0, -.01, -.16 * ease((t - 1.1) / 1.2))); cam.put(lerp((.15, -.3, 1.55), (.02, .25, 1.45), ease(t / T)), lerp((0, 2.6, 1.55), (0, 2.6, 1.36), ease(t / T)), None, .005, t)
    return f
def s_visit():
    """1789. Nothing suspicious."""
    room(0); z = desk(0); p = george('happy'); tricorn(p['head'], '#1d2226', '#f0d070', .95); q = librarian(0, 'happy'); c = candle((.95, 1.15, z)); b = [book(BC[i], 1, '') for i in range(3)]; [setattr(o, 'location', (-.95, 1.25, z + .03 + i * .045)) or setattr(o, 'rotation_euler', (pi / 2, 0, .2 * i)) for i, o in enumerate(b)]; cam = Cam(32)
    def f(t, T): y = lerp(-.9, .25, ease(t / 1.8)); dz = walk(p, t, 1.7, .5 * (1 - ease((t - 1.3) / .5))); p['root'].location = (-.28, y, dz); p['root'].rotation_euler.z = -.25 + .9 * ease((t - 1.5) / .6) * 1.0; k = ease((t - 1.7) / .3); k and arm(p, 0, lerp(.1, 2.3, k), .05, lerp(.3, 1.2, k)); p['head'].rotation_euler.z = .8 * ease((t - 1.5) / .5); blink_p(p, t, (2.2,)); stand(q); cam_face(q, .25, 1.95, 0, .1); arm(q, 1, 1.9 * ease((t - 1.5) / .3), .2, 1.3); arm(q, 0, .9, -.1, .8); q['head'].rotation_euler = (-.05, 0, .1); blink_p(q, t, (.8, 2.1)); c.scale = (1, 1, 1 + .15 * math.sin(t * 17)); cam.put(lerp((.75, -3.3, 1.75), (.55, -2.3, 1.6), ease(t / T)), lerp((0, 2, 1.45), (0, 1.5, 1.28), ease(t / T)), None, .01, t)
    return f
def s_york():
    """New York, 1789: brick houses, masts behind."""
    sky('#4f97dc', '#b4d8f2', '#f8ecd4', .9); sun((.85, .15, -.6), 4.2, '#ffe6c0', .02); bpy.context.scene.view_settings.exposure = .6; box((80, 80, .2), (0, 30, -.1), mat('cob', '#a89a88', .95, bump=1.0, bump_scale=6, vary=.2)); C = ('#b5563e', '#c9785a', '#d9c6a0', '#9a4634', '#8fa8a0'); wn, tr = mat('wn', '#5f7f9a', .15, coat=1), mat('trw', '#fffaf0', .6)
    for s in (1, -1):
        for i in range(5):
            h = 4.4 + .8 * ((i * 2 + (s > 0)) % 3); x, y = s * 4.3, 6 + i * 4.3; c = C[(i + 2 * (s > 0)) % 5]; box((4, 4.1, h), (x, y, h / 2), mat('br' + c, c, .9, bump=.5, bump_scale=8)); (bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=3.05, radius2=1.1, depth=1.3, location=(x, y, h + .65), rotation=(0, 0, pi / 4)), bpy.context.object.data.materials.append(mat('rfy', '#6a5048', .9, bump=.6, bump_scale=5))); [(box((.06, .8, 1.0), (x - s * 2.02, y + a, b), wn), box((.05, .98, 1.18), (x - s * 2.00, y + a, b), tr)) for a in (-1, 1) for b in (1.5, 3.3) if b < h - .6]
    box((3.4, 2.4, 4.6), (0, 30, 2.3), mat('hallb', '#f0e6d0', .7)); cyl(1.0, 2, (0, 30, 5.6), mat('trw', '#fffaf0', .6)); cyl(1.05, 1.8, (0, 30, 7.5), mat('cop', '#5fa08a', .5), .1); [cyl(.2, 3.2, (x, 28.6, 1.9), mat('trw', '#fffaf0', .6)) for x in (-1.3, -.45, .45, 1.3)]; from kit2 import Copies
    sg = empty((-1.55, 5.2, 2.75)); box((1.5, .07, .55), (0, 0, 0), mat('sgn', '#2f5a4a', .6), parent=sg, bevel=.02); text('LIBRARY', .24, (0, -.045, 0), GOLD(), parent=sg, depth=.004); pole = cyl(.03, 1.9, (-1.75, 5.22, 3.1), mat('irn', '#22262c', .5), rot=(0, pi / 2, 0)); p = george('happy'); tricorn(p['head'], '#1d2226', '#f0d070', .95); cam = Cam(30)
    def f(t, T): y = 2.2 + 1.3 * t; dz = walk(p, t, 1.7, .5); p['root'].location = (.15 - .25 * t, y, dz); p['root'].rotation_euler.z = .18; sg.rotation_euler.x = .06 * math.sin(t * 3); blink_p(p, t, (1,)); cam.put(lerp((.5, -2.2, 1.9), (.2, -1.3, 1.8), ease(t / T)), lerp((0, 8, 3.2), (-.1, 8, 2.9), ease(t / T)), None, .01, t)
    return f
def s_office():
    """Five months into a brand new job."""
    sky('#4f97dc', '#b4d8f2', '#f8ecd4', .9); sun((.85, .15, -.6), 4.0, '#ffe6c0', .02); bpy.context.scene.view_settings.exposure = .6; w = mat('trw', '#fffaf0', .6); box((9, 6, .2), (0, 3, -.1), mat('flb', '#b8875a', .5, bump=.2)); box((9, .3, 7), (0, 5.2, 3.5), mat('fac', '#f0e2c0', .8)); [cyl(.26, 5, (x, 4.0, 2.5), w) for x in (-2.2, 2.2)]; rd, bl = mat('bnr', '#c8342a', .8, sheen=.3), mat('bnb', '#2f4f9a', .8, sheen=.3)
    from mayor import bunting; bunting(4.9, 3.5, 6, 14); bunting(4.85, 2.9, 6, 12)
    [box((.05, .05, .8), (x * .32, 1.15, .4), w) for x in range(-6, 7)]; box((4.4, .10, .07), (0, 1.15, .83), w, bevel=.02); p = george('happy'); tricorn(p['head'], '#1d2226', '#f0d070', .95); cf = [(box((.05, .003, .035), (0, 0, -9), mat('cf' + c, c, .6)), R.uniform(-1.5, 1.5), R.uniform(.5, 2.4), R.random()) for R in [RR(4)] for c in ('#e0322a', '#ffffff', '#3f6fd0', '#ffc83a') * 14]; card = empty(); box((.50, .02, .40), (0, 0, 0), mat('cal', '#fffdf4', .8), parent=card, bevel=.008); box((.50, .025, .09), (0, -.001, .155), rd, parent=card); nums = [text(str(i + 1), .22, (0, -.014, -.045), mat('ink', '#2a1e16', .8), parent=card, depth=.001) for i in range(5)]; text('MONTH', .055, (0, -.017, .155), w, parent=card, depth=.001); cam = Cam(33)
    def f(t, T):
        stand(p); cam_face(p, -.05, 2.0, 0, .2 * math.sin(t * 2)); arm(p, 1, 2.6, -.30 - .2 * math.sin(t * 8), .25); arm(p, 0, .95, .30, 1.15, -.1); p['head'].rotation_euler = (.05, .05 * math.sin(t * 3), .25 * math.sin(t * 1.6)); blink_p(p, t, (.7, 1.9, 2.8)); h = hnd(p, 0); card.location = h + Vector((.06, -.09, -.06)); n = min(4, int(max(0, t - .9) / .38)); [setattr(o, 'hide_render', i != n) for i, o in enumerate(nums)]; card.rotation_euler = (0, .05 * math.sin(t * 5), 0)
        for o, x, y, q in cf: a = (q + t * .28) % 1; o.location = (x + .1 * math.sin(a * 20), y, 3.0 - 3.2 * a); o.rotation_euler = (a * 31, a * 23, q * 6)
        cam.put(lerp((.3, -2.0, 1.5), (.08, -1.3, 1.5), ease(t / T)), (.05, 2, 1.38), None, .012, t)
    return f
def s_borrow():
    """One. Two."""
    room(0); z = desk(0); p = george('happy'); B = [book('#8a2f2a', 1.25), book('#2f5a8a', 1.25)]; candle((.95, 1.1, z)); cam = Cam(36)
    def f(t, T):
        stand(p); cam_face(p, 0, 1.95); [arm(p, i, 1.15, -.08, .85) for i in (0, 1)]; p['head'].rotation_euler = (-.22, .05 * math.sin(t * 5), 0); blink_p(p, t, (.7,))
        for i, o in enumerate(B): a = ease((t - .10 - .42 * i) / .22); o.location = (.02 * i, 1.12 - .17, lerp(z + .9, z + .03 + .055 * i, a)); o.rotation_euler = (-pi / 2, 0, .12 - .2 * i); o.scale = (1.25,) * 3; o.hide_render = a <= 0
        cam.put(lerp((.3, -1.0, 1.65), (.08, -.65, 1.6), ease(t / T)), (0, 1.5, 1.32), None, .008 + .02 * max(math.exp(-abs(t - .32) * 14), math.exp(-abs(t - .74) * 14)), t * 3)
    return f
def ledger(parent=None, pages=True):
    g = empty(parent=parent); c = mat('ledc', '#5a2f1c', .5, coat=.3); pg = mat('ledp', '#f2e2bc', .9, vary=.06, bump_scale=6); box((1.24, .84, .03), (0, 0, .015), c, parent=g, bevel=.01)
    for s in (1, -1): o = lathe([(0, 0), (0, .001)], pg); bpy.data.objects.remove(o); tb = box((.59, .80, .035), (s * .298, 0, .045), pg, (0, s * .03, 0), g, .008); [box((.50, .004, .001), (s * .30, .26 - i * .085, .0655), mat('rule', '#b89a6a', .9), (0, s * .03, 0), g) for i in range(8)]
    return g
def s_name():
    """Under 'name'."""
    from beards import velvet; room(0, win=False); z = desk(0); g = ledger(); g.location = (0, 1.05, z); g.rotation_euler = (.0, 0, 0); ik = mat('inkb', '#2a2440', .7); text('NAME', .07, (.30, .335, .070), ik, (0, 0, 0), g, .0006); [text(s, .055, (-.30, .30 - i * .085, .070), ik, (0, 0, .0), g, .0004) for i, s in enumerate(('J. Jay', 'A. Burr', 'A. Hamilton', 'G. Clinton'))]; L = []; x = 0; s = 'President'
    full = text(s, .155, (.30, .10, .072), ik, (0, 0, .03), g, .0012); q = quill(.34); hd = empty(); sk = mat('skinq', '#eab894', .5, sss=.25); ball((.050, .060, .042), (.045, -.035, .050), sk, hd); [ball((.014, .030, .014), (.012 + .018 * i, .010 - .008 * i, .030), sk, hd, (-.5, 0, 0), seg=16) for i in range(3)]; tube([(.05, -.06, .055), (.16, -.30, .13), (.26, -.52, .26)], .058, mat('sleeve', '#5a3a30', .85), hd); cv = box((.70, .24, .004), (0, 0, 0), mat('ledp', '#f2e2bc', .9, vary=.06, bump_scale=6), parent=g); cv.hide_render = True; candle((.78, 1.35, z)); cam = Cam(38); dg = None
    bpy.context.view_layer.update(); wd = full.dimensions.x; cut = full.data
    def f(t, T):
        k = ease((t - .55) / 1.55); n = int(round(k * len(s) + .2)); cut.body = s[:n] if n else ' '; cut.align_x = 'LEFT'; full.location.x = .30 - wd / 2; xx = .30 - wd / 2 + wd * k; pen = g.location + Vector((xx, .10 + .035 * math.sin(t * 24) * (0 < k < 1), .075 + .06 * (k >= 1) * ease((t - 2.1) / .3) + .02 * (k <= 0))); q.location = pen; q.rotation_euler = (0, .25, -.3); hd.location = pen + Vector((.01, 0, 0)); cam.put(lerp((.16, .15, 2.25), (.31, .42, 2.02), ease(t / T)), lerp((.15, 1.10, z), (.31, 1.13, z), ease(t / T)), None, .004, t)
    return f
def s_never():
    """Out the door, with both books."""
    room(0); z = desk(0); p = george('happy'); tricorn(p['head'], '#1d2226', '#f0d070', .95); B = [book('#8a2f2a', 1.2), book('#2f5a8a', 1.2)]; q = librarian(0, 'happy'); cam = Cam(33)
    def f(t, T):
        y = .1 - .95 * t; dz = walk(p, t + .2, 1.9, .5); cam_face(p, .12 - .1 * t, y, dz, .1); arm(p, 0, 1.15, -.10, 1.15); h = hnd(p, 0); [setattr(o, 'location', h + Vector((-.13, -.055 + .05 * i, -.10))) or setattr(o, 'rotation_euler', (0, .12, .1)) for i, o in enumerate(B)]; p['head'].rotation_euler = (.05, .05 * math.sin(t * 9), 0); blink_p(p, t, (.6,)); stand(q); cam_face(q, .85, 1.9, 0, .35); arm(q, 0, 2.6, -.2 - .25 * math.sin(t * 11), .3); blink_p(q, t, (.9,)); cam.put((.3, -2.9 - .5 * t, 1.45), (-.05, .5, 1.28), None, .012, t)
    return f
def s_invent():
    """The world moves on. The gap does not."""
    room(1, gap=False); z = desk(1); q = librarian(1, 'sad'); tb = mat('clk', '#8a5230', .4); cp = pane(.88); bl = empty((-.72, 1.15, z + .62)); gls = ball(.105, (0, 0, 0), mat('blb', '#fff2b0', .2, emit=9), bl); cyl(.045, .09, (0, 0, .13), mat('brs', '#c9a04a', .3, .9), parent=bl); tube([(0, 0, .17), (0, 0, 2.4)], .008, mat('irn', '#22262c', .5), bl); li = pt((-.72, 1.0, z + .55), 22, '#ffd890', .1)
    import kit2; car = empty((0, 7.2, 1.28)); cb = mat('mt', '#c8342a', .25, coat=.7); blk = mat('tyr', '#1d1f24', .8); [box(s, c, cb, parent=car, bevel=.05) for s, c in (((1.25, .5, .24), (0, 0, .28)), ((.42, .48, .16), (.38, 0, .44)))]; box((.62, .50, .05), (-.18, 0, .86), blk, parent=car, bevel=.02); [cyl(.015, .42, (x, -.24, .62), blk, parent=car) for x in (-.45, .1)]; Wh = [cyl(.17, .08, (x, -.28, .17), blk, parent=car, rot=(pi / 2, 0, 0)) for x in (-.4, .42)]; [cyl(.08, .09, (x, -.285, .17), mat('hub', '#ffe9b0', .4), parent=car, rot=(pi / 2, 0, 0)) for x in (-.4, .42)]; ball((.10, .10, .11), (-.1, -.05, .72), mat('skinq', '#eab894', .5), car)
    bp = kit2.biplane(); bp = bp[0]; box((60, 40, .1), (0, 26, 1.2), mat('grs', '#7fae5a', .95, vary=.3)); cam = Cam(33)
    def f(t, T):
        on = t > 1.15; gls.hide_render = False; bl.scale = (1 + .25 * math.exp(-abs(t - 1.2) * 9),) * 3; li.data.energy = 26 * on; gls.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 9 * on; car.location.x = -2.4 + 3.3 * (t - 1.45); car.location.z = 1.28 + .015 * math.sin(t * 40); k = t - 2.45; bp.location = (2.6 - 2.6 * k, 9, 2.45 + .15 * k); bp.scale = (.30,) * 3; bp.rotation_euler = (0, .05, pi / 2 * 1.0); stand(q); cam_face(q, .66, 1.85, 0, .12); [arm(q, i, 1.15, -.35, 1.9 if i else 1.7) for i in (0, 1)]; arm(q, 0, 1.0, -.05, .7 + .12 * abs(math.sin(t * 9))); arm(q, 1, 1.0, -.05, .8); late = ease((t - 3.45) / .25); q['head'].rotation_euler = (-.05 - .15 * late, .18 * late, lerp(.5 * math.sin(t * 1.9), 0, late)); blink_p(q, t, (.7, 2.0, 3.6, 3.85)); cam.put(lerp((.3, -2.1, 1.6), (.05, -1.45, 1.58), ease(t / T)), lerp((0, 2, 1.45), (.02, 2, 1.42), ease(t / T)), None, .008, t)
    return f
class Trash:
    def __init__(s, n=150, r=1.15, h=.75, at=(0, 1.6)):
        R = RR(9); s.P = []; M = [mat('pp%d' % i, c, .85) for i, c in enumerate(('#f6ecd2', '#e8d8b0', '#fffaf0', '#d9c69a', '#c9b48a'))]; ball((r, r * .7, h * .86), (at[0], at[1], 0), mat('ppb', '#d9c69a', .95, bump=1, bump_scale=8, vary=.2))
        for i in range(n): a = R.uniform(0, 2 * pi); q = R.random() ** .5; x, y = math.cos(a) * r * q, math.sin(a) * r * .7 * q; z = h * .9 * math.sqrt(max(0, 1 - q * q)); o = box((R.uniform(.18, .30), R.uniform(.14, .24), .004), (at[0] + x, at[1] + y, z + R.uniform(0, .04)), R.choice(M), (R.uniform(-.6, .6) - .5 * y / .7, R.uniform(-.6, .6) + .7 * x, R.uniform(0, 6))); s.P.append(o)
        R2 = RR(4); [ball(.07 * R2.uniform(.7, 1.2), (at[0] + R2.uniform(-1, 1) * r, at[1] - .5 + R2.uniform(-.3, .3), .07), M[2], seg=10) for _ in range(12)]
        s.F = [(box((.22, .17, .003), (0, 0, -9), R2.choice(M)), R2.uniform(-1, 1), R2.uniform(-.6, .6), R2.uniform(1.4, 2.6), R2.random()) for _ in range(26)]; s.at = at
    def fly(s, t, on=1):
        for o, vx, vy, vz, q in s.F: a = (t + q * .8) % .8 if on else 9; o.location = (s.at[0] + vx * a * 1.6, s.at[1] - .1 + vy * a, .75 + vz * a - 4.2 * a * a); o.rotation_euler = (a * 9 + q, a * 7, q * 6); o.hide_render = a > .85
def cellar(): world_ = sky('#3a3a44', '#4a4650', '#2a2830', .5); wl = mat('brk', '#8a5a48', .95, bump=1, bump_scale=6, vary=.2); box((8, .2, 4), (0, 4, 2), wl); [box((.2, 9, 4), (s * 3, 0, 2), wl) for s in (1, -1)]; box((8, 10, .1), (0, 0, -.05), mat('cfl', '#8f877c', .9, vary=.2)); [box((.7, .6, .5), (x, y, z), mat('crt%d' % i, c, .9), (0, 0, r), bevel=.01) for i, (x, y, z, r, c) in enumerate(((-1.75, 3.2, .25, .1, '#b98a54'), (-1.7, 3.2, .76, -.15, '#a87a48'), (1.8, 3.1, .25, -.2, '#b98a54'), (1.9, 3.25, .76, .1, '#c9975c')))]; ball(.06, (.1, 1.2, 2.75), mat('bulb', '#ffe9a8', .3, emit=18)); tube([(.1, 1.2, 2.8), (.1, 1.2, 4)], .006, mat('irn', '#22262c', .5)); pt((.1, 1.0, 2.6), 75, '#ffd69a', .12); area((-1.5, -2.4, 2.4), (0, 1.6, .9), 1.8, 95, '#ffe6c8'); bpy.context.scene.view_settings.exposure = .55
def digger(face='happy'): p = person(skin='#eab894', hair='#8a4a22', shirt='#c9b48a', pants='#5a4a3c', shoes='#3a2a1c', style='messy', face=face, glasses=True); lids(p); [tube([(s * .09, .118, .44), (s * .085, .125, .2), (s * .09, .11, 0)], .014, mat('brc', '#8a2f2a', .7), p['body']) for s in (1, -1)]; ball((.03, .02, .02), (.0, .13, .46), mat('bwt', '#8a2f2a', .7), p['body']); return p
def s_heap():
    """1934: paper goes everywhere."""
    cellar(); H = Trash(); p = digger('wow'); g = None; cam = Cam(32)
    def f(t, T): H.fly(t, 1); stand(p); cam_face(p, 0, 2.05, .12 + .03 * math.sin(t * 9), .15 * math.sin(t * 5)); p['body'].rotation_euler.x = -.35 - .1 * math.sin(t * 12); [arm(p, i, 1.0 + .85 * max(0, math.sin(t * 12 + i * pi)), .15, .5) for i in (0, 1)]; p['head'].rotation_euler = (.15, 0, .2 * math.sin(t * 6)); blink_p(p, t, (.8, 2.2, 3.1)); cam.put(lerp((.5, -2.2, 1.35), (.1, -1.5, 1.3), ease(t / T)), lerp((0, 1.8, 1.05), (0, 1.8, .95), ease(t / T)), None, .012, t)
    return f
def s_found():
    """The record book."""
    cellar(); H = Trash(); p = digger('wow'); g = empty(); box((.52, .09, .62), (0, 0, 0), mat('ledc', '#5a2f1c', .5, coat=.3), parent=g, bevel=.015); box((.48, .07, .58), (.03, 0, 0), mat('ledp', '#f2e2bc', .9), parent=g); [box((.52, .096, .05), (0, 0, z), GOLD(), parent=g) for z in (.24, -.24)]; text('1789', .15, (0, -.048, .02), GOLD(), parent=g, depth=.003); du = [(ball(.012, (0, 0, -9), mat('dst', '#e8d8b0', .9, emit=.3), seg=8), R.uniform(-1, 1), R.uniform(-.5, 1), R.uniform(.3, 1)) for R in [RR(5)] for _ in range(40)]; cam = Cam(33)
    def f(t, T):
        u = ease((t - .1) / .5); stand(p); cam_face(p, 0, 2.05, .12); [arm(p, i, lerp(.9, 1.12, u), .02, lerp(.3, .60, u)) for i in (0, 1)]; h = (hnd(p, 0) + hnd(p, 1)) / 2; g.location = h + Vector((0, -.06, -.14)); g.rotation_euler = (0, .05 * math.sin(t * 4), 0); p['head'].rotation_euler = (-.05 + .08 * math.sin(t * 3), .08, .18 * math.sin(t * 1.8)); blink_p(p, t, (.7, 1.0, 2.1)); b = max(0, t - 1.0)
        for o, x, z, v in du: o.location = h + Vector((x * v * (1 - math.exp(-b * 3)) * .9, -.12 - .5 * v * b, z * .5 * b + .1 - .2 * b * b)) if b > 0 else Vector((0, 0, -9))
        cam.put(lerp((.35, -1.5, 1.35), (.05, -.9, 1.42), ease(t / T)), (0, 1.9, 1.28), None, .01, t)
    return f
def s_sign():
    """There it is."""
    cellar(); g = ledger(); g.location = (0, 1, 1); ik = mat('inkb', '#2a2440', .7); text('NAME', .07, (.30, .335, .070), ik, (0, 0, 0), g, .0006); text('President', .155, (.30, .10, .072), ik, (0, 0, .03), g, .0012); [text(s, .055, (-.30, .30 - i * .085, .070), ik, (0, 0, .0), g, .0004) for i, s in enumerate(('J. Jay', 'A. Burr', 'A. Hamilton', 'G. Clinton'))]; area((.9, .6, 2.2), (0, 1, 1), .6, 34, '#ffe2b0'); ring = tube([(.30 + .31 * math.cos(a), 1.10 - 1 + .12 * math.sin(a), .080) for a in (i * 2 * pi / 24 for i in range(25))], .007, mat('redt', '#e0322a', .6, emit=.4), g); cam = Cam(38)
    def f(t, T): ring.data.bevel_factor_end = ease((t - .25) / .4); cam.put(lerp((.22, .35, 2.15), (.31, .45, 2.02), ease(t / T)), lerp((.22, 1.08, 1), (.31, 1.12, 1), ease(t / T)), None, .005, t)
    return f
def s_shelf():
    """2010. A gap with a cobweb in it."""
    room(2, gap=True, win=False, y=2.0); q = librarian(2, 'wow'); w = mat('web', '#ffffff', .6, emit=.3); g = empty((.93, 1.80, 1.24)); [tube([(0, 0, 0), (.15 * math.cos(a), 0, .15 * math.sin(a))], .0016, w, g) for a in (i * pi / 4 for i in range(8))]; [tube([(r * math.cos(a), 0, r * math.sin(a)) for a in (i * pi / 4 for i in range(9))], .0014, w, g) for r in (.05, .09, .13)]; sp = ball((.018, .014, .016), (0, -.01, 0), mat('spd', '#2a2430', .6), g, seg=14); [ball(.005, (s * .007, -.024, .006), mat('eyew', '#ffffff', .2), g, seg=8) for s in (1, -1)]; tg = empty((.93, 1.755, 1.085)); box((.24, .006, .06), (0, 0, 0), mat('tagc', '#ffd23f', .7), parent=tg); text('DUE 1789', .038, (0, -.005, 0), mat('ink', '#2a1e16', .8), parent=tg, depth=.0006); cam = Cam(34)
    def f(t, T): stand(q); k = ease(t / .7); cam_face(q, lerp(-.5, .28, k), 1.25, 0, .0); q['root'].rotation_euler.z = pi + .9 - .3 * k; arm(q, 0, 1.35, .25, .25); arm(q, 1, .5, .1, 1.2); q['head'].rotation_euler = (.03, 0, .35 + .1 * math.sin(t * 3)); blink_p(q, t, (.5, 1.3, 1.5)); g.rotation_euler.y = .05 * math.sin(t * 4); cam.put(lerp((.35, -1.2, 1.45), (.62, -.25, 1.32), ease(t / T)), lerp((.35, 1.8, 1.35), (.66, 1.8, 1.24), ease(t / T)), None, .007, t)
    return f
def s_shock():
    """Two hundred and twenty one."""
    room(2); z = desk(2); q = librarian(2, 'wow'); c = computer((-.55, 1.25, z)); N = [text(str(n), .62, (0, .78, 1.0), mat('redt', '#e0322a', .5, emit=.6), depth=.03) for n in range(0, 222, 13)] + [text('221', .62, (0, .78, 1.0), mat('redt', '#e0322a', .5, emit=.6), depth=.03)]; cam = Cam(33)
    def f(t, T): n = min(len(N) - 1, int(ease(t / 1.15) * len(N))); [setattr(o, 'hide_render', i != n) for i, o in enumerate(N)]; u = 1 + .25 * math.exp(-max(0, t - 1.15) * 7) * (t > 1.1); N[n].scale = (u,) * 3; N[n].location = (0, .55, .62); stand(q); cam_face(q, 0, 1.85, .04 * abs(math.sin(t * 9)) * (t > 1.1)); [arm(q, i, 1.45, .12, 2.15) for i in (0, 1)]; q['head'].rotation_euler = (.02, .07 * math.sin(t * 11), 0); blink_p(q, t, (.5, 1.7)); cam.put(lerp((.3, -1.7, 1.45), (.05, -1.3, 1.4), ease(t / T)), (0, 1.6, 1.15), None, .012, t)
    return f
def s_copy():
    """The people who look after Mount Vernon settle the account."""
    room(2); z = desk(2); q = librarian(2, 'happy'); v = person(skin='#f0c6a4', hair='#c9c3b6', shirt='#3a4a7a', pants='#3a3f4a', shoes='#2a1e18', style='bun', face='happy'); lids(v); w = person(skin='#c98a62', hair='#1a1210', shirt='#7a9a5a', pants='#4a4038', shoes='#2a1e18', style='short', face='happy'); lids(w); b = book('#8a2f2a', 1.35); rb = mat('rbn', '#ffc83a', .5, sheen=.4); [box(s, c, rb, parent=b) for s, c in (((.20, .050, .03), (0, 0, .11)), ((.03, .051, .275), (0, 0, .135)))]; [ball((.035, .018, .02), (s * .032, -.03, .11), rb, b, (0, s * .5, 0), seg=14) for s in (1, -1)]; computer((.85, 1.35, z)); cam = Cam(31)
    def f(t, T):
        k = ease(t / 1.1); g = ease((t - 1.9) / .7); V = (-.95, -.30)
        for i, (p, x, y) in enumerate(((v, -.36, .42), (w, -.98, .50))): dz = walk(p, t, 1.7, .5 * (1 - ease((t - .8) / .4))); xx = lerp(x - 1.3, x, k); p['root'].location = (xx, y, dz); p['root'].rotation_euler.z = lerp(-pi / 2, -.75, ease((t - .9) / .5)); blink_p(p, t, (.9 + i * .6, 2.9 + i * .3)); p['head'].rotation_euler.z = -.25 - .45 * ease((t - 3.2) / .4)
        arm(v, 1, 1.15, .0, .75); arm(v, 0, lerp(.9, 1.45, g), .05, lerp(1.1, .25, g)); w and k > .95 and [arm(w, i, 1.1, -.05, 1.3) for i in (0, 1)]; stand(q); cam_face(q, .32, 1.85, 0, .35); r = ease((t - 2.3) / .5); h = ease((t - 3.0) / .4); [arm(q, i, lerp(.3, 1.35, r), .02, lerp(.4, .30, r) + 1.3 * h) for i in (0, 1)]; A = hnd(v, 0) + Vector((.02, .02, -.12)); B = (hnd(q, 0) + hnd(q, 1)) / 2 + Vector((0, -.07, -.15)); b.location = A.lerp(B, ease((t - 2.55) / .35)); b.rotation_euler.z = -.35; q['head'].rotation_euler = (-.06 - .1 * h, .05 * math.sin(t * 3), .2); blink_p(q, t, (1.2, 2.6, 3.9)); cam.put(lerp((.5, -2.9, 1.65), (.25, -1.9, 1.6), ease(t / T)), lerp((-.2, 1.5, 1.2), (-.02, 1.5, 1.22), ease(t / T)), None, .01, t)
    return f
def s_fine():
    """Forgiven."""
    room(2); z = desk(2); q = librarian(2, 'happy'); A, B = empty(), empty(); pa = mat('rcpt', '#fffdf6', .8, emit=.05); ink = mat('rink', '#3a3f4a', .8)
    for g, s in ((A, -1), (B, 1)): box((.26, .004, .60), (s * .13, 0, -.06), pa, parent=g); [box((.19, .002, .018), (s * .125, -.004,   .20 - i * .065), ink, parent=g) for i in range(7) if i != 3]
    text('$300', .105, (-.125, -.005, .05), mat('redt', '#d8322a', .6), parent=A, depth=.001); text(',000', .105, (.125, -.005, .05), mat('redt', '#d8322a', .6), parent=B, depth=.001); cf = [(box((.05, .003, .035), (0, 0, -9), mat('cf' + c, c, .6)), R.uniform(-1, 1), R.uniform(-.3, .3), R.uniform(1.5, 2.8)) for R in [RR(4)] for c in ('#e0322a', '#ffffff', '#3f6fd0', '#ffc83a') * 10]; cam = Cam(34)
    def f(t, T):
        k = ease((t - .75) / .25); stand(q); cam_face(q, 0, 1.85); [arm(q, i, 1.12, lerp(-.06, .42, k), .45) for i in (0, 1)]; h0, h1 = hnd(q, 0), hnd(q, 1); A.location = h0 + Vector((.10, -.06, -.16)); B.location = h1 + Vector((-.10, -.06, -.16)); A.rotation_euler = (0, -.35 * k, 0); B.rotation_euler = (0, .35 * k, 0); mid = (h0 + h1) / 2 + Vector((0, -.06, -.16)); k == 0 and (setattr(A, 'location', mid), setattr(B, 'location', mid)); q['head'].rotation_euler = (-.05, .10 * math.sin(t * 5), 0); blink_p(q, t, (.5, 1.5)); a = max(0, t - .85)
        for o, x, y, v in cf: o.location = (x * a * 1.1, 1.3 + y, 1.25 + v * a - 2.6 * a * a) if a else (0, 0, -9); o.rotation_euler = (a * 11 + x, a * 8, y * 9)
        cam.put(lerp((.25, -1.2, 1.5), (.05, -.85, 1.45), ease(t / T)), (0, 1.7, 1.28), None, .01, t)
    return f
def s_forgiven():
    """Phew."""
    room(2, win=False); g = portraitwall(); p = george('happy'); box((.62, .03, .20), (0, -.03, -.80), GOLD(), parent=g, bevel=.01); text('FORGIVEN', .085, (0, -.048, -.80), mat('ink', '#2a1e16', .8), parent=g, depth=.001); cam = Cam(36)
    def f(t, T): cam_face(p, 0, 3.0, 1.55 - 1.42 * 1.12 + .03); stand(p); k = ease((t - .2) / .35); arm(p, 1, lerp(.2, 2.25, k), .30, lerp(.3, 1.75, k)); wipe = math.sin(t * 5) * .1; p['head'].rotation_euler = (.05 + .05 * math.sin(t * 3), wipe, .1 * math.sin(t * 2)); blink_p(p, t, (.6, .8, 1.6)); cam.put(lerp((-.15, .1, 1.5), (-.02, .35, 1.47), ease(t / T)), (0, 2.6, 1.42), None, .005, t)
    return f
def s_return():
    """Clunk."""
    room(2); g = empty((0, 1.4, 0)); bx = mat('drop', '#2f6fd0', .35, coat=.5); box((1.0, .7, 1.25), (0, 0, .625), bx, parent=g, bevel=.04); box((.66, .03, .17), (0, -.352, 1.02), mat('slot', '#0a0c10', .6), parent=g); text('RETURNS', .17, (0, -.365, .68), mat('wht', '#ffffff', .6, emit=.3), parent=g, depth=.003); b = book('#8a2f2a', 1.5); cam = Cam(34)
    def f(t, T): k = ease((t - .15) / .6); b.location = lerp((.16, .2, 1.30), (0, 1.30, .98), k); b.rotation_euler = (-pi / 2 + .25 * (1 - k), 0, pi / 2 * 0); g.scale = (1 + .03 * math.exp(-max(0, t - .5) * 9) * (t > .68),) * 3; cam.put(lerp((.35, -1.0, 1.45), (.12, -.8, 1.35), ease(t / T)), (0, 1.2, .98), None, .008, t)
    return f
def s_cta():
    """Two centuries of staff, and one relieved President."""
    room(2); z = desk(2); p = george('happy'); tricorn(p['head'], '#1d2226', '#f0d070', .95); a, c = librarian(1, 'happy'), librarian(2, 'happy'); b = book('#8a2f2a', 1.3); sg = empty((0, .74, .55)); box((1.35, .03, .30), (0, 0, 0), mat('sgc', '#ffd23f', .7), parent=sg, bevel=.01); text('NO LATE FEES', .155, (0, -.018, 0), mat('ink', '#2a1e16', .8), parent=sg, depth=.002); cam = Cam(32)
    def f(t, T):
        for q, x, y, yw in ((a, -.72, 1.95, .18), (c, .72, 1.95, -.18)): stand(q); cam_face(q, x, y, .03 * abs(math.sin(t * 5 + x)), yw); q['head'].rotation_euler = (.03, .06 * math.sin(t * 2.4 + x * 3), 0)
        arm(a, 1, 2.7, -.25 - .22 * math.sin(t * 9), .25); arm(c, 0, 2.7, -.25 - .22 * math.sin(t * 9 + 1), .25); blink_p(a, t, (1.0, 2.9)); blink_p(c, t, (1.5, 3.3)); stand(p); cam_face(p, 0, 2.1, .0); k = ease((t - .5) / .4); arm(p, 0, lerp(.9, 1.55, k), -.02, lerp(1.0, .75, k)); arm(p, 1, .9, -.05, 1.0); b.location = hnd(p, 0) + Vector((-.03, -.07, -.10)); b.rotation_euler = (0, .08 * math.sin(t * 4), 0); p['head'].rotation_euler = (.04, .05 * math.sin(t * 2), 0); blink_p(p, t, (.8, 2.2, 3.7)); u = ease((t - 1.45) / .25); sg.scale = (max(.001, u * (1 + .2 * math.sin(pi * u))),) * 3; cam.put(lerp((.35, -2.3, 1.55), (.05, -1.75, 1.5), ease(t / T)), (0, 1.8, 1.22), None, .01, t)
    return f
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, dict.fromkeys(SHOTS, 4))
