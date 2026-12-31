#!/usr/bin/env python3
"""ritocchi_tabella.py - correzioni di sola tabella in zone chiuse: la cella che contiene il punto passa a un altro Stato. Nessuna linea cambia.
  python3 strumenti/ritocchi_tabella.py index.html nuovo.html"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from coste import *
R = [([1805], 7.01, 45.98, 'Republic of Valais', 'Trient e Champex, nel Vallese'), ([1810], 7.01, 45.98, 'French Empire', 'Trient e Champex, nel Vallese'),
     ([1850, 1855], 8.89, 45.17, 'Kingdom of Sardinia', 'a ovest del Ticino, presso Pavia: frammento comunale ISTAT')]
h, D = leggi(sys.argv[1]); f = cella(D); N = [p['NAME'] for p in D['props']]
for anni, x, y, n, perche in R:
    for a in anni:
        r = D['table'][D['years'].index(a)]; c = f(x, y); print(a, N[r[c]], '->', n, '|', perche); r[c] = N.index(n)
scrivi(h, D, sys.argv[2])
