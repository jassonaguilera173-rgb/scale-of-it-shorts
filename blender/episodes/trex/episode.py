"""A T. Rex Found Her Family. They're Chickens. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('coop', 3.0), ('stuck', 2.5), ('says', 2.4), ('name', 1.4), ('long', 1.7), ('slept', 2.9), ('test', 1.8), ('match', 1.3), ('rel', 2.9), ('sci', 1.8), ('prot', 3.2), ('race', 3.3), ('show', 1.9), ('scream', 1.5), ('faint', 1.4), ('walks', 1.9), ('scratch', 1.4), ('bscratch', 1.6), ('tilt', 1.2), ('btilt', 1.5), ('aunt', 1.9), ('nest', 2.4), ('cta', 3.2)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
D = dict(SHOTS)
TEMPO = 1.0
STARTS = [.05, 5.6, 8.0, 14.0, 20.0, 28.3, 33.1, 40.8, 42.7, 45.2]
BPM = 112
CHORDS = [(48, 55, 60, 64), (45, 52, 57, 60), (53, 60, 65, 69), (43, 50, 55, 59)]
QUIET = [(C['slept'], C['slept'] + .95, .3), (C['walks'], C['scratch'], .35), (C['tilt'], C['aunt'], .25)]
TAG = (C['cta'] + .1, C['cta'] + 3.0, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
cl = lambda n, a, b, s=.21, f=(620, 760, 560): [(c(n, a + s * i), 'pop', f[i % 3]) for i in range(int((b - a) / s))]
HITS = [(.0, 'knock', .8), (.25, 'pop', 700)] + cl('coop', .5, 2.9, .33) + [(c('coop', 1.6), 'knock', .5), (c('stuck', .1), 'whoosh', .7), (c('stuck', .8), 'boom', .8), (c('stuck', .82), 'whoosh', .5), (c('stuck', .88), 'clang')] + cl('stuck', .95, 2.4, .10, (820, 980, 720))
HITS += cl('says', .7, 2.2, .4) + [(c('name', .05), 'ding', 1318), (c('name', .25), 'pop', 420), (c('long', .0), 'rattle', .75), (c('long', .78), 'click'), (c('long', .85), 'ding', 1046), (c('slept', .0), 'purr', .9)] + [(c('slept', .95 + .07 * i), 'ding', (2093, 2349)[i % 2]) for i in range(10)] + [(c('slept', 1.5), 'pop', 200), (c('slept', 1.55), 'bell')]
HITS += [(c('test', .25), 'pop', 330)] + [(c('test', .6 + .22 * i), 'pop', 500 + 40 * (i % 2)) for i in range(5)] + [(c('match', .0), 'whoosh', .45)] + [(c('match', .45 + .09 * i), 'ding', f) for i, f in enumerate((1046, 1318, 1568, 2093))] + [(c('rel', .1), 'ding', 1318)] + cl('rel', .4, 1.2, .27) + [(c('rel', 1.55), 'ding', 1568), (c('rel', 1.8), 'pop', 240)]
HITS += [(c('sci', .05), 'knock', .7), (c('sci', .9), 'click'), (c('sci', 1.2), 'click')] + [(c('prot', x), 'whoosh', .35) for x in (0, .5, 1.5)] + [(c('prot', 1.05 + .09 * i), 'ding', 1046 * 2 ** (i / 7)) for i in range(6)] + [(c('prot', 1.6), 'pop', 190)] + [(c('prot', 2.05 + .09 * i), 'ding' if i in (0, 2, 4) else 'pop', (1046, 190)[i not in (0, 2, 4)]) for i in range(7)]
HITS += [(c('race', .09 * i), 'pop', (300, 360)[i % 2]) for i in range(12)] + [(c('race', .95), 'ding', 1568), (c('race', 1.05), 'ding', 2093), (c('race', 1.1), 'bell')] + [(c('race', 1.5 + .28 * i), 'pop', 130) for i in range(6)]
HITS += [(c('show', .0 + .33 * i), 'boom', .5) for i in range(4)] + [(c('show', 1.35), 'ding', 1318)] + cl('scream', .0, 1.45, .065, (880, 1100, 980)) + [(c('scream', .0), 'whoosh', .6), (c('scream', .1), 'rattle', .9), (c('faint', .2), 'whoosh', .35), (c('faint', .55), 'clang'), (c('faint', .6), 'rattle', .5), (c('faint', .84), 'boom', .5)]
HITS += [(c('walks', .15 * i), 'pop', (520, 600)[i % 2]) for i in range(10)] + [(c('scratch', x), 'rattle', .14) for x in (.08, .40, .72, 1.04)] + [(c('bscratch', x), 'boom', .4) for x in (.14, .66, 1.19)] + [(c('bscratch', x), 'rattle', .3) for x in (.15, .67, 1.2)]
HITS += [(c('tilt', .32), 'pop', 640), (c('btilt', .42), 'pop', 210), (c('btilt', .8), 'whoosh', .2), (c('aunt', .1), 'ding', 1046), (c('aunt', .25), 'ding', 1318), (c('aunt', .4), 'ding', 1568)] + cl('aunt', .6, 1.8, .15) + [(c('nest', .05), 'rattle', .4), (c('nest', .3), 'purr', 1.9), (c('nest', 1.45), 'pop', 520)]
HITS += [(c('cta', .05), 'bell'), (c('cta', .3), 'bell'), (c('cta', .9), 'pop', 600), (c('cta', 2.1), 'pop', 680), (c('cta', 2.6), 'ding', 1568)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; M = 'FAMILY MATCH'
    if n in ('coop', 'stuck', 'says'): return (M, '?', '')
    if n == 'slept': return ('OVERSLEPT BY', f'{int(66e6 * ease(u / 1.4)):,}', 'YEARS')
    if n == 'test': return (M, f'{int(8 * ease(u / 1.7))}%', '')
    if n in ('rel', 'aunt', 'nest'): return (M, '100%', '')
    if n in ('scratch', 'bscratch', 'tilt', 'btilt'): a, b = dict(scratch=(0, 25), bscratch=(25, 50), tilt=(50, 75), btilt=(75, 99))[n]; return (M, f'{int(a + (b - a) * ease(u / .8))}%', '')
    return None
