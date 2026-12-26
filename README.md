# Spülmaschine Verlauf

<img src="custom_components/spuelmaschine_verlauf/brand/icon.png" alt="Spülmaschine Verlauf" width="96" height="96">

Home-Assistant-Integration zum lokalen Speichern von Programmenden und Ausräumbestätigungen.

Version **0.4.0** enthält die Verlaufsspeicherung, Dashboard-Karte und eine importierbare NFC-Automation ohne Bestätigungsdialog. Pushnachrichten zum Programmende bleiben in der bestehenden HA-Automation.

## Installation

Den Ordner `custom_components/spuelmaschine_verlauf` nach `/config/custom_components/` kopieren, Home Assistant neu starten und unter **Einstellungen → Geräte & Dienste → Integration hinzufügen → Spülmaschine Verlauf** einrichten.

Die vollständige Anleitung steht in [ANLEITUNG.md](ANLEITUNG.md). Eine Dashboard-Vorlage liegt in [dashboard.yaml](dashboard.yaml).

## Speicherung

Die Historie liegt lokal in `/config/spuelmaschine_verlauf.sqlite`. Sie wird nicht durch die normale Recorder-Aufbewahrung gelöscht. Die Datenbank gehört in die Sicherung der Home-Assistant-Konfiguration.

## Validierung

13 SQLite-Tests sind enthalten und erfolgreich. Ein Test in einer echten Home-Assistant-Instanz steht aus.

```sh
python3 -m unittest discover -s tests -v
```

## Neu in 0.1.1

Wird ein neuer Spülgang fertig, während der vorherige noch offen ist, erhält der vorherige als Ausräumer automatisch **Vera/Manuel**. Sein Status bleibt **nicht bestätigt**, weil niemand gescannt hat. Die tatsächliche Ausräumzeit ist unbekannt und bleibt leer. Bereits bestätigte Einträge werden nicht verändert. Der Dienst-Helfer bleibt unverändert. Keine rückwirkende Änderung bereits archivierter Spülgänge.

## Dashboard-Karte ab 0.2.0

Die neue Karte orientiert sich an Light Manager und Shutter Manager: HA-Akzentfarbe, kompakter Kopf mit Spülmaschinen-Symbol, Status, Einteilung sowie aufklappbarer Verlauf. Jeder Spülgang lässt sich für Fertigzeit, Bestätigungszeit, Person und Wartezeit aufklappen. Die Karte verwendet ausschließlich bereits lesbare HA-Entitäten und ruft keine Schreibaktionen auf.

Nach dem Update Home Assistant neu starten und die Dashboard-Seite bzw. Companion-App neu laden. Die JavaScript-Datei wird automatisch mit der Integration geladen; kein weiteres HACS-Frontend-Repository und kein manueller Ressourceneintrag nötig.

Die bisherige Markdown-Karte einmalig ersetzen:

```yaml
type: custom:spuelmaschine-verlauf-card
entity: sensor.spulmaschine_verlauf
duty_entity: input_select.spuelmaschine_dienst
title: Spülmaschine
history_open: false
```

Bei umbenanntem Verlaufssensor `entity` anpassen. `history_open: true` klappt den Verlauf initial auf. Access Control benötigt Leserechte auf beide konfigurierten Entitäten; weitere Rechte oder API-Freigaben kommen durch diese Karte nicht hinzu. Das alte Markdown-YAML bleibt nutzbar, wird aber nicht automatisch umgebaut.

Frontend-Prüfung mit Node.js und `linkedom`: `node tests/test_card.cjs`. Die DOM-Prüfungen decken Zustände, Zeitformatierung, aufklappbare Details und sicheres Einfügen von Text ab. Ein visueller Test in deiner HA-Instanz steht aus.

## Darstellung ab 0.2.1

Die Karte hat keine Versionszeile und keinen Status oben rechts. Der aufklappbare Verlauf zeigt ausschließlich Ausräumer und Ausräumzeit. Vera und Manuel erscheinen unter der gemeinsamen Bezeichnung **Vera & Manuel**. Automatisch zugeordnete Einträge ohne Ausräumzeit zeigen **Zeitpunkt unbekannt**. Offene Spülgänge stehen nur im Hauptbereich. Die vorhandene YAML-Konfiguration bleibt gültig. Ab 0.5.3 zeigt der Verlauf alle Ausräumvorgänge des laufenden Monats und des Vormonats.

