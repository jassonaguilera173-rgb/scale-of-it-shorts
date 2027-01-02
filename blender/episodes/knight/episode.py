"""A Knight Goes Through Airport Security. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('stuck', 3.083), ('forty', 3.625), ('five', 1.833), ('any', 1.208), ('look', 1.833), ('some', 1.042), ('beep1', 1.75), ('beep2', 1.75), ('line', 3.417), ('steel', 3.667), ('spread', 2.167), ('run', 1.75), ('lie', 1.542), ('mount', 2.958), ('lucky', 1), ('final', 2.042), ('don', 1.708), ('sprint', 1.917), ('shops', 1.125), ('over', 1.25), ('slide', 1.792), ('made', 0.958), ('horse', 3.375), ('cta', 3.292)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
D = dict(SHOTS)
TEMPO = 1.0
STARTS = [0.05, 6.81, 8.64, 12.74, 19.66, 31.72, 34.78, 42.67, 43.53, 46.89]
BPM = 124
CHORDS = [(45, 52, 57, 60), (41, 48, 53, 57), (48, 55, 60, 64), (43, 50, 55, 59)]
QUIET = [(C['look'], C['beep1'], .3), (C['lucky'], C['final'], .35), (C['horse'], C['cta'], .35)]
TAG = (C['cta'] + .1, C['cta'] + 2.8, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
bp = lambda n, x: [(c(n, x), 'ding', 988), (c(n, x + .17), 'ding', 988)]
HITS = bp('stuck', .15) + bp('stuck', .95) + bp('stuck', 1.75) + bp('stuck', 2.5) + [(c('stuck', .18), 'clang'), (c('stuck', 2.2), 'rattle', .3), (c('forty', .0), 'rattle', .5)] + [(c('forty', .25 * i), 'click') for i in range(9)] + [(c('forty', .6), 'clang')]
HITS += [(c('five', .0), 'bell'), (c('five', .5), 'ding', 660), (c('five', 1.0), 'ding', 660), (c('five', 1.16), 'clang'), (c('any', .12), 'whoosh', .15), (c('any', .35), 'pop', 400), (c('look', .2), 'rattle', .4), (c('look', .55), 'ding', 2093), (c('some', .58), 'clang'), (c('some', .62), 'knock', .7)]
HITS += bp('beep1', .05) + [(c('beep1', .82), 'pop', 320), (c('beep1', .85), 'whoosh', .4), (c('beep1', 1.36), 'clang')] + bp('beep1', D['beep1'] - .35) + bp('beep2', .05) + [(c('beep2', .82), 'pop', 360), (c('beep2', .85), 'whoosh', .4), (c('beep2', 1.36), 'clang'), (c('beep2', 1.42), 'clang')] + bp('beep2', D['beep2'] - .35)
HITS += [(c('line', .25), 'whoosh', 1.6), (c('line', 2.2), 'pop', 160), (c('steel', .0), 'rattle', .3), (c('steel', .85), 'whoosh', .5), (c('steel', 1.36), 'boom', .7), (c('steel', 1.38), 'knock', 1.0), (c('steel', 1.9), 'ding', 1568), (c('steel', 1.95), 'bell')] + [(c('spread', .31 + .13 * i), 'clang' if i % 2 else 'knock') for i in range(10)] + [(c('spread', 1.52), 'ding', 2093)]
HITS += [(c('run', .22 * i), 'clang') for i in range(6)] + [(c('run', .0), 'whoosh', .5), (c('lie', .46), 'clang'), (c('lie', .47), 'boom', .8), (c('lie', .5), 'rattle', .4), (c('lie', 1.05), 'whoosh', .4), (c('lie', 1.47), 'clang'), (c('mount', .5), 'whoosh', .6), (c('mount', 1.1), 'clang'), (c('mount', 1.12), 'knock', .9), (c('mount', 1.35), 'ding', 1568), (c('mount', 1.4), 'bell')]
HITS += [(c('lucky', .05), 'pop', 300), (c('final', .0), 'bell'), (c('final', .25), 'bell'), (c('final', .56), 'pop', 560), (c('final', 1.2), 'whoosh', .2)] + [(c('don', .22 + .125 * i), 'clang' if i % 2 else 'knock') for i in range(10)] + [(c('don', 1.53), 'clang')] + [(c('sprint', .2 * i), 'clang') for i in range(int(D['sprint'] / .2))] + [(c('sprint', .0), 'whoosh', .6)]
HITS += [(c('shops', .2 * i), 'clang') for i in range(int(D['shops'] / .2))] + [(c('shops', .0), 'whoosh', .9), (c('over', .05), 'clang'), (c('over', .22), 'clang'), (c('over', .32), 'whoosh', .6), (c('over', .96), 'clang'), (c('over', 1.1), 'clang'), (c('slide', .0), 'zap', .5), (c('slide', .0), 'whoosh', .9), (c('slide', 1.08), 'knock', 1.1), (c('slide', 1.1), 'boom', .5)]
HITS += [(c('made', .15), 'ding', 1568), (c('made', .2), 'ding', 2093), (c('made', .22), 'bell'), (c('horse', .2), 'pop', 300), (c('horse', 1.0), 'rattle', .2), (c('horse', 2.38), 'clang'), (c('cta', .1), 'ding', 1568), (c('cta', 1.75), 'pop', 420), (c('cta', 2.1), 'purr', .8)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; L = 'METAL REMOVED'
    if n == 'stuck': return (L, '31 POUNDS', '')
    if n == 'forty': return (L, '31 POUNDS', '40 MINUTES')
    if n in ('any', 'look', 'some'): return (L, '0 POUNDS', '')
    if n == 'beep1': return (L, f'{int(5 * ease((u - .85) / .5))} POUNDS', '')
    if n == 'beep2': return (L, f'{int(5 + 2 * ease((u - .85) / .5))} POUNDS', '')
    if n == 'line': return (L, '7 POUNDS', '')
    if n == 'steel': return ('FULL SUIT', 'ABOUT 50 POUNDS', '')
    if n == 'lucky': return (L, '50 POUNDS', 'ALL OF IT')
    if n == 'don': return (L, f'{int(50 * (1 - min(1, u / 1.35)))} POUNDS', '')
    return None
