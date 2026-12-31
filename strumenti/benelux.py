#!/usr/bin/env python3
"""benelux.py - Belgio, Paesi Bassi e Lussemburgo 1800-2025 (territorio europeo).
  python3 strumenti/benelux.py index.html CARTELLA_NUOVI
Costa e confine con la Francia: quelli gia' nella mappa. Tutti gli altri confini terrestri: dati/strati_benelux.geojson (OpenHistoricalMap CC0, linee APPROX).
Scrive anche dati/maschera_benelux.geojson (dove la mappa puo' cambiare) e dati/area_benelux.geojson (dove non devono esserci buchi). Francia, Svizzera e Italia non vengono toccate."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mappa import *
from mappa import _areali
QUI = os.path.dirname(os.path.abspath(__file__)) + '/../dati/'
_, D = leggi(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
S = {x['properties']['id']: make_valid(shape(x['geometry'])) for x in json.load(open(QUI+'strati_benelux.geojson'))['features']}
def U(*g): return make_valid(unary_union(list(g)))
def I(a, b): return _areali(make_valid(a.intersection(b)))
def M(a, *b): return _areali(make_valid(a.difference(U(*b))))
def pezzi(g): return [p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon']
def taglia(base, zona, soglia=25):
    """parte di `base` dentro `zona`, senza le schegge (sotto la soglia, km2) nate dove i due contorni quasi coincidono"""
    b = U(*[p for p in pezzi(I(base, zona)) if km2(p) >= soglia]); r = M(base, b)
    return _areali(U(b, *[p for p in pezzi(r) if km2(p) < soglia]))
QUA = box(2.3, 49.3, 7.4, 53.8)                # il nome 'Netherlands' comprende anche territori d'oltremare: qui si lavora solo in Europa
TED = {1850: [('Kingdom of Prussia', (0, 52.235)), ('Kingdom of Hanover', (52.235, 90))], 1870: [('North German Confederation', (0, 90))], 1875: [('German Empire', (0, 90))],
       1920: [('Germany', (0, 90))], 1935: [('German Reich', (0, 90))], 1945: [('Germany (French occupation zone)', (0, 50.34)), ('Germany (British occupation zone)', (50.34, 90))],
       1950: [('West Germany', (0, 90))], 1990: [('Germany', (0, 90))]}
A = {y: anno(D, y) for y in (1800, 1920, 1950)}
B0, NL0, LX0 = (I(A[1920][n], QUA) for n in ('Belgium', 'Netherlands', 'Luxembourg'))
VECCHIO = U(B0, NL0, LX0); BAARLE = U(*[p for p in pezzi(B0) if km2(p) < 10])
# --- confini terrestri: OpenHistoricalMap. La linea della mappa era spostata di 1-4 km (Echternach tedesca; Raeren, Elsenborn tedesche; prima del 1920 un meridiano).
# Il confine con la Francia (blocco gia' chiuso) e la costa restano quelli della mappa.
TERRA = I(U(VECCHIO, A[1920]['Germany'], A[1920]['Saar Basin Territory']), QUA)
OHM = U(S['belgio_1920'], S['paesi_bassi'], S['lussemburgo'], S['germania_1920'])
RESTO = M(VECCHIO, OHM)                         # strisce verso la Francia e il mare: restano a chi le aveva
def intero(k, v): return U(I(TERRA, S[k]), I(RESTO, v))
B20 = U(*[p for p in pezzi(M(intero('belgio_1920', B0), BAARLE)) if km2(p) > 12]); B20 = U(B20, BAARLE)
LX = U(*[p for p in pezzi(M(intero('lussemburgo', LX0), B20)) if km2(p) > 12])
NL = M(U(intero('paesi_bassi', NL0), I(I(TERRA, S['belgio_1920']), box(4.6, 51.38, 5.1, 51.55))), B20, LX)   # piccole parti di Baarle Hertog, sotto soglia
TUTTO = U(B20, NL, LX); CEDUTI = M(VECCHIO, TUTTO)  # strisce che la mappa dava ai tre Stati e che sono tedesche
EUPEN = U(*[p for p in pezzi(M(B20, S['belgio_1839'], RESTO)) if km2(p) > 100]); B39 = M(B20, EUPEN)   # Moresnet neutrale (3,5 km2) e' sotto soglia
EST = box(5.80, 50.08, 6.55, 50.80)
GELDRIA = box(5.80, 51.70, 6.35, 52.05); ENCL = I(NL, M(I(S['enclavi_prussiane'], GELDRIA), box(6.122, 51.83, 6.2, 51.87)))
ENCL = U(*[p for p in pezzi(ENCL) if km2(p) > 5])          # Huissen e Zevenaar, Wehl, Lobith
LIMB = taglia(NL, S['limburgo_1839']); GD15 = U(LX, taglia(B39, U(S['lussemburgo_1815'], box(4.985, 49.4, 5.6, 49.785), box(4.84, 49.7, 4.95, 49.80))))  # i due riquadri chiudono la striscia fra la linea OHM e il confine francese della mappa
FIA, LUY, LOM = taglia(NL, S['fr_fiandra_zelandese']), I(NL, S['fr_luyksgestel'].buffer(.004)), I(B20, S['bat_lommel'].buffer(.004))
MAAS, FORT = I(U(LIMB, B39), S['maastricht_1830']), I(LX, S['fortezza_lussemburgo'])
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
GD, PR = 'Grand Duchy of Luxembourg (Netherlands)', 'Kingdom of Prussia'
GRIGIO = A[1800]['Not yet researched']
def ottocento(y):
    if y <= 1810:
        fr = 'French Republic' if y == 1800 else 'French Empire'
        if y == 1810: return [(fr, TUTTO)]
        bat = 'Batavian Republic' if y == 1800 else 'Batavian Commonwealth'
        return [(fr, TUTTO), (bat, NL), (fr, U(LIMB, FIA, LUY)), (bat, LOM), (PR, ENCL)]
    if y <= 1825:
        r = [('Kingdom of the Netherlands', TUTTO), (GD, GD15), (PR, EUPEN)]
        return r + ([(PR, ENCL)] if y == 1815 else [])         # restituite il 1/6/1816
    if y <= 1835: return [('Netherlands', NL), ('Belgium', U(B39, LX, LIMB)), ('Netherlands', MAAS), (GD, FORT), (PR, EUPEN)]
    return [('Netherlands', NL), ('Belgium', B39), ('Luxembourg', LX), (PR, EUPEN)]
for y in range(1800, 1850, 5): scrivi_anno(y, [(n, I(g, GRIGIO)) for n, g in ottocento(y)])
# --- 1850-2025: i confini terrestri corretti, piu' i casi particolari
def tedesco(y, g):
    """striscia g assegnata agli Stati tedeschi dell'epoca (tagliata per latitudine)"""
    k = max(t for t in TED if t <= y)
    return [(n, I(g, box(2, a, 8, b))) for n, (a, b) in TED[k]]
