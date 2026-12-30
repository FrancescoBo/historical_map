#!/usr/bin/env python3
"""blocco2.py - Italia 1800-1845.
  python3 strumenti/blocco2.py index.html CARTELLA_NUOVI
Contorno esterno e confini che non cambiano: quelli della mappa del 1850 (ISTAT, blocco 1).
Linee d'epoca: dati/ohm_blocco2.geojson (OpenHistoricalMap, CC0) e dati/comuni_blocco2.geojson (comuni di oggi: APPROX).
Gli strati di ogni anno si sovrappongono nell'ordine scritto: l'ultimo vince."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mappa import *
from mappa import _areali
QUI = os.path.dirname(os.path.abspath(__file__)) + '/../dati/'
_, D = leggi(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
def fc(f, k): return {x['properties'][k]: make_valid(shape(x['geometry'])) for x in json.load(open(QUI+f))['features']}
def U(*g): return make_valid(unary_union(list(g)))
def I(a, b): return _areali(a.intersection(b))
def M(a, *b): return _areali(a.difference(U(*b)))
def parti(g): return list(getattr(g, 'geoms', [g]))
O = fc('ohm_blocco2.geojson', 'id'); C = fc('comuni_blocco2.geojson', 'gruppo')
masc = make_valid(shape(json.load(open(QUI+'maschera_italia.geojson'))['features'][0]['geometry']))
A50, A60 = anno(D, 1850), anno(D, 1860)
B = {n: I(g, masc) for n, g in A50.items() if n != 'Not yet researched' and g.intersects(masc)}
terra = U(*B.values())
ann = [(x['properties'], make_valid(shape(x['geometry']))) for x in json.load(open(QUI+'istat_annessioni.geojson'))['features']]
SARD, AUS, PAR, MOD, TOS, PAP, DS = (B[n] for n in ('Kingdom of Sardinia', 'Austrian Empire', 'Duchy of Parma and Piacenza', 'Duchy of Modena and Reggio', 'Grand Duchy of Tuscany', 'Papal States', 'Kingdom of the Two Sicilies'))
SMA = B['San Marino']
ISOLA = U(*[p for p in parti(SARD) if p.representative_point().y < 41.4 and p.representative_point().x < 10])
SAVNIZ = I(SARD, A60['France'])                                   # Savoia e Nizza: contorni della mappa del 1860
PIEM = M(SARD, ISOLA, SAVNIZ)
SIC = U(*[p for p in parti(DS) if box(11.8, 35.3, 15.66, 38.85).contains(p.representative_point())])
NAP = M(DS, SIC)
TIR = I(AUS, U(*[g for p, g in ann if p['zona'].startswith('Trentino')]).buffer(.002))
VEN = M(I(AUS, U(*[g for p, g in ann if p['annessione'] == '1866']).buffer(.002)), TIR)
EST = U(*[p for p in parti(M(AUS, TIR, VEN)) if p.representative_point().x > 12.9 and p.representative_point().y < 46.75])
LOM = M(AUS, TIR, VEN, EST)
LUN_T, LUN_E, MC, GARF, LUCCA, GUA = (C[k] for k in ('lun_toscana', 'lun_estense', 'massa_carrara', 'garfagnana_estense', 'lucca', 'guastalla'))
LEG, MAR, ROV, BEN, PCV, TEN = (C[k] for k in ('legazioni', 'marche_1808', 'rovigo', 'benevento', 'pontecorvo', 'tenda_briga'))
ELBA = box(9.7, 42.55, 10.45, 42.9)
APP = U(MOD, PAR, TOS)                                              # i tre Stati dove stanno i comuni passati di mano
def riempi(st):
    area = terra
    st = {n: _areali(make_valid(g.intersection(area))) for n, g in st.items()}
    for d in (.004, .008, .016, .03, .06, .12, .3, 1.0):
        resto = _areali(make_valid(area.difference(U(*st.values()))))
        if km2(resto) < .5: break
        for n in sorted(st, key=lambda n: st[n].area):
            q = make_valid(resto.intersection(st[n].buffer(d))); st[n] = U(st[n], q); resto = make_valid(resto.difference(q))
    return st
def dipingi(strati):
    st = {}
    for n, g in strati:
        g = _areali(make_valid(g.intersection(terra)))
        if g.is_empty: continue
        for k in st: st[k] = _areali(make_valid(st[k].difference(g)))
        st[n] = U(st[n], g) if n in st else g
    return riempi(st)
def fissi(svizzera, francia, monaco):
    return [(svizzera, B['Switzerland']), (francia, B['France']), (monaco, B['Monaco'])]
def a1800():
    fr, cis, hab = 'French Republic', 'Cisalpine Republic', 'Habsburg Monarchy'
    tos = U(TOS, I(APP, LUN_T))
    return fissi('Helvetic Republic', fr, fr) + [
        ('Kingdom of Sardinia', ISOLA), (fr, SAVNIZ), ('Subalpine Republic', PIEM), ('Ligurian Republic', I(PIEM, O['lig1800'])),
        (cis, I(PIEM, O['cis1800'])), (fr, I(PIEM, TEN)),
        (hab, U(VEN, TIR, EST)), (cis, U(LOM, I(VEN, O['cis1800']))),
        (cis, U(MOD, I(PAR, LUN_E))), ('Duchy of Parma and Piacenza', U(M(PAR, LUN_T, LUN_E), I(APP, GUA))),
        ('Papal States', PAP), (cis, I(PAP, LEG)),
        ('Grand Duchy of Tuscany', tos), ('Principality of Piombino', I(TOS, O['piombino1800'])), ('Kingdom of Naples', I(TOS, O['napoli1800'])),
        ('Republic of Lucca', I(APP, LUCCA)), (cis, I(APP, U(LUN_E, MC, GARF))),
        # Elba al 31/12/1800: Portoferraio toscana, Porto Longone napoletana, il resto di Piombino (comuni di oggi: APPROX)
        ('Principality of Piombino', I(TOS, box(10.08, 42.7, 10.46, 42.88))), ('Grand Duchy of Tuscany', I(TOS, C['elba_portoferraio'])), ('Kingdom of Naples', I(TOS, C['elba_longone'])),
        ('Kingdom of Naples', NAP), ('Kingdom of Sicily', SIC), ('San Marino', SMA)]
def a1805():
    fr, ita = 'French Empire', 'Kingdom of Italy (Napoleonic)'
    ven, lit = 'Venetia (French occupation)', 'Austrian Littoral (French occupation)'
    # Friuli austriaco, Gorizia e Trieste: confine ISTAT (piu' preciso della linea OHM, che taglia Cervignano)
    friuli = U(*[g for p, g in ann if p['zona'].startswith('Friuli austriaco')]).buffer(.002)
    litorale = U(I(I(EST, O['aus1805']), box(12.9, 44.9, 14.27, 46.3)), I(U(EST, VEN), friuli))
    return fissi('Swiss Confederation', fr, fr) + [
        ('Kingdom of Sardinia', ISOLA), (fr, U(SAVNIZ, PIEM)), (ita, I(PIEM, O['ita1805'])),
        (ita, LOM), (ven, VEN), (ita, I(VEN, U(O['cis1800'], ROV))),
        ('Tyrol (French and Bavarian occupation)', TIR),
        ('Austrian Empire', EST), (ven, I(EST, O['ita1805'])), (lit, litorale),
        (ita, MOD), (fr, U(PAR, GUA.intersection(APP))),
        ('Papal States', PAP), (ita, I(PAP, LEG)),
        ('Kingdom of Etruria', U(TOS, I(APP, LUN_T))), ('Principality of Lucca and Piombino', U(I(APP, LUCCA), I(TOS, O['lucpio1805']))),
        (ita, I(APP, U(LUN_E, MC, GARF))), (fr, I(TOS, ELBA)),
        ('Kingdom of Naples', NAP), ('Kingdom of Sicily', SIC), ('San Marino', SMA)]
def a1810():
    fr, ita, lp = 'French Empire', 'Kingdom of Italy (Napoleonic)', 'Principality of Lucca and Piombino'
    ill = 'Illyrian Provinces (French Empire)'
    return fissi('Swiss Confederation', fr, fr) + [
        ('Kingdom of Sardinia', ISOLA), (fr, U(SAVNIZ, PIEM)), (ita, I(PIEM, O['ita1810'])),
        (ita, LOM), (ill, U(EST, VEN)), (ita, I(U(EST, VEN), O['ita1810'])),
        (ill, TIR), (ita, I(TIR, O['ita1810'])), ('Kingdom of Bavaria', I(TIR, O['bav1810'])),
        (ita, MOD), (fr, PAR), (ita, I(APP, GUA)),
        (fr, PAP), (ita, I(PAP, U(LEG, MAR))), (fr, I(PAP, PCV)), ('Principality of Benevento (Napoleonic)', I(PAP, BEN)),
        (fr, U(TOS, I(APP, U(LUN_T, LUN_E)))), (lp, U(I(APP, U(LUCCA, MC, GARF)), I(TOS, O['lucpio1805']))), (fr, I(TOS, ELBA)),
        ('Kingdom of Naples (Napoleonic)', NAP), ('Kingdom of Sicily', SIC), ('San Marino', SMA)]
def restaurazione(y):
    par, mod, tos = 'Duchy of Parma and Piacenza', 'Duchy of Modena and Reggio', 'Grand Duchy of Tuscany'
    s = fissi('Switzerland', 'France', 'Monaco') + [
        ('Kingdom of Sardinia', SARD), ('Austrian Empire', AUS), ('Papal States', PAP),
        (mod, U(MOD, I(PAR, LUN_E))), (par, U(M(PAR, LUN_T, LUN_E), I(APP, GUA))),
        (tos, U(TOS, I(APP, LUN_T))), ('Duchy of Lucca', I(APP, LUCCA)), (mod, I(APP, U(LUN_E, GARF))),
        (mod if y >= 1830 else 'Duchy of Massa and Carrara', I(APP, MC))]
    s += [('Kingdom of Naples', NAP), ('Kingdom of Sicily', SIC)] if y < 1820 else [('Kingdom of the Two Sicilies', DS)]
    return s + [('San Marino', SMA)]
memo = {}
for y in range(1800, 1850, 5):
    k = y if y <= 1815 else 1820 if y < 1830 else 1830
    if k not in memo:
        s = a1800() if k == 1800 else a1805() if k == 1805 else a1810() if k == 1810 else restaurazione(k)
        memo[k] = dipingi(s)
    st = {n: g for n, g in memo[k].items() if not g.is_empty}
    json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'NAME': n}, 'geometry': mapping(g)} for n, g in st.items()]}, open(f'{out}/{y}.geojson', 'w'), ensure_ascii=False)
    print(y, {n: round(km2(g)) for n, g in st.items()})
