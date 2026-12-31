import math
SHOTS = [('window', 3.6), ('table', 6.5), ('street', 2.85), ('city', 3.55), ('bed', 2.8)]
TEMPO = 1.08
STARTS = [0.08, 3.68, 10.18, 13.02, 16.6]
A, B, C, D = 3.6, 10.1, 12.95, 16.5                       # cut times
NIGHTS = [A + 3.95, A + 4.75, A + 5.35]                   # growth jumps, same times as kitten.py table()
HITS = [(0, 'purr', 3.6), (.0, 'boom'), (A - .35, 'whoosh'), (NIGHTS[0], 'pop', 200), (NIGHTS[1], 'pop', 250), (NIGHTS[2], 'pop', 315),
        (B - .35, 'whoosh'), (B, 'boom'), (C - .35, 'whoosh'), (C, 'boom'), (D - .35, 'whoosh'), (D, 'purr', 2.8)]
BPM = 116
CHORDS = [(57, 60, 64, 69), (53, 57, 60, 65), (60, 64, 67, 72), (55, 59, 62, 67)]
def counter(t):
    """9 lb doubled every night: night 11 = 18,432 lb, night 24 = 150,994,944 lb."""
    f = lambda n: f'{round(9 * 2 ** n):,} LB'
    if t < A: return ('NIGHT 24', f(24), None)
    if t < B: n = sum(t >= x for x in NIGHTS); return (f'NIGHT {n}' if n else 'NIGHT 0', f(n), 'A NORMAL CAT' if n == 0 else 'x2 EVERY NIGHT')
    if t < C: n = 3 + 8 * min(1, (t - B) / 1.1); return (f'NIGHT {int(n)}', f(int(n)), 'HEAVIER THAN AN ELEPHANT' if n >= 11 else None)
    if t < D: n = 11 + 13 * min(1, (t - C) / 1.5); return (f'NIGHT {int(n)}', f(int(n)), 'HEAVIER THAN THE TITANIC' if n >= 24 else None)
    return ('NIGHT 24', f(24), None)
