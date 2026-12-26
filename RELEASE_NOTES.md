# Spülmaschine Verlauf 0.5.3

Der Verlauf zeigt sämtliche Ausräumvorgänge des laufenden Kalendermonats und des Vormonats. Die Begrenzung auf 30 Datensätze entfällt sowohl beim Verlaufssensor als auch in der Karte. Monatsgruppen bleiben aufklappbar und ihre Zähler berücksichtigen alle Einträge des jeweiligen Monats.

Die Monatszuordnung richtet sich nach dem Ausräumzeitpunkt in der Home-Assistant-Zeitzone, bei automatisch angenommenem Ausräumen ohne bekannte Uhrzeit nach dem Programmende. Der Zeitraum wechselt zum Monatsanfang automatisch, auch ohne neuen Spülgang. Ältere offene Spülgänge bleiben für die NFC-Bestätigung verfügbar. Alle älteren Buchungen bleiben in SQLite gespeichert; die Gesamtstatistik umfasst weiterhin den gesamten Zeitraum. Der seitenweise Abruf über get_history bleibt erhalten.

Installation: In HACS aktualisieren, Home Assistant neu starten und Dashboard/App neu laden. Keine neuen Helfer, Rechte oder NFC-Anpassungen erforderlich. Ein vorhandenes max_entries im Karten-YAML wird aus Kompatibilitätsgründen akzeptiert und nicht mehr als Kürzungsgrenze verwendet. Die neuen Sensorattribute anzeige_monate und anzeige_limit: null kennzeichnen den vollständigen Monatsverlauf.
