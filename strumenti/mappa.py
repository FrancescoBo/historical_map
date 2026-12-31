#!/usr/bin/env python3
"""mappa.py - legge, modifica e riscrive i dati compatti dentro index.html (mappa storica).
Formato: riga `const PK_B64="..."` = base64(gzip(JSON {g, arcs, L, R, props, years, table})).
  g      passo della griglia in gradi (0.004); tutte le coordinate sono interi * g
  arcs   [x0,y0,dx1,dy1,...] interi, delta;  L/R = cella a sinistra/destra dell'arco (-1 = mare)
  table  table[i_anno][cella] = indice in props (o -1);  props[i] = {"NAME": ...}
Uso da riga di comando:
  python3 mappa.py info      index.html
  python3 mappa.py estrai    index.html CARTELLA [anno ...]       -> CARTELLA/<anno>.geojson
  python3 mappa.py aggiorna  index.html nuovo.html CARTELLA_NUOVI -> applica CARTELLA_NUOVI/<anno>.geojson ('fermo' in fondo: i vecchi confini non si spostano di una maglia)
  python3 mappa.py confronta vecchio.html nuovo.html maschera.geojson -> confini identici fuori maschera, tutti gli anni
  python3 mappa.py anelli    index.html                           -> bordi non chiusi: deve dare 0 (SEMPRE dopo aggiorna)
  python3 mappa.py punti     index.html punti.csv                 -> punti.csv: anno,lon,lat,atteso,etichetta
CARTELLA_NUOVI/<anno>.geojson: Feature con properties.NAME, solo le zone da cambiare in quell'anno.
"""
import sys, re, json, gzip, base64, os
from collections import defaultdict
from shapely.geometry import shape, mapping, LineString, Polygon, box
from shapely.ops import unary_union, polygonize
from shapely.affinity import scale
from shapely.strtree import STRtree
from shapely import set_precision, make_valid
import shapely, numpy as np

RX = re.compile(r'const PK_B64="([^"]*)"')
def leggi(p):
    h = open(p, encoding='utf-8').read()
    return h, json.loads(gzip.decompress(base64.b64decode(RX.search(h).group(1))))
def scrivi(h, D, p):
    raw = json.dumps(D, separators=(',', ':'), ensure_ascii=False).encode()
    b = base64.b64encode(gzip.compress(raw, 9, mtime=0)).decode()
    open(p, 'w', encoding='utf-8').write(RX.sub(lambda m: 'const PK_B64="' + b + '"', h, count=1))
def punti(a):
    x, y = a[0], a[1]; o = [(x, y)]
    for i in range(2, len(a), 2): x += a[i]; y += a[i+1]; o.append((x, y))
    return o
def delta(o):
    a = [int(round(o[0][0])), int(round(o[0][1]))]; px, py = a
    for x, y in o[1:]:
        x, y = int(round(x)), int(round(y))
        if (x, y) != (px, py): a += [x-px, y-py]; px, py = x, y
    return a
def _poli(linee):
    """poligoni (pieni, con buchi) da un insieme di linee gia' nodate"""
    return [p for p in polygonize(linee) if p.area > 0]
def celle(D, solo=None):
    """cella -> geometria in unita' di griglia"""
    per = defaultdict(list)
    for a, l, r in zip(D['arcs'], D['L'], D['R']):
        for c in {l, r}:
            if c >= 0 and l != r and (solo is None or c in solo): per[c].append((a, l == c))
    out = {}
    for c, es in per.items():
        out[c] = _anelli([(punti(a), av) for a, av in es])
    return out
def _anelli(es):
    st = defaultdict(list); E = []
    for o, av in es:
        o = o if av else o[::-1]; E.append(o); st[o[0]].append(len(E)-1)
    us = [False]*len(E); ext, bu = [], []
    for j in range(len(E)):
        if us[j]: continue
        us[j] = True; r = list(E[j])
        while r[-1] != r[0]:
            n = next((q for q in st[r[-1]] if not us[q]), None)
            if n is None: break
            us[n] = True; r += E[n][1:]
        if len(r) >= 4 and r[-1] == r[0]:
            s = sum(r[i][0]*r[i+1][1]-r[i+1][0]*r[i][1] for i in range(len(r)-1))
            (ext if s > 0 else bu).append(Polygon(r))
    g = unary_union([make_valid(p) for p in ext])
    return g.difference(unary_union([make_valid(p) for p in bu])) if bu else g
