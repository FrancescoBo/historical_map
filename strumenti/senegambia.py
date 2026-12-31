#!/usr/bin/env python3
"""senegambia.py - Mauritania, Senegal e Gambia di oggi, 1800-2025.
  python3 strumenti/coste.py isole index.html p1.html dati/isole.geojson      (prima: servono Goree e l'isola James)
  python3 strumenti/senegambia.py p1.html CARTELLA_NUOVI
Coste e confini esterni (Mali, Guinea, Guinea-Bissau, Algeria, Sahara Occidentale): quelli gia' nella mappa.
Il solo confine di oggi rifatto e' quello sul fiume Senegal (OHM): Kaedi risultava in Senegal, Waounde in Mauritania.
Linee interne: dati/strati_senegambia.geojson (la fonte e' scritta in ogni strato).
Tutte le linee vengono intersecate una volta sola: le facce che ne escono sono le stesse in tutti gli anni, cosi' non nascono schegge.
Scrive anche dati/maschera_senegambia.geojson e dati/area_senegambia.geojson."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mappa import *
from mappa import _areali
QUI = os.path.dirname(os.path.abspath(__file__)) + '/../dati/'
_, D = leggi(sys.argv[1]); out = sys.argv[2]; os.makedirs(out, exist_ok=True); g = D['g']
S = {x['properties']['id']: make_valid(shape(x['geometry'])) for x in json.load(open(QUI+'strati_senegambia.geojson'))['features']}
r25 = D['table'][D['years'].index(2025)]; OGGI = {c: D['props'][r25[c]]['NAME'] for c in range(len(r25)) if r25[c] >= 0 and D['props'][r25[c]]['NAME'] in ('Senegal', 'The Gambia', 'Mauritania')}
C = {c: _areali(make_valid(scale(q, g, g, origin=(0, 0)))) for c, q in celle(D, set(OGGI)).items()}
def tutto(n): return _areali(unary_union([C[c] for c in C if OGGI[c] in n]))
AREA, GAM, MAU0, SEN0 = tutto(('Senegal', 'The Gambia', 'Mauritania')), tutto(('The Gambia',)), tutto(('Mauritania',)), tutto(('Senegal',))
ALTRE = set()                                                                 # celle dei vicini: servono a distinguere costa e confine di terra
for l, r in zip(D['L'], D['R']):
    if l in OGGI and r >= 0 and r not in OGGI: ALTRE.add(r)
    if r in OGGI and l >= 0 and l not in OGGI: ALTRE.add(l)
VICINI = unary_union([_areali(make_valid(scale(q, g, g, origin=(0, 0)))) for q in celle(D, ALTRE).values()]); shapely.prepare(VICINI)
VX = np.unique(shapely.get_coordinates(AREA), axis=0); VX = VX[shapely.distance(shapely.points(VX), VICINI) < 1e-9]; VERT = STRtree(shapely.points(VX)); 
def linee(q):
    """bordo dello strato dentro l'area; dove tocca un confine di terra esterno usa un vertice che c'e' gia', cosi' il vicino non si sposta"""
    o = []; b = q.boundary.intersection(AREA); b = shapely.line_merge(unary_union([l for l in getattr(b, 'geoms', [b]) if 'Line' in l.geom_type]))
    for l in getattr(b, 'geoms', [b]):
        if l.is_empty: continue
        a = shapely.get_coordinates(l).copy()
        for i, k in ((0, 1), (len(a)-1, len(a)-2)):
            if (a[0] == a[-1]).all(): break                                     # anello chiuso tutto interno
            p = shapely.points(a[i]); v = a[i]-a[k]; a2 = a[i]+v/max(np.hypot(*v), 1e-9)*2*g; vero = True   # si prolunga di 2 maglie fuori: con l'arrotondamento resterebbe un varco
            if shapely.distance(p, VICINI) < 1e-6:
                v = VX[int(VERT.nearest(p))]
                if np.hypot(*(v-a[i])) < .08: a[i] = v; vero = False
            if vero: a[i] = a2
        a = np.round(a/g)
        if len(np.unique(a, axis=0)) > 1: o.append(LineString(a))
    return o
