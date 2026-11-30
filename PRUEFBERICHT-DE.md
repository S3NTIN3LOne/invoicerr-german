# Deutsche Katalogübersetzung – aktueller Prüfstand

## Docker-Ergebnis (ersetzt frühere Angaben zu offenen Imagearbeiten)

Das Image `ghcr.io/s3ntin3lone/invoicerr-german:v2.0.0-alpha.6-de.1` wurde in GitHub Actions erfolgreich für linux/amd64 gebaut, geprüft und veröffentlicht. Verifizierter Registry-Digest: `sha256:465f17d53317cbbbc60e6cd5349ec1d3334efc7a702b3b202efa8aba8a8880c1`. Einzelheiten und Prüfumfang in IMAGE-RESULT.json. Kein vollständiger Anwendungstest mit Datenbank; der Container-Dateitest verwendet keinen Netzwerkzugriff. Eine Installationsanleitung wurde auf Wunsch nicht erstellt.

Die 2729 katalogisierten Lücken sind geschlossen: 3684 von 3684 englischen Blatt-Einträgen haben eine deutsche Entsprechung. Zusätzlich wurden 78 zuvor identische englische Texte übersetzt und einzelne vorhandene Übersetzungen berichtigt (Sie-Anrede, Rechnungskorrektur, Registrierungskennung). Die 276 zusätzlichen deutschen Altschlüssel bleiben erhalten. Ihre vollständige Verwendungsprüfung steht weiterhin aus.

100 identische Einträge sind bewusst erhalten und über `identical-de.json` nachvollziehbar zugelassen: unter anderem Status, Name, Dashboard, Produktnamen, E-Rechnungsformate, technische Beispiele und reine Platzhalter. `GLOSSAR-DE.md` dokumentiert die Fachbegriffe.

## Tatsächlich ausgeführte Prüfungen nach Ergänzung

- `python check-de.py`: bestanden, 0 fehlende Schlüssel, 0 doppelte Schlüssel, 0 leere Werte, 0 Typ-/Strukturabweichungen, 0 Abweichungen bei geprüften Platzhaltern und Tags, 0 Unicode-Ersatzzeichen, 0 nicht freigegebene identische Einträge.
- `node scripts/check-de-runtime.mjs` im Frontend: 10 Singular-/Pluralprüfungen mit der tatsächlich installierten i18next-Bibliothek bestanden.
- `npm.cmd run i18n:check`: bestanden, deutsche Abdeckung 100 %. Die projektseitigen Hinweise auf dynamische Schlüssel und scheinbar ungenutzte englische Schlüssel bleiben bestehen.
- Drei gezielte i18n-Testdateien: 73 Tests bestanden.
- Gesamte Frontend-Suite: 920 Tests bestanden, 3 fehlgeschlagen, insgesamt 105 Dateien. Zwei Fehler in `country-readiness-alert.spec.tsx` erwarten LF-Zeilenenden in einer unter Windows mit CRLF ausgecheckten GitHub-Vorlage. Ein Fehler in `prose-help.guard.spec.ts` meldet acht vorhandene Hilfetextstellen; die Ausgabe enthält Windows-Pfadtrenner.
- Gegenprobe mittels `python check-baseline-tests.py`: dieselben drei Fehler mit dem unveränderten deutschen Katalog des Tags reproduziert; anschließend übersetzten Katalog bytegenau wiederhergestellt. Ausgabe in der lokal erzeugten `baseline-tests.log` (vom allgemeinen Log-Gitignore erfasst). Keine Anwendungslogik wurde zur Umgehung der Tests geändert.
- `npm.cmd run build`: erfolgreich, einschließlich PWA-Service-Worker. Bestehende Hinweise zu zod-Annotationen und großen JavaScript-Chunks. Kein Browser-Sichttest und kein Docker-Laufzeittest ausgeführt.

## Reproduktion der Übersetzung

`translations-de/*.json` enthält gezielte Übersetzungen nach Schlüssel und Themenbereich. `descriptor-values-de.json` ordnet die wiederkehrenden Texte ausschließlich innerhalb der nativen Dokumentdefinitionen zu; es ist kein globaler Wortersatz. `python translate-de.py` übernimmt diese in den deutschen Katalog und erhält zusätzliche Altschlüssel. Anschließend `python check-de.py` ausführen. Für Weblate ist der eigentliche Katalog `frontend/src/locales/de/translation.json` maßgeblich, nicht die Hilfsdateien.

Die sprachliche Übertragung der vorhandenen Länderhinweise bestätigt deren rechtliche Aussagen nicht. Steuern, Nummerierung, Backend, Migrationen und E-Rechnungsformate wurden nicht geändert. Vorhandene französische gesetzliche Formulierungen bleiben erhalten. Sichtbare Texte aus Backend-Antworten, Plugins, PDFs, E-Mails und dem englischen PWA-Manifest sind damit nicht vollständig übersetzt. Eine visuelle Prüfung aller Dialoge und eine vollständige sprachliche Revision der ursprünglichen 955 Übersetzungen stehen aus.

