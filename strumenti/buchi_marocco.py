#!/usr/bin/env python3
"""buchi_marocco.py - in ogni anno il Marocco e il Sahara Occidentale sono tutti assegnati, e solo ai nomi previsti?
  python3 strumenti/buchi_marocco.py nuovo.html dati/area_marocco.geojson   -> esce 1 se c'e' un buco o un estraneo di almeno 5 km2
I vicini (Algeria, Mauritania, Spagna) li controlla `mappa.py confronta`."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0]); from mappa import *
_, D = leggi(sys.argv[1]); m = make_valid(shape(json.load(open(sys.argv[2]))['features'][0]['geometry'])).buffer(-.006); shapely.prepare(m); peggio = strani = 0
C = {c: make_valid(scale(g, D['g'], D['g'], origin=(0, 0))) for c, g in celle(D).items()}; C = {c: g.intersection(m) for c, g in C.items() if g.intersects(m)}; A = {c: km2(g) for c, g in C.items()}
vuoto = make_valid(m.difference(unary_union(list(C.values())))); base = [km2(p) for p in getattr(vuoto, 'geoms', [vuoto])]
for y, row in zip(D['years'], D['table']):
    per = defaultdict(float); buchi = list(base)
    for c, a in A.items():
        if row[c] < 0: buchi.append(a)
        else: per[D['props'][row[c]]['NAME']] += a
    es = {n: a for n, a in per.items() if not any(s in n for s in ('Morocco', 'Sahara (', 'Sahrawi', 'Rif', 'Tangier', 'Oro', 'Juby', 'Ifni'))}
    peggio = max([peggio]+buchi); strani = max([strani]+list(es.values())); print(y, {n: round(a) for n, a in per.items() if a >= .5}, '| buco piu grande', round(max(buchi+[0]), 1), '| estranei', {n: round(a, 1) for n, a in es.items()})
print('buco piu grande', round(peggio, 1), 'km2; estranei', round(strani, 1), 'km2'); sys.exit(1 if peggio >= 5 or strani >= 5 else 0)
