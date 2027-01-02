"""A Penguin and a Polar Bear Finally Met. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('beach', 2.7), ('line', 1.35), ('melt', 2.95), ('write', 2.6), ('letter', 3.1), ('fair', 2.75), ('north', 1.0), ('south', 2.0), ('globe', 4.5), ('agree', 2.25), ('walk', 1.85), ('swim', 1.95), ('hot', 1.25), ('ridic', 1.4), ('there', 1.35), ('hug', 1.3), ('cone', 1.9), ('nine', 2.0), ('eat', 2.2), ('seals', 1.35), ('mostly', 1.0), ('chair', 1.9), ('next', 1.6), ('cta', 3.5)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.03, T['write'] + .05, T['letter'] + .05, T['fair'] + .03, T['agree'] + .05, T['walk'] + .05, T['there'] + .15, T['cone'] + .10, T['eat'] + .05, T['chair'] + .15, T['next'] + .15, T['cta'] + .20]
BPM = 104
CHORDS = [(53, 57, 60, 64), (50, 53, 57, 60), (46, 50, 53, 58), (48, 52, 55, 58)]
QUIET = [(T['letter'], T['letter'] + 2.6, .5), (T['nine'] + .9, T['eat'], .35), (T['mostly'], T['chair'] + .1, .2)]
TAG = (T['cta'] + .15, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [(0, 'splash', .8), (.15, 'ding', 784), (.35, 'ding', 1046), H('beach', 1.0, 'pop', 420), H('line', .0, 'whoosh', .5), *[H('line', .2 + i * .09, 'knock', .5) for i in range(7)], *[H('melt', .1 + i * .28, 'whoosh', .14) for i in range(9)], *[H('melt', .2 + i * .37, 'pop', 900 - 60 * (i % 3)) for i in range(7)],
        H('write', -.08, 'rewind', .5), H('write', .3, 'wind', 2.2), *[H('write', .45 + i * .22, 'rattle', .10) for i in range(8)], H('write', 2.0, 'ding', 1046), H('letter', .0, 'whoosh', .3), H('letter', 2.0, 'pop', 620), H('letter', 2.05, 'ding', 1318), H('fair', .95, 'pop', 300), H('fair', 1.35, 'pop', 340), H('fair', 1.95, 'ding', 784), H('fair', 2.1, 'ding', 1046), H('north', .0, 'wind', 1.0), H('north', .1, 'boom'), H('south', .0, 'whoosh', .4), *[H('south', .05 + i * .262, 'pop', 420 + 60 * (i % 3)) for i in range(7)], H('south', .65, 'ding', 988),
        H('globe', .0, 'whoosh', .7), H('globe', .3, 'ding', 659), *[H('globe', 1.25 + i * .15, 'click') for i in range(15)], H('globe', 3.45, 'boom'), H('globe', 3.5, 'ding', 1174), H('agree', .0, 'whoosh', .42), H('agree', .44, 'knock', 1.4), H('agree', .46, 'boom'), H('agree', .8, 'pop', 520), H('agree', .9, 'ding', 1046), H('agree', 1.05, 'ding', 1318), *[H('walk', .1 + i * .45, 'knock', .45) for i in range(4)], H('walk', 0, 'wind', 1.8), H('swim', .0, 'splash', .9), *[H('swim', .2 + i * .22, 'pop', 500 + 90 * (i % 4)) for i in range(8)], H('hot', .0, 'rattle', .8), *[H('hot', .1 + i * .3, 'pop', 950) for i in range(4)], H('ridic', .0, 'hum', 1.4, 180), H('ridic', .05, 'boom'), H('ridic', .5, 'rattle', .3),
        H('there', .0, 'splash', 1.2), H('there', .45, 'ding', 784), H('there', .6, 'ding', 1046), H('hug', .0, 'whoosh', .25), H('hug', .22, 'boom'), H('hug', .25, 'pop', 260), H('hug', .4, 'ding', 1046), H('hug', .55, 'ding', 1318), H('cone', .1, 'pop', 620), H('cone', .25, 'ding', 1174), *[H('cone', .6 + i * .5, 'pop', 700) for i in range(3)], *[H('nine', .1 + i * .15, 'pop', 1000 - 40 * i) for i in range(6)], H('nine', 1.02, 'whoosh', .3), H('nine', 1.38, 'splash', .6), H('nine', 1.40, 'pop', 180), H('eat', .4, 'pop', 420), H('seals', .1, 'pop', 340), H('seals', .2, 'ding', 1568), H('mostly', .03, 'boom'), *[H('chair', .14 + i * .36, 'rattle', .16) for i in range(4)], *[H('chair', .28 + i * .36, 'knock', .8) for i in range(4)],
        H('next', .0, 'splash', .7), H('next', .2, 'ding', 659), H('next', .5, 'ding', 784), H('cta', .1, 'wind', 2.5), H('cta', .78, 'whoosh', .3), H('cta', 1.1, 'knock', 1.2), H('cta', 1.35, 'ding', 1046), H('cta', 1.5, 'ding', 1318), *[H('cta', 1.5 + i * .45, 'pop', 380) for i in range(4)]]
def counter(t):
    M = 'MILES APART'; n = lambda a, b, k, d: f"{round(a + (b - a) * ease((t - T[k]) / d)):,}"
    if t < T['write']: return (M, '0', None)
    if t < T['fair']: return (M, '12,430', None)
    if t < T['globe']: return (M, '12,430', None)
    if t < T['agree']: return (M, n(0, 12430, 'globe', 3.4), 'POLE TO POLE')
    if t < T['walk']: return (M, '12,430', None)
    if t < T['swim']: return (M, n(12430, 9000, 'walk', 1.8), None)
    if t < T['hot']: return (M, n(9000, 5200, 'swim', 1.9), None)
    if t < T['there']: return (M, n(5200, 1, 'hot', 2.5), None)
    if t < T['hug']: return (M, '0.01', None)
    if t < T['cone']: return (M, '0', None)
    if t < T['eat']: s = (t - T['cone']) / (T['nine'] + 1.4 - T['cone']); return ('ICE CREAM', f"{max(0, 9 - 9 * s):.0f} SEC" if s < 1 else 'GONE', None)
    if t < T['chair']: return ('FEET APART', '3', None)
    if t < T['next']: return ('FEET APART', str(3 + min(4, max(0, int((t - T['chair'] + .06) / .36)))), None)
    return None
