# Nina e la Porta Alchemica — devlog

Diario pubblico illustrato di sviluppo, a cura di RollaRadio. Il repository del gioco è separato. Non è distribuita una build pubblica da questo sito.

## Aggiornamenti

1. Inserire testo in `content/` in Markdown.
2. Aggiornare le informazioni editoriali in `tools/build.py`.
3. Le sole immagini previste sono elencate in `media/manifest.json`; copiare i file selezionati in `media/`.
4. Eseguire `python3 tools/build.py` e verificare la cartella `docs/`. Il build non richiede dipendenze esterne.

Per pubblicare, configurare GitHub Pages con sorgente **Deploy from a branch**, ramo **main**, cartella **/docs**. Il sito usa link relativi e funziona anche sotto `/nina-devlog/`. Non aggiungere immagini o dati del repository privato senza revisione.

Preview: `python3 -m http.server 8000 -d docs`.

Verifiche statiche: `python3 tools/check.py`. Le immagini sono WebP originali selezionate per il devlog; i confronti sono composti con CSS per mantenere le tavole integre.
