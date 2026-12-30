#!/usr/bin/env python3
"""leggi_istat.py - shapefile storici ISTAT -> geometrie WGS84.
  python3 leggi_istat.py CARTELLA_CON_SHP uscita.geojson"""
import sys, glob, json, os
import shapefile, numpy as np, shapely
from pyproj import CRS, Transformer
from shapely.geometry import shape, mapping
from shapely import make_valid
def leggi(cart, livello='Province'):
    p = sorted(x for x in glob.glob(cart + '/**/*.shp', recursive=True) if os.path.basename(x).startswith(livello))[0]
    prj = open(p[:-4] + '.prj').read(); T = Transformer.from_crs(CRS.from_wkt(prj), 4326, always_xy=True)
    r = shapefile.Reader(p, encoding='utf-8', encodingErrors='replace'); out = []
    for s in r.iterShapeRecords():
        g = make_valid(shape(s.shape.__geo_interface__)); a = g.area / 1e6
        w = shapely.transform(g, lambda c: np.column_stack(T.transform(c[:, 0], c[:, 1])))
        out.append((s.record.as_dict(), w, a))
    return p, out
if __name__ == '__main__':
    p, o = leggi(sys.argv[1])
    json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {k: str(v) for k, v in d.items()} | {'KM2': round(a, 1)}, 'geometry': mapping(make_valid(g.simplify(.0005)))} for d, g, a in o]}, open(sys.argv[2], 'w'), ensure_ascii=False)
    print(p, len(o), round(sum(a for *_, a in o)), 'km2')
