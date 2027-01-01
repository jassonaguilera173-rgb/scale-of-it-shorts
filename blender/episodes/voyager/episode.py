"""There's a Heartbeat Leaving the Solar System. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('ship', 2.55), ('woman', 2.75), ('back', 1.5), ('year', 1.6), ('team', 2.9), ('record', 2.9), ('two', 1.55), ('anyone', 2.1), ('search', 2.85), ('china', 1.4), ('age', 2.3), ('hotel', 2.3), ('callback', 1.2), ('engaged', 2.05), ('hospital', 2.55), ('waves', 3.7), ('thinking', 2.25), ('gone', 1.2), ('billion', 3.3), ('call', 1.55), ('cta', 4.0)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 5.43, 6.86, 17.93, 26.81, 30.08, 36.26, 38.55, 43.08, 44.65]
BPM = 92
CHORDS = [(53, 57, 60, 64), (57, 60, 64, 67), (50, 57, 60, 65), (55, 58, 62, 65)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('gone'), c('billion'), .35)]
TAG = (c('cta', .1), c('cta', 3.9), 'FOLLOW + SUBSCRIBE')
beats = lambda n, d, s=0, p=.8: [(c(n, s + p * i + o), 'knock', g) for i in range(int((d - s) / p)) for o, g in ((0, .8), (.16, .5))]
HITS = beats('ship', 2.5, .1) + [(0, 'hum', 2.4)] + beats('woman', 2.7, .1) + [(c('back'), 'rewind', 1.0), (c('back', .2), 'whoosh', .9), (c('year', .05), 'bell', .5), (c('year', .2), 'pop', 420), (c('team', .7), 'pop', 520), (c('team', 1.5), 'pop', 620)]
HITS += [(c('record', .1), 'ding', 1046), (c('record', .3), 'ding', 1318)] + [(c('record', .9 + .09 * i), 'ding', 1318 + 130 * i) for i in range(6)] + [(c('record', 1.8), 'splash', .5), (c('record', 2.1), 'pop', 980), (c('record', 2.3), 'pop', 1100), (c('two', .1), 'whoosh', .9), (c('two', .7), 'clang', .2), (c('two', .9), 'clang', .2), (c('anyone', .3), 'pop', 620), (c('anyone', .8), 'pop', 760), (c('anyone', 1.5), 'ding', 1568)]
HITS += [(c('search', .1 + .26 * i), 'whoosh', .22) for i in range(5)] + [(c('search', .2 + .26 * i), 'knock', .3) for i in range(5)] + [(c('search', 1.7), 'ding', 1318), (c('search', 1.85), 'ding', 1568), (c('search', 2.0), 'ding', 2093), (c('china'), 'waves', 1.4), (c('china', .2), 'ding', 880), (c('age'), 'waves', 2.2)] + [(c('age', .1 + .3 * i), 'ding', (659, 784, 880, 1046, 880, 784, 659)[i]) for i in range(7)]
HITS += [(c('hotel', .1 + .13 * i), 'click') for i in range(7)] + [(c('hotel', 1.2), 'hum', .9), (c('callback'), 'bell', .7), (c('callback', .36), 'bell', .7), (c('callback', .8), 'click'), (c('engaged', .05), 'whoosh', .8), (c('engaged', 1.0), 'ding', 1568), (c('engaged', 1.12), 'ding', 2093), (c('engaged', 1.24), 'ding', 2637)]
HITS += [(c('hospital', .2 + .9 * i), 'ding', 880) for i in range(3)] + [(c('hospital'), 'hum', 2.4)] + [(c('waves', .05 + .11 * i), 'click') for i in range(32)] + beats('waves', 3.6, .3, .95) + beats('thinking', 2.2, .1) + [(c('thinking', .2), 'ding', 1046), (c('gone', .1), 'wind', 1.1), (c('billion'), 'hum', 3.2), (c('billion', .2), 'whoosh', 1.5)] + beats('billion', 3.2, .1)
HITS += [(c('call', .1), 'click'), (c('call', .25), 'ding', 1318), (c('call', .6), 'pop', 520), (c('call', .9), 'ding', 1568), (c('cta', .1), 'pop', 620), (c('cta', 1.7), 'ding', 1568), (c('cta', 1.85), 'ding', 2093)] + [(c('cta', .25 + .5 * i), 'pop', 360 + 60 * (i % 2)) for i in range(7)]
def counter(t):
    """Years since the 1977 launch; then the record's design life."""
    L = lambda n: ('YEARS IN SPACE', f'{int(n):,}', None)
    if t < c('woman'): return L(49)
    if c('two') <= t < c('anyone'): return L(0)
    if c('gone') <= t < c('billion', .6): return L(49)
    if c('billion') <= t < c('call'): return L(min(1e9, 49 * (1e9 / 49) ** ease((t - c('billion', .6)) / 1.5)))
    return None
