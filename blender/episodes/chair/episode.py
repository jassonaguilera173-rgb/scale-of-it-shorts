"""He Dropped His Only Way Down. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hook', 5.76), ('rewind', 27 / 24, [('up', 60 - 4 * i) for i in range(13)] + [('launch', 100 - 3 * i) for i in range(14)]), ('truck', 2.72), ('dream', 2.92), ('tie', 2.95), ('pack', 4.1), ('launch', 4.25),
         ('up', 2.7), ('cold', 4.0), ('planes', 3.0), ('sink', 3.45), ('dark', 2.43), ('arrest', 5.9), ('knot', 4.18), ('cta', 2.62)]
TEMPO = 1.0
STARTS = [.05, 5.76, 6.88, 12.52, 19.55, 23.80, 30.50, 33.51, 39.39, 45.28, 49.46]
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
BPM = 112
CHORDS = [(55, 59, 62, 67), (60, 64, 67, 72), (57, 60, 64, 69), (62, 66, 69, 74)]
QUIET = [(T['dark'], T['arrest'], .15)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'boom'), (0, 'wind', 5.7), (3.2, 'whoosh', .6), (T['rewind'], 'rewind', 27 / 24), (T['truck'], 'engine', 5.6), (T['dream'], 'whoosh', .4), (T['tie'] - .2, 'whoosh', .5), (T['pack'] + 2.55, 'pop', 420), (T['pack'] + 2.55, 'click'),
        (T['launch'] + 2.85, 'boom'), (T['launch'] + 2.85, 'whoosh', 1.3), (T['launch'] + 2.83, 'click'), (T['up'], 'wind', 9.6), (T['planes'] + .1, 'whoosh', 1.6), (T['planes'], 'engine', 2.8, 70), (T['planes'] + 1.5, 'whoosh', 1.3), (T['sink'], 'wind', 3.4),
        (T['dark'], 'zap', .8), (T['dark'] + .05, 'boom'), (T['dark'] + .68, 'boom'), (T['dark'] + 1.0, 'crickets', 1.5), (T['arrest'], 'siren', 2.6), (T['arrest'] + 1.75, 'click'), (T['arrest'] + 1.85, 'click'), (T['cta'] + 1.75, 'whoosh', .8), (T['cta'] + 1.75, 'pop', 300)]
HITS += [(T['tie'] + .05 + .05 * i, 'pop', 200 + 9 * i) for i in range(0, 42, 3)] + [(T['cold'] + x, 'pop', 400 + 60 * i) for i, x in enumerate((.55, .95, 1.3))]
def counter(t):
    f = lambda v: f'{int(round(v, -1)):,} FT'; u = lambda a, b, k: a + (b - a) * ease(k)
    if t < T['rewind']: return ('ALTITUDE', '16,000 FT', 'IN A LAWN CHAIR')
    if t < T['truck']: return ('REWIND', f(u(16000, 0, (t - T['rewind']) / 1.1)), None)
    if t < T['tie']: return ('1982', 'LARRY', 'TRUCK DRIVER')
    if t < T['pack']: return ('BALLOONS', str(max(1, min(42, int((t - T['tie']) / .05)))), None)
    if t < T['launch']: return ('BALLOONS', '42' if t < T['pack'] + 2.55 else '41', None)
    if t < T['launch'] + 2.85: return ('ALTITUDE', '30 FT', 'THE PLAN')
    if t < T['up']: return ('ALTITUDE', f(30 + 300 * (t - T['launch'] - 2.85) ** 2), 'NOT THE PLAN')
    if t < T['cold']: return ('ALTITUDE', f(u(800, 15000, (t - T['up']) / 2.6)), None)
    if t < T['sink']: return ('ALTITUDE', f(u(15000, 16000, (t - T['cold']) / 4)), None)
    if t < T['dark']: return ('ALTITUDE', f(u(9000, 30, ((t - T['sink']) / 3.4) ** .8)), None)
    if t < T['arrest']: return ('LONG BEACH', 'NO POWER', None)
    if t < T['knot']: return ('CRIME', '???', None)
    return None
