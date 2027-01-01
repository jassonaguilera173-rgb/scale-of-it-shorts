"""An 11-Year-Old Named Pluto at Breakfast. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hook', 2.0), ('blank', 1.75), ('toast', 2.15), ('oxford', 3.65), ('news', 3.7), ('scope', 2.4), ('noname', 1.3), ('myths', 1.85), ('why', 1.7), ('king', 1.4), ('nice', 2.7), ('hers', 1.55), ('cable', 1.95), ('official', 1.95), ('probe', 3.75), ('dust', 2.05), ('photo', 4.1), ('kept', 1.2), ('say', 1.75), ('cta', 4.1)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.05, T['oxford'] + .05, T['myths'] + .05, T['nice'] + .05, T['cable'] + .05, T['probe'] + .05, T['photo'] + .05, T['say'] + .05, T['cta'] + .15]
BPM = 100
CHORDS = [(53, 57, 60, 65), (50, 57, 62, 65), (46, 53, 58, 62), (48, 55, 60, 64)]
QUIET = [(T['why'] + .6, T['why'] + 1.3, .25), (T['photo'] + 2.2, T['photo'] + 3.2, .3)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [(0, 'hum', 2.0, 110), (.1, 'ding', 1318), (.5, 'ding', 1568), (1.0, 'ding', 1760), H('blank', 0, 'whoosh', .9), H('blank', 0, 'hum', 1.7, 62), H('toast', .6, 'rattle', .25), H('toast', .95, 'pop', 360), H('toast', 1.2, 'pop', 320), H('toast', 1.45, 'pop', 340),
        H('oxford', -.1, 'rewind', .5), H('oxford', .5, 'ding', 523), H('oxford', 1.3, 'ding', 440), H('oxford', 2.1, 'ding', 392), H('oxford', 0, 'wind', 3.0), H('news', .1, 'rattle', .4), H('news', 2.0, 'rattle', .25), H('scope', 0, 'hum', 2.4, 74), H('scope', .5, 'whoosh', .5), H('scope', 1.05, 'ding', 1568), H('noname', .25, 'whoosh', .4), H('noname', .9, 'pop', 300),
        H('myths', .1, 'knock', .5), H('myths', .75, 'pop', 420), H('why', .15, 'pop', 520), H('why', .95, 'ding', 1318), H('why', 1.05, 'ding', 1760), H('king', 0, 'boom'), H('king', .1, 'whoosh', .8), H('king', .8, 'pop', 180), H('king', .95, 'pop', 200), H('king', 1.1, 'pop', 170),
        *[H('nice', 1.05 + i * .22, 'pop', 300 - 30 * i) for i in range(3)], H('nice', .1, 'rattle', .4), H('hers', .03, 'boom'), H('hers', .05, 'whoosh', .4), H('hers', .35, 'rattle', .4), H('hers', .9, 'pop', 480), *[H('cable', .15 + i * .09, 'click') for i in range(15)], H('cable', 1.5, 'ding', 1174), H('official', .90, 'boom'), H('official', .92, 'knock', 1.2), H('official', 1.1, 'ding', 1318),
        H('probe', 0, 'hum', 3.7, 58), H('probe', .3, 'whoosh', 2.2), *[H('probe', 2.4 + i * .8, 'click') for i in range(2)], H('probe', 3.2, 'ding', 988), H('dust', 0, 'hum', 2.0, 62), *[H('dust', .1 + i * .17, 'click') for i in range(11)], H('dust', 1.45, 'ding', 1568), H('photo', .2, 'pop', 420), H('photo', .9, 'click'), H('photo', 1.35, 'whoosh', .7), H('photo', 2.2, 'boom'),
        *[H('kept', .1 + i * .18, 'pop', 620 + 80 * i) for i in range(5)], H('kept', .1, 'ding', 1046), H('kept', .3, 'ding', 1318), H('say', .1, 'pop', 480), H('say', .5, 'whoosh', .8), H('say', 1.1, 'ding', 1174), H('cta', .15, 'ding', 784), H('cta', .8, 'pop', 360), H('cta', 1.6, 'pop', 420), H('cta', 2.6, 'ding', 1046)]
def counter(t):
    L = 'DAYS SINCE THE IDEA'; n = lambda a, b, k, d: str(round(a + (b - a) * ease((t - T[k]) / d)))
    if t < T['oxford']: return None
    if t < T['news']: return ('OXFORD, ENGLAND', 'MARCH 1930', 'TRUE STORY')
    if t < T['why'] + .95: return None
    if t < T['nice']: return (L, '0', None)
    if t < T['cable']: return None
    if t < T['official']: return (L, n(0, 30, 'cable', 1.9), None)
    if t < T['probe']: return (L, n(30, 48, 'official', .9), None)
    if t < T['dust']: return ('YEARS LATER', n(0, 85, 'probe', 1.6), None)
    return None
