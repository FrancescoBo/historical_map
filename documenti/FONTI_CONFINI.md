# FONTI DEI CONFINI E DEI PASSAGGI DI STATO

Registro unico, a partire dal 30/12/2026. Ogni confine nuovo o corretto deve avere qui una riga. Regole in `METODO.md`.

## 1. Stato dei lavori
| area | blocco | anni | stato |
|---|---|---|---|
| Italia | 1 | 1850–2025 | **chiuso il 30/12/2026** (punti 0 errori, fuori maschera 0, nessun buco ≥5 km²); Benevento, Pontecorvo, Tenda e Briga, Moncenisio, Valle Stretta, Chaberton e Fiume in APPROX; limiti noti in «Aperto» |
| Italia | 2 | 1800–1845 | **chiuso il 30/12/2026**: punti 0 errori su 392, fuori maschera 0, bordi non chiusi 0; linee napoleoniche APPROX |
| Francia, Svizzera, Monaco | unico (3) | 1800–2025 | **chiuso il 30/12/2026**: punti 0 errori (2984; blocco 1: 1035; blocco 2: 392), bordi non chiusi 0, fuori maschera 0, buco più grande 2,8 km²; 147 schede-anno con spunta verde, 0 senza |
| Belgio, Paesi Bassi, Lussemburgo | unico (4) | 1800–2025 | **chiuso il 31/12/2026**: punti 0 errori (Benelux 5022; Francia 2984; blocco 1: 1035; blocco 2: 392), bordi non chiusi 0, fuori maschera 0, buco più grande 0,3 km²; 132 schede-anno con spunta verde, 0 senza |
| Spagna, Portogallo, Andorra, Gibilterra | unico (5) | 1800–2025 | **chiuso il 31/12/2026**: punti 0 errori (Iberia 9281; Benelux 5022; Francia 2984; blocco 1: 1035; blocco 2: 392), bordi non chiusi 0, fuori maschera 0, buco più grande 0,3 km²; 204 schede-anno con spunta verde, 0 senza |
| Marocco, Sahara Occidentale | unico (6) | 1800–2025 | **chiuso il 31/12/2026**: punti 0 errori (Marocco 4353; Iberia 9281; Benelux 5022; Francia 2984; blocco 1: 1035; blocco 2: 392), bordi non chiusi 0, fuori maschera 0, buchi 0; Spagna, Algeria e Mauritania identiche; 164 schede-anno con spunta verde, 0 senza; molte linee del 1910–1930 e 1975–1985 APPROX |
| Mauritania, Senegal, Gambia | unico (7) | 1800–2025 | **chiuso il 31/12/2026**: punti 0 errori (Senegambia 3854; Marocco 4353; Iberia 9281; Benelux 5022; Francia 2984; blocco 1: 1035; blocco 2: 392; ritocchi 493), bordi non chiusi 0, fuori maschera 0, buchi 0; Mali, Guinea, Guinea-Bissau, Algeria e Sahara Occidentale identici (salvo pezzetti sotto 8 km² con nomi vecchi, vedi «Errori corretti»); 608 schede-anno con spunta verde; quasi tutte le linee interne 1800–1900 APPROX |

Area di lavoro Francia: Francia europea, Svizzera e Monaco di oggi (`dati/maschera_francia.geojson`). I dipartimenti francesi del 1800–1810 in Belgio, Renania e Olanda restano grigi: si faranno con quelle aree.

Area di lavoro Benelux: territorio europeo di Belgio, Paesi Bassi e Lussemburgo, più Elten e il Selfkant (1949–1963) e le strisce sul confine tedesco che la mappa dava allo Stato sbagliato (`dati/maschera_benelux.geojson`). La Germania del 1800–1845 resta grigia.

Area di lavoro Iberia: Spagna, Portogallo, Andorra e Gibilterra, con Baleari, Canarie, Azzorre, Madera, Ceuta e Melilla (`dati/maschera_iberia.geojson`). Escluse le altre colonie e il Marocco, grigio nel 1800–1845. Il confine con la Francia è quello del blocco 3.

Area di lavoro Marocco: Marocco di oggi e Sahara Occidentale, con Ifni, Tarfaya, Rif e Tangeri (`dati/maschera_marocco.geojson`). Escluse Algeria e Mauritania (grigie nel 1800–1845), Ceuta, Melilla, isole spagnole e Canarie.

Area di lavoro Senegambia: Mauritania, Senegal e Gambia di oggi, con Gorée, l'isola James, Tidra e Arguin (`dati/maschera_senegambia.geojson`). Escluse Mali, Guinea, Guinea-Bissau (grigie nel 1800–1845) e Algeria. Il confine con il Sahara Occidentale è quello del blocco 6.

Area di lavoro Italia: Italia di oggi più Savoia, Nizza, Briga, Tenda, Moncenisio, Istria, Fiume e Zara.

## 2. Fonti
«Letta»: **sì** = pagina o dati aperti; **estratto** = visto solo il passaggio nei risultati di ricerca; **no** = da leggere.

| ID | fonte | serve per | letta | link |
|---|---|---|---|---|
| IST-1861 | ISTAT, confini storici, censimento 1861 (circondari, province) | linee preunitarie, 1850–1865 | sì | https://www.istat.it/notizia/confini-statistico-amministrativi-analisi-storica/ |
| IST-1871 | ISTAT, censimento 1871 | Veneto e Mantova (1866), provincia di Roma (1870) | sì | come sopra |
| IST-1921 | ISTAT, censimento 1921 | acquisti 1919–20 dentro l'Italia di oggi | sì | come sopra |
| IST-1931, IST-1951 | ISTAT, censimenti 1931, 1936, 1951 | verifica | sì | come sopra |
| T-1844 | Trattato di Firenze, 28/11/1844 (applicato nel 1847) | Lucca, Pontremoli, Guastalla, Fivizzano | estratto | https://en.wikipedia.org/wiki/Treaty_of_Florence_(1844) |
| T-1859 | Pace di Zurigo, 10/11/1859, testo | linea Garda–Mincio–Le Grazie–Scorzarolo–Po–Luzzara | estratto | https://it.wikisource.org/wiki/Pace_di_Zurigo_-_10_novembre_1859 |
| T-1860 | Trattato di Torino, 24/3/1860 | Savoia e Nizza | sì | https://en.wikipedia.org/wiki/Treaty_of_Turin_(1860) |
| T-1866 | Pace di Vienna, firmata il 3/10/1866 | Veneto e Mantova | estratto | https://it.wikisource.org/wiki/Pace_di_Vienna_-_3_ottobre_1866 |
| T-1919 | Saint-Germain, 10/9/1919 | Trentino-Alto Adige, Val Canale | estratto | https://www.toscananovecento.it/wp-content/uploads/2018/02/appendice_1_cronologia.pdf |
| T-1920 | Rapallo, 12/11/1920, testo | Istria, Zara, Cherso, Lussino, Fiume libera | sì | https://mjp.univ-perp.fr/traites/1920rapallo.htm |
| T-1924 | Roma, 27/1/1924 | Fiume all'Italia | estratto | https://en.wikipedia.org/wiki/Treaty_of_Rome_(1924) |
| T-1947 | Parigi, 10/2/1947 | tutti i confini del 1947 | estratto | https://treaties.fcdo.gov.uk/data/Library2/pdf/1948-TS0050.pdf |
| WP-1947 | Wikipedia, trattato di Parigi | sintesi, Memorandum 1954, Osimo | sì | https://en.wikipedia.org/wiki/Treaty_of_Paris_between_Italy_and_the_Allied_Powers |
| FRUS-TENDA | Foreign Relations of the US 1946, commissione a Tenda e Briga | Tenda e Briga ancora italiane dopo la guerra | sì | https://history.state.gov/historicaldocuments/frus1946v02/d127 |
| CD06-TENDA | Dipartimento Alpes-Maritimes, studio su Tenda e Briga | perché restarono italiane nel 1860 | sì | https://cds.departement06.fr/documents/Import/decouvrir-les-am/rr190-gastaud.pdf |
| WS-ITA | WorldStatesmen, Stati italiani P–V | date di annessioni e restaurazioni 1796–1870 | sì, in gran parte | https://www.worldstatesmen.org/Italy_states2.htm |
| WP-UNITA | Wikipedia, Unità d'Italia | date 1859–1870 | sì | https://en.wikipedia.org/wiki/Risorgimento |
| WP-FIUME | Wikipedia, Free State of Fiume | 1920–1924 | sì | https://en.wikipedia.org/wiki/Free_State_of_Fiume |
| WP-SUBALP | Wikipedia, Subalpine Republic | Piemonte 1800–1802 | estratto | https://en.wikipedia.org/wiki/Subalpine_Republic |
| ASNO-SESIA | Archivio di Stato di Novara, Dipartimento dell'Agogna | confine sulla Sesia dal 7/9/1800 | estratto | https://inventari-san.cultura.gov.it/inventari/2203/pdf |
| DSS-CISALP | Dizionario storico della Svizzera | Repubblica Cisalpina 1797–1802 | estratto | https://hls-dhs-dss.ch/it/articles/006621/2019-12-12/ |
| WP-REGNONAP | Wikipedia, Kingdom of Italy (Napoleonic) | 1805–1814 | estratto | https://en.wikipedia.org/wiki/Kingdom_of_Italy_(Napoleonic) |
| WP-ALTOADIGE | Wikipedia, Department of Alto Adige | divisione del Tirolo, 1810 | estratto | https://en.wikipedia.org/wiki/Department_of_Alto_Adige |
| WP-ETRURIA | Wikipedia, Kingdom of Etruria | 1801–1807 | estratto | https://en.wikipedia.org/wiki/Kingdom_of_Etruria |
| WP-NAPOLI-NAP | Wikipedia, Kingdom of Naples (Napoleonic) | 1806–1815 | estratto | https://en.wikipedia.org/wiki/Kingdom_of_Naples_(Napoleonic) |
| WP-2SIC | Wikipedia, Two Sicilies | 1816–1861 | sì | https://en.wikipedia.org/wiki/Kingdom_of_the_Two_Sicilies |
| WP-LUCCAPIO | Wikipedia, Lucca and Piombino | 1805–1814 | estratto | https://en.wikipedia.org/wiki/Principality_of_Lucca_and_Piombino |
| WP-LUCCA | Wikipedia, Duchy of Lucca | 1815–1847 | estratto | https://en.wikipedia.org/wiki/Duchy_of_Lucca |
| WP-MASSA | Wikipedia, Massa and Carrara | 1806, 1829 | estratto | https://en.wikipedia.org/wiki/Duchy_of_Massa_and_Carrara |
| WP-MODENA | Wikipedia, Modena and Reggio | 1814–1859 | sì | https://en.wikipedia.org/wiki/Duchy_of_Modena_and_Reggio |
| WP-PARMA | Wikipedia, Parma and Piacenza | 1800–1802 | estratto | https://en.wikipedia.org/wiki/Duchy_of_Parma_and_Piacenza |
| WP-BENEVENTO | Wikipedia, Benevento (Napoleonic) | 1806–1815 | estratto | https://en.wikipedia.org/wiki/Principality_of_Benevento_(Napoleonic) |
| WP-LISTA | Wikipedia, List of historical states of Italy | quadro generale | estratto | https://en.wikipedia.org/wiki/List_of_historical_states_of_Italy |
| OHM | OpenHistoricalMap, API Overpass (CC0): admin_level 2 con end_date 1800–1949, poi geometria completa per id | linee napoleoniche 1800–1810 | sì | https://overpass-api.openhistoricalmap.org/api/interpreter |
| FN-1812 | Fondation Napoléon, carta dei 134 dipartimenti nel 1812 | dipartimenti 1810 | **no** | https://www.napoleon.org/histoire-des-2-empires/cartes/carte-des-134-departements-francais-en-1812/ |
| ASIRN | Atlante storico dell'Italia rivoluzionaria e napoleonica, École française de Rome, 2013 | riferimento 1796–1815 | **no** (volume) | — |
| WP-LIGURE | Wikipedia, Ligurian Republic | 1797–giugno 1805 | sì | https://en.wikipedia.org/wiki/Ligurian_Republic |
| WP-NIZZA | Wikipedia, County of Nice | annessione 31/1/1793 | sì | https://en.wikipedia.org/wiki/County_of_Nice |
| WP-MONTBLANC | Wikipedia, Mont-Blanc (department) | annessione della Savoia 27/11/1792 | sì | https://en.wikipedia.org/wiki/Mont-Blanc_(department) |
| WP-TOSCANA | Wikipedia, Grand Duchy of Tuscany | 1801, 1815, 1847 | sì | https://en.wikipedia.org/wiki/Grand_Duchy_of_Tuscany |
| TESI-EMPOLI | W. Ruggeri, tesi sulla Mairie di Empoli | ritorno dei francesi in Toscana, ottobre 1800 | estratto | https://www.dellastoriadempoli.it |
| CRON-ELBA | Cronologia dell'Elba | Portoferraio ancora toscana a fine 1800 | estratto | https://www.centotredicesimo.org/wp-content/uploads/2015/02/cronologia_elba.pdf |
| UNITS-TRIESTE | Tesi di dottorato, Univ. Trieste (openstarts); destini-imperiali.com; guida degli Archivi di Stato | Trieste francese dal 19/11/1805 al 4/3/1806 | estratto | https://www.openstarts.units.it |
| UNITS-ISTRIA | G. de Totto (openstarts) | francesi in Istria dal 26/11/1805 | estratto | https://www.openstarts.units.it |
| RS-FVG | Regione Storia FVG, Ottocento | Gorizia, Trieste 1805–06 | estratto | https://www.regionestoriafvg.eu/tematiche/tema/273/Ottocento |
| WP-INSORG | it.wikipedia, Insorgenza tirolese | francesi a Trento 22/11/1805, poi bavaresi | estratto | https://it.wikipedia.org/wiki/Insorgenza_tirolese |
| BCT-TRENTO | Biblioteca comunale di Trento, archivio storico | possesso bavarese, inizio 1806 | estratto | https://archiviostorico.bibcom.trento.it/creators/167 |
| WP-TIROLO | Wikipedia, County of Tyrol | 1803, 1805–1814 | estratto | https://en.wikipedia.org/wiki/County_of_Tyrol |
| WP-STIROLO | Wikipedia, History of South Tyrol | trattato di Parigi 28/2/1810 | estratto | https://en.wikipedia.org/wiki/History_of_South_Tyrol |
| WP-ILLIRIA | Wikipedia, Illyrian Provinces | Schönbrunn 14/10/1809 | sì | https://en.wikipedia.org/wiki/Illyrian_Provinces |
| WP-TARO | Wikipedia, Taro (department) | Parma annessa nel 1808 | estratto | https://en.wikipedia.org/wiki/Taro_(department) |
| WP-PARMA-FERD | Wikipedia, Ferdinand I, Duke of Parma | morte del duca 9/10/1802 | estratto | https://en.wikipedia.org/wiki/Ferdinand_I,_Duke_of_Parma |
| WP-LUCCAREP | Wikipedia, Republic of Lucca | occupazioni 1799–1800 | estratto | https://en.wikipedia.org/wiki/Republic_of_Lucca |
| WP-PIOMBINO | Wikipedia, Principality of Piombino | 1801, 1805, 1815 | estratto | https://en.wikipedia.org/wiki/Principality_of_Piombino |
| SAN-MARCHE | Inventari SAN (ASAn 676, ASMc 869) | decreto 20/4/1808: Metauro, Musone, Tronto | estratto | https://inventari-san.cultura.gov.it |
| GEN-UMBRIA | Genealogy Umbria, Gubbio | Gubbio nel Metauro, non nel Trasimeno | estratto | https://genealogy-umbria.github.io/muni_pages/gubbio.html |
| WS-MASSA-1806 | fr.wikisource, Statut impérial 30/3/1806 | Massa, Carrara, Garfagnana a Lucca e Piombino | estratto | https://fr.wikisource.org |
| MAPPA-2025 | contorno già presente nella mappa | coste, San Marino, confini attuali | sì | `index.html` |
| MORGAN-1945 | Linea Morgan: accordo di Belgrado (9/6/1945), Duino (20/6/1945) | scheda Zona A | estratto | https://en.wikipedia.org/wiki/Morgan_Line ; https://history.state.gov/historicaldocuments/frus1945v04/d1107 |
| FRUS-AREE | Promemoria francese, 1946: San Bernardo 3 km², Moncenisio 80, Thabor–Chaberton 61, Tenda e Briga 580 | controllo delle superfici | sì | https://history.state.gov/historicaldocuments/frus1946v02/d7 |
| T-1947-SINTESI | Parigi 1947, art. 2 (gli allegati con i tracciati non sono stati letti) | descrizione dei territori ceduti | estratto | https://mjp.univ-perp.fr/traites/1947italie.htm |
| COMUNI-FR | Comuni di oggi, dipartimenti 06, 73 e 05 (france-geojson) | geometrie APPROX sul confine francese | sì | https://github.com/gregoiredavid/france-geojson |
| COMUNI-IT | Comuni italiani di oggi (openpolis) | Benevento, Pontecorvo | sì | https://github.com/openpolis/geojson-italy |
| LUNI-IT | it.wikipedia «Trattato di Firenze» e «Provincia di Lunigiana»; Atlante storico della Toscana | comuni passati a Parma e a Modena | estratto | https://ast.sns.it/view/md/5 |
| SM-1862 | Convenzione Italia–San Marino, 22/3/1862 | scheda San Marino | estratto | https://en.wikipedia.org/wiki/Italy%E2%80%93San_Marino_relations |
| NE | Natural Earth: costa e isole 1:10m nei dati; fiumi e laghi scaricati dalla pagina | costa, isole, disegno | sì | https://github.com/nvkelso/natural-earth-vector |

