"""This Mailman Is One Year Late. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('late', 3.1), ('best', 3.2), ('hes', 1.1), ('hat', 1.8), ('walter', 1.4), ('posy', 3.15), ('town', 2.65), ('invite', 3.0), ('map', 3.0), ('noprob', .9), ('eighty', 4.0), ('summer', 2.15), ('autumn', 2.1), ('winter', 1.95), ('spring', 1.65), ('ding', .95), ('opens', 1.7), ('cal', 1.3), ('june', 1.4), ('run', 1.95), ('first', 1.4), ('cta', 3.15)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 6.39, 9.25, 19.45, 23.33, 27.36, 35.21, 36.13, 40.58, 42.52, 43.91]
BPM = 108
CHORDS = [(55, 62, 67, 71), (52, 59, 64, 67), (60, 64, 67, 72), (50, 57, 62, 66)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('spring', 1.2), c('opens'), .4), (c('opens', .7), c('june'), .5)]
TAG = (c('cta', .1), c('cta', 3.0), 'FOLLOW + SUBSCRIBE')
HITS = [(.1, 'pop', 420), (1.2, 'knock', .9), (1.22, 'pop', 240), (c('best', .1), 'ding', 1318), (c('best', .4), 'ding', 1568), (c('best', .7), 'ding', 2093)] + [(c('best', .8 + .45 * i), 'pop', 520 + 60 * (i % 2)) for i in range(5)] + [(c('hes', .1), 'pop', 300), (c('hat', .35), 'ding', 1760), (c('hat', .55), 'ding', 2093), (c('hat', .75), 'ding', 2637), (c('hat', .3), 'rattle', .4)]
HITS += [(c('walter', .15), 'pop', 560), (c('walter', .3), 'ding', 1568), (c('posy', .4), 'whoosh', .4), (c('posy', 2.0), 'pop', 520), (c('posy', 2.45), 'ding', 1568), (c('town', .1), 'whoosh', 1.2), (c('town', .5), 'pop', 480), (c('invite', .05), 'pop', 460), (c('invite', .6), 'pop', 520), (c('invite', 1.05), 'pop', 580), (c('invite', 1.75), 'ding', 2093)]
HITS += [(c('map', .1), 'rattle', .3)] + [(c('map', .5 + .15 * i), 'click') for i in range(8)] + [(c('map', 1.75), 'pop', 240), (c('noprob', .35), 'ding', 2093)] + [(c('eighty', .2 + .4 * i), 'click') for i in range(9)] + [(c('eighty', 2.5), 'pop', 520), (c('summer', .2), 'pop', 330), (c('summer', .35), 'pop', 330), (c('summer', 1.1), 'pop', 300), (c('summer', 1.25), 'pop', 300), (c('summer'), 'engine', 2.0)]
HITS += [(c('autumn'), 'wind', 2.0), (c('autumn', .3), 'whoosh', 1.3), (c('winter'), 'wind', 1.9), (c('winter', .2), 'rattle', .9), (c('spring', .3), 'pop', 620), (c('spring', .5), 'ding', 1568), (c('spring', .7), 'ding', 2093), (c('ding', .18), 'ding', 1318), (c('ding', .58), 'ding', 1046), (c('opens', .05), 'whoosh', .3), (c('opens', .85), 'pop', 300)]
HITS += [(c('cal', .6), 'whoosh', .25), (c('june', .3), 'knock', .8), (c('june', .65), 'ding', 2093)] + [(c('run', .08 + .17 * i), 'knock', .5) for i in range(11)] + [(c('run', .05), 'whoosh', .6), (c('first', .1), 'whoosh', .25), (c('first', .3), 'ding', 1568), (c('first', .45), 'ding', 2093), (c('cta', .1), 'pop', 560), (c('cta', .5), 'rattle', .6), (c('cta', 1.5), 'ding', 2093)]
def counter(t):
    """Days on the road: 365 from June 1 to June 1."""
    L = lambda n: ('DAYS', str(n), None)
    if t < c('best'): return L(365)
    if c('posy') <= t < c('invite'): return L(0)
    if c('eighty') <= t < c('summer'): return L(1)
    if c('summer') <= t < c('ding'): return L(round(1 + 364 * min(1, (t - c('summer')) / (c('ding') - c('summer') - .2))))
    if c('ding') <= t < c('cal'): return L(365)
    return None
