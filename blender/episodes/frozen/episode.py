"""The World Froze. You Didn't. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hook', 5.65), ('freeze', 3.85), ('alone', 1.07), ('coffee', 1.46), ('birds', 1.74), ('party', 1.7), ('car', 2.79), ('spark', 2.52), ('silence', 4.12), ('dark', 4.96), ('friend', 3.68), ('sit', 2.31), ('years', 3.09), ('splash', 2.13), ('blinks', 2.89), ('anywhere', 4.19), ('cta', 5.15)]
TEMPO = 1.0
STARTS = [.05, 5.65, 10.57, 15.47, 20.78, 24.90, 29.86, 35.85, 41.07, 43.96, 48.15]
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
BPM = 84
CHORDS = [(53, 57, 60, 64), (55, 59, 62, 67), (57, 60, 64, 69), (52, 55, 59, 64)]
FREEZE = T['freeze'] + 2.32
QUIET = [(FREEZE, FREEZE + .9, .0), (T['silence'] + .8, T['dark'] - .1, .0), (T['years'] + 2.1, T['splash'] + .5, .1)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'boom'), (2.5, 'whoosh', .5), (3.5, 'pop', 300), (4.05, 'pop', 340), (T['freeze'] - .1, 'whoosh', .6), (T['freeze'], 'engine', 2.3, 80), (T['freeze'] + .3, 'click'), (T['freeze'] + 1.3, 'click'), (FREEZE, 'boom'), (T['coffee'], 'whoosh', .4), (T['coffee'] + .7, 'pop', 420), (T['birds'] + .48, 'pop', 620), (T['party'], 'whoosh', .4), (T['party'] + .1, 'ding'),
        (T['car'] + .7, 'engine', .55, 58), (T['car'] + 1.4, 'click'), (T['car'] + 1.52, 'knock'), (T['car'] + 2.0, 'knock'), (T['spark'], 'boom'), (T['spark'], 'hum', 2.4, 70), (T['silence'] + .05, 'whoosh', .5), (T['dark'] + .1, 'whoosh', 1.2), (T['dark'] + .6, 'hum', 9.5, 48), (T['friend'] + 2.1, 'ding', 660), (T['sit'] + .62, 'pop', 160), (T['years'] + .35, 'whoosh', 1.6), (T['years'] + 2.55, 'boom'),
        (T['splash'] + .18, 'click'), (T['splash'] + .63, 'splash'), (T['splash'] + .66, 'knock'), (T['splash'] + .8, 'engine', 1.2, 80), (T['blinks'] + .22, 'pop', 700), (T['blinks'] + .48, 'pop', 760), (T['blinks'] + .75, 'whoosh', .4), (T['anywhere'], 'wind', 4, ), (T['cta'] + .4, 'pop', 320), (T['cta'] + 2.1, 'ding', 784)]
def counter(t):
    if t < T['freeze']: return ('3:14:00 PM', 'FROZEN', 'FOR 10 YEARS')
    if t < T['alone']: k = t - T['freeze']; return ('10 YEARS AGO', '3:13:59 PM' if k < 1.3 else '3:14:00 PM', 'FROZEN' if t > FREEZE else None)
    if t < T['years']: return ('TIME', '3:14:00 PM', 'STILL FROZEN' if t > T['silence'] else None)
    if t < T['splash']: k = ease((t - T['years'] - .35) / 1.6); return ('3:14:00 PM', f'YEAR {max(1, int(round(10 * k)))}', 'STILL FROZEN' if t < T['years'] + 2.55 else None)
    if t < T['anywhere']: return ('TIME', '3:14:01 PM', None)
    return None
