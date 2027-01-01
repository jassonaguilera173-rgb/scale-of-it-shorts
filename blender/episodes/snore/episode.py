"""Grandpa's Snoring Got Louder Every Night. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('globe', 1.75), ('nap', 2.0), ('cute', 1.55), ('louder', 2.95), ('four', 2.5), ('record', 2.95), ('five', 2.1), ('ten', 3.1), ('twelve', 3.7), ('miles', 1.45), ('fifteen', 2.5), ('limit', 2.6), ('wave', 1.95), ('army', 1.35), ('labs', 1.6), ('walk', 1.95), ('off', 1.45), ('hey', 1.65), ('family', 1.3), ('cta', 3.9)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.03, T['cute'] + .02, T['louder'], T['four'] + .03, T['five'] + .03, T['ten'] + .03, T['twelve'] + .03, T['fifteen'] + .03, T['army'] + .02, T['walk'] + .02, T['hey'] + .03, T['family'] + .03, T['cta'] + .1]
BPM = 96
CHORDS = [(48, 55, 60, 64), (45, 52, 57, 60), (53, 57, 60, 65), (55, 59, 62, 67)]
QUIET = [(T['off'] + .5, T['hey'], .05), (T['cute'], T['louder'], .5), (T['limit'], T['limit'] + 1.5, .5)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [(0, 'hum', 1.7, 48), (.05, 'rattle', .9), (.9, 'rattle', .7), H('nap', .1, 'hum', .8, 62), H('nap', .55, 'rattle', .6), H('nap', 1.35, 'hum', .6, 70), H('cute', -.1, 'rewind', .5), H('cute', .5, 'ding', 1046), H('cute', 1.0, 'ding', 1318), *[H('louder', .15 + i * .3, 'pop', 300 + i * 90) for i in range(6)], H('louder', 2.3, 'ding', 880),
        H('four', .1, 'hum', 1.0, 60), H('four', .3, 'rattle', .9), H('four', 1.55, 'hum', .8, 56), H('four', 1.65, 'rattle', .8), H('record', .25, 'pop', 420), H('record', .5, 'pop', 520), H('record', .6, 'ding', 1046), H('record', 1.95, 'ding', 1318), *[H('five', i * .09, 'knock', .5) for i in range(22)], H('five', .1, 'rattle', 1.9),
        H('ten', 0, 'hum', 1.5, 44), H('ten', .1, 'rattle', 1.3), H('ten', 1.45, 'boom'), H('ten', 1.45, 'whoosh', 1.4), H('ten', 1.6, 'clang', .5), H('ten', 2.0, 'wind', 1.0), H('twelve', .2, 'wind', 3.4), H('twelve', .2, 'hum', .8, 46), H('twelve', 1.75, 'hum', .8, 46), H('twelve', .3, 'rattle', .7), H('twelve', 1.85, 'rattle', .7), H('miles', 0, 'boom'), H('miles', .1, 'hum', 1.3, 40), H('miles', .7, 'boom'),
        H('fifteen', .2, 'hum', 2.2, 110), H('fifteen', .9, 'rattle', 1.5), H('fifteen', 1.1, 'whoosh', 1.3), H('limit', .1, 'pop', 620), H('limit', .3, 'hum', 2.1, 66), H('limit', 1.9, 'ding', 1568), H('wave', .2, 'boom'), H('wave', .22, 'whoosh', 1.5), H('wave', .75, 'rattle', .8), H('wave', .95, 'clang', .6),
        *[H('army', .1 + i * .26, 'clang', .5) for i in range(4)], H('army', .05, 'ding', 523), H('army', .6, 'ding', 659), *[H('labs', .05 + i * .08, 'ding', 1760) for i in range(14)], H('labs', .1, 'pop', 360), *[H('walk', .1 + i * .43, 'click') for i in range(4)], H('walk', 1.0, 'ding', 784), H('off', .55, 'click'), H('off', .58, 'pop', 180), H('hey', .02, 'pop', 700), H('hey', .1, 'knock', .7), H('family', .35, 'pop', 300), H('family', .8, 'ding', 784), H('cta', .1, 'ding', 784), H('cta', 2.15, 'hum', 1.0, 58), H('cta', 2.3, 'rattle', .5), H('cta', 3.1, 'pop', 300)]
def counter(t):
    L = 'DECIBELS'; n = lambda a, b, k, d=.5: str(round(a + (b - a) * ease((t - T[k]) / d)))
    if t < T['cute']: return (L, '200', 'NIGHT 15')
    if t < T['louder']: return (L, '60', 'NIGHT 1')
    if t < T['four']: k = min(2, int((t - T['louder']) / .98)); return (L, str(60 + 10 * k), f'NIGHT {1 + k}')
    if t < T['five']: return (L, n(80, 90, 'four'), 'NIGHT 4')
    if t < T['ten']: return (L, n(90, 100, 'five'), 'NIGHT 5')
    if t < T['twelve']: return (L, n(100, 150, 'ten', 1.4), 'NIGHT 10')
    if t < T['fifteen']: return (L, n(150, 170, 'twelve', .9), 'NIGHT 12')
    if t < T['wave']: return (L, n(170, 194, 'fifteen', 1.7), 'NIGHT 15')
    if t < T['walk']: return (L, n(194, 200, 'wave', .4), 'NIGHT 15')
    if t < T['off'] + .6: return (L, '200', 'NIGHT 15')
    if t < T['family']: return (L, '0' if t < T['hey'] else '60', None)
    return None
