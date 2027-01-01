"""80 Soldiers Went to War. 81 Came Back. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('return', 3.0), ('again', 2.2), ('tiny', 1.65), ('sends', 2.15), ('pass', 2.65), ('freeze', 1.1), ('guns', 1.35), ('enemy', 1.75), ('view', 2.55), ('home', 2.0), ('town', 1.7), ('count', 2.4), ('extra', 1.0), ('legend', 3.0), ('friend', 1.0), ('austrian', 1.65), ('italian', 2.15), ('argue', 1.9), ('hats', 2.0), ('farm', 2.3), ('never', 1.6), ('score', 2.3), ('plus', .85), ('cta', 4.35)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 5.25, 11.75, 18.50, 24.55, 25.60, 35.30, 41.20, 44.30]
BPM = 116
CHORDS = [(43, 50, 55, 59), (48, 55, 60, 64), (50, 57, 62, 66), (43, 50, 55, 59)]
QUIET = [(C['enemy'] + .2, C['view'], .25), (C['extra'], C['legend'], .2), (C['never'], C['score'], .5)]
TAG = (C['cta'] + .1, C['cta'] + 4.15, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
steps = lambda n, d, v=.45: [(c(n, .26 * i), 'knock', v) for i in range(int(d / .26))]
HITS = [(.02, 'bell')] + steps('return', 3.0, .6) + steps('again', 2.2) + [(c('again', 1.0), 'pop', 360), (c('again', 1.1), 'whoosh', .25), (c('tiny', .05), 'whoosh', .4), (c('tiny', .4), 'pop', 320), (c('tiny', .7), 'ding', 1568)] + steps('sends', 2.15, .5) + [(c('sends', .1), 'bell'), (c('pass', .05), 'wind', 2.5), (c('pass', .1), 'whoosh', .5)]
HITS += [(c('freeze', .02), 'wind', 1.0), (c('freeze', .1), 'rattle', .9), (c('guns', .05), 'wind', 1.2), (c('guns', .25), 'click'), (c('guns', .45), 'click'), (c('guns', .8), 'click'), (c('guns', 1.05), 'pop', 170), (c('enemy', .05), 'wind', 1.6), (c('enemy', .25), 'whoosh', .4), (c('enemy', .9), 'pop', 420), (c('enemy', 1.2), 'pop', 480), (c('view', .05), 'bell'), (c('view', .5), 'whoosh', .6), (c('view', 1.2), 'pop', 260)]
HITS += steps('home', 2.0, .55) + [(c('town', .0), 'bell'), (c('town', .1), 'whoosh', .4), (c('town', .5), 'bell'), (c('town', 1.0), 'bell')] + [(c('count', x), 'pop', 300 + 50 * i) for i, x in enumerate((.15, .60, 1.14, 1.82))] + [(c('count', 1.84), 'ding', 1568), (c('extra', .0), 'pop', 560), (c('extra', .02), 'ding', 2093), (c('extra', .2), 'whoosh', .25)]
HITS += [(c('legend', .1), 'rattle', .4), (c('legend', .15), 'whoosh', .4), (c('legend', .65), 'pop', 260), (c('legend', 1.7), 'ding', 1568), (c('legend', 1.8), 'bell'), (c('friend', .05), 'pop', 300), (c('friend', .15), 'ding', 1318), (c('austrian', .15), 'knock', 1.1), (c('austrian', .55), 'click'), (c('austrian', .55), 'pop', 260), (c('italian', .15), 'knock', 1.1), (c('italian', .75), 'whoosh', .4), (c('italian', 1.25), 'pop', 340), (c('italian', 1.3), 'rattle', .4)]
HITS += [(c('argue', .1 + .35 * i), 'pop', (200, 250)[i % 2]) for i in range(5)] + [(c('hats', .88), 'knock', .7), (c('hats', .9), 'pop', 220), (c('hats', 1.5), 'whoosh', .2)] + [(c('farm', .2 + .52 * i), 'knock', .6) for i in range(4)] + [(c('never', .1 * i), 'pop', 300 + 45 * i) for i in range(6)] + [(c('never', .8), 'ding', 2093)]
HITS += [(c('score', .4), 'boom', .8), (c('score', .4), 'knock', 1), (c('score', .9), 'boom', .8), (c('score', .92), 'bell'), (c('score', 1.2), 'whoosh', .3), (c('plus', .03), 'pop', 480), (c('plus', .05), 'ding', 2093), (c('plus', .08), 'bell'), (c('cta', .45), 'click'), (c('cta', .47), 'ding', 1568), (c('cta', 1.35), 'whoosh', .3), (c('cta', 1.7), 'knock', .6), (c('cta', 1.95), 'pop', 420), (c('cta', 2.9), 'whoosh', .2)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]
    if n == 'return': return ('SOLDIERS', '80', None)
    if n == 'again': return ('SOLDIERS', '81?' if u > 1.1 else '80', None)
    if n in ('sends', 'pass', 'view'): return ('SOLDIERS', str(int(round(80 * ease(u / 1.1)))) if n == 'sends' else '80', None)
    if n in ('freeze', 'guns', 'enemy'): return ('ENEMIES SEEN', '0', None)
    if n in ('home', 'friend', 'farm'): return ('SOLDIERS', '81', None)
    if n == 'never': return ('SOLDIERS', '0', None)
    return None
