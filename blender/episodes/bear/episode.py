"""A Bear Almost Started World War Three. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('cockpit', 2.1), ('roll', 1.75), ('reveal', 1.55), ('world', 3.6), ('phone', 3.05), ('base', 2.85), ('guard', 1.6), ('shadow', 1.9), ('alarm', 1.35), ('region', 1.9), ('panel', 3.45), ('red', 1.55), ('sprint', 3.05), ('engine', 1.2), ('torch', 2.65), ('legs', 0.9), ('furry', 0.9), ('truck', 2.0), ('drive', 2.2), ('stop', 0.85), ('nose', 0.65), ('noidea', 1.6), ('desk', 2.4), ('notbear', 1.85), ('cta', 3.4)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 5.44, 12.10, 19.78, 26.70, 30.95, 35.40, 40.20, 41.03, 42.71, 46.94]
BPM = 112
CHORDS = [(45, 52, 57, 60), (41, 48, 53, 57), (43, 50, 55, 59), (40, 47, 52, 56)]
QUIET = [(C['reveal'], C['world'] + .1, .2), (C['guard'] + .3, C['alarm'] + .2, .2), (C['torch'], C['truck'] + .1, .3), (C['nose'], C['desk'], .2)]
TAG = (C['cta'] + .1, C['cta'] + 3.3, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(0, 'siren', 3.8), (0, 'engine', 2.1, 46), (1.25, 'whoosh', .7), (1.9, 'knock', .6), (c('roll'), 'engine', 1.8, 52), (c('roll', .1), 'whoosh', 1.5), (c('reveal', .08), 'click'), (c('reveal', .09), 'knock', .4), (c('reveal', .3), 'crickets', 1.2), (c('reveal', .75), 'pop', 260)]
HITS += [(c('world'), 'hum', 3.5, 55)] + [(c('world', .3 + .18 * i), 'pop', 240 + 30 * i) for i in range(6)] + [(c('world', 1.9 + .8 * i), 'boom', .9) for i in range(2)] + [(c('phone', .5 * i + .1), 'click') for i in range(6)] + [(c('phone', .1), 'hum', 2.9, 60), (c('base', 0), 'boom', 1.4), (c('base', .2), 'crickets', 2.5), (c('base', .1), 'wind', 2.7), (c('guard', .1), 'crickets', 1.4), (c('guard', .75), 'pop', 200), (c('shadow'), 'hum', 1.9, 42), (c('shadow', .1), 'rattle', 1.4), (c('shadow', .1), 'boom', 1.4)]
HITS += [(c('alarm', .22), 'knock', 1.0), (c('alarm', .28), 'siren', 1.05), (c('region'), 'whoosh', .6)] + [(c('region', .05 + .16 * i), 'ding', 880) for i in range(8)] + [(c('panel', .1), 'hum', 1.4, 70), (c('panel', .9), 'click'), (c('panel', 1.55), 'zap', .5), (c('panel', 1.55), 'boom', 1.4)] + [(c('panel', 1.7 + .45 * i), 'ding', 698) for i in range(4)] + [(c('red'), 'siren', 1.5), (c('red', .55), 'knock', .5)]
HITS += [(c('sprint', .1 + .2 * i), 'knock', .3) for i in range(14)] + [(c('sprint'), 'siren', 3.0), (c('sprint', .1), 'whoosh', 1.3), (c('engine', .25), 'boom', 1.3), (c('engine', .3), 'engine', .9, 60), (c('engine', .3), 'whoosh', .9), (c('torch', .1), 'crickets', 2.4), (c('torch', .3), 'rattle', .8), (c('torch', 1.5), 'rattle', .9), (c('legs', .1), 'knock', .3), (c('legs', .55), 'knock', .3), (c('furry', .15), 'pop', 240), (c('furry', .3), 'ding', 1318)]
HITS += [(c('truck', .7), 'knock', .7), (c('truck', .8), 'engine', 1.2, 40), (c('truck', .9), 'whoosh', 1.0), (c('drive'), 'engine', 2.2, 48), (c('drive', .2), 'whoosh', 1.8), (c('stop'), 'whoosh', .6), (c('stop', .1), 'rattle', .6), (c('stop', .6), 'knock', .8), (c('nose', .05), 'pop', 200), (c('nose', .3), 'ding', 1568), (c('noidea', .05), 'crickets', 1.5), (c('noidea', .3), 'pop', 320), (c('noidea', 1.05), 'pop', 340), (c('desk', .5), 'click'), (c('desk', 1.1), 'knock', .5), (c('notbear', .05), 'click'), (c('notbear', .1), 'crickets', 1.6), (c('cta', .2), 'knock', .4), (c('cta', .5), 'pop', 420), (c('cta', 1.2), 'pop', 300), (c('cta', 2.8), 'ding', 1318)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]
    if n in ('base', 'guard', 'shadow'): return ('OCTOBER 25, 1962', 'MIDNIGHT', None)
    if n in ('red', 'sprint', 'engine') or n == 'panel' and t - C[n] > 1.55: return ('WHAT THEY WERE TOLD', 'WAR', None)
    if n in ('legs', 'furry'): return ('WHAT IT REALLY WAS', 'A BEAR', None)
    return None