SEN = S['senegal']; X = [x for k, q in S.items() for x in linee(q)] + [LineString(np.round(np.array(l.coords)/g)) for b in (GAM.boundary, AREA.boundary) for l in getattr(b, 'geoms', [b])]
rete = shapely.unary_union(np.array(X, dtype=object), grid_size=1); F = [p for p in polygonize(rete) if p.area > 0]
AG = scale(AREA, 1/g, 1/g, origin=(0, 0)); shapely.prepare(AG); F = [p for p in F if AG.contains(p.representative_point())]
PT = [shapely.Point(q.x*g, q.y*g) for q in (p.representative_point() for p in F)]
for q in S.values(): shapely.prepare(q)
shapely.prepare(GAM); shapely.prepare(MAU0)
IN = {k: {i for i, p in enumerate(PT) if q.contains(p)} for k, q in S.items()}; TUTTE = set(range(len(F)))
gam = {i for i, p in enumerate(PT) if GAM.contains(p)}; vm = {i for i, p in enumerate(PT) if MAU0.contains(p)}
# fiume Senegal da OHM; lontano dal fiume (confini con Mali, Guinea) resta la mappa
vicino = {i for i, p in enumerate(PT) if p.y > 14.70 and p.x < -11.9 and p.distance(S['senegal'].boundary) < .12}
sen = (TUTTE - gam - vm - vicino) | (vicino & IN['senegal']); mau = TUTTE - gam - sen
print('facce', len(F), {n: round(km2(scale(unary_union([F[i] for i in v]), g, g, origin=(0, 0)))) for n, v in (('Senegal', sen), ('Gambia', gam), ('Mauritania', mau))})
# controllo: ogni strato deve coincidere con le sue facce, altrimenti una linea non si e' chiusa
for k, q in S.items():
    a, b = km2(_areali(q.intersection(AREA))), sum(km2(scale(F[i], g, g, origin=(0, 0))) for i in IN[k])
    if abs(a-b) > .03*a+4: print('ATTENZIONE strato', k, 'atteso', round(a), 'facce', round(b))
