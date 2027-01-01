"""Uses Left, episode 1: the opening scene (hook) only. The rest of the Short follows once the look is approved."""
SHOTS = [('door', 4.4), ('face', 2.5), ('one', 2.1), ('gap', 2.6), ('handle', 3.4)]
TEMPO = 1.0
STARTS = [.35, 4.65, 8.15, 12.55]
BPM = 60
CHORDS = [(45, 57, 60, 64), (41, 53, 57, 60)]
MUSIC = 'drone'                     # low held notes instead of the cheerful plucks
QUIET = [(6.9, 7.2, .15), (13.6, 15.0, .5)]
BLOOM = .55                         # glow around the floating numbers
HITS = [(0, 'boom'), (4.35, 'whoosh', .5), (6.05, 'heart'), (6.55, 'heart')] + [(6.9 + k, 'knock') for k in (.35, .62, .89)] + [(10.5, 'step'), (10.95, 'step'), (12.1, 'creak', .95), (13.55, 'heart'), (14.05, 'heart'), (14.5, 'boom')]
def counter(t): return None
