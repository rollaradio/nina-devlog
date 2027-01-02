# Una città da esplorare, non una lista di tappe

*2 gennaio 2027 - Devlog 14 - Esplorazione e regia*

Roma deve poter essere vissuta anche quando non si sta cercando qualcosa di preciso. Nella 0.10.0 in lavorazione stiamo trasformando la navigazione: percorsi collegati tra loro, indizi da osservare sul posto, meno indicazioni persistenti sulla tavola.

## La piazza torna protagonista

Nina può camminare sul pavimento della scena, raggiungere i passaggi laterali e utilizzare le risorse visibili nel fondale. Le uscite vicine si possono consultare quando serve. La possibilità di seguire un indizio rimane, senza trasformare ogni passeggiata in una sequenza obbligata di comandi.

![Piazza Navona durante una prova di esplorazione libera](media/v6-navona-esplorazione.webp)
*Una schermata effettiva del gioco in lavorazione, senza testo narrativo.*

Il sistema mantiene anche gli spostamenti in metropolitana: si entra, si convalida il biglietto, si arriva e si esce. Un tragitto rapido è proposto soltanto fra fermate conosciute. Esplorare non significa sbloccare automaticamente indizi.

## La porta prima della stanza

Abbiamo rivisto un breve raccordo di ingresso. Prima di trovarsi all'interno, Nina attraversa il pianerottolo, con lo stesso personaggio animato e la stessa prospettiva del gioco. Non è un video separato e non ci sono zoom improvvisi. Si può saltare, oppure omettere scegliendo il movimento ridotto.

![Nina attraversa il pianerottolo con il renderer di gioco](media/v6-androne-renderer.webp)
*Fotogramma reale del nuovo raccordo, senza anticipazioni della trama.*

Le verifiche tecniche mirate su desktop e touch emulato sono superate. Il nuovo modo di esplorare e i raccordi non sono ancora il prodotto finale: restano da consolidare i collegamenti guidati e da valutare il ritmo in una partita alla cieca.
