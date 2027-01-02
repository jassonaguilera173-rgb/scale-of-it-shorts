"""He Wished for a Million Dollars. In Pennies. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('bury', 3.292), ('asked', 2.542), ('lamp', 2.417), ('rub', 1.042), ('genie', 1.25), ('wish', 1.917), ('coins', 1.25), ('whatever', 1), ('plink', 1.958), ('all', 1.417), ('mountain', 3.458), ('tons', 2.75), ('stack', 3.583), ('bank', 1.208), ('count', 1.208), ('years', 3.958), ('worst', 1.292), ('mint', 4.167), ('lost', 2.375), ('change', 1.833), ('cta', 3.292)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 5.94, 8.29, 14.87, 18.18, 27.99, 34.34, 42.18, 44.01]
BPM = 118
CHORDS = [(48, 55, 60, 64), (45, 52, 57, 60), (53, 60, 65, 69), (43, 50, 55, 59)]
QUIET = [(C['lamp'], C['rub'], .35), (C['plink'], C['all'], .2), (C['count'], C['years'], .3), (C['change'], C['cta'], .3)]
TAG = (C['cta'] + .1, C['cta'] + 3.4, 'FOLLOW + SUBSCRIBE')
c = lambda n, x=0: C[n] + x
D = dict(SHOTS)
HITS = [(.0, 'whoosh', .6), (.05, 'rattle', 3.1), (.3, 'rattle', 2.6), (.4, 'boom', .8), (1.5, 'knock', .8), (2.4, 'boom', .7), (c('asked', .6), 'pop', 360), (c('asked', .0), 'rattle', .4), (c('asked', 1.9), 'pop', 240)]
HITS += [(c('lamp', .0), 'rewind', .4)] + [(c('lamp', .1 + .29 * i), 'knock', .2) for i in range(4)] + [(c('lamp', .9), 'ding', 2093), (c('lamp', 1.25), 'pop', 400)] + [(c('rub', .08 + .15 * i), 'whoosh', .10) for i in range(7)] + [(c('rub', .15), 'ding', 1568), (c('rub', .5), 'whoosh', .5)]
HITS += [(c('genie', .0), 'boom', .8), (c('genie', .05), 'whoosh', .6), (c('genie', .45), 'ding', 1318), (c('genie', .55), 'ding', 1760), (c('genie', .65), 'ding', 2093), (c('wish', .05), 'pop', 440), (c('wish', .85), 'pop', 560), (c('wish', 1.25), 'pop', 620), (c('coins', .08), 'pop', 330), (c('coins', .48), 'ding', 2349), (c('whatever', .1), 'whoosh', .2), (c('whatever', .35), 'whoosh', .2)]
HITS += [(c('plink', .42), 'ding', 2637), (c('plink', .43), 'knock', .4), (c('plink', 1.25), 'ding', 2349), (c('plink', 1.26), 'knock', .4), (c('plink', 1.5), 'hum', .4, 60), (c('all', .0), 'rattle', 1.7), (c('all', .05), 'boom', .7), (c('all', .1), 'rattle', 1.5)] + [(c('all', .15 * i), 'ding', (2637, 2093, 2349, 1976)[i % 4]) for i in range(11)]
HITS += [(c('mountain', .0), 'rattle', 2.8), (c('mountain', .0), 'boom', 1.0), (c('mountain', 2.3), 'boom', .8), (c('mountain', 2.35), 'ding', 1568), (c('tons', .0), 'rattle', .8), (c('tons', .15), 'hum', .9, 80), (c('tons', 1.05), 'boom', 1.0), (c('tons', 1.06), 'clang'), (c('tons', 1.3), 'bell')]
HITS += [(c('stack', .2), 'whoosh', 2.9), (c('stack', .2), 'hum', 3.0, 90)] + [(c('stack', .35 + .22 * i), 'ding', 523 * 2 ** (i / 6)) for i in range(13)] + [(c('stack', D['stack'] - .6), 'bell'), (c('bank', .0), 'rattle', 1.0), (c('bank', 1.05), 'knock', .9), (c('bank', 1.1), 'rattle', .5), (c('bank', 1.2), 'ding', 2349), (c('bank', 1.35), 'ding', 2093)]
HITS += [(c('count', .25), 'pop', 420), (c('count', .5), 'ding', 2637)] + [(c('years', .12 * i), 'click') for i in range(int(D['years'] / .12))] + [(c('years', D['years'] / 3 * i), 'bell') for i in range(3)] + [(c('years', D['years'] / 3 * i + .02), 'whoosh', .2) for i in (1, 2)]
HITS += [(c('worst', .12 + .14 * i), 'click') for i in range(5)] + [(c('worst', .8), 'pop', 170), (c('worst', .82), 'bell')] + [(c('mint', -.35 + .75 * i + .22), 'boom', .7) for i in range(1, int((D['mint'] + .1) / .75) + 1)] + [(c('mint', -.35 + .75 * i + .22), 'clang') for i in range(1, int((D['mint'] + .1) / .75) + 1)] + [(c('mint', -.35 + .75 * i + .30), 'ding', 1568) for i in range(1, int((D['mint'] + .1) / .75) + 1)]
HITS += [(c('lost', .15), 'whoosh', .2), (c('lost', .2), 'pop', 200), (c('lost', .3), 'pop', 160), (c('lost', .55), 'rattle', .2), (c('change', .1), 'rattle', .4), (c('change', .55), 'pop', 480), (c('change', 1.45), 'pop', 150), (c('change', .9), 'crickets', .8), (c('cta', .1), 'ding', 1568)] + [(c('cta', .95 * i), 'ding', 2637) for i in range(1, 4)] + [(c('cta', .0), 'rattle', .4)]
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; L = 'PENNIES'
    if n == 'bury': k = ease(u / 2.8); return (L, f'{int(100e6 * k ** 2):,}', '')
    if n == 'asked': return (L, '100,000,000', '')
    if n == 'plink': return (L, '0' if u < .42 else '1' if u < 1.25 else '2', '')
    if n == 'all': return (L, f'{int(3 * 10 ** (4.6 * min(1, u / D["all"]))):,}', '')
    if n == 'mountain': return (L, f'{int(119432 + (100e6 - 119432) * ease(u / 2.3)):,}', '')
    if n == 'tons': k = ease((u - .15) / .9); return ('WEIGHT', f'{int(275 * k)} TONS', '')
    if n == 'stack': k = ease((u - .25) / (D['stack'] - .9)); return ('STACK HEIGHT', f'{int(94 * k)} MILES', '')
    if n == 'count': return ('COUNTED', '1', 'OF 100,000,000')
    if n == 'years': return ('COUNTED', f'{int(100e6 * min(1, .02 + u / D["years"])):,}', '')
    if n == 'mint': return ('WORTH', '1 CENT', 'COST TO MAKE: 3.69')
    return None