ANNESSI = I(TERRA, U(S['elten'], S['selfkant']))   # Paesi Bassi dal 23/4/1949 al 1/8/1963
for y in D['years']:
    if y < 1850: continue
    b, r = (B39 if y < 1920 else B20), []
    r = tedesco(y, U(CEDUTI, M(B20, b)))
    be, lx, nl = 'Belgium', 'Luxembourg', 'Netherlands'
    if y == 1915: be, lx = 'Belgium (German military administration)', 'Luxembourg (German-occupied)'   # il governo lussemburghese resto' in carica
    if y == 1940: be, lx, nl = 'Belgium (German military administration)', 'Luxembourg (German-administered)', 'Netherlands (German-occupied)'
    r += [(nl, NL), (lx, LX), (be, b)]
    if y == 1915: r += [('Belgium', I(b, S['libero_1915']))]
    if y == 1940: r += tedesco(y, taglia(b, M(EST, S['belgio_occ_1940']), 12))      # Eupen-Malmedy piu' i comuni 'altbelgisch'
    if y in (1950, 1955, 1960): r += [('Netherlands', ANNESSI)]
    scrivi_anno(y, r)
m = U(TUTTO, VECCHIO, ANNESSI).buffer(.001)
json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'nome': 'Belgio, Paesi Bassi, Lussemburgo'}, 'geometry': mapping(m)}]}, open(QUI+'maschera_benelux.geojson', 'w'))
json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'nome': 'i tre Stati di oggi, senza le strisce tedesche'}, 'geometry': mapping(TUTTO)}]}, open(QUI+'area_benelux.geojson', 'w'))
print({k: round(km2(g)) for k, g in dict(Belgio_1839=B39, Belgio_1920=B20, Paesi_Bassi=NL, Lussemburgo=LX, Eupen_Malmedy=EUPEN, Limburgo=LIMB, enclavi=ENCL, Elten_Selfkant=ANNESSI, ceduti_alla_Germania=CEDUTI).items()})
