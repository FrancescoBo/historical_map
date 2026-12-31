Continuiamo la mappa storica. Parti da GitHub: `git clone --depth 1 https://github.com/FrancescoBo/historical_map.git`. Leggi `documenti/METODO.md` (anche la sezione 9) e `documenti/FONTI_CONFINI.md`. Controlla nella sezione 1 che il Benelux risulti chiuso: se non lo è, fermati e dimmelo.

Italia, Francia, Svizzera, Monaco, Belgio, Paesi Bassi e Lussemburgo 1800–2025 sono chiusi: non toccarli, compreso il confine franco-spagnolo. La prossima area è la **penisola iberica, 1800–2025, in un solo blocco**: Spagna, Portogallo, Andorra e Gibilterra, con Baleari, Canarie, Azzorre, Madera, Ceuta e Melilla. Escluse le altre colonie e il Marocco.

**Cosa fare**
1. Controlla cosa mostra oggi la mappa e trova gli errori.
2. Cerca le fonti. Scarica tu i confini da overpass-api.openhistoricalmap.org.
3. Fammi una breve storia dei confini.
4. Prepara strati, script, punti di controllo, maschera e mini descrizioni. Riusa come modello `strumenti/benelux.py`, `frammenti_benelux.py` e `buchi_benelux.py`.
5. Applica tutto, passa tutti i controlli del METODO (punto 8) anche con i punti delle aree già chiuse, e guarda il risultato nel browser. Se arrivi in fondo senza problemi chiudi tu il blocco, senza passare da Sonnet. Se invece resta lavoro ripetitivo, dammi il pacchetto di zona e un prompt per Sonnet.

**Cosa si sa già** (controllo del 31/12/2026)
- 1800–1845: tutta l'area è grigia. 1850–2025: i confini non cambiano mai, cambiano solo i nomi. Olivenza è spagnola e il Couto Misto risulta spagnolo già nel 1850.
- Relazioni OHM utili: Spagna 2878363 (1798–1801), 2860665 (1801–1802), 2860664 (1802–1899), 2860344 (dal 1977); Portogallo 2878364 (fino al 1801), 2860981 (1801–1815), 2963144 (1825–1832), 2959471 (1832–1834), 2959467 (1834–1910), 2943761 (dal 1997); Couto Misto 2835764 (fino al 1868); Gibilterra 2692855; Navarra 2974112. Verifica date e fonte di ognuna.

**Controlla in particolare** (sono domande, non risposte: conta chi amministra davvero il 31 dicembre)
- 1800: Minorca sotto gli inglesi? Olivenza ancora portoghese?
- 1805 e dopo: Olivenza, guerra del 1801 e rivendicazione portoghese.
- 1810: guerra d'indipendenza spagnola. Zone francesi, Spagna di Giuseppe Bonaparte, governi militari francesi a nord dell'Ebro, Cadice e zone libere, francesi in Portogallo davanti a Torres Vedras. Fronte approssimato, segnato APPROX.
- 1825: truppe francesi in Spagna. Presenza militare o amministrazione?
- 1830: Portogallo di Michele e Terceira liberale.
- 1835 e 1875: zone carliste al 31 dicembre, se c'è una fonte per la linea.
- Couto Misto e trattato di Lisbona del 1864; convenzione del 1926; tratto di Olivenza non demarcato.
- Llívia, Andorra, Gibilterra (circa 7 km²: la mappa ne mostra 3), ampliamento di Ceuta e Melilla dopo il 1860.
- Guerra civile 1936–39: cade fra il 1935 e il 1940, quindi solo nelle descrizioni.
- Confine Spagna–Portogallo: se mette una città nello Stato sbagliato sostituiscilo con OHM, altrimenti lascialo com'è.

**Extra piccolo:** trenta nomi delle aree Italia e Francia (per esempio French Empire, Swiss Confederation) non hanno `GROUP` e `KEYS` nei dati. Aggiungili, senza toccare le linee.

**Consegna leggera** (METODO, sezione 9): solo i file nuovi o cambiati, senza cartelle `nuovi_*`. Se hai chiuso il blocco, uno zip `iberia_pubblica.zip` da caricare su GitHub. Non fare push tu. Dimmi se devo scaricare io dei file.
