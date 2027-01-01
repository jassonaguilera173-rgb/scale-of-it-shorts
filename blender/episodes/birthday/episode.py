"""She Made Her Birthday Last 50 Hours. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('race', 2.95), ('edge', 1.9), ('math', 2.75), ('pacific', 2.2), ('isle', 1.75), ('candle', 3.8), ('west', 1.05), ('back', 3.4), ('tokyo', 1.35), ('cairo', 1.05), ('paris', 1.05), ('newyork', 1.15), ('today', 2.35), ('baker', 4.3), ('behind', 3.15), ('add', 3.6), ('clock', 1.4), ('last', 1.2), ('wish', 1.8), ('again', .85), ('cta', 3.5)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 4.87, 7.61, 15.36, 24.38, 26.76, 34.22, 37.83, 42.22, 43.08]
BPM = 116
CHORDS = [(62, 66, 69, 74), (57, 61, 64, 69), (59, 62, 66, 71), (55, 59, 62, 67)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('candle', .2), c('west'), .5), (c('last'), c('again'), .25)]
TAG = (c('cta', .3), c('cta', 3.4), 'FOLLOW + SUBSCRIBE')
HITS = [(.1 + .31 * i, 'click') for i in range(15)] + [(0, 'whoosh', 1.4), (1.0, 'bell', .4), (c('edge'), 'whoosh', 1.2), (c('edge', .5), 'knock', .5), (c('math'), 'rewind', .35), (c('math', 1.0), 'whoosh', .3), (c('math', 1.6), 'pop', 520), (c('math', 1.75), 'ding', 1568), (c('pacific'), 'whoosh', 1.3), (c('pacific', .95), 'ding', 1318), (c('isle'), 'waves', 1.7), (c('isle', .82), 'bell', .7), (c('isle', .95), 'pop', 620)]
HITS += [(c('candle'), 'waves', 3.6), (c('candle', .1), 'pop', 760), (c('candle', 2.38), 'wind', .45), (c('candle', 3.0), 'ding', 2093), (c('west'), 'engine', 1.05), (c('west', .2), 'whoosh', .8), (c('back'), 'engine', 3.3)] + [(c('back', .25 + .22 * i), 'click') for i in range(14)] + [(c('back', .4), 'rewind', .5), (c('back', 1.7), 'rewind', .5)]
HITS += [(c(n), 'whoosh', .35) for n in ('tokyo', 'cairo', 'paris', 'newyork')] + [(c(n, .08), 'ding', f) for n, f in (('tokyo', 1046), ('cairo', 1174), ('paris', 1318), ('newyork', 1568))] + [(c('today', .35 + .48 * i), 'whoosh', .25) for i in range(3)] + [(c('today', 1.75), 'ding', 1568), (c('baker'), 'engine', 1.3), (c('baker', .75), 'boom'), (c('baker', .8), 'rattle', .8), (c('baker', 1.6), 'wind', 2.5), (c('baker', 1.95), 'pop', 320)]
HITS += [(c('behind'), 'whoosh', 2.3), (c('behind', .65), 'ding', 1046), (c('behind', 2.4), 'ding', 1568), (c('add', .32), 'knock', .7), (c('add', 1.3), 'knock', .7), (c('add', 2.02), 'pop', 520), (c('add', 2.05), 'ding', 1318), (c('add', 2.18), 'ding', 1568), (c('add', 2.31), 'ding', 2093)] + [(c('clock', .35 * i), 'click') for i in range(4)] + [(c('last', .3), 'pop', 760), (c('wish', 1.02), 'wind', .45), (c('again', .05), 'pop', 640), (c('again', .1), 'ding', 2093), (c('cta'), 'engine', 3.4), (c('cta'), 'whoosh', 1.0), (c('cta', 1.5), 'ding', 1568)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; H = lambda f: ('BIRTHDAY HOURS', f'{f:.0f}', None)
    if n in ('race', 'edge'): return H(49)
    if n in ('isle', 'candle', 'west'): return H(0)
    if n == 'back': return H(5 * ease(u / 3.2))
    if n == 'tokyo': return H(8)
    if n == 'cairo': return H(17)
    if n == 'paris': return H(23)
    if n == 'newyork': return H(33)
    if n == 'baker': return H(33 + 15 * ease((u - .2) / 1.4))
    if n in ('clock', 'last'): return H(49)
    if n in ('wish', 'again'): return H(50 if n == 'again' or u > 1.1 else 49)
    return None