### Fonti di Francia, Svizzera e Monaco
| ID | fonte | serve per | letta | link |
|---|---|---|---|---|
| OHM (relazioni) | 2852249, 2747012, 2852042, 2747011, 2852090 (Svizzera); 2748491 (Neuchâtel); 2956014 (Vallese); 2690945 (Alsazia-Lorena); 2913644, 2742091 (Francia) | linee interne 1800–1915 | sì | https://overpass-api.openhistoricalmap.org/api/interpreter |
| COMUNI-CH | Comuni svizzeri 2014 (pacchetto npm swiss-maps) | Tarasp, Birseck | sì | https://www.npmjs.com/package/swiss-maps |
| T-1814-15 | Parigi, 30/5/1814 e 20/11/1815 | ritorno ai confini del 1790 circa | estratto | https://mjp.univ-perp.fr/traites/1815paris.htm |
| T-1816-GE | Torino, 16/3/1816 | comuni savoiardi a Ginevra | estratto | https://silgeneve.ch/legis/data/rsg_a1_07.htm |
| DSS-COMMUNES | Dizionario storico della Svizzera (DSS), Communes réunies | 49,3 km² dal Gex, 108,8 km² dalla Savoia | estratto | https://hls-dhs-dss.ch/fr/articles/030186/ |
| T-1862-DAPPES | Trattato dell'8/12/1862 | valle di Dappes | estratto | https://justement.ch/fr/doc/act/ch/0_132_349_24 |
| DSS-DAPPES | DSS, Vallée des Dappes | alla Francia nel 1805, vodese dal 1814, 700 ettari | sì | https://hls-dhs-dss.ch/fr/articles/007047 |
| DSS-MONTTERRIBLE | DSS, Mont-Terrible e Haut-Rhin | vescovado di Basilea francese, 1793–1814 | estratto | https://hls-dhs-dss.ch/fr/articles/008642/2018-03-15/ |
| DSS-BIRSECK | DSS, Birseck | francese fino al 1814 (OHM mette Arlesheim in Svizzera: corretto) | estratto | https://hls-dhs-dss.ch/fr/articles/007560/2004-08-10/ |
| DSS-FRICKTAL | DSS, Fricktal; archivio cantonale di Argovia | 1797–1803 | sì (voce DSS) | https://hls-dhs-dss.ch/de/articles/008297/2006-11-09/ |
| DSS-TARASP | DSS, Tarasp | austriaca fino al 1803 | estratto | https://hls-dhs-dss.ch/de/articles/001524/2017-07-12/ |
| DSS-SIMPLON | DSS, Simplon | annessione del Vallese, 12–14/11/1810 | estratto | https://hls-dhs-dss.ch/fr/articles/008643/2011-05-16/ |
| DSS-TICINO | DSS, Mediazione | truppe italiane in Ticino, 31/10/1810–7/11/1813 | estratto | https://hls-dhs-dss.ch/it/articles/009798/ |
| DSS-NEUCHATEL | DSS, Neuchâtel e Affaire de Neuchâtel | Prussia fino al 1806, Berthier 1806–1814, crisi del 1856–57 | estratto | https://hls-dhs-dss.ch/fr/articles/007397/2017-05-30/ |
| T-1805-SCH | Schönbrunn 15/12/1805, Parigi 15/2/1806 | cessione di Neuchâtel | estratto | https://en.wikipedia.org/wiki/Treaty_of_Sch%C3%B6nbrunn_(1805) |
| T-1861-MC | Trattato Francia–Monaco, 2/2/1861 | Mentone e Roccabruna | estratto | https://mjp.univ-perp.fr/constit/mon1861.htm |
| GOV-MC | Governo di Monaco; en.wikipedia, Free Cities of Menton and Roquebrune | secessione del 1848 | estratto | https://en.wikipedia.org/wiki/Free_Cities_of_Menton_and_Roquebrune |
| T-1871 | Preliminari 26/2/1871 e Francoforte 10/5/1871 | Alsazia-Lorena | estratto | https://www.napoleon.org/histoire-des-2-empires/articles/document-preliminaires-de-paix-versailles-le-26-fevrier-1871-et-traite-de-francfort-10-mai-1871 |
| GG-1870 | Governatorati tedeschi. Lorena: Wikisource, «Les Allemands à Nancy». Reims: Dieuleveut (Gallica). Versailles: J. Simon, cap. VIII; data: ADB, voce Fabrice | zona occupata al 31/12/1870 | estratto | https://fr.wikisource.org/wiki/La_Lorraine_sous_le_r%C3%A9gime_prussien_-_Les_Allemands_%C3%A0_Nancy ; http://mediterranee-antique.fr/Auteurs/Fichiers/PQRS/Simon_J/Thiers/T2/Thiers_2_2.htm |
| WWI-OCC | en.wikipedia, German occupation of north-east France | quote di dipartimento occupate | estratto | https://en.wikipedia.org/wiki/German_occupation_of_north-east_France_during_World_War_I |
| WWI-FRONTE | nessuna carta del fronte letta: linea tracciata a mano dalle località note del fronte | fronte al 31/12/1915 | **no** | — |
| WWI-ALSAZIA | Presses universitaires de Rennes; Revue d'Alsace 139 | Thann, Masevaux, Dannemarie: 91 comuni | estratto | https://books.openedition.org/pur/48944 |
| WP-LIGNE | fr.wikipedia, Ligne de démarcation | tracciato località per località | sì | https://fr.wikipedia.org/wiki/Ligne_de_d%C3%A9marcation_(France) |
| WP-ZONELIBRE | en.wikipedia, Zone libre | 246.618 km² | estratto | https://en.wikipedia.org/wiki/Zone_libre |
| PANICACCI | J.-L. Panicacci, L'occupation italienne | i 13 comuni, 840 km² | estratto | https://books.openedition.org/pur/130161 |
| WP-RESTAUR | en.wikipedia, Bourbon Restoration in France | scheda 1814–1830, trattato del 20/11/1815 | sì | https://en.wikipedia.org/wiki/Bourbon_Restoration_in_France |
| WP-JUILLET | en.wikipedia, July Monarchy | scheda 1830–1848 | sì | https://en.wikipedia.org/wiki/July_Monarchy |
| WP-2REP | en.wikipedia, French Second Republic | scheda 1848–1852 | sì | https://en.wikipedia.org/wiki/French_Second_Republic |
| WP-2EMP | en.wikipedia, Second French Empire | scheda 1852–1870 | sì | https://en.wikipedia.org/wiki/Second_French_Empire |
| WP-3REP | en.wikipedia, French Third Republic | schede 1870–1940 | sì | https://en.wikipedia.org/wiki/French_Third_Republic |
| WP-ALSLOR | en.wikipedia, Alsace–Lorraine | 1871–1918, 1940–1945 | sì | https://en.wikipedia.org/wiki/Alsace%E2%80%93Lorraine |
| WP-GPRF | en.wikipedia, Provisional Government of the French Republic | scheda 1944–1946 | sì | https://en.wikipedia.org/wiki/Provisional_Government_of_the_French_Republic |
| WP-FRICKTAL | en.wikipedia, Canton of Fricktal | truppe francesi dal 1799, cantone 20/2/1802 | sì | https://en.wikipedia.org/wiki/Canton_of_Fricktal |
| WPDE-1825 | de.wikipedia, Grenzkonvention zwischen Bayern und Frankreich | convenzione del 5/7/1825 | estratto | https://de.wikipedia.org/wiki/Grenzkonvention_zwischen_Bayern_und_Frankreich |
| T-1919-ART51 | FRUS, Parigi 1919, note all'art. 51 di Versailles | Alsazia-Lorena francese dall'11/11/1918 | estratto | https://history.state.gov/historicaldocuments/frus1919Parisv13/ch12subch5 |
| CDZ-1940 | M. Muschalek, Die Zivilverwaltung im Elsass 1940–1944 | decreto del 2/8/1940 | estratto | https://books.wlb-stuttgart.de/index.php/regiopen/catalog/download/349/588/1306?inline=1 |
| T-1801 | Trattato di Lunéville, 9/2/1801 | Fricktal | estratto | https://mjp.univ-perp.fr/traites/1801luneville.htm |

### Geometrie di Francia, Svizzera e Monaco
Costruite con `strumenti/francia.py` da `dati/strati_francia.geojson`. Contorni esterni: quelli già nella mappa.
- **APPROX** zona occupata 1870: dipartimenti di oggi, solo quelli sotto un governatore tedesco. Parigi e la prima cintura restano francesi (assedio), così come l'arrondissement di Le Havre (non verificato). Occupazioni parziali fuori dai governatorati non disegnate.
- **APPROX** fronte 1915: linea a mano. Superficie occupata circa 21.500 km². Confronto con WWI-OCC: Nord 74% (fonte 70), Pas-de-Calais 18 (25), Somme 18 (16), Aisne 69 (55), Marna 9 (12), Mosa 33 (30). L'Aisne è lo scarto maggiore.
- **APPROX** linea di demarcazione 1940: a mano sulle località di WP-LIGNE. Zona libera più zona italiana 245.900 km² sui dipartimenti di oggi, contro 246.618.
- **APPROX** zona italiana 1940: 11 dei 13 comuni con i limiti di oggi (Val-Cenis ne riunisce cinque); gli otto casali non sono disegnati. Circa 780 km² contro 840.
- Alsazia-Lorena: OHM 14.541 km²; nella griglia circa 14.270.
- Schegge fra linee OHM e linee della mappa (sotto 25 km² nel 1800–1820, sotto 12 nel 1870–1940) date allo Stato vicino da `frammenti_francia.py`.

