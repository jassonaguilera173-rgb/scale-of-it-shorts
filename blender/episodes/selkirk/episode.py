"""The Castaway Who Was Right (Alexander Selkirk, 1704 to 1709). Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('beg', 2.75), ('wave', 3.1), ('alone', 2.15), ('idea', 1.55), ('leak', 2.05), ('rotten', 2.4), ('sink', 2.2), ('isle', 2.35), ('fine', 1.3), ('night', 1.15), ('rats', 1.95), ('cats', 2.15), ('guards', .85), ('powder', 2.15), ('goats', 2.5), ('tatter', 1.4), ('sew', 2.0), ('nail', 1.6), ('years', 1.45), ('sail', 1.55), ('down', 2.3), ('right', 1.3), ('lonely', 1.75), ('cta', 3.55)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 6.00, 9.60, 19.95, 25.95, 35.60, 38.60, 42.20, 44.00]
BPM = 108
CHORDS = [(50, 57, 62, 66), (47, 54, 59, 62), (43, 50, 55, 59), (45, 52, 57, 61)]
QUIET = [(C['night'], C['cats'], .35), (C['guards'], C['powder'], .5), (C['lonely'], C['cta'], .35)]
TAG = (C['cta'] + .1, C['cta'] + 3.4, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(.0, 'waves', 5.8), (.1, 'splash', .8), (1.15, 'whoosh', .25), (c('beg', 2.0), 'splash', .6), (c('wave', .1), 'splash', .6), (c('wave', 1.0), 'splash', .6), (c('wave', 1.9), 'splash', .6), (c('wave', .5), 'bell'), (c('wave', 2.2), 'bell')]
HITS += [(c('alone', .0), 'rewind', .5), (c('alone', .3), 'waves', 1.8)] + [(c('alone', .55 + .13 * i), 'rattle', .08) for i in range(8)] + [(c('alone', 1.5), 'pop', 160), (c('idea', .15), 'whoosh', .2), (c('idea', .45), 'ding', 2093), (c('idea', .47), 'pop', 620)]
HITS += [(c('leak', .0), 'splash', 1.9), (c('leak', .2), 'pop', 300), (c('leak', .5), 'pop', 260), (c('leak', 1.1), 'bell'), (c('rotten', .25), 'whoosh', .2), (c('rotten', .55), 'knock', .5), (c('rotten', .78), 'pop', 120), (c('rotten', .80), 'splash', 1.6), (c('rotten', 1.3), 'clang'), (c('sink', .5), 'pop', 300), (c('sink', .75), 'pop', 250), (c('sink', 1.0), 'pop', 210), (c('sink', 1.25), 'pop', 170), (c('sink', 1.5), 'pop', 140), (c('sink', 1.3), 'splash', .6)]
HITS += [(c('isle', .0), 'waves', 2.3), (c('isle', .1), 'wind', 2.1), (c('fine', .15), 'whoosh', .2), (c('fine', .95), 'pop', 200)]
HITS += [(c('night', .0), 'crickets', 1.1)] + [(c('night', .27 + .09 * i), 'pop', 500 + 60 * i) for i in range(7)] + [(c('rats', .0), 'rattle', .9), (c('rats', .1), 'knock', .3), (c('rats', .35), 'knock', .3), (c('rats', .6), 'knock', .3), (c('rats', .95), 'boom', .6), (c('rats', 1.0), 'whoosh', .25), (c('rats', 1.1), 'rattle', .7)]
HITS += [(c('cats', .25), 'purr', 1.8)] + [(c('cats', .2 + .45 * i), 'pop', 400 + 80 * i) for i in range(3)] + [(c('cats', .9 + .3 * i), 'ding', 1568 + 200 * i) for i in range(3)] + [(c('guards', .0), 'knock', .8), (c('guards', .05), 'crickets', .7), (c('guards', .28), 'whoosh', .3), (c('guards', .3), 'rattle', .4)]
HITS += [(c('powder', .05), 'rattle', .7), (c('powder', 1.3), 'ding', 2637), (c('powder', 1.6), 'pop', 150), (c('goats', .0), 'whoosh', .4)] + [(c('goats', .05 + .17 * i), 'knock', .45) for i in range(14)] + [(c('goats', 1.1), 'whoosh', .4), (c('tatter', .15), 'pop', 360), (c('tatter', .35), 'pop', 320), (c('tatter', .5), 'whoosh', .25), (c('tatter', .78), 'pop', 130), (c('tatter', .95), 'ding', 880)]
HITS += [(c('sew', .17 + .667 * i), 'whoosh', .15) for i in range(3)] + [(c('sew', .15 + .2 * i), 'click') for i in range(8)] + [(c('nail', .1), 'whoosh', .5), (c('nail', .9), 'ding', 2349), (c('nail', .92), 'bell')] + [(c('years', .03 + .075 * i), 'click') for i in range(17)] + [(c('years', .33 * i), 'whoosh', .2) for i in range(4)]
HITS += [(c('sail', .0), 'waves', 1.5), (c('sail', .42), 'bell'), (c('sail', .45), 'ding', 1568), (c('sail', .8), 'bell'), (c('down', .0), 'hum', 2.2, 45), (c('down', .2), 'waves', 2.0), (c('down', .9), 'boom', .9)] + [(c('down', 1.2 + .18 * i), 'pop', 240 - 25 * i) for i in range(6)] + [(c('right', .2), 'knock', .7), (c('right', .3), 'ding', 1760), (c('right', .9), 'ding', 2093)]
HITS += [(c('lonely', .0), 'waves', 1.7), (c('lonely', .7), 'purr', 1.0), (c('cta', .0), 'waves', 3.4), (c('cta', .1), 'ding', 1568), (c('cta', 1.2), 'knock', .5), (c('cta', 1.4), 'knock', .5), (c('cta', 2.12), 'pop', 620), (c('cta', 2.15), 'ding', 2093), (c('cta', 2.4), 'purr', 1.0)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; L = 'DAYS ALONE'; d = None
    if n in ('beg', 'wave', 'alone'): d = 0
    elif n in ('idea', 'leak', 'rotten', 'sink', 'isle', 'fine'): return ('THE YEAR', '1704', '')
    elif n in ('night', 'rats'): d = 1
    elif n == 'cats': d = 1 + 29 * ease(u / 1.8)
    elif n == 'guards': d = 30
    elif n in ('powder', 'goats', 'tatter', 'sew', 'nail'): d = 30 + 870 * ease((t - C['powder']) / (C['years'] - C['powder']))
    elif n == 'years': d = 900 + 680 * ease(u / 1.3)
    elif n == 'sail': return (L, 'ABOUT 1,580', '4 YEARS, 4 MONTHS')
    elif n in ('right', 'lonely'): return (L, 'ABOUT 1,580', '')
    if d is None or n == 'down': return None
    return (L, '{:,}'.format(int(d)), '')
