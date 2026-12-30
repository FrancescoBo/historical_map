#!/usr/bin/env python3
"""frammenti_francia.py - assegna allo Stato vicino le schegge nate dove le linee OHM e quelle della mappa non combaciano.
  python3 strumenti/frammenti_francia.py entrata.html uscita.html dati/maschera_francia.geojson
Cambia solo la tabella, mai le linee. Llivia, Monaco, Baviera, Tarasp e zona italiana 1940 sono esclusi."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0]); from mappa import *
h, D = leggi(sys.argv[1]); m = make_valid(shape(json.load(open(sys.argv[3]))['features'][0]['geometry'])).buffer(.003)
NO = {'Not yet researched', 'Kingdom of Spain', 'Second Spanish Republic', 'Spain', 'Andorra', 'Monaco', 'Kingdom of Bavaria', 'Habsburg Monarchy', 'France (Italian occupation zone)', 'Kingdom of Sardinia', 'Kingdom of Italy', 'Italy', 'Subalpine Republic', 'Kingdom of Italy (Napoleonic)', 'San Marino'}
print(frammenti(D, m, [1800, 1805, 1810, 1815, 1820], 25, NO)); print(frammenti(D, m, [y for y in D['years'] if 1870 <= y <= 1940], 12, NO))
scrivi(h, D, sys.argv[2])
