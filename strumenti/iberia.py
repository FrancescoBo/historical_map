#!/usr/bin/env python3
"""iberia.py - Spagna, Portogallo, Andorra e Gibilterra 1800-2025, con Baleari, Canarie, Azzorre, Madera, Ceuta e Melilla.
  python3 strumenti/iberia.py index.html CARTELLA_NUOVI
Coste e confine con la Francia: quelli gia' nella mappa. Confine Spagna-Portogallo, Andorra-Spagna, Gibilterra e Ceuta: dati/strati_iberia.geojson (OpenHistoricalMap CC0, linee APPROX). Melilla dal 1862: contorno della mappa (19,6 km2 contro 12,3).
Scrive anche dati/maschera_iberia.geojson (dove la mappa puo' cambiare) e dati/area_iberia.geojson (dove non devono esserci buchi). La Francia non viene toccata."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mappa import *
from mappa import _areali
from shapely.geometry import Point
QUI = os.path.dirname(os.path.abspath(__file__)) + '/../dati/'
_, D = leggi(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
S = {x['properties']['id']: make_valid(shape(x['geometry'])) for x in json.load(open(QUI+'strati_iberia.geojson'))['features']}
def U(*g): return make_valid(unary_union(list(g)))
def I(a, b): return _areali(make_valid(a.intersection(b)))
def M(a, *b): return _areali(make_valid(a.difference(U(*b))))
def pezzi(g): return [p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon']
PEN = box(-9.9, 35.95, 3.6, 43.9); BCE, BME = box(-5.45, 35.84, -5.25, 35.95), box(-3.05, 35.2, -2.85, 35.35)
ISOLE = U(box(1, 38.5, 4.5, 40.2), box(-18.5, 27.4, -13.2, 29.6), box(-31.6, 36.7, -24.7, 40), box(-17.5, 32.2, -16, 33.3))   # Baleari, Canarie, Azzorre, Madera
AND, GIB = 'Andorra', 'Gibraltar (United Kingdom)'
def nome(A, x, y): return next((n for n, g in A.items() if g.contains(Point(x, y))), None)
def base(y):
    """le zone di lavoro dell'anno y: contorni della mappa di quell'anno, linee interne di OHM"""
    A = anno(D, y); es, pt = nome(A, -3.7, 40.4), nome(A, -8.4, 40.2); s, p, an, gi = (make_valid(A[n]) for n in (es, pt, AND, GIB))
    s0, p0 = I(s, PEN), I(p, PEN); r = {'es': es, 'pt': pt}
    iber = U(s0, p0); portogallo = I(iber, S['portogallo']); sp = M(iber, portogallo)
    # Andorra: solo il lato spagnolo; verso la Francia resta la linea della mappa (blocco chiuso)
    ceduto = U(*[q for q in pezzi(M(an, S['andorra'])) if q.distance(A[nome(A, 1.6, 42.9)]) > .004 and km2(q) > 1])
    a = U(M(an, ceduto), I(sp, S['andorra'])); sp = M(U(sp, ceduto), a)
    g = U(gi, I(sp, U(S['gibilterra'], box(-5.348, 36.1, -5.3, 36.153)))); sp = M(sp, g)
    ce = U(*[q for q in pezzi(I(s, BCE)) if km2(q) > 1]); me = I(s, BME)
    r.update(PT=portogallo, SP=sp, AN=a, GI=g, CE=I(ce, U(S['ceuta'], box(-5.345, 35.872, -5.2, 36))), ME=me, ce0=ce, me0=me,
             ES_IS=I(s, ISOLE), PT_IS=I(p, ISOLE), mar_ce=nome(A, -5.36, 35.80), mar_me=nome(A, -2.99, 35.24))
    return r
def riempi(area, st):
    """strisce fra le province OHM e i contorni della mappa: alla zona piu' vicina"""
    st = {k: I(g, area) for k, g in st.items()}
    for d in (.004, .01, .02, .04, .08, .16, .4):
        resto = M(area, *st.values())
        if km2(resto) < .5: break
        for k in st: q = I(resto, st[k].buffer(d)); st[k] = U(st[k], q); resto = M(resto, q)
    return st
