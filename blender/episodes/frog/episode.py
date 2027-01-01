"""This Frog Dies Every Winter. Sort Of. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('still', 3.4), ('hopaway', 2.2), ('chilly', 2.5), ('alaska', 1.65), ('pond', 2.85), ('leaves', 2.95), ('freeze', .95), ('skin', 2.3), ('organs', 1.85), ('eyes', 1.35), ('stop', 1.5), ('sugar', 3.4), ('cells', 1.45), ('notdead', .85), ('pause', 1.1), ('months', 1.35), ('spring', .95), ('melt', 1.85), ('heart', 1.05), ('how', 2.65), ('brain', .9), ('legs', 1.0), ('hop', .7), ('moral', 2.4), ('cta', 3.2)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 5.68, 8.14, 16.47, 23.52, 30.36, 31.7, 40.1, 40.75, 43.23]
BPM = 100
CHORDS = [(57, 60, 64, 69), (53, 57, 60, 65), (48, 55, 60, 64), (55, 59, 62, 67)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('stop', .85), c('sugar'), .25), (c('notdead'), c('months'), .4), (c('heart'), c('heart', .2), .3)]
TAG = (c('cta', .1), c('cta', 3.1), 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'wind', 3.3), (.1, 'ding', 880), (.35, 'hum', 1.6), (c('hopaway', .1), 'rattle', .7), (c('hopaway', .8), 'clang', .3), (c('hopaway', .82), 'pop', 620), (c('hopaway', 1.15), 'whoosh', .7), (c('hopaway', 1.9), 'pop', 300)]
HITS += [(c('chilly'), 'rewind', .35), (c('chilly', .3), 'wind', 2.1), (c('chilly', .4), 'rattle', 1.9), (c('alaska'), 'wind', 1.6), (c('pond'), 'hum', 2.7), (c('pond', .1), 'splash', .5)] + [(c('pond', .5 + .45 * i), 'pop', 240 + 60 * (i % 3)) for i in range(5)] + [(c('leaves', .1 + .28 * i), 'rattle', .18) for i in range(7)] + [(c('leaves', 1.5 + .2 * i), 'pop', 360 + 50 * i) for i in range(5)]
HITS += [(c('freeze', .08), 'whoosh', .4), (c('freeze', .3), 'clang', .3), (c('freeze', .45), 'ding', 2093)] + [(c('skin', .15 + .16 * i), 'ding', 1760 + 140 * (i % 5)) for i in range(12)] + [(c('organs', .1 + .18 * i), 'ding', 1568 + 140 * (i % 5)) for i in range(9)] + [(c('eyes', .2), 'whoosh', .5), (c('eyes', .75), 'ding', 2093), (c('stop', .07), 'knock', .9), (c('stop', .20), 'knock', .6), (c('stop', .55), 'knock', .7)]
HITS += [(c('sugar', .15 + .42 * i), 'pop', 320 + 40 * (i % 3)) for i in range(7)] + [(c('sugar', .4 + .22 * i), 'ding', 1318 + 130 * (i % 5)) for i in range(13)] + [(c('cells', .3), 'clang', .4), (c('cells', .35), 'pop', 260), (c('cells', .7), 'pop', 320), (c('notdead'), 'wind', .8), (c('pause', .1), 'click'), (c('pause', .12), 'ding', 1318)]
HITS += [(c('months'), 'wind', 1.3)] + [(c('months', .05 + .16 * i), 'click') for i in range(8)] + [(c('spring', .05), 'ding', 1318), (c('spring', .2), 'ding', 1568), (c('spring', .4), 'splash', .4)] + [(c('melt', .5 + .16 * i), 'pop', 700 + 80 * (i % 4)) for i in range(8)] + [(c('heart', .20), 'knock', 1.0), (c('heart', .29), 'knock', .7), (c('heart', .62), 'knock', 1.0), (c('heart', .71), 'knock', .7), (c('how', .9), 'pop', 520), (c('how', 1.0), 'pop', 620), (c('how', 1.9), 'pop', 360)]
HITS += [(c('brain', .1), 'zap', .5), (c('brain', .15), 'ding', 1568)] + [(c('legs', .15 + .14 * i), 'pop', 300 + 60 * (i % 2)) for i in range(5)] + [(c('hop', .05), 'whoosh', .6), (c('hop', .08), 'pop', 620), (c('moral', .1), 'ding', 1046), (c('moral', .25), 'ding', 1318), (c('moral', .4), 'ding', 1568), (c('moral', 1.3), 'pop', 720), (c('cta', .85), 'pop', 520), (c('cta', .9), 'ding', 2093), (c('cta', 2.45), 'whoosh', .6), (c('cta', 2.5), 'pop', 620)]
def counter(t):
    """Days frozen: up to eight months is about 240 days."""
    L = lambda n: ('DAYS FROZEN', str(n), None)
    if t < c('hopaway', .7): return L(240)
    if t < c('chilly'): return None
    if t < c('freeze', .3): return L(0)
    if t < c('months'): return L(1)
    if t < c('how'): return L(round(1 + 239 * ease((t - c('months')) / 1.15)))
    return None
