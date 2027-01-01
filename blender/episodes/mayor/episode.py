"""This Cat Was Mayor for 20 Years. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('fall', 2.3), ('oily', 2.4), ('politics', 2.55), ('town', 2.5), ('vacant', 2.3), ('kitten', 4.4), ('walk', 3.45), ('glass', 3.0), ('ledge', 2.25), ('truck', 2.8), ('medal', 2.55), ('vet', 2.6), ('bill', 2.45), ('back', 2.55), ('years', 1.0), ('promise', 2.95), ('cta', 5.5)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.05, T['politics'] + .05, T['town'] + .05, T['walk'] + .05, T['ledge'] + .05, T['medal'] + .05, T['back'] + .05, T['promise'] + .05, T['cta'] + .1]
BPM = 112
CHORDS = [(50, 57, 62, 66), (55, 59, 62, 67), (47, 54, 59, 62), (45, 52, 57, 61)]
QUIET = [(T['medal'], T['vet'], .12), (T['promise'] + 1.0, T['promise'] + 1.9, .4)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [(0, 'clang', .5), (.15, 'whoosh', .8), (.6, 'clang', .8), (.93, 'splash'), (.95, 'boom'), H('oily', .1, 'pop', 300), *[H('oily', .5 + i * .37, 'pop', 620 - 30 * i) for i in range(5)], H('oily', .6, 'ding', 1318), H('politics', -.1, 'rewind', .5), H('politics', .9, 'click'), H('politics', 1.7, 'click'), H('politics', .3, 'rattle', .6),
        H('town', 0, 'wind', 2.5), H('town', .2, 'ding', 784), H('vacant', .1, 'hum', 1.4, 60), H('vacant', 1.45, 'pop', 420), H('kitten', .3, 'whoosh', 1.4), H('kitten', 1.8, 'clang', .6), H('kitten', 1.85, 'ding', 1046), H('kitten', 2.0, 'ding', 1318), *[H('kitten', 2.1 + i * .17, 'click') for i in range(13)],
        *[H('walk', .1 + i * .26, 'click') for i in range(12)], H('walk', .6, 'pop', 480), H('walk', 1.5, 'pop', 560), H('walk', 2.7, 'bell'), H('glass', .1, 'ding', 1568), *[H('glass', .8 + i * .26, 'pop', 760) for i in range(6)], H('ledge', .1, 'click'), H('ledge', .5, 'click'), H('ledge', .9, 'click'), H('ledge', 1.38, 'rattle', .8), H('ledge', 1.4, 'whoosh', .4),
        H('truck', 0, 'hum', 2.8, 70), H('truck', .1, 'rattle', 2.2), H('truck', .9, 'pop', 380), H('truck', 1.5, 'pop', 420), H('medal', .5, 'clang', .8), H('medal', .9, 'ding', 1174), H('medal', 1.25, 'ding', 988), H('medal', 1.72, 'knock', .6), H('medal', 0, 'wind', 2.5),
        *[H('vet', .1 + i * .55, 'ding', 1760) for i in range(5)], *[H('vet', .22 * (i + 1), 'click') for i in range(8)], *[H('bill', .25 + i * .11, 'ding', 1568 + 210 * (i % 4)) for i in range(18)], H('back', .1, 'ding', 784), H('back', .3, 'ding', 1046), *[H('back', .2 + i * .16, 'click') for i in range(13)], *[H('years', i * .08, 'click') for i in range(10)], H('years', .85, 'ding', 1318), H('promise', .3, 'pop', 300), H('promise', 1.9, 'pop', 420), H('promise', 1.95, 'ding', 988),
        *[H('cta', .6 + i * .13, 'pop', 420 + 60 * i) for i in range(5)], H('cta', 2.9, 'pop', 760), H('cta', 3.0, 'ding', 1318)]
def counter(t):
    L = 'DAYS IN OFFICE'; n = lambda a, b, k, d: f'{round(a + (b - a) * ease((t - T[k]) / d)):,}'
    if t < T['politics']: return ('TRUE STORY', 'MAYOR STUBBS', None)
    if t < T['town']: return None
    if t < T['vacant']: return ('TALKEETNA, ALASKA', 'ABOUT 900 PEOPLE', None)
    if t < T['kitten'] + 1.8: return (L, '0', '1997' if t >= T['kitten'] else None)
    if t < T['walk']: return (L, '1', '1997')
    if t < T['glass']: return (L, n(1, 1500, 'walk', 3.2), None)
    if t < T['ledge']: return (L, n(1500, 2800, 'glass', 2.8), None)
    if t < T['truck']: return (L, n(2800, 3900, 'ledge', 2.1), None)
    if t < T['medal']: return (L, n(3900, 5888, 'truck', 2.6), None)
    if t < T['vet']: return (L, '5,888', '2013')
    if t < T['bill']: return (L, n(5888, 5897, 'vet', 2.2), '2013')
    if t < T['back']: return (L, '5,897', '2013')
    if t < T['years']: return (L, n(5897, 6100, 'back', 2.3), None)
    if t < T['promise']: return (L, n(6100, 7308, 'years', .85), '2017')
    if t < T['cta']: return (L, '7,308', None)
    return None
