"""America's Worst Weatherman Is a Groundhog. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('worst', 2.583), ('fired', 1.333), ('hog', 1.458), ('big', 2.333), ('sunrise', 2.875), ('hats', 4.458), ('lift', 2.375), ('shadow', 1.708), ('six', 2.833), ('years', 2.75), ('right', 1.958), ('thirty', 3.042), ('coin', 3.208), ('same', 2.833), ('punch', 2.833), ('seven', 2.208), ('most', 3.125), ('stump', 0.875), ('guess', 1), ('asking', 1.917), ('cta', 4.167)]
STARTS = [0.05, 5.47, 7.81, 22.05, 29.83, 32.24, 40.9, 44.03, 47.81]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
D = dict(SHOTS)
TEMPO = 1.0
BPM = 112
CHORDS = [(50, 57, 62, 66), (47, 54, 59, 62), (55, 59, 62, 67), (57, 61, 64, 69)]
QUIET = [(C['sunrise'], C['hats'], .5), (C['right'], C['thirty'], .3), (C['stump'], C['asking'], .5)]
TAG = (C['cta'] + .1, C['cta'] + 3.8, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(.0, 'bell'), (.2, 'pop', 520), (.95, 'knock', .5), (1.25, 'knock', .5), (.3, 'wind', 2.2)] + [(c('fired', .1 + .13 * i), 'click') for i in range(6)] + [(c('fired', 1.0), 'ding', 1568), (c('hog', .12), 'pop', 320), (c('hog', .2), 'boom', .6), (c('big', .1), 'rattle', .4), (c('big', .5), 'rattle', .4), (c('big', 1.3), 'ding', 1318)]
HITS += [(c('sunrise', .0), 'wind', 4.0)] + [(c('sunrise', .15 + .32 * i), 'knock', .25) for i in range(7)] + [(c('hats', .2), 'bell')] + [(c('hats', .5 + .15 * i), 'pop', 360 + 50 * i) for i in range(5)] + [(c('hats', 2.5 + .12 * i), 'whoosh', .2) for i in range(5)] + [(c('lift', .25), 'whoosh', .7), (c('lift', .95), 'boom', .6), (c('lift', .9), 'ding', 1046), (c('lift', 1.05), 'ding', 1318)]
HITS += [(c('shadow', .45), 'whoosh', .3), (c('shadow', .75), 'boom', .9), (c('shadow', .8), 'pop', 700)] + [(c('six', .35 + .28 * i), 'knock', .8) for i in range(6)] + [(c('six', .35 + .28 * i), 'pop', 620 - 50 * i) for i in range(6)] + [(c('six', .0), 'wind', 2.8), (c('six', .3), 'rattle', .3)]
HITS += [(c('years', .1), 'bell'), (c('years', 1.0), 'click'), (c('years', 1.02), 'boom', .5)] + [(c('right', .15 + .2 * i), 'pop', 480 + 90 * i) for i in range(3)] + [(c('thirty', .12 + .07 * i), 'pop' if i in (1, 4, 6, 9, 13, 16, 18) else 'click', *([820] if i in (1, 4, 6, 9, 13, 16, 18) else [])) for i in range(20)] + [(c('thirty', 1.95), 'pop', 200), (c('thirty', 2.15), 'pop', 150)]
HITS += [(c('coin', .0), 'ding', 2093), (c('coin', .05), 'whoosh', 1.0), (c('coin', 1.25), 'knock', .8), (c('coin', 1.28), 'ding', 1568), (c('coin', 1.45), 'pop', 200)] + [(c('same', .15 + .35 * i), 'pop', 400 + 80 * i) for i in range(4)] + [(c('same', 1.7), 'ding', 1318)]
HITS += [(c('punch', .2 + .22 * i), 'pop', (240, 300, 270)[i % 3]) for i in range(8)] + [(c('punch', 1.9), 'ding', 1046), (c('seven', .35), 'whoosh', .5), (c('seven', .5), 'bell'), (c('seven', .55), 'ding', 1568), (c('seven', .7), 'ding', 2093)] + [(c('most', .2), 'knock', .5), (c('most', .9), 'knock', .5), (c('most', 1.5), 'ding', 784)]
HITS += [(c('stump', .0), 'wind', 1.9), (c('stump', .1), 'knock', .7), (c('guess', .08), 'knock', .8), (c('guess', .12), 'pop', 240)] + [(c('asking', .05 + .06 * i), 'whoosh', .15) for i in range(7)] + [(c('asking', x), 'click') for x in (.3, .65, .9, 1.1, 1.4, 1.55)] + [(c('cta', .5), 'pop', 560), (c('cta', .0), 'wind', 2.0), (c('cta', .7), 'ding', 1046), (c('cta', .85), 'ding', 1318), (c('cta', 1.0), 'ding', 1568)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; L = 'YEARS ON THE JOB'
    if n in ('worst', 'fired', 'hog'): return ('TIMES FIRED', '0', '')
    if n == 'six': return ('WEEKS OF WINTER LEFT', str(max(0, min(6, int((u - .35) / .28) + 1))) if u > .35 else '0', '')
    if n == 'thirty': return ('HE IS RIGHT', f'{int(35 * ease(u / 1.5))}%', 'of the time')
    if n == 'coin': return ('HE IS RIGHT', '35%', 'of the time')
    if n == 'years': return ('ON THE JOB SINCE', '1887', '')
    if n == 'same': return ('GROUNDHOGS SO FAR', '1', 'says his club')
    if n in ('punch', 'seven'): return ('EXTRA YEARS', '+7' if n == 'seven' and u > .5 else '+0', '')
    return None
