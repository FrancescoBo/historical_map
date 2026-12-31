#!/usr/bin/env python3
"""coste.py - una sola linea di costa: quella dei dati (archi con il mare, L o R = -1). La pagina disegna quella, non una costa esterna.
  python3 strumenti/coste.py mancanti index.html dati/maschera_<area>.geojson [km2]   isole di Natural Earth 1:10m assenti dai dati (soglia 0,3 km2)
  python3 strumenti/coste.py isole    index.html nuovo.html dati/isole.geojson         aggiunge le isole che mancano; le altre restano identiche
  python3 strumenti/coste.py macchie  index.html nuovo.html dati/maschera_*.geojson    da' al vicino le macchioline vuote, grigie o isolate
  python3 strumenti/coste.py verifica index.html dati/maschera_*.geojson               deve dare 0 e 0
dati/isole.geojson: Feature con properties nome, rif_lon, rif_lat. L'isola ha, anno per anno, lo stesso Stato del punto di riferimento.
Le linee gia' presenti non cambiano mai."""
import sys, json, os, urllib.request; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mappa import *
from mappa import _anelli
from shapely.geometry import Point
NE = 'https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/'
GRIGIO = 'Not yet researched'
def poli(g): return [p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' and not p.is_empty]
def terra(D):
    """terre emerse dei dati, in unita' di griglia"""
    return make_valid(_anelli([(punti(a), l >= 0) for a, l, r in zip(D['arcs'], D['L'], D['R']) if (l < 0) != (r < 0)]))
def natural_earth():
    d = os.path.join(os.path.expanduser('~'), '.cache', 'natural_earth'); os.makedirs(d, exist_ok=True); o = []
    for f in ('ne_10m_land.geojson', 'ne_10m_minor_islands.geojson'):
        p = os.path.join(d, f)
        if not os.path.exists(p): urllib.request.urlretrieve(NE+f, p)
        o += [make_valid(shape(x['geometry'])) for x in json.load(open(p))['features']]
    return poli(make_valid(unary_union(o)))
def maschere(fs, buf=.03): 
    m = unary_union([make_valid(shape(x['geometry'])) for f in fs for x in json.load(open(f))['features']]).buffer(buf); shapely.prepare(m); return m
def cella(D, C=None):
    C = C or celle(D); ids = [c for c in C if not C[c].is_empty]; T = STRtree([C[c] for c in ids])
    return lambda lon, lat: ids[int(T.nearest(Point(lon/D['g'], lat/D['g'])))]
def isole(D, fs):
    """aggiunge celle nuove in coda; la colonna della tabella e' quella del punto di riferimento"""
    g = D['g']; T = STRtree(poli(terra(D))); C = celle(D); dove = cella(D, C); fatte = []
    for x in fs:
        p = max(poli(make_valid(set_precision(scale(make_valid(shape(x['geometry'])), 1/g, 1/g, origin=(0, 0)), 1))), key=lambda q: q.area, default=None); n = x['properties']
        if p is None: continue
        v = [T.geometries[j] for j in T.query(p.buffer(2))]
        if any(q.intersection(p).area > .3*p.area for q in v): continue           # gia' presente
        if any(q.distance(p) < .5 for q in v):                                    # la griglia la incolla alla costa: si lascia una maglia di mare
            p = max(poli(make_valid(set_precision(p.difference(unary_union(v).buffer(1.2)), 1))), key=lambda q: q.area, default=None)
            if p is None or any(q.distance(p) < .5 for q in v): continue
        c = dove(n['rif_lon'], n['rif_lat']); k = len(D['table'][0]); r = list(shapely.geometry.polygon.orient(Polygon(p.exterior)).exterior.coords)
        for row in D['table']: row.append(row[c])
        D['arcs'].append(delta(r)); D['L'].append(k); D['R'].append(-1); fatte.append(n['nome'])
    return fatte
def _pezzi(D, row, quali, lati):
    """gruppi di celle contigue con lo stesso valore fra quelle in `quali`"""
    pa = {c: c for c in quali}
    def f(c):
        while pa[c] != c: pa[c] = pa[pa[c]]; c = pa[c]
        return c
    for l, r, _ in lati:
        if l in pa and r in pa and row[l] == row[r]: pa[f(l)] = f(r)
    o = defaultdict(list)
    for c in quali: o[f(c)].append(c)
    return list(o.values())
def macchie(D, masc, scrivi_tabella=True):
    """vuote (< 5 km2, in tutto il mondo: i deserti lasciati bianchi sono molto piu' grandi), grigie (< 5 km2) e schegge di Stato affacciate
    sul mare (< 0,7 km2) dentro le aree chiuse: passano al vicino con il bordo piu' lungo, o alla cella piu' vicina se sono isolate"""
    g = D['g']; C = {c: q for c, q in celle(D).items() if not q.is_empty}; A = {c: km2(scale(q, g, g, origin=(0, 0))) for c, q in C.items()}
    rp = {c: q.representative_point() for c, q in C.items()}; dentro = {c for c in C if A[c] < 5 and masc.contains(Point(rp[c].x*g, rp[c].y*g))}
    lati = [(l, r, LineString(punti(a)).length) for a, l, r in zip(D['arcs'], D['L'], D['R']) if l != r]; per = defaultdict(list)
    for l, r, n in lati:
        per[l].append((r, n)); per[r].append((l, n))
    ids = list(C); T = STRtree([C[c] for c in ids]); gr = [p['NAME'] for p in D['props']].index(GRIGIO); N = 0; att = {c for c in C if any(x < 0 for x, _ in per[c])}; ff = {}
    for iy, row in enumerate(D['table']):
        for tipo in ('vuote', 'grigie', 'schegge'):
            if tipo == 'vuote': cand = _pezzi(D, row, [c for c in C if row[c] < 0], lati); lim = 5
            elif tipo == 'grigie': cand = _pezzi(D, row, [c for c in C if row[c] == gr], lati); lim = 5
            else: cand = _pezzi(D, row, [c for c in C if row[c] >= 0 and row[c] != gr], lati); lim = .7
            nuovo = {}
            for cs in cand:
                if sum(A[c] for c in cs) >= lim or (tipo != 'vuote' and not set(cs) <= dentro): continue
                if tipo == 'schegge' and not set(cs) & att: continue
                v = defaultdict(float)
                for c in cs:
                    for o, n in per[c]:
                        if o >= 0 and o not in cs and row[o] >= 0 and row[o] != gr: v[row[o]] += n
                if v: t = max(v, key=v.get)
                elif tipo == 'vuote':
                    if (cs[0]) not in ff: ff[cs[0]] = [ids[j] for j in T.query(C[cs[0]].buffer(250))]
                    w = [c for c in ff[cs[0]] if c not in cs and row[c] >= 0]
                    if not w: continue
                    t = row[min(w, key=lambda c: C[c].distance(C[cs[0]]))]
                else: continue
                for c in cs: nuovo[c] = t
            for c, t in nuovo.items():
                N += 1
                if scrivi_tabella: row[c] = t
    return N
if __name__ == '__main__':
    cmd, a = (sys.argv[1], sys.argv[2:]) if len(sys.argv) > 1 else ('', [])
    if cmd in ('mancanti', 'verifica'):
        _, D = leggi(a[0]); fs = [x for x in a[1:] if x.endswith('json')]; lim = next((float(x) for x in a[1:] if not x.endswith('json')), .3)
        T = terra(D); t = STRtree(poli(scale(T, D['g'], D['g'], origin=(0, 0)))); m = maschere(fs, .15); n = 0
        for p in sorted(natural_earth(), key=lambda p: -p.area):
            if p.intersects(m) and km2(p) >= lim and not len(t.query(p, predicate='intersects')):
                r = p.representative_point(); n += 1; print('manca', round(km2(p), 1), 'km2', round(r.x, 3), round(r.y, 3))
        print('isole mancanti:', n)
        if cmd == 'verifica': k = macchie(D, maschere(fs), False); print('macchie:', k); sys.exit(1 if n or k else 0)
    elif cmd == 'isole':
        h, D = leggi(a[0]); print('aggiunte', isole(D, json.load(open(a[2]))['features'])); scrivi(h, D, a[1])
    elif cmd == 'macchie':
        h, D = leggi(a[0]); m = maschere(a[2:]); print('celle-anno riassegnate', [macchie(D, m) for _ in range(3)]); scrivi(h, D, a[1])
    else: print(__doc__)