Dockerfile, Imagebau und Unraid-Anleitung aus dem Gesamtauftrag sind weiterhin offen; dieser Bericht bestätigt die Katalogvervollständigung, keine fertige Serverübernahme.

---

## Historische Bestandsaufnahme vor der Übersetzung

Die folgenden Angaben dokumentieren ausschließlich den Ausgangsstand, nicht den aktuellen Katalog.

Basis: Tag `v2.0.0-alpha.6`, Commit `a481eae3a33b0b1e85f608cf7ee46b94c4fcf506`, Branch `local/v2.0.0-alpha.6-de.1`.

Das Repository wurde in einen neuen Unterordner geklont. Die vorhandene Rider-Lösung blieb unberührt. CONTRIBUTING.md wurde gelesen. Die ausdrückliche Beauftragung einer lokalen Übersetzung geht der dortigen Weblate-Vorgabe vor. Nichts wurde veröffentlicht.

## Tatsächlich geprüft

- Git verfügbar, Node 24.13.0, npm 11.6.2. Docker weder im PATH noch am üblichen Docker-Desktop-Programmpfad gefunden.
- `npm.cmd ci --no-audit --no-fund`: erfolgreich, Lockfile verwendet.
- `node scripts/i18n-check.mjs` im Frontend: erfolgreich; prüft primär englische Schlüssel, nicht deutsche Vollständigkeit.
- `npm.cmd test -- src/lib/i18n.spec.ts src/lib/descriptor-i18n.spec.ts src/hooks/use-apply-account-locale.spec.ts`: 73 Tests in drei Dateien bestanden.
- `npm.cmd run build`: erfolgreich, einschließlich Service Worker. Warnungen zu großen Chunks und Annotationen in zod.
- `python check-de.py`: erwartungsgemäß Exit 1 wegen 2729 fehlender Schlüssel. Details in translation-audit.json.

Englisch: 3684 Blätter; Deutsch: 1231; gemeinsame Schlüssel: 955; fehlend: 2729; zusätzlich: 276; identisch: 95. Damit keine Abweichung von der Ausgangsanalyse. Keine doppelten Schlüssel, leeren Werte, Typabweichungen bei gemeinsamen Blättern, Unterschiede in geprüften Interpolationen/Tags oder Unicode-Ersatzzeichen gefunden. 12 englische Pluralschlüssel erfasst.

Der neue Prüfer ist eine erste Bestandsaufnahme, noch kein vollständiger Qualitätsnachweis: Strukturkonflikte, Pluralsemantik, englische Resttexte und natürliche deutsche Formulierungen müssen weiter geprüft werden. Zusätzliche Schlüssel wurden nicht gelöscht; ihre Verwendungsprüfung steht aus. Identische Werte sind noch nicht als bewusste Ausnahmen freigegeben.

## Technische Befunde

`frontend/src/lib/i18n.ts` bindet JSON mit `import.meta.glob` und `eager: true` beim Build ein. Fallback ist Englisch, Sprachauflösung `languageOnly`, Erkennung zuerst über localStorage (`i18nextLng`), dann Browser. Austausch einer Appdata-JSON reicht nicht.

Der originale Dockerfile kopiert `frontend/dist` nach `/usr/share/nginx/html`. Eine darauf begrenzte Ableitung des offiziellen Runtime-Images ist grundsätzlich passend; Image-Inhalt, Digest und Rechte wurden mangels Docker noch nicht verifiziert. Kein Docker-Image wurde gebaut oder getestet.

`frontend/vite.config.ts` erzeugt einen automatisch aktualisierenden Service Worker. Das PWA-Manifest enthält englische Beschreibung und Schnellaktionen außerhalb des Katalogs.

`frontend/src/lib/descriptor-i18n.ts` übersetzt native Dokumentbezeichnungen über Katalogschlüssel. Pluginbezeichnungen können auf rohe Backend-Bezeichnungen zurückfallen. Weitere Quellen sind `backend/src/mail/i18n.ts`, `backend/src/mail/system-email-templates.ts` und `backend/src/modules/documents/descriptors/standard-email-translations.ts`. Diese wurden noch nicht vollständig auf deutsche Abdeckung geprüft. PDF-Ausgabe und Backend-Fehler sind nicht durch die Frontendprüfung abgedeckt.

## Offene Arbeit

Die deutsche Übersetzung wurde noch nicht verändert: vorher und nachher fehlen 2729 Einträge. Vollständige Übersetzung, Glossar, Prüfung zusätzlicher Schlüssel und sichtbarer Texte, Dockerfile.de, Digest-Verifikation und anhand offizieller Quellen geprüfte Unraid-Anleitung fehlen noch. Dieser Stand ist ausdrücklich kein fertiggestelltes Ergebnis des Auftrags und soll nicht auf den Server übernommen werden.

Spätere offizielle Beiträge erfolgen gemäß CONTRIBUTING.md über Weblate. Der vollständige JSON-Katalog ist die lokale Ressource, darf aber nicht ungeprüft einen neueren Weblate-Stand überschreiben. Ein Vergleich von Basiskatalog, eigener Übersetzung und aktuellem Weblate-Stand ist erforderlich.
