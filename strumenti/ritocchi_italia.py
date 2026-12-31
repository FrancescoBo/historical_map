#!/usr/bin/env python3
"""ritocchi_italia.py - correzioni del blocco Italia (31/12/2026): confine di Rapallo 1920-1940, Fiume, Zara; Stato dei Presidi nel 1800.
  python3 strumenti/ritocchi_italia.py index.html CARTELLA_NUOVI
Linee: dati/strati_ritocchi_italia.geojson (OpenHistoricalMap; Presidi a mano). Il confine con l'Austria non cambia. Scrive dati/maschera_ritocchi_italia.geojson."""
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from coste import *
Q = os.path.dirname(os.path.abspath(__file__))+'/../dati/'; _, D = leggi(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
S = {f['properties']['id']: make_valid(shape(f['geometry'])) for f in json.load(open(Q+'strati_ritocchi_italia.geojson'))['features']}
def U(*g): return make_valid(unary_union(list(g)))
def grandi(g, m=3): return U(*[p for p in poli(make_valid(g)) if km2(p) >= m]) if not g.is_empty else g
def salva(y, fs): json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'NAME': n}, 'geometry': mapping(g)} for n, g in fs if not g.is_empty]}, open(f'{out}/{y}.geojson', 'w'))
ZARA = box(14.95, 43.85, 15.55, 44.35); ZONA = U(box(13.3, 44.3, 14.95, 46.55), ZARA)
# 1800: i Presidi (Orbetello, Argentario, Talamone, Giannutri) erano ancora del re di Napoli, che li cedette il 28/3/1801
P = U(make_valid(S['presidi_1800'].intersection(anno(D, 1800)['Grand Duchy of Tuscany'])), box(11.07, 42.22, 11.13, 42.28)); M = [P]; salva(1800, [('Kingdom of Naples', P)])
for y in range(1920, 1945, 5):
    A = anno(D, y); I = 'Kingdom of Italy'; Y = 'Kingdom of Serbs, Croats and Slovenes' if y < 1930 else 'Kingdom of Yugoslavia'; F = 'Free State of Fiume'
    it, yu = (make_valid(A[n].intersection(ZONA)) for n in (I, Y)); fi = make_valid(A[F].intersection(ZONA)) if F in A else Polygon()
    terra = U(it, yu, fi); J = S['jugoslavia_1924' if y < 1930 else 'jugoslavia_1929']
    fiume = make_valid(terra.intersection(S['fiume_1920'])) if y == 1920 else Polygon()
    a_it = grandi(U(make_valid(U(yu, fi).intersection(S['venezia_giulia'])), make_valid(yu.intersection(ZARA)).difference(J)).difference(fiume), 1); a_yu = grandi(make_valid(U(it, fi).intersection(J)).difference(fiume))
    fs = [(I, a_it), (Y, a_yu)] + ([(F, fiume)] if y == 1920 else []); M += [a_it, a_yu, fiume, fi]
    print(y, {n: round(km2(g), 1) for n, g in fs})
    salva(y, fs)
json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {}, 'geometry': mapping(set_precision(U(*M).buffer(.004), .0001))}]}, open(Q+'maschera_ritocchi_italia.geojson', 'w'), separators=(',', ':'))
