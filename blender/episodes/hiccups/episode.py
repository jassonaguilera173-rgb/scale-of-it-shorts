"""This Man Had the Hiccups for 68 Years. Times are seconds in the finished video."""
def ease(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
SHOTS = [('hic', 2.9), ('years', 3.0), ('pig', 1.6), ('farmer', 1.8), ('hog', 2.7), ('lift', 1.4), ('falls', 0.9), ('up', 0.9), ('first', 1.1), ('pass', 2.4), ('forty', 2.2), ('night', 1.5), ('doctor', 1.6), ('bang', 2.0), ('scare', 1.5), ('still', 1.9), ('mail', 2.8), ('cures', 1.8), ('none', 1.3), ('on', 1.9), ('kids', 1.9), ('quiet', 4.2), ('pages', 1.9), ('total', 3.2), ('nobody', 2.4), ('cta', 3.4)]
TEMPO = 1.0
T = {}; t = 0
for s in SHOTS: T[s[0]] = t; t += round(s[1] * 24) / 24
END = t
STARTS = [.03, T['pig'] + 0.1, T['farmer'] + 0.05, T['pass'] + 0.1, T['forty'] + 0.05, T['mail'] + 0.1, T['on'] + 0.05, T['quiet'] + 0.5, T['pages'] + 0.1, T['cta'] + 0.2]
BPM = 100
CHORDS = [(45, 52, 57, 60), (41, 48, 53, 57), (48, 55, 60, 64), (43, 50, 55, 59)]
QUIET = [(T['quiet'], T['pages'], .0), (T['first'], T['pass'], .5)]
TAG = (T['cta'] + .15, 99, 'FOLLOW + SUBSCRIBE')
H = lambda k, d, *a: (T[k] + d, *a)
HITS = [*[h for a in (.35, 1.25, 2.2) for h in ((a, 'pop', 420), (a + .02, 'knock', .8), (a + .12, 'clang', .25))], H('years', .95, 'pop', 420), H('years', 1.55, 'whoosh', .6), H('years', 1.9, 'ding', 784), H('years', 2.25, 'pop', 420), H('pig', -.05, 'rewind', .5), *[H('pig', .5 + i * .22, 'purr', .14) for i in range(4)], H('farmer', .5, 'ding', 1046), *[H('farmer', .2 + i * .35, 'click') for i in range(4)], H('hog', 1.05, 'boom', .9), H('hog', 1.1, 'clang', .5), H('hog', .3, 'purr', .25),
        H('lift', .1, 'hum', 1.2, 75), H('lift', .2, 'rattle', 1.1), H('falls', .02, 'whoosh', .3), H('falls', .30, 'boom', 1.2), H('falls', .32, 'rattle', .3), H('up', .05, 'whoosh', .3), H('up', .5, 'pop', 620), H('first', .40, 'pop', 420), H('first', .42, 'knock', .9), H('first', .62, 'ding', 330), H('pass', .2, 'whoosh', .3), H('pass', 1.62, 'pop', 420), H('pass', 1.64, 'knock', .9),
        *[h for i in range(6) for h in (H('forty', .18 + .36 * i, 'pop', 400 + 20 * i), H('forty', .20 + .36 * i, 'click'))], H('night', .0, 'crickets', 1.4), H('night', .28, 'pop', 400), H('night', .3, 'rattle', .2), H('night', 1.0, 'pop', 400), H('night', 1.02, 'rattle', .2), H('doctor', .45, 'pop', 420), H('doctor', .5, 'clang', .3), H('doctor', 1.15, 'pop', 420), *[H('bang', .1 + i * .25, 'click') for i in range(7)], H('bang', .55, 'pop', 420), H('scare', .08, 'boom', 2.2), H('scare', .08, 'splash', .5), H('scare', .09, 'knock', 2.0), *[H('scare', .25 + i * .09, 'whoosh', .12) for i in range(11)], H('scare', .75, 'pop', 300), H('still', .35, 'pop', 420), H('still', .37, 'knock', .8), H('still', 1.25, 'pop', 420), H('still', 1.27, 'knock', .8),
        H('mail', .0, 'rattle', 2.7), H('mail', .0, 'whoosh', 1.6), *[H('mail', .2 + i * .24, 'click') for i in range(10)], H('mail', .75, 'pop', 420), H('mail', 2.0, 'pop', 420), H('cures', .1, 'whoosh', .4), *[H('cures', .4 + i * .12, 'pop', 800 + 50 * (i % 3)) for i in range(4)], H('cures', .95, 'pop', 420), H('none', .55, 'pop', 400), H('none', .6, 'ding', 262), *[H('on', .1 + i * .25, 'click') for i in range(7)], H('on', .35, 'pop', 420), H('on', 1.15, 'pop', 420), *[H('kids', .1 + i * .06, 'pop', 500 + 60 * i) for i in range(8)], H('kids', .75, 'pop', 420), H('kids', .85, 'boom', .5),
        *[H('quiet', .5 * i, 'click') for i in range(8)], *[H('pages', .10 + i * .15, 'whoosh', .22) for i in range(9)], *[H('total', .15 + i * .13, 'pop', 300 + 40 * (i % 7)) for i in range(20)], H('total', 2.75, 'boom', 1.4), H('total', 2.8, 'ding', 1046), H('nobody', .55, 'pop', 300), H('nobody', .77, 'pop', 340), H('nobody', .99, 'pop', 380), H('cta', 1.5, 'whoosh', .5), H('cta', 2.62, 'pop', 420), H('cta', 2.64, 'purr', .25), H('cta', 2.8, 'ding', 1318)]
def counter(t):
    n = lambda a, b, k, d: f'{round(a + (b - a) * max(0, min(1, (t - T[k]) / d))):,}'
    P = 'HICCUPS'
    if t < T['years']: return (P, f'{419999997 + sum(t >= a for a in (.35, 1.25, 2.2)):,}', None)
    if t < T['pig']: return ('YEAR', '1922' if t < T['years'] + 1.6 else '1990', None)
    if t < T['first'] + .4: return (P, '0', None)
    if t < T['pass'] + 1.62: return (P, '1', None)
    if t < T['forty']: return (P, '2', None)
    if t < T['night']: return ('HICCUPS A MINUTE', '40', 'UP TO')
    if t < T['mail']: return (P, f"{int(1e6 * (1 + 30 * (t - T['night']) / (T['mail'] - T['night']))):,}", None)
    if t < T['on']: return ('LETTERS', n(0, 4000, 'mail', 2.7), None)
    if t < T['quiet']: return (P, f"{int(1e6 * (60 + 359 * (t - T['on']) / (T['quiet'] - T['on']))):,}", None)
    if t < T['pages']: return ('FEBRUARY 1990', '...', None)
    if t < T['total']: return ('YEARS', n(0, 68, 'pages', 1.7), None)
    if t < T['nobody']: return (P, n(0, 420000000, 'total', 2.7), 'AND MORE' if t > T['total'] + 2.7 else None)
    return None
