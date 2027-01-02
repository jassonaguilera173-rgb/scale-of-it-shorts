"""A Bakery Bill Started a War. Times are seconds in the finished video."""
SHOTS = [('fleet', 1.9), ('fort', 1.5), ('about', 1.35), ('started', 1.9), ('baker', 3.9), ('mexico', 2.7), ('looted', 2.15), ('worth', 2.7), ('asks', 1.9), ('no', 1.25), ('king', 1.8), ('adds', 2.3), ('bill', 2.0), ('six', 1.55), ('still', 1.35), ('ships', 1.8), ('port', 1.0), ('war', 1.5), ('pen', 1.5), ('shake', 1.65), ('never', 1.7), ('back', 1.65), ('angry', 1.95), ('tip', 1.85), ('cta', 4.1)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.03, T['started'] + .08, T['baker'] + .03, T['worth'] + .05, T['no'] + .05, T['adds'] + .05, T['port'] + .03, T['never'] + .05, T['tip'] + .1, T['cta'] + .15]
BPM = 112
CHORDS = [(48, 55, 60, 64), (43, 50, 55, 59), (45, 52, 57, 60), (41, 48, 53, 57)]
QUIET = [(T['never'], T['back'], .2)]
TAG = (T['cta'] + .15, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [*[H('fleet', .1 + i * .42, 'boom', .8) for i in range(4)], H('fort', .25, 'boom', .7), H('fort', .9, 'boom', .6), H('about', .05, 'ding', 1046), H('about', .5, 'pop', 620), H('started', .3, 'whoosh', .25), H('started', .7, 'ding', 1318), *[H('baker', .3 + .2 * i, 'pop', 560 + 45 * i) for i in range(12)], H('baker', 2.9, 'ding', 1318), H('mexico', .1, 'whoosh', .5), H('mexico', 1.2, 'ding', 784), H('mexico', 1.5, 'ding', 988), H('looted', .05, 'whoosh', .35), H('looted', .4, 'pop', 300),
        H('worth', .5, 'whoosh', .25), H('worth', .75, 'knock', 1.2), H('worth', .8, 'clang', .3), H('worth', 1.7, 'ding', 1046), *[H('asks', .15 + i * .07, 'click') for i in range(14)], H('asks', .1, 'whoosh', .9), H('asks', 1.2, 'ding', 1568), H('no', .42, 'knock', 1.5), H('no', .43, 'boom', .5), H('king', .2, 'ding', 784), H('king', .35, 'ding', 988), H('king', 1.1, 'pop', 420), *[H('adds', .08 + i * .12, 'whoosh', .14) for i in range(14)], H('adds', 1.8, 'pop', 340),
        H('bill', .0, 'whoosh', 1.6), *[H('bill', .1 + i * .18, 'knock', .6) for i in range(9)], H('six', .05, 'boom', .9), H('six', .1, 'ding', 1568), *[H('still', .30 + .26 * i, 'knock', 1.4) for i in range(4)], H('ships', .0, 'whoosh', 1.4), H('ships', .3, 'ding', 523), H('port', .1, 'whoosh', .5), H('port', .6, 'ding', 784), H('war', .05, 'boom', .8), H('war', .67, 'knock', 1.4), *[H('pen', .15 + i * .11, 'click') for i in range(10)], H('pen', 1.2, 'ding', 1046), *[H('shake', .1 + i * .21, 'knock', .5) for i in range(5)],
        H('never', .15, 'rattle', .35), *[H('never', .6 + i * .09, 'click') for i in range(11)], H('back', .0, 'whoosh', .7), *[H('back', .1 + i * .55, 'knock', .6) for i in range(3)], *[H('angry', .05 + i * .22, 'whoosh', .16) for i in range(6)], H('angry', .2, 'pop', 300), H('tip', .77, 'clang', .4), H('tip', .78, 'ding', 1568), H('tip', .9, 'pop', 700), H('cta', .2, 'pop', 520), H('cta', 1.4, 'whoosh', .3), H('cta', 1.75, 'ding', 1046), H('cta', 3.2, 'ding', 1318)]
def counter(t):
    n = lambda a, b, k, d: f'{round(a + (b - a) * max(0, min(1, (t - T[k]) / d))):,}'
    P = 'THE BILL'
    if t < T['baker']: return None
    if t < T['worth']: return ('YEAR', '1832', 'TRUE STORY')
    if t < T['asks']: return ('THE SHOP IS WORTH', 'UNDER 1,000', 'PESOS')
    if t < T['adds']: return (P, n(1000, 60000, 'asks', 1.1), 'PESOS')
    if t < T['port']: return (P, n(60000, 600000, 'bill', 1.9), 'PESOS')
    if t < T['never']: return ('YEAR', '1838' if t < T['pen'] else '1839', None)
    if t < T['tip']: return ('PAID SO FAR', '0', 'PESOS')
    return None
