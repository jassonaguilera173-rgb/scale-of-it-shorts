"""He Snuck a Golf Club to the Moon (Alan Shepard, Apollo 14, Feb 6 1971). Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hook', 2.8), ('tv', 1.4), ('sock', 2.0), ('date', 2.35), ('done', 1.95), ('lm', 1.8), ('camera', 1.6), ('head', 2.4), ('snap', 1.35), ('scoop', 2.5), ('stiff', 2.05), ('onearm', 1.65), ('try1', 2.3), ('try2', 1.55), ('miles', 2.35), ('photos', 2.45), ('y24', 1.05), ('y40', .9), ('notm', .95), ('trophy', 2.3), ('crowd', 1.7), ('balls', 2.0), ('fore', 2.35), ('cta', 3.05)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 4.25, 6.21, 20.24, 23.91, 30.08, 34.48, 39.43, 43.78]
BPM = 112
CHORDS = [(55, 62, 67, 71), (52, 59, 64, 67), (60, 64, 67, 72), (50, 57, 62, 66)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('onearm', 1.3), c('try1', .4), .45), (c('balls'), c('fore', .3), .5)]
TAG = (c('cta', .1), c('cta', 2.9), 'FOLLOW + SUBSCRIBE')
HITS = [(.73, 'whoosh', .4), (.95, 'knock', .5), (1.0, 'ding', 1568), (c('tv', .1), 'hum', 1.2), (c('tv', .55), 'pop', 620), (c('sock', .2), 'whoosh', .3), (c('sock', .78), 'pop', 420), (c('sock', .85), 'whoosh', .3), (c('sock', 1.42), 'pop', 360)]
HITS += [(c('date', .35), 'whoosh', .4), (c('date', .8), 'ding', 1047)] + [(c('done', .15 + .8 * i), 'pop', 200) for i in range(3)] + [(c('done', .3 + .35 * i), 'rattle', .15) for i in range(4)] + [(c('lm', .1), 'hum', 1.6), (c('lm', .4), 'click')] + [(c('camera', .05 + .385 * i), 'click') for i in range(4)]
HITS += [(c('head', .5), 'whoosh', .4), (c('head', 1.4), 'ding', 2093), (c('snap', .1), 'whoosh', .3), (c('snap', .45), 'knock', .6), (c('snap', .46), 'click'), (c('scoop', .4), 'rattle', .4), (c('scoop', 1.1), 'rattle', .9)] + [(c('stiff', .2 + .29 * i), 'pop', 240 + 50 * (i % 2)) for i in range(6)] + [(c('onearm', .73), 'whoosh', .4)]
HITS += [(c('try1', .22), 'whoosh', .25), (c('try1', .42), 'knock', .25)] + [(c('try1', .6 + .2 * i), 'pop', 300 - 30 * i) for i in range(5)] + [(c('try1', 1.6), 'pop', 150), (c('try2', .58), 'whoosh', .4), (c('try2', .8), 'knock', .8), (c('try2', .82), 'boom', .5), (c('try2', .86), 'ding', 1568), (c('miles', .05), 'whoosh', 1.6)]
HITS += [(c('photos', .5), 'whoosh', .4), (c('photos', 1.1), 'pop', 620)] + [(c('y24', .05 + .05 * i), 'click') for i in range(8)] + [(c('y24', .45), 'ding', 1318)] + [(c('y40', .05 + .05 * i), 'click') for i in range(8)] + [(c('y40', .45), 'ding', 1760), (c('notm', .1), 'pop', 240)]
HITS += [(c('trophy', .1), 'whoosh', .4), (c('trophy', .45), 'ding', 1047), (c('trophy', .57), 'ding', 1318), (c('trophy', .69), 'ding', 1568), (c('crowd', .05), 'boom', .4)] + [(c('crowd', .1 + .2 * i), 'pop', 500 + 70 * (i % 4)) for i in range(7)]
HITS += [(c('balls', .1), 'wind', 1.8)] + [(c('fore', .05 + .04 * i), 'pop', 520 + 50 * i) for i in range(5)] + [(c('fore', 2.0 + .07 * i), 'pop', 180) for i in range(4)] + [(c('cta', .05), 'engine', 1.2), (c('cta', 1.15), 'pop', 560), (c('cta', 1.5), 'ding', 1568), (c('cta', 1.7), 'ding', 2093)]
def counter(t):
    """Yards, measured from the photos."""
    if c('y24') <= t < c('y40'): return ('FIRST BALL', f"{24 * ease((t - c('y24')) / .45):.0f}", 'yards')
    if c('y40') <= t < c('trophy'): return ('SECOND BALL', f"{24 + 16 * ease((t - c('y40')) / .45):.0f}", 'yards')
    return None
