#!/usr/bin/env python3
"""Build a dependency-free static GitHub Pages site from the editorial Markdown."""
from pathlib import Path
import html, json, shutil, re
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs'; MEDIA=ROOT/'media'
OUT.mkdir(exist_ok=True)
manifest=json.loads((MEDIA/'manifest.json').read_text())
files={x['file'] for x in manifest['images']}
available={f for f in files if (MEDIA/f).is_file()}
(OUT/'media').mkdir(exist_ok=True)
for f in available: shutil.copyfile(MEDIA/f,OUT/'media'/f)
metadata=[
    dict(slug='roma-cambia-con-il-tempo',path='01-roma-cambia.md',number='01',title='Roma cambia con il tempo',date='30 dicembre 2026',category='Direzione artistica',summary='Quattro atmosfere, nuove tavole del Colosseo e la luce di Roma che segue il corso dell’indagine.'),
    dict(slug='un-avventura-da-scoprire',path='02-un-avventura-da-scoprire.md',number='02',title='Un’avventura da scoprire, non da subire',date='31 dicembre 2026',category='Dietro le quinte',summary='Una prova alla cieca, un mistero risolto e il lavoro necessario per far nascere la curiosità senza imposizioni.'),
    dict(slug='una-metropolitana-che-sembra-roma',path='03-una-metropolitana-che-sembra-roma.md',number='03',title='Una metropolitana che sembra davvero Roma',date='31 dicembre 2026',category='Direzione artistica',summary='Tornelli, scale mobili e banchine: come costruire un percorso credibile, leggibile e riconoscibile sotto la città.'),
    dict(slug='roma-non-ha-sempre-la-stessa-luce',path='04-roma-non-ha-sempre-la-stessa-luce.md',number='04',title='Roma non ha sempre la stessa luce',date='31 dicembre 2026',category='Direzione artistica',summary='Il Gianicolo alle nove del mattino e al crepuscolo: la stessa città, due atmosfere dipinte e un tratto più nitido su desktop.'),
    dict(slug='roma-si-riconosce-dai-dettagli',path='05-roma-si-riconosce-dai-dettagli.md',number='05',title='Roma si riconosce dai dettagli',date='31 dicembre 2026',category='Direzione artistica',summary='Ottaviano, Borgo e Piazza Pia: dettagli architettonici, luce e materiali danno identità alla Roma illustrata.'),
    dict(slug='nina-prende-vita',path='06-nina-prende-vita.md',number='06',title='Nina prende vita',date='31 dicembre 2026',category='Animazione',summary='Camminata, gesti quotidiani e piccoli dettagli: come l’animazione trasforma un disegno in un personaggio.'),
    dict(slug='sotto-roma-tra-pietra-e-inchiostro',path='07-sotto-roma.md',number='07',title='Sotto Roma, tra pietra e inchiostro',date='31 dicembre 2026',category='Direzione artistica',summary='Banchine più credibili e il segno delle acqueforti: spazio, movimento e chiaroscuro sotto la città.'),
    dict(slug='meno-interfaccia-piu-roma',path='08-meno-interfaccia.md',number='08',title='Meno interfaccia, più Roma',date='1 gennaio 2027',category='Interfaccia e regia',summary='Una nuova interfaccia in prova, dialoghi nella scena e più spazio per la Roma illustrata.'),
    dict(slug='roma-si-attraversa-un-passo-alla-volta',path='09-roma-si-attraversa.md',number='09',title='Roma si attraversa, un passo alla volta',date='1 gennaio 2027',category='Regia e ambienti',summary='Brevi transizioni illustrate, prospettive Metro più chiare e un movimento coerente tra gli ambienti.'),
    dict(slug='il-segno-riprende-vita',path='10-il-segno-riprende-vita.md',number='10',title='Il segno riprende vita',date='1 gennaio 2027',category='Direzione artistica e interazione',summary='Il tratteggio delle acqueforti ritrova definizione su desktop, mentre continua il lavoro sui gesti di Nina.'),
    dict(slug='gli-strumenti-di-nina-senza-rumore',path='11-gli-strumenti-di-nina.md',number='11',title='Gli strumenti di Nina, senza rumore',date='2 gennaio 2027',category='Interfaccia e accessibilità',summary='Dialoghi nella scena, cartina ingrandibile e nuovi salvataggi: la città resta al centro dell’esperienza.'),
    dict(slug='un-gesto-non-una-posa',path='12-un-gesto-non-una-posa.md',number='12',title='Un gesto, non una posa',date='2 gennaio 2027',category='Animazione',summary='Dal riferimento di Nina al gesto degli occhiali nella scena: un piccolo movimento fluido, da interrompere quando si vuole.'),
    dict(slug='due-direzioni-un-passo-credibile',path='13-due-direzioni.md',number='13',title='Due direzioni, un passo credibile',date='2 gennaio 2027',category='Animazione',summary='Due sequenze indipendenti, piedi sul terreno e il movimento che segue la distanza percorsa.'),
    dict(slug='una-citta-da-esplorare',path='14-citta-da-esplorare.md',number='14',title='Una città da esplorare, non una lista di tappe',date='2 gennaio 2027',category='Esplorazione e regia',summary='Passeggiate libere, percorsi collegati, metropolitana e raccordi con la stessa Nina animata.'),
    dict(slug='dietro-la-pietra-il-movimento',path='15-dietro-la-pietra.md',number='15',title='Dietro la pietra, il movimento',date='2 gennaio 2027',category='Animazione e regia',summary='Gradini, parapetti e pilastri nelle incisioni: appoggi credibili, posa di spalle e passaggi nascosti dal disegno.'),
    dict(slug='roma-si-ascolta',path='16-roma-si-ascolta.md',number='16',title='Roma si ascolta',date='2 gennaio 2027',category='Sound design e accessibilità',summary='Ambienti sonori che seguono il luogo, acqua e transizioni della metro; il giocatore sceglie i livelli audio.'),
    dict(slug='entrare-in-un-luogo',path='17-entrare-in-un-luogo.md',number='17',title='Entrare in un luogo, non apparirci',date='2 gennaio 2027',category='Regia e direzione artistica',summary='Arrivi brevi e camminati; le piazze e i monumenti ritrovano la loro composizione intera, dai piedi alla cupola.'),
    dict(slug='un-abito-diverso',path='18-un-abito-diverso.md',number='18',title='Un abito diverso, la stessa Nina',date='2 gennaio 2027',category='Direzione artistica e animazione',summary='Quattro direzioni indipendenti e un solo personaggio: gli studi del guardaroba entrano nei primi collaudi.'),
    dict(slug='la-citta-dentro-l-inquadratura',path='19-la-citta-dentro-l-inquadratura.md',number='19',title='La città dentro l’inquadratura',date='2 gennaio 2027',category='Direzione artistica e regia',summary='Nuove vedute di studio, prospettiva, pavimento dipinto e dettagli sonori legati alle azioni di Nina.'),
    dict(slug='una-luce-tra-le-mani',path='20-una-luce-tra-le-mani.md',number='20',title='Una luce tra le mani',date='2 gennaio 2027',category='Animazione e interazione',summary='Oggetti impugnati, gesti legati alla scena e luce sulle superfici: i primi collaudi della lanterna di Nina.'),
    dict(slug='la-citta-ha-un-ritmo',path='21-la-citta-ha-un-ritmo.md',number='21',title='La città ha un ritmo',date='2 gennaio 2027',category='Giocabilità e collaudo',summary='Indicazioni più leggibili, luce e orari coerenti, e una prima preview privata per il nuovo collaudo indipendente.')
]
def e(s): return html.escape(s,quote=True)
def header(p=''):
    return f'''<a href="#contenuto" class="skip">Vai al contenuto</a><header class="masthead"><div class="wrap"><a class="brand" href="{p}index.html"><span class="brand-symbol" aria-hidden="true"><span>✦</span></span><span>Nina<small>E la Porta Alchemica</small></span></a><nav class="nav" aria-label="Navigazione principale"><a href="{p}index.html">Home</a><a href="{p}index.html#devlog">Devlog</a><a href="{p}index.html#galleria">Galleria</a><a href="{p}index.html#roadmap">Roadmap</a></nav></div></header>'''
