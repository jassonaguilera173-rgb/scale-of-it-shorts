"""He Found Where All the Lost Socks Go. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('cheer', 3.3), ('crown', 2.85), ('lucky', 2.75), ('reach', 2.45), ('crawl', .9), ('country', 2.2), ('houses', 1.15), ('trees', 1.6), ('missing', 3.15), ('survey', 4.15), ('lifetime', 2.7), ('nine', 1.45), ('his', 3.1), ('feet', 2.25), ('beg', 1.65), ('toes', 1.95), ('law', 2.35), ('match', 1.85), ('school', 3.4), ('every', 3.0), ('cta', 3.35)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 6.17, 12.22, 20.35, 27.22, 34.0, 37.62, 41.81, 48.21]
BPM = 112
CHORDS = [(60, 64, 67, 72), (55, 59, 62, 67), (57, 60, 64, 69), (53, 57, 60, 65)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('missing'), c('survey'), .45), (c('toes'), c('law'), .4)]
TAG = (c('cta', .3), c('cta', 3.25), 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'whoosh', 1.0), (.05, 'ding', 1046), (.2, 'ding', 1318), (.35, 'ding', 1568)] + [(.3 + .21 * i, 'pop', 460 + 70 * (i % 4)) for i in range(13)] + [(c('crown', .3), 'whoosh', 1.0), (c('crown', 1.4), 'ding', 1568), (c('crown', 1.5), 'ding', 2093), (c('lucky'), 'rewind', .35), (c('lucky', 1.1), 'pop', 380), (c('reach'), 'hum', 2.4, 82), (c('reach', 1.15), 'wind', 1.3), (c('crawl'), 'rattle', .7), (c('crawl', .3), 'whoosh', .6)]
HITS += [(c('country', .1), 'whoosh', 1.5), (c('country', .5), 'ding', 1046), (c('country', .65), 'ding', 1318), (c('country', .8), 'ding', 1568), (c('houses', .1), 'pop', 420), (c('houses', .5), 'pop', 520), (c('trees', .1), 'pop', 620), (c('trees', .5), 'whoosh', .8), (c('missing', .8), 'pop', 240)] + [(c('survey', .30 + .155 * i), 'pop', 500 + 30 * i) for i in range(15)] + [(c('survey', .3), 'wind', 2.6), (c('lifetime'), 'whoosh', 1.8)] + [(c('lifetime', .1 + .11 * i), 'pop', 300 + 25 * i) for i in range(15)] + [(c('lifetime', 1.8), 'ding', 1568)]
HITS += [(c('nine', .2), 'pop', 460)] + [(c('his', .08 + .105 * i), 'pop', 380 + 55 * (i % 6)) for i in range(20)] + [(c('his', 2.35), 'ding', 1318), (c('feet', .6), 'pop', 240), (c('feet', .8), 'whoosh', .4), (c('feet', 1.25), 'knock', .5), (c('beg', .2), 'pop', 300), (c('toes', .9), 'pop', 340), (c('toes', 1.2), 'pop', 400), (c('law', .35), 'whoosh', .6), (c('law', .85), 'knock', .8), (c('law', .95), 'ding', 1568)] + [(c('match', .1 + .3 * i), 'pop', 560 + 80 * (i % 3)) for i in range(6)]
HITS += [(c('school'), 'bell', .5)] + [(c('school', .25 + .5 * i), 'click') for i in range(7)] + [(c('every', .25 + .5 * i), 'click') for i in range(6)] + [(c('every', 1.3), 'ding', 1046), (c('every', 1.5), 'ding', 1318), (c('every', 1.7), 'ding', 1568), (c('cta', .35), 'knock', .5), (c('cta', .6), 'pop', 520), (c('cta', .75), 'pop', 600), (c('cta', .9), 'pop', 680), (c('cta', 1.5), 'pop', 420), (c('cta', 1.8), 'pop', 460), (c('cta', 2.0), 'ding', 2093)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; P = lambda f: ('SOCKS FOUND', f'{f:,.0f}', None)
    if n in ('cheer', 'crown', 'feet', 'beg', 'match'): return P(135)
    if n in ('lucky', 'reach', 'crawl', 'country'): return P(0)
    if n in ('nine',): return P(0)
    if n == 'his': return P(135 * min(1, max(0, (u - .05) / 2.3)))
    return None
