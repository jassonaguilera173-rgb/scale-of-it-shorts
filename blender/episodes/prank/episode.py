"""This Prank Shut Down a London Street. Times are seconds in the finished video."""
SHOTS = [('bakers', 1.05), ('coffin', .75), ('duke', .9), ('all', 2.85), ('nobody', 2.0), ('window', 3.75), ('london', 2.0), ('points', 3.0), ('bet', 3.35), ('letters', 3.1), ('five', 1.45), ('knock', 1.1), ('sweeps', 1.35), ('didnt', 1.95), ('coal', .9), ('cakes', 1.0), ('pianos', .85), ('butchers', 1.2), ('lobsters', 1.0), ('tarts', 2.3), ('bank', 2.4), ('duketwo', 1.3), ('police', 1.8), ('wins', 1.4), ('caught', 1.5), ('novel', 2.8), ('cta', 3.7)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.03, T['window'] + .08, T['london'] + .05, T['letters'] + .08, T['five'] + .05, T['coal'] + .03, T['bank'] + .05, T['wins'] + .08, T['caught'] + .05, T['cta'] + .15]
BPM = 116
CHORDS = [(48, 55, 60, 64), (45, 52, 57, 60), (41, 48, 53, 57), (43, 50, 55, 59)]
QUIET = [(T['five'], T['sweeps'], .35)]
TAG = (T['cta'] + .15, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [*[H('bakers', .05 + i * .16, 'knock', .6) for i in range(6)], H('bakers', .02, 'boom', .6), H('coffin', .0, 'whoosh', .35), H('coffin', .1, 'knock', .9), H('duke', .05, 'ding', 784), H('duke', .2, 'ding', 1046), H('all', .0, 'boom', 1.0), *[H('all', .15 + i * .17, 'pop', 340 + 45 * (i % 6)) for i in range(15)], H('nobody', .1, 'pop', 300), H('nobody', .9, 'pop', 360),
        H('window', -.05, 'rewind', .5), *[H('window', 1.0 + i * .28, 'pop', 620 + 40 * (i % 3)) for i in range(7)], H('london', .05, 'whoosh', .6), H('london', .5, 'ding', 523), H('points', .4, 'whoosh', .3), H('points', .9, 'ding', 1046), H('bet', .5, 'pop', 420), H('bet', 1.5, 'whoosh', .4), H('bet', 1.9, 'ding', 1318), H('bet', 2.0, 'boom', .7),
        *[H('letters', .1 + i * .11, 'whoosh', .12) for i in range(25)], *[H('letters', .2 + i * .24, 'click') for i in range(11)], H('five', .1, 'ding', 392), H('five', .6, 'ding', 392), H('knock', .25, 'knock', 1.2), H('knock', .60, 'knock', 1.2), H('sweeps', .05, 'pop', 420), H('sweeps', .3, 'pop', 480), H('sweeps', .55, 'pop', 540), H('didnt', .3, 'pop', 300),
        H('coal', .02, 'rattle', .8), H('coal', .1, 'boom', .6), H('cakes', .05, 'pop', 700), H('cakes', .25, 'pop', 780), H('cakes', .45, 'pop', 860), H('pianos', .1, 'boom', .8), H('pianos', .12, 'clang', .5), H('pianos', .6, 'clang', .4), *[H('butchers', .05 + i * .14, 'knock', .6) for i in range(8)], *[H('lobsters', .05 + i * .09, 'click') for i in range(10)],
        H('tarts', .0, 'whoosh', .8), *[H('tarts', .1 + i * .08, 'pop', 380 + 50 * (i % 7)) for i in range(21)], H('tarts', 1.85, 'boom', .8), H('bank', .3, 'ding', 1046), *[H('bank', .2 + i * .4, 'knock', .5) for i in range(5)], H('duketwo', .1, 'ding', 784), H('duketwo', .4, 'whoosh', .3), H('police', .1, 'knock', 1.1), H('police', .3, 'ding', 330), H('police', .9, 'rattle', .4),
        H('wins', .1, 'pop', 700), H('wins', .2, 'ding', 1318), H('wins', .5, 'ding', 1568), *[H('caught', .1 + i * .28, 'click') for i in range(5)], H('novel', .2, 'whoosh', .4), H('novel', 1.7, 'pop', 420), H('novel', 1.8, 'ding', 1046), H('cta', .9, 'rattle', .8), H('cta', 1.7, 'knock', 1.2), H('cta', 1.75, 'clang', .4), H('cta', 2.8, 'ding', 1318)]
def counter(t):
    P = 'DELIVERIES'
    if t < T['window']: return ('THINGS SHE ORDERED', '0', None)
    if t < T['london']: return None
    if t < T['letters']: return ('LONDON', '1810', 'TRUE STORY')
    if t < T['five']:
        u = max(0, min(1, (t - T['letters'] - .1) / 2.3)); return ('LETTERS', f'{round(1000 * u):,}' + ('+' if u == 1 else ''), None)
    if t < T['sweeps']: return ('TIME', '5:00 AM', None)
    if t < T['coal']: return (P, str(1 + sum(t >= T['sweeps'] + a for a in (.3, .55))), None)
    if t < T['tarts']: return (P, f"{round(3 + 90 * (t - T['coal']) / (T['tarts'] - T['coal']))}", None)
    if t < T['bank']: return ('RASPBERRY TARTS', f"{round(2500 * max(0, min(1, (t - T['tarts']) / 1.8))):,}", None)
    if t < T['wins']: return (P, 'LOST COUNT', None)
    if t < T['caught']: return ('BET', 'WON', None)
    if t < T['novel']: return ('ARRESTS', '0', None)
    return None