def footer(p=''):
    return f'''<footer class="footer"><div class="wrap"><span>© 2026 RollaRadio · Nina e la Porta Alchemica</span><span>Progetto indipendente in sviluppo · <a href="{p}index.html#devlog">Diario di sviluppo</a></span></div></footer>'''
def doc(title,description,body,p=''):
    return f'''<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="{e(description)}"><meta name="theme-color" content="#172c35"><title>{e(title)}</title><link rel="stylesheet" href="{p}style.css"></head><body>{header(p)}{body}{footer(p)}</body></html>'''
def image(name,alt,p='',klass='',lazy=True):
    return f'<img class="{e(klass)}" src="{p}media/{e(name)}" alt="{e(alt)}"'+(' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"')+'>' if name in available else ''
def comparison(items,p='',klass=''):
    if not all(name in available for name,_,_ in items): return ''
    return '<div class="'+e('comparison'+(' '+klass if klass else ''))+'">'+''.join(f'<a href="{p}media/{e(name)}" class="plate">{image(name,alt,p)}<span>{e(label)}</span></a>' for name,label,alt in items)+'</div>'
arco=[('arco-giorno.webp','Giorno','Arco di Costantino di giorno'),('arco-tramonto.webp','Tramonto','Arco di Costantino al tramonto'),('arco-ora-blu.webp','Ora blu','Arco di Costantino all’ora blu'),('arco-notte.webp','Notte','Arco di Costantino di notte')]
panorama=[('colosseo-giorno.webp','Prima · base diurna','Panorama diurno del Colosseo, QA41'),('colosseo-tramonto.webp','Dopo · tramonto','Panorama al tramonto del Colosseo, QA42')]
captions={
 '01-colosseo-tramonto.jpg':'Una delle nuove tavole del panorama esplorabile, così come è presente negli asset del gioco.',
 '02-arco-quattro-fasi.jpg':'Le quattro fasi dell’Arco: giorno e notte erano già presenti; tramonto e ora blu sono nuove tavole della QA42.',
 '03-panorama-prima-dopo.jpg':'Prima: base diurna usata anche per il tramonto nella versione precedente. Dopo: una tavola illustrata apposita. Confronto degli asset, non catture del renderer precedente.',
 'metro-tornelli-comparison.webp':'Prima e dopo: il disegno dei tornelli viene ripensato, conservando il gesto della convalida come parte del percorso.',
 'metro-scale-comparison.webp':'Confronto delle immagini dedicate alle scale mobili. Non sono catture di gameplay.',
 'metro-banchina-comparison.webp':'Confronto artistico della banchina, con l’uscita verso un percorso interno.',
 'gianicolo-terrazza-comparison.webp':'La stessa terrazza alle 09:00 e al crepuscolo: due tavole illustrate, non catture di gioco.',
 'gianicolo-panorama-comparison.webp':'Lo stesso panorama in due momenti del giorno. I lampioni e le luci della città acquistano risalto soltanto verso sera.',
 'ottaviano-prima-dopo.webp':'La versione precedente e quella nuova, alla stessa ora del giorno.',
 'ottaviano-notte-chiusura.webp':'La segnaletica e la grata spiegano attraverso l’immagine che l’accesso non è più disponibile.',
 'borgo-piazza-pia-mattina.webp':'Due luoghi diversi, un’unica direzione artistica: le nuove tavole del mattino.',
 'nina-studio-movimento-fermo.webp':'Studio illustrato di Nina da davanti, da dietro e durante un gesto quotidiano. Non è una registrazione di gioco.',
 'metro-spagna-studio-comparison.webp':'Prima e dopo: una tavola precedente e il fondale rivisto, non una registrazione di gioco.',
 'piranesi-dettaglio-acquaforte.webp':'Un dettaglio del fondale illustrato: struttura, chiaroscuro e segno inciso.',
 'navona-hud-essenziale.webp':'Cattura dal gioco in lavorazione: comandi e uscite a portata di mano, senza invadere il fondale. Seleziona l’immagine per ingrandirla.',
 'navona-dialogo-comparison.webp':'Due catture della stessa conversazione nella versione di lavoro, di giorno e di notte. Seleziona un’immagine per ingrandirla.',
 'androne-cammino-comparison.webp':'Due fotogrammi della stessa breve sequenza, catturati dal gioco in lavorazione. Seleziona un’immagine per ingrandirla.',
 'metro-regia-comparison.webp':'Due fondali illustrati della metropolitana, non catture di gameplay. Seleziona un’immagine per ingrandirla.',
 'acquaforte-tratto-comparison.webp':'Lo stesso ritaglio illustrato alla scala di visione desktop: prima dalla tavola precedente, dopo dal master nativo. Seleziona un’immagine per ingrandirla.',
 'v6-dock-salvataggi.webp':'Ritaglio del menu con i tre slot manuali, cattura di lavoro senza elementi narrativi',
 'v6-cartina-ingrandita.webp':'Cartina A/B ingrandita in una prova di interfaccia su viewport mobile emulato',
 'v6-nina-gesto-in-scena.webp':'Tre ritagli della stessa sequenza nel gioco in lavorazione: inizio, gesto degli occhiali e ritorno alla posa. La prova animata non contiene audio.',
 'v6-nina-camminate-in-scena.webp':'Due ritagli reali di gameplay in lavorazione, senza testo narrativo. Le prove animate non contengono audio.',
 'v6-navona-esplorazione.webp':'Una prova reale a Piazza Navona, con le sole uscite laterali e i comandi facoltativi.',
 'v6-androne-renderer.webp':'Nina attraversa il pianerottolo con la camminata e il renderer del gioco.',
 'v6-carceri-movimento.webp':'Ritagli reali: Nina sulle scale e dietro la pietra, senza trama o interfaccia.',
 'v6-audio-roma.webp':'Ritaglio reale della Roma illustrata, senza testo narrativo.',
 'v6-audio-mixer.webp':'Mixer effettivo della build in lavorazione, con livelli indipendenti.',
 'v6-arrivo-navona.webp':'Arrivo reale a Piazza Navona, tavola intera e piano di calpestio visibile.',
 'v6-arrivo-pantheon.webp':'Arrivo reale al Pantheon, cupola e pavimento nella stessa inquadratura.',
 'v6-nina-abito-studio.webp':'Studi del nuovo abito contemporaneo, quattro pose ferme e quattro pose di cammino: non gameplay.',
 'v6-nina-abito-metro.webp':'Ritaglio dal banco di collaudo Metro con abito di prova, senza elementi narrativi.',
 'v6-castello-studio-precedente.jpg':'Prima tavola di studio della veduta: illustrazione, non cattura di gioco.',
 'v6-castello-studio-rivisto.webp':'Tavola rivista di Castel Sant’Angelo e del ponte, ispirata a incisioni d’epoca. Illustrazione, non cattura di gioco.',
 'v6-lanterna-presa.webp':'Ritaglio di gioco: impugnatura della lanterna, posa sperimentale.',
 'v6-lanterna-riflesso.webp':'Ritaglio di gioco: Nina si abbassa vicino all’acqua, posa sperimentale.',
 'v6-metro-sera-preview.webp':'Cattura del collaudo: ingresso Metro aperto alla sera, destinazione leggibile e personaggio visibile.'
}
def visual(key,p=''):
    if key=='01-colosseo-tramonto.jpg':
        pic=image('colosseo-tramonto.webp','Panorama illustrato del Colosseo al tramonto',p)
        inner=f'<a href="{p}media/colosseo-tramonto.webp">{pic}</a>' if pic else ''
    elif key=='02-arco-quattro-fasi.jpg': inner=comparison(arco,p)
    elif key=='03-panorama-prima-dopo.jpg': inner=comparison(panorama,p)
    elif key=='metro-tornelli-comparison.webp': inner=comparison([
        ('metro-tornelli-prima.webp','Prima','Ingresso e tornelli, tavola precedente'),
        ('metro-tornelli-dopo.webp','Nuova tavola','Ingresso e tornelli, nuova tavola')],p)
    elif key=='metro-scale-comparison.webp': inner=comparison([
        ('metro-scale-prima.webp','Prima','Scale mobili, tavola precedente'),
        ('metro-scale-dopo.webp','Nuova tavola','Scale mobili, nuova tavola')],p)
    elif key=='metro-banchina-comparison.webp': inner=comparison([
        ('metro-banchina-prima.webp','Prima','Banchina, tavola precedente'),
        ('metro-banchina-dopo.webp','Nuova tavola','Banchina, nuova tavola')],p)
    elif key=='gianicolo-terrazza-comparison.webp': inner=comparison([
        ('gianicolo-terrazza-mattina.webp','09:00 · Mattina','Terrazza del Gianicolo alla luce del mattino'),
        ('gianicolo-terrazza-crepuscolo.webp','Crepuscolo','Terrazza del Gianicolo con luce serale')],p)
    elif key=='gianicolo-panorama-comparison.webp': inner=comparison([
        ('gianicolo-panorama-mattina.webp','09:00 · Mattina','Panorama del Gianicolo con cielo azzurro e ombre mattutine'),
        ('gianicolo-panorama-crepuscolo.webp','Crepuscolo','Panorama del Gianicolo con cielo violetto e lampioni accesi')],p)
    elif key=='ottaviano-prima-dopo.webp': inner=comparison([
        ('ottaviano-prima.webp','Prima','Ottaviano, tavola diurna precedente'),
        ('ottaviano-giorno.webp','Nuova tavola','Ottaviano, nuova illustrazione diurna con segnaletica Linea A')],p)
    elif key=='ottaviano-notte-chiusura.webp': inner=comparison([
        ('ottaviano-notte.webp','Notte · Aperta','Ingresso di Ottaviano aperto di notte'),
        ('ottaviano-chiuso.webp','23:30 · Chiusa','Ingresso di Ottaviano con la grata chiusa')],p)
    elif key=='borgo-piazza-pia-mattina.webp': inner=comparison([
        ('borgo-mattina.webp','09:00 · Borgo','Borgo illuminato dal sole del mattino'),
        ('piazza-pia-mattina.webp','09:00 · Piazza Pia','Piazza Pia e Castel Sant’Angelo nella luce del mattino')],p)
    elif key=='metro-spagna-studio-comparison.webp':
        inner=comparison([
        ('metro-spagna-studio-prima.webp','Prima','Dettaglio della tavola precedente: panchina oltre i binari e parete sottile'),
        ('metro-spagna-studio-dopo.webp','Nuova tavola','Dettaglio del fondale rivisto: parete liberata e pilastro con due facce')],p,'detail-comparison')
    elif key=='acquaforte-tratto-comparison.webp':
        inner=comparison([
        ('acquaforte-tratto-prima.webp','Prima · tavola precedente','Dettaglio illustrato di archi, parapetto e lanterna: linee del tratteggio meno definite'),
        ('acquaforte-tratto-dopo.webp','Dopo · master nativo','Lo stesso dettaglio: tratteggio, contorni della pietra e lanterna più nitidi')],p,'detail-comparison dialogue-comparison')
    elif key=='piranesi-dettaglio-acquaforte.webp':
        pic=image('piranesi-dettaglio-acquaforte.webp','Dettaglio di archi sovrapposti, pietra incisa e tratteggio nero su fondo avorio',p)
        inner=f'<a href="{p}media/piranesi-dettaglio-acquaforte.webp">{pic}</a>' if pic else ''
    elif key=='androne-cammino-comparison.webp':
        inner=comparison([
        ('androne-cammino.webp','Cammino','Nina attraversa un androne dai muri color ocra e pavimento in cotto'),
        ('androne-soglia.webp','Alla soglia','Nina raggiunge una porta aperta, in continuità con la camminata')],p,'detail-comparison')
    elif key=='metro-regia-comparison.webp':
        inner=comparison([
        ('metro-scala-prospettiva.webp','Scala mobile','Tavola illustrata: corrimano e gradini convergono verso il corridoio al fondo'),
        ('metro-cambio-linee.webp','Cambio di linea','Tavola illustrata: due corridoi con indicazioni A rossa e B blu')],p,'detail-comparison')
    elif key=='navona-hud-essenziale.webp':
        pic=image('navona-hud-essenziale.webp','Nina a Piazza Navona: comandi per borsa, telefono, osservazione, pausa e uscite; la piazza occupa quasi tutto lo schermo',p)
        inner=f'<a href="{p}media/navona-hud-essenziale.webp">{pic}</a>' if pic else ''
    elif key=='navona-dialogo-comparison.webp':
        inner=comparison([
        ('navona-dialogo-giorno.webp','Giorno','Nina parla con un personaggio che disegna la fontana; testo direttamente sopra il parlante, in Piazza Navona di giorno'),
        ('navona-dialogo-notte.webp','Notte','La stessa battuta compare sopra il personaggio nella piazza illuminata di notte')],p,'detail-comparison dialogue-comparison')
    elif key=='nina-studio-movimento-fermo.webp':
        pic=image('nina-studio-movimento-fermo.webp','Nina in tre studi: camminata vista frontalmente, camminata di schiena e posa con una tessera in mano',p)
        inner=pic+f'<a class="button motion-open" href="{p}media/nina-studio-movimento.webp">Guarda lo studio animato (senza audio) <span aria-hidden="true">→</span></a>' if pic and 'nina-studio-movimento.webp' in available else pic
    elif key=='v6-nina-gesto-in-scena.webp':
        pic=image(key,captions[key],p)
        inner=pic+f'<a class="button motion-open" href="{p}media/v6-nina-gesto-animato.webp">Guarda il gesto animato (senza audio)</a>' if pic and 'v6-nina-gesto-animato.webp' in available else pic
    elif key=='v6-nina-camminate-in-scena.webp':
        pic=image(key,captions[key],p)
        inner=pic+''.join(f'<a class="button motion-open" href="{p}media/v6-nina-camminata-{side}.webp">Camminata verso {label} (senza audio)</a>' for side,label in [('right','destra'),('left','sinistra')] if f'v6-nina-camminata-{side}.webp' in available) if pic else ''
    elif key in ('v6-dock-salvataggi.webp','v6-cartina-ingrandita.webp','v6-navona-esplorazione.webp','v6-androne-renderer.webp','v6-carceri-movimento.webp','v6-audio-roma.webp','v6-audio-mixer.webp','v6-arrivo-navona.webp','v6-arrivo-pantheon.webp','v6-nina-abito-studio.webp','v6-nina-abito-metro.webp','v6-castello-studio-precedente.jpg','v6-castello-studio-rivisto.webp','v6-lanterna-presa.webp','v6-lanterna-riflesso.webp','v6-metro-sera-preview.webp'):
        pic=image(key,captions[key],p)
        inner=f'<a href="{p}media/{e(key)}">{pic}</a>' if pic else ''
    else: raise ValueError(f'Unsupported image {key}')
    return f'<figure class="comparison-figure">{inner}<figcaption>{e(captions[key])}</figcaption></figure>' if inner else ''
