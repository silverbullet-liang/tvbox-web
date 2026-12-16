<!-- v:2026-12-13b -->

# Datenschutzerklärung

Dieses Werkzeug ist eine reine Frontend-Seite. Es gibt kein Konto- oder Registrierungssystem, und es werden keine Telefonnummern, E-Mail-Adressen, Ausweisdokumente oder sonstigen Identitätsdaten erhoben. Alle Funktionen laufen im Browser. Die Seite hat keinen Server und keine Nutzerdatenbank.

Im Folgenden wird erläutert, welche Daten auf Ihrem Gerät bleiben, welche Anfragen es verlassen, wie Sie sie löschen, und wie Sprache und Sicherungen behandelt werden.

## 1. Auf Ihrem Gerät gespeicherte Daten

| Kategorie | Speicherort | Zweck | Löschen |
|---|---|---|---|
| Einstellungen | localStorage, Schlüssel beginnend mit `tvbox_` | Design, Sprache, Player-Standardwerte, aktive Quellen und Verfügbarkeitsergebnisse, Werbeerkennung und Schwellenwert, Spracherkennungsmodell, Untertitelstil, CORS-Proxy-Modus, eingeklappte Modellbereiche, Vorladen | Einzeln in den Einstellungen löschen oder Websitedaten löschen |
| Zustimmung zu Bedingungen | localStorage, Schlüssel `tvbox_legal_agree` | Speichert Version und Zeitpunkt der Zustimmung, um Nachfragen bei jedem Besuch zu vermeiden; keine Identitätsdaten | Websitedaten löschen |
| Favoriten und Verlauf | Lokale Browserdatenbank (IndexedDB) | Startseite, Fortsetzen, alle Favoriten, Wiedergabeposition | In den Einstellungen löschen oder Websitedaten löschen |
| Avatar und Name | Lokale Browserdatenbank (IndexedDB) | Anzeigename und Avatar in „Gemeinsam ansehen“, standardmäßig automatisch erzeugt | In den Einstellungen ändern oder Websitedaten löschen |
| Nachrichten in „Gemeinsam ansehen“ | Lokale Browserdatenbank (IndexedDB) | Auf diesem Gerät sichtbarer Chatverlauf | Websitedaten löschen |
| Untertitel und Stil | localStorage | Importierte Untertitel und Anzeigestil | Im Player oder in den Einstellungen löschen |
| Modelldateien | Browsercache (Cache Storage, Cache `tvbox-adm` und Spracherkennungs-Caches) | Werbeerkennungs- und Spracherkennungsmodelle, einmal geladen und offline wiederverwendet | Modellcache in den Einstellungen löschen oder Websitedaten löschen |
| Sicherungsdatei | Von Ihnen exportierte Datei | Umzug auf ein anderes Gerät | Selbst aufbewahren oder löschen |

Für diese Daten gibt es keine serverseitige Kopie. Wenn Sie Websitedaten löschen oder die Web-App entfernen, werden die lokalen Daten gelöscht; eine Cloud-Kopie zur Wiederherstellung existiert nicht. Exportierte Sicherungen werden von diesem Werkzeug nicht aufbewahrt.

## 2. Inhalt einer Sicherung

Eine exportierte Sicherung enthält standardmäßig alle übertragbaren Einstellungen und Daten: Einstellungen, Sprache, Quellenliste und Schalter, Verfügbarkeitsergebnisse, Favoriten, Sehverlauf, Suchverlauf, Werbeerkennung und Schwellenwert, Spracherkennungsmodell, Untertitelstil und importierte Untertitel, Player-Einstellungen, Wiedergabepositionen, Profil und Schalter von „Gemeinsam ansehen“ sowie die akzeptierte Bedingungsversion.

Ausgenommen sind nur der Startseiten-Cache, temporäre Download-Segmente und die Modelldateien selbst. Der erste lässt sich neu erzeugen, die anderen sind groß und erneut abrufbar.

Sicherungen werden mit AES-GCM verschlüsselt; der Schlüssel wird per PBKDF2 aus Ihrem Exportpasswort abgeleitet. Die Datei entsteht nur beim Klick auf Export und wird an dem von Ihnen gewählten Ort gespeichert. Der Import akzeptiert auch Sicherungen älterer Versionen (backupVersion 1); fehlende Felder werden mit Standardwerten ergänzt, sodass ein Versionsunterschied den Import nicht verhindert.

## 3. Anfragen, die Ihr Gerät verlassen

Diese Anfragen sind die Grundlage der aggregierten Wiedergabe und der lokalen Inferenz und können nicht im Werkzeug abgeschlossen werden.

