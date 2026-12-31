#!/usr/bin/env python3
"""marocco.py - Marocco di oggi piu' Sahara Occidentale 1800-2025, con Ifni, Tarfaya, Rif e Tangeri.
  python3 strumenti/marocco.py index.html CARTELLA_NUOVI
Coste e confini esterni (Algeria, Mauritania): quelli gia' nella mappa. Ceuta, Melilla, isole spagnole e Canarie non vengono toccate.
Linee interne: dati/strati_marocco.geojson (OpenHistoricalMap CC0 e linee APPROX, la fonte e' scritta in ogni strato).
Scrive anche dati/maschera_marocco.geojson (dove la mappa puo' cambiare) e dati/area_marocco.geojson (dove non devono esserci buchi)."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mappa import *
from mappa import _areali
QUI = os.path.dirname(os.path.abspath(__file__)) + '/../dati/'
_, D = leggi(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
S = {x['properties']['id']: make_valid(shape(x['geometry'])) for x in json.load(open(QUI+'strati_marocco.geojson'))['features']}
def U(*g): return make_valid(unary_union(list(g)))
def I(a, *b):
    for c in b: a = _areali(make_valid(a.intersection(c)))
    return a
def M(a, *b): return _areali(make_valid(a.difference(U(*b))))
SUL, TRI, OCC, NO, FR = 'Sultanate of Morocco', 'Sahrawi tribes', 'Morocco (French occupation)', 'Morocco (not under French control)', 'Morocco (French protectorate)'
ES, RIF, RIO, SAH, JUBY, IFNI, MAR = 'Spanish Morocco', 'Republic of the Rif', 'Río de Oro (Spain)', 'Spanish Sahara (Spanish-administered)', 'Cape Juby (Spain)', 'Spanish Ifni', 'Morocco'
WMAR, WMAU, WPOL = 'Western Sahara (Morocco)', 'Western Sahara (Mauritania)', 'Western Sahara (Polisario Front)'
TSP, TIN, TOC = 'Tangier (special status)', 'Tangier International Zone', 'Tangier (Spanish-occupied)'
MIEI = {SUL, TRI, OCC, NO, FR, ES, RIF, RIO, SAH, JUBY, IFNI, MAR, WMAR, WMAU, WPOL, TSP, TIN, TOC, 'Western Sahara', 'Spanish Sahara (disputed)'}
def mia(y): return U(*[make_valid(g) for n, g in anno(D, y).items() if n in MIEI])
ORA, A30 = anno(D, 1970), anno(D, 1930)
SAHARA = make_valid(ORA[SAH] if SAH in ORA else U(*[g for n, g in ORA.items() if n.startswith('Spanish Sahara')])); TANG = make_valid(A30[TIN])
PIAZZE = U(box(-5.45, 35.8, -5.2, 36), box(-3.05, 35.2, -2.83, 35.42))   # attorno a Ceuta e Melilla OHM lascia vuoti: tutto alla zona spagnola
for k in ('es_nord', 'es_nord_1925'): S[k] = U(S[k], PIAZZE)
def zone(area):
    """divisioni fisse dentro il territorio di un anno"""
    sah = I(area, SAHARA); m = M(area, SAHARA); tarf = M(I(m, box(-14, 27.6, -8, 28.78)), S['sultanato']); nord = M(m, tarf)
    esn = M(I(nord, U(S['es_nord'], I(S['larache'], box(-7, 34, -5, 36)))), TANG); tan = I(nord, TANG)
    return dict(sah=sah, tarf=tarf, nord=nord, esn=esn, tan=tan, frz=M(nord, esn, tan), ifni=I(nord, S['ifni']))
def strati(y, area):
    z = zone(area); base = [(TRI, area), (SUL, z['nord'])]
    if y <= 1910:
        r = base
        if y == 1910: r += [(OCC, U(I(z['nord'], S['chaouia_1910']), I(z['nord'], S['fr_1910'], S['confini_1910'])))]
        if y >= 1885: r += [(RIO, I(z['sah'], S['villa_cisneros']))]
        return r
    if y <= 1930:
        # zona francese: prima tutta non sottomessa, poi le parti tenute secondo le fonti
        fr = I(z['frz'], S['fr_1920' if y <= 1920 else 'fr_1925']); ouz = I(z['frz'], S['ouezzane_1920']); fr = M(fr, S['draa_1932'])
        if y == 1915: fr = M(fr, S['non_1915'])
        if y >= 1920: fr = U(fr, ouz)
        if y >= 1925: fr = M(fr, S['non_1925']); fr = U(fr, I(z['frz'], S['rif_1925']))
        if y == 1930: fr = U(fr, I(z['frz'], S['agg_1930']))
        r = [(TRI, area), (NO, z['nord']), (FR, fr), (ES, z['esn']), (TSP if y <= 1920 else TIN, z['tan']), (RIO, I(z['sah'], S['villa_cisneros']))]
        if y == 1925: r += [(RIF, U(M(z['esn'], S['es_nord_1925'], S['larache'], S['alhucemas_1925']), I(z['frz'], S['rif_francese_1925'])))]
        if y >= 1920: r += [(RIO, I(z['sah'], S['la_guera'])), (JUBY, I(z['tarf'], S['villa_bens']))]
        return r
    if y <= 1955: return [(SAH, area), (FR, z['nord']), (JUBY, z['tarf']), (ES, z['esn']), (IFNI, z['ifni']), (TOC if y == 1940 else TIN, z['tan'])]
    r = [(MAR, area)]
    if y <= 1970: return r + [(SAH, z['sah'])] + ([(IFNI, I(z['ifni'], S['sidi_ifni_1960']))] if y <= 1965 else [])
    s = z['sah']; r += [(WPOL, s)]
    if y == 1975: return r + [(WMAR, I(s, S['marocco_1975'])), (WMAU, I(s, S['mauritania_1975'])), (SAH, I(s, S['dakhla_1975']))]
    if y == 1980: r += [(WMAR, U(I(s, S['muro_1980']), I(s, S['dakhla_1975'])))]
    else:
        r += [(WMAR, M(s, S['polisario_1990']))]
        if y == 1985: r += [(WPOL, I(s, S['sud_1985']))]
        if y >= 2020: r += [(WMAR, I(s, S['guerguerat_2020']))]
    return r + [(WMAU, I(s, S['la_guera']))]
def aggancia(g):
    """dove una linea interna finisce sul confine esterno usa un vertice che c'e' gia': cosi' il confine del vicino non si sposta con l'arrotondamento"""
    def f(a):
        a = a.copy(); q = shapely.points(a); su = np.where(shapely.distance(q, BORDO) < 1e-6)[0]
        if len(su):
            i, d = VERT.query_nearest(q[su], return_distance=True, all_matches=False); s, v = i
            for s1, v1, d1 in zip(s, v, d):
                if 1e-7 < d1 < .08: a[su[s1]] = VX[v1]
        return a
    return _areali(make_valid(shapely.transform(g, f)))
