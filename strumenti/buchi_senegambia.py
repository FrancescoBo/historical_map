#!/usr/bin/env python3
"""buchi_senegambia.py - in ogni anno Mauritania, Senegal e Gambia sono tutti assegnati, e solo ai nomi previsti? Elenca anche le enclavi.
  python3 strumenti/buchi_senegambia.py nuovo.html dati/area_senegambia.geojson   -> esce 1 se c'e' un buco o un estraneo di almeno 5 km2"""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0]); from mappa import *
_, D = leggi(sys.argv[1]); m = make_valid(shape(json.load(open(sys.argv[2]))['features'][0]['geometry'])).buffer(-.006); shapely.prepare(m); peggio = strani = 0
C = {c: make_valid(scale(g, D['g'], D['g'], origin=(0, 0))) for c, g in celle(D).items()}; C = {c: g.intersection(m) for c, g in C.items() if g.intersects(m)}; A = {c: km2(g) for c, g in C.items()}
vuoto = make_valid(m.difference(unary_union(list(C.values())))); base = [km2(p) for p in getattr(vuoto, 'geoms', [vuoto])]
OK = {'Senegal', 'The Gambia', 'Mauritania', 'French Sudan', 'Portuguese Guinea', 'Bundu', 'Gajaaga', 'Kaabu', 'Fuladu', 'Rip (marabout state)', 'Wuli (Mandinka kingdom)', 'Mandinka states of the Gambia', 'Jola of Lower Casamance', 'Soninke of Guidimakha', 'Moors of the Hodh', 'Reguibat and other Saharan tribes', 'Gambia Colony', 'Gambia Colony and Protectorate', 'Senegal (France)', 'Mauritania (France)', 'Senegal (British occupation)', 'Gorée (British occupation)', 'Imamate of Futa Toro'}
def mio(n, y): return n in OK or n.startswith(('Kingdom of ', 'Emirate of ', 'Peoples of ')) or (n.endswith('(French protectorate)') and 'Morocco' not in n)
enc = {}
for y, row in zip(D['years'], D['table']):
    per = defaultdict(float); buchi = list(base); st = defaultdict(list)
    for c, a in A.items():
        if row[c] < 0: buchi.append(a)
        else: n = D['props'][row[c]]['NAME']; per[n] += a; st[n].append(C[c])
    es = {n: a for n, a in per.items() if not mio(n, y)}; peggio = max([peggio]+buchi); strani = max([strani]+list(es.values()))
    G = {n: make_valid(unary_union(v).buffer(.007)) for n, v in st.items()}
    for n, g in G.items():
        for p in getattr(g, 'geoms', [g]):
            if m.boundary.distance(p) < .001: continue
            t = [k for k, q in G.items() if k != n and q.intersects(p)]
            if len(t) == 1: enc.setdefault((n, t[0], round(p.representative_point().x, 1), round(p.representative_point().y, 1), round(km2(p))), []).append(y)
    print(y, {n: round(a) for n, a in per.items() if a >= .5}, '| buco piu grande', round(max(buchi+[0]), 1), '| estranei', {n: round(a, 1) for n, a in es.items()})
print('enclavi (stato, circondato da, dove, km2, anni):'); [print(' ', k, v[0], '-', v[-1]) for k, v in enc.items()]
print('buco piu grande', round(peggio, 1), 'km2; estranei', round(strani, 1), 'km2'); sys.exit(1 if peggio >= 5 or strani >= 5 else 0)
