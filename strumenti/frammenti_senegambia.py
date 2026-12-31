#!/usr/bin/env python3
"""frammenti_senegambia.py - schegge al vicino, pezzetti rimasti con i nomi di prima fuori dall'area, GROUP e KEYS dei nomi nuovi.
  python3 strumenti/frammenti_senegambia.py entrata.html uscita.html dati/maschera_senegambia.geojson
Cambia solo la tabella, mai le linee."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0]); from mappa import *
h, D = leggi(sys.argv[1]); m = make_valid(shape(json.load(open(sys.argv[3]))['features'][0]['geometry'])).buffer(.02)
N = [p['NAME'] for p in D['props']]; r25 = D['table'][D['years'].index(2025)]
# 1. pezzetti di Mali, Guinea-Bissau e Sahara di oggi (tutti sotto 8 km2) che prima del 1895 avevano ancora i nomi vecchi: prendono il vicino esterno all'area
VECCHI = {'Moorish emirates of Trarza, Brakna and Hodh', 'Moorish emirates of Adrar and Tagant', 'Casamance (Portuguese Guinea)', 'Senegal (France)', 'Gambia Colony'}
def dentro(c): return r25[c] >= 0 and N[r25[c]] in ('Senegal', 'The Gambia', 'Mauritania')
V = defaultdict(lambda: defaultdict(float))
for a, l, r in zip(D['arcs'], D['L'], D['R']):
    if l >= 0 and r >= 0 and l != r: n = LineString(punti(a)).length; V[l][r] += n; V[r][l] += n
n1 = 0
for y, row in zip(D['years'], D['table']):
    for c in range(len(row)):
        if row[c] >= 0 and not dentro(c) and (N[row[c]].startswith(('Moorish emirates', 'Casamance (Port')) or (y <= 1890 and N[row[c]] in VECCHI)):
            v = defaultdict(float)
            for q, n in V[c].items():
                if not dentro(q) and row[q] >= 0 and N[row[q]] not in VECCHI: v[row[q]] += n
            if v: row[c] = max(v, key=v.get); n1 += 1
print('pezzetti fuori area riassegnati (cella-anno):', n1)
# 2. schegge dentro l'area
FR = lambda n: n + ' (French protectorate)'
IND = ['Kingdom of Waalo', 'Kingdom of Cayor', 'Kingdom of Baol', 'Kingdom of Jolof', 'Kingdom of Sine', 'Kingdom of Saloum', 'Kingdom of Niani', 'Kingdom of Badibu', 'Rip (marabout state)', 'Kingdom of Kombo', 'Bundu', 'Gajaaga', 'Imamate of Futa Toro', 'Kaabu', 'Fuladu',
       'Mandinka states of the Gambia', 'Jola of Lower Casamance', 'Peoples of Middle Casamance', 'Peoples of the Upper Gambia (Tenda, Bassari, Malinke)', 'Soninke of Guidimakha', 'Emirate of Trarza', 'Emirate of Brakna', 'Emirate of Tagant', 'Emirate of Adrar', 'Moors of the Hodh', 'Reguibat and other Saharan tribes']
PROT = {'Cayor': 'Kingdom of Cayor', 'Baol': 'Kingdom of Baol', 'Jolof': 'Kingdom of Jolof', 'Sine': 'Kingdom of Sine', 'Saloum': 'Kingdom of Saloum', 'Niani and Wuli': 'Kingdom of Niani', 'Bundu': 'Bundu', 'Toro': 'Imamate of Futa Toro', 'Lao and Irlabe': 'Imamate of Futa Toro', 'Fuladu': 'Fuladu'}
MIEI = set(IND) | {FR(k) for k in PROT} | {'Wuli (Mandinka kingdom)', 'Senegal (France)', 'Senegal (British occupation)', 'Gambia Colony', 'Gambia Colony and Protectorate', 'Mauritania (France)', 'Senegal', 'The Gambia', 'Mauritania'}
print(frammenti(D, m, D['years'], 5, {p['NAME'] for p in D['props']} - MIEI))
def prop(n, gruppo, chiavi, chi=None): return dict({'NAME': n, 'GROUP': gruppo, 'KEYS': chiavi}, **({'SUBJECTO': chi, 'CONTESTED': 1} if chi else {}))
NUOVI = [prop(n, n, [n]) for n in IND] + [prop(FR(k), 'France', [FR(k), 'France'], 'France') for k in PROT] + \
        [prop('Senegal (British occupation)', 'United Kingdom', ['Senegal (British occupation)', 'United Kingdom'], 'United Kingdom'), prop('Gorée (British occupation)', 'United Kingdom', ['Gorée (British occupation)', 'United Kingdom'], 'United Kingdom')]
for q in NUOVI:
    for i, x in enumerate(D['props']):
        if x['NAME'] == q['NAME']: D['props'][i] = q
print('nomi senza gruppo:', [x['NAME'] for x in D['props'] if 'GROUP' not in x or 'KEYS' not in x]); scrivi(h, D, sys.argv[2])