| Zweck | Empfänger | Gesendete Inhalte | Sichtbar für den Empfänger |
|---|---|---|---|
| Suche und Abruf | Aktivierte Quellen, selbst hinzugefügte APIs | Titelschlüsselwörter, Seitenzahl | Ihre IP, Browser-Kennung, Suchbegriff |
| CORS-Weiterleitung | CORS-Proxy (doubaoapps, pfadbasiertes Weiterleiten; in den Einstellungen deaktivierbar) | Ziel-URL und Parameter | Ihre IP, Ziel-URL, Suchbegriff |
| Douban-Titelentdeckung | Douban (rexxar-Schnittstelle für laufende Filme), Douban-CORS-Proxy | Nur Seitenzahlen; der Proxy setzt automatisch die Referer der Zielseite | Ihre IP und die angeforderte Adresse für Douban und den Proxy sichtbar; keine Identitätsdaten |
| Player- und Oberflächenressourcen | jsDelivr, gcore.jsdelivr, unpkg, cdnjs, Iconify, mdui | Anfragen für statische Ressourcen | Ihre IP, Browser-Kennung, Pfad |
| Modelle und Rechtsdokumente | GitHub (silverbullet-liang/tvbox-web), jsDelivr, gcore.jsdelivr, ghproxy | Modellgewichte, Index, Rechtsdokumente | Ihre IP, Browser-Kennung, Pfad |
| Gemeinsam ansehen | Öffentliche MQTT-Broker (EMQX, HiveMQ) | Raum-ID und Nachrichten | Ihre IP, Raum-ID, Nachrichteninhalt |
| Spracherkennungsmodelle | CDN der Modelldateien | Anfragen für Modelldateien | Ihre IP, Browser-Kennung |
| Quellenstatus, DNS- und Zertifikatsprüfung | GitHub-Actions-Läufe dieses Repos, Tencent DoH (doh.pub), Alibaba DoH (dns.alidns.com), Cloudflare DoH, Google DoH, die Quellen selbst | Domainnamen, A-Record-Abfragen, TLS-Handshakes | Die abgefragten Domains und die IP des GitHub-Runners – nicht Ihre |
| Risiko-Kennzeichnung | Diese Seite (GitHub Pages) | Statische JSON-Anfrage | Ihre IP, Browserkennung |
| Online-Untertitelsuche | OpenSubtitles (rest.opensubtitles.org, dl.opensubtitles.org) | Titelsuchbegriffe, Anfragen zum Herunterladen von Untertiteln | Ihre IP, Browserkennung, der gesuchte Titel |
| Online-Untertitelsuche (Zimuku) | Zimuku (zimuku.org), Doubao-CORS-Proxy, OCR.Space (anonyme API) | Titelsuchbegriffe, Anfragen zum Herunterladen von Untertiteln; das CAPTCHA-Bild wird zur Erkennung an OCR.Space gesendet (bei Fehlschlag lokal auf dem Gerät, nichts wird hochgeladen) | Ihre IP, Browserkennung, der gesuchte Titel; Zimuku und der Proxy sehen die Anfrageadresse, OCR.Space sieht das CAPTCHA-Bild |

Verfügbarkeits-, DNS- und Zertifikatsprüfungen auf der Statusseite laufen planmäßig auf GitHub-Actions-Runnern und nicht in Ihrem Browser; Ihre IP wird daher nie an diese Resolver oder an die Quellen weitergegeben. Der Player ruft zum Lesen der Ergebnisse nur statische Dateien dieser Seite ab.

Quellen mit abgelaufenem oder ungültigem Zertifikat, ohne mögliche HTTPS-Verbindung oder ganz ohne HTTPS werden als risikoreich markiert und standardmäßig deaktiviert. Der Grund ist einfach: Anfragen an solche Quellen laufen im Klartext oder ohne Identitätsprüfung, sodass öffentliche WLANs, Betreibernetze und bösartige Hotspots Ihre Suchbegriffe und Anfragen mitlesen oder verändern können. Das ist zugleich eine konkrete Datenschutzmaßnahme – solange eine Quelle als risikoreich gilt, wird sie nicht in Ihrem Namen kontaktiert. Normalisieren sich die Prüfergebnisse, wird sie automatisch wieder aktiviert; in den Einstellungen können Sie sie weiterhin manuell einschalten – auf eigenes Risiko.

Die Raum-ID von „Gemeinsam ansehen“ steht im Freigabelink; wer den Link hat, kann den Raum betreten, und Nachrichten sind für den Broker-Betreiber technisch sichtbar. Teilen Sie den Link nicht öffentlich, wenn Fremde nicht mitlesen sollen.

