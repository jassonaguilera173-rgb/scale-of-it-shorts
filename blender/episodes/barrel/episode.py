"""She Turned 63. Then She Went Over Niagara Falls. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('inside', 2.8), ('rapids', 1.85), ('brink', 1.6), ('school', 2.85), ('purse', 2.45), ('order', 1.7), ('parts', 3.3), ('nobody', 2.75), ('catin', 2.15), ('catout', 1.3), ('turn', 2.05), ('pump', 2.55), ('drift', 2.1), ('edge', 1.75), ('drop', 2.85), ('open', 3.1), ('advice', 2.7), ('cake', 2.8), ('cta', 4.2)]
TEMPO = 1.0
STARTS = [.05, 6.25, 13.3, 16.6, 21.5, 24.85, 27.4, 31.25, 34.1, 37.2, 39.9, 42.7]
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
BPM = 108
CHORDS = [(53, 57, 60, 65), (50, 57, 62, 65), (46, 53, 58, 62), (48, 55, 60, 64)]
QUIET = [(T['edge'] + 1.2, T['drop'] + .1, .1), (T['open'], T['open'] + .5, .2), (T['catout'] + .7, T['turn'] + .1, .2)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'boom'), (0, 'waves', 2.8), (.3, 'rattle', .6), (1.5, 'knock', .6), (2.2, 'knock', .5), (T['rapids'], 'waves', 3.4), (T['rapids'] + .1, 'splash'), (T['rapids'] + 1.1, 'splash'), (T['brink'], 'boom'), (T['brink'], 'whoosh', 1.4), (T['school'] - .15, 'rewind', .5), (T['school'] + .2, 'bell'), (T['school'] + .7, 'click'), (T['school'] + 1.2, 'click'),
        (T['purse'] + .3, 'rattle', .7), (T['purse'] + 1.13, 'ding', 1318), (T['purse'] + 1.45, 'ding', 1174), (T['purse'] + 1.7, 'pop', 620), (T['order'], 'rattle', .6), (T['order'] + .84, 'knock', 1.0), (T['order'] + 1.05, 'pop', 420), (T['parts'] + .05, 'knock', .8), *[(T['parts'] + .58 + i * .06, 'clang', .5) for i in range(4)], (T['parts'] + 1.1, 'whoosh', .4), (T['parts'] + 1.85, 'pop', 240), (T['parts'] + 2.1, 'pop', 520), (T['parts'] + 2.15, 'ding', 988), (T['parts'] + 3.0, 'knock', .8),
        (T['nobody'], 'waves', 2.7), (T['nobody'] + .1, 'wind', 2.6), (T['catin'] + .2, 'pop', 560), (T['catin'] + 1.7, 'knock', .9), (T['catout'] + .05, 'rattle', .6), (T['catout'] + .8, 'pop', 300), (T['turn'] + .4, 'pop', 420), (T['turn'] + 1.3, 'rattle', .4), *[(T['pump'] + .15 + i * .66, 'whoosh', .35) for i in range(4)], *[(T['pump'] + .45 + i * .66, 'pop', 190) for i in range(3)],
        (T['drift'], 'waves', 2.1), (T['drift'] + .5, 'ding', 784), (T['edge'], 'waves', 1.7), (T['edge'] + .2, 'hum', 1.4, 44), (T['edge'] + 1.3, 'whoosh', .6), (T['drop'] + .05, 'whoosh', 2.5), (T['drop'], 'wind', 2.6), (T['drop'] + 2.55, 'splash'), (T['drop'] + 2.55, 'boom'), (T['open'] + .25, 'knock', .9), (T['open'] + .8, 'pop', 420), (T['open'] + .95, 'ding', 1046), (T['open'] + 1.75, 'pop', 620),
        *[(T['advice'] + .2 + i * .22, 'click') for i in range(5)], (T['advice'] + 1.4, 'pop', 260), (T['advice'] + 1.65, 'pop', 230), (T['cake'] + .1, 'ding', 784), (T['cake'] + 1.5, 'whoosh', .4), (T['cake'] + 1.95, 'ding', 1318), (T['cake'] + 2.0, 'rattle', .7), (T['cta'] + .1, 'ding', 784), (T['cta'] + 2.45, 'pop', 300), (T['cta'] + 3.4, 'pop', 520)]
def counter(t):
    L = 'MINUTES TO THE FALLS'; u = lambda a, b, k: a + (b - a) * ease(k)
    if t < T['rapids']: return ('TRUE STORY', '1901', None)
    if t < T['school']: return (L, '1 MINUTE' if t < T['brink'] else '0 MINUTES', None)
    if t < T['parts']: return None
    if t < T['nobody']: return None
    if t < T['catin']: return ('SURVIVORS SO FAR', '0', None)
    if t < T['catout']: return ('SURVIVORS SO FAR', '0', 'TEST PILOT')
    if t < T['turn']: return ('SURVIVORS SO FAR', '1 CAT', None)
    if t < T['pump']: return ('OCTOBER 24, 1901', 'BIRTHDAY', None)
    if t < T['drift']: return (L, '20 MINUTES', None)
    if t < T['edge']: return (L, f'{round(u(20, 2, (t - T["drift"]) / 2))} MINUTES', None)
    if t < T['drop']: return (L, '1 MINUTE' if t < T['edge'] + .9 else '0 MINUTES', None)
    if t < T['open']: k = max(0, t - T['drop'] - .12); return ('HEIGHT', f'{max(0, round(167 * (1 - (k / 2.5) ** 2)))} FEET', None)
    if t < T['advice']: return ('SURVIVORS SO FAR', '1 CAT + ANNIE', None)
    return None