### Fonti di Belgio, Paesi Bassi e Lussemburgo
| ID | fonte | serve per | letta | link |
|---|---|---|---|---|
| OHM (relazioni) | 2797729, 2800293 (Belgio 1839, 1920); 2883430 (Paesi Bassi); 2748545, 2745649 (Lussemburgo, condominio fluviale); 2692483 (Germania 1920); 2810045, 2810048, 2959057 (Repubblica Batava, Olanda); 2744510 (Cleve); 2877245 (Lussemburgo 1815); 2877303 (Limburgo); 2748553 (amm. militare 1940); 2888164 (Elten, Selfkant); 2857080 (Lussemburgo città) | tutti i confini terrestri tranne la Francia | sì | https://overpass-api.openhistoricalmap.org/api/interpreter |
| WP-BATAVA | en.wikipedia, Batavian Republic | 19/1/1795, ottobre 1801, 5/6/1806 | estratto | https://en.wikipedia.org/wiki/Batavian_Republic |
| WP-RAVENSTEIN | en.wikipedia, Ravenstein; De Gids 1908 (trattato del 5/1/1800) | Ravenstein venduta alla Repubblica Batava | estratto | https://en.wikipedia.org/wiki/Ravenstein,_Netherlands |
| WP-FONT-1807 | en.wikipedia, Treaty of Fontainebleau (November 1807) | Lommel in cambio di Luyksgestel, Vlissingen, enclavi | estratto | https://en.wikipedia.org/wiki/Treaty_of_Fontainebleau_(November_1807) |
| WP-HOLLAND | en.wikipedia, Kingdom of Holland | marzo 1810, 9/7/1810 | sì | https://en.wikipedia.org/wiki/Kingdom_of_Holland |
| DBNL-LIEMERS | Ons Erfdeel/Ons, 1978 (dbnl) | enclavi prussiane: promesse nel 1802, consegnate nel 1808 | estratto | https://www.dbnl.org/tekst/_ons003197801_01/_ons003197801_01_0158.php |
| WP-HULHUIZEN | en.wikipedia, Hulhuizen | enclavi restituite il 1/6/1816 | estratto | https://en.wikipedia.org/wiki/Hulhuizen |
| T-1816-NL | Trattati di Aquisgrana 26/6/1816 e Cleve 7/10/1816 | confine con la Prussia | estratto (non letto il testo) | https://treatydatabase.overheid.nl/en/Treaty/Details/001156 |
| WP-UKN | en.wikipedia, United Kingdom of the Netherlands | 16/3/1815, 24/8/1815, 4/10/1830, 19/4/1839, 1843 | sì | https://en.wikipedia.org/wiki/United_Kingdom_of_the_Netherlands |
| WP-LIMBURG | en.wikipedia, Province of Limburg (1815–1839) | Roermond 9/11 e Venlo 11/11/1830; Maastricht olandese | estratto | https://en.wikipedia.org/wiki/Province_of_Limburg_(1815%E2%80%931839) |
| MILSPEC-1905 | Militaire Spectator, 1905 | Sint Pieter: unico comune fuori Maastricht rimasto olandese | estratto | https://militairespectator.nl/sites/default/files/bestanden/uitgaven/1905-2.pdf |
| WP-LUXREV | en.wikipedia, Luxembourg and the Belgian Revolution | tutto il granducato tranne la capitale sotto amministrazione belga | sì | https://en.wikipedia.org/wiki/Luxembourg_and_the_Belgian_Revolution |
| DERIDDER | A. De Ridder, Histoire diplomatique du traité du 19 avril 1839 (1920) | raggio della fortezza: autorità civile belga, limiti militari | sì (capitolo su Strassen) | https://unionisme.be/livre/de-ridder-traite-belgique-hollande-1839/chapitre/incident-strassen/ |
| CRISP-LUX | Siebertz e Haidon, Courrier du CRISP 695 | granducato retto dalla costituzione olandese fino al 1830 | estratto | https://shs.cairn.info/article/CRIS_695_0001/pdf?lang=fr |
| WP-LONDRA | en.wikipedia, Treaty of London (1839) | 19/4/1839 | estratto | https://en.wikipedia.org/wiki/Treaty_of_London_(1839) |
| WP-PARTLUX | en.wikipedia, Partitions of Luxembourg | divisioni del 1815 e del 1839 | estratto | https://en.wikipedia.org/wiki/Partitions_of_Luxembourg |
| WP-LIMB-DUC | en.wikipedia, Duchy of Limburg (1839–1867) | Limburgo nella Confederazione, senza Maastricht e Venlo | estratto | https://en.wikipedia.org/wiki/Duchy_of_Limburg_(1839%E2%80%931867) |
| WP-OCCBE | en.wikipedia, German occupation of Belgium during World War I | 2.598 comuni occupati su 2.636; tre zone | sì | https://en.wikipedia.org/wiki/German_occupation_of_Belgium_during_World_War_I |
| BRETON | W. Breton, The Belgian Front (Gutenberg 49328) | fronte da Nieuport a Boesinghe | sì | https://gutenberg.org/cache/epub/49328/pg49328-images.html |
| WWI-YSER | en.wikipedia, Yser Front; Ypres Salient | fronte fermo; saliente dopo maggio 1915 | estratto | https://en.wikipedia.org/wiki/Yser_Front |
| WP-LUXWW1 | en.wikipedia, German occupation of Luxembourg during World War I | governo rimasto in carica | sì | https://en.wikipedia.org/wiki/German_occupation_of_Luxembourg_during_World_War_I |
| BRULL-1418 | C. Brüll, Eupen-Malmedy (1914-1918 Online) | cessione del 1920 | estratto | https://orbi.uliege.be/bitstream/2268/173076/1/1914-1918-Online-Eupen-Malmedy-2014-10-08.pdf |
| WP-VENNBAHN | en.wikipedia, Vennbahn | 10/1/1920; ferrovia belga, 27/3/1920 | estratto | https://en.wikipedia.org/wiki/Vennbahn |
| WP-EUPEN | en.wikipedia, Eupen-Malmedy | 1920, 1925, 1940, 1945 | sì | https://en.wikipedia.org/wiki/Eupen-Malmedy |
| CAMERA-BE | Camera dei rappresentanti belga, progetto di legge 1950–52 | elenco dei comuni annessi il 18 e 23/5/1940 | estratto | https://www.dekamer.be/FLWB/Pdf/digidoc/OCR/K3143/K31430206/K31430206.pdf |
| WP-LUXWW2 | en.wikipedia, German occupation of Luxembourg during World War II | 10/5, 21/7 e 2/8/1940 | sì | https://en.wikipedia.org/wiki/German_occupation_of_Luxembourg_during_World_War_II |
| WP-ANNESSI | en.wikipedia, Dutch annexation of German territory after the Second World War | Elten 19,54 km², Selfkant 41,34 km², 23/4/1949–1/8/1963 | sì | https://en.wikipedia.org/wiki/Dutch_annexation_of_German_territory_after_the_Second_World_War |
| WP-BEPLAN | en.wikipedia, Belgian annexation plans after the Second World War | Losheim, Bildchen: aprile 1949–28/8/1958 | estratto | https://en.wikipedia.org/wiki/Belgian_annexation_plans_after_the_Second_World_War |
| WP-KAMMER | en.wikipedia, Luxembourg annexation plans after the Second World War | Kammerwald, 547 ettari, 1949–1959 | estratto | https://en.wikipedia.org/wiki/Luxembourg_annexation_plans_after_the_Second_World_War |
| WP-AUSTRNL | en.wikipedia, Austrian Netherlands | annessione definitiva alla Francia dal 1/10/1795 | estratto | https://en.wikipedia.org/wiki/Austrian_Netherlands |
| ULG-LIEGE | A. Leclère, articolo sul principe-vescovo de Méan (ORBi, ULiège) | decreto del 1/10/1795 per Liegi | estratto | https://orbi.uliege.be/handle/2268/336872 |
| WP-HAYE | en.wikipedia, Treaty of The Hague (1795) | Maastricht, Venlo e Fiandra zelandese alla Francia | sì | https://en.wikipedia.org/wiki/Treaty_of_The_Hague_(1795) |
| WP-NL | en.wikipedia, Netherlands | neutralità 1914–18, invasione 10/5/1940, Afsluitdijk 1932, liberazione 5/5/1945 | sì (prima parte) | https://en.wikipedia.org/wiki/Netherlands |
| WP-RKNL | en.wikipedia, Reichskommissariat Niederlande | 1940–1945, Seyss-Inquart dal 29/5/1940 | sì | https://en.wikipedia.org/wiki/Reichskommissariat_Niederlande |
| GDW-FALK | Gedenkstätte Deutscher Widerstand, A. von Falkenhausen | comandante militare del Belgio e del nord della Francia 1940–1944 | estratto | https://www.gdw-berlin.de/en/recess/biographies/index_of_persons/biographie/view-bio/alexander-freiherr-von-falkenhausen/ |
| WP-BEWW2 | en.wikipedia, Belgium in World War II; 1944 in Belgium | amministrazione civile dal 18/7/1944, liberazione da settembre 1944 | estratto | https://en.wikipedia.org/wiki/Belgium_in_World_War_II |
| WP-L1867 | en.wikipedia, Treaty of London (1867) | 11/5/1867: neutralità, ritiro della guarnigione, unione personale | sì | https://en.wikipedia.org/wiki/Treaty_of_London_(1867) |
| WP-ADOLPHE | en.wikipedia, Adolphe, Grand Duke of Luxembourg | granduca dal 23/11/1890 | sì | https://en.wikipedia.org/wiki/Adolphe,_Grand_Duke_of_Luxembourg |
| USHMM-LUX | Holocaust Encyclopedia, Luxembourg | annessione formale nell'agosto 1942 | estratto | https://encyclopedia.ushmm.org/content/en/article/luxembourg |

### Fonti delle correzioni al blocco Italia (31/12/2026)
| ID | fonte | serve per | letta | link |
|---|---|---|---|---|
| OHM (relazioni) | 2805374, 2805375 (Venezia Giulia); 2885838, 2747831 (Jugoslavia); 2696321 (Fiume) | confine di Rapallo, Fiume, Zara | sì | https://overpass-api.openhistoricalmap.org/api/interpreter |
| T-1920-SDN | Rapallo, testo della Società delle Nazioni, n. 477 | Cherso e Lussino con gli isolotti dei distretti giudiziari; Lagosta e Pelagosa | estratto | https://www.fomoso.org/wp-content/uploads/2018/07/Rapallo-Grenzvertrag-1920.pdf |
| WP-ZARA | en.wikipedia, Province of Zara | Lagosta, Cazza e Pelagosa italiane | estratto | https://en.wikipedia.org/wiki/Province_of_Zara |
| WPIT-PLAUNO | it.wikipedia, Plauno | Plavnik jugoslava | estratto | https://it.wikipedia.org/wiki/Plauno |
| ILARI | V. Ilari e P. Crociani, La Marina napoletana di Murat | Ponza e Ventotene a Murat dal 4/1/1810, inglesi dal 26/2/1813 | estratto | https://www.centotredicesimo.org/wp-content/uploads/2015/11/Ilari-Crociani-Marina-napoletana-di-Murat-libre.pdf |
| WP-CAPRI | en.wikipedia, Invasion of Capri | Capri a Murat da ottobre 1808 | estratto | https://en.wikipedia.org/wiki/Invasion_of_Capri |
| WP-TREMITI | en.wikipedia, Tremiti Islands | Tremiti murattiane nel 1809 | estratto | https://en.wikipedia.org/wiki/Tremiti_Islands |
| WP-PRESIDI | en.wikipedia, State of the Presidi | Orbetello, Argentario, Talamone, Giannutri; circa 287 km²; ceduti il 28/3/1801 | sì | https://en.wikipedia.org/wiki/State_of_the_Presidi |

- **APPROX** Stato dei Presidi nel 1800 (275 km² a terra): poligono a mano, circa i comuni di Orbetello e Monte Argentario.
- Trient e Champex (31 km²) nel 1805–1810 dati al Vallese; frammento di 7,5 km² a ovest di Pavia nel 1850–1855 dato alla Sardegna (`strumenti/ritocchi_tabella.py`).

### Geometrie di Belgio, Paesi Bassi e Lussemburgo
Costruite con `strumenti/benelux.py` da `dati/strati_benelux.geojson`. Costa e confine con la Francia: quelli già nella mappa. Tutti gli altri confini terrestri: OHM.
- Controllo delle superfici: Eupen-Malmedy 1.037 km² (circa 1.036 ufficiali, compresa Moresnet); Elten 19,4 e Selfkant 41,6 (WP-ANNESSI: 19,54 e 41,34).
- **APPROX** limite fra Francia e Repubblica Batava nel 1800–1805 nel nord del Limburgo: OHM usa il confine provinciale successivo e lo segnala come da verificare.
- **APPROX** Maastricht 1830–1835 (circa 11 km²): poligono a mano, città, Wyck e Sint Pieter.
- **APPROX** Lussemburgo città 1830–1835 (circa 7 km²): comune del 1849 più 350 m di spalto.
- **APPROX** fronte del 1915: linea a mano. Nieuport, Ramskapelle, Pervijze, Boezinge, Ypres, Zillebeke, Kemmel, Ploegsteert libere; Lombardsijde, Diksmuide, Langemark, Hill 60, Wijtschate, Messines occupate. Belgio libero circa 840 km². Nessuna carta del fronte letta.
- **APPROX** comuni «altbelgisch» annessi nel 1940 (circa 200 km²): da OHM 2748553, non confrontati comune per comune con CAMERA-BE.
- Schegge sotto 6–12 km² date allo Stato vicino da `frammenti_benelux.py`.

