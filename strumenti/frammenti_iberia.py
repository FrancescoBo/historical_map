#!/usr/bin/env python3
"""frammenti_iberia.py - assegna allo Stato vicino le schegge nate dove le linee OHM e quelle della mappa non combaciano.
  python3 strumenti/frammenti_iberia.py entrata.html uscita.html dati/maschera_iberia.geojson
Cambia solo la tabella, mai le linee. Alla fine assegna i gruppi di colore ai nomi nuovi e ai trenta nomi dei blocchi Italia e Francia che ne erano privi."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0]); from mappa import *
h, D = leggi(sys.argv[1]); m = make_valid(shape(json.load(open(sys.argv[3]))['features'][0]['geometry'])).buffer(.003)
NO = {'Not yet researched', 'France', 'French Republic', 'French Empire', 'French State', 'France (German-occupied zone)', 'Andorra', 'Gibraltar (United Kingdom)', 'Couto Misto', 'Minorca (British occupation)', 'Sultanate of Morocco', 'Spanish Morocco', 'Morocco (French protectorate)', 'Morocco'}
# le isole vere e le piazze di Ceuta e Melilla non hanno un vicino iberico: non vengono toccate
for anni, soglia in [([1810], 30), ([1875], 12), ([y for y in D['years'] if y not in (1810, 1875)], 5)]: print(frammenti(D, m, anni, soglia, NO | ({'Portugal (French occupation)'} if anni == [1810] else set())))
# negli occupati la chiave dello Stato occupato non c'e': altrimenti la pagina puo' colorarli con quello invece che con chi controlla
def prop(n, gruppo, chiavi, chi=None, **k): return dict({'NAME': n, 'GROUP': gruppo, 'KEYS': chiavi}, **({'SUBJECTO': chi, 'CONTESTED': 1} if chi else {}), **k)
FR, UK = 'France', 'United Kingdom'
NUOVI = [prop('Minorca (British occupation)', UK, ['Minorca', UK], UK), prop('Kingdom of Spain (Napoleonic)', FR, ['Kingdom of Spain (Napoleonic)', FR], FR), prop('Spain (French military governments)', FR, ['Spain (French military governments)', FR], FR),
         prop('Portugal (French occupation)', FR, ['Portugal (French occupation)', FR], FR), prop('United Kingdom of Portugal, Brazil and the Algarves', 'Portugal', ['Portugal']), prop('Terceira (Liberal regency)', 'Terceira (Liberal regency)', ['Terceira (Liberal regency)', 'Terceira']),
         prop('Carlist State (not recognized)', 'Carlist State (not recognized)', ['Carlist State (not recognized)', 'Carlist State'], CONTESTED=1), prop('Couto Misto', 'Couto Misto', ['Couto Misto'])]
# nomi dei blocchi 1-3 rimasti senza gruppo: stessa continuita' di LINEAGE; occupati e dipendenti nella tinta chiara di chi controlla
def solo(n, g=None): return prop(n, g or n, [g or n])
NUOVI += [solo('French Republic', FR), solo('French Empire', FR), solo('Helvetic Republic', 'Switzerland'), solo('Swiss Confederation', 'Switzerland'), prop('Habsburg Monarchy', 'Austria-Hungary', ['Austria-Hungary', 'Austrian Empire']), solo('Kingdom of Naples (Napoleonic)', 'Kingdom of Naples'),
          prop('France (Italian occupation zone)', 'Italy', ['Occupied France', 'Italy'], 'Italy'), prop('Venetia (French occupation)', FR, ['Venetia', FR], FR), prop('Austrian Littoral (French occupation)', FR, ['Austrian Littoral', FR], FR),
          prop('Tyrol (French and Bavarian occupation)', 'Kingdom of Bavaria', ['Kingdom of Bavaria', 'Tyrol'], 'Kingdom of Bavaria'), prop('Fricktal (French occupation)', FR, ['Fricktal', FR], FR), prop('Alsace (French occupation)', FR, ['Alsace', FR], FR),
          prop('Illyrian Provinces (French Empire)', FR, ['Illyrian Provinces', FR], FR), prop('Principality of Neuchâtel (Prussia)', 'Germany', ['Principality of Neuchâtel', 'Germany'], 'Germany')]
NUOVI += [solo(n) for n in ('Free State of Fiume', 'Subalpine Republic', 'Ligurian Republic', 'Cisalpine Republic', 'Principality of Piombino', 'Kingdom of Naples', 'Republic of Lucca', 'Kingdom of Sicily', 'Kingdom of Italy (Napoleonic)', 'Kingdom of Etruria',
          'Principality of Lucca and Piombino', 'Duchy of Lucca', 'Duchy of Massa and Carrara', 'Principality of Neuchâtel', 'Republic of Valais')]
NUOVI += [prop('Principality of Benevento (Napoleonic)', 'Principality of Benevento (Napoleonic)', ['Principality of Benevento (Napoleonic)', 'Principality of Benevento'])]
for q in NUOVI:
    for i, x in enumerate(D['props']):
        if x['NAME'] == q['NAME']: D['props'][i] = q
print('nomi senza gruppo:', [x['NAME'] for x in D['props'] if 'GROUP' not in x or 'KEYS' not in x]); scrivi(h, D, sys.argv[2])
