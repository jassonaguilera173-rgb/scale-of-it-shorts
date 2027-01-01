"""The Elevator With One Button. Times are seconds in the finished video. Depth = 10.53 m/s x time."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hook', 6.36), ('lobby', 3.17), ('button', 2.5), ('subway', 3.61), ('drill', 3.53), ('bread', 2.07), ('crust', 2.63), ('phone', 2.2), ('metal', 2.48), ('field', 3.98), ('float', 4.09), ('core', 1.9), ('knock', 2.51), ('older', 3.08), ('stairs', 3.09), ('cta', 3.35)]
TEMPO = 1.0
STARTS = [.05, 6.36, 12.03, 15.64, 21.24, 26.07, 32.53, 38.52, 41.03, 44.11, 47.20]
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
BPM = 100
CHORDS = [(57, 60, 64, 69), (53, 57, 60, 65), (60, 64, 67, 72), (52, 56, 59, 64)]
QUIET = [(3.2, 4.3, .2), (T['knock'], T['knock'] + 1.5, .0)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'boom'), (0, 'hum', 6.3), (3.30, 'knock'), (3.52, 'knock'), (3.74, 'knock'), (T['lobby'] - .15, 'whoosh', .6), (T['lobby'] + .5, 'ding'), (T['button'] + 1.25, 'click'), (T['button'] + 1.3, 'ding', 784), (T['subway'] - .1, 'whoosh', .8), (T['subway'], 'hum', 3.6, 62), (T['subway'] + 1.9, 'whoosh', 1.4), (T['subway'] + 1.7, 'engine', 1.7, 66),
        (T['drill'], 'hum', 3.5, 52), (T['drill'] + .3, 'engine', 2.8, 90), (T['bread'] + .3, 'pop', 180), (T['bread'] + 1.4, 'ding', 1318), (T['crust'], 'whoosh', 1.2), (T['crust'] + .9, 'boom'), (T['crust'], 'hum', 2.6, 44), (T['phone'] + 1.0, 'click'), (T['phone'] + 1.1, 'pop', 520), (T['metal'], 'boom'), (T['metal'], 'hum', 2.4, 41), (T['field'] + .1, 'whoosh', 1.2), (T['field'], 'hum', 3.9, 110),
        (T['float'] + .8, 'whoosh', 1.5), (T['core'] + .05, 'pop', 300), (T['core'] + .1, 'boom'), (T['knock'] + .60, 'knock'), (T['knock'] + .94, 'knock'), (T['knock'] + 1.42, 'ding'), (T['older'], 'boom'), (T['older'] + .05, 'whoosh', .5), (T['stairs'] + .9, 'pop', 340), (T['cta'] + .3, 'pop', 260), (END - .45, 'click'), (END - .42, 'ding', 784)]
def counter(t):
    u = lambda a, b, k: a + (b - a) * ease(k); ft = lambda v: f'{int(round(v, -2)):,} FT'; mi = lambda v: f'{int(round(v, -1)):,} MILES'
    if t < T['lobby']: return ('CENTER OF THE EARTH', '3,959 MILES', None)
    if t < T['button']: return ('ONE WEEK AGO', '0 FT', None)
    if t < T['subway']: return ('MONDAY', '0 FT', None)
    if t < T['drill']: return ('1 MINUTE', ft(u(300, 2073, (t - T['subway']) / 3.4)), None)
    if t < T['bread']: return ('20 MINUTES', ft(u(34000, 41450, (t - T['drill']) / 3.4)), None)
    if t < T['crust']: return ('20 MINUTES', '356 F', 'OUTSIDE THE WALLS')
    if t < T['metal']: return ('1 HOUR', '24 MILES', None)
    if t < T['float']: return ('DAY 4', mi(u(1900, 2260, (t - T['metal']) / 6)), 'LIQUID METAL')
    if t < T['knock']: return ('DAY 7', f'{int(u(3900, 3959, (t - T["float"]) / 4)):,} MILES', None) if t < T['core'] else ('YOUR WEIGHT', 'ZERO', None)
    if t < T['stairs']: return ('DAY 7', '3,959 MILES', None)
    return None
