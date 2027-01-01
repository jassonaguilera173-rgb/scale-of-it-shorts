"""He Delivered a Pizza to Space. By Ladder. Times are seconds in the finished video. The counter is height in miles."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hook', 2.65), ('come', 2.6), ('face', 2.75), ('phone', 3.75), ('up', 1.6), ('climb', 3.15), ('everest', 2.3), ('boil', 4.55), ('suit', 1.4), ('space', 3.25), ('fall', 3.85), ('hold', 2.7), ('pass', 2.8), ('orbit', 3.4), ('catch', 1.55), ('star', 2.75), ('cta', 3.95)]
TEMPO = 1.0
STARTS = [.05, 8.05, 13.4, 16.6, 18.9, 24.85, 32.0, 37.5, 40.85, 42.4, 45.15]
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
BPM = 118
CHORDS = [(55, 59, 62, 67), (52, 55, 59, 64), (48, 55, 60, 64), (50, 54, 57, 62)]
QUIET = [(T['boil'] + 2.6, T['boil'] + 4.0, .25), (T['pass'] + 1.9, T['pass'] + 2.75, .0), (T['star'] + .2, T['star'] + 2.6, .3)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'boom'), (0, 'wind', 2.6), (.5, 'rattle', .5), (T['come'] - .1, 'whoosh', .6), (T['come'], 'engine', 2.6, 40), (T['come'] + .9, 'whoosh', 1.6), (T['face'], 'engine', 2.7, 62), (T['face'] + 1.3, 'whoosh', 1.4), (T['phone'] - .15, 'rewind', .5), (T['phone'] + .25, 'bell'), (T['phone'] + .6, 'ding', 1046), (T['phone'] + 2.95, 'pop', 420), (T['phone'] + 3.1, 'ding', 1318), (T['up'] + .2, 'whoosh', 1.2),
        *[(T['climb'] + .1 + i * .5, 'knock', .5) for i in range(6)], (T['everest'] - .1, 'whoosh', .6), (T['everest'], 'wind', 2.3), (T['everest'] + .7, 'pop', 620), (T['boil'], 'wind', 2.0), (T['boil'] + 1.9, 'pop', 520), *[(T['boil'] + 2.7 + i * .11, 'pop', 300 + 60 * (i % 5)) for i in range(11)], (T['boil'] + 3.95, 'whoosh', .5), (T['boil'] + 3.95, 'pop', 180), (T['suit'] + .52, 'clang'), (T['suit'] + .56, 'click'),
        (T['space'], 'hum', 3.2, 48), (T['space'] + .9, 'whoosh', .6), (T['space'] + 2.3, 'pop', 220), (T['fall'] + .55, 'pop', 480), (T['fall'] + 1.03, 'pop', 440), (T['fall'] + 1.51, 'pop', 400), (T['fall'] + 2.9, 'boom'), (T['fall'] + 2.95, 'rattle', .7), (T['hold'] + .8, 'ding', 1174), (T['hold'] + 1.9, 'pop', 520), (T['pass'] + .9, 'engine', .9, 80), (T['pass'] + 1.45, 'whoosh', .8), (T['pass'] + 1.72, 'boom'), (T['pass'] + 2.3, 'pop', 180),
        (T['orbit'] - .1, 'whoosh', .7), (T['orbit'] + .4, 'whoosh', 1.4), (T['orbit'] + 1.9, 'whoosh', 1.4), (T['catch'], 'whoosh', .8), (T['catch'] + .86, 'pop', 520), (T['catch'] + .9, 'ding', 1318), (T['star'] + .3, 'pop', 340), (T['star'] + .6, 'ding', 660), (T['star'] + 1.7, 'pop', 160), (T['cta'], 'ding', 784), (T['cta'] + .15, 'whoosh', .4), (T['cta'] + 2.75, 'whoosh', 1.0), (T['cta'] + 3.0, 'wind', .9)]
def counter(t):
    u = lambda a, b, k: a + (b - a) * ease(k); H = 'HEIGHT'; mi = lambda v: f'{v:.1f} MILES' if v < 20 else f'{round(v)} MILES'
    if t < T['come']: return (H, '250 MILES', None)
    if t < T['phone']: return ('COMING AT', '17,500 MPH', None)
    if t < T['climb']: return (H, '0 MILES', None)
    if t < T['everest']: return (H, f'{round(1 + (t - T["climb"]) * 1.0)} FEET', '1 RUNG A SECOND')
    if t < T['boil']: return (H, mi(u(5.4, 5.7, (t - T['everest']) / 2)), '8 HOURS')
    if t < T['space']: return (H, mi(u(11.6, 11.9, (t - T['boil']) / 2)), '17 HOURS')
    if t < T['fall']: return (H, f'{round(u(62, 65, (t - T["space"]) / 3))} MILES', 'DAY 4')
    if t < T['hold']: return ('GRAVITY', '97%', 'DAY 4')
    if t < T['orbit']: return (H, '250 MILES', 'DAY 16')
    if t < T['catch']: return ('NEXT PASS', f'{max(0, round(90 - 90 * (t - T["orbit"]) / 3.2))} MIN', None)
    if t < T['star']: return (H, '250 MILES', 'DAY 16')
    return None
