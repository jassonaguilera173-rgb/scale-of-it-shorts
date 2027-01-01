"""Her Pet Cloud Got Too Big to Keep. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('storm', 3.0), ('drag', 3.1), ('found', 2.85), ('home', 2.2), ('named', 1.45), ('kettle', 2.05), ('kitchen', 2.2), ('house', 2.4), ('weigh', 4.35), ('air', 4.0), ('scared', 1.5), ('bolt', 3.5), ('know', 1.9), ('farm', 4.25), ('letgo', 2.2), ('cry', 2.2), ('rain', 2.45), ('cta', 3.8)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 6.2, 9.05, 14.75, 16.95, 27.7, 32.8, 34.65, 41.1, 43.3, 45.75]
BPM = 96
CHORDS = [(60, 64, 67, 72), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)]
QUIET = [(C['scared'] + .38, C['know'] + .2, .12)]
TAG = (C['cta'] + .2, C['cta'] + 3.7, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(0, 'boom', 1.8), (.18, 'zap', .4), (0, 'wind', 6.0), (0, 'waves', 6.0), (1.55, 'boom', 1.8), (1.55, 'zap', .4), (c('drag', 1.9), 'boom', 1.6), (c('found') - .25, 'whoosh', .6), (c('found', 1.5), 'pop', 320), (c('found', 2.2), 'ding', 1318), (c('home', .1), 'pop', 260), (c('home', .72), 'pop', 290), (c('home', 1.35), 'pop', 260), (c('home', 1.97), 'pop', 290), (c('named', .45), 'ding', 1568), (c('named', .5), 'pop', 380), (c('kettle'), 'wind', 2.0), (c('kettle', .4), 'whoosh', 1.3), (c('kettle', 1.55), 'pop', 200)]
HITS += [(c('kitchen'), 'splash', .9), (c('kitchen'), 'waves', 2.2), (c('kitchen'), 'rattle', 2.1), (c('house', .1), 'whoosh', 1.8), (c('house', 1.8), 'boom', .9)] + [(c('weigh', .5 + .30 * i), 'knock', .5) for i in range(7)] + [(c('weigh', 2.9), 'ding', 1046), (c('air', .15), 'whoosh', .5), (c('air', .6), 'boom', 1.2), (c('air', 1.3), 'whoosh', 1.4), (c('air', 2.2), 'ding', 1318)]
HITS += [(c('scared', .38), 'clang', .6), (c('scared', .38), 'pop', 620), (c('scared', .6), 'hum', .9, 55), (c('bolt'), 'waves', 3.5), (c('bolt', .40), 'zap', .6), (c('bolt', .40), 'boom', 1.8), (c('bolt', .42), 'clang', .8), (c('bolt', 2.35), 'boom', 1.8), (c('bolt', 2.35), 'zap', .4), (c('know'), 'waves', 1.9), (c('farm'), 'wind', 4.2), (c('letgo', .75), 'whoosh', 1.2), (c('letgo', 1.5), 'ding', 1568), (c('cry'), 'splash', 1.1), (c('cry'), 'waves', 4.6), (c('cry', .2), 'whoosh', 1.6), (c('rain', .3), 'ding', 1046), (c('rain', .6), 'ding', 1318), (c('cta', .7), 'whoosh', .6), (c('cta', 1.35), 'pop', 420), (c('cta', 1.75), 'pop', 520), (c('cta', 2.4), 'ding', 1568)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; Y = lambda s, x=None: ('CLOUD SIZE', s, x)
    if n == 'found': return Y('1 FOOT')
    if n in ('home', 'named'): return Y('2 FEET')
    if n == 'kettle': return Y(f'{2 + 1.4 * ease((u - .35) / 1.3):.1f} FEET')
    if n == 'kitchen': return Y('9 FEET')
    if n == 'house': return Y(f'{13 + 42 * ease(u / 1.9):.0f} FEET')
    if n == 'weigh': return Y(f'{55 + 3225 * ease(u / 1.3):,.0f} FEET', None if u < 2.5 else '500 TONS = 100 ELEPHANTS')
    if n in ('air', 'farm', 'storm', 'drag'): return Y('3,280 FEET')
    return None
