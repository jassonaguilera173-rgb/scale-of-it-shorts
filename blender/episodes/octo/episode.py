"""An Octopus Runs the Ocean's Lost and Found. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('wide', 1.95), ('otto', 1.45), ('ticket', 1.65), ('busy', 2.2), ('one', 2.05), ('form', 2.35), ('ships', 3.7), ('two', 1.25), ('drop', 1.95), ('pile', 2.45), ('helmets', 1.7), ('guns', 1.9), ('clogs', 1.65), ('match', 1.1), ('three', 2.1), ('aisle', 1.9), ('deep', 2.3), ('speck', 2.85), ('door', 2.3), ('four', 2.25), ('bucket', 1.85), ('arms', 1.55), ('this', 1.1), ('cta', 3.55)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 5.10, 7.30, 15.40, 27.40, 38.85, 42.95, 45.60]
BPM = 112
CHORDS = [(48, 55, 60, 64), (45, 52, 57, 60), (50, 57, 62, 65), (43, 50, 55, 59)]
QUIET = [(C['busy'], C['one'], .45), (C['deep'], C['door'], .35), (C['four'], C['arms'], .4)]
TAG = (C['cta'] + .1, C['cta'] + 3.4, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
BEL = lambda n, x: [(c(n, x), 'bell'), (c(n, x + .01), 'ding', 2093)]
HITS = [(.0, 'waves', 4.9), (.1, 'whoosh', .5)] + BEL('wide', .45) + [(c('otto', .14 + .285 * i), 'knock', .5) for i in range(5)] + [(c('otto', .1 + .3 * i), 'click') for i in range(4)] + [(c('ticket', .35), 'rattle', .3), (c('ticket', .72), 'pop', 420), (c('ticket', .8), 'whoosh', .25), (c('ticket', 1.1), 'ding', 1568)]
HITS += [(c('busy', .0), 'hum', 2.1, 60)] + [(c('busy', .25 + .5 * i), 'click') for i in range(4)] + [(c('busy', 1.3), 'pop', 130)] + BEL('one', .30) + [(c('one', .0), 'wind', 1.8), (c('one', .9), 'pop', 180)]
HITS += [(c('form', .0), 'whoosh', .25), (c('form', 1.0), 'rattle', .15), (c('form', 1.12), 'ding', 1568), (c('form', 1.75), 'rattle', .15), (c('form', 1.87), 'ding', 1760), (c('ships', .0), 'whoosh', .3), (c('ships', .9), 'whoosh', 1.6), (c('ships', 1.0), 'hum', 2.5, 50), (c('ships', 1.6), 'boom', .8), (c('ships', 2.4), 'bell')]
HITS += BEL('two', .05) + [(c('two', .6), 'pop', 200)] + [(c('drop', .1 + .24 * i), 'splash', .8) for i in range(7)] + [(c('drop', .5), 'boom', .6), (c('drop', 1.2), 'boom', .6), (c('pile', .0), 'whoosh', .5), (c('pile', 1.64), 'boom', .8), (c('pile', 1.66), 'clang')]
HITS += [(c('helmets', .0), 'whoosh', .2), (c('helmets', .5), 'pop', 360), (c('helmets', 1.2), 'knock', .7), (c('guns', .0), 'whoosh', .2), (c('guns', .35), 'pop', 420), (c('guns', .85), 'splash', 1.0), (c('guns', .95), 'pop', 760), (c('guns', 1.15), 'pop', 820), (c('guns', 1.35), 'pop', 780), (c('clogs', .0), 'whoosh', .2), (c('clogs', .45), 'pop', 300), (c('clogs', .65), 'pop', 260)] + [(c('match', .1 + .16 * i), 'pop', (300, 420, 260, 500, 340, 460)[i]) for i in range(6)]
HITS += BEL('three', .05) + [(c('three', .9), 'pop', 380)] + [(c('aisle', .12 + .17 * i), 'clang') for i in range(7)] + [(c('aisle', .1), 'hum', 1.7, 50), (c('deep', .0), 'hum', 2.3, 40), (c('deep', .6), 'ding', 880), (c('deep', 1.7), 'ding', 880), (c('speck', .0), 'whoosh', 1.4), (c('speck', .1), 'hum', 2.6, 45), (c('speck', 1.5), 'pop', 520), (c('speck', 1.55), 'ding', 2349), (c('door', .0), 'whoosh', .9), (c('door', 1.4), 'pop', 200), (c('door', 1.6), 'bell')]
HITS += BEL('four', .05) + [(c('four', .5), 'crickets', .6), (c('four', .95), 'knock', .3), (c('four', 1.1), 'pop', 520), (c('bucket', .3), 'pop', 380), (c('bucket', .58), 'pop', 620), (c('arms', .0), 'whoosh', .5), (c('arms', .5), 'whoosh', .5), (c('arms', 1.0), 'whoosh', .5)] + [(c('arms', .08 + .13 * i), ('rattle', 'pop', 'knock')[i % 3], (.15, 400, .5)[i % 3]) for i in range(11)]
HITS += [(c('this', .2), 'pop', 620), (c('this', .22), 'ding', 2093), (c('this', .25), 'bell'), (c('cta', .0), 'waves', 3.4), (c('cta', .12), 'ding', 1568), (c('cta', 1.35), 'hum', 1.8, 42)] + BEL('cta', 1.86) + [(c('cta', 2.2), 'pop', 240)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]
    if n in ('wide', 'otto', 'ticket'): return ('NOW SERVING', '1', '')
    if n == 'busy': return ('WAITING TIME', '%d YEARS' % (1 + 312 * ease(u / 1.9)), '')
    if n in ('one', 'form'): return ('NOW SERVING', '1', '')
    if n == 'ships': return ('NOW SERVING', '1', '' if u < 1.3 else 'UP TO 3,000,000 SHIPWRECKS')
    if n in ('two', 'drop', 'pile', 'helmets', 'guns', 'clogs', 'match'): return ('NOW SERVING', '2', '20,000+ CONTAINERS LOST' if n in ('pile',) else '')
    if n in ('three', 'aisle', 'deep', 'speck', 'door'): return ('NOW SERVING', '3', 'UNDER 0.001% SEEN' if n in ('deep', 'speck') and (n == 'speck' or u > 1.2) else '')
    if n in ('four', 'bucket', 'arms', 'this'): return ('NOW SERVING', '4', '')
    return None
