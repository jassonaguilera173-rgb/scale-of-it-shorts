"""Grown-up story characters for Blender: Eli, the night repairman, plus the floating numbers he sees.
Eli is about 1.75 units (metres) tall, stands on z = 0 and faces -Y."""
from kit import *

def eli(jacket='#e09a22', beanie='#2458b4', skin='#c98d68'):
    root = empty(name='eli'); sk = mat('eskin', skin, .5, sss=.2); J = mat('jacket', jacket, .85, sheen=.5, bump=.3, bump_scale=70); T = mat('trouser', '#38455e', .9, bump=.35, bump_scale=60)
    B = mat('boot', '#6b3f22', .55, bump=.25, bump_scale=20); L = mat('beltl', '#7a4a26', .5); M = mat('steel', '#c9ced3', .25, 1); W = mat('sew', '#f2e6c8', .8); legs, arms, elbows = [], [], []
    for s in (1, -1):
        g = empty((s * .10, 0, .74), root, 'leg'); legs.append(g)
        tube([(0, 0, 0), (s * .008, -.005, -.33), (s * .01, 0, -.62)], .095, T, g, [1.08, .95, .92])
        b = blob([((s * .012, -.02, -.65), (.085, .10, .085)), ((s * .014, -.09, -.685), (.082, .125, .055))], .012, 6, 'boot'); b.data.materials.append(B); b.parent = g
        box((.17, .29, .03), (s * .014, -.055, -.725), mat('sole', '#2a211c', .8), parent=g, bevel=.012)
    body = lathe([(0, .64), (.205, .64), (.222, .68), (.215, .86), (.222, 1.03), (.205, 1.13), (.14, 1.21), (.075, 1.25), (0, 1.25)], J, parent=root)
    for v in body.data.vertices: v.co.y *= .74
    c = lathe([(.085, 1.20), (.125, 1.215), (.12, 1.29), (.10, 1.30), (.085, 1.27)], J, parent=root)
    for v in c.data.vertices: v.co.y *= .9
    be = lathe([(.222, .70), (.236, .70), (.236, .76), (.222, .76)], L, parent=root)
    for v in be.data.vertices: v.co.y *= .76
    box((.07, .02, .06), (0, -.182, .73), M, parent=root, bevel=.008); tube([(0, -.168, .78), (0, -.168, .95), (0, -.160, 1.10), (0, -.118, 1.21)], .007, M, root)
    box((.11, .02, .11), (-.10, -.158, .98), J, (0, 0, -.12), root, .01); box((.085, .016, .035), (.095, -.160, 1.04), W, (0, 0, .12), root, .006)      # pocket and name patch
    box((.12, .07, .15), (.205, -.05, .66), L, (0, 0, .4), root, .015); cyl(.013, .2, (.215, -.06, .78), M, parent=root); cyl(.018, .12, (.18, -.09, .78), mat('grip', '#d8362f', .4), parent=root)
    for s in (1, -1):
        a = empty((s * .205, 0, 1.13), root, 'arm'); arms.append(a); ball((.082, .08, .085), (0, 0, -.005), J, a)
        tube([(0, 0, 0), (s * .035, 0, -.13), (s * .045, 0, -.26)], .066, J, a, [1.12, 1, .92]); e = empty((s * .045, 0, -.26), a, 'elbow'); elbows.append(e); ball(.062, (0, 0, 0), J, e)
        tube([(0, 0, 0), (0, 0, -.11), (0, 0, -.21)], .060, J, e, [1, .95, .92]); cyl(.062, .035, (0, 0, -.205), W, parent=e)
        h = blob([((0, 0, -.265), (.042, .052, .052))] + [((0, -.036 + i * .034, -.325 - (.008 if i == 1 else 0)), (.0165, .0165, .042)) for i in range(3)] + [((-s * .012, -.056, -.275), (.016, .018, .038), (-.5, 0, 0))], .006, 5, 'hand'); h.data.materials.append(sk); h.parent = e
    hd = empty((0, 0, 1.27), root, 'head'); cyl(.066, .12, (0, 0, .01), sk, parent=hd)
    f = blob([((0, .005, .24), (.185, .185, .195)), ((0, -.02, .13), (.150, .150, .125)), ((0, -.05, .075), (.095, .095, .07)), ((.095, -.085, .135), (.065, .06, .06)), ((-.095, -.085, .135), (.065, .06, .06)),
              ((.188, .01, .185), (.026, .04, .052)), ((-.188, .01, .185), (.026, .04, .052))], .01, 24, 'face'); f.data.materials.append(sk); f.parent = hd
    ball((.036, .042, .034), (0, -.196, .165), sk, hd); hair = mat('ehair', '#33201a', .6, bump=.6, bump_scale=60)
    K = mat('knit', beanie, .95, sheen=.8, bump=.5, bump_scale=55)
    cap = lathe([(.202, .265), (.206, .31), (.196, .38), (.158, .445), (.09, .485), (0, .497)], K, parent=hd, seg=272); br = lathe([(.196, .245), (.214, .245), (.219, .275), (.214, .31), (.198, .31)], K, parent=hd, seg=272)
    for o, k in ((cap, 1), (br, 1)):
        o.rotation_euler.x = -.07; o.location = (0, .018, .034); o.scale = (1.045, 1.05, 1.02)
        for v in o.data.vertices: r = 1 + .010 * math.sin(math.atan2(v.co.y, v.co.x) * 34); v.co.x *= r; v.co.y *= r
    ball((.196, .190, .05), (0, .018, .285), hair, hd)
    for i in range(9):                                                      # hair showing under the hat, round the back and sides
        a = math.radians(20 + i * 17.5); ball((.045, .04, .05), (.168 * math.cos(a), .03 + .16 * math.sin(a), .205), hair, hd, seg=16)
    eyes, lids, brows = [], [], []; wh = mat('ewhite', '#ffffff', .12, coat=1); ir = mat('eiris', '#5a3216', .15, coat=1); pu = mat('epupil', '#080504', .05, coat=1); hl = mat('espark', '#ffffff', .2, emit=2.5)
    import bmesh
    for s in (1, -1):
        rig = empty((s * .073, -.142, .218), hd, 'eye'); r = .056; ball(r, (0, 0, 0), wh, rig, seg=40); g = empty((0, 0, 0), rig, 'gaze'); eyes.append(g)
        ball((.030, .012, .030), (0, -r + .006, 0), ir, g, seg=32); ball((.018, .008, .018), (0, -r - .003, 0), pu, g, seg=32); ball(.0065, (.010, -r - .008, .012), hl, g, seg=12)
        l = ball(r * 1.09, (0, 0, 0), sk, rig, seg=40); bm = bmesh.new(); bm.from_mesh(l.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.y < -1e-4], context='VERTS'); bm.to_mesh(l.data); bm.free(); l.modifiers.new('s', 'SOLIDIFY').thickness = .004; l.rotation_euler.x = .55; lids.append(l)
        b = empty((s * .073, -.196, .292), hd, 'brow'); brows.append(b); tube([(-.042, .004, -.004), (0, -.006, .006), (.042, .012 if s > 0 else .004, -.004)] if s > 0 else [(-.042, .012, -.004), (0, -.006, .006), (.042, .004, -.004)], .0105, hair, b, [.75, 1.1, .75])
    lip = mat('elip', '#7c3a30', .5); mo = empty((0, -.158, .075), hd, 'mouth'); line = tube([(-.042, .010, -.004), (-.015, -.004, .003), (.015, -.004, .002), (.042, .010, -.006)], .0062, lip, mo, [.6, 1, 1, .6]); op = ball((.026, .012, .022), (0, -.002, 0), mat('gape', '#3a1210', .6), mo)
    op.scale = (.001,) * 3
    return dict(root=root, head=hd, arms=arms, elbows=elbows, legs=legs, eyes=eyes, lids=lids, brows=brows, line=line, gape=op)

