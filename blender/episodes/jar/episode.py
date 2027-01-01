"""He Asked Everyone on Earth for One Second. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hold', 4.15), ('crack', 1.85), ('want', 1.6), ('late', 1.95), ('ask', 3.0), ('missit', 1.75), ('yes', 3.2), ('full', 1.85), ('piano', 1.25), ('talk', 1.45), ('books', 1.6), ('gone', 3.05), ('smash', 1.45), ('home', 1.65), ('bus', 1.9), ('goal', 1.8), ('dad', 3.6), ('school', 3.5), ('you', 2.2), ('cta', 4.7)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 6.02, 7.65, 14.35, 17.53, 19.37, 23.68, 26.74, 29.83, 37.12, 40.64, 42.85]
BPM = 104
CHORDS = [(48, 55, 60, 64), (45, 52, 57, 60), (53, 57, 60, 65), (43, 50, 55, 59)]
QUIET = [(C['gone'], C['smash'] + .5, .18), (C['hold'] + 3.9, C['want'], .4)]
TAG = (C['cta'] + .15, C['cta'] + 4.5, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(0, 'hum', 4.1, 72), (0, 'rattle', 2.6), (.1, 'ding', 1318), (2.2, 'click'), (3.1, 'click'), (c('crack', .1), 'knock', .7), (c('crack', .6), 'knock', .8), (c('crack', 1.05), 'knock', .9), (c('crack', 1.5), 'knock', 1.0)] + [(c('crack', x + .02), 'click') for x in (.1, .6, 1.05, 1.5)] + [(c('crack'), 'hum', 1.8, 96), (c('want', .2), 'pop', 440)] + [(c('want', .1 + .5 * i), 'click') for i in range(3)]
HITS += [(c('late'), 'engine', 1.9, 38), (c('late', .1), 'whoosh', 1.0)] + [(c('late', .1 + .19 * i), 'knock', .25) for i in range(9)] + [(c('ask'), 'whoosh', 1.0), (c('ask', .1), 'zap', .5)] + [(c('ask', .2 + .66 * i), 'whoosh', .7) for i in range(4)] + [(c('missit', .1), 'pop', 320), (c('missit', .9), 'ding', 1568), (c('missit', 1.5), 'ding', 2093)]
HITS += [(c('yes'), 'whoosh', 3.0), (c('yes', .1), 'hum', 3.1, 110)] + [(c('yes', .3 + .21 * i), 'ding', (1046, 1318, 1568, 2093)[i % 4]) for i in range(13)] + [(c('full', .45), 'knock', .7), (c('full', .5), 'rattle', .5), (c('full', .9), 'ding', 1318)] + [(c('piano', .08 + .10 * i), 'ding', (523, 659, 784, 1046, 880, 698)[i % 6]) for i in range(11)] + [(c('talk', .05 + .15 * i), 'pop', 280 + 40 * i) for i in range(7)] + [(c('books', .2 * i), 'whoosh', .35) for i in range(7)] + [(c('books', .45 + .3 * i), 'knock', .4) for i in range(4)]
HITS += [(c('gone'), 'wind', 3.0), (c('gone', .2), 'wind', 2.6), (c('smash'), 'whoosh', .5), (c('smash', .56), 'boom', 1.8), (c('smash', .56), 'rattle', .9), (c('smash', .57), 'ding', 1568), (c('smash', .65), 'ding', 2093), (c('smash', .6), 'whoosh', 1.4), (c('home'), 'whoosh', 1.5)] + [(c('home', .9 + .07 * i), 'ding', (1046, 1318, 1568, 2093)[i % 4]) for i in range(8)]
HITS += [(c('bus'), 'engine', 1.8, 36), (c('bus', .8), 'ding', 1568), (c('bus', 1.3), 'knock', .4)] + [(c('bus', .1 + .2 * i), 'knock', .2) for i in range(5)] + [(c('goal'), 'whoosh', 1.0), (c('goal', .85), 'ding', 1568), (c('goal', 1.05), 'knock', 1.0), (c('goal', 1.1), 'splash', .7), (c('dad', .7), 'ding', 1568), (c('dad', 1.15), 'pop', 420), (c('dad', 1.3), 'ding', 1046), (c('dad', 3.3), 'knock', .6)]
HITS += [(c('school', .1 + .22 * i), 'knock', .2) for i in range(15)] + [(c('school', 1.9), 'whoosh', .5), (c('school', 2.4), 'pop', 360), (c('you', .3), 'ding', 1318), (c('you', .5), 'rattle', .4), (c('cta', .1), 'pop', 400)] + [(c('cta', .67 * i), 'click') for i in range(1, 7)] + [(c('cta', 3.2), 'ding', 1568)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; L = 'TIME IN THE JAR'
    if n in ('hold', 'crack', 'full', 'piano', 'talk', 'books', 'gone'): return (L, '260 YEARS', None)
    if n == 'missit': return (L, '0 SECONDS' if u < 1.55 else '1 SECOND', None)
    if n == 'yes': return (L, f'{260 * ease((u - .5) / 2.5):.0f} YEARS', None)
    if n == 'smash': return (L, '260 YEARS' if u < .56 else f'{260 - 130 * ease((u - .56) / .9):.0f} YEARS', None)
    if n == 'home': return (L, f'{130 * (1 - ease(u / 1.4)):.0f} YEARS', None)
    if n == 'you': return (L, '50 SECONDS', None)
    return None
