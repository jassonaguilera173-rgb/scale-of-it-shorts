SHOTS = [('tanks', 2.1), ('walk', 3.3), ('hand', 2.8), ('milk', 4.1), ('n3', 2.2), ('n8', 4.0), ('n13', 2.2), ('barn', 1.5), ('burst', 2.5), ('whale', 3.1), ('aim', 2.6), ('bowl', 2.3), ('bend', 2.0), ('pick', 4.5), ('cuddle', 3.3), ('small', 3.6), ('outro', 4.9)]
C, _t = {}, 0
for _n, _d in SHOTS: C[_n] = _t; _t += _d
TEMPO = 1.0
STARTS = [0.05, 5.49, 8.29, 12.37, 18.59, 24.8, 30.5, 34.84, 39.25, 42.56, 46.19]
BPM = 112
CHORDS = [(60, 64, 67, 71), (57, 60, 64, 69), (53, 57, 60, 64), (55, 59, 62, 67)]
QUIET = [(C['hand'], C['milk'] + 2.3, .5), (C['bowl'], C['pick'], .25), (C['pick'] + 1.6, C['cuddle'], .5)]
TAG = (C['outro'] + 1.7, C['outro'] + 4.8, 'FOLLOW + SUBSCRIBE')
c = lambda n, x: C[n] + x
HITS = [(0, 'boom'), (.3, 'clang', .5), (.7, 'clang', .4), (C['walk'], 'whoosh', .4), (C['hand'], 'whoosh', .6), (c('hand', .3), 'purr', 2.0)] + [(c('milk', x), 'pop', 240 + 60 * i) for i, x in enumerate((2.45, 2.95, 3.45))]
HITS += [(C['n3'], 'whoosh', .4), (c('n3', .1), 'pop', 300), (C['n8'], 'whoosh', .5), (c('n8', .1), 'boom', .5), (c('n8', 1.0), 'purr', 2.8), (C['n13'], 'whoosh', .8), (c('n13', .95), 'boom'), (C['barn'], 'whoosh', .5), (c('barn', .5), 'rattle', .8), (c('burst', .2), 'rattle', .95), (c('burst', 1.15), 'boom'), (c('burst', 1.2), 'whoosh'), (c('burst', 1.9), 'clang', .4)]
HITS += [(C['whale'], 'whoosh', .6), (c('whale', .1), 'boom', .7), (C['aim'], 'boom'), (c('aim', .5), 'clang', .8), (c('aim', 1.5), 'clang', .8), (C['bowl'], 'bell', .5), (C['bend'], 'whoosh', .4), (c('pick', .1), 'pop', 260), (c('pick', .2), 'whoosh', .6), (c('cuddle', .2), 'purr', 3.0)]
HITS += [(c('cuddle', .9 + .42 * i), 'bell', .4) for i in range(5)] + [(c('small', x), 'pop', 240 + 60 * i) for i, x in enumerate((1.75, 2.2, 2.65, 3.1))] + [(C['outro'], 'boom', .7), (c('outro', .2), 'whoosh', .6), (c('outro', 1.7), 'bell', .7), (c('outro', 2.9), 'bell', .5)]
LB = lambda n: f'{2 * 2 ** n:,} LB'
def counter(t):
    """2 pounds doubling every night: night 3 = 16, 8 = 512, 13 = 16,384, 14 = 32,768, 17 = 262,144."""
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; N = lambda q, sub=None: (f'NIGHT {q}', LB(q), sub)
    if n in ('tanks', 'walk'): return N(17)
    if n == 'hand': return ('NIGHT 0', LB(0), None)
    if n == 'milk': q = sum(u >= x for x in (2.45, 2.95, 3.45)); return N(q)
    if n == 'n3': return N(3)
    if n == 'n8': return N(round(3 + 5 * min(1, u / .5)))
    if n == 'n13': return N(round(8 + 5 * min(1, u / .5)), 'MORE THAN AN ELEPHANT' if u > 1 else None)
    if n == 'barn': return N(13)
    if n == 'burst': return N(13 if u < 1.15 else 14)
    if n == 'whale': return N(round(14 + 3 * min(1, u / .5)), 'ONE BLUE WHALE' if u > 1 else None)
    if n == 'aim': return N(17)
    if n == 'small' and u > 1.75: return ('THE DOG', f'{16 * 2 ** sum(u >= x for x in (1.75, 2.2, 2.65, 3.1))} LB', None)
    return None