def anno(D, y, C=None):
    """NAME -> geometria (gradi) per l'anno y"""
    row = D['table'][D['years'].index(y)]; per = defaultdict(list)
    for a, l, r in zip(D['arcs'], D['L'], D['R']):
        ol = row[l] if l >= 0 else -1; o2 = row[r] if r >= 0 else -1
        if ol == o2: continue
        o = punti(a)
        if ol >= 0: per[ol].append((o, True))
        if o2 >= 0: per[o2].append((o, False))
    out = {}
    for pid, es in per.items():
        g = scale(_anelli(es), D['g'], D['g'], origin=(0, 0)); n = D['props'][pid]['NAME']
        out[n] = out[n].union(g) if n in out else g
    return out
def km2(g):
    """area in km2 (proiezione cilindrica equivalente)"""
    if g.is_empty: return 0.0
    R = 6371.0088
    return shapely.transform(g, lambda a: np.column_stack([np.radians(a[:, 0])*R, np.sin(np.radians(a[:, 1]))*R])).area
def _areali(g):
    g = make_valid(g)
    if g.geom_type in ('Polygon', 'MultiPolygon'): return g
    return unary_union([x for x in getattr(g, 'geoms', []) if x.geom_type in ('Polygon', 'MultiPolygon')])
def _coperta(g, x): return x.area > (.5*g.area if g.area > 60 else 0) or not x.buffer(-.75).is_empty
def aggiorna(D, nuovi, fermo=False):
    """nuovi: {anno: [(NAME, geom in gradi)]}. Spezza le celle toccate e riassegna la tabella; il mare resta mare.
    fermo=True: i vertici dei vecchi confini restano identici (con False l'aggancio alla griglia puo' spostarne qualcuno di una maglia)"""
    k = 1/D['g']
    N = {y: [(n, _areali(set_precision(_areali(scale(g, k, k, origin=(0, 0))), 1, mode='pointwise' if fermo else 'valid_output'))) for n, g in v] for y, v in nuovi.items()}
    tutte = unary_union([g for v in N.values() for _, g in v]); x0, y0, x1, y1 = tutte.bounds
    qui = set()
    for a, l, r in zip(D['arcs'], D['L'], D['R']):
        o = punti(a)
        if max(p[0] for p in o) >= x0 and min(p[0] for p in o) <= x1 and max(p[1] for p in o) >= y0 and min(p[1] for p in o) <= y1: qui |= {l, r}
    qui.discard(-1)
    # solo le celle davvero coperte: quelle che toccano appena il bordo (es. la Francia gia' chiusa) non vengono ridisegnate
    C = {c: g for c, g in celle(D, qui).items() if g.intersects(tutte) and _coperta(g, g.intersection(tutte))}; qui = set(C)
    vecchie, tieni = [], []
    for i, (l, r) in enumerate(zip(D['L'], D['R'])): (vecchie if (l in qui or r in qui) else tieni).append(i)
    dom = unary_union(list(C.values())); shapely.prepare(dom)
    linee = [LineString(punti(D['arcs'][i])) for i in vecchie]
    for v in N.values():
        for _, g in v:
            b = g.boundary if fermo else g.boundary.intersection(dom)
            linee += [x for x in getattr(b, 'geoms', [b]) if x.length > 0]
    rete = shapely.line_merge(shapely.unary_union(np.array(linee, dtype=object)) if fermo else shapely.unary_union(np.array(linee, dtype=object), grid_size=1))
    # i nodi condivisi con gli archi non toccati devono restare estremi di arco, altrimenti gli anelli esterni si spezzano
    nodi = set()
    for i in tieni: o = punti(D['arcs'][i]); nodi |= {o[0], o[-1]}
    archi = []
    for x in getattr(rete, 'geoms', [rete]):
        o = [(int(round(u)), int(round(v))) for u, v in x.coords]; s = 0; w = list(x.coords) if fermo else o   # w: coordinate usate per i poligoni e i lati
        for i in range(1, len(o)):
            if i == len(o)-1 or o[i] in nodi:
                if o[s:i+1] and len(set(w[s:i+1])) > 1: archi.append(LineString(w[s:i+1]))
                s = i
    pol = _poli(archi); ids = list(C); T = STRtree([C[c] for c in ids])
    nuove, padre = [], []
    for p in pol:
        rp = p.representative_point(); best = None
        for j in T.query(rp, predicate='intersects'): best = ids[j]; break
        if best is None:                       # scheggia da arrotondamento o zona esterna
            for j in T.query(p):
                if C[ids[j]].intersection(p).area > .5*p.area: best = ids[j]; break
        if best is not None: nuove.append(p); padre.append(best)
    # tabella: le celle eliminate restano inutilizzate, le nuove in coda (nessun rinumeramento altrove)
    n0 = len(D['table'][0]); nomi = {p['NAME']: i for i, p in enumerate(D['props'])}
    for v in N.values():
        for n, _ in v:
            if n not in nomi: nomi[n] = len(D['props']); D['props'].append({'NAME': n})
    for iy, y in enumerate(D['years']):
        row = D['table'][iy]; row += [row[c] for c in padre]
        for n, g in N.get(y, []):
            shapely.prepare(g)
            for j, p in enumerate(nuove):
                if g.contains(p.representative_point()): row[n0+j] = nomi[n]
    # archi: lati sinistro/destro
    T2 = STRtree(nuove); To = None
    est = [D[s][i] for i in vecchie for s in ('L', 'R') if D[s][i] >= 0 and D[s][i] not in qui]
    Ce = celle(D, set(est)); ide = list(Ce); To = STRtree([Ce[c] for c in ide]) if ide else None
    A, L, R = [D['arcs'][i] for i in tieni], [D['L'][i] for i in tieni], [D['R'][i] for i in tieni]
    from shapely.geometry import Point
    def chi(pt):
        for j in T2.query(pt, predicate='within'): return n0+int(j)
        if To is not None:
            for j in To.query(pt, predicate='within'): return ide[j]
            # l'arrotondamento puo' spostare di una frazione di maglia il bordo con una cella non toccata: il lato resta suo, non e' mare
            if dom.contains(pt):
                j = int(To.nearest(pt))
                if To.geometries[j].distance(pt) < 1.5: return ide[j]
        return -1
    for a in archi:
        o = list(a.coords) if fermo else [(int(round(x)), int(round(y))) for x, y in a.coords]
        s = max(range(len(o)-1), key=lambda i: (o[i+1][0]-o[i][0])**2+(o[i+1][1]-o[i][1])**2)
        (ax, ay), (bx, by) = o[s], o[s+1]; dx, dy = bx-ax, by-ay; ll = (dx*dx+dy*dy)**.5
        if not ll: continue
        mx, my = (ax+bx)/2, (ay+by)/2; e = 1e-3
        l, r = chi(Point(mx-dy/ll*e, my+dx/ll*e)), chi(Point(mx+dy/ll*e, my-dx/ll*e))
        o = delta(o)
        if l != r and len(o) > 2: A.append(o); L.append(l); R.append(r)
    if fermo:                                  # nodi superflui a meta' di un vecchio segmento: si torna al segmento originale
        VS = {(q, r) for i in vecchie for o in [punti(D['arcs'][i])] for a, b in zip(o, o[1:]) for q, r in ((a, b), (b, a))}; VV = {q for q, _ in VS}
        for k in range(len(tieni), len(A)):
            o = punti(A[k]); i = 0; n = [o[0]]
            while i < len(o)-1:
                j = next((j for j in (4, 3, 2) if i+j < len(o) and (o[i], o[i+j]) in VS and not VV & set(o[i+1:i+j])), 1); i += j; n.append(o[i])
            A[k] = delta(n)
    D['arcs'], D['L'], D['R'] = A, L, R
    return compatta(D)
