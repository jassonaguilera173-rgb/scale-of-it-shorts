"""Idaho Threw 76 Beavers Out of an Airplane. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('fall', 1.9), ('relax', 1.9), ('approve', 1.75), ('idaho', 1.65), ('herd', 3.5), ('deep', 1.5), ('mules', 2.95), ('elmo', 2.85), ('chutes', 3.6), ('build', 2.15), ('pops', 2.15), ('gero', 3.1), ('drop', .55), ('pop', .7), ('waddle', 1.05), ('up', 1.2), ('pair', 2.15), ('jump', 2.25), ('safe', 2.25), ('check', 2.2), ('homes', 2.4), ('move', 3.6), ('cta', 4.0)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.03, T['approve'] + .02, T['idaho'] + .03, T['elmo'] + .03, T['build'] + .03, T['up'] + .03, T['jump'] + .03, T['check'] + .03, T['move'] + .05, T['cta'] + .15]
BPM = 128
CHORDS = [(48, 55, 60, 64), (43, 50, 55, 59), (45, 52, 57, 60), (41, 48, 53, 57)]
QUIET = [(T['approve'] + .3, T['approve'] + .9, .3), (T['drop'], T['waddle'], .4)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [(0, 'wind', 3.6), (0, 'whoosh', 1.0), (0, 'hum', 1.8, 95), *[(.1 + i * .22, 'rattle', .15) for i in range(7)], H('relax', .05, 'whoosh', .4), H('relax', .2, 'boom'), H('relax', .8, 'ding', 1046), H('approve', .1, 'whoosh', .3), H('approve', .42, 'boom'), H('approve', .42, 'knock', 1.4), H('idaho', -.1, 'rewind', .5), H('idaho', .5, 'pop', 420), H('idaho', .8, 'ding', 784),
        *[H('herd', .05 + i * .1, 'pop', 340 + 50 * (i % 5)) for i in range(13)], *[H('herd', .3 + i * .12, 'click') for i in range(24)], *[H('herd', 1.45 + i * .7, 'knock', 1.0) for i in range(3)], H('deep', 0, 'whoosh', 1.3), H('deep', .4, 'ding', 1174), *[H('mules', .1 + i * .3, 'knock', .35) for i in range(9)], H('mules', .8, 'pop', 240), H('elmo', .1, 'ding', 659), H('elmo', 1.4, 'pop', 520), H('elmo', 1.55, 'ding', 1046), H('elmo', 1.7, 'ding', 1318),
        H('chutes', .0, 'boom'), H('chutes', 1.35, 'whoosh', .6), H('chutes', 1.75, 'ding', 784), H('chutes', 1.9, 'ding', 1046), *[H('build', .0 + i * .419, 'knock', 1.2) for i in range(6)], H('pops', 0, 'whoosh', .7), H('pops', .75, 'boom'), H('pops', .83, 'pop', 620), H('pops', .85, 'rattle', .3), H('pops', 1.1, 'ding', 1174), H('gero', .1, 'ding', 523), H('gero', .5, 'ding', 659), H('gero', .9, 'ding', 784), H('gero', 1.9, 'boom'), H('gero', 2.15, 'ding', 1046),
        H('drop', 0, 'whoosh', .5), H('pop', .1, 'boom'), H('pop', .12, 'pop', 720), *[H('waddle', .05 + i * .33, 'pop', 260 + 60 * (i % 2)) for i in range(3)], H('up', 0, 'hum', 1.2, 110), H('up', .0, 'whoosh', 1.1), H('pair', 0, 'hum', 2.1, 90), *[H('pair', .1 + i * .3, 'rattle', .15) for i in range(6)], H('pair', .65, 'pop', 420), H('pair', .95, 'pop', 340), *[H('jump', .05 + i * .17, 'pop', 400 + 60 * (i % 6)) for i in range(12)], H('jump', 0, 'wind', 2.2), H('safe', .0, 'boom'), *[H('safe', .1 + i * .2, 'pop', 320 + 50 * (i % 5)) for i in range(10)], H('safe', 1.5, 'ding', 1046), H('safe', 1.65, 'ding', 1318),
        H('check', .1, 'rattle', .4), *[H('check', .72 + .35 * i, 'click') for i in range(3)], *[H('check', .74 + .35 * i, 'ding', 1046 + 130 * i) for i in range(3)], H('homes', .1, 'ding', 784), H('homes', .35, 'ding', 988), H('homes', .6, 'ding', 1174), H('homes', 0, 'splash', .5), H('move', .1, 'pop', 240), H('move', 1.25, 'whoosh', .25), H('move', 2.65, 'ding', 523), H('cta', .1, 'ding', 784), *[H('cta', .2 + i * .52, 'pop', 300) for i in range(4)], H('cta', 2.35, 'whoosh', .8), H('cta', 3.1, 'pop', 220)]
def counter(t):
    B = 'BEAVERS LANDED'; n = lambda a, b, k, d: str(round(a + (b - a) * ease((t - T[k]) / d)))
    if t < T['approve']: return (B, '0', 'TRUE STORY' if t > T['relax'] else None)
    if t < T['idaho']: return None
    if t < T['herd']: return None
    if t < T['deep']: return ('BEAVERS TO MOVE', n(0, 76, 'herd', 2.0), None)
    if t < T['mules']: return None
    if t < T['elmo']: return ('BY MULE', 'SLOW', None)
    if t < T['build']: return None
    if t < T['pops']: return None
    if t < T['gero']: return ('TEST', 'IT OPENS', None)
    if t < T['drop']: return ('TEST PILOT', 'GERONIMO', None)
    if t < T['up']: return ('TEST PILOT', 'GERONIMO', 'LANDED' if t > T['pop'] + .1 else None)
    if t < T['jump']: return (B, '0', None)
    if t < T['safe']: return (B, n(0, 20, 'jump', 2.2), 'OF 76')
    if t < T['check']: return (B, n(20, 75, 'safe', 1.5), 'OF 76')
    if t < T['move']: return ('ONE YEAR LATER', 'ALL SETTLED IN' if t > T['homes'] else 'CHECKING', None)
    return None
