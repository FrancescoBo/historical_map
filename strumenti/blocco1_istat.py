#!/usr/bin/env python3
"""blocco1_istat.py - prima meta' del blocco 1: dentro l'Italia di oggi, 1850-1915, dai livelli ISTAT.
  python3 strumenti/blocco1_istat.py index.html CARTELLA_NUOVI
Regola: il contorno esterno (coste e confini non cambiati) resta quello della mappa; ISTAT da' solo le linee INTERNE.
I buchi tra i due contorni vanno allo Stato piu' vicino, per fasce crescenti."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mappa import *
from mappa import _areali
QUI = os.path.dirname(os.path.abspath(__file__)) + '/../dati/'
_, D = leggi(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
oggi = make_valid(anno(D, 2025)['Italy'])
circ = [(f['properties'], make_valid(shape(f['geometry']))) for f in json.load(open(QUI+'istat_circondari_1861.geojson'))['features']]
ann = [(f['properties'], make_valid(shape(f['geometry']))) for f in json.load(open(QUI+'istat_annessioni.geojson'))['features']]
def riempi(st, area):
    st = {n: make_valid(g.intersection(area)) for n, g in st.items()}
    for d in (.004, .008, .016, .03, .06, .12, .3):
        resto = make_valid(area.difference(unary_union(list(st.values()))))
        if km2(resto) < .5: break
        for n in sorted(st, key=lambda n: st[n].area):
            q = make_valid(resto.intersection(st[n].buffer(d))); st[n] = make_valid(st[n].union(q)); resto = make_valid(resto.difference(q))
    return st
def stati(y):
    s = {}
    for p, g in circ: s.setdefault(p['stato_1850_1855'] if y < 1860 else 'Kingdom of Sardinia' if y == 1860 else 'Kingdom of Italy', []).append(g)
    for p, g in ann:
        n = ('Austrian Empire' if y < 1870 else 'Kingdom of Italy') if p['annessione'] == '1866' else ('Papal States' if y < 1870 else 'Kingdom of Italy') if p['annessione'] == '1870' else 'Austrian Empire' if y < 1870 else 'Austria-Hungary'
        s.setdefault(n, []).append(g)
    return {n: unary_union([x.buffer(.0004) for x in v]) for n, v in s.items()}
memo = {}
for y in range(1850, 1920, 5):
    k = 1850 if y < 1860 else y if y < 1870 else 1870
    if k not in memo: memo[k] = riempi(stati(k), oggi)
    json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'NAME': n}, 'geometry': mapping(_areali(g))} for n, g in memo[k].items()]}, open(f'{out}/{y}.geojson', 'w'), ensure_ascii=False)
    print(y, {n: round(km2(g)) for n, g in memo[k].items()})
