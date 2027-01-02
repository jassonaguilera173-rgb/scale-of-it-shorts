"""Jack Planted the Wrong Beans. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('giant', 3.208), ('empty', 1.583), ('plant', 2.042), ('packet', 2.125), ('sprout', 1.167), ('go', 1.292), ('three', 1.667), ('race', 2.417), ('sister', 2.167), ('roof', 1.583), ('lunch', 2.208), ('shirt', 2.292), ('nobody', 2.375), ('month', 2.167), ('stops', 1.25), ('tall', 2.917), ('up', 1), ('down', 1.458), ('ask', 1.875), ('works', 2.375), ('rope', 2.333), ('sand', 2.167), ('cta', 3.333)]
STARTS = [0.05, 4.91, 6.93, 15.6, 21.55, 26.22, 32.56, 35.04, 39.25, 43.79]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
D = dict(SHOTS)
TEMPO = 1.0
BPM = 108
CHORDS = [(48, 55, 60, 64), (53, 60, 65, 69), (48, 55, 60, 64), (43, 50, 55, 59)]
QUIET = [(C['empty'], C['plant'], .3), (C['nobody'], C['month'], .3), (C['stops'] + .9, C['tall'], .2)]
TAG = (C['cta'] + .1, C['cta'] + 3.0, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
grow = lambda n, a, d, k=8, f0=300, f1=900: [(c(n, a + d * i / k), 'pop', f0 * (f1 / f0) ** (i / k)) for i in range(k)]
HITS = [(.0, 'wind', 3.0), (.1, 'ding', 1046), (1.0, 'pop', 300), (2.1, 'pop', 260), (c('empty', .0), 'wind', 1.5), (c('empty', .2), 'whoosh', .6)] + [(c('plant', .45 + .32 * i), 'pop', 520 - 60 * i) for i in range(3)] + [(c('plant', 1.3), 'ding', 1568)]
HITS += [(c('packet', .05), 'rattle', .3), (c('packet', 1.1), 'whoosh', .25), (c('packet', 1.35), 'clang'), (c('sprout', .25), 'pop', 220), (c('sprout', .27), 'boom', .4), (c('sprout', .3), 'rattle', .25)] + grow('sprout', .5, .7, 5) + grow('go', .05, D['go'] - .1, 9, 340, 1100) + grow('three', .1, D['three'] * .8, 9, 300, 900) + [(c('three', D['three'] * .82), 'ding', 1568)]
HITS += [(c('race', .05), 'bell')] + grow('race', .1, 1.3, 11, 320, 1200) + [(c('race', 1.5), 'ding', 2093)] + grow('sister', .25, 1.0, 6) + [(c('sister', 1.1), 'pop', 200), (c('sister', .05), 'ding', 1046), (c('roof', .05), 'ding', 1318)] + grow('roof', .1, 1.3, 10, 260, 1000) + [(c('roof', .1), 'whoosh', 1.2)]
HITS += [(c('lunch', .3), 'whoosh', .3), (c('lunch', .68), 'pop', 320), (c('lunch', .98), 'knock', .7), (c('shirt', .05), 'whoosh', .3)] + [(c('shirt', .3 + .35 * i), 'rattle', .12) for i in range(4)] + [(c('shirt', 1.75), 'ding', 2093), (c('nobody', .1), 'wind', 2.0), (c('nobody', 1.1), 'pop', 170)]
HITS += [(c('month', .0), 'whoosh', 1.9)] + grow('month', .05, D['month'] - .1, 18, 220, 1300) + [(c('stops', .35), 'rattle', .6), (c('stops', .98), 'pop', 190), (c('stops', 1.05), 'knock', .5), (c('tall', .05), 'whoosh', .9), (c('tall', .9), 'ding', 1318), (c('up', .15), 'pop', 420), (c('down', .1), 'pop', 200), (c('down', .05), 'whoosh', .3)]
HITS += [(c('ask', .05), 'pop', 620), (c('works', .05), 'pop', 190), (c('works', .5), 'pop', 170), (c('works', .95), 'pop', 190), (c('rope', .0), 'rattle', 1.5), (c('rope', .05), 'whoosh', 1.0), (c('rope', 1.6), 'bell'), (c('sand', .6), 'pop', 360), (c('sand', .95), 'whoosh', .8), (c('sand', 1.05), 'rattle', .9), (c('cta', .1), 'ding', 1046), (c('cta', .25), 'ding', 1318), (c('cta', .4), 'ding', 1568)] + grow('cta', 1.6, 1.1, 9, 320, 1100)
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; d = D[n]; L = 'FEET TALL'
    if n in ('giant', 'empty', 'plant'): return (L, '0', '')
    if n == 'sprout': return (L, '1' if u > .5 else '0', '')
    if n == 'go': return (L, '1', '')
    if n == 'three': return (L, str(int(3 * ease(u / (.8 * d)) + .05)), 'DAY 1')
    if n == 'sister': return (L, '3' if u < .7 else '4', '')
    if n == 'roof': return (L, str(int(5 + 7 * ease(u / 1.4))), '')
    if n == 'month': return (L, str(int(16 + 84 * ease(u / (.92 * d)))), f'DAY {int(6 + 28 * ease(u / (.92 * d)))}')
    if n in ('stops', 'tall', 'up', 'down', 'ask', 'works'): return (L, '100', '')
    return None
