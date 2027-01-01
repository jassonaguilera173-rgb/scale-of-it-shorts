"""Story: Uses Left. Usage: python usesleft.py SHOT OUT_DIR [first] [last] [step] [--draft]
Metres. Eli's hallway runs along Y; the front door is in the wall at y = 0 and the hall extends towards -y."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
from people import *
FPS = 24; pi = math.pi
SHOTS = {'door': 4.4, 'face': 2.5, 'one': 2.1, 'gap': 2.6, 'handle': 3.4}
FAST = {'one'}
KNOCKS = (.35, .62, .89)                      # seconds inside 'one'

def hall(outside=False):
    P = mat('paper', '#3f7d86', .9, bump=.12, bump_scale=40); P2 = mat('paper2', '#4b8d95', .9); T = mat('trimw', '#f3ead8', .4); F = mat('floorw', '#a5673a', .32, bump=.12, bump_scale=5, vary=.3); D = mat('doorr', '#c8372d', .38, coat=.4, bump=.05, bump_scale=9); DI = mat('doorr2', '#a92b24', .4, coat=.3); G = mat('brass', '#e0a63a', .2, 1)
    W, H = 1.05, 2.75
    for s in (1, -1):
        box((.12, 7, H), (s * (W + .06), -3.5, H / 2), P, parent=None); boxes([((.006, .05, H - .95), (s * (W - .002), -.12 - i * .24, .95 + (H - .95) / 2)) for i in range(28)], P2)
        box((.03, 7, .90), (s * (W - .012), -3.5, .45), T); box((.06, 7, .05), (s * (W - .03), -3.5, .92), T, bevel=.01); box((.045, 7, .13), (s * (W - .03), -3.5, .065), T, bevel=.01)
        boxes([((.02, .5, .52), (s * (W - .03), -.45 - i * .68, .5)) for i in range(9)], mat('panel', '#e6dcc6', .45))
    box((.70, .14, H), (.86, .07, H / 2), P); box((.70, .14, H), (-.86, .07, H / 2), P); box((1.02, .14, H - 2.12), (0, .07, 2.12 + (H - 2.12) / 2), P)
    box((2.3, 7, .1), (0, -3.5, H + .05), mat('ceil', '#d8d2c4', .9))
    for i in range(12): box((.176, 7, .04), (-.97 + i * .178, -3.5, -.02), F, bevel=.004)
    for s in (1, -1): box((.13, .1, 2.2), (s * .58, -.02, 1.10), T, bevel=.012)
    box((1.36, .11, .15), (0, -.02, 2.18), T, bevel=.014)
    dr = empty((-.49, .05, 0), None, 'door'); box((.98, .055, 2.06), (.49, 0, 1.055), D, parent=dr, bevel=.008)
    for x, z, w, h in ((.27, 1.60, .30, .66), (.71, 1.60, .30, .66), (.27, .68, .30, .82), (.71, .68, .30, .82)): box((w + .06, .02, h + .06), (x, -.030, z), DI, parent=dr, bevel=.008); box((w - .04, .03, h - .04), (x, -.036, z), D, parent=dr, bevel=.012)
    cyl(.018, .03, (.49, -.04, 1.55), G, parent=dr, rot=(pi / 2, 0, 0)); box((.055, .02, .24), (.90, -.034, 1.02), G, parent=dr, bevel=.01); kn = empty((.90, -.05, 1.05), dr, 'knob'); cyl(.012, .06, (0, -.03, 0), G, parent=kn, rot=(pi / 2, 0, 0)); tube([(0, -.06, 0), (-.05, -.066, 0), (-.125, -.062, -.004)], .013, G, kn)
    cyl(.012, .006, (.90, -.046, .955), mat('hole', '#1a1208', .6), parent=dr, rot=(pi / 2, 0, 0))
    box((.86, .5, .025), (0, -.42, .012), mat('mat', '#8a6a3c', .98, bump=1, bump_scale=70), bevel=.008)
    if not outside: box((1.6, .04, 2.6), (0, .20, 1.3), mat('out', '#0a0f1c', .9))
    box((3, 3, .04), (0, 1.52, -.02), mat('porch0', '#0a0f1c', .9)) if not outside else None
    box((2.3, .1, H), (0, -5.2, H / 2), P); box((.95, .05, 2.05), (.25, -5.13, 1.02), T, bevel=.01); box((.80, .06, 1.95), (.25, -5.12, .98), mat('backd', '#ffce85', .8, emit=.9))
    return dr, kn

def dress():
    """Coat, umbrella, shelf with keys and lamp: the things that carry the small numbers."""
    G = mat('brass2', '#e0a63a', .25, 1); w = mat('shelf', '#7b4a28', .4, vary=.2)
    box((.26, .62, .04), (.90, -.95, .98), w, bevel=.01); [box((.22, .03, .16), (.90, -.95 + y, .88), w, bevel=.006) for y in (-.22, .22)]
    cyl(.07, .02, (.90, -1.06, 1.01), G); cyl(.012, .22, (.90, -1.06, 1.12), G); cyl(.12, .16, (.90, -1.06, 1.29), mat('shade2', '#ffdc9a', .8, emit=2.6), .075)
    lathe([(0, 0), (.05, 0), (.075, .03), (.07, .032), (.045, .01), (0, .01)], mat('dish', '#f4f0e6', .2, coat=1), (.90, -.78, 1.0)); tube([(.88, -.78, 1.02), (.90, -.75, 1.035), (.93, -.78, 1.03), (.90, -.81, 1.03), (.88, -.78, 1.02)], .004, mat('keym', '#d5d9dd', .2, 1))
    box((.04, .8, .09), (-1.02, -.95, 1.72), w, bevel=.01); [cyl(.012, .08, (-.97, -.95 + y, 1.70), G, rot=(0, pi / 2, 0)) for y in (-.25, .05, .3)]
    c = blob([((-.93, -.98, 1.42), (.075, .15, .30)), ((-.93, -.98, 1.14), (.085, .18, .26)), ((-.92, -1.16, 1.30), (.055, .06, .26)), ((-.92, -.80, 1.30), (.055, .06, .26))], .014, 8, 'coat'); c.data.materials.append(mat('coatm', '#3f8f5a', .9, sheen=.6, bump=.4, bump_scale=40))
    tube([(-.95, -.55, .03), (-.97, -.50, .82), (-.97, -.50, .90), (-.95, -.56, .93), (-.94, -.60, .88)], .011, w); cyl(.018, .62, (-.96, -.525, .42), mat('umb', '#5b3fa0', .7, sheen=.4), .05, rot=(.06, .02, 0))
    box((.03, .42, .54), (-1.03, -2.2, 1.65), G, bevel=.008); box((.034, .36, .48), (-1.025, -2.2, 1.65), mat('pic', '#9cc6cf', .5))

def lights(k=1.0):
    wd = bpy.data.worlds.new('w'); bpy.context.scene.world = wd; wd.use_nodes = True; bg = wd.node_tree.nodes.get('Background') or wd.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value = rgb('#5f86c9'); bg.inputs[1].default_value = .4
    area((0, -2.6, 2.6), (0, -1.0, 0), 1.3, 60 * k, '#c4d4ff'); l = bpy.data.lights.new('lampl', 'POINT'); l.energy = 16 * k; l.color = rgb('#ffb765')[:3]; l.shadow_soft_size = .1; o = bpy.data.objects.new('lampl', l); bpy.context.collection.objects.link(o); o.location = (.78, -1.06, 1.35)

def stand(e, loc, yaw, t, lean=0):
    e['root'].location = loc; e['root'].rotation_euler = (lean, 0, yaw); b = math.sin(t * 2.4)
    for a, q, s in zip(e['arms'], e['elbows'], (1, -1)): a.rotation_euler = (-.10 + .012 * b, -s * .10, 0); q.rotation_euler = (-.35, 0, 0)
    e['head'].rotation_euler = (.01 * b, 0, .01 * math.sin(t * 1.3))

BIG = (0, -.34, 1.66)
def big(t, o, base=1.0): o.location.z = BIG[2] + .012 * math.sin(t * 2.2); o.rotation_euler.z = .05 * math.sin(t * 1.4)

def s_door():
    hall(); dress(); lights(); e = eli(); n = number('1', BIG, .74, light=9); W = '#9fdcff'
    small = [number('6,214', (.74, -.78, 1.16), .115, W, 1.6, -.35), number('903', (.74, -1.06, 1.52), .13, W, 1.6, -.35), number('58', (-.70, -.93, 1.98), .14, W, 1.6, .35), number('37', (-.74, -.40, 1.08), .12, W, 1.6, .35)]; z0 = [o.location.z for o in small]; cam = Cam(27, 5)
    def f(t, D):
        stand(e, (-.27, -1.78 + .10 * ease((t - .6) / 1.4), 0), pi - .10, t); big(t, n); e['head'].rotation_euler = (-.10 * ease(t / .8), 0, -.55 * (1 - ease((t - .5) / .9)) + .05 * math.sin(t))
        for i, o in enumerate(small): o.location.z = z0[i] + .008 * math.sin(t * 2 + i)
        k = ease(t / D); cam.put(lerp((.16, -4.25, 1.60), (.26, -3.45, 1.60), k), lerp((0, 0, 1.36), (0, 0, 1.42), k), (0, -.5, 1.6), .012, t)
    return f

def s_face():
    hall(); dress(); lights(.8); e = eli(); g = number('1', (0, -.34, 1.86), .5, light=0); g.hide_render = True; area((.05, -.55, 1.95), (0, -1.3, 1.5), .4, 7, '#ffcf80'); area((.9, -.5, 1.7), (0, -1.35, 1.4), .6, 7, '#fff1e0'); area((-.8, -2.6, 1.9), (0, -1.4, 1.5), .5, 14, '#6fa0ff'); cam = Cam(46, 2.8)
    def f(t, D):
        stand(e, (0, -1.35, 0), pi, t, .02); s = ease((t - 1.75) / .12); e['head'].rotation_euler = (-.05 + .10 * s, .03 * math.sin(t), .04 * math.sin(t * 1.2)); face(e, t, (.04 * math.sin(t * 5) * (t > .9), .30 * (1 - s) - .05 * s), .55 + .45 * s, .55 * s, .45 + .55 * s, (.75,))
        e['root'].location.y -= .05 * s; k = ease(t / D); cam.put(lerp((.16, -.10, 1.50), (.10, -.32, 1.52), k), lerp((0, -1.35, 1.44), (0, -1.35, 1.46), k), (0, -1.50, 1.50), .006, t)
    return f

def s_one():
    dr, kn = hall(); dress(); lights(.9); n = number('1', BIG, .74, light=9); cam = Cam(38, 4)
    def f(t, D):
        big(t, n); q = sum(math.exp(-(t - k) * 16) * math.cos((t - k) * 70) for k in KNOCKS if t >= k); dr.location.y = .05 - .012 * q; dr.rotation_euler.z = -.006 * q; n.scale = (1 + .10 * abs(q),) * 3; n.location.x = .010 * q
        k = ease(t / D); cam.put(lerp((.10, -2.35, 1.42), (.04, -1.75, 1.55), k), (.0, 0, lerp(1.40, 1.58, k)), (0, -.34, 1.8), .008 + .03 * abs(q), t * 3)
    return f

def s_gap():
    """Floor level: light under the door, two shadows of feet, and Eli's boots taking a step back."""
    dr, kn = hall(True); lights(.9); e = eli(); area((-.7, -1.6, .7), (0, -.6, .1), .5, 9, '#c4d4ff'); area((0, 1.3, .7), (0, 0, .0), .4, 260, '#ffe2b0'); box((1.6, .04, 2.6), (0, .20, 1.46), mat('out', '#0a0f1c', .9)); box((3, 3, .04), (0, 1.6, -.02), mat('porch', '#b9b0a0', .8)); dr.location.z = .045; feet = [box((.12, .28, .16), (x, .34, .08), mat('shoe', '#0c0c10', .5), bevel=.03) for x in (-.16, .14)]; cam = Cam(30, 3.2)
    def f(t, D):
        stand(e, (.24, -.80, 0), pi, t); s1 = ease((t - 1.45) / .4); s2 = ease((t - 1.85) / .4); a, b = e['legs']
        e['root'].location.y -= .15 * (s1 + s2)
        for l, s in ((a, s1), (b, s2)): l.rotation_euler.x = math.asin((.30 * s - .15 * (s1 + s2)) / .74); l.location.z = .74 + .05 * math.sin(pi * s)
        feet[0].location.x = -.16 + .05 * ease((t - .5) / .3); feet[1].location.x = .14 + .05 * ease((t - .75) / .3)
        k = ease(t / D); cam.put(lerp((-.40, -2.35, .20), (-.32, -2.15, .18), k), (.03, 0, .22), (0, -.2, .05), .004, t)
    return f

def s_handle():
    """The handle starts to turn on its own, stops, and Eli's hand comes in to hold it."""
    dr, kn = hall(); lights(1); e = eli(); area((-.3, -.7, 1.9), (.3, -.1, 1.0), .4, 7, '#ffcf80'); cam = Cam(44, 2.8)
    def f(t, D):
        turn = .62 * ease((t - .5) / .9) + .02 * math.sin(t * 40) * (.5 < t < 1.4); hold = ease((t - 1.95) / .40); kn.rotation_euler.y = -turn * (1 - .55 * ease((t - 2.4) / .25))
        stand(e, (.075, -.64, 0), pi, t); r = e['arms'][1]; r.rotation_euler = (-lerp(.25, 1.22, hold), .05, -.02); e['elbows'][1].rotation_euler = (-lerp(1.0, .38, hold), 0, 0)
        k = ease(t / D); cam.put(lerp((-.46, -.52, 1.26), (-.36, -.48, 1.22), k), (.33, -.09, 1.05), (.33, -.1, 1.05), .004, t)
    return f

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; render_cli(a, SHOTS, lambda s: globals()['s_' + s](), FPS, FAST, {}, {s: int(os.environ.get('SPP', 8)) for s in SHOTS})
