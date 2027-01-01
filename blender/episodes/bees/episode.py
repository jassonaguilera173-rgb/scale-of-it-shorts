"""Every Bee Vanished. So She Took the Job. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('vault', 1.95), ('bar', 1.0), ('missing', 2.25), ('vanish', 4.1), ('picnic', 2.1), ('shelf', 3.3), ('choc', 1.65), ('cocoa', 2.75), ('four', 3.6), ('help', 2.7), ('brush', 2.8), ('climb', 1.2), ('job', 2.5), ('china', 2.55), ('sunset', 2.45), ('ear', 3.1), ('down', 2.45), ('hired', 1.1), ('cta', 4.5)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 5.25, 11.45, 14.75, 19.15, 25.50, 34.45, 36.95, 40.05, 43.60]
BPM = 104
CHORDS = [(48, 55, 60, 64), (45, 52, 57, 60), (41, 48, 53, 57), (43, 50, 55, 59)]
QUIET = [(C['missing'], C['vanish'], .3), (C['ear'], C['hired'], .18)]
TAG = (C['cta'] + .1, C['cta'] + 4.3, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(.02, 'rattle', .5), (.3, 'boom', 1.6), (.35, 'hum', 1.4, 60), (1.3, 'clang'), (c('bar'), 'hum', 1.0, 90), (c('bar', .2), 'ding', 1568), (c('missing', .1), 'pop', 300), (c('missing', .2), 'crickets', 1.9), (c('missing', 1.0), 'ding', 880)]
HITS += [(c('vanish'), 'hum', 1.2, 210), (c('vanish', .1), 'wind', 3.8)] + [(c('vanish', x), 'pop', 520 - 40 * i) for i, x in enumerate((1.15, 1.55, 1.9, 2.2, 2.5, 2.75, 3.0))] + [(c('vanish', 3.2), 'crickets', .9), (c('picnic', .05), 'ding', 1046), (c('picnic', .3), 'ding', 1318)] + [(c('picnic', .2 + .45 * i), 'knock', .35) for i in range(4)]
HITS += [(c('shelf', .8 + .17 * i), 'pop', 420 - 25 * i) for i in range(5)] + [(c('shelf', 1.68), 'knock', .7)] + [(c('shelf', 2.1 + .06 * i), 'pop', 560 - 12 * i) for i in range(10)] + [(c('shelf', 2.78), 'knock', .7)] + [(c('choc', .15 + .08 * i), 'pop', 480 - 15 * i) for i in range(11)] + [(c('choc', 1.15), 'ding', 1568), (c('cocoa', .0), 'wind', 2.5), (c('cocoa', .1), 'hum', 1.2, 330), (c('cocoa', 1.4), 'pop', 620), (c('cocoa', 1.6), 'crickets', 1.1)]
HITS += [(c('four', .78 + .3 * i), 'pop', 360 + 60 * i) for i in range(3)] + [(c('four', .85 + .3 * i), 'ding', (1046, 1318, 1568)[i]) for i in range(3)] + [(c('four', 1.95), 'pop', 180)] + [(c('help', .05 + .28 * i), 'whoosh', .35) for i in range(4)] + [(c('help', .35 + .28 * i), 'ding', (1046, 1175, 1318, 1568)[i]) for i in range(4)]
HITS += [(c('brush', .3), 'rattle', .3), (c('brush', 1.0), 'whoosh', .4), (c('brush', 1.22), 'clang'), (c('brush', 1.4), 'ding', 2093)] + [(c('climb', .08 + .2 * i), 'knock', .5) for i in range(6)] + [(c('job', x), 'pop', 380 + 50 * i) for i, x in enumerate((.28, .86, 1.44, 2.02))] + [(c('job', x + .03), 'ding', (1046, 1175, 1318, 1568)[i]) for i, x in enumerate((.28, .86, 1.44, 2.02))] + [(c('china'), 'wind', 2.5)] + [(c('china', .2 + .35 * i), 'rattle', .2) for i in range(7)]
HITS += [(c('sunset', .05), 'knock', .5), (c('sunset', .6), 'whoosh', 1.4), (c('sunset', .1), 'crickets', 2.2), (c('ear', .1), 'crickets', 1.6), (c('ear', 1.9), 'hum', 1.1, 220), (c('ear', 1.92), 'hum', 1.0, 226), (c('ear', 2.05), 'pop', 320), (c('down', .05), 'hum', 2.2, 218), (c('down', 1.15), 'knock', .6), (c('down', 1.4), 'pop', 340), (c('down', 1.55), 'pop', 420), (c('hired', .16), 'knock', .7), (c('hired', .2), 'bell'), (c('hired', .5), 'ding', 1568)]
HITS += [(c('cta', .05), 'hum', .9, 222), (c('cta', .95), 'pop', 360), (c('cta', .97), 'ding', 1568), (c('cta', 1.45), 'pop', 300), (c('cta', 2.2), 'ding', 1318), (c('cta', 2.6), 'hum', 1.4, 220)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; D = lambda d: ('DAYS WITHOUT BEES', str(int(d)), None)
    if n == 'missing': return D(0)
    if n == 'vanish': return D(1 if u > 3.1 else 0)
    if n == 'picnic': return D(1 + 13 * ease((u - .5) / 1.6))
    if n == 'shelf': return D(14 + 16 * ease(u / .5))
    if n == 'choc': return D(30 + 30 * ease(u / .7))
    if n == 'cocoa': return D(60)
    if n == 'four': return ('NEED VISITORS', str(min(3, max(0, int((u - .75) / .30) + 1)) if u > .75 else 0) + ' OF 4', None)
    if n == 'help': return ('NEED VISITORS', '3 OF 4', None)
    if n == 'job': return ('FLOWERS DONE', str(sum(u > x for x in (.28, .86, 1.44, 2.02))), None)
    if n == 'sunset': return ('TREES DONE', '1', None)
    return None
