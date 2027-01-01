"""He Took Terrible Advice and Got Rich. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('coal', 3.1), ('rich', 1.55), ('rivals', 2.6), ('advice', 1.9), ('yes', 1.1), ('beach', 3.4), ('ladle', 2.5), ('sold', .8), ('mittens', 3.2), ('siberia', 2.85), ('cats', 1.5), ('rats', 1.85), ('sold2', .75), ('laugh', 2.5), ('arrive', 2.45), ('strike', 2.85), ('book', 2.5), ('commas', 3.45), ('moral', 2.8), ('cta', 3.2)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 4.68, 10.27, 16.97, 23.02, 27.11, 34.9, 40.88]
BPM = 108
CHORDS = [(55, 59, 62, 67), (48, 55, 60, 64), (50, 57, 62, 66), (55, 62, 67, 71)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('arrive', 1.3), c('strike'), .3)]
TAG = (c('cta', .1), c('cta', 3.1), 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'whoosh', .9), (.4, 'knock', .5), (1.5, 'knock', .4)] + [(c('rich', .12 + .13 * i), 'ding', 1568 + 130 * (i % 4)) for i in range(10)] + [(c('rivals'), 'rewind', .35), (c('rivals', .1), 'waves', 2.4), (c('advice', .9), 'pop', 300), (c('yes', .15), 'pop', 620), (c('yes', .2), 'ding', 1568), (c('beach'), 'waves', 3.2), (c('beach', .3), 'clang', .3), (c('beach', 1.8), 'pop', 320)]
HITS += [(c('ladle', .35), 'splash', .6), (c('ladle', 1.2), 'ding', 1318), (c('ladle', 1.35), 'pop', 560), (c('sold', .12), 'knock', 1.0)] + [(c('sold', .2 + .1 * i), 'ding', 1568 + 130 * (i % 4)) for i in range(5)] + [(c('mittens'), 'waves', 3.0), (c('mittens', .2), 'pop', 480), (c('mittens', 1.9), 'pop', 380), (c('siberia'), 'wind', 2.8), (c('siberia', .2), 'pop', 560), (c('siberia', .6), 'ding', 1318), (c('siberia', .8), 'ding', 1568)]
HITS += [(c('cats', .1 + .22 * i), 'pop', 700 + 90 * (i % 3)) for i in range(6)] + [(c('rats', .3), 'pop', 980), (c('rats', .35), 'whoosh', 1.3)] + [(c('rats', .45 + .11 * i), 'click') for i in range(11)] + [(c('sold2', .12), 'knock', 1.0)] + [(c('sold2', .2 + .1 * i), 'ding', 1568 + 130 * (i % 4)) for i in range(5)] + [(c('laugh', .3), 'whoosh', .3)] + [(c('laugh', .2 + .2 * i), 'pop', 420 + 60 * (i % 3)) for i in range(11)]
HITS += [(c('arrive'), 'rattle', 1.4), (c('arrive', 1.4), 'wind', 1.0), (c('arrive', 1.5), 'pop', 300), (c('strike', .1), 'knock', .5), (c('strike', .6), 'knock', .5), (c('strike', 1.2), 'whoosh', .6)] + [(c('strike', 1.4 + .13 * i), 'ding', 1568 + 130 * (i % 4)) for i in range(10)] + [(c('book', .1), 'knock', .5), (c('book', .6), 'whoosh', .9)] + [(c('commas', .3 + .1 * i), 'click') for i in range(22)] + [(c('commas', .2), 'whoosh', .5), (c('commas', 2.7), 'ding', 1568)]
HITS += [(c('moral', .05), 'ding', 1046), (c('moral', .2), 'ding', 1318), (c('moral', .35), 'ding', 1568), (c('moral', 1.5), 'pop', 520), (c('cta', .1), 'pop', 620), (c('cta'), 'waves', 3.0), (c('cta', 1.2), 'ding', 2093)]
BAD = dict(coal=4, rich=4, rivals=0, advice=0, yes=0, beach=0, ladle=0, sold=1, mittens=1, siberia=2, cats=2, rats=2, sold2=3, laugh=3, arrive=3, strike=3)
def counter(t):
    """Bad ideas that paid off; no amounts of money, because none are documented."""
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]
    if n not in BAD: return None
    k = BAD[n] + (n == 'strike' and u > 1.35) - (n == 'siberia' and u < .2); return ('BAD IDEAS THAT WORKED', str(k), None)
