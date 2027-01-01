"""She Woke Up With a New Animal Power Every Day. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hold', 2.4), ('one', 1.05), ('thank', 1.6), ('bed', 2.8), ('rack', 3.35), ('bug', 1.9), ('leap', 2.85), ('bank', 2.15), ('shrimp', 1.7), ('punch', 2.6), ('fridge', 1.45), ('bye', 1.4), ('wings', 1.25), ('dive', 1.9), ('early', 2.3), ('beetle', 1.5), ('laugh', 1.45), ('slide', 3.2), ('dung', 1.9), ('catch', 2.0), ('tons', 2.9), ('sloth', 2.35), ('cta', 2.75)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [.05, 5.05, 7.90, 18.10, 25.25, 30.70, 33.65, 36.85, 43.70, 46.05]
BPM = 126
CHORDS = [(50, 57, 62, 66), (55, 62, 67, 71), (57, 61, 64, 69), (50, 57, 62, 66)]
QUIET = [(C['beetle'], C['laugh'], .3), (C['slide'] + 1.3, C['dung'], .35), (C['sloth'], C['cta'], .3)]
TAG = (C['cta'] + .1, C['cta'] + 2.6, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
HITS = [(.0, 'whoosh', .4), (.1, 'rattle', 1.2), (.3, 'boom', .6), (c('one', .15), 'pop', 520), (c('one', .2), 'ding', 1760), (c('thank', .0), 'whoosh', .3), (c('thank', .75), 'pop', 300), (c('thank', .9), 'ding', 2093)]
HITS += [(c('bed', .0), 'whoosh', .3), (c('bed', .25), 'pop', 240), (c('bed', .80), 'knock', .5), (c('bed', .95), 'pop', 300), (c('bed', 1.55), 'knock', .6), (c('bed', 1.72), 'pop', 420), (c('bed', 1.75), 'whoosh', .6)] + [(c('rack', .35 + .55 * i), 'pop', 300 + 60 * i) for i in range(5)] + [(c('rack', 2.95), 'whoosh', .25), (c('rack', 3.1), 'ding', 1568)]
HITS += [(c('bug', .0), 'crickets', 1.1), (c('bug', .95), 'rattle', .25), (c('bug', 1.28), 'pop', 600), (c('bug', 1.3), 'whoosh', .5), (c('leap', .0), 'rattle', .2), (c('leap', .3), 'boom', .6), (c('leap', .32), 'whoosh', 1.2), (c('leap', .8), 'wind', 1.9), (c('bank', .0), 'whoosh', .3), (c('bank', .32), 'boom', .7), (c('bank', .4), 'rattle', .4), (c('bank', .75), 'ding', 1760), (c('bank', .85), 'bell')]
HITS += [(c('shrimp', .0), 'whoosh', .3)] + [(c('shrimp', .15 + .28 * i), 'pop', (700, 560, 820, 640, 760)[i]) for i in range(5)] + [(c('punch', .45), 'whoosh', .5), (c('punch', .98), 'boom', .7), (c('punch', .99), 'clang'), (c('punch', 1.3), 'pop', 700), (c('punch', 1.7), 'pop', 820), (c('punch', 2.1), 'pop', 620)]
HITS += [(c('fridge', .1), 'pop', 360), (c('fridge', .7), 'whoosh', .25), (c('fridge', .92), 'boom', .9), (c('fridge', .93), 'clang'), (c('bye', .0), 'whoosh', 1.0), (c('bye', .1), 'rattle', .5), (c('bye', .7), 'pop', 480), (c('bye', 1.15), 'ding', 2349)]
HITS += [(c('wings', .0), 'whoosh', .3), (c('wings', .3), 'rattle', .4), (c('dive', .0), 'wind', 1.9), (c('dive', .05), 'whoosh', 1.0), (c('early', .0), 'whoosh', .25), (c('early', .22), 'boom', .6)] + [(c('early', .7 + .4 * i), 'click') for i in range(4)] + [(c('early', 1.1), 'crickets', 1.1)]
HITS += [(c('beetle', .1), 'pop', 180), (c('beetle', .7), 'pop', 150)] + [(c('laugh', .05 + .17 * i), 'pop', (520, 640, 460, 580)[i % 4]) for i in range(8)] + [(c('slide', .0), 'engine', 1.2, 60), (c('slide', .9), 'whoosh', .8), (c('slide', 1.35), 'clang'), (c('slide', 1.4), 'rattle', 1.4), (c('slide', 2.3), 'whoosh', .8)]
HITS += [(c('dung', .0), 'whoosh', .2), (c('dung', .1), 'hum', 1.6, 60), (c('dung', .75), 'ding', 1568), (c('catch', .0), 'whoosh', .4), (c('catch', .38), 'boom', 1.1), (c('catch', .4), 'clang'), (c('catch', .6), 'rattle', .9), (c('tons', .1), 'rattle', .3), (c('tons', .95), 'knock', 1.0), (c('tons', 1.0), 'ding', 1760), (c('tons', 2.0), 'bell'), (c('tons', 2.1), 'pop', 520)]
HITS += [(c('sloth', .0), 'crickets', 2.2), (c('sloth', .5), 'pop', 150), (c('sloth', 1.4), 'pop', 140), (c('cta', .1), 'click'), (c('cta', .12), 'ding', 1568), (c('cta', 1.4), 'pop', 420), (c('cta', 1.42), 'ding', 2349)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]
    if n in ('hold', 'one', 'thank'): return ('THURSDAY', '1,100x', 'DUNG BEETLE STRENGTH')
    if n in ('bed',): return ('MONDAY', '?', '')
    if n == 'rack': return (('MONDAY', 'TUESDAY', 'WEDNESDAY', 'THURSDAY', 'FRIDAY')[min(4, int(max(0, u - .35) / .55))] if u < 2.9 else 'MONDAY', '?', '')
    if n in ('bug', 'leap', 'bank'): return ('MONDAY', '100x' if n != 'bug' or u > 1.28 else '?', 'FROGHOPPER JUMP')
    if n in ('shrimp', 'punch', 'fridge', 'bye'): return ('TUESDAY', '?' if n == 'shrimp' or n == 'punch' and u < .98 else '50 MPH', 'MANTIS SHRIMP PUNCH')
    if n in ('wings', 'dive', 'early'): return ('WEDNESDAY', '?' if n == 'wings' else '%d MPH' % (200 * ease(u / 1.0)) if n == 'dive' and u < 1 else '200+ MPH', 'FALCON DIVE')
    if n in ('beetle', 'laugh', 'slide', 'dung', 'catch'): return ('THURSDAY', '?' if n not in ('dung', 'catch') or n == 'dung' and u < .75 else '1,100x', 'DUNG BEETLE STRENGTH')
    if n == 'tons': return ('THURSDAY', '30+ TONS' if u > .95 else '1,100x', 'DUNG BEETLE STRENGTH')
    if n == 'sloth': return ('FRIDAY', '0 MPH', 'SLOTH')
    return None