def compatta(D):
    """toglie le celle non piu' usate """
    us = sorted({c for c in D['L']+D['R'] if c >= 0}); m = {c: i for i, c in enumerate(us)}; m[-1] = -1
    D['L'] = [m[c] for c in D['L']]; D['R'] = [m[c] for c in D['R']]
    D['table'] = [[row[c] for c in us] for row in D['table']]
    return D
def _segmenti(D, masc):
    """segmento -> (nomi a sinistra per anno, nomi a destra per anno), solo fuori dalla maschera"""
    P = [p['NAME'] for p in D['props']] + [None]; col = {}
    def nomi(c):
        if c not in col: col[c] = tuple(None if c < 0 or row[c] < 0 else P[row[c]] for row in D['table'])
        return col[c]
    shapely.prepare(masc); out = {}
    x0, y0, x1, y1 = masc.bounds; g = D['g']
    for a, l, r in zip(D['arcs'], D['L'], D['R']):
        nl, nr = nomi(l), nomi(r)
        if nl == nr: continue
        o = punti(a); xs = [p[0]*g for p in o]; ys = [p[1]*g for p in o]
        vic = max(xs) >= x0 and min(xs) <= x1 and max(ys) >= y0 and min(ys) <= y1
        dentro = shapely.contains_xy(masc, xs, ys) if vic else None
        for i in range(len(o)-1):
            if vic and (dentro[i] or dentro[i+1]): continue
            p, q = o[i], o[i+1]
            out[(p, q) if p < q else (q, p)] = (nl, nr) if p < q else (nr, nl)
    return out
