"""The Case of the Missing Bones. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('door', 2.3), ('walkin', 2.25), ('tuesday', 2.85), ('born', 2.5), ('doctor', 3.1), ('robbed', 1.6), ('marrow', 1.3), ('case', 1.25), ('dog', 1.35), ('bone', 1.9), ('clean', 1.65), ('lean', 1.65), ('cracks', 1.5), ('baby', 2.5), ('closed', 2.55), ('see', 1.45), ('nobody', 2.15), ('team', 1.25), ('grow', 2.3), ('bigger', 1.7), ('thief', 2.2), ('every', .7), ('bill', 1.8), ('arm', 1.35), ('cta', 3.35)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 4.60, 7.45, 14.65, 17.15, 22.05, 30.25, 31.75, 39.10, 42.00, 45.15]
BPM = 92
CHORDS = [(45, 52, 55, 60), (43, 50, 55, 59), (41, 48, 52, 57), (40, 47, 50, 56)]
QUIET = [(C['door'], C['walkin'], .5), (C['lean'], C['baby'], .4), (C['see'], C['nobody'], .4)]
TAG = (C['cta'] + .1, C['cta'] + 3.2, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(.0, 'rattle', .7), (.15, 'knock', .9), (.45, 'knock', .7), (.75, 'whoosh', .35), (1.05, 'clang'), (1.15, 'rattle', .6), (1.4, 'ding', 880)] + [(c('walkin', .05 + .225 * i), 'knock', .45) for i in range(7)] + [(c('walkin', .1 + .225 * i), 'click') for i in range(7)] + [(c('walkin', 1.55), 'pop', 420), (c('walkin', 2.0), 'knock', .5), (c('walkin', 2.15), 'click')]
HITS += [(c('tuesday', .0), 'rewind', .5), (c('tuesday', .1), 'hum', 2.6, 50)] + [(c('tuesday', .78 + .32 * i), 'whoosh', .15) for i in range(4)] + [(c('tuesday', 2.15), 'ding', 880), (c('born', .0), 'ding', 2093), (c('born', .2), 'ding', 2349)] + [(c('born', .1 + .21 * i), 'rattle', .10) for i in range(11)]
HITS += [(c('doctor', .0), 'hum', 3.0, 60)] + [(c('doctor', .27 + .28 * i), 'ding', 1200 + 90 * i) for i in range(8)] + [(c('doctor', 2.5), 'bell'), (c('robbed', .12), 'whoosh', .25), (c('robbed', .34), 'pop', 300), (c('robbed', .38), 'whoosh', .5), (c('robbed', 1.0), 'rattle', .5)]
HITS += [(c('marrow', .0), 'whoosh', .3), (c('marrow', .6), 'ding', 784), (c('marrow', .62), 'click'), (c('case', .0), 'whoosh', .2), (c('case', .15), 'knock', .5), (c('case', .63), 'boom', .8), (c('case', .64), 'knock', 1.0)]
HITS += [(c('dog', .0), 'clang'), (c('dog', .1), 'hum', 1.2, 70), (c('dog', .9), 'pop', 200), (c('bone', .2), 'pop', 520), (c('bone', .35), 'ding', 1568), (c('bone', .7), 'whoosh', .3), (c('bone', 1.3), 'click'), (c('clean', .1), 'whoosh', .2), (c('clean', .8), 'boom', .6), (c('clean', .82), 'ding', 2093)] + [(c('clean', .9 + .16 * i), 'knock', .25) for i in range(4)]
HITS += [(c('lean', .0), 'hum', 1.6, 45), (c('lean', .3), 'knock', .5), (c('lean', .8), 'rattle', .7)] + [(c('cracks', .28 + .11 * i), 'click') for i in range(7)] + [(c('cracks', .3), 'knock', .7), (c('cracks', .6), 'zap', .2), (c('cracks', 1.05), 'pop', 200)]
HITS += [(c('baby', .0), 'rewind', .3), (c('baby', .15), 'ding', 1568), (c('baby', 1.3), 'pop', 520), (c('baby', 1.4), 'pop', 600), (c('baby', 1.5), 'pop', 680)] + [(c('closed', .48 + .17 * i), 'click') for i in range(7)] + [(c('closed', .5 + .17 * i), 'pop', 300 + 50 * i) for i in range(7)] + [(c('closed', 1.78), 'ding', 2093), (c('closed', 1.79), 'boom', .5)]
HITS += [(c('see', .15), 'whoosh', .25), (c('see', .62), 'pop', 160), (c('see', .86), 'ding', 1760), (c('see', .88), 'bell'), (c('nobody', .0), 'clang'), (c('nobody', .5), 'rattle', .3)] + [(c('nobody', 1.05 + .12 * i), 'whoosh', .12) for i in range(3)] + [(c('nobody', 1.3 + .12 * i), 'pop', 400 + 90 * i) for i in range(3)]
HITS += [(c('team', .42), 'knock', 1.0), (c('team', .44), 'ding', 2093), (c('team', .1), 'pop', 360), (c('team', .84), 'pop', 420), (c('grow', .5), 'whoosh', .4), (c('grow', .97), 'pop', 240), (c('grow', .98), 'ding', 1568), (c('grow', 1.05), 'whoosh', .8), (c('grow', 1.9), 'ding', 2093)] + [(c('bigger', .05 + .26 * i), 'pop', 200 + 30 * i) for i in range(6)] + [(c('bigger', .1), 'bell'), (c('bigger', .8), 'ding', 2349)]
HITS += [(c('thief', .14 + .36 * i), 'pop', 620 - 90 * i) for i in range(5)] + [(c('thief', .22 + .36 * i), 'click') for i in range(5)] + [(c('thief', 1.6), 'ding', 1568), (c('every', .0), 'whoosh', .15), (c('every', .15), 'zap', .2), (c('bill', .15), 'whoosh', .3), (c('bill', .45), 'ding', 1976), (c('bill', .5), 'rattle', .15), (c('arm', .05), 'pop', 300), (c('arm', .3), 'pop', 240)] + [(c('arm', .35 * i + .02), 'knock', .5) for i in range(4)]
HITS += [(c('cta', .0), 'whoosh', .2), (c('cta', .1), 'ding', 1568), (c('cta', 1.28), 'boom', .8), (c('cta', 1.30), 'knock', 1.0), (c('cta', 1.5), 'bell')] + [(c('cta', 1.6 + .2 * i), 'knock', .2) for i in range(7)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; L = 'BONES'
    if n in ('door', 'walkin'): return ('BONES MISSING', '94', '')
    if n == 'tuesday': return None
    if n == 'born': return (L, 'ABOUT 300', 'AT BIRTH')
    if n == 'doctor': return (L, '%d' % (206 * ease((u - .2) / 2.2)), 'THIS MORNING')
    if n in ('robbed', 'marrow', 'case'): return ('BONES MISSING', '94', '')
    if n in ('dog', 'bone', 'clean'): return ('BONES FOUND', '0', '')
    if n in ('lean', 'cracks'): return None
    if n in ('baby', 'closed'): return None
    if n == 'see': return ('BONES STOLEN', '0', '')
    if n in ('nobody',): return ('BONES STOLEN', '0', '')
    if n in ('team', 'grow', 'bigger'): return (L, '%d' % (300 - 94 * ease((t - C['team'] - .4) / 4.2)), '')
    if n == 'thief': return (L, '206', '') if u > 1.5 else (L, '%d' % (300 - 94 * ease(u / 1.5)), '')
    return None
