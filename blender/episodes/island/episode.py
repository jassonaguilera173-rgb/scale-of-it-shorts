"""The Island That Sailed Away. Times are seconds in the finished video. The counter is miles to Australia."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hook', 3.74), ('peek', 2.59), ('ship', 3.12), ('lost', 6.73), ('far', 3.94), ('slow', 3.19), ('trees', 2.2), ('paint', 2.92), ('still', 2.2), ('statue', 1.43), ('sail', 1.96), ('arrive', 3.25), ('museum', 2.99), ('hold', 3.96), ('cta', 3.9)]
TEMPO = 1.0
STARTS = [.05, 6.33, 9.45, 16.18, 23.31, 28.43, 32.06, 34.02, 37.27, 40.26, 44.22]
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
BPM = 104
CHORDS = [(57, 60, 64, 69), (55, 59, 62, 67), (53, 57, 60, 65), (52, 56, 59, 64)]
QUIET = [(T['peek'] + .75, T['peek'] + 2.0, .25), (T['statue'], T['statue'] + 1.3, .0), (T['hold'] + 1.3, T['hold'] + 3.0, .25)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'boom'), (0, 'waves', T['ship'] - .1), (0, 'engine', 3.6, 46), (T['peek'] + .05, 'rattle', .55), (T['peek'] + .15, 'pop', 300), (T['peek'] + .33, 'pop', 340), (T['peek'] + .50, 'pop', 380), (T['ship'] - .1, 'whoosh', .5), (T['ship'], 'waves', 3.0), (T['ship'] + .3, 'ding', 784), (T['lost'] + .15, 'whoosh', .9), (T['lost'] + .5, 'ding', 660), (T['lost'] + 3.5, 'splash'), (T['lost'] + 4.35, 'splash'), (T['lost'] + 5.2, 'splash'), (T['lost'] + 3.4, 'boom'),
        (T['far'] + .1, 'rattle', 2.0), (T['far'] + 1.95, 'pop', 420), (T['far'] + 2.0, 'ding', 1046), (T['slow'], 'engine', 3.0, 30), (T['slow'] + .6, 'pop', 620), (T['slow'] + 1.2, 'pop', 720), (T['slow'] + 1.9, 'pop', 680), (T['trees'] - .1, 'whoosh', .5), *[(T['trees'] + .25 + i * .2, 'pop', 260 + 30 * i) for i in range(9)], (T['paint'], 'waves', 2.8), *[(T['paint'] + .2 + i * .35, 'whoosh', .3) for i in range(7)],
        (T['still'], 'waves', 2.2), (T['statue'] + .55, 'pop', 760), (T['statue'] + .8, 'pop', 820), (T['sail'] - .1, 'whoosh', .7), (T['sail'], 'engine', 1.9, 56), (T['sail'], 'waves', 1.9), (T['sail'] + .1, 'splash'), (T['arrive'], 'ding', 784), (T['arrive'] + .35, 'whoosh', .6), (T['arrive'] + .65, 'whoosh', .6), (T['arrive'], 'waves', 3.2), (T['museum'] + .1, 'bell'), (T['museum'] + .5, 'bell'), (T['hold'] + .5, 'rattle', .7), (T['hold'] + 1.25, 'pop', 500), (T['hold'] + 2.9, 'pop', 760), (T['cta'], 'waves', 3.8), (T['cta'] + 1.45, 'engine', 2.3, 62), (T['cta'] + 1.5, 'whoosh', .5), (T['cta'] + 1.95, 'pop', 340)]
def counter(t):
    mi = lambda v: f'{int(round(v, -1)):,} MILES'; u = lambda a, b, k: a + (b - a) * ease(k)
    if t < T['ship']: return ('TO AUSTRALIA', mi(900 - 12 * t), None)
    if t < T['lost']: return ('TRUE STORY', '1942', None)
    if t < T['far']: return ('NEAR JAVA', '4 SHIPS', None) if t < T['lost'] + 3.5 else ('NEAR JAVA', f'{max(1, 4 - int((t - T["lost"] - 2.65) / .85))} SHIPS' if t < T['lost'] + 5.2 else '1 SHIP', None)
    if t < T['slow']: return ('TO AUSTRALIA', mi(u(0, 1700, (t - T['far'] - .1) / 2)), None)
    if t < T['still']: return ('TO AUSTRALIA', '1,700 MILES', None)
    if t < T['sail']: return ('DAYTIME', 'NOT MOVING', None)
    if t < T['arrive']: return ('TO AUSTRALIA', mi(u(1700, 40, (t - T['sail']) / 1.9)), 'NIGHT')
    if t < T['museum']: return ('TO AUSTRALIA', '0 MILES', None)
    if t < T['hold']: return ('TODAY', 'MUSEUM SHIP', None)
    return None
