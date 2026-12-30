"""build.py - costruisce nuovi/<anno>.geojson del blocco 1 (chiusura). uso: python3 build.py KIT EXT USCITA"""
import sys,json,os; KIT,EXT,OUT=sys.argv[1:4]; sys.path.insert(0,KIT+'/strumenti'); from mappa import *
def fc(f): return json.load(open(f'{EXT}/{f}'))['features']
def uno(feats,key,val): 
    g=[make_valid(shape(x['geometry'])) for x in feats if x['properties'][key]==val]; assert len(g)==1,(val,len(g)); return g[0]
I=fc('limits_IT_municipalities.geojson'); F6=fc('communes-06-alpes-maritimes.geojson'); F73=fc('communes-73-savoie.geojson'); F05=fc('communes-05-hautes-alpes.geojson')
benevento=unary_union([uno(I,'name',n) for n in ('Benevento','San Leucio del Sannio',"Sant'Angelo a Cupolo")])
pontecorvo=uno(I,'name','Pontecorvo')
tenda=unary_union([uno(F6,'nom','Tende'),unary_union([make_valid(shape(x['geometry'])) for x in F6 if x['properties']['nom'] in ('La Brigue','Brigue')])])
# vecchia frontiera 1860-1947, tracciata a mano (APPROX): lato ceduto = a est/sud della spezzata
cenis=uno(F73,'nom','Val-Cenis').intersection(Polygon([(7.09,45.232),(7.03,45.255),(6.975,45.263),(6.93,45.262),(6.900,45.262),(6.885,45.243),(6.880,45.224),(6.872,45.19),(6.878,45.156),(6.95,45.11),(7.20,45.15),(7.20,45.235)]))
stretta=uno(F05,'nom','Névache').intersection(Polygon([(6.564,45.114),(6.585,45.097),(6.597,45.077),(6.608,45.058),(6.635,45.045),(6.665,45.031),(6.70,45.0),(6.80,45.0),(6.80,45.14),(6.564,45.14)]))
chaberton=uno(F05,'nom','Montgenèvre').intersection(Polygon([(6.735,44.933),(6.728,44.955),(6.732,44.975),(6.73,45.0),(6.80,45.0),(6.80,44.933)]))
# Stato libero di Fiume: ovest Preluka, est la Fiumara/Recina (APPROX)
fiume=Polygon([(14.352,45.352),(14.362,45.362),(14.385,45.372),(14.415,45.377),(14.445,45.368),(14.458,45.352),(14.450,45.338),(14.4465,45.324),(14.44,45.30),(14.35,45.31)])
ced={'Tenda e Briga':tenda,'Moncenisio':cenis,'Valle Stretta':stretta,'Chaberton':chaberton}
for n,g in ced.items()|{('Benevento',benevento),('Pontecorvo',pontecorvo),('Fiume (poligono, mare incluso)',fiume)}: print(f'{n}: {km2(g):.0f} km2')
alpi=unary_union(list(ced.values()))
# fino al 1945: striscia tra il confine (spostato) della mappa e il confine ISTAT a nord di Briga, altrimenti resta un dito francese
piem=unary_union([make_valid(shape(x['geometry'])) for x in I if x['properties']['reg_name'].startswith(('Piemonte','Liguria'))])
dito=piem.intersection(box(7.40,44.09,7.70,44.22))
# forellini (< 0,3 km2) lasciati dall'incrocio tra comuni e vecchio contorno: tappati
tappi=unary_union([box(x-.006,v-.005,x+.006,v+.005) for x,v in ((7.431,44.13),(7.481,44.133),(7.549,44.147),(7.561,44.151),(7.569,44.153),(7.61,44.15),(6.62,45.121))])
os.makedirs(OUT,exist_ok=True)
for y in range(1850,2030,5):
    z=[]
    if y<1950: z.append(('Kingdom of Sardinia' if y<=1860 else 'Kingdom of Italy',unary_union([alpi,dito,tappi])))
    else: z.append(('France',unary_union([alpi,tappi.intersection(box(6.5,45,6.7,45.2))])))
    if y<=1855: z+= [('Papal States',benevento),('Papal States',pontecorvo)]
    if y==1920: z.append(('Free State of Fiume',fiume))
    if 1925<=y<=1940: z.append(('Kingdom of Italy',fiume))
    json.dump({'type':'FeatureCollection','features':[{'type':'Feature','properties':{'NAME':n},'geometry':mapping(g)} for n,g in z]},open(f'{OUT}/{y}.geojson','w'),ensure_ascii=False)
