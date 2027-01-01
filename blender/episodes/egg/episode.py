"""An Exploding Egg Changed Your Kitchen Forever. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('blast', 3.8), ('today', 3.1), ('snack', 1.7), ('radar', 4.6), ('school', 2.35), ('stand', 3.75), ('melt', 2.7), ('others', 3.35), ('popcorn', 1.8), ('egg', 1.85), ('first', 3.75), ('tall', 1.6), ('weighs', 3.05), ('costs', 1.95), ('micro', 1.45), ('bonus', 2.15), ('two', .9), ('weird', 2.85), ('cta', 4.4)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 6.92, 8.64, 15.6, 22.07, 29.07, 39.43, 40.87, 43.92, 46.77]
BPM = 112
CHORDS = [(53, 57, 60, 65), (50, 57, 62, 65), (58, 62, 65, 70), (48, 55, 60, 64)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('melt'), c('melt', .9), .3)]
TAG = (c('cta', .1), c('cta', 4.3), 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'hum', 1.5), (.2, 'rattle', 1.2), (1.5, 'boom', .5), (1.5, 'splash', .5), (1.75, 'pop', 300), (c('today'), 'hum', 2.9), (c('today', .8), 'pop', 620), (c('snack'), 'rewind', .35), (c('snack', .5), 'pop', 240), (c('snack', 1.0), 'pop', 260)]
HITS += [(c('radar'), 'hum', 4.4)] + [(c('radar', .2 + .26 * i), 'click') for i in range(8)] + [(c('radar', 2.5), 'ding', 1318), (c('radar', 3.4), 'ding', 1568), (c('school', .1), 'bell', .5), (c('school', .5), 'pop', 420), (c('stand'), 'hum', 3.6), (c('stand', .95), 'whoosh', .5), (c('melt', .1), 'hum', 1.5), (c('melt', .7), 'pop', 240), (c('melt', 1.35), 'pop', 620)]
HITS += [(c('others'), 'hum', 2.0), (c('others', .5), 'pop', 380), (c('others', 1.75), 'whoosh', .4), (c('others', 2.4), 'ding', 1568)] + [(c('popcorn', .75 + .055 * i), 'pop', 520 + 90 * (i % 5)) for i in range(18)] + [(c('egg', .1), 'rattle', .9), (c('egg', 1.0), 'boom', .5), (c('egg', 1.0), 'splash', .5)]
HITS += [(c('first', .15), 'ding', 1046), (c('first', .3), 'ding', 1318), (c('first', 1.5), 'whoosh', .4)] + [(c('first', 1.6 + .13 * i), 'ding', 1568 + 130 * (i % 4)) for i in range(7)] + [(c('tall', .05), 'whoosh', .5), (c('tall', .5), 'ding', 1568), (c('weighs', .45), 'boom', .4), (c('weighs', .5), 'clang', .5), (c('weighs', .6), 'rattle', .7), (c('costs', .1), 'whoosh', .3), (c('costs', .25), 'ding', 1568), (c('costs', .35), 'ding', 2093)]
HITS += [(c('micro', .1), 'knock', .5), (c('micro', .1), 'hum', 1.0), (c('micro', .3), 'ding', 2093), (c('bonus', .5), 'pop', 520), (c('bonus', .7), 'ding', 1318), (c('two', .3), 'pop', 260), (c('two', .5), 'pop', 230), (c('weird'), 'hum', 2.6), (c('weird', 1.3), 'pop', 480), (c('weird', 2.05), 'ding', 1568), (c('cta'), 'hum', 2.8), (c('cta', 2.85), 'ding', 2093)] + [(c('cta', 2.95 + .06 * i), 'pop', 520 + 90 * (i % 5)) for i in range(20)]
def counter(t):
    """What the first one weighed; kept on screen while it is being sold."""
    if c('first', .3) <= t < c('micro'): return ('OVEN WEIGHT', f"{round(750 * ease((t - c('weighs', .45)) / .6)):,}", 'lb') if t >= c('weighs') else ('OVEN WEIGHT', '?', 'lb')
    return None
