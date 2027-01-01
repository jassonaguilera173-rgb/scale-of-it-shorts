"""Uses Left, episode 1: the whole Short (hook, rewind, story, cliffhanger, loop back to the start). Edit by the channel owner."""
_rw = lambda s, a, b, n: [(s, round((a + (b - a) * j / (n - 1)) / 2) * 2) for j in range(n)]
REWIND = _rw('handle', 78, 20, 8) + _rw('gap', 58, 6, 8) + _rw('one', 46, 6, 6) + _rw('facea', 56, 8, 8) + _rw('door', 100, 10, 8)
REWIND = [x for x in REWIND for _ in (0, 1)]; R = len(REWIND) / 24
SHOTS = [('door', 4.4), ('face', 2.5, [('facea', i) for i in range(60)]), ('one', 2.1), ('gap', 2.6), ('handle', 3.4), ('rewind', R, REWIND), ('fix', 4.0), ('zap', 1.6), ('wake', 3.1), ('mug', 5.6), ('hone', 2.3), ('shut', 4.4), ('valve', 4.2),
         ('zero', 1.7), ('sleep', 2.6), ('walk', 3.5), ('enter', 6.2), ('knock', 50 / 24, [('one', i) for i in range(50)]), ('end', 75 / 24, [('door', i) for i in range(74, -1, -1)])]
AT = {}; _t = 0
for _s in SHOTS: AT[_s[0]] = _t; _t += _s[1]
TEMPO = 1.05                        # cloned voice, nudged to fit the picture
STARTS = [.2, 4.72, 8.15, 12.55, 15.02] + [AT[s] + d for s, d in (('fix', .15), ('zap', .42), ('wake', .12), ('mug', .12), ('mug', 3.78), ('hone', .12), ('shut', .12), ('valve', .12), ('zero', .12), ('walk', .17), ('enter', .34), ('enter', 3.87), ('enter', 5.15), ('end', .30), ('end', 2.49))]
BPM = 60
CHORDS = [(45, 57, 60, 64), (41, 53, 57, 60)]
MUSIC = 'drone'                     # low held notes instead of the cheerful plucks
QUIET = [(6.9, 7.2, .15), (13.6, 15.0, .5), (AT['knock'], AT['knock'] + 1.4, .2)]
BLOOM = .55                         # glow around the floating numbers
_k = lambda t0: [(t0 + k, 'knock') for k in (.35, .62, .89)]
HITS = [(0, 'boom'), (4.35, 'whoosh', .5), (6.05, 'heart'), (6.55, 'heart')] + _k(6.9) + [(10.5, 'step'), (10.95, 'step'), (12.1, 'creak', .95), (13.55, 'heart'), (14.05, 'heart'), (14.5, 'boom'), (15.0, 'rewind', R)]
HITS += [(AT['fix'] + x, 'rattle', .35) for x in (.9, 1.8, 2.7)] + [(AT['zap'], 'boom'), (AT['zap'], 'clang', .8), (AT['zap'] + .05, 'whoosh', .5), (AT['zap'] + .55, 'step'), (AT['zap'] + .75, 'clang', .4)]
HITS += [(AT['wake'] + .60 + .30 * i, 'pop', 260 + 50 * i) for i in range(5)] + [(AT['wake'] + 2.15, 'boom')] + [(AT['mug'] + 3.75, 'bell', .6), (AT['hone'] + 1.5, 'heart'), (AT['hone'] + 2.0, 'heart')]
HITS += [(AT['shut'] + 1.9, 'creak', .45), (AT['shut'] + 2.2, 'clang', .3), (AT['shut'] + 3.05, 'rattle', .7), (AT['valve'] + .9, 'rattle', .7), (AT['zero'] + .62, 'bell', .9), (AT['sleep'], 'crickets', 2.6), (AT['walk'], 'crickets', 3.5)]
HITS += [(AT['walk'] + .26 + .526 * i, 'step') for i in range(6)] + [(AT['enter'] + 3.3, 'creak', .5)] + [(AT['enter'] + 3.72 + .24 * i, 'step') for i in range(4)] + [(AT['enter'] + 4.98, 'knock'), (AT['enter'] + 5.35, 'boom'), (AT['enter'] + 5.8, 'heart')]
HITS += _k(AT['knock']) + [(AT['knock'] + 1.5, 'heart'), (AT['end'] + .3, 'heart'), (AT['end'] + .8, 'heart'), (AT['end'] + 2.6, 'heart')]
def counter(t): return None
