"""Her Hair Grew a Mile. Then It Saved the Town. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hook', 2.95), ('hold', 1.15), ('cut', 2.65), ('wish', 2.15), ('year', 2.45), ('minute', 2.8), ('door', 1.65), ('block', 2.1), ('mile', 2.45), ('laugh', 1.65), ('storm', 3.25), ('side', 2.6), ('apple', 3.6), ('strands', 2.15), ('tons', 1.8), ('throw', 3.0), ('cross', 1.65), ('moral', 3.5), ('cta', 3.9)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 4.12, 6.76, 14.17, 22.01, 27.9, 35.42, 38.49, 40.06, 43.6]
BPM = 106
CHORDS = [(55, 59, 62, 67), (52, 55, 59, 64), (48, 55, 60, 64), (50, 57, 62, 66)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('side'), c('apple'), .4)]
TAG = (c('cta', .3), c('cta', 3.8), 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'boom', .0), (.05, 'waves', 4.0), (.4, 'whoosh', .8), (c('hold'), 'hum', 1.1, 92), (c('hold', .56), 'ding', 1568), (c('cut'), 'rewind', .35)] + [(c('cut', .35 + .17 * i), 'click') for i in range(8)] + [(c('cut', 1.75), 'pop', 200), (c('wish', .25), 'whoosh', .9), (c('wish', .9), 'ding', 2093), (c('wish', 1.1), 'ding', 2637)] + [(c('year', .35 + .14 * i), 'click') for i in range(12)] + [(c('minute', .15), 'whoosh', 2.0), (c('minute', .5), 'pop', 420), (c('minute', .3), 'hum', 2.4, 130)]
HITS += [(c('door'), 'whoosh', 1.4), (c('door', .1), 'knock', .5), (c('block'), 'whoosh', 1.8), (c('block', 1.9), 'pop', 360), (c('mile'), 'whoosh', 2.2), (c('mile', 2.0), 'ding', 1046)] + [(c('laugh', .1 + .2 * i), 'pop', 430 + 60 * (i % 3)) for i in range(7)] + [(c('storm'), 'wind', 3.2), (c('storm', .28), 'boom', .0), (c('storm', .9), 'rattle', 1.4), (c('storm', 1.1), 'knock', .9), (c('storm', 1.55), 'boom', .0), (c('storm', 1.7), 'splash', 1.3), (c('side'), 'wind', 2.5), (c('side', 1.55), 'ding', 1318)]
HITS += [(c('apple', .68), 'pop', 300), (c('apple', 1.5), 'ding', 1568), (c('strands', .15), 'whoosh', 1.4), (c('strands', 1.45), 'ding', 1046), (c('tons', .35), 'boom', .0), (c('tons', .36), 'knock', 1.0), (c('throw', .05), 'whoosh', .6), (c('throw', .65), 'whoosh', .6), (c('throw', 1.25), 'whoosh', 1.1), (c('throw', 2.35), 'knock', .9), (c('throw', 2.4), 'ding', 1568), (c('cross'), 'whoosh', 1.5), (c('cross', .2), 'waves', 1.4)]
HITS += [(c('moral', .1), 'ding', 1046), (c('moral', .25), 'ding', 1318), (c('moral', .4), 'ding', 1568), (c('moral', .6), 'pop', 520), (c('cta'), 'whoosh', 1.1), (c('cta', 1.25), 'whoosh', 1.1), (c('cta', 2.5), 'whoosh', 1.1)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; H = lambda f: ('HAIR LENGTH', f'{f:,.1f} FT' if f < 10 else f'{f:,.0f} FT', None)
    if n in ('hook', 'hold'): return H(4700)
    if n == 'cut': return H(.3)
    if n == 'wish': return H(.3)
    if n == 'year': return H(.5 + .5 * ease((u - .3) / 1.7))
    if n == 'minute': return H(1 + 9 * ease((u - .15) / 2.6))
    if n == 'door': return H(10 + 170 * ease(u / 1.5))
    if n == 'block': return H(180 + 3100 * ease(u / 1.9))
    if n == 'mile': return H(3280 + 1420 * ease(u / 2.1))
    if n in ('laugh', 'storm', 'side', 'throw', 'cross'): return H(4700)
    return None