def confronta(D0, D1, masc):
    """confronto esatto, segmento per segmento, di tutti i confini fuori dalla maschera, in tutti gli anni"""
    masc = masc.buffer(D0['g']*1.5); a, b = _segmenti(D0, masc), _segmenti(D1, masc); r = []
    for k in a.keys() | b.keys():
        if a.get(k) != b.get(k): r.append((tuple(round(v*D0['g'], 3) for v in k[0]), [y for i, y in enumerate(D0['years']) if k not in a or k not in b or a[k][0][i] != b[k][0][i] or a[k][1][i] != b[k][1][i]][:3], 'solo vecchio' if k not in b else 'solo nuovo' if k not in a else 'nomi diversi'))
    return sorted(r, key=str), len(a)
def anelli(D):
    """nodi in cui i bordi di uno Stato non si chiudono: deve essere sempre 0, altrimenti la pagina disegna linee diagonali"""
    r = []
    for iy, y in enumerate(D['years']):
        row = D['table'][iy]; bal = defaultdict(int)
        for a, l, q in zip(D['arcs'], D['L'], D['R']):
            u = row[l] if l >= 0 else -1; v = row[q] if q >= 0 else -1
            if u == v: continue
            s = (a[0], a[1]); e = (a[0]+sum(a[2::2]), a[1]+sum(a[3::2]))
            if s == e: continue
            if u >= 0: bal[u, s] += 1; bal[u, e] -= 1
            if v >= 0: bal[v, e] += 1; bal[v, s] -= 1
        r += [(y, D['props'][k[0]]['NAME'], round(k[1][0]*D['g'], 3), round(k[1][1]*D['g'], 3)) for k, n in bal.items() if n]
    return r
