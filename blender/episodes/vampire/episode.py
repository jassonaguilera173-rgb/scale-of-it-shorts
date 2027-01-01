"""A Vampire Moved to Alaska. Then Summer Came. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('freezer', 4.05), ('sunup', 2.5), ('paradise', 2.1), ('brochure', 1.65), ('utq', 2.2), ('sets', 2.35), ('sixty', 2.3), ('packs', 2.5), ('noon', 2.1), ('choir', 1.75), ('friends', 3.45), ('sliver', 3.3), ('risen', 2.6), ('eighty', 2.3), ('page2', 2.45), ('knock', 1.95), ('soup', 2.3), ('see', 1.6), ('cta', 4.0)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.03, T['paradise'] + .03, T['brochure'] + .03, T['packs'] + .03, T['noon'] + .03, T['sliver'] + .05, T['risen'] + .03, T['page2'] + .05, T['knock'] + .05, T['see'] + .05, T['cta'] + .15]
BPM = 124
CHORDS = [(45, 52, 57, 60), (41, 48, 53, 57), (43, 50, 55, 59), (40, 47, 52, 56)]
QUIET = [(T['sliver'] + 1.2, T['sliver'] + 2.2, .3), (T['page2'] + .6, T['page2'] + 1.4, .5)]
TAG = (T['cta'] + .1, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [(.15, 'knock', .8), (.2, 'whoosh', .6), (.4, 'rattle', 3.4), (1.2, 'ding', 1568), H('sunup', .05, 'ding', 784), H('sunup', .3, 'ding', 988), H('sunup', 0, 'whoosh', 2.2), H('paradise', -.1, 'rewind', .5), *[H('paradise', .5 + i * .22, 'pop', 620 + 70 * i) for i in range(5)], H('brochure', .05, 'whoosh', .4), H('brochure', .5, 'ding', 1046),
        H('utq', 0, 'wind', 2.2), H('utq', .2, 'ding', 523), H('utq', .7, 'ding', 784), H('sets', .2, 'whoosh', 1.8), H('sets', 1.9, 'boom'), H('sixty', 0, 'wind', 2.3), *[H('sixty', i * .1, 'click') for i in range(18)], H('sixty', 1.75, 'ding', 1174), H('packs', 0, 'rattle', 2.3), *[H('packs', .1 + i * .3, 'knock', .4) for i in range(8)], H('noon', .1, 'ding', 1046), H('noon', .5, 'ding', 1046), *[H('noon', .1 + i * .32, 'knock', .25) for i in range(6)],
        *[H('choir', .1 + i * .4, 'ding', n) for i, n in enumerate((659, 784, 880, 1046))], H('friends', 0, 'wind', 3.4), *[H('friends', .2 + i * .55, 'whoosh', .35) for i in range(6)], H('friends', 2.6, 'ding', 1318), H('sliver', 1.2, 'hum', 1.9, 110), H('sliver', 1.25, 'ding', 1568), H('sliver', 1.9, 'rattle', .9), H('risen', .25, 'whoosh', 1.0), H('risen', 1.1, 'boom'), *[H('risen', .1 + i * .35, 'knock', .5) for i in range(7)], H('eighty', 0, 'whoosh', 2.0), *[H('eighty', i * .14, 'knock', .25) for i in range(16)],
        H('page2', .15, 'whoosh', .5), H('page2', .7, 'boom'), H('page2', 1.1, 'ding', 330), H('knock', .05, 'knock', 1.5), H('knock', .33, 'knock', 1.5), H('knock', .5, 'whoosh', .4), H('soup', .3, 'whoosh', .4), H('soup', .8, 'pop', 420), H('soup', .9, 'ding', 784), H('soup', 1.3, 'ding', 988), H('see', .02, 'click'), H('see', .3, 'ding', 880), H('cta', 0, 'wind', 3.8), H('cta', .5, 'ding', 784), H('cta', 1.4, 'pop', 420), H('cta', 2.5, 'pop', 520)]
def counter(t):
    n = lambda a, b, k, d: str(round(a + (b - a) * ease((t - T[k]) / d))); S, D = 'DAYS OF SUN', 'DAYS OF DARKNESS'
    if t < T['sunup']: return (S, '58', 'IN A ROW')
    if t < T['paradise']: return (S, n(58, 61, 'sunup', 2.3), 'IN A ROW')
    if t < T['sets']: return None
    if t < T['sixty']: return (D, '0', None)
    if t < T['packs']: return (D, n(0, 65, 'sixty', 1.75), None)
    if t < T['noon']: return None
    if t < T['choir']: return (D, '12', '12:00 NOON')
    if t < T['friends']: return (D, '30', None)
    if t < T['sliver']: return (D, n(40, 64, 'friends', 3.2), None)
    if t < T['risen']: return (D, '65', 'JANUARY')
    if t < T['eighty']: return (S, n(0, 20, 'risen', 2.6), 'MAY')
    if t < T['page2']: return (S, n(20, 80, 'eighty', 2.0) + ('+' if t > T['eighty'] + 2.0 else ''), None)
    if t < T['see']: return None
    return None
