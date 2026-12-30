#!/usr/bin/env python3
"""buchi.py - in ogni anno >= 1850 il territorio dell'Italia di oggi (2025) e' assegnato?
  python3 strumenti/buchi.py index.html      -> esce 1 se c'e' un buco di almeno 5 km2"""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0]); from mappa import *
_, D = leggi(sys.argv[1]); italia = anno(D, 2025)['Italy']; peggio = (0, None); n = 0
for y in [y for y in D['years'] if y >= 1850]:
    r = make_valid(italia.difference(unary_union(list(anno(D, y).values()))))
    m = max((km2(p) for p in getattr(r, 'geoms', [r])), default=0); n += 1
    if m > peggio[0]: peggio = (m, y)
    if m >= 5: print('BUCO', y, round(m, 1), 'km2')
print(f'anni controllati {n} - buco piu grande {peggio[0]:.2f} km2 ({peggio[1]})'); sys.exit(1 if peggio[0] >= 5 else 0)
