# Roma non ha sempre la stessa luce

*31 dicembre 2026 · Devlog 04 · Direzione artistica*

Alle nove del mattino il Gianicolo guarda una Roma ancora fresca di luce. Al crepuscolo lo stesso panorama si riempie di colori ambrati e violetti. La città è la stessa, eppure l'atmosfera cambia completamente.

## Il tempo si dipinge

Nel lavoro sulla QA47.7 abbiamo scelto di aggiungere due nuove tavole mattutine del Gianicolo. Non basta schiarire un fondale serale: occorre ripensare il cielo, la direzione e l'intensità delle ombre, i riflessi sulle superfici e le finestre in lontananza. I lampioni devono raccontare l'ora del giorno, non brillare sotto il sole.

![Terrazza del Gianicolo, mattina e crepuscolo](media/gianicolo-terrazza-comparison.webp)
*La stessa terrazza alle 09:00 e al crepuscolo: due tavole illustrate, non catture di gioco.*

## Lo stesso punto di vista, un altro momento

Per il panorama del Gianicolo abbiamo conservato l'inquadratura, le proporzioni dell'architettura e la posizione degli elementi interattivi. La luce cambia, ma il giocatore può riconoscere e ritrovare i luoghi che ha già esplorato.

![Panorama del Gianicolo, mattina e crepuscolo](media/gianicolo-panorama-comparison.webp)
*Lo stesso panorama in due momenti del giorno. I lampioni e le luci della città acquistano risalto soltanto verso sera.*

Le due nuove tavole hanno ricevuto una valutazione artistica interna di 9,0 e 9,1 su 10. Le 18 verifiche browser dei fondali, su tre fasi di luce e tre risoluzioni, hanno avuto esito positivo. Nel controllo finale della QA47.7 abbiamo verificato nuovamente entrambe le immagini mattutine; complessivamente la versione ha superato 614 test automatici, distribuiti in 111 suite.

## Un piccolo dettaglio che conta su schermi grandi

Abbiamo lavorato anche alla nitidezza di Nina. Il disegno mantiene una definizione maggiore su desktop, con risorse da 640 e 416 pixel secondo la vista, mentre sui dispositivi mobili si mantiene quella da 380 pixel. L'obiettivo è conservare i dettagli del tratto senza caricare inutilmente gli schermi più piccoli. Le 32 verifiche browser desktop e mobile e il controllo finale sono riusciti: non equivalgono a un collaudo umano o su un telefono fisico.

*Roma cambia luce. Nina continua a esplorarla.*
