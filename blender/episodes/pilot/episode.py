"""He Flew to the Wrong Country. By Accident? Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('land', 2.15), ('claim', 2.3), ('doubt', 2.15), ('dream', 3.8), ('bought', 4.05), ('no', 1.85), ('leaves', 4.95), ('other', 1.5), ('ocean', 1.2), ('leak', 2.55), ('hole', 2.45), ('ireland', 3.15), ('compass', 1.5), ('deck', 2.5), ('parade', 2.0), ('shrug', 1.6), ('needle', 2.35), ('cta', 3.1)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.05, T['doubt'] + .02, T['dream'] + .02, T['leaves'] + .05, T['ocean'] + .05, T['ireland'] + .05, T['deck'] + .05, T['parade'] + .05, T['needle'] + .05, T['cta'] + .1]
BPM = 116
CHORDS = [(55, 59, 62, 67), (50, 57, 62, 66), (52, 59, 64, 67), (48, 55, 60, 64)]
QUIET = [(T['no'] + .6, T['no'] + 1.75, .15), (T['doubt'], T['doubt'] + .6, .25)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [(0, 'hum', 2.1, 92), (0, 'wind', 2.0), (.75, 'boom'), (.8, 'rattle', .9), (1.35, 'knock', .8), H('claim', .35, 'pop', 420), H('claim', 1.2, 'ding', 784), H('doubt', .35, 'click'), H('doubt', .57, 'click'), H('doubt', .8, 'click'), H('doubt', 1.25, 'pop', 240),
        H('dream', -.1, 'rewind', .5), H('dream', .9, 'whoosh', 1.6), H('dream', 3.15, 'ding', 1046), H('bought', .1, 'pop', 420), H('bought', 2.1, 'ding', 1318), H('bought', 2.69, 'clang', .8), H('bought', 2.75, 'rattle', .5), H('no', .78, 'whoosh', .2), H('no', 1.0, 'boom'), H('no', 1.0, 'knock', 1.2),
        H('leaves', 0, 'rattle', .5), H('leaves', .5, 'hum', 4.3, 88), H('leaves', 1.4, 'whoosh', 1.2), H('leaves', 3.0, 'wind', 1.9), H('leaves', 3.0, 'ding', 988), H('other', 0, 'hum', 1.5, 96), H('other', .25, 'whoosh', .9), H('other', 1.0, 'pop', 620), H('ocean', 0, 'hum', 6.1, 82), H('ocean', 0, 'wind', 6.1),
        *[H('leak', .1 + i * .3, 'pop', 700 + 60 * (i % 2)) for i in range(8)], H('hole', .32, 'whoosh', .3), H('hole', .75, 'knock', 1.1), H('hole', .8, 'pop', 240), H('hole', .95, 'splash'), H('hole', 1.25, 'ding', 1046),
        H('ireland', .1, 'rattle', .9), H('ireland', 1.05, 'knock', .6), H('ireland', 1.3, 'pop', 520), H('ireland', 2.45, 'ding', 784), *[H('compass', .1 + i * .14, 'click') for i in range(9)], H('deck', 0, 'waves', 2.5), H('deck', .9, 'pop', 480), H('deck', 1.9, 'ding', 1174),
        H('parade', 0, 'wind', 1.0), *[H('parade', .1 + i * .26, 'pop', 380 + 90 * (i % 4)) for i in range(13)], H('parade', .1, 'ding', 1318), H('parade', 1.0, 'ding', 1568), H('shrug', .25, 'pop', 300), H('shrug', 1.08, 'ding', 2093), *[H('needle', .1 + i * .13, 'click') for i in range(7)], H('needle', .95, 'whoosh', .4), H('needle', 1.25, 'ding', 1318),
        H('cta', 0, 'hum', 3.1, 82), H('cta', .1, 'ding', 784), H('cta', .9, 'pop', 320)]
def counter(t):
    L = 'HOURS IN THE AIR'; n = lambda a, b, k, d: str(round(a + (b - a) * ease((t - T[k]) / d)))
    if t < T['dream']: return (L, '28', 'TRUE STORY')
    if t < T['no']: return None
    if t < T['leaves']: return None
    if t < T['other']: return (L, '0', 'JULY 1938')
    if t < T['ocean']: return (L, n(0, 3, 'other', 1.4), None)
    if t < T['leak']: return (L, n(3, 10, 'ocean', 1.1), None)
    if t < T['hole']: return (L, '10', None)
    if t < T['ireland']: return (L, n(10, 27, 'hole', 2.4), None)
    if t < T['deck']: return (L, '28', None)
    if t < T['parade']: return ('DAYS GROUNDED', n(0, 14, 'deck', 2.0), None)
    return None
