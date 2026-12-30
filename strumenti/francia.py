#!/usr/bin/env python3
"""francia.py - Francia, Svizzera e Monaco 1800-2025.
  python3 strumenti/francia.py index.html CARTELLA_NUOVI
Contorni esterni: quelli gia' nella mappa (1850 prima dell'annessione di Savoia e Nizza, 1920 e 1940 dopo).
Linee interne: dati/strati_francia.geojson (OpenHistoricalMap CC0, comuni francesi e svizzeri di oggi, linee APPROX).
Non tocca mai celle che nella mappa di partenza sono di altri Stati, salvo quelle elencate in FONTI_CONFINI.md."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mappa import *
from mappa import _areali
QUI = os.path.dirname(os.path.abspath(__file__)) + '/../dati/'
_, D = leggi(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
S = {x['properties']['id']: make_valid(shape(x['geometry'])) for x in json.load(open(QUI+'strati_francia.geojson'))['features']}
def U(*g): return make_valid(unary_union(list(g)))
def I(a, b): return _areali(make_valid(a.intersection(b)))
def M(a, *b): return _areali(make_valid(a.difference(U(*b))))
def grandi(g, m): return U(*[p for p in getattr(g, 'geoms', [g]) if km2(p) >= m])
A = {y: anno(D, y) for y in (1800, 1805, 1810, 1815, 1850, 1855, 1860, 1870, 1875, 1915, 1920, 1940)}
EUROPA = box(-5.6, 41.2, 11.0, 51.6)          # nella mappa il nome 'France' comprende anche territori d'oltremare: qui si lavora solo in Europa
F50, CH, MC, SAR = I(A[1850]['France'], EUROPA), A[1850]['Switzerland'], A[1850]['Monaco'], I(A[1850]['Kingdom of Sardinia'], EUROPA)
# --- 1800-1845: si riempie solo dove la mappa dice "Not yet researched"
def grigio(y): return A[min(y, 1815)]['Not yet researched']
def scrivi_anno(y, strati):
    st = {}
    for n, g in strati:
        g = _areali(g)
        if g.is_empty: continue
        for k in st: st[k] = M(st[k], g)
        st[n] = U(st[n], g) if n in st else g
    fs = [{'type': 'Feature', 'properties': {'NAME': n}, 'geometry': mapping(g)} for n, g in st.items() if not g.is_empty]
    json.dump({'type': 'FeatureCollection', 'features': fs}, open(f'{out}/{y}.geojson', 'w'))
    print(y, {n: round(km2(g)) for n, g in st.items() if not g.is_empty})
CHI, NOI = S['dappes'], S['noirmont']
MONACO = I(S['mentone_roccabruna'], I(A[1920]['France'], EUROPA).buffer(-.001))   # senza sconfinare nell'Italia di oggi
def ottocento(y):
    q = grigio(y); f, c = I(F50, q), I(CH, q)
    if y <= 1810:
        fr = 'French Republic' if y == 1800 else 'French Empire'
        sv = 'Helvetic Republic' if y == 1800 else 'Swiss Confederation'
        r = [(fr, f), (sv, c), (fr, I(CH, S['ch_francese'])), (fr, I(U(f, c), NOI))]
        r += [(sv, I(U(f, c), CHI))] if y == 1800 else [(fr, I(U(f, c), CHI))]
        r += [('Principality of Neuchâtel (Prussia)' if y <= 1805 else 'Principality of Neuchâtel', I(c, S['neuchatel']))]
        if y == 1800: r += [('Fricktal (French occupation)', I(c, S['fricktal'])), ('Habsburg Monarchy', I(c, S['tarasp']))]
        if y == 1805: r += [('Republic of Valais', I(CH, S['valais']))]
        if y == 1810: r += [('French Empire', I(CH, S['valais']))]
        return r
    r = [('France', f), ('Switzerland', c), ('France', I(U(f, c), NOI)), ('Switzerland', I(U(f, c), CHI)), ('Monaco', MONACO)]
    if y == 1815: r += [('Kingdom of Sardinia', I(CH, S['savoia_1816']))]
    if y <= 1820: r += [('Kingdom of Bavaria', I(f, S['baviera_1825']))]
    return r
for y in range(1800, 1850, 5): scrivi_anno(y, ottocento(y))
# --- valle di Dappes: scambio del 1862-63 (il confine della mappa era spostato di circa 1 km in tutti gli anni)
def scambio(b, prima, f='France'):
    return [('Switzerland', I(b, CHI)), ('France', I(b, NOI))] if prima else [(f, I(b, CHI)), ('Switzerland', I(b, NOI))]
B20 = I(U(A[1920]['France'], A[1920]['Switzerland']), EUROPA)
ORA = [y for y in D['years'] if y >= 1850 and y not in (1870, 1915, 1940) and not 1875 <= y <= 1910]
for y in ORA: scrivi_anno(y, scambio(B20, y <= 1860))
# --- 1870-1915 e 1940: Alsazia-Lorena intera (l'Alto Reno mancava). Fuori dalla Francia del 1920 non si tocca niente
F20 = I(A[1920]['France'], EUROPA); ZONA = box(5.8, 47.3, 8.3, 49.6)
F71 = _areali(I(F20, ZONA).difference(S['alsazia_lorena']))
AL = I(F20, ZONA).difference(grandi(F71, 60)); AL = grandi(_areali(make_valid(AL)), 30)
RESTO = M(F20, AL)
OCC = 'France (German-occupied zone)'
scrivi_anno(1870, [('France', I(RESTO, ZONA)), (OCC, I(RESTO, S['occ1870'])), ('Alsace-Lorraine (German-occupied)', AL)] + scambio(B20, False))
for y in range(1875, 1915, 5): scrivi_anno(y, [('France', I(RESTO, ZONA)), ('German Empire', AL)] + scambio(B20, False))
T = S['lato_tedesco_1915']
scrivi_anno(1915, [('France', RESTO), (OCC, grandi(I(RESTO, T), 12)), ('German Empire', AL), ('Alsace (French occupation)', grandi(I(M(AL, T), box(6.8, 47.3, 7.4, 48.3)), 12))] + scambio(B20, False))
B = A[1940]['Belgium (German military administration)']
LIB = S['zona_libera_1940']; F40 = M(RESTO, B)
scrivi_anno(1940, [(OCC, F40), ('French State', I(F40, LIB)), ('France (Italian occupation zone)', I(F40, S['it1940'])), ('Alsace-Lorraine (German-annexed de facto)', AL)] + scambio(B20, False, OCC))
