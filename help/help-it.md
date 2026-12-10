# SmartSandbox
Guida per l'utente di SmartSandbox · Il contenuto cambia automaticamente in base alla lingua dell'interfaccia

*[English](help-en-US.md) · [Čeština](help-cs.md) · [Deutsch](help-de.md) · [Español](help-es.md) · [Français](help-fr.md) · [Italiano](help-it.md) · [日本語](help-ja.md) · [한국어](help-ko.md) · [Polski](help-pl.md) · [Português (Brasil)](help-pt-BR.md) · [Русский](help-ru.md) · [Türkçe](help-tr.md) · [简体中文](help-zh-Hans.md) · [繁體中文](help-zh-Hant.md)*


## inizio veloce
- Oggetto della trama
  - Seleziona la freccia, il percorso, l'area, il testo o il segno sulla barra degli strumenti, quindi fai clic sulla mappa come richiesto per completare il disegno.
- Cambia vista
  - Utilizzare "Visualizza" per alternare tra 2D / 3D / schermo diviso; in 3D puoi regolare il terreno, l'illuminazione e il meteo.
- Tavolo da taglio per sabbia
  - Apri la "Sandbox fisica", taglia l'intervallo della mappa corrente in una scena 3D parziale e regola il fattore di esagerazione e lo stile di base.
- Gioca a detrazione
  - Imposta il periodo dell'oggetto e i fotogrammi chiave dell'obiettivo sulla timeline, fai clic sul pulsante di riproduzione o premi la barra spaziatrice per avviare la detrazione.

