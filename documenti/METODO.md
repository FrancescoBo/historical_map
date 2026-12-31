# METODO — come aggiorniamo la mappa storica

Da leggere **prima** di toccare la mappa, sia per una persona sia per un modello (Sonnet, Opus). Valido dal 30/12/2026.

## 1. Il principio
Si lavora su **un'area piccola, per molti anni insieme**, così una buona fonte serve per più mappe. Un'area = al massimo due blocchi di anni. Un blocco = un prompt per costruire, un controllo, al massimo un prompt per chiudere.

## 2. Regole
1. Ogni mappa fotografa il **31 dicembre** dell'anno (passo 5, 1800–2025).
2. Conta **chi amministra davvero** il territorio quel giorno. Un trattato firmato ma non ancora applicato non sposta il confine. I casi dubbi vanno nel nome tra parentesi, es. `Venetia (French occupation)`.
3. Il **valore atteso viene dalle fonti, mai dalla mappa**. Prima si scrivono i punti di controllo, poi si costruisce.
4. Mai usare un confine di oggi (regione, provincia) al posto di quello dell'epoca senza averlo confrontato con una fonte: è l'errore più frequente trovato finora.
5. Coste e confini esterni che non cambiano restano **quelli già presenti nella mappa**. Le nuove fonti danno solo le linee che mancano. Eccezione: un confine terrestre che mette una città nello Stato sbagliato si sostituisce con la fonte (fatto per Benelux–Germania).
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
| `dati/*_benelux.*` | strati, maschera, area, punti e schede di Belgio, Paesi Bassi e Lussemburgo |
| `strumenti/benelux.py`, `frammenti_benelux.py`, `buchi_benelux.py` | costruzione e controlli del blocco Benelux |
| `dati/*_iberia.*` | strati, maschera, area, punti e schede di Spagna, Portogallo, Andorra e Gibilterra |
| `strumenti/iberia.py`, `frammenti_iberia.py`, `buchi_iberia.py` | costruzione e controlli del blocco Iberia |
| `dati/*_marocco.*` | strati, maschera, area, punti e schede di Marocco e Sahara Occidentale |
| `strumenti/marocco.py`, `frammenti_marocco.py`, `buchi_marocco.py` | costruzione e controlli del blocco Marocco |
| `dati/*_senegambia.*` | strati, maschera, area, punti e schede di Mauritania, Senegal e Gambia |
| `strumenti/senegambia.py`, `frammenti_senegambia.py`, `buchi_senegambia.py` | costruzione e controlli del blocco Senegambia |
| `strumenti/mappa.py` | legge e riscrive i dati dentro `index.html` |
| `strumenti/ritocchi_italia.py`, `ritocchi_tabella.py`, `dati/punti_ritocchi.csv` | correzioni a zone chiuse e loro punti di controllo |
| `strumenti/coste.py`, `dati/isole.geojson` | costa unica, isole aggiunte, macchioline (vedi «Costa») |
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
In `aggiorna`, dentro un file le zone successive sovrascrivono le precedenti. Il mare resta mare. Dal 30/12/2026 `aggiorna` non ridisegna più le celle che la zona nuova tocca soltanto sul bordo: così un blocco già chiuso confinante resta identico.

Dal 31/12/2026 conviene aggiungere `fermo` in fondo ad `aggiorna`: `python3 strumenti/mappa.py aggiorna index.html nuovo.html nuovi/ fermo`. I vecchi confini, per esempio quelli di un blocco chiuso, non vengono riagganciati alla griglia. Senza `fermo` il comando funziona come prima.

Nei territori occupati `KEYS` contiene chi controlla e non lo Stato occupato: altrimenti la pagina può colorarli con il colore sbagliato.

Se due aree chiuse si toccano, le linee interne nuove devono finire su un vertice già esistente del confine: altrimenti l'arrotondamento sposta il vicino di una maglia, e `confronta` non lo vede perché è dentro la maschera. Vedi `aggancia` e `pulisci` in `marocco.py`.

Con molti Stati piccoli conviene il metodo di `senegambia.py`: tutte le linee degli strati si intersecano una volta sola e ogni anno assegna le facce che ne escono. Non nascono schegge fra un anno e l'altro, e lo script avvisa se una linea non si è chiusa. Se servono isole nuove, `coste.py isole` va lanciato **prima** dello script della zona.

I nomi nuovi devono avere anche `GROUP` e `KEYS` nei dati (e `SUBJECTO`, `CONTESTED` se occupati o dipendenti), altrimenti la pagina non li colora con il loro Stato: vedi la fine di `frammenti_benelux.py`.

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

