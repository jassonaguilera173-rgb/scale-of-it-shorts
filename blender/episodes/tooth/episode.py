"""He Swallowed His Tooth. She Went In After It. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hang', 3.15), ('paid', 2.25), ('night', 2.05), ('list', 2.35), ('empty', 2.05), ('note', 2.25), ('rules', 1.85), ('breath', 1.4), ('dive', 1.35), ('throat', 1.0), ('stomach', 1.5), ('acid', 3.35), ('notooth', 1.0), ('gut', 1.55), ('twenty', 1.6), ('squeeze', 1.35), ('shiny', 2.25), ('grab', 1.35), ('oneway', 2.4), ('notshow', 2.05), ('coin', 2.1), ('chew', 2.5), ('cta', 4.1)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 5.40, 9.80, 14.10, 18.75, 24.60, 25.60, 30.10, 33.70, 36.15, 38.20, 42.85]
BPM = 124
CHORDS = [(48, 55, 60, 64), (45, 52, 57, 60), (50, 57, 62, 65), (43, 50, 55, 59)]
QUIET = [(C['note'] + .9, C['rules'], .3), (C['notooth'], C['gut'], .2), (C['oneway'] + .8, C['notshow'], .2)]
TAG = (C['cta'] + .1, C['cta'] + 3.9, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(.02, 'hum', 3.0, 80), (.3, 'pop', 180), (.7, 'pop', 240), (1.1, 'pop', 200), (1.55, 'whoosh', .3), (1.65, 'pop', 420), (2.2, 'pop', 190), (2.6, 'pop', 230), (c('paid', .3), 'ding', 1568), (c('paid', .9), 'pop', 210), (c('paid', 1.5), 'pop', 180)]
HITS += [(c('night', .05), 'whoosh', .5), (c('night', .3), 'bell'), (c('night', .8), 'ding', 2093), (c('night', 1.2), 'whoosh', .4), (c('list', .15), 'pop', 320), (c('list', .15), 'ding', 1318), (c('list', .8), 'pop', 380), (c('list', .8), 'ding', 1568), (c('list', 1.45), 'pop', 440), (c('list', 1.45), 'ding', 2093), (c('empty', .25), 'whoosh', .3), (c('empty', .95), 'pop', 170), (c('note', .05), 'rattle', .25), (c('note', 1.25), 'pop', 150)]
HITS += [(c('rules', .95), 'whoosh', .2), (c('rules', 1.1), 'click'), (c('rules', 1.12), 'pop', 360), (c('breath', .1), 'whoosh', .7), (c('breath', .9), 'pop', 260), (c('dive', .30), 'whoosh', .5), (c('dive', .87), 'pop', 520), (c('dive', .88), 'ding', 1865), (c('throat', .0), 'whoosh', 1.0), (c('throat', .1), 'wind', .9), (c('stomach', .0), 'whoosh', .4), (c('stomach', .5), 'pop', 200)] + [(c('stomach', .7 + .22 * i), 'pop', 170 + 30 * (i % 3)) for i in range(4)]
HITS += [(c('acid', .8), 'wind', .9), (c('acid', .82), 'rattle', .4), (c('acid', 1.3), 'pop', 320), (c('acid', 2.35), 'pop', 160)] + [(c('acid', .2 + .45 * i), 'pop', 150 + 25 * (i % 4)) for i in range(7)] + [(c('notooth', .1), 'pop', 140), (c('notooth', .45), 'pop', 120)]
HITS += [(c('gut', .0), 'whoosh', .8), (c('gut', .8), 'whoosh', .6), (c('twenty', .0), 'whoosh', .7), (c('twenty', .7), 'ding', 1568), (c('twenty', .68), 'pop', 380), (c('squeeze', .2), 'creak' if 0 else 'hum', .9, 110), (c('squeeze', .45), 'pop', 300), (c('squeeze', .85), 'pop', 340)]
HITS += [(c('shiny', .05), 'ding', 2093), (c('shiny', .7), 'ding', 2349), (c('shiny', 1.1), 'whoosh', .7), (c('shiny', 1.5), 'ding', 2637), (c('grab', .12), 'whoosh', .2), (c('grab', .33), 'bell'), (c('grab', .34), 'pop', 460), (c('grab', .45), 'ding', 2093), (c('oneway', .45), 'pop', 240), (c('oneway', .85), 'boom', .8), (c('oneway', 1.75), 'pop', 150)]
HITS += [(c('notshow', .0), 'click'), (c('notshow', .05), 'hum', 1.9, 440)] + [(c('notshow', .05 + .71 * i), 'pop', 520) for i in range(3)] + [(c('coin', .1), 'bell'), (c('coin', .5), 'whoosh', .2), (c('coin', .75), 'ding', 1760), (c('coin', .8), 'pop', 400), (c('chew', .1), 'rattle', .25), (c('chew', 1.5), 'pop', 200)]
HITS += [(c('cta', .1 + .3 * i), 'pop', 300 + 60 * (i % 4)) for i in range(6)] + [(c('cta', .5), 'click'), (c('cta', .52), 'ding', 1568), (c('cta', 2.1), 'whoosh', .2), (c('cta', 2.4), 'bell'), (c('cta', 3.2), 'pop', 380)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; P = lambda v: ('DISTANCE IN', str(int(round(v))) + ' FT', None); T = lambda m: ('MORNING IN', '%d:%02d' % divmod(m, 60), None)
    if n in ('hang', 'paid'): return P(2)
    if n in ('night', 'list', 'empty', 'note', 'rules', 'breath', 'dive'): return T(int(480 - 50 * (t - C['night']) / (C['throat'] - C['night'])))
    if n == 'throat': return P(ease(u / .9))
    if n in ('stomach', 'acid', 'notooth'): return P(2)
    if n == 'gut': return P(2 + 7 * u / 1.55)
    if n == 'squeeze': return P(10 + 3 * u / 1.35)
    if n == 'shiny': return P(13 + 4 * u / 2.25)
    if n in ('grab', 'oneway'): return P(18)
    return None
