"""A Dragon Stole All the Gold on Earth. It Wasn't Enough. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('steal', 1.95), ('furious', 2.15), ('picture', 1.55), ('years', 2.1), ('coin', .85), ('ring', 1.0), ('piles', 2.1), ('nap', 1.85), ('small', 1.4), ('cube', 2.6), ('feet', 1.7), ('tail', 2.25), ('ocean', 2.0), ('gulp', 1.4), ('ton', 3.65), ('crumb', .75), ('ache', .95), ('where', 1.27), ('down', .95), ('core', 3.85), ('ontop', 2.25), ('gives', 2.15), ('spoon', .9), ('cta', 3.9)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.03, T['picture'] + .03, T['years'] + .03, T['small'] + .03, T['ocean'] + .05, T['where'] + .03, T['down'] + .03, T['gives'] + .05, T['cta'] + .15]
BPM = 126
CHORDS = [(43, 50, 55, 58), (39, 46, 51, 55), (46, 53, 58, 62), (41, 48, 53, 57)]
QUIET = [(T['small'] + .5, T['small'] + 1.3, .25), (T['where'], T['where'] + 1.1, .35)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [(0, 'wind', 1.9), *[(.05 + i * .3, 'whoosh', .35) for i in range(6)], *[(.1 + i * .11, 'ding', 1568 + 140 * (i % 5)) for i in range(15)], H('furious', .0, 'boom'), H('furious', .35, 'rattle', .8), H('furious', 1.1, 'boom'), H('furious', 1.1, 'whoosh', .8), H('picture', -.1, 'rewind', .5), H('picture', .3, 'ding', 784), H('picture', .7, 'ding', 988),
        *[H('years', .05 + i * .085, 'click') for i in range(19)], H('years', 1.72, 'ding', 1174), *[H('coin', i * .06, 'ding', 1480 + 160 * (i % 6)) for i in range(13)], H('coin', .0, 'whoosh', .4), H('ring', .38, 'pop', 620), H('ring', .5, 'ding', 1976), *[H('piles', i * .09, 'ding', 1318 + 170 * (i % 5)) for i in range(21)], H('piles', 0, 'rattle', 2.0), H('nap', .1, 'whoosh', .5), H('nap', .5, 'hum', 1.0, 130), H('nap', 1.2, 'ding', 784),
        H('small', .05, 'pop', 300), H('small', .55, 'ding', 330), H('small', .8, 'pop', 200), *[H('cube', .05 + i * .07, 'ding', 1318 + 150 * (i % 6)) for i in range(15)], H('cube', .9, 'boom'), H('cube', 1.15, 'clang', .6), H('feet', .05, 'whoosh', .6), H('feet', .65, 'ding', 1046), H('tail', .05, 'knock', .9), H('tail', .1, 'pop', 240), H('tail', 1.25, 'boom'), H('ocean', 0, 'wind', 1.9), *[H('ocean', .15 + i * .6, 'pop', 340 + 60 * i) for i in range(3)], H('ocean', 1.7, 'splash', .6),
        *[H('gulp', .1 + i * .18, 'pop', 260 + 40 * (i % 3)) for i in range(7)], H('ton', .0, 'boom'), H('ton', .95, 'ding', 2093), H('ton', 1.2, 'pop', 520), H('ton', 1.65, 'ding', 392), H('ton', 2.9, 'ding', 330), H('crumb', .1, 'ding', 2093), H('ache', .0, 'rattle', .4), H('ache', .36, 'whoosh', .4), H('where', .05, 'pop', 300), H('where', .25, 'ding', 440),
        H('down', .05, 'whoosh', .9), H('down', .1, 'rattle', .8), H('core', 0, 'boom'), H('core', 0, 'hum', 3.8, 65), H('core', .78, 'ding', 784), H('core', .9, 'ding', 1174), *[H('core', 1.2 + i * .2, 'ding', 1480 + 130 * (i % 5)) for i in range(12)], *[H('ontop', .1 + i * .5, 'hum', .35, 90) for i in range(2)], H('ontop', 1.27, 'pop', 620), H('ontop', 1.3, 'boom'), H('gives', 0, 'wind', 2.0), *[H('gives', .05 + i * .1, 'ding', 1318 + 160 * (i % 6)) for i in range(20)], *[H('gives', .1 + i * .35, 'whoosh', .35) for i in range(6)], H('spoon', .0, 'pop', 420), H('spoon', .35, 'ding', 2093), H('cta', .35, 'whoosh', .3), H('cta', .5, 'ding', 784), H('cta', 1.1, 'ding', 1046), H('cta', 2.35, 'ding', 1976)]
def counter(t):
    G = 'GOLD, TONS'; n = lambda a, b, k, d: f"{round(a + (b - a) * ease((t - T[k]) / d)):,}"
    if t < T['furious']: return (G, n(0, 222600, 'steal', 1.7), 'STOLEN')
    if t < T['picture']: return (G, '222,600', 'NOT HAPPY')
    if t < T['years']: return None
    if t < T['coin']: return None
    if t < T['piles']: return (G, n(0, 60000, 'coin', 1.8), None)
    if t < T['nap']: return (G, n(60000, 222600, 'piles', 1.9), None)
    if t < T['cube']: return (G, '222,600', None)
    if t < T['feet']: return (G, '222,600', 'ALL OF IT')
    if t < T['ocean']: return None
    if t < T['ton']: return ('GOLD IN THE SEA', '???', None)
    if t < T['crumb']: return None
    if t < T['where']: return ('GOLD IN THE SEA', '1 CRUMB', None)
    if t < T['core']: return None
    if t < T['ontop']: return ('IN THE CORE', '99%+', None)
    if t < T['gives']: return ('IN THE CORE', '99%+', 'UNDER HIS BED')
    if t < T['spoon']: return (G, n(222600, 0, 'gives', 2.0), None)
    if t < T['cta']: return ('GOLD KEPT', '1 SPOON', None)
    return None
