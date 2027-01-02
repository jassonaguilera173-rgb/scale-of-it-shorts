"""They Let the Internet Name a Ship. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('ship', 3.167), ('asked', 1.833), ('wrong', 1.458), ('yard', 3.208), ('globe', 3.417), ('noble', 1.917), ('host', 2.333), ('boaty', 1.625), ('wins', 1), ('third', 1.875), ('second', 2.75), ('quiet', 2.333), ('paint', 1.167), ('named', 3.208), ('letgo', 1.667), ('sub', 2.875), ('guess', 2.083), ('ice', 2.375), ('hours', 2.458), ('deep', 1.75), ('lab', 3.042), ('silly', 0.875), ('serious', 1.167), ('cta', 4)]
STARTS = [0.05, 5.1, 6.54, 15.09, 19.06, 24.67, 31.4, 38.01, 47.63, 49.69]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
D = dict(SHOTS)
TEMPO = 1.0
BPM = 116
CHORDS = [(48, 55, 60, 64), (53, 57, 60, 65), (55, 59, 62, 67), (48, 55, 60, 64)]
QUIET = [(C['quiet'], C['paint'], .0), (C['noble'], C['host'], .5), (C['serious'], C['cta'], .5)]
TAG = (C['cta'] + .1, C['cta'] + 3.5, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(.0, 'waves', 3.3), (.05, 'boom', .7), (.4, 'splash', .7), (1.3, 'splash', .7), (.9, 'pop', 300), (1.9, 'pop', 340)] + [(c('asked', .05 + .055 * i), 'pop', (420, 560, 700, 500, 630)[i % 5]) for i in range(26)] + [(c('wrong', .3), 'ding', 1046), (c('wrong', .45), 'ding', 1318)]
HITS += [(c('yard', .1 + .42 * i), 'clang') for i in range(4)] + [(c('yard', .12), 'zap', .25), (c('yard', .95), 'zap', .25), (c('globe', .0), 'whoosh', 1.2), (c('globe', .2), 'ding', 784), (c('globe', .9), 'ding', 988), (c('globe', 1.6), 'ding', 1175), (c('noble', .1), 'bell'), (c('noble', .45), 'ding', 1568)]
HITS += [(c('host', .35 + .105 * i), 'click') for i in range(14)] + [(c('boaty', .08), 'boom', 1.0), (c('boaty', .1), 'pop', 200), (c('boaty', .2), 'ding', 1046), (c('boaty', .3), 'ding', 1318), (c('boaty', .6), 'splash', 1.0), (c('boaty', 1.0), 'pop', 520)]
HITS += [(c('wins', .0), 'bell'), (c('wins', .05), 'ding', 1046), (c('wins', .17), 'ding', 1318), (c('wins', .29), 'ding', 1568), (c('wins', .5), 'pop', 400), (c('third', .0), 'whoosh', .9)] + [(c('third', .1 + .11 * i), 'pop', 260 * 2 ** (i / 7)) for i in range(9)] + [(c('third', 1.12), 'ding', 2093), (c('second', .4), 'pop', 240), (c('second', .7), 'pop', 280), (c('second', .9), 'knock', .6)]
HITS += [(c('quiet', .0), 'crickets', 2.3)] + [(c('quiet', .02 + .5 * i), 'click') for i in range(5)] + [(c('paint', .15 + .28 * i), 'rattle', .16) for i in range(6)] + [(c('named', .0), 'waves', 2.8), (c('named', .1), 'bell'), (c('named', .3), 'splash', .6), (c('named', 1.1), 'splash', .6)]
HITS += [(c('letgo', .1 + .33 * i), 'knock', .35) for i in range(4)] + [(c('letgo', .8), 'pop', 640), (c('sub', .0), 'hum', 1.6, 90), (c('sub', .0), 'waves', 2.8), (c('sub', 1.6), 'ding', 1318), (c('guess', .0), 'splash', 1.0), (c('guess', .7), 'ding', 1568), (c('guess', .82), 'ding', 2093)]
HITS += [(c('ice', .0), 'hum', 2.5, 60), (c('ice', .3), 'pop', 200), (c('ice', .9), 'pop', 240), (c('hours', .0), 'hum', 2.5, 55)] + [(c('hours', .3 + .7 * i), 'ding', 1760) for i in range(3)] + [(c('deep', .0), 'hum', 2.4, 52)] + [(c('deep', .5 + .2 * i), 'pop', 300 + 45 * i) for i in range(7)] + [(c('lab', .07 * i), 'click') for i in range(20)] + [(c('lab', 1.5), 'ding', 1318)]
HITS += [(c('silly', .05), 'pop', 520), (c('silly', .2), 'pop', 660), (c('silly', .35), 'pop', 780), (c('serious', .0), 'boom', 1.0), (c('serious', .0), 'hum', 1.1, 48), (c('cta', .0), 'waves', 3.6), (c('cta', .3), 'ding', 1046), (c('cta', .45), 'ding', 1318), (c('cta', .6), 'ding', 1568), (c('cta', 1.2), 'pop', 560), (c('cta', 2.6), 'pop', 620)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; L = 'VOTE SHARE'; H = 'HOURS UNDER THE ICE'
    if n == 'third': return (L, f'{int(33 * ease(u / 1.1) + .5)}%', '')
    if n == 'second': return (L, '33%', 'to 11%')
    if n == 'ice': return (H, str(int(51 * ease(u / (D['ice'] + D['hours'] - .6)))), '')
    if n == 'hours': return (H, str(int(51 * ease((u + D['ice']) / (D['ice'] + D['hours'] - .6)))), '')
    return None
