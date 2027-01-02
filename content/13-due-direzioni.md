# Due direzioni, un passo credibile

*2 gennaio 2027 · Devlog 13 · Animazione*

Se Nina cambia direzione, non basta invertire un disegno. La borsa, il movimento delle braccia e l'alternanza dei piedi devono restare coerenti con il personaggio. Vogliamo che ci si possa concentrare su Roma, senza che la camminata sembri uno sprite trascinato lungo il fondale.

## Due camminate, non una copia specchiata

Dagli studi Veo già realizzati su fondo verde abbiamo selezionato due sequenze indipendenti: 29 fotogrammi per la direzione destra e 35 per la sinistra. Il verde è stato rimosso, gli appoggi registrati su un punto stabile e le immagini raccolte in atlanti compatti. Non abbiamo inventato fotogrammi intermedi né specchiato il personaggio.

![Due ritagli reali di Nina mentre cammina verso destra e verso sinistra](media/v6-nina-camminate-in-scena.webp)
*Due ritagli da scene diverse, privi di testo narrativo. Le anteprime animate sono mute.*

## Il passo segue la strada

Nel gioco, il ciclo è legato alla distanza percorsa, non semplicemente a un cronometro. La prospettiva del fondale continua a stabilire la dimensione di Nina; il passo e i suoi contatti seguono il terreno. Quando si ferma, torna alla posa abituale. L'opzione di movimento ridotto conserva il comportamento accessibile, senza caricare i nuovi atlanti.

Abbiamo verificato cinque casi guidati nei formati desktop e touch emulato, anche su un tragitto più lungo. Sono prove tecniche della versione 0.10.0 in lavorazione, non playtest alla cieca né una valutazione umana definitiva. Restano da rifinire le transizioni, le animazioni con gli oggetti e il repertorio degli altri personaggi.
