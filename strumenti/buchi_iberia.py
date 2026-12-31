#!/usr/bin/env python3
"""buchi_iberia.py - in ogni anno l'area iberica e' tutta assegnata? Segnala anche i pezzetti isolati e controlla che la Francia non sia cambiata.
  python3 strumenti/buchi_iberia.py nuovo.html dati/area_iberia.geojson [vecchio.html]   -> esce 1 se c'e' un buco di almeno 5 km2 o se la Francia cambia di oltre 3 km2.
Differenza nota: circa 1,5 km2 in otto punti dei Pirenei, dove la vecchia linea incrociava se' stessa (vedi «Aperto» in FONTI_CONFINI.md)."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0]); from mappa import *
_, D = leggi(sys.argv[1]); m = make_valid(shape(json.load(open(sys.argv[2]))['features'][0]['geometry'])).buffer(-.006); peggio = 0; D0 = leggi(sys.argv[3])[1] if len(sys.argv) > 3 else None; diversa = 0
for y in D['years']:
    A = anno(D, y); ok = {n: make_valid(g) for n, g in A.items() if n != 'Not yet researched' and g.intersects(m)}
    r = make_valid(m.difference(unary_union(list(ok.values()))))
    b = sorted(((round(km2(p), 1), round(p.representative_point().x, 2), round(p.representative_point().y, 2)) for p in getattr(r, 'geoms', [r]) if not p.is_empty), reverse=True)
    peggio = max(peggio, b[0][0] if b else 0); P = {n: g.intersection(m) for n, g in ok.items()}
    fr = [(n, round(km2(p), 1), round(p.representative_point().x, 2), round(p.representative_point().y, 2)) for n, g in P.items() for p in getattr(g, 'geoms', []) if p.geom_type == 'Polygon' and p.boundary.length and 1.5 < km2(p) < 30 and p.within(m.buffer(-.01))]
    ar = {n: round(km2(g)) for n, g in P.items()}; ar = {n: v for n, v in ar.items() if v >= 1}
    print(y, ar, '| buchi >=1 km2:', [x for x in b if x[0] >= 1][:6], '| isole:', fr[:8])
    if D0:
        V = anno(D0, y); F = [n for n in V if n.startswith(('France', 'French Rep', 'French Emp', 'French State'))]
        d = sum(km2(make_valid(V[n]).symmetric_difference(make_valid(A[n]))) for n in F); diversa = max(diversa, d)
print('buco piu grande', peggio, 'km2'); print('Francia: differenza massima', round(diversa, 3), 'km2') if D0 else None; sys.exit(1 if peggio >= 5 or diversa > 3 else 0)
