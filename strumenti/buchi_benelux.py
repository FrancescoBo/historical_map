#!/usr/bin/env python3
"""buchi_benelux.py - in ogni anno l'area dei tre Stati del Benelux e' tutta assegnata? Segnala anche i pezzetti isolati.
  python3 strumenti/buchi_benelux.py index.html dati/area_benelux.geojson   -> esce 1 se c'e' un buco di almeno 5 km2"""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0]); from mappa import *
_, D = leggi(sys.argv[1]); m = make_valid(shape(json.load(open(sys.argv[2]))['features'][0]['geometry'])).buffer(-.006); peggio = 0; vecchio = None
for y in D['years']:
    A = anno(D, y); ok = {n: g for n, g in A.items() if n != 'Not yet researched' and g.intersects(m)}
    r = make_valid(m.difference(unary_union([make_valid(g) for g in ok.values()])))
    b = sorted(((round(km2(p), 1), round(p.representative_point().x, 2), round(p.representative_point().y, 2)) for p in getattr(r, 'geoms', [r]) if not p.is_empty), reverse=True)
    peggio = max(peggio, b[0][0] if b else 0)
    fr = [(n, round(km2(p), 1), round(p.representative_point().x, 2), round(p.representative_point().y, 2)) for n, g in ok.items() for p in getattr(make_valid(g).intersection(m), 'geoms', []) if p.geom_type == 'Polygon' and p.boundary.length and 1.5 < km2(p) < 30 and p.within(m.buffer(-.01))]
    ar = {n: round(km2(make_valid(g).intersection(m))) for n, g in ok.items()}; ar = {n: v for n, v in ar.items() if v >= 1}
    print(y, ar, '| buchi >=1 km2:', [x for x in b if x[0] >= 1][:6], '| isole:', fr[:8])
print('buco piu grande', peggio, 'km2'); sys.exit(1 if peggio >= 5 else 0)
