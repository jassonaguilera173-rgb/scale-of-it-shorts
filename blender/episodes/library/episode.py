"""George Washington's Library Book Is 221 Years Late. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('owe', 4.0), ('died', 2.65), ('visit', 2.7), ('york', 1.8), ('office', 3.2), ('borrow', 1.4), ('name', 3.0), ('never', 1.5), ('invent', 4.3), ('heap', 3.7), ('found', 2.9), ('sign', 1.2), ('shelf', 2.4), ('shock', 2.25), ('copy', 4.5), ('fine', 2.05), ('forgiven', 2.1), ('return', 1.05), ('cta', 4.1)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.05, T['visit'] + .05, T['york'] + .05, T['never'] + .05, T['invent'] + .05, T['heap'] + .05, T['shelf'] + .05, T['copy'] + .05, T['forgiven'] + .05, T['cta'] + .15]
BPM = 116
CHORDS = [(48, 55, 60, 64), (45, 52, 57, 60), (53, 57, 60, 65), (55, 59, 62, 67)]
QUIET = [(T['died'] + .1, T['died'] + .9, .3), (T['shelf'] + .2, T['shelf'] + 1.2, .4)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [*[(i * .11, 'click') for i in range(30)], (.1, 'rattle', 3.2), (2.25, 'pop', 300), (2.28, 'boom'), (2.35, 'ding', 1318), H('died', .9, 'knock', .6), H('died', 1.2, 'ding', 330), H('died', 1.9, 'pop', 980),
        H('visit', -.1, 'rewind', .6), *[H('visit', .1 + i * .3, 'knock', .4) for i in range(6)], H('visit', 1.8, 'ding', 784), H('york', .05, 'whoosh', .5), *[H('york', .15 + i * .3, 'knock', .3) for i in range(6)], H('office', .05, 'ding', 523), H('office', .2, 'ding', 659), H('office', .35, 'ding', 784), *[H('office', .9 + i * .38, 'pop', 420 + 60 * i) for i in range(5)], H('borrow', .3, 'knock', .8), H('borrow', .72, 'knock', .9), *[H('name', .55 + i * .17, 'click') for i in range(10)], H('name', 2.25, 'ding', 1046),
        *[H('never', .1 + i * .26, 'knock', .4) for i in range(5)], H('never', .2, 'whoosh', .6), H('invent', 1.15, 'ding', 1568), H('invent', 1.15, 'pop', 720), H('invent', 1.5, 'hum', 1.0, 92), H('invent', 2.4, 'hum', 1.3, 130), H('invent', 2.5, 'whoosh', .9), H('invent', 3.5, 'ding', 330), H('invent', 3.8, 'ding', 294),
        *[H('heap', .1 + i * .26, 'whoosh', .2) for i in range(14)], H('heap', .1, 'rattle', 3.4), H('found', .1, 'whoosh', .5), H('found', .6, 'ding', 784), H('found', .75, 'ding', 1046), H('found', 1.0, 'wind', .7), H('sign', .25, 'whoosh', .4), H('sign', .6, 'ding', 1318), *[H('shelf', .1 + i * .28, 'knock', .3) for i in range(3)], H('shelf', 1.3, 'pop', 240), *[H('shock', i * .09, 'click') for i in range(13)], H('shock', 1.15, 'boom'), H('shock', 1.18, 'ding', 1174),
        *[H('copy', .1 + i * .27, 'knock', .35) for i in range(4)], H('copy', 2.0, 'whoosh', .5), H('copy', 2.75, 'pop', 420), H('copy', 3.1, 'ding', 784), H('copy', 3.25, 'ding', 1046), H('fine', .72, 'rattle', .35), H('fine', .8, 'whoosh', .4), H('fine', .85, 'pop', 620), H('fine', .95, 'ding', 1318), H('fine', 1.1, 'ding', 1568), H('forgiven', .3, 'whoosh', .4), H('forgiven', .7, 'ding', 880), H('return', .2, 'whoosh', .4), H('return', .72, 'knock', 1.3), H('cta', .5, 'pop', 520), H('cta', 1.45, 'boom'), H('cta', 1.5, 'ding', 1046)]
def counter(t):
    n = lambda a, b, k, d: str(round(a + (b - a) * ease((t - T[k]) / d))); L = 'YEARS OVERDUE'
    if t < T['died']: return ('LATE FEE', '$' + format(round(300 * ease(t / 2.25)) * 1000, ','), None)
    if t < T['visit']: return None
    if t < T['name']: return ('NEW YORK', '1789', 'TRUE STORY')
    if t < T['invent']: return None
    if t < T['heap']: return (L, n(1, 144, 'invent', 4.0), None)
    if t < T['found']: return (L, '145', '1934')
    if t < T['shelf']: return None
    if t < T['shock']: return (L, n(145, 221, 'shelf', 2.3), '2010')
    if t < T['copy']: return (L, '221', '2010')
    if t < T['fine']: return ('2010', 'RETURNED', None)
    if t < T['cta']: return ('LATE FEE', '$0', 'FORGIVEN')
    return None
