# SmartSandbox
SmartSandbox-Benutzerhandbuch · Inhalte folgen der Sprache der Oberfläche

*[English](help-en-US.md) · [Čeština](help-cs.md) · [Deutsch](help-de.md) · [Español](help-es.md) · [Français](help-fr.md) · [Italiano](help-it.md) · [日本語](help-ja.md) · [한국어](help-ko.md) · [Polski](help-pl.md) · [Português (Brasil)](help-pt-BR.md) · [Русский](help-ru.md) · [Türkçe](help-tr.md) · [简体中文](help-zh-Hans.md) · [繁體中文](help-zh-Hant.md)*


## Schnellstart
- Objekte einzeichnen
  - Wählen Sie in der Symbolleiste Pfeil, Route, Fläche, Text oder Markierung und klicken Sie dann wie angegeben auf die Karte.
- Ansicht wechseln
  - Mit „Ansicht“ wechseln Sie zwischen 2D, 3D und geteilter Ansicht. In 3D lassen sich Gelände, Licht und Wetter anpassen.
- Sandbox zuschneiden
  - Aktivieren Sie die physische Sandbox, um den aktuellen Kartenausschnitt als lokale 3D-Szene zuzuschneiden und Überhöhung und Sockel anzupassen.
- Wiedergabe starten
  - Legen Sie in der Zeitleiste Zeiträume und Kamera-Keyframes fest und starten Sie mit der Wiedergabetaste oder der Leertaste.

![Oberfläche im Überblick](media/overview.png)


## Oberfläche im Überblick
Das Fenster ist von oben nach unten in fünf Bereiche gegliedert. Wer sie kennt, kann schneller zeichnen und abspielen.
- Titelleiste: App-Symbol, Zurück / Start / Weiter, Einstellungen, Hilfe und eine Update-Schaltfläche, die nur bei einer neuen Version erscheint.
- Symbolleiste: Datei, Rückgängig/Wiederholen, Zeichenwerkzeuge, Zeitleiste, Präsentation, Standort, Sandbox und Umgebung.
- Kartenbereich: oben die 2D-Karte, unten die 3D-Szene. Mit „Ansicht“ wechseln Sie zwischen Einzel- und geteilter Ansicht.
- Eigenschaftenbereich und Zeitleiste rechts: Objekt auswählen, um Eigenschaften zu bearbeiten; die Zeitleiste steuert Zeiträume und Kamera-Keyframes.

## Symbolleiste auf einen Blick
Die Abbildung zeigt die obere Symbolleiste. Die Tabelle erläutert jedes Symbol von links nach rechts. Zeichenwerkzeuge werden durch Klicken auf der Karte bedient; Esc bricht ab, Enter beendet.

![Symbolleiste auf einen Blick](media/toolbar.png)

### Dateien und Daten
- Datei
  - Neu, öffnen, speichern, importieren und exportieren
- Speichern / Rückgängig / Wiederholen
  - Aktuelle Sandbox speichern; letzte Aktion rückgängig machen oder wiederholen (Ctrl+S / Ctrl+Z / Ctrl+Y).

### Zeichenwerkzeuge
- Auswahl
  - Objekte auswählen und verschieben; mit Delete die Auswahl löschen.
- Pfeil
  - Erst das Ende, dann die Spitze klicken. Gut für eine einseitige Bewegungsrichtung.
  - Drei oder mehr Stützpunkte nacheinander klicken, um eine gekrümmte Route zu zeichnen.
- Schwalbenschwanz / Zange
  - Mit mehreren Stützpunkten spezielle Pfeile für Einkreisung oder Zangenangriff zeichnen.
- Route
  - Mehrere Punkte nacheinander klicken ergibt eine Polylinie, ideal für Wege und Versorgungslinien.
- Bereich
  - Drei oder mehr Eckpunkte klicken umschließt eine Fläche für Zuständigkeits-, Reichweiten- oder Lagebereiche.
- Text
  - Klicken Sie auf die Karte, um eine Beschriftung zu platzieren; Text und Stil ändern Sie im rechten Bereich.