def pulisci(g):
    """toglie le schegge sotto 0,3 km2 (le riprende frammenti_marocco.py) e i vertici che collassano sulla griglia"""
    g = aggancia(g); g = U(*[p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' and km2(p) > .3]); k = 1/D['g']
    def regge(q):
        """mappa.py arrotonda alla griglia: la superficie deve restare la stessa, altrimenti la zona andrebbe persa in silenzio"""
        try: r = _areali(set_precision(_areali(scale(q, k, k, origin=(0, 0))), 1, mode='pointwise'))
        except shapely.errors.GEOSException: return False
        return r.geom_type in ('Polygon', 'MultiPolygon') and abs(r.area/k/k-q.area) < .01*q.area+.001
    if regge(g): return g
    p = scale(set_precision(scale(g, k, k, origin=(0, 0)), 1), 1/k, 1/k, origin=(0, 0)); p = U(*[x for x in getattr(p, 'geoms', [p]) if x.geom_type == 'Polygon'])
    assert regge(p); return p
def scrivi_anno(y, area, st0):
    st = {}
    for n, g in st0:
        g = _areali(I(g, area))
        if g.is_empty: continue
        for k in st: st[k] = M(st[k], g)
        st[n] = U(st[n], g) if n in st else g
    st = {n: pulisci(g) for n, g in st.items()}
    fs = [{'type': 'Feature', 'properties': {'NAME': n}, 'geometry': mapping(g)} for n, g in st.items() if not g.is_empty]
    json.dump({'type': 'FeatureCollection', 'features': fs}, open(f'{out}/{y}.geojson', 'w'))
    print(y, {n: round(km2(g), 0 if km2(g) > 60 else 1) for n, g in st.items() if not g.is_empty}, flush=True)
# territorio di lavoro uguale in tutti gli anni: quello del 1970. Nel 1895-1915 una parte del Sahara, Capo Juby e Tangeri erano date ai Tuareg o vuote.
# Le fasce attorno a Ceuta e Melilla (spagnole solo dal 1860-1865) non si ridisegnano: le sistema frammenti_marocco.py nella tabella
# I vecchi confini in qualche punto si sovrappongono di una maglia: il pezzo resta al vicino, che non deve cambiare
VICINI = U(*[make_valid(g).intersection(box(-18, 20, 0, 36.3)) for y in (1970, 1915, 1900) for n, g in anno(D, y).items() if n not in MIEI and not n.startswith(('Tuareg', 'Not yet')) and g.intersects(box(-18, 20, 0, 36.3))])
A70 = M(mia(1970), VICINI); TUTTO = U(mia(1850), A70)
BORDO = A70.boundary; shapely.prepare(BORDO); VX = np.unique(shapely.get_coordinates(A70), axis=0); VERT = STRtree(shapely.points(VX))
for y in D['years']: scrivi_anno(y, A70, strati(y, A70))
def salva(f, n, g):
    g = shapely.transform(shapely.simplify(g, .0002), lambda a: np.round(a, 4))
    json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'nome': n}, 'geometry': mapping(make_valid(g))}]}, open(QUI+f, 'w'), separators=(',', ':'))
salva('maschera_marocco.geojson', 'Marocco e Sahara Occidentale', TUTTO.buffer(.001))
salva('area_marocco.geojson', 'senza i dintorni di Ceuta e Melilla, che cambiano nel 1860-1865', M(TUTTO, box(-5.45, 35.8, -5.2, 36), box(-3.1, 35.2, -2.8, 35.4)))
