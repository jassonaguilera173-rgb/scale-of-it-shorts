"""She Stole the Moon to Use as a Night-Light. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('moon', 2.15), ('planet', 2.45), ('lamp', 1.9), ('dark', 1.6), ('climb', 3.65), ('pop', .9), ('perfect', .95), ('outside', 1.8), ('hunt', 1.8), ('mailbox', 2.8), ('tide', 3.95), ('crabs', 1.55), ('tilt', 3.95), ('leave', 1.95), ('seasons', 1.9), ('knock', 1.15), ('who', 3.7), ('july', 1.2), ('back', 1.4), ('curtain', 2.05), ('reach', 3.1), ('cta', 2.6)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 4.64, 6.52, 13.66, 20.04, 25.56, 33.37, 39.43, 40.79, 45.97]
BPM = 100
CHORDS = [(53, 60, 65, 69), (50, 57, 62, 65), (58, 62, 65, 70), (48, 55, 60, 64)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('dark'), c('climb'), .35), (c('knock'), c('who'), .3), (c('reach', 1.5), c('cta'), .6)]
TAG = (c('cta', .1), c('cta', 2.5), 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'hum', 2.1), (.1, 'ding', 1318), (.45, 'ding', 1568), (.8, 'ding', 2093), (c('planet', .1), 'whoosh', .6), (c('planet', .3), 'boom', .35), (c('planet', .95), 'pop', 560), (c('lamp', .1), 'click'), (c('lamp', .45), 'click'), (c('lamp', .68), 'zap', .15), (c('lamp', .8), 'pop', 220), (c('dark'), 'crickets', 1.5), (c('dark', .4), 'rattle', .7)]
HITS += [(c('climb', .1 + .5 * i), 'knock', .3) for i in range(7)] + [(c('climb'), 'crickets', 3.5), (c('pop', .08), 'whoosh', .3), (c('pop', .32), 'pop', 720), (c('pop', .36), 'ding', 2093), (c('perfect', .16), 'pop', 420), (c('perfect', .35), 'ding', 1568), (c('outside'), 'crickets', 1.7), (c('outside', .05), 'whoosh', .4), (c('outside', .5), 'click'), (c('hunt', .3), 'pop', 620), (c('hunt', .65), 'pop', 660), (c('hunt', 1.0), 'pop', 620), (c('hunt', 1.35), 'pop', 660)]
HITS += [(c('mailbox', .1 + .26 * i), 'whoosh', .22) for i in range(3)] + [(c('mailbox', .95), 'clang', .8), (c('mailbox', .96), 'boom', .25), (c('mailbox', 1.1), 'rattle', .5), (c('mailbox', 1.7), 'pop', 240), (c('mailbox', 1.8), 'ding', 1760), (c('mailbox', 2.1), 'ding', 2093), (c('mailbox', 2.4), 'ding', 1760), (c('tide'), 'waves', 3.9), (c('tide', .6), 'whoosh', 1.6), (c('tide', 2.45), 'ding', 1046)]
HITS += [(c('crabs', .1 + .2 * i), 'click') for i in range(7)] + [(c('crabs', .05), 'pop', 300), (c('tilt'), 'hum', 2.3), (c('tilt', .2), 'ding', 1318), (c('tilt', 2.35), 'pop', 320), (c('tilt', 2.5), 'whoosh', 1.1), (c('tilt', 3.4), 'rattle', .4)] + [(c('leave', .1 + .17 * i), 'click') for i in range(10)] + [(c('leave', .2), 'whoosh', 1.4), (c('seasons'), 'wind', 1.8), (c('seasons', .2), 'pop', 520), (c('seasons', .5), 'rattle', .8)]
HITS += [(c('knock', .10), 'knock', 1.0), (c('knock', .40), 'knock', 1.0), (c('who', .05), 'rattle', .25), (c('who', .12), 'pop', 360), (c('who', .97), 'pop', 520), (c('who', 1.2), 'click'), (c('who', 1.35), 'click'), (c('who', 1.74), 'pop', 260), (c('who'), 'wind', 3.6), (c('july', .05), 'pop', 620), (c('july', .15), 'ding', 1318), (c('back', .15), 'whoosh', .5), (c('back', .74), 'ding', 1568), (c('back', .84), 'ding', 2093), (c('back', .94), 'ding', 2637)]
HITS += [(c('curtain', .45), 'whoosh', .5), (c('curtain', .95), 'ding', 1318), (c('curtain', 1.1), 'ding', 1760), (c('reach'), 'crickets', 3.0), (c('reach', .4), 'ding', 1046), (c('cta', .1), 'pop', 560), (c('cta', .3), 'pop', 640), (c('cta', .5), 'ding', 1568)]
def counter(t):
    """Size of the tides with and without the Moon."""
    L = lambda n: ('TIDES', str(n), '%')
    if c('climb') <= t < c('pop', .32): return L(100)
    if c('tide') <= t < c('tilt'): return L(round(100 - 67 * ease((t - c('tide', .5)) / 1.9)))
    if c('back') <= t < c('curtain'): return L(round(33 + 67 * ease((t - c('back', .5)) / .5)))
    return None
