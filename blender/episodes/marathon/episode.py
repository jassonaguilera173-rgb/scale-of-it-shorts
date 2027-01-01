"""He Finished the Olympic Marathon First. In a Car. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('tape', 2.75), ('ride', 2.6), ('line', 3.5), ('heat', 3.0), ('water', 4.35), ('dog', 3.15), ('ninth', 1.4), ('apples', 3.0), ('nap', 1.15), ('fourth', 1.4), ('dose', 3.75), ('wobble', 2.3), ('carried', 2.05), ('broke', 2.1), ('hop', 2.45), ('moral', 2.75), ('cta', 4.1)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.05, T['line'] + .05, T['heat'] + .05, T['dog'] + .05, T['apples'] + .05, T['dose'] + .05, T['broke'] + .05, T['moral'] + .05, T['cta'] + .1]
BPM = 126
CHORDS = [(48, 55, 60, 64), (53, 57, 60, 65), (50, 57, 62, 65), (55, 59, 62, 67)]
QUIET = [(T['dose'] + 1.2, T['dose'] + 2.3, .25), (T['nap'], T['nap'] + 1.1, .35)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
run = lambda k, d, n, q=.21: [H(k, .08 + i * q, 'knock', .22) for i in range(n)]
HITS = [(0, 'wind', 2.6), *run('tape', 2.7, 12), H('tape', 1.28, 'whoosh', .4), H('tape', 1.35, 'ding', 1318), *[H('tape', 1.4 + i * .17, 'pop', 420 + 80 * (i % 4)) for i in range(7)],
        H('ride', 0, 'hum', 2.6, 74), H('ride', 0, 'rattle', 2.5), H('ride', .7, 'pop', 620), H('ride', 1.9, 'whoosh', .5), H('line', -.1, 'rewind', .5), H('line', .9, 'pop', 420), H('line', 1.7, 'pop', 480), H('line', 2.5, 'pop', 560), H('line', 2.9, 'ding', 1046),
        H('heat', .9, 'whoosh', 1.0), H('heat', 1.75, 'ding', 1174), *run('heat', 3, 10, .28), H('water', .5, 'rattle', .5), H('water', 1.2, 'splash'), H('water', 1.6, 'whoosh', 1.8), H('water', 3.3, 'pop', 300),
        *run('dog', 3, 15, .19), H('dog', .0, 'rattle', .9), *[H('dog', a, 'pop', 190) for a in (1.0, 1.18, 1.9, 2.08, 2.6)], H('ninth', .15, 'whoosh', .25), H('ninth', .3, 'ding', 988),
        *[H('apples', .15 + i * .32, 'click') for i in range(5)], H('apples', 1.85, 'pop', 860), H('apples', 2.1, 'boom'), H('nap', .1, 'whoosh', .8), H('fourth', .15, 'whoosh', .25), H('fourth', .3, 'ding', 1174), *[H('fourth', .4 + i * .15, 'pop', 420 + 80 * (i % 4)) for i in range(5)],
        *run('dose', 3.7, 14, .26), H('dose', 1.3, 'whoosh', .4), H('dose', 1.7, 'ding', 523), H('dose', 2.3, 'boom'), *[H('wobble', .1 + i * .3, 'ding', 1568 + 200 * (i % 3)) for i in range(7)], H('wobble', .2, 'whoosh', .9), *run('carried', 2, 11, .18), H('carried', .9, 'ding', 1318), *[H('carried', 1.0 + i * .15, 'pop', 420 + 80 * (i % 4)) for i in range(6)],
        H('broke', 0, 'hum', .5, 74), H('broke', .45, 'boom'), H('broke', .47, 'clang', .9), H('broke', .8, 'clang', .5), H('broke', .9, 'rattle', .9), H('broke', 1.1, 'wind', 1.0), H('hop', .05, 'whoosh', .5), H('hop', .62, 'knock', 1.0), *[H('hop', .8 + i * .21, 'knock', .25) for i in range(7)], H('hop', 1.2, 'pop', 620),
        H('moral', .2, 'ding', 1318), H('moral', .9, 'pop', 420), H('moral', 1.6, 'pop', 240), H('moral', 1.7, 'rattle', .4), H('cta', 0, 'hum', 4.1, 74), *run('cta', 4, 18, .21), H('cta', .1, 'ding', 784), H('cta', 1.0, 'pop', 190), H('cta', 1.18, 'pop', 190)]
def counter(t):
    L = 'MILES RUN'; n = lambda a, b, k, d: '%.1f' % (a + (b - a) * ease((t - T[k]) / d))
    if t < T['ride']: return ('FINISHED', '1ST', 'ST. LOUIS, 1904')
    if t < T['line']: return ('IN THE CAR', '11 MILES', None)
    if t < T['heat']: return (L, '0.0', 'TRUE STORY')
    if t < T['water']: return ('TEMPERATURE', n(70, 90, 'heat', 1.9)[:-2] + '\u00b0F', None)
    if t < T['dog']: return None
    if t < T['ninth']: return ('OFF COURSE', n(0, 1, 'dog', 2.7) + ' MI', None)
    if t < T['apples']: return None
    if t < T['nap']: return None
    if t < T['dose']: return None
    if t < T['carried']: return (L, n(18, 23.5, 'dose', 5.9), None)
    if t < T['broke']: return (L, '24.8', 'THE REAL WINNER')
    return None
