"""In 1835, a Newspaper Found Bat People on the Moon. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('swoop', 2.65), ('hello', 1.95), ('date', 2.35), ('street', 2.45), ('press', 1.85), ('scope', 3.35), ('peek', 1.25), ('bison', 1.55), ('uni', 1.75), ('beaver', 2.15), ('wings', 3.8), ('six', 1.25), ('readers', 2.65), ('see', 1.95), ('sorry', .75), ('beam', 1.55), ('burn', 2.1), ('admit', 2.25), ('flat', 2.2), ('funny', 2.7), ('ask', 1.9), ('hide', 1.65), ('share', 2.0), ('cta', 4.95)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 4.61, 6.94, 15.86, 25.14, 29.04, 35.32, 39.82, 46.06, 48.09]
BPM = 116
CHORDS = [(48, 55, 60, 64), (53, 57, 60, 65), (45, 52, 57, 60), (43, 50, 55, 59)]
QUIET = [(C['beaver'] + 1.8, C['wings'] + 1.4, .35), (C['sorry'], C['beam'], .4), (C['admit'], C['flat'] + .6, .4)]
TAG = (C['cta'] + .1, C['cta'] + 4.8, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(.0, 'whoosh', .6), (.3, 'whoosh', .5), (.6, 'whoosh', .5), (.05, 'bell'), (1.9, 'ding', 1568)] + [(.25 + .48 * i, 'pop', 120) for i in range(5)] + [(c('hello', .1), 'ding', 2093), (c('hello', .5), 'pop', 420), (c('hello', 1.2), 'pop', 480)]
HITS += [(c('date', .0), 'rewind', .5), (c('date', .3), 'whoosh', .2), (c('date', .75), 'whoosh', .35), (c('date', 1.2), 'ding', 1760), (c('date', 1.22), 'pop', 520), (c('street', .0), 'bell'), (c('street', .7), 'bell')] + [(c('street', .1 + .22 * i), 'knock', .3) for i in range(10)]
HITS += [(c('press', .0 + .4545 * i), 'boom', .25) for i in range(1, 4)] + [(c('press', .07), 'boom', .25)] + [(c('press', .2 + .4545 * i), 'rattle', .15) for i in range(4)] + [(c('press', .3 + .31 * i), 'whoosh', .15) for i in range(5)]
HITS += [(c('scope', .1), 'hum', 2.2, 48), (c('scope', .2), 'rattle', .6), (c('scope', 1.0), 'rattle', .6), (c('scope', 2.15), 'boom', .8), (c('scope', 2.5), 'ding', 1568), (c('scope', .0), 'wind', 3.2), (c('peek', .1), 'whoosh', .25), (c('peek', .42), 'pop', 300), (c('peek', .8), 'pop', 360)]
HITS += [(c('bison', .08 + .17 * i), 'knock', .7) for i in range(8)] + [(c('bison', .0), 'hum', 1.5, 42), (c('uni', .1), 'ding', 2093), (c('uni', .55), 'whoosh', .25), (c('uni', .76), 'ding', 2637), (c('uni', .8), 'bell'), (c('uni', 1.55), 'knock', .6)] + [(c('beaver', .1 + .26 * i), 'pop', 150 + 20 * (i % 2)) for i in range(8)]
HITS += [(c('wings', .0), 'whoosh', 1.0), (c('wings', .2), 'hum', 1.3, 40), (c('wings', 1.1), 'knock', .7), (c('wings', 1.45), 'whoosh', .3), (c('wings', 1.55), 'boom', 1.0), (c('wings', 1.6), 'ding', 1568), (c('wings', 2.1), 'whoosh', .5), (c('wings', 2.3), 'whoosh', .5), (c('wings', 3.0), 'pop', 460)]
HITS += [(c('six', .16 + .16 * i), 'knock', .9) for i in range(6)] + [(c('six', .17 + .16 * i), 'pop', 300 + 50 * i) for i in range(6)] + [(c('readers', .0), 'rattle', .3)] + [(c('readers', .75 + .14 * i), 'whoosh', .12) for i in range(5)] + [(c('readers', 1.0), 'ding', 1760), (c('readers', 1.5), 'pop', 360), (c('readers', 1.7), 'pop', 430)]
HITS += [(c('see', .05), 'bell'), (c('see', .38), 'pop', 520), (c('see', 1.0), 'rattle', .5), (c('sorry', .05), 'whoosh', .2), (c('sorry', .3), 'pop', 150), (c('beam', .15), 'whoosh', .3), (c('beam', .45), 'zap', .5), (c('beam', .6), 'zap', .7), (c('beam', .65), 'pop', 200), (c('burn', .0), 'boom', .9), (c('burn', .1), 'wind', 1.9), (c('burn', .6), 'splash', .6), (c('burn', 1.0), 'whoosh', .5), (c('burn', 1.65), 'boom', .8), (c('burn', 1.66), 'clang')]
HITS += [(c('admit', .1), 'crickets', 1.9), (c('admit', .6), 'rattle', .15), (c('admit', 1.0), 'pop', 240), (c('admit', 1.45), 'pop', 220), (c('flat', .45), 'whoosh', .45), (c('flat', .90), 'boom', 1.0), (c('flat', .92), 'clang'), (c('flat', 1.35), 'pop', 160), (c('flat', 1.7), 'ding', 880)]
HITS += [(c('funny', .2), 'rattle', .15)] + [(c('funny', .95 + .26 * i), 'pop', 420 + 60 * (i % 2)) for i in range(6)] + [(c('ask', .15 + .26 * i), 'pop', 520 + 50 * i) for i in range(5)] + [(c('ask', .2), 'rattle', .9), (c('hide', .0), 'whoosh', .25), (c('hide', .2), 'clang'), (c('hide', .55), 'whoosh', .2), (c('hide', .86), 'pop', 560), (c('hide', 1.1), 'crickets', .5)]
HITS += [(c('share', .1), 'hum', .8, 60), (c('share', .5), 'pop', 240), (c('share', .85), 'whoosh', .3), (c('share', 1.15), 'boom', .5), (c('share', 1.18), 'ding', 2093), (c('share', 1.2), 'bell'), (c('cta', .0), 'whoosh', .3), (c('cta', .1), 'ding', 1568), (c('cta', 2.7), 'pop', 260), (c('cta', 3.9), 'pop', 320), (c('cta', 4.05), 'ding', 1976), (c('cta', 4.1), 'whoosh', .4)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; A = 'ARTICLE'
    if n in ('swoop', 'hello'): return (A, '4 OF 6', '')
    if n == 'date': return None
    if n in ('street', 'press', 'scope', 'peek'): return (A, '1 OF 6', '')
    if n in ('bison', 'uni'): return (A, '2 OF 6', '')
    if n == 'beaver': return (A, '3 OF 6', '')
    if n == 'wings': return (A, '4 OF 6', '') if u > 1.45 else (A, '3 OF 6', '')
    if n == 'six': return ('ARTICLES', '%d' % max(1, min(6, 1 + int((u - .1) / .16))), '')
    if n in ('readers', 'see', 'sorry', 'beam', 'burn'): return ('ARTICLES', '6', '')
    if n in ('admit', 'flat'): return ('TRUE ARTICLES', '0', '') if n == 'flat' and u > .9 else ('ARTICLES', '6', '')
    return None