### Fonti di Spagna, Portogallo, Andorra e Gibilterra
| ID | fonte | serve per | letta | link |
|---|---|---|---|---|
| OHM (relazioni) | 2943761 (Portogallo), 2878364 e 2860981 (Olivenza), 2860344 (Spagna, Ceuta), 2835764 (Couto Misto), 2739874 (Andorra), 2692855 (Gibilterra). Quasi nessuna indica una fonte. Province del 1810: serie 2974xxx, 2855683, 2856453, 2856466, 2803889, fonte dichiarata per la serie 2974xxx: Nomenclátor de Floridablanca. Province dal 1833: 2855691, 2856465, 2974359 | tutti i confini terrestri tranne la Francia | sì | https://overpass-api.openhistoricalmap.org/api/interpreter |
| WP-ARANCE | en.wikipedia, War of the Oranges | 20/5–6/6/1801 | sì | https://en.wikipedia.org/wiki/War_of_the_Oranges |
| WP-OLIVENZA | en.wikipedia, Olivenza | 1297, 1801, Congresso di Vienna, rivendicazione | sì | https://en.wikipedia.org/wiki/Olivenza |
| WP-MINORCA | en.wikipedia, Capture of Minorca (1798) | britannica dal novembre 1798 al 1802 | estratto | https://en.wikipedia.org/wiki/Capture_of_Minorca_(1798) |
| DECR-1810 | Decreto imperiale dell'8/2/1810 (Gazeta de la Regencia, 2/5/1810; UNAM) | quattro governi militari | estratto | https://www.boe.es/gazeta/dias/1810/05/02/pdfs/GEI-1810-20E.pdf |
| DECR-1810B | Il sistema napoleonico nello spazio basco (Redalyc); Universidad de Burgos | decreto del 29/5/1810: quinto governo Burgos, Aranda, Soria; sesto Valladolid, Palencia, León, Benavente, Toro, Zamora | estratto | https://www.redalyc.org/pdf/2590/259027580003.pdf |
| GOB-JOSE | Hispanopedia, Gobierno de José I | autorità effettiva solo in Castiglia la Nuova | estratto | https://es.hispanopedia.com/wiki/Gobierno_de_Jos%C3%A9_I_Bonaparte |
| OMAN | C. Oman, A History of the Peninsular War, voll. III e IV (Gutenberg 55231, 56812) | posizioni di Masséna, León, Asturie, Aragona, Catalogna, Estremadura a fine 1810 | sì (capitoli su autunno e inverno 1810–11) | https://gutenberg.org/cache/epub/56812/pg56812-images.html |
| HOW-MASSENA | historyofwar.org, Masséna's invasion of Portugal | settembre 1810–marzo 1811 | estratto | https://www.historyofwar.org/articles/campaign_massena_portugal.html |
| CUENCA-1810 | CECAL, Don Pedro Villacampa | Cuenca spagnola tra il 1810 e il 1811 | estratto | https://cecalbarracin.org/wp-content/uploads/2009/07/rehalda_10_r_guirao_don_pedro.pdf |
| WP-NAPSPAIN | en.wikipedia, Napoleonic Spain | 1808–1813 | sì | https://en.wikipedia.org/wiki/Napoleonic_Spain |
| WP-ES1700 | en.wikipedia, History of Spain (1700–1808) | schede 1800–1805 | sì | https://en.wikipedia.org/wiki/History_of_Spain_(1700%E2%80%931808) |
| WP-ES1808 | en.wikipedia, History of Spain (1808–1874) | schede 1810–1870 | sì | https://en.wikipedia.org/wiki/History_of_Spain_(1808%E2%80%931874) |
| WP-100MILA | en.wikipedia, Hundred Thousand Sons of Saint Louis | 7/4/1823; 45.000 uomini fino al 1828 | sì | https://en.wikipedia.org/wiki/Hundred_Thousand_Sons_of_Saint_Louis |
| WP-UKPBA | en.wikipedia, United Kingdom of Portugal, Brazil and the Algarves | 16/12/1815–15/11/1825 | sì | https://en.wikipedia.org/wiki/United_Kingdom_of_Portugal,_Brazil_and_the_Algarves |
| WP-LIBERALI | en.wikipedia, Liberal Wars | 1828–26/5/1834 | sì | https://en.wikipedia.org/wiki/Liberal_Wars |
| ANGRA | Voce Regency of Angra (copia 2023); archontology.org | reggenza a Terceira dal 15/3/1830 | estratto | https://archontology.org/nations/portugal/port009/01_usurpation.php |
| WP-LADEIRA | en.wikipedia, Battle of Ladeira da Velha | altre Azzorre prese nel 1831 | estratto | https://en.wikipedia.org/wiki/Battle_of_Ladeira_da_Velha |
| WP-CARL1 | en.wikipedia, First Carlist War | 29/9/1833–6/7/1840; Vergara 31/8/1839 | sì (prima parte) | https://en.wikipedia.org/wiki/First_Carlist_War |
| ALBI | J. Albi, Revista de Historia Militar, extra II 2022 | 1835: linee fortificate di Córdova, senza tracciato | sì (prima parte) | https://publicaciones.defensa.gob.es/media/downloadable/files/links/r/h/rhm_extra_ii_2022_.pdf |
| WP-CARL3 | en.wikipedia, Third Carlist War | 1872–28/2/1876 | sì | https://en.wikipedia.org/wiki/Third_Carlist_War |
| GACETA-1876 | Gaceta de Madrid, 20/4/1876, rapporto del generale Quesada | Biscaglia e Guipúzcoa tutte carliste salvo i capoluoghi e dintorni; Álava la meno dominata | sì (prima parte) | https://boe.es/gazeta/dias/1876/04/20/pdfs/GMD-1876-111.pdf |
| PARDO | J. Pardo San Gil, Oarso 1992 | linea in Guipúzcoa, ferma dal settembre 1875 | sì | https://static.errenteria.eus/web/eu/herria/artxiboa/Oarso/oarso1992/026_027-guerra.pdf |
| PERULA | Dialnet 9592501, sul generale Pérula | Navarra: Alzuza, Huarte, San Cristóbal, Lumbier, Oteiza, Estella | sì | https://dialnet.unirioja.es/descarga/articulo/9592501.pdf |
| NARR-MIL | arrecaballo.es, quarto trimestre 1875 (dalla Narración militar) | Álava e Navarra | sì | https://arrecaballo.es/guerras-carlistas/tercera-guerra-carlista-en-1875-y-final/operaciones-en-el-norte-en-el-cuarto-trimestre-de-1875/ |
| WP-COUTO | en.wikipedia, Couto Misto | 29/9/1864; annessione 23/6/1868 | sì | https://en.wikipedia.org/wiki/Couto_Misto |
| WP-LISBONA64 | en.wikipedia, Treaty of Lisbon (1864) | dal Minho al Caia; annessi 4/11/1866 | sì | https://en.wikipedia.org/wiki/Treaty_of_Lisbon_(1864) |
| WP-CONFINE | en.wikipedia, Portugal–Spain border | termini 802–899 mai posti | sì | https://en.wikipedia.org/wiki/Portugal%E2%80%93Spain_border |
| WP-CONV1926 | en.wikipedia, Convention of Limits (1926) | 29/6/1926, dal Cuncos alla foce del Guadiana | sì | https://en.wikipedia.org/wiki/Convention_of_Limits_(1926) |
| GACETA-1893 | Gaceta de Madrid, 14/6/1893 | La Contienda, 123 km², divisa il 27/3/1893 | estratto | https://www.boe.es/gazeta/dias/1893/06/14/pdfs/GMD-1893-165.pdf |
| REMACHA | J. R. Remacha, Las fronteras de Ceuta y Melilla | 1782, 1845, 24/8/1859, 26/4/1860, 17/11/1860, giugno 1862 | estratto | https://dadun.unav.edu/bitstream/10171/19948/1/ADI_X_1994_07.pdf |
| WP-RESTAUR-ES | en.wikipedia, Restoration (Spain) | 1874–1931 | sì | https://en.wikipedia.org/wiki/Restoration_(Spain) |
| WP-2REPES | en.wikipedia, Second Spanish Republic | 14/4/1931–1/4/1939 | sì | https://en.wikipedia.org/wiki/Second_Spanish_Republic |
| WP-FRANCO | en.wikipedia, Francoist Spain | 1936–1975 | sì (prima parte) | https://en.wikipedia.org/wiki/Francoist_Spain |
| WP-TRANSIZ | en.wikipedia, Spanish transition to democracy | 1975–1978 | sì | https://en.wikipedia.org/wiki/Spanish_transition_to_democracy |
| WP-REGNOPT | en.wikipedia, Kingdom of Portugal | 1139–5/10/1910 | sì | https://en.wikipedia.org/wiki/Kingdom_of_Portugal |
| WP-1REPPT | en.wikipedia, First Portuguese Republic | 1910–1926 | sì | https://en.wikipedia.org/wiki/First_Portuguese_Republic |
| WP-ESTADONOVO | en.wikipedia, Estado Novo (Portugal) | 1926–1974 | sì (prima parte) | https://en.wikipedia.org/wiki/Estado_Novo_(Portugal) |
| WP-GAROFANI | en.wikipedia, Carnation Revolution | 1974–1976 | sì | https://en.wikipedia.org/wiki/Carnation_Revolution |
| WP-ANDORRA | en.wikipedia, History of Andorra | 1278, 1812–1814, 1993 | sì | https://en.wikipedia.org/wiki/History_of_Andorra |
| WP-GIB | en.wikipedia, Gibraltar | 1704, 1713, 1830, 1967–1985, 2020–2026 | sì (prima parte) | https://en.wikipedia.org/wiki/Gibraltar |

### Geometrie di Spagna, Portogallo, Andorra e Gibilterra
Costruite con `strumenti/iberia.py` da `dati/strati_iberia.geojson`. Coste e confine con la Francia: quelli già nella mappa.
- Confine Spagna–Portogallo: OHM in tutti gli anni. La linea vecchia metteva nello Stato sbagliato dieci località (vedi sezione 4). Portogallo continentale 88.770 km² (prima 87.903).
- Olivenza e Táliga, 462 km²: portoghesi solo nel 1800. Couto Misto 23,2 km²: a sé fino al 1865.
- **APPROX** 1810, zone francesi: province OHM del 1810 più linee a mano (Asturie, Bierzo e Sanabria, Huelva occidentale, Cadice, Campo di Gibilterra, Catalogna, Portogallo, Almeida, Tortosa). Dove le fonti non dicono chi controlla, la zona resta alla Reggenza. Controllo francese fuori dalle città spesso solo nominale.
- **APPROX** 1875, zona carlista (circa 7.700 km²): province OHM, linea in Guipúzcoa da PARDO, linea a mano in Navarra e Álava. I tratti incerti (Aoiz, Salazar, Salvatierra, Campezo, Los Arcos) restano al governo.
- **APPROX** Ceuta fino al 1855: tagliata a 5,345° O, poco oltre l'istmo. Melilla fino al 1860: segno simbolico di 2 km², la fortezza era molto più piccola.
- Andorra: lato spagnolo da OHM, lato francese quello della mappa. Gibilterra: 5,2 km² (prima 2,7); il resto dei 6,8 km² è mare nella costa della mappa, in parte terreno riempito.

