# Spülmaschine Verlauf 0.5.1

Vera und Manuel können unter Einstellungen → Ausräumdienst zwischen Maximilian und Paul wählen und speichern. Die Änderung gilt für den Dienst-Helfer und einen bereits offenen Spülgang. Abgeschlossene Einträge, Statistik und NFC-Gerätezuordnungen bleiben erhalten. Nur das eingeteilte Kind kann seinen offenen Dienst bestätigen.

Die neue Aktion spuelmaschine_verlauf.set_duty prüft den angemeldeten Benutzer im Backend. Nur Vera/Manuel mit Verwaltungsrecht sind zugelassen; Kinder und andere Konten sind auch bei direktem Aufruf ausgeschlossen. Gemeinsame UI-Kit-Auswahl und Primärbutton, keine lokalen CSS-Regeln.

Installation: In HACS aktualisieren, Home Assistant neu starten und App/Dashboard neu laden. Bei zentraler Rechteverwaltung in Family Access muss Vera/Manuel das bestehende Spülmaschinenrecht manage (Spülgänge manuell erfassen/Verwaltung) zugewiesen sein. Das Statistikrecht allein erlaubt keinen Dienstwechsel. Namen wie Manuel Wagner werden anhand des ersten Namensteils erkannt. Ohne Family Access ist die Funktion für Vera/Manuel freigegeben.
