"""This Stork Solved a Mystery With a Spear in Its Neck. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('land', 2.5), ('neck', 1.35), ('alive', 1.4), ('solve', 2.7), ('autumn', 1.7), ('gone', 1.8), ('prove', 2.4), ('lake', 2.0), ('moon', 1.75), ('show', 2.85), ('inches', 3.35), ('look', 1.6), ('tip', 1.5), ('african', 1.25), ('africa', 2.0), ('flew', 2.9), ('there', 1.45), ('dozen', 2.5), ('word', 2.1), ('arrow', 2.3), ('museum', 1.6), ('cta', 4.9)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.03, T['autumn'] + .03, T['lake'] + .02, T['show'] + .03, T['look'] + .03, T['africa'] + .03, T['there'] + .03, T['dozen'] + .03, T['museum'] + .05, T['cta'] + .12]
BPM = 120
CHORDS = [(48, 55, 60, 64), (45, 52, 57, 60), (41, 48, 53, 57), (43, 50, 55, 59)]
QUIET = [(T['gone'] + .2, T['gone'] + 1.2, .35), (T['tip'] + .6, T['tip'] + 1.1, .4)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [(0, 'wind', 2.4), *[(.05 + i * .2, 'whoosh', .25) for i in range(5)], (1.05, 'knock', 1.2), (1.08, 'rattle', .5), (1.6, 'pop', 420), *[(1.75 + i * .09, 'click') for i in range(7)], H('neck', .05, 'boom'), H('neck', .1, 'ding', 1568), *[H('alive', .1 + i * .11, 'click') for i in range(11)], H('alive', .1, 'whoosh', .4), H('alive', .6, 'whoosh', .4), H('solve', .35, 'whoosh', .3), H('solve', .95, 'ding', 784), H('solve', 1.15, 'ding', 1046),
        H('autumn', -.1, 'rewind', .5), H('autumn', 0, 'wind', 3.5), *[H('autumn', .15 + i * .2, 'whoosh', .3) for i in range(7)], H('gone', .5, 'pop', 240), *[H('prove', .15 + .25 * i, 'pop', 420 + 90 * i) for i in range(3)], H('prove', .9, 'ding', 330), H('lake', 0, 'hum', 1.9, 90), *[H('lake', .15 + i * .3, 'pop', 300 + 60 * (i % 3)) for i in range(6)], H('moon', .1, 'ding', 1318), H('moon', .45, 'ding', 1568), H('moon', .5, 'pop', 300), H('moon', 1.05, 'pop', 340),
        H('show', 0, 'boom'), *[H('show', .15 + i * .35, 'click') for i in range(8)], H('show', .6, 'pop', 520), H('show', 1.0, 'pop', 600), *[H('inches', .95 + i * .085, 'click') for i in range(20)], H('inches', .85, 'whoosh', 1.6), H('inches', 2.65, 'ding', 1174), H('look', .05, 'whoosh', .3), H('look', .4, 'ding', 1318), H('tip', .27, 'pop', 420), H('tip', .74, 'clang', .5), H('tip', .74, 'boom'), H('african', 0, 'whoosh', .55), H('african', .55, 'ding', 1046), H('african', .6, 'ding', 1318),
        H('africa', .05, 'pop', 240), H('africa', .1, 'rattle', .3), *[H('africa', .5 + i * .36, 'whoosh', .35) for i in range(4)], H('flew', 0, 'whoosh', 2.4), *[H('flew', .25 + i * .14, 'ding', 784 + 40 * i) for i in range(16)], H('flew', 2.55, 'pop', 520), H('there', .05, 'boom'), *[H('there', .1 + i * .12, 'click') for i in range(10)], H('there', .2, 'ding', 1046), *[H('dozen', .06 + .12 * i, 'pop', 380 + 60 * i) for i in range(8)], *[H('dozen', 1.2 + i * .1, 'click') for i in range(11)],
        *[H('word', .25 + .065 * i, 'click') for i in range(11)], H('word', 1.0, 'ding', 1174), H('arrow', .25, 'whoosh', .4), H('arrow', .4, 'boom'), H('arrow', .45, 'ding', 1046), H('arrow', .6, 'ding', 1318), H('arrow', .75, 'ding', 1568), H('museum', .1, 'ding', 1568), H('museum', .0, 'hum', 1.5, 110), H('cta', 0, 'wind', 4.2), *[H('cta', .05 + i * .22, 'whoosh', .25) for i in range(4)], H('cta', .95, 'knock', .9), H('cta', 2.05, 'ding', 1046), *[H('cta', 2.65 + i * .1, 'click') for i in range(10)]]
def counter(t):
    L = 'INCHES OF SPEAR'
    if t < T['solve']: return (L, '30', 'STILL ALIVE' if t > T['alive'] else None)
    if t < T['autumn']: return None
    if t < T['lake']: return ('EVERY AUTUMN', 'THEY VANISH', None)
    if t < T['moon']: return ('THEORY', 'LAKES', None)
    if t < T['show']: return ('THEORY', 'THE MOON', None)
    if t < T['inches']: return ('GERMANY', '1822', 'TRUE STORY')
    if t < T['look']: return (L, str(round(30 * ease((t - T['inches'] - .9) / 1.7))), None)
    if t < T['tip']: return None
    if t < T['african']: return ('IRON TIP', 'NOT GERMAN', None)
    if t < T['africa']: return ('IRON TIP', 'AFRICAN', None)
    if t < T['flew']: return None
    if t < T['there']: return ('FLYING HOME', 'AFRICA TO EUROPE', None)
    if t < T['dozen']: return ('MYSTERY', 'SOLVED', None)
    if t < T['word']: return ('FOUND LIKE THIS', 'ABOUT 24', None)
    return None