### Fonti di Marocco e Sahara Occidentale
| ID | fonte | serve per | letta | link |
|---|---|---|---|---|
| OHM (relazioni) | 2963549 (sultanato), 2866017, 2866016, 2866015 (zona francese 1907–12, 1912–21, 1921–26), 2860422 e 2860423 (zona spagnola), 2860425 (Rif), 2690847 (Ifni), 2860488 (est del muro). Solo 2963549 dichiara una fonte (carta DPL «North Africa or Barbary»); CC0 | linee interne | sì | https://overpass-api.openhistoricalmap.org/api/interpreter |
| NE-DISP | Natural Earth 1:10m, admin_0_disputed_areas | linea del muro 1990–2025 (uguale a OHM e alla mappa) | sì | https://github.com/nvkelso/natural-earth-vector |
| GEONAMES | GeoNames, dal pacchetto npm all-the-cities | coordinate dei punti di controllo | sì | https://www.npmjs.com/package/all-the-cities |
| TIR-0 | E. de Fleurian, Maroc 1907–1934, fascicolo generalità | posti e fronti francesi anno per anno | sì (due terzi) | https://les-tirailleurs.fr/documents/a9c12fb8-2230-4b78-ac0c-78ed1e68bae3/afficher |
| TIR-1 | stesso autore, operazioni 1907–1918 | posti nel 1908–1914 | sì (fino a luglio 1914) | https://les-tirailleurs.fr/documents/19f6e984-6f66-4c34-b9a4-2bb78b38296c/afficher |
| TIR-3 | stesso autore, operazioni 1927–1934 | posti nel 1928–1934, fronte del 1930 | sì | https://les-tirailleurs.fr/documents/ff69a5ea-8396-4e4e-a6ce-7ea36f48e56d/afficher |
| WP-FRCONQ | en.wikipedia, French conquest of Morocco | 1903–1934 | sì | https://en.wikipedia.org/wiki/French_conquest_of_Morocco |
| WIKIMONDE | Campagne du Maroc (copia di fr.wikipedia) | 1907–1934 | sì | https://wikimonde.com/article/Campagne_du_Maroc |
| WP-SOUSEXP | en.wikipedia, Sous expedition | Sous, Oued Noun, Tarfaya, 1895 | sì | https://en.wikipedia.org/wiki/Sous_expedition |
| WP-TAZEROUALT | en.wikipedia, Kingdom of Tazeroualt | autonomia, nessun limite indicato | sì | https://en.wikipedia.org/wiki/Kingdom_of_Tazeroualt |
| WP-BOUHMARA, WP-ABDELAZIZ | en.wikipedia, Bou Hmara; Abdelaziz of Morocco | pretendente 1902–1909, Tuat | estratto | https://en.wikipedia.org/wiki/Bou_Hmara |
| UM-PROT | Anales de Historia Contemporánea 24 (2008) | zona spagnola controllata solo dal 1927 | estratto | https://digitum.um.es/digitum/bitstream/10201/11947/1/2573079.pdf |
| FARO | El Faro de Ceuta, Las seis fases del Protectorado | fasi, 27/11/1912 | sì | https://elfarodeceuta.es/fases-protectorado-espanol/ |
| ESP-1911 | schema scolastico su coggle.it | Larache e Alcazarquivir 1911 (fonte debole) | estratto | https://coggle.it/diagram/Zb-17zDFf2PP7rMw/t/marruecos |
| WP-ALHUCEMAS | en.wikipedia, Alhucemas landing | settembre 1925 | estratto | https://en.wikipedia.org/wiki/Alhucemas_landing |
| WP-SPSAHARA | en.wikipedia, Spanish Sahara | 1884–1976, interno occupato nel 1934 | sì | https://en.wikipedia.org/wiki/Spanish_Sahara |
| WS-SAHARA | WorldStatesmen, Western Sahara | La Güera 29/11/1920 | estratto | https://www.worldstatesmen.org/Western_Sahara.html |
| WP-BORDER | en.wikipedia, Morocco–Western Sahara border | Draa e 27°40′, muro | estratto | https://en.wikipedia.org/wiki/Morocco%E2%80%93Western_Sahara_border |
| WP-IFNI, WP-IFNIWAR | en.wikipedia, Ifni; Ifni War | 1860, 1934, 1957–58, 1969 | estratto | https://en.wikipedia.org/wiki/Ifni |
| GEC-IFNI | Gran Enciclopèdia Catalana, Ifni | dopo il 1958 controllo limitato alla capitale | estratto | https://www.enciclopedia.cat/EC-GEC-0033407 |
| LOPEZ-POZAS | J. C. López-Pozas, La guerra de Ifni-Sahara | linea difensiva attorno a Sidi Ifni | estratto | https://dialnet.unirioja.es/descarga/articulo/4401275.pdf |
| WP-SAHARAWAR, WP-SMARA | en.wikipedia, Western Sahara War; Battle of Smara (1979) | Smara 27/11 ed El Aaiún 11/12/1975 | estratto | https://en.wikipedia.org/wiki/Western_Sahara_War |
| LAROUSSE-76 | Larousse, Journal de l'année 1976 | il nord occupato poco a poco | estratto | https://www.larousse.fr/archives/journaux_annee/1976/108/afrique |
| WP-GUERA | en.wikipedia, Battles of La Güera and Tichla | metà sud del Río de Oro alla Mauritania a fine 1975 | estratto | https://en.wikipedia.org/wiki/Battles_of_La_G%C3%BCera_and_Tichla |
| WP-AMGALA, PFP, UCA-SAHARA | First Battle of Amgala; PfP Consortium; UCA DADM | Dakhla spagnola fino a gennaio 1976 | estratto | https://uca.edu/politicalscience/dadm-project/middle-eastnorth-africapersian-gulf-region/spanish-sahara-1965-1976 |
| WP-GREENMARCH | en.wikipedia, Green March | avamposto mauritano a La Güera | estratto | https://en.wikipedia.org/wiki/Green_March |
| WP-POLISARIO | en.wikipedia, Polisario Front | agosto 1979 | estratto | https://en.wikipedia.org/wiki/Polisario_Front |
| WP-MURO | en.wikipedia, Moroccan Western Sahara Wall | sei fasi 1980–1987 con località | sì | https://en.wikipedia.org/wiki/Moroccan_Western_Sahara_Wall |
| YABILADI | Yabiladi, da K. Bennafla (L'Espace Politique, 2013) | triangolo Bou Craa–Smara–Boujdour | estratto | https://www.yabiladi.com/articles/details/82028 |
| CIA-1987 | CIA, documento declassificato | oltre due terzi al Marocco dopo i muri | estratto | https://www.cia.gov/readingroom/print/1999957 |
| WP-GUERG, YAHOO-MURO | Western Saharan clashes; AFP su Yahoo | 13/11/2020, muro fino alla Mauritania | estratto | https://sg.news.yahoo.com/morocco-pm-says-western-sahara-182530788.html |
| TNH-2023 | The New Humanitarian, 17/5/2023 | est del muro: 20%, droni, nessun avanzamento | estratto | https://www.thenewhumanitarian.org/news-feature/2023/05/17/morocco-sahrawi-drone-attacks |
| PAGINA | testi già verificati (spunta blu) nella mappa precedente | Tangeri, indipendenza, Capo Juby | sì | index.html |

### Geometrie di Marocco e Sahara Occidentale
Costruite con `strumenti/marocco.py` da `dati/strati_marocco.geojson` (ogni strato porta la sua fonte). Coste e confini con Algeria e Mauritania: quelli già nella mappa, uguali a OHM.
- Sultanato 1800–1910: OHM, fino al basso Draa, 386.900 km² (prima 414.200). A sud, fino a Capo Bianco, «Sahrawi tribes»: sostituisce il confine moderno a 27°40′.
- Zona spagnola del nord 1915–1955: OHM, 20.800 km² (la fonte FARO dà 22.790 km²; prima fino a 25.800, con la linea sbagliata anche di 40 km). Aggiunta la riva sud del Loukkos: OHM lasciava Larache ai francesi.
- Capo Juby 1935–1955: dal Draa a 27°40′, 27.300 km² (prima un rettangolo di 24.900). Ifni 1.570 km² (dato ufficiale 1.502; prima un rettangolo).
- **APPROX** 1910: Chaouia e fascia Oujda–Bou Denib. La fase OHM 1907–12 arriva già a Rabat, Meknès e Mogador: è la situazione del 1911–12.
- **APPROX** 1915–1930, zona francese: fasi OHM corrette con i posti di TIR. Media Muluia e Ziz non francesi nel 1915; Ouezzane francese dal 15/10/1920; Tounfit e Todra non francesi fino al 1931; valle del Draa (Zagora) fino al 1932; aggiunte 1928–1930 ad Aghbala e Mzizel.
- **APPROX** 1925: Rif da OHM nella zona spagnola; nella zona francese solo la riva nord dello Ouergha; testa di sbarco di Alhucemas.
- **APPROX** 1885–1930, Sahara spagnolo: solo Villa Cisneros, più La Güera e Tarfaya (cerchio simbolico) dal 1920.
- **APPROX** 1960–1965: Sidi Ifni, cerchio di circa 7 km (100 km²); le fonti non danno la misura del perimetro.
- **APPROX** 1975: Marocco a nord-ovest, Mauritania a sud di 23° N, Villa Cisneros spagnola, il resto Fronte Polisario.
- **APPROX** 1980: triangolo Bojador–Bou Craa–Smara e Dakhla. **APPROX** 1985: linea di oggi a nord di Bir Anzarane, poi verso la costa a sud di Dakhla.
- 1990–2025: linea del muro di Natural Earth. Dal 2020 il Marocco arriva al confine mauritano a Guerguerat (330 km² con la penisola a ovest).

### Fonti di Mauritania, Senegal e Gambia
| ID | fonte | serve per | letta | link |
|---|---|---|---|---|
| OHM (relazioni) | 2879269, 2879282, 2879278, 2879271, 2879275, 2879270, 2879807, 2879810, 2879806, 2869648 (regni, da carte di Wikipedia); 2861457, 2906140 (Mauritania 1904–12 e 1920–44, da una carta dell'AOF del 1936); 2926369 (Senegal di oggi); CC0 | linee dei regni, limite dello Hodh, fiume Senegal | sì | https://overpass-api.openhistoricalmap.org/api/interpreter |
| NE-RIV | Natural Earth 1:10m, fiumi | corso del Gambia | sì | https://github.com/nvkelso/natural-earth-vector |
| WS-SEN | WorldStatesmen, Senegal | Saint-Louis e Gorée 1758–1817, Dakar, 1960, Senegambia | sì (in gran parte; non la pagina degli Stati tradizionali) | https://www.worldstatesmen.org/Senegal.html |
| WS-GAM | WorldStatesmen, Gambia | Bathurst, MacCarthy, Ceded Mile, Kombo, Albreda, protettorato | sì | https://www.worldstatesmen.org/Gambia.html |
| IDOWU | H. O. Idowu, The Establishment of Protectorate Administration in Senegal, JHSN 1968 | che cosa era annesso e che cosa protetto nel 1890; 1891, 1895, 1904; Casamance non sottomessa prima del 1900 | sì | https://www.cooperative-individualism.org/idowu-h-o_the-establishment-of-protectorate-in-senegal-1968-jun.pdf |
| UNESCO-7 | Histoire générale de l'Afrique, vol. VII, cap. 6 (M'Baye Gueye, Boahen) | Cayor 1864–1886; annessi al 1880 Waalo, nord del Cayor, Diander | sì | https://bokundoli.org/wp-content/uploads/2021/12/T7-9.pdf |
| TRAITES | Aminata Fall, testi dei trattati | Dimar 1860, Damga settembre 1860, Lao e Irlabé 24/10/1877 | estratto | https://aminatafall.com/histoire_colonisation_afrique_1850.htm |
| ANNALES | «Une souveraineté à l'encre sympathique?», Annales 2014 | smembramento del Futa Toro | estratto | https://www.cairn.info/journal-annales-2014-2-page-313.htm |
| WIKISOURCE-SEN | Sénégal et Soudan français, fr.wikisource | trattati 1858–59, Toro annesso nel 1863 | estratto | https://fr.wikisource.org/wiki/S%C3%A9n%C3%A9gal_et_Soudan_fran%C3%A7ais |
| FAIDHERBE | testo su Gutenberg n. 74286 (cronologia, trattato con Umar del 1860) | Paesi «sotto la salvaguardia» della Francia; Saldé 1859 | estratto | https://www.gutenberg.org/ebooks/74286 |
| GAJAAGA | articolo sul Gajaaga, Cahiers CRA 1987 | cessione Bakel–Falémé, 19/8/1858 | estratto | https://halshs.archives-ouvertes.fr/halshs-02264645v1 |
| RANCON | Le Bondou, étude de géographie et d'histoire (Gutenberg 74481) | limiti del Bundu: Falémé a est | estratto | https://gutenberg.org/ebooks/74481 |
| NDARINFO-WALO, NDARINFO-LAT | Ndarinfo | Waalo 1855; battaglie di Lat Dior, Rip 30/11/1865 | estratto | https://www.ndarinfo.com |
| NAPOLEON | napoleon.org, Dakar 1857 | Dakar, maggio 1857 | estratto | https://napoleon.org/histoire-des-2-empires/articles/dakar-ville-francaise-en-mai-1857/ |
| UNIVERSALIS | Encyclopaedia Universalis, Faidherbe | annessione del Cayor 1861–1865 | estratto | https://www.universalis.fr/encyclopedie/louis-faidherbe/ |
| AUSENEGAL | au-senegal.com, Lat Dior | Cayor e Baol 1871–1886 | estratto | https://www.au-senegal.com/lat-dior-dernier-damel-du-cayor,1567 |
| VFAYE | V. Faye, Saloum 1887–1914, FASTEF | protettorato del Saloum | estratto | https://fastef.ucad.sn/liens/LIEN13/article_VFaye.pdf |
| CODESRIA | tesi sull'Alta Casamance (indice) | trattato di protettorato del Fuladu, 1883 | estratto | https://publication.codesria.org/index.php/pub/catalog/download/1165/2167/6235 |
| AREQ | areq.net, Casamance | Sédhiou 1837, trattati con villaggi diola | estratto | https://areq.net/lang/fr/Casamance.html |
| WP-CONQ, WP-FULADU, WP-MLMR | en.wikipedia: French conquest of Senegal; Fuladu; Mali–Mauritania border | 1855–1859; 1867–1903; 1913, 1944, 1963 | sì | https://en.wikipedia.org/wiki/French_conquest_of_Senegal |
| WP-CAYOR, WP-LATJOR, WP-JOLOF, WP-NIANI, WP-WULI, WP-BUNDU, WP-FUTA, WP-MABA, WP-LAMINE, WP-ZIG, WP-GAMSEN, WP-TRARZA | en.wikipedia, voci omonime | date dei regni e dei personaggi | estratto | https://en.wikipedia.org/wiki/Cayor |
| WP-COLMAUR, WP-GOVMAUR | en.wikipedia: Colonial Mauritania; List of colonial governors | 12/5/1903, 18/10/1904 | estratto | https://en.wikipedia.org/wiki/Colonial_Mauritania |
| COUNTRYST | Library of Congress, Mauritania | 1904–1909 | estratto | https://countrystudies.us/mauritania/11.htm |
| IREMAM | Chronologie, IREMAM (OpenEdition; pagina non leggibile per intero) | emirati nel XVIII secolo, 1920 | estratto | https://books.openedition.org/iremam/1253 |
| REIM | P. Bonte, REIM 11 (2011) | Tagant 1905, Adrar 1909 | estratto | https://revistas.uam.es/reim/article/download/865/853/2174 |
| GRDR | Atlas GRDR, tavole 065 e 066 | Atar 1909, Tichitt e Oualata 1912, Hodh nel Sudan | estratto | https://grdr.org |
| HALSHS-BLANC | «Le blanc de la carte» | occupazione completa solo nel 1934–35 | estratto | https://halshs.archives-ouvertes.fr/halshs-00005613v1 |
| NDARINFO-MR | Ndarinfo, La Mauritanité | decreto del 5/7/1944 | estratto | https://www.ndarinfo.com/La-Mauritanite--Qu-en-dit-l-histoire_a1208.html |
| AA-MAUR | Anadolu Agency | riva destra unita alla Mauritania nel 1904 | estratto | https://www.aa.com.tr/en/africa/mauritania-french-colonial-crimes-still-under-wraps/2070517 |

### Geometrie di Mauritania, Senegal e Gambia
Costruite con `strumenti/senegambia.py` da `dati/strati_senegambia.geojson` (ogni strato porta la sua fonte). Coste e confini esterni: quelli già nella mappa.
- Confine Senegal–Mauritania, tutti gli anni: linea di OHM sul fiume. Kaédi risultava in Senegal, Waoundé in Mauritania. Gambia: linea già presente (nessuna località dallo Stato sbagliato).
- Differenza di superficie con OHM, spiegata: Senegal 11.450 km² su 11.700 sono mare ed estuari nei nostri dati; Gambia 2.370 km² su 2.420. OHM comprende le acque costiere.
- **APPROX** regni 1800–1890: OHM (Waalo, Cayor, Baol, Jolof, Sine, Saloum, Niani, Wuli, Bundu, Futa Toro). Bundu allungato fino alla Falémé.
- **APPROX**, a mano da località: Badibu/Rip, Kombo, stati mandinka della Gambia, Kaabu/Fuladu, media e bassa Casamance, alto Gambia, Gajaaga, Guidimakha, province del Futa Toro, Diander, Gandiole.
- **APPROX** emirati mauri 1800–1905: linee dritte fra località (Boutilimit nel Trarza, Aleg nel Brakna, Tidjikja e Kiffa nel Tagant, Atar nell'Adrar). Il limite a 22,2° N e quello a 10,4° O non sono confini storici: separano solo zone dichiarate diverse.
- Hodh 1915–1940: differenza fra OHM 2917197 e 2906140. Tolto il piccolo triangolo a 25° N, 5° O, che OHM dà al Sudan.
- Posti isolati: cerchi simbolici di 3–6 km. Gorée e isola James disegnate più grandi del vero (2,3 e 1,2 km²).
- Nomi: «(French protectorate)» = Stato con un suo capo sotto protettorato, tinta chiara. Dal 1895 colonia e protettorati erano sotto lo stesso governatore: un solo «Senegal (France)», tranne Fuladu.

### Geometrie APPROX (blocco 1)
Costruite con `strumenti/costruisci_I1.py`; i file applicati sono in `nuovi/`.
- **APPROX** Benevento (circa 151 km²): comuni di oggi di Benevento, San Leucio del Sannio e Sant'Angelo a Cupolo.
- **APPROX** Pontecorvo (circa 89 km²): comune di oggi. Entra nella griglia.
- **APPROX** Tenda e Briga (circa 270 km²): comuni di oggi di Tende e La Brigue.
- **APPROX** Moncenisio (circa 89 km²), Valle Stretta e Chaberton (circa 59 km²): vecchio confine tracciato a mano sullo spartiacque, superfici confrontate con FRUS-AREE. Piccolo San Bernardo (3 km²) non disegnato perché sotto i 5 km².
- **APPROX** Stato libero di Fiume (circa 29 km² a terra): poligono tracciato a mano (Corpus separatum più la striscia fino a Preluka).
- **APPROX** piccole toppe lungo il vecchio confine alpino, per non lasciare celle senza Stato o francesi a nord di Briga.
- Lunigiana: la mappa coincide già con la divisione per comuni del 1844; nessuna modifica. Le frazioni non sono state controllate.

### Geometrie del blocco 2
Costruite con `strumenti/blocco2.py`; i file applicati sono in `nuovi/1800–1845.geojson`. Il contorno (coste, confini esterni) è quello del 1850 dentro la maschera.
- Confini rimasti stabili: linee ISTAT/1850 (le linee OHM dello stesso confine differivano di circa 1.000 km² in totale).
- **APPROX** linee napoleoniche da OHM (`dati/ohm_blocco2.geojson`): Sesia, Po, Adige (1800 e 1805), Piombino, Presidi, Tirolo del Sud 1810, Isonzo 1810.
- **APPROX** da comuni di oggi (`dati/comuni_blocco2.geojson`): Lucca, Lunigiana, Massa e Carrara, Garfagnana, Guastalla, Legazioni, Marche 1808, Polesine, Benevento, Pontecorvo, Tenda e Briga, Portoferraio e Porto Longone (1800).
- 1805, Friuli austriaco, Gorizia, Trieste: confine ISTAT (la linea OHM metteva Cervignano dalla parte veneta).
- Carta FN-1812 e voci dei singoli dipartimenti: **confronto non fatto**.

### Schede del blocco 2
Ricontrollate (date principali): ligure, francia-1800, toscana-1800, venezia-1805, francia-1805, illirico, baviera-1810, subalpina, cisalpina, parma-1800, lucca-rep, italia-nap-1805, etruria, lucca-piombino, italia-nap-1810, sicilia, napoli-1800, napoli-1810, napoli-1815, massa, lucca-ducato, toscana-1815, duesicilie-1820. Nuove: tirolo-1805, litorale-1805, austria-1805. Le altre hanno il `testo_verificato` di partenza. Le tre nuove hanno ora punti di controllo a Trento, Bolzano e Trieste.

### Schede del blocco 1: date ricontrollate
sardegna-1860, parma-1850, modena-1850, toscana-1850, papato-1860, duesicilie, italia-1865, italia-1870, ah-1870, italia-1920, fiume-1920, italia-1925, italia-1945, zonaA-1945, sanmarino, francia-1860. Le altre del blocco (in particolare italia-rep, tltA, tltB) non sono state ricontrollate: il loro `testo_verificato` è quello di partenza.

**Attenzione all'ISTAT.** I file storici coprono solo il territorio italiano **di oggi**: nel 1921–1936 mancano Istria, Fiume, Zara, Briga e Tenda. I limiti prima del 1991 sono ricostruiti partendo dalla geografia del 2011. Citare sempre «Fonte: ISTAT»; la licenza va controllata nelle note legali del sito.

## 3. Passaggi di stato
| data | territorio | da → a | fonte | prima mappa |
|---|---|---|---|---|
| ottobre 1800 | Toscana, Lucca | occupazione francese | TESI-EMPOLI, WP-LUCCAREP | 1800 |
| 19–26/11/1805 | Veneto, Trentino, Trieste, Istria | Austria → occupazione francese (e bavarese in Tirolo) | UNITS-TRIESTE, UNITS-ISTRIA, WP-INSORG | 1805 |
| 14/10/1809 | Gorizia, Trieste, Istria, Fiume | → Province Illiriche | WP-ILLIRIA | 1810 |
| 7/9/1800 | Novarese, a est della Sesia | Piemonte → Cisalpina | ASNO-SESIA | 1800 |
| 21/3/1801 | Toscana | granducato → Regno d'Etruria | WP-ETRURIA | 1805 |
| 11/9/1802 | Piemonte | Rep. Subalpina → Francia | WS-ITA | 1805 |
| 1805 | Lucca, Piombino | → Principato di Elisa Bonaparte | WP-LUCCAPIO | 1805 |
| 26/12/1805, 30/3/1806 | Veneto | Austria → Regno d'Italia | WS-ITA | 1805 (occupato), 1810 |
| marzo 1806 | Napoli | Borbone → Giuseppe Bonaparte | WP-NAPOLI-NAP | 1810 |
| 2/4/1808 | Marche | Papa → Regno d'Italia | WS-ITA | 1810 |
| maggio 1808 | Toscana, Parma | → Francia | WS-ITA, WP-ETRURIA | 1810 |
| 17/5/1809 | Roma, Lazio | Papa → Francia | WS-ITA | 1810 |
| 1810 | Trentino, Bolzano | Baviera → Regno d'Italia | WP-ALTOADIGE | 1810 |
| 21/8/1810 | Pontecorvo | → Francia | WS-ITA | 1810 |
| 20/12/1814 | Genova | → Regno di Sardegna | WS-ITA | 1815 |
| 20/11/1815 | Savoia occidentale | Francia → Regno di Sardegna | WS-ITA | 1815 |
| dicembre 1816 | Napoli e Sicilia | → Due Sicilie | WP-2SIC | 1820 |
| 1829 | Massa e Carrara | → Modena | WP-MASSA | 1830 |
| ottobre–dicembre 1847 | Lucca → Toscana; Pontremoli → Parma; Guastalla, Fivizzano → Modena | | T-1844 | 1850 |
| 10/11/1859 | Lombardia senza Mantova | Austria → Sardegna | T-1859 | 1860 |
| 18–22/3/1860 | Parma, Modena, Romagna, Toscana | → Sardegna | WS-ITA | 1860 |
| 24/3–14/6/1860 | Savoia, Nizza | Sardegna → Francia | WS-ITA, T-1860 | 1860 |
| 17/12/1860 | Umbria, Marche, Due Sicilie | → Sardegna | WS-ITA | 1860 |
| 25/10/1860; 26/12/1860 | Benevento; Pontecorvo | Papa → Sardegna | WS-ITA | 1860 |
| 17/3/1861 | — | Regno di Sardegna → Regno d'Italia | WP-UNITA | 1865 |
| 3/10/1866 (ratifica 12/10) | Veneto, Friuli, Mantova | Austria → Italia | T-1866 | 1870 |
| 9/10/1870 | Roma, Lazio | Papa → Italia | WS-ITA | 1870 |
| 10/9/1919 | Trentino-Alto Adige, Ampezzo, Val Canale | Austria → Italia | T-1919 | 1920 |
| 12/11/1920 | Gorizia, Trieste, Istria, Zara, Cherso, Lussino | Austria → Italia | T-1920 | 1920 |
| 12/11/1920 | Fiume | → Stato libero | T-1920 | 1920 |
| 22/2/1924 | Fiume | → Italia | WP-FIUME | 1925 |
| 1945 | Venezia Giulia | Italia → amministrazione alleata (A) e jugoslava | T-1947 | 1945 |
| 15/9/1947 | Istria, Fiume, Zara | Italia → Jugoslavia | WP-1947 | 1950 |
| 15/9/1947 | Briga, Tenda, Moncenisio, Chaberton | Italia → Francia | WP-1947 | 1950 |
| 5–25/10/1954 | Trieste, Zona A | amministrazione alleata → Italia | WP-1947 | 1955 |
| 1793; 1798 | vescovado di Basilea; Ginevra e Mulhouse | → Francia | DSS-MONTTERRIBLE, OHM | 1800 |
| agosto 1802 | Vallese | Rep. Elvetica → repubblica | DSS-SIMPLON | 1805 |
| 1803 | Fricktal, Tarasp | → Confederazione Svizzera | DSS-FRICKTAL, DSS-TARASP | 1805 |
| febbraio 1806 | Neuchâtel | Prussia → Berthier | T-1805-SCH | 1810 |
| 12/11/1810 | Vallese | → Francia | DSS-SIMPLON | 1810 |
| 1814–1815 | Ginevra, Giura, Neuchâtel, Vallese | → Svizzera | DSS-COMMUNES, DSS-BIRSECK | 1815 |
| 16/3/1816 | comuni savoiardi | Sardegna → Ginevra | T-1816-GE | 1820 |
| marzo 1848 | Mentone, Roccabruna | Monaco → amministrazione sarda (1849) | GOV-MC | 1850 |
| 8/12/1862 | valle di Dappes, Noirmont | scambio Francia–Svizzera | T-1862-DAPPES | 1865 |
| 10/5/1871 | Alsazia-Lorena | Francia → Germania | T-1871 | 1875 |
| novembre 1918 | Alsazia-Lorena | Germania → Francia | OHM | 1920 |
| giugno 1940 | Francia | zone di occupazione | WP-LIGNE, PANICACCI | 1940 |
| 1/10/1795; 16/5/1795 | Belgio, Liegi; Maastricht, Venlo, Fiandra zelandese | → Francia | OHM (date da verificare) | 1800 |
| 5/1/1800 | Ravenstein e terre vicine | Francia → Repubblica Batava | WP-RAVENSTEIN, OHM | 1800 |
| 11/11/1807 | Lommel → Francia; Luyksgestel → Olanda | | WP-FONT-1807 | 1810 |
| marzo e 9/7/1810 | Regno d'Olanda | → Francia | WP-HOLLAND | 1810 |
| 1815 | Belgio, Paesi Bassi | → Regno dei Paesi Bassi; Lussemburgo granducato | WP-UKN | 1815 |
| 1815 | Eupen, Malmedy, Sankt Vith | Francia → Prussia | OHM | 1815 |
| 1/6/1816 | Huissen, Zevenaar, Wehl, Lobith | Prussia → Paesi Bassi | WP-HULHUIZEN | 1820 |
| 4/10/1830 | Belgio, con Limburgo e Lussemburgo senza le due fortezze | Paesi Bassi → Belgio | WP-UKN, WP-LIMBURG, WP-LUXREV | 1830 |
| 19/4/1839 (OHM: applicato l'8/6) | Limburgo orientale → Paesi Bassi; Lussemburgo di oggi → granducato | | WP-LONDRA | 1840 |
| agosto–ottobre 1914 | Belgio, Lussemburgo | occupazione tedesca | WP-OCCBE, WP-LUXWW1 | 1915 |
| 10/1/1920 | Eupen, Malmedy, Moresnet | Germania → Belgio | WP-VENNBAHN | 1920 |
| 18–23/5/1940 | Eupen-Malmedy e circa dieci comuni vicini | Belgio → Germania | CAMERA-BE | 1940 |
| 1944–1945 | gli stessi | Germania → Belgio | WP-EUPEN | 1945 |
| 23/4/1949; 1/8/1963 | Elten, Selfkant | Germania → Paesi Bassi → Germania | WP-ANNESSI | 1950; 1965 |

| novembre 1798; 1802 | Minorca | Spagna → Regno Unito → Spagna | WP-MINORCA | 1800, 1805 |
| 6/6/1801 | Olivenza | Portogallo → Spagna | WP-ARANCE | 1805 |
| 8/2 e 29/5/1810 | Catalogna, Aragona, Navarra, Biscaglia; Burgos, Valladolid | Giuseppe Bonaparte → governi militari francesi | DECR-1810, DECR-1810B | 1810 |
| 16/12/1815; 15/11/1825 | Portogallo | → Regno Unito con il Brasile → di nuovo regno | WP-UKPBA | 1815, 1825 |
| 15/3/1830–1832 | Terceira | reggenza liberale contro Michele | ANGRA | 1830 |
| 26/4 e 17/11/1860; giugno 1862 | Ceuta; Melilla | ampliamento | REMACHA | 1860, 1865 |
| 23/6/1868 | Couto Misto | → Spagna | WP-COUTO | 1870 |
| 1873–28/2/1876 | Paesi Baschi, Navarra | zona carlista | GACETA-1876, PARDO | 1875 |
| 1882, 1886 | Sous, Oued Noun | spedizioni del sultano, posti a Tiznit, Assaka, Guelmim | WP-SOUSEXP | 1885 (testo) |
| giugno 1885 | Villa Cisneros | tribù sahrawi → Spagna | WP-SPSAHARA | 1885 |
| 29/3 e agosto 1907; 1908; giugno 1910 | Oujda; Casablanca; Chaouia e Bou Denib; Taourirt | Marocco → occupazione francese | WP-FRCONQ, TIR-0, TIR-1 | 1910 |
| 30/3 e 27/11/1912 | Marocco | protettorati francese e spagnolo | WP-FRCONQ, FARO | 1915 |
| 1916; 29/11/1920 | Tarfaya; La Güera | tribù sahrawi → Spagna | WP-SPSAHARA, WS-SAHARA | 1920 |
| 15/10/1920 | Ouezzane | → controllo francese | TIR-0 | 1920 |
| 18/9/1921–27/5/1926 | Rif | repubblica non riconosciuta | OHM, TIR-0 | 1925 |
| 1931–31/3/1934 | Alto Atlante, Tafilalt, Draa, Anti-Atlante | → controllo francese | TIR-3 | 1935 |
| 1934 | Ifni; interno del Sahara | → Spagna | WP-IFNI, WP-SPSAHARA | 1935 |
| 14/6/1940; 11/10/1945 | Tangeri | occupazione spagnola; di nuovo internazionale | OHM, PAGINA | 1940, 1945 |
| 2/3, 7/4 e 29/10/1956; 1/4/1958; 30/6/1969 | Marocco; zona nord; Tangeri; Tarfaya; Sidi Ifni | → Marocco | PAGINA, WP-IFNI | 1960, 1970 |
| 27/11, 11/12 e 20/12/1975; 12/1/1976 | Smara; El Aaiún; La Güera; partenza degli spagnoli | Spagna → Marocco e Mauritania | WP-SMARA, WP-SAHARAWAR, UCA-SAHARA | 1975 |
| agosto 1979 | sud del Sahara | la Mauritania si ritira | WP-POLISARIO | 1980 |
| agosto 1980–16/4/1987 | Sahara Occidentale | sei muri marocchini | WP-MURO | 1980–1990 |
| 13/11/2020 | Guerguerat | → Marocco | WP-GUERG | 2020 |

| 4/4/1800; 18/1 e 9/3/1804; 13/7/1809; 25/1/1817 | Gorée; Saint-Louis | Francia ↔ Regno Unito | WS-SEN | 1800–1820 |
| 23/8/1816; 14/4/1823; 9/6/1826; 18/7/1840; 24/5/1853 | Bathurst; MacCarthy; Ceded Mile; Kombo | → Regno Unito | WS-GAM | 1820–1855 |
| 1855 | Waalo | → Francia | WP-CONQ, NDARINFO-WALO | 1855 |
| 19/5/1857 | Albreda | Francia → Regno Unito | WS-GAM | 1860 |
| 19/8/1858; 1860; 1863 | Bakel–Falémé; Dimar e Damga; Toro | → Francia | GAJAAGA, TRAITES, WIKISOURCE-SEN | 1860, 1865 |
| 1864–65; 15/7/1870 | Cayor | → Francia → di nuovo regno | UNESCO-7, WP-LATJOR | 1865, 1870 |
| 1867 | Kaabu | → Fuladu | WP-FULADU | 1870 |
| 24/10/1877; 1883; agosto 1883 | Lao e Irlabé; Fuladu; Cayor | protettorato francese | TRAITES, CODESRIA, UNESCO-7 | 1880, 1885 |
| ottobre 1886; 1887; 22/4/1888; 1890; 1891 | Cayor abolito; Sine, Saloum e Rip; Ziguinchor; Jolof; Bosseya | → Francia | UNESCO-7, VFAYE, WP-ZIG, WP-JOLOF, IDOWU | 1890, 1895 |
| 28/12/1894; 1902; 1903 | interno della Gambia; Fuladu britannico; Fuladu francese | → Regno Unito; → Francia | WS-GAM, WP-FULADU | 1895, 1905 |
| 1903–04; 1905; gennaio 1909; 1912; 1934–35 | Trarza e Brakna; Tagant; Adrar; Tichitt e Oualata; nord | → Francia | WP-COLMAUR, REIM, GRDR, HALSHS-BLANC | 1905, 1910, 1915, 1935 |
| 5/7/1944 | Hodh | Sudan francese → Mauritania | NDARINFO-MR, WP-MLMR | 1945 |
| 20/8/1960; 28/11/1960; 18/2/1965 | Senegal; Mauritania; Gambia | indipendenza | WS-SEN, WS-GAM, PAGINA | 1960, 1965 |

## 4. Errori corretti
| anni | errore | correzione | fonte |
|---|---|---|---|
| 1850–1855 | Voghera e l'Oltrepò Pavese austriaci | Regno di Sardegna | IST-1861 |
| 1850–1855 | Gaeta, Cassino, Sora senza Stato (circa 2.200 km²) | Due Sicilie | IST-1861 |
| 1850–1855 | Pontremoli modenese | Parma | T-1844 |
| 1850–1865 | Cittaducale, Leonessa, Amatrice pontificie | Due Sicilie, poi Sardegna e Italia | IST-1861 |
| 1860–1865 | Rieti pontificia | Sardegna, poi Italia | IST-1861 |
| 1870–1915 | Cortina, Cervignano, Aquileia, Tarvisio italiane | Austria-Ungheria | IST-1871, IST-1921 |
| 1850–1855 | Benevento e Pontecorvo parte delle Due Sicilie | Stato Pontificio | WS-ITA, COMUNI-IT |
| 1850–1945 | Tenda, Briga, Moncenisio, Valle Stretta, Chaberton francesi | Regno di Sardegna (fino al 1860), poi Regno d'Italia | T-1860, FRUS-AREE, T-1947-SINTESI |
| 1920–1940 | Fiume assente | Stato libero (1920), Regno d'Italia (1925–1940) | T-1920, T-1924 |
| schede | Pace di Vienna datata 12/10/1866 (en.wikipedia) | 3/10/1866 | T-1866 |
| schede | italia-1925: «massima estensione in Europa» | frase tolta (non vera: nel 1941–43 ci furono altre annessioni) | — |
| schede | italia-1945: ufficiale alleato «in charge» a Tenda | ufficiale di collegamento | FRUS-TENDA |
| 1800–1845 | Francia e Svizzera «Not yet researched» (circa 573.000 km²) | disegnate | OHM |
| 1800–1815 | una parte del Ginevrino segnata svizzera | Francia fino al 1810, Sardegna nel 1815 | DSS-COMMUNES |
| 1815–1845 | Mentone e Roccabruna sarde | Monaco | GOV-MC |
| 1870–1915, 1940 | Alto Reno (Colmar, Mulhouse) francese: circa 3.500 km² | Alsazia-Lorena | OHM, T-1871 |
| 1870 | nessuna zona occupata fuori dall'Alsazia-Lorena | zona dei governatorati tedeschi | GG-1870 |
| 1915 | fronte sbagliato: Verdun occupata; Lens, Noyon, Roye, Saint-Mihiel, Bapaume, Senones francesi | nuova linea | WWI-OCC |
| 1940 | linea di demarcazione sbagliata: Angoulême, Libourne, Mont-de-Marsan, Moulins, Dole, Gex libere; Loches, Montmorillon, Thonon occupate | nuova linea | WP-LIGNE |
| 1940 | zona italiana assente | disegnata | PANICACCI |
| 1850–2025 | valle di Dappes e Noirmont | scambio applicato | T-1862-DAPPES |
| 1800–1845 | Belgio, Paesi Bassi e Lussemburgo «Not yet researched» | disegnati | OHM |
| 1850–1915, 1940 | confine Belgio–Germania su un meridiano (circa 6,0 E) | linea del 1815–1839 | OHM |
| 1920–2025 | Raeren, Elsenborn e parte delle Hautes Fagnes tedesche (circa 120 km²) | Belgio | OHM |
| 1850–2025 | Echternach tedesca; confine Lussemburgo–Germania spostato | Lussemburgo | OHM |
| 1850–2025 | confine Paesi Bassi–Germania spostato di 1–2 km (circa 100 km² tolti ai tre Stati in tutto) | nuova linea | OHM |
| 1915 | Belgio libero disegnato come un rettangolo; Diksmuide e Messines libere | linea dell'Yser | BRETON, WWI-YSER |
| 1915 | Lussemburgo «German-administered» | «German-occupied»: governo rimasto in carica | WP-LUXWW1 |
| 1940 | annessi alla Germania solo i cantoni del 1920 | anche Welkenraedt, Montzen, Beho e altri | CAMERA-BE, OHM |
| 1950–1960 | Elten e Selfkant tedeschi | Paesi Bassi | WP-ANNESSI |
| 1850–1945 | tre Stati senza scheda | schede nuove | — |

- Iberia, 1850–2025: Miranda do Douro, Vilar Formoso, Barrancos, Juromenha, Caia e Tourém erano spagnole; Salvaterra de Miño, Arbo, Goián e Feces de Abaixo portoghesi. Corretto con OHM. Farga de Moles era andorrana.
- Iberia: Couto Misto già spagnolo nel 1850; Gibilterra di 2,7 km²; Ceuta di 41 km² (ora 31,5, contro 19 reali) e già ampliata nel 1850.
- Trenta nomi dei blocchi Italia e Francia senza gruppo di colore: aggiunti `GROUP` e `KEYS` in `frammenti_iberia.py`, nessuna linea toccata.
- `punti_francia.csv`: Llívia nel 1800–1845 era attesa «Not yet researched»; ora «Kingdom of Spain» (10 righe).
- `mappa.py aggiorna` spostava di una maglia qualche vertice dei confini da non toccare: ora c'è l'opzione `fermo`.
- Marocco 1850–1910: usava il confine di oggi (414.000 km²), compresa Tarfaya, a sud del Draa.
- 1885–1890 e 1915: «Spanish Sahara» di 178.274 km² e «Sahrawi tribes» di 90.755 km² divisi con la linea del muro del 1987. Dal 1920 al 1930 era spagnolo tutto l'interno, occupato solo nel 1934.
- 1895–1910: 40.600 km² di Sahara Occidentale dati ai Tuareg. 1915: Capo Juby dato ai Tuareg e Tangeri vuota.
- 1910: Casablanca, la Chaouia e Oujda segnate indipendenti. 1915–1930: Atlante, Tafilalt e sud segnati francesi.
- 1915–1955: confine tra le due zone con archi inventati (Ouezzane spagnola). Capo Juby e Ifni erano rettangoli.
- 1960–1965: tutta Ifni segnata spagnola. 1980–1985: muro del 1987 già presente.
- «Spanish Morocco» era due volte nei dati, una senza la Spagna: ora ha un solo gruppo.
| 1800 | Stato dei Presidi e Giannutri toscani | Regno di Napoli | WP-PRESIDI |
| 1805–1810 | Trient e Champex svizzeri | Vallese, poi Francia | OHM |
| 1850–1855 | enclave austriaca a ovest di Pavia | Regno di Sardegna | — |
| 1920–1940 | confine Italia–Jugoslavia, Zara | linea di Rapallo | OHM, T-1920 |

- Senegambia 1850–1885: «Senegal (France)» di 184.900 km² e Casamance tutta portoghese. La Francia aveva solo posti, il Portogallo solo Ziguinchor.
- Senegambia 1850–1890: la Gambia aveva già la forma di oggi. Erano poche località; protettorato dal 28/12/1894.
- Mauritania 1850–1900: due blocchi inventati («Adrar and Tagant», «Trarza, Brakna and Hodh»). Ora quattro emirati, lo Hodh e il nord.
- 1905: Tagant segnato indipendente. 1905–1940: Hodh in Mauritania. 1910–1930: tutto il nord segnato francese.
- 1800–2025: Kaédi in Senegal, Waoundé in Mauritania, e la lingua di terra a sud di Saint-Louis in Mauritania.
- Pezzetti sotto 8 km² oltre i confini con Mali, Guinea-Bissau e Sahara, che prima del 1895 avevano ancora i nomi vecchi: dati al vicino.

## 5. Aperto
- 1915: parti di Ampezzo e del Friuli austriaco occupate dall'Italia dal maggio 1915. Ora sono segnate austriache.
- 1940: zona di occupazione italiana: risolta nel blocco Francia.
- Repubblica di Cospaia (fino al 1826) e Città del Vaticano: troppo piccole per la griglia.
- 31/12/1805 (risolto, regola 2): Veneto di terraferma, Trento, Trieste e Istria erano occupati dai francesi (in Tirolo poi dai bavaresi). Venezia città aveva ancora gli austriaci fino a gennaio 1806 ed è segnata con il resto del Veneto. La contea di Pisino è segnata occupata come il resto del litorale.
- Punto di controllo «Piombino» spostato a 10,60 E 42,97 N: quello iniziale cadeva in mare (errore di chi ha scritto i punti, non della mappa).
- 31/12/1800: Mantova fortezza ancora austriaca (ceduta a inizio 1801), segnata Cisalpina; Trento segnata austriaca (francesi dal 7/1/1801).
- Elba 1805–1810 segnata tutta francese. Feudi estensi di Lunigiana segnati Modena già nel 1815. Casola toscana fino al 1841/1849. Aggiustamenti Parma–Modena del 1847 sull'Enza ignorati.
- 1815–1845: Francia, Svizzera e Monaco dentro l'area sono senza scheda; lo stesso vale per la Svizzera nel 1800–1810 (risolto nel blocco Francia).
- Mappe 1800–1845: fuori dall'area di lavoro l'Europa resta «Not yet researched», quindi Francia e Austria appariranno solo in parte.
- Confine italo-francese del 1860–1947: non sono disegnate le zone italiane dell'alta Tinée, Vésubie e Roya (Mollières, Piena, Libri ecc.), circa 300 km² (580 nel promemoria francese contro 270 disegnati).
- Il confine Italia–Francia della mappa è spostato di 1–5 km verso ovest rispetto a ISTAT e ai comuni, anche negli anni recenti. Corrette solo le zone cedute nel 1947.
- 1945 e 1950: Gorizia città risulta jugoslava (la linea è circa 1 km a ovest). Era così già nella pagina di partenza. La scheda zonaA-1945 resta senza spunta.
- 1920–1925: piccole chiazze del Regno dei Serbi, Croati e Sloveni dentro il Carso e l'Istria italiani, un'enclave triangolare vicino a 14,16 E 45,45 N, e un tratto di confine rettilineo a 14,43 E. Erano già nella pagina di partenza.
- Fiume coperta dalla costa 1:50m: **risolto il 31/12/2026** con la costa unica.
- 1950, Zona B di Trieste: contorno grossolano, con un bordo rettilineo a sud. Spunta verde tolta nel controllo del 30/12/2026.
- 1945, Zona A: disegnata solo fino a circa 46,0 N. Da confrontare con il tracciato della Linea Morgan lungo l'alto Isonzo.
- Controllo del 30/12/2026 con ISTAT 1951: lungo il confine francese 376 km² in più e 105 in meno, lungo quello orientale 20 in più e 223 in meno. Differenza media intorno a 1 km.
- Controllo del blocco 2 (30/12/2026): pezzi sotto gli 8 km² assegnati allo Stato vicino (al massimo 137 km² per anno). Corretti nel 1800–1810 la zona di Bazzano e Valsamoggia (101 km², era pontificia), il confine dell'Ossola e la Capraia (ligure nel 1800). Le correzioni sono in `index.html`, non nei file di `nuovi/`.
- 1810: 33 km² in Lunigiana (9,78 E 44,25 N) segnati Regno d'Italia dentro l'Impero francese: da verificare.
- 1800–1810: confronto con la carta dei dipartimenti del 1812 (FN-1812) ancora da fare.
- Francia: la maschera italiana contiene Mentone, Roccabruna e un lembo del Ginevrino. Sono gli unici punti già chiusi che il blocco francese cambia; il confine con l'Italia di oggi resta identico.
- Monaco è disegnato circa 15–19 km² invece di 2, e spostato verso ovest: difetto già presente nella mappa.
- 1815–1825: quattro pezzi di 5–7 km² al confine con la Prussia (convenzione del 1829) non disegnati: da fare con la Germania.
- Rhäzüns (64 km², signoria austriaca fino al 1819) segnata svizzera: faceva parte delle Tre Leghe.
- 1810: il Ticino, occupato dalle truppe del Regno d'Italia, resta svizzero: il cantone continuava a governare (interpretazione).
- 1815: occupazione alleata della Francia (fino al 1818) non disegnata: l'amministrazione restava francese.
- 1860: Mentone e Roccabruna segnate francesi, anche se la cessione formale è del 2/2/1861.
- Zone interdette del 1940 e zona annessa all'Alto comando di Bruxelles: solo la seconda è disegnata, com'era già.
- Scheda Fricktal: il periodo ora parte dal 1799 (truppe francesi, WP-FRICKTAL); Campo Formio (1797) è la base giuridica. Il DSS non dà la data di inizio dell'occupazione.
- Controllo nel browser del blocco Francia: fatto senza i fiumi, i laghi e la costa di Natural Earth (CDN non raggiungibile). Da guardare sulla pagina pubblicata.
- Moresnet neutrale (3,5 km², 1816–1919): sotto soglia. È compresa nella zona di Eupen, quindi prussiana e poi tedesca.
- Benelux 1830–1835: cittadella di Anversa (olandese fino al dicembre 1832) e forti di Lillo e Liefkenshoek non disegnati. Nel raggio della fortezza di Lussemburgo (quattro leghe, poi due dal 20/5/1831) fr.wikipedia dà l'autorità al granduca, DERIDDER al Belgio: seguito DERIDDER.
- Granducato di Lussemburgo 1815–1825 disegnato a parte, con tinta chiara olandese: era uno Stato proprio, ma governato come una provincia del regno.
- Pezzo staccato del Lussemburgo del 1815 vicino a Sugny (circa 32 km², 4,9 E 49,82 N): da OHM, non verificato.
- Zuiderzee: la mappa la tratta come terra in tutti gli anni; polder e chiusura del 1932 non disegnati. Difetto già presente.
- Baarle-Hertog: resta un solo pezzetto, com'era nella mappa.
- Piccole annessioni belghe del 1949 (Losheim, Bildchen) e Kammerwald (547 ettari, Lussemburgo, 1949–1959): non disegnate, manca la geometria. Duivelsberg (3 km²) e Suderwick sotto soglia.
- 1920: gli ultimi ritocchi del confine presso Monschau sono successivi al 31/12/1920; la linea usata è unica per 1920–1935.
- 1800–1825: i possedimenti olandesi fuori d'Europa hanno ancora il nome «Netherlands» e nessuna scheda.
- Germania: quando si farà, il confine con Belgio, Paesi Bassi e Lussemburgo è già quello di OHM e non va rifatto.
- 1815–1845: la striscia di Eupen (prussiana) è colorata mentre il resto della Germania è grigio: si sistema con la Germania.
- Scheda «Belgium (German military administration)» 1940: il periodo 1940–1944 non dice che dal 18/7/1944 l'amministrazione divenne civile.
- Confine franco-spagnolo: otto punti dei Pirenei, circa 1,5 km² in tutto, cambiano di al massimo una maglia, perché lì la vecchia linea incrociava sé stessa. Nessuna località cambia Stato.
- Confine franco-spagnolo (blocco chiuso, non toccato): Luzaide/Valcarlos risulta francese e Pas de la Casa (Andorra) francese. Da correggere se si riapre quel confine.
- 1835: zona carlista non disegnata, nessuna fonte letta dà la linea. Possibile fonte: Bullón de Mendoza (1992), non consultato.
- 1875: Guetaria, governativa e isolata, sotto soglia. Balmaseda carlista fino a gennaio 1876.
- 1825: guarnigioni francesi considerate presenza militare, non amministrazione (interpretazione): nessuna zona disegnata.
- 1810: Morella (presidio francese) e l'assedio di Astorga non disegnati. Nel 1810 non sono controllati dodici punti di confine o di Huelva, per mancanza di fonti.
- La Contienda di Moura (123 km², indivisa fino al 1893): manca la geometria, usata la linea di oggi. Stesso limite per i villaggi promiscui del 1864 (Soutelinho, Cambedo, Lama de Arcos).
- Le linee OHM del confine Spagna–Portogallo non dichiarano la fonte: controllate solo con le località.
- Andorra: 449 km² contro 468, per il lato francese. Su History of Andorra la restaurazione napoleonica è del 1809, altrove del 1806: la scheda non dà l'anno.
- Ceuta 31,5 e Melilla 19,6 km² contro 19 e 12,3: la costa della mappa è semplificata. Fino al 1845 il Marocco è grigio. Isole Chafarinas spagnole solo dal 1850 (occupate nel 1848).
- Strisce del colore vicino lungo la costa (Bilbao, Irún, Ceuta, Liguria): **risolto il 31/12/2026** con la costa unica (METODO, «Costa»).
- 1940–1975: il nome resta «Spain», com'era nella mappa, e non «Spanish State».
- Marocco 1800–1880: Tazerwalt e Oued Noun quasi indipendenti, ma nessuna fonte letta dà i limiti: solo nel testo. Possibile fonte: P. Pascon, La maison d'Iligh.
- 1905: governo rivale di Bou Hmara tra Melilla e Oujda non disegnato, manca la linea. Possibile fonte: R. Dunn, Middle Eastern Studies 1981.
- 1904–1910: posti francesi a Berguent e nell'alto Guir prima del 1907, e presenza spagnola intorno a Melilla (Nador, Selouane, dal 1909), non disegnati: manca una linea nelle fonti lette. Nador e Selouane non sono controllati nel 1910.
- 1895–1910: dopo l'accordo del 1895 Tarfaya era riconosciuta al sultano; il limite resta al Draa perché le fonti lette non dicono che la amministrasse.
- 1915 e 1920: Rif e Jebala non ancora sottomessi agli spagnoli. Le fonti dicono che il controllo fu pieno solo dal 1927, ma nessuna dà la linea: la zona resta tutta spagnola.
- 1925: le «macchie» di Taza e del Tichoukt, non sottomesse fino al 1926, non sono disegnate. Fronte del Rif nella zona francese molto approssimato.
- 1915–1920: le due piccole aree non sottomesse a nord di Agadir vengono da OHM, senza conferma.
- 1930: nessuna carta del fronte trovata; la linea viene dai nomi dei posti. Da confrontare con una carta della «pacificazione» (Service géographique du Maroc).
- Confine con l'Algeria nell'Ottocento: usata la linea di oggi, uguale a OHM. Il trattato di Lalla Maghnia (1845) non è stato letto; a sud il confine non era definito. Tuat (annesso nel 1901), Béchar (1903) e Tindouf stanno nell'area Algeria.
- 1905–1930: cerchio di «Tuareg and Saharan peoples» intorno a Tindouf, da rivedere con l'Algeria.
- Ahfir risulta algerina di circa 1 km, anche in OHM: la città è sul confine.
- 1912: il testo del trattato franco-spagnolo non è stato letto; il limite sul 35° parallelo presso Larache è da verificare.
- 1980: guarnigioni marocchine isolate (Guelta Zemmour, Bir Anzarane) non disegnate.
- 1990–2015: Guerguerat è a circa 700 m dalla linea del muro, sotto la precisione della griglia: non controllata.
- Quota a est del muro: 33% nella mappa (Natural Earth), circa 20% per molte fonti. Da confrontare con una carta MINURSO.
- La Güera 1980–2025: avamposto mauritano, 31 km² simbolici; nessuna fonte letta conferma la situazione anno per anno.
- Controllo nel browser: fatto con costa, fiumi e laghi di Natural Earth, senza il rilievo Esri (non raggiungibile).
- **Costa unica (31/12/2026).** Aggiunte 48 isole (`dati/isole.geojson`); il Caspio, che nei dati era terra senza padrone, è diventato mare; macchioline vuote sotto 5 km² date al vicino in tutto il mondo (circa 2.000 km² per anno in totale); macchie grigie e schegge costiere tolte nelle zone chiuse. Nessuna linea esistente è cambiata.
- Isole aggiunte: verificate Ponza, Capri, Tremiti, Giannutri, Plavnik, Cazza, Sansego (fonti sotto). Le altre seguono il punto di riferimento.
- **Confine di Rapallo 1920–1940: risolto il 31/12/2026.** La linea era sbagliata in più punti, non solo nelle tre enclavi: Circhina, Monte Nevoso e la zona a est di Idria risultavano jugoslave, Castua italiana, Zara grande il doppio. Ora è quella di OHM (`strumenti/ritocchi_italia.py`).
- **Senegambia, da completare.** Date note ma non trovate nelle fonti lette: Dagana (circa 1821), Podor (1854), Kaolack e Joal (1859), Thiès (1864). I posti sono disegnati, le date vanno confermate.
- Senegambia: linee dei regni solo da carte di Wikipedia, tramite OHM. Da confrontare con l'Atlas du Sénégal (Jeune Afrique) o una carta di Faidherbe.
- WP-CONQ dà la presa inglese di Gorée nel 1803, WorldStatesmen il 4/4/1800 e di nuovo il 9/3/1804: seguito WorldStatesmen, più preciso.
- Ceded Mile: la pagina di WorldStatesmen, così come è stata letta, parla della riva sud; la riva di Barra è quella nord, usata qui. Larghezza disegnata circa 1,8 km.
- Capo Verde 1800–1855: i Lebu erano di fatto autonomi dal Cayor, ma nessuna fonte letta dà limiti: segnato Cayor.
- 1855: El Hadj Umar tenne il Bundu per un periodo nei primi anni Cinquanta; nessuna fonte dice chi lo controllava il 31/12/1855. Segnato Bundu.
- 1865: Ma Ba Diakhou su tutto il Saloum (riconosciuto dai francesi nell'ottobre 1864), ma la parte occidentale gli sfuggiva. Mamadou Lamine (febbraio 1886–dicembre 1887): nessun 31/12 delle mappe.
- 1860–1890: Dimar, Damga e Toro annessi per trattato; quanto fossero davvero amministrati non è chiaro (ANNALES parla di «anomalia»). L'entroterra del Ferlo è assegnato alla provincia più vicina.
- 1870–1885: del «nord del Cayor» rimasto francese (UNESCO-7) non c'è il limite: disegnato solo il Gandiole. Mancano la fascia costiera e i posti della linea telegrafica.
- 1875: Lat Dior tenne anche il Baol; date esatte non trovate, i due regni restano separati. Protettorato sul Baol: anno esatto da confermare (1883–85).
- 1860–1900: riva destra del Senegal. A est di Boghé segnata Futa Toro fino al 1890, poi Senegal fino al 1904. Guidimakha: passaggio alla Francia intorno al 1891 da confermare.
- 1895–1900: bassa Casamance segnata fuori dal controllo francese, dal 1905 Senegal. La resistenza di alcuni villaggi continuò fino agli anni Dieci: manca una linea. Possibile fonte: C. Roche, Histoire de la Casamance.
- 1895–1900: Fuladu a sud del Gambia segnato con il nome del protettorato francese, anche se la zona spettava alla Gran Bretagna dal 1889.
- 1895–1910: nello Hodh meridionale il Sudan francese aveva già influenza (Nioro, Goumbou); nessuna linea trovata, segnato indipendente fino al 1912.
- 1910–1930: limite nord del controllo francese a 22,2° N, indicativo. GRDR dà la fine della conquista nel 1932, HALSHS-BLANC nel 1934–35.
- 1924–1946: circoscrizione di Dakar separata dal Senegal, non disegnata (sempre francese). Gorée staccata 1854–1859: idem.
- 1945–1960: confine Mauritania–Mali di oggi. Il trattato di Kayes del 16/2/1963 lo ritoccò «leggermente»: geometria precedente non trovata.
- Casamance dal 1982: nessuna fonte delimita le zone dei ribelli, non disegnate.
- **Per la zona del Mali:** «Médine/Kayes (French protection)» compare solo dal 1855 al 1880 e il «Tukulor Empire» già nel 1850: da rivedere. Confine Mauritania–Mali e Senegal–Mali: la mappa differisce da OHM in alcuni tratti (circa 420 km² a 6,3° O 22,7° N; 265 km² a 9,3° O 15,6° N).
- **Per la zona della Guinea-Bissau:** nel 1850–1905 l'interno è un cerchio; Kaabu e Fuladu continuano a sud del confine.
- Controllo nel browser della Senegambia: fatto con fiumi e laghi di Natural Earth, senza il rilievo Esri (non raggiungibile).
