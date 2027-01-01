"""This Tree Owns Itself. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('sign', 1.8), ('wink', 1.05), ('town', 3.3), ('past', 2.4), ('worry', 2.3), ('old', 3.55), ('deed', 2.6), ('itself', 1.05), ('ring', 2.55), ('judge', 1.7), ('court', 1.95), ('papers', 1.85), ('along', 2.0), ('sway', 1.5), ('fall', 2.05), ('empty', 1.45), ('acorn', 2.85), ('plant', 2.95), ('kid', 2.0), ('grow', 2.55), ('cta', 4.5)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 2.88, 6.19, 14.44, 20.67, 26.15, 28.13, 33.16, 38.94, 40.95, 43.50]
BPM = 96
CHORDS = [(43, 50, 55, 59), (48, 55, 60, 64), (40, 47, 52, 55), (50, 54, 57, 62)]
QUIET = [(C['old'], C['deed'], .55), (C['sway'], C['acorn'], .12)]
TAG = (C['cta'] + .1, C['cta'] + 4.3, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(.05, 'whoosh', 1.0), (.5, 'pop', 300), (1.1, 'pop', 340), (c('wink', .3), 'ding', 1568), (c('town'), 'wind', 3.2), (c('town', .6), 'engine', 2.0, 40), (c('town', 2.6), 'pop', 300), (c('past'), 'whoosh', .6), (c('past', .2), 'crickets', 2.0), (c('past', 1.3), 'click'), (c('worry', .2), 'pop', 360), (c('worry', .32), 'pop', 400), (c('worry', .45), 'pop', 440)] + [(c('worry', .75 + .45 * i), 'knock', .6) for i in range(3)]
HITS += [(c('old'), 'wind', 3.5), (c('old', 1.9), 'ding', 1046), (c('deed', .3), 'rattle', .5), (c('deed', .3), 'whoosh', .5), (c('deed', .7), 'pop', 260), (c('deed', 1.6), 'ding', 1318), (c('itself', .05), 'whoosh', .4), (c('itself', .5), 'ding', 1568)] + [(c('ring', .1 + .1 * i), 'click') for i in range(9)] + [(c('ring', .75 + .07 * i), 'pop', 260 + 20 * i) for i in range(10)] + [(c('ring', 1.5), 'rattle', .5)]
HITS += [(c('judge', .6), 'whoosh', .4), (c('judge', 1.05), 'knock', 1.2), (c('judge', 1.06), 'boom', .7), (c('court', .4), 'pop', 180), (c('court', .55), 'rattle', .5), (c('papers'), 'whoosh', .8), (c('papers', .7), 'whoosh', .8)] + [(c('papers', .1 + .22 * i), 'knock', .25) for i in range(8)] + [(c('along', .15 + .26 * i), 'knock', .15) for i in range(7)] + [(c('along', .45), 'pop', 360), (c('along', .7), 'pop', 400)]
HITS += [(c('sway'), 'wind', 3.6), (c('sway', .1), 'wind', 3.0), (c('sway', .2), 'rattle', 1.2), (c('sway', .7), 'boom', .8), (c('fall', .2), 'rattle', 1.0), (c('fall', .5), 'whoosh', .8), (c('fall', 1.2), 'boom', 2.0), (c('fall', 1.2), 'knock', 1.4), (c('empty', .25), 'pop', 240), (c('empty', .1), 'crickets', 1.3)]
HITS += [(c('acorn', .05), 'whoosh', .45), (c('acorn', .45), 'knock', .6), (c('acorn', .95), 'whoosh', 1.1), (c('acorn', 2.0), 'pop', 420), (c('acorn', 2.3), 'ding', 1318), (c('plant', .9), 'knock', .9), (c('plant', .92), 'boom', .5)] + [(c('plant', 1.3 + .2 * i), 'click') for i in range(8)] + [(c('plant', 1.35), 'ding', 1568), (c('kid', .9), 'pop', 400), (c('kid', .95), 'ding', 1568), (c('kid', 1.3), 'pop', 440), (c('grow'), 'whoosh', 2.2), (c('grow', .1), 'hum', 2.3, 98)] + [(c('grow', .2 + .25 * i), 'ding', (784, 880, 988, 1175, 1318)[i % 5]) for i in range(9)]
HITS += [(c('cta', x), 'knock', .5) for x in (.9, 1.5, 2.05)] + [(c('cta', x + .03), 'click') for x in (.9, 1.5, 2.05)] + [(c('cta', 2.5), 'pop', 200), (c('cta', 3.5), 'pop', 380)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; Y = lambda y: ('YEAR', str(int(y)), None)
    if n in ('sign', 'wink', 'town'): return Y(2027) if n != 'town' or u < 2.4 else Y(2027 - 195 * ease((u - 2.4) / .85))
    if n in ('past', 'worry', 'old', 'deed', 'itself', 'ring'): return Y(1832)
    if n == 'along': return Y(1890 + 52 * ease(u / 1.9))
    if n in ('sway', 'fall', 'empty'): return Y(1942)
    if n == 'acorn': return Y(1942 + 4 * ease((u - .8) / 1.6))
    if n == 'plant': return Y(1946)
    if n == 'kid': return Y(1946)
    if n == 'grow': return Y(1946 + 81 * ease(u / 2.3))
    return None