- Markierung
  - Klicken Sie, um eine Punktmarkierung zu setzen; das Symbol können Sie aus der Bibliothek wechseln.
- GPX-Spur
  - GPX-Datei importieren, um eine extern aufgezeichnete Spur über die Karte zu legen.

### Zeitleiste und Wiedergabe
- Zeitleiste
  - Replay-Zeitleiste ein-/ausblenden und Zeitspannen von Objekten sowie Kamera-Keyframes festlegen.
- Präsentation
  - Replay im Vollbild abspielen, ideal für Präsentationen.

### Ansichten und Szenen
- Standort
  - Das Positionierungsmenü bietet drei Methoden: Ermitteln des Gerätestandorts, Eingeben von Breiten- und Längengradkoordinaten und Suchen nach Ortsnamen (kostenloser Dienst, kein API-Schlüssel erforderlich).
- Sandbox
  - Aktivieren Sie die physische Sandbox, um den aktuellen Kartenausschnitt als lokale 3D-Szene zuzuschneiden und Überhöhung und Sockel anzupassen.
- Umgebung
  - Beleuchtung, Schatten und Wetter in der 3D-Szene anpassen.
- Basiskarte
  - Zwischen Gelände, Luftbild, Straßen, dunkler und benutzerdefinierter Basiskarte wechseln.
- Ansichtsmodus
  - Mit „Ansicht“ wechseln Sie zwischen 2D, 3D und geteilter Ansicht. In 3D lassen sich Gelände, Licht und Wetter anpassen.

![Zeichenwerkzeuge](media/draw.png)


## Drei Möglichkeiten der Standortbestimmung
- Gerätestandort
  - Aktuellen Standort über den Systemdienst abrufen und dorthin springen. Beim ersten Gebrauch ist die Standortfreigabe nötig.
- Koordinatenpositionierung
  - Breite und Länge eingeben, um zu einem Ziel zu springen, oder in den Markierungsmodus wechseln und an den Koordinaten eine Markierung setzen.
- Positionierung des Ortsnamens
  - Ortsnamen suchen und dorthin springen. Die Suche nutzt ArcGIS-Dienste und benötigt eine Netzwerkverbindung.

![Drei Möglichkeiten der Standortbestimmung](media/locate.png)


## Ansichten und Szenen
Mit V wechseln Sie zwischen 2D-Karte, 3D-Szene und geteilter Ansicht. Im geteilten Modus bleibt der Kamerabereich synchron.
- 2D-Karte
- 3D-Szene
- Geteilte Ansicht
Die 3D-Szene unterstützt Gelände, Luftbilder und Straßenkarten; Neigung und Azimut der Kamera werden in der Anzeige der Symbolleiste eingestellt.

## Physischer Sandtisch
Die Sandbox schneidet den aktuellen 2D-Kartenausschnitt als lokale 3D-Szene heraus, damit Gelände und räumliche Zusammenhänge besser erkennbar sind.
- Ein/Aus: erzeugt die Sandbox aus dem aktuellen Ausschnitt; bei Änderung wird neu zugeschnitten. Geländeüberhöhung: verstärkt Höhenunterschiede von 1- bis 5-fach.
- Sockel: Seitenwände und Farbe sind wählbar; die Hintergrundfarbe hebt den Block hervor. Die Statusleiste zeigt die Höhe in der Mitte zur Kontrolle.
- Hinweis: Das Umschalten der Sandbox baut die 3D-Szene neu auf; die Kamera muss eventuell neu ausgerichtet werden.

![Physischer Sandtisch](media/table.png)


## Umgebung und Wetter
- Licht: Datum und Uhrzeit bestimmen die Sonnenposition. Schatten und ihre Stärke sind einstellbar, ebenso eine Tageszeiten-Animation.
- Wetter: sonnig, bewölkt, Regen, Schnee und Nebel mit regulierbarer Intensität. Die globale 3D-Szene nutzt natives Wetter, die Sandbox simuliert es als Überlagerung.
- Wetter und Licht verändern nur das Aussehen der Szene, niemals gezeichnete Daten oder geografische Positionen.