## 4. Was niemals übertragen wird

Wiedergegebene Bild- und Tondaten, Ihre lokalen Mediendateien und Ihre Sicherungen verlassen das Gerät nicht.

Werbeerkennung und Spracherkennung laufen lokal: Bild- und Tonmerkmale werden extrahiert, das Modell inferiert im Browser, kein Frame und kein Tonabschnitt wird gesendet. Ergebnisse werden nur lokal gespeichert.

Keine Analysedienste Dritter, kein Werbe-SDK, kein seitenübergreifendes Tracking, keine Cookies zur Nutzeridentifikation.

## 5. Berechtigungen

| Funktion | Angefragt bei | Zweck | Auswirkung bei Ablehnung |
|---|---|---|---|
| Benachrichtigungen | Wenn Sie Erinnerungen aktivieren | Hinweise zu Updates und Nachrichten | Nur keine Hinweise, Wiedergabe unberührt |
| Zwischenablage | Wenn Sie Einfügen antippen | Freigabelink oder Sicherungspasswort lesen | Manuelle Eingabe nötig |
| Mikrofon, Kamera | Bei Nutzung der Funktion | Nur für die gewählte Erkennung | Funktion nicht verfügbar |
| Vollbild, Bild-in-Bild, Bildschirm an | Bei Bedienung im Player | Standardfunktionen des Browsers | Anzeigemodus nicht verfügbar |
| Lokale Dateien | Bei Dateiauswahl | Gewählte Sicherung, Untertitel oder Medien lesen | Import nicht möglich |

Berechtigungen werden nie im Hintergrund angefragt; Zwischenablage, Mikrofon und Dateien werden nie ohne Ihre Aktion gelesen.

## 6. Speicherdauer

Lokale Daten bleiben, bis Sie sie löschen oder Websitedaten löschen. Modell-Caches bleiben, bis Sie sie in den Einstellungen löschen oder der Browser Websitedaten löscht.

Daten bei Dritten unterliegen deren Richtlinien; dieses Werkzeug hat keinen Einfluss und speichert keine Kopien. Nachrichten in „Gemeinsam ansehen“ laufen über einen öffentlichen Broker, dessen Aufbewahrung gilt – senden Sie nichts, was nicht festgehalten werden soll.

## 7. Ihre Rechte

Sie können lokale Daten jederzeit einsehen, ändern oder löschen: Einstellungen und Bedingungen über die Websitedaten, Favoriten, Verlauf, Avatar, Name, Untertitel und Modell-Caches einzeln in den Einstellungen. Sie können eine Sicherung exportieren und auf einem anderen Gerät importieren.

Wenn Sie diese Erklärung nicht akzeptieren, beenden Sie die Nutzung und löschen die Websitedaten. Bei einer neuen Bedingungsversion werden Sie erneut gefragt; ohne Zustimmung wird das Werkzeug nicht weiter genutzt.

## 8. Minderjährige

Das Werkzeug richtet sich nicht an Kinder unter 14 Jahren und erhebt deren Daten nicht aktiv. Erziehungsberechtigte sollten beachten, was Minderjährige in öffentlichen Räumen von „Gemeinsam ansehen“ senden.

## 9. Oberflächensprache

Die Oberfläche gibt es in acht Sprachen: 简体中文, 繁體中文, English, 日本語, 한국어, Français, Deutsch, Español. Beim ersten Besuch wird sie anhand der Browsersprache gewählt und kann jederzeit in den Einstellungen geändert werden. Die Wahl wird nur lokal gespeichert (Schlüssel `tvbox_lang`) und nie übertragen.

Rechtsdokumente liegen in allen acht Sprachen vollständig vor; die Modelldokumentation gibt es derzeit auf Chinesisch (vereinfacht) und Englisch, andere Sprachen fallen auf Englisch zurück. Ein Sprachwechsel ändert keine Einstellungen oder Daten.

## 10. Änderungen

Aktualisierungen erscheinen auf dieser Seite mit Datum oben. Bei einer Versionsänderung werden beim nächsten Öffnen die drei Dokumente erneut bestätigt; ohne Zustimmung wird das Werkzeug nicht weiter genutzt.

## 11. Kontakt

Fragen, Anregungen und Rechtehinweise richten Sie über persönliche Kanäle an den Autor. Veröffentlichen Sie keine konkreten urheberrechtsverletzenden Links oder Ausschnitte in öffentlichen Kommentarbereichen.
