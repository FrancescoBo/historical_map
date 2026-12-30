#!/usr/bin/env python3
"""buchi2.py - anni 1800-1845: la terra dell'area di lavoro (contorno del 1850) e' tutta assegnata a uno Stato?
  python3 strumenti/buchi2.py index.html dati/maschera_italia.geojson   -> esce 1 se c'e' un buco di almeno 5 km2"""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0]); from mappa import *
_, D = leggi(sys.argv[1]); m = make_valid(shape(json.load(open(sys.argv[2]))['features'][0]['geometry']))
NO = 'Not yet researched'
terra = unary_union([g for n, g in anno(D, 1850).items() if n != NO]).intersection(m); peggio = (0, None)
for y in range(1800, 1850, 5):
    r = make_valid(terra.difference(unary_union([g for n, g in anno(D, y).items() if n != NO])))
    p = max(getattr(r, 'geoms', [r]), key=km2); a = km2(p)
    print(y, f'senza Stato: totale {km2(r):.1f} km2, pezzo piu grande {a:.2f} km2')
    if a > peggio[0]: peggio = (a, y)
print(f'anni controllati 10 - buco piu grande {peggio[0]:.2f} km2 ({peggio[1]})'); sys.exit(1 if peggio[0] >= 5 else 0)
