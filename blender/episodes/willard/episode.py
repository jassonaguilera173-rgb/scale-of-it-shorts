"""This Physics Paper Was Written by a Cat. Times are seconds in the finished video."""
SHOTS = [('hook', 3.4), ('crowd', 1.7), ('we', 1.85), ('jack', 3.6), ('done', 2.9), ('atoms', 1.65), ('reads', 1.35), ('wewe', 2.6), ('only', 1.1), ('back', 1.35), ('type', 1.6), ('pile', 3.05), ('lookc', 1.3), ('lookj', 1.4), ('adds', 1.95), ('fdc', 2.0), ('resp', 1.2), ('journal', 2.5), ('sends', 2.65), ('print', 1.9), ('solo', 3.75), ('alone', 1.65), ('french', 1.1), ('cta', 3.6)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.03, T['we'] + .08, T['jack'] + .05, T['type'] + .05, T['lookc'] + .05, T['adds'] + .05, T['sends'] + .05, T['solo'] + .05, T['cta'] + .15]
BPM = 104
CHORDS = [(48, 55, 59, 64), (45, 52, 55, 60), (50, 57, 60, 65), (43, 50, 53, 59)]
QUIET = [(T['lookc'], T['adds'], .3)]
TAG = (T['cta'] + .15, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [H('hook', .1, 'whoosh', .3), H('hook', .9, 'pop', 520), H('hook', 1.55, 'ding', 1046), H('hook', 2.0, 'purr', .35), *[H('crowd', .1 + i * .28, 'pop', 420 + 60 * (i % 4)) for i in range(5)], H('we', .85, 'knock', 1.1), H('we', 1.08, 'knock', 1.1), H('we', 1.3, 'whoosh', .25),
        *[H('jack', .05 + i * .115, 'click') for i in range(30)], H('jack', 2.9, 'ding', 1318), *[H('done', .05 + i * .115, 'click') for i in range(12)], H('done', 1.6, 'whoosh', .35), H('done', 1.95, 'ding', 1046), *[H('atoms', .15 + i * .1, 'pop', 600 + 70 * i) for i in range(9)], H('reads', .1, 'whoosh', .2), *[H('wewe', .45 + i * .3, 'pop', 360 + 30 * i) for i in range(5)], H('only', .1, 'knock', .9), H('back', .12, 'clang', .4), H('back', .28, 'whoosh', .4), H('back', .95, 'boom', .6),
        *[H('type', .04 + i * .085, 'click') for i in range(18)], *[H('pile', .25 + i * .07, 'click') for i in range(20)], H('pile', 1.9, 'knock', 1.3), H('pile', 1.92, 'boom', .6), H('lookc', .25, 'pop', 420), H('lookc', .8, 'purr', .3), H('lookj', .5, 'pop', 340), H('adds', .15, 'ding', 1318), H('adds', .55, 'whoosh', .3), H('adds', .9, 'pop', 700), *[H('fdc', .1 + i * .085, 'click') for i in range(16)], H('fdc', 1.5, 'ding', 1318), H('resp', .1, 'ding', 784), H('resp', .25, 'ding', 1046),
        *[H('journal', .15 + i * .065, 'knock', .45) for i in range(17)], H('journal', 1.48, 'boom', .6), H('journal', 1.55, 'ding', 1046), H('journal', 1.7, 'ding', 1318), *[H('sends', .05 + i * .18, 'whoosh', .18) for i in range(13)], H('print', .75, 'whoosh', .2), H('print', 1.0, 'knock', 1.4), H('print', 1.02, 'pop', 300),
        H('solo', .0, 'crickets', 2.2), *[H('solo', .05 + i * .10, 'click') for i in range(25)], H('solo', 2.6, 'pop', 520), H('alone', .1, 'whoosh', .25), H('alone', .9, 'ding', 1046), H('french', .1, 'ding', 784), H('french', .3, 'ding', 988), H('french', .45, 'ding', 1174), H('cta', .2, 'whoosh', .3), H('cta', 2.0, 'pop', 620), H('cta', 2.25, 'purr', .4), H('cta', 2.9, 'ding', 1318)]
def counter(t):
    P = 'PAPERS BY THE CAT'
    if t < T['crowd']: return None
    if t < T['we']: return ('PEOPLE WHO NOTICED', '0', None)
    if t < T['jack']: return None
    if t < T['done']: return ('YEAR', '1975', 'TRUE STORY')
    if t < T['journal'] + 1.48: return (P, '0', None)
    if t < T['solo']: return (P, '1', None)
    if t < T['alone']: return ('YEAR', '1980', None)
    if t < T['cta']: return (P, '2', None)
    return None
