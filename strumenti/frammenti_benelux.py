#!/usr/bin/env python3
"""frammenti_benelux.py - assegna allo Stato vicino le schegge nate dove le linee OHM e quelle della mappa non combaciano.
  python3 strumenti/frammenti_benelux.py entrata.html uscita.html dati/maschera_benelux.geojson
Cambia solo la tabella, mai le linee. Alla fine assegna i gruppi di colore ai nomi nuovi. Enclavi vere (Prussia in Gheldria, Lussemburgo fortezza, Maastricht) sopra la soglia o escluse."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0]); from mappa import *
h, D = leggi(sys.argv[1]); m = make_valid(shape(json.load(open(sys.argv[3]))['features'][0]['geometry'])).buffer(.003)
GD, FR = 'Grand Duchy of Luxembourg (Netherlands)', {'France', 'France (German-occupied zone)', 'Alsace-Lorraine (German-occupied)', 'Alsace-Lorraine (German-annexed de facto)'}
for anni, soglia, no in [([1800, 1805, 1815], 8, FR), ([1820, 1825], 12, FR), ([1830, 1835], 10, FR | {GD}), ([1840, 1845], 12, FR), ([y for y in D['years'] if y >= 1850], 6, FR)]:
    print(frammenti(D, m, anni, soglia, no | {'Not yet researched'}))
# proprieta' usate dalla pagina per i colori: stesso gruppo dello Stato di oggi, tinta chiara di chi controlla per i territori occupati o dipendenti
def prop(n, gruppo, chiavi, chi=None): return dict({'NAME': n, 'GROUP': gruppo, 'KEYS': chiavi}, **({'SUBJECTO': chi, 'CONTESTED': 1} if chi else {}))
NUOVI = [prop(n, 'Netherlands', ['Netherlands']) for n in ('Batavian Republic', 'Batavian Commonwealth', 'Kingdom of the Netherlands')]
NUOVI += [prop(GD, 'Netherlands', ['Luxembourg', 'Netherlands'], 'Netherlands'), prop('Luxembourg (German-occupied)', 'Germany', ['Luxembourg', 'Germany'], 'Germany')]
for q in NUOVI:
    for i, x in enumerate(D['props']):
        if x['NAME'] == q['NAME']: D['props'][i] = q
scrivi(h, D, sys.argv[2])