## NFC ohne Rückfrage ab 0.2.2

**Das HACS-Update allein ersetzt keine bestehende Automation.**

1. HACS-Update installieren und Home Assistant neu starten.
2. Unter Einstellungen → Automationen & Szenen → Blaupausen die URL importieren:
   `https://github.com/v9h45n47mh-lab/spuelmaschine-verlauf/blob/main/blueprints/automation/spuelmaschine_nfc.yaml`
3. Aus der Blaupause eine Automation anlegen. Tag-ID, Verlaufssensor, Diensteinteilung und die vier unterschiedlichen Companion-App-Geräte auswählen.
4. Bisherige Automation **Spülmaschine – NFC Ausräumen bestätigen** deaktivieren und neue Automation aktivieren. Keine weitere Automation darf für denselben Scan den Dienst wechseln.

Der Scan speichert sofort Ausräumer und Zeitpunkt. Das Rollenrecht „Unabhängig vom Dienst bestätigen“ erlaubt jeden offenen Spülgang; dabei bleibt der Dienst unverändert. Maximilian und Paul dürfen nur scannen, wenn sowohl die aktuelle Diensteinteilung als auch der offene Spülgang zu ihnen passen. Danach wechselt der Dienst zum anderen Kind. Unbekannte Geräte und Scans ohne offenen Spülgang ändern nichts. Wiederholte Scans erzeugen keinen zweiten Eintrag oder Dienstwechsel.

Die Prüfung erfolgt anhand der registrierten Companion-App-Geräte-ID. Dieselbe Geräte-ID darf nicht mehreren Personen zugeordnet sein. Ein physisches Lesen des NFC-Tags durch andere Personen lässt sich nicht verhindern; ihre Scans werden verworfen. Bestehende Access-Control-Freigaben für NFC bleiben erforderlich.

Die Datenbank und das Dashboard-YAML bleiben unverändert. Die Vorlage wird nicht automatisch aktiviert. Ein Test in einer laufenden HA-Instanz steht aus.

Prüfung ab 0.2.2: 20 Tests (SQLite und NFC-Vorlagen mit PyYAML/Jinja2) sowie Frontend-DOM-Prüfungen erfolgreich. Zum Testen zusätzlich `python3 -m pip install PyYAML Jinja2` installieren; die Integration selbst braucht diese zusätzlichen Pakete nicht.

## Monatsverlauf und Statistik ab 0.3.0

Der Verlauf ist nach Monat und Jahr gruppiert. Die Monatsgruppen sind einzeln aufklappbar; ihr Zustand bleibt bei Aktualisierungen und beim Wechsel zwischen Hauptseite und Einstellungen erhalten. Die Elternanzeige lautet überall **Vera / Manuel**. Bei bekanntem Ausräumzeitpunkt gilt dessen Monat, sonst der Monat des Programmendes. Der Hauptverlauf zeigt ab 0.5.3 sämtliche Einträge des laufenden Monats und des Vormonats, ohne Anzahlbegrenzung.

Das Zahnrad öffnet die Einstellungen mit Versionsnummer und Statistik. Je Monat werden Gesamtanzahl und Anzahl für Maximilian, Paul sowie Vera / Manuel angezeigt. Die Statistik zählt **alle** gespeicherten Ausräumvorgänge, unabhängig von der Begrenzung des Verlaufs. Offene Spülgänge zählen nicht. Automatische Elternzuordnungen ohne Scan werden mitgezählt und mit ihrer Anzahl ausdrücklich gekennzeichnet. Die Monatsstatistik wird in der HA-Zeitzone berechnet.

Statistik und Einstellungen werden über **Family Access → Spülmaschine → Statistik und Einstellungen ansehen** freigegeben. `settings_users` ist eine veraltete Kartenoption und vergibt keine Rechte mehr. Ohne Family Access werden die bisherigen Familiennamen beim ersten Verbindungsaufbau als Altberechtigung verwendet. Individuelle, bisher nur in Karten-YAML gespeicherte Statistikfreigaben bitte einmalig in Family Access auf die passende Rolle übertragen. Statistikattribute bleiben zusätzlich von den nativen Leserechten auf den Verlaufssensor abhängig.

## Gesamtstatistik und Logo ab 0.3.1

