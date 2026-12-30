# Prompt F1 per Sonnet — Francia, Svizzera e Monaco, 1800–2025

Allego `mappa_francia_F1.zip`. Leggi prima `documenti/METODO.md` e `documenti/FONTI_CONFINI.md` (le sezioni su Francia, Svizzera e Monaco).

**Obiettivo.** Applicare il blocco Francia, già preparato, a `index.html`, controllarlo e consegnarmi lo zip da pubblicare. Strati, maschera, punti e script sono pronti e già provati: **non riscriverli e non ridisegnare linee**. Non fare push su GitHub.

## 1. Preparazione
Scompatta lo zip in una cartella nuova e conserva una copia di `index.html` come `prima.html`. Servono `shapely` e `numpy`. Alcuni comandi durano 1–3 minuti: lanciali in background e aspetta che finiscano.

## 2. Costruzione
```
python3 strumenti/francia.py prima.html nuovi_francia/
python3 strumenti/mappa.py aggiorna prima.html p1.html nuovi_francia/
python3 strumenti/frammenti_francia.py p1.html p2.html dati/maschera_francia.geojson
```

## 3. Controlli (tutti obbligatori)
| comando | risultato atteso |
|---|---|
| `python3 strumenti/mappa.py punti p2.html dati/punti_francia.csv` | punti 2984, errori 0 |
| `python3 strumenti/mappa.py punti p2.html dati/punti_blocco1.csv` | punti 1035, errori 0 |
| `python3 strumenti/mappa.py punti p2.html dati/punti_blocco2.csv` | punti 392, errori 0 |
| `python3 strumenti/mappa.py anelli p2.html` | bordi non chiusi 0 |
| `python3 strumenti/mappa.py confronta prima.html p2.html dati/maschera_francia.geojson` | differenze fuori maschera 0 |
| `python3 strumenti/buchi_francia.py p2.html dati/maschera_francia.geojson` | buco più grande 2,8 km² (soglia 5) |

Se un risultato è diverso, rileggi il comando e riprova **una volta**. Se resta diverso, fermati e dimmi quale numero non torna. Non cambiare i punti per farli passare.

## 4. Mini descrizioni
In `dati/schede_francia.json` ci sono 40 schede.
1. Otto hanno `testo_verificato: false`: `fr-1820`, `fr-1830`, `fr-1850`, `fr-1855`, `fr-1920`, `fr-1945`, `al-1940`, `fricktal`. Apri la voce inglese di Wikipedia indicata in `wiki` (o un'altra fonte secondaria) e controlla ogni data. Se è giusta metti `true` e cancella `da_verificare`. Se è sbagliata correggila. Se non trovi la fonte lascia `false`: la scheda uscirà senza spunta.
2. Se la pagina è raggiungibile, controlla che i titoli `wiki` di tutte le schede esistano. Correggi solo quelli inesistenti.
3. Quando tutti i controlli del punto 3 sono passati, metti `confine_verificato: true` a tutte le schede.
4. Applica:
```
python3 strumenti/schede.py p2.html finale.html dati/schede_francia.json 3
```
Non rilanciare `schede_italia.json` dopo questo passo: rimetterebbe le vecchie schede francesi. Con tutte le schede a posto deve uscire «spunta verde 147 – senza spunta 0».

## 5. Controllo a occhio
Apri `finale.html` in un browser (Leaflet da internet o da npm) e usa «Color all states». Fai uno screenshot per 1800, 1805, 1810, 1815, 1820, 1860, 1870, 1900, 1915, 1940 e 2025. Verifica che:
- non ci siano linee diagonali, buchi o errori in console;
- 1800–1845: Francia e Svizzera siano colorate; Belgio, Germania e Spagna restino grigie;
- 1805: si vedano Vallese e Neuchâtel separati dalla Svizzera;
- 1900: Colmar e Mulhouse siano tedesche, Belfort francese;
- 1940: ci siano la zona occupata, la zona di Vichy e la piccola zona italiana sulle Alpi;
- cliccando sulla Francia nel 1865 e sulla Svizzera nel 1805 la scheda mostri la spunta verde piena.

## 6. Chiusura
- `finale.html` diventa `index.html`. Togli `prima.html`, `p1.html` e `p2.html`.
- In `FONTI_CONFINI.md`, sezione 1: cambia la riga Francia in «chiuso il <data>» con i risultati dei controlli. Aggiungi le fonti aperte al punto 4. I limiti nuovi vanno in «Aperto»: non correggerli.
- Aggiorna la data e l'area in `LEGGIMI.txt`.
- Consegnami `mappa_francia_F1_finale.zip`, tre screenshot (1800, 1900, 1940) e un riepilogo di massimo 10 righe: risultati dei controlli, schede corrette, cosa resta aperto.