![Panoramica dell'interfaccia](media/overview.png)


## Panoramica dell'interfaccia
La finestra è divisa in cinque parti dall'alto verso il basso. La familiarità con loro può aiutarti a completare la trama e la deduzione più velocemente.
- Barra del titolo: icona dell'app, pagina Precedente/Home/Successiva, Impostazioni, Guida e pulsante di aggiornamento che appare solo quando è disponibile una nuova versione.
- Barra degli strumenti: File, Annulla e Ripeti, Strumenti di disegno, Timeline, Presentazione, Posizionamento, Sandbox e Ambiente.
- Area di lavoro della mappa: mappa 2D in alto e scena 3D in basso. È possibile utilizzare "Visualizza" per passare alla schermata singola o allo schermo diviso.
- Pannello delle proprietà destro e sequenza temporale: modifica le proprietà dopo aver selezionato un oggetto; la sequenza temporale controlla il periodo di aspetto dell'oggetto e i fotogrammi chiave dell'obiettivo.

## Revisione rapida della barra degli strumenti
L'immagine seguente mostra la barra degli strumenti nella parte superiore dell'applicazione. La tabella presenta ciascuna icona in ordine da sinistra a destra; per gli strumenti di disegno, fai clic sulla mappa come richiesto per scegliere un punto, premi Esc per annullare e premi Invio per terminare.

![Revisione rapida della barra degli strumenti](media/toolbar.png)

### File e dati
- Archivio
  - Nuovo, apri, salva, importa ed esporta
- Salva/Annulla/Ripeti
  - Salva la sandbox corrente; annullare o ripristinare l'operazione precedente (Ctrl+S / Ctrl+Z / Ctrl+Y).

### strumenti di disegno
- Seleziona
  - Selezionare e spostare l'oggetto; premere Elimina per eliminare l'oggetto selezionato.
- freccia
  - Fare clic prima sulla coda della freccia e poi sulla punta della freccia, che è adatta per indicare la direzione unidirezionale dell'azione.
  - Fare clic su più di 3 punti di controllo in sequenza per disegnare un percorso curvo.
- coda di rondine/pinza
  - Usa più punti di controllo per disegnare frecce speciali per esprimere significati tattici come l'accerchiamento e il fiancheggiamento.
- percorso
  - Fare clic su più punti in sequenza per formare una polilinea, adatta a rappresentare percorsi di viaggio e linee di rifornimento.
- zona
  - Fare clic su più di 3 vertici per formare una faccia, che viene utilizzata per contrassegnare l'area di responsabilità, ambito o area della situazione.
- testo
  - Fare clic per posizionare l'etichetta sulla mappa e il contenuto e lo stile del testo possono essere modificati nel pannello di destra.
- segnare
  - Fare clic per posizionare un punto e modificare lo stile dell'icona dalla libreria dei simboli.
- Traccia GPX
  - Importa file GPX e sovrapponi sulla mappa le traiettorie raccolte esternamente.

### Cronologia e detrazione
- sequenza temporale
  - Mostra o nascondi la sequenza temporale della detrazione e imposta i periodi degli oggetti e i fotogrammi chiave delle riprese.
- Presentazione
  - Riproduci la detrazione a schermo intero, adatta per report e presentazioni.

### Vedute e scene
- Posizionamento
  - Il menu di posizionamento fornisce tre metodi: ottenere la posizione del dispositivo, inserire le coordinate di latitudine e longitudine e cercare per nome del luogo (servizio gratuito, non è richiesta la chiave API).
- tavolo di sabbia
  - Apri la "Sandbox fisica", taglia l'intervallo della mappa corrente in una scena 3D parziale e regola il fattore di esagerazione e lo stile di base.
- Ambiente
  - Regola l'illuminazione, le ombre e il meteo nelle scene 3D.
- mappa di base
  - Passa tra terreno, immagini, strade, oscurità o mappe base personalizzate.
- modalità di visualizzazione
  - Utilizzare "Visualizza" per alternare tra 2D / 3D / schermo diviso; in 3D puoi regolare il terreno, l'illuminazione e il meteo.

![strumenti di disegno](media/draw.png)


## Tre metodi di posizionamento
- Posizione del dispositivo
  - Ottieni la posizione attuale e salta attraverso il servizio di posizionamento del sistema. La prima volta che lo usi, devi autorizzare l'autorizzazione alla posizione.
- Posizionamento coordinato
  - Inserisci la latitudine e la longitudine per raggiungere il bersaglio oppure passa alla modalità Posiziona contrassegno per creare un contrassegno alle coordinate specificate.
- Posizionamento toponimo
  - Inserisci il nome di un luogo da cercare e salta; la ricerca dei nomi dei luoghi si basa sui servizi ArcGIS e richiede una connessione di rete disponibile.

![Tre metodi di posizionamento](media/locate.png)


## Vedute e scene
Premi il tasto V per scorrere mappe 2D, scene 3D e visualizzazioni a schermo diviso; i campi della telecamera su entrambi i lati rimangono sincronizzati quando si utilizza lo schermo diviso.
- Mappa 2D
- Scena 3D
- Visualizzazione a schermo diviso
La scena 3D supporta rilievi del terreno, immagini e mappe stradali di base; l'inclinazione e l'orientamento della telecamera possono essere regolati nell'area di visualizzazione della posizione della barra degli strumenti.

## Tavolo fisico di sabbia
La tavola di sabbia taglia l'attuale intervallo della mappa 2D in una scena 3D parziale, facilitando l'osservazione della relazione spaziale tra terreno e tracciato.
- Switch: dopo averlo attivato, il sandbox viene generato in base all'attuale intervallo della mappa; modificando l'intervallo è possibile ritagliarlo nuovamente. Esagerazione del terreno: amplifica le differenze di elevazione da 1 a 5 volte.
- Base: è possibile visualizzare le pareti laterali e selezionarne il colore; il colore di sfondo viene utilizzato per evidenziare la trama. Dopo la regolazione, la barra di stato visualizzerà l'elevazione del centro della tavola di sabbia per una facile verifica.
- Nota: il cambio della sandbox ricostruirà la scena 3D e potrebbe essere necessario riallineare la telecamera.

![Tavolo fisico di sabbia](media/table.png)


## ambiente e meteo
- Illuminazione: imposta la data e l'ora e la posizione del sole cambia con la data e l'ora; puoi attivare le ombre, regolare l'intensità e impostare animazioni per periodi di tempo.
- Meteo: cinque effetti: soleggiato, nuvoloso, pioggia, neve, nebbia, intensità regolabile. La scena 3D globale utilizza il clima locale; la sandbox fisica viene simulata tramite sovrapposizione dello schermo.
- Il tempo e l'illuminazione influiscono solo sul paesaggio della scena e non modificheranno i dati di tracciamento e la posizione geografica.

## Cronologia e detrazione
- Periodo oggetto: dopo aver selezionato l'oggetto, impostare l'ora di inizio e di fine. Durante la riproduzione, l'oggetto apparirà o si nasconderà in base al periodo impostato.
- Fotogrammi chiave dell'obiettivo: registra la posizione, l'inclinazione e l'orientamento dell'obiettivo in un momento specifico e passa automaticamente e in modo fluido tra i fotogrammi chiave durante la riproduzione.
- Per riprodurre/mettere in pausa, premere la barra spaziatrice; il pulsante stop ritorna al punto di partenza; "Dimostrazione" viene riprodotto in modalità a schermo intero, adatta per le presentazioni.

![Cronologia e detrazione](media/timeline.png)


## File e dati
- Creane uno nuovo per cancellare la sandbox corrente; aprire e caricare un progetto salvato; salva (Ctrl+S) per scrivere gli oggetti di stampa, la sandbox e le impostazioni dell'ambiente in un file locale.
- Supporta l'importazione di file di traiettoria GPX; i dati vengono salvati localmente e non verranno caricati automaticamente sul server.

## Abbonamento richiesto
L'abbonamento mensile di SmartSandbox include: salvataggio e apertura delle sandbox, layout di stampa e registrazione video. Abbonati per continuare a usare questa funzione.
- Senza abbonamento il marchio non può essere disattivato e resta alla massima intensità. Abbonati per disattivarlo o attenuarlo.
- Microsoft Store non è disponibile al momento (versione di sviluppo o non ancora pubblicata). Installa la versione dello Store e riprova.
- Abbonamento attivato
- Abbonamento non completato. Riprova più tardi.

## Configurazione e personalizzazione
Fai clic sull'ingranaggio nella barra del titolo per accedere alle impostazioni: puoi cambiare la lingua e il tema dell'interfaccia, configurare le filigrane, impostare le icone di avvio e della barra delle applicazioni e visualizzare informazioni diagnostiche.
Il cambio di lingua e tema ha effetto immediato; il testo dell'interfaccia (inclusa questa pagina) cambierà in base alla lingua selezionata.

![Configurazione e personalizzazione](media/settings.png)


## Tasti di scelta rapida
- Ctrl + Z
  - Annulla l'azione precedente
- Ctrl + Y
  - Ripetere un'azione annullata
- Ctrl + S
  - Salva il progetto corrente
- Delete
  - Elimina gli oggetti selezionati
- R
  - Invertire la direzione della freccia
- Enter
  - Termina il disegno corrente
- Esc
  - Annulla il disegno o la selezione
- Space
  - Riproduci/metti in pausa la detrazione
- V
  - Scorri le visualizzazioni

## Domande frequenti

### Le mappe si caricano lentamente per la prima volta?
È normale scaricare la mappa di base e i dati del terreno al primo avvio; dopodiché accelererà notevolmente.

### La ricerca del nome del luogo o la mappa base non possono essere visualizzate?
Controlla la connessione di rete; sia la ricerca sulla mappa di base che quella sui nomi dei luoghi utilizzano servizi gratuiti sulla rete pubblica e non richiedono la configurazione di una chiave API.

### Non riesci a vedere il cambiamento dopo la regolazione dell'esagerazione del terreno?
Conferma che il tavolo per la sabbia è acceso; l'esagerazione agisce sulle tessere di elevazione e il cambiamento nelle aree pianeggianti non è evidente. Il valore di elevazione nella barra di stato può essere utilizzato per la verifica.

### L'effetto meteorologico nella sandbox non è evidente?
La tavola di sabbia è una scena locale, il tempo locale non è disponibile e le immagini meteorologiche sono simulate in modo sovrapposto; puoi provare ad aumentare l'intensità.

### Perché non è presente alcun pulsante di aggiornamento nella barra del titolo?
Apparirà solo se l'app store rileva una nuova versione; il pulsante verrà nascosto se è già disponibile l'ultima versione.

![aiuto](media/help.png)


---
[Support home](../index.md) · [隐私政策](../privacy.md)