## 10. Passaggi leggeri fra le chat (dal 31/12/2026)
Il punto di partenza è **sempre GitHub**, non uno zip: `git clone --depth 1 https://github.com/FrancescoBo/historical_map.git`.
- **Chi prepara (Opus)** consegna solo il pacchetto della zona: i file nuovi o cambiati in `dati/`, `strumenti/`, `documenti/` e il prompt. Mai `index.html` non modificato, mai i file delle altre zone.
- **Chi applica (Sonnet)** clona GitHub, ci copia sopra il pacchetto, costruisce, controlla. Consegna solo i file da caricare: `index.html` finale e i file della zona.
- Le cartelle `nuovi_<area>/` si rigenerano in un minuto con lo script della zona: non si consegnano e non si caricano.
- In `dati/` coordinate a 4 decimali al massimo. Pacchetto di zona sotto 2 MB compressi; `index.html` pesa a parte circa 3,3 MB.
- Prima di iniziare, controllare che GitHub contenga l'ultimo blocco chiuso (sezione 1 di `FONTI_CONFINI.md`). Se non c'è, fermarsi e dirlo.
- Il nome di ciò che si consegna dice chi l'ha fatto: `<zona>_preparato.zip` (Opus) e `<zona>_pubblica.zip` (Sonnet).
- Se la zona è semplice, chi prepara può anche applicare e chiudere, senza secondo passaggio.

## Costa: una sola linea (dal 31/12/2026)
**Regola.** La linea di costa è una sola in tutto il mondo e in tutti gli anni: gli archi dei dati che hanno il mare da un lato (`L` o `R` = -1). La pagina disegna quella (`buildLand`), non una costa esterna. Il colore di uno Stato finisce dove finisce la terra nei dati.

**Perché.** Fino al 31/12/2026 la pagina usava la costa di Natural Earth 1:50m, diversa da quella dei dati (ricavata dalla 1:10m), e allargava ogni colore di 20 km per coprire lo scarto. Vicino al mare la stessa fascia finiva sotto più Stati (es. Liguria 1815). Quell'allargamento è stato tolto: **non va rimesso**, e non va caricata una seconda costa.

**Per ogni zona nuova**
1. Le linee degli strati (OHM, ISTAT, disegni a mano) devono **uscire in mare** di qualche km oltre la costa, non fermarsi vicino alla riva: `aggiorna` colora solo la terra («il mare resta mare»), quindi il taglio lo fa la costa dei dati. Mai copiare la costa della fonte.
2. Cercare le isole assenti: `python3 strumenti/coste.py mancanti index.html dati/maschera_<area>.geojson`. Aggiungere quelle utili a `dati/isole.geojson` con nome e punto di riferimento (`rif_lon`, `rif_lat`): l'isola prende, anno per anno, lo Stato di quel punto. Il riferimento **non è sempre la terra più vicina**: Ponza segue Ischia (Napoli), non il Lazio; Capraia era genovese, non toscana. Se nessun punto va bene per tutti gli anni, si corregge poi con `aggiorna`.
3. Dopo `aggiorna` e lo script `frammenti_<area>.py`:
```
python3 strumenti/coste.py isole    p2.html p3.html dati/isole.geojson
python3 strumenti/coste.py macchie  p3.html p4.html dati/maschera_*.geojson
python3 strumenti/coste.py verifica p4.html dati/maschera_*.geojson     # isole mancanti 0, macchie 0
```
4. Mettere fra i punti di controllo almeno un punto a meno di 2 km dal mare per ogni Stato costiero e uno per ogni isola o arcipelago importante.
5. Guardare la costa nel browser a zoom 8–9 con «Color all states», in un anno con molti Stati piccoli.

Un blocco è chiuso solo se anche `coste.py verifica` dà 0 e 0. Le isole fuori dalle zone chiuse che mancano nei dati (circa 1.800 sopra 1 km², quasi tutte in arcipelaghi lontani) si aggiungono quando si lavora la loro zona.

## Zone chiuse: gli errori si correggono
«Chiuso» vuol dire controllato, non intoccabile. Se emerge un errore certo, si corregge con uno script piccolo e una maschera propria, si aggiungono punti in `dati/punti_ritocchi.csv` e si scrive in FONTI_CONFINI (sezioni 3 e 4). `punti_ritocchi.csv` va passato a ogni blocco come gli altri. Controllo utile: cercare le **enclavi**, cioè pezzi di uno Stato circondati da un solo altro Stato, e verificare che siano vere.
