"""He Found the Switch That Turns Off the Sun. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('freeze', 3.1), ('find', 2.2), ('hall', 4.4), ('flip', 2.15), ('sandwich', 1.5), ('out', 3.65), ('light', 3.1), ('moon', 4.6), ('therm', 2.6), ('fountain', 2.6), ('remember', 3.2), ('forty', 3.6), ('blender', .83), ('garage', .65), ('xmas', .95), ('click', 1.47), ('wait', 2.4), ('rise', 1.5), ('labels', 2.9), ('cta', 5.1)]
C, t = {}, 0
for n_, d_ in SHOTS: C[n_] = t; t += round(d_ * 24) / 24
TEMPO = 1.0
STARTS = [0.05, 5.39, 9.8, 13.44, 20.19, 24.81, 33.18, 36.75, 39.91, 40.65, 44.59, 47.48]
BPM = 100
CHORDS = [(57, 60, 64, 69), (53, 57, 60, 64), (48, 55, 60, 64), (55, 59, 62, 67)]
c = lambda n, x=0: C[n] + x
QUIET = [(c('out', 2.9), c('moon'), .25), (c('click', .1), c('rise', .5), .12)]
TAG = (c('cta', .3), c('cta', 5.0), 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'boom', .0), (.02, 'wind', 3.1), (.2, 'rattle', 2.0), (c('find'), 'whoosh', .7), (c('find', 1.8), 'ding', 1568), (c('hall'), 'rewind', .35)] + [(c('hall', .3 + .21 * i), 'knock', .25) for i in range(9)] + [(c('hall', 2.5), 'pop', 420), (c('flip', .44), 'click'), (c('flip', 1.35), 'pop', 300), (c('sandwich', .58), 'pop', 240), (c('sandwich', .62), 'knock', .4), (c('sandwich', .85), 'ding', 1318)]
HITS += [(c('out', 2.93), 'click'), (c('out', 2.95), 'boom', .0), (c('out', 3.0), 'hum', .6, 70), (c('light'), 'hum', 3.0, 82), (c('light', .8), 'whoosh', 2.0), (c('light', 2.85), 'pop', 200), (c('moon', 1.25), 'pop', 180), (c('moon', 1.3), 'hum', 1.2, 65), (c('therm'), 'wind', 2.6), (c('therm', .3), 'whoosh', 1.6), (c('fountain'), 'wind', 2.6), (c('fountain', .2), 'ding', 2093), (c('fountain', .6), 'ding', 2349), (c('fountain', 1.1), 'ding', 1976), (c('remember', .1), 'rattle', 1.2), (c('remember', 1.38), 'ding', 1760), (c('remember', 1.5), 'ding', 2349)]
HITS += [(c('forty', .1), 'click'), (c('forty', .7), 'whoosh', 1.2), (c('forty', 1.9), 'whoosh', 1.0), (c('blender'), 'click'), (c('blender', .08), 'hum', .72, 165), (c('blender', .08), 'rattle', .7), (c('garage'), 'click'), (c('garage', .03), 'rattle', .5), (c('garage', .45), 'knock', .5), (c('xmas'), 'click'), (c('xmas', .1), 'ding', 1568), (c('xmas', .25), 'ding', 2093), (c('xmas', .4), 'ding', 2637), (c('click', .12), 'click'), (c('click', .9), 'hum', .5, 62)]
HITS += [(c('wait', .2 + .4 * i), 'click') for i in range(6)] + [(c('rise', .5), 'whoosh', .9), (c('rise', .58), 'ding', 1046), (c('rise', .72), 'ding', 1318), (c('rise', .86), 'ding', 1568), (c('labels', .55), 'knock', .5)] + [(c('labels', 1.05 + .13 * i), 'pop', 380 + 22 * i) for i in range(9)] + [(c('cta', 1.5), 'pop', 440), (c('cta', 3.72), 'click'), (c('cta', 3.95), 'hum', .9, 62)]
def clock(s): return f'{int(s) // 60}:{int(s) % 60:02d}'
def counter(t):
    n = [k for k in C if C[k] <= t][-1]; u = t - C[n]; S = lambda s: ('SUNLIGHT LEFT', s, None); T = lambda f: ('TEMPERATURE', f'{f:.0f}°F'.replace('-', '−'), None)
    if n in ('freeze', 'find'): return T(-4)
    if n == 'hall': return T(57)
    if n == 'flip': return None if u < .46 else S('8:20')
    if n == 'sandwich': return S(clock(500 - 260 * u / 1.5))
    if n == 'out': return S(clock(240 * (1 - min(1, u / 2.93))))
    if n == 'light': return S('0:00')
    if n == 'moon': return T(57 - 6 * ease(u / 4.6))
    if n == 'therm': return T(51 - 55 * ease((u - .1) / 1.9))
    if n in ('fountain', 'remember', 'forty', 'blender', 'garage', 'xmas', 'click'): return T(-4)
    if n == 'wait': return ('SUNRISE IN', clock(500 * (1 - ease(u / 2.4))), None)
    if n == 'rise': return ('SUNRISE IN', '0:00', None) if u < .55 else None
    return None
