"""The Night the Sun Powered the Telegraph. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('camp', 3.55), ('glow', 2.45), ('spot', 3.55), ('blast', 4.35), ('race', 4.1), ('cuba', 3.65), ('office', 4.05), ('poles', 1.3), ('shock', 1.75), ('two', 3.9), ('unplug', 1.65), ('talk', 2.5), ('power', 1.8), ('dark', 3.5), ('phone', 4.0), ('cta', 3.9)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 6.06, 9.62, 18.08, 21.75, 28.83, 34.41, 38.69, 42.19, 46.27]
BPM = 92
CHORDS = [(50, 57, 62, 65), (53, 57, 60, 65), (48, 55, 60, 64), (55, 58, 62, 67)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('spot'), c('blast', .3), .3), (c('unplug'), c('talk'), .1)]
TAG = (c('cta', .3), c('cta', 3.8), 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'boom', .0), (.05, 'rattle', 1.2), (.1, 'wind', 3.0), (1.1, 'pop', 300), (2.1, 'pop', 340), (c('glow'), 'whoosh', .8), (c('glow', .5), 'ding', 1046), (c('spot'), 'rewind', .35), (c('spot', .4), 'hum', 3.0, 62), (c('spot', 2.4), 'whoosh', 1.0), (c('blast', .33), 'boom', .0), (c('blast', .36), 'whoosh', 2.2), (c('blast', .4), 'hum', 3.6, 55), (c('race'), 'whoosh', 2.4), (c('race', 2.2), 'boom', .0), (c('race', 2.3), 'ding', 1568), (c('race', 2.5), 'ding', 2093), (c('cuba'), 'waves', 3.5), (c('cuba', .4), 'ding', 1318)]
HITS += [(c('office', .1 + .11 * i), 'click') for i in range(30) if (i * 7) % 5 != 2] + [(c('office', .5), 'pop', 520), (c('office', .55), 'whoosh', 1.0)] + [(c('poles', .02 + .16 * i), 'rattle', .12) for i in range(7)] + [(c('poles'), 'hum', 1.25, 120), (c('shock', .2), 'pop', 700), (c('shock', .22), 'rattle', .6), (c('shock', .22), 'hum', .62, 140), (c('shock', 1.1), 'pop', 260)]
HITS += [(c('two', 1.66), 'ding', 1760), (c('two', 1.8), 'ding', 2349)] + [(c('two', 2.0 + .13 * i), 'click') for i in range(13) if i % 4 != 3] + [(c('unplug', .5), 'pop', 420), (c('unplug', .52), 'click'), (c('talk'), 'ding', 1046), (c('talk', .15), 'ding', 1318), (c('talk', .3), 'ding', 1568)] + [(c('talk', .3 + .12 * i), 'click') for i in range(17) if (i * 3) % 7 != 2] + [(c('power'), 'whoosh', 1.4), (c('power', .1), 'hum', 1.6, 110), (c('power', .2), 'ding', 2093)]
HITS += [(c('dark'), 'hum', 1.0, 98), (c('dark', 1.05), 'whoosh', 1.6)] + [(c('dark', 1.15 + .2 * i), 'pop', 320 - 24 * i) for i in range(7)] + [(c('phone', .5 + .5 * i), 'ding', (1046, 1174, 1318, 1568, 2093)[i]) for i in range(5)] + [(c('phone', 2.95), 'pop', 520), (c('cta'), 'rattle', 1.0), (c('cta', 1.1), 'click'), (c('cta', 2.5), 'pop', 380)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; H = lambda h: ('HOURS SINCE THE ERUPTION', f'{h:.1f}', None); M = lambda m: ('MINUTES WITHOUT BATTERIES', f'{m:.0f}', None)
    if n in ('camp', 'glow'): return H(17.6)
    if n == 'spot': return None
    if n == 'blast': return H(3.0 * ease((u - .35) / 4)) if u > .35 else None
    if n == 'race': return H(3.0 + 14.6 * min(1, u / 2.4))
    if n in ('cuba', 'office', 'poles', 'shock'): return H(17.6)
    if n == 'unplug': return M(0) if u > .6 else None
    if n == 'talk': return M(85 * min(1, u / 2.5))
    if n == 'power': return M(85 + 35 * min(1, u / 1.3))
    return None
