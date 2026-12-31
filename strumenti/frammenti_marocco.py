#!/usr/bin/env python3
"""frammenti_marocco.py - assegna al vicino le schegge nate dove le linee OHM e quelle della mappa non combaciano, poi mette GROUP e KEYS ai nomi nuovi.
  python3 strumenti/frammenti_marocco.py entrata.html uscita.html dati/maschera_marocco.geojson
Cambia solo la tabella, mai le linee."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0]); from mappa import *
h, D = leggi(sys.argv[1]); m = make_valid(shape(json.load(open(sys.argv[3]))['features'][0]['geometry'])).buffer(.003)
MIEI = {'Sultanate of Morocco', 'Sahrawi tribes', 'Morocco (French occupation)', 'Morocco (not under French control)', 'Morocco (French protectorate)', 'Spanish Morocco', 'Republic of the Rif', 'Spanish Sahara (Spanish-administered)', 'Morocco', 'Western Sahara (Morocco)', 'Western Sahara (Polisario Front)'}
# 1800-1845: le fasce marocchine attorno a Ceuta e Melilla (17 km2) erano rimaste grigie; prendono il proprietario del 1850
N = [p['NAME'] for p in D['props']]; CD = {c: scale(g, D['g'], D['g'], origin=(0, 0)) for c, g in celle(D).items()}; r50 = D['table'][D['years'].index(1850)]; fasce = [c for c, g in CD.items() if N[r50[c]] == 'Sultanate of Morocco' and m.buffer(.01).contains(g.representative_point())]
for y in D['years']:
    if y < 1850:
        for c in fasce:
            if N[D['table'][D['years'].index(y)][c]] == 'Not yet researched': D['table'][D['years'].index(y)][c] = r50[c]
# schegge sotto i 0,5 km2 dentro Ceuta e Melilla: dal 1865 seguono la piazza, che non deve cambiare
r70 = D['table'][D['years'].index(1970)]; CEUTA = next(c for c, g in CD.items() if g.contains(shapely.Point(-5.31, 35.89)))
for c, g in CD.items():
    if N[r70[c]] == 'Spain' and km2(g) < .5 and box(-5.45, 35.8, -5.2, 36).union(box(-3.05, 35.2, -2.83, 35.42)).contains(g):
        for y, row in zip(D['years'], D['table']):
            if y >= 1865: row[c] = row[CEUTA]
# pezzetti rimasti con i nomi di prima lungo il confine mauritano e a La Güera
nw, np_ = N.index('Western Sahara (Morocco)'), N.index('Western Sahara (Polisario Front)')
for y, row in zip(D['years'], D['table']):
    for c, g in CD.items():
        if N[row[c]] in ('Western Sahara', 'Spanish Sahara (disputed)'): row[c] = nw if y >= 2020 and g.bounds[2] < -16.89 else np_
# tutto il resto (Algeria, Mauritania, Spagna, Tangeri, posti simbolici) non riceve e non cede nulla
print(frammenti(D, m, D['years'], 5, {p['NAME'] for p in D['props']} - MIEI))
def prop(n, gruppo, chiavi, chi=None, **k): return dict({'NAME': n, 'GROUP': gruppo, 'KEYS': chiavi}, **({'SUBJECTO': chi, 'CONTESTED': 1} if chi else {}), **k)
# «Spanish Morocco» era nei dati due volte, una senza la Spagna: la pagina non lo colorava
NUOVI = [prop('Spanish Morocco', 'Spain', ['Morocco', 'Spain'], 'Spain'), prop('Morocco (French occupation)', 'France', ['Morocco (French occupation)', 'France'], 'France'), prop('Morocco (not under French control)', 'Morocco', ['Morocco']),
         prop('Río de Oro (Spain)', 'Spain', ['Spanish Sahara', 'Spain'], 'Spain'), prop('Western Sahara (Polisario Front)', 'Western Sahara', ['Western Sahara']),
         prop('Western Sahara (Mauritania)', 'Mauritania', ['Western Sahara (Mauritania)', 'Mauritania'], 'Mauritania'),
         prop('Western Sahara (Morocco)', 'Morocco', ['Western Sahara (Morocco)', 'Morocco'], 'Morocco')]
for q in NUOVI:
    for i, x in enumerate(D['props']):
        if x['NAME'] == q['NAME']: D['props'][i] = q
print('nomi senza gruppo:', [x['NAME'] for x in D['props'] if 'GROUP' not in x or 'KEYS' not in x]); scrivi(h, D, sys.argv[2])