def frammenti(D, masc, anni, soglia, escludi):
    """pezzi sotto la soglia (km2) attaccati a un altro Stato: passano al vicino con il bordo piu' lungo. Cambia solo la tabella, mai le linee"""
    g = D['g']; P = [p['NAME'] for p in D['props']]; W = []; shapely.prepare(masc); fatto = {}
    for a, l, r in zip(D['arcs'], D['L'], D['R']):
        if l == r: continue
        o = punti(a); xs = [p[0]*g for p in o]; ys = [p[1]*g for p in o]; R = 6371.0088
        A = sum(np.radians(xs[i+1]-xs[i])*(np.sin(np.radians(ys[i+1]))+np.sin(np.radians(ys[i])))/2 for i in range(len(o)-1))*R*R
        W.append((l, r, sum(((xs[i+1]-xs[i])**2+(ys[i+1]-ys[i])**2)**.5 for i in range(len(o)-1)), -A, xs, ys))
    ar = defaultdict(float)
    for l, r, _, A, _, _ in W:
        if l >= 0: ar[l] += A
        if r >= 0: ar[r] -= A
    fuori = set()
    for l, r, _, _, xs, ys in W:
        if min(xs) < masc.bounds[0] or max(xs) > masc.bounds[2] or min(ys) < masc.bounds[1] or max(ys) > masc.bounds[3] or not shapely.contains_xy(masc, xs, ys).all(): fuori |= {l, r}
    for y in anni:
        row = D['table'][D['years'].index(y)]
        for _ in range(4):
            pa = list(range(len(row)))
            def f(c):
                while pa[c] != c: pa[c] = pa[pa[c]]; c = pa[c]
                return c
            for l, r, *_x in W:
                if l >= 0 and r >= 0 and row[l] == row[r]: pa[f(l)] = f(r)
            S = defaultdict(float); F = set(); V = defaultdict(lambda: defaultdict(float))
            for c in ar: S[f(c)] += ar[c]
            for c in fuori:
                if c >= 0: F.add(f(c))
            for l, r, n, *_x in W:
                if l >= 0 and r >= 0 and row[l] != row[r]:
                    V[f(l)][row[r]] += n; V[f(r)][row[l]] += n
            C = {}
            for k, a in S.items():
                if a >= soglia or k in F or row[k] < 0 or P[row[k]] in escludi: continue
                v = {n: x for n, x in V[k].items() if n >= 0 and P[n] not in escludi and not P[n].startswith('Not yet')}
                if v: C[k] = max(v, key=v.get)
            if not C: break
            fatto[y] = [fatto.get(y, [0, 0])[0]+len(C), round(fatto.get(y, [0, 0])[1]+sum(S[k] for k in C), 1)]
            R_ = [f(c) for c in range(len(row))]
            for c in range(len(row)):
                if R_[c] in C: row[c] = C[R_[c]]
    return fatto
if __name__ == '__main__':
    cmd, a = (sys.argv[1], sys.argv[2:]) if len(sys.argv) > 1 else ('', [])
    if cmd == 'info':
        h, D = leggi(a[0]); print('anni', D['years'][0], D['years'][-1], len(D['years']), 'archi', len(D['arcs']), 'celle', len(D['table'][0]), 'nomi', len(D['props']), 'g', D['g'])
    elif cmd == 'estrai':
        h, D = leggi(a[0]); os.makedirs(a[1], exist_ok=True)
        for y in ([int(x) for x in a[2:]] or D['years']):
            json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'NAME': n}, 'geometry': mapping(g)} for n, g in anno(D, y).items()]}, open(f'{a[1]}/{y}.geojson', 'w'), ensure_ascii=False)
    elif cmd == 'aggiorna':
        h, D = leggi(a[0]); N = {}
        for f in sorted(os.listdir(a[2])):
            if f.endswith('.geojson'): N[int(f[:4])] = [(x['properties']['NAME'], shape(x['geometry'])) for x in json.load(open(f'{a[2]}/{f}'))['features']]
        scrivi(h, aggiorna(D, N, 'fermo' in a[3:]), a[1]); print('scritto', a[1], 'anni', sorted(N))
    elif cmd == 'confronta':
        _, D0 = leggi(a[0]); _, D1 = leggi(a[1]); m = json.load(open(a[2])); fs = m.get('features', [m])
        r, n = confronta(D0, D1, unary_union([shape(f.get('geometry', f)) for f in fs]))
        for x in r[:20]: print(*x)
        print('segmenti confrontati', n, '- differenze fuori maschera:', len(r)); sys.exit(1 if r else 0)
    elif cmd == 'anelli':
        _, D = leggi(a[0]); r = anelli(D)
        for x in r[:10]: print(*x)
        print('bordi non chiusi:', len(r)); sys.exit(1 if r else 0)
    elif cmd == 'punti':
        import csv; _, D = leggi(a[0]); C = celle(D); ids = list(C); T = STRtree([C[c] for c in ids]); err = tot = 0
        from shapely.geometry import Point
        for r in csv.DictReader(open(a[1], encoding='utf-8')):
            q = Point(float(r['lon'])/D['g'], float(r['lat'])/D['g']); js = T.query(q, predicate='within'); row = D['table'][D['years'].index(int(r['anno']))]
            t = row[ids[js[0]]] if len(js) else -1; n = D['props'][t]['NAME'] if t >= 0 else '(nessuno)'; tot += 1
            if n != r['atteso']: err += 1; print('ERRORE', r['anno'], r['etichetta'], '| atteso:', r['atteso'], '| mappa:', n)
        print('punti', tot, 'errori', err); sys.exit(1 if err else 0)
    else: print(__doc__)
