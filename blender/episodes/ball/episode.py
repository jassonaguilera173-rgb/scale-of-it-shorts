"""He Threw the Ball Too Hard. His Dog Turned Around. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('head', 3.4), ('who', 1.5), ('fetch', 2.2), ('throwa', 1.1), ('backa', 1.55), ('throwb', 1.1), ('zip', 2.85), ('backb', 1.7), ('throwc', .8), ('map', 1.85), ('bus', 1.95), ('windup', 1.95), ('launch', 2.8), ('curve', 5.7), ('orbit', 2.2), ('stare', 1.9), ('turn', 2.75), ('wait', 1.65), ('catch', 1.1), ('trust', 1.7), ('cta', 3.9)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 4.98, 7.2, 9.85, 15.5, 20.05, 24.85, 32.7, 37.35, 40.1, 41.9]
BPM = 108
CHORDS = [(55, 59, 62, 67), (52, 55, 59, 64), (48, 52, 55, 60), (50, 54, 57, 62)]
QUIET = [(C['who'], C['fetch'], .2), (C['turn'] + .7, C['catch'] + .4, .25)]
TAG = (C['cta'] + .2, C['cta'] + 3.8, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(0, 'whoosh', 1.2), (.6, 'whoosh', 2.6), (1.2, 'wind', 2.2), (c('who'), 'hum', 1.4, 65), (c('who', .7), 'pop', 380), (c('fetch') - .2, 'whoosh', .5), (c('fetch', .5), 'pop', 300), (c('fetch', 1.3), 'pop', 340), (c('throwa', .48), 'whoosh', .5), (c('backa', .2), 'rattle', 1.3), (c('backa', 1.4), 'pop', 420), (c('throwb', .60), 'whoosh', .6), (c('throwb', .62), 'knock', .7), (c('zip'), 'whoosh', 1.3), (c('zip', .9), 'wind', 1.9), (c('zip', 1.5), 'whoosh', 1.3), (c('backb', .1), 'rattle', 1.1), (c('backb', 1.32), 'pop', 300)]
HITS += [(c('throwc', .30), 'boom', 1.0), (c('throwc', .28), 'whoosh', .6), (c('map', .1), 'whoosh', .9), (c('map', .95), 'knock', .7), (c('map', 1.0), 'ding', 1318), (c('bus'), 'engine', 1.9, 36), (c('bus', .7), 'pop', 260), (c('windup'), 'wind', 1.95), (c('windup', .3), 'hum', 1.7, 55), (c('windup', .8), 'whoosh', 1.3), (c('launch', .28), 'boom', 1.8), (c('launch', .28), 'zap', .3), (c('launch', .3), 'whoosh', 1.2), (c('launch', .9), 'wind', 1.8), (c('curve', .4), 'whoosh', .8), (c('curve', .9), 'hum', 4.6, 82)]
HITS += [(c('curve', 2.1 + .48 * i), 'pop', 480 - 50 * i) for i in range(5)] + [(c('orbit'), 'whoosh', 1.4), (c('orbit', .1), 'hum', 2.0, 110), (c('stare', .2), 'wind', 1.7), (c('turn', .1), 'pop', 300), (c('turn', .8), 'pop', 360), (c('turn', 1.1), 'pop', 400), (c('wait', .1), 'whoosh', 1.4)] + [(c('wait', .1 + .2 * i), 'click') for i in range(8)] + [(c('catch'), 'whoosh', .5), (c('catch', .42), 'knock', 1.1), (c('catch', .43), 'boom', .9), (c('trust', .5), 'ding', 1568), (c('cta', .8), 'knock', .5), (c('cta', 1.25), 'pop', 340), (c('cta', 2.1), 'pop', 420), (c('cta', 2.45), 'pop', 420)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; S = lambda s, x=None: ('THROW SPEED', s, x); T = lambda q: ('BALL BACK IN', f'{int(q) // 60}:{int(q) % 60:02d}', None)
    if n in ('throwa', 'backa'): return S('60 MPH')
    if n in ('throwb', 'zip', 'backb'): return S('105 MPH', 'RECORD PITCH' if n == 'zip' and u > 1.5 else None)
    if n in ('throwc', 'map', 'bus'): return S('5,000 MPH')
    if n == 'windup': return S('??? MPH')
    if n == 'launch': return S(f'{17700 * ease((u - .28) / 1.3):,.0f} MPH')
    if n in ('curve', 'orbit'): return S('17,700 MPH')
    if n == 'stare': return T(84 * 60 - int(u * 2))
    if n == 'turn': return T(84 * 60 - 4 - int(u * 2))
    if n == 'wait': return T(max(0, 84 * 60 * (1 - min(1, u / 1.6))))
    return None
