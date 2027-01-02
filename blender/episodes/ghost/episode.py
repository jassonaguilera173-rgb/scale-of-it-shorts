"""A Ghost Forgot About the Floor. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('core', 2.15), ('cut', 2.0), ('floor', 2.6), ('doug', 1.3), ('house', 2.1), ('wall', 2.25), ('sink', 2.0), ('base', 1.6), ('drill', 4.15), ('fast', 1.35), ('hot', 3.6), ('rude', 1.5), ('across', 1.4), ('pop', 2.35), ('sheep', 2.75), ('back', 1.85), ('wait', 3.45), ('up', 1.9), ('hi', 1.0), ('bye', 2.0), ('cta', 3.0)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.03, T['floor'] + 0.12, T['doug'] + 0.05, T['base'] + 0.05, T['hot'] + 0.05, T['across'] + 0.05, T['back'] + 0.1, T['wait'] + 0.05, T['hi'] + 0.1, T['cta'] + 0.2]
BPM = 92
CHORDS = [(45, 52, 57, 60), (41, 48, 53, 57), (48, 55, 60, 64), (43, 50, 55, 59)]
QUIET = [(T['sheep'] + .3, T['back'], .3), (T['hi'], T['bye'], .4)]
TAG = (T['cta'] + .15, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [(0, 'hum', 2.8, 48), (.1, 'boom', 2.0), *[H('core', .3 + i * .33, 'pop', 150 + 20 * (i % 3)) for i in range(7)], H('cut', .0, 'whoosh', .5), H('cut', .9, 'ding', 784), H('floor', -.05, 'rewind', .5), H('floor', 1.1, 'pop', 300), H('floor', 1.2, 'whoosh', .6), H('doug', .1, 'ding', 1046), H('doug', .5, 'pop', 620), H('house', .0, 'wind', 1.8), H('house', .5, 'bell', .6),
        H('wall', .5, 'whoosh', .9), H('wall', 1.3, 'pop', 520), H('wall', 1.9, 'ding', 1174), H('sink', .5, 'whoosh', 1.4), H('sink', .6, 'pop', 260), H('sink', 1.1, 'pop', 200), H('base', .0, 'whoosh', 1.4), H('base', .8, 'rattle', .3), H('base', 1.3, 'clang', .5), H('drill', .0, 'whoosh', 2.0), H('drill', .5, 'engine', 2.4, 38), H('drill', 1.6, 'clang', .5), H('drill', 2.6, 'ding', 523), H('fast', .0, 'wind', 2.0), H('fast', .2, 'whoosh', .7), H('fast', .8, 'whoosh', .7), H('fast', 1.1, 'whoosh', .5),
        H('hot', .0, 'boom', 1.8), H('hot', .0, 'hum', 3.1, 48), *[H('hot', .4 + i * .41, 'pop', 150 + 25 * (i % 3)) for i in range(6)], H('rude', .15, 'ding', 330), H('rude', .5, 'ding', 262), H('across', .0, 'whoosh', 2.2), *[H('across', .3 + i * .22, 'click') for i in range(6)], H('pop', .45, 'boom', 1.2), H('pop', .5, 'splash', .5), H('pop', .55, 'whoosh', .9), H('pop', 1.5, 'ding', 1046), H('sheep', .1, 'bell', .8), H('sheep', 1.0, 'bell', .5), H('sheep', 1.72, 'pop', 480),
        H('back', .2, 'whoosh', 1.2), H('back', .5, 'pop', 240), *[H('wait', .2 + i * .25, 'click') for i in range(13)], H('up', .0, 'whoosh', .8), H('up', .6, 'boom', 1.0), H('up', .65, 'ding', 1318), H('hi', .2, 'pop', 620), H('bye', .9, 'whoosh', 1.1), H('bye', 1.1, 'pop', 240), H('cta', .2, 'whoosh', .6), H('cta', 1.1, 'ding', 1046), H('cta', 1.3, 'ding', 1318), H('cta', 2.2, 'pop', 480)]
def counter(t):
    n = lambda a, b, k, d: f'{round(a + (b - a) * max(0, min(1, (t - T[k]) / d))):,}'
    M = 'MILES DOWN'
    if t < T['floor']: return (M, '3,960', None)
    if t < T['sink'] + .5: return (M, '0', None)
    if t < T['base']: return (M, '0.001', None)
    if t < T['drill']: return (M, '0.1', None)
    if t < T['fast']: return (M, f"{.2 + 7.4 * ease((t - T['drill']) / 2.6):.1f}", 'DEEPEST HOLE EVER' if t > T['drill'] + 2.6 else None)
    if t < T['hot']: return (M, n(8, 3900, 'fast', 1.3), None)
    if t < T['rude']: return (M, '3,960', 'THE CENTER')
    if t < T['across']: return (M, '3,960', 'RUDE')
    if t < T['back']: return ('MINUTES', n(19, 38, 'across', 1.85), None)
    if t < T['wait']: return ('MINUTES', '38', None)
    if t < T['hi']: return ('MINUTES', n(74, 76, 'wait', 3.5), None)
    return None
