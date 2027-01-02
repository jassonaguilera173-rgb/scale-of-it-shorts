"""In 1876, It Rained Meat in Kentucky. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('rain', 3.0), ('taste', 2.3), ('clear', 2.2), ('date', 1.8), ('soap', 2.4), ('plop', 1.7), ('yard', 3.8), ('try', 1.9), ('deer', 1.4), ('lamb', 1.7), ('notmeat', 2.6), ('scope', 2.2), ('oh', 1.5), ('planet', 2.7), ('doctor', 1.9), ('high', 1.7), ('eats', 1.0), ('lighter', 2.5), ('vults', 1.7), ('best', 2.2), ('tell', 2.5), ('cta', 3.9)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.03, T['clear'] + 0.1, T['date'] + 0.05, T['try'] + 0.1, T['notmeat'] + 0.05, T['planet'] + 0.1, T['doctor'] + 0.1, T['vults'] + 0.15, T['tell'] + 0.1, T['cta'] + 0.2]
BPM = 104
CHORDS = [(53, 57, 60, 64), (50, 53, 57, 60), (46, 50, 53, 58), (48, 52, 55, 58)]
QUIET = [(T['clear'], T['date'], .4), (T['vults'], T['best'], .35)]
TAG = (T['cta'] + .15, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [(0, 'whoosh', .7), *[(.12 + i * .21, 'pop', 180 + 30 * (i % 4)) for i in range(13)], (.9, 'clang', .35), *[H('taste', .2 + i * .45, 'pop', 200) for i in range(3)], H('taste', 1.3, 'ding', 1046), H('clear', .0, 'wind', 2.1), H('clear', .4, 'pop', 420), H('clear', 1.5, 'whoosh', .4), H('date', -.05, 'rewind', .5), *[H('date', .5 + i * .3, 'click') for i in range(4)], *[H('soap', .2 + i * .33, 'pop', 620 + 60 * (i % 3)) for i in range(6)], H('soap', .0, 'hum', 2.3, 70),
        H('plop', .32, 'splash', .5), H('plop', .33, 'pop', 180), H('plop', .99, 'knock', .9), H('plop', 1.0, 'pop', 220), *[H('yard', .1 + i * .17, 'pop', 160 + 35 * (i % 4)) for i in range(21)], *[H('yard', .3 + i * .55, 'clang', .5) for i in range(6)], H('try', .35, 'whoosh', .3), H('try', .75, 'pop', 300), H('try', 1.1, 'ding', 784), H('deer', .12, 'pop', 480), H('deer', .3, 'ding', 659), H('lamb', .12, 'pop', 560), H('lamb', .3, 'ding', 784),
        H('notmeat', .1, 'clang', .3), H('notmeat', .9, 'whoosh', .3), H('notmeat', 1.2, 'knock', .8), *[H('scope', .5 + i * .22, 'click') for i in range(6)], H('oh', .0, 'whoosh', .4), H('oh', .25, 'boom', 1.0), H('oh', .3, 'ding', 523), H('planet', .0, 'rattle', 1.1), H('planet', .0, 'hum', 1.2, 60), H('planet', 1.15, 'boom', 1.8), H('planet', 1.15, 'splash', .9), H('doctor', .1, 'knock', .6), H('doctor', .7, 'ding', 880),
        H('high', .0, 'wind', 1.7), H('high', .3, 'whoosh', .6), *[H('eats', .15 + i * .24, 'click') for i in range(4)], *[H('lighter', .1 + i * .42, 'whoosh', .25) for i in range(5)], H('lighter', .9, 'pop', 160), H('lighter', 1.4, 'pop', 140), H('vults', .4, 'pop', 300), H('vults', .5, 'pop', 340), H('vults', .6, 'pop', 380), H('best', .8, 'boom', .9), H('best', .82, 'knock', 1.2), H('tell', .5, 'pop', 260), H('tell', .95, 'pop', 520), H('tell', 1.4, 'ding', 330), H('cta', .9, 'pop', 420), H('cta', 1.5, 'whoosh', .4), H('cta', 1.6, 'ding', 1046), H('cta', 1.75, 'ding', 1318), H('cta', 2.7, 'pop', 620)]
def counter(t):
    n = lambda a, b, k, d: f'{round(a + (b - a) * max(0, min(1, (t - T[k]) / d))):,}'
    P = 'PIECES FALLEN'
    if t < T['clear']: return (P, n(240, 320, 'rain', 5), 'AND COUNTING')
    if t < T['date']: return ('CLOUDS', '0', None)
    if t < T['plop']: return (P, '0', None)
    if t < T['yard']: return (P, '1' if t < T['plop'] + 1.0 else '2', None)
    if t < T['try']: return (P, n(3, 240, 'yard', 3.8), None)
    if t < T['notmeat']: return ('TASTED BY', '2 MEN', None)
    return None
