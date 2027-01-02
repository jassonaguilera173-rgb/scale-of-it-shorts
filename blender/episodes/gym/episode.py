"""He Made Himself Bigger. It Made Him Weaker. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('flop', 3.2), ('push', 2.8), ('strong', 2.3), ('meet', 2.0), ('carry', 2.4), ('car', 1.7), ('ignored', 1.5), ('machine', 2.0), ('press', 1.5), ('double', 1.9), ('scale', 2.6), ('again', 1.8), ('cat', 1.0), ('dog', 1.0), ('man', 1.5), ('legs', 1.8), ('breath', 2.0), ('tubes', 2.6), ('stares', 2.8), ('small', 2.2), ('shrink', 1.2), ('lunch', 2.8), ('cta', 3.0)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.03, T['strong'] + 0.1, T['meet'] + 0.05, T['ignored'] + 0.05, T['double'] + 0.1, T['again'] + 0.05, T['legs'] + 0.1, T['stares'] + 0.1, T['small'] + 0.1, T['lunch'] + 0.1, T['cta'] + 0.2]
BPM = 112
CHORDS = [(53, 57, 60, 64), (50, 53, 57, 60), (46, 50, 53, 58), (48, 52, 55, 58)]
QUIET = [(T['stares'], T['small'], .35), (T['legs'] + .9, T['breath'], .4)]
TAG = (T['cta'] + .15, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [(0, 'boom', 1.2), (.1, 'pop', 160), (.9, 'pop', 300), (1.6, 'pop', 340), (2.2, 'pop', 380), H('push', .2, 'rattle', 1.1), H('push', .3, 'hum', 1.1, 80), H('push', 1.5, 'boom', .9), H('push', 1.55, 'knock', .8), H('strong', -.05, 'rewind', .5), H('strong', .3, 'whoosh', .4), H('strong', .6, 'ding', 1046), H('strong', .8, 'ding', 1318), H('meet', .3, 'pop', 620), H('meet', .5, 'ding', 1174), *[H('carry', .1 + i * .12, 'click') for i in range(18)], H('carry', 1.3, 'ding', 880), H('car', .0, 'clang', .8), H('car', .1, 'boom', .8), H('car', .9, 'rattle', .4),
        H('ignored', .1, 'whoosh', .5), H('ignored', .85, 'boom', .7), H('ignored', 1.3, 'boom', .7), H('machine', .0, 'hum', 1.9, 90), H('machine', .4, 'ding', 659), H('machine', .7, 'ding', 784), H('press', .6, 'click'), H('press', .62, 'knock', 1.0), H('press', .7, 'ding', 1046), H('double', .0, 'rattle', .4), H('double', .42, 'whoosh', .5), H('double', .7, 'boom', .8), H('double', .75, 'ding', 784), H('double', .95, 'ding', 1174), H('scale', .40, 'boom', .8), H('scale', .45, 'ding', 1046), H('scale', 1.35, 'boom', 1.4), H('scale', 1.45, 'clang', .7), H('scale', 1.5, 'whoosh', .4),
        H('again', .35, 'click'), H('again', .36, 'knock', 1.0), H('again', .42, 'whoosh', .3), H('again', .5, 'ding', 784), H('again', 1.05, 'click'), H('again', 1.06, 'knock', 1.0), H('again', 1.12, 'whoosh', .3), H('again', 1.2, 'ding', 988), H('cat', .02, 'boom', .6), H('cat', .2, 'purr', .6), H('dog', .02, 'boom', .7), H('man', .02, 'boom', .9), H('man', .2, 'rattle', 1.0), H('legs', .1, 'rattle', .7), H('legs', .88, 'boom', 1.5), H('legs', .9, 'clang', .5), *[H('breath', .1 + i * .35, 'wind', .3) for i in range(5)], *[H('breath', .1 + i * .35, 'whoosh', .25) for i in range(5)], H('tubes', .0, 'whoosh', .5), H('tubes', .2, 'pop', 320), *[H('tubes', .6 + i * .24, 'pop', 700 + 60 * (i % 4)) for i in range(7)],
        *[H('stares', .3 + i * .2, 'crickets', .14) for i in range(10)], H('stares', 1.3, 'click'), H('small', .0, 'rattle', .25), H('small', .5, 'rattle', .25), H('small', 1.45, 'click'), H('small', 1.46, 'knock', 1.0), H('small', 1.55, 'ding', 1046), H('shrink', .15, 'rewind', .4), H('shrink', .55, 'pop', 900), *[H('lunch', .1 + i * .12, 'click') for i in range(21)], H('lunch', .9, 'ding', 1046), H('lunch', 1.1, 'ding', 1318), *[H('cta', .1 + i * .39, 'pop', 420) for i in range(4)], H('cta', 1.7, 'ding', 1318), H('cta', 2.2, 'ding', 1568)]
def counter(t):
    n = lambda a, b, k, d: f'{round(a + (b - a) * max(0, min(1, (t - T[k]) / d))):,}'
    P, S = 'CAN CARRY', 'TIMES HIS WEIGHT'
    if t < T['strong']: return (P, 'x0', S)
    if t < T['double'] + .5: return (P, 'x20', S)
    if t < T['again'] + .4: return (P, 'x10', S)
    if t < T['cat']: return (P, 'x5' if t < T['again'] + 1.1 else 'x2.5', S)
    if t < T['dog']: return (P, 'x0.1', S)
    if t < T['man']: return (P, 'x0.05', S)
    if t < T['breath']: return (P, 'x0', S)
    if t < T['stares']: return None
    if t < T['shrink'] + .3: return (P, 'x0', S)
    if t < T['cta']: return (P, 'x20', S)
    return None
