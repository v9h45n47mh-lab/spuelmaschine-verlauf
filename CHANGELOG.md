# Änderungen

## 0.5.3

Der Verlauf zeigt sämtliche Ausräumvorgänge des laufenden Kalendermonats und des Vormonats. Die Begrenzung auf 30 Datensätze entfällt sowohl beim Verlaufssensor als auch in der Karte. Monatsgruppen bleiben aufklappbar und ihre Zähler berücksichtigen alle Einträge des jeweiligen Monats.

Die Monatszuordnung richtet sich nach dem Ausräumzeitpunkt in der Home-Assistant-Zeitzone, bei automatisch angenommenem Ausräumen ohne bekannte Uhrzeit nach dem Programmende. Der Zeitraum wechselt zum Monatsanfang automatisch, auch ohne neuen Spülgang. Ältere offene Spülgänge bleiben für die NFC-Bestätigung verfügbar. Alle älteren Buchungen bleiben in SQLite gespeichert; die Gesamtstatistik umfasst weiterhin den gesamten Zeitraum. Der seitenweise Abruf über get_history bleibt erhalten.

Installation: In HACS aktualisieren, Home Assistant neu starten und Dashboard/App neu laden. Keine neuen Helfer, Rechte oder NFC-Anpassungen erforderlich. Ein vorhandenes max_entries im Karten-YAML wird aus Kompatibilitätsgründen akzeptiert und nicht mehr als Kürzungsgrenze verwendet. Die neuen Sensorattribute anzeige_monate und anzeige_limit: null kennzeichnen den vollständigen Monatsverlauf.


## 0.5.2

Vera und Manuel können unter Einstellungen → Ausräumdienst zwischen Maximilian und Paul wählen und speichern. Die Änderung gilt für den Dienst-Helfer und einen bereits offenen Spülgang. Abgeschlossene Einträge, Statistik und NFC-Gerätezuordnungen bleiben erhalten. Nur das eingeteilte Kind kann seinen offenen Dienst bestätigen.

Die neue Aktion spuelmaschine_verlauf.set_duty prüft den angemeldeten Benutzer im Backend. Nur Vera/Manuel mit Verwaltungsrecht sind zugelassen; Kinder und andere Konten sind auch bei direktem Aufruf ausgeschlossen. Gemeinsame UI-Kit-Auswahl und Primärbutton, keine lokalen CSS-Regeln.

Installation: In HACS aktualisieren, Home Assistant neu starten und App/Dashboard neu laden. Bei zentraler Rechteverwaltung in Family Access muss Vera/Manuel das bestehende Spülmaschinenrecht manage (Spülgänge manuell erfassen/Verwaltung) zugewiesen sein. Das Statistikrecht allein erlaubt keinen Dienstwechsel. Namen wie Manuel Wagner werden anhand des ersten Namensteils erkannt. Ohne Family Access ist die Funktion für Vera/Manuel freigegeben.


## 0.5.0

Rollenrechte: Verlauf und Statistik ansehen, eigenen Ausräumdienst bestätigen, unabhängig vom Dienst bestätigen und Spülgänge manuell erfassen. Der NFC-Blueprint verwendet dieselben Backendprüfungen. Eine angemeldete Person kann keine fremde Identität vortäuschen. Bestehende Gerätezuordnungen bleiben erhalten. Für bestehende Automationen den aktualisierten Blueprint erneut importieren.

Berechtigungen werden jetzt in **Family Access → Anwendung → Rolle** verwaltet. Benutzer können mehrere Rollen erhalten; ihre Freigaben ergänzen sich. Vorhandene Anwendungsrechte werden einmalig in Rollen mit dem Zusatz „übernommen“ importiert und den bisherigen Benutzern zugeordnet. Dashboardfreigaben und die Aktivierung der Dashboardnavigation werden dadurch nicht verändert.

Zum Entziehen eines Rechts alle zugewiesenen Rollen einschließlich übernommener Rollen prüfen. Neue Benutzer erhalten nach der Übernahme keine automatischen Anwendungsrechte. Echte HA-Administratoren behalten Vollzugriff zur Wiederherstellung. Geräte-, Eigentümer- und externe Kontoberechtigungen gelten zusätzlich; eine Rolle erzeugt keine HA-Administratorrechte.

**Aktualisierung:** zuerst Family Access Manager 1.1.0 oder neuer, danach die beteiligten Anwendungen aktualisieren und Home Assistant neu starten. Solange Family Access nicht eingerichtet ist, bleibt die bisherige Rechtevergabe erhalten. Ist Family Access eingerichtet, aber nicht verfügbar oder zu alt, werden Anwendungsaktionen für normale Benutzer abgelehnt. Lokale Benutzer-/Personen-, Geräte- und Musikkontozuordnungen bleiben für Identität und Eigentum erhalten; Rechte werden zentral vergeben.


## 0.4.3

- Sämtliche lokalen visuellen CSS-Überschreibungen entfernt; Gestaltung ausschließlich aus HA UI Kit 1.2.1.
- Gemeinsame Wiederholungs-, Erledigungs-, Button-, Dialog- und Zählerbausteine direkt mit bestehenden Abläufen verbunden.
- Fachlogik, Berechtigungen, Live-Sync und NFC-Verarbeitung erhalten.

## 0.4.2