def illustration():
    return '<div class="chapter-illustration" aria-hidden="true"><div>Appunti dal<br>taccuino<small>RollaRadio · Devlog</small></div></div>'
def card(m):
    # Reuse the featured landscape only when it is available.
    if m['number']=='21':
        art=image('v6-metro-sera-preview.webp','Ingresso della Metro nella Roma serale','', 'cover') or illustration()
    elif m['number']=='20':
        art=image('v6-lanterna-riflesso.webp','Nina utilizza la lanterna nel collaudo','', 'cover') or illustration()
    elif m['number']=='19':
        art=image('v6-castello-studio-rivisto.webp','Veduta illustrata di Castel Sant’Angelo','', 'cover') or illustration()
    elif m['number']=='18':
        art=image('v6-nina-abito-metro.webp','Nina in metropolitana, collaudo del guardaroba','', 'cover') or illustration()
    elif m['number']=='17':
        art=image('v6-arrivo-navona.webp','Arrivo a Piazza Navona a tavola intera','', 'cover') or illustration()
    elif m['number']=='16':
        art=image('v6-audio-roma.webp','Nina in un giardino romano della versione in lavorazione','', 'cover') or illustration()
    elif m['number']=='15':
        art=image('v6-carceri-movimento.webp','Prove delle animazioni su scale e parapetti delle incisioni','', 'cover') or illustration()
    elif m['number']=='14':
        art=image('v6-navona-esplorazione.webp','Nina a Piazza Navona durante esplorazione libera','', 'cover') or illustration()
    elif m['number']=='13':
        art=image('v6-nina-camminate-in-scena.webp','Nina cammina in due direzioni in due scene illustrate','', 'cover') or illustration()
    elif m['number']=='12':
        art=image('v6-nina-gesto-in-scena.webp','Tre fotogrammi del gesto di Nina nella scena','', 'cover') or illustration()
    elif m['number']=='11':
        art=image('v6-cartina-ingrandita.webp','Cattura della cartina della metro ingrandita','', 'cover') or illustration()
    elif m['number']=='10':
        art=image('acquaforte-tratto-dopo.webp','Particolare di un’acquaforte illustrata dal master nativo','', 'cover') or illustration()
    elif m['number']=='09':
        art=image('androne-cammino.webp','Nina cammina in un androne, cattura dal gioco in lavorazione','', 'cover') or illustration()
    elif m['number']=='08':
        art=image('navona-hud-essenziale.webp','Cattura dal gioco in lavorazione della nuova interfaccia a Piazza Navona','', 'cover') or illustration()
    elif m['number']=='07':
        art=image('piranesi-dettaglio-acquaforte.webp','Dettaglio illustrato di archi e tratteggio inciso','', 'cover') or illustration()
    elif m['number']=='06':
        art=image('nina-studio-movimento-fermo.webp','Tre pose illustrate di Nina','', 'cover motion-cover') or illustration()
    elif m['number']=='05':
        art=image('ottaviano-giorno.webp','Ingresso illustrato della metropolitana di Ottaviano','', 'cover') or illustration()
    elif m['number']=='04':
        art=image('gianicolo-panorama-mattina.webp','Il Gianicolo nella luce mattutina','', 'cover') or illustration()
    elif m['number']=='03':
        art=image('metro-banchina-dopo.webp','Nuova tavola illustrata della banchina','', 'cover') or illustration()
    elif m['number']=='01':
        art=image('colosseo-tramonto.webp','Archi e cielo al tramonto','', 'cover')
    else:
        art=illustration()
    if not art: art=illustration()
    return f'''<article class="card">{art}<div class="copy"><div class="meta">Devlog {m['number']} · {e(m['date'])}</div><h3>{e(m['title'])}</h3><p>{e(m['summary'])}</p><a class="button" href="devlog/{m['slug']}/index.html">Leggi l’articolo <span aria-hidden="true">→</span></a></div></article>'''
