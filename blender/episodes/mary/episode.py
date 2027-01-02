"""A 12-Year-Old Dug a Sea Monster Out of a Cliff. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('dig', 2.35), ('bones', 1.5), ('long', 1.65), ('nobody', 2.4), ('mary', 3.35), ('tree', 3.15), ('lived', 1.05), ('chair', 2.15), ('broke', 1.7), ('hunt', 2.4), ('stone', 1.5), ('sell', 1.05), ('brother', 2.55), ('four', 1.35), ('rest', 2.6), ('swim', 2.2), ('giant', 2.25), ('sold', 2.5), ('nostop', 1.35), ('plesio', 2.15), ('ptero', 1.35), ('statue', 3.05), ('cta', 3.55)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 7.95, 11.30, 15.50, 24.30, 28.15, 30.80, 37.70, 42.60, 45.65]
BPM = 104
CHORDS = [(50, 57, 62, 65), (46, 53, 58, 62), (53, 60, 65, 69), (48, 55, 60, 64)]
QUIET = [(C['tree'], C['hunt'], .3), (C['brother'] + .5, C['brother'] + 1.0, .35), (C['statue'], C['cta'], .7)]
TAG = (C['cta'] + .1, C['cta'] + 3.4, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
CL = lambda n, x, v=1400: [(c(n, x), 'clang'), (c(n, x + .01), 'knock', .7)]
HITS = [(.0, 'whoosh', .4)] + CL('dig', .355) + CL('dig', .855) + CL('dig', 1.355) + [(c('dig', 1.6), 'whoosh', .2), (c('bones', .0), 'wind', 1.4), (c('bones', .1), 'rattle', 1.2), (c('long', .0), 'whoosh', .5), (c('long', .5), 'knock', .8), (c('long', .52), 'ding', 1568)] + [(c('nobody', .55 + .25 * i), 'pop', 300 - 40 * i) for i in range(3)]
HITS += [(c('mary', .0), 'wind', 2.4), (c('mary', .95), 'whoosh', .2), (c('mary', 1.5), 'ding', 1760), (c('tree', .0), 'wind', 3.0), (c('tree', .0), 'rattle', 2.8), (c('tree', 1.32), 'boom', 1.4), (c('tree', 1.33), 'zap', .3), (c('tree', 1.58), 'boom', .8), (c('lived', .15), 'pop', 420), (c('lived', .2), 'ding', 2093)]
HITS += [(c('chair', .0), 'crickets', 2.0), (c('broke', .25), 'rattle', .5), (c('broke', .87), 'ding', 2093), (c('broke', 1.1), 'click'), (c('broke', 1.3), 'click'), (c('hunt', .0), 'wind', 2.2)] + [(c('hunt', .2 + .3 * i), 'knock', .25) for i in range(4)] + [(c('hunt', 1.55), 'pop', 420), (c('hunt', 1.6), 'ding', 1976)]
HITS += CL('stone', .30) + CL('stone', .61) + [(c('stone', .64), 'boom', .4), (c('stone', .7), 'ding', 1760), (c('sell', .0), 'whoosh', .25), (c('sell', .42), 'ding', 2349), (c('sell', .45), 'pop', 520)]
HITS += [(c('brother', .55), 'boom', .8), (c('brother', .58), 'rattle', .9), (c('brother', 1.1), 'whoosh', .2), (c('brother', 1.3), 'pop', 300), (c('four', .0), 'whoosh', .35), (c('four', .38), 'knock', .8), (c('four', .42), 'ding', 1568)] + [(c('rest', .15 + .31 * i), 'clang') for i in range(8)] + [(c('rest', 2.3), 'ding', 2093)]
HITS += [(c('swim', .0), 'whoosh', .6), (c('swim', .05), 'hum', 2.0, 60)] + [(c('swim', .2 + .3 * i), 'pop', (500, 640, 560, 720)[i % 4]) for i in range(6)] + [(c('giant', .0), 'whoosh', .4), (c('giant', .05), 'hum', 2.1, 48), (c('giant', .6), 'pop', 460), (c('giant', 1.3), 'pop', 620)]
HITS += [(c('sold', .12 + .05 * i), 'ding', 1976 + 40 * (i % 6)) for i in range(0, 23, 2)] + [(c('sold', 1.5), 'bell'), (c('sold', 1.52), 'pop', 420)] + [h for i in range(4) for h in CL('nostop', .237 + .333 * i)] + [(c('plesio', .0), 'whoosh', .6), (c('plesio', .05), 'hum', 2.0, 60), (c('plesio', 1.25), 'pop', 400), (c('ptero', .0), 'whoosh', .4), (c('ptero', .35), 'whoosh', .4), (c('ptero', .7), 'whoosh', .4), (c('ptero', .1), 'wind', 1.2)]
HITS += [(c('statue', .1), 'bell'), (c('statue', .6), 'ding', 1760), (c('statue', 1.5), 'whoosh', .25), (c('statue', 1.7), 'pop', 520), (c('cta', .0), 'wind', 3.2), (c('cta', .1), 'click'), (c('cta', .12), 'ding', 1568), (c('cta', 1.55), 'rattle', .6), (c('cta', 1.95), 'pop', 220), (c('cta', 2.0), 'boom', .5)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]
    if n in ('dig', 'bones'): return ('ENGLAND, 1811-12', '12 YEARS OLD', '')
    if n in ('long', 'nobody'): return ('SEA MONSTER', '17 FEET' if u > .5 or n == 'nobody' else '%d FEET' % (17 * ease(u / .5)), '')
    if n in ('chair', 'broke', 'hunt', 'stone', 'sell'): return ('LYME REGIS', '1811', '')
    if n == 'brother': return ('LENGTH UNCOVERED', '?' if u < .6 else '4 FEET', '')
    if n == 'four': return ('LENGTH UNCOVERED', '4 FEET', '')
    if n == 'rest': return ('LENGTH UNCOVERED', '%d FEET' % min(17, max(4, round(4 + 13 * (u - .15) / 2.1))), '')
    if n in ('swim', 'giant'): return ('ICHTHYOSAUR', '17 FEET', '')
    if n == 'sold': return ('SOLD FOR', '\u00a3%d' % min(23, max(0, int((u - .1) / .05))), '')
    if n in ('nostop', 'plesio', 'ptero'): return ('BIG FINDS', {'nostop': '1', 'plesio': '2', 'ptero': '3'}[n], {'plesio': 'PLESIOSAUR', 'ptero': 'PTEROSAUR'}.get(n, ''))
    return None
