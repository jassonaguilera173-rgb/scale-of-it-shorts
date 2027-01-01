"""They Held a Funeral for 29,000 Pizzas. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('speech', 2.95), ('crowd', 2.05), ('reveal', 3.0), ('works', 2.2), ('mario', 2.8), ('phone', 1.55), ('can', 2.8), ('mice', 2.35), ('blind', 1.2), ('recall', 3.05), ('bye', 2.45), ('tip', 2.4), ('flowers', 1.5), ('redwhite', 2.55), ('lunch', 2.5), ('fine', 2.5), ('else_', 3.1), ('party', 3.7), ('cta', 3.75)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 8.07, 17.39, 20.93, 26.4, 32.83, 35.35, 40.97, 44.69]
BPM = 100
CHORDS = [(57, 60, 64, 69), (53, 57, 60, 65), (48, 55, 60, 64), (55, 59, 62, 67)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('blind'), c('recall'), .1)]
TAG = (c('cta', .3), c('cta', 3.65), 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'bell', .8), (.05, 'wind', 7.5), (c('crowd'), 'bell', .7), (c('reveal'), 'whoosh', 2.0), (c('reveal', .1), 'boom', .0), (c('reveal', 2.2), 'ding', 784), (c('works'), 'rewind', .35), (c('works', .3), 'engine', 1.8), (c('mario'), 'hum', 2.7, 110)] + [(c('mario', .2 + .3 * i), 'pop', 620 + 60 * (i % 3)) for i in range(8)] + [(c('phone', .02 + .07 * i), 'ding', 1760 if i % 2 else 1480) for i in range(6)] + [(c('phone', .64 + .07 * i), 'ding', 1760 if i % 2 else 1480) for i in range(6)]
HITS += [(c('can', .05), 'knock', .7), (c('can', .9), 'hum', 1.8, 70), (c('can', 1.5), 'pop', 240)] + [(c('mice', .1 + .28 * i), 'pop', 900 + 80 * (i % 3)) for i in range(6)] + [(c('blind'), 'rattle', .45), (c('blind', .42), 'knock', .9)] + [(c('recall', .25 + .19 * i), 'knock', .35 + .1 * (i % 2)) for i in range(13)] + [(c('recall'), 'whoosh', 2.6), (c('bye'), 'bell', .7), (c('bye', .1), 'engine', 2.2), (c('tip'), 'engine', 1.2), (c('tip', .35), 'whoosh', 1.9), (c('tip', .7), 'rattle', 1.6)]
HITS += [(c('flowers', .2), 'whoosh', .7), (c('flowers', .9), 'pop', 300)] + [(c('redwhite', .25 + .09 * i), 'pop', 520 + 40 * (i % 4)) for i in range(7)] + [(c('redwhite', 1.35 + .09 * i), 'pop', 760 + 40 * (i % 4)) for i in range(7)] + [(c('lunch', .05), 'ding', 1046), (c('lunch', 1.75), 'ding', 1568), (c('fine', .5), 'pop', 420), (c('fine', .7), 'pop', 520), (c('fine', .9), 'pop', 620), (c('fine', 1.15), 'knock', 1.0), (c('fine', 1.2), 'ding', 1568), (c('else_', .2), 'whoosh', .5), (c('else_', 1.5), 'pop', 300)]
HITS += [(c('party'), 'ding', 1046), (c('party', .12), 'ding', 1318), (c('party', .24), 'ding', 1568), (c('party', .3), 'whoosh', 1.4)] + [(c('party', .5 + .45 * i), 'pop', 480 + 70 * (i % 3)) for i in range(7)] + [(c('cta', .3 + .48 * i), 'pop', 560 + 80 * (i % 3)) for i in range(6)] + [(c('cta', 1.75), 'ding', 2093)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; P = lambda f: ('PIZZAS BURIED', f'{f:,.0f}', None)
    if n in ('speech', 'crowd', 'reveal'): return P(29188)
    if n == 'works': return P(0)
    if n in ('bye',): return P(0)
    if n == 'tip': return P(29188 * ease((u - .3) / 2.0))
    if n in ('flowers', 'redwhite', 'lunch', 'party'): return P(29188)
    return None