Die Statistik in den Einstellungen zeigt **eine Gesamtübersicht über den gesamten gespeicherten Zeitraum**, ohne Monatsunterteilung: Maximilian, Paul, Vera / Manuel und Gesamtanzahl. Automatische Elternzuordnungen ohne Scan bleiben mit ihrer Anzahl gekennzeichnet. Die Monatsgruppierung gilt weiterhin nur für den Verlauf. Einstellungen und Versionsnummer werden über das Statistikrecht der Rolle freigegeben.

Die Integration enthält jetzt ein eigenes transparentes Spülmaschinen-Logo mit Erledigt-Häkchen unter `custom_components/spuelmaschine_verlauf/brand/icon.png` (256 × 256) und `icon@2x.png` (512 × 512). Home Assistant und der aktuelle Marketplace unterstützen diese lokalen Markenbilder. Anzeige nach dem Update und Neustart prüfen; zwischengespeicherte Marketplace-Bilder können verzögert aktualisiert werden. Für ältere HACS-Versionen kann die Darstellung abweichen.

Die Bereitstellung folgt der [HA-Dokumentation zu Markenbildern](https://contributors.home-assistant.io/core/integrations/brands/) und der [Marketplace-Anleitung](https://contributors.home-assistant.io/marketplace/guides/integrations/). Das Bild wurde mit dem integrierten Bildgenerator erstellt und für die beiden vorgegebenen Auflösungen exportiert.

Update über Marketplace installieren, HA neu starten und Dashboard/Companion-App neu laden. Dashboard-YAML, Datenbank und NFC-Automation bleiben gültig. 23 Logiktests und Frontend-DOM-Prüfungen erfolgreich, einschließlich Gesamtsummen über mehrere Monate. Live-Anzeige im Marketplace und HA bleibt vor Ort zu prüfen.

## Gemeinsame Oberfläche ab 0.4.0

Die Karte verwendet HA UI Kit **1.0.0**, fest mitgeliefert unter `frontend/family-ui/1.0.0/`. Navigation, Einstellungen, Klappbereiche, Symbole, Schrift, Farben und Abstände stammen aus dem gemeinsamen Modul. Die Versionszeile steht in den über Rollen freigegebenen Einstellungen. Keine Zusatzinstallation, keine externen Laufzeitaufrufe. Bestehende Dashboard-YAML, Daten und Berechtigungen bleiben gültig. Nach dem Marketplace-Update HA neu starten und Dashboard/App neu laden.

## UI-Kit-Update 0.4.1

Die aktive Karte verwendet nun HA UI Kit **1.1.0** aus dem lokalen Ordner `frontend/family-ui/1.1.0/`. Die bisherigen Funktionen, Daten, Karten-YAML und Berechtigungen bleiben erhalten. Die neuen Programm- und Sortierkomponenten des Kits stehen mit zur Verfügung; diese Anwendungen besitzen keine Programm-Sortierfunktion.

## UI-Kit-Update 0.4.2

Aktive UI-Version: **1.2.1**, lokal unter `frontend/family-ui/1.2.1/`. Gemeinsame Bausteine für Aufgaben/Auswahlfelder beziehungsweise Statistik werden direkt genutzt. Daten, Funktionen, Karten-YAML und Berechtigungen bleiben gültig. Nach dem Update HA neu starten und Dashboard/App neu laden.

## Strikte UI-Kit-Übereinstimmung ab 0.5.0

Die Karten injizieren ausschließlich `UI_CSS` aus HA UI Kit 1.2.1. Es gibt keine lokalen visuellen CSS-Regeln. Navigation, Zeilen, Verlaufsgruppen/Zähler, Hinweise und Statistiken verwenden die gemeinsamen Komponenten. Browserprüfungen liegen unter `tests/ui-browser.cjs` und laufen im Workflow „UI Kit browser verification“. Sie vergleichen die Gestaltung mit einer Kit-Referenzkarte bei 320/375/390/430/1100 px, hell/dunkel, einschließlich Rollenansichten, Zustandsaktualisierung und gespeicherten Klappzuständen.


## Zentrale Rollenrechte

Rollenrechte: Verlauf ansehen, eigenen Ausräumdienst bestätigen, unabhängig vom Dienst bestätigen und Spülgänge manuell erfassen. Der NFC-Blueprint verwendet dieselben Backendprüfungen. Eine angemeldete Person kann keine fremde Identität vortäuschen. Bestehende Gerätezuordnungen bleiben erhalten. Für bestehende Automationen den aktualisierten Blueprint erneut importieren.

Berechtigungen werden jetzt in **Family Access → Anwendung → Rolle** verwaltet. Benutzer können mehrere Rollen erhalten; ihre Freigaben ergänzen sich. Vorhandene Anwendungsrechte werden einmalig in Rollen mit dem Zusatz „übernommen“ importiert und den bisherigen Benutzern zugeordnet. Dashboardfreigaben und die Aktivierung der Dashboardnavigation werden dadurch nicht verändert.

Zum Entziehen eines Rechts alle zugewiesenen Rollen einschließlich übernommener Rollen prüfen. Neue Benutzer erhalten nach der Übernahme keine automatischen Anwendungsrechte. Echte HA-Administratoren behalten Vollzugriff zur Wiederherstellung. Geräte-, Eigentümer- und externe Kontoberechtigungen gelten zusätzlich; eine Rolle erzeugt keine HA-Administratorrechte.

**Aktualisierung:** zuerst Family Access Manager 1.1.0 oder neuer, danach die beteiligten Anwendungen aktualisieren und Home Assistant neu starten. Solange Family Access nicht eingerichtet ist, bleibt die bisherige Rechtevergabe erhalten. Ist Family Access eingerichtet, aber nicht verfügbar oder zu alt, werden Anwendungsaktionen für normale Benutzer abgelehnt. Lokale Benutzer-/Personen-, Geräte- und Musikkontozuordnungen bleiben für Identität und Eigentum erhalten; Rechte werden zentral vergeben.


## Dienst manuell ändern ab 0.5.2

Vera und Manuel können unter Einstellungen → Ausräumdienst zwischen Maximilian und Paul wählen und speichern. Die Änderung gilt für den Dienst-Helfer und einen bereits offenen Spülgang. Abgeschlossene Einträge, Statistik und NFC-Gerätezuordnungen bleiben erhalten. Nur das eingeteilte Kind kann seinen offenen Dienst bestätigen.

Die neue Aktion spuelmaschine_verlauf.set_duty prüft den angemeldeten Benutzer im Backend. Nur Vera/Manuel mit Verwaltungsrecht sind zugelassen; Kinder und andere Konten sind auch bei direktem Aufruf ausgeschlossen. Gemeinsame UI-Kit-Auswahl und Primärbutton, keine lokalen CSS-Regeln.

Installation: In HACS aktualisieren, Home Assistant neu starten und App/Dashboard neu laden. Bei zentraler Rechteverwaltung in Family Access muss Vera/Manuel das bestehende Spülmaschinenrecht manage (Spülgänge manuell erfassen/Verwaltung) zugewiesen sein. Das Statistikrecht allein erlaubt keinen Dienstwechsel. Namen wie Manuel Wagner werden anhand des ersten Namensteils erkannt. Ohne Family Access ist die Funktion für Vera/Manuel freigegeben.


## Vollständiger Monatsverlauf ab 0.5.3

Der Verlauf zeigt sämtliche Ausräumvorgänge des laufenden Kalendermonats und des Vormonats. Die Begrenzung auf 30 Datensätze entfällt sowohl beim Verlaufssensor als auch in der Karte. Monatsgruppen bleiben aufklappbar und ihre Zähler berücksichtigen alle Einträge des jeweiligen Monats.

Die Monatszuordnung richtet sich nach dem Ausräumzeitpunkt in der Home-Assistant-Zeitzone, bei automatisch angenommenem Ausräumen ohne bekannte Uhrzeit nach dem Programmende. Der Zeitraum wechselt zum Monatsanfang automatisch, auch ohne neuen Spülgang. Ältere offene Spülgänge bleiben für die NFC-Bestätigung verfügbar. Alle älteren Buchungen bleiben in SQLite gespeichert; die Gesamtstatistik umfasst weiterhin den gesamten Zeitraum. Der seitenweise Abruf über get_history bleibt erhalten.

Installation: In HACS aktualisieren, Home Assistant neu starten und Dashboard/App neu laden. Keine neuen Helfer, Rechte oder NFC-Anpassungen erforderlich. Ein vorhandenes max_entries im Karten-YAML wird aus Kompatibilitätsgründen akzeptiert und nicht mehr als Kürzungsgrenze verwendet. Die neuen Sensorattribute anzeige_monate und anzeige_limit: null kennzeichnen den vollständigen Monatsverlauf.