def scrivi_anno(y, strati):
    st = {}
    for n, g in strati:
        g = _areali(g)
        if g.is_empty: continue
        for k in st: st[k] = M(st[k], g)
        st[n] = U(st[n], g) if n in st else g
    fs = [{'type': 'Feature', 'properties': {'NAME': n}, 'geometry': mapping(g)} for n, g in st.items() if not g.is_empty]
    json.dump({'type': 'FeatureCollection', 'features': fs}, open(f'{out}/{y}.geojson', 'w'))
    print(y, {n: round(km2(g), 0 if km2(g) > 60 else 1) for n, g in st.items() if not g.is_empty})
B = {y: base(y) for y in D['years'] if y >= 1850}; Z = B[1850]
GRIGIO = anno(D, 1800)['Not yet researched']
# prima del 1860 Ceuta finiva poco oltre l'istmo (limiti del 1782 e 1845); prima del 1862 Melilla era solo la fortezza (sotto soglia: segno simbolico)
CE_V = I(Z['CE'], box(-5.345, 35.8, -5.2, 36)); ME_V = I(Z['ME'], Point(-2.936, 35.293).buffer(.008))
OLIV = I(Z['SP'], S['olivenza']); OLIV = U(*[q for q in pezzi(OLIV) if km2(q) > 20]); COUTO = I(U(Z['SP'], Z['PT']), S['couto_misto'])
MINORCA = U(*[q for q in pezzi(Z['ES_IS']) if q.representative_point().x > 3.7 and q.representative_point().y < 40.2])
TERCEIRA = U(*[q for q in pezzi(Z['PT_IS']) if box(-27.45, 38.6, -27.0, 38.85).contains(q.representative_point())])
KS, KP = 'Kingdom of Spain', 'Kingdom of Portugal'
NAP, GOV, OCC = 'Kingdom of Spain (Napoleonic)', 'Spain (French military governments)', 'Portugal (French occupation)'
SPAGNA = U(Z['SP'], Z['ES_IS'], CE_V, ME_V); PORTO = U(Z['PT'], Z['PT_IS'])
def a1810():
    PR = ['galicia', 'asturie', 'leon', 'zamora', 'valladolid', 'palencia', 'burgos', 'soria', 'santander', 'vizcaya_1810', 'alava_1810', 'guipuzcoa_1810', 'onate', 'navarra', 'aragona', 'catalogna', 'valencia', 'murcia',
          'cuenca', 'guadalajara', 'madrid', 'toledo', 'la_mancha', 'segovia', 'avila', 'salamanca', 'estremadura', 'siviglia', 'cordova', 'jaen', 'granada', 'malaga', 'cadice', 'nuove_popolazioni']
    q = riempi(Z['SP'], {k: S[k] for k in PR}); g = lambda *k: U(*[q[x] for x in k])
    cat = I(q['catalogna'], U(S['fr_girona_1810'], S['fr_barcellona_1810'], S['fr_lleida_1810']))
    # decreti imperiali dell'8/2/1810 (Catalogna, Aragona, Navarra, Biscaglia) e del 29/5/1810 (Burgos; Valladolid)
    gov = U(cat, g('aragona', 'navarra', 'vizcaya_1810', 'alava_1810', 'guipuzcoa_1810', 'onate', 'burgos', 'soria', 'valladolid', 'palencia', 'leon', 'zamora'))
    nap = g('asturie', 'santander', 'guadalajara', 'madrid', 'toledo', 'la_mancha', 'segovia', 'avila', 'salamanca', 'siviglia', 'cordova', 'jaen', 'granada', 'malaga', 'cadice', 'nuove_popolazioni')
    lib = U(*[I(Z['SP'], S[k]) for k in ('lib_ovest_1810', 'lib_asturie_1810', 'lib_huelva_1810', 'lib_cadice_1810', 'lib_gibilterra_1810', 'lib_tortosa_1810')])
    lib = M(lib, g('salamanca'))
    return [(KS, SPAGNA), (NAP, nap), (GOV, gov), (KS, lib), (KP, PORTO), (OCC, I(Z['PT'], U(S['fr_portogallo_1810'], S['fr_almeida_1810'])))]
