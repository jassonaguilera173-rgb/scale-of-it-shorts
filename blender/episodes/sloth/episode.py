"""The Slowest Bank Robbery in History. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hook', 2.35), ('face', 1.85), ('days', 2.95), ('door', 1.75), ('meet', 1.25), ('plan', 1.8), ('radar', 2.55), ('chairs', 3.3), ('smart', 1.9), ('green', 4.55), ('climb', 2.8), ('gone', 1.0), ('search', 1.85), ('peek', 1.1), ('river', 1.65), ('swim', 3.45), ('breath', 2.8), ('divers', 2.05), ('free', 1.4), ('bag', 1.25), ('leaves', .95), ('salad', 1.8), ('cta', 3.9)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.05, T['meet'] + .05, T['radar'] + .05, T['smart'] + .05, T['search'] + .05, T['river'] + .05, T['divers'] + .05, T['free'] + .05, T['leaves'] + .05, T['cta'] + .15]
BPM = 104
CHORDS = [(50, 57, 62, 65), (46, 53, 58, 62), (48, 55, 60, 64), (45, 52, 57, 61)]
QUIET = [(T['gone'] + .5, T['gone'] + 1.0, .2), (T['bag'] + .5, T['leaves'] + .1, .25)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [*[(.1 + i * .28, 'ding', 880 if i % 2 else 660) for i in range(8)], (.05, 'boom'), H('face', .55, 'pop', 240), H('face', 1.2, 'pop', 300), *[H('days', a, 'click') for a in (1.55, 1.85, 2.15)], H('days', .1, 'whoosh', 1.4), H('days', 2.2, 'ding', 1046), H('door', .2, 'rattle', .5), H('door', 1.2, 'pop', 260),
        H('meet', .05, 'pop', 420), H('meet', .5, 'ding', 1046), H('plan', -.1, 'rewind', .4), H('plan', .35, 'whoosh', .3), H('plan', .7, 'ding', 784), *[H('radar', .1 + i * .16, 'click') for i in range(7)], H('radar', 1.25, 'ding', 1318), H('chairs', .5, 'clang', .5), H('chairs', .65, 'clang', .5), H('chairs', 1.75, 'rattle', .4), H('chairs', 2.2, 'knock', .8), H('chairs', 2.35, 'knock', .8),
        H('smart', .75, 'ding', 1568), H('smart', 1.2, 'pop', 520), *[H('green', .7 + i * .17, 'pop', 380 + 50 * (i % 6)) for i in range(11)], H('green', .4, 'whoosh', 1.4), H('green', 3.5, 'whoosh', .3), H('climb', .2, 'rattle', .5), H('climb', 1.1, 'rattle', .5), H('climb', 2.2, 'knock', .5), H('gone', .12, 'whoosh', .3), H('gone', .4, 'pop', 620),
        *[H('search', .1 + i * .3, 'knock', .35) for i in range(6)], H('search', .5, 'splash'), H('peek', .05, 'rattle', .25), H('peek', .58, 'pop', 340), H('river', 0, 'waves', 1.6), H('river', .4, 'whoosh', .4), H('river', .84, 'splash'), H('river', .86, 'boom'), H('swim', 0, 'waves', 3.4), H('swim', .1, 'whoosh', 1.2), *[H('swim', .4 + i * .8, 'splash') for i in range(4)], H('swim', 2.2, 'pop', 720), H('swim', 2.35, 'pop', 620),
        H('breath', 0, 'hum', 2.8, 62), *[H('breath', .15 + i * .2, 'pop', 480 + 90 * (i % 4)) for i in range(13)], H('divers', 0, 'waves', 2.0), H('divers', .2, 'splash'), H('divers', 1.45, 'boom'), H('free', .1, 'whoosh', .8), H('free', .8, 'ding', 1318), H('bag', .15, 'rattle', .4), H('bag', .6, 'ding', 1046), H('bag', .7, 'ding', 1318),
        H('leaves', .02, 'whoosh', .4), *[H('leaves', .1 + i * .12, 'pop', 300 + 60 * (i % 3)) for i in range(6)], H('salad', .05, 'boom'), H('salad', .8, 'click'), H('salad', 1.2, 'pop', 220), H('cta', 0, 'wind', 2.0), H('cta', .15, 'ding', 784), H('cta', 2.0, 'whoosh', .6)]
def counter(t):
    L = 'DISTANCE ESCAPED'; n = lambda a, b, k, d: '%.1f FT' % (a + (b - a) * ease((t - T[k]) / d))
    if t < T['face']: return (L, n(11.2, 11.4, 'hook', 2.3), 'THE GETAWAY')
    if t < T['days']: return None
    if t < T['door']: return None
    if t < T['meet']: return (L, '11.9 FT', None)
    if t < T['radar']: return None
    if t < T['chairs']: return None
    if t < T['smart']: return (L, n(14.0, 14.6, 'chairs', 3.2), None)
    if t < T['climb']: return None
    if t < T['search']: return (L, n(19.0, 20.0, 'climb', 3.5), None)
    if t < T['river']: return None
    if t < T['swim']: return (L, n(310, 312, 'river', 1.6), None)
    if t < T['breath']: return ('SPEED IN WATER', '3X FASTER', None)
    if t < T['divers']: return ('HOLDING HIS BREATH', '%d MIN' % round(20 + 9 * ease((t - T['breath']) / 2.6)), None)
    if t < T['free']: return ('HOLDING HIS BREATH', '30 MIN', None)
    if t < T['bag']: return (L, '5,280 FT', 'ONE WHOLE MILE')
    return None
