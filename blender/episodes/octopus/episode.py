"""This Octopus Walked Out of His Aquarium. Times are seconds in the finished video. The counter is feet to the ocean."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hook', 3.0), ('hearts', 2.95), ('room', 2.3), ('pair', 4.5), ('lid', 3.0), ('beak', 4.5), ('squeeze', 2.7), ('climb', 1.2), ('floor', 2.6), ('drain', 3.1), ('pipe', 3.55), ('sea', 2.6), ('tracks', 3.15), ('search', 3.15), ('stayed', 2.1), ('free', 2.85), ('cta', 4.35)]
TEMPO = 1.0
STARTS = [.05, 6.05, 12.85, 15.85, 22.35, 26.75, 33.4, 36.0, 42.35, 44.4, 47.3]
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
BPM = 112
CHORDS = [(50, 57, 62, 65), (48, 55, 60, 64), (46, 53, 58, 62), (45, 52, 57, 61)]
QUIET = [(T['hearts'] + 1.9, T['hearts'] + 2.8, .3), (T['lid'] + 2.2, T['lid'] + 2.9, .2), (T['stayed'] + .1, T['stayed'] + 2.0, .15)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'boom'), *[(.15 + i * .31, 'pop', 300 + 40 * (i % 3)) for i in range(9)], *[(T['hearts'] + .12 + i * .17, 'ding', 660 + 130 * i) for i in range(3)], (T['hearts'] + 1.05, 'rattle', .6), (T['hearts'] + 2.1, 'pop', 420), (T['room'] - .1, 'whoosh', .6), (T['room'] + .1, 'ding', 784), (T['pair'] + 1.8, 'pop', 520), (T['pair'] + 2.1, 'pop', 580), (T['pair'] + 3.7, 'pop', 240),
        (T['lid'] - .1, 'whoosh', .5), (T['lid'], 'hum', 2.9, 60), (T['lid'] + .5, 'ding', 1046), (T['beak'] + 2.1, 'whoosh', .5), (T['beak'] + 3.25, 'ding', 988), (T['beak'] + 4.2, 'click'), (T['squeeze'] + .5, 'whoosh', 1.3), (T['squeeze'] + 1.9, 'pop', 180), *[(T['climb'] + .1 + i * .2, 'pop', 420 - 30 * i) for i in range(5)], *[(T['floor'] + .1 + i * .22, 'pop', 330 + 50 * (i % 3)) for i in range(11)],
        (T['drain'] + .2, 'clang', .5), (T['drain'] + 1.2, 'whoosh', 1.2), (T['drain'] + 2.6, 'pop', 150), (T['pipe'] - .1, 'whoosh', .8), (T['pipe'], 'waves', 3.5), (T['pipe'] + 1.0, 'whoosh', .9), (T['pipe'] + 2.1, 'whoosh', .9), (T['sea'] + .1, 'splash'), (T['sea'] + .15, 'boom'), (T['sea'] + .3, 'waves', 2.3),
        (T['tracks'], 'ding', 784), (T['tracks'] + .5, 'pop', 460), (T['tracks'] + 1.3, 'pop', 520), (T['search'] + .1, 'clang', .6), (T['search'] + .4, 'hum', 2.5, 50), (T['stayed'] + .9, 'pop', 260), (T['stayed'] + 1.95, 'pop', 200), (T['free'] - .1, 'whoosh', .6), (T['free'], 'waves', 2.8), (T['free'] + 1.1, 'ding', 1046), (T['cta'] + .8, 'pop', 480), (T['cta'] + 1.5, 'whoosh', .9), (T['cta'] + 2.6, 'clang', .5), (T['cta'] + 3.3, 'ding', 1174)]
def counter(t):
    ft = lambda v: f'{max(0, round(v))} FEET'; u = lambda a, b, k: a + (b - a) * ease(k); L = 'DISTANCE TO THE OCEAN'
    if t < T['hearts']: return (L, ft(172 - 5 * t / 3), None)
    if t < T['room']: return ('THREE HEARTS', 'NO BONES', None)
    if t < T['pair']: return ('TRUE STORY', '2016', None)
    if t < T['lid']: return None
    if t < T['beak']: return (L, '172 FEET', 'NIGHT')
    if t < T['squeeze']: return ('HARD PART', 'HIS BEAK', None) if T['beak'] + 3.2 < t < T['beak'] + 4.2 else None
    if t < T['floor']: return (L, '172 FEET', None)
    if t < T['drain']: return (L, ft(172 - 8 * (t - T['floor']) / 2.5), None)
    if t < T['pipe']: return (L, '164 FEET', None)
    if t < T['sea']: return (L, ft(164 - 160 * (t - T['pipe']) / 3.5), None)
    if t < T['tracks']: return (L, ft(4 - 40 * (t - T['sea'])), None)
    if t < T['stayed']: return ('NEXT MORNING', 'NO INKY', None)
    return None
