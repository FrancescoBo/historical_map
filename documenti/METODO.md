# METODO — come aggiorniamo la mappa storica

Da leggere **prima** di toccare la mappa, sia per una persona sia per un modello (Sonnet, Opus). Valido dal 30/12/2026.

## 1. Il principio
Si lavora su **un'area piccola, per molti anni insieme**, così una buona fonte serve per più mappe. Un'area = al massimo due blocchi di anni. Un blocco = un prompt per costruire, un controllo, al massimo un prompt per chiudere.

## 2. Regole
1. Ogni mappa fotografa il **31 dicembre** dell'anno (passo 5, 1800–2025).
2. Conta **chi amministra davvero** il territorio quel giorno. Un trattato firmato ma non ancora applicato non sposta il confine. I casi dubbi vanno nel nome tra parentesi, es. `Venetia (French occupation)`.
3. Il **valore atteso viene dalle fonti, mai dalla mappa**. Prima si scrivono i punti di controllo, poi si costruisce.
4. Mai usare un confine di oggi (regione, provincia) al posto di quello dell'epoca senza averlo confrontato con una fonte: è l'errore più frequente trovato finora.
5. Coste e confini esterni che non cambiano restano **quelli già presenti nella mappa**. Le nuove fonti danno solo le linee che mancano.
6. Fuori dalla maschera dell'area di lavoro non cambia **niente**.
7. Se una fonte manca, si scrive «APPROX» in FONTI_CONFINI.md. Non si inventa.
8. La griglia è di 0,004° (circa 400 m). Sotto i 5 km² circa un territorio non si disegna: va in «Aperto».
9. Niente correzioni fuori programma: quello che emerge va in «Aperto».

## 3. Gerarchia delle fonti
1. Dati geografici ufficiali (ISTAT, istituti cartografici)
2. Testo dei trattati
3. Dataset storici aperti (OpenHistoricalMap) — controllare data, fonte e licenza dell'oggetto
4. Atlanti e carte d'epoca
5. Wikipedia e WorldStatesmen — per date e orientamento, non per tracciare linee

Due fonti che si contraddicono: vince la più alta in elenco, e la differenza si annota.

## 4. Spunta verde
| segno | significato |
|---|---|
| ✓ blu | testo controllato con il metodo precedente |
| ✓ verde pieno | territorio **e** testo rivisti con questo metodo |
| ✓ verde contornato | rivisto solo il confine con l'area di lavoro (es. Austria, Francia) |
| nessuna | da rivedere |

La spunta verde la mette solo `schede.py`, e solo se nella scheda `testo_verificato` e `confine_verificato` sono entrambi `true`. Non si mette a mano.

## 5. Mini descrizioni
In inglese, come il sito. Tre righe: periodo · `Before:` · `Change:` (con `Future:` se serve). Frasi brevi, una o due date esatte, link alla voce inglese di Wikipedia. Una scheda per nome e per gruppo di anni, in `dati/schede_<area>.json`. Testi propri, non copiati.

## 6. File
| file | a cosa serve |
|---|---|
| `index.html` | la mappa pubblicata, con i dati incorporati |
| `documenti/METODO.md` | questo file |
| `documenti/FONTI_CONFINI.md` | fonti, passaggi di stato, stato dei lavori, «Aperto» |
| `dati/schede_italia.json` | mini descrizioni |
| `dati/punti_blocco*.csv` | punti di controllo: anno, coordinate, Stato atteso |
| `dati/maschera_italia.geojson` | area di lavoro |
| `dati/istat_*.geojson`, `circondari_stati.csv` | livelli ricavati dall'ISTAT |
| `dati/*_francia.*` | strati, maschera, punti e schede di Francia, Svizzera e Monaco |
| `strumenti/francia.py`, `frammenti_francia.py`, `buchi_francia.py` | costruzione e controlli del blocco Francia |
| `strumenti/mappa.py` | legge e riscrive i dati dentro `index.html` |
| `strumenti/schede.py` | inserisce schede e spunte |

Serve Python con `shapely`, `numpy` (e `pyshp`, `pyproj` solo per gli shapefile).

## 7. Procedura
```
python3 strumenti/mappa.py info index.html
# 1. scrivere i punti di controllo dalle fonti
# 2. preparare nuovi/<anno>.geojson: solo le zone da cambiare, properties.NAME = nome dello Stato
python3 strumenti/mappa.py aggiorna index.html nuovo.html nuovi/
python3 strumenti/mappa.py punti nuovo.html dati/punti_blocco1.csv                     # errori 0
python3 strumenti/mappa.py confronta index.html nuovo.html dati/maschera_italia.geojson # differenze 0
python3 strumenti/mappa.py anelli nuovo.html                                              # bordi non chiusi 0
# 3. mettere confine_verificato: true alle schede controllate
python3 strumenti/schede.py nuovo.html finale.html dati/schede_italia.json 1
```
In `aggiorna`, dentro un file le zone successive sovrascrivono le precedenti. Il mare resta mare.

## 8. Un blocco è chiuso quando
- `punti`: errori 0
- `anelli`: bordi non chiusi 0 (altrimenti la pagina disegna linee diagonali)
- `confronta`: differenze fuori maschera 0
- nessun buco: in ogni anno del blocco l'Italia di oggi è tutta assegnata
- la pagina vera, guardata in uno screenshot per ogni anno rivisto, non ha linee strane; si apre senza errori e la scheda mostra la spunta giusta
- FONTI_CONFINI.md aggiornato

Un criterio che fallisce ha **un solo** tentativo di correzione. Poi si scrive il limite e ci si ferma.

## 9. Pubblicazione
Il caricamento su GitHub lo fa Francesco. Nessun modello fa push.
