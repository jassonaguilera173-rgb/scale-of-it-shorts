"""The Robot Vacuum That Cleaned the Whole Planet. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('planet', 3.95), ('behind', 2.45), ('cookie', 2.25), ('crumbs', 1.9), ('press', 1.15), ('door', 1.8), ('kitchen', 2.1), ('street', 1.1), ('state', 1.1), ('sahara', 1.7), ('wind', 3.0), ('plume', 5.5), ('amazon', 2.5), ('letgo', 1.75), ('years', 1.95), ('done', 1.35), ('tink', 2.45), ('space', 4.75), ('look', 2.35), ('zero', 2.05), ('never', 2.2), ('cta', 4.3)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 6.48, 8.74, 13.61, 17.85, 25.73, 32.34, 35.62, 42.8, 47.21, 49.42]
BPM = 104
CHORDS = [(53, 57, 60, 64), (48, 55, 60, 64), (57, 60, 64, 69), (55, 59, 62, 67)]
QUIET = [(C['behind'] + 1.3, C['cookie'], .15), (C['tink'] + .55, C['space'] + .6, .0), (C['look'], C['never'], .35)]
TAG = (C['cta'] + .3, C['cta'] + 4.2, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(0, 'boom', .0), (.05, 'hum', 3.8, 110), (.9, 'whoosh', 1.0), (c('behind'), 'hum', 1.35, 110), (c('behind', 1.35), 'ding', 2093), (c('behind', 1.45), 'pop', 420), (c('cookie'), 'rewind', .35), (c('cookie', .42), 'knock', .5), (c('cookie', .45), 'rattle', .9), (c('cookie', 1.35), 'pop', 520), (c('crumbs', .2), 'rattle', 1.5)]
HITS += [(c('press', .30), 'click'), (c('press', .36), 'ding', 1046), (c('press', .48), 'ding', 1568), (c('door', .1), 'whoosh', .7), (c('door', .7), 'hum', 1.1, 110), (c('kitchen'), 'hum', 2.0, 123), (c('kitchen', .1), 'rattle', 1.9), (c('street'), 'whoosh', .5), (c('street'), 'hum', 1.1, 139), (c('state'), 'whoosh', .6), (c('state'), 'hum', 1.1, 165), (c('sahara', .6), 'pop', 300), (c('sahara', .1), 'wind', 1.6), (c('wind'), 'wind', 3.0), (c('wind'), 'wind', 3.0), (c('wind', .1), 'whoosh', 1.4)]
HITS += [(c('plume'), 'whoosh', .8), (c('plume', .3), 'wind', 5.0), (c('plume', 3.9), 'ding', 880), (c('amazon', .1), 'waves', 2.4)] + [(c('amazon', .3 + .22 * i), 'pop', 300 + 40 * i) for i in range(8)] + [(c('letgo', .45), 'whoosh', .9), (c('letgo', 1.15), 'ding', 1318), (c('years'), 'whoosh', 1.0), (c('years', .9), 'whoosh', 1.0), (c('years'), 'hum', 1.9, 185), (c('done', .1), 'ding', 1046), (c('done', .3), 'ding', 1318), (c('done', .54), 'ding', 1568), (c('done', .97), 'pop', 420)]
HITS += [(c('tink', .68), 'ding', 2093), (c('tink', .96), 'ding', 2349), (c('tink', .8), 'pop', 380), (c('space'), 'whoosh', 1.0)] + [(c('space', .4 + .38 * i), 'ding', (1568, 2093, 1760, 2349, 1976)[i % 5]) for i in range(11)] + [(c('look', .5), 'hum', 1.0, 82), (c('zero', .82), 'click'), (c('zero', .84), 'pop', 180), (c('zero', 1.62), 'click'), (c('never'), 'hum', 2.1, 110), (c('cta', 2.1), 'ding', 2093), (c('cta', 2.2), 'pop', 440), (c('cta', 3.15), 'ding', 1318)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; Y = lambda s: ('CLEANED', s, None)
    if n in ('planet', 'behind'): return Y('99.9%')
    if n in ('crumbs', 'press', 'door'): return Y('0%')
    if n == 'kitchen': return Y('0.00000000001%')
    if n == 'street': return Y('0.00000001%')
    if n == 'state': return Y('0.1%')
    if n == 'sahara': return Y('31%')
    if n == 'wind': return Y('31%')
    if n in ('amazon', 'letgo'): return Y('38%')
    if n == 'years': return Y(f'{38 + 62 * ease(u / 1.85):.0f}%')
    if n == 'done': return Y('100%')
    if n == 'tink': return Y('100%' if u < .68 else '99.9%')
    if n == 'space': return Y(f'{99.9 * (1 - ease((u - .8) / 3.6)):.1f}%')
    if n in ('look', 'zero', 'never'): return Y('0%')
    return None
