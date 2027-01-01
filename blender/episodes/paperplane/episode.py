"""Her Paper Plane Flew for Three Weeks. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('window', 2.2), ('land', 1.65), ('weeks', 2.1), ('open', 1.75), ('note', 1.35), ('record', 3.15), ('help', 1.4), ('roof', 1.95), ('throw', 2.45), ('wind', 2.4), ('birds', 1.85), ('clouds', 1.9), ('jet', 3.1), ('river', 1.3), ('fast', 4.1), ('world', 1.55), ('twice', .65), ('letgo', 1.75), ('tap', 3.75), ('again', 1.1), ('word', .95), ('hi', .85), ('cta', 4.7)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.05, T['open'] + .05, T['record'] + .05, T['roof'] + .05, T['birds'] + .05, T['world'] + .02, T['letgo'] + .05, T['tap'] + .02, T['hi'] + .1, T['cta'] + .15]
BPM = 112
CHORDS = [(53, 60, 65, 69), (50, 57, 62, 65), (46, 53, 58, 62), (48, 55, 60, 64)]
QUIET = [(T['word'] + .2, T['hi'] + .1, .2), (T['letgo'] + .6, T['letgo'] + 1.6, .4)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [(0, 'whoosh', 1.2), (0, 'wind', 2.2), (1.35, 'ding', 1046), H('land', .0, 'whoosh', .5), H('land', .5, 'pop', 420), H('land', .7, 'pop', 300), H('weeks', .1, 'ding', 659), H('weeks', 1.2, 'ding', 880), H('open', .5, 'rattle', .4), H('open', .9, 'pop', 620), H('note', .1, 'ding', 784), H('note', .7, 'ding', 1174),
        *[H('record', .1 + i * .25, 'click') for i in range(10)], H('record', 0, 'whoosh', .4), H('record', 2.55, 'boom'), H('record', 2.6, 'pop', 240), H('help', 0, 'wind', 1.4), H('help', .05, 'whoosh', 1.0), H('roof', -.1, 'rewind', .5), H('roof', .4, 'ding', 392), H('throw', .3, 'whoosh', .4), H('throw', .95, 'whoosh', .9), H('throw', 1.0, 'ding', 1046), H('wind', 0, 'wind', 2.4), H('wind', .2, 'whoosh', 1.4), *[H('wind', .48 + i * .48, 'pop', 300 + 60 * i) for i in range(4)],
        H('birds', 0, 'wind', 3.7), H('birds', .1, 'whoosh', 1.3), *[H('birds', .3 + i * .4, 'pop', 1100 + 120 * (i % 2)) for i in range(3)], H('clouds', .2, 'whoosh', .7), H('clouds', .28, 'pop', 180), H('jet', 0, 'wind', 4.4), H('jet', 1.5, 'whoosh', 1.2), H('jet', 1.6, 'boom'), H('river', 0, 'whoosh', 1.0), H('fast', 0, 'hum', 4.0, 82), H('fast', 0, 'wind', 4.1), *[H('fast', .6 + i * .55, 'ding', 1046 + 90 * i) for i in range(6)],
        H('world', 0, 'whoosh', 1.4), H('world', .1, 'ding', 523), H('twice', .03, 'pop', 620), H('twice', .05, 'ding', 1318), H('letgo', .5, 'rewind', .6), H('letgo', .8, 'whoosh', .9), *[H('tap', h, 'knock', .8) for h in (2.15, 2.5, 2.85)], H('tap', 2.4, 'ding', 784), H('again', .1, 'ding', 988), H('again', .5, 'ding', 1174), H('word', .05, 'rattle', .35), H('hi', .1, 'ding', 1318), H('hi', .16, 'ding', 1568), H('hi', .22, 'boom'), H('cta', .1, 'whoosh', .6), H('cta', .5, 'pop', 420), H('cta', .75, 'pop', 520), H('cta', 1.6, 'whoosh', .6), H('cta', 3.2, 'whoosh', .6)]
def counter(t):
    L = 'DAYS IN THE AIR'; n = lambda a, b, k, d: round(a + (b - a) * ease((t - T[k]) / d))
    if t < T['open']: return (L, '21', 'TEXAS TO JAPAN')
    if t < T['record']: return None
    if t < T['help']: return ('WORLD RECORD', str(min(29, n(0, 29, 'record', 2.55))) + ' SECONDS', 'INDOORS')
    if t < T['roof']: return None
    if t < T['birds']: return (L, '0', 'TEXAS')
    if t < T['jet']: return ('ALTITUDE', format(n(100, 20000, 'birds', 3.7) // 100 * 100, ',') + ' FEET', None)
    if t < T['fast']: return ('ALTITUDE', '30,000 FEET', 'THE JET STREAM')
    if t < T['world']: return ('WIND SPEED', str(n(90, 275, 'fast', 2.6)) + ' MPH', None)
    if t < T['letgo']: return (L, str(n(1, 20, 'world', 2.0)), None)
    if t < T['tap']: return (L, '21', 'LANDS IN JAPAN')
    if t < T['hi']: return ('SIX WEEKS LATER', 'TEXAS', None)
    return None