heroimage=image('colosseo-tramonto.webp','Roma illustrata al tramonto','', 'hero-art',False)
gallery=''.join(visual(k) for k in captions if k not in ('nina-studio-movimento-fermo.webp','navona-hud-essenziale.webp','navona-dialogo-comparison.webp','androne-cammino-comparison.webp'))
if not gallery: gallery='<div class="empty-gallery">Le tavole illustrate saranno presentate insieme ai nuovi aggiornamenti visivi.</div>'
homepage=f'''<main id="contenuto"><section class="hero {'fallback' if not heroimage else ''}">{heroimage}<div class="wrap"><div class="hero-copy"><div class="eyebrow">Diario di sviluppo · RollaRadio</div><h1>Nina e la<br><em>Porta Alchemica</em></h1><p>Un’avventura grafica tra i misteri di Roma, enigmi e scorci di una città che cambia con il tempo.</p><div class="bottomline"><a class="button light" href="#devlog">Esplora il diario <span aria-hidden="true">↓</span></a><span class="subtle">Punta e clicca · 2D illustrato</span></div></div></div></section><div class="statusline"><div class="wrap"><span><span class="dot"></span>In sviluppo · Nessuna release pubblica</span><span>Web · Android · Windows (obiettivi di piattaforma)</span></div></div><section id="devlog" class="section wrap"><div class="heading"><div><div class="eyebrow">Dietro il fondale</div><h2>Il diario di Nina</h2></div><p>Le scelte di direzione artistica, i dubbi e le piccole scoperte che accompagnano la nascita del gioco.</p></div><div class="cardgrid">{''.join(card(m) for m in reversed(metadata))}</div></section><section id="galleria" class="section gallery"><div class="wrap"><div class="heading"><div><div class="eyebrow">Tavole illustrate</div><h2>Roma, una luce alla volta.</h2></div><p>Atmosfere, dettagli, tavole e ritagli del gioco in lavorazione. Le didascalie distinguono le illustrazioni dalle catture di gioco.</p></div><div class="gallerygrid">{gallery}</div></div></section><section id="roadmap" class="section wrap"><div class="heading"><div><div class="eyebrow">Il viaggio continua</div><h2>Roadmap</h2></div><p>Un percorso di sviluppo, non un calendario di pubblicazione.</p></div><div class="steps"><article><small>01 · In lavorazione</small><h3>Roma da esplorare</h3><p>Rendere i luoghi, il ritmo degli spostamenti e la luce sempre più coerenti.</p></article><article><small>02 · In verifica</small><h3>Enigmi e interazioni</h3><p>Ridurre gli attriti, curare gli indizi e dare spazio a esplorazione e scoperta.</p></article><article><small>03 · Prossima fase</small><h3>Preparare il lancio</h3><p>Rifinire l’esperienza e collaudare le versioni prima della distribuzione.</p></article></div></section></main>'''
(OUT/'index.html').write_text(doc('Nina e la Porta Alchemica · Devlog','Il diario di sviluppo di Nina, un’avventura grafica a Roma.',homepage),encoding='utf-8')
REFERENCE_URLS={
 'https://www.atac.roma.it/media/news-e-iniziative/2025/01/16/atac-ottaviano-presentata-la-nuova-stazione-completamente-rinnovata',
 'https://www.comune.roma.it/web/it/notizia/via-ottaviano-restituita-ai-cittadini.page',
 'https://www.comune.roma.it/web/it/notizia/ecco-la-nuova-piazza-pia-dicembre-2024.page',
 'https://turismoroma.it/it/luoghi/il-passetto-di-borgo',
 'https://www.metmuseum.org/art/collection/search/410335',
 'https://www.metmuseum.org/art/collection/search/341738',
}
def inline(s):
    match=re.fullmatch(r'\[([^\]]+)\]\((https://[^)]+)\)',s)
    if match and match[2] in REFERENCE_URLS:
        return f'<a href="{e(match[2])}" rel="noopener noreferrer">{e(match[1])}</a>'
    # Only basic emphasis and no HTML interpolation.
    return re.sub(r'\*([^*]+)\*',r'<em>\1</em>',e(s))