def face(e, t, look=(0, 0), worry=0, gape=0, wide=0, blinks=()):
    """look = (right, up) in radians; worry lifts the inner brows; wide opens the lids; gape opens the mouth."""
    k = max([max(0, 1 - abs(t - b) / .10) for b in blinks] + [0])
    for g in e['eyes']: g.rotation_euler = (-look[1], 0, look[0])
    for l in e['lids']: l.rotation_euler.x = (.55 - .35 * wide) * (1 - k) + 1.62 * k
    for b, s in zip(e['brows'], (1, -1)): b.rotation_euler.y = s * .38 * worry; b.location.z = .292 + .020 * wide
    e['gape'].scale = (max(.001, .75 + .25 * gape),) * 2 + (max(.001, gape),) if gape > .03 else (.001,) * 3; e['line'].scale = (1, 1, 1) if gape <= .03 else (.001,) * 3

def reach(e, side, target, out=.35):
    """Bend one arm (side 1 = Eli's left, -1 = his right) so the palm lands on a world point, as far as it can stretch."""
    bpy.context.view_layer.update(); i = 0 if side == 1 else 1; a, b = e['arms'][i], e['elbows'][i]; p = e['root'].matrix_world.inverted() @ Vector(target) - a.location
    u0, f0 = Vector((side * .045, 0, -.26)), Vector((0, -.01, -.285)); A, B = u0.length, f0.length; d = max(.12, min(A + B - .004, p.length)); n = p.normalized()
    c = (A * A + d * d - B * B) / (2 * A * d); pole = Vector((side * out, .25, -1)); pole = (pole - n * pole.dot(n)).normalized(); el = n * A * c + pole * A * math.sqrt(max(0, 1 - c * c))
    q = u0.rotation_difference(el); a.rotation_euler = q.to_euler(); b.rotation_euler = (f0.rotation_difference(q.inverted() @ (n * d - el))).to_euler()
    bpy.context.view_layer.update(); return b.matrix_world @ Vector((0, -.02, -.30))

def sit(e, loc, yaw):
    """Sit on the floor with the legs straight out."""
    e['root'].location = (loc[0], loc[1], loc[2] - .62); e['root'].rotation_euler = (0, 0, yaw)
    for l, s in zip(e['legs'], (1, -1)): l.rotation_euler = (-1.52, 0, s * .16)

_num = {}
def number(txt, loc, size=.2, color='#ffb000', power=2.4, yaw=0, light=0, parent=None):
    """A glowing number that hangs in the air and faces -Y."""
    if 'font' not in _num or _num['font'].name not in bpy.data.fonts: _num['font'] = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Montserrat-Bold.ttf'))
    cu = bpy.data.curves.new('num', 'FONT'); cu.body = txt; cu.font = _num['font']; cu.size = size; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = size * .03; cu.bevel_depth = 0
    m = mat('num' + color, color, .4, emit=power); m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0, 0, 0, 1); cu.materials.append(m); o = bpy.data.objects.new('num', cu); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = (math.pi / 2, 0, yaw); o.parent = parent
    if light:
        l = bpy.data.lights.new('numl', 'POINT'); l.energy = light; l.color = rgb(color)[:3]; l.shadow_soft_size = .12; q = bpy.data.objects.new('numl', l); bpy.context.collection.objects.link(q); q.location = (loc[0], loc[1] - .12, loc[2]); q.parent = parent
    return o
import os