## Zeitleiste und Wiedergabe
- Objektzeitraum: Objekt auswählen, Start und Ende festlegen; während der Wiedergabe erscheint oder verschwindet es entsprechend.
- Kamera-Keyframes: Position, Neigung und Azimut zu einem Zeitpunkt speichern; die Wiedergabe interpoliert weich zwischen den Keyframes.
- Leertaste startet oder pausiert; Stopp kehrt zum Anfang zurück; „Präsentation“ spielt Vollbild ab, ideal für Vorführungen.

![Zeitleiste und Wiedergabe](media/timeline.png)


## Dateien und Daten
- Neu leert die aktuelle Sandbox; Öffnen lädt ein gespeichertes Projekt; Speichern (Ctrl+S) schreibt Objekte, Sandbox- und Umgebungseinstellungen in eine lokale Datei.
- GPX-Spuren können importiert werden. Alle Daten bleiben auf diesem Gerät und werden nicht automatisch hochgeladen.

## Abonnement erforderlich
Das Monatsabonnement von SmartSandbox umfasst: Sandboxen speichern und öffnen, Drucklayouts und Videoaufzeichnung. Mit einem Abonnement können Sie diese Funktion weiter nutzen.
- Ohne Abonnement lässt sich das Wasserzeichen nicht abschalten und bleibt mit voller Stärke. Abonnieren Sie, um es auszuschalten oder abzuschwächen.
- Microsoft Store ist derzeit nicht erreichbar (Entwicklungsversion oder noch nicht veröffentlicht). Installieren Sie die Store-Version und versuchen Sie es erneut.
- Abonnement aktiv
- Abonnement nicht abgeschlossen. Bitte später erneut versuchen.

## Einstellungen und Anpassung
Klicken Sie in der Titelleiste auf das Zahnrad: Dort wechseln Sie Sprache und Design, konfigurieren das Wasserzeichen, legen Autostart und Taskleisten-Symbol fest und sehen Diagnoseinformationen.
Sprach- und Designwechsel wirken sofort; alle Oberflächentexte, auch diese Seite, folgen der gewählten Sprache.

![Einstellungen und Anpassung](media/settings.png)


## Tastenkürzel
- Ctrl + Z
  - Letzte Aktion rückgängig machen
- Ctrl + Y
  - Rückgängig gemachte Aktion wiederholen
- Ctrl + S
  - Aktuelles Projekt speichern
- Delete
  - Ausgewähltes Objekt löschen
- R
  - Pfeilrichtung umkehren
- Enter
  - Aktuelle Zeichnung beenden
- Esc
  - Zeichnung oder Auswahl abbrechen
- Space
  - Wiedergabe starten / pausieren
- V
  - Ansichten durchschalten

## Häufige Fragen

### Warum lädt die Karte beim ersten Mal langsam?
Beim ersten Start werden Karten- und Geländedaten heruntergeladen – das ist normal. Danach geht es deutlich schneller.

### Ortsnamen-Suche oder Basiskarte wird nicht angezeigt?
Prüfen Sie die Netzwerkverbindung. Basiskarten und Ortssuche nutzen kostenlose öffentliche Dienste; ein API Key ist nicht erforderlich.

### Keine Änderung nach der Geländeüberhöhung?
Prüfen Sie, ob die Sandbox aktiv ist. Die Überhöhung wirkt auf Höhenkacheln; in flachem Gelände ist der Effekt gering. Die Statusleiste zeigt die Höhe zur Kontrolle.

### Wetter in der Sandbox kaum sichtbar?
Die Sandbox ist eine lokale Szene ohne natives Wetter; es wird eine Überlagerung simuliert. Erhöhen Sie die Intensität.

### Warum fehlt die Update-Schaltfläche in der Titelleiste?
Sie erscheint nur, wenn der Store eine neuere Version findet. Bei aktueller Version bleibt sie ausgeblendet.

![Hilfe](media/help.png)


---
[Support home](../index.md) · [隐私政策](../privacy.md)
