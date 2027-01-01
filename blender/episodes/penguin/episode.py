"""This Penguin Is a Real Major General. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('inspect', 2.75), ('feathers', 1.85), ('rank', 2.5), ('march', 2.2), ('zoo', 2.2), ('meet', 1.85), ('name', 2.55), ('lance', 3.45), ('later', 1.8), ('stripes', 1.65), ('colonel', 1.3), ('king', 2.3), ('sword', 1.95), ('sir', 1.5), ('brig', 2.2), ('major', 2.3), ('fifty', 3.05), ('psst', .75), ('three', 1.05), ('pass', 2.7), ('map', 3.35), ('boots', 1.15), ('fish', 1.2), ('cta', 3.8)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 4.65, 7.18, 19.39, 22.85, 24.17, 29.92, 34.42, 41.96, 45.31, 47.68]
BPM = 116
CHORDS = [(43, 50, 55, 59), (48, 55, 60, 64), (43, 50, 55, 59), (50, 57, 62, 66)]
QUIET = [(C['meet'], C['name'], .3), (C['pass'] + .1, C['map'], .35), (C['map'] + 1.3, C['map'] + 2.2, .2)]
TAG = (C['cta'] + .1, C['cta'] + 3.6, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
steps = lambda n, d, f, v=.25, x=0: [(c(n, x + i / f), 'knock', v) for i in range(int(d * f))]
HITS = [(.02, 'bell'), (.05, 'knock', .9)] + steps('inspect', 2.6, 2.5, .3, .1) + [(c('feathers', .1), 'pop', 240), (c('feathers', .55), 'rattle', .6), (c('feathers', 1.1), 'ding', 1318), (c('rank', .5), 'whoosh', .4), (c('rank', .75), 'ding', 1568), (c('rank', 1.3), 'pop', 300)]
HITS += steps('march', 2.1, 2.6, .5, .05) + [(c('march', .05), 'bell'), (c('zoo', .1), 'splash', 1.0), (c('zoo', .2), 'waves', 1.9), (c('zoo', .75), 'pop', 340), (c('zoo', 1.0), 'ding', 1046), (c('meet', .5), 'pop', 300), (c('meet', .7), 'pop', 360), (c('meet', 1.1), 'pop', 280), (c('meet', 1.3), 'pop', 340), (c('name', .25), 'whoosh', .45), (c('name', .7), 'click'), (c('name', .72), 'ding', 1318), (c('name', 1.7), 'rattle', .4)]
HITS += [(c('lance', .35), 'whoosh', .5), (c('lance', .85), 'click'), (c('lance', .87), 'ding', 1568), (c('lance', 1.5), 'knock', .6), (c('lance', 1.9), 'pop', 320), (c('lance', 1.95), 'ding', 1175)] + steps('later', 1.25, 2.8, .5) + [(c('later', 1.3), 'knock', .9)] + [(c('later', .6), 'rattle', .8), (c('stripes', .02), 'pop', 360), (c('stripes', .05), 'ding', 1318), (c('stripes', .72), 'pop', 420), (c('stripes', .75), 'ding', 1568)]
HITS += [(c('colonel', .3), 'knock', 1.2), (c('colonel', .3), 'boom', .8), (c('colonel', .5), 'bell'), (c('king', .2), 'whoosh', .4), (c('king', .25), 'rattle', .3), (c('king', .6), 'bell'), (c('king', 1.45), 'pop', 320), (c('sword', .05), 'clang'), (c('sword', .35), 'ding', 2093), (c('sword', .75), 'whoosh', .35), (c('sword', 1.06), 'ding', 2349), (c('sir', .0), 'whoosh', .4), (c('sir', .15), 'bell'), (c('sir', .2), 'ding', 1568), (c('sir', .5), 'ding', 2093)]
HITS += steps('brig', 2.1, 2.4, .3) + [(c('brig', .55 + .1 * i), 'knock', .5) for i in range(6)] + [(c('brig', 1.44), 'ding', 1568), (c('major', .05), 'bell'), (c('major', .05), 'rattle', 1.2), (c('major', .1), 'boom', 1.0), (c('major', 1.45), 'knock', .7), (c('major', 1.5), 'ding', 2093)] + [(c('major', .3 + .3 * i), 'pop', 300 + 40 * i) for i in range(6)]
HITS += [(c('fifty', .05 + .25 * i), 'click') for i in range(12)] + [(c('fifty', x), 'whoosh', .5) for x in (.95, 1.95)] + [(c('fifty', x), 'pop', 260) for x in (1.0, 2.0)] + [(c('psst', .02), 'pop', 420), (c('psst', .23), 'pop', 380), (c('three', .1), 'whoosh', .3), (c('three', .2), 'pop', 360), (c('three', .4), 'pop', 430)]
HITS += steps('pass', .8, 2.6, .25) + [(c('pass', .95), 'whoosh', .4), (c('pass', 1.35), 'ding', 1318), (c('pass', 1.8), 'knock', .5), (c('map', .1), 'hum', 1.4, 62), (c('map', 1.5), 'whoosh', .3), (c('map', 1.66), 'knock', .9), (c('map', 1.68), 'splash', .4), (c('map', 2.4), 'pop', 180), (c('map', 2.6), 'pop', 150), (c('boots', .1), 'whoosh', .3), (c('boots', .45), 'ding', 2093), (c('fish', .15), 'whoosh', .5), (c('fish', .62), 'click'), (c('fish', .75), 'pop', 170)]
HITS += steps('cta', .9, 2.6, .3) + [(c('cta', .15), 'whoosh', .4), (c('cta', 1.55), 'bell'), (c('cta', 1.6), 'pop', 300), (c('cta', 2.7), 'knock', .7), (c('cta', 2.75), 'ding', 1568)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; R = lambda y, r: ('YEAR', str(int(y)), r)
    if n in ('inspect', 'feathers', 'rank'): return R(2023, 'MAJOR GENERAL')
    if n == 'march': return R(2023 - 51 * ease(u / .6), 'VISITORS')
    if n in ('zoo', 'meet', 'name'): return R(1972, 'JUST A PENGUIN')
    if n == 'lance': return R(1972, 'LANCE CORPORAL' if u > .85 else 'JUST A PENGUIN')
    if n == 'later': return R(1972 + 10 * ease(u / .8), 'LANCE CORPORAL')
    if n == 'stripes': return R(1982, 'CORPORAL') if u < .72 else R(1987, 'SERGEANT')
    if n == 'colonel': return R(2005, 'COLONEL-IN-CHIEF')
    if n in ('king', 'sword'): return R(2008, 'COLONEL-IN-CHIEF')
    if n == 'sir': return R(2008, 'SIR NILS OLAV')
    if n == 'brig': return R(2016, 'BRIGADIER' if u > 1.3 else 'COLONEL-IN-CHIEF')
    if n == 'major': return R(2023, 'MAJOR GENERAL' if u > 1.3 else 'BRIGADIER')
    if n == 'fifty': return R(1972 + 51 * min(1, u / 2.6), 'SAME PENGUIN?')
    if n == 'map': return ('BATTLES WON', '0', None) if u < 1.45 else ('BATTLES LOST', '0', None)
    return None