def render(md,p):
    lines=md.splitlines(); out=[]; i=0; first_para=True
    while i<len(lines):
        s=lines[i].strip(); i+=1
        if not s or s.startswith('# '): continue
        if s.startswith('*') and '· Devlog' in s: continue
        if s.startswith('## '): out.append('<h2>'+e(s[3:])+'</h2>'); continue
        match=re.fullmatch(r'!\[(.*?)\]\(media/(.*?)\)',s)
        if match:
            out.append(visual(match[2],p))
            if i<len(lines) and lines[i].strip().startswith('*') and lines[i].strip().endswith('*'): i+=1
            continue
        out.append(f'<p class="{"lead" if first_para else ""}">{inline(s)}</p>')
        first_para=False
    return ''.join(out)
for idx,m in enumerate(metadata):
    p='../../'; outpath=OUT/'devlog'/m['slug'];outpath.mkdir(parents=True,exist_ok=True)
    other=metadata[(idx+1)%len(metadata)]; body=f'''<main id="contenuto"><article class="article"><header><a class="back" href="{p}index.html#devlog">← Al diario</a><h1>{e(m['title'])}</h1><div class="meta">{e(m['date'])} · Devlog {m['number']} · {e(m['category'])}</div></header>{render((ROOT/'content'/m['path']).read_text(),p)}<div class="next"><a class="button" href="../{other['slug']}/index.html">Leggi anche · Devlog {other['number']} →</a></div></article></main>'''
    (outpath/'index.html').write_text(doc(m['title']+' · Nina Devlog',m['summary'],body,p),encoding='utf-8')
(OUT/'.nojekyll').touch()
print(f'Build completata: {len(available)}/{len(files)} tavole disponibili; {len(metadata)+1} pagine statiche.')