- HA UI Kit auf fest eingebundene Version 1.2.0 aktualisiert.
- Passende gemeinsame Aufgaben-, Auswahl- und Statistikbausteine direkt verwendet; lokale Kopien gemeinsamer Stile entfernt.
- Bestehende Aufgaben-, Live-Sync-, NFC- und Berechtigungslogik erhalten.

## 0.4.1

- Fest eingebundenes HA UI Kit auf 1.1.0 aktualisiert, einschließlich der neuesten gemeinsamen Komponenten und Symbole.
- Versionierter Modulpfad, Ressourcenkennung, Prüfsummen und Versionsanzeige aktualisiert. Funktionen und Berechtigungen bleiben unverändert.

## 0.4.0

- Vollständige Oberfläche auf lokal fest eingebundenes HA UI Kit 1.0.0 umgestellt: Navigation, Klappbereiche, Zeilen, Symbole, Farben, Schrift, Abstände und Versionsanzeige.
- Gemeinsame Buttons, Eingaben, Schalter und native Dialoge für Hausarbeiten; bestehende Aufgaben-, NFC- und Berechtigungslogik unverändert.
- Frontend-Verzeichnis liefert auch die versionierten Kit-Module aus; keine zusätzliche Integration und kein CDN erforderlich.

## 0.3.2

- Einstellungssymbol exakt wie im Shutter Manager: identisches SVG, 24 px, grau im Normalzustand und HA-Akzentfarbe mit getöntem Hintergrund bei geöffneten Einstellungen.

## 0.3.1

- Statistik als Gesamtübersicht je Benutzer über den vollständigen gespeicherten Zeitraum; keine Monatsunterteilung in den Einstellungen.
- Monatsgruppen im Verlauf bleiben erhalten.
- Eigenes transparentes Logo für Home Assistant und Marketplace im lokalen brand-Ordner (256/512 px).
- Einstellungen und Versionsnummer weiterhin nur für Vera/Manuel sichtbar.

## 0.3.0

- Verlauf nach Monat/Jahr gruppiert; jede Monatsgruppe lässt sich auf- und zuklappen.
- Elternanzeige einheitlich Vera / Manuel.
- Zahnrad öffnet Einstellungen mit Monatsstatistik über die vollständige gespeicherte Historie: Gesamt und Anzahl je Maximilian, Paul und Vera / Manuel.
- Automatische Elternzuordnungen ohne Scan werden in den Monatszahlen mitgezählt und separat gekennzeichnet; bei unbekannter Ausräumzeit gilt der Monat des Programmendes.
- Einstellungen und Versionsnummer nur für Vera/Manuel sichtbar; kein allgemeiner Admin-Zugriff auf die Einstellungsansicht.
- Bestehende NFC-Automation bleibt unverändert.

## 0.2.2

- Importierbare NFC-Automation: Scan speichert das Ausräumen sofort, ohne Dialog oder Push-Rückfrage.
- Vera/Manuel dürfen jeden offenen Spülgang abschließen; Kinder nur bei passender aktueller Einteilung und Spülgang-Zuordnung.
- Dienstwechsel nur nach erfolgreichem Kinder-Scan; Eltern ändern die Einteilung nicht.
- Unbekannte Geräte, fehlende offene Spülgänge und doppelte Scans bleiben ohne Änderung.
- Die bisherige separate NFC-Automation muss einmalig ersetzt werden; das HACS-Update allein ändert sie nicht.

## 0.2.1

- Versionsanzeige im Kartenfuß und Status oben rechts entfernt.
- Verlauf auf Ausräumer und Ausräumzeit reduziert; offene Spülgänge erscheinen weiterhin nur im Hauptbereich.
- Vera, Manuel und automatische Vera/Manuel-Zuordnungen werden einheitlich als Vera & Manuel dargestellt.
- Unbekannte Ausräumzeiten bleiben als unbekannt gekennzeichnet; gespeicherte Daten werden nicht umgeschrieben.

## 0.2.0

- Eigene Dashboard-Karte im Stil von Light Manager und Shutter Manager.
- Kompakter Kopfbereich mit Symbol, Status und Diensteinteilung.
- Aufklappbarer Verlauf und Details je Spülgang, mobile Darstellung und HA-Themenfarben.
- Automatisches Laden der Karte mit der Integration.
- Kein zusätzlicher Schreibzugriff; vorhandene Speicher- und Automationslogik bleibt erhalten.

## 0.1.1

- Neuer fertiger Spülgang schließt den vorherigen offenen Vorgang mit Ausräumer **Vera/Manuel** ab.
- Automatische Zuordnung bleibt als **nicht bestätigt** erkennbar; keine erfundene Ausräumzeit.
- Keine Änderung bestätigter Datensätze, keine rückwirkende Umschreibung archivierter Vorgänge und kein automatischer Dienstwechsel.
- 13 Tests erfolgreich, einschließlich Neustart und Erhalt persönlicher Bestätigungen.

## 0.1.0

- Erste Version der dauerhaften lokalen Verlaufsspeicherung.

Bisherige ausschließlich in Karten-YAML gesetzte `settings_users`-Statistikfreigaben werden durch die zentrale Rolle ersetzt und müssen bei abweichenden Konten einmalig übertragen werden. Die Standardeinstellung Vera/Manuel wird übernommen.
