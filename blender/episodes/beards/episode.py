"""This King Put a Tax on Beards. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('chase', 3.05), ('crime', 1.25), ('beard', 1.6), ('russia', 3.4), ('peter', 2.7), ('chins', 2.55), ('tax', 1.8), ('faces', 1.0), ('merchant', 4.25), ('gate', 3.25), ('token', 4.05), ('says', 1.7), ('shave', 2.3), ('public', 1.65), ('edge', 4.0), ('burden', 3.05), ('until', 3.7), ('longer', 1.6), ('cta', 4.2)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.05, T['russia'] + .05, T['tax'] + .05, T['merchant'] + .05, T['token'] + .05, T['shave'] + .05, T['edge'] + .05, T['until'] + .05, T['cta'] + .15]
BPM = 122
CHORDS = [(50, 57, 62, 65), (55, 58, 62, 67), (57, 61, 64, 69), (50, 57, 62, 65)]
QUIET = [(T['beard'] + .05, T['beard'] + .5, .25), (T['public'], T['public'] + .8, .3)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [*[(.06 + i * .18, 'knock', .3) for i in range(16)], (.2, 'whoosh', .4), (1.4, 'whoosh', .4), (2.3, 'whoosh', .4), (0, 'wind', 3.0), H('crime', .05, 'boom'), H('crime', .05, 'knock', 1.0), H('beard', .15, 'whoosh', .4), H('beard', .6, 'ding', 523),
        H('russia', -.1, 'rewind', .5), H('russia', .3, 'ding', 392), H('russia', 1.1, 'ding', 330), H('russia', 1.9, 'ding', 392), H('russia', 0, 'wind', 3.3), *[H('peter', .1 + i * .3, 'knock', .6) for i in range(3)], H('peter', .9, 'rattle', .3), H('peter', 1.35, 'ding', 1046), H('peter', 1.7, 'ding', 1174), *[H('chins', .55 + .35 * i, 'ding', 1568 + 200 * i) for i in range(3)], H('chins', 1.65, 'pop', 180),
        H('tax', .9, 'boom'), H('tax', .92, 'knock', 1.3), H('faces', .2, 'click'), H('faces', .25, 'pop', 420), *[H('merchant', .55 + i * .12, 'ding', 1568 + 130 * (i % 4)) for i in range(20)], H('merchant', 3.2, 'clang', .5), H('gate', .6, 'pop', 420), H('gate', 1.25, 'ding', 1568), H('gate', 1.75, 'rattle', .4), *[H('gate', 2.0 + i * .28, 'knock', .3) for i in range(4)],
        H('token', .35, 'whoosh', .6), H('token', 1.75, 'click'), H('token', 1.8, 'ding', 1318), H('token', 2.15, 'ding', 1760), H('token', 3.2, 'ding', 1568), H('says', 0, 'whoosh', .6), H('says', .8, 'ding', 988), *[H('shave', .1 + i * .07, 'pop', 520 + 60 * (i % 4)) for i in range(8)], *[H('shave', 1.05 + i * .2, 'whoosh', .15) for i in range(6)], H('public', .05, 'boom'), H('public', .8, 'pop', 240),
        H('edge', 0, 'hum', 3.9, 70), *[H('edge', .2 + i * .25, 'click') for i in range(14)], H('burden', 0, 'rattle', 3.0), *[H('burden', .1 + i * .38, 'knock', .25) for i in range(8)], H('burden', 1.5, 'pop', 860), H('burden', 1.65, 'pop', 980), H('until', .1, 'wind', 2.9), H('until', .1, 'whoosh', 2.2), H('until', 2.98, 'boom'), H('until', 3.0, 'knock', 1.0),
        H('longer', .05, 'ding', 1318), *[H('longer', .1 + i * .13, 'pop', 420 + 80 * (i % 4)) for i in range(11)], H('cta', .2, 'ding', 784), H('cta', .9, 'pop', 420), H('cta', 2.0, 'pop', 300)]
def counter(t):
    L = 'BEARD TAX'; n = lambda a, b, k, d: str(round(a + (b - a) * ease((t - T[k]) / d)))
    if t < T['crime']: return ('CRIME', 'HAS A BEARD', None)
    if t < T['russia']: return None
    if t < T['peter']: return ('RUSSIA', 'AROUND 1700', 'TRUE STORY')
    if t < T['merchant']: return None
    if t < T['gate']: return (L, n(0, 100, 'merchant', 2.6) + ' RUBLES', 'A YEAR')
    if t < T['token']: return (L, '1 COIN', 'PER VISIT')
    if t < T['shave']: return None
    if t < T['edge']: return ('NOT PAID', 'SHAVED', None)
    if t < T['until']: return None
    if t < T['longer']: return ('YEAR', n(1705, 1772, 'until', 2.9), None)
    return None
