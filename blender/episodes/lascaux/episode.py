"""A Dog Sniffed a Hole. It Hid a 17,000-Year-Old Secret. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('bull', 2.95), ('big', 1.8), ('look', 1.75), ('credit', 1.0), ('france', 1.8), ('marcel', 2.0), ('sniff', 2.9), ('hole', 2.75), ('legend', 2.8), ('friends', 2.8), ('shaft', 3.0), ('treasure', 1.25), ('horses', .8), ('deer', .65), ('bulls', .7), ('run', 1.9), ('hundreds', 1.85), ('age', 2.4), ('crowd', 1.25), ('breath', 2.5), ('closed', 2.7), ('copy', 2.6), ('visit', 2.3), ('good', 1.25), ('cta', 3.6)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.03, T['credit'] + .08, T['france'] + .03, T['legend'] + .03, T['treasure'] + .03, T['hundreds'] + .05, T['crowd'] + .03, T['good'] + .12, T['cta'] + .25]
BPM = 96
CHORDS = [(45, 52, 57, 60), (41, 48, 53, 57), (48, 55, 60, 64), (43, 50, 55, 59)]
QUIET = [(0, T['big'], .3), (T['treasure'], T['horses'], .25), (T['closed'] + 1.0, T['copy'], .4)]
TAG = (T['cta'] + .15, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [(0, 'hum', 2.9, 70), (.1, 'rattle', .4), (.55, 'click'), (.60, 'whoosh', .4), (.8, 'ding', 440), (1.7, 'boom'), H('big', .0, 'boom'), H('big', .05, 'whoosh', 1.0), H('big', .3, 'ding', 523), H('big', .5, 'ding', 659), H('big', .7, 'ding', 784), H('look', .55, 'pop', 320), H('look', .6, 'boom'), H('credit', .05, 'pop', 620), H('credit', .35, 'ding', 1046), H('credit', .5, 'ding', 1318),
        H('france', -.08, 'rewind', .5), H('france', .5, 'pop', 420), H('france', .8, 'ding', 784), *[H('marcel', .1 + i * .30, 'knock', .4) for i in range(6)], H('marcel', 1.0, 'pop', 520), *[H('sniff', .1 + i * .19, 'rattle', .08) for i in range(14)], H('sniff', .6, 'whoosh', .3), H('sniff', 1.8, 'whoosh', .3), *[H('hole', .1 + i * .21, 'rattle', .08) for i in range(12)], H('hole', .4, 'hum', 2.0, 65), H('hole', .6, 'boom'),
        H('legend', .0, 'rattle', .4), *[H('legend', .4 + i * .09, 'click') for i in range(15)], H('legend', 1.78, 'pop', 700), H('legend', 1.95, 'ding', 1174), *[H('friends', .05 + i * .30, 'knock', .5) for i in range(9)], H('friends', 1.3, 'ding', 784), H('shaft', .0, 'whoosh', 1.4), *[H('shaft', .2 + i * .33, 'rattle', .22) for i in range(8)], H('shaft', 1.5, 'whoosh', 1.3), H('shaft', 2.85, 'boom'),
        H('treasure', .15, 'pop', 260), H('treasure', .5, 'pop', 220), H('horses', .0, 'boom'), H('deer', .0, 'boom'), H('bulls', .0, 'boom'), H('horses', .1, 'ding', 659), H('deer', .1, 'ding', 784), H('bulls', .1, 'ding', 988), *[H('run', .0 + i * .115, 'knock', .5 + .2 * (i % 3 == 0)) for i in range(16)], H('run', 0, 'whoosh', 1.7), *[H('hundreds', .03 + i * .085, 'pop', 420 + 45 * (i % 7)) for i in range(15)], H('hundreds', 1.35, 'boom'), H('hundreds', 1.4, 'ding', 1046), H('age', -.05, 'rewind', .4), *[H('age', .3 + i * .45, 'rattle', .14) for i in range(4)], H('age', .9, 'pop', 300), H('age', 1.0, 'ding', 784),
        *[H('crowd', d, 'click') for d in (.24, .69, .99)], *[H('crowd', d, 'ding', 1568) for d in (.25, .7, 1.0)], *[H('crowd', .05 + i * .17, 'knock', .35) for i in range(7)], H('breath', .0, 'wind', 2.3), *[H('breath', .6 + i * .16, 'pop', 200 + 25 * (i % 4)) for i in range(11)], H('closed', .2, 'hum', .9, 80), H('closed', 1.0, 'boom'), H('closed', 1.02, 'knock', 1.5), H('closed', 1.33, 'knock', 1.0), H('closed', 1.38, 'rattle', .3), H('closed', 2.0, 'pop', 300),
        H('copy', .0, 'whoosh', .4), H('copy', .3, 'pop', 300), H('copy', 1.45, 'pop', 620), H('copy', 1.5, 'ding', 1046), *[H('copy', .1 + i * .25, 'click') for i in range(9)], H('visit', .05, 'ding', 659), H('visit', .3, 'ding', 784), H('visit', .7, 'pop', 480), *[H('good', .1 + i * .24, 'rattle', .08) for i in range(4)], H('good', .5, 'ding', 1174), H('good', .65, 'ding', 1568), *[H('cta', .03 + i * .12, 'rattle', .10) for i in range(9)], H('cta', 1.2, 'pop', 620), H('cta', 1.35, 'ding', 1046), H('cta', 1.5, 'ding', 1318), *[H('cta', 1.7 + i * .45, 'pop', 360) for i in range(3)]]
def counter(t):
    P = 'PAINTINGS FOUND'; n = lambda a, b, k, d: str(round(a + (b - a) * ease((t - T[k]) / d)))
    if t < T['big']: return (P, '0', None)
    if t < T['credit']: return (P, '1', '17 FEET LONG')
    if t < T['france']: return ('FOUND BY', 'ROBOT', None)
    if t < T['legend']: return (P, '0', None)
    if t < T['shaft']: return None
    if t < T['treasure']: return ('FEET DOWN', n(0, 50, 'shaft', 2.9), None)
    if t < T['horses']: return ('TREASURE', '0', None)
    if t < T['hundreds']: return (P, str(4 + int((t - T['horses']) * 13)), None)
    if t < T['age']: return (P, n(58, 600, 'hundreds', 1.4), 'AND MORE')
    if t < T['crowd']: return ('YEARS AGO', n(0, 17000, 'age', 1.5) if t < T['age'] + 1.5 else '17,000', 'AT LEAST')
    if t < T['closed']: return None
    if t < T['copy']: return None
    return None
