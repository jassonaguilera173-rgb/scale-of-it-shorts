"""He Told an Alien a Joke. It Took 8 Years. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('laugh', 2.0), ('falls', 2.25), ('old', 1.9), ('timing', 1.85), ('best', 2.7), ('dish', 1.4), ('star', 1.5), ('send', 1.6), ('why', 2.25), ('light', 2.3), ('fast', 1.05), ('still', 2.75), ('waits', 1.05), ('guitar', 1.0), ('grows', 1.1), ('loses', 1.5), ('hears', 2.05), ('ha', 0.7), ('reply', 1.1), ('four', 1.05), ('older', 2.15), ('beeps', 2.1), ('grabs', 1.25), ('answer', 1.5), ('ohno', 1.9), ('cta', 3.5)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.03, T['timing'] + .08, T['best'] + .03, T['why'] + .08, T['light'] + .05, T['waits'] + .05, T['hears'] + .05, T['older'] + .05, T['answer'] + .05, T['ohno'] + .1, T['cta'] + .15]
BPM = 108
CHORDS = [(48, 55, 60, 64), (43, 50, 55, 59), (45, 52, 57, 60), (41, 48, 53, 57)]
QUIET = [(T['answer'], T['cta'], .25)]
TAG = (T['cta'] + .15, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [*[H('laugh', .05 + i * .16, 'pop', 620 + 90 * (i % 3)) for i in range(12)], H('falls', .55, 'whoosh', .5), *[H('falls', .1 + i * .2, 'pop', 560 - 30 * i) for i in range(9)], H('falls', .8, 'boom', .5), H('old', .1, 'ding', 784), H('old', .9, 'whoosh', .3), *[H('timing', .1 + i * .35, 'knock', .8) for i in range(3)], H('timing', 1.05, 'ding', 1046),
        *[H('best', .1 + i * .24, 'pop', 500 + 60 * (i % 3)) for i in range(5)], H('best', 1.3, 'ding', 1318), H('dish', .0, 'hum', 1.2, 90), H('dish', 1.1, 'clang', .4), H('star', .1, 'ding', 1568), H('star', .5, 'ding', 1046), H('send', .45, 'knock', 1.3), H('send', .5, 'clang', .3), H('send', .58, 'whoosh', .8), H('send', .6, 'boom', .8), *[H('why', .1 + i * .225, 'click') for i in range(9)], H('why', .3, 'pop', 700), H('why', 1.3, 'pop', 760),
        H('light', .0, 'whoosh', 1.0), H('light', .9, 'whoosh', 1.0), H('light', .0, 'hum', 2.2, 110), H('fast', .0, 'hum', 1.0, 70), H('fast', .35, 'whoosh', .4), *[H('still', .55 * i, 'pop', 420 + 60 * i) for i in range(1, 5)], *[H('still', .1 + i * .2, 'click') for i in range(11)],
        *[H('waits', .1 + i * .22, 'knock', .5) for i in range(4)], *[H('guitar', .05 + i * .14, 'ding', (392, 494, 587, 784)[i % 4]) for i in range(6)], H('grows', .15, 'whoosh', .4), H('grows', .65, 'pop', 420), H('loses', .35, 'pop', 360), H('loses', .4, 'whoosh', .7), *[H('hears', .1 + i * .3, 'ding', 1046 + 130 * (i % 2)) for i in range(6)], H('ha', .0, 'boom', .6), *[H('ha', .05 + i * .14, 'pop', 620 + 90 * (i % 3)) for i in range(4)], H('reply', .35, 'whoosh', .5), H('four', .0, 'whoosh', 1.0),
        H('older', .1, 'crickets', 1.6), H('older', 1.0, 'ding', 523), *[H('beeps', b, 'ding', 1568) for b in (1.0, 1.38, 1.76)], H('beeps', 1.02, 'rattle', .2), H('grabs', .1, 'whoosh', .25), H('grabs', .42, 'knock', 1.0), H('answer', .1, 'pop', 420), H('answer', .85, 'pop', 620), H('answer', .9, 'ding', 1046), H('ohno', .3, 'boom', .9), H('ohno', .32, 'ding', 262), H('cta', .2, 'pop', 520), H('cta', 1.2, 'pop', 640), H('cta', 2.7, 'ding', 1318)]
def counter(t):
    P = 'YEARS WAITED'; y = lambda a, b, k, d: f'{a + (b - a) * max(0, min(1, (t - T[k]) / d)):.1f}'
    if t < T['old']: return None
    if t < T['timing']: return ('AGE OF THIS JOKE', '4 YEARS', None)
    if t < T['send'] + .5: return None
    if t < T['light']: return (P, '0.0', None)
    if t < T['still']: return ('SPEED OF LIGHT', '186,000', 'MILES A SECOND')
    if t < T['waits']: return ('TRIP TIME', y(0, 4.2, 'still', 2.35) + ' YEARS', 'ONE WAY')
    if t < T['hears']: return (P, y(0, 4.2, 'waits', 4.3), None)
    if t < T['reply'] + .4: return (P, '4.2', None)
    if t < T['older']: return (P, y(4.2, 8.5, 'reply', 2.1), None)
    if t < T['cta']: return (P, '8.5', None)
    return None