def ottocento(y):
    if y == 1810: r = a1810()
    else:
        r = [(KS, SPAGNA), ('United Kingdom of Portugal, Brazil and the Algarves' if y in (1815, 1820) else KP, PORTO)]
        if y == 1800: r += [('Minorca (British occupation)', MINORCA), (KP, OLIV)]
        if y == 1830: r += [('Terceira (Liberal regency)', TERCEIRA)]
    return r + [('Couto Misto', COUTO), (AND, Z['AN']), (GIB, Z['GI'])]
for y in range(1800, 1850, 5): scrivi_anno(y, [(n, I(g, GRIGIO)) for n, g in ottocento(y)])
def carlisti():
    """31/12/1875: Biscaglia e Guipuzcoa tranne i capoluoghi, Ayala, Aramaio, Navarra a nord-ovest"""
    b = B[1875]; viz = I(b['SP'], box(-3.6, 42.3, -.6, 43.6))
    q = riempi(viz, {'v': S['vizcaya_1875'], 'g': S['guipuzcoa_1875'], 'a': S['alava_1875'], 'n': S['navarra'], 'altro': M(viz.buffer(.1), U(S['vizcaya_1875'], S['guipuzcoa_1875'], S['alava_1875'], S['navarra']).buffer(.02), box(-3.13, 43.2, -1.5, 44))})
    c = U(q['v'], q['g'], I(q['a'], U(S['carl_ayala_1875'], S['carl_aramaio_1875'])), I(q['n'], S['carl_navarra_1875']))
    return U(*[p for p in pezzi(M(c, S['gov_bilbao_1875'], S['gov_guipuzcoa_1875'], box(-3.6, 43.33, -3.13, 43.8))) if km2(p) > 15])
for y in D['years']:
    if y < 1850: continue
    b = B[y]; ce, me = (CE_V if y < 1860 else b['CE']), (ME_V if y < 1865 else b['ME'])
    r = [(b['mar_ce'], b['ce0'])] + ([(b['mar_me'], b['me0'])] if y < 1865 else []) + [ (b['pt'], b['PT']), (b['es'], U(b['SP'], ce, me)), (AND, b['AN']), (GIB, b['GI'])]
    if y <= 1865: r += [('Couto Misto', COUTO)]
    if y == 1875: r += [('Carlist State (not recognized)', carlisti())]
    scrivi_anno(y, r)
TUTTO = U(Z['SP'], Z['PT'], Z['AN'], Z['GI'], Z['CE'], Z['ME'], Z['ES_IS'], Z['PT_IS']); m = U(TUTTO, Z['ce0'], Z['me0']).buffer(.001)
def salva(f, n, g):
    g = shapely.transform(shapely.simplify(g, .0002), lambda a: np.round(a, 4))
    json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'nome': n}, 'geometry': mapping(make_valid(g))}]}, open(QUI+f, 'w'), separators=(',', ':'))
salva('maschera_iberia.geojson', 'Spagna, Portogallo, Andorra, Gibilterra e isole', m)
salva('area_iberia.geojson', 'senza Ceuta e Melilla, che cambiano dimensione nel 1860-1865', U(Z['SP'], Z['PT'], Z['AN'], Z['GI'], Z['ES_IS'], Z['PT_IS']))
print({k: round(km2(g), 1) for k, g in dict(Spagna=Z['SP'], Portogallo=Z['PT'], Andorra=Z['AN'], Gibilterra=Z['GI'], Olivenza=OLIV, Couto_Misto=COUTO, Minorca=MINORCA, Terceira=TERCEIRA, Ceuta=Z['CE'], Ceuta_1850=CE_V, Melilla=Z['ME'], Melilla_1850=ME_V).items()})
