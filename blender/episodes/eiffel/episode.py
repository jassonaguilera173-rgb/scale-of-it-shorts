"""He Sold the Eiffel Tower. It Wasn't His. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('gift', 3.4), ('notsale', 2.2), ('paris', 2.25), ('reads', 3.15), ('rust', 2.35), ('idea', 1.6), ('print', 3.05), ('invite', 2.4), ('meeting', 2.25), ('reveal', 1.9), ('sale', 1.05), ('shh', 1.5), ('bite', 1.15), ('pays', 1.25), ('bribe', 1.35), ('train', 1.9), ('wait', 3.0), ('shame', 3.05), ('return', 1.45), ('again', 1.9), ('walk', 2.8), ('cta', 4.6)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 5.65, 15.00, 22.70, 27.15, 32.80, 38.80, 42.20, 45.00]
BPM = 118
CHORDS = [(45, 52, 57, 60), (50, 57, 60, 65), (40, 47, 52, 56), (45, 52, 57, 60)]
QUIET = [(C['notsale'] + .6, C['paris'], .25), (C['shh'], C['bite'], .2), (C['wait'] + 1.9, C['shame'], .3)]
TAG = (C['cta'] + .1, C['cta'] + 4.4, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(.02, 'bell'), (.05, 'pop', 320), (.3, 'pop', 400), (.55, 'pop', 360), (1.0, 'whoosh', .4), (1.2, 'ding', 1318), (c('notsale', .3), 'whoosh', .4), (c('notsale', .64), 'boom', 1.2), (c('notsale', .64), 'knock', 1.3), (c('notsale', 1.3), 'pop', 180)]
HITS += [(c('paris', .05), 'engine', 2.1, 44), (c('paris', .5), 'bell'), (c('paris', .1), 'wind', 2.0), (c('reads', .1), 'rattle', .3), (c('reads', 1.4), 'rattle', .4), (c('reads', 2.15), 'pop', 340), (c('rust', .0), 'whoosh', .5)] + [(c('rust', .1 + .14 * i), 'ding', (1568, 1760, 2093, 1865)[i % 4]) for i in range(14)] + [(c('idea', .38), 'ding', 2093), (c('idea', .36), 'pop', 460), (c('idea', .45), 'hum', .9, 240)]
HITS += [(c('print', .05), 'whoosh', .25), (c('print', .30), 'knock', 1.1), (c('print', .30), 'boom', .7), (c('print', .6), 'rattle', .3), (c('print', 1.6), 'whoosh', .3), (c('print', 1.9), 'ding', 1568)] + [(c('invite', .1 + .13 * i), 'whoosh', .45) for i in range(5)] + [(c('invite', .95 + .13 * i), 'pop', 320 + 50 * i) for i in range(3)] + [(c('meeting', .05), 'hum', 2.1, 65)] + [(c('meeting', .5 + .15 * i), 'pop', 220 + 20 * i) for i in range(5)]
HITS += [(c('reveal', .6), 'whoosh', .3), (c('reveal', .95), 'rattle', .35), (c('reveal', 1.27), 'clang'), (c('reveal', 1.3), 'knock', .9), (c('sale', .05), 'whoosh', .25), (c('sale', .22), 'knock', .6), (c('sale', .25), 'ding', 1318), (c('shh', .2), 'pop', 200), (c('shh', .7), 'pop', 240), (c('shh', .82), 'pop', 260), (c('shh', .3), 'crickets', 1.0)]
HITS += [(c('bite', .2), 'whoosh', .2), (c('bite', .33), 'ding', 1568), (c('pays', .1), 'whoosh', .4), (c('pays', .5), 'knock', .6), (c('pays', .55), 'ding', 1760), (c('pays', .7), 'rattle', .4), (c('bribe', .15), 'whoosh', .4), (c('bribe', .6), 'pop', 240), (c('bribe', .75), 'pop', 300)] + [(c('train', .05), 'engine', 1.85, 38), (c('train', .1), 'bell')] + [(c('train', .12 * i), 'knock', .35) for i in range(15)]
HITS += [(c('wait', x), 'rattle', .25) for x in (.05, .9, 1.75)] + [(c('wait', .3), 'bell'), (c('wait', 2.2), 'crickets', .8), (c('wait', 2.5), 'ding', 1318)] + [(c('shame', .1 + .25 * i), 'knock', .35) for i in range(4)] + [(c('shame', 1.05), 'pop', 260), (c('shame', 1.5), 'whoosh', .3), (c('shame', 1.8), 'pop', 170)] + [(c('shame', 2.15 + .2 * i), 'knock', .35) for i in range(4)]
HITS += [(c('return', .05), 'engine', 1.4, 42), (c('return', .1), 'bell')] + [(c('return', .12 * i), 'knock', .35) for i in range(11)] + [(c('again', .2), 'whoosh', .25), (c('again', .35), 'ding', 1318), (c('again', .95), 'pop', 300), (c('again', 1.15), 'siren', .6)] + [(c('walk', .05 + .25 * i), 'knock', .3) for i in range(3)] + [(c('walk', .85), 'pop', 340), (c('walk', 1.2), 'whoosh', .3)] + [(c('walk', 1.5 + .25 * i), 'knock', .3) for i in range(5)] + [(c('walk', 1.9), 'pop', 170)]
HITS += [(c('cta', .1 + .25 * i), 'knock', .3) for i in range(5)] + [(c('cta', 2.0), 'click'), (c('cta', 2.02), 'ding', 1568), (c('cta', 2.5), 'bell'), (c('cta', 3.0), 'whoosh', .3), (c('cta', 3.9), 'pop', 300)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; P = lambda p, s=None: ('SCAM PROGRESS', str(int(p)) + '%', s)
    if n == 'paris': return ('YEAR', '1925', None)
    if n in ('reads', 'rust'): return P(0)
    if n == 'idea': return P(10 * ease((u - .35) / .3))
    if n == 'print': return P(10 + 20 * ease((u - 1.5) / .5))
    if n == 'invite': return P(30 + 10 * ease((u - .9) / .5))
    if n == 'meeting': return P(40 + 10 * ease((u - .5) / .7))
    if n in ('reveal', 'sale', 'shh'): return P(dict(reveal=50, sale=55, shh=60)[n])
    if n == 'bite': return P(60 + 15 * ease((u - .2) / .3))
    if n == 'pays': return P(75 + 15 * ease((u - .1) / .5))
    if n == 'bribe': return P(90 + 10 * ease((u - .2) / .5))
    if n == 'train': return P(100)
    if n == 'wait': return ('HEADLINES', '0', None)
    if n == 'return': return P(100 - 100 * ease(u / 1.1), 'ATTEMPT 2')
    if n == 'again': return P(50 * ease(u / .7), 'ATTEMPT 2')
    return None