def z(*k): return set().union(*[IN[i] for i in k])
NORD = z('nord_gambia') & gam
miglio = z('ceded_mile') & NORD
FR, GB, GBO, SBO, PG = 'Senegal (France)', 'Gambia Colony', 'Gorée (British occupation)', 'Senegal (British occupation)', 'Portuguese Guinea'
MFR, SUD, NORDICI, HODH = 'Mauritania (France)', 'French Sudan', 'Reguibat and other Saharan tribes', 'Moors of the Hodh'
MAND, KOMBO, RIP, FUTA, JOLA, MEDIA, ALTO = 'Mandinka states of the Gambia', 'Kingdom of Kombo', 'Rip (marabout state)', 'Imamate of Futa Toro', 'Jola of Lower Casamance', 'Peoples of Middle Casamance', 'Peoples of the Upper Gambia (Tenda, Bassari, Malinke)'
def P(n): return n + ' (French protectorate)'
GOREE = {i for i, p in enumerate(PT) if p.distance(shapely.Point(-17.396, 14.668)) < .015}; JAMES = {i for i, p in enumerate(PT) if p.distance(shapely.Point(-16.361, 13.317)) < .009}
futa = z('futa'); destra = z('riva_destra_est') & futa & mau
fu = z('kaabu') - z('nord_gambia') - z('rive_basse')     # Kaabu, poi Fuladu: anche la riva sud del Gambia
def strati(y):
    """lista (nome, facce): le voci successive coprono le precedenti"""
    if y >= 1960: return [('Mauritania', mau), ('Senegal', sen), ('The Gambia' if y >= 1965 else 'Gambia Colony and Protectorate', gam)]
    if y >= 1905:
        r = [(FR, sen), ('Gambia Colony and Protectorate', gam), (MFR, mau)]
        if y <= 1940: r += [(SUD, z('hodh_sudan') & mau)]
        if y <= 1930: r += [(NORDICI, mau - z('trarza', 'brakna', 'tagant', 'guidimakha', 'adrar', 'hodh_mori', 'mauritania_1904', 'futa'))]
        if y <= 1910: r += [(HODH, (z('hodh_mori') - z('tagant')) & mau)]
        if y == 1905: r += [('Emirate of Adrar', z('adrar') & mau - z('mauritania_1904'))]
        return r
    # ---- Mauritania 1800-1900
    r = [(NORDICI, mau), (HODH, z('hodh_mori') & mau), ('Emirate of Adrar', z('adrar') & mau), ('Emirate of Tagant', z('tagant') & mau), ('Emirate of Brakna', z('brakna') & mau), ('Emirate of Trarza', z('trarza') & mau),
         ('Soninke of Guidimakha' if y <= 1890 else FR, z('guidimakha') & mau)]
    if y <= 1855: r += [(FUTA, futa & mau)]
    else: r += [(FUTA if y <= 1890 else FR, destra)]
    if y >= 1895: # colonia e paesi di protettorato amministrati insieme
        r += [(FR, sen), ('Gambia Colony and Protectorate', gam), (JOLA, z('casa_bassa') & sen), (P('Fuladu'), fu - z('maccarthy')), (FR, z('carabane', 'ziguinchor', 'sedhiou') & sen)]
        return r
    # ---- Senegal e Gambia 1800-1890
    r += [(ALTO, sen), (MAND, gam), (JOLA, z('casa_bassa') & sen), (MEDIA if y <= 1885 else FR, z('casa_media') & sen)]
    r += [('Kaabu' if y <= 1865 else 'Fuladu' if y <= 1880 else P('Fuladu'), fu)]
    r += [(MAND, z('rive_basse', 'niumi') - z('albreda') | (z('rive_basse', 'niumi') & gam)), (KOMBO, z('kombo') & (gam | sen))]
    if y <= 1885: r += [('Kingdom of Badibu' if y <= 1860 else RIP, z('rip'))]
    else: r += [(FR, z('rip') & sen), (MAND, z('rip') & gam)]
    r += [('Kingdom of Niani' if y <= 1885 else P('Niani and Wuli'), z('niani') & (z('nord_gambia') | sen)), ('Wuli (Mandinka kingdom)' if y <= 1885 else P('Niani and Wuli'), z('wuli') & (z('nord_gambia') | sen))]
    if y == 1890: r += [(MAND, z('niani', 'wuli') & gam)]
    r += [('Bundu' if y <= 1855 else P('Bundu'), z('bundu') & sen), ('Gajaaga' if y <= 1855 else FR, z('gajaaga') & sen - z('bundu', 'futa'))]
    r += [(FUTA, futa & sen)]
    if y >= 1860: r += [(FR, z('dimar', 'damga') & futa & sen), (P('Toro') if y == 1860 else FR, z('toro') & futa & sen)]
    if y >= 1880: r += [(P('Lao and Irlabe'), z('lao_irlabe') & futa & sen)]
    r += [('Kingdom of Jolof' if y <= 1885 else P('Jolof'), z('jolof')), ('Kingdom of Saloum' if y <= 1885 else P('Saloum'), z('saloum')), ('Kingdom of Sine' if y <= 1885 else P('Sine'), z('sine')),
          ('Kingdom of Baol' if y <= 1880 else P('Baol'), z('baol')), ('Kingdom of Cayor', z('cayor')), ('Kingdom of Waalo' if y <= 1850 else FR, z('waalo') & sen)]
    if y == 1865: r += [(RIP, z('saloum')), (FR, z('cayor'))]
    if y in (1870, 1875, 1880, 1885): r += [(FR, z('diander', 'gandiole') & sen)]
    if y == 1885: r += [(P('Cayor'), z('cayor') - z('diander', 'gandiole'))]
    if y == 1890: r += [(FR, z('cayor'))]
    if y == 1860: r += [(FR, z('capo_verde'))]
    r += [(FR if not 1810 <= y <= 1815 else SBO, z('st_louis') & sen), (GBO if y <= 1805 else SBO if y <= 1815 else FR, GOREE)]
    posti = [('bakel', 1820, 1890), ('dagana', 1825, 1855), ('podor', 1855, 1860), ('senoudebou', 1845, 1855), ('salde', 1860, 1890), ('joal', 1860, 1890), ('kaolack', 1860, 1890), ('sedhiou', 1840, 1885), ('carabane', 1840, 1890)]
    r += [(FR, z(k) & sen) for k, a, b in posti if a <= y <= b] + [(PG if y <= 1885 else FR, z('ziguinchor') & sen)]
    if y >= 1820: r += [(GB, z('bathurst') & gam - NORD | JAMES)]
    if y >= 1825: r += [(GB, z('maccarthy') & gam)]
    if y >= 1830: r += [(GB, miglio)]
    if y >= 1840: r += [(GB, z('kombo_1840') & gam)]
    if y >= 1855: r += [(GB, z('kombo_1853') & gam)]
    if 1820 <= y <= 1855: r += [(FR, z('albreda') & NORD)]
    return r
def scrivi_anno(y):
    di = {}
    for n, v in strati(y):
        for i in v: di[i] = n
    assert set(di) >= TUTTE, (y, len(TUTTE-set(di)))
    per = defaultdict(list)
    for i in TUTTE: per[di[i]].append(F[i])
    st = {n: _areali(scale(unary_union(v), g, g, origin=(0, 0))) for n, v in per.items()}
    json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'NAME': n}, 'geometry': mapping(q)} for n, q in st.items()]}, open(f'{out}/{y}.geojson', 'w'))
    print(y, {n: round(km2(q), 0 if km2(q) > 60 else 1) for n, q in st.items()}, flush=True)
if __name__ == '__main__':
    for y in D['years']: scrivi_anno(y)
    def salva(f, n, q): json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'nome': n}, 'geometry': mapping(make_valid(shapely.transform(shapely.simplify(q, .0002), lambda a: np.round(a, 4))))}]}, open(QUI+f, 'w'), separators=(',', ':'))
    salva('maschera_senegambia.geojson', 'Mauritania, Senegal e Gambia', AREA.buffer(.001)); salva('area_senegambia.geojson', 'Mauritania, Senegal e Gambia di oggi', AREA)
