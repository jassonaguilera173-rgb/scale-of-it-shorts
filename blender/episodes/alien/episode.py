"""An Alien Tried to Warn a Dinosaur. He Was Late. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('scream', 2.6), ('trex', 2.2), ('far', 2.35), ('light', 3.25), ('look', 1.1), ('city', 1.3), ('sees', 1.4), ('named', 1.5), ('show', 1.8), ('spots', 1.8), ('rock', 3.2), ('radio', 1.3), ('wave', 4.9), ('dish', 3.8), ('lab', 2.0), ('play', 1.7), ('pigeon', 3.4), ('birds', 2.3), ('family', 3.4), ('cta', 4.4)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 4.87, 7.25, 14.22, 17.44, 22.39, 28.57, 32.32, 35.96, 39.57, 45.32]
BPM = 100
CHORDS = [(50, 57, 62, 66), (46, 53, 58, 62), (43, 50, 55, 58), (45, 52, 57, 61)]
QUIET = [(C['pigeon'], C['birds'] + .1, .15), (C['dish'], C['dish'] + 1.5, .35)]
TAG = (C['cta'] + .15, C['cta'] + 4.2, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(0, 'whoosh', .8)] + [(.17 + .35 * i, 'pop', 300 + 60 * (i % 2)) for i in range(7)] + [(c('trex'), 'whoosh', .5), (c('trex', .3), 'hum', 1.9, 60), (c('trex', .5), 'rattle', 1.1), (c('far'), 'whoosh', 1.8), (c('far', .2), 'hum', 2.1, 82), (c('light'), 'whoosh', 2.6), (c('light', .2), 'hum', 3.0, 110), (c('light', .1), 'ding', 1568), (c('look'), 'pop', 360), (c('city', .55), 'knock', .8), (c('city', .69), 'knock', .9), (c('sees', .2), 'boom', .7), (c('sees', .65), 'boom', .8), (c('sees', 1.0), 'ding', 1318)]
HITS += [(c('named', .05), 'pop', 440), (c('named', .3), 'ding', 1760), (c('show', .1), 'rattle', .7), (c('show', .9), 'click'), (c('show', 1.3), 'click'), (c('spots', .55), 'boom', 1.0), (c('spots', .55), 'pop', 220), (c('spots', .6), 'rattle', 1.2), (c('rock'), 'whoosh', 1.6), (c('rock'), 'hum', 3.1, 40), (c('rock', .2), 'boom', 2.2), (c('radio', .1), 'knock', .7), (c('radio', .45), 'zap', .7), (c('wave'), 'whoosh', 1.4), (c('wave', .1), 'hum', 4.7, 98)] + [(c('wave', .5 + .9 * i), 'whoosh', .8) for i in range(5)] + [(c('wave', .3 + .45 * i), 'click') for i in range(10)]
HITS += [(c('dish'), 'wind', 3.7)] + [(c('dish', .95 + .25 * i), 'ding', 1046) for i in range(0, 11, 2)] + [(c('lab', .98), 'click'), (c('lab', 1.0), 'knock', .5), (c('lab', 1.05), 'zap', .6), (c('play'), 'zap', .5), (c('play', .05), 'boom', .6), (c('play', .8), 'boom', .6), (c('play', .1), 'rattle', 1.3)] + [(c('pigeon', .2 + .45 * i), 'click') for i in range(3)] + [(c('pigeon', 1.25), 'knock', .3), (c('pigeon', 1.8), 'ding', 1318), (c('birds', .15), 'boom', 1.8), (c('birds', .15), 'hum', 2.0, 45)]
HITS += [(c('family', x + .1), 'pop', 300 + 70 * i) for i, x in enumerate((0, .25, .85, 1.05, 1.45))] + [(c('cta', .25), 'pop', 420), (c('cta', 2.2), 'ding', 1568), (c('cta', 2.25), 'ding', 2093), (c('cta', 2.5), 'pop', 340), (c('cta', 2.9), 'pop', 340), (c('cta', 3.3), 'pop', 340)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; L = 'MESSAGE ARRIVES IN'
    if n == 'radio': return (L, '33,000,000', 'YEARS')
    if n == 'wave': return (L, f'{33000000 * (1 - ease(u / 4.8)):,.0f}', 'YEARS')
    if n == 'dish': return (L, '0', 'YEARS') if u < 1.9 else ('MESSAGE STATUS', '66,000,000', 'YEARS LATE')
    return None
