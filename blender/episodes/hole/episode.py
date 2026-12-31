_rw = lambda s, a, b: [(s, round((a + (b - a) * j / 4) / 2) * 2) for j in range(5)]
REWIND = _rw('earth', 130, 20) + _rw('city', 50, 10) + _rw('street', 122, 20) + _rw('sofa', 84, 40) + _rw('jump', 84, 68)
T0 = 5.0 + len(REWIND) / 24                                # the main story starts here; its times below are relative to this
SHOTS = [('hook', 5.0), ('rewind', len(REWIND) / 24, REWIND), ('garden', 3.75), ('bellcu', 4.25), ('jump', 3.7), ('sofa', 3.65), ('street', 5.2), ('can', 4.8), ('city', 2.15), ('food', 3.95), ('earth', 5.7),
         ('everybody', 3.15), ('alone', 3.2), ('night', 4.8), ('far', 2.6), ('home', 1.55), ('past', 2.45), ('last', 1.5), ('fall', .625, [('garden', i) for i in range(15)]), ('outro', 8.5)]
TEMPO = 1.05
STARTS = [.05, 3.8, 8.05, 11.7, 15.4, 20.6, 25.4, 31.5, 37.2, 43.7, 48.7, 51.0, 55.0]
END = T0 + 57.025                                         # the epilogue starts here
STARTS = [.05, 2.72, 4.45] + [x + T0 for x in STARTS] + [END + .2, END + 3.25, END + 5.85]
BPM = 122
CHORDS = [(60, 64, 67, 72), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)]
QUIET = [(43.5, 50.9, .0), (40.3, 43.5, .45)]             # music level in these stretches (start, end, level)
TAG = (END + 4.2, END + 8.4, 'FOLLOW + SUBSCRIBE')
HITS = [(0, 'whoosh', .5), (.32, 'boom'), (1.95, 'pop', 260), (2.13, 'pop', 320), (2.57, 'bell', .5), (2.0, 'bell', .35), (3.4, 'whoosh'), (5.55, 'bell'), (5.85, 'bell', .6),
        (9.4, 'whoosh', .5), (9.62, 'whoosh', .5), (10.62, 'pop', 240), (10.70, 'pop', 280), (10.77, 'pop', 320), (10.85, 'pop', 360),
        (11.4, 'whoosh'), (11.75, 'pop', 220), (12.28, 'pop', 280), (13.03, 'pop', 350), (13.1, 'boom'), (15.0, 'whoosh'), (16.8, 'boom'),
        (20.97, 'clang'), (22.9, 'whoosh', .8), (23.45, 'boom'), (24.3, 'clang', .7), (24.44, 'clang', .8), (25.0, 'whoosh'), (26.6, 'boom'), (27.15, 'whoosh'), (28.0, 'rattle', 3.2),
        (31.1, 'whoosh', .9), (33.0, 'boom'), (36.8, 'whoosh'), (37.2, 'purr', 3.0), (43.4, 'crickets', 2.5), (48.4, 'crickets', 2.3)]
HITS += [(48.75 + .295 * i, 'bell', .18 + .10 * i) for i in range(8)] + [(51.0 + .28 * i, 'bell', .55) for i in range(12)] + [(55.96, 'whoosh', .5), (55.98, 'bell', .8)]
HITS = [(h[0] + T0, *h[1:]) for h in HITS] + [(0, 'boom'), (2.5, 'whoosh', .9), (3.5, 'bell', .8), (4.0, 'bell', .5), (5.0, 'rewind', T0 - 5.0), (T0 + 56.7, 'boom'), (END + 3.2, 'whoosh', .5)]
HITS += [(END + 3.7 + .13 * i, 'pop', 240 + 45 * i) for i in range(4)] + [(END + 5.8, 'pop', 300), (END + 6.1, 'bell', .8), (END + 7.4, 'bell', .6)]
QUIET = [(a + T0, b + T0, g) for a, b, g in QUIET]
def counter(t):
    if t < 5.0: return ('KITTENS', f'{2 ** 33:,}', None)
    if t < T0: return ('REWIND', f'{2 ** round(33 * (1 - (t - 5.0) / (T0 - 5.0))):,}', None)
    return story(t - T0)
def story(t):
    """Every jump doubles everything that goes in: 2^10 = 1,024; 2^20 = 1,048,576; 2^33 = 8,589,934,592."""
    k = lambda n, sub=None: ('KITTENS', f'{2 ** int(n):,}', sub or f'JUMP {int(n)}')
    if t < 2.17: return ('KITTENS', '1', None)
    if t < 11.05: return k(1)
    if t < 11.75: return k(2)
    if t < 15.35: return k(3 + (t >= 12.28) + (t >= 13.03))
    if t < 20.55: return k(min(10, 5 + 5 * (t - 15.35) / 1.4))
    if t < 25.35: return ('TRASH CANS', '1' if t < 23.9 else '2', None)
    if t < 27.5: return k(min(20, 10 + 10 * (t - 25.35) / 1.2))
    if t < 31.45: return k(20, '65 TONS OF CAT FOOD A DAY' if t > 28.9 else None)
    if t < 37.15: n = min(33, 20 + 13 * (t - 31.45) / 1.5); return k(n, 'MORE THAN EVERYONE ON EARTH' if t > 33.6 else None)
    if t < 40.3: return k(33, 'EVERYBODY GETS ONE')
    if t < 45.9: return ('BISCUITS FOUND', '0', None)
