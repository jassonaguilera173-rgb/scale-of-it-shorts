"""She Always Shared Exactly Half Her Cookie. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hook', 3.3), ('knife', 2.0), ('dessert', 2.45), ('rule', 3.3), ('cut', 2.95), ('again', 2.15), ('crumb', 2.05), ('speck', 2.65), ('blood', 2.75), ('virus', 2.75), ('atom', 2.05), ('hide', 1.9), ('split', 1.2), ('nothing', 2.4), ('tiny', 2.1), ('half', 3.1), ('fresh', 4.15), ('share', 2.1), ('cta', 5.65)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.05, T['dessert'] + .08, T['rule'] + .05, T['crumb'] + .1, T['speck'] + .1, T['blood'] + .1, T['virus'] + .1, T['atom'] + .05, T['nothing'], T['half'] + .05, T['fresh'] + .05, T['share'] + .15, T['cta'] + .1]
BPM = 104
CHORDS = [(55, 59, 62, 67), (52, 59, 64, 67), (48, 55, 60, 64), (50, 57, 62, 66)]
QUIET = [(T['split'] + .5, T['nothing'] + 1.6, .05), (T['half'] + 1.9, T['fresh'] + .5, .2)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'boom'), (0, 'hum', 3.2, 58), (.4, 'ding', 1318), (1.9, 'ding', 1568), (T['knife'] + .15, 'whoosh', .4), (T['knife'] + .5, 'ding', 2093), (T['knife'] + .6, 'pop', 320), (T['dessert'] - .15, 'rewind', .5), (T['dessert'] + .3, 'ding', 784), (T['dessert'] + 1.3, 'ding', 988),
        (T['rule'] + .1, 'pop', 420), (T['rule'] + 1.2, 'pop', 620), (T['rule'] + 1.3, 'ding', 1046), (T['cut'] + .38, 'knock', .9), (T['cut'] + 1.25, 'whoosh', .5), (T['cut'] + 1.8, 'pop', 520), (T['cut'] + 1.95, 'ding', 1318), (T['again'] + .48, 'knock', .9), (T['again'] + .95, 'pop', 480), (T['again'] + 1.38, 'knock', .8), (T['again'] + 1.75, 'pop', 560),
        (T['crumb'], 'whoosh', .5), *[(T['crumb'] + .1 + i * .11, 'click') for i in range(9)], (T['crumb'] + 1.15, 'pop', 700), (T['speck'], 'whoosh', .4), (T['speck'] + .35, 'pop', 360), (T['speck'] + 1.35, 'pop', 240), (T['speck'] + 2.2, 'pop', 240), (T['blood'] - .05, 'whoosh', .6), (T['blood'], 'hum', 2.7, 50), (T['blood'] + .42, 'knock', .8), *[(T['blood'] + .8 + i * .7, 'boom') for i in range(2)],
        (T['virus'] - .05, 'whoosh', .6), (T['virus'], 'hum', 2.7, 62), (T['virus'] + .42, 'knock', .8), (T['virus'] + 1.2, 'pop', 300), (T['virus'] + 1.8, 'pop', 360), (T['atom'] - .05, 'whoosh', .5), (T['atom'], 'hum', 4.0, 58), (T['atom'] + .35, 'ding', 1568), (T['hide'] + .1, 'whoosh', .4), (T['hide'] + .45, 'clang', .7), (T['hide'] + .6, 'rattle', 1.2), (T['split'] + .2, 'whoosh', .3), (T['split'] + .46, 'ding', 2093), (T['split'] + .5, 'whoosh', .4),
        (T['nothing'] + 1.0, 'pop', 180), (T['nothing'] + 1.5, 'clang', .3), (T['tiny'] + .45, 'pop', 900), (T['tiny'] + 1.2, 'click'), (T['half'] + 1.35, 'pop', 420), (T['half'] + 1.75, 'ding', 2093), (T['fresh'] + .55, 'whoosh', .5), (T['fresh'] + .9, 'ding', 1046), (T['fresh'] + 1.05, 'ding', 1318), (T['fresh'] + 2.66, 'knock', 1.0), (T['fresh'] + 2.7, 'rattle', .4), (T['fresh'] + 3.2, 'whoosh', .4),
        (T['share'] + .42, 'ding', 1318), *[(T['share'] + 1.0 + i * .22, 'click') for i in range(5)], (T['cta'] + .05, 'pop', 420), (T['cta'] + .3, 'clang', .4), (T['cta'] + 1.55, 'pop', 260), (T['cta'] + 2.1, 'ding', 784), (T['cta'] + 3.1, 'whoosh', .4), (T['cta'] + 3.3, 'pop', 620)]
def counter(t):
    n = lambda a, b, s, d=.45: f'{round(a + (b - a) * ease((t - T[s]) / d))}'
    if t < T['dessert']: return ('CUTS', '80', 'ONE ATOM LEFT')
    if t < T['rule']: return ('CUTS', '0', None)
    if t < T['cut'] + .42: return ('CUTS', '0', None)
    if t < T['again'] + .52: return ('CUTS', '1', None)
    if t < T['again'] + 1.42: return ('CUTS', '2', None)
    if t < T['crumb']: return ('CUTS', '3', None)
    if t < T['speck']: return ('CUTS', n(3, 10, 'crumb'), None)
    if t < T['blood']: return ('CUTS', n(10, 30, 'speck'), None)
    if t < T['virus']: return ('CUTS', n(30, 40, 'blood'), None)
    if t < T['atom']: return ('CUTS', n(40, 60, 'virus'), None)
    if t < T['split'] + .46: return ('CUTS', n(60, 80, 'atom'), 'ONE ATOM LEFT' if t > T['atom'] + .6 else None)
    if t < T['half']: return ('CUTS', '81', None)
    return None
